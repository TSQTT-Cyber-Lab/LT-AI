# Phản biện LEC-03 — lần 3

VERDICT: REVISE
Điểm: chính xác 4/5 · căn chỉnh 3/5 · sư phạm 4/5 · đánh giá 3/5 · hình thức 4/5

Kiểm tra tự động: không chạy được `verify.py LEC-03` trong phiên này (lệnh Bash bị từ chối quyền). Phần kiểm tra dưới đây làm bằng đọc trực tiếp file, Grep trên `sources/md/` và `sources/registry.json`. Cần chạy lại `python scripts/verify.py LEC-03` trong phiên có quyền Bash trước khi đặt `done`.

Đối chiếu lần 2 (từng ý):
- Blocking 1 (Bloom 3 vượt trần CLO2): ĐÃ XỬ LÝ theo phương án (a). Mục 1 bullet 6 (dòng 23) bỏ "chọn chỉ số" và "phân tích lỗi" khỏi mục tiêu, còn "mô tả các mẫu bị dự đoán sai" (Bloom 3). Câu 7 (dòng 214) chỉ tính Precision/Recall và nêu chỉ số cao hơn; đáp án (dòng 228) khớp: 0,75 > 0,40. Mục 6 (dòng 203) và Ví dụ 2 (dòng 173) đã bỏ lập luận chi phí FP/FN.
- Blocking 2 (lần 1, Câu 7 Bloom 5): đã được giải quyết bằng blocking 1 của lần 2 (hạ nhãn và bỏ yêu cầu đánh giá).
- Non-blocking 2 (mệnh đề "dạng thứ hai là dạng sklearn dùng để tránh chia cho 0", dòng 114): CHƯA XỬ LÝ. Ghi chú W26 trong registry chỉ xác nhận công thức, không nêu lý do.
- Non-blocking 3 (Ví dụ 3, dòng 176: "nhãn cần phát hiện là lớp hiếm"): CHƯA XỬ LÝ. Ghi chú W25 không có phân phối lớp của `student-mat.csv`.
- Non-blocking 4 (dòng 249: "chỉ ra dòng gây rò rỉ trong bản 'sai' do GV đưa"): CHƯA XỬ LÝ. Bài giảng không có đoạn mã sai nào.
- Non-blocking 5 (mật độ 30–50 phút, Ví dụ 1): CHƯA XỬ LÝ.
- Non-blocking 6 (dòng 117, "Giảng viên thường báo cáo..."): CHƯA XỬ LÝ.
- Non-blocking 7 (quy ước trích dẫn, dòng 14, chỉ liệt kê W26–W29): CHƯA XỬ LÝ. W24 và W25 cũng đã mở ngày 2026-12-17 (registry).
- Non-blocking 8 (placeholder `[Cần bổ sung…]`): giữ có chủ đích, chấp nhận được.
- Non-blocking 9 (động từ Bloom của Mục 1 bullet 6): ĐÃ XỬ LÝ cùng blocking 1.
- Non-blocking 10 (dòng 194, "Dùng tập test để chọn siêu tham số" chỉ ghi "mục 3.1" không trích): CHƯA XỬ LÝ.
- Non-blocking 11 (chưa có ví dụ FP tốn kém hơn): CHƯA XỬ LÝ. Chỉ là góp ý tùy chọn.
- Non-blocking 12 (đáp án tham khảo nằm trong file bài giảng, dòng 216–228): CHƯA XỬ LÝ. Xem câu hỏi 2.

