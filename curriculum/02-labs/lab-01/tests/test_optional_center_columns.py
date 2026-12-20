"""Kiểm tra PHẦN TUỲ CHỌN của LAB-01 — nhiệm vụ 3 (center_columns), 6 test.

Phần này KHÔNG tính vào điểm bắt buộc (đề cương học phần mục 5.1: phần mở rộng là tuỳ chọn).
Chạy riêng: python -m pytest tests/test_optional_center_columns.py -q
"""
import numpy as np
import pytest

import lab01 as L


def test_center_columns_basic():
    out = L.center_columns([[1, 2], [3, 6]])
    np.testing.assert_allclose(out, [[-1.0, -2.0], [1.0, 2.0]])


def test_center_columns_column_means_are_zero():
    rng = np.random.default_rng(1)
    m = rng.normal(size=(5, 3))
    out = L.center_columns(m)
    np.testing.assert_allclose(out.mean(axis=0), 0.0, atol=1e-12)


def test_center_columns_constant_column_becomes_zero():
    out = L.center_columns([[2, 7], [2, 9]])
    np.testing.assert_allclose(out[:, 0], [0.0, 0.0])
    np.testing.assert_allclose(out[:, 1], [-1.0, 1.0])


def test_center_columns_does_not_modify_input():
    x = np.array([[1.0, 2.0], [3.0, 6.0]])
    before = x.copy()
    L.center_columns(x)
    np.testing.assert_array_equal(x, before)


def test_center_columns_single_row_gives_zeros():
    out = L.center_columns([[4, 5]])
    assert out.shape == (1, 2)
    np.testing.assert_allclose(out, np.zeros((1, 2)))


def test_center_columns_rejects_1d():
    with pytest.raises(ValueError):
        L.center_columns([1, 2, 3])
    with pytest.raises(ValueError):        # ma trận 0 hàng cũng không hợp lệ
        L.center_columns(np.zeros((0, 3)))
