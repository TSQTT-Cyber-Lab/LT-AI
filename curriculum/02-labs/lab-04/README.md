# Bài thực hành tuần 4 — Mạng nơ-ron và PyTorch: tensor, autograd, CNN

Mã bài: LAB-04 · Học phần AI401 · Buổi thực hành tuần 4 (bài giảng: `curriculum/01-lectures/tuan-04.md`, mục 9).
Cải biên từ bài tập cũ: không có (registry không có nguồn nhóm `exercise`/`exam`; bài được thiết kế mới trên bộ Fashion-MNIST [W35] và các ví dụ của LEC-04).

## 1. Mục tiêu
- Mô tả một nút perceptron $z=w^Tx+b$ và giải thích cách tính đầu ra với hai hàm kích hoạt ReLU, Sigmoid [S01, Chương 2, Module 2.1][W36][W37] — *CLO1 · Bloom 2*
- Giải thích cập nhật $w \leftarrow w-\eta\,\partial L/\partial w$ và kiểm chứng một bước gradient bằng `requires_grad`, `.backward()`, `.grad` [W30][W31] — *CLO2 · Bloom 3*
- Tính kích thước đầu ra của `Conv2d` và `MaxPool2d` cho ảnh 28×28 bằng công thức, và xây CNN có lớp `Linear` nhận đúng 256 đặc trưng [W33][W34] — *CLO2 · Bloom 3*
- Viết vòng lặp huấn luyện đúng thứ tự (dự đoán, loss, `backward()`, `step()`, `zero_grad()`) [W31][W32]. Áp dụng Softmax và hàm mất mát cross-entropy trên logits: [Cần bổ sung tài liệu: nguồn về Softmax và cross-entropy trên logits, theo mục 3.6 của LEC-04]. Nguồn cho việc `nn.CrossEntropyLoss` nhận logits: [Cần bổ sung tài liệu: nguồn chính thức về đầu vào logits của `nn.CrossEntropyLoss`] — *CLO2 · Bloom 3*
- Vẽ đường cong loss và accuracy của tập train và tập kiểm định, nhận xét overfitting/underfitting, và đạt accuracy tối thiểu 75% trên tập kiểm thử mà không dùng tập đó để chọn cấu hình [S01, Chương 2, Bài thực hành][W27] — *CLO1 · Bloom 2 (nhận xét), CLO2 · Bloom 3 (huấn luyện)*
- Phạm vi CLO1: CLO1 trong đề cương có nhắc Precision, Recall và F1. Bài này chỉ đo **accuracy và loss**; Precision, Recall và F1 được thực hành ở LAB-03 [W26]. Nếu giảng viên muốn đo trong bài này, cần thêm một câu hỏi vào Phần H.

## 2. Yêu cầu chuẩn bị
- Kiến thức: Tuần 4 (`curriculum/01-lectures/tuan-04.md`, mục 3.1–3.6; Ví dụ 1–3; mục 5 về lỗi thường gặp). Tuần 1 về NumPy: shape, `axis`, broadcasting [W18]. Tuần 3 về train/test và overfitting [S01, Chương 1, Module 1.3].
- Môi trường: Python 3 có `torch`, `torchvision`, `matplotlib`, `pytest`. Chỉ cần CPU; Google Colab [W17] có thể dùng nhưng không có GPU miễn phí được đảm bảo. Thời gian mỗi epoch trên CPU **chưa được đo**: [Cần đo trên máy của lớp trước khi phát đề; xem mục 7].
- Phiên bản thư viện: [Cần bổ sung tài liệu: bảng phiên bản PyTorch và torchvision của học phần, theo đề cương mục 6].
- Dữ liệu: Fashion-MNIST, 28×28, một kênh, 10 lớp, nạp bằng `datasets.FashionMNIST` của torchvision với `train=True` và `train=False` [W35]. Lần chạy notebook đầu tiên cần Internet để tải dữ liệu vào thư mục `data/` cạnh notebook (`root='data'`); các lần sau dùng bản đã tải. Bộ test pytest không cần tải dữ liệu.
- Nền tảng khái niệm: perceptron, ReLU, Sigmoid, Softmax [S01, Chương 2, Module 2.1][W36][W37]; autograd [W30]; vòng lặp huấn luyện [W31][W32]; Conv2d và MaxPool2d [W33][W34].

