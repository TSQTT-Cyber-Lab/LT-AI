"""LAB-10 — LLM cục bộ, đánh đổi API – cục bộ – fine-tune và lớp gọi LLM (KHUNG MÃ CHO SINH VIÊN).

Bạn sửa file này: thay mỗi `raise NotImplementedError` bằng mã của bạn. Giữ nguyên tên hàm, chữ ký,
hằng số, lớp ngoại lệ và hàm __init__ của LMStudioClient. Chỉ dùng thư viện chuẩn và httpx.

Quy ước chung:
- 1 GB = 10^9 byte (hằng GB).
- Tham số sai (số âm, bằng 0 khi phải dương, thiếu khoá, kiểu sai) -> ném ValueError.
- Không sửa dữ liệu đầu vào (dict, list) của người gọi.
- Ba hàm trợ giúp _so_duong, _so_khong_am, _nguyen_duong cho sẵn, dùng được.
"""
from __future__ import annotations

import math
import statistics
from collections.abc import Mapping

import httpx

LMSTUDIO_BASE_URL = "http://localhost:1234/v1"  # cổng 1234 như ví dụ trong tài liệu LM Studio
GB = 1e9  # quy ước của bài: 1 GB = 10^9 byte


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
    """Kích thước tệp (GB) từ số tham số và số bit mỗi trọng số. Bài giảng tuần 10, mục 3.2."""
    # TODO
    raise NotImplementedError


def bit_hieu_dung(kich_thuoc_gb, so_tham_so):
    """Suy ngược bit/trọng số hiệu dụng từ kích thước tệp thật (GB) và số tham số."""
    # TODO
    raise NotImplementedError


def kv_cache_byte(n_ctx, so_lop, so_head_kv, head_dim, byte_moi_gia_tri=2):
    """Bộ nhớ KV cache (byte). n_ctx, so_lop, so_head_kv, head_dim là số nguyên >= 1. Mục 3.3."""
    # TODO
    raise NotImplementedError


def kv_cache_tu_config(config, n_ctx, byte_moi_gia_tri=2):
    """KV cache (byte) từ dict đọc ở config.json (khoá num_hidden_layers, num_attention_heads,
    num_key_value_heads, hidden_size). Dùng lại kv_cache_byte."""
    # TODO: kiểm tra đủ khoá; hidden_size phải chia hết cho số head Q
    raise NotImplementedError


def chon_cau_hinh(tep_gb, kv_byte, bo_nho_gb, dem_gb=0.0):
    """Tên các kiểu lượng tử hoá có tệp + KV cache + bộ đệm <= bo_nho_gb,
    sắp theo kích thước tệp giảm dần (đồng hạng: theo tên)."""
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Nhiệm vụ 2 — Tốc độ, chi phí, điểm hoà vốn, điểm có trọng số
# ---------------------------------------------------------------------------

def chi_so_toc_do(completion_tokens, time_to_first_token, generation_time, dau_cuoi_s=None):
    """Trả dict {"toc_do_sinh", "thoi_gian_xong", "thong_luong_dau_cuoi"} theo định nghĩa mục 3.4."""
    # TODO
    raise NotImplementedError


def trung_vi_lan_do(cac_lan, bo_lan_dau=True):
    """Trả dict {"ttft", "toc_do_sinh", "so_lan"}: trung vị qua các lần đo (bỏ lần khởi động nếu bo_lan_dau)."""
    # TODO: tính tốc độ sinh TỪNG lần rồi mới lấy trung vị
    raise NotImplementedError


def chi_phi_api_usd(tok_vao, tok_ra, gia_vao, gia_ra):
    """Chi phí API; giá tính trên 1 triệu token. Mục 3.5."""
    # TODO
    raise NotImplementedError


def chi_phi_cuc_bo_thang(gia_may, so_thang_khau_hao, cong_suat_kw, gio_moi_ngay, ngay_moi_thang, gia_dien,
                         chi_phi_van_hanh=0.0):
    """Chi phí cố định mỗi tháng của máy cục bộ (cùng đơn vị tiền với các tham số). Mục 3.5."""
    # TODO
    raise NotImplementedError


def diem_hoa_von(chi_phi_co_dinh_thang, chi_phi_moi_yeu_cau):
    """Số yêu cầu mỗi tháng mà chi phí API bằng chi phí cố định của máy cục bộ."""
    # TODO
    raise NotImplementedError


def diem_co_trong_so(trong_so, diem, loai=()):
    """Trả [(phương_án, S)] sắp S giảm dần (đồng điểm theo tên), sau khi bỏ các phương án trong `loai`."""
    # TODO: kiểm tra tổng trọng số, đủ trục, điểm nguyên 1..5, tên trong `loai` phải có trong bảng điểm
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Nhiệm vụ 3 — Payload /v1/chat/completions, đọc phản hồi, lớp client LM Studio
# ---------------------------------------------------------------------------

def tao_payload(model, cau_hoi, max_tokens=256, temperature=0.2, he_thong=None):
    """Thân yêu cầu cho POST /v1/chat/completions (xem README, nhiệm vụ 3)."""
    # TODO
    raise NotImplementedError


def doc_phan_hoi(d):
    """Trả {"text", "completion_tokens", "model"} từ JSON phản hồi; sai cấu trúc -> ValueError."""
    # TODO
    raise NotImplementedError


class LMStudioClient:
    """Lớp gọi LLM qua LM Studio. Giao diện chung của mọi backend: goi(cau_hoi, max_tokens, temperature) -> dict."""

    def __init__(self, model="qwen-lab", base_url=LMSTUDIO_BASE_URL, http_client=None, timeout=120.0):
        self.model = model
        self.base_url = base_url.rstrip("/")            # chấp nhận cả ".../v1" và ".../v1/"
        self.http = http_client if http_client is not None else httpx.Client(timeout=timeout)

    def goi(self, cau_hoi, max_tokens=256, temperature=0.2):
        # TODO: POST {base_url}/chat/completions bằng self.http; mọi lỗi mạng, mã lỗi HTTP,
        #       thân không phải JSON hoặc sai cấu trúc -> ném LLMKhongSanSang
        raise NotImplementedError


# ---------------------------------------------------------------------------
# Nhiệm vụ 5 (tuỳ chọn) — backend giả lập, chọn backend, kiểm tra khối stats
# ---------------------------------------------------------------------------

class LLMGiaLap:
    """Stub xác định, không gọi mạng."""

    model = "stub-0"

    def goi(self, cau_hoi, max_tokens=256, temperature=0.2):
        # TODO (tuỳ chọn)
        raise NotImplementedError


def chon_backend(env):
    """Chọn backend theo env["LLM_BACKEND"] (gia_lap | lmstudio), mặc định gia_lap."""
    # TODO (tuỳ chọn)
    raise NotImplementedError


def chi_so_tu_stats(phan_hoi, sai_so_tuong_doi=0.01):
    """Từ phản hồi REST API v0 của LM Studio: tự tính tốc độ sinh và so với tokens_per_second."""
    # TODO (tuỳ chọn)
    raise NotImplementedError
