"""LAB-10 — LLM cục bộ, đánh đổi API – cục bộ – fine-tune và lớp gọi LLM (LỜI GIẢI THAM KHẢO).

Không phát cho sinh viên. Mọi hàm là Python thuần (thư viện chuẩn + httpx), chạy được không cần GPU,
không cần LM Studio, không cần mạng: lớp LMStudioClient nhận một httpx.Client do bên ngoài truyền vào,
nên khi kiểm thử có thể thay mạng bằng httpx.MockTransport.

Cải biên từ bài giảng tuần 10: công thức kích thước tệp và KV cache (mục 3.2–3.3, Ví dụ 1–2),
chỉ số tốc độ (mục 3.4, Ví dụ 3), công thức chi phí và điểm có trọng số (mục 3.5, Ví dụ 4, 6),
hàm gọi LM Studio (Ví dụ 5, tệp lmstudio_backend.py) được tách thành tao_payload/doc_phan_hoi/LMStudioClient.
"""
from __future__ import annotations

import math
import statistics
from collections.abc import Mapping

import httpx

LMSTUDIO_BASE_URL = "http://localhost:1234/v1"  # cổng 1234 như ví dụ trong tài liệu LM Studio
GB = 1e9  # quy ước của bài: 1 GB = 10^9 byte (trang tệp của Hugging Face hiển thị theo GB)


class LLMKhongSanSang(Exception):
    """Máy chủ LLM (LM Studio, API, ...) không phản hồi hoặc trả dữ liệu không dùng được."""


def _so_duong(x, ten):
    """Kiểm tra x là số thực hữu hạn > 0 (bool không được tính là số)."""
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or x <= 0:
        raise ValueError(f"{ten} phải là số dương, nhận {x!r}")


def _so_khong_am(x, ten):
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or x < 0:
        raise ValueError(f"{ten} phải là số không âm, nhận {x!r}")


def _nguyen_duong(x, ten):
    if isinstance(x, bool) or not isinstance(x, int) or x < 1:
        raise ValueError(f"{ten} phải là số nguyên >= 1, nhận {x!r}")


# ---------------------------------------------------------------------------
# Nhiệm vụ 1 — Bộ nhớ: kích thước tệp GGUF, KV cache, chọn kiểu lượng tử hoá
# ---------------------------------------------------------------------------

def kich_thuoc_tep_gb(so_tham_so, bit_moi_trong_so):
    """M ≈ N · b / 8 byte, đổi ra GB (10^9 byte). Bài giảng tuần 10, mục 3.2."""
    _so_duong(so_tham_so, "so_tham_so")
    _so_duong(bit_moi_trong_so, "bit_moi_trong_so")
    return so_tham_so * bit_moi_trong_so / 8 / GB


def bit_hieu_dung(kich_thuoc_gb, so_tham_so):
    """Suy ngược bit/trọng số hiệu dụng: b_hd = 8 · M / N (M tính bằng byte)."""
    _so_duong(kich_thuoc_gb, "kich_thuoc_gb")
    _so_duong(so_tham_so, "so_tham_so")
    return 8 * kich_thuoc_gb * GB / so_tham_so


def kv_cache_byte(n_ctx, so_lop, so_head_kv, head_dim, byte_moi_gia_tri=2):
    """M_KV = 2 · n_ctx · L · n_kv · d_head · b_KV (hệ số 2 ứng với K và V). Mục 3.3."""
    for x, ten in ((n_ctx, "n_ctx"), (so_lop, "so_lop"), (so_head_kv, "so_head_kv"), (head_dim, "head_dim")):
        _nguyen_duong(x, ten)
    _so_duong(byte_moi_gia_tri, "byte_moi_gia_tri")
    return 2 * n_ctx * so_lop * so_head_kv * head_dim * byte_moi_gia_tri


def kv_cache_tu_config(config, n_ctx, byte_moi_gia_tri=2):
    """KV cache từ config.json: L = num_hidden_layers, n_kv = num_key_value_heads,
    d_head = hidden_size / num_attention_heads (số head Q, không phải số head K/V)."""
    can = ("num_hidden_layers", "num_attention_heads", "num_key_value_heads", "hidden_size")
    if not isinstance(config, Mapping):
        raise ValueError("config phải là dict")
    thieu = [k for k in can if k not in config]
    if thieu:
        raise ValueError(f"config thiếu khoá {thieu}")
    for k in can:
        _nguyen_duong(config[k], k)
    if config["hidden_size"] % config["num_attention_heads"]:
        raise ValueError("hidden_size không chia hết cho num_attention_heads")
    head_dim = config["hidden_size"] // config["num_attention_heads"]
    return kv_cache_byte(n_ctx, config["num_hidden_layers"], config["num_key_value_heads"], head_dim,
                         byte_moi_gia_tri)


