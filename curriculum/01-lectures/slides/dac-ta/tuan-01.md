---
tuan: 1
bai_giang: curriculum/01-lectures/tuan-01.md
lab: curriculum/02-labs/lab-01/README.md
clo: [CLO1, CLO2]
so_slide: 24
tep_xuat: exports/slides/AI401_Tuan01_Buc-tranh-AI-va-NumPy.pptx
---

# Đặc tả slide tuần 1 — Bức tranh AI và hệ sinh thái thư viện Python cho AI (NumPy)

Đọc `_QUY-UOC-CHUNG.md` trước. Buổi LT 100 phút + phần mở đầu TH.

### S01 · K1 · BỨC TRANH AI VÀ NUMPY
- Thông điệp: mở đầu học phần.
- Chữ trên slide:
  - Tiêu đề: BỨC TRANH AI VÀ NUMPY
  - Phụ đề: Lập trình AI · Tuần 1 · Khoa Hàng không và Công nghệ ứng dụng
- Hình: không (dùng nền bìa của mẫu)
- Ghi chú người nói: Giới thiệu học phần và tuần 1; tuần này là điểm bắt đầu, các tuần sau lần lượt là Pandas, scikit-learn, PyTorch, Transformer.
- Nguồn: bài giảng, phần ghi chú đầu bài.

### S02 · K5 · MỤC TIÊU BÀI HỌC
- Thông điệp: sau buổi học làm được 5 việc.
- Chữ trên slide:
  - Phân biệt lập trình AI với lập trình truyền thống (CLO1)
  - Mô tả quan hệ AI – ML – DL – Big Data – IoT (CLO1)
  - Dùng Jupyter/Colab để chạy notebook (CLO2)
  - Tạo mảng NumPy, đọc shape, ndim, size, dtype (CLO2)
  - Tổng hợp theo axis và lọc bằng điều kiện (CLO2)
- Hình: không
- Ghi chú người nói: Đọc lướt 5 mục tiêu, nhấn hai mục CLO1 là trọng tâm lý thuyết, ba mục CLO2 là trọng tâm thực hành.
- Nguồn: bài giảng mục 1.

### S03 · K4 · ĐIỆN THOẠI NHẬN RA BẠN BẰNG CÁCH NÀO?
- Thông điệp: câu hỏi mở đầu.
- Chữ trên slide:
  - Tiêu đề: ĐIỆN THOẠI NHẬN RA BẠN BẰNG CÁCH NÀO?
  - Mô tả: Còn phần mềm kế toán thì không. Khác nhau ở đâu?
- Hình: ảnh nền có sẵn của mẫu
- Ghi chú người nói: Cho sinh viên trả lời nhanh, ghi lại dự đoán; quay lại câu hỏi này sau slide S06.
- Nguồn: bài giảng mục 9, buổi LT phút 0–10.

### S04 · K3 · AI KHÁC LẬP TRÌNH TRUYỀN THỐNG
- Thông điệp: ngăn phần 1.
- Chữ trên slide:
  - Tiêu đề: AI KHÁC LẬP TRÌNH TRUYỀN THỐNG
  - Phụ đề: Ai là người viết quy luật?
- Hình: không
- Ghi chú người nói: Chuyển sang phần định nghĩa.
- Nguồn: bài giảng mục 3.1.

### S05 · K5 · LẬP TRÌNH AI LÀ GÌ
- Thông điệp: AI học quy luật từ dữ liệu thay vì chạy quy tắc viết sẵn.
- Chữ trên slide:
  - Hệ thống mô phỏng trí thông minh con người
  - Dựa trên dữ liệu lớn và thuật toán
  - Không chỉ thực thi quy tắc logic cố định
- Hình: SO-DO — khối mermaid thứ nhất ở mục 3.1: hai cụm "Lập trình truyền thống" (Quy tắc do người viết + Dữ liệu → Chương trình → Kết quả) và "Học máy" (Dữ liệu + Kết quả mẫu → Thuật toán học → Mô hình (quy luật đã học) → Dự đoán cho dữ liệu mới)
- Ghi chú người nói: Đọc định nghĩa của giáo trình. Điểm cốt lõi là ai viết quy luật: truyền thống thì lập trình viên viết, học máy thì máy tự tìm từ dữ liệu [S01, Module 1.1], [S01, Module 1.3].
- Nguồn: [S01, Module 1.1], [S01, Module 1.3]

