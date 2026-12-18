"""LAB-09 — Tinh chỉnh LLM trên giấy: đếm tham số LoRA, bộ nhớ 4-bit, loss DPO, dữ liệu chỉ dẫn.

LỜI GIẢI THAM KHẢO (không phát cho sinh viên).

Chỉ dùng NumPy và thư viện chuẩn; không cần PyTorch, GPU hay mạng. Các công thức theo bài giảng
tuần 9 (mục 3.2–3.7, Ví dụ 1–5):
- LoRA: h = W0 x + (alpha / r) B A x; mỗi lớp d_in -> d_out cần r (d_in + d_out) tham số [W65][W68].
- Bộ nhớ trọng số: M = N * b / 8 byte; hằng số lượng tử hoá 32/64 = 0,5 bit; DQ còn
  8/64 + 32/(64*256) bit [W66, mục 3].
- DPO: loss = -log sigmoid(beta * [(logpi_w - logref_w) - (logpi_l - logref_l)]) [W67, Eq. 7];
  tên chỉ số theo log của DPOTrainer [W70].
- Dữ liệu chỉ dẫn: định dạng prompt-completion hội thoại của SFTTrainer [W69]; chia train/val
  có seed như hướng dẫn Gemma [W16].
"""
import json
import math
import unicodedata

import numpy as np

# Bảy lớp tuyến tính trong một khối Transformer kiểu Llama/Qwen (tên theo tài liệu TRL [W15]).
CAC_LOP = ("q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj")


# ---------------------------------------------------------------------------
# Nhiệm vụ 1 (cơ bản): kích thước lớp, tham số LoRA, tổng tham số, hệ số co giãn
# ---------------------------------------------------------------------------


def kich_thuoc_lop(config):
    """Trả dict {tên lớp: (d_in, d_out)} cho 7 lớp tuyến tính của một khối.

    head_dim = config["head_dim"] nếu có, ngược lại hidden_size / num_attention_heads
    (phải chia hết). k_proj, v_proj có d_out = num_key_value_heads * head_dim (GQA).
    q_proj, o_proj ra/vào đúng hidden_size (quy ước của bài: num_attention_heads * head_dim
    phải bằng hidden_size).
    """
    try:
        H = int(config["hidden_size"])
        I = int(config["intermediate_size"])
        NH = int(config["num_attention_heads"])
        NKV = int(config["num_key_value_heads"])
    except KeyError as e:
        raise ValueError(f"config thiếu khoá {e}") from None
    if min(H, I, NH, NKV) <= 0:
        raise ValueError("Các kích thước phải dương")
    if "head_dim" in config:
        HD = int(config["head_dim"])
    else:
        if H % NH != 0:
            raise ValueError("hidden_size không chia hết cho num_attention_heads")
        HD = H // NH
    if NH * HD != H:
        raise ValueError("num_attention_heads * head_dim phải bằng hidden_size")
    if NH % NKV != 0:
        raise ValueError("num_attention_heads phải chia hết cho num_key_value_heads")
    KV = NKV * HD
    return {"q_proj": (H, H), "k_proj": (H, KV), "v_proj": (H, KV), "o_proj": (H, H),
            "gate_proj": (H, I), "up_proj": (H, I), "down_proj": (I, H)}


def _chuan_hoa_modules(target_modules):
    if isinstance(target_modules, str):
        if target_modules == "all-linear":
            return list(CAC_LOP)          # mọi lớp tuyến tính trong khối, trừ lớp đầu ra [W68]
        raise ValueError("Chuỗi duy nhất được chấp nhận là 'all-linear'")
    mods = list(target_modules)
    if not mods:
        raise ValueError("target_modules rỗng")
    if len(set(mods)) != len(mods):
        raise ValueError("target_modules có tên trùng")
    la = [m for m in mods if m not in CAC_LOP]
    if la:
        raise ValueError(f"Lớp không có trong khối: {la}")
    return mods


