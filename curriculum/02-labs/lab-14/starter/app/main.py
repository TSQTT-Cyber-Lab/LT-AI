"""LAB-14 — Dịch vụ FastAPI có guardrail, middleware giám sát, nhật ký không PII (KHUNG MÃ CHO SINH VIÊN).

Nhiệm vụ 2 trong README; cải biên từ bài giảng tuần 14, Ví dụ 4. Giữ nguyên tên, chữ ký, đường dẫn endpoint.
Chạy thật (cần "fastapi[standard]"): từ thư mục chứa app/ gõ `fastapi dev app/main.py`.
"""
from __future__ import annotations

import json
import logging
import math
import time
import uuid

from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field

from .guard import TU_CHOI, kiem_dau_ra, kiem_dau_vao   # import tương đối trong package app — giữ nguyên

GIA_VAO, GIA_RA = 1.50, 9.00            # USD / 1M token (Gemini 3.5 Flash theo bài giảng, kiểm lại trước khi dùng)
SO_DOAN_NGU_CANH = 2
KHOA_NHAT_KY = ("rid", "path", "status", "ms", "tok_vao", "tok_ra", "guard", "guard_ra")
logger = logging.getLogger("app.giam_sat")


def dem_token(s: str) -> int:            # cho sẵn: xấp xỉ 1 token ~ 4 ký tự (chỉ để giả lập)
    return math.ceil(len(s) / 4)


def llm_gia_lap(cau_hoi: str) -> tuple[str, int, int]:
    """Cho sẵn (bài giảng Ví dụ 4): trả (JSON thô, token vào, token ra). Câu có 'LOI' -> TimeoutError."""
    if "LOI" in cau_hoi:
        raise TimeoutError("máy chủ LLM không phản hồi")
    prompt = "SYSTEM: trợ lý CSKH ... CONTEXT: [1] ... [2] ...\nUSER: " + cau_hoi
    out = json.dumps({"tra_loi": "Đơn của bạn giao trong 2-3 ngày [1].",
                      "trich_dan": [1], "do_tin_cay": 0.82}, ensure_ascii=False)
    return out, dem_token(prompt), dem_token(out)


def chi_phi_usd(tok_vao: int, tok_ra: int, gia_vao: float = GIA_VAO, gia_ra: float = GIA_RA) -> float:
    raise NotImplementedError  # TODO


class HoiVao(BaseModel):
    cau_hoi: str = Field(min_length=1, max_length=2000)


class HoiRa(BaseModel):
    tra_loi: str
    trich_dan: list[int] = []
    chuyen_nguoi: bool = False


def tao_ung_dung(llm=llm_gia_lap, tran_chi_phi_usd: float | None = None) -> FastAPI:
    """Dựng ứng dụng. `llm(cau_hoi_da_che) -> (raw_json, tok_vao, tok_ra)`. tran_chi_phi_usd: nhiệm vụ 5 (tuỳ chọn)."""
    app = FastAPI(title="Trợ lý CSKH có guardrail (LAB-14)")
    app.state.nhat_ky = []
    app.state.chi_phi = 0.0

    # TODO: middleware @app.middleware("http") ghi mỗi yêu cầu một dòng nhật ký (README nhiệm vụ 2b)

    @app.get("/health")
    def health() -> dict:
        raise NotImplementedError  # TODO

    @app.post("/v1/hoi")
    def hoi(body: HoiVao, request: Request) -> HoiRa:
        raise NotImplementedError  # TODO: guardrail vào -> LLM -> guardrail ra (README nhiệm vụ 2a)

    return app


app = tao_ung_dung()            # ứng dụng mặc định cho `fastapi run app/main.py`
NHAT_KY = app.state.nhat_ky
