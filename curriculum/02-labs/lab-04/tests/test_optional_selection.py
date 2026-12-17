"""Kiểm tra PHẦN TUỲ CHỌN (nhiệm vụ 3) — best_epoch_by_validation. Không tính vào điểm bắt buộc.

Trọng tâm: chọn epoch chỉ dựa trên tập kiểm định (val_loss), không dựa trên tập kiểm thử.
"""
import pytest

import lab04 as L


def test_best_epoch_picks_minimum_val_loss():
    history = [{"val_loss": 0.9}, {"val_loss": 0.5}, {"val_loss": 0.4}, {"val_loss": 0.6}]
    assert L.best_epoch_by_validation(history) == 2


def test_best_epoch_tie_returns_first():
    history = [{"val_loss": 0.3}, {"val_loss": 0.3}]
    assert L.best_epoch_by_validation(history) == 0


def test_best_epoch_ignores_test_metrics():
    # Epoch 0 có test_acc cao nhất nhưng val_loss lớn nhất: không được chọn theo test
    history = [
        {"val_loss": 0.9, "test_acc": 0.99},
        {"val_loss": 0.2, "test_acc": 0.10},
        {"val_loss": 0.5, "test_acc": 0.95},
    ]
    assert L.best_epoch_by_validation(history) == 1


def test_best_epoch_empty_history_raises():
    with pytest.raises(ValueError):
        L.best_epoch_by_validation([])
