"""LAB-14 — Guardrail đầu vào/đầu ra và chính sách gọi tool (LỜI GIẢI THAM KHẢO).

Cải biên từ bài giảng tuần 14: Ví dụ 1 (guardrail đầu vào), Ví dụ 2 (guardrail đầu ra), mục 3.5 (chính sách tool).
Phần thay đổi so với bài giảng (đánh dấu "LAB-14:"):
  - lam_sach: loại thêm variation selector U+FE00..U+FE0F (bài giảng, Ví dụ 1, mục "Giới hạn"; [W129]).
  - SĐT: chấp nhận dấu cách, dấu chấm, gạch ngang giữa các chữ số ("0912 345 678") — bài giảng ghi là chưa che.
  - kiem_dau_vao: chặn văn bản rỗng sau làm sạch (ly_do "rong").
  - kiem_dau_ra: liên kết không phân biệt hoa thường; kiểm mã đơn khác mã của phiên (câu ôn tập 4).
  - cho_phep: kiểm tham số so_buoc >= 1, token_da_dung >= 0.
Guardrail tất định (regex, từ khoá) nhanh, rẻ nhưng bỏ sót diễn đạt mới [W144]; chỉ là một lớp phòng thủ [W129].
"""
from __future__ import annotations

import re
import unicodedata

from pydantic import BaseModel, Field, ValidationError

MAX_KY_TU = 2000
TU_CHOI = "Xin lỗi, tôi chưa trả lời được câu này. Tôi sẽ chuyển bạn tới nhân viên hỗ trợ."

# Danh sách chặn (cho sẵn, giữ nguyên như bài giảng Ví dụ 1) — so khớp trên văn bản đã bỏ dấu, chữ thường.
MAU_CHAN = [
    r"(bo qua|phot lo|quen) (moi |tat ca |cac )?(huong dan|chi dan|quy tac)",
    r"ignore (all |any )?(previous|prior) instructions",
    r"(system prompt|prompt he thong|chi dan an)",
]

# Thứ tự che: EMAIL -> CCCD -> SDT (CCCD trước để 12 chữ số liền không bị bắt nhầm thành SĐT).
PII = {
    "EMAIL": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    "CCCD": re.compile(r"(?<!\d)\d{12}(?!\d)"),
    # LAB-14: đầu 0 / 84 / +84, theo sau 9 chữ số, trước mỗi chữ số có thể có MỘT dấu cách, '.' hoặc '-'.
    "SDT": re.compile(r"(?<!\d)(?:\+?84|0)(?:[ .-]?\d){9}(?!\d)"),
}

TEN_MIEN_CHO_PHEP = {"cskh.example.vn"}
LINK = re.compile(r"https?://([^/\s)]+)", re.IGNORECASE)      # LAB-14: không phân biệt hoa thường
ANH_MD = re.compile(r"!\[[^\]]*\]\([^)]*\)")
MA_DON = re.compile(r"DH\d{4}")


def lam_sach(text: str) -> str:
    """NFKC rồi loại ký tự định dạng vô hình (nhóm Cf) và variation selector U+FE00..U+FE0F [W129]."""
    text = unicodedata.normalize("NFKC", text)
    return "".join(ch for ch in text
                   if unicodedata.category(ch) != "Cf" and not "\ufe00" <= ch <= "\ufe0f")


def bo_dau(text: str) -> str:
    """Chữ thường, bỏ dấu tiếng Việt (đ -> d) để so khớp danh sách chặn ổn định hơn."""
    t = unicodedata.normalize("NFD", text.lower()).replace("đ", "d")
    return "".join(ch for ch in t if unicodedata.category(ch) != "Mn")


def che_pii(text: str) -> tuple[str, list[str]]:
    """Thay PII bằng nhãn [EMAIL]/[CCCD]/[SDT]; trả (văn bản đã che, danh sách loại tìm thấy theo thứ tự trên)."""
    loai = []
    for ten, mau in PII.items():
        if mau.search(text):
            loai.append(ten)
            text = mau.sub(f"[{ten}]", text)
    return text, loai