def so_tham_so_lora(config, r, target_modules):
    """Số tham số huấn luyện của LoRA: L * sum_m r * (d_in_m + d_out_m)  [W65, mục 4.1, 5.1]."""
    if isinstance(r, bool) or not isinstance(r, (int, np.integer)) or r < 1:
        raise ValueError("r phải là số nguyên >= 1")
    mods = _chuan_hoa_modules(target_modules)
    L = int(config["num_hidden_layers"])
    shape = kich_thuoc_lop(config)
    return int(L * sum(int(r) * (shape[m][0] + shape[m][1]) for m in mods))


def tong_tham_so_mo_hinh(config, qkv_bias=True):
    """Tổng tham số mô hình gốc theo giả định của Ví dụ 2 bài giảng.

    Mỗi khối: 7 lớp tuyến tính (bias chỉ ở q,k,v nếu qkv_bias) + 2 vector chuẩn hoá (hidden_size).
    Toàn mô hình: embedding V*H + L khối + 1 vector chuẩn hoá cuối; nếu tie_word_embeddings là
    False thì cộng thêm lm_head V*H.
    """
    shape = kich_thuoc_lop(config)
    H = int(config["hidden_size"])
    V = int(config["vocab_size"])
    L = int(config["num_hidden_layers"])
    moi_khoi = sum(a * b for a, b in shape.values()) + 2 * H
    if qkv_bias:
        moi_khoi += sum(shape[m][1] for m in ("q_proj", "k_proj", "v_proj"))
    tong = V * H + L * moi_khoi + H
    if not config.get("tie_word_embeddings", False):
        tong += V * H
    return int(tong)


def he_so_lora(r, lora_alpha, use_rslora=False):
    """Hệ số nhân nhánh LoRA: lora_alpha / r, hoặc lora_alpha / sqrt(r) khi use_rslora [W68]."""
    if r <= 0:
        raise ValueError("r phải dương")
    if lora_alpha <= 0:
        raise ValueError("lora_alpha phải dương")
    return float(lora_alpha / math.sqrt(r)) if use_rslora else float(lora_alpha / r)


# ---------------------------------------------------------------------------
# Nhiệm vụ 2 (vận dụng): LoRA trên ma trận, bộ nhớ trọng số, chỉ số DPO
# ---------------------------------------------------------------------------


def _kiem_tra_lora(W0, B, A):
    W0, B, A = (np.asarray(m, dtype=float) for m in (W0, B, A))
    if W0.ndim != 2 or B.ndim != 2 or A.ndim != 2:
        raise ValueError("W0, B, A phải là ma trận 2 chiều")
    d, k = W0.shape
    if B.shape[0] != d or A.shape[1] != k or B.shape[1] != A.shape[0]:
        raise ValueError("Kích thước không khớp: cần B (d x r), A (r x k), W0 (d x k)")
    return W0, B, A, B.shape[1]


def lora_forward(x, W0, B, A, lora_alpha):
    """h = W0 x + (lora_alpha / r) * B (A x), r = số cột của B  [W65, mục 4.1]. Không sửa đầu vào."""
    W0, B, A, r = _kiem_tra_lora(W0, B, A)
    x = np.asarray(x, dtype=float)
    if x.shape != (W0.shape[1],):
        raise ValueError("x phải là vector có k phần tử")
    return W0 @ x + he_so_lora(r, lora_alpha) * (B @ (A @ x))


def gop_lora(W0, B, A, lora_alpha):
    """Gộp trọng số: W = W0 + (lora_alpha / r) B A  [W65, mục 4.1][W68]. Trả ma trận mới."""
    W0, B, A, r = _kiem_tra_lora(W0, B, A)
    return W0 + he_so_lora(r, lora_alpha) * (B @ A)


# bit/tham số của từng chế độ lưu trọng số [W66, mục 3]
_BIT = {
    "bf16": 16.0,
    "fp16": 16.0,
    "4bit": 4.0,                                   # chưa tính hằng số lượng tử hoá
    "4bit+hs": 4.0 + 32 / 64,                      # mỗi khối 64 trọng số có 1 hằng số 32-bit
    "4bit+dq": 4.0 + 8 / 64 + 32 / (64 * 256),     # Double Quantization: hằng số 8-bit, khối 256
}


