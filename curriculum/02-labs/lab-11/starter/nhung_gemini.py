"""LAB-11 — Phần tuỳ chọn: thay embedding đồ chơi bằng Gemini embedding thật.

MÃ MINH HOẠ, CHƯA CHẠY trong phiên biên soạn (máy biên soạn không có mạng, không có khoá
API, không cài `google-genai`). Không có test tự động cho tệp này và không tính điểm.

Dựng theo mã mục 3.5 của bài giảng tuần 11 và trang Embeddings của Gemini API [W104]:
- `gemini-embedding-001`: dùng task_type RETRIEVAL_DOCUMENT cho chunk và RETRIEVAL_QUERY
  cho câu hỏi; khác 3072 chiều thì PHẢI tự chuẩn hoá L2.
- Câu hỏi và chunk phải nhúng bằng cùng một mô hình; đổi mô hình thì nhúng lại toàn bộ kho.
Khoá API đọc từ biến môi trường (GEMINI_API_KEY hoặc GOOGLE_API_KEY), KHÔNG viết vào mã.

Cách dùng (sau khi `pip install google-genai` và đặt khoá):
    from nhung_gemini import NhungGemini
    vs = dung_kho(chia_doan(nap_tai_lieu("../du_lieu/kho")), NhungGemini())

Chú ý bảo mật: mọi chunk được gửi ra dịch vụ của Google. Không dùng với tài liệu mức "Mật"
(xem chính bao-mat.md trong kho mẫu).
"""
from __future__ import annotations

import numpy as np
from langchain_core.embeddings import Embeddings


class NhungGemini(Embeddings):
    """Embeddings của LangChain bọc `client.models.embed_content` (SDK google-genai)."""

    def __init__(self, model: str = "gemini-embedding-001", so_chieu: int = 768):
        from google import genai          # import trễ: chỉ cần gói khi thật sự dùng
        self._client = genai.Client()     # đọc khoá từ biến môi trường
        self.model = model
        self.so_chieu = so_chieu

    def _nhung(self, van_ban: list[str], loai: str) -> list[list[float]]:
        from google.genai import types
        kq = self._client.models.embed_content(
            model=self.model, contents=van_ban,
            config=types.EmbedContentConfig(task_type=loai,
                                            output_dimensionality=self.so_chieu))
        V = np.array([e.values for e in kq.embeddings], dtype=float)
        V = V / np.linalg.norm(V, axis=1, keepdims=True)   # tự chuẩn hoá L2 [W104]
        return V.tolist()

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return self._nhung(list(texts), "RETRIEVAL_DOCUMENT") if texts else []

    def embed_query(self, text: str) -> list[float]:
        return self._nhung([text], "RETRIEVAL_QUERY")[0]


# Cách thay thế trong hệ sinh thái LangChain (gói langchain-google-genai) [W98][W108]:
#     from langchain_google_genai import GoogleGenerativeAIEmbeddings
#     emb = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
# Lớp này đọc khoá từ GOOGLE_API_KEY (rồi GEMINI_API_KEY) [W108].