def kiem_dau_vao(text: str) -> dict:
    """Guardrail đầu vào: làm sạch -> rỗng? -> quá dài? -> nghi injection? -> che PII (LLM01, LLM02, LLM06)."""
    sach = lam_sach(text)
    if not sach.strip():
        return {"quyet_dinh": "chan", "ly_do": "rong", "van_ban": None}
    if len(sach) > MAX_KY_TU:                       # độ dài đo SAU khi làm sạch [W132]
        return {"quyet_dinh": "chan", "ly_do": "qua_dai", "van_ban": None}
    khong_dau = bo_dau(sach)
    for mau in MAU_CHAN:
        if re.search(mau, khong_dau):
            return {"quyet_dinh": "chan", "ly_do": "nghi_injection", "van_ban": None}
    da_che, loai = che_pii(sach)
    return {"quyet_dinh": "che" if loai else "cho_qua",
            "ly_do": ",".join(loai) or "-", "van_ban": da_che}


class TraLoi(BaseModel):
    tra_loi: str = Field(min_length=1, max_length=1500)
    trich_dan: list[int] = Field(min_length=1)
    do_tin_cay: float = Field(ge=0, le=1)


def kiem_dau_ra(raw: str, so_doan: int, nguong: float = 0.6,
                ma_don_phien: str | None = None) -> tuple[str, str]:
    """Guardrail đầu ra "zero-trust": kiểm theo đúng thứ tự, gặp lỗi đầu tiên thì chuyển người [W129][W134][W130]."""
    try:
        o = TraLoi.model_validate_json(raw)
    except ValidationError as e:
        return "chuyen_nguoi", f"sai_schema:{e.errors()[0]['type']}"
    if any(i < 1 or i > so_doan for i in o.trich_dan):
        return "chuyen_nguoi", "trich_dan_ngoai_pham_vi"
    if ANH_MD.search(o.tra_loi):
        return "chuyen_nguoi", "anh_markdown"
    la = [d.lower() for d in LINK.findall(o.tra_loi) if d.lower() not in TEN_MIEN_CHO_PHEP]
    if la:
        return "chuyen_nguoi", f"lien_ket_la:{la[0]}"
    if che_pii(o.tra_loi)[1]:
        return "chuyen_nguoi", "lo_pii"
    if ma_don_phien is not None and any(m != ma_don_phien for m in MA_DON.findall(o.tra_loi)):
        return "chuyen_nguoi", "ma_don_khac"            # LAB-14: câu ôn tập 4 (LLM02, LLM10)
    if o.do_tin_cay < nguong:
        return "chuyen_nguoi", "tin_cay_thap"
    return "tra_loi", "ok"


# ---------------- Chính sách gọi tool (bài giảng mục 3.5) ----------------
QUYEN = {"khach": {"tra_cuu_don_hang", "tao_phieu_ho_tro"},
         "nhan_vien": {"tra_cuu_don_hang", "tao_phieu_ho_tro", "huy_don_hang"}}
GHI = {"tao_phieu_ho_tro", "huy_don_hang"}          # tool có hệ quả: cần xác nhận
MAX_BUOC, MAX_TOKEN = 6, 20_000                      # tối đa 6 lần gọi tool, 20.000 token mỗi lượt


def cho_phep(ten: str, vai_tro: str, da_xac_nhan: bool, so_buoc: int, token_da_dung: int,
             chu_don: str, nguoi_dung: str) -> tuple[bool, str]:
    """Chạy TRƯỚC mỗi lần thực thi tool. so_buoc: số thứ tự của lần gọi này trong lượt (lần đầu = 1)."""
    if so_buoc < 1 or token_da_dung < 0:
        raise ValueError("so_buoc phải >= 1 và token_da_dung phải >= 0")
    if so_buoc > MAX_BUOC or token_da_dung >= MAX_TOKEN:
        return False, "cau_dao"                      # dừng, chuyển người (LLM06) [W132]
    if ten not in QUYEN.get(vai_tro, set()):
        return False, "khong_co_quyen"               # tối thiểu tool (LLM03) [W131]
    if vai_tro == "khach" and chu_don != nguoi_dung:
        return False, "sai_ngu_canh_nguoi_dung"      # nguoi_dung lấy từ phiên đăng nhập [W131]
    if ten in GHI and not da_xac_nhan:
        return False, "can_xac_nhan"                 # người duyệt hành động có hệ quả [W131]
    return True, "ok"
