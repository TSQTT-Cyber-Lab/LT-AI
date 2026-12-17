VERDICT: PASS
# Phản biện LAB-02 — lần 2
Điểm: chính xác 4/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

**Ghi chú phương pháp:** Bash bị từ chối quyền ở lượt 2 (sau hai lệnh đọc đầu tiên), nên KHÔNG chạy được `python scripts/verify.py LAB-02` và `pytest`. Kết luận dựa trên đọc mã, đối chiếu thủ công từng expected value trong test và đọc `sources/registry.json` bằng công cụ Grep. Điều kiện PASS "verify.py không có ✗" CHƯA được tôi xác nhận. Trước khi đặt `done`, cần chạy `python scripts/verify.py LAB-02 --review` (và `LAB_TARGET=solution` / `starter` pytest) để xác nhận. Nếu verify có ✗, verdict này không còn hiệu lực.

## Lịch sử lần 1 (tóm tắt)
- Kết quả: REVISE, 3 blocking, 10 non-blocking, điểm chính xác 3, căn chỉnh 3, sư phạm 4, đánh giá 3, hình thức 4.
- Blocking 1: bước 3 notebook bắt buộc chạy nhiệm vụ 3 tuỳ chọn. Lần 2: ĐÃ XỬ LÝ (xem bảng dưới).
- Blocking 2: mục tiêu `loc`/`iloc` không có bằng chứng đánh giá. Lần 2: ĐÃ XỬ LÝ.
- Blocking 3: trích dẫn [W20] "cộng theo cột" và [W19] "phép toán theo từng dòng" không khớp nguồn. Lần 2: ĐÃ XỬ LÝ.

## Kiểm tra xử lý blocking lần 1
| # | Vị trí kiểm tra lại | Kết quả |
|---|---|---|
| 1 | README mục 3, phần thực hành bước 3 "Làm sạch thủ công (**bắt buộc**)" dùng `fill_missing_mean` và `iqr_outlier_mask`; bước 4 "Pipeline gộp (**tuỳ chọn**, chỉ làm nếu đã làm nhiệm vụ 3)"; mục 5 "Sản phẩm nộp" ghi làm sạch thủ công là bắt buộc và `clean_and_featurize` tuỳ chọn; rubric C (mục 6) khớp với cách chia này | Đã xử lý |
| 2 | README mục 3 phần thực hành bước 1 yêu cầu `df.loc[:, ["G1","G2","G3"]]` và `df.iloc[:5, :3]` kèm câu giải thích khác biệt; rubric C mục Giỏi/Khá ghi rõ "chọn cột/dòng bằng `loc` và `iloc` đúng, giải thích được khác biệt" | Đã xử lý. Tiêu chí có bằng chứng đánh giá, chấm bằng đọc notebook |
| 3a | README mục 4 bước 3, `summarize_missing`: "cách cộng mặt nạ theo cột [Cần bổ sung tài liệu: trang chính thức pandas cho `isna().sum()`]"; starter dòng 26 cùng marker | Đã xử lý. Khớp `tuan-02.md` dòng 163 và note W20 (registry dòng 192: "Đếm NaN theo cột df.isna().sum() không có trong trang") |
| 3b | README mục 4 bước 4 và starter dòng 56, `add_features`: "phép toán theo từng dòng [Cần bổ sung tài liệu: ...]" | Đã xử lý. Marker đúng như bài giảng |

## Kiểm tra lại toàn bộ (lần 2)
**Đối chiếu thủ công, không chạy test:**
- Tính tay expected value của 19 test bắt buộc và 6 test tuỳ chọn trên `solution/lab02.py`: IQR ví dụ bài giảng (Q1 = 6,5; Q3 = 8; ngưỡng 4,25 và 10,25; chỉ giá trị 2 bị đánh dấu); IQR có NaN (Q1 = 7, Q3 = 8, chỉ giá trị 2 bị đánh dấu, `d` được đánh dấu, `b` không); z-score train [1..5] với ddof=0 cho test [0, 4/√2]; `add_features` cho tien_bo = [3, −1] và diem_tb = [35/3, 32/3]; `fill_missing_mean` cho G1 trung bình 6,5 trên bảng bài giảng; pipeline với `_sample()` cho thieu_truoc = 3, thieu_sau = 0, tien_bo[0] = 1, ngoai_lai_absences = 1 (Q1 = 2,75; Q3 = 4; ngưỡng cao 5,875; chỉ 40 bị đánh dấu). Tất cả khớp với expected trong test. Không phát hiện sai lệch.
- Đối chiếu ngẫu nhiên trích dẫn: [W19] loc/iloc (note registry dòng 183 có "loc/iloc"; `tuan-02.md` dòng 50 có "loc bao gồm đầu mút, iloc không"); [W20] isna/fillna (note dòng 192); [W22] histogram/box plot (note dòng 210); [W23] quantile (note dòng 219); [W24] ddof=0 và fit trên train (note dòng 228); [W25] student-mat.csv trong student.zip và không có giá trị khuyết (note dòng 237); [W27] tiền xử lý học từ train (note dòng 255); [W17] tồn tại (registry dòng 159); tham chiếu `tuan-01.md` mục 9 tồn tại. Không có trích dẫn nào lệch nguồn đã đăng ký ở mức khẳng định chính.

