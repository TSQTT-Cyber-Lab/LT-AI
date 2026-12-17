"""Kiểm tra nhiệm vụ 5B (tuỳ chọn, không tính vào 10 điểm): softmax và self-attention.

Đối chiếu với Ví dụ 2 của LEC-05 (mục 4), dung sai 1e-3.
Chạy: LAB_TARGET=starter python -m pytest tests/test_optional_attention.py -q
"""
import pytest

from lab05 import scaled_dot_product_attention, softmax

I2 = [[1.0, 0.0], [0.0, 1.0]]


def test_softmax_sums_to_one_and_matches_example():
    # Hàng 1 của Ví dụ 2: [1/sqrt(2), 0] -> [0.6698, 0.3302]
    row = softmax([0.70710678, 0.0])
    assert sum(row) == pytest.approx(1.0)
    assert row == pytest.approx([0.6698, 0.3302], abs=1e-3)


def test_attention_matches_lecture_example():
    # Ví dụ 2 của LEC-05: Q = K = I, V = [[1, 2], [3, 4]] -> [[1.660, 2.660], [2.340, 3.340]]
    out = scaled_dot_product_attention(I2, I2, [[1.0, 2.0], [3.0, 4.0]])
    # pytest.approx không nhận cấu trúc lồng, nên so sánh từng phần tử đã làm phẳng.
    flat_out = [x for row in out for x in row]
    assert flat_out == pytest.approx([1.660, 2.660, 2.340, 3.340], abs=1e-3)


def test_identity_values_return_attention_weights():
    # Câu 5 của LEC-05: V = I thì đầu ra chính là ma trận trọng số; hàng 1 ~ [0.670, 0.330].
    out = scaled_dot_product_attention(I2, I2, I2)
    assert out[0] == pytest.approx([0.670, 0.330], abs=1e-3)


def test_attention_rejects_q_k_dimension_mismatch():
    with pytest.raises(ValueError):
        scaled_dot_product_attention(I2, [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0]], I2)


def test_attention_rejects_k_v_row_mismatch():
    with pytest.raises(ValueError):
        scaled_dot_product_attention(I2, I2, [[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]])
