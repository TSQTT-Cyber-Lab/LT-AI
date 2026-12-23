---
tuan: 8
bai_giang: curriculum/01-lectures/tuan-08.md
lab: không có (buổi TH là bài giữa kỳ A2; quy định lấy từ curriculum/03-assessments/A2/README.md và huong-dan-coi-thi.md)
clo: [CLO1, CLO2, CLO3]
so_slide: 28
tep_xuat: exports/slides/AI401_Tuan08_On-tap-va-giua-ky-A2.pptx
---

# Đặc tả slide tuần 8 — Ôn tập CLO1–CLO3 và tổ chức đánh giá giữa kỳ A2

Đọc `_QUY-UOC-CHUNG.md` trước. Đặc tả riêng cho tuần đánh giá: buổi LT 100 phút là ôn tập (S01–S22), phần cuối buổi phổ biến quy định A2 (S23–S27). Buổi TH là bài giữa kỳ A2, không có lab, không có slide trình chiếu trong giờ thi.

Ràng buộc riêng của bộ này: phần A2 chỉ nêu cấu trúc điểm, thời gian, môi trường và quy định. Tuyệt đối không đưa câu hỏi, dữ liệu, tình huống, mã đề, đáp án hay rubric chi tiết của A2 lên slide hoặc vào ghi chú. Các ví dụ ôn tập (S11–S19) đã được bài giảng chọn khác dạng với các phần của A2.

### S01 · K1 · ÔN TẬP CLO1–CLO3 VÀ GIỮA KỲ A2
- Thông điệp: mở đầu tuần 8.
- Chữ trên slide:
  - Tiêu đề: ÔN TẬP CLO1–CLO3 VÀ GIỮA KỲ A2
  - Phụ đề: Lập trình AI · Tuần 8 · Khoa Hàng không và Công nghệ ứng dụng
- Hình: không (dùng nền bìa của mẫu)
- Ghi chú người nói: Buổi lý thuyết ôn tập có hệ thống Tuần 1–7; buổi thực hành là bài giữa kỳ A2 tại phòng máy, chạy ngoại tuyến (đề cương mục 5, tuần 8; mục 7.3). Bài giảng không chứa đề hay đáp án A2; các ví dụ hôm nay khác dạng với A2 để ôn kỹ năng chứ không ôn "đề".
- Nguồn: bài giảng, phần phạm vi đầu bài.

### S02 · K5 · MỤC TIÊU BUỔI ÔN TẬP
- Thông điệp: sau buổi học làm được 5 việc và nắm quy định A2.
- Chữ trên slide:
  - Nối Tuần 1–7 vào ba CLO bằng sơ đồ (CLO1)
  - Nhận diện underfitting, overfitting trên bảng điểm (CLO1)
  - Sửa rò rỉ khi chuẩn hoá; tính kích thước tensor (CLO2)
  - Lần vết JSON ba tầng; dự đoán token được chọn (CLO3)
  - Nắm quy định và môi trường của A2
- Hình: không
- Ghi chú người nói: Sáu mục tiêu của bài giảng gộp thành 5 dòng: hai mục CLO3 (lần vết JSON và áp dụng penalty, temperature, top-p theo thứ tự của `generate()`) gộp vào dòng thứ tư. CLO1 ở mức Bloom 2, CLO2 và CLO3 ở mức Bloom 3.
- Nguồn: bài giảng mục 1.

### S03 · K4 · MỖI TUẦN NỐI VỚI CLO NÀO?
- Thông điệp: câu hỏi mở đầu.
- Chữ trên slide:
  - Tiêu đề: MỖI TUẦN NỐI VỚI CLO NÀO?
  - Mô tả: Bảy tuần, ba CLO, ba phần của bài giữa kỳ
- Hình: ảnh nền có sẵn của mẫu
- Ghi chú người nói: Nêu phạm vi A2 (CLO1–3, ba phần) và mục tiêu buổi ôn. Phát sơ đồ trống, sinh viên tự nối mỗi tuần với CLO trước khi xem sơ đồ ở S05. Sinh viên đối chiếu với checklist của mình.
- Nguồn: bài giảng mục 9, buổi LT phút 0–15.

