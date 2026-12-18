"""BÀI MỞ RỘNG LAB-06 (KHÔNG CHẤM TỰ ĐỘNG): hàm llm gọi Gemini thật qua SDK google-genai.

Lời giải tham khảo, dành cho giảng viên. Không test nào import file này.
Cần: `pip install -q -U google-genai` và biến môi trường GEMINI_API_KEY [W46].
Tên mô hình do giảng viên chốt cho lớp (bài giảng tuần 6, mục 3.6).

Dùng:  from gemini_llm import make_gemini_llm
       llm = make_gemini_llm(MODEL)                      # mô tả JSON trong prompt
       llm_schema = make_gemini_llm(MODEL, schema=YeuCauTuyenSinh.model_json_schema())
       thong_ke_lo(emails, llm)                          # thay cho mock_llm
"""
from __future__ import annotations


def make_gemini_llm(model: str, system_instruction: str | None = None, schema: dict | None = None):
    """Trả về hàm `prompt -> str` gọi client.models.generate_content và trả response.text.

    - schema khác None: bật structured output (response_mime_type="application/json",
      response_json_schema=schema) theo mẫu của [W43]; đầu ra vẫn phải qua kiem_tra_json.
    - system_instruction khác None (và schema là None): đặt vai trò bằng
      types.GenerateContentConfig(system_instruction=...) theo [W47].
    Không gộp hai cấu hình trong một lời gọi, vì tài liệu đã đăng ký chưa có ví dụ chính thức gộp.
    """
    from google import genai            # import trễ: chỉ cần khi chạy bài mở rộng
    from google.genai import types

    client = genai.Client()             # đọc GEMINI_API_KEY từ biến môi trường [W46]

    def llm(prompt: str) -> str:
        if schema is not None:
            config = {"response_mime_type": "application/json", "response_json_schema": schema}
        elif system_instruction is not None:
            config = types.GenerateContentConfig(system_instruction=system_instruction)
        else:
            config = None
        response = client.models.generate_content(model=model, contents=prompt, config=config)
        return response.text

    return llm
