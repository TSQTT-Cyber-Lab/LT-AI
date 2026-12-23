---
tuan: 4
bai_giang: curriculum/01-lectures/tuan-04.md
lab: curriculum/02-labs/lab-04/README.md
clo: [CLO1, CLO2]
so_slide: 27
tep_xuat: exports/slides/AI401_Tuan04_Mang-no-ron-va-PyTorch.pptx
---

# Đặc tả slide tuần 4 — Mạng nơ-ron và PyTorch: tensor, autograd, CNN

Đọc `_QUY-UOC-CHUNG.md` trước. Buổi LT 100 phút + phần mở đầu TH. Lớp học đảo ngược: sinh viên đã đọc Module 2.1 của S01 và mục 3.1–3.2 bài giảng trước buổi học. Các số ghi "phép tính" là tính từ công thức trong bài, không phải số đọc trực tiếp từ nguồn.

### S01 · K1 · MẠNG NƠ-RON VÀ PYTORCH
- Thông điệp: mở đầu tuần 4.
- Chữ trên slide:
  - Tiêu đề: MẠNG NƠ-RON VÀ PYTORCH
  - Phụ đề: Lập trình AI · Tuần 4 · Khoa Hàng không và Công nghệ ứng dụng
- Hình: không (dùng nền bìa của mẫu)
- Ghi chú người nói: Tuần 3 đã học scikit-learn, train/test, overfitting và bốn chỉ số phân loại; tuần này chuyển sang mạng nơ-ron và PyTorch. Transformer, tokenization và embedding ở Tuần 5.
- Nguồn: bài giảng, phần ghi chú đầu bài.

### S02 · K5 · MỤC TIÊU BÀI HỌC
- Thông điệp: ba mục CLO1 về cơ chế, hai mục CLO2 về lập trình PyTorch.
- Chữ trên slide:
  - Mô tả perceptron, vai trò ReLU và Sigmoid (CLO1)
  - Giải thích forward, backward, cập nhật trọng số (CLO1)
  - Nhận diện overfitting qua đường cong huấn luyện (CLO1)
  - Dùng tensor, autograd, viết vòng lặp huấn luyện (CLO2)
  - Tính kích thước Conv2d, MaxPool2d; xây CNN Fashion-MNIST (CLO2)
- Hình: không
- Ghi chú người nói: Bảy mục tiêu ở mục 1 được gộp thành 5 dòng; mục CNN gồm cả vẽ loss, accuracy theo epoch và báo cáo trên tập kiểm thử [S01, Chương 2, Bài thực hành][W35]. CLO1 ở Bloom 2, CLO2 ở Bloom 3.
- Nguồn: bài giảng mục 1.

### S03 · K4 · TRAIN CAO, TEST THẤP NGHĨA LÀ GÌ?
- Thông điệp: câu hỏi mở đầu, nối mạch Tuần 3.
- Chữ trên slide:
  - Tiêu đề: TRAIN CAO, TEST THẤP NGHĨA LÀ GÌ?
  - Mô tả: Nhắc lại Tuần 3: train/test và dấu hiệu overfitting
- Hình: ảnh nền có sẵn của mẫu
- Ghi chú người nói: Hỏi nhanh, sinh viên trả lời miệng và ghi ý chính. Quay lại câu hỏi này ở phần đường cong huấn luyện (S18, S19).
- Nguồn: bài giảng mục 9, buổi LT phút 0–10.

### S04 · K3 · PERCEPTRON VÀ HÀM KÍCH HOẠT
- Thông điệp: ngăn phần 1.
- Chữ trên slide:
  - Tiêu đề: PERCEPTRON VÀ HÀM KÍCH HOẠT
  - Phụ đề: Nút tính toán của mạng nơ-ron
- Hình: không
- Ghi chú người nói: Chuyển sang cấu trúc một nút và hai hàm kích hoạt.
- Nguồn: bài giảng mục 3.1.

