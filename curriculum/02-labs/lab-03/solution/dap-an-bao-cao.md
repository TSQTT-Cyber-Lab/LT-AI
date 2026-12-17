# Đáp án tham khảo — LAB-03: notebook và phần báo cáo

Dành cho giảng viên và giám khảo khi chấm tiêu chí C (2,0 điểm). Không phát cho sinh viên.

**Trạng thái:** chưa có số liệu kỳ vọng. Thư mục môn chưa có `student-mat.csv`, nên chưa chạy được notebook bản đáp án. Các ô số bên dưới là *[Cần bổ sung: kết quả kỳ vọng khi chạy trên student-mat.csv, sau khi giảng viên chốt NGUONG]*. Chỉ ghi số vào đây sau khi đã chạy thật, không ghi số ước lượng.

## 1. Kiểm tra quan sát được cho từng bước notebook

| Bước | Dấu hiệu đạt | Cách kiểm tra |
|---|---|---|
| 1 | Đọc bằng `sep=';'`; `y = (G3 < NGUONG)`; ghi giá trị NGUONG đã dùng | Đọc ô code và ô ghi chú |
| 2 | `X` không chứa cột `G3`; có ghi lý do rò rỉ nhãn; có ghi lựa chọn `G1`, `G2` | Đọc danh sách cột trong ô code |
| 3 | `train_test_split` có `test_size=0.2`, `stratify=y`, `random_state=42`; in kích thước và tỉ lệ nhãn 1 | Đọc ô code và kết quả in ra |
| 4 | CV chỉ chạy trên `X_train`, `y_train` (không có `X_test`); có trung bình, độ lệch chuẩn và cờ `có_kết_luận` | Đọc lời gọi `compare_models_cv` hoặc `cross_val_score` |
| 5 | In điểm train và test; có nhận xét overfitting; khi về nhà có ghi `gap`, `low` | Đọc kết quả in ra |
| 6 | Bảng 4 chỉ số của `binary_metrics` khớp `sklearn` (cùng `zero_division=0`) đến 4 chữ số thập phân | So sánh hai bộ số trong notebook |
| 7 | Có 5–8 dòng mô tả mẫu sai; có số FP và FN; khi về nhà dùng `error_indices` | Đọc phần mô tả |
| 8 | Có đoạn sai (scaler `fit` trên toàn bộ `X`) và đoạn đúng (`make_pipeline`); có nhận xét | Đọc hai ô code và nhận xét |
| Chung | `Restart & Run All` không lỗi | Chạy lại notebook |

## 2. Gợi ý nội dung cho 5 câu báo cáo

**Câu 1 (CLO1 · Bloom 2).** Mô hình có dấu hiệu overfitting là mô hình có `train - test > gap`. Với Decision Tree không giới hạn độ sâu, điểm train thường gần 1,0 trong khi điểm test thấp hơn đáng kể (tính chất này cũng được kiểm tra bằng `test_unrestricted_tree_fits_training_data`). Cách khắc phục: giới hạn độ phức tạp (ví dụ `max_depth`, `min_samples_leaf`) hoặc điều chuẩn cho Logistic Regression (tham số `C`) [S01, Module 1.3][W28]. Điểm tối đa nếu sinh viên nêu đúng mô hình, đúng số liệu và đúng `gap` đã dùng.

**Câu 2 (CLO1 · Bloom 2).** Dùng tập test để chọn mô hình làm lộ thông tin của tập test vào quá trình lựa chọn, nên đánh giá trên test không còn khách quan. Bước 4 chỉ dùng `X_train`, `y_train` với CV; bước 6 chỉ đánh giá một lần trên test sau khi đã chọn mô hình [W27, mục 3.1]. Sinh viên phải chỉ đúng bước này.

**Câu 3 (CLO2 · Bloom 3).** Phần (a), với bảng cho sẵn TN = 90, FP = 0, FN = 10, TP = 0 (N = 100): Accuracy = (90 + 0) / 100 = 0,90; Precision = 0 / (0 + 0) → 0 theo quy ước `zero_division=0`; Recall = 0 / (0 + 10) = 0; F1 = 0. Phần (c) chấp nhận câu nêu: Accuracy 0,90 trùng với tỉ lệ nhãn 0 (90 %), trong khi lớp 1 (10 % số mẫu) không được nhận diện mẫu nào, nên Recall và F1 của lớp 1 bằng 0. Phần (b) phụ thuộc kết quả notebook: *[Cần bổ sung: số kỳ vọng Accuracy và F1 của mô hình đã chọn, sau khi chạy trên student-mat.csv và chốt NGUONG]*. Không chấm điểm phần (b) bằng số ước lượng; chấm theo việc sinh viên ghi đúng số của notebook của mình.

**Câu 4 (CLO2 · Bloom 3).** Nếu `có_kết_luận` là True, chênh lệch CV F1 giữa mô hình tốt nhất và mô hình thứ hai lớn hơn độ lệch chuẩn của mô hình tốt nhất. Nếu False, chưa đủ căn cứ để kết luận. Hướng xử lý hợp lý: báo cáo cả hai mô hình, không chọn bằng tập test, và (ví dụ) lặp lại CV với seed khác hoặc số fold khác để xem chênh lệch có ổn định không. Đây là quy tắc thực hành, không phải kiểm định thống kê (xem docstring của `choose_model`).

**Câu 5 (CLO2 · Bloom 3).** Sinh viên đếm FP và FN từ `error_indices` hoặc từ `confusion_matrix`. Hậu quả nghiệp vụ: FN là bỏ sót sinh viên có nguy cơ nên không được hỗ trợ kịp thời; FP là hỗ trợ nhầm sinh viên không cần thiết, tốn nguồn lực tư vấn. Câu trả lời tốt phải nêu loại lỗi nào nhiều hơn trong notebook của mình và giải thích bằng số liệu.

## 3. Tiêu chí C theo mức (tóm tắt)
- **Giỏi (2,0):** đạt đủ mục 1 ở mọi bước; cả 5 câu báo cáo đều có số liệu và nguồn đúng.
- **Khá (1,5):** đạt mục 1 ở mọi bước; 1–2 câu báo cáo thiếu số liệu hoặc thiếu nguồn.
- **Đạt (1,0):** thiếu bước 7 hoặc 8, hoặc chỉ 2–3 câu báo cáo, hoặc notebook chỉ chạy sau khi sửa tay.
- **Chưa đạt (0–0,5):** không chạy được, không nộp, hoặc `G3` nằm trong `X`.
