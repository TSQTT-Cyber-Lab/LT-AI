"""Kiểm tra hành vi của LAB-04 — phần BẮT BUỘC (nhiệm vụ 1–2, 26 test, tính điểm).

Test chỉ kiểm tra kết quả và trường hợp biên, không kiểm tra cách cài đặt.
Không tải Fashion-MNIST: mọi dữ liệu được tạo ngẫu nhiên có seed trong bộ nhớ.
Nhiệm vụ 3 (chọn epoch theo tập kiểm định) nằm trong tests/test_optional_selection.py.
"""
import pytest
import torch
from torch import nn

import lab04 as L


def _seed():
    torch.manual_seed(0)


# ---------- Nhiệm vụ 1 (cơ bản): perceptron, gradient_step, conv_output_size ----------

def test_perceptron_relu_lecture_example():
    # Ví dụ 1 của LEC-04: z = 0 nên ReLU(z) = 0
    a = L.perceptron([2, -1], [0.5, 1.5], 0.5, activation="relu")
    assert float(a) == pytest.approx(0.0)


def test_perceptron_sigmoid_lecture_example():
    # Ví dụ 1 của LEC-04: z = 0 nên sigma(z) = 0,5
    a = L.perceptron([2, -1], [0.5, 1.5], 0.5, activation="sigmoid")
    assert float(a) == pytest.approx(0.5)


def test_perceptron_sigmoid_negative_and_positive_z():
    # sigma(-3) ~ 0,0474 và sigma(2) ~ 0,8808
    assert float(L.perceptron([-3], [1], 0, "sigmoid")) == pytest.approx(0.0474, abs=1e-4)
    assert float(L.perceptron([2], [1], 0, "sigmoid")) == pytest.approx(0.8808, abs=1e-4)


def test_perceptron_relu_clips_negative_keeps_positive():
    assert float(L.perceptron([-2], [1], 0, "relu")) == pytest.approx(0.0)
    assert float(L.perceptron([3], [1], 0, "relu")) == pytest.approx(3.0)


def test_perceptron_unknown_activation_raises():
    with pytest.raises(ValueError):
        L.perceptron([1.0], [1.0], 0.0, activation="tanh")


def test_gradient_step_lecture_example():
    # f(w) = (w-3)^2, w0 = 0, eta = 0,1: gradient = -6, w1 = 0,6
    grad, w1 = L.gradient_step(0.0, 0.1)
    assert grad == pytest.approx(-6.0)
    assert w1 == pytest.approx(0.6)


def test_gradient_step_at_minimum_does_not_move():
    grad, w1 = L.gradient_step(3.0, 0.1)
    assert grad == pytest.approx(0.0)
    assert w1 == pytest.approx(3.0)


def test_gradient_step_decreases_loss():
    # Bước ngược dấu gradient phải làm f(w) giảm
    _, w1 = L.gradient_step(5.0, 0.1)
    assert (w1 - 3) ** 2 < (5.0 - 3) ** 2


def test_conv_output_size_lecture_chain():
    # Chuỗi 28 -> 24 -> 12 -> 8 -> 4 của mục 3.4 và Ví dụ 3
    assert L.conv_output_size(28, 5) == 24
    assert L.conv_output_size(24, 2, stride=2) == 12
    assert L.conv_output_size(12, 5) == 8
    assert L.conv_output_size(8, 2, stride=2) == 4
    assert L.conv_output_size(26, 2, stride=2) == 13


@pytest.mark.parametrize(
    "h, k, s, p, d",
    [(28, 3, 2, 1, 1), (32, 5, 1, 2, 1), (17, 3, 1, 0, 2), (28, 2, 2, 0, 1)],
)
def test_conv_output_size_matches_torch(h, k, s, p, d):
    conv = nn.Conv2d(1, 1, kernel_size=k, stride=s, padding=p, dilation=d)
    real = conv(torch.zeros(1, 1, h, h)).shape[-1]
    assert L.conv_output_size(h, k, stride=s, padding=p, dilation=d) == real


def test_conv_output_size_kernel_too_large_raises():
    with pytest.raises(ValueError):
        L.conv_output_size(3, 5)


# ---------- Nhiệm vụ 2 (vận dụng): build_cnn, softmax_probs, cross_entropy, huấn luyện, đánh giá ----------

def test_build_cnn_output_shape_fashion_mnist():
    _seed()
    model = L.build_cnn()
    assert model(torch.randn(4, 1, 28, 28)).shape == (4, 10)


def test_build_cnn_respects_num_classes():
    _seed()
    model = L.build_cnn(num_classes=3)
    assert model(torch.randn(2, 1, 28, 28)).shape == (2, 3)


