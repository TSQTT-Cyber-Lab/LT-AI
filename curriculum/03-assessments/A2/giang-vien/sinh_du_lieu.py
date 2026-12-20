"""Sinh DỮ LIỆU GIẢ LẬP cho bài giữa kỳ A2 (Phần 2) — tất định theo seed.

    python giang-vien/sinh_du_lieu.py          # chạy từ thư mục A2/

Sinh hai tệp CSV, mỗi mã đề một tệp:
  phat-cho-sinh-vien/ma-de-A/don_hang.csv   (seed 20260801) — đơn hàng thương mại điện tử bị hoàn trả
  phat-cho-sinh-vien/ma-de-B/may_bom.csv    (seed 20260802) — máy bơm trạm cấp nước gặp sự cố trong 30 ngày

Đây là dữ liệu do giảng viên tự sinh bằng mô hình xác suất đặt tay, KHÔNG phải số liệu thật của doanh nghiệp
hay trạm cấp nước nào. Quan hệ giữa các cột và nhãn được đặt có chủ đích để: (1) lớp dương chiếm khoảng 20%
(lệch lớp, Accuracy dễ gây hiểu lầm); (2) có giá trị khuyết và giá trị không hợp lệ cần làm sạch;
(3) hai đặc trưng tạo mới (một tỉ lệ, một nhị phân từ cột phân loại) mang thông tin thật về nhãn.
Chỉ dùng numpy và pandas; chạy lại cho kết quả giống hệt (byte-by-byte) trên cùng phiên bản thư viện.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

GOC = Path(__file__).resolve().parents[1]
N = 1200


def _sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))


def _dat_khuyet(rng, s: pd.Series, ti_le: float) -> pd.Series:
    s = s.astype(float).copy()
    idx = rng.choice(len(s), size=int(round(ti_le * len(s))), replace=False)
    s.iloc[idx] = np.nan
    return s


def sinh_ma_de_A(seed: int = 20260801) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    gia = np.round(np.exp(rng.normal(np.log(350), 0.6, N)), 0)               # nghìn đồng
    so_sp = rng.integers(1, 9, N)
    kc = np.round(rng.uniform(1, 60, N), 1)                                  # km
    mua = rng.poisson(8, N)
    p_hoan_ca_nhan = rng.beta(1.2, 6, N)                                      # thói quen hoàn trả (ẩn)
    hoan_truoc = rng.binomial(mua, p_hoan_ca_nhan)
    # Khách mới (chưa mua lần nào): 9 dòng (0,75%) có so_lan_mua_truoc = 0 và so_don_hoan_truoc = 0, để phép chia
    # trực tiếp ở C5 sinh NaN (0/0) như mã B. Chọn bằng bộ sinh phụ (seed + 1) nên không làm lệch dòng ngẫu nhiên chính.
    moi = np.random.default_rng(seed + 1).choice(N, 9, replace=False)
    mua[moi] = 0
    hoan_truoc[moi] = 0
    giao = np.clip(np.round(rng.gamma(3, 1.2, N)), 1, 12)                     # ngày
    danh_gia = np.round(np.clip(rng.normal(4.3, 0.35, N), 3.0, 5.0), 1)
    pt = rng.choice(["COD", "the", "vi_dien_tu"], N, p=[0.45, 0.25, 0.30])

    ty_le = hoan_truoc / (mua + 1)
    z = (-4.6 + 9.0 * ty_le + 1.8 * (pt == "COD") + 0.45 * (giao - 3)
         + 1.2 * (danh_gia < 3.9) + 0.6 * np.log(gia / 350) + 1.0 * (kc > 45))
    y = rng.binomial(1, _sigmoid(z))

    df = pd.DataFrame({
        "ma_don": [f"DH{i:04d}" for i in range(1, N + 1)],
        "gia_tri_don_k": gia, "so_san_pham": so_sp, "khoang_cach_km": kc,
        "so_lan_mua_truoc": mua, "so_don_hoan_truoc": hoan_truoc,
        "thoi_gian_giao_ngay": giao, "danh_gia_shop": danh_gia,
        "phuong_thuc_tt": pt, "hoan_tra": y,
    })
    # Giá trị không hợp lệ (lỗi nhập liệu): giá trị đơn 99999 và số sản phẩm 0
    df.loc[rng.choice(N, 14, replace=False), "gia_tri_don_k"] = 99999
    df["so_san_pham"] = df["so_san_pham"].astype(float)
    df.loc[rng.choice(N, 18, replace=False), "so_san_pham"] = 0
    # Giá trị khuyết
    df["khoang_cach_km"] = _dat_khuyet(rng, df["khoang_cach_km"], 0.06)
    df["thoi_gian_giao_ngay"] = _dat_khuyet(rng, df["thoi_gian_giao_ngay"], 0.05)
    df["danh_gia_shop"] = _dat_khuyet(rng, df["danh_gia_shop"], 0.04)
    return df


def sinh_ma_de_B(seed: int = 20260802) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    tuoi = rng.integers(3, 121, N)                                            # tháng
    gio = np.round(np.clip(rng.normal(14, 4, N), 2, 24), 1)                   # giờ/ngày
    nhiet = np.round(rng.normal(58, 8, N), 1)                                 # độ C
    rung = np.round(np.exp(rng.normal(np.log(3.0), 0.45, N)), 2)              # mm/s
    bao_tri = rng.poisson(5, N)
    p_ca_nhan = rng.beta(1.2, 5, N)
    su_co = rng.binomial(bao_tri + 2, p_ca_nhan)
    nguon = rng.choice(["luoi", "may_phat", "nang_luong_mt"], N, p=[0.5, 0.3, 0.2])
    khu = rng.choice(["Bac", "Trung", "Nam"], N)

    ty_le = su_co / (bao_tri + 1)
    z = (-4.4 + 6.0 * ty_le + 2.0 * (nguon == "may_phat") + 0.03 * (tuoi - 60)
         + 1.6 * (rung > 4.5) + 0.10 * (nhiet - 58) + 0.12 * (gio - 14))
    y = rng.binomial(1, _sigmoid(z))

    df = pd.DataFrame({
        "ma_may": [f"MB{i:04d}" for i in range(1, N + 1)],
        "tuoi_may_thang": tuoi, "gio_chay_tb_ngay": gio, "nhiet_do_tb_c": nhiet,
        "do_rung_mm_s": rung, "so_lan_bao_tri_12t": bao_tri, "so_su_co_12t": su_co,
        "nguon_dien": nguon, "khu_vuc": khu, "hong_30_ngay": y,
    })
    # Giá trị không hợp lệ: cảm biến lỗi ghi -999 cho nhiệt độ; giờ chạy > 24
    df.loc[rng.choice(N, 15, replace=False), "nhiet_do_tb_c"] = -999.0
    df.loc[rng.choice(N, 16, replace=False), "gio_chay_tb_ngay"] = 30.0
    # Giá trị khuyết
    df["do_rung_mm_s"] = _dat_khuyet(rng, df["do_rung_mm_s"], 0.06)
    df["tuoi_may_thang"] = _dat_khuyet(rng, df["tuoi_may_thang"], 0.05)
    df["nhiet_do_tb_c"] = _dat_khuyet(rng, df["nhiet_do_tb_c"], 0.04)
    return df


def main() -> None:
    a = sinh_ma_de_A()
    b = sinh_ma_de_B()
    a.to_csv(GOC / "phat-cho-sinh-vien" / "ma-de-A" / "don_hang.csv", index=False)
    b.to_csv(GOC / "phat-cho-sinh-vien" / "ma-de-B" / "may_bom.csv", index=False)
    for ten, df, nhan in (("A", a, "hoan_tra"), ("B", b, "hong_30_ngay")):
        print(f"Mã đề {ten}: {df.shape}, tỉ lệ nhãn 1 = {df[nhan].mean():.4f}, "
              f"ô khuyết = {int(df.isna().sum().sum())}")


if __name__ == "__main__":
    main()
