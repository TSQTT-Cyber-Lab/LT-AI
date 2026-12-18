"""LỜI GIẢI THAM KHẢO LAB-06 (Tuần 6): Prompt Engineering và đầu ra có cấu trúc.

Dành cho giảng viên; không phát cho sinh viên.
Bài toán (giả lập): phân loại email hỏi đáp tuyển sinh thành một đối tượng JSON.
Mọi hàm gọi mô hình đều nhận `llm` là một hàm `str -> str` được truyền vào
(dependency injection), nên chạy và chấm được hoàn toàn ngoại tuyến bằng `mock_llm`.
"""
from __future__ import annotations

import json
import re
from typing import Callable, Iterable, Literal

from pydantic import BaseModel, Field, ValidationError

LLM = Callable[[str], str]

# Tập nhãn loại câu hỏi (cho sẵn, sinh viên không sửa).
LOAI_CAU_HOI = ("hoc_phi", "diem_chuan", "ho_so", "hoc_bong", "khac")

# Định dạng đầu ra của bước B3 (cho sẵn): mô tả JSON trong prompt.
DINH_DANG_JSON = (
    "Chỉ trả về DUY NHẤT một đối tượng JSON với các khoá: "
    "nganh (chuỗi, tên ngành được hỏi), "
    "loai_cau_hoi (một trong: hoc_phi, diem_chuan, ho_so, hoc_bong, khac), "
    "muc_uu_tien (số nguyên 1 đến 3), "
    "can_tu_van_vien (true hoặc false)."
)


# ---------------- Nhiệm vụ 1 (cơ bản): kiểm tra JSON ba tầng ----------------

class YeuCauTuyenSinh(BaseModel):
    """Schema đầu ra của bước B3. Quy tắc nghiệp vụ KHÔNG đặt ở đây (kiểm ở tầng 3)."""

    nganh: str = Field(description="Tên ngành thí sinh hỏi; chuỗi rỗng nếu email không nêu ngành")
    loai_cau_hoi: Literal["hoc_phi", "diem_chuan", "ho_so", "hoc_bong", "khac"]
    muc_uu_tien: int = Field(description="1 = thấp, 2 = trung bình, 3 = cao")
    can_tu_van_vien: bool


def kiem_tra_json(text):
    """Phân loại một chuỗi đầu ra của LLM theo ba tầng.

    Trả về một trong bốn tuple:
      ("HOP_LE", YeuCauTuyenSinh)
      ("LOI_CU_PHAP", str)        -- thông báo có dạng "<msg> (dòng L, cột C)"
      ("LOI_SCHEMA", list[str])   -- danh sách mã lỗi Pydantic (trường "type")
      ("LOI_NGHIEP_VU", list[str]) -- tên trường vi phạm, theo thứ tự muc_uu_tien, nganh
    """
    if not isinstance(text, str):
        return "LOI_CU_PHAP", "đầu ra không phải chuỗi"
    try:
        data = json.loads(text)                        # tầng 1: cú pháp JSON
    except json.JSONDecodeError as e:
        return "LOI_CU_PHAP", f"{e.msg} (dòng {e.lineno}, cột {e.colno})"
    try:
        obj = YeuCauTuyenSinh.model_validate(data)     # tầng 2: đúng schema
    except ValidationError as e:
        return "LOI_SCHEMA", [err["type"] for err in e.errors()]
    vi_pham = []                                       # tầng 3: quy tắc nghiệp vụ
    if not 1 <= obj.muc_uu_tien <= 3:
        vi_pham.append("muc_uu_tien")
    if not obj.nganh.strip():
        vi_pham.append("nganh")
    if vi_pham:
        return "LOI_NGHIEP_VU", vi_pham
    return "HOP_LE", obj


# ---------------- Nhiệm vụ 2 (vận dụng): dựng prompt 4 thành phần và few-shot ----------------

def _dinh_dang_dau_ra(output) -> str:
    if isinstance(output, str):
        return output
    return json.dumps(output, ensure_ascii=False)