### S05 · K5 · MỘT NÚT PERCEPTRON
- Thông điệp: nút tính tổng có trọng số cộng bias, rồi đưa qua hàm kích hoạt.
- Chữ trên slide:
  - Đầu vào x, trọng số w, bias b
  - z: tổng có trọng số cộng bias
  - Đầu ra a = f(z), f là hàm kích hoạt
  - Bias dịch điểm quyết định của nút
- Hình: CONG-THUC — công thức mục 3.1, chép nguyên văn: `z = w^{T} x + b = \sum_{i=1}^{n} w_i x_i + b`
- Ghi chú người nói: Giáo trình mô tả perceptron là cấu trúc nút tính toán và nêu vai trò của hàm kích hoạt phi tuyến ReLU, Sigmoid, Softmax [S01, Chương 2, Module 2.1]. Giải thích ký hiệu theo đoạn "Trong đó": mỗi w_i quyết định mức ảnh hưởng của x_i, w^T x là tích vô hướng.
- Nguồn: [S01, Chương 2, Module 2.1]

### S06 · K5 · RELU VÀ SIGMOID
- Thông điệp: ReLU cắt giá trị âm về 0; Sigmoid đưa mọi giá trị vào khoảng (0; 1).
- Chữ trên slide:
  - ReLU giữ giá trị dương, đưa giá trị âm về 0
  - Áp dụng từng phần tử
  - Sigmoid đưa mọi giá trị vào khoảng (0; 1)
- Hình: CONG-THUC — hai công thức mục 3.1, chép nguyên văn: `\text{ReLU}(x) = \max(0, x), \qquad \sigma(x) = \frac{1}{1 + e^{-x}}`
- Ghi chú người nói: ReLU theo [W36], Sigmoid theo [W37], e là cơ số logarit tự nhiên. Ý "không có hàm phi tuyến thì nhiều lớp tuyến tính xếp chồng vẫn chỉ tương đương một phép biến đổi tuyến tính" là suy luận của bài giảng từ công thức z = wᵀx + b, không có nguồn riêng; nói miệng và nêu rõ là suy luận.
- Nguồn: [W36], [W37]

### S07 · K5 · VÍ DỤ 1: ĐẦU RA PERCEPTRON
- Thông điệp: cùng z = 0 nhưng ReLU cho 0, Sigmoid cho 0,5.
- Chữ trên slide:
  - x = (2, −1), w = (0,5; 1,5), b = 0,5
  - wᵀx = 1 − 1,5 = −0,5, nên z = 0
  - ReLU(0) = 0; Sigmoid(0) = 0,5
  - Sigmoid(−3) ≈ 0,047; Sigmoid(2) ≈ 0,881
- Hình: SO-DO — vẽ theo đề Ví dụ 1: hai nút đầu vào "x1 = 2", "x2 = −1" nối tới nút "Σ + b" với nhãn cạnh "w1 = 0,5", "w2 = 1,5"; nút "Σ + b" có nhãn "b = 0,5"; mũi tên ra nút "z = 0", rồi tách hai nhánh "ReLU: 0" và "Sigmoid: 0,5"
- Ghi chú người nói: Tính trên bảng theo 4 bước của lời giải [S01, Chương 2, Module 2.1][W36][W37]. Cho sinh viên tự tính Sigmoid tại z = −3 và z = 2 để đối chiếu; hai số này là phép tính theo công thức [W37], dữ liệu đề là giả lập.
- Nguồn: bài giảng Ví dụ 1; [W36], [W37]

### S08 · K3 · HUẤN LUYỆN MẠNG NƠ-RON
- Thông điệp: ngăn phần 2.
- Chữ trên slide:
  - Tiêu đề: HUẤN LUYỆN MẠNG NƠ-RON
  - Phụ đề: Forward, backward và cập nhật trọng số