### S04 · K3 · BỨC TRANH TỔNG HỢP
- Thông điệp: ngăn phần 1.
- Chữ trên slide:
  - Tiêu đề: BỨC TRANH TỔNG HỢP
  - Phụ đề: Từ bảng dữ liệu đến LLM
- Hình: không
- Ghi chú người nói: Lộ trình bám Chương 1–3 của giáo trình: nền tảng dữ liệu và học máy, học sâu và Transformer, prompt và điều khiển sinh văn bản [S01, Chương 1–3].
- Nguồn: bài giảng mục 3.1–3.2.

### S05 · K5 · SƠ ĐỒ TỔNG HỢP CLO1–CLO3
- Thông điệp: chiều ngang là đường đi của dữ liệu và mô hình; chiều dọc là kiến thức nào đo ở phần nào.
- Chữ trên slide:
  - Tuần 1–3: dữ liệu và học máy
  - Tuần 4–5: học sâu và Transformer
  - Tuần 6–7: điều khiển LLM
  - CNN bằng PyTorch không nằm trong A2
- Hình: SO-DO — khối mermaid ở mục 3.1, chép nguyên văn mọi nhãn: ba cụm "Dữ liệu và học máy (Tuần 1–3)" (NumPy → Pandas → scikit-learn), "Học sâu và Transformer (Tuần 4–5)" (Perceptron, backprop, CNN → Token, embedding, self-attention), "Điều khiển LLM (Tuần 6–7)" (Prompt 4 thành phần... → Logits, Greedy/Beam/Sampling...); các mũi tên tới "CLO1: giải thích, nhận diện over/underfitting", "CLO2: triển khai pipeline có CV, CNN cơ bản", "CLO3: prompting, JSON, tham số giải mã"; rồi tới "A2 Phần 1 (3,0 điểm)", "A2 Phần 2 (4,0 điểm)", "A2 Phần 3 (3,0 điểm)". Giữ đúng 8 mũi tên từ tuần sang CLO và 3 mũi tên từ CLO sang A2 như khối mermaid
- Ghi chú người nói: Tuần 4–5 vừa phục vụ CLO1 (giải thích nguyên lý) vừa phục vụ CLO2 (CNN cơ bản). Theo đề cương mục 7.3, phần CNN bằng PyTorch không nằm trong A2 vì máy thi chỉ cần thư viện chạy ngoại tuyến; CNN đã được đánh giá qua lab tuần 4 của A1. Quay lại câu hỏi S03.
- Nguồn: [S01, Chương 1–3]; bài giảng mục 3.1

### S06 · K5 · TRỌNG TÂM TUẦN 1–3
- Thông điệp: phần dữ liệu và học máy: nói lại được và viết lại được.
- Chữ trên slide:
  - Vector hoá thay vòng lặp
  - fit trên train rồi transform
  - Test chỉ dùng một lần
- Hình: BANG — 3 hàng Tuần 1, 2, 3 của bảng mục 3.2, 4 cột (Tuần | Kiến thức phải giải thích được | Công thức / API phải dùng được | CLO), chép nguyên văn, công thức trong ô viết bằng chữ thường tương đương LaTeX (ví dụ z = (x − μ)/σ); bỏ cột Nguồn và ghi nguồn dưới bảng
- Ghi chú người nói: Cột 2 là những gì phải nói lại được, cột 3 là những gì phải tính hoặc viết lại được. Nhấn F1 = 2TP/(2TP+FP+FN), `make_pipeline`, `cross_val_score`. Nguồn theo cột cuối của bảng.
- Nguồn: [S01, Module 1.1–1.3], [W24], [W26], [W27], [W64]

### S07 · K5 · TRỌNG TÂM TUẦN 4–7
- Thông điệp: phần học sâu, Transformer và điều khiển LLM.
- Chữ trên slide:
  - Công thức H_out của Conv2d, MaxPool2d
  - Kiểm tra ba tầng đầu ra LLM
  - Thứ tự penalty, T, top-k, top-p
