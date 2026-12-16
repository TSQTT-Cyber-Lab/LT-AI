"""Lời giải tham khảo — LAB-01 (Tuần 1): NumPy cho AI.

Quy ước chung:
- Mọi hàm KHÔNG thay đổi mảng đầu vào; kết quả là mảng mới.
- Dùng phép toán mảng (phần tử, broadcasting, tham số axis) thay cho vòng lặp Python.
- Nền tảng kiến thức: thuộc tính ndarray, phép toán theo phần tử, axis, broadcasting [W18];
  NumPy phục vụ tính toán mảng đa chiều hiệu năng cao [S01, Module 1.2].
"""
from __future__ import annotations

import numpy as np


def _as_matrix(matrix) -> np.ndarray:
    """Chuyển đầu vào thành mảng float 2 chiều có ít nhất một hàng; ném ValueError nếu không hợp lệ."""
    arr = np.asarray(matrix, dtype=float)
    if arr.ndim != 2 or arr.shape[0] == 0:
        raise ValueError("matrix phải là mảng 2 chiều có ít nhất một hàng")
    return arr


# ---------------- Nhiệm vụ 1 (cơ bản) ----------------

def describe_array(data) -> dict:
    """Trả về dict gồm 'shape' (tuple), 'ndim', 'size' (int) và 'dtype' (chuỗi) của mảng tạo từ data."""
    arr = np.asarray(data)  # chấp nhận list lồng nhau hoặc ndarray
    return {
        "shape": arr.shape,
        "ndim": arr.ndim,
        "size": arr.size,
        "dtype": str(arr.dtype),
    }


def affine_transform(x, a, b) -> np.ndarray:
    """Tính a*x + b theo từng phần tử, không dùng vòng lặp Python.

    x là list hoặc mảng (1 hoặc nhiều chiều); trả về mảng mới, x không bị sửa.
    """
    return np.asarray(x) * a + b


# ---------------- Nhiệm vụ 2 (vận dụng) ----------------

def column_means(matrix) -> np.ndarray:
    """Trung bình theo từng cột: ma trận (m, n) -> mảng (n,). Ném ValueError nếu đầu vào không hợp lệ."""
    return _as_matrix(matrix).mean(axis=0)  # axis=0: gộp theo chiều hàng, giữ lại từng cột


def row_sums(matrix) -> np.ndarray:
    """Tổng theo từng hàng: ma trận (m, n) -> mảng (m,). Ném ValueError nếu đầu vào không hợp lệ."""
    return _as_matrix(matrix).sum(axis=1)  # axis=1: gộp theo chiều cột, giữ lại từng hàng


def pass_statistics(scores, threshold) -> tuple[float, int, float]:
    """Trả về (điểm trung bình, số phần tử >= threshold, tỉ lệ đạt).

    scores phải là mảng 1 chiều, không rỗng; ngưỡng so sánh là >= (bao gồm bằng ngưỡng).
    """
    arr = np.asarray(scores, dtype=float)
    if arr.ndim != 1 or arr.size == 0:
        raise ValueError("scores phải là mảng 1 chiều, không rỗng")
    mask = arr >= threshold  # mảng True/False theo từng phần tử
    count = int(np.count_nonzero(mask))  # True được tính là 1
    return float(arr.mean()), count, count / arr.size


# ---------------- Nhiệm vụ 3 (mở rộng) ----------------

def center_columns(matrix) -> np.ndarray:
    """Căn giữa từng cột: trừ trung bình của cột khỏi mọi phần tử của cột đó.

    arr.mean(axis=0) có shape (n,); phép trừ broadcast vector này lên từng hàng của ma trận (m, n).
    Kết quả có trung bình từng cột xấp xỉ 0.
    """
    arr = _as_matrix(matrix)
    return arr - arr.mean(axis=0)
