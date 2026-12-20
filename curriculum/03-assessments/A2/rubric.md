# Rubric chấm A2 — Giữa kỳ (AI401), dùng chung cho Mã đề A và B

Rubric phân tích theo câu (C1–C9), mỗi tiêu chí 4 mức **Giỏi / Khá / Đạt / Chưa đạt**, mô tả hành vi quan sát được trong notebook nộp. Điểm của mức là điểm tối đa của mức đó; giảng viên chọn mức trước, rồi đối chiếu ý chi tiết trong `dap-an.md` để cho điểm trong khoảng của mức. Tổng 10 điểm (Phần 1: 3,0 · Phần 2: 4,0 · Phần 3: 3,0), quy đổi vào điểm học phần × 30% (đề cương mục 7.1).

Khung tiêu chí của Phần 2 bám bảng tiêu chí bài thực hành Chương 1 của giáo trình (tiền xử lý; feature engineering; huấn luyện và đánh giá có CV, chọn đúng chỉ số) [S01, Chương 1, Bài thực hành]; của Phần 3 bám tiêu chí "thiết kế prompt chain" và "JSON hợp lệ 100%" của bài thực hành Chương 2 và "thực nghiệm decoding" của bài thực hành Chương 3 [S01, Chương 2, Bài thực hành][S01, Chương 3, Bài thực hành].

## 1. Quy tắc chung
- **Chạy lại trước khi chấm:** giảng viên chạy `python giang-vien/chay_notebook.py <A2_MSSV.ipynb> phat-cho-sinh-vien/ma-de-X --cho-phep-loi`. Ô mã lỗi khi chạy lại (hoặc kết quả trong notebook không tái lập được) → các ý dựa vào ô đó tối đa mức **Đạt**, dù kết quả lưu sẵn trong tệp có vẻ đúng. Lý do: giáo trình yêu cầu notebook "chạy thông suốt từ đầu đến cuối" [S01, Chương 1, Bài thực hành].
- **Đúng mã đề:** làm theo dữ liệu của mã đề khác → câu đó 0 điểm, lập biên bản (dấu hiệu trao đổi bài).
- **Lỗi dây chuyền** không trừ hai lần (xem `dap-an.md` mục 0).
- **Trợ lý AI/mạng:** máy thi ngoại tuyến; phát hiện dùng công cụ ngoài quy định thì xử lý theo quy chế thi [Cần bổ sung tài liệu: quy chế thi, kiểm tra và xử lý vi phạm của trường].
- **Làm tròn** điểm từng câu đến 0,05; điểm bài đến [Cần bổ sung tài liệu: quy chế làm tròn điểm của trường] (tạm thời giữ 2 chữ số thập phân).

## 2. Phần 1 — CLO1, Bloom 2 (3,0 điểm)

| Câu (điểm) | Giỏi | Khá | Đạt | Chưa đạt |
|---|---|---|---|---|
| **C1** (1,0) | 1,0: Đúng cả 3 kết luận; mỗi kết luận dẫn ≥ 2 số đúng; chỉ ra được mô hình underfitting và mô hình phù hợp có Δ gần nhau, phân biệt bằng mức F1 | 0,8: Đúng 3 kết luận, có số liệu nhưng chỉ dùng một tiêu chí (chỉ Δ hoặc chỉ mức điểm) hoặc thiếu số ở 1 mô hình | 0,5: Đúng 2/3 kết luận có số liệu; hoặc đúng 3 nhưng không dẫn số | 0–0,2: Đúng ≤ 1 kết luận, hoặc gọi mô hình underfitting là "phù hợp" vì Accuracy train ≈ test |
| **C2** (1,0) | 1,0: Lập luận đủ: tỉ lệ lớp 80/20, M0 đạt 0,80 với Recall 0, mô hình underfitting Recall ≈ 0,08, F1 ≈ 0,13–0,14; chọn F1/Recall lớp 1 và giải thích vì lệch lớp | 0,75: Đủ ý chính, thiếu một số liệu hoặc lý do chọn chỉ số còn chung chung | 0,5: Nêu được "dữ liệu lệch lớp nên Accuracy không tin được" nhưng không dùng số liệu Recall/F1; hoặc chỉ đúng (b) | 0–0,2: Cho rằng Accuracy 0,80 là tốt, hoặc chọn Accuracy làm chỉ số chính |
| **C3** (1,0) | 1,0: Hai nguyên nhân gắn đúng cấu hình (`alpha` quá lớn/điều chuẩn mạnh; cây không giới hạn độ sâu) và hai biện pháp cụ thể (giảm `alpha`/tăng `C`; `max_depth`, `min_samples_leaf`, tỉa cây), có nhắc chọn bằng CV | 0,75: Đủ hai mô hình, một biện pháp còn chung chung hoặc thiếu ý chọn bằng CV | 0,5: Đúng một mô hình; hoặc nêu biện pháp ngược chiều cho một mô hình (ví dụ tăng `alpha` cho mô hình underfitting) | 0–0,2: Biện pháp không gắn cấu hình, hoặc đề xuất chọn cấu hình bằng tập test |

## 3. Phần 2 — CLO2, Bloom 3 (4,0 điểm)

