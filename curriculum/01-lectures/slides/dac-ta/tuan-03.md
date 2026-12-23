---
tuan: 3
bai_giang: curriculum/01-lectures/tuan-03.md
lab: curriculum/02-labs/lab-03/README.md
clo: [CLO1, CLO2]
so_slide: 28
tep_xuat: exports/slides/AI401_Tuan03_ML-voi-scikit-learn.pptx
---

# Đặc tả slide tuần 3 — Machine Learning với scikit-learn và đánh giá mô hình

Đọc `_QUY-UOC-CHUNG.md` trước. Buổi LT 100 phút + phần mở đầu TH (Quiz 1 và LAB-03). Số liệu Ví dụ 2 và Ví dụ 3 là số liệu giả lập do giảng viên tính.

### S01 · K1 · MACHINE LEARNING VỚI SCIKIT-LEARN
- Thông điệp: mở đầu tuần 3.
- Chữ trên slide:
  - Tiêu đề: MACHINE LEARNING VỚI SCIKIT-LEARN
  - Phụ đề: Lập trình AI · Tuần 3 · Khoa Hàng không và Công nghệ ứng dụng
- Hình: không (dùng nền bìa của mẫu)
- Ghi chú người nói: Tuần 2 đã chuẩn bị bảng dữ liệu (làm sạch, EDA, tạo đặc trưng); tuần này dùng bảng đó để huấn luyện và đánh giá mô hình. Chỉ dùng scikit-learn; mạng nơ-ron và PyTorch ở Tuần 4.
- Nguồn: bài giảng, phần ghi chú đầu bài.

### S02 · K5 · MỤC TIÊU BÀI HỌC
- Thông điệp: ba mục CLO1 về khái niệm, hai mục CLO2 về tính toán và lập trình.
- Chữ trên slide:
  - Phân biệt học có giám sát và không giám sát (CLO1)
  - Giải thích vai trò tập train, dev và test (CLO1)
  - Nhận diện overfitting, underfitting; nêu regularization (CLO1)
  - Tính Accuracy, Precision, Recall, F1 từ ma trận nhầm lẫn (CLO2)
  - Dùng Pipeline và cross-validation so sánh hai thuật toán (CLO2)
- Hình: không
- Ghi chú người nói: Sáu mục tiêu ở mục 1 được gộp thành 5 dòng; mục cuối gồm cả báo cáo bảng F1 và phân tích lỗi [S01, Module 1.3][S01, Chương 1, Bài thực hành]. Ba mục CLO1 ở Bloom 2, hai mục CLO2 ở Bloom 3.
- Nguồn: bài giảng mục 1.

### S03 · K4 · VÌ SAO PHẢI LÀM SẠCH TRƯỚC KHI HỌC?
- Thông điệp: câu hỏi mở đầu, nối mạch Tuần 2.
- Chữ trên slide:
  - Tiêu đề: VÌ SAO PHẢI LÀM SẠCH TRƯỚC KHI HỌC?
  - Mô tả: Và vì sao phải chuẩn hoá thang đo?
- Hình: ảnh nền có sẵn của mẫu
- Ghi chú người nói: Hỏi nhanh 2 câu, sinh viên trả lời miệng và ghi ý chính. Câu thứ hai sẽ được trả lời lại ở phần rò rỉ dữ liệu (S20).
- Nguồn: bài giảng mục 9, buổi LT phút 0–10.

### S04 · K3 · CÁC NHÓM THUẬT TOÁN HỌC MÁY
- Thông điệp: ngăn phần 1.
- Chữ trên slide:
  - Tiêu đề: CÁC NHÓM THUẬT TOÁN HỌC MÁY
  - Phụ đề: Dữ liệu có nhãn hay không có nhãn?
- Hình: không
- Ghi chú người nói: Chuyển sang cách phân nhóm thuật toán và Gradient Descent.
- Nguồn: bài giảng mục 3.1–3.2.

### S05 · K2 · HỌC CÓ GIÁM SÁT, KHÔNG GIÁM SÁT
- Thông điệp: có nhãn thì học có giám sát; không nhãn thì tìm cấu trúc ẩn.
- Chữ trên slide:
  - Mô tả: Chọn nhóm thuật toán theo câu hỏi cần trả lời
  - Thẻ 1 (Navy): Hồi quy: Linear Regression
  - Thẻ 2 (Gold): Phân loại: Logistic Regression, SVM, Decision Tree
  - Thẻ 3 (Crimson): Không giám sát: Clustering, giảm chiều bằng PCA
