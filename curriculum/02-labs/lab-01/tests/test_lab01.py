"""Kiểm tra hành vi của LAB-01 — phần BẮT BUỘC (nhiệm vụ 1–2, 21 test, tính điểm).

Test chỉ kiểm tra kết quả và trường hợp biên, không kiểm tra cách cài đặt.
Nhiệm vụ 3 (center_columns) là phần tuỳ chọn, nằm trong tests/test_optional_center_columns.py.
"""
import numpy as np
import pytest

import lab01 as L


# ---------- Nhiệm vụ 1 (cơ bản): describe_array, affine_transform ----------

def test_describe_array_2d():
    data = [[1, 2, 3], [4, 5, 6]]
    info = L.describe_array(data)
    assert info["shape"] == (2, 3)
    assert info["ndim"] == 2
    assert info["size"] == 6
    assert info["dtype"] == str(np.asarray(data).dtype)


def test_describe_array_1d_float():
    info = L.describe_array([1.5, 2.5])
    assert info["shape"] == (2,)
    assert info["ndim"] == 1
    assert info["size"] == 2
    assert info["dtype"] == "float64"


def test_describe_array_empty():
    info = L.describe_array([])
    assert info["shape"] == (0,)
    assert info["size"] == 0


def test_describe_array_has_exact_keys():
    assert set(L.describe_array([1, 2])) == {"shape", "ndim", "size", "dtype"}


def test_affine_transform_list_input():
    out = L.affine_transform([1, 2, 3, 4], 2, 1)
    np.testing.assert_array_equal(out, np.array([3, 5, 7, 9]))


def test_affine_transform_returns_new_ndarray():
    x = np.array([1, 2, 3])
    out = L.affine_transform(x, 2, 1)
    assert isinstance(out, np.ndarray)
    assert out is not x
    np.testing.assert_array_equal(x, np.array([1, 2, 3]))


def test_affine_transform_2d_elementwise():
    m = np.array([[1, 2], [3, 4]])
    out = L.affine_transform(m, -1, 0)
    assert out.shape == (2, 2)
    np.testing.assert_array_equal(out, -m)


def test_affine_transform_float_coefficients():
    out = L.affine_transform([0, 1, 2], 0.5, -1)
    np.testing.assert_allclose(out, [-1.0, -0.5, 0.0])


def test_affine_transform_empty_input():
    out = L.affine_transform([], 2, 1)
    assert out.size == 0


# ---------- Nhiệm vụ 2 (vận dụng): axis, điều kiện, đếm ----------

def test_column_means_basic():
    np.testing.assert_allclose(L.column_means([[1, 2], [3, 6]]), [2.0, 4.0])


def test_column_means_single_row():
    np.testing.assert_allclose(L.column_means([[5, 7, 9]]), [5.0, 7.0, 9.0])


def test_column_means_rejects_1d():
    with pytest.raises(ValueError):
        L.column_means([1, 2, 3])


def test_column_means_rejects_no_rows():
    with pytest.raises(ValueError):
        L.column_means(np.zeros((0, 3)))


def test_row_sums_basic():
    np.testing.assert_allclose(L.row_sums([[1, 1], [2, 2]]), [2.0, 4.0])


def test_row_sums_matches_numpy_on_random_matrix():
    rng = np.random.default_rng(0)
    m = rng.integers(0, 10, size=(4, 5))
    np.testing.assert_array_equal(L.row_sums(m), m.sum(axis=1))


def test_row_sums_rejects_3d():
    with pytest.raises(ValueError):
        L.row_sums(np.zeros((2, 2, 2)))
    with pytest.raises(ValueError):        # ma trận 0 hàng cũng không hợp lệ
        L.row_sums(np.zeros((0, 3)))


def test_pass_statistics_example_class():
    scores = [7.5, 4.0, 8.5, 6.0, 9.0, 3.5]
    mean, count, rate = L.pass_statistics(scores, 5)
    assert mean == pytest.approx(38.5 / 6)
    assert count == 4
    assert rate == pytest.approx(4 / 6)


def test_pass_statistics_threshold_is_inclusive():
    mean, count, rate = L.pass_statistics([5.0, 4.9], 5)
    assert count == 1
    assert rate == pytest.approx(0.5)


def test_pass_statistics_none_pass():
    mean, count, rate = L.pass_statistics([1, 2, 3], 10)
    assert mean == pytest.approx(2.0)
    assert count == 0
    assert rate == 0.0


def test_pass_statistics_rejects_empty():
    with pytest.raises(ValueError):
        L.pass_statistics([], 5)


def test_pass_statistics_rejects_2d():
    with pytest.raises(ValueError):
        L.pass_statistics([[1, 2], [3, 4]], 2)
