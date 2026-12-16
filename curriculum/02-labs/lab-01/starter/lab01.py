"""Khung bài thực hành LAB-01 (Tuần 1): NumPy cho AI.

Sinh viên hoàn thiện các hàm có TODO. Hàm _as_matrix đã viết sẵn, có thể dùng.
Chạy kiểm tra bản của bạn từ thư mục bài lab:
    LAB_TARGET=starter python -m pytest tests -q        (Linux/macOS/Git Bash)
    $env:LAB_TARGET="starter"; python -m pytest tests -q   (PowerShell)
Yêu cầu: không dùng vòng lặp Python cho phép toán có thể thực hiện trên mảng; không sửa mảng đầu vào.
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
    """TODO: trả về dict gồm 'shape', 'ndim', 'size' và 'dtype' (dạng chuỗi) của mảng tạo từ data.
    Gợi ý: đưa data về dạng ndarray trước khi đọc thuộc tính (xem [W18]).
    """
    raise NotImplementedError("TODO: describe_array")


def affine_transform(x, a, b) -> np.ndarray:
    """TODO: tính a*x + b theo từng phần tử (không dùng for), trả về mảng mới.
    Gợi ý: x có thể là list lồng nhau; hãy nghĩ về cách NumPy xử lý phép toán với số vô hướng (broadcasting, [W18]).
    """
    raise NotImplementedError("TODO: affine_transform")


# ---------------- Nhiệm vụ 2 (vận dụng) ----------------

def column_means(matrix) -> np.ndarray:
    """TODO: trung bình theo từng cột, (m, n) -> (n,). Dùng _as_matrix để kiểm tra đầu vào.
    Gợi ý: xem tham số axis của hàm mean trong [W18].
    """
    raise NotImplementedError("TODO: column_means")


def row_sums(matrix) -> np.ndarray:
    """TODO: tổng theo từng hàng, (m, n) -> (m,). Dùng _as_matrix để kiểm tra đầu vào."""
    raise NotImplementedError("TODO: row_sums")


def pass_statistics(scores, threshold) -> tuple[float, int, float]:
    """TODO: trả về (điểm trung bình, số điểm >= threshold, tỉ lệ đạt).
    scores phải là mảng 1 chiều, không rỗng, nếu không ném ValueError.
    Gợi ý: xem phần boolean indexing và phép so sánh mảng trong [W18].
    """
    raise NotImplementedError("TODO: pass_statistics")


# ---------------- Nhiệm vụ 3 (mở rộng) ----------------

def center_columns(matrix) -> np.ndarray:
    """TODO: trừ trung bình từng cột khỏi mọi phần tử của cột đó, dùng broadcasting.
    Gợi ý: kiểm tra shape của trung bình theo cột và quy tắc broadcasting trong [W18].
    """
    raise NotImplementedError("TODO: center_columns")
