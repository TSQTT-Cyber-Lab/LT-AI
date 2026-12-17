# Phản biện LEC-03 — lần 2

VERDICT: REVISE
Điểm: chính xác 4/5 · căn chỉnh 3/5 · sư phạm 4/5 · đánh giá 3/5 · hình thức 4/5

Kiểm tra tự động: `verify.py LEC-03` thoát mã 0, không có ✗; 1 cảnh báo (còn 2 đánh dấu `[Cần bổ sung…]`: Ví dụ 2 và Mục 5).

Đối chiếu lần 1 (đã xử lý):
- Blocking 1 (tập dev): ĐÃ XỬ LÝ. Mục 3.3 định nghĩa tập dev, đối chiếu CV, nêu test dùng một lần; mục 6 và sơ đồ mermaid nhất quán.
- Blocking 2 (Câu 7 Bloom 5 gắn CLO2): CHƯA XỬ LÝ ĐÚNG BẢN CHẤT. Nhãn đã hạ xuống Bloom 3 nhưng yêu cầu vẫn là lập luận đánh giá. Xem blocking 1 bên dưới.
- Blocking 3 (câu "Gradient Descent là phần đạo hàm"): ĐÃ XỬ LÝ (mục 3.2 viết lại đúng, khớp S01 Module 1.2).
- Non-blocking 4, 5, 6, 8, 12, 13, 14: ĐÃ XỬ LÝ (quote có ghi "bản dịch", print có nhãn, §3.1.2.1.1 được thêm, bảng còn 3 cột, Câu 6 có nhận xét, đáp án Câu 1–7 đã có, ghi chú Decision Tree đã có).
- Non-blocking 9 (động từ "so sánh", "phân tích lỗi" gắn Bloom 3) và 11 (ví dụ đối lập Precision): CHƯA XỬ LÝ, nêu lại dưới đây.
- Non-blocking 7 (placeholder): vẫn còn, lý do được giữ hợp lệ, xem dưới.

Phạm vi đã đối chiếu lần này (đọc trực tiếp, không dựa vào kết quả lần 1):
- `sources/md/S01-giao-trinh-lap-trinh-ai.md`: dòng 43 (Gradient Descent thuộc giải tích), dòng 53 (Linear Regression, Logistic, SVM, Decision Tree), dòng 58 (train/dev/test, phân tích lỗi), dòng 109 (Chương 1 Câu tự luận 2: 99% train, 62% test), dòng 115 (bài thực hành Chương 1: so sánh Logistic Regression và Decision Tree bằng cross-validation, có phân tích lỗi). Mọi trích dẫn S01 trong bài đều khớp.
- `sources/registry.json`: ghi chú W24 (z-score, fit trên tập train), W25 (student-mat.csv, biến absences/failures/studytime), W26 (§3.4.4.2 accuracy, §3.4.4.6 confusion matrix, §3.4.4.9 precision/recall/F1), W27 (§3.1 k-fold, test giữ lại; §3.1.1 Pipeline), W28 (công thức SGD, eta điều khiển bước), W29 (§1.10 "Requires little data preparation", có ghi chú không khẳng định "không cần scaler"). Số mục trong bài khớp ghi chú registry.
- `curriculum/01-lectures/tuan-02.md`: có StandardScaler và z-score với μ, σ lấy từ tập dùng để fit [W24] (dòng 97, 228). Phụ thuộc Mục 2 của tuần 3 được đáp ứng về nội dung, nhưng LEC-02 đang ở trạng thái blocked (xem câu hỏi 5).
- Kiểm tra số học: Ví dụ 1 (99−62=37). Ví dụ 2: TP=16, FP=8, FN=4, TN=72 (tổng 100, có 20 dương); Accuracy 0,88; Precision 0,667; Recall 0,80; F1 32/44≈0,727 đều đúng. Mục 3.2: w1=0,6; w2=1,08; w3=1,464; hệ số 1−2η=−1,2 với η=1,1 đúng. Câu 3: Accuracy 0,85; Precision 0,667; Recall 0,50; F1 0,571 đúng. Câu 6: w1=3 (η=0,5) và 6,6 (η=1,1) đúng. Câu 7: Precision 0,75; Recall 0,40 đúng (6+2+9+83=100).
- Mã mục 3.6 và đáp án Câu 5: đúng cú pháp, đúng mẫu `make_pipeline(StandardScaler(), ...)` + `cross_val_score`; thứ tự `tn, fp, fn, tp` đúng.
- Kế hoạch lên lớp: 100 phút lý thuyết và 100 phút thực hành cộng đúng; khớp đề cương mục 5 và quiz tuần 3 (A1).
- Cấu trúc theo `templates/lecture.md`: đủ 9 mục, bảng lỗi thường gặp đúng 3 cột, frontmatter khớp `clos` của tuần 3 trong clo.json (CLO1, CLO2).
- Số trích dẫn kiểm tra ngẫu nhiên: 9 (S01 ×4, W24, W25, W26, W27, W28, W29). Không tìm thấy trích dẫn bịa.