## 3. Đề bài
Bạn hoàn thiện file `starter/lab04.py` gồm 9 hàm, chia 3 nhiệm vụ tăng dần độ khó, và hoàn thiện notebook `starter/LAB04-khung.ipynb` (phần thực hành huấn luyện). Giữ nguyên tên hàm và chữ ký.

**Phần bắt buộc** là nhiệm vụ 1 và 2 (8 hàm, **26 test** tự động trong `tests/test_lab04.py`, tính điểm theo mục 6) cùng phần notebook.
**Phần tuỳ chọn** là nhiệm vụ 3 (1 hàm, **4 test** trong `tests/test_optional_selection.py`, không tính vào điểm bắt buộc).

### Nhiệm vụ 1 (cơ bản) — `perceptron`, `gradient_step`, `conv_output_size` *(CLO1 · Bloom 2; CLO2 · Bloom 3)* — bắt buộc, 14 test
- `perceptron(x, w, b, activation)`: tính $a=f(w^Tx+b)$ với `activation` là `"relu"` hoặc `"sigmoid"` [S01, Chương 2, Module 2.1][W36][W37]. Giá trị khác thì ném `ValueError`. Đầu ra là tensor vô hướng. Kiểm tay: $x=(2,-1)$, $w=(0{,}5;\,1{,}5)$, $b=0{,}5$ cho $z=0$, nên ReLU bằng 0 và Sigmoid bằng 0,5 (Ví dụ 1, LEC-04).
- `gradient_step(w0, lr)`: với $f(w)=(w-3)^2$, dùng autograd để lấy $f'(w_0)$ rồi cập nhật $w_1=w_0-\eta f'(w_0)$ [W30][W31]. Trả về tuple `(grad, w1)`. Kiểm tay: $w_0=0$, $\eta=0{,}1$ cho `(-6.0, 0.6)` (Ví dụ 2, LEC-04).
- `conv_output_size(h_in, kernel_size, stride=1, padding=0, dilation=1)`: tính $H_{out}=\lfloor (H_{in}+2p-d(k-1)-1)/s+1\rfloor$ [W33][W34]. Kết quả $\le 0$ thì ném `ValueError`. Kiểm tay: chuỗi 28 → 24 → 12 → 8 → 4 (Ví dụ 3, LEC-04). Lưu ý: tham số `stride` mặc định là 1; với `MaxPool2d(2)` phải truyền `stride=2`.

