"""Lời giải tham khảo — LAB-04 (Tuần 4): Mạng nơ-ron và PyTorch: tensor, autograd, CNN.

Quy ước chung:
- Mô hình trả về logits (chưa qua Softmax). Softmax được áp dụng riêng bằng softmax_probs().
- evaluate() không cập nhật tham số và không tạo gradient.
- Tập kiểm thử chỉ dùng để đánh giá cuối cùng; không dùng để chọn epoch hay cấu hình (suy luận từ [W27, mục 3.1]).
- Cơ sở: perceptron z = w^T x + b, ReLU, Sigmoid [S01, Chương 2, Module 2.1][W36][W37];
  Softmax [Cần bổ sung tài liệu: nguồn chính thức về Softmax và tính ổn định số];
  autograd và .backward() [W30]; quy tắc cập nhật và vòng lặp huấn luyện [W31][W32];
  công thức kích thước Conv2d/MaxPool2d [W33][W34]; Fashion-MNIST 28x28 [W35].
"""
from __future__ import annotations

import torch
from torch import nn


# ---------------- Nhiệm vụ 1 (cơ bản): perceptron, gradient, kích thước CNN ----------------

def perceptron(x, w, b, activation="relu") -> torch.Tensor:
    """Tính a = f(w^T x + b) cho một nút perceptron [S01, Chương 2, Module 2.1].

    x, w: danh sách hoặc tensor một chiều cùng độ dài. b: số thực (bias).
    activation: "relu" hoặc "sigmoid" [W36][W37]. Giá trị khác thì ném ValueError.
    Trả về tensor vô hướng kiểu float32.
    """
    x = torch.as_tensor(x, dtype=torch.float32)
    w = torch.as_tensor(w, dtype=torch.float32)
    z = torch.dot(w, x) + float(b)          # tích vô hướng cộng bias: z = w^T x + b
    if activation == "relu":
        return torch.relu(z)                # max(0, z)
    if activation == "sigmoid":
        return torch.sigmoid(z)             # 1 / (1 + e^{-z})
    raise ValueError(f"Hàm kích hoạt không hỗ trợ: {activation!r}")


def gradient_step(w0, lr):
    """Một bước Gradient Descent cho f(w) = (w - 3)^2 với gradient do autograd tính [W30][W31].

    Trả về tuple (grad, w1): grad = f'(w0) lấy từ .grad, w1 = w0 - lr * grad.
    Cả hai đều là float Python.
    """
    w = torch.tensor(float(w0), requires_grad=True)  # bật theo dõi phép toán trên w
    loss = (w - 3) ** 2
    loss.backward()                                   # autograd điền w.grad = f'(w0)
    grad = w.grad.item()
    with torch.no_grad():                             # bước cập nhật không đưa vào đồ thị gradient
        w1 = w - lr * w.grad
    return grad, w1.item()


def conv_output_size(h_in, kernel_size, stride=1, padding=0, dilation=1) -> int:
    """Kích thước đầu ra theo MỘT chiều của Conv2d hoặc MaxPool2d [W33][W34].

    H_out = floor((H_in + 2*padding - dilation*(kernel_size - 1) - 1) / stride + 1)
    Với MaxPool2d, truyền dilation=1 và stride bằng kernel_size nếu muốn gộp không chồng lấn.
    Nếu kết quả <= 0 (kernel lớn hơn ảnh) thì ném ValueError.
    """
    out = (h_in + 2 * padding - dilation * (kernel_size - 1) - 1) // stride + 1
    if out <= 0:
        raise ValueError("Kernel lớn hơn đầu vào sau khi đệm: kích thước đầu ra không hợp lệ")
    return out


# ---------------- Nhiệm vụ 2 (vận dụng): CNN, Softmax, loss, huấn luyện, đánh giá ----------------

def build_cnn(num_classes=10) -> nn.Module:
    """CNN cơ bản cho ảnh Fashion-MNIST 1x28x28, đúng sơ đồ mục 3.4 của bài giảng LEC-04 [W33][W34][W35].

    Conv2d(1, 6, 5) -> ReLU -> MaxPool2d(2) -> Conv2d(6, 16, 5) -> ReLU -> MaxPool2d(2)
    -> Flatten (16*4*4 = 256 đặc trưng) -> Linear(256, num_classes).
    Đầu ra là logits, chưa có Softmax.
    """
    return nn.Sequential(
        nn.Conv2d(1, 6, kernel_size=5),       # 1x28x28 -> 6x24x24
        nn.ReLU(),
        nn.MaxPool2d(2),                      # 6x24x24 -> 6x12x12
        nn.Conv2d(6, 16, kernel_size=5),      # 6x12x12 -> 16x8x8
        nn.ReLU(),
        nn.MaxPool2d(2),                      # 16x8x8 -> 16x4x4
        nn.Flatten(),                         # 16x4x4 -> 256
        nn.Linear(16 * 4 * 4, num_classes),   # 256 -> số lớp (logits)
    )