**Non-blocking mới (lần 2):**
1. [`sources/registry.json` dòng 183, W19] Note chỉ ghi "loc/iloc", chưa ghi quy tắc đầu mút của lát cắt (loc gồm cả đầu mút, iloc loại trừ). README mục 3 bước 1 và `tuan-02.md` dòng 50 trích [W19] cho chi tiết này. Đề xuất: bổ sung vào note mục "Selection by label" và "Selection by position" đã mở ngày 2026-12-17.
2. [`sources/registry.json` dòng 213–220, W23] Note chưa ghi quantile nội suy tuyến tính mặc định, nhưng `solution/lab02.py` dòng 55 và `tuan-02.md` dòng 203 dựa vào điều này. Đề xuất: thêm vào note.

**Non-blocking còn mở từ lần 1 (chưa sửa, không chặn PASS):**
- Góp ý 1 (`csv.Sniffer` với một dòng tiêu đề, dấu phẩy thập phân): còn mở, cần chạy pytest để xác nhận.
- Góp ý 2 (note W21 chưa ghi `sep=None`): còn mở. Lưu ý `tuan-02.md` dòng 33 đã trích mục "Automatically sniffing the delimiter" của W21, nhưng note registry (dòng 201) chưa có.
- Góp ý 3 (ý nghĩa G1, G2, G3 còn marker): còn mở, vẫn là marker ở README mục 3 và mục 4, starter, solution.
- Góp ý 4 (thời lượng): ĐÃ ghi nhận có chủ đích. README mục 3 "Thời lượng và phân công" đánh dấu [Cần bổ sung: giảng viên xác nhận phân bổ thời gian]. Còn mở, cần giảng viên quyết (câu hỏi 1).
- Góp ý 5 (rò rỉ dữ liệu khi điền khuyết toàn bảng): ĐÃ xử lý một phần. Notebook bước 2 ghi rõ chỉ phục vụ EDA và trích W27 cho việc fit trên train. Có thể làm rõ thêm trong README mục 3 đoạn đặc trưng.
- Góp ý 6 (`sigma == 0` không bắt được hằng số thập phân): còn mở. Ví dụ `[0.1, 0.1, 0.1]`: tổng 0,30000000000000004 chia 3 cho trung bình 0,10000000000000002, nên độ lệch chuẩn khác 0 rất nhỏ, và hàm không ném ValueError. Cần chạy để xác nhận.
- Góp ý 7 (không có khung notebook và đáp án gợi ý cho giảng viên): còn mở.
- Góp ý 8 (`LAB_TARGET` mặc định `solution`, `tests/conftest.py` dòng 11): còn mở.
- Góp ý 9 (W19 `accessed` 2026-12-16 nhưng note ghi 2026-12-15): còn mở, không ảnh hưởng nội dung.
- Góp ý 10 (còn `.pytest_cache/` và `__pycache__/` trong `curriculum/02-labs/lab-02/`): còn mở. Đã xác nhận bằng danh sách file lần 2: `.pytest_cache/`, `solution/__pycache__/`, `tests/__pycache__/` vẫn tồn tại.

## Vấn đề bắt buộc sửa (blocking)
Không còn.

## Góp ý nên sửa (non-blocking)
Xem mục "Non-blocking mới (lần 2)" và "Non-blocking còn mở từ lần 1" ở trên. Tổng: 2 mới, 8 còn mở (góp ý 9 của lần 1 được xếp vào nhóm này).

## Vấn đề cần giảng viên quyết (câu hỏi cho giảng viên)
1. Thời lượng: 100 phút ở lớp có đủ cho nhiệm vụ 1–2, EDA, khuyết nhân tạo và báo cáo không, hay chuyển phần báo cáo về nhà?
2. Có phát hành thư mục `solution/` cho học viên không? Nếu có, cần đổi mặc định `LAB_TARGET` và tách solution khỏi gói phát hành.
3. Có cần đáp án gợi ý cho câu báo cáo 1–3 và khung notebook trong bộ chấm không?
4. Nhiệm vụ 3 có được cộng điểm khuyến khích không? README hiện không tính điểm.
5. Cách nộp, hạn nộp và phiên bản pandas/numpy/pytest còn là placeholder.

## Kết luận
Cả ba blocking của lần 1 đã được xử lý thật trong sản phẩm (đã đối chiếu từng vị trí). Không phát hiện blocking mới. Điểm các tiêu chí đều từ 4/5 trở lên. Verdict PASS có điều kiện: trước khi đặt `done`, cần chạy `python scripts/verify.py LAB-02 --review` để xác nhận không có ✗ và pytest đạt 19/19 (solution) và 6/6 (tuỳ chọn). Tôi không chạy được hai lệnh này trong phiên này.
