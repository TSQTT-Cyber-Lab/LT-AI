"""LAB-09 — Tinh chỉnh LLM trên giấy: đếm tham số LoRA, bộ nhớ 4-bit, loss DPO, dữ liệu chỉ dẫn
(KHUNG CHO SINH VIÊN).

Yêu cầu: chỉ dùng NumPy và thư viện chuẩn; không cần PyTorch, GPU hay mạng.
Giữ nguyên tên hàm và chữ ký. Các hàm còn `raise NotImplementedError` là phần bạn cần
hoàn thiện (README mục 3). Khi chạy pytest trên khung này, các test sẽ FAIL cho đến khi
bạn hoàn thiện hàm.

Được phép tham khảo và cải biên mã của bài giảng tuần 9 (hàm `so_tham_so_lora` ở Ví dụ 2,
hàm `gb` ở Ví dụ 3, hàm `dpo` ở Ví dụ 4, hàm `kiem_tra` ở Ví dụ 5); ghi rõ phần cải biên
trong chú thích.
"""
import json
import math
import unicodedata

import numpy as np

# Bảy lớp tuyến tính trong một khối Transformer kiểu Llama/Qwen.
CAC_LOP = ("q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj")
VAI_TRO_HOP_LE = ("system", "user", "assistant")


# ---------------------------------------------------------------------------
# Nhiệm vụ 1 (cơ bản): kích thước lớp, tham số LoRA, tổng tham số, hệ số co giãn
# ---------------------------------------------------------------------------


def kich_thuoc_lop(config):
    """Trả dict {tên lớp: (d_in, d_out)} cho 7 lớp trong CAC_LOP.

    - head_dim = config["head_dim"] nếu có, ngược lại hidden_size / num_attention_heads.
    - k_proj, v_proj: d_out = num_key_value_heads * head_dim (GQA).
    - Thiếu khoá, kích thước không dương, không chia hết: ValueError.
    """
    # TODO: hoàn thiện kich_thuoc_lop
    raise NotImplementedError("TODO: kich_thuoc_lop")


def so_tham_so_lora(config, r, target_modules):
    """Số tham số huấn luyện của LoRA: num_hidden_layers * tổng r * (d_in + d_out) trên các lớp đích.

    - r: số nguyên >= 1 (bool không hợp lệ), sai thì ValueError.
    - target_modules: danh sách tên trong CAC_LOP (không rỗng, không trùng) hoặc chuỗi "all-linear".
    """
    # TODO: hoàn thiện so_tham_so_lora
    raise NotImplementedError("TODO: so_tham_so_lora")


def tong_tham_so_mo_hinh(config, qkv_bias=True):
    """Tổng tham số mô hình gốc theo giả định của Ví dụ 2 bài giảng (README mục 3, nhiệm vụ 1)."""
    # TODO: hoàn thiện tong_tham_so_mo_hinh
    raise NotImplementedError("TODO: tong_tham_so_mo_hinh")


def he_so_lora(r, lora_alpha, use_rslora=False):
    """lora_alpha / r, hoặc lora_alpha / sqrt(r) khi use_rslora=True. r, lora_alpha <= 0: ValueError."""
    # TODO: hoàn thiện he_so_lora
    raise NotImplementedError("TODO: he_so_lora")


# ---------------------------------------------------------------------------
# Nhiệm vụ 2 (vận dụng): LoRA trên ma trận, bộ nhớ trọng số, chỉ số DPO
# ---------------------------------------------------------------------------


def lora_forward(x, W0, B, A, lora_alpha):
    """h = W0 x + (lora_alpha / r) * B (A x), r = số cột của B. Không sửa đầu vào.

    Kích thước: W0 (d x k), B (d x r), A (r x k), x có k phần tử; sai thì ValueError.
    """
    # TODO: hoàn thiện lora_forward
    raise NotImplementedError("TODO: lora_forward")


def gop_lora(W0, B, A, lora_alpha):
    """Ma trận gộp W = W0 + (lora_alpha / r) * B A (mảng mới). Kiểm tra kích thước như lora_forward."""
    # TODO: hoàn thiện gop_lora
    raise NotImplementedError("TODO: gop_lora")


def bo_nho_trong_so_gb(so_tham_so, che_do, so_tham_so_16bit=0):
    """Ước lượng bộ nhớ TRỌNG SỐ (GB, 1 GB = 1e9 byte).

    che_do: "bf16", "fp16", "4bit", "4bit+hs", "4bit+dq" (số bit/tham số ở README).
    so_tham_so_16bit tham số được giữ ở 16-bit, phần còn lại theo che_do.
    """
    # TODO: hoàn thiện bo_nho_trong_so_gb
    raise NotImplementedError("TODO: bo_nho_trong_so_gb")


def dpo_metrics(policy_chosen, policy_rejected, ref_chosen, ref_rejected, beta=0.1):
    """Trả dict {"loss", "rewards/chosen", "rewards/rejected", "rewards/margins", "rewards/accuracies"}
    (trung bình trên lô). Đầu vào là số thực hoặc dãy cùng độ dài, không rỗng; beta > 0.
    Tính loss ổn định số (gợi ý: np.logaddexp).
    """
    # TODO: hoàn thiện dpo_metrics
    raise NotImplementedError("TODO: dpo_metrics")


# ---------------------------------------------------------------------------
# Nhiệm vụ 3 (vận dụng): kiểm tra, thống kê và chia bộ dữ liệu chỉ dẫn
# ---------------------------------------------------------------------------


