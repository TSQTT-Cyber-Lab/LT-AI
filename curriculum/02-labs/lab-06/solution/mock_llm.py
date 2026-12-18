"""mock_llm — LLM GIẢ LẬP cho LAB-06 (cho sẵn, sinh viên không cần sửa).

Không gọi mạng, không cần khoá API. Trả lời xác định theo tiền tố prompt [B1]/[B2]/[B3]
và theo khối dữ liệu cuối cùng nằm giữa <du_lieu> và </du_lieu>.
Hành vi được giảng viên CỐ Ý thiết kế để minh hoạ các loại lỗi; đây không phải
số đo hay hành vi của một mô hình thật:
  - email có chữ "gấp": lần thử đầu ở B3 trả JSON bọc trong khối mã Markdown (lỗi cú pháp);
  - email hỏi "học bổng": lần thử đầu ở B3 thiếu khoá can_tu_van_vien (lỗi schema);
  - email nhắc "ký túc xá": B3 luôn trả muc_uu_tien = 5 (lỗi nghiệp vụ, thử lại cũng không hết);
  - email không nêu ngành nào trong danh sách: B3 trả nganh rỗng (lỗi nghiệp vụ);
  - B2 không có ví dụ <example>: trả tên tiếng Việt ("học phí") thay vì mã nhãn ("hoc_phi").
"""
from __future__ import annotations

import json
import re

NGANH = ("Trí tuệ nhân tạo", "Công nghệ thông tin", "Quản trị kinh doanh", "Ngôn ngữ Anh", "Du lịch")
_TU_KHOA = (("học phí", "hoc_phi"), ("điểm chuẩn", "diem_chuan"), ("hồ sơ", "ho_so"), ("học bổng", "hoc_bong"))
_TEN_VIET = {"hoc_phi": "học phí", "diem_chuan": "điểm chuẩn", "ho_so": "hồ sơ",
             "hoc_bong": "học bổng", "khac": "khác"}


def _du_lieu(prompt: str) -> str:
    khoi = re.findall(r"<du_lieu>(.*?)</du_lieu>", prompt, re.S)
    return khoi[-1] if khoi else ""


def _nhan(text: str) -> str:
    thuong = text.lower()
    for tu, nhan in _TU_KHOA:
        if tu in thuong:
            return nhan
    return "khac"


def mock_llm(prompt: str) -> str:
    data = _du_lieu(prompt)
    if prompt.startswith("[B1]"):
        return f"- Nội dung email: {data.strip()}"
    if prompt.startswith("[B2]"):
        nhan = _nhan(data)
        return nhan if "<example>" in prompt else _TEN_VIET[nhan]
    if prompt.startswith("[B3]"):
        thu_lai = "[Phản hồi]" in prompt
        nhan = _nhan(data)
        nganh = next((n for n in NGANH if n in data), "")
        gap = "gấp" in data.lower()
        muc = 3 if gap else (1 if nhan in ("hoc_phi", "diem_chuan") else 2)
        if "ký túc xá" in data.lower():
            muc = 5
        obj = {"nganh": nganh, "loai_cau_hoi": nhan, "muc_uu_tien": muc, "can_tu_van_vien": muc >= 2}
        if nhan == "hoc_bong" and not thu_lai:
            obj.pop("can_tu_van_vien")
        text = json.dumps(obj, ensure_ascii=False)
        if gap and not thu_lai:
            return f"```json\n{text}\n```"
        return text
    return ""