def chon_cau_hinh(tep_gb, kv_byte, bo_nho_gb, dem_gb=0.0):
    """Các kiểu lượng tử hoá vừa bộ nhớ: tệp + KV cache + bộ đệm <= bo_nho_gb.
    Trả danh sách tên, sắp theo kích thước tệp giảm dần (đồng hạng: theo tên)."""
    if not isinstance(tep_gb, Mapping) or not tep_gb:
        raise ValueError("tep_gb phải là dict không rỗng {kiểu: GB}")
    _so_khong_am(kv_byte, "kv_byte")
    _so_duong(bo_nho_gb, "bo_nho_gb")
    _so_khong_am(dem_gb, "dem_gb")
    for k, v in tep_gb.items():
        _so_duong(v, f"kích thước tệp {k}")
    vua = [k for k, v in tep_gb.items() if v + kv_byte / GB + dem_gb <= bo_nho_gb + 1e-9]
    return sorted(vua, key=lambda k: (-tep_gb[k], k))


# ---------------------------------------------------------------------------
# Nhiệm vụ 2 — Tốc độ, chi phí, điểm hoà vốn, điểm có trọng số
# ---------------------------------------------------------------------------

def chi_so_toc_do(completion_tokens, time_to_first_token, generation_time, dau_cuoi_s=None):
    """Tốc độ sinh = n_out / t_sinh; thời gian xong = TTFT + t_sinh (hoặc đồng hồ client nếu có);
    thông lượng đầu–cuối = n_out / thời gian xong. Định nghĩa của học phần, mục 3.4."""
    if isinstance(completion_tokens, bool) or not isinstance(completion_tokens, int) or completion_tokens < 0:
        raise ValueError("completion_tokens phải là số nguyên >= 0")
    _so_khong_am(time_to_first_token, "time_to_first_token")
    _so_duong(generation_time, "generation_time")
    if dau_cuoi_s is None:
        xong = time_to_first_token + generation_time
    else:
        _so_duong(dau_cuoi_s, "dau_cuoi_s")
        xong = dau_cuoi_s
    return {
        "toc_do_sinh": completion_tokens / generation_time,
        "thoi_gian_xong": xong,
        "thong_luong_dau_cuoi": completion_tokens / xong,
    }


def trung_vi_lan_do(cac_lan, bo_lan_dau=True):
    """Trung vị TTFT và trung vị tốc độ sinh (tính từng lần rồi lấy trung vị), bỏ lần khởi động."""
    ds = list(cac_lan)
    if bo_lan_dau:
        ds = ds[1:]
    if not ds:
        raise ValueError("không còn lần đo nào để tính")
    ttft, toc_do = [], []
    for lan in ds:
        cs = chi_so_toc_do(lan["completion_tokens"], lan["time_to_first_token"], lan["generation_time"])
        ttft.append(lan["time_to_first_token"])
        toc_do.append(cs["toc_do_sinh"])
    return {"ttft": statistics.median(ttft), "toc_do_sinh": statistics.median(toc_do), "so_lan": len(ds)}


def chi_phi_api_usd(tok_vao, tok_ra, gia_vao, gia_ra):
    """C_API = (T_vào · p_vào + T_ra · p_ra) / 10^6, giá tính trên 1 triệu token. Mục 3.5."""
    for x, ten in ((tok_vao, "tok_vao"), (tok_ra, "tok_ra"), (gia_vao, "gia_vao"), (gia_ra, "gia_ra")):
        _so_khong_am(x, ten)
    return (tok_vao * gia_vao + tok_ra * gia_ra) / 1e6