- Hình: BANG — 4 hàng Tuần 4, 5, 6, 7 của bảng mục 3.2, 4 cột (Tuần | Kiến thức phải giải thích được | Công thức / API phải dùng được | CLO), chép nguyên văn, công thức trong ô viết bằng chữ thường tương đương LaTeX; bỏ cột Nguồn và ghi nguồn dưới bảng
- Ghi chú người nói: Tuần 5: `nn.Embedding` đổi $(\text{batch}, L)$ thành $(\text{batch}, L, H)$. Tuần 7: temperature, top-k, top-p chỉ tác dụng khi `do_sample=True`. Nguồn theo cột cuối của bảng.
- Nguồn: [S01, Chương 2, Module 2.1–2.3], [S01, Chương 3, Module 3.1], [W33], [W34], [W40], [W41], [W43], [W45], [W51], [W52], [W53], [W55], [W58], [W59], [W63]

### S08 · K5 · BA QUY TẮC XƯƠNG SỐNG
- Thông điệp: ba quy tắc hay bị hỏi lại dưới nhiều hình thức.
- Chữ trên slide:
  - 1. Chẩn đoán từ điểm train và điểm kiểm định
  - 2. Mọi thứ được "học" phải học trên train
  - 3. Kiểm tra đầu ra LLM bằng mã
- Hình: không
- Ghi chú người nói: Quy tắc 1: train và validation đều thấp là underfitting; train cao, validation thấp là overfitting [W64, mục 3.5.1], khớp với cân bằng độ phức tạp mô hình [S01, Module 1.3]. Quy tắc 2: chuẩn hoá học từ train, đóng gói trong `Pipeline` [W27, mục 3.1.1]; chọn siêu tham số theo validation làm điểm đó lệch lạc quan [W64, mục 3.5.1]. Quy tắc 3: structured output không bảo đảm đúng ngữ nghĩa [W43].
- Nguồn: [S01, Module 1.3], [W27], [W43], [W64]

### S09 · K3 · ÔN CLO1 VÀ CLO2
- Thông điệp: ngăn phần 2.
- Chữ trên slide:
  - Tiêu đề: ÔN CLO1 VÀ CLO2
  - Phụ đề: Chẩn đoán mô hình, rò rỉ dữ liệu, kích thước tensor
- Hình: không
- Ghi chú người nói: Chuyển sang công thức và ví dụ cho CLO1, CLO2.
- Nguồn: bài giảng mục 3.3, 3.5; Ví dụ 1–3.

### S10 · K5 · KHOẢNG CÁCH TỔNG QUÁT HOÁ
- Thông điệp: Δ lớn kèm điểm train cao là overfitting; Δ nhỏ mà cả hai thấp là underfitting.
- Chữ trên slide:
  - Δ = điểm train trừ điểm kiểm định
  - CV k fold: báo cáo trung bình và độ lệch chuẩn
  - Chênh lệch nhỏ hơn sd: chưa đủ căn cứ
- Hình: CONG-THUC — ba công thức ở mục 3.3, chép nguyên văn: `\Delta = s_{\text{train}} - s_{\text{val}}` và `\bar{s} = \frac{1}{k}\sum_{j=1}^{k} s_j, \qquad \text{sd} = \sqrt{\frac{1}{k}\sum_{j=1}^{k}(s_j-\bar{s})^2}`
- Ghi chú người nói: Tên "khoảng cách tổng quát hoá" do giảng viên đặt để tiện so sánh, không phải thuật ngữ của nguồn. "Cao" và "thấp" luôn là so sánh tương đối; nguồn không đưa ngưỡng tuyệt đối [W64, mục 3.5.1]. sd viết theo mẫu số $k$ như `numpy.std` mặc định [W27, mục 3.1.1]. Quy tắc "chênh nhỏ hơn sd" là quy tắc thực hành đã dùng ở Tuần 3, Ví dụ 3.
- Nguồn: [W27], [W64]

### S11 · K5 · ĐỌC BẢNG ĐIỂM THEO ĐỘ SÂU CÂY
- Thông điệp: Ví dụ 1 — độ sâu 1–2 underfitting, 8–16 overfitting, chọn 4.
- Chữ trên slide:
  - Δ: 0,02; 0,02; 0,03; 0,17; 0,29
  - Chọn max_depth = 4: CV cao nhất, Δ nhỏ
  - Điểm CV đã chọn chưa phải điểm cuối
  - Đánh giá một lần trên tập test giữ riêng
