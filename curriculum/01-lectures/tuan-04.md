---
id: LEC-04
week: 4
title: "Bài giảng tuần 4: Mạng nơ-ron và PyTorch: tensor, autograd, CNN"
clos: [CLO1, CLO2]
duration: "LT 2 giờ (100 phút) + TH 2 giờ (100 phút), quy ước 1 giờ = 1 tiết 50 phút"
sources: [S01, W18, W27, W28, W30, W31, W32, W33, W34, W35, W36, W37]
---

# Tuần 4 — Mạng nơ-ron và PyTorch: tensor, autograd, CNN

Ghi chú: tuần 3 đã dạy học máy với scikit-learn, các khái niệm train/test, overfitting/underfitting và chỉ số Accuracy, Precision, Recall, F1 (xem Tuần 3). Tuần này chuyển sang mạng nơ-ron nhân tạo và thư viện PyTorch. Kiến trúc Transformer, tokenization và embedding được dạy ở Tuần 5.

Quy ước trích dẫn: `[S01, Chương 2, Module 2.1]` trỏ tới giáo trình S01. Bản Markdown của S01 không có số trang, nên trích theo chương và module. `[W30]`–`[W37]` là tài liệu chính thức PyTorch đã mở trang gốc ngày 2026-12-17 (xem mục 8). Các số liệu trong ví dụ có ghi "giả lập" là số liệu do giảng viên tự tính để sinh viên kiểm chứng bằng tay. Các kết quả ghi "phép tính" là tính từ công thức trong bài, không phải số đọc được trực tiếp từ một nguồn.

## 1. Mục tiêu bài học
Sau buổi học, sinh viên có thể:
- Mô tả cấu trúc một nút perceptron (đầu vào, trọng số, bias, hàm kích hoạt) và mô tả cách đầu ra được tạo ra từ một bộ số cho trước [S01, Chương 2, Module 2.1] — *CLO1, Bloom 2*
- Giải thích vai trò của hàm kích hoạt phi tuyến ReLU và Sigmoid, và mô tả giá trị của chúng tại các điểm cho trước [S01, Chương 2, Module 2.1][W36][W37] — *CLO1, Bloom 2*
- Giải thích luồng forward (lan truyền xuôi), backward (lan truyền ngược) và cập nhật trọng số trong một bước huấn luyện mạng nơ-ron [S01, Chương 2, Module 2.1][W31][W32] — *CLO1, Bloom 2*
- Nhận diện overfitting và underfitting khi mạng nơ-ron huấn luyện, qua đường cong loss và accuracy trên tập train và tập kiểm định [S01, Chương 1, Module 1.3] — *CLO1, Bloom 2*
- Tạo tensor, bật `requires_grad`, gọi `backward()` và đọc `.grad` trong PyTorch để kiểm chứng một bước gradient bằng tay [W30] — *CLO2, Bloom 3*
- Viết vòng lặp huấn luyện đúng thứ tự trong PyTorch và tính đúng kích thước đầu ra của lớp `Conv2d` và `MaxPool2d` cho ảnh 28×28 [W31][W32][W33][W34] — *CLO2, Bloom 3*
- Xây dựng mạng CNN cơ bản trên Fashion-MNIST, vẽ loss và accuracy qua các epoch, và báo cáo kết quả trên tập kiểm thử [S01, Chương 2, Bài thực hành][W35] — *CLO2, Bloom 3*

## 2. Kiến thức tiên quyết
- Mảng nhiều chiều, shape, aggregation theo `axis` trên NumPy (xem Tuần 1) [W18].
- Chia train/test, overfitting, underfitting, Accuracy/Precision/Recall/F1 (xem Tuần 3) [S01, Chương 1, Module 1.3].
- Gradient Descent ở mức trực quan: cập nhật tham số ngược hướng gradient để giảm hàm mất mát (xem Tuần 3, mục 3.2) [S01, Chương 1, Module 1.2].

## 3. Nội dung

### 3.1 Perceptron và hàm kích hoạt
Mạng nơ-ron nhân tạo được xây từ các nút tính toán gọi là perceptron. Giáo trình mô tả perceptron là cấu trúc nút tính toán và nêu vai trò của hàm kích hoạt phi tuyến gồm ReLU, Sigmoid và Softmax [S01, Chương 2, Module 2.1].

Với một nút có đầu vào vector $x$, trọng số $w$ và hệ số chặn $b$, đại lượng trước hàm kích hoạt là:

$$
z = w^{T} x + b = \sum_{i=1}^{n} w_i x_i + b
$$

Trong đó: $x$ là vector đầu vào có $n$ thành phần, $x_i$ là thành phần thứ $i$ của $x$; $w$ là vector trọng số, mỗi thành phần $w_i$ quyết định mức ảnh hưởng của $x_i$; $b$ là hệ số chặn (bias), dịch điểm quyết định của nút; $w^{T}x$ là tích vô hướng.

Đầu ra của nút là $a = f(z)$, với $f$ là hàm kích hoạt. Hai hàm được PyTorch mô tả trực tiếp là:

$$
\text{ReLU}(x) = \max(0, x), \qquad \sigma(x) = \frac{1}{1 + e^{-x}}
$$

Trong đó: $\max(0,x)$ giữ nguyên giá trị dương và đưa giá trị âm về 0, áp dụng từng phần tử [W36]; $\sigma$ là hàm Sigmoid, $e$ là cơ số logarit tự nhiên [W37]. Nếu không có hàm kích hoạt phi tuyến, nhiều lớp tuyến tính xếp chồng lên nhau vẫn chỉ tương đương một phép biến đổi tuyến tính. Nhận định này là suy luận từ công thức $z=w^Tx+b$ ở trên, không phải khẳng định của một nguồn riêng.

### 3.2 Lan truyền xuôi, lan truyền ngược và cập nhật trọng số
Quy trình huấn luyện một mạng nơ-ron gồm ba bước lặp lại. Lan truyền xuôi (forward propagation) đưa dữ liệu qua các lớp để tạo dự đoán. Lan truyền ngược (backpropagation) tính gradient của hàm mất mát theo từng tham số, kết hợp với Gradient Descent để cập nhật trọng số [S01, Chương 2, Module 2.1]. Trong PyTorch, phần tính gradient do autograd tự động thực hiện; người học chỉ cần viết luồng `forward` [W31].

Quy tắc cập nhật đơn giản nhất (SGD) có dạng:

$$
w \leftarrow w - \eta \cdot \frac{\partial L}{\partial w}
$$

Trong đó: $w$ là tham số; $\leftarrow$ là phép gán giá trị mới; $\eta$ là tốc độ học (learning rate), điều khiển kích thước bước; $L$ là hàm mất mát; $\frac{\partial L}{\partial w}$ là gradient của $L$ theo $w$. Tài liệu PyTorch viết cùng quy tắc dưới dạng `weight = weight - learning_rate * gradient` [W31]. Công thức này cùng bản chất với quy tắc cập nhật đã dùng ở Tuần 3 [W28, mục 1.5.8.1].

Vòng lặp huấn luyện trong tài liệu PyTorch gồm các bước: dự đoán, tính loss, `loss.backward()`, `optimizer.step()`, và `optimizer.zero_grad()` để xóa gradient cũ [W32]. Sơ đồ dưới đây thể hiện thứ tự đó:

```mermaid
flowchart LR
  A["Batch dữ liệu X, nhãn y"] --> B["Forward: pred = model(X)"]
  B --> C["Tính loss = loss_fn(pred, y)"]
  C --> D["loss.backward(): tính gradient"]
  D --> E["optimizer.step(): cập nhật tham số"]
  E --> F["optimizer.zero_grad(): xóa gradient"]
  F --> A
```

Tên gọi "lan truyền ngược" không có nghĩa là có một công thức đặc biệt riêng. Nó là cách áp dụng đạo hàm theo chuỗi lên đồ thị tính toán, từ loss quay về các tham số. Chi tiết toán học của đạo hàm chuỗi chưa được giáo trình chứng minh và không được dạy ở tuần này; giáo trình chỉ yêu cầu hiểu ở mức khái niệm [S01, Chương 2, Module 2.1].

### 3.3 Tensor và autograd trong PyTorch
Tensor là mảng nhiều chiều, tương tự `ndarray` của NumPy về cách dùng shape và chỉ số [W18]. Giáo trình nêu hai lợi thế của PyTorch: cấu trúc dữ liệu Tensor và tính toán tăng tốc trên GPU, cùng cơ chế tính đạo hàm tự động (autograd) [S01, Chương 2, Module 2.1].

Autograd theo dõi các phép toán trên tensor có `requires_grad=True`. Khi gọi `.backward()` trên một đại lượng vô hướng (thường là loss), PyTorch tính gradient và lưu vào thuộc tính `.grad` của từng tensor tham số [W30]. Một tensor đầu ra cũng cần gradient nếu chỉ một tensor đầu vào có `requires_grad=True` [W30].

Phép cập nhật tham số phải được thực hiện trong khối `torch.no_grad()`, vì bước cập nhật không nên được ghi vào đồ thị tính gradient [W31]. Ví dụ 2 dưới đây minh họa đầy đủ.

### 3.4 Mạng nơ-ron tích chập (CNN): Conv và Pooling
CNN dùng lớp tích chập (convolution) và lớp gộp (pooling) để trích xuất đặc trưng không gian, phù hợp cho nhận diện hình ảnh [S01, Chương 2, Module 2.1]. Hai lớp này được PyTorch cung cấp là `nn.Conv2d` và `nn.MaxPool2d`.

Kích thước đầu ra của `Conv2d` theo chiều cao (chiều rộng tính tương tự với chỉ số [1]) là:

$$
H_{out} = \left\lfloor \frac{H_{in} + 2\cdot\text{padding}[0] - \text{dilation}[0]\cdot(\text{kernel\_size}[0]-1) - 1}{\text{stride}[0]} + 1 \right\rfloor
$$