- Hình: không (thẻ chỉ có chữ, bỏ ảnh của thẻ mẫu)
- Ghi chú người nói: Định nghĩa: học có giám sát học từ cặp (đầu vào, nhãn) để dự đoán nhãn cho dữ liệu mới; học không giám sát khám phá cấu trúc của dữ liệu không có nhãn [S01, Module 1.3]. Ví dụ: dự đoán sinh viên đạt học phần là có giám sát; tìm nhóm sinh viên có hành vi học tương tự khi chưa có nhãn là không giám sát. Bài thực hành tuần này là có giám sát.
- Nguồn: [S01, Module 1.3]

### S06 · K5 · GRADIENT DESCENT TRỰC QUAN
- Thông điệp: cập nhật tham số ngược hướng gradient để giảm dần hàm mất mát.
- Chữ trên slide:
  - Cập nhật tham số ngược hướng gradient
  - Mục tiêu: giảm dần hàm mất mát (loss)
  - η: tốc độ học, kích thước bước
  - αR(w): số hạng điều chuẩn
  - Đạo hàm chỉ tính hướng, không phải thuật toán
- Hình: CONG-THUC — quy tắc cập nhật mục 3.2, chép nguyên văn: `w \leftarrow w - \eta \left[\alpha \frac{\partial R(w)}{\partial w} + \frac{\partial L(w^T x_i + b,\; y_i)}{\partial w}\right]`
- Ghi chú người nói: Giáo trình xếp Gradient Descent vào phần giải tích cùng đạo hàm và gradient [S01, Module 1.2]. Giải thích ký hiệu theo đoạn "Trong đó": η điều khiển kích thước bước trong không gian tham số, L là hàm mất mát, R(w) là số hạng điều chuẩn với hệ số α [W28, mục 1.5.8.1].
- Nguồn: [S01, Module 1.2], [W28, mục 1.5.8.1]

### S07 · K5 · VÍ DỤ ĐỒ CHƠI VỚI TỐC ĐỘ HỌC
- Thông điệp: η = 0,1 tiến dần về nghiệm; η = 1,1 làm thuật toán phân kỳ.
- Chữ trên slide:
  - f(w) = (w − 3)², nghiệm tối ưu w = 3
  - w0 = 0, η = 0,1: 0,6 rồi 1,08 rồi 1,464
  - η = 1,1: sai số nhân −1,2 mỗi bước
  - Chọn tốc độ học là quyết định kỹ thuật
- Hình: BIEU-DO — đường giá trị w theo bước 0, 1, 2, 3 với các số 0; 0,6; 1,08; 1,464 (mục 3.2), kèm đường ngang nét đứt w = 3; ghi chú dưới hình "ví dụ đồ chơi do giảng viên tính"
- Ghi chú người nói: Chạy tay ba bước trên bảng với f'(w) = 2(w − 3). Với η = 1,1, mỗi bước sai số nhân với (1 − 2η) = −1,2 nên tăng dần. Ví dụ chỉ minh hoạ khái niệm; mô hình thật có hàm mất mát phụ thuộc dữ liệu.
- Nguồn: bài giảng mục 3.2

### S08 · K3 · QUY TRÌNH VÀ CHIA DỮ LIỆU
- Thông điệp: ngăn phần 2.
- Chữ trên slide:
  - Tiêu đề: QUY TRÌNH VÀ CHIA DỮ LIỆU
  - Phụ đề: Train, dev, test và overfitting
- Hình: không
- Ghi chú người nói: Chuyển sang quy trình end-to-end, vai trò từng tập dữ liệu và overfitting.
- Nguồn: bài giảng mục 3.3–3.4.

### S09 · K5 · TRAIN, DEV VÀ TEST
- Thông điệp: train học tham số, dev chọn cấu hình, test chỉ dùng một lần ở cuối.
- Chữ trên slide:
  - Train: học tham số của mô hình
  - Dev (validation): so sánh cấu hình, chọn siêu tham số
  - Test: đánh giá cuối cùng, chỉ dùng một lần
  - Dùng CV thì các fold thay vai trò dev