- Hình: BIEU-DO — biểu đồ đường, trục hoành `max_depth` = 1, 2, 4, 8, 16; hai đường "F1 train" = 0,62; 0,71; 0,83; 0,95; 1,00 và "F1 CV" = 0,60; 0,69; 0,80; 0,78; 0,71, thanh sai số của F1 CV = 0,03; 0,03; 0,02; 0,04; 0,05 (bảng ở Ví dụ 1); ghi "số liệu giả lập" dưới biểu đồ
- Ghi chú người nói: Bối cảnh: dự đoán khách hàng ngừng dùng ví điện tử bằng `DecisionTreeClassifier` (giả lập). Theo cặp: khoanh vùng, chọn cấu hình, trả lời ý (c). So với độ sâu 8: chênh 0,02 nhỏ hơn sd 0,04, nên ưu tiên cây nông hơn vì Δ nhỏ hơn nhiều (quy tắc thực hành, không phải định lý). Bảng này sinh bằng `validation_curve` [W64, mục 3.5.1][W27, mục 3.1][S01, Module 1.3].
- Nguồn: bài giảng Ví dụ 1; [S01, Module 1.3], [W27], [W64]

### S12 · K5 · KÍCH THƯỚC ĐẦU RA CONV VÀ POOL
- Thông điệp: tính đúng kích thước từng lớp là hiểu mỗi lớp làm gì.
- Chữ trên slide:
  - padding: số ô đệm mỗi phía
  - dilation mặc định 1
  - MaxPool2d(2): stride bằng kernel_size, giảm một nửa
- Hình: CONG-THUC — công thức ở mục 3.3, chép nguyên văn: `H_{out} = \left\lfloor \frac{H_{in} + 2\cdot\text{padding} - \text{dilation}\cdot(\text{kernel\_size}-1) - 1}{\text{stride}} + 1 \right\rfloor`
- Ghi chú người nói: Giải thích ký hiệu theo đoạn "Trong đó" của mục 3.3 [W33][W34]. Với `MaxPool2d(2)`, stride mặc định bằng kernel_size nên mỗi chiều giảm một nửa (Tuần 4, mục 3.4).
- Nguồn: [W33], [W34]

### S13 · K5 · ĐƯỜNG ĐI CỦA TENSOR
- Thông điệp: Ví dụ 2 — bản đồ kích thước qua CNN nhỏ và một lớp attention.
- Chữ trên slide:
  - Flatten: 16 × 7 × 7 = 784 đặc trưng
  - Linear tiếp theo cần in_features=784
  - Attention: (2, 6, 8) → (2, 6, 6) → (2, 6, 8)
  - Lỗi hay gặp: quên padding, ra 30
- Hình: SO-DO — chuỗi 6 nút theo lời giải (a) của Ví dụ 2: "3×32×32" → "Conv1: 8×32×32" → "Pool1: 8×16×16" → "Conv2: 16×14×14" → "Pool2: 16×7×7" → "Flatten: 784"; kích thước chép nguyên văn từ bài giảng
- Ghi chú người nói: Cho sinh viên tính từng lớp trước khi chiếu. Phần (b): `nn.Embedding` cho (2, 6, 8) [W41]; $QK^T$ cho (2, 6, 6), mỗi câu một ma trận 6×6; chia $\sqrt{8}$, softmax theo hàng, nhân $V$ cho (2, 6, 8) [W40, mục 3.2.1]. Attention không có recurrence hay convolution nên cần positional encoding [W40, mục 3.5]. Kết quả đã kiểm bằng NumPy trong bài giảng.
- Nguồn: bài giảng Ví dụ 2, mục 3.5; [W33], [W34], [W40], [W41]

### S14 · K5 · RÒ RỈ DỮ LIỆU KHI CHUẨN HOÁ
- Thông điệp: Ví dụ 3 — cùng một khách hàng test, hai giá trị z khác nhau.
- Chữ trên slide:
  - Fit trên train: μ = 6, σ ≈ 2,8284, z ≈ 2,8284
  - Fit trên cả 6 giá trị: z ≈ 1,6903
  - Chia trước, đóng gói scaler trong Pipeline