Trong đó: $H_{in}$ là chiều cao đầu vào; $\text{padding}$ là số pixel đệm thêm quanh ảnh; $\text{kernel\_size}$ là kích thước cửa sổ lọc; $\text{stride}$ là bước trượt; $\text{dilation}$ là khoảng cách giữa các phần tử của kernel; $\lfloor \cdot \rfloor$ là phần nguyên dưới [W33]. Với `dilation=1` và `padding=0`, công thức rút gọn thành $H_{out} = H_{in} - \text{kernel\_size} + 1$ khi $\text{stride}=1$.

Lớp `MaxPool2d` lấy giá trị lớn nhất trong mỗi cửa sổ kernel. Kích thước đầu ra theo cùng dạng công thức trên, với `dilation` mặc định [W34]:

$$
H_{out} = \left\lfloor \frac{H_{in} + 2\cdot\text{padding}[0] - \text{dilation}[0]\cdot(\text{kernel\_size}[0]-1) - 1}{\text{stride}[0]} + 1 \right\rfloor
$$

Trong đó các ký hiệu có nghĩa như trên. Khi `kernel_size=2` và `stride=2`, pooling giảm một nửa mỗi chiều.

Sơ đồ dưới đây biểu diễn kích thước khi đi qua một CNN nhỏ cho ảnh Fashion-MNIST (1 kênh, 28×28). Các con số là phép tính từ công thức ở trên (công thức lấy từ [W33][W34]), không phải số đọc trực tiếp từ một nguồn:

```mermaid
flowchart LR
  A["Ảnh 1x28x28"] --> B["Conv2d(1, 6, 5): 6x24x24"]
  B --> C["MaxPool2d(2): 6x12x12"]
  C --> D["Conv2d(6, 16, 5): 16x8x8"]
  D --> E["MaxPool2d(2): 16x4x4"]
  E --> F["Flatten: 256"]
  F --> G["Linear: 10 lớp"]
```

Kết quả $16\times 4\times 4 = 256$ là phép tính: $16 \cdot 4 \cdot 4 = 256$ đặc trưng sau lớp Flatten, với các kích thước 4 và 16 lấy từ công thức trên. Cùng công thức áp dụng cho ảnh 32×32 (cặp Conv 5×5 và Pool 2×2) cho $16\times 5\times 5$, nên con số 400 không dùng được cho ảnh 28×28. Đây là lỗi thường gặp ở mục 5.

### 3.5 Fashion-MNIST và phạm vi bài toán phân loại
Fashion-MNIST là bộ ảnh quần áo và giày dép đen trắng kích thước 28×28 pixel, một kênh, gồm 10 lớp nhãn. Trong PyTorch, bộ dữ liệu được nạp bằng `datasets.FashionMNIST` của torchvision với `train=True` cho tập huấn luyện và `train=False` cho tập kiểm thử [W35].

Bài thực hành chính của tuần này dùng Fashion-MNIST theo đề cương, với yêu cầu đạt độ chính xác tối thiểu 75% trên tập kiểm thử [S01, Chương 2, Bài thực hành]. Ghi chú mở rộng (không bắt buộc): giáo trình S01 cho phép chọn CIFAR-10 hoặc Fashion-MNIST [S01, Chương 2, Bài thực hành]. Lớp `Conv2d` và `MaxPool2d` ở mục 3.4 áp dụng cho cả hai bộ dữ liệu, nhưng CIFAR-10 có ảnh màu 3 kênh nên lớp tích chập đầu tiên sẽ là `Conv2d(3, ...)`. [Cần bổ sung tài liệu: nguồn chính thức mô tả CIFAR-10 (số ảnh, kích thước 32×32, số lớp) nếu giảng viên đưa phần mở rộng này vào.]

### 3.6 Loss, phân loại nhiều lớp và đường cong huấn luyện
Bài toán phân loại 10 lớp dùng hàm mất mát `nn.CrossEntropyLoss()` như trong ví dụ huấn luyện của tài liệu PyTorch [W32]. [Cần bổ sung tài liệu: nguồn chính thức về đầu vào của `nn.CrossEntropyLoss` (logits hay xác suất) và cách đọc đầu ra của mạng.] Giáo trình nhắc đến Softmax như một hàm kích hoạt phi tuyến [S01, Chương 2, Module 2.1]; cách áp dụng Softmax vào đầu ra phân loại sẽ được làm rõ trong bài thực hành.

Để nhận diện overfitting và underfitting trong mạng nơ-ron, sinh viên vẽ loss và accuracy của tập train và tập kiểm định qua từng epoch [S01, Chương 2, Bài thực hành]. Giáo trình nêu overfitting (quá khớp) và underfitting (thiếu khớp) là hai hiện tượng cần nhận diện, và điều chuẩn (regularization) là một kỹ thuật để tăng khả năng tổng quát hóa [S01, Chương 1, Module 1.3]. Quy tắc cụ thể dùng đường cong loss để phân biệt hai hiện tượng (loss train giảm trong khi loss kiểm định tăng là overfitting; cả hai cao và không giảm là underfitting) chưa có nguồn đã đăng ký: [Cần bổ sung tài liệu: nguồn chính thức về cách đọc đường cong loss train/kiểm định]. Tập kiểm thử chỉ được dùng để đánh giá cuối cùng [W27, mục 3.1]; không dùng tập này để chọn số epoch là suy luận từ nguyên tắc đó, không phải khẳng định trực tiếp của W27.

