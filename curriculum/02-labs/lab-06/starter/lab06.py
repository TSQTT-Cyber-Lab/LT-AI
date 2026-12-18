"""Khung bài thực hành LAB-06 (Tuần 6): Prompt Engineering và đầu ra có cấu trúc.

Bài toán (giả lập): phân loại email hỏi đáp tuyển sinh thành một đối tượng JSON.
Sinh viên hoàn thiện các chỗ có TODO (giữ nguyên tên hàm, tên lớp và chữ ký).
Mọi hàm gọi mô hình nhận `llm` là một hàm `str -> str` được truyền vào, nên làm và
chấm được hoàn toàn ngoại tuyến bằng `mock_llm` (file mock_llm.py, cho sẵn).

Chạy kiểm tra bản của bạn từ thư mục bài lab:
    LAB_TARGET=starter python -m pytest tests -q            (Linux/macOS/Git Bash)
    $env:LAB_TARGET="starter"; python -m pytest tests -q    (PowerShell)
Đề bài và tiêu chí chấm nằm trong README.md của bài lab.

Danh sách TODO trong file này: 1 lớp (YeuCauTuyenSinh), 1 hằng số (VI_DU_B2) và
8 hàm chưa cài đặt, mỗi hàm ném NotImplementedError (6 bắt buộc + 2 tuỳ chọn ở nhiệm vụ 4).
"""
from __future__ import annotations

import json
import re
from typing import Callable, Iterable, Literal

from pydantic import BaseModel, Field, ValidationError

LLM = Callable[[str], str]

# Tập nhãn loại câu hỏi (cho sẵn, không sửa).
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
    """TODO: khai báo 4 trường bắt buộc: nganh (str), loai_cau_hoi (Literal 5 nhãn của LOAI_CAU_HOI),
    muc_uu_tien (int), can_tu_van_vien (bool). Viết description cho trường bằng Field.
    KHÔNG đặt quy tắc 1..3 hay "ngành không rỗng" vào schema; hai quy tắc đó kiểm ở tầng 3.
    Gợi ý: Ví dụ 2 của bài giảng tuần 6 (lớp PhanAnh).
    """
    pass  # TODO


def kiem_tra_json(text):
    """TODO: phân loại chuỗi đầu ra theo ba tầng và trả về một trong bốn tuple:
      ("HOP_LE", YeuCauTuyenSinh) | ("LOI_CU_PHAP", str "<msg> (dòng L, cột C)") |
      ("LOI_SCHEMA", list mã lỗi Pydantic) | ("LOI_NGHIEP_VU", list tên trường vi phạm).
    Đầu vào không phải str -> ("LOI_CU_PHAP", "đầu ra không phải chuỗi").
    Gợi ý: json.loads và JSONDecodeError [W51]; model_validate và e.errors() [W52].
    """
    raise NotImplementedError("TODO: kiem_tra_json")


# ---------------- Nhiệm vụ 2 (vận dụng): dựng prompt 4 thành phần và few-shot ----------------

def format_examples(examples) -> str:
    """TODO: ghép các cặp (đầu vào, đầu ra) thành khối few-shot.
    Mỗi ví dụ: "<example>\\n<du_lieu>{đầu vào}</du_lieu>\\n{đầu ra}\\n</example>"; nối bằng "\\n".
    Đầu ra là dict/list thì in bằng json.dumps(..., ensure_ascii=False). Rỗng hoặc None -> "".
    """
    raise NotImplementedError("TODO: format_examples")


def build_prompt(role_context, goal, input_text, output_format, examples=None) -> str:
    """TODO: dựng prompt đủ 4 thành phần, mỗi phần bắt đầu bằng nhãn, theo thứ tự:
    [Vai trò & ngữ cảnh] -> [Mục tiêu] -> [Ví dụ] (chỉ khi examples khác rỗng) ->
    [Dữ liệu đầu vào] với dữ liệu bọc trong <du_lieu>...</du_lieu> -> [Định dạng đầu ra].
    Thành phần nào rỗng hoặc chỉ có khoảng trắng -> ValueError.
    """
    raise NotImplementedError("TODO: build_prompt")


# TODO: ít nhất 3 ví dụ few-shot (đầu vào, nhãn) cho bước B2, có ít nhất 2 nhãn khác nhau,
# nhãn thuộc LOAI_CAU_HOI. Đầu vào viết giống đầu ra của B1, ví dụ "- Nội dung email: ...".
VI_DU_B2 = []


# ---------------- Nhiệm vụ 3 (vận dụng): vòng phản hồi và chuỗi 3 prompt ----------------

def goi_co_thu_lai(llm: LLM, prompt: str, max_tries: int = 3) -> dict:
    """TODO: gọi llm(prompt), kiểm bằng kiem_tra_json; lỗi thì gọi lại với
    prompt gốc + "\\n\\n[Phản hồi] Lần thử trước bị <MÃ_LỖI>: <chi tiết>. ..." (chỉ lỗi gần nhất).
    Trả về dict ok, obj, so_lan, loi. max_tries < 1 -> ValueError.
    """
    raise NotImplementedError("TODO: goi_co_thu_lai")


def chay_chuoi(email: str, llm: LLM, max_tries: int = 3, few_shot: bool = True) -> dict:
    """TODO: chuỗi B1 (liệt kê ý chính) -> B2 (gán nhãn, few-shot với VI_DU_B2 khi few_shot=True)
    -> B3 (xuất JSON với DINH_DANG_JSON, dùng goi_co_thu_lai). Mỗi prompt bắt đầu bằng
    "[B1]\\n", "[B2]\\n", "[B3]\\n" và phần sau do build_prompt dựng.
    Nhãn B2 (sau strip) không thuộc LOAI_CAU_HOI -> dừng, không gọi B3,
    ket_qua = {"ok": False, "obj": None, "so_lan": 0, "loi": ["NHAN_KHONG_HOP_LE"]}.
    Trả về dict y_chinh, nhan, ket_qua.
    """
    raise NotImplementedError("TODO: chay_chuoi")


def thong_ke_lo(emails: Iterable[str], llm: LLM, max_tries: int = 3, few_shot: bool = True) -> dict:
    """TODO: chạy chay_chuoi trên từng email; trả về dict tong, hop_le_lan_dau,
    hop_le_tong, chuyen_nguoi.
    """
    raise NotImplementedError("TODO: thong_ke_lo")


# ---------------- Nhiệm vụ 4 (mở rộng, TUỲ CHỌN) ----------------

def extract_answer(text):
    """TODO (tuỳ chọn): lấy số nguyên trong thẻ <answer>...</answer>; không có hoặc không phải số -> None.
    Gợi ý: Ví dụ 4 của bài giảng tuần 6.
    """
    raise NotImplementedError("TODO: extract_answer")


def strip_code_fence(text: str) -> str:
    """TODO (tuỳ chọn): bỏ khối mã Markdown bọc ngoài (``` hoặc ```json) nếu có; strip hai đầu."""
    raise NotImplementedError("TODO: strip_code_fence")
