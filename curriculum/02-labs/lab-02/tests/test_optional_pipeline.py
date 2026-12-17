"""Kiểm tra LAB-02 — nhiệm vụ 3 (TUỲ CHỌN, 6 test, không tính vào điểm bắt buộc).

Test này gọi các hàm của nhiệm vụ 1–2 nên chỉ chạy đúng khi các hàm đó đã đúng.
"""
import numpy as np
import pandas as pd

import lab02 as L


def _sample():
    """8 sinh viên: G1, G2, G3 có 3 ô thiếu; absences có một giá trị bất thường (40)."""
    return pd.DataFrame({
        "G1": [10, np.nan, 12, 8, 11, 9, 10, 10],
        "G2": [11, 12, np.nan, 9, 12, 10, 11, 10],
        "G3": [11, 12, 13, 9, np.nan, 10, 12, 10],
        "absences": [2, 3, 4, 3, 2, 3, 4, 40],
    })


def test_pipeline_keeps_all_rows():
    out, _ = L.clean_and_featurize(_sample())
    assert len(out) == 8


def test_pipeline_report_has_exact_keys():
    _, report = L.clean_and_featurize(_sample())
    assert set(report) == {"so_dong_vao", "so_dong_ra", "thieu_truoc", "thieu_sau", "ngoai_lai_absences"}


def test_pipeline_counts_missing_before_and_after():
    _, report = L.clean_and_featurize(_sample())
    assert report["thieu_truoc"] == 3
    assert report["thieu_sau"] == 0
    assert report["so_dong_vao"] == 8
    assert report["so_dong_ra"] == 8


def test_pipeline_adds_features():
    out, _ = L.clean_and_featurize(_sample())
    assert {"tien_bo", "diem_tb"} <= set(out.columns)
    assert out["tien_bo"].iloc[0] == 1  # G2 - G1 = 11 - 10


def test_pipeline_counts_absence_outliers():
    _, report = L.clean_and_featurize(_sample())
    assert report["ngoai_lai_absences"] == 1


def test_pipeline_does_not_modify_input():
    df = _sample()
    before = df.copy()
    L.clean_and_featurize(df)
    pd.testing.assert_frame_equal(df, before)