def bo_nho_trong_so_gb(so_tham_so, che_do, so_tham_so_16bit=0):
    """Ước lượng bộ nhớ TRỌNG SỐ (GB, 1 GB = 1e9 byte).

    so_tham_so_16bit tham số được giữ ở 16-bit (ví dụ lớp embedding), phần còn lại theo che_do.
    Không gồm adapter, trạng thái optimizer, activation (con số thật phải đo [W71]).
    """
    if che_do not in _BIT:
        raise ValueError(f"che_do phải thuộc {sorted(_BIT)}")
    if so_tham_so <= 0:
        raise ValueError("so_tham_so phải dương")
    if so_tham_so_16bit < 0 or so_tham_so_16bit > so_tham_so:
        raise ValueError("so_tham_so_16bit phải trong [0, so_tham_so]")
    bit = so_tham_so_16bit * 16.0 + (so_tham_so - so_tham_so_16bit) * _BIT[che_do]
    return float(bit / 8 / 1e9)


def dpo_metrics(policy_chosen, policy_rejected, ref_chosen, ref_rejected, beta=0.1):
    """Loss DPO (sigmoid) và các chỉ số log của DPOTrainer, trung bình trên lô [W67, Eq. 7][W70].

    Đầu vào: log-xác suất (tổng log-prob các token của câu trả lời) của mô hình đang huấn luyện
    và mô hình tham chiếu, cho câu chosen và rejected; số thực hoặc mảng cùng độ dài.
    """
    if beta <= 0:
        raise ValueError("beta phải dương")
    arrs = [np.atleast_1d(np.asarray(a, dtype=float))
            for a in (policy_chosen, policy_rejected, ref_chosen, ref_rejected)]
    n = arrs[0].shape
    if any(a.ndim != 1 for a in arrs) or any(a.shape != n for a in arrs) or n[0] == 0:
        raise ValueError("Bốn đầu vào phải là dãy 1 chiều, không rỗng, cùng độ dài")
    pc, pr, rc, rr = arrs
    r_w = beta * (pc - rc)                 # phần thưởng ngầm của chosen
    r_l = beta * (pr - rr)                 # phần thưởng ngầm của rejected
    m = r_w - r_l
    loss = np.logaddexp(0.0, -m)           # = -log sigmoid(m), ổn định số với |m| lớn
    return {
        "loss": float(loss.mean()),
        "rewards/chosen": float(r_w.mean()),
        "rewards/rejected": float(r_l.mean()),
        "rewards/margins": float(m.mean()),
        "rewards/accuracies": float((r_w > r_l).mean()),
    }


# ---------------------------------------------------------------------------
# Nhiệm vụ 3 (vận dụng): kiểm tra, thống kê và chia bộ dữ liệu chỉ dẫn
# ---------------------------------------------------------------------------

VAI_TRO_HOP_LE = ("system", "user", "assistant")


def _kiem_tra_tin_nhan(tn, loi):
    """Bước 4 (README): kiểm một tin nhắn, ghi mã vào loi.

    Trả `role` nếu tin nhắn là dict có khoá "role", ngược lại trả _KHONG_RO để các kiểm tra
    đọc vai trò (system giữa prompt, CUOI_PROMPT, COMPLETION) bỏ qua tin nhắn này.
    """
    if not isinstance(tn, dict):
        loi.append("SAI_KIEU")              # không xét gì thêm ở tin nhắn này
        return _KHONG_RO
    if "role" not in tn or "content" not in tn:
        loi.append("THIEU_KHOA")            # khoá còn lại (nếu có) vẫn được xét bên dưới
    if "role" in tn and tn["role"] not in VAI_TRO_HOP_LE:
        loi.append("VAI_TRO")
    if "content" in tn:
        if not isinstance(tn["content"], str):
            loi.append("SAI_KIEU")
        elif not tn["content"].strip():
            loi.append("NOI_DUNG_RONG")
    return tn["role"] if "role" in tn else _KHONG_RO


