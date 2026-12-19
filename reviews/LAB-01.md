# Phản biện LAB-01 — lần 2
VERDICT: PASS
Điểm: chính xác 4/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

Ngày 2026-12-19. Lần này đã chạy đủ kiểm tra tự động. Bản ghi "lần 2 có điều kiện" trước đó (viết khi Bash bị từ chối, chỉ đọc mã) được thay bằng bản này.

## Kết quả kiểm tra tự động
- `python scripts/verify.py LAB-01`: PASS, 0 lỗi (✗), 1 cảnh báo (!): còn 3 đánh dấu `[Cần bổ sung…]` (phiên bản thư viện; cộng điểm phần tuỳ chọn; cách nộp và hạn nộp). Cả 3 là quyết định của giảng viên, không phải lỗi nội dung.
- Lời giải (mặc định `LAB_TARGET=solution`, `tests/conftest.py` chèn `solution/` vào `sys.path`): 27/27 test đạt (21 bắt buộc + 6 tuỳ chọn).
- Starter (`LAB_TARGET=starter`): `tests/test_lab01.py` 21/21 FAIL; `tests/test_optional_center_columns.py` 6/6 FAIL. Lý do: 6 hàm đều `raise NotImplementedError`; các test `pytest.raises(ValueError)` cũng FAIL vì `NotImplementedError` không phải `ValueError`. Bài tập có ý nghĩa.
- Thử đột biến trên bản sao trong thư mục tạm (đã xoá), không sửa sản phẩm:
  1. `pass_statistics` đổi `>=` thành `>` (ngưỡng không bao gồm): 1 FAIL (`test_pass_statistics_threshold_is_inclusive`). Bắt được.
  2. `column_means` đổi `axis=0` thành `axis=1`: 2 FAIL (gồm `test_column_means_single_row`). Bắt được.
  3. `affine_transform` sửa tại chỗ (`x *= a; x += b`): 3 FAIL. Bắt được.
  4. `_as_matrix` bỏ kiểm tra 0 hàng: 1 FAIL ở phần bắt buộc (`test_column_means_rejects_no_rows`). Bắt được ở `column_means`; `row_sums` và `center_columns` không có test tương ứng (xem non-blocking 1).

## Đối chiếu blocking lần 1
1. **Nhiệm vụ 1–3 và phần báo cáo chưa gắn Bloom: ĐÃ ĐÓNG.** README dòng 23, 27, 35: nhiệm vụ 1, 2, 3 đều có "*(CLO2 · Bloom 3)*". Dòng 40–44: phần báo cáo và cả 3 câu có "*(CLO1 · Bloom 2)*". Khớp `clo.json`: CLO1 = Hiểu, `bloom_level` 2; CLO2 = Vận dụng, `bloom_level` 3; tuần 1 có `clos: ["CLO1","CLO2"]`. Động từ khớp mức: nhiệm vụ yêu cầu viết hàm chạy được (vận dụng); câu báo cáo dùng "phân loại", "giải thích", "mô tả" (hiểu). Mục tiêu dòng 6–8 cũng gắn CLO và Bloom.
2. **6 test mở rộng bị tính như bắt buộc: ĐÃ ĐÓNG.** Test đã tách hai file: `tests/test_lab01.py` (đếm trực tiếp: describe 4 + affine 5 = 9; column_means 4 + row_sums 3 + pass_statistics 5 = 12; tổng 21) và `tests/test_optional_center_columns.py` (6). README dòng 20–21, 23, 27, 35 ghi đúng 21 / 9 / 12 / 6; mục 5 dòng 72 và mục 6 dòng 76, 80, 87 chấm tiêu chí A trên 21 test bắt buộc, phần tuỳ chọn nằm ngoài thang 10. Khớp đề cương dòng 84 ("Bài lab ở tuần 1–3 chia mức bắt buộc (phần có test tự động, tính điểm) và tuỳ chọn (phần mở rộng)"). Ghi chú: README gọi vị trí này là "đề cương mục 5.1"; dòng 84 đúng là thuộc mục 5.1 (bắt đầu dòng 75).

