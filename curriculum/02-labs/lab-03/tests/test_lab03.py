"""Kiểm tra hành vi của LAB-03 — phần BẮT BUỘC (nhiệm vụ 1–2, tính điểm).

Test chỉ kiểm tra kết quả và trường hợp biên, không kiểm tra cách cài đặt.
Dữ liệu được sinh bằng make_classification với random_state cố định (fixture binary_split trong conftest.py);
không cần tải bộ dữ liệu UCI.
Nhiệm vụ 3 (train_and_report) là phần tuỳ chọn, nằm trong tests/test_optional_pipeline.py.
"""
import numpy as np
import pytest
from sklearn.datasets import make_classification
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score

import lab03 as L


def _lecture_case():
    """Ma trận nhầm lẫn TP=10, FP=5, FN=10, TN=75 (câu hỏi ôn tập 3 của bài giảng tuần 3)."""
    y_true = [1] * 20 + [0] * 80
    y_pred = [1] * 10 + [0] * 10 + [1] * 5 + [0] * 75
    return y_true, y_pred


# ---------- Nhiệm vụ 1 (cơ bản): confusion_counts, binary_metrics, diagnose_fit ----------

def test_confusion_counts_lecture_case():
    y_true, y_pred = _lecture_case()
    assert L.confusion_counts(y_true, y_pred) == (75, 5, 10, 10)  # (TN, FP, FN, TP)


def test_confusion_counts_length_mismatch_raises():
    with pytest.raises(ValueError):
        L.confusion_counts([1, 0, 1], [1, 0])


def test_confusion_counts_rejects_non_binary_labels():
    with pytest.raises(ValueError):
        L.confusion_counts([0, 2, 1], [0, 1, 1])


def test_binary_metrics_lecture_case():
    y_true, y_pred = _lecture_case()
    m = L.binary_metrics(y_true, y_pred)
    assert m["accuracy"] == pytest.approx(0.85)
    assert m["precision"] == pytest.approx(10 / 15)
    assert m["recall"] == pytest.approx(0.50)
    assert m["f1"] == pytest.approx(20 / 35)


def test_binary_metrics_matches_sklearn():
    _, y = make_classification(n_samples=200, n_features=6, weights=[0.7, 0.3], random_state=1)
    rng = np.random.default_rng(1)
    y_pred = np.where(rng.random(200) < 0.8, y, 1 - y)  # dự đoán có nhiễu, không hoàn hảo
    m = L.binary_metrics(y, y_pred)
    assert m["accuracy"] == pytest.approx(accuracy_score(y, y_pred))
    assert m["precision"] == pytest.approx(precision_score(y, y_pred, zero_division=0))
    assert m["recall"] == pytest.approx(recall_score(y, y_pred, zero_division=0))
    assert m["f1"] == pytest.approx(f1_score(y, y_pred, zero_division=0))


def test_binary_metrics_no_positive_predictions_gives_zero():
    m = L.binary_metrics([1, 1, 0, 0], [0, 0, 0, 0])
    assert m["accuracy"] == pytest.approx(0.5)
    assert m["precision"] == 0.0
    assert m["recall"] == 0.0
    assert m["f1"] == 0.0


def test_binary_metrics_empty_input_raises():
    with pytest.raises(ValueError):
        L.binary_metrics([], [])


def test_diagnose_fit_overfitting_lecture_case():
    assert L.diagnose_fit(0.99, 0.62) == "overfitting"
    # chênh lệch lớn được kiểm trước: cả hai điểm dưới low vẫn là overfitting
    assert L.diagnose_fit(0.65, 0.40) == "overfitting"


def test_diagnose_fit_underfitting():
    assert L.diagnose_fit(0.55, 0.52) == "underfitting"
    # ngưỡng low do người gọi truyền vào phải được dùng
    assert L.diagnose_fit(0.55, 0.52, low=0.50) == "hop_ly"


def test_diagnose_fit_balanced_model():
    assert L.diagnose_fit(0.90, 0.88) == "hop_ly"
    # chỉ một điểm dưới low thì chưa phải underfitting
    assert L.diagnose_fit(0.75, 0.68) == "hop_ly"


def test_diagnose_fit_gap_equal_to_threshold_is_not_overfitting():
    # chênh lệch đúng bằng ngưỡng không được tính là overfitting
    assert L.diagnose_fit(0.75, 0.50, 0.25) != "overfitting"


def test_diagnose_fit_rejects_score_outside_unit_interval():
    with pytest.raises(ValueError):
        L.diagnose_fit(1.2, 0.5)


# ---------- Nhiệm vụ 2 (vận dụng): make_model, compare_models_cv, choose_model, error_indices ----------

def test_make_model_logistic_is_invariant_to_feature_scale(binary_split):
    X_train, X_test, y_train, _ = binary_split
    model_a = L.make_model("logistic").fit(X_train, y_train)
    model_b = L.make_model("logistic").fit(X_train * 1000.0, y_train)
    pred_a = model_a.predict(X_test)
    pred_b = model_b.predict(X_test * 1000.0)
    # Chuẩn hoá nằm trong pipeline nên đổi thang đo không làm đổi dự đoán
    assert (pred_a == pred_b).mean() >= 0.95


def test_make_model_tree_fits_and_predicts(binary_split):
    X_train, X_test, y_train, y_test = binary_split
    model = L.make_model("tree", seed=0).fit(X_train, y_train)
    pred = model.predict(X_test)
    assert pred.shape == y_test.shape
    assert set(np.unique(pred)) <= {0, 1}


def test_make_model_unknown_name_raises():
    with pytest.raises(ValueError):
        L.make_model("svm")


def test_make_model_returns_new_object_each_call():
    assert L.make_model("tree") is not L.make_model("tree")


def test_compare_models_cv_returns_mean_and_std_for_each_model(binary_split):
    X_train, _, y_train, _ = binary_split
    res = L.compare_models_cv(X_train, y_train, names=("logistic", "tree"), cv=5)
    assert set(res) == {"logistic", "tree"}
    for mean, std in res.values():
        assert 0.0 <= mean <= 1.0
        assert std >= 0.0


def test_compare_models_cv_is_reproducible(binary_split):
    X_train, _, y_train, _ = binary_split
    assert L.compare_models_cv(X_train, y_train) == L.compare_models_cv(X_train, y_train)


def test_choose_model_conclusive_when_gap_exceeds_std():
    res = {"logistic": (0.90, 0.02), "tree": (0.70, 0.03)}
    assert L.choose_model(res) == ("logistic", True)


def test_choose_model_inconclusive_when_gap_within_std():
    res = {"logistic": (0.80, 0.02), "tree": (0.79, 0.05)}
    best, conclusive = L.choose_model(res)
    assert best == "logistic"
    assert conclusive is False


def test_choose_model_needs_two_models():
    with pytest.raises(ValueError):
        L.choose_model({"logistic": (0.80, 0.01)})


def test_error_indices_separates_fp_and_fn():
    y_true = [1, 0, 1, 0, 1]
    y_pred = [0, 1, 1, 0, 1]
    assert L.error_indices(y_true, y_pred) == {"fp": [1], "fn": [0]}


def test_error_indices_empty_when_all_correct():
    assert L.error_indices([1, 0], [1, 0]) == {"fp": [], "fn": []}