### 3.7 Tổng quan RNN/LSTM, GAN và Diffusion (chỉ khái niệm)
Giáo trình giới thiệu RNN/LSTM cho dữ liệu chuỗi thông qua trạng thái nhớ ẩn; GAN và Diffusion là nền tảng của AI tạo sinh hình ảnh và video, dựa trên cơ chế đối nghịch hoặc khử nhiễu lặp [S01, Chương 2, Module 2.1]. Tuần này chỉ giới thiệu khái niệm để sinh viên nhận diện, không yêu cầu cài đặt. Nội dung về mô hình ngôn ngữ dựa trên Transformer được dạy ở Tuần 5.

## 4. Ví dụ minh hoạ

### Ví dụ 1 — Tính đầu ra một perceptron và hai hàm kích hoạt [S01, Chương 2, Module 2.1][W36][W37] (CLO1 · Bloom 2)
**Đề (giả lập):** Nút có hai đầu vào $x=(2,\,-1)$, trọng số $w=(0{,}5,\,1{,}5)$, bias $b=0{,}5$. Tính $z$ và đầu ra $a$ khi dùng ReLU, rồi khi dùng Sigmoid.

**Lời giải:**
- Bước 1: tính tích vô hướng $w^T x = 0{,}5\cdot 2 + 1{,}5\cdot(-1) = 1 - 1{,}5 = -0{,}5$.
- Bước 2: cộng bias: $z = -0{,}5 + 0{,}5 = 0$.
- Bước 3: ReLU: $\text{ReLU}(0) = \max(0, 0) = 0$ [W36].
- Bước 4: Sigmoid: $\sigma(0) = \dfrac{1}{1+e^{0}} = \dfrac{1}{2} = 0{,}5$ [W37].

**Nhận xét:** Cùng một giá trị $z=0$ cho hai đầu ra khác nhau. ReLU cắt mọi giá trị âm về 0 và giữ nguyên giá trị dương. Sigmoid đưa mọi giá trị vào khoảng $(0;\,1)$: tại $z=0$ cho $0{,}5$, tại $z=-3$ cho khoảng $0{,}047$ và tại $z=2$ cho khoảng $0{,}881$ (phép tính theo công thức [W37]). Sinh viên tự tính lại hai giá trị $z=-3$ và $z=2$ để đối chiếu với các số trên.

### Ví dụ 2 — Một bước gradient bằng autograd: $f(w)=(w-3)^2$ [W30][W31] (CLO2 · Bloom 3)
**Đề:** Với $f(w)=(w-3)^2$, $w_0=0$ và $\eta=0{,}1$, dùng PyTorch để tính gradient và một bước cập nhật, rồi đối chiếu với tính tay.

**Lời giải (mã):**
```python
import torch

w = torch.tensor(0.0, requires_grad=True)   # tensor cần gradient [W30]
loss = (w - 3) ** 2                          # f(w) = (w-3)^2
loss.backward()                              # autograd tính df/dw [W30]
print(w.grad)                                # tensor(-6.) = 2*(0-3)

with torch.no_grad():                        # cập nhật không ghi vào đồ thị [W31]
    w -= 0.1 * w.grad                        # w = 0 - 0.1*(-6) = 0,6
print(w)                                     # tensor(0.6000, requires_grad=True)
```

**Lời giải tính tay:** $f'(w)=2(w-3)$, nên $f'(0)=-6$. Cập nhật $w_1 = 0 - 0{,}1\cdot(-6) = 0{,}6$. Kết quả khớp với đầu ra của `print`.

**Nhận xét:** Đây là bước đầu tiên trong chuỗi $0 \to 0{,}6 \to 1{,}08$ đã dùng ở Tuần 3 với cùng hàm và tốc độ học [W28]. Bước `loss.backward()` đã thay việc tính đạo hàm bằng tay; người học vẫn phải hiểu vì sao cập nhật phải đi ngược dấu gradient.

### Ví dụ 3 — Tính kích thước đầu ra của CNN cho Fashion-MNIST [W33][W34][W35] (CLO2 · Bloom 3)
**Đề:** Ảnh đầu vào $1\times 28\times 28$. Mạng gồm `Conv2d(1, 6, 5)`, `MaxPool2d(2)`, `Conv2d(6, 16, 5)`, `MaxPool2d(2)`, với `stride=1`, `padding=0` cho các lớp tích chập và `stride=2` cho pooling. Tính kích thước sau mỗi lớp và số đặc trưng đưa vào lớp `Linear`.