| Câu (điểm) | Giỏi | Khá | Đạt | Chưa đạt |
|---|---|---|---|---|
| **C4** (1,0) | 1,0: Đếm khuyết đúng; đổi đúng các giá trị không hợp lệ theo từ điển (đúng số ô); chia 80/20 có `stratify`, `random_state=SEED`; trung vị tính trên train áp cho cả hai tập (hoặc `SimpleImputer` trong Pipeline); in đủ kết quả | 0,75: Quy trình đúng, thiếu in một kết quả hoặc bỏ sót một cột không hợp lệ | 0,5: Điền khuyết nhưng tính trung vị trên toàn bộ dữ liệu (rò rỉ), hoặc không đổi giá trị không hợp lệ, hoặc chia không `stratify` | 0–0,2: Không xử lý khuyết (mô hình lỗi khi chạy), hoặc xoá dòng tuỳ tiện không giải thích, không chia train/test |
| **C5** (0,75) | 0,75: Hai đặc trưng đúng, áp cho cả hai tập, không chia cho 0; bỏ cột chuỗi; lý do nghiệp vụ hợp lý cho từng đặc trưng | 0,55: Đặc trưng đúng, lý do sơ sài hoặc chỉ cho một đặc trưng | 0,35: Một đặc trưng đúng; hoặc tạo đủ nhưng mẫu số không được bảo vệ khi chia (chia trực tiếp, xác định bằng **đọc mã** ở cả hai mã đề, dù số liệu in ra có `inf`/`NaN` hay không); hoặc chỉ áp cho tập train | 0–0,15: Không tạo đặc trưng, hoặc đặc trưng dùng cột nhãn (rò rỉ nhãn) |
| **C6** (1,25) | 1,25: Scaler nằm trong Pipeline với Logistic Regression; `StratifiedKFold` đúng tham số; CV chỉ trên train; in đủ 4 chỉ số trung bình ± sd cho hai mô hình (sd tính ddof = 0 như đề hoặc ddof = 1 đều được); số liệu trong khoảng chấp nhận | 1,0: Đúng quy trình, thiếu một chỉ số hoặc thiếu sd | 0,6: CV chạy được nhưng scaler fit trước CV (rò rỉ giữa fold), hoặc không đúng `cv` đã quy định, hoặc chỉ in một chỉ số | 0–0,3: CV trên toàn bộ dữ liệu có cả tập test, hoặc chỉ so sánh bằng điểm train/test một lần, hoặc chỉ một mô hình |
| **C7** (1,0) | 1,0: Chọn F1 lớp 1 với lý do từ tỉ lệ lớp và chi phí nghiệp vụ; áp đúng quy tắc chênh lệch so với sd; huấn luyện lại trên toàn bộ train, đánh giá một lần trên test, in ma trận nhầm lẫn + 4 chỉ số; câu so sánh test–CV hợp lý | 0,75: Đủ các bước, lý do chọn chỉ số hoặc câu so sánh còn chung chung | 0,5: Chọn chỉ số hợp lý nhưng không áp quy tắc sd, hoặc không in ma trận nhầm lẫn; hoặc chọn Recall/Precision thiếu lý do | 0–0,2: Chọn bằng Accuracy, hoặc dùng tập test để chọn mô hình/chỉnh tham số |

## 4. Phần 3 — CLO3, Bloom 3 (3,0 điểm)

| Câu (điểm) | Giỏi | Khá | Đạt | Chưa đạt |
|---|---|---|---|---|
| **C8** (1,75) | 1,75: Hai prompt đủ 4 thành phần, đúng dòng đánh dấu và thẻ, bước 2 nhận ghi chú của bước 1; `kiem_tra` đúng ba tầng (đạt ≥ 9/10 chuỗi của `kiem_tra_an.py`); vòng phản hồi có `LOI_TRUOC:`, tối đa 3 lần, chuyển người khi hết lượt (đạt 3/3 dữ liệu ẩn); bảng kết quả đúng (4/5 hợp lệ, 15 lần gọi); giải thích đúng tầng lỗi và vì sao #5 không sửa được | 1,4: Chuỗi chạy đúng trên dữ liệu của đề; một thiếu sót nhỏ (thiếu một thành phần prompt, hoặc tầng 2 không bắt thừa khoá/nhãn lạ: 7–8/10 chuỗi), giải thích còn thiếu ý | 0,9: Chuỗi chạy nhưng thiếu một tầng kiểm tra hoặc không có vòng phản hồi (chỉ gọi bước 2 một lần), hoặc mã viết cứng theo 5 dữ liệu (sai dữ liệu ẩn); hoặc tự gỡ khối Markdown làm sai số lần gọi mà không giải thích | 0–0,4: Không chạy được; hoặc ghi bản ghi lỗi vào kết quả như hợp lệ; hoặc bước 2 không nhận ghi chú của bước 1 nên mọi bản ghi lỗi |
| **C9** (1,25) | 1,25: Hàm đúng thứ tự chia T → top-k → softmax; bảng xác suất đúng cả hai cấu hình; lấy mẫu đúng lệnh, số liệu khớp; Greedy đúng và giải thích vì sao temperature không đổi token Greedy; mô tả khác biệt bằng số liệu và chọn cấu hình có lý do | 1,0: Số liệu đúng, phần giải thích (c) hoặc (d) thiếu một ý | 0,6: Bảng xác suất đúng một cấu hình, hoặc quên chuẩn hoá lại sau top-k; nhận xét định tính không dùng số liệu | 0–0,3: Không tính được phân phối, hoặc kết luận temperature làm đổi token Greedy |

## 5. Phân bố điểm theo CLO và Bloom
| CLO | Câu | Điểm | Bloom |
|---|---|---|---|
| CLO1 | C1, C2, C3 | 3,0 | 2 |
| CLO2 | C4, C5, C6, C7 | 4,0 | 3 |
| CLO3 | C8, C9 | 3,0 | 3 |

Mức đạt CLO của từng sinh viên (dùng cho báo cáo kiểm định, đề xuất): CLO đạt khi điểm phần tương ứng ≥ 50% điểm tối đa của phần [Cần bổ sung tài liệu: ngưỡng đạt CLO theo quy định đảm bảo chất lượng của trường].
