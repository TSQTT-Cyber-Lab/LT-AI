"""BÀI MỞ RỘNG LAB-06 (KHÔNG CHẤM TỰ ĐỘNG): hàm llm gọi Gemini thật qua SDK google-genai.

Không test nào import file này. Chỉ làm khi lớp có khoá API.
Cần: `pip install -q -U google-genai` và biến môi trường GEMINI_API_KEY [W46].
KHÔNG viết khoá API vào mã hoặc notebook.
"""
from __future__ import annotations


def make_gemini_llm(model: str, system_instruction: str | None = None, schema: dict | None = None):
    """TODO (mở rộng): trả về hàm `prompt -> str` gọi client.models.generate_content(...) và trả response.text.

    - schema khác None: bật structured output (response_mime_type="application/json",
      response_json_schema=schema) theo [W43].
    - system_instruction khác None: đặt vai trò bằng types.GenerateContentConfig(system_instruction=...) [W47].
    Gợi ý: import google.genai bên trong hàm để file lab06.py vẫn chạy khi chưa cài google-genai.
    """
    raise NotImplementedError("TODO (mở rộng): make_gemini_llm")