## Vấn đề bắt buộc sửa (blocking)

1. **[Mục 1, bullet 6; Mục 7, Câu 7; Đáp án Câu 7] Động từ Bloom vượt trần của CLO2.** CLO2 trong clo.json là Bloom 3 ("Vận dụng"). Bullet 6 của mục 1 gắn "CLO2, Bloom 3" nhưng yêu cầu "so sánh ít nhất 2 thuật toán… chọn chỉ số đánh giá phù hợp và viết ghi chú phân tích lỗi" — đây là Phân tích và Đánh giá (Bloom 4–5). Câu 7 gắn "(CLO2 · Bloom 3)" nhưng đề bài yêu cầu "chọn một trong hai chỉ số làm tiêu chí chính… và nêu lý do ngắn dựa trên chi phí của FP và FN". Đáp án tham khảo Câu 7 (dòng 228) ghi "Chấp nhận lập luận khác nếu sinh viên nêu rõ chi phí và giả định", tức câu trả lời mở, phải đánh giá. Lần 1 đã chỉ ra đúng vấn đề này; lần này chỉ đổi nhãn, không đổi yêu cầu. Ngoài ra "[W26]" được dẫn cho lập luận về chi phí FP/FN, nhưng ghi chú registry W26 không nói về chi phí nghiệp vụ.
   Đề xuất sửa (chọn một):
   (a) Giữ Bloom 3 cho CLO2: Câu 7 chỉ yêu cầu tính Precision và Recall từ ma trận cho sẵn và nêu chỉ số nào cao hơn; bỏ yêu cầu lập luận chi phí. Bullet 6 đổi thành "thực hiện… và báo cáo bảng so sánh F1 kèm mô tả lỗi" (Vận dụng), bỏ "chọn chỉ số phù hợp" và "phân tích lỗi" khỏi mục tiêu đo được.
   (b) Giữ lập luận chi phí, nhưng khi đó Câu 7 phải được gắn Bloom 5 và CLO5 (đánh giá RAG/Agent bằng Evals) hoặc CLO1 kèm ghi chú vượt trần; khi đó phải đưa thêm CLO vào `clos` của tuần 3 hoặc di chuyển câu sang bài khác. Không khuyến nghị vì sẽ vi phạm ràng buộc "CLO của bài ⊆ CLO tuần" của tuần 3.
   Sửa xong cần chạy lại verify.py; mục "Căn chỉnh" và "Đánh giá" phụ thuộc vào việc này.

## Góp ý nên sửa (non-blocking)

2. **[Mục 3.5, dòng 114]** "dạng thứ hai là dạng mà scikit-learn dùng để tránh chia cho 0". Ghi chú registry W26 chỉ xác nhận công thức F1 = 2PR/(P+R) và dạng 2TP/(2TP+FP+FN), không nêu lý do. Đề xuất: bỏ mệnh đề lý do, hoặc kiểm lại trang rồi trích đúng mục.

3. **[Ví dụ 3, dòng 176]** "chọn chỉ số F1 vì nhãn cần phát hiện là lớp hiếm". Chưa có căn cứ về tỷ lệ nhãn của `student-mat.csv` (ghi chú W25 không ghi phân phối lớp). Đề xuất: "giả sử lớp dương ít hơn" hoặc yêu cầu sinh viên đo tỷ lệ nhãn trước khi chọn chỉ số.

