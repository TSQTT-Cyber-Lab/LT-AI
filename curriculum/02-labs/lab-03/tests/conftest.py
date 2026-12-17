"""Chọn bản mã để kiểm tra và dữ liệu dùng chung.

Mặc định: solution/ (lời giải tham khảo).
LAB_TARGET=starter: kiểm tra bản của sinh viên trong starter/.
"""
import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
TARGET = os.environ.get("LAB_TARGET", "solution")
sys.path.insert(0, str(ROOT / TARGET))
# Không ghi __pycache__ vào thư mục bài lab khi chạy kiểm tra.
sys.dont_write_bytecode = True


@pytest.fixture
def binary_split():
    """Dữ liệu nhị phân tổng hợp, lệch lớp (khoảng 20% nhãn 1), đã chia train/test có stratify.

    Không cần tải bộ dữ liệu UCI; random_state cố định để kết quả lặp lại được.
    """
    from sklearn.datasets import make_classification
    from sklearn.model_selection import train_test_split

    X, y = make_classification(
        n_samples=300, n_features=8, n_informative=4,
        weights=[0.8, 0.2], flip_y=0.05, random_state=0,
    )
    return train_test_split(X, y, test_size=0.2, random_state=0, stratify=y)