Phạm vi đã đối chiếu lần này:
- `sources/md/S01-giao-trinh-lap-trinh-ai.md`: dòng 43 (Gradient Descent thuộc giải tích), dòng 53 (Linear, Logistic, SVM, Decision Tree), dòng 58 (train/dev/test, phân tích lỗi), dòng 109 (Chương 1, Câu 2: 99% train, 62% test), dòng 115 (bài thực hành Chương 1: Logistic Regression và Decision Tree, cross-validation). Các trích dẫn S01 trong bài khớp nội dung.
- `sources/registry.json`: W24 (z-score, fit trên tập train), W25 (student-mat.csv; studytime, failures, absences), W26 (§3.4.4.2, §3.4.4.6, §3.4.4.9), W27 (§3.1, §3.1.1), W28 (công thức cập nhật, η điều khiển bước), W29 (§1.10). Số mục trong bài khớp ghi chú registry.
- `curriculum/00-syllabus/clo.json`: CLO1 là Hiểu (bloom_level 2); CLO2 là Vận dụng (bloom_level 3). Tuần 3 có clos [CLO1, CLO2], khớp frontmatter của bài.
- Kiểm tra số học, đã đối chiếu lại: Ví dụ 2 (Accuracy 0,88; Precision 0,667; Recall 0,80; F1 ≈ 0,727); mục 3.2 (w1=0,6; w2=1,08; w3=1,464; 1−2η=−1,2 với η=1,1); Câu 3 (0,85; 0,667; 0,50; 0,571); Câu 6 (w1=3 và 6,6); Câu 7 (0,75; 0,40). Tất cả đúng.
- Mã mục 3.6 và đáp án Câu 5: đúng `make_pipeline(StandardScaler(), ...)`, `cross_val_score`, thứ tự `tn, fp, fn, tp`.
- Kế hoạch lên lớp: 100 phút lý thuyết và 100 phút thực hành cộng đúng; quiz tuần 3 khớp A1 (đề cương `assessments.A1`).
- Trích dẫn ngẫu nhiên: 9 mã (S01 ×4, W24, W25, W26, W27, W28, W29 trong frontmatter và bài). Không thấy trích dẫn bịa.

## Vấn đề bắt buộc sửa (blocking)

1. **[Mục 7, Câu 6, dòng 213; Đáp án Câu 6, dòng 227; Kế hoạch lên lớp, buổi lý thuyết 30–50 phút, dòng 247] Bloom vượt trần của CLO1.** Câu 6 gắn "(CLO1 · Bloom 3)", còn kế hoạch lên lớp gắn hoạt động "Tính tay 2 bước cập nhật" với CLO1. Trong `clo.json` (dòng 5), CLO1 là Hiểu, bloom_level 2. Đề bài yêu cầu tính w1 theo công thức (Vận dụng, Bloom 3) rồi nhận xét tốc độ học. Đây là lệch căn chỉnh giữa mức Bloom đã công bố và mức câu hỏi, cùng loại với blocking 1 của lần 2 nhưng ở CLO1.
   Đề xuất sửa (chọn một, giảng viên quyết nếu cần):
   (a) Hạ Câu 6 xuống Bloom 2: cho sẵn w1 với η=0,5 và η=1,1 (3 và 6,6), yêu cầu giải thích vì sao η=1,1 làm w vượt nghiệm, dựa trên mục 3.2. Đồng bộ đáp án và hoạt động "Tính tay" trong kế hoạch lên lớp (ghi rõ là thao tác minh họa do giảng viên làm, không phải đánh giá Bloom 3).
   (b) Giữ phép tính và gắn Bloom 3, nhưng khi đó CLO của câu phải là CLO có Bloom ≥ 3 và thuộc tuần 3 (hiện chỉ có CLO2). Cách này khó hợp lý vì nội dung thuộc CLO1 (quy trình ML, tối ưu).
   (c) Giảng viên nâng CLO1 lên Bloom 3 trong `clo.json`. Đây là thay đổi đề cương, cần giảng viên chốt ở cổng duyệt SYL-01, không được maker tự sửa.
   Sau khi sửa, chạy lại verify.py và cập nhật bảng Bloom của Mục 1.

## Góp ý nên sửa (non-blocking)