- Hình: MA — đoạn mã đã sửa ở Ví dụ 3 (c), chép nguyên văn 4 dòng (từ `X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)` đến `model.fit(X_train, y_train)      # rồi mới đánh giá một lần trên X_test`)
- Ghi chú người nói: Cột "số lần nạp tiền ví điện tử mỗi tháng" (giả lập): train [2, 4, 6, 8, 10], test 14; σ tính với ddof = 0 như `StandardScaler` [W24]. Giá trị test đã kéo μ và σ, làm khách hàng này trông bớt bất thường: đó là rò rỉ dữ liệu [W27, mục 3.1.1]. Đoạn mã gốc có hai lỗi: fit scaler trước khi chia, và mỗi fold kiểm định trong `cross_val_score` cũng đã góp vào μ, σ. Cho sinh viên tìm lỗi trong đoạn mã gốc trước.
- Nguồn: bài giảng Ví dụ 3; [W24], [W27]

### S15 · K3 · ÔN CLO3
- Thông điệp: ngăn phần 3.
- Chữ trên slide:
  - Tiêu đề: ÔN CLO3
  - Phụ đề: Kiểm tra JSON ba tầng và thứ tự giải mã
- Hình: không
- Ghi chú người nói: Chuyển sang prompt, JSON và tham số giải mã.
- Nguồn: bài giảng mục 3.4; Ví dụ 4–5.

### S16 · K5 · CÔNG THỨC CẦN THUỘC CHO CLO3
- Thông điệp: temperature không đổi thứ hạng; penalty chia logit dương, nhân logit âm.
- Chữ trên slide:
  - T đổi độ chênh, không đổi thứ hạng
  - Temperature không đổi token Greedy chọn
  - Penalty xét cả token trong prompt
- Hình: CONG-THUC — hai công thức ở mục 3.4, chép nguyên văn: `P_T(x_t = v_l \mid x_{1:t-1}) = \frac{\exp(z_l / T)}{\sum_{l'} \exp(z_{l'} / T)}` và `z'_l = \begin{cases} z_l / \theta & \text{nếu token } l \text{ đã xuất hiện và } z_l > 0 \\ z_l \cdot \theta & \text{nếu token } l \text{ đã xuất hiện và } z_l < 0 \\ z_l & \text{nếu chưa xuất hiện} \end{cases}`
- Ghi chú người nói: Công thức temperature theo [W59, mục 3.3]. Vì $\exp(\cdot/T)$ đồng biến khi $T>0$, thứ tự xác suất không đổi (suy luận trực tiếp từ công thức). Trong `generate()`, khối temperature, top-k, top-p chỉ được thêm khi `do_sample=True` [W63][W55]. Penalty theo [W57][W58]; top-p giữ tập nhỏ nhất có tổng xác suất ≥ p [W59, mục 3.1].
- Nguồn: [W55], [W57], [W58], [W59], [W63]

### S17 · K5 · THỨ TỰ GIẢI MÃ TRONG GENERATE()
- Thông điệp: penalty luôn áp trước; nhánh lấy mẫu mới qua temperature, top-k, top-p.
- Chữ trên slide:
  - Penalty áp cả khi không lấy mẫu
  - do_sample=False: Greedy hoặc Beam
  - Top-p tính sau top-k
- Hình: SO-DO — khối mermaid ở mục 3.4, chép nhãn nguyên văn: "Logits z" → "repetition_penalty (luôn áp nếu khác 1,0)" → "do_sample?" (nút quyết định); nhánh "False" → "Greedy: argmax (hoặc Beam nếu num_beams > 1)"; nhánh "True" → "Chia temperature" → "Top-k" → "Top-p trên phân phối sau top-k" → "Rút mẫu"
- Ghi chú người nói: Thứ tự theo mã nguồn `_get_logits_processor` [W63]; Top-p trong mã nguồn sắp xác suất tăng dần và loại token có tổng tích luỹ ≤ 1 − p [W58]. Nhắc lỗi hay gặp: gộp top-k và top-p mà tính tổng tích luỹ trên phân phối đầy đủ (Tuần 7, Ví dụ 1 bước 8).
- Nguồn: [W58], [W63]