- Hình: không
- Ghi chú người nói: Chuyển sang quy trình một bước huấn luyện.
- Nguồn: bài giảng mục 3.2.

### S09 · K5 · BA BƯỚC LẶP LẠI
- Thông điệp: forward tạo dự đoán, backward tính gradient, cập nhật đi ngược gradient.
- Chữ trên slide:
  - Forward: đưa dữ liệu qua các lớp, tạo dự đoán
  - Backward: tính gradient của loss theo từng tham số
  - Cập nhật: đi ngược hướng gradient
  - PyTorch: weight = weight - learning_rate * gradient
- Hình: CONG-THUC — quy tắc SGD mục 3.2, chép nguyên văn: `w \leftarrow w - \eta \cdot \frac{\partial L}{\partial w}`
- Ghi chú người nói: Quy trình ba bước theo [S01, Chương 2, Module 2.1]; trong PyTorch phần gradient do autograd làm, người học viết luồng forward [W31]. Công thức cùng bản chất với quy tắc cập nhật Tuần 3 [W28, mục 1.5.8.1]. Lan truyền ngược là áp dụng đạo hàm theo chuỗi lên đồ thị tính toán; giáo trình chỉ yêu cầu hiểu ở mức khái niệm.
- Nguồn: [S01, Chương 2, Module 2.1], [W31], [W28, mục 1.5.8.1]

### S10 · K5 · VÒNG LẶP HUẤN LUYỆN
- Thông điệp: năm bước đúng thứ tự cho mỗi batch, có xóa gradient cũ.
- Chữ trên slide:
  - Mỗi batch: năm bước đúng thứ tự
  - Gradient được cộng dồn qua các lần backward
  - Phải gọi zero_grad() để xóa gradient cũ
- Hình: SO-DO — khối mermaid thứ nhất mục 3.2, chép nhãn nguyên văn, vòng kín trái sang phải: "Batch dữ liệu X, nhãn y" → "Forward: pred = model(X)" → "Tính loss = loss_fn(pred, y)" → "loss.backward(): tính gradient" → "optimizer.step(): cập nhật tham số" → "optimizer.zero_grad(): xóa gradient" → quay về "Batch dữ liệu X, nhãn y"
- Ghi chú người nói: Vòng lặp theo tài liệu PyTorch: dự đoán, tính loss, loss.backward(), optimizer.step(), optimizer.zero_grad() [W32]. Gradient cộng dồn nên phải xóa trước mỗi lần tính mới [W31][W32]. Cho sinh viên ghi lại thứ tự 5 bước.
- Nguồn: [W31], [W32]

### S11 · K3 · TENSOR VÀ AUTOGRAD
- Thông điệp: ngăn phần 3.
- Chữ trên slide:
  - Tiêu đề: TENSOR VÀ AUTOGRAD
  - Phụ đề: Để PyTorch tính gradient thay ta
- Hình: không
- Ghi chú người nói: Chuyển sang công cụ: tensor và đạo hàm tự động.
- Nguồn: bài giảng mục 3.3.

### S12 · K5 · TENSOR VÀ AUTOGRAD
- Thông điệp: bật requires_grad, gọi backward() trên loss, đọc gradient ở .grad.
- Chữ trên slide:
  - Tensor: mảng nhiều chiều, giống ndarray
  - requires_grad=True: autograd theo dõi phép toán
  - backward() trên đại lượng vô hướng, thường là loss
  - Gradient lưu trong thuộc tính .grad
  - Cập nhật tham số trong torch.no_grad()
- Hình: không
- Ghi chú người nói: Tensor tương tự ndarray về shape và chỉ số [W18]; giáo trình nêu hai lợi thế của PyTorch là Tensor tăng tốc GPU và autograd [S01, Chương 2, Module 2.1]. Cơ chế requires_grad, backward(), .grad theo [W30]; cập nhật trong torch.no_grad() vì bước này không nên ghi vào đồ thị gradient [W31].
- Nguồn: [W18], [W30], [W31], [S01, Chương 2, Module 2.1]

