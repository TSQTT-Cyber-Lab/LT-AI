"""goi_gemini.py — PHẦN TUỲ CHỌN, KHÔNG CHẤM. MÃ MINH HOẠ, CHƯA CHẠY.

Trong phiên biên soạn không có mạng và khoá API, nên đoạn mã dưới đây CHƯA được chạy thử.
Cú pháp theo bài giảng tuần 12 (mục 3.3 và 3.6) và các trang Gemini đã trích [W110][W111][W112][W43].
Cần gói `google-genai`, mạng và khoá API trong biến môi trường (xem tuần 6).

Hai việc:
1. `goi_da_phuong_thuc(yc, du_lieu)`: chuyển một `YeuCauGemini` đã qua `xay_yeu_cau` thành lời gọi
   `generate_content` thật: tệp inline -> `types.Part.from_bytes`, tệp files_api -> `client.files.upload`,
   prompt văn bản đặt SAU các phần tệp [W110].
2. `judge_gemini(...)`: LLM judge có tham chiếu, đầu ra JSON theo schema, giải thích trước kết luận
   [W114][W115]; dùng thay `giam_khao_gia_lap` / `cham_tu_khoa` để so độ đồng thuận (báo cáo câu 6).

Bảo mật: gửi ảnh, PDF, ghi âm hay câu trả lời nội bộ là gửi dữ liệu tới máy chủ Google. Không gửi
tài liệu mức "Mật" (xem du_lieu/kho-tuan12/bao-mat.md và ràng buộc dữ liệu tuần 10).
"""
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

import lab12

MODEL = "..."          # tên mô hình chốt ở tuần 6; điền trước khi chạy
MODEL_JUDGE = "..."    # nên khác MODEL khi điều kiện cho phép (thiên lệch tự đề cao) [W114]

client = genai.Client()     # đọc khoá từ biến môi trường


def goi_da_phuong_thuc(yc: "lab12.YeuCauGemini", du_lieu: dict[str, str]) -> str:
    """du_lieu: tên tệp -> đường dẫn trên máy. Trả văn bản trả lời của mô hình."""
    mo_ta = lab12.xay_yeu_cau(yc)              # ném ValueError nếu vượt giới hạn
    contents = []
    for phan in mo_ta["contents"]:
        if phan["loai"] == "van_ban":
            contents.append(phan["text"])
        elif phan["cach_gui"] == "inline":
            with open(du_lieu[phan["ten"]], "rb") as f:
                contents.append(types.Part.from_bytes(data=f.read(), mime_type=phan["mime_type"]))
        else:
            contents.append(client.files.upload(file=du_lieu[phan["ten"]]))
    config = {"system_instruction": mo_ta["system_instruction"]} if mo_ta["system_instruction"] else None
    r = client.models.generate_content(model=mo_ta["model"], contents=contents, config=config)
    return r.text


class PhanXet(BaseModel):
    giai_thich: str = Field(description="Lập luận từng bước, viết TRƯỚC kết luận")
    dat: bool = Field(description="True nếu câu trả lời khớp đáp án chuẩn về nội dung")


MAU_JUDGE = """Bạn là người chấm. So câu trả lời của hệ thống với đáp án chuẩn.
Chỉ xét nội dung sự kiện (con số, điều kiện); không thưởng cho độ dài hay văn phong.
Giải thích từng bước rồi mới kết luận.
Câu hỏi: {cau_hoi}
Đáp án chuẩn: {dap_an}
Câu trả lời của hệ thống: {tra_loi}"""


def judge_gemini(cau_hoi: str, tra_loi: str, dap_an: str) -> PhanXet:
    r = client.models.generate_content(
        model=MODEL_JUDGE,
        contents=MAU_JUDGE.format(cau_hoi=cau_hoi, dap_an=dap_an, tra_loi=tra_loi),
        config={"response_mime_type": "application/json",
                "response_json_schema": PhanXet.model_json_schema()})
    return PhanXet.model_validate_json(r.text)      # vẫn phải kiểm tra [W43]