- Hình: không
- Ghi chú người nói: Giáo trình yêu cầu chiến lược chia train/dev/test nhưng chỉ nêu tên tập dev [S01, Module 1.3]; định nghĩa theo scikit-learn [W27, mục 3.1]. Dùng test để chọn siêu tham số làm kết quả test không còn là ước lượng độc lập. Trang scikit-learn ghi tập validation "is no longer needed when doing CV", nhưng tập test vẫn phải giữ riêng [W27, mục 3.1].
- Nguồn: [S01, Module 1.3], [W27, mục 3.1]

### S10 · K5 · QUY TRÌNH ML END-TO-END
- Thông điệp: test được giữ riêng từ đầu; phân tích lỗi quay về dữ liệu và đặc trưng.
- Chữ trên slide:
  - Tách test riêng ngay từ đầu
  - Chọn mô hình bằng dev hoặc CV trên train
  - Phân tích lỗi để quyết định bước tiếp theo
- Hình: SO-DO — khối mermaid mục 3.3, chép nhãn nguyên văn (thẻ `<br/>` là xuống dòng trong ô), chiều trái sang phải: "Dữ liệu đã làm sạch / Tuần 2" → "Chia train / test / giữ test riêng" → "Train: huấn luyện mô hình" → "Dev, hoặc CV trên train: / chọn mô hình và siêu tham số" → "Huấn luyện lại trên train / đánh giá một lần trên test" → "Phân tích lỗi"; mũi tên quay lại từ "Phân tích lỗi" về "Dữ liệu đã làm sạch" có nhãn "bổ sung dữ liệu hoặc đổi đặc trưng"
- Ghi chú người nói: Giáo trình yêu cầu phân tích lỗi có hệ thống để biết nên bổ sung dữ liệu hay điều chỉnh kiến trúc mô hình [S01, Module 1.3]. Trong bài thực hành, chọn mô hình bằng CV trên train nên không tách thêm tập dev cố định [W27, mục 3.1].
- Nguồn: [S01, Module 1.3], [W27, mục 3.1]

### S11 · K5 · OVERFITTING VÀ UNDERFITTING
- Thông điệp: nhận diện qua chênh lệch train và test; khắc phục bằng kiểm soát độ phức tạp và điều chuẩn.
- Chữ trên slide:
  - Overfitting: train cao, test thấp
  - Underfitting: train và test đều thấp
  - Điều chuẩn: thêm số hạng phạt αR(w)
  - α lớn: tham số nhỏ, mô hình đơn giản hơn
  - Chọn α bằng dev hoặc CV, không theo test
- Hình: không
- Ghi chú người nói: Overfitting là học quá sát dữ liệu huấn luyện, gồm cả nhiễu; underfitting là mô hình quá đơn giản. Giáo trình yêu cầu cân bằng độ phức tạp và áp dụng regularization [S01, Module 1.3]. Số hạng phạt chính là αR(w) trong quy tắc cập nhật ở S06 [W28, mục 1.5.8.1]; chọn α trên dữ liệu không dùng để huấn luyện [W27, mục 3.1].
- Nguồn: [S01, Module 1.3], [W28, mục 1.5.8.1], [W27, mục 3.1]

### S12 · K5 · VÍ DỤ 1: TRAIN 99%, TEST 62%
- Thông điệp: chênh 37 điểm là dấu hiệu overfitting, nhưng phải kiểm tra quy trình trước khi đổi mô hình.
- Chữ trên slide:
  - Chênh 37 điểm phần trăm: dấu hiệu overfitting
  - Kiểm tra rò rỉ và việc dùng test trước
  - Đánh giá lại bằng CV trên tập train
  - Giảm độ phức tạp, regularization, bổ sung dữ liệu
  - Phân tích lỗi trên các mẫu test sai
- Hình: BIEU-DO — biểu đồ cột hai giá trị: Train 99%, Test 62% (số liệu của giáo trình, Câu hỏi tự luận 2)
- Ghi chú người nói: Bước 2 và 3 là phần sinh viên phải làm trước khi đổi mô hình: có tiền xử lý nào fit trên toàn bộ dữ liệu không, tập test có bị dùng chọn siêu tham số không [W27]. Nếu điểm CV cũng cao mà test thấp, khả năng cao có vấn đề chia dữ liệu hoặc phân phối khác nhau. Con số 99% và 62% không đủ kết luận nguyên nhân.
- Nguồn: [S01, Chương 1, Câu hỏi tự luận 2], [S01, Module 1.3], [W27]