_KHONG_RO = object()       # vai trò không xác định: tin nhắn không phải dict hoặc thiếu "role"


def kiem_tra_mau(mau):
    """Danh sách mã lỗi của một bản ghi prompt-completion hội thoại (rỗng = hợp lệ) [W69].

    Theo đúng quy tắc README mục 3, nhiệm vụ 3 (bước 1–4): một kiểm tra chỉ chạy khi giá trị
    nó đọc có mặt và đúng kiểu; thiếu hoặc sai kiểu thì chỉ ghi THIEU_KHOA/SAI_KIEU và bỏ qua
    các kiểm tra phụ thuộc. Mỗi mã tối đa một lần, theo thứ tự phát hiện.
    """
    if not isinstance(mau, dict):                          # bước 1
        return ["SAI_KIEU"]
    loi = []
    # Bước 2: prompt
    if "prompt" not in mau:
        loi.append("THIEU_KHOA")
    elif not isinstance(mau["prompt"], list):
        loi.append("SAI_KIEU")
    elif not mau["prompt"]:
        loi.append("CUOI_PROMPT")                          # 2a: không có tin nhắn user cuối
    else:
        vai_tro = [_kiem_tra_tin_nhan(tn, loi) for tn in mau["prompt"]]          # 2b
        if any(v is not _KHONG_RO and v == "system" for v in vai_tro[1:]):
            loi.append("VAI_TRO")                          # 2c: system chỉ được đứng đầu
        if vai_tro[-1] is not _KHONG_RO and vai_tro[-1] != "user":
            loi.append("CUOI_PROMPT")                      # 2d
    # Bước 3: completion
    if "completion" not in mau:
        loi.append("THIEU_KHOA")
    elif not isinstance(mau["completion"], list):
        loi.append("SAI_KIEU")
    else:
        vai_tro = [_kiem_tra_tin_nhan(tn, loi) for tn in mau["completion"]]      # 3a
        if len(vai_tro) != 1:
            loi.append("COMPLETION")                       # 3b: phải đúng 1 tin nhắn
        elif vai_tro[0] is not _KHONG_RO and vai_tro[0] != "assistant":
            loi.append("COMPLETION")                       # 3c
    return list(dict.fromkeys(loi))         # bỏ trùng, giữ thứ tự phát hiện


def chuan_hoa_cau_hoi(s):
    """NFC + casefold + gộp khoảng trắng: dùng để phát hiện câu hỏi trùng."""
    return " ".join(unicodedata.normalize("NFC", s).casefold().split())


def doc_jsonl(van_ban):
    """Đọc văn bản JSONL, trả (danh_sach_mau_hop_le, danh_sach_loi).

    danh_sach_loi gồm (số_dòng, [mã lỗi]) theo số dòng vật lý (đếm từ 1, tính cả dòng trống).
    Dòng trống/chỉ khoảng trắng bị bỏ qua. JSON không đọc được: ["JSON_LOI"] [W51].
    Bản ghi hợp lệ có câu user cuối trùng (sau chuẩn hoá) với một bản ghi hợp lệ trước đó: ["TRUNG"].
    """
    hop_le, loi, da_thay = [], [], set()
    for so_dong, dong in enumerate(van_ban.splitlines(), start=1):
        if not dong.strip():
            continue
        try:
            mau = json.loads(dong)
        except json.JSONDecodeError:
            loi.append((so_dong, ["JSON_LOI"]))
            continue
        ma = kiem_tra_mau(mau)
        if ma:
            loi.append((so_dong, ma))
            continue
        khoa = chuan_hoa_cau_hoi(mau["prompt"][-1]["content"])
        if khoa in da_thay:
            loi.append((so_dong, ["TRUNG"]))
            continue
        da_thay.add(khoa)
        hop_le.append(mau)
    return hop_le, loi