## Kiểm tra nguồn (ngẫu nhiên)
- [S01, Module 1.1] (README dòng 15, 42): khớp `sources/md/S01-giao-trinh-lap-trinh-ai.md` mục Module 1.1 (khái niệm lập trình AI).
- [S01, Module 1.2] NumPy tính toán mảng đa chiều: khớp mục Lập trình Python & hệ sinh thái thư viện.
- [S01, Module 1.3] Accuracy, Precision, Recall, F1 (dòng 44): khớp mục "Kiểm định & Thước đo".
- [W17] Colab không cần cài đặt (dòng 12): nhất quán với cách bài giảng `tuan-01.md` dòng 77 dùng W17; W17 có trong danh sách đã mở trang gốc của đề cương dòng 158.
- [W18] (dòng 14, 53–57, 59): có trong `sources/registry.json` (type web); verify xác nhận mọi mã trích dẫn có trong registry. W18 chưa có trong danh sách đề cương dòng 158 (non-blocking 3).

## Điểm
- Chính xác 4/5: lời giải đúng, test đúng hành vi, trích dẫn khớp nguồn. Trừ 1 vì câu báo cáo 3 ghép "tỉ lệ đạt của lớp" với Accuracy/Precision/Recall/F1, hai khái niệm khác bản chất nếu không nói rõ là bài toán dự đoán đạt/không đạt (non-blocking 2).
- Căn chỉnh 4/5: mọi nhiệm vụ và câu hỏi có CLO · Bloom khớp `clo.json`; phần bắt buộc/tuỳ chọn khớp đề cương.
- Sư phạm 4/5: tăng dần cơ bản → vận dụng → mở rộng, gợi ý ở mức khái niệm. Trừ 1 vì chưa ghi thời lượng; bài giảng chỉ dành 30 phút làm lab trên lớp (`tuan-01.md` dòng 196) và 15 phút hoàn thiện (dòng 197).
- Đánh giá 4/5: rubric 6 + 2 + 2 = 10, ngưỡng test quan sát được, starter fail toàn bộ, đột biến bị bắt. Trừ 1 vì thiếu vài test biên (non-blocking 1) và tiêu chí C chưa nêu đáp án mong đợi.
- Hình thức 4/5: đúng `templates/lab.md`, verify đủ mục. Trừ 1 vì còn 3 placeholder chờ giảng viên.

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
1. [tests] Thiếu test `row_sums(np.zeros((0, 3)))` và `center_columns(np.zeros((0, 3)))` phải ném `ValueError` (đột biến 4 chỉ bị bắt qua `column_means`). Nếu thêm, cập nhật số test ở README (dòng 20–21, 27, 35, 72, 76, 80, 87).
2. [README dòng 44, câu báo cáo 3] Nên nói rõ bối cảnh "giả sử có mô hình dự đoán sinh viên đạt/không đạt" trước khi hỏi chỉ số nào trong Accuracy/Precision/Recall/F1; nếu không, sinh viên dễ hiểu sai rằng các chỉ số này đo chất lượng lớp học. Đồng thời ghi đáp án mong đợi tóm tắt cho tiêu chí C để người chấm thống nhất.
3. [đề cương dòng 158] Thêm W18 vào danh sách nguồn đã mở trang gốc, vì LAB-01 dùng W18 cho hầu hết khẳng định về NumPy.
4. [README mục 4] Ghi thời lượng ước tính và phần làm trên lớp (khoảng 30–45 phút theo `tuan-01.md` dòng 196–197) so với phần làm ở nhà.
5. [`tuan-01.md` dòng 139, 196, 200] Câu "hiện LAB-01 ở trạng thái chưa lập" đã lỗi thời; ngoài phạm vi LAB-01, nên sửa khi cập nhật bài giảng.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Phần tuỳ chọn (nhiệm vụ 3) có cộng điểm khuyến khích không? README đang mặc định là không.
2. Cách nộp (từng file hay zip) và hạn nộp?
3. Phiên bản NumPy và pytest chốt cho phòng máy?

---

## Lịch sử lần 1 (tóm tắt; kết luận lần 1: REVISE, điểm 4/3/3/4/4)
Blocking lần 1 gồm 2 mục: (1) nhiệm vụ 1–3 và phần báo cáo chưa gắn CLO · Bloom; (2) 6 test mở rộng của nhiệm vụ 3 bị tính vào số test bắt buộc, mâu thuẫn đề cương mục 5.1 (phần mở rộng là tuỳ chọn).
Non-blocking lần 1: gợi ý quá gần lời giải; cách nộp chưa chốt; thời lượng; phiên bản thư viện; test biên 0 hàng cho `center_columns`; tiêu đề cột rubric; W18 chưa có trong đề cương 8.3; thư mục cache trên đĩa; trỏ tới tự học Python. Ở lần 2: gợi ý, tiêu đề rubric và trỏ tự học đã xử lý; thư mục cache đã dọn trong phiên này; các ý còn lại chuyển thành non-blocking và câu hỏi ở trên.
