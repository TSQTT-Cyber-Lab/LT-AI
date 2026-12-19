# Đáp án tham khảo — LAB-03: notebook và phần báo cáo

Dành cho giảng viên và giám khảo khi chấm tiêu chí C (2,0 điểm). Không phát cho sinh viên.

**Trạng thái:** chưa có số liệu kỳ vọng. Thư mục môn chưa có `student-mat.csv`, nên chưa chạy được notebook bản đáp án. Các ô số bên dưới là *[Cần bổ sung: kết quả kỳ vọng khi chạy trên student-mat.csv với NGUONG = 10, X bỏ G1, G2, G3]*.

Quy ước đã chốt (người biên soạn, theo uỷ quyền của giảng viên, 19/12/2026): NGUONG = 10 trên thang 0–20 của G3; X không có G1, G2, G3; chẩn đoán overfitting (bước 5, `diagnose_fit`, `tinh_trang`) dùng F1; nhiệm vụ 3 không cộng điểm. Chỉ ghi số vào đây sau khi đã chạy thật, không ghi số ước lượng.

## 1. Kiểm tra quan sát được cho từng bước notebook

| Bước | Dấu hiệu đạt | Cách kiểm tra |
|---|---|---|
| 1 | Đọc bằng `sep=';'`; `y = (G3 < NGUONG)` với NGUONG = 10 (hoặc giá trị khác có ghi rõ) | Đọc ô code và ô ghi chú |
| 2 | `X` không chứa `G1`, `G2`, `G3`; có một câu nêu lý do rò rỉ nhãn | Đọc danh sách cột trong ô code |
| 3 | `train_test_split` có `test_size=0.2`, `stratify=y`, `random_state=42`; in kích thước và tỉ lệ nhãn 1 | Đọc ô code và kết quả in ra |
| 4 | CV chỉ chạy trên `X_train`, `y_train` (không có `X_test`); có trung bình, độ lệch chuẩn và cờ `có_kết_luận` | Đọc lời gọi `compare_models_cv` hoặc `cross_val_score` |
| 5 | In F1 train và F1 test của hai mô hình; có nhận xét overfitting theo chênh lệch F1; khi về nhà gọi `diagnose_fit` với F1 và ghi `gap`, `low` | Đọc kết quả in ra |
| 6 | Bảng 4 chỉ số của `binary_metrics` khớp `sklearn` (cùng `zero_division=0`) đến 4 chữ số thập phân | So sánh hai bộ số trong notebook |
| 7 | Có 5–8 dòng mô tả mẫu sai; có số FP và FN; khi về nhà dùng `error_indices` | Đọc phần mô tả |
| 8 | Có đoạn sai (scaler `fit` trên toàn bộ `X`) và đoạn đúng (`make_pipeline`); có nhận xét | Đọc hai ô code và nhận xét |
| Chung | `Restart & Run All` không lỗi | Chạy lại notebook |

## 2. Gợi ý nội dung cho 5 câu báo cáo

**Câu 1 (CLO1 · Bloom 2).** Mô hình có dấu hiệu overfitting là mô hình có F1 train − F1 test > `gap`. Với Decision Tree không giới hạn độ sâu, F1 train thường bằng hoặc gần 1,0 trong khi F1 test thấp hơn đáng kể. Trên dữ liệu lệch lớp, chênh lệch Accuracy có thể nhỏ hơn `gap` dù chênh lệch F1 vượt `gap`; đây là lý do bài dùng F1 (bộ test tuỳ chọn của nhiệm vụ 3 có minh hoạ: `test_tree_overfitting_visible_with_f1`, không bắt buộc với sinh viên). Cách khắc phục: giới hạn độ phức tạp (ví dụ `max_depth`, `min_samples_leaf`) hoặc điều chuẩn cho Logistic Regression (tham số `C`) [S01, Module 1.3]. Điểm tối đa nếu sinh viên nêu đúng mô hình, đúng số liệu F1 và đúng `gap` đã dùng; dùng Accuracy thay F1 mà kết luận vẫn đúng với số của mình thì trừ không quá một mức.

**Câu 2 (CLO1 · Bloom 2).** Dùng tập test để chọn mô hình làm lộ thông tin của tập test vào quá trình lựa chọn, nên đánh giá trên test không còn khách quan. Bước 4 chỉ dùng `X_train`, `y_train` với CV; bước 6 chỉ đánh giá một lần trên test sau khi đã chọn mô hình [W27, mục 3.1]. Sinh viên phải chỉ đúng bước này.

**Câu 3 (CLO2 · Bloom 3).** Phần (a), với bảng cho sẵn TN = 90, FP = 0, FN = 10, TP = 0 (N = 100): Accuracy = (90 + 0) / 100 = 0,90; Precision = 0 / (0 + 0) → 0 theo quy ước `zero_division=0`; Recall = 0 / (0 + 10) = 0; F1 = 0. Phần (c) chấp nhận câu nêu: Accuracy 0,90 trùng với tỉ lệ nhãn 0 (90 %), trong khi lớp 1 (10 % số mẫu) không được nhận diện mẫu nào, nên Recall và F1 của lớp 1 bằng 0. Phần (b) phụ thuộc kết quả notebook: *[Cần bổ sung: số kỳ vọng Accuracy và F1 của mô hình đã chọn, khi chạy trên student-mat.csv với NGUONG = 10]*. Không chấm điểm phần (b) bằng số ước lượng; chấm theo việc sinh viên ghi đúng số của notebook của mình.

**Câu 4 (CLO2 · Bloom 3).** Nếu `có_kết_luận` là True, chênh lệch CV F1 giữa mô hình tốt nhất và mô hình thứ hai lớn hơn độ lệch chuẩn của mô hình tốt nhất. Nếu False, chưa đủ căn cứ để kết luận. Hướng xử lý hợp lý: báo cáo cả hai mô hình, không chọn bằng tập test, và (ví dụ) lặp lại CV với seed khác hoặc số fold khác để xem chênh lệch có ổn định không. Đây là quy tắc thực hành, không phải kiểm định thống kê (xem docstring của `choose_model`).

**Câu 5 (CLO2 · Bloom 3).** Sinh viên đếm FP và FN từ `error_indices` hoặc từ `confusion_matrix`. Hậu quả nghiệp vụ: FN là bỏ sót sinh viên có nguy cơ nên không được hỗ trợ kịp thời; FP là hỗ trợ nhầm sinh viên không cần thiết, tốn nguồn lực tư vấn. Câu trả lời tốt phải nêu loại lỗi nào nhiều hơn trong notebook của mình và giải thích bằng số liệu.

## 3. Tiêu chí C theo mức (tóm tắt)
Đếm số dòng đạt trong bảng mục 1 (9 dòng, gồm dòng "Chung") và số câu báo cáo có ít nhất một số liệu cụ thể:
- **Giỏi (2,0):** 9/9 dòng; 5/5 câu có số liệu.
- **Khá (1,5):** 7–8/9 dòng; 3–4/5 câu có số liệu.
- **Đạt (1,0):** 5–6/9 dòng; hoặc chỉ 2/5 câu có số liệu; hoặc notebook chỉ chạy sau khi sửa tay; hoặc `X` có `G1`/`G2`.
- **Chưa đạt (0–0,5):** ≤ 4/9 dòng, không nộp, hoặc `G3` nằm trong `X`.
