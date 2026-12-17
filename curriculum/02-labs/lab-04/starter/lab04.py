"""Khung mã — LAB-04 (Tuần 4): Mạng nơ-ron và PyTorch: tensor, autograd, CNN.

Hướng dẫn: điền phần TODO trong từng hàm. Giữ nguyên tên hàm và chữ ký.
Module này import được ngay, nhưng mọi hàm hiện ném NotImplementedError nên test chưa đạt.

Quy ước chung (bắt buộc):
- Mô hình trả về logits (chưa qua Softmax). Softmax áp dụng riêng bằng softmax_probs().
- evaluate() không cập nhật tham số và không tạo gradient.
- Tập kiểm thử chỉ dùng để đánh giá cuối cùng, không dùng để chọn epoch hay cấu hình.
"""
from __future__ import annotations

import torch
from torch import nn


# ---------------- Nhiệm vụ 1 (cơ bản): perceptron, gradient, kích thước CNN ----------------

def perceptron(x, w, b, activation="relu") -> torch.Tensor:
    """Tính a = f(w^T x + b) cho một nút perceptron.

    x, w: danh sách hoặc tensor một chiều cùng độ dài. b: số thực (bias).
    activation: "relu" hoặc "sigmoid". Giá trị khác thì ném ValueError.
    Trả về tensor vô hướng kiểu float32.

    Gợi ý: xem tài liệu PyTorch về torch.as_tensor, torch.dot, torch.relu và torch.sigmoid.
    Thứ tự các phép tính và cách chọn nhánh theo activation do bạn quyết định.
    """
    # TODO: cài đặt theo docstring
    raise NotImplementedError("TODO: perceptron")


def gradient_step(w0, lr):
    """Một bước Gradient Descent cho f(w) = (w - 3)^2, gradient lấy bằng autograd.

    Trả về tuple (grad, w1): grad = f'(w0) lấy từ .grad, w1 = w0 - lr * grad.
    Cả hai đều là float Python.

    Gợi ý: xem tài liệu autograd về cách bật theo dõi gradient cho một tensor, backward() và
    thuộc tính gradient. Bước cập nhật tham số không nên được ghi vào đồ thị gradient.
    """
    # TODO: cài đặt theo docstring
    raise NotImplementedError("TODO: gradient_step")


def conv_output_size(h_in, kernel_size, stride=1, padding=0, dilation=1) -> int:
    """Kích thước đầu ra theo MỘT chiều của Conv2d hoặc MaxPool2d.

    H_out = floor((H_in + 2*padding - dilation*(kernel_size - 1) - 1) / stride + 1)
    Nếu kết quả <= 0 thì ném ValueError.

    Gợi ý: dùng phép chia nguyên // để lấy phần nguyên dưới.
    """
    # TODO: cài đặt theo docstring
    raise NotImplementedError("TODO: conv_output_size")


# ---------------- Nhiệm vụ 2 (vận dụng): CNN, Softmax, loss, huấn luyện, đánh giá ----------------

def build_cnn(num_classes=10) -> nn.Module:
    """CNN cơ bản cho ảnh Fashion-MNIST 1x28x28, đúng sơ đồ mục 3.4 của LEC-04.

    Conv2d(1, 6, 5) -> ReLU -> MaxPool2d(2) -> Conv2d(6, 16, 5) -> ReLU -> MaxPool2d(2)
    -> Flatten (16*4*4 = 256 đặc trưng) -> Linear(256, num_classes).
    Đầu ra là logits, chưa có Softmax.

    Gợi ý: nn.Sequential(...). Tự tính 256 bằng conv_output_size, không ghi số 400.
    """
    # TODO: cài đặt theo docstring
    raise NotImplementedError("TODO: build_cnn")


def softmax_probs(logits) -> torch.Tensor:
    """Softmax theo chiều lớp (dim=1) cho batch logits có shape (N, C).

    Trừ max của từng dòng trước khi lấy exp để tránh tràn số. Mỗi dòng của kết quả cộng bằng 1.
    Đầu vào không phải 2 chiều thì ném ValueError.
    """
    # TODO: cài đặt theo docstring
    raise NotImplementedError("TODO: softmax_probs")


def cross_entropy_from_logits(logits, targets) -> float:
    """Loss cross-entropy trung bình trên batch, tính tay từ logits.

    Với mỗi mẫu i: loss_i = -log softmax(logits_i)[y_i]. Kết quả phải khớp nn.CrossEntropyLoss().
    Gợi ý: cân nhắc tràn số khi lấy exp và log(0) khi lấy log của xác suất; tự tìm cách tính ổn định số.
    """
    # TODO: cài đặt theo docstring
    raise NotImplementedError("TODO: cross_entropy_from_logits")


def train_one_epoch(model, batches, optimizer, loss_fn) -> float:
    """Chạy một epoch huấn luyện và trả về loss trung bình theo số mẫu.

    Thứ tự trong mỗi batch: dự đoán -> loss -> backward() -> step() -> zero_grad().
    batches: iterable các cặp (X, y). Không có batch nào thì ném ValueError.
    Gọi model.train() ở đầu hàm.
    """
    # TODO: cài đặt theo docstring
    raise NotImplementedError("TODO: train_one_epoch")


def evaluate(model, batches, loss_fn) -> tuple[float, float]:
    """Trả về (loss trung bình, accuracy) trên tập được truyền vào.

    Gọi model.eval(). Không được tạo gradient (xem torch.no_grad). Dự đoán là lớp có logits
    lớn nhất (argmax theo dim=1). Tập rỗng thì ném ValueError.
    """
    # TODO: cài đặt theo docstring
    raise NotImplementedError("TODO: evaluate")


# ---------------- Nhiệm vụ 3 (mở rộng, tuỳ chọn): chọn epoch theo tập kiểm định ----------------

def best_epoch_by_validation(history) -> int:
    """Trả về vị trí (0-based) của epoch có val_loss nhỏ nhất trong lịch sử huấn luyện.

    history: danh sách dict, mỗi dict có khoá "val_loss". Chỉ đọc "val_loss";
    các khoá khác (ví dụ "test_acc") không được dùng để chọn epoch.
    Khi hòa, lấy epoch đầu tiên. Lịch sử rỗng thì ném ValueError.

    Gợi ý: xem tham số key của hàm min. Hàm cần trả về chỉ số của epoch, không phải giá trị loss.
    """
    # TODO: cài đặt theo docstring
    raise NotImplementedError("TODO: best_epoch_by_validation")