def thong_ke(danh_sach_mau, nguong_ngan=20):
    """Thống kê bộ mẫu hợp lệ (độ dài tính bằng ký tự của nội dung câu trả lời)."""
    if not danh_sach_mau:
        raise ValueError("Danh sách mẫu rỗng")
    do_dai = [len(m["completion"][0]["content"]) for m in danh_sach_mau]
    return {
        "so_mau": len(danh_sach_mau),
        "so_co_system": sum(1 for m in danh_sach_mau if m["prompt"][0]["role"] == "system"),
        "so_luot_prompt_tb": float(np.mean([len(m["prompt"]) for m in danh_sach_mau])),
        "ky_tu_completion_tb": float(np.mean(do_dai)),
        "ky_tu_completion_min": int(min(do_dai)),
        "ky_tu_completion_max": int(max(do_dai)),
        "so_completion_ngan": sum(1 for x in do_dai if x < nguong_ngan),
    }


def chia_train_val(danh_sach_mau, ti_le_val=0.1, seed=42):
    """Trộn có seed rồi tách (train, val); n_val = max(1, round(ti_le_val * n)), n_val < n."""
    n = len(danh_sach_mau)
    if not 0 < ti_le_val < 1:
        raise ValueError("ti_le_val phải trong (0, 1)")
    if n < 2:
        raise ValueError("Cần ít nhất 2 mẫu")
    n_val = max(1, round(ti_le_val * n))
    if n_val >= n:
        raise ValueError("Tập train sẽ rỗng")
    hoan_vi = np.random.default_rng(seed).permutation(n)
    val = [danh_sach_mau[i] for i in hoan_vi[:n_val]]
    train = [danh_sach_mau[i] for i in hoan_vi[n_val:]]
    return train, val


# ---------------------------------------------------------------------------
# Nhiệm vụ 4 (mở rộng, tuỳ chọn): chuyển định dạng messages, kiểm tra mẫu ưu tiên DPO
# ---------------------------------------------------------------------------


def tach_messages(mau):
    """{"messages": [...]} -> {"prompt": [...], "completion": [tin nhắn assistant cuối]} [W69].

    Tin nhắn cuối phải là assistant; prompt là mọi tin nhắn trước nó và phải hợp lệ theo
    kiem_tra_mau. Không sửa đầu vào (sao chép từng tin nhắn).
    """
    if not isinstance(mau, dict) or not isinstance(mau.get("messages"), list) or not mau["messages"]:
        raise ValueError("Cần dict có 'messages' là danh sách không rỗng")
    msgs = [dict(tn) if isinstance(tn, dict) else tn for tn in mau["messages"]]
    ket_qua = {"prompt": msgs[:-1], "completion": msgs[-1:]}
    ma = kiem_tra_mau(ket_qua)
    if ma:
        raise ValueError(f"Không chuyển được: {ma}")
    return ket_qua


def kiem_tra_mau_uu_tien(mau):
    """Mã lỗi của một mẫu ưu tiên hội thoại prompt/chosen/rejected (rỗng = hợp lệ) [W70].

    prompt và chosen dùng lại luật của kiem_tra_mau (chosen đóng vai completion), tương tự rejected;
    thêm mã GIONG_NHAU nếu nội dung chosen và rejected giống nhau sau chuẩn hoá.
    """
    if not isinstance(mau, dict):
        return ["SAI_KIEU"]
    loi = []
    for khoa in ("prompt", "chosen", "rejected"):
        if khoa not in mau:
            loi.append("THIEU_KHOA")
    if loi:
        return loi
    for khoa in ("chosen", "rejected"):
        loi += kiem_tra_mau({"prompt": mau["prompt"], "completion": mau[khoa]})
    loi = list(dict.fromkeys(loi))
    if not loi and (chuan_hoa_cau_hoi(mau["chosen"][0]["content"])
                    == chuan_hoa_cau_hoi(mau["rejected"][0]["content"])):
        loi.append("GIONG_NHAU")
    return loi