### S18 · K5 · LẦN VẾT KIỂM TRA BA TẦNG
- Thông điệp: Ví dụ 4 — vòng phản hồi sửa được lỗi định dạng, không sửa lỗi ngữ nghĩa của bước trước.
- Chữ trên slide:
  - Đầu ra 1: bọc Markdown, bắt ở tầng 1
  - Đầu ra 2: muc_do là chữ, bắt ở tầng 2
  - Đầu ra 3: nhãn sai nghĩa, chỉ tầng 3 bắt
  - Lỗi sinh ở bước gán nhãn: lần ngược lại
- Hình: MA — kết quả chạy của Ví dụ 4, chép nguyên văn 4 dòng (từ `Đầu ra 1: Tầng 1 - JSONDecodeError: Expecting value: line 1 column 1 (char 0)` đến `Đầu ra 4: Hợp lệ: khach_san='Biển Xanh' loai_van_de='ve_sinh' muc_do=2 can_hoan_tien=False`)
- Ghi chú người nói: Phản ánh khách sạn ở Nha Trang (giả lập). Cho sinh viên dự đoán tầng bắt lỗi cho từng đầu ra trước khi chiếu. `JSONDecodeError` là lớp con của `ValueError` [W51]; mã `int_parsing` theo [W52]; structured output không bảo đảm đúng nghĩa [W43]. Quy tắc tầng 3 dò từ "tiền" chỉ là heuristic minh hoạ. Mỗi bước của chaining có đầu ra trung gian kiểm tra được [S01, Chương 2, Module 2.3][W53].
- Nguồn: bài giảng Ví dụ 4; [S01, Chương 2, Module 2.3], [W43], [W51], [W52], [W53]

### S19 · K5 · PENALTY ĐỔI LỰA CHỌN CỦA GREEDY
- Thông điệp: Ví dụ 5 — repetition_penalty đổi lựa chọn của Greedy; temperature thì không.
- Chữ trên slide:
  - Không phạt: Greedy chọn "đẹp", câu lặp
  - Phạt 1,3: "đẹp" còn 2,3077, chọn "xanh"
  - Thêm temperature=0.5: vẫn "xanh"
  - Top-p 0,9 sau phạt: chỉ loại <eos>
- Hình: MA — kết quả chạy của Ví dụ 5, chép nguyên văn 3 dòng (từ `đẹp xanh [ 2.3077  2.6     1.5     1.     -0.65  ]` đến `[0.3272 0.4383 0.1459 0.0885 0.    ]`)
- Ghi chú người nói: Câu "Biển Nha Trang rất đẹp, nước rất ...", logits giả lập. Penalty chia logit dương, nhân logit âm [W58]; áp trước khi chọn và áp cả khi không lấy mẫu [W63]. Với `do_sample=False`, temperature không được thêm [W63][W55]. Ý (d): tập nhân gồm 4 token [W59, mục 3.1][W58]. `<eos>` cũng bị phạt vì đã xuất hiện; penalty lớn có thể làm mô hình né chép đúng tên riêng trong prompt [W57].
- Nguồn: bài giảng Ví dụ 5; [W55], [W57], [W58], [W59], [W63]

### S20 · K5 · NHỮNG HIỂU LẦM THƯỜNG GẶP
- Thông điệp: bốn hiểu lầm cần tránh trước giữa kỳ.
- Chữ trên slide:
  - So điểm train với điểm kiểm định
  - Chia dữ liệu trước khi chuẩn hoá
  - JSON đúng schema chưa chắc đúng nghĩa
- Hình: BANG — 4 hàng của bảng mục 5 (Hiểu lầm | Thực tế), chép nguyên văn, bỏ cột "Cách nhận biết": "Điểm train cao là mô hình tốt"; "Chuẩn hoá toàn bộ dữ liệu rồi mới chia là vô hại"; "JSON đúng schema là dữ liệu đúng"; "Đặt `temperature` thấp là "tắt ngẫu nhiên"; đặt cao trong Greedy là "sáng tạo hơn""
- Ghi chú người nói: Bốn hàng còn lại nói miệng: điểm CV của cấu hình đã chọn không phải điểm báo cáo cuối; Accuracy cao chưa chắc tốt; số đặc trưng sau Flatten phải tính lại; top-p tính sau top-k. Chữa thêm các câu sai nhiều nhất của Quiz 1–3 theo thống kê của giảng viên.
- Nguồn: [W24], [W26], [W27], [W33], [W34], [W43], [W55], [W58], [W63], [W64]

