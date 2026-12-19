"""Lời giải tham khảo LAB-03 (Tuần 3): Machine Learning với scikit-learn và đánh giá mô hình.

Quy ước dùng chung:
- Nhãn nhị phân là 0/1; nhãn 1 là lớp dương (positive) [W26, mục 3.4.4.6].
- Khi mẫu số của một chỉ số bằng 0 (ví dụ không có dự đoán dương nào), chỉ số được gán 0.0,
  khớp với quy ước zero_division=0 của scikit-learn.
- Mọi việc chọn mô hình chỉ dùng dữ liệu train (cross-validation); tập test chỉ dùng để báo cáo [W27, mục 3.1].
"""
from __future__ import annotations

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier


def _checked_pair(y_true, y_pred):
    """Kiểm tra hai dãy nhãn nhị phân và trả về hai mảng số nguyên một chiều."""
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
    """Trả về (TN, FP, FN, TP) của bài toán nhị phân.

    Hàng của ma trận là nhãn thật, cột là nhãn dự đoán [W26, mục 3.4.4.6].
    """
    t, p = _checked_pair(y_true, y_pred)
    tn = int(np.sum((t == 0) & (p == 0)))
    fp = int(np.sum((t == 0) & (p == 1)))
    fn = int(np.sum((t == 1) & (p == 0)))
    tp = int(np.sum((t == 1) & (p == 1)))
    return tn, fp, fn, tp


def binary_metrics(y_true, y_pred):
    """Trả về dict với khoá accuracy, precision, recall, f1 tính từ ma trận nhầm lẫn.

    Công thức theo [W26, mục 3.4.4.2 và 3.4.4.9]; F1 dùng dạng 2TP / (2TP + FP + FN)
    để tránh chia cho 0 khi không có dự đoán dương và không có mẫu dương.
    """
    tn, fp, fn, tp = confusion_counts(y_true, y_pred)
    n = tn + fp + fn + tp
    if n == 0:
        raise ValueError("Không có mẫu nào để tính chỉ số")
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1_denominator = 2 * tp + fp + fn
    f1 = 2 * tp / f1_denominator if f1_denominator > 0 else 0.0
    return {
        "accuracy": (tp + tn) / n,
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }


def diagnose_fit(train_score, test_score, gap=0.10, low=0.70):
    """Chẩn đoán tình trạng mô hình từ điểm train và điểm test (tỉ lệ trong [0, 1]).

    Trong bài này "điểm" là F1 của lớp nhãn 1 (dữ liệu lệch lớp; Accuracy dễ che chênh lệch).
    Hàm không phụ thuộc chỉ số: chỉ so sánh hai số.

    - "overfitting" khi train - test > gap (chênh lệch lớn, điểm train cao) [S01, Module 1.3].
    - "underfitting" khi cả hai điểm đều dưới low (mô hình quá đơn giản).
    - "hop_ly" trong các trường hợp còn lại.
    gap = 0.10 và low = 0.70 là quy ước của bài, không phải ngưỡng chuẩn của thư viện.
    """
    for name, score in (("train_score", train_score), ("test_score", test_score)):
        if not 0.0 <= score <= 1.0:
            raise ValueError(f"{name} phải nằm trong [0, 1]")
    if train_score - test_score > gap:
        return "overfitting"
    if train_score < low and test_score < low:
        return "underfitting"
    return "hop_ly"


# ---------------- Nhiệm vụ 2 (vận dụng) ----------------

def make_model(name, seed=42):
    """Tạo ước lượng chưa huấn luyện theo tên.

    - "logistic": Pipeline(StandardScaler, LogisticRegression). Đặt scaler trong Pipeline
      để tham số chuẩn hoá được học lại trong từng fold [W27, mục 3.1.1].
    - "tree": DecisionTreeClassifier không giới hạn độ sâu, để quan sát overfitting.
    """
    if name == "logistic":
        return make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
    if name == "tree":
        return DecisionTreeClassifier(random_state=seed)
    raise ValueError(f"Thuật toán chưa được hỗ trợ: {name!r}")


def compare_models_cv(X, y, names=("logistic", "tree"), cv=5, scoring="f1", seed=42):
    """Đánh giá các mô hình bằng k-fold phân tầng trên tập train.

    Trả về dict {tên: (trung bình, độ lệch chuẩn)} của các điểm kiểm định chéo.
    """
    if not names:
        raise ValueError("Cần ít nhất một thuật toán")
    splitter = StratifiedKFold(n_splits=cv, shuffle=True, random_state=seed)
    results = {}
    for name in names:
        scores = cross_val_score(make_model(name, seed), X, y, cv=splitter, scoring=scoring)
        results[name] = (float(scores.mean()), float(scores.std()))
    return results


def choose_model(cv_results):
    """Chọn mô hình có trung bình cao nhất và cho biết lựa chọn có đủ căn cứ không.

    Trả về (tên, có_kết_luận). Quy tắc theo bài giảng tuần 3, Ví dụ 3: kết luận đủ căn cứ
    khi chênh lệch trung bình với mô hình xếp thứ hai lớn hơn độ lệch chuẩn của mô hình tốt nhất.
    Đây là quy tắc thực hành, không phải kiểm định thống kê.
    """
    if len(cv_results) < 2:
        raise ValueError("Cần ít nhất 2 mô hình để so sánh")
    ranked = sorted(cv_results.items(), key=lambda item: item[1][0], reverse=True)
    best_name, (best_mean, best_std) = ranked[0]
    _, (second_mean, _) = ranked[1]
    conclusive = bool((best_mean - second_mean) > best_std)
    return best_name, conclusive


def error_indices(y_true, y_pred):
    """Trả về vị trí (bắt đầu từ 0) của các mẫu dự đoán sai: {"fp": [...], "fn": [...]}.

    fp: dự đoán 1 nhưng thật là 0; fn: dự đoán 0 nhưng thật là 1 [W26, mục 3.4.4.6].
    """
    t, p = _checked_pair(y_true, y_pred)
    return {
        "fp": np.flatnonzero((t == 0) & (p == 1)).tolist(),
        "fn": np.flatnonzero((t == 1) & (p == 0)).tolist(),
    }


# ---------------- Nhiệm vụ 3 (mở rộng, tuỳ chọn) ----------------

def train_and_report(X_train, y_train, X_test, y_test, names=("logistic", "tree"), cv=5, seed=42):
    """Quy trình đầy đủ: CV trên train -> huấn luyện lại trên toàn train -> đánh giá một lần trên test.

    Tập test chỉ dùng để báo cáo, không dùng để chọn mô hình.
    Trả về dict {tên: {cv_f1_mean, cv_f1_std, train_acc, train_f1, test_acc, test_f1, tinh_trang}}.
    tinh_trang = diagnose_fit(train_f1, test_f1): chẩn đoán bằng F1 vì dữ liệu lệch lớp.
    """
    cv_results = compare_models_cv(X_train, y_train, names=names, cv=cv, seed=seed)
    report = {}
    for name in names:
        model = make_model(name, seed)
        model.fit(X_train, y_train)
        train_metrics = binary_metrics(y_train, model.predict(X_train))
        test_metrics = binary_metrics(y_test, model.predict(X_test))
        cv_mean, cv_std = cv_results[name]
        report[name] = {
            "cv_f1_mean": cv_mean,
            "cv_f1_std": cv_std,
            "train_acc": train_metrics["accuracy"],
            "train_f1": train_metrics["f1"],
            "test_acc": test_metrics["accuracy"],
            "test_f1": test_metrics["f1"],
            "tinh_trang": diagnose_fit(train_metrics["f1"], test_metrics["f1"]),
        }
    return report