### S13 · K5 · VÍ DỤ 2: MỘT BƯỚC GRADIENT
- Thông điệp: autograd cho cùng kết quả với tính tay: grad = −6, w1 = 0,6.
- Chữ trên slide:
  - f(w) = (w − 3)², w0 = 0, η = 0,1
  - Tính tay: f'(0) = 2(0 − 3) = −6
  - w1 = 0 − 0,1 · (−6) = 0,6
  - Khớp bước đầu của chuỗi Tuần 3
- Hình: MA — khối mã Ví dụ 2, chép nguyên văn (10 dòng):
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
- Ghi chú người nói: Demo trên máy giảng viên, sinh viên chạy lại và đối chiếu với tính tay [W30][W31]. Đây là bước đầu trong chuỗi 0, 0,6, 1,08 đã dùng ở Tuần 3 [W28]. backward() thay việc tính đạo hàm bằng tay, nhưng người học vẫn phải hiểu vì sao cập nhật đi ngược dấu gradient.
- Nguồn: bài giảng Ví dụ 2; [W28], [W30], [W31]

### S14 · K3 · MẠNG NƠ-RON TÍCH CHẬP
- Thông điệp: ngăn phần 4.
- Chữ trên slide:
  - Tiêu đề: MẠNG NƠ-RON TÍCH CHẬP
  - Phụ đề: Conv2d, MaxPool2d và Fashion-MNIST
- Hình: không
- Ghi chú người nói: CNN dùng lớp tích chập và lớp gộp để trích xuất đặc trưng không gian, phù hợp nhận diện hình ảnh [S01, Chương 2, Module 2.1].
- Nguồn: [S01, Chương 2, Module 2.1]

### S15 · K5 · KÍCH THƯỚC ĐẦU RA CONV2D
- Thông điệp: Conv2d và MaxPool2d dùng cùng một công thức kích thước đầu ra.
- Chữ trên slide:
  - padding: số pixel đệm quanh ảnh
  - kernel_size: kích thước cửa sổ lọc
  - stride: bước trượt; dilation: khoảng cách phần tử kernel
  - stride=1, padding=0: H_out = H_in − kernel_size + 1
  - MaxPool2d(2), stride 2: giảm một nửa mỗi chiều
- Hình: CONG-THUC — công thức mục 3.4, chép nguyên văn: `H_{out} = \left\lfloor \frac{H_{in} + 2\cdot\text{padding}[0] - \text{dilation}[0]\cdot(\text{kernel\_size}[0]-1) - 1}{\text{stride}[0]} + 1 \right\rfloor`
- Ghi chú người nói: Công thức Conv2d theo [W33]; MaxPool2d lấy giá trị lớn nhất trong mỗi cửa sổ và có cùng dạng công thức [W34]. Chiều rộng tính tương tự với chỉ số [1]. Dạng rút gọn khi dilation = 1, padding = 0, stride = 1 là phép tính từ công thức.
- Nguồn: [W33], [W34]

### S16 · K5 · VÍ DỤ 3: CNN CHO ẢNH 28×28
- Thông điệp: ảnh 28×28 cho 256 đặc trưng trước lớp Linear, không phải 400.
- Chữ trên slide:
  - Chiều cao qua từng lớp: 28, 24, 12, 8, 4
  - Flatten: 16 · 4 · 4 = 256 đặc trưng
  - 400 là số của ảnh 32×32
  - Chạy thử tensor giả để kiểm tra shape
