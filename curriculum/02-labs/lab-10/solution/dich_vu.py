"""LAB-10 — Dịch vụ FastAPI bọc LLM (LỜI GIẢI THAM KHẢO, không phát cho sinh viên).

Cải biên từ Ví dụ 5 bài giảng tuần 10 (dich_vu_llm.py): thay biến toàn cục GOI_LLM bằng hàm dựng ứng dụng
tao_ung_dung(llm), để kiểm thử truyền vào một đối tượng LLM giả mà không sửa biến của module.
Endpoint đổi từ /v1/hoi sang /chat theo đề bài LAB-10; lược đồ yêu cầu và phản hồi giữ nguyên.

Chạy thật (máy có LM Studio đang bật máy chủ ở cổng 1234):  fastapi dev dich_vu.py  rồi mở /docs.
"""
from __future__ import annotations

import os
import time

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from lab10 import LMSTUDIO_BASE_URL, LLMKhongSanSang, LMStudioClient

THONG_BAO_503 = "Máy chủ LLM không phản hồi"   # thông điệp cố định, không lộ chi tiết nội bộ


class YeuCauHoi(BaseModel):                     # thân yêu cầu POST /chat
    cau_hoi: str = Field(min_length=1, max_length=2000, description="Câu hỏi của người dùng")
    max_tokens: int = Field(default=256, ge=1, le=1024)
    temperature: float = Field(default=0.2, ge=0.0, le=2.0)


class TraLoi(BaseModel):                        # mô hình phản hồi: chỉ 4 trường này được trả ra
    tra_loi: str
    mo_hinh: str
    so_token_sinh: int
    thoi_gian_s: float


class YeuCauTomTat(BaseModel):                  # nhiệm vụ 5 (tuỳ chọn), câu ôn tập 6 của bài giảng
    van_ban: str = Field(min_length=20, max_length=10000)
    so_cau: int = Field(default=3, ge=1, le=5)


class TomTat(BaseModel):
    tom_tat: str
    so_cau: int


def tao_ung_dung(llm) -> FastAPI:
    """Dựng ứng dụng; `llm` là bất kỳ đối tượng nào có goi(cau_hoi, max_tokens, temperature) -> dict."""
    app = FastAPI(title="Dịch vụ hỏi đáp nội bộ (LAB-10)")

    @app.get("/health")
    def kiem_tra():
        return {"trang_thai": "ok"}             # chỉ báo tiến trình còn sống, không gọi LLM

    @app.post("/chat")
    def chat(yeu_cau: YeuCauHoi) -> TraLoi:    # def thường: lời gọi LLM là lời gọi chặn
        bat_dau = time.perf_counter()
        try:
            kq = llm.goi(yeu_cau.cau_hoi, yeu_cau.max_tokens, yeu_cau.temperature)
        except LLMKhongSanSang:
            raise HTTPException(status_code=503, detail=THONG_BAO_503) from None
        return TraLoi(tra_loi=kq["text"], mo_hinh=kq["model"], so_token_sinh=kq["completion_tokens"],
                      thoi_gian_s=round(time.perf_counter() - bat_dau, 3))

    @app.post("/tom-tat")
    def tom_tat(yeu_cau: YeuCauTomTat) -> TomTat:
        prompt = f"Tóm tắt văn bản sau trong {yeu_cau.so_cau} câu:\n{yeu_cau.van_ban}"
        try:
            kq = llm.goi(prompt, 256, 0.2)
        except LLMKhongSanSang:
            raise HTTPException(status_code=503, detail=THONG_BAO_503) from None
        return TomTat(tom_tat=kq["text"], so_cau=yeu_cau.so_cau)

    return app


# Ứng dụng mặc định cho `fastapi dev dich_vu.py`: gọi LM Studio; tạo client không mở kết nối nào.
app = tao_ung_dung(LMStudioClient(model=os.environ.get("LMSTUDIO_MODEL", "qwen-lab"),
                                  base_url=os.environ.get("LMSTUDIO_URL", LMSTUDIO_BASE_URL)))