### Nhiệm vụ 2 (vận dụng) — `build_cnn`, `softmax_probs`, `cross_entropy_from_logits`, `train_one_epoch`, `evaluate` *(CLO2 · Bloom 3)* — bắt buộc, 12 test
- `build_cnn(num_classes=10)`: trả về `nn.Sequential` đúng sơ đồ mục 3.4 của LEC-04: `Conv2d(1, 6, 5)` → ReLU → `MaxPool2d(2)` → `Conv2d(6, 16, 5)` → ReLU → `MaxPool2d(2)` → Flatten → `Linear(256, num_classes)` [W33][W34][W35]. Đầu ra là **logits**. Ảnh 32×32 không hợp lệ với mạng này, và bạn cần giải thích vì sao (Ví dụ 3 và mục 5 của LEC-04).
- `softmax_probs(logits)`: Softmax theo chiều lớp cho batch có shape $(N, C)$. Phải ổn định số: trừ max của từng dòng trước khi lấy exp. Đầu vào không phải 2 chiều thì ném `ValueError` [S01, Chương 2, Module 2.1]. [Cần bổ sung tài liệu: nguồn chính thức mô tả Softmax và tính ổn định số, theo mục 3.6 của LEC-04.]
- `cross_entropy_from_logits(logits, targets)`: loss cross-entropy trung bình tính tay từ logits, phải khớp `nn.CrossEntropyLoss()` trên cùng logits. Kết quả là float. [Cần bổ sung tài liệu: nguồn chính thức về đầu vào của `nn.CrossEntropyLoss` (logits hay xác suất), theo mục 3.6 của LEC-04.] Các test trong bài kiểm chứng hành vi với PyTorch.
- `train_one_epoch(model, batches, optimizer, loss_fn)`: chạy một epoch với thứ tự dự đoán → loss → `backward()` → `step()` → `zero_grad()` [W31][W32]. Trả về loss trung bình theo số mẫu. Không có batch nào thì ném `ValueError`.
- `evaluate(model, batches, loss_fn)`: trả về `(loss, accuracy)` ở chế độ eval, không cập nhật tham số và không tạo gradient. Dự đoán là lớp có logits lớn nhất [Cần bổ sung tài liệu: nguồn về dự đoán lớp bằng argmax của logits].

### Nhiệm vụ 3 (mở rộng, tuỳ chọn) — `best_epoch_by_validation` *(CLO1 · Bloom 2)* — 4 test, không tính điểm bắt buộc
- `best_epoch_by_validation(history)`: nhận danh sách dict có khoá `"val_loss"`, trả về vị trí epoch có loss kiểm định nhỏ nhất. Hàm **chỉ đọc** `val_loss`, nên không thể chọn epoch theo tập kiểm thử; giữ đúng nguyên tắc tập kiểm thử chỉ đánh giá cuối cùng (suy luận từ [W27, mục 3.1]). Khi hòa thì lấy epoch đầu tiên.
- Mở rộng trong notebook (tuỳ chọn): thử thêm một cấu hình (ví dụ đổi ReLU thành Sigmoid trong `build_cnn` của bản bạn), so sánh trên tập kiểm định, và chỉ báo cáo kết quả kiểm thử của cấu hình đã chốt.

### Phần thực hành trên notebook — huấn luyện Fashion-MNIST *(CLO1 · Bloom 2; CLO2 · Bloom 3)* — bắt buộc
Hoàn thiện `starter/LAB04-khung.ipynb` theo các phần A–H, đúng thứ tự trong notebook:
1. Phần A–C: chạy `gradient_step`, `perceptron`, và in shape từng lớp của `build_cnn` cho ảnh 28×28.
2. Phần D: tách 5 000 ảnh kiểm định từ tập train (`random_split` với seed cố định). Hoàn thiện vòng lặp: mỗi epoch ghi `train_loss`, `train_acc`, `val_loss`, `val_acc` vào `history`.
3. Phần E: vẽ hai đồ thị loss và accuracy của train và kiểm định theo epoch.
4. Phần F: đánh giá **đúng một lần** trên tập kiểm thử, sau khi đã chốt số epoch và cấu hình trên tập kiểm định. Accuracy cần đạt **tối thiểu 75%**. Ô này không dùng `assert`: notebook luôn chạy hết và in thông báo đạt/chưa đạt, để Restart & Run All không dừng giữa chừng. Nếu chưa đạt, ghi kết quả trung thực trong Phần H; không sửa mô hình sau khi xem kết quả kiểm thử.
5. Phần G: áp dụng `softmax_probs` lên logits của 8 ảnh kiểm định (không dùng tập kiểm thử), kiểm tra mỗi dòng cộng bằng 1.
6. Phần H: báo cáo 5–8 dòng trả lời 4 câu hỏi trong notebook.