**Lời giải (phép tính theo công thức mục 3.4):**
- Bước 1, `Conv2d(1, 6, 5)`: $H_{out} = \lfloor (28 + 0 - 1\cdot(5-1) - 1)/1 + 1\rfloor = 24$. Đầu ra $6\times 24\times 24$ [W33].
- Bước 2, `MaxPool2d(2)`: $H_{out} = \lfloor (24 + 0 - 1\cdot(2-1) - 1)/2 + 1\rfloor = \lfloor 22/2\rfloor + 1 = 12$. Đầu ra $6\times 12\times 12$ [W34].
- Bước 3, `Conv2d(6, 16, 5)`: $12 - 4 = 8$. Đầu ra $16\times 8\times 8$.
- Bước 4, `MaxPool2d(2)`: $\lfloor (8-2)/2\rfloor + 1 = 4$. Đầu ra $16\times 4\times 4$.
- Bước 5, `Flatten`: $16\cdot 4\cdot 4 = 256$ đặc trưng, đưa vào `Linear(256, ...)`.

**Nhận xét:** Nếu sinh viên giữ số $16\cdot 5\cdot 5 = 400$ (tính cho ảnh 32×32, xem mục 3.4), lớp `Linear` sẽ báo lỗi kích thước khi chạy. Đây là lỗi thường gặp nhất của tuần này. Sinh viên luôn kiểm tra kích thước bằng một lần chạy thử với tensor giả trước khi viết xong mạng.

### Ví dụ 4 — Chẩn đoán overfitting từ đường cong huấn luyện [S01, Chương 1, Module 1.3] (CLO1 · Bloom 2)
**Bối cảnh (giả lập, Việt Nam):** Một xưởng may tại Việt Nam huấn luyện CNN để phân loại ảnh sản phẩm may lỗi và đạt, trên 5.000 ảnh tự chụp. Sau 20 epoch, loss train giảm đều và accuracy train đạt 98%. Trên tập kiểm định, loss tăng từ epoch thứ 8 và accuracy dừng ở 71%.

**Lời giải:**
- Bước 1: nhận diện hiện tượng. Hiện tượng cần nhận diện là overfitting (quá khớp) [S01, Chương 1, Module 1.3]. Số liệu của ví dụ (accuracy train 98%, kiểm định 71%) cho thấy khoảng cách lớn giữa hai tập, nhưng việc kết luận đây là overfitting và cách đọc đường cong loss cần nguồn: [Cần bổ sung tài liệu: nguồn định nghĩa overfitting và đường cong loss train/kiểm định, xem mục 3.6].
- Bước 2: xác định thời điểm. Loss kiểm định bắt đầu tăng từ epoch 8, trong khi loss train vẫn giảm. Đây là thời điểm đáng chú ý khi phân tích đường cong; không chọn epoch dựa trên tập kiểm thử.
- Bước 3: đề xuất hướng khắc phục có căn cứ. Điều chuẩn (regularization) và phân tích lỗi (error analysis) để quyết định nên bổ sung dữ liệu hay điều chỉnh kiến trúc mô hình [S01, Chương 1, Module 1.3]. Việc chọn cấu hình không dựa trên tập kiểm thử là suy luận từ nguyên tắc ở mục 3.6 [W27, mục 3.1].

**Nhận xét:** Không đủ dữ liệu để kết luận mô hình "tệ". Sinh viên cần trình bày cả đường cong loss lẫn accuracy, và nói rõ tập nào dùng để chọn cấu hình.

## 5. Lỗi thường gặp và hiểu lầm

| Hiểu lầm | Thực tế | Cách nhận biết (nguồn) |
|---|---|---|
| Gradient tự động được xóa sau mỗi lần backward | Gradient được cộng dồn; phải gọi `optimizer.zero_grad()` trước mỗi lần tính gradient mới | Gradient tăng bất thường qua các bước ([W31]; [W32]) |
| Learning rate càng lớn càng học nhanh | Learning rate là hệ số điều khiển kích thước bước [W28, mục 1.5.8.1]; giá trị lớn có thể khiến huấn luyện không ổn định, nhỏ quá thì học chậm [Cần bổ sung tài liệu: nguồn về hiện tượng dao động khi learning rate lớn] | So sánh Ví dụ 2 (η=0,1) và Câu hỏi 6 của Tuần 3 (η=0,5 và η=1,1, xem `tuan-03.md`) ([W28, mục 1.5.8.1]) |
| Kích thước sau Conv và Pool giữ nguyên như ví dụ LeNet 32×32 | Kích thước phải tính lại theo công thức; cho ảnh 28×28 thì lớp Linear nhận 256 đặc trưng, không phải 400 | Lỗi shape khi chạy forward; tính theo Ví dụ 3 (công thức [W33][W34]) |
| Đánh giá mạng trên chính tập train là đủ | Điểm trên dữ liệu đã học thường cao hơn điểm trên dữ liệu mới, nên không cho biết khả năng tổng quát hóa (suy luận từ Ví dụ 4) | Điểm train rất cao nhưng kiểm định thấp (Ví dụ 4; nguồn đường cong loss ở mục 3.6 còn để trống) |
| Dùng tập kiểm thử để chọn số epoch | Tập kiểm thử khi đó không còn là đánh giá độc lập | Chọn epoch theo accuracy trên tập kiểm thử (suy luận từ [W27, mục 3.1]) |
| Autograd tự tính đạo hàm nên không cần hiểu | Người học vẫn phải hiểu gradient để chẩn đoán lỗi như không cập nhật hoặc loss không giảm | Chỉ chạy được mã nhưng không giải thích được kết quả ([S01, Chương 2, Module 2.1]) |

