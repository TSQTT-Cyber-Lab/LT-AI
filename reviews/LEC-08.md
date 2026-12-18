# Phản biện LEC-08 — lần 1
VERDICT: PASS
Điểm: chính xác 5/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi kiểm tra: `curriculum/01-lectures/tuan-08.md` (458 dòng); `curriculum/00-syllabus/clo.json` (CLO1–CLO3, tuần 8, `assessments.A2`); `curriculum/00-syllabus/de-cuong-chi-tiet.md` (mục 5 dòng tuần 8, mục 7.1–7.3, mục 9); `templates/lecture.md`; bài giảng tuần 1–7 (đối chiếu các tham chiếu chéo: Tuần 3 mục 3.4 và Ví dụ 1–3, Tuần 4 mục 3.4, Tuần 6 Ví dụ 2–3 và giao diện `mock_llm(prompt: str) -> str`, `llm=mock_llm`, Tuần 7 mục 3.3, 3.6, Ví dụ 1 bước 8, câu 3–4); `sources/registry.json` (S01, W24–W64 được trích); `sources/md/S01-giao-trinh-lap-trinh-ai.md` (dòng 50–56, 111–115, 147–154, 225–234).

Nguồn mở trang gốc bằng WebFetch ngày 2026-12-18: W64, W27, W24, W57, W58 (5 nguồn). W63: trang GitHub và bản raw không đọc được (giới hạn tần suất / robots), nên đối chiếu trên gói `transformers` 5.27.1 cài trên máy, cùng phiên bản (`generation/utils.py` dòng 1507 `RepetitionPenaltyLogitsProcessor` nằm ngoài, trước khối `if generation_config.do_sample:` dòng 1632; trong khối: Temperature dòng 1648 → TopK 1653 → TopP 1657). W52, W40 dựa trên kết quả kiểm của LEC-06/LEC-05/LEC-07 và nội dung khớp.

Kiểm tính toán: chạy lại bằng Python 3.13.18, NumPy 2.5.3, pandas 3.0.5, scikit-learn 1.10.0, Pydantic 2.13.5. Trích và chạy nguyên văn các khối mã của Ví dụ 2, 3, 4, 5: đầu ra khớp từng ký tự với khối "Kết quả chạy". Tính độc lập: Ví dụ 1 Δ = [0,02; 0,02; 0,03; 0,17; 0,29]; Ví dụ 2 32/16/14/7/784; Ví dụ 3 μ = 6, σ = 2,8284, z = 2,8284 và μ = 7,3333, σ = 3,9441, z = 1,6903; Ví dụ 5 softmax gốc, logits sau penalty, phân phối T = 0,5, tổng e^z' = 31,237, tích luỹ giảm dần 0,4310 → 0,7528 → 0,8963 → 0,9833 và tăng dần 0,0167 → 0,1037, phân phối sau top-p; đáp án câu 2 (Δ = 0,14; 0,27), câu 3 (0,96 / 0,625 / 0,50 / 0,5556; mô hình không gắn cờ 0,95), câu 5 (64/32/16/8, `in_features` = 512), câu 8a (thông báo "Illegal trailing comma before end of object: line 1 column 16 (char 15)" đúng với Python 3.13). Tất cả đúng.

`python scripts/verify.py LEC-08`: PASS, 0 lỗi, 1 cảnh báo (còn 2 đánh dấu `[Cần bổ sung…]`, xem N7).

Đối chiếu trích dẫn (ngẫu nhiên, 9 trích dẫn):
1. [W64] (dòng 78, 182, 184): nguyên văn trang "If the training score and the validation score are both low, the estimator will be underfitting. If the training score is high and the validation score is low, the estimator is overfitting … A low training score and a high validation score is usually not possible" và "if we optimize the hyperparameters based on a validation score the validation score is biased … compute the score on another test set"; ví dụ `validation_curve(..., param_name="C", ...)`: khớp. Số mục: cả hai đoạn nằm ở 3.5.1, xem N2.
2. [W27, mục 3.1.1] (dòng 79, 210): "preprocessing (such as standardization …) … should be learnt from a training set and applied to held-out data"; "A Pipeline makes it easier … providing this behavior under cross-validation": khớp.
3. [W24] (dòng 202): "biased estimator for the standard deviation, equivalent to `numpy.std(x, ddof=0)`": khớp.
4. [W58] (dòng 115, 117, 334, 336): `torch.where(score < 0, score * self.penalty, score / self.penalty)`; top-p sắp `descending=False`, loại `cumulative_probs <= (1 - self.top_p)`: khớp.
5. [W57] (dòng 105, 349): "for decoder-only models like most LLMs, the considered tokens include the prompt by default"; "1.0 means no penalty": khớp.
6. [W63] (dòng 108, 117, 335): thứ tự penalty → (chỉ khi `do_sample`) temperature → top-k → top-p: khớp mã 5.27.1.
7. [S01, Module 1.3] (dòng 78, 182): "Cân bằng độ phức tạp mô hình: Nhận diện … Overfitting, … Underfitting và áp dụng … Regularization": khớp.
8. [S01, Chương 1, Bài thực hành] (dòng 160): "Tệp Jupyter Notebook (.ipynb) chạy thông suốt từ đầu đến cuối": khớp.
9. [S01, Chương 2, Module 2.3] (dòng 75, 349, 396): 4 thành phần Goal – Context/Role – Input Data – Output; Prompt Chaining kèm feedback loop: khớp.