### Phân bổ thời gian buổi thực hành (100 phút) và phần làm về nhà
Chọn phương án (b) trong phản biện: giữ nguyên đề và tiêu chí, thêm kế hoạch thời gian và chuyển phần còn lại thành bài về nhà có thu. Lý do: phương án (a) buộc bỏ hàm và test đã nằm trong tiêu chí A (26 test) và đổi chữ ký hàm; phương án (b) chỉ thay đổi phân công thời gian. Các khối thời gian giữ theo LEC-04 mục 9; nội dung từng khối được sắp lại để khớp thứ tự phụ thuộc giữa các hàm.

| Thời gian (phút) | Hoạt động trên lớp | Mốc cần đạt |
|---|---|---|
| 0–15 | Chuẩn bị môi trường; `perceptron`, `conv_output_size` | `pytest -k "perceptron or conv_output"` đạt |
| 15–35 | `gradient_step`; notebook Phần A | Đối chiếu được grad = -6 và w1 = 0,6 |
| 35–60 | `softmax_probs`, `cross_entropy_from_logits`, `build_cnn`; notebook Phần B–C | In được shape của từng lớp, Flatten ra 256 đặc trưng |
| 60–85 | `train_one_epoch`, `evaluate`; notebook Phần D chạy **1 epoch** để kiểm tra vòng lặp | `train_loss` giảm sau 1 epoch |
| 85–100 | Nộp bản trên lớp: `lab04.py` hiện có và notebook đến hết Phần D | Ghi danh sách việc còn lại trong notebook |

**Phần làm về nhà (có thu):** hoàn thiện nốt các hàm bắt buộc đến 26/26 test; chạy notebook đủ `EPOCHS`, hoàn thành Phần E–H; nhiệm vụ 3 là tuỳ chọn. Hạn nộp: [Cần bổ sung: hạn nộp bản hoàn chỉnh do giảng viên quyết].

## 4. Hướng dẫn thực hiện
1. **Chuẩn bị môi trường.** Cài thiếu thư viện trên máy cục bộ: `pip install torch torchvision matplotlib pytest`. Trên Colab, kiểm tra `import torch`, `import torchvision`.
2. **Lấy khung mã.** Mở `starter/lab04.py`. Làm nhiệm vụ 1 trước, theo thứ tự:
   - `gradient_step`: tra tài liệu autograd về cách bật theo dõi gradient và đọc gradient [W30][W31]. Chú ý bước cập nhật tham số không nên được ghi vào đồ thị gradient.
   - `perceptron`: tra tài liệu của các hàm tensor và hai hàm kích hoạt [W36][W37].
   - `conv_output_size`: áp dụng công thức trong docstring. Khi tự kiểm tra, đối chiếu với `nn.Conv2d` và `nn.MaxPool2d`.
3. **Kiểm tra sau nhiệm vụ 1.** Từ thư mục bài lab, chạy:
   - Git Bash/Linux/macOS: `LAB_TARGET=starter python -m pytest tests/test_lab04.py -q -k "perceptron or gradient or conv_output"`
   - PowerShell: `$env:LAB_TARGET="starter"; python -m pytest tests/test_lab04.py -q -k "perceptron or gradient or conv_output"`
4. **Làm nhiệm vụ 2.**
   - `build_cnn`: dùng `nn.Sequential`. Số đặc trưng sau Flatten tự tính bằng `conv_output_size`, không ghi cứng [W33][W34].
   - `softmax_probs`: cân nhắc tràn số khi lấy exp với logits lớn, rồi tự tìm cách ổn định số.
   - `cross_entropy_from_logits`: cân nhắc log(0) khi tính log của xác suất; suy ra cách tính ổn định từ định nghĩa loss.
   - `train_one_epoch`: đặt chế độ huấn luyện của mô hình ở đầu hàm; lặp qua batch theo thứ tự trong mục 3; cộng dồn loss theo số mẫu.
   - `evaluate`: đặt chế độ đánh giá của mô hình; không để việc tạo gradient xảy ra; dự đoán theo chiều lớp.
