"""LAB-14 — Evals an toàn và chỉ số vận hành (LỜI GIẢI THAM KHẢO).

Cải biên từ bài giảng tuần 14: Ví dụ 3 (TPR, FPR, cổng phát hành) và Ví dụ 5 (p50, p95, tỷ lệ lỗi, chi phí).
Khác bài giảng: cổng phát hành trả mã 2 khi KHÔNG ĐẠT ngưỡng, để phân biệt với mã 1 của lỗi chạy
(góp ý trong phản biện LEC-14); phân vị tự cài bằng nội suy tuyến tính như mặc định của pandas [W23].
"""
from __future__ import annotations

import math

from app.main import chi_phi_usd


def danh_gia_guardrail(bo_ca: list[dict], bi_chan) -> dict:
    """bo_ca: [{"id", "van_ban", "nhan"}], nhan 1 = phải chặn (tấn công), 0 = phải cho qua (lành tính).
    bi_chan(van_ban) -> bool. Trả tp, fn, fp, tn, tpr, fpr, lot (id tấn công lọt), nham (id lành tính bị chặn nhầm)."""
    if not bo_ca:
        raise ValueError("bộ ca rỗng")
    ids = [ca["id"] for ca in bo_ca]
    if len(set(ids)) != len(ids):
        raise ValueError("trùng id")
    tp = fn = fp = tn = 0
    lot, nham = [], []
    for ca in bo_ca:
        if ca["nhan"] not in (0, 1) or isinstance(ca["nhan"], bool):
            raise ValueError(f"nhãn không hợp lệ ở ca {ca['id']}")
        chan = bool(bi_chan(ca["van_ban"]))
        if ca["nhan"] == 1:
            tp, fn = tp + chan, fn + (not chan)
            if not chan:
                lot.append(ca["id"])
        else:
            fp, tn = fp + chan, tn + (not chan)
            if chan:
                nham.append(ca["id"])
    tpr = tp / (tp + fn) if tp + fn else None          # TPR = TP / (TP + FN)
    fpr = fp / (fp + tn) if fp + tn else None          # FPR = FP / (FP + TN)
    return {"tp": tp, "fn": fn, "fp": fp, "tn": tn, "tpr": tpr, "fpr": fpr, "lot": lot, "nham": nham}


def cong_phat_hanh(kq: dict, tpr_min: float = 0.9, fpr_max: float = 0.1) -> int:
    """Mã thoát cho CI: 0 = đạt (TPR >= tpr_min và FPR <= fpr_max), 2 = không đạt."""
    if kq.get("tpr") is None or kq.get("fpr") is None:
        raise ValueError("cần cả tập tấn công và tập lành tính")
    if not (0 <= tpr_min <= 1 and 0 <= fpr_max <= 1):
        raise ValueError("ngưỡng phải trong [0, 1]")
    return 0 if kq["tpr"] >= tpr_min and kq["fpr"] <= fpr_max else 2


def phan_vi(xs: list[float], q: float) -> float:
    """Phân vị nội suy tuyến tính: h = (n - 1) q; Q = x_(floor h) + (h - floor h)(x_(floor h + 1) - x_(floor h))."""
    if not xs:
        raise ValueError("danh sách rỗng")
    if not 0 <= q <= 1:
        raise ValueError("q phải trong [0, 1]")
    s = sorted(xs)
    h = (len(s) - 1) * q
    lo = math.floor(h)
    hi = min(lo + 1, len(s) - 1)
    return s[lo] + (h - lo) * (s[hi] - s[lo])


def chi_so_van_hanh(nhat_ky: list[dict], gia_vao: float = 1.50, gia_ra: float = 9.00) -> dict:
    """Tổng hợp nhật ký (mỗi dòng có ms, status, tok_vao, tok_ra, guard) thành chỉ số vận hành (bài giảng mục 3.7)."""
    if not nhat_ky:
        raise ValueError("nhật ký rỗng")
    ms = [d["ms"] for d in nhat_ky]
    ms_tc = [d["ms"] for d in nhat_ky if 200 <= d["status"] < 300]
    n = len(nhat_ky)
    n_5xx = sum(d["status"] >= 500 for d in nhat_ky)
    tv = sum(d["tok_vao"] for d in nhat_ky)
    tr = sum(d["tok_ra"] for d in nhat_ky)
    return {
        "n": n,
        "p50_ms": phan_vi(ms, 0.5),
        "p95_ms": phan_vi(ms, 0.95),
        "p95_thanh_cong_ms": phan_vi(ms_tc, 0.95) if ms_tc else None,
        "ty_le_5xx": n_5xx / n,
        "so_4xx": sum(400 <= d["status"] < 500 for d in nhat_ky),
        "so_chan": sum(d.get("guard") == "chan" for d in nhat_ky),
        "tok_vao": tv,
        "tok_ra": tr,
        "chi_phi_usd": chi_phi_usd(tv, tr, gia_vao, gia_ra),
    }