4. **[Mục 9, buổi lý thuyết, dòng 249]** "chỉ ra dòng gây rò rỉ trong bản 'sai' do GV đưa". Bài giảng không chứa đoạn mã sai nào; chỉ có mã đúng ở mục 3.6 và Câu 5 của mục 7. Đề xuất: GV chuẩn bị bản sai, hoặc sửa thành "đọc Câu 5 mục 7 và chỉ ra lỗi".

5. **[Mục 9, buổi lý thuyết]** Mật độ nội dung cao: 30–50 phút gồm Gradient Descent, phân chia dữ liệu, overfitting và Ví dụ 1 (20 phút); 70–90 phút gồm CV, rò rỉ, Pipeline và mã (20 phút). Đề xuất: chuyển Ví dụ 1 sang buổi thực hành (bước chẩn đoán có thể làm tay) hoặc ghi rõ phần nào là tuỳ chọn.

6. **[Mục 3.6, dòng 117]** "Giảng viên thường báo cáo trung bình và độ lệch chuẩn…". Câu này mô tả thực hành chung chứ không phải việc của giảng viên; đề xuất: "Thực hành thường báo cáo…" hoặc bỏ chủ ngữ.

7. **[Đầu bài, dòng 14]** Quy ước trích dẫn nêu "[W26]–[W29] đã mở trang gốc", nhưng W24 và W25 cũng đã mở (registry, cùng ngày). Đề xuất: liệt kê đủ W24–W29.

8. **[Mục 5 dòng 197; Ví dụ 2 dòng 173]** Hai placeholder `[Cần bổ sung tài liệu…]` còn lại. Việc giữ placeholder là hợp lệ vì không tự điền nguồn. Đề xuất: nếu tìm được nguồn về Accuracy khi lớp mất cân bằng và quy định ngưỡng đạt của trường thì thay; nếu không, giữ nguyên và ghi vào `course-progress.md`.

9. **[Mục 1, bullet 6]** Đã nêu ở blocking 1; nếu giảng viên chọn phương án (a) thì mục này được giải quyết.

10. **[Mục 3.4 và mục 5, "Dùng tập test để chọn siêu tham số"]** Non-blocking 10 của lần 1 chưa xử lý: trích W27 vẫn chỉ ghi "mục 3.1" mà không có câu trích ngắn. Đề xuất: thêm trích nguyên văn ngắn nếu trang có, hoặc ghi rõ đây là suy luận.

11. **[Mục 3.5, ghi chú chọn chỉ số theo chi phí]** Non-blocking 11 của lần 1 chưa xử lý: chưa có trường hợp ngược lại (FP tốn kém hơn, ví dụ lọc thư rác). Đề xuất: thêm một câu một ví dụ, không bắt buộc.

12. **[Đáp án tham khảo, dòng 216]** Đáp án nằm ngay trong file bài giảng. Nếu file này được phát cho sinh viên thì đáp án bị lộ. Xem câu hỏi 2.

## Câu hỏi cho giảng viên (cần con người quyết)

1. Blocking 1: chọn phương án (a) giữ Bloom 3 cho CLO2 hay phương án (b) giữ lập luận chi phí và chấp nhận gắn thêm CLO khác? Nếu chọn (a), giảng viên có muốn để lập luận chi phí ở bài sau (CLO5 tuần 14) không?
2. Đáp án tham khảo: giảng viên có muốn tách sang tài liệu riêng (không phát cho sinh viên) hay giữ trong bài giảng với ghi chú "chỉ dành cho giảng viên"?
3. Ví dụ 2 còn placeholder về ngưỡng đạt học phần. Có quy định của trường không, hay giữ số liệu giả lập?
4. Mục 2 phụ thuộc tuần 2 (StandardScaler, z-score, μ/σ học trên tập fit). Nội dung này có trong `tuan-02.md` hiện tại, nhưng LEC-02 đang ở trạng thái blocked. Giảng viên có chốt LEC-02 trước khi duyệt LEC-03 không?
5. Ví dụ 1 dùng nguyên số liệu 99%/62% của S01 (Chương 1, Câu tự luận 2). Dùng trong bài giảng là hợp lệ. Khi dùng cho đề A2/A3 cần cải biên số liệu để tránh trùng đề cũ (đề cương yêu cầu số liệu cải biên). Giảng viên có đồng ý không?
6. Mật độ buổi lý thuyết (non-blocking 5): giảng viên có chấp nhận giữ Ví dụ 1 trong lớp, hay chuyển sang thực hành?