### S06 · K5 · SO SÁNH HAI CÁCH LẬP TRÌNH
- Thông điệp: khác biệt nằm ở nguồn quy luật và cách đánh giá đầu ra.
- Chữ trên slide:
  - Truyền thống: đúng theo quy tắc đã viết
  - Học máy: có sai số, phải đo bằng chỉ số
- Hình: BANG — bảng 3 hàng ở mục 3.1 (Tiêu chí | Lập trình truyền thống | Lập trình AI / học máy), chép nguyên văn, bỏ mã trích dẫn trong ô và ghi nguồn dưới bảng
- Ghi chú người nói: Hàng "Đầu ra": ý "có thể sai số" là nhận định sư phạm của giảng viên; các chỉ số Accuracy, Precision, Recall, F1 lấy từ [S01, Module 1.3]. Quay lại câu hỏi S03.
- Nguồn: [S01, Module 1.1], [S01, Module 1.3]

### S07 · K5 · ĐƠN HÀNG GIAN LẬN: HAI CÁCH LÀM
- Thông điệp: Ví dụ 1 — khi nào quy luật đủ rõ để viết tay.
- Chữ trên slide:
  - Truyền thống: liệt kê quy tắc, ví dụ đơn trên 10 triệu, giao tỉnh khác trong 1 giờ
  - Học máy: lịch sử đơn có nhãn, thuật toán tự tìm tổ hợp đặc điểm
  - Đo sai số bằng Accuracy, Precision, Recall, F1
- Hình: SO-DO — hai cột song song "Quy tắc viết tay" và "Học từ dữ liệu có nhãn", mỗi cột 2 bước theo Bước 1, Bước 2 của Ví dụ 1
- Ghi chú người nói: Cho thảo luận cặp 3 phút. Nhận định "quy tắc viết tay dễ giải thích nhưng khó bao quát" là của giảng viên, không phải của giáo trình.
- Nguồn: bài giảng Ví dụ 1; [S01, Module 1.1], [S01, Module 1.3]

### S08 · K3 · HỆ SINH THÁI AI
- Thông điệp: ngăn phần 2.
- Chữ trên slide:
  - Tiêu đề: HỆ SINH THÁI AI
  - Phụ đề: AI – ML – DL – Big Data – IoT
- Hình: không
- Ghi chú người nói: Chuyển sang quan hệ giữa các khái niệm.
- Nguồn: bài giảng mục 3.2.

### S09 · K5 · AI BAO TRÙM, ML LÀ CỐT LÕI
- Thông điệp: quan hệ bao trùm và quan hệ cung cấp dữ liệu.
- Chữ trên slide:
  - AI: lĩnh vực bao trùm
  - ML: máy tự tìm quy luật từ dữ liệu
  - DL: mạng nơ-ron nhiều lớp, dữ liệu phi cấu trúc
  - Big Data, IoT: cung cấp dữ liệu
- Hình: SO-DO — khối mermaid thứ hai ở mục 3.2: AI → ML → DL; IoT → Big Data → ML, chép nhãn nguyên văn
- Ghi chú người nói: Nhấn lưu ý cuối mục 3.2: IoT không phải điều kiện để có ML, sơ đồ chỉ thể hiện vai trò cung cấp dữ liệu [S01, Module 1.1].
- Nguồn: [S01, Module 1.1]

### S10 · K2 · AI HẸP TRONG ĐỜI SỐNG
- Thông điệp: phần lớn ứng dụng hiện nay là AI hẹp.
- Chữ trên slide:
  - Mô tả: AI hẹp được tối ưu cho một nhóm nhiệm vụ cụ thể
  - Thẻ 1 (Navy): Y tế — chẩn đoán hình ảnh
  - Thẻ 2 (Gold): Tài chính — phát hiện gian lận, chấm điểm tín dụng
  - Thẻ 3 (Crimson): Giáo dục — cá nhân hoá lộ trình, chấm bài
  - Thẻ 4 (Navy): Sản xuất — camera kiểm lỗi, dự báo tồn kho
- Hình: không (thẻ chỉ có chữ, bỏ ảnh của thẻ mẫu)
- Ghi chú người nói: Thêm ví dụ đời sống Face ID, gợi ý thương mại điện tử. Hoạt động nhóm 3 người: nêu 1 ứng dụng trong ngành của mình.
- Nguồn: [S01, Module 1.1]

### S11 · K3 · MÔI TRƯỜNG VÀ NUMPY
- Thông điệp: ngăn phần 3.
- Chữ trên slide:
  - Tiêu đề: MÔI TRƯỜNG VÀ NUMPY
  - Phụ đề: Jupyter, Colab và mảng ndarray