- Hình: SO-DO — khối mermaid thứ hai mục 3.4, chép nhãn nguyên văn, trái sang phải: "Ảnh 1x28x28" → "Conv2d(1, 6, 5): 6x24x24" → "MaxPool2d(2): 6x12x12" → "Conv2d(6, 16, 5): 16x8x8" → "MaxPool2d(2): 16x4x4" → "Flatten: 256" → "Linear: 10 lớp"; ghi dưới sơ đồ "Phép tính từ công thức [W33][W34]"
- Ghi chú người nói: Cho sinh viên tính từng bước theo công thức trước khi hiện sơ đồ [W33][W34]. Nếu giữ số 16 · 5 · 5 = 400 của ảnh 32×32, lớp Linear báo lỗi kích thước khi chạy; đây là lỗi thường gặp nhất của tuần.
- Nguồn: bài giảng Ví dụ 3; [W33], [W34], [W35]

### S17 · K5 · FASHION-MNIST VÀ HÀM MẤT MÁT
- Thông điệp: bài TH phân loại 10 lớp ảnh 28×28, cần accuracy tối thiểu 75% trên tập kiểm thử.
- Chữ trên slide:
  - Ảnh quần áo, giày dép đen trắng 28×28, một kênh
  - 10 lớp nhãn
  - Nạp bằng datasets.FashionMNIST, train=True hoặc False
  - Hàm mất mát: nn.CrossEntropyLoss()
  - Yêu cầu: accuracy ≥ 75% trên tập kiểm thử
- Hình: không
- Ghi chú người nói: Mô tả bộ dữ liệu và cách nạp theo [W35]; ngưỡng 75% theo [S01, Chương 2, Bài thực hành]; CrossEntropyLoss theo ví dụ huấn luyện [W32]. Đầu vào của CrossEntropyLoss là logits hay xác suất chưa có nguồn, không khẳng định trên lớp. CIFAR-10 chỉ là mở rộng không bắt buộc, phần mô tả CIFAR-10 cũng chưa có nguồn.
- Nguồn: [W32], [W35], [S01, Chương 2, Bài thực hành]

### S18 · K5 · ĐƯỜNG CONG HUẤN LUYỆN
- Thông điệp: theo dõi loss và accuracy của train và kiểm định qua từng epoch; tập kiểm thử để dành cho cuối.
- Chữ trên slide:
  - Vẽ loss, accuracy của train và kiểm định theo epoch
  - Hai hiện tượng cần nhận diện: overfitting, underfitting
  - Điều chuẩn giúp tăng khả năng tổng quát hoá
  - Tập kiểm thử chỉ dùng đánh giá cuối cùng
- Hình: không
- Ghi chú người nói: Yêu cầu vẽ đường cong theo [S01, Chương 2, Bài thực hành]; overfitting, underfitting và điều chuẩn theo [S01, Chương 1, Module 1.3]; vai trò tập kiểm thử theo [W27, mục 3.1]. Quy tắc đọc đường cong (loss train giảm, loss kiểm định tăng là overfitting) chưa có nguồn, chỉ nêu như gợi ý quan sát. Không chọn số epoch theo tập kiểm thử là suy luận từ nguyên tắc của [W27].
- Nguồn: [S01, Chương 2, Bài thực hành], [S01, Chương 1, Module 1.3], [W27, mục 3.1]

### S19 · K5 · VÍ DỤ 4: ĐỌC ĐƯỜNG CONG
- Thông điệp: cần cả đường cong loss lẫn accuracy, và nói rõ tập nào dùng để chọn cấu hình.
- Chữ trên slide:
  - Xưởng may: 5.000 ảnh, 20 epoch (giả lập)
  - Train: loss giảm đều, accuracy 98%
  - Kiểm định: loss tăng từ epoch 8, accuracy 71%
  - Hướng xử lý: điều chuẩn, phân tích lỗi
  - Không chọn epoch theo tập kiểm thử
- Hình: không
- Ghi chú người nói: Hỏi lớp: hiện tượng cần nhận diện ở đây là gì [S01, Chương 1, Module 1.3]? Bài giảng ghi rằng kết luận overfitting từ đường cong loss cần nguồn, hiện chưa có nguồn, nên trình bày như nhận định cần kiểm chứng. Điều chuẩn và phân tích lỗi theo [S01, Chương 1, Module 1.3]; nguyên tắc tập kiểm thử theo [W27, mục 3.1].
- Nguồn: bài giảng Ví dụ 4; [S01, Chương 1, Module 1.3], [W27, mục 3.1]