### S21 · K5 · TÓM TẮT
- Thông điệp: 5 ý cần nhớ.
- Chữ trên slide:
  - Dữ liệu, ML, mạng nơ-ron, Transformer, LLM
  - Underfitting: cả hai thấp; overfitting: train cao
  - Mọi bước học chỉ dùng train; test một lần
  - JSON ba tầng; phản hồi không sửa lỗi ngữ nghĩa
  - Penalty, rồi T, top-k, top-p khi lấy mẫu
- Hình: không
- Ghi chú người nói: Theo mục 6 bài giảng. Nhắc kích thước tensor: công thức $H_{out}$ cho Conv/Pool [W33][W34], Embedding $(\text{batch}, L) \to (\text{batch}, L, H)$ [W41].
- Nguồn: [S01, Chương 1–3], [W27], [W33], [W34], [W41], [W43], [W58], [W63], [W64]

### S22 · K5 · CHECKLIST TRƯỚC NGÀY THI
- Thông điệp: tự làm lại, viết từ trí nhớ, đọc được thông báo lỗi.
- Chữ trên slide:
  - Làm lại: Tuần 3 VD 2–3, Tuần 6 VD 2–3
  - Làm lại: Tuần 7 VD 1, câu 3–4
  - Viết lại: make_pipeline với cross_val_score
  - Viết lại: try/except cho json.loads; softmax có T, top-k
  - Đọc lỗi: JSONDecodeError, missing, int_parsing, json_invalid
- Hình: không
- Ghi chú người nói: Checklist theo mục 3.6. Câu hỏi ôn tập ở mục 7 giao tự làm ở nhà; đáp án gợi ý công bố sau buổi lý thuyết và không liên quan đến đề A2. Mã lỗi theo [W51][W52].
- Nguồn: bài giảng mục 3.6, mục 7, mục 9; [W51], [W52]

### S23 · K3 · TỔ CHỨC BÀI GIỮA KỲ A2
- Thông điệp: ngăn phần 4, phổ biến quy định.
- Chữ trên slide:
  - Tiêu đề: TỔ CHỨC BÀI GIỮA KỲ A2
  - Phụ đề: Cấu trúc, phòng thi, môi trường, nộp bài
- Hình: không
- Ghi chú người nói: Phần này chỉ nêu quy định; đề, notebook khung, `mock_llm` của đề, rubric và đáp án thuộc hạng mục ASM-A2, không trình chiếu.
- Nguồn: bài giảng mục 3.6, mục 9 (phút 92–100).

### S24 · K5 · CẤU TRÚC BÀI A2
- Thông điệp: 10 điểm, cá nhân, 90 phút làm bài cộng 10 phút phát và nộp; A2 chiếm 30%.
- Chữ trên slide:
  - 10 điểm, cá nhân, tại phòng máy
  - Phần 1: CLO1, 3,0 điểm; Phần 2: CLO2, 4,0 điểm
  - Phần 3: CLO3, 3,0 điểm, mock_llm và logits mẫu
  - Dữ liệu và ngữ cảnh mới
  - A2 chiếm 30% điểm học phần
- Hình: BANG — 4 hàng phút 5–25, 25–65, 65–95, 95–100 của bảng buổi thực hành ở mục 9, 3 cột (Thời gian (phút) | Hoạt động sinh viên | CLO), chép nguyên văn; ghi dưới bảng "Thời gian từng phần chỉ là gợi ý"
- Ghi chú người nói: Theo đề cương mục 7.3, công bố từ đầu học phần: Phần 1 Bloom 2; Phần 2 Bloom 3, làm trên notebook khung; Phần 3 Bloom 3, dùng hàm `mock_llm` cục bộ và bảng logits mẫu với NumPy. Đề không lấy lại đề cũ hay ví dụ của bài giảng. Sinh viên được tự phân bổ thời gian trong 90 phút. Phần 2 không có CNN/PyTorch.
- Nguồn: bài giảng mục 3.6, mục 9; A2/README.md (phần cấu trúc điểm).

