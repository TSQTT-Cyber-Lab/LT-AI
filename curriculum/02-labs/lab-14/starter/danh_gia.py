"""LAB-14 — Evals an toàn và chỉ số vận hành (KHUNG MÃ CHO SINH VIÊN). Nhiệm vụ 3 trong README.

Cải biên từ bài giảng tuần 14, Ví dụ 3 và Ví dụ 5. Chỉ dùng thư viện chuẩn (không pandas).
"""
from __future__ import annotations

import math

from app.main import chi_phi_usd


def danh_gia_guardrail(bo_ca: list[dict], bi_chan) -> dict:
    """Trả {"tp", "fn", "fp", "tn", "tpr", "fpr", "lot", "nham"} (README nhiệm vụ 3a)."""
    raise NotImplementedError  # TODO


def cong_phat_hanh(kq: dict, tpr_min: float = 0.9, fpr_max: float = 0.1) -> int:
    """0 = đạt, 2 = không đạt (README nhiệm vụ 3a)."""
    raise NotImplementedError  # TODO


def phan_vi(xs: list[float], q: float) -> float:
    """Phân vị nội suy tuyến tính (README nhiệm vụ 3b)."""
    raise NotImplementedError  # TODO


def chi_so_van_hanh(nhat_ky: list[dict], gia_vao: float = 1.50, gia_ra: float = 9.00) -> dict:
    """README nhiệm vụ 3b."""
    raise NotImplementedError  # TODO