2. **[Mục 3.5, dòng 114]** "dạng thứ hai là dạng mà scikit-learn dùng để tránh chia cho 0" chưa có căn cứ trong ghi chú W26. Đề xuất: bỏ mệnh đề lý do, hoặc kiểm lại trang rồi trích đúng mục.
3. **[Ví dụ 3, dòng 176]** "chọn chỉ số F1 vì nhãn cần phát hiện là lớp hiếm": chưa có căn cứ về tỷ lệ nhãn của `student-mat.csv`. Đề xuất: viết "giả sử lớp dương ít hơn", hoặc yêu cầu sinh viên đo tỷ lệ nhãn trước khi chọn chỉ số.
4. **[Mục 9, buổi lý thuyết, dòng 249]** "chỉ ra dòng gây rò rỉ trong bản 'sai' do GV đưa": bài không có bản mã sai. Đề xuất: giảng viên chuẩn bị bản sai, hoặc sửa thành "đọc đoạn mã Câu 5 mục 7 và chỉ ra lỗi".
5. **[Mục 9, buổi lý thuyết]** Mật độ 30–50 phút (Gradient Descent, phân chia dữ liệu, overfitting, Ví dụ 1 trong 20 phút) và 70–90 phút (CV, rò rỉ, Pipeline, mã trong 20 phút). Đề xuất: chuyển Ví dụ 1 sang buổi thực hành, hoặc ghi rõ phần tuỳ chọn.
6. **[Mục 3.6, dòng 117]** "Giảng viên thường báo cáo trung bình và độ lệch chuẩn": đây là thực hành chung, không phải việc của giảng viên. Đề xuất: "Thực hành thường báo cáo…".
7. **[Đầu bài, dòng 14]** Quy ước trích dẫn ghi "[W26]–[W29] đã mở trang gốc", trong khi W24 và W25 cũng đã mở cùng ngày (registry). Đề xuất: liệt kê đủ W24–W29.
8. **[Mục 5 dòng 197; Ví dụ 2 dòng 173]** Hai placeholder `[Cần bổ sung tài liệu…]` còn lại. Giữ là hợp lệ. Ghi vào `course-progress.md` để theo dõi.
9. **[Mục 3.4, dòng 82 và bảng lỗi thường gặp, dòng 194]** Trích W27 vẫn chỉ ghi "mục 3.1" cho khẳng định "không chọn theo tập test". Đề xuất: trích nguyên văn ngắn nếu trang có, hoặc ghi "đây là suy luận từ W27 mục 3.1".
10. **[Mục 3.5, ghi chú chọn chỉ số theo chi phí]** Chưa có ví dụ ngược lại (FP tốn kém hơn, ví dụ lọc thư rác). Tùy chọn, không bắt buộc.
11. **[Đáp án tham khảo, dòng 216–228]** Đáp án nằm trong file bài giảng. Nếu file được phát cho sinh viên thì lộ đáp án của Câu 6 và Câu 7 của quiz. Xem câu hỏi 2.

## Câu hỏi cho giảng viên (cần con người quyết)

1. Blocking 1: chọn (a) hạ Câu 6 xuống Bloom 2, (b) giữ Bloom 3 và đổi CLO, hay (c) nâng CLO1 lên Bloom 3 trong `clo.json`? Phương án (c) là thay đổi đề cương, cần chốt ở cổng duyệt SYL-01.
2. Đáp án tham khảo (dòng 216–228): giảng viên muốn tách sang tài liệu riêng không phát cho sinh viên, hay giữ trong bài với ghi chú "chỉ dành cho giảng viên"?
3. Ví dụ 2 còn placeholder về ngưỡng đạt học phần. Có quy định của trường không, hay giữ số liệu giả lập?
4. Mục 2 phụ thuộc tuần 2 (StandardScaler, z-score, μ/σ học trên tập fit). Nội dung này có trong `tuan-02.md`, nhưng LEC-02 đang ở trạng thái blocked. Giảng viên có chốt LEC-02 trước khi duyệt LEC-03 không?
5. Ví dụ 1 dùng nguyên số liệu 99%/62% của S01 (Chương 1, Câu 2, dòng 109). Đề cương yêu cầu cải biên số liệu cho A2/A3 để tránh trùng đề cũ. Với bài giảng thì dùng nguyên số liệu có chấp nhận được không?
6. Mật độ buổi lý thuyết (non-blocking 5): giữ Ví dụ 1 trong lớp, hay chuyển sang thực hành?
7. Backlog ghi `attempts: 3` (đã đạt giới hạn 3 lần thử theo CLAUDE.md §2). Nếu lần này REVISE, hạng mục có chuyển sang blocked không, hay giảng viên cho thêm một lượt?

## Phản hồi của tác giả

(Chưa có. Tác giả cập nhật mục này sau khi xử lý blocking.)