def format_examples(examples) -> str:
    """Ghép các cặp (đầu vào, đầu ra) thành khối few-shot cùng một định dạng.

    Mỗi ví dụ:  <example>\\n<du_lieu>{đầu vào}</du_lieu>\\n{đầu ra}\\n</example>
    Các ví dụ nối bằng một dấu xuống dòng. Đầu ra là dict/list thì in bằng
    json.dumps(..., ensure_ascii=False). Danh sách rỗng hoặc None -> "".
    """
    if not examples:
        return ""
    khoi = []
    for inp, out in examples:
        khoi.append(f"<example>\n<du_lieu>{inp}</du_lieu>\n{_dinh_dang_dau_ra(out)}\n</example>")
    return "\n".join(khoi)


def build_prompt(role_context, goal, input_text, output_format, examples=None) -> str:
    """Dựng prompt đủ 4 thành phần, theo đúng thứ tự:

    [Vai trò & ngữ cảnh] ... / [Mục tiêu] ... / [Ví dụ] (chỉ khi có examples) /
    [Dữ liệu đầu vào] <du_lieu>...</du_lieu> / [Định dạng đầu ra] ...
    Thành phần nào rỗng hoặc chỉ có khoảng trắng -> ValueError.
    """
    for ten, gia_tri in (("role_context", role_context), ("goal", goal),
                         ("input_text", input_text), ("output_format", output_format)):
        if not isinstance(gia_tri, str) or not gia_tri.strip():
            raise ValueError(f"Thành phần {ten} không được rỗng")
    phan = [f"[Vai trò & ngữ cảnh] {role_context.strip()}",
            f"[Mục tiêu] {goal.strip()}"]
    khoi_vi_du = format_examples(examples)
    if khoi_vi_du:
        phan.append(f"[Ví dụ]\n{khoi_vi_du}")
    phan.append(f"[Dữ liệu đầu vào]\n<du_lieu>{input_text.strip()}</du_lieu>")
    phan.append(f"[Định dạng đầu ra] {output_format.strip()}")
    return "\n".join(phan)


# Ví dụ few-shot cho bước B2 (gán nhãn): 4 ví dụ, 4 nhãn khác nhau, cùng định dạng.
# Dữ liệu giả lập do giảng viên soạn.
VI_DU_B2 = [
    ("- Nội dung email: Học phí một năm của ngành Kế toán là bao nhiêu?", "hoc_phi"),
    ("- Nội dung email: Năm ngoái ngành Luật lấy bao nhiêu điểm?", "diem_chuan"),
    ("- Nội dung email: Em nộp bản sao học bạ ở đâu?", "ho_so"),
    ("- Nội dung email: Trường có bãi gửi xe máy không ạ?", "khac"),
]


# ---------------- Nhiệm vụ 3 (vận dụng): vòng phản hồi và chuỗi 3 prompt ----------------

def _phan_hoi(status, detail) -> str:
    """Thông báo lỗi nối vào prompt ở lần thử sau (chỉ lỗi của lần gần nhất)."""
    return (f"\n\n[Phản hồi] Lần thử trước bị {status}: {detail}. "
            "Hãy trả về DUY NHẤT một đối tượng JSON đúng schema.")


def goi_co_thu_lai(llm: LLM, prompt: str, max_tries: int = 3) -> dict:
    """Gọi llm, kiểm tra JSON; nếu lỗi thì gọi lại với prompt gốc + phản hồi lỗi.

    Trả về dict: ok (bool), obj (YeuCauTuyenSinh hoặc None), so_lan (số lần đã gọi llm),
    loi (danh sách mã trạng thái của các lần thử thất bại, theo thứ tự).
    max_tries < 1 -> ValueError.
    """
    if max_tries < 1:
        raise ValueError("max_tries phải >= 1")
    loi = []
    prompt_hien_tai = prompt
    for lan in range(1, max_tries + 1):
        status, detail = kiem_tra_json(llm(prompt_hien_tai))
        if status == "HOP_LE":
            return {"ok": True, "obj": detail, "so_lan": lan, "loi": loi}
        loi.append(status)
        prompt_hien_tai = prompt + _phan_hoi(status, detail)   # không cộng dồn phản hồi cũ
    return {"ok": False, "obj": None, "so_lan": max_tries, "loi": loi}