def chi_phi_cuc_bo_thang(gia_may, so_thang_khau_hao, cong_suat_kw, gio_moi_ngay, ngay_moi_thang, gia_dien,
                         chi_phi_van_hanh=0.0):
    """C_cb = G_máy / n_kh + P · h · d · g_điện + C_vh (cùng một đơn vị tiền). Mục 3.5."""
    _so_duong(so_thang_khau_hao, "so_thang_khau_hao")
    for x, ten in ((gia_may, "gia_may"), (cong_suat_kw, "cong_suat_kw"), (gio_moi_ngay, "gio_moi_ngay"),
                   (ngay_moi_thang, "ngay_moi_thang"), (gia_dien, "gia_dien"),
                   (chi_phi_van_hanh, "chi_phi_van_hanh")):
        _so_khong_am(x, ten)
    if gio_moi_ngay > 24:
        raise ValueError("gio_moi_ngay không vượt 24")
    return gia_may / so_thang_khau_hao + cong_suat_kw * gio_moi_ngay * ngay_moi_thang * gia_dien + chi_phi_van_hanh


def diem_hoa_von(chi_phi_co_dinh_thang, chi_phi_moi_yeu_cau):
    """Q* = C_cb / c_yc: số yêu cầu mỗi tháng mà hai phương án tốn ngang nhau."""
    _so_khong_am(chi_phi_co_dinh_thang, "chi_phi_co_dinh_thang")
    _so_duong(chi_phi_moi_yeu_cau, "chi_phi_moi_yeu_cau")
    return chi_phi_co_dinh_thang / chi_phi_moi_yeu_cau


def diem_co_trong_so(trong_so, diem, loai=()):
    """S_j = Σ w_i · s_ij, Σ w_i = 1, s_ij nguyên 1..5. Phương án trong `loai` (bị ràng buộc cứng loại)
    bị bỏ TRƯỚC khi xếp hạng. Trả [(phương_án, S)] sắp S giảm dần, đồng điểm theo tên."""
    if not isinstance(trong_so, Mapping) or not trong_so:
        raise ValueError("trong_so phải là dict không rỗng")
    for k, w in trong_so.items():
        _so_khong_am(w, f"trọng số {k}")
    if abs(sum(trong_so.values()) - 1) > 1e-6:
        raise ValueError(f"tổng trọng số phải bằng 1 (đang {sum(trong_so.values())})")
    if not isinstance(diem, Mapping) or not diem:
        raise ValueError("diem phải là dict không rỗng")
    loai = set(loai)
    la = loai - set(diem)
    if la:
        raise ValueError(f"phương án cần loại không có trong bảng điểm: {sorted(la)}")
    truc = set(trong_so)
    for pa, d in diem.items():
        if set(d) != truc:
            raise ValueError(f"phương án {pa} phải có điểm đúng các trục {sorted(truc)}")
        for t, s in d.items():
            if isinstance(s, bool) or not isinstance(s, int) or not 1 <= s <= 5:
                raise ValueError(f"điểm {pa}/{t} phải là số nguyên 1..5, nhận {s!r}")
    kq = [(pa, sum(trong_so[t] * d[t] for t in truc)) for pa, d in diem.items() if pa not in loai]
    return sorted(kq, key=lambda x: (-round(x[1], 9), x[0]))


# ---------------------------------------------------------------------------
# Nhiệm vụ 3 — Payload /v1/chat/completions, đọc phản hồi, lớp client LM Studio
# ---------------------------------------------------------------------------

def tao_payload(model, cau_hoi, max_tokens=256, temperature=0.2, he_thong=None):
    """Thân yêu cầu cho endpoint tương thích OpenAI POST /v1/chat/completions của LM Studio."""
    if not isinstance(model, str) or not model.strip():
        raise ValueError("model phải là chuỗi không rỗng")
    if not isinstance(cau_hoi, str) or not cau_hoi.strip():
        raise ValueError("cau_hoi phải là chuỗi không rỗng")
    _nguyen_duong(max_tokens, "max_tokens")
    if isinstance(temperature, bool) or not isinstance(temperature, (int, float)) or not 0 <= temperature <= 2:
        raise ValueError("temperature phải trong [0; 2]")
    messages = []
    if he_thong:
        messages.append({"role": "system", "content": he_thong})
    messages.append({"role": "user", "content": cau_hoi})
    return {"model": model, "messages": messages, "max_tokens": max_tokens,
            "temperature": temperature, "stream": False}