### S13 · K3 · ĐO CHẤT LƯỢNG PHÂN LOẠI
- Thông điệp: ngăn phần 3.
- Chữ trên slide:
  - Tiêu đề: ĐO CHẤT LƯỢNG PHÂN LOẠI
  - Phụ đề: Ma trận nhầm lẫn và bốn chỉ số
- Hình: không
- Ghi chú người nói: Chuyển sang các chỉ số đánh giá phân loại nhị phân.
- Nguồn: bài giảng mục 3.5.

### S14 · K5 · MA TRẬN NHẦM LẪN
- Thông điệp: mọi chỉ số phân loại nhị phân đều xuất phát từ bốn ô TP, FP, FN, TN.
- Chữ trên slide:
  - Hàng: nhãn thật; cột: nhãn dự đoán
  - Nhãn 1 là lớp dương (positive)
  - FP: dự đoán 1, thật 0
  - FN: dự đoán 0, thật 1
- Hình: SO-DO — lưới 2×2 vẽ theo mô tả mục 3.5: tiêu đề hàng "Thật 0", "Thật 1"; tiêu đề cột "Dự đoán 0", "Dự đoán 1"; bốn ô TN (thật 0, dự đoán 0), FP (thật 0, dự đoán 1), FN (thật 1, dự đoán 0), TP (thật 1, dự đoán 1); ô đúng tô Navy nhạt, ô sai tô Crimson nhạt
- Ghi chú người nói: Ô (i, j) là số quan sát thật sự thuộc nhóm i nhưng được dự đoán thuộc nhóm j [W26, mục 3.4.4.6]. Nhấn thứ tự nhãn 0 trước nhãn 1, vì đó là thứ tự tn, fp, fn, tp khi gọi .ravel() trong mã ở S21.
- Nguồn: [W26, mục 3.4.4.6]

### S15 · K5 · ACCURACY, PRECISION, RECALL
- Thông điệp: Precision chia cho số dự đoán dương, Recall chia cho số mẫu thật dương.
- Chữ trên slide:
  - Accuracy: tỷ lệ dự đoán đúng trên toàn bộ mẫu
  - Precision: trong dự đoán dương, bao nhiêu thật dương?
  - Recall: trong thật dương, mô hình tìm được bao nhiêu?
- Hình: CONG-THUC — hai công thức mục 3.5, chép nguyên văn: `\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}` và `\text{Precision} = \frac{TP}{TP + FP}, \qquad \text{Recall} = \frac{TP}{TP + FN}`
- Ghi chú người nói: Accuracy theo [W26, mục 3.4.4.2]; Precision và Recall theo [W26, mục 3.4.4.9.1]. Trang scikit-learn mô tả Precision là khả năng không gắn nhãn dương cho mẫu âm, Recall là khả năng tìm được mọi mẫu dương [W26, mục 3.4.4.9]. Nhầm mẫu số giữa hai công thức là lỗi hay gặp khi tính tay.
- Nguồn: [W26, mục 3.4.4.2, 3.4.4.9]

### S16 · K5 · F1: TRUNG BÌNH ĐIỀU HOÀ
- Thông điệp: F1 cân bằng Precision và Recall, nằm trong [0, 1].
- Chữ trên slide:
  - Trung bình điều hoà của Precision và Recall
  - β = 1: hai chỉ số quan trọng ngang nhau
  - Giá trị nằm trong khoảng [0, 1]
  - Dạng thứ hai tránh chia cho 0
- Hình: CONG-THUC — công thức F1 mục 3.5, chép nguyên văn: `F_1 = \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}} = \frac{2\,TP}{2\,TP + FP + FN}`
- Ghi chú người nói: F1 theo [W26, mục 3.4.4.9]; dạng 2TP/(2TP + FP + FN) là dạng scikit-learn dùng để tránh chia cho 0 [W26, mục 3.4.4.9.1].
- Nguồn: [W26, mục 3.4.4.9]

