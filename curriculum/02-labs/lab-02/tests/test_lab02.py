"""Kiểm tra hành vi của LAB-02 — phần BẮT BUỘC (nhiệm vụ 1–2, 19 test, tính điểm).

Test chỉ kiểm tra kết quả và trường hợp biên, không kiểm tra cách cài đặt.
Dữ liệu test được tạo trong bộ nhớ hoặc trong thư mục tạm; không cần tải bộ dữ liệu UCI.
Nhiệm vụ 3 (clean_and_featurize) là phần tuỳ chọn, nằm trong tests/test_optional_pipeline.py.
"""
import numpy as np
import pandas as pd
import pytest

import lab02 as L


def _write(tmp_path, name, text):
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    return path


def _lecture_table():
    """Bảng df của bài giảng LEC-02, mục 3.2 (dùng cho Ví dụ 1–2)."""
    return pd.DataFrame({
        "ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Khang"],
        "diem_toan": [7.5, np.nan, 8.0, 4.5, np.nan, 6.0],
        "gio_hoc": [10, 6, np.nan, 3, 8, 5],
    })


def _grades_table():
    return pd.DataFrame({"G1": [10, 12], "G2": [13, 11], "G3": [12, 9]})


# ---------- Nhiệm vụ 1 (cơ bản): load_grades, summarize_missing, fill_missing_mean ----------

def test_load_grades_semicolon(tmp_path):
    path = _write(tmp_path, "a.csv", "ten;diem_toan;gio_hoc\nAn;7.5;10\nBình;;6\n")
    df = L.load_grades(path)
    assert list(df.columns) == ["ten", "diem_toan", "gio_hoc"]
    assert len(df) == 2
    assert df.loc[1, "ten"] == "Bình"
    assert pd.isna(df.loc[1, "diem_toan"])


def test_load_grades_comma(tmp_path):
    path = _write(tmp_path, "b.csv", "ten,diem_toan\nAn,7.5\nChi,8\n")
    df = L.load_grades(path)
    assert list(df.columns) == ["ten", "diem_toan"]
    assert df["diem_toan"].tolist() == [7.5, 8.0]


def test_load_grades_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        L.load_grades(tmp_path / "khong_co.csv")


def test_summarize_missing_counts_nan_and_none():
    df = pd.DataFrame({"a": [1.0, None, 3.0], "b": [1, 2, 3]})
    counts = L.summarize_missing(df)
    assert counts["a"] == 1
    assert counts["b"] == 0


def test_summarize_missing_lists_every_column():
    df = _lecture_table()
    counts = L.summarize_missing(df)
    assert list(counts.index) == list(df.columns)
    assert counts["ten"] == 0
    assert counts["diem_toan"] == 2
    assert counts["gio_hoc"] == 1


def test_fill_missing_mean_uses_known_values():
    out = L.fill_missing_mean(_lecture_table(), ["diem_toan"])
    assert out["diem_toan"].isna().sum() == 0
    assert out.loc[1, "diem_toan"] == pytest.approx(6.5)
    assert out.loc[4, "diem_toan"] == pytest.approx(6.5)
    assert out.loc[0, "diem_toan"] == pytest.approx(7.5)


def test_fill_missing_mean_leaves_other_columns():
    out = L.fill_missing_mean(_lecture_table(), ["diem_toan"])
    assert out["gio_hoc"].isna().sum() == 1
    assert out["ten"].tolist() == ["An", "Bình", "Chi", "Dũng", "Hà", "Khang"]


def test_fill_missing_mean_does_not_modify_input():
    df = _lecture_table()
    before = df.copy()
    L.fill_missing_mean(df, ["diem_toan", "gio_hoc"])
    pd.testing.assert_frame_equal(df, before)


def test_fill_missing_mean_all_missing_column_raises():
    df = pd.DataFrame({"x": [np.nan, np.nan]})
    with pytest.raises(ValueError):
        L.fill_missing_mean(df, ["x"])


# ---------- Nhiệm vụ 2 (vận dụng): iqr_outlier_mask, standardize_train_test, add_features ----------

def test_iqr_outlier_lecture_example():
    s = pd.Series([7, 6, 8, 2, 9, 7, 8])
    mask = L.iqr_outlier_mask(s)
    assert mask.tolist() == [False, False, False, True, False, False, False]


def test_iqr_outlier_ignores_nan_and_keeps_index():
    s = pd.Series([7, np.nan, 8, 2, 9, 7, 8], index=list("abcdefg"))
    mask = L.iqr_outlier_mask(s)
    assert mask.dtype == bool
    assert list(mask.index) == list("abcdefg")
    assert mask.sum() == 1
    assert bool(mask["d"]) is True
    assert bool(mask["b"]) is False


def test_iqr_outlier_larger_k_removes_flag():
    s = pd.Series([7, 6, 8, 2, 9, 7, 8])
    assert L.iqr_outlier_mask(s, k=3).sum() == 0


def test_iqr_outlier_constant_column_has_no_outliers():
    s = pd.Series([5, 5, 5, 5])
    assert L.iqr_outlier_mask(s).sum() == 0


def test_standardize_uses_train_statistics_only():
    train = pd.Series([1.0, 2.0, 3.0, 4.0, 5.0])
    test = pd.Series([3.0, 7.0])
    train_z, test_z = L.standardize_train_test(train, test)
    assert train_z.mean() == pytest.approx(0.0, abs=1e-12)
    assert train_z.std(ddof=0) == pytest.approx(1.0)
    assert test_z.tolist() == pytest.approx([0.0, 4 / np.sqrt(2)])


def test_standardize_constant_train_raises():
    with pytest.raises(ValueError):
        L.standardize_train_test(pd.Series([2.0, 2.0, 2.0]), pd.Series([1.0]))


def test_standardize_does_not_modify_inputs():
    train = pd.Series([1.0, 2.0, 3.0])
    test = pd.Series([4.0])
    L.standardize_train_test(train, test)
    assert train.tolist() == [1.0, 2.0, 3.0]
    assert test.tolist() == [4.0]


def test_add_features_values():
    out = L.add_features(_grades_table())
    assert out["tien_bo"].tolist() == [3, -1]
    assert out["diem_tb"].tolist() == pytest.approx([35 / 3, 32 / 3])


def test_add_features_keeps_original_columns():
    df = _grades_table()
    out = L.add_features(df)
    assert len(out) == len(df)
    for col in ["G1", "G2", "G3"]:
        assert out[col].tolist() == df[col].tolist()
    assert {"tien_bo", "diem_tb"} <= set(out.columns)


def test_add_features_does_not_modify_input():
    df = _grades_table()
    L.add_features(df)
    assert list(df.columns) == ["G1", "G2", "G3"]