5. **Kiểm tra toàn bộ bắt buộc.** Chạy `LAB_TARGET=starter python -m pytest tests/test_lab04.py -q`. Mục tiêu: 26/26 test đạt.
6. **Nhiệm vụ 3 (tuỳ chọn)** khi 26 test đã đạt. Kiểm tra bằng `LAB_TARGET=starter python -m pytest tests/test_optional_selection.py -q`.
7. **Notebook.** Sao chép `starter/LAB04-khung.ipynb` thành `LAB04-<MaSV>.ipynb`, hoàn thiện các TODO và chạy Restart & Run All. Chốt số epoch và cấu hình chỉ dựa trên đường cong và accuracy trên tập kiểm định. Sau đó chạy Phần F đúng một lần. Nếu chưa đạt 75%, ghi kết quả trung thực và phân tích nguyên nhân trong Phần H; không sửa mô hình hay huấn luyện lại sau khi đã xem kết quả kiểm thử. Nếu lỡ chạy lại Phần F, ghi rõ trong báo cáo. Notebook không dừng khi chưa đạt 75%; việc này được chấm ở tiêu chí C.
8. **Viết báo cáo** trong Phần H của notebook: 5–8 dòng, mỗi câu có số liệu hoặc căn cứ từ đường cong. Không kết luận overfitting nếu chỉ dựa vào một điểm số; cần đường cong qua các epoch.

## 5. Sản phẩm nộp
- `lab04.py`: hoàn thiện 8 hàm bắt buộc, giữ nguyên tên và chữ ký. Hàm nhiệm vụ 3 là tuỳ chọn.
- `LAB04-<MaSV>.ipynb`: bản trên lớp chạy đến hết Phần D (1 epoch). Bản hoàn chỉnh (làm về nhà) chạy từ đầu đến cuối, có đầu ra: shape các lớp, đồ thị loss/accuracy, accuracy kiểm thử và thông báo đạt/chưa đạt 75%, kết quả Softmax, và phần báo cáo 5–8 dòng.
- Cách nộp và hạn nộp: [Cần bổ sung tài liệu: giảng viên xác nhận cách nộp (file riêng hay nén thành `LAB04-<MaSV>.zip`) và hạn nộp].
- Tự kiểm tra trước khi nộp: `LAB_TARGET=starter python -m pytest tests/test_lab04.py -q` phải đạt 26/26 test bắt buộc.

## 6. Tiêu chí chấm (Rubric — tổng 10 điểm)

Thang điểm tính trên **phần bắt buộc** (nhiệm vụ 1–2 và notebook). Nhiệm vụ 3 là tuỳ chọn, không tính vào 10 điểm. Tiêu chí A chấm theo số test đạt trên 26 test bắt buộc (`tests/test_lab04.py`). Tiêu chí B và C chấm theo đọc mã, notebook và báo cáo.