### S17 · K5 · VÍ DỤ 2: CẢNH BÁO NGUY CƠ RỚT
- Thông điệp: Accuracy 88% nghe cao nhưng vẫn bỏ sót 4 trong 20 sinh viên rớt.
- Chữ trên slide:
  - 100 sinh viên, 20 thật sự rớt (giả lập)
  - Accuracy = 88/100 = 0,88
  - Precision = 16/24 ≈ 0,667; Recall = 16/20 = 0,80
  - F1 = 32/44 ≈ 0,727
- Hình: SO-DO — lưới 2×2 cùng bố cục S14, điền số của Ví dụ 2: TN = 72, FP = 8, FN = 4, TP = 16; dòng chú thích dưới lưới "16 + 8 + 4 + 72 = 100"
- Ghi chú người nói: Cho sinh viên tính lại bằng tay trên giấy trước khi hiện kết quả [W26]. Accuracy che khuất việc bỏ sót 4 sinh viên vì chỉ 20/100 là nhãn dương. Việc chọn chỉ số nào làm tiêu chí chính sẽ học ở tuần sau. Ngưỡng đạt học phần của trường chưa có nguồn; dữ liệu thật có thể lấy từ UCI Student Performance [W25].
- Nguồn: bài giảng Ví dụ 2; [W26]

### S18 · K3 · KIỂM ĐỊNH CHÉO VÀ PIPELINE
- Thông điệp: ngăn phần 4.
- Chữ trên slide:
  - Tiêu đề: KIỂM ĐỊNH CHÉO VÀ PIPELINE
  - Phụ đề: Đánh giá ổn định, tránh rò rỉ dữ liệu
- Hình: không
- Ghi chú người nói: Chuyển sang k-fold cross-validation và rò rỉ dữ liệu khi tiền xử lý.
- Nguồn: bài giảng mục 3.6.

### S19 · K5 · KIỂM ĐỊNH CHÉO K-FOLD
- Thông điệp: CV chia tập train thành k phần, lần lượt mỗi phần làm tập kiểm định.
- Chữ trên slide:
  - Chia tập train thành k phần gần bằng nhau
  - Mỗi lần: 1 phần kiểm định, k − 1 phần huấn luyện
  - Báo cáo trung bình và độ lệch chuẩn
  - Tập test vẫn giữ nguyên đến cuối
- Hình: SO-DO — vẽ theo mô tả mục 3.6 với k = 5 (giá trị cv=5 trong mã mẫu): 5 hàng, mỗi hàng là tập train chia 5 ô, hàng thứ i tô Gold ô thứ i (kiểm định), các ô còn lại Navy (huấn luyện); một khối "Test" xám tách riêng bên phải, không nối vào các hàng
- Ghi chú người nói: Định nghĩa k-fold theo [W27, mục 3.1.2.1.1]; báo cáo trung bình và độ lệch chuẩn của k giá trị chỉ số [W27, mục 3.1].
- Nguồn: [W27, mục 3.1, 3.1.2.1.1]

### S20 · K5 · RÒ RỈ DỮ LIỆU TIỀN XỬ LÝ
- Thông điệp: fit scaler trên toàn bộ dữ liệu làm lọt thông tin fold kiểm định; dùng Pipeline.
- Chữ trên slide:
  - μ, σ phải học từ tập train
  - Fit trên toàn bộ dữ liệu: lọt thông tin kiểm định
  - Đóng gói scaler và mô hình trong Pipeline
- Hình: MA — dòng mã "sai" trong câu ôn tập 5, chép nguyên văn, đóng khung viền Crimson:
  ```python
  X_scaled = StandardScaler().fit_transform(X)
  ```
- Ghi chú người nói: Phép tiền xử lý phải học từ tập train và áp dụng cho dữ liệu giữ lại [W27, mục 3.1.1]; với StandardScaler, μ và σ tính trên tập được dùng để fit [W24]. Đây là câu trả lời cho câu hỏi chuẩn hoá ở S03. Cho sinh viên chỉ ra vì sao dòng này gây rò rỉ khi sau đó mới gọi cross_val_score.
- Nguồn: [W24], [W27, mục 3.1.1]

