"""LAB-14 — Dịch vụ FastAPI có guardrail, middleware giám sát và nhật ký không PII (LỜI GIẢI THAM KHẢO).

Cải biên từ bài giảng tuần 14, Ví dụ 4. Khác bài giảng:
  - ứng dụng dựng bằng hàm tao_ung_dung(llm, ...) để test thay LLM giả lập (như LAB-10);
  - nhật ký riêng cho từng ứng dụng (app.state.nhat_ky), thêm khoá guard_ra, đồng thời ghi một dòng JSON
    vào logger "app.giam_sat"; middleware vẫn ghi nhật ký khi endpoint ném ngoại lệ (status 500);
  - tuỳ chọn: trần chi phí cứng (nhiệm vụ 5) [W132].
Chạy thật: từ thư mục chứa app/ gõ `fastapi dev app/main.py` (cần gói "fastapi[standard]") [W136].
"""
from __future__ import annotations

import json
import logging
import math
import time
import uuid

from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field

from .guard import TU_CHOI, kiem_dau_ra, kiem_dau_vao   # import tương đối trong package app [W159]

GIA_VAO, GIA_RA = 1.50, 9.00            # USD / 1M token, Gemini 3.5 Flash theo [W95]; kiểm lại trước khi dùng
SO_DOAN_NGU_CANH = 2                     # số đoạn RAG giả lập trong prompt của llm_gia_lap
KHOA_NHAT_KY = ("rid", "path", "status", "ms", "tok_vao", "tok_ra", "guard", "guard_ra")
logger = logging.getLogger("app.giam_sat")


def dem_token(s: str) -> int:            # xấp xỉ 1 token ~ 4 ký tự (chỉ để giả lập) [W146]
    return math.ceil(len(s) / 4)


def llm_gia_lap(cau_hoi: str) -> tuple[str, int, int]:
    """LLM giả lập (bài giảng Ví dụ 4): trả (JSON thô, token vào, token ra). Câu có 'LOI' -> TimeoutError."""
    if "LOI" in cau_hoi:
        raise TimeoutError("máy chủ LLM không phản hồi")
    prompt = "SYSTEM: trợ lý CSKH ... CONTEXT: [1] ... [2] ...\nUSER: " + cau_hoi
    out = json.dumps({"tra_loi": "Đơn của bạn giao trong 2-3 ngày [1].",
                      "trich_dan": [1], "do_tin_cay": 0.82}, ensure_ascii=False)
    return out, dem_token(prompt), dem_token(out)


def chi_phi_usd(tok_vao: int, tok_ra: int, gia_vao: float = GIA_VAO, gia_ra: float = GIA_RA) -> float:
    """c = (T_vào * p_vào + T_ra * p_ra) / 10^6 (bài giảng mục 3.7) [W95][W145]."""
    if tok_vao < 0 or tok_ra < 0 or gia_vao < 0 or gia_ra < 0:
        raise ValueError("token và giá không được âm")
    return (tok_vao * gia_vao + tok_ra * gia_ra) / 1e6


class HoiVao(BaseModel):
    cau_hoi: str = Field(min_length=1, max_length=2000)


class HoiRa(BaseModel):
    tra_loi: str
    trich_dan: list[int] = []
    chuyen_nguoi: bool = False


def tao_ung_dung(llm=llm_gia_lap, tran_chi_phi_usd: float | None = None) -> FastAPI:
    """Dựng ứng dụng. `llm(cau_hoi_da_che) -> (raw_json, tok_vao, tok_ra)`."""
    app = FastAPI(title="Trợ lý CSKH có guardrail (LAB-14)")
    app.state.nhat_ky = []                      # thay bằng hệ thống log/metrics thật khi triển khai
    app.state.chi_phi = 0.0

    @app.middleware("http")
    async def giam_sat(request: Request, call_next):
        # Middleware chạy với MỌI yêu cầu; đo bằng perf_counter [W137]. Không ghi văn bản người dùng (LLM02) [W130].
        request.state.tok_vao = request.state.tok_ra = 0
        request.state.guard = request.state.guard_ra = "-"
        rid = uuid.uuid4().hex[:8]
        t0 = time.perf_counter()
        status = 500
        try:
            response = await call_next(request)
            status = response.status_code
            response.headers["X-Request-ID"] = rid
            return response
        finally:                                   # vẫn ghi khi endpoint ném ngoại lệ (lỗi 5xx phải được đếm)
            ban_ghi = {"rid": rid, "path": request.url.path, "status": status,
                       "ms": round((time.perf_counter() - t0) * 1000, 2),
                       "tok_vao": request.state.tok_vao, "tok_ra": request.state.tok_ra,
                       "guard": request.state.guard, "guard_ra": request.state.guard_ra}
            app.state.nhat_ky.append(ban_ghi)
            logger.info(json.dumps(ban_ghi, ensure_ascii=False))

    @app.get("/health")
    def health() -> dict:
        return {"trang_thai": "ok"}

    @app.post("/v1/hoi")
    def hoi(body: HoiVao, request: Request) -> HoiRa:
        g = kiem_dau_vao(body.cau_hoi)
        request.state.guard = g["quyet_dinh"]
        if g["quyet_dinh"] == "chan":              # bị chặn: không gọi LLM, 0 token [W132]
            return HoiRa(tra_loi=TU_CHOI, chuyen_nguoi=True)
        if tran_chi_phi_usd is not None and app.state.chi_phi >= tran_chi_phi_usd:
            raise HTTPException(status_code=503, detail="Đã chạm trần chi phí")   # nhiệm vụ 5 (tuỳ chọn)
        try:
            raw, tv, tr = llm(g["van_ban"])         # chỉ gửi văn bản ĐÃ CHE PII ra nhà cung cấp [W130]
        except TimeoutError:
            raise HTTPException(status_code=503, detail="LLM tạm thời không phản hồi")
        request.state.tok_vao, request.state.tok_ra = tv, tr
        app.state.chi_phi += chi_phi_usd(tv, tr)
        qd, _ = kiem_dau_ra(raw, so_doan=SO_DOAN_NGU_CANH)
        request.state.guard_ra = qd
        if qd != "tra_loi":
            return HoiRa(tra_loi=TU_CHOI, chuyen_nguoi=True)
        o = json.loads(raw)
        return HoiRa(tra_loi=o["tra_loi"], trich_dan=o["trich_dan"])

    return app


app = tao_ung_dung()            # ứng dụng mặc định cho `fastapi run app/main.py`
NHAT_KY = app.state.nhat_ky     # tên như bài giảng Ví dụ 4