def kiem_tra_mau(mau):
    """Danh sách mã lỗi của một bản ghi prompt-completion hội thoại (rỗng = hợp lệ).

    Mã: SAI_KIEU, THIEU_KHOA, VAI_TRO, NOI_DUNG_RONG, CUOI_PROMPT, COMPLETION (README mục 3).
    Mỗi mã xuất hiện tối đa một lần. Không sửa đầu vào; khoá thừa được bỏ qua.

    Nguyên tắc: một kiểm tra chỉ chạy khi giá trị nó đọc CÓ MẶT và ĐÚNG KIỂU; nếu thiếu hoặc
    sai kiểu thì chỉ ghi THIEU_KHOA / SAI_KIEU và bỏ qua các kiểm tra phụ thuộc vào giá trị đó.
      1. Bản ghi không phải dict -> trả đúng ["SAI_KIEU"], dừng.
      2. prompt: thiếu -> THIEU_KHOA; không phải list -> SAI_KIEU (hai trường hợp này KHÔNG xét
         CUOI_PROMPT). List rỗng -> CUOI_PROMPT. Ngược lại: (b) kiểm từng tin nhắn theo bước 4;
         (c) tin nhắn từ vị trí thứ 2 có role "system" -> VAI_TRO; (d) tin nhắn cuối có khoá
         "role" mà role != "user" -> CUOI_PROMPT (tin nhắn cuối không phải dict hoặc thiếu "role":
         không xét).
      3. completion: thiếu -> THIEU_KHOA; không phải list -> SAI_KIEU (hai trường hợp này KHÔNG
         xét COMPLETION). Ngược lại: (a) kiểm từng tin nhắn theo bước 4; (b) số tin nhắn khác 1
         (kể cả list rỗng) -> COMPLETION; (c) đúng 1 tin nhắn, có khoá "role" mà role !=
         "assistant" -> COMPLETION (không phải dict hoặc thiếu "role": không xét).
      4. Một tin nhắn: không phải dict -> SAI_KIEU, không xét gì thêm. Là dict: thiếu "role"
         và/hoặc "content" -> THIEU_KHOA; có "role" ngoài system/user/assistant -> VAI_TRO;
         có "content" không phải chuỗi -> SAI_KIEU; "content" là chuỗi rỗng/khoảng trắng ->
         NOI_DUNG_RONG. Khoá nào có mặt thì vẫn được xét dù khoá kia thiếu.
    Thứ tự mã trong danh sách không được chấm (test so theo tập). Ví dụ biên: bảng README.
    """
    # TODO: hoàn thiện kiem_tra_mau
    raise NotImplementedError("TODO: kiem_tra_mau")


def chuan_hoa_cau_hoi(s):
    """NFC + casefold + gộp khoảng trắng: dùng để phát hiện câu hỏi trùng (ĐÃ CÀI SẴN)."""
    return " ".join(unicodedata.normalize("NFC", s).casefold().split())


def doc_jsonl(van_ban):
    """Đọc văn bản JSONL, trả (danh_sach_mau_hop_le, danh_sach_loi).

    danh_sach_loi: [(số_dòng, [mã lỗi]), ...], số dòng vật lý đếm từ 1 (tính cả dòng trống).
    Dòng trống bỏ qua; JSON không đọc được -> ["JSON_LOI"]; bản ghi lỗi -> mã của kiem_tra_mau;
    bản ghi hợp lệ có câu user cuối trùng (chuan_hoa_cau_hoi) với bản ghi hợp lệ trước -> ["TRUNG"].
    """
    # TODO: hoàn thiện doc_jsonl
    raise NotImplementedError("TODO: doc_jsonl")


def thong_ke(danh_sach_mau, nguong_ngan=20):
    """Dict: so_mau, so_co_system, so_luot_prompt_tb, ky_tu_completion_tb, ky_tu_completion_min,
    ky_tu_completion_max, so_completion_ngan (độ dài < nguong_ngan ký tự). Danh sách rỗng: ValueError.
    """
    # TODO: hoàn thiện thong_ke
    raise NotImplementedError("TODO: thong_ke")


def chia_train_val(danh_sach_mau, ti_le_val=0.1, seed=42):
    """Trộn bằng np.random.default_rng(seed) rồi tách (train, val).

    n_val = max(1, round(ti_le_val * n)); cần 0 < ti_le_val < 1, n >= 2, n_val < n (sai: ValueError).
    Không sửa danh sách gốc.
    """
    # TODO: hoàn thiện chia_train_val
    raise NotImplementedError("TODO: chia_train_val")


# ---------------------------------------------------------------------------
# Nhiệm vụ 4 (mở rộng, tuỳ chọn)
# ---------------------------------------------------------------------------


def tach_messages(mau):
    """{"messages": [...]} -> {"prompt": [...], "completion": [tin nhắn assistant cuối]}.

    Kết quả phải qua kiem_tra_mau, nếu không ném ValueError. Không sửa đầu vào.
    """
    # TODO (tuỳ chọn): hoàn thiện tach_messages
    raise NotImplementedError("TODO: tach_messages")


def kiem_tra_mau_uu_tien(mau):
    """Mã lỗi của mẫu ưu tiên prompt/chosen/rejected (rỗng = hợp lệ); thêm GIONG_NHAU khi
    nội dung chosen và rejected giống nhau sau chuan_hoa_cau_hoi.
    """
    # TODO (tuỳ chọn): hoàn thiện kiem_tra_mau_uu_tien
    raise NotImplementedError("TODO: kiem_tra_mau_uu_tien")