def doc_phan_hoi(d):
    """Lấy {text, completion_tokens, model} từ JSON phản hồi; sai cấu trúc thì ValueError."""
    try:
        text = d["choices"][0]["message"]["content"]
        n_out = d["usage"]["completion_tokens"]
        model = d["model"]
    except (KeyError, IndexError, TypeError) as e:
        raise ValueError(f"phản hồi sai cấu trúc: {type(e).__name__}") from None
    if not isinstance(text, str):
        raise ValueError("choices[0].message.content phải là chuỗi")
    if isinstance(n_out, bool) or not isinstance(n_out, int) or n_out < 0:
        raise ValueError("usage.completion_tokens phải là số nguyên >= 0")
    if not isinstance(model, str):
        raise ValueError("model phải là chuỗi")
    return {"text": text, "completion_tokens": n_out, "model": model}


class LMStudioClient:
    """Lớp gọi LLM qua LM Studio. Giao diện chung của mọi backend: goi(cau_hoi, max_tokens, temperature) -> dict."""

    def __init__(self, model="qwen-lab", base_url=LMSTUDIO_BASE_URL, http_client=None, timeout=120.0):
        self.model = model
        self.base_url = base_url.rstrip("/")            # chấp nhận cả ".../v1" và ".../v1/"
        self.http = http_client if http_client is not None else httpx.Client(timeout=timeout)

    def goi(self, cau_hoi, max_tokens=256, temperature=0.2):
        payload = tao_payload(self.model, cau_hoi, max_tokens, temperature)
        try:
            r = self.http.post(f"{self.base_url}/chat/completions", json=payload)
            r.raise_for_status()                         # 4xx/5xx -> httpx.HTTPStatusError
            d = r.json()
        except httpx.HTTPError as e:                      # ConnectError, timeout, mã lỗi HTTP
            raise LLMKhongSanSang(f"LM Studio lỗi: {type(e).__name__}") from None
        except ValueError:                                # thân phản hồi không phải JSON
            raise LLMKhongSanSang("LM Studio trả dữ liệu không phải JSON") from None
        try:
            return doc_phan_hoi(d)
        except ValueError as e:
            raise LLMKhongSanSang(str(e)) from None


# ---------------------------------------------------------------------------
# Nhiệm vụ 5 (tuỳ chọn) — backend giả lập, chọn backend, kiểm tra khối stats
# ---------------------------------------------------------------------------

class LLMGiaLap:
    """Stub xác định, không gọi mạng (như llm_gia_lap của Ví dụ 5)."""

    model = "stub-0"

    def goi(self, cau_hoi, max_tokens=256, temperature=0.2):
        if "sập" in cau_hoi.lower():                      # giả lập máy chủ LLM không phản hồi
            raise LLMKhongSanSang("giả lập: không kết nối được máy chủ LLM")
        van_ban = f"[giả lập] Đã nhận câu hỏi dài {len(cau_hoi)} ký tự."
        return {"text": van_ban, "completion_tokens": min(len(van_ban.split()), max_tokens), "model": self.model}


def chon_backend(env):
    """Chọn backend theo biến môi trường LLM_BACKEND (gia_lap | lmstudio), mặc định gia_lap."""
    ten = str(env.get("LLM_BACKEND", "gia_lap")).strip().lower()
    if ten == "gia_lap":
        return LLMGiaLap()
    if ten == "lmstudio":
        return LMStudioClient(model=env.get("LMSTUDIO_MODEL", "qwen-lab"),
                              base_url=env.get("LMSTUDIO_URL", LMSTUDIO_BASE_URL))
    raise ValueError(f"LLM_BACKEND không hợp lệ: {ten!r}")


def chi_so_tu_stats(phan_hoi, sai_so_tuong_doi=0.01):
    """Từ phản hồi REST API v0 của LM Studio (usage + stats): tự tính tốc độ sinh và so với tokens_per_second."""
    try:
        n_out = phan_hoi["usage"]["completion_tokens"]
        s = phan_hoi["stats"]
        t_sinh, ttft, tps = s["generation_time"], s["time_to_first_token"], s["tokens_per_second"]
    except (KeyError, TypeError):
        raise ValueError("phản hồi thiếu usage/stats (có phải /api/v0/... không?)") from None
    cs = chi_so_toc_do(n_out, ttft, t_sinh)
    _so_duong(tps, "tokens_per_second")
    v = cs["toc_do_sinh"]
    return {"toc_do_sinh": v, "ttft": ttft, "tps_bao_cao": tps, "khop_tps": abs(v - tps) / tps <= sai_so_tuong_doi}