### S20 · K2 · RNN, GAN VÀ DIFFUSION
- Thông điệp: chỉ giới thiệu khái niệm để nhận diện, không cài đặt.
- Chữ trên slide:
  - Mô tả: Chỉ khái niệm, không cài đặt; Transformer ở Tuần 5
  - Thẻ 1 (Navy): RNN/LSTM: dữ liệu chuỗi, trạng thái nhớ ẩn
  - Thẻ 2 (Gold): GAN: cơ chế đối nghịch
  - Thẻ 3 (Crimson): Diffusion: khử nhiễu lặp
- Hình: không (thẻ chỉ có chữ, bỏ ảnh của thẻ mẫu)
- Ghi chú người nói: GAN và Diffusion là nền tảng của AI tạo sinh hình ảnh và video [S01, Chương 2, Module 2.1]. Nêu nhanh, không đi vào chi tiết.
- Nguồn: [S01, Chương 2, Module 2.1]

### S21 · K5 · NHỮNG HIỂU LẦM THƯỜNG GẶP
- Thông điệp: bốn hiểu lầm về gradient, kích thước và đánh giá.
- Chữ trên slide:
  - Gradient cộng dồn, phải zero_grad()
  - Tính lại kích thước cho ảnh 28×28
  - Không chọn epoch theo tập kiểm thử
- Hình: BANG — 4 hàng của bảng mục 5 (hàng 1, 3, 5, 6), cột Hiểu lầm | Thực tế, chép nguyên văn, bỏ cột "Cách nhận biết (nguồn)", ghi nguồn [W31], [W32], [W33], [W34], [W27] dưới bảng:

  | Hiểu lầm | Thực tế |
  |---|---|
  | Gradient tự động được xóa sau mỗi lần backward | Gradient được cộng dồn; phải gọi `optimizer.zero_grad()` trước mỗi lần tính gradient mới |
  | Kích thước sau Conv và Pool giữ nguyên như ví dụ LeNet 32×32 | Kích thước phải tính lại theo công thức; cho ảnh 28×28 thì lớp Linear nhận 256 đặc trưng, không phải 400 |
  | Dùng tập kiểm thử để chọn số epoch | Tập kiểm thử khi đó không còn là đánh giá độc lập |
  | Autograd tự tính đạo hàm nên không cần hiểu | Người học vẫn phải hiểu gradient để chẩn đoán lỗi như không cập nhật hoặc loss không giảm |
- Ghi chú người nói: Hàng "Dùng tập kiểm thử để chọn số epoch" là suy luận từ [W27, mục 3.1]. Hai hàng còn lại nói miệng: learning rate lớn có thể làm huấn luyện không ổn định (bài giảng ghi chưa có nguồn về dao động), và đánh giá trên tập train không cho biết khả năng tổng quát hoá (suy luận từ Ví dụ 4).
- Nguồn: [W31], [W32], [W33], [W34], [W27, mục 3.1], [S01, Chương 2, Module 2.1]

### S22 · K5 · TÓM TẮT
- Thông điệp: 5 ý cần nhớ.
- Chữ trên slide:
  - Perceptron: z = wᵀx + b qua hàm kích hoạt
  - Một bước: forward, loss, backward(), step(), zero_grad()
  - Autograd: requires_grad=True, .backward(), .grad
  - Conv2d, MaxPool2d: cùng công thức kích thước
  - Ảnh 28×28: 256 đặc trưng trước lớp Linear