- Hình: không
- Ghi chú người nói: Chuyển sang phần công cụ.
- Nguồn: bài giảng mục 3.4–3.5.

### S12 · K5 · JUPYTER VÀ GOOGLE COLAB
- Thông điệp: notebook là định dạng nộp bài; Colab chạy trên đám mây, tuần này chỉ dùng CPU.
- Chữ trên slide:
  - Nộp bài bằng notebook .ipynb
  - Colab: Jupyter trên đám mây, không cần cài đặt
  - Notebook chạy tối đa khoảng 12 giờ, ngắt khi không hoạt động
  - Hạn mức GPU không công bố; tuần này dùng CPU
- Hình: không
- Ghi chú người nói: Các giới hạn lấy từ FAQ của Colab, mục "Resource Limits" [W17]; nhắc rằng hạn mức thay đổi theo thời gian.
- Nguồn: [S01, Chương 1 — Bài thực hành], [W17]

### S13 · K5 · MẢNG NDARRAY VÀ BỐN THUỘC TÍNH
- Thông điệp: nhận biết một mảng qua ndim, shape, size, dtype.
- Chữ trên slide:
  - ndim: số chiều
  - shape: số phần tử theo từng chiều
  - size: tổng số phần tử
  - dtype: kiểu dữ liệu
- Hình: MA — `a = np.array([[1, 2], [3, 4]])` và 4 dòng in `a.ndim`, `a.shape`, `a.size`, `a.dtype` (giá trị theo câu ôn tập 4: shape (2, 2), ndim 2)
- Ghi chú người nói: NumPy cung cấp ndarray và tính toán hiệu năng cao trên mảng [S01, Module 1.2]. Các định nghĩa thuộc tính trong bài giảng đang ghi "Cần bổ sung tài liệu": nói như kiến thức thực hành, chưa trích nguồn.
- Nguồn: [S01, Module 1.2]

### S14 · K5 · VECTOR, MA TRẬN, TÍCH VÔ HƯỚNG
- Thông điệp: vector là mảng 1 chiều, ma trận là mảng 2 chiều; mean() là công thức trung bình.
- Chữ trên slide:
  - Vector: mảng 1 chiều
  - Ma trận: mảng 2 chiều
  - mean() tính đúng trung bình cộng
- Hình: CONG-THUC — hai công thức ở mục 3.5, chép nguyên văn: `\mathbf{a}\cdot\mathbf{b}=\sum_{i=1}^{n} a_i\,b_i` và `\bar{x}=\frac{1}{n}\sum_{i=1}^{n} x_i`
- Ghi chú người nói: Giải thích ký hiệu theo đoạn "Trong đó" của bài giảng. Không chứng minh toán trong tuần này.
- Nguồn: [S01, Module 1.2]

### S15 · K5 · TÍNH TRÊN CẢ MẢNG, KHÔNG VÒNG LẶP
- Thông điệp: Ví dụ 2 — vectorization và broadcasting.
- Chữ trên slide:
  - 2*x nhân từng phần tử với 2
  - + 1 cộng vào từng phần tử
  - Vector (3,) mở rộng theo hàng của ma trận (2, 3)
- Hình: MA — Ví dụ 2 nguyên văn: `x = np.array([1, 2, 3, 4])`, `y = 2*x + 1` → `array([3, 5, 7, 9])`; phần mở rộng `M + np.array([10, 20, 30])` → `[[11, 22, 33], [14, 25, 36]]`
- Ghi chú người nói: Broadcasting chỉ chạy khi các chiều bằng nhau hoặc bằng 1, nếu không báo ValueError (bài giảng ghi chưa có nguồn).
- Nguồn: bài giảng Ví dụ 2

### S16 · K5 · TỔNG HỢP THEO AXIS
- Thông điệp: axis=0 theo cột, axis=1 theo hàng.
- Chữ trên slide:
  - axis=0: cộng theo cột
  - axis=1: cộng theo hàng
  - Không truyền axis: tính trên toàn mảng
- Hình: SO-DO — ma trận 2×2 `[[1, 1], [2, 2]]` với mũi tên dọc cho kết quả `[3, 3]` và mũi tên ngang cho kết quả `[2, 4]` (ví dụ bổ sung cuối mục 4)
- Ghi chú người nói: Đây là chỗ sinh viên hay nhầm; cho cả lớp dự đoán trước khi chạy.
- Nguồn: bài giảng mục 3.5 và ví dụ bổ sung về axis

