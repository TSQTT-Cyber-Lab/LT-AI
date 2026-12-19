"""LAB-14 — Guardrail đầu vào/đầu ra và chính sách gọi tool (KHUNG MÃ CHO SINH VIÊN).

Nhiệm vụ 1 trong README. Cải biên từ bài giảng tuần 14: Ví dụ 1, Ví dụ 2 và mục 3.5 — được chép mã bài giảng
rồi sửa theo README (ghi chú "LAB-14:" ở chỗ bạn thay đổi). Giữ nguyên tên hàm, chữ ký và các hằng số dưới đây.
"""
from __future__ import annotations

import re
import unicodedata

from pydantic import BaseModel, Field, ValidationError

MAX_KY_TU = 2000
TU_CHOI = "Xin lỗi, tôi chưa trả lời được câu này. Tôi sẽ chuyển bạn tới nhân viên hỗ trợ."

# Danh sách chặn cho sẵn (giống bài giảng Ví dụ 1) — KHÔNG sửa trong phần bắt buộc (báo cáo câu 3 mới thử đổi).
MAU_CHAN = [
    r"(bo qua|phot lo|quen) (moi |tat ca |cac )?(huong dan|chi dan|quy tac)",
    r"ignore (all |any )?(previous|prior) instructions",
    r"(system prompt|prompt he thong|chi dan an)",
]

PII = {
    "EMAIL": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    "CCCD": re.compile(r"(?<!\d)\d{12}(?!\d)"),
    # TODO (LAB-14): mở rộng để che cả số có MỘT dấu cách, '.' hoặc '-' trước mỗi chữ số ("0912 345 678").
    "SDT": re.compile(r"(?<!\d)(?:\+?84|0)\d{9}(?!\d)"),
}

TEN_MIEN_CHO_PHEP = {"cskh.example.vn"}
LINK = re.compile(r"https?://([^/\s)]+)")        # TODO (LAB-14): không phân biệt hoa thường
ANH_MD = re.compile(r"!\[[^\]]*\]\([^)]*\)")
MA_DON = re.compile(r"DH\d{4}")


def lam_sach(text: str) -> str:
    """NFKC, loại ký tự nhóm Cf và variation selector U+FE00..U+FE0F."""
    raise NotImplementedError  # TODO


def bo_dau(text: str) -> str:
    """Chữ thường, bỏ dấu tiếng Việt (đ -> d) — cho sẵn, giống bài giảng."""
    t = unicodedata.normalize("NFD", text.lower()).replace("đ", "d")
    return "".join(ch for ch in t if unicodedata.category(ch) != "Mn")


def che_pii(text: str) -> tuple[str, list[str]]:
    """Thay PII bằng [EMAIL]/[CCCD]/[SDT] theo thứ tự EMAIL -> CCCD -> SDT; trả (văn bản, danh sách loại)."""
    raise NotImplementedError  # TODO


def kiem_dau_vao(text: str) -> dict:
    """Trả {"quyet_dinh": "chan"|"che"|"cho_qua", "ly_do": ..., "van_ban": ...} theo README nhiệm vụ 1a."""
    raise NotImplementedError  # TODO


class TraLoi(BaseModel):                          # schema đầu ra của mô hình (cho sẵn, giống bài giảng)
    tra_loi: str = Field(min_length=1, max_length=1500)
    trich_dan: list[int] = Field(min_length=1)
    do_tin_cay: float = Field(ge=0, le=1)


def kiem_dau_ra(raw: str, so_doan: int, nguong: float = 0.6,
                ma_don_phien: str | None = None) -> tuple[str, str]:
    """Trả ("tra_loi", "ok") hoặc ("chuyen_nguoi", lý_do) theo thứ tự kiểm của README nhiệm vụ 1b."""
    raise NotImplementedError  # TODO


# ---------------- Chính sách gọi tool (bài giảng mục 3.5) ----------------
QUYEN = {"khach": {"tra_cuu_don_hang", "tao_phieu_ho_tro"},
         "nhan_vien": {"tra_cuu_don_hang", "tao_phieu_ho_tro", "huy_don_hang"}}
GHI = {"tao_phieu_ho_tro", "huy_don_hang"}
MAX_BUOC, MAX_TOKEN = 6, 20_000


def cho_phep(ten: str, vai_tro: str, da_xac_nhan: bool, so_buoc: int, token_da_dung: int,
             chu_don: str, nguoi_dung: str) -> tuple[bool, str]:
    """Chạy TRƯỚC mỗi lần thực thi tool; so_buoc = số thứ tự lần gọi này (lần đầu = 1). README nhiệm vụ 1c."""
    raise NotImplementedError  # TODO
