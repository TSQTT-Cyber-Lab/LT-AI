"""Kiểm tra hành vi của LAB-03 — phần TUỲ CHỌN (nhiệm vụ 3: train_and_report).

Không tính vào thang 10 điểm bắt buộc (xem README mục 6).
Chạy riêng: LAB_TARGET=starter python -m pytest tests/test_optional_pipeline.py -q
"""
import pytest

import lab03 as L

REQUIRED_KEYS = {"cv_f1_mean", "cv_f1_std", "train_acc", "train_f1", "test_acc", "test_f1", "tinh_trang"}
VALID_LABELS = {"overfitting", "underfitting", "hop_ly"}


@pytest.fixture
def report(binary_split):
    X_train, X_test, y_train, y_test = binary_split
    return L.train_and_report(X_train, y_train, X_test, y_test, names=("logistic", "tree"))


def test_report_has_each_model_with_required_keys(report):
    assert set(report) == {"logistic", "tree"}
    for row in report.values():
        assert set(row) == REQUIRED_KEYS


def test_report_values_are_in_valid_ranges(report):
    for row in report.values():
        for key in ("cv_f1_mean", "train_acc", "train_f1", "test_acc", "test_f1"):
            assert 0.0 <= row[key] <= 1.0
        assert row["cv_f1_std"] >= 0.0


def test_report_diagnosis_is_a_valid_label(report):
    for row in report.values():
        assert row["tinh_trang"] in VALID_LABELS


def test_diagnosis_uses_f1(report):
    # tinh_trang phải là chẩn đoán từ F1 train và F1 test (quy ước của bài, dữ liệu lệch lớp)
    for row in report.values():
        assert row["tinh_trang"] == L.diagnose_fit(row["train_f1"], row["test_f1"])


def test_tree_overfitting_visible_with_f1(report):
    # Trên dữ liệu lệch lớp của fixture, chênh lệch Accuracy của cây nhỏ hơn gap còn chênh lệch F1 vượt gap:
    # chẩn đoán bằng F1 mới thấy overfitting.
    assert report["tree"]["tinh_trang"] == "overfitting"


def test_unrestricted_tree_fits_training_data(report):
    # Cây không giới hạn độ sâu gần như khớp hoàn toàn tập train: dấu hiệu nền của overfitting
    assert report["tree"]["train_acc"] == pytest.approx(1.0)


def test_report_is_reproducible(binary_split):
    X_train, X_test, y_train, y_test = binary_split
    first = L.train_and_report(X_train, y_train, X_test, y_test)
    second = L.train_and_report(X_train, y_train, X_test, y_test)
    assert first == second