## 6. Tóm tắt
- Perceptron tính $z=w^Tx+b$ rồi đưa qua hàm kích hoạt phi tuyến; ReLU là $\max(0,x)$, Sigmoid là $1/(1+e^{-x})$ [S01, Chương 2, Module 2.1][W36][W37].
- Mỗi bước huấn luyện gồm forward, loss, `backward()`, `optimizer.step()` và `zero_grad()`; cập nhật $w \leftarrow w-\eta\,\partial L/\partial w$ [W31][W32].
- PyTorch cung cấp Tensor và autograd: `requires_grad=True`, `.backward()`, `.grad` [W30].
- Kích thước đầu ra của `Conv2d` và `MaxPool2d` tính theo cùng một công thức với padding, dilation, kernel_size và stride [W33][W34].
- Trên Fashion-MNIST 28×28, mạng ví dụ cho ra $16\times 4\times 4 = 256$ đặc trưng trước lớp Linear (phép tính theo công thức mục 3.4 [W33][W34]).
- Overfitting: loss train giảm trong khi loss kiểm định tăng là dấu hiệu nhận diện [Cần bổ sung tài liệu: nguồn đường cong loss]; overfitting, underfitting và điều chuẩn [S01, Chương 1, Module 1.3]; không dùng tập kiểm thử để chọn cấu hình [W27, mục 3.1] (suy luận).
- RNN/LSTM, GAN và Diffusion chỉ giới thiệu khái niệm; Transformer ở Tuần 5 [S01, Chương 2, Module 2.1].

## 7. Câu hỏi ôn tập
1. Nêu bốn thành phần của một nút perceptron và giải thích vai trò của bias $b$ trong $z=w^Tx+b$. *(CLO1 · Bloom 2)* [S01, Chương 2, Module 2.1]
2. Tính $\text{ReLU}(-2)$, $\text{ReLU}(3)$ và $\sigma(0)$ theo công thức. Từ đạo hàm $\text{ReLU}'(x)=1$ khi $x>0$ và $\sigma'(x)=\sigma(x)(1-\sigma(x))$ (đạo hàm là suy luận từ công thức, không có trong [W36][W37]), giải thích vì sao ReLU không bão hòa như Sigmoid khi đầu vào dương lớn. *(CLO1 · Bloom 2)* [W36][W37]
3. Mô tả vai trò của forward, `loss.backward()`, `optimizer.step()` trong một bước huấn luyện. Vì sao phải gọi `optimizer.zero_grad()`? *(CLO1 · Bloom 2)* [W31][W32]
4. Trong quá trình huấn luyện, loss train giảm đều nhưng loss kiểm định tăng từ epoch thứ 8. Nêu tên hiện tượng [S01, Chương 1, Module 1.3] và hai dấu hiệu để nhận diện [Cần bổ sung tài liệu: nguồn đường cong loss], không dùng tập kiểm thử để kết luận. *(CLO1 · Bloom 2)*
5. Ảnh đầu vào $1\times 28\times 28$ đi qua `Conv2d(1, 8, kernel_size=3, stride=1, padding=0)` rồi `MaxPool2d(2)`. Tính kích thước đầu ra sau mỗi lớp và số đặc trưng sau Flatten. *(CLO2 · Bloom 3)* [W33][W34]
6. Viết khung mã PyTorch cho một epoch huấn luyện theo đúng thứ tự của tài liệu [W32] (dự đoán, tính loss, `backward()`, `step()`, `zero_grad()`). Sau đó dự đoán và kiểm chứng bằng một đoạn mã nhỏ, với bộ tối ưu `torch.optim.SGD` thuần (không momentum, không weight decay): (a) nếu đặt `optimizer.zero_grad()` giữa `loss.backward()` và `optimizer.step()` ở bước đầu tiên, trọng số có thay đổi sau `step()` không, và vì sao? Nêu kết quả với cài đặt mặc định `zero_grad(set_to_none=True)` và với `set_to_none=False`; sau đó lặp lại với `torch.optim.Adam` (gợi ý: Adam chỉ đổi trọng số khi đã có trạng thái từ các bước trước); (b) nếu bỏ hẳn `optimizer.zero_grad()`, `.grad` của một tham số thay đổi thế nào qua hai batch liên tiếp? *(CLO2 · Bloom 3)* [W31][W32]
7. Thiết kế một thí nghiệm CNN trên Fashion-MNIST: nêu cách chia dữ liệu, các đại lượng cần ghi qua từng epoch, và cách trình bày kết quả trên tập kiểm thử để đạt tiêu chí accuracy tối thiểu 75%. *(CLO2 · Bloom 3)* [S01, Chương 2, Bài thực hành][W35]