### S21 · K5 · MÃ MẪU: PIPELINE VÀ CV
- Thông điệp: CV chỉ trên tập train, huấn luyện lại trên train, đánh giá một lần trên test.
- Chữ trên slide:
  - Chia train/test có stratify
  - CV 5-fold chỉ trên tập train
  - Huấn luyện lại trên toàn bộ train
  - Đánh giá một lần trên tập test
- Hình: MA — khối mã mục 3.6, chép nguyên văn 10 dòng (bỏ các dòng import, dòng chú thích X, y và ba dòng print Accuracy, Precision, Recall):
  ```python
  X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

  model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
  cv_f1 = cross_val_score(model, X_train, y_train, cv=5, scoring="f1")  # kiểm định chéo chỉ trên tập train
  print("CV F1 trung bình:", cv_f1.mean(), "| độ lệch chuẩn:", cv_f1.std())

  model.fit(X_train, y_train)                      # huấn luyện trên toàn bộ tập train
  y_pred = model.predict(X_test)                   # đánh giá một lần trên tập test
  tn, fp, fn, tp = confusion_matrix(y_test, y_pred).ravel()
  print("F1       :", f1_score(y_test, y_pred))
  ```
- Ghi chú người nói: Đây là mẫu make_pipeline(StandardScaler(), ...) đi kèm cross_val_score trong tài liệu chính thức [W27, mục 3.1.1]. Thứ tự tn, fp, fn, tp là quy ước ma trận nhị phân với nhãn 0 trước nhãn 1 [W26, mục 3.4.4.6]. Bài giảng có thêm ba dòng print cho Accuracy, Precision, Recall; nói miệng.
- Nguồn: [W26, mục 3.4.4.6], [W27, mục 3.1.1]

### S22 · K5 · VÍ DỤ 3: SO SÁNH HAI THUẬT TOÁN
- Thông điệp: so sánh bằng CV F1 trên train; chênh lệch nhỏ hơn độ lệch chuẩn thì chưa kết luận.
- Chữ trên slide:
  - Tách test trước, không đụng tới khi so sánh
  - Logistic Regression và Decision Tree, 5-fold CV, F1
  - Logistic bọc trong Pipeline có StandardScaler
  - Chênh lệch nhỏ hơn độ lệch chuẩn: chưa đủ căn cứ
  - Chọn mô hình, test một lần, phân tích lỗi
- Hình: không
- Ghi chú người nói: Chọn F1 vì nhãn cần phát hiện là lớp hiếm. Decision Tree không cần StandardScaler là suy luận từ ưu điểm "Requires little data preparation" [W29, mục 1.10], trang không ghi trực tiếp. Đây đúng cấu trúc bài thực hành [S01, Chương 1, Bài thực hành]; giá trị F1 cụ thể sinh viên tự tính, không điền sẵn.
- Nguồn: bài giảng Ví dụ 3; [W27, mục 3.1, 3.1.1], [W29, mục 1.10], [S01, Chương 1, Bài thực hành]

### S23 · K5 · NHỮNG HIỂU LẦM THƯỜNG GẶP
- Thông điệp: bốn hiểu lầm về đánh giá và rò rỉ dữ liệu.
- Chữ trên slide:
  - Không đánh giá trên tập đã huấn luyện
  - Kiểm tra mẫu số khi tính tay
  - Scaler phải nằm trong Pipeline
- Hình: BANG — 4 hàng của bảng mục 5 (hàng 1, 3, 4, 5), cột Hiểu lầm | Thực tế, chép nguyên văn, bỏ cột "Cách nhận biết (nguồn)", ghi nguồn [W24], [W26], [W27] dưới bảng:

  | Hiểu lầm | Thực tế |
  |---|---|
  | Đánh giá mô hình trên chính tập đã huấn luyện là đủ | Điểm trên dữ liệu đã học luôn lạc quan; mô hình có thể chỉ lặp lại nhãn đã thấy |
  | Nhầm công thức Precision và Recall | Precision chia cho số dự đoán dương (TP+FP); Recall chia cho số mẫu thật dương (TP+FN) |
  | Chuẩn hoá dữ liệu trước khi chia fold là vô hại | Tham số $\mu$, $\sigma$ học trên toàn bộ dữ liệu làm lọt thông tin fold kiểm định |
  | Dùng tập test để chọn siêu tham số | Khi đó tập test không còn là đánh giá độc lập |