def test_build_cnn_rejects_32x32_input():
    # Ảnh 32x32 cho 16x5x5 = 400 đặc trưng, không khớp Linear(256, ...) của ảnh 28x28
    _seed()
    model = L.build_cnn()
    with pytest.raises(RuntimeError):
        model(torch.randn(1, 1, 32, 32))


def test_build_cnn_outputs_logits_not_probabilities():
    # Xác suất nằm trong [0, 1]; logits của mạng chưa huấn luyện thì có giá trị ngoài khoảng này
    _seed()
    out = L.build_cnn()(torch.randn(4, 1, 28, 28))
    assert ((out < 0) | (out > 1)).any()


def test_softmax_rows_sum_to_one_and_match_torch():
    _seed()
    x = torch.randn(5, 10)
    probs = L.softmax_probs(x)
    assert torch.allclose(probs.sum(dim=1), torch.ones(5), atol=1e-6)
    assert torch.allclose(probs, torch.softmax(x, dim=1), atol=1e-6)


def test_softmax_stable_for_large_logits():
    # Logits rất lớn không được làm exp tràn thành inf hoặc nan
    probs = L.softmax_probs(torch.tensor([[1000.0, 1001.0, 999.0]]))
    assert torch.isfinite(probs).all()
    expected = torch.softmax(torch.tensor([[0.0, 1.0, -1.0]]), dim=1)
    assert torch.allclose(probs, expected, atol=1e-6)


def test_softmax_rejects_one_dimensional_input():
    with pytest.raises(ValueError):
        L.softmax_probs(torch.tensor([1.0, 2.0, 3.0]))


def test_cross_entropy_matches_torch_loss():
    _seed()
    logits = torch.randn(6, 10)
    y = torch.randint(0, 10, (6,))
    expected = nn.CrossEntropyLoss()(logits, y).item()
    assert L.cross_entropy_from_logits(logits, y) == pytest.approx(expected, abs=1e-5)


def test_train_one_epoch_reduces_loss_and_changes_weights():
    _seed()
    model = L.build_cnn(num_classes=3)
    X = torch.randn(64, 1, 28, 28)
    y = torch.randint(0, 3, (64,))
    batches = [(X[:32], y[:32]), (X[32:], y[32:])]
    optimizer = torch.optim.Adam(model.parameters(), lr=1e-2)
    loss_fn = nn.CrossEntropyLoss()
    before = [p.detach().clone() for p in model.parameters()]

    first = L.train_one_epoch(model, batches, optimizer, loss_fn)
    assert isinstance(first, float)
    assert any(not torch.equal(b, p) for b, p in zip(before, model.parameters()))

    last = first
    for _ in range(14):
        last = L.train_one_epoch(model, batches, optimizer, loss_fn)
    assert last < first


def test_train_one_epoch_empty_raises():
    model = L.build_cnn()
    optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
    with pytest.raises(ValueError):
        L.train_one_epoch(model, [], optimizer, nn.CrossEntropyLoss())


def test_evaluate_perfect_model_gives_accuracy_one():
    # Mô hình tuyến tính cho logits = 10*x, nên argmax trùng nhãn
    model = nn.Linear(2, 2)
    with torch.no_grad():
        model.weight.copy_(torch.eye(2) * 10)
        model.bias.zero_()
    X = torch.tensor([[1.0, 0.0], [0.0, 1.0], [1.0, 0.0]])
    y = torch.tensor([0, 1, 0])
    loss_fn = nn.CrossEntropyLoss()
    expected_loss = loss_fn(model(X), y).item()
    loss, acc = L.evaluate(model, [(X, y)], loss_fn)
    assert acc == pytest.approx(1.0)
    assert loss == pytest.approx(expected_loss, abs=1e-5)


def test_evaluate_does_not_update_weights_or_create_grads():
    _seed()
    model = L.build_cnn(num_classes=3)
    X = torch.randn(8, 1, 28, 28)
    y = torch.randint(0, 3, (8,))
    before = [p.detach().clone() for p in model.parameters()]
    base_loss = nn.CrossEntropyLoss()
    grad_flags = []

    def recording_loss(logits, target):
        # Ghi lại trạng thái autograd tại thời điểm evaluate tính loss
        grad_flags.append(torch.is_grad_enabled())
        grad_flags.append(logits.requires_grad)
        return base_loss(logits, target)

    loss, acc = L.evaluate(model, [(X, y)], recording_loss)
    assert 0.0 <= acc <= 1.0
    assert grad_flags, "evaluate phải gọi loss_fn"
    assert not any(grad_flags), "evaluate không được tạo đồ thị gradient khi tính loss"
    for b, p in zip(before, model.parameters()):
        assert torch.equal(b, p)
        assert p.grad is None