**Đáp án mẫu (dành cho giảng viên):**
- Câu 1: Bốn thành phần là đầu vào $x$, trọng số $w$, bias $b$ và hàm kích hoạt $f$ [S01, Chương 2, Module 2.1]. Bias $b$ là hệ số chặn: dịch điểm quyết định của nút, vì $z=w^Tx+b$ cộng thêm $b$ vào tích vô hướng (công thức ở mục 3.1).
- Câu 2: $\text{ReLU}(-2)=0$, $\text{ReLU}(3)=3$, $\sigma(0)=0{,}5$ [W36][W37]. Với $x>0$ lớn, $\text{ReLU}'(x)=1$ không đổi, còn $\sigma'(x)=\sigma(x)(1-\sigma(x))$ tiến về 0 khi $x$ lớn (suy luận từ công thức đạo hàm, không có trong [W36][W37]), nên gradient của Sigmoid bị "bão hòa" còn ReLU thì không.
- Câu 3: Forward tạo dự đoán; `loss.backward()` tính gradient của loss theo các tham số; `optimizer.step()` cập nhật tham số theo gradient; `optimizer.zero_grad()` xóa gradient cũ vì gradient được cộng dồn qua các lần `backward()` [W31][W32].
- Câu 5: Conv2d(1, 8, 3): $28-3+1=26$, đầu ra $8\times 26\times 26$ [W33]. MaxPool2d(2): $\lfloor(26-1-1)/2\rfloor+1=13$, đầu ra $8\times 13\times 13$ [W34]. Sau Flatten: $8\cdot 13\cdot 13=1352$ đặc trưng (phép tính từ công thức).
- Câu 6(a): Với mặc định `zero_grad(set_to_none=True)`, `.grad` là `None` và `step()` bỏ qua tham số, nên cả SGD thuần lẫn Adam đều **không** đổi trọng số. Với `set_to_none=False`, `.grad` là tensor 0: SGD thuần cập nhật $w \leftarrow w-\eta\cdot 0$ nên không đổi; Adam ở bước đầu tiên cũng không đổi vì trạng thái $m = v = 0$. Adam chỉ đổi trọng số ở các bước sau, khi trạng thái động lượng và phương sai từ bước trước khác 0, dù gradient hiện tại bằng 0. Hành vi mặc định này cần nguồn PyTorch chính thức: [Cần bổ sung tài liệu: trang gốc PyTorch về `zero_grad(set_to_none)` và `Adam.step`]. Giảng viên chạy đoạn mã in `w` trước và sau `step()` qua vài bước, ở cả hai cài đặt, để kiểm chứng trên phiên bản PyTorch đang dùng trước khi chốt.
- Câu 6(b): Gradient bị cộng dồn. Sau batch 1 là $g_1$; sau batch 2 khi không xóa là $g_1 + g_2$, nên bước cập nhật dùng tổng gradient của nhiều batch thay vì gradient của một batch. Đáp án này không phụ thuộc bộ tối ưu.
- Câu 7: Chia dữ liệu thành tập train (học tham số), tập kiểm định (theo dõi và chọn cấu hình) và tập kiểm thử (đánh giá cuối cùng, không dùng để chọn epoch) [W27, mục 3.1][S01, Chương 2, Bài thực hành]. Ghi loss và accuracy của train và kiểm định qua từng epoch. Báo cáo accuracy trên tập kiểm thử một lần sau khi đã chốt cấu hình, kèm đường cong và nêu rõ tập nào dùng để chọn cấu hình. Ngưỡng 75% theo [S01, Chương 2, Bài thực hành]; tập dữ liệu Fashion-MNIST theo [W35].