### S25 · K5 · QUY ĐỊNH PHÒNG THI
- Thông điệp: không trợ lý AI, máy ngoại tuyến; các điểm còn lại giảng viên công bố.
- Chữ trên slide:
  - Không dùng trợ lý AI trong A2
  - Máy thi ngoại tuyến, không cần khoá API
  - Đề xuất: không mang điện thoại, đồng hồ thông minh
  - Đề xuất: không dùng USB cá nhân
  - Tài liệu giấy: giảng viên công bố trước
- Hình: không
- Ghi chú người nói: Hai quy định đầu có trong đề cương mục 9. Quy chế thi, kiểm tra của trường (giấy tờ tuỳ thân, đến muộn, xử lý vi phạm, biên bản) chưa có nguồn, nói là "áp dụng theo quy chế của trường". Hai dòng "Đề xuất" do người biên soạn đặt, giảng viên quyết định trước khi chiếu; nếu đã chốt thì bỏ chữ "Đề xuất". Việc được mở tài liệu giấy hay không công bố trước ít nhất một tuần. Câu hỏi về đề trong giờ thi chỉ giải đáp lỗi kỹ thuật (máy, thư viện, tệp), không gợi ý nội dung.
- Nguồn: bài giảng mục 3.6; huong-dan-coi-thi.md mục 3.

### S26 · K5 · MÔI TRƯỜNG VÀ HÀM MOCK_LLM
- Thông điệp: máy thi cài sẵn thư viện; mock_llm thay lời gọi LLM nhưng đầu ra vẫn phải kiểm tra.
- Chữ trên slide:
  - Cài sẵn Python, Jupyter, numpy, pandas, scikit-learn
  - Không cần PyTorch, transformers, khoá API
  - mock_llm(prompt) trả lời xác định, không gọi mạng
  - Quy tắc trả lời riêng, mô tả trong đề
  - Đầu ra vẫn kiểm tra ba tầng
- Hình: không
- Ghi chú người nói: Mạng Internet bị ngắt ở mức phòng máy (đề cương mục 7.3). Hàm `mock_llm` trong đề có giao diện giống Tuần 6, Ví dụ 3 nhưng quy tắc trả lời riêng. Mã gọi `mock_llm` nên nhận hàm LLM làm tham số (`llm=mock_llm`) để sau này thay bằng API thật [W43]. Theo phương án hiện tại của hướng dẫn coi thi, sinh viên được xem tệp `mock_llm.py` nhưng không sửa. Cấu hình phòng máy, quy trình ngắt mạng và tài khoản thi của trường chưa có nguồn.
- Nguồn: bài giảng mục 3.6; huong-dan-coi-thi.md mục 2–3; [W43]

### S27 · K5 · QUY TRÌNH PHÁT VÀ NỘP BÀI
- Thông điệp: đổi tên tệp đúng mẫu, Restart & Run All trước khi nộp.
- Chữ trên slide:
  - Phút 0–5: điểm danh, ngồi theo sơ đồ, nhận đề
  - Đổi tên A2_<MSSV>.ipynb, ghi họ tên, MSSV
  - Phút 95–100: Restart & Run All, lưu, nộp
  - Máy hỏng: chuyển máy dự phòng, cộng bù giờ
- Hình: không
- Ghi chú người nói: Ô đầu notebook ghi họ tên, MSSV và số máy. Notebook phải chạy được từ đầu đến cuối như yêu cầu "chạy thông suốt" của giáo trình [S01, Chương 1, Bài thực hành]; chấm theo rubric và ma trận đặc tả của ASM-A2. Kênh nộp bài trong phòng máy chưa có nguồn, giảng viên công bố. Máy hỏng giữa giờ: chuyển máy dự phòng, cộng bù thời gian mất, ghi biên bản.
- Nguồn: bài giảng mục 3.6; huong-dan-coi-thi.md mục 3; [S01, Chương 1, Bài thực hành]

### S28 · K6 · CẢM ƠN
- Thông điệp: kết thúc.
- Chữ trên slide: dùng nguyên slide cảm ơn của mẫu.
- Hình: không
- Ghi chú người nói: Chúc thi tốt. Tuần 8 không có lab và không có bài về nhà; tuần 9 bắt đầu phần tinh chỉnh LLM.
- Nguồn: không.