Không phát hiện khẳng định chuyên môn sai hay bịa. Các suy luận không có nguồn trực tiếp đều được đánh dấu "(suy luận …)" hoặc "quy tắc thực hành", số liệu minh hoạ ghi "giả lập".

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
1. [Dòng 62, mục 3.1] "theo đề cương mục 7.3, phần CNN bằng PyTorch không nằm trong A2 vì máy thi chỉ cần các thư viện chạy ngoại tuyến". Mục 7.3 chỉ mô tả Phần 2 gồm "pipeline làm sạch, đặc trưng, so sánh 2 thuật toán bằng cross-validation", không viết rằng CNN bị loại; lý do "chạy ngoại tuyến" cũng không giải thích được (PyTorch chạy ngoại tuyến được). Thêm nữa `clo.json → assessments.A2.components` đặt tên Phần 2 là "Pipeline ML/DL (CLO2)". Đề xuất viết lại: "Mô tả Phần 2 ở đề cương mục 7.3 chỉ gồm pipeline ML có cross-validation, không có cài đặt CNN bằng PyTorch; CNN đã được đánh giá qua lab tuần 4 (A1, mục 7.2)", bỏ vế "vì máy thi…", và để giảng viên chốt (xem câu hỏi 1).
2. [Dòng 78, 89, 359, 370, 391] `[W64, mục 3.5]` cho quy tắc under/overfitting: đoạn nguyên văn nằm ở mục 3.5.1 (Validation curve). [Dòng 91] `[W27, mục 3.1]` cho "trung bình và độ lệch chuẩn": mục 3.1 chỉ nói "average"; câu "The mean score and the standard deviation" nằm ở 3.1.1. Nên ghi đúng mục con.
3. [Dòng 23] Mục tiêu "Nắm quy định, cấu trúc điểm…" dùng động từ không đo được và không có mức Bloom, trái template (`(động từ Bloom) … — CLO, Bloom n`). Đề xuất: "Trình bày được cấu trúc điểm, quy định và môi trường của A2 — CLO1–CLO3, Bloom 1 (thông tin tổ chức)".
4. [Dòng 380] Câu 3 gắn "CLO1 · Bloom 3", vượt mức Bloom 2 công bố của CLO1 trong `clo.json`. Đổi thành Bloom 2 (yêu cầu chính là diễn giải chỉ số để nhận diện) hoặc gắn thêm CLO2 nếu muốn giữ Bloom 3.
5. [Dòng 379] Câu 2 viết "Logistic Regression có điều chuẩn với hệ số α". Trong scikit-learn, `LogisticRegression` dùng `C` (nghịch đảo cường độ điều chuẩn), còn α là tham số của `SGDClassifier` [W28]. Sinh viên đã học `LogisticRegression(C=…)` có thể hiểu ngược chiều. Nên ghi rõ `SGDClassifier(loss="log_loss", alpha=…)` hoặc thêm một câu chú thích C ~ 1/α.
6. [Dòng 440, kế hoạch LT] Ví dụ 5 có 4 ý (a–d), gồm tính top-p hai cách, trong 12 phút là chặt; cả buổi ôn dồn 5 ví dụ và chữa quiz trong 100 phút. Đề xuất giao ý (d) Ví dụ 5 hoặc phần (b) Ví dụ 2 cho sinh viên tự đọc trước buổi.
7. [Dòng 146, 148] Còn 2 đánh dấu `[Cần bổ sung tài liệu: …]` (quy chế thi của trường; cấu hình phòng máy, quy trình ngắt mạng). Đánh dấu đúng nguyên tắc, chỉ cần giảng viên bổ sung khi có văn bản; verify.py chỉ cảnh báo.
8. [Dòng 57–59, sơ đồ Mermaid] ID nút `A1`, `A2`, `A3` dùng cho "A2 Phần 1/2/3" dễ nhầm với tên thành phần đánh giá A1/A2/A3 khi bảo trì mã (hiển thị vẫn đúng). Nên đổi ID thành `P1`, `P2`, `P3`.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Phần 2 của A2 có bao gồm nội dung CNN (ví dụ tính kích thước tensor, đọc đường cong huấn luyện) hay chỉ pipeline ML? `clo.json` ghi "Pipeline ML/DL", đề cương mục 7.3 chỉ mô tả pipeline ML. Câu trả lời quyết định câu chữ ở mục 3.1 và danh sách thư viện cài trên máy thi (có cần PyTorch không).
2. Các quy định phòng thi "đề xuất bổ sung" ở mục 3.6 (không mang điện thoại/đồng hồ thông minh, không dùng USB, có được mở tài liệu giấy hay không) và quy trình phát/nộp bài, nộp qua kênh nào: giảng viên chốt và công bố trước ít nhất một tuần.
3. Quy ước 1 giờ = 1 tiết 50 phút (đề cương, điểm cần xác nhận số 1) vẫn là giả định; nếu tiết của trường dài khác, cần điều chỉnh tổng thời gian A2 (90 + 10 phút).