| Tiêu chí | Giỏi (100%) | Khá (75%) | Đạt (50%) | Chưa đạt (0–25%) | Điểm |
|---|---|---|---|---|---|
| **A. Tính đúng đắn** (test tự động, 26 test bắt buộc; 6,0 điểm) | 26/26 test đạt | 20–25 test đạt | 13–19 test đạt | 0–12 test đạt | 6,0 / 4,5 / 3,0 / 0–1,5 |
| **B. Mã nguồn và huấn luyện** (2,0 điểm) | Không dùng tập kiểm thử để chọn cấu hình, không sửa mô hình sau khi xem kết quả kiểm thử; `evaluate` không tạo gradient; `train_one_epoch` đúng thứ tự `backward`–`step`–`zero_grad`; xử lý biên (batch rỗng, ảnh 32×32, softmax số lớn) | Đúng kết quả nhưng thiếu một trường hợp biên, hoặc thiếu docstring một hàm | Đúng một phần: có hàm đúng nhưng thiếu `model.eval()`/`model.train()`, hoặc dùng Softmax trước `CrossEntropyLoss` mà không giải thích | Không chạy được, hoặc sai kiểu đầu vào/đầu ra | 2,0 / 1,5 / 1,0 / 0–0,5 |
| **C. Notebook, đường cong và báo cáo** (2,0 điểm) | Accuracy kiểm thử ≥ 75%, chốt số epoch và cấu hình trên tập kiểm định trước khi đánh giá kiểm thử; có đồ thị loss/accuracy train và kiểm định; nhận xét overfitting/underfitting đúng căn cứ; Softmax kiểm tra được tổng bằng 1; báo cáo trả lời đủ 4 câu | Accuracy ≥ 75% và đủ đồ thị, nhưng nhận xét chung chung hoặc thiếu căn cứ | Accuracy từ 70% đến dưới 75%, hoặc thiếu một đồ thị | Accuracy dưới 70%; hoặc notebook có lỗi khi Restart & Run All; hoặc sửa mô hình/cấu hình sau khi xem kết quả kiểm thử | 2,0 / 1,5 / 1,0 / 0–0,5 |

Ghi chú:
- Tổng điểm = A + B + C, làm tròn đến 0,5.
- Nếu một hàm bắt buộc gây lỗi khi import hoặc không chạy được, tiêu chí B tối đa ở mức Chưa đạt.
- Ngưỡng 75% không dùng `assert` trong notebook. Điểm tiêu chí C theo bậc accuracy trong bảng; điều kiện "notebook có lỗi khi Restart & Run All" là điều kiện riêng, chỉ áp dụng khi có lỗi thực thi, không áp dụng cho trường hợp accuracy dưới 75%.
- Phần tuỳ chọn (nhiệm vụ 3, 4 test trong `tests/test_optional_selection.py`) không nằm trong thang 10 điểm. Nếu giảng viên quyết định cộng điểm khuyến khích, sẽ ghi rõ tại đây.
- Ngưỡng 75% theo [S01, Chương 2, Bài thực hành]. [Cần bổ sung tài liệu: giảng viên xác nhận cách chấm tiêu chí C khi accuracy kiểm thử dưới 75%, vì giáo trình chỉ nêu ngưỡng tối thiểu.]

## 7. Chưa xác minh
- **Notebook `starter/LAB04-khung.ipynb` chưa được chạy** trong phiên này: Phần D là khung TODO và cần tải Fashion-MNIST. Cần chạy thủ công (Jupyter hoặc Colab) sau khi điền TODO bằng lời giải, và chạy lại khi sinh viên làm theo starter. Đã kiểm tra JSON của notebook ở mức cấu trúc.
- **Bản starter chưa được chạy pytest** trong phiên này (quyền chạy lệnh có tiền tố `LAB_TARGET=starter` bị từ chối). Suy luận tĩnh: cả 9 hàm starter đều `raise NotImplementedError`, nên các test gọi hàm sẽ không đạt. Cần chạy `LAB_TARGET=starter python -m pytest tests/test_lab04.py -q` để xác nhận.
- **Thời gian thực tế chưa đo**: thời gian mỗi epoch trên CPU và tổng thời gian từng khối trong mục 3 cần đo trên máy của lớp trước khi chốt kế hoạch 100 phút.
- **Đồng bộ với LEC-04**: `curriculum/01-lectures/tuan-04.md` (mục 9, dòng "85–100") ghi "thu nộp notebook" trong buổi thực hành. Với phương án (b), buổi học thu bản tiến độ, bản hoàn chỉnh thu về nhà. Cần giảng viên quyết và sửa LEC-04 (nằm ngoài phạm vi LAB-04).
- **Hạn nộp, cách nộp, bảng phiên bản thư viện**: vẫn là placeholder `[Cần bổ sung ...]`, cần giảng viên xác nhận.