- Hình: không
- Ghi chú người nói: Theo mục 6 bài giảng. RNN/LSTM, GAN, Diffusion chỉ ở mức khái niệm; Transformer ở Tuần 5. Ý về đường cong loss trong mục 6 còn chờ nguồn nên không đưa lên slide.
- Nguồn: [S01, Chương 2, Module 2.1], [W30], [W31], [W32], [W33], [W34], [W36], [W37]

### S23 · K5 · KIỂM TRA NHANH
- Thông điệp: 3 câu hỏi không chấm điểm.
- Chữ trên slide:
  - 1. Bốn thành phần của perceptron? Vai trò của bias?
  - 2. Vì sao phải gọi optimizer.zero_grad()?
  - 3. 1×28×28 qua Conv2d(1, 8, 3), MaxPool2d(2): kích thước?
- Hình: không
- Ghi chú người nói: Câu 1, 3, 5 mục 7. Câu 3 hỏi thêm số đặc trưng sau Flatten. Đáp án mẫu ở mục 7 bài giảng, không chiếu lên slide.
- Nguồn: bài giảng mục 7.

### S24 · K3 · THỰC HÀNH
- Thông điệp: chuyển sang buổi TH.
- Chữ trên slide:
  - Tiêu đề: THỰC HÀNH
  - Phụ đề: LAB-04: CNN trên Fashion-MNIST
- Hình: không
- Ghi chú người nói: Buổi TH 100 phút: môi trường, autograd, CNN, vòng lặp huấn luyện chạy 1 epoch.
- Nguồn: bài giảng mục 9.

### S25 · K5 · LAB-04: NHIỆM VỤ
- Thông điệp: 8 hàm bắt buộc với 26 test, kèm notebook huấn luyện phần A đến H.
- Chữ trên slide:
  - Nhiệm vụ 1: perceptron, gradient_step, conv_output_size
  - Nhiệm vụ 2: CNN, Softmax, cross-entropy, huấn luyện, đánh giá
  - Bắt buộc: 8 hàm, 26 test tự động
  - Notebook phần A đến H trên Fashion-MNIST
  - Nhiệm vụ 3 tuỳ chọn, không tính điểm
- Hình: không
- Ghi chú người nói: Làm trong starter/lab04.py, giữ nguyên tên hàm và chữ ký. Lab ghi phần Softmax, cross-entropy trên logits và argmax còn cần bổ sung nguồn; các test kiểm chứng hành vi với PyTorch. Không đưa lời giải lên slide.
- Nguồn: lab-04/README.md

### S26 · K5 · LAB-04: TRÊN LỚP, VỀ NHÀ, NỘP
- Thông điệp: trên lớp chạy đến Phần D; tập kiểm thử chỉ đánh giá một lần, ở nhà.
- Chữ trên slide:
  - Trên lớp: đến hết Phần D, chạy 1 epoch
  - Cuối buổi nộp bản tiến độ, không chấm riêng
  - Về nhà: chốt số epoch trên tập kiểm định
  - Phần F: đánh giá kiểm thử đúng một lần, cần ≥ 75%
  - Nộp lab04.py, notebook, ket_qua_kiem_thu.json
- Hình: không
- Ghi chú người nói: Phần F có hai chốt chặn: cờ DA_CHOT_EPOCH và tệp ket_qua_kiem_thu.json ghi kết quả lần đánh giá đầu tiên. Không sửa mô hình sau khi xem kết quả kiểm thử; chưa đạt 75% thì ghi trung thực trong Phần H. Chấm: test 6 điểm, mã 2, notebook và báo cáo 2. Thời gian mỗi epoch trên CPU chưa đo; hạn nộp do giảng viên quyết.
- Nguồn: lab-04/README.md

### S27 · K6 · CẢM ƠN
- Thông điệp: kết thúc.
- Chữ trên slide: dùng nguyên slide cảm ơn của mẫu.
- Hình: không
- Ghi chú người nói: Nhắc chuẩn bị tuần 5 (Transformer, tokenization, embedding): đọc trước Module 2.2 của S01.
- Nguồn: không.