### S17 · K5 · ĐIỂM THI THỬ CỦA LỚP
- Thông điệp: Ví dụ 3 — gom aggregation, điều kiện, đếm trên một mảng.
- Chữ trên slide:
  - Trung bình: 38,5 / 6 ≈ 6,42
  - Lọc điểm ≥ 5: [7.5, 8.5, 6.0, 9.0]
  - Số đạt: 4, tỉ lệ ≈ 66,7%
- Hình: MA — `scores = np.array([7.5, 4.0, 8.5, 6.0, 9.0, 3.5])`, `scores.mean()`, `mask = scores >= 5`, `scores[mask]`, `(scores >= 5).sum()`
- Ghi chú người nói: True được tính là 1 khi cộng. Ví dụ này là nền của LAB-01.
- Nguồn: bài giảng Ví dụ 3

### S18 · K5 · NHỮNG HIỂU LẦM THƯỜNG GẶP
- Thông điệp: ba hiểu lầm về khái niệm và hai về NumPy.
- Chữ trên slide:
  - AI, ML, DL không ngang hàng
  - ML không cần IoT mới chạy được
  - `*` giữa hai mảng là nhân từng phần tử
- Hình: BANG — 3 hàng đầu của bảng mục 5 (Hiểu lầm | Thực tế), chép nguyên văn, bỏ cột "Cách nhận biết"
- Ghi chú người nói: Hai hàng còn lại (vòng lặp for; lập trình AI không cần ngôn ngữ bậc cao) nói miệng.
- Nguồn: [S01, Module 1.1], [S01, Module 1.2]

### S19 · K5 · TÓM TẮT
- Thông điệp: 4 ý cần nhớ.
- Chữ trên slide:
  - AI học quy luật từ dữ liệu
  - AI ⊃ ML ⊃ DL; Big Data, IoT cấp dữ liệu
  - Colab: notebook trên đám mây, hạn mức thay đổi
  - ndarray: shape, ndim, size, dtype; tính trên cả mảng
- Hình: không
- Ghi chú người nói: Theo mục 6 bài giảng.
- Nguồn: [S01, Module 1.1], [W17]

### S20 · K5 · KIỂM TRA NHANH
- Thông điệp: 3 câu hỏi không chấm điểm.
- Chữ trên slide:
  - 1. Khác biệt cốt lõi khi hình thành quy luật?
  - 2. Sắp xếp AI, ML, DL, Big Data, IoT và giải thích một cặp
  - 3. AI hẹp là gì? Cho một ví dụ
- Hình: không
- Ghi chú người nói: Câu 1–3 mục 7; trả lời trên giấy hoặc giơ tay.
- Nguồn: bài giảng mục 7.

### S21 · K3 · THỰC HÀNH
- Thông điệp: chuyển sang buổi TH.
- Chữ trên slide:
  - Tiêu đề: THỰC HÀNH
  - Phụ đề: Kiểm tra đầu vào Python và LAB-01
- Hình: không
- Ghi chú người nói: Buổi TH 100 phút.
- Nguồn: bài giảng mục 9.

### S22 · K5 · KIỂM TRA ĐẦU VÀO PYTHON
- Thông điệp: 15 phút, không tính điểm.
- Chữ trên slide:
  - 15 phút, không tính điểm
  - Chưa đạt: tự học bổ sung Python theo danh mục
  - Tuần 1–3 không dạy lại cú pháp Python
- Hình: không
- Ghi chú người nói: Theo đề cương tuần 1 và kế hoạch TH phút 10–25.
- Nguồn: bài giảng mục 2 và mục 9.

### S23 · K5 · LAB-01 NUMPY
- Thông điệp: lab bắt buộc về aggregation và boolean indexing.
- Chữ trên slide: lấy mục tiêu và cách nộp từ `curriculum/02-labs/lab-01/README.md` (tối đa 4 dòng), thêm dòng "Nộp notebook .ipynb qua hệ thống của lớp"
- Hình: không
- Ghi chú người nói: Không đưa lời giải lên slide. Nhắc lỗi shape thường gặp.
- Nguồn: lab-01/README.md

### S24 · K6 · CẢM ƠN
- Thông điệp: kết thúc.
- Chữ trên slide: dùng nguyên slide cảm ơn của mẫu.
- Hình: không
- Ghi chú người nói: Nhắc chuẩn bị tuần 2 (Pandas).
- Nguồn: không.
