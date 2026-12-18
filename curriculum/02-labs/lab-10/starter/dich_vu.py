"""LAB-10 — Dịch vụ FastAPI bọc LLM (KHUNG MÃ CHO SINH VIÊN).

Bạn sửa file này: khai báo các trường Pydantic (thay `pass  # TODO`) và viết thân các hàm xử lý.
Giữ nguyên tên lớp, tên hàm tao_ung_dung, đường dẫn endpoint và hằng THONG_BAO_503.

Chạy thật (máy có LM Studio đang bật máy chủ ở cổng 1234):  fastapi dev dich_vu.py  rồi mở /docs.
"""
from __future__ import annotations

import os
import time

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from lab10 import LMSTUDIO_BASE_URL, LLMKhongSanSang, LMStudioClient

THONG_BAO_503 = "Máy chủ LLM không phản hồi"   # thông điệp cố định trả cho client khi LLM hỏng


class YeuCauHoi(BaseModel):                     # thân yêu cầu POST /chat (README, nhiệm vụ 4)
    pass  # TODO: cau_hoi, max_tokens, temperature với ràng buộc Field


class TraLoi(BaseModel):                        # mô hình phản hồi
    pass  # TODO: tra_loi, mo_hinh, so_token_sinh, thoi_gian_s


class YeuCauTomTat(BaseModel):                  # nhiệm vụ 5 (tuỳ chọn)
    pass  # TODO (tuỳ chọn): van_ban, so_cau


class TomTat(BaseModel):                        # nhiệm vụ 5 (tuỳ chọn)
    pass  # TODO (tuỳ chọn): tom_tat, so_cau


def tao_ung_dung(llm) -> FastAPI:
    """Dựng ứng dụng; `llm` là bất kỳ đối tượng nào có goi(cau_hoi, max_tokens, temperature) -> dict."""
    app = FastAPI(title="Dịch vụ hỏi đáp nội bộ (LAB-10)")

    @app.get("/health")
    def kiem_tra():
        # TODO
        raise NotImplementedError

    @app.post("/chat")
    def chat(yeu_cau: YeuCauHoi) -> TraLoi:
        # TODO: gọi llm.goi(...), đo thời gian, đổi LLMKhongSanSang thành HTTPException 503
        raise NotImplementedError

    @app.post("/tom-tat")
    def tom_tat(yeu_cau: YeuCauTomTat) -> TomTat:
        # TODO (tuỳ chọn)
        raise NotImplementedError

    return app


# Ứng dụng mặc định cho `fastapi dev dich_vu.py`: gọi LM Studio; tạo client không mở kết nối nào.
app = tao_ung_dung(LMStudioClient(model=os.environ.get("LMSTUDIO_MODEL", "qwen-lab"),
                                  base_url=os.environ.get("LMSTUDIO_URL", LMSTUDIO_BASE_URL)))
