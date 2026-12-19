"""Khung bài thực hành LAB-03 (Tuần 3): Machine Learning với scikit-learn và đánh giá mô hình.

Sinh viên hoàn thiện các hàm có TODO (giữ nguyên tên và chữ ký hàm).
Quy ước: nhãn nhị phân là 0/1, nhãn 1 là lớp dương (positive).
Chạy kiểm tra bản của bạn từ thư mục bài lab:
    LAB_TARGET=starter python -m pytest tests/test_lab03.py -q      (Linux/macOS/Git Bash)
    $env:LAB_TARGET="starter"; python -m pytest tests/test_lab03.py -q   (PowerShell)
Đề bài và tiêu chí chấm nằm trong README.md của bài lab.
"""
from __future__ import annotations

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier


def _checked_pair(y_true, y_pred):
    """Tiện ích có sẵn: kiểm tra hai dãy nhãn nhị phân, trả về hai mảng số nguyên một chiều."""
    t = np.asarray(y_true)
    p = np.asarray(y_pred)
    if t.ndim != 1 or p.ndim != 1:
        raise ValueError("y_true và y_pred phải là dãy một chiều")
    if t.shape != p.shape:
        raise ValueError("y_true và y_pred phải cùng độ dài")
    for name, arr in (("y_true", t), ("y_pred", p)):
        if not np.isin(arr, [0, 1]).all():
            raise ValueError(f"{name} chỉ được chứa nhãn 0 hoặc 1")
    return t.astype(int), p.astype(int)


# ---------------- Nhiệm vụ 1 (cơ bản) ----------------

def confusion_counts(y_true, y_pred):
    """TODO: trả về (TN, FP, FN, TP) của bài toán nhị phân.
    Gợi ý: hàng là nhãn thật, cột là nhãn dự đoán [W26, mục 3.4.4.6]. Dùng _checked_pair để kiểm tra đầu vào.
    """
    raise NotImplementedError("TODO: confusion_counts")


def binary_metrics(y_true, y_pred):
    """TODO: trả về dict với khoá accuracy, precision, recall, f1 tính từ ma trận nhầm lẫn.
    Yêu cầu: khi mẫu số bằng 0 thì chỉ số bằng 0.0; không có mẫu nào thì ném ValueError.
    Gợi ý: công thức ở [W26, mục 3.4.4.2 và 3.4.4.9]; F1 = 2TP / (2TP + FP + FN).
    """
    raise NotImplementedError("TODO: binary_metrics")


def diagnose_fit(train_score, test_score, gap=0.10, low=0.70):
    """TODO: trả về "overfitting", "underfitting" hoặc "hop_ly" từ điểm train và test (tỉ lệ trong [0, 1]).
    Quy tắc: train - test > gap -> overfitting; cả hai < low -> underfitting; còn lại -> hop_ly.
    Ném ValueError nếu điểm nằm ngoài [0, 1]. Dấu hiệu overfitting xem [S01, Module 1.3].
    gap = 0.10 và low = 0.70 là quy ước của bài (không có nguồn chuẩn); hãy nêu lựa chọn trong báo cáo.
    Trong bài này "điểm" là F1 của lớp nhãn 1 (dữ liệu lệch lớp); hàm chỉ so sánh hai số.
    """
    raise NotImplementedError("TODO: diagnose_fit")


# ---------------- Nhiệm vụ 2 (vận dụng) ----------------

def make_model(name, seed=42):
    """TODO: trả về ước lượng chưa huấn luyện theo tên.
    - "logistic": Pipeline(StandardScaler(), LogisticRegression(max_iter=1000)); scaler phải nằm trong Pipeline [W27, mục 3.1.1].
    - "tree": DecisionTreeClassifier(random_state=seed).
    Tên khác: ném ValueError. Mỗi lần gọi trả về một đối tượng mới.
    """
    raise NotImplementedError("TODO: make_model")


def compare_models_cv(X, y, names=("logistic", "tree"), cv=5, scoring="f1", seed=42):
    """TODO: đánh giá từng mô hình bằng k-fold phân tầng trên tập train.
    Trả về dict {tên: (trung bình, độ lệch chuẩn)} của điểm kiểm định chéo.
    Gợi ý: StratifiedKFold(n_splits=cv, shuffle=True, random_state=seed) và cross_val_score [W27, mục 3.1].
    """
    raise NotImplementedError("TODO: compare_models_cv")


def choose_model(cv_results):
    """TODO: trả về (tên mô hình tốt nhất, có_kết_luận).
    có_kết_luận là True khi chênh lệch trung bình với mô hình xếp thứ hai lớn hơn độ lệch chuẩn của mô hình tốt nhất
    (quy tắc thực hành theo bài giảng tuần 3, Ví dụ 3). Ít hơn 2 mô hình thì ném ValueError.
    """
    raise NotImplementedError("TODO: choose_model")


def error_indices(y_true, y_pred):
    """TODO: trả về {"fp": [...], "fn": [...]}, là vị trí (từ 0) của mẫu dự đoán sai.
    fp: dự đoán 1 nhưng thật là 0; fn: dự đoán 0 nhưng thật là 1.
    Gợi ý: np.flatnonzero với mặt nạ logic, rồi .tolist().
    """
    raise NotImplementedError("TODO: error_indices")


# ---------------- Nhiệm vụ 3 (mở rộng, tuỳ chọn) ----------------

def train_and_report(X_train, y_train, X_test, y_test, names=("logistic", "tree"), cv=5, seed=42):
    """TODO (tuỳ chọn): CV trên train -> huấn luyện lại trên toàn train -> đánh giá một lần trên test.
    Tập test chỉ dùng để báo cáo, không dùng để chọn mô hình.
    Trả về dict {tên: {cv_f1_mean, cv_f1_std, train_acc, train_f1, test_acc, test_f1, tinh_trang}}.
    tinh_trang = diagnose_fit(train_f1, test_f1) (chẩn đoán bằng F1).
    """
    raise NotImplementedError("TODO: train_and_report")