- Ghi chú người nói: Hai hàng còn lại nói miệng: Accuracy cao chưa chắc mô hình tốt (Ví dụ 2), và learning rate quá lớn gây phân kỳ (S07). Nguồn riêng về Accuracy sai lệch khi lớp mất cân bằng, ngoài trang scikit-learn, bài giảng ghi chưa có nguồn.
- Nguồn: [W24], [W26, mục 3.4.4.9.1], [W27, mục 3.1, 3.1.1]

### S24 · K5 · TÓM TẮT
- Thông điệp: 5 ý cần nhớ.
- Chữ trên slide:
  - Có nhãn: có giám sát; không nhãn: không giám sát
  - Train học, dev chọn, test chỉ dùng một lần
  - Overfitting: train cao, test thấp; khắc phục bằng điều chuẩn
  - Bốn chỉ số đều tính từ ma trận nhầm lẫn
  - Tiền xử lý học trên train, đặt trong Pipeline
- Hình: không
- Ghi chú người nói: Theo mục 6 bài giảng. Quy trình chuẩn: chia dữ liệu, CV trên train, chọn mô hình, đánh giá một lần trên test, phân tích lỗi [S01, Module 1.3]. Việc chọn chỉ số làm tiêu chí chính học ở tuần sau.
- Nguồn: [S01, Module 1.3], [W24], [W26], [W27], [W28]

### S25 · K5 · KIỂM TRA NHANH
- Thông điệp: 3 câu hỏi không chấm điểm.
- Chữ trên slide:
  - 1. Dự đoán điểm thi, nhóm sinh viên chưa nhãn: nhóm nào?
  - 2. TP=10, FP=5, FN=10, TN=75: tính bốn chỉ số
  - 3. Vì sao không dùng tập test chọn siêu tham số?
- Hình: không
- Ghi chú người nói: Câu 1, 3, 4 mục 7. Câu 2 cần giải thích thêm vì sao Accuracy 85% không đủ để đánh giá. Đáp án tham khảo ở mục 7 bài giảng, không chiếu lên slide.
- Nguồn: bài giảng mục 7.

### S26 · K3 · THỰC HÀNH
- Thông điệp: chuyển sang buổi TH.
- Chữ trên slide:
  - Tiêu đề: THỰC HÀNH
  - Phụ đề: Quiz 1 và LAB-03
- Hình: không
- Ghi chú người nói: Buổi TH 100 phút, mở đầu bằng Quiz 1 rồi làm bản lớp của LAB-03.
- Nguồn: bài giảng mục 9.

### S27 · K5 · LAB-03: BẢN LỚP VÀ BẢN HOÀN CHỈNH
- Thông điệp: trên lớp làm bản lớp bằng sklearn trực tiếp; viết hàm và báo cáo ở nhà.
- Chữ trên slide:
  - Quiz 1: 10 phút đầu, cá nhân, không tài liệu
  - Bản lớp: notebook bước 1 đến 7, dùng sklearn trực tiếp
  - Nhãn y = (G3 < 10); bỏ G1, G2, G3 khỏi X
  - Về nhà: 7 hàm lab03.py, 23 test bắt buộc
  - Chấm: test 6 điểm, mã 2, notebook và báo cáo 2
- Hình: không
- Ghi chú người nói: NGUONG = 10 là quy ước của bài, không phải quy chế đào tạo; G1, G2 bị bỏ vì G3 tương quan mạnh với hai cột này, đưa vào là rò rỉ nhãn [W25]. Cuối buổi nộp LAB03-<MaSV>-lop.ipynb; bản hoàn chỉnh gồm 8 bước và 5 câu báo cáo, hạn nộp do giảng viên quyết (lab ghi cần bổ sung). Nhiệm vụ 3 tuỳ chọn, không cộng điểm. Không đưa lời giải lên slide.
- Nguồn: lab-03/README.md

### S28 · K6 · CẢM ƠN
- Thông điệp: kết thúc.
- Chữ trên slide: dùng nguyên slide cảm ơn của mẫu.
- Hình: không
- Ghi chú người nói: Nhắc chuẩn bị tuần 4 (mạng nơ-ron và PyTorch): đọc trước Module 2.1 của S01.
- Nguồn: không.