## 8. Tài liệu tham khảo
- [S01] Giáo trình "Làm chủ AI từ cơ bản đến nâng cao", Chương 1 (Module 1.2, 1.3), Chương 2 (Module 2.1, Bài thực hành Chương 2).
- [W18] NumPy: the absolute basics for beginners (truy cập 2026-12-15).
- [W27] scikit-learn, Cross-validation: evaluating estimator performance, mục 3.1 (truy cập 2026-12-17).
- [W28] scikit-learn, Stochastic Gradient Descent, mục 1.5.8.1 (truy cập 2026-12-17).
- [W30] PyTorch, Autograd: Automatic Differentiation (truy cập 2026-12-17). https://docs.pytorch.org/tutorials/beginner/blitz/autograd_tutorial.html
- [W31] PyTorch, Neural Networks (truy cập 2026-12-17). https://docs.pytorch.org/tutorials/beginner/blitz/neural_networks_tutorial.html
- [W32] PyTorch, Optimizing Model Parameters (truy cập 2026-12-17). https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html
- [W33] PyTorch, torch.nn.Conv2d (truy cập 2026-12-17). https://docs.pytorch.org/docs/2.15/generated/torch.nn.Conv2d.html
- [W34] PyTorch, torch.nn.MaxPool2d (truy cập 2026-12-17). https://docs.pytorch.org/docs/2.15/generated/torch.nn.MaxPool2d.html
- [W35] PyTorch, Quickstart (truy cập 2026-12-17). https://docs.pytorch.org/tutorials/beginner/basics/quickstart_tutorial.html
- [W36] PyTorch, torch.nn.ReLU (truy cập 2026-12-17). https://docs.pytorch.org/docs/2.15/generated/torch.nn.ReLU.html
- [W37] PyTorch, torch.nn.Sigmoid (truy cập 2026-12-17). https://docs.pytorch.org/docs/2.15/generated/torch.nn.Sigmoid.html
- Xem Tuần 3 cho overfitting và đánh giá mô hình; xem Tuần 5 cho Transformer.

## 9. Kế hoạch lên lớp
Chuẩn bị của sinh viên (lớp học đảo ngược, theo đề cương tuần 4): đọc Module 2.1 của S01 và mục 3.1–3.2 của bài giảng này trước buổi học.

Buổi lý thuyết (100 phút):

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–10 | Nối mạch Tuần 3: hỏi nhanh về train/test và dấu hiệu overfitting | Trả lời miệng, ghi ý chính | CLO1 |
| 10–30 | Trình bày perceptron, $z=w^Tx+b$, ReLU và Sigmoid; Ví dụ 1 trên bảng | Tính tay Ví dụ 1 với $z=-3$ và $z=2$ | CLO1 |
| 30–50 | Forward, backward, cập nhật $w \leftarrow w-\eta\,\partial L/\partial w$; sơ đồ vòng lặp huấn luyện | Ghi lại thứ tự 5 bước trong một epoch; trả lời câu hỏi nhanh về `zero_grad` | CLO1 |
| 50–70 | Tensor và autograd; demo Ví dụ 2 trên máy giảng viên | Chạy lại mã Ví dụ 2 và đối chiếu với tính tay | CLO2 |
| 70–90 | Công thức Conv2d, MaxPool2d; Ví dụ 3 và sơ đồ kích thước CNN | Tính kích thước từng lớp theo đề bài cải biên, so với đáp án giảng viên | CLO2 |
| 90–100 | Tóm tắt mục 6; Ví dụ 4 về overfitting trong mạng nơ-ron (nêu nhanh); phát đề thực hành | Ghi câu hỏi cần hỏi khi làm lab | CLO1, CLO2 |

Buổi thực hành (100 phút):

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–15 | Hướng dẫn môi trường (Colab hoặc máy có PyTorch), tạo tensor, kiểm tra `requires_grad` | Chạy các ô đầu của notebook khung | CLO2 |
| 15–35 | Hướng dẫn autograd và chạy lại bước gradient của Ví dụ 2 trên mô hình nhỏ | Hoàn thành ô autograd, so với tính tay | CLO2 |
| 35–60 | Hướng dẫn Softmax, cross-entropy và xây CNN với Conv2d, MaxPool2d trên Fashion-MNIST; yêu cầu in kích thước từng lớp (theo LAB-04) | Hoàn thiện các hàm Softmax, cross-entropy và CNN; in shape từng lớp | CLO2 |
| 60–85 | Hướng dẫn hàm huấn luyện và đánh giá một epoch; chạy notebook Phần D đúng **1 epoch** để kiểm tra vòng lặp (theo LAB-04) | Hoàn thiện `train_one_epoch`, `evaluate`, kiểm tra loss train giảm sau 1 epoch; chưa đánh giá tập kiểm thử | CLO2 |
| 85–100 | Nhắc tiêu chí: ≥75% trên tập kiểm thử, đánh giá một lần sau khi chốt số epoch trên tập kiểm định; thu bản tiến độ (không chấm riêng) | Nộp bản tiến độ (`lab04.py` và notebook đến hết Phần D); ghi việc còn lại cho phần làm về nhà | CLO1, CLO2 |

Ghi chú tổng: 100 phút lý thuyết + 100 phút thực hành = 2 giờ + 2 giờ, khớp đề cương tuần 4 [đề cương mục 5]. Đề bài và notebook khung theo LAB-04 (`curriculum/02-labs/lab-04/`). Phần còn lại là bài làm về nhà có thu, tính điểm: chạy đủ số epoch, vẽ đường cong loss/accuracy train và kiểm định, chốt số epoch trên tập kiểm định rồi mới đánh giá tập kiểm thử đúng một lần (Phần F) và viết báo cáo 5–8 dòng; tập kiểm thử chỉ dùng cho đánh giá cuối cùng [W27, mục 3.1]. Nội dung Softmax trong mục 3.6 cần LAB-04 đảm bảo có phần áp dụng; nếu không, chuyển sang bài giảng.