def softmax_probs(logits) -> torch.Tensor:
    """Softmax theo chiều lớp (dim=1) cho batch logits có shape (N, C) [S01, Chương 2, Module 2.1].

    Trừ max của từng dòng trước khi lấy exp để tránh tràn số. Kết quả cùng shape,
    mỗi dòng cộng bằng 1. Đầu vào không phải 2 chiều thì ném ValueError.
    """
    logits = torch.as_tensor(logits, dtype=torch.float32)
    if logits.dim() != 2:
        raise ValueError("logits phải có shape (N, C)")
    shifted = logits - logits.max(dim=1, keepdim=True).values   # ổn định số: không đổi kết quả softmax
    exp = torch.exp(shifted)
    return exp / exp.sum(dim=1, keepdim=True)


def cross_entropy_from_logits(logits, targets) -> float:
    """Loss cross-entropy trung bình trên batch, tính tay từ logits.
    [Cần bổ sung tài liệu: nguồn chính thức về đầu vào logits của nn.CrossEntropyLoss]

    Với mỗi mẫu i: loss_i = -log softmax(logits_i)[y_i]. Dùng log-softmax ổn định số
    (log_softmax = z - log(sum(exp(z - max)))) để tránh log(0). Kết quả khớp nn.CrossEntropyLoss().
    """
    logits = torch.as_tensor(logits, dtype=torch.float32)
    targets = torch.as_tensor(targets, dtype=torch.long)
    shifted = logits - logits.max(dim=1, keepdim=True).values
    log_probs = shifted - torch.log(torch.exp(shifted).sum(dim=1, keepdim=True))
    picked = log_probs[torch.arange(logits.shape[0]), targets]  # log-xác suất của nhãn đúng
    return float(-picked.mean())


def train_one_epoch(model, batches, optimizer, loss_fn) -> float:
    """Chạy một epoch huấn luyện và trả về loss trung bình theo số mẫu [W31][W32].

    Thứ tự trong mỗi batch: dự đoán -> loss -> backward() -> step() -> zero_grad().
    batches: iterable các cặp (X, y). Không có batch nào thì ném ValueError.
    """
    model.train()
    total, count = 0.0, 0
    for X, y in batches:
        pred = model(X)                       # lan truyền xuôi
        loss = loss_fn(pred, y)               # tính loss
        loss.backward()                       # tính gradient cho mọi tham số
        optimizer.step()                      # cập nhật tham số
        optimizer.zero_grad()                 # xoá gradient để batch sau không cộng dồn
        total += loss.item() * y.shape[0]
        count += y.shape[0]
    if count == 0:
        raise ValueError("Không có batch nào để huấn luyện")
    return total / count


@torch.no_grad()
def evaluate(model, batches, loss_fn) -> tuple[float, float]:
    """Trả về (loss trung bình, accuracy) trên tập được truyền vào.
    Dự đoán bằng argmax trên logits: [Cần bổ sung tài liệu: nguồn về dự đoán lớp bằng argmax của logits].

    Chạy ở chế độ eval, không tạo gradient và không cập nhật tham số.
    Accuracy = số dự đoán đúng / tổng số mẫu, dự đoán là lớp có logits lớn nhất.
    """
    model.eval()
    total_loss, correct, count = 0.0, 0, 0
    for X, y in batches:
        logits = model(X)
        total_loss += loss_fn(logits, y).item() * y.shape[0]
        correct += (logits.argmax(dim=1) == y).sum().item()
        count += y.shape[0]
    if count == 0:
        raise ValueError("Tập đánh giá rỗng")
    return total_loss / count, correct / count


# ---------------- Nhiệm vụ 3 (mở rộng, tuỳ chọn): chọn epoch theo tập kiểm định ----------------

def best_epoch_by_validation(history) -> int:
    """Trả về vị trí (0-based) của epoch có val_loss nhỏ nhất trong lịch sử huấn luyện.

    history: danh sách dict, mỗi dict có khoá "val_loss". Các khoá khác (ví dụ "test_acc")
    bị bỏ qua có chủ đích, để không bao giờ chọn epoch bằng tập kiểm thử (suy luận từ [W27, mục 3.1]).
    Khi có nhiều epoch cùng val_loss nhỏ nhất, lấy epoch đầu tiên. Lịch sử rỗng thì ném ValueError.
    """
    if not history:
        raise ValueError("Lịch sử huấn luyện rỗng")
    # min() trả về phần tử đầu tiên gặp khi bằng nhau nên không cần xử lý thêm
    return min(range(len(history)), key=lambda i: history[i]["val_loss"])