def chay_chuoi(email: str, llm: LLM, max_tries: int = 3, few_shot: bool = True) -> dict:
    """Chuỗi 3 prompt: B1 liệt kê ý chính -> B2 gán nhãn -> B3 xuất JSON (có thử lại).

    Mỗi prompt bắt đầu bằng "[B1]", "[B2]", "[B3]" rồi xuống dòng, phần còn lại do build_prompt dựng.
    Kiểm tra trung gian: nhãn của B2 (sau strip) không thuộc LOAI_CAU_HOI thì dừng, không gọi B3.
    Trả về dict: y_chinh (str), nhan (str), ket_qua (dict như goi_co_thu_lai).
    """
    p1 = "[B1]\n" + build_prompt(
        "Bạn là cán bộ tư vấn tuyển sinh của một trường đại học tại Việt Nam.",
        "Đọc email và liệt kê từng ý, mỗi ý một dòng: ngành được hỏi, nội dung câu hỏi, mức độ gấp.",
        email,
        "Danh sách gạch đầu dòng, mỗi dòng một ý.",
    )
    y_chinh = llm(p1).strip()

    p2 = "[B2]\n" + build_prompt(
        "Bạn là cán bộ tư vấn tuyển sinh, phân loại câu hỏi để chuyển đúng bộ phận.",
        "Gán đúng một nhãn loại câu hỏi cho các ý chính.",
        y_chinh,
        "Chỉ trả về một nhãn trong: " + ", ".join(LOAI_CAU_HOI) + ".",
        examples=VI_DU_B2 if few_shot else None,
    )
    nhan = llm(p2).strip()
    if nhan not in LOAI_CAU_HOI:
        return {"y_chinh": y_chinh, "nhan": nhan,
                "ket_qua": {"ok": False, "obj": None, "so_lan": 0, "loi": ["NHAN_KHONG_HOP_LE"]}}

    p3 = "[B3]\n" + build_prompt(
        "Bạn là cán bộ tư vấn tuyển sinh, chuyển kết quả phân loại vào hệ thống.",
        "Chuyển ý chính và nhãn đã gán thành dữ liệu có cấu trúc.",
        f"{y_chinh}\nNhãn: {nhan}",
        DINH_DANG_JSON,
    )
    return {"y_chinh": y_chinh, "nhan": nhan, "ket_qua": goi_co_thu_lai(llm, p3, max_tries)}


def thong_ke_lo(emails: Iterable[str], llm: LLM, max_tries: int = 3, few_shot: bool = True) -> dict:
    """Chạy chay_chuoi trên nhiều email và đếm kết quả.

    Trả về dict: tong, hop_le_lan_dau (ok và so_lan == 1), hop_le_tong (ok), chuyen_nguoi (không ok).
    """
    tong = lan_dau = hop_le = 0
    for email in emails:
        kq = chay_chuoi(email, llm, max_tries=max_tries, few_shot=few_shot)["ket_qua"]
        tong += 1
        if kq["ok"]:
            hop_le += 1
            if kq["so_lan"] == 1:
                lan_dau += 1
    return {"tong": tong, "hop_le_lan_dau": lan_dau, "hop_le_tong": hop_le,
            "chuyen_nguoi": tong - hop_le}


# ---------------- Nhiệm vụ 4 (mở rộng, TUỲ CHỌN) ----------------

def extract_answer(text):
    """Lấy số nguyên trong thẻ <answer>...</answer> của đầu ra CoT; không có hoặc không phải số -> None."""
    if not isinstance(text, str):
        return None
    m = re.search(r"<answer>\s*(.*?)\s*</answer>", text, re.S)
    if not m:
        return None
    try:
        return int(m.group(1))
    except ValueError:
        return None


def strip_code_fence(text: str) -> str:
    """Bỏ khối mã Markdown bọc ngoài (``` hoặc ```json) nếu có; luôn strip khoảng trắng hai đầu."""
    s = text.strip()
    m = re.fullmatch(r"```[A-Za-z]*\s*\n?(.*?)\n?\s*```", s, re.S)
    return m.group(1).strip() if m else s
