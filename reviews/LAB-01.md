# Phản biện LAB-01 — lần 2
VERDICT: PASS (có điều kiện: xem mục "Điều kiện PASS")

Điểm: chính xác 4/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

## Điều kiện PASS (phiên chính phải làm trước khi đặt `done`)
Trong phiên phản biện này, Bash bị từ chối quyền ở mọi lệnh, nên KHÔNG chạy được `python scripts/verify.py LAB-01`, `python scripts/backlog.py get LAB-01` và `LAB_TARGET=solution python -m pytest tests -q`. Kết luận PASS dựa trên đọc mã và đối chiếu thủ công. Theo quy tắc, PASS chỉ có hiệu lực khi:
- `python scripts/verify.py LAB-01` không có ✗;
- `LAB_TARGET=solution python -m pytest curriculum/02-labs/lab-01/tests -q` đạt 27/27 (21 test trong `test_lab01.py` + 6 test trong `test_optional_center_columns.py`).
Nếu một trong hai kiểm tra này thất bại, verdict đổi thành REVISE.

---

## Lịch sử lần 1 (tóm tắt, VERDICT: REVISE, điểm 4/3/3/4/4)
Blocking lần 1 gồm 2 mục: (1) bài tập và câu hỏi thiếu nhãn CLO · Bloom; (2) mâu thuẫn giữa đề cương mục 5.1 và README về nhiệm vụ 3 (tuỳ chọn nhưng bị tính vào 27 test bắt buộc).

## Đối chiếu từng ý lần 1

**Blocking**
1. Nhãn CLO · Bloom cho nhiệm vụ và câu hỏi báo cáo: ĐÃ XỬ LÝ.
   - README dòng 20, 24, 32: tiêu đề "Nhiệm vụ 1/2 ... *(CLO2 · Bloom 3)*", "Nhiệm vụ 3 ... *(CLO2 · Bloom 3)*".
   - README mục 3, "Phần báo cáo": cả 3 câu đều có "*(CLO1 · Bloom 2)*".
   - Câu 3 đã đổi động từ sang "Giải thích chỉ số nào ... bổ sung thông tin còn thiếu và vì sao", khớp Bloom 2 của CLO1 theo `clo.json`.
2. Nhiệm vụ 3 tuỳ chọn so với đề cương mục 5.1: ĐÃ XỬ LÝ về cấu trúc.
   - Test tách thành hai file: `tests/test_lab01.py` (21 test bắt buộc) và `tests/test_optional_center_columns.py` (6 test tuỳ chọn).
   - README mục 3 ghi rõ "Phần bắt buộc ... 21 test" và "Phần tuỳ chọn ... 6 test, không tính vào điểm bắt buộc", khớp đề cương mục 5.1 ("tuần 1–3 chia mức bắt buộc và tuỳ chọn"). Mục 6 của README nói rubric tính trên 21 test.
   - Còn lại là quyết định "có cộng điểm khuyến khích hay không" (xem câu hỏi 1).

**Non-blocking**
1. Gợi ý quá gần lời giải: ĐÃ XỬ LÝ. Bước 4–6 của README và docstring của starter đều viết gợi ý ở mức khái niệm, kèm tham chiếu [W18]. Các dòng kiểu "viết trực tiếp `np.asarray(x) * a + b`" đã bỏ.
2. Mâu thuẫn cách nộp: CHƯA CHỐT, có placeholder ở README mục 5 ("[Cần bổ sung ...: nộp riêng từng file hay nén thành zip]"). Thuộc quyết định của giảng viên (câu hỏi 2).
3. Thời lượng: CHƯA XỬ LÝ. Xem non-blocking mới số 2.
4. Phiên bản NumPy/pytest: vẫn là placeholder ở README mục 2. Thuộc quyết định của giảng viên (câu hỏi 5).
5. Test biên `center_columns` với 0 hàng: CHƯA XỬ LÝ. Xem non-blocking mới số 1.
6. Tiêu đề cột rubric: ĐÃ XỬ LÝ. README mục 6 dùng "Chưa đạt (0–25%)", khớp `templates/lab.md`.
7. W18 không có trong đề cương 8.3: CHƯA XỬ LÝ. Xem non-blocking mới số 3 và câu hỏi 3.
8. `__pycache__/`, `.pytest_cache/`: `.gitignore` dòng 2–3 đã có `__pycache__/` và `.pytest_cache/`, nên không vào git. Thư mục vẫn còn trên đĩa trong `curriculum/02-labs/lab-01/`. Nên xoá trước khi bàn giao (non-blocking mới số 5).
9. Trỏ tới tự học Python: ĐÃ XỬ LÝ. README mục 2 trỏ tới `tuan-01.md` mục 9 (dòng 194: "hướng dẫn tự học bổ sung Python").

## Kiểm tra lần 2

**(a) Nhãn CLO + Bloom trên bài tập và câu hỏi** — ĐẠT. Mọi nhiệm vụ và câu báo cáo có nhãn; động từ khớp Bloom đã công bố (CLO2 = Vận dụng/3, CLO1 = Hiểu/2 theo `clo.json`). Tuần 1 trong `clo.json` có CLO1 và CLO2, khớp.

**(b) Phần tuỳ chọn và đề cương mục 5.1** — ĐẠT về cấu trúc (xem blocking 2 ở trên).

**(c) Rubric và số test** — ĐẠT. Đếm trực tiếp từ mã:
- `test_lab01.py`: describe_array 4 + affine_transform 5 + column_means 4 + row_sums 3 + pass_statistics 5 = 21 (khớp README "21 test", rubric A "21/21").
- `test_optional_center_columns.py`: 6 test (khớp README "6 test").
- Rubric: 6,0 (A) + 2,0 (B) + 2,0 (C) = 10. Khớp `templates/lab.md` và tỉ lệ 60/40 của đề cương mục 7.3.

**(d) Đáp án solution khớp test** — ĐẠT theo đối chiếu thủ công (chưa chạy pytest). Đã kiểm từng test trong 27 test:
- `describe_array([])`: shape (0,), size 0. `describe_array([1.5, 2.5])`: dtype "float64". Khớp.
- `affine_transform([1,2,3,4], 2, 1)` = [3,5,7,9]; trả về mảng mới, không sửa x; `[0,1,2]` với 0.5 và -1 = [-1,-0.5,0]; list rỗng cho size 0. Khớp.
- `column_means([[1,2],[3,6]])` = [2,4]; `column_means(np.zeros((0,3)))` ném ValueError qua `_as_matrix`; `row_sums([[1,1],[2,2]])` = [2,4]; `row_sums` với 3 chiều ném ValueError. Khớp.
- `pass_statistics([7.5,4,8.5,6,9,3.5], 5)`: mean 38.5/6, count 4, rate 4/6. `pass_statistics([5.0,4.9], 5)`: count 1 (ngưỡng bao gồm), rate 0.5. `pass_statistics([1,2,3], 10)`: count 0, rate 0.0. Mảng rỗng và 2 chiều ném ValueError. Khớp.
- Optional: `center_columns([[1,2],[3,6]])` = [[-1,-2],[1,2]]; cột hằng [2,7],[2,9] thành [0,-1],[0,1]; một hàng [4,5] thành zeros (1,2); 1 chiều ném ValueError; không sửa đầu vào. Khớp.
- Starter: 6 hàm đều `raise NotImplementedError`, chữ ký khớp README.

**(e) Trích dẫn đúng nguồn** — ĐẠT, đã kiểm nguồn gốc:
- [S01, Module 1.1] "Lập trình AI ... dựa trên dữ liệu lớn và thuật toán, thay vì ... quy tắc logic cố định" đúng với `sources/md/S01-giao-trinh-lap-trinh-ai.md` dòng 29.
- [S01, Module 1.2] "NumPy (tính toán mảng đa chiều hiệu năng cao)" đúng với S01 dòng 44.
- [S01, Module 1.3] "Accuracy, Precision, Recall và F1-score" đúng với S01 dòng 57.
- [W18] (NumPy: the absolute basics for beginners, `numpy.org/doc/stable/user/absolute_beginners.html`, truy cập 2026-12-15, `registry.json` dòng 168–175). Đã mở trang gốc bằng WebFetch trong phiên này và xác nhận: shape/ndim/size/dtype (2×4 → shape (3,4)... ví dụ có trong trang); `b.sum(axis=0)` = [3,3], `b.sum(axis=1)` = [2,4] với b = [[1,1],[2,2]]; broadcasting với vô hướng và ValueError khi không tương thích (trang có nói, không có ví dụ lỗi); `a[a < 5]` = [1 2 3 4]. Khớp README dòng 14, 53–55.
- [W17] (Google Colab FAQ, `research.google.com/colaboratory/faq.html`, truy cập 2026-12-15). Đã mở bằng WebFetch: FAQ mô tả Colab là "hosted Jupyter Notebook service that requires no setup to use" và "without having to download, install, or run anything". Khớp README dòng 12 "dịch vụ Jupyter chạy trên đám mây, không cần cài đặt". Lưu ý nhỏ: FAQ không dùng chữ "cloud" (xem non-blocking mới số 4).
- Không có nguồn nhóm `exercise`/`exam` trong registry (kiểm tra `type`). Mục "Cải biên từ bài tập cũ: không có" của README là đúng.

**Điểm đánh giá**

- Chính xác 4/5: nội dung và trích dẫn đúng; trừ 1 vì W18 đã mở và ghi trong registry nhưng chưa vào danh sách trang đã xác minh của đề cương mục 8.3 (dòng 158).
- Căn chỉnh 4/5: CLO và Bloom đầy đủ, khớp `clo.json`; chưa 5 vì phần báo cáo CLO1 chưa có tiêu chí "đúng" rõ ràng ngoài rubric C mức chung chung.
- Sư phạm 4/5: mạch từ nhiệm vụ 1 đến 3 hợp lý, gợi ý đã đủ để không chép lời giải. Trừ 1 vì khối lượng chưa khớp thời lượng đã lên kế hoạch: bài giảng xếp lab vào 30 phút trên lớp (`tuan-01.md` dòng 196), còn bài có 6 hàm, 27 test, notebook và 3 câu báo cáo; README không ghi thời lượng và không nói phần nào làm ở lớp. Điểm này gắn với câu hỏi 2, nên không phải blocking.
- Đánh giá 4/5: rubric 10 điểm nhất quán, test đếm đúng, một đáp án đúng cho mỗi hàm. Chưa 5 vì test biên `center_columns` (0 hàng) chưa có.
- Hình thức 4/5: đúng template `templates/lab.md`, thuật ngữ nhất quán, trích dẫn đúng định dạng `[Mã, mục]`. Trừ 1 vì placeholder còn nhiều (nộp, hạn, phiên bản) và thư mục cache còn trên đĩa.

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
1. [tests/test_optional_center_columns.py] Chưa có test `center_columns(np.zeros((0, 3)))` phải ném ValueError, dù đề bài nói "đầu vào không hợp lệ thì ném ValueError" và solution đã xử lý (qua `_as_matrix`). Đây là lần 1 non-blocking số 5, chưa xử lý. Thêm test sẽ thay đổi số test tuỳ chọn từ 6 lên 7; README mục 3 và mục 4 cần cập nhật số.
2. [README mục 4 và mục 5] Chưa có thời lượng ước tính và chưa nói phần nào làm ở lớp (30 phút theo `tuan-01.md` dòng 196) và phần nào ở nhà. Đây là lần 1 non-blocking số 3. Đề xuất ghi "khoảng X phút trên lớp, phần còn lại ở nhà" sau khi giảng viên quyết (câu hỏi 2).
3. [de-cuong-chi-tiet.md dòng 158] W18 được README dùng cho gần như mọi khẳng định NumPy (dòng 14, 53–57), nhưng không có trong danh sách "đã mở trang gốc" của mục 8.3. Registry ghi rõ đã mở ngày 2026-12-15 (dòng 174). Nên thêm vào danh sách 8.3 để truy vết. Đây là câu hỏi 3 đã nêu, nên ghi nhận như non-blocking theo chỉ dẫn.
4. [README mục 4 vs W17] Câu "không cần cài đặt" đúng về nội dung nhưng FAQ dùng cụm "requires no setup", không dùng chữ "cloud". Nên ghi nguyên ý "không cần cài đặt" thay vì "trên đám mây" nếu muốn bám sát chữ nguồn. Mức nhẹ.
5. [curriculum/02-labs/lab-01/] Có thư mục `.pytest_cache/` và `__pycache__/` trên đĩa (đã bị `.gitignore` bỏ qua). Nên xoá trước khi bàn giao.
6. [curriculum/01-lectures/tuan-01.md dòng 200] Câu "hiện LAB-01 ở trạng thái chưa lập" đã lỗi thời vì LAB-01 đã có. Nên cập nhật khi giảng viên chốt lịch lab. Không thuộc phạm vi LAB-01 nhưng ảnh hưởng nhất quán.
7. [README mục 6, tiêu chí C] Mức "Giỏi" yêu cầu "có căn cứ từ [S01]" nhưng README không nêu căn cứ nào được coi là đủ (ví dụ phải trích mục nào). Nên ghi một câu để người chấm đồng nhất.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Nhiệm vụ 3 có được cộng điểm khuyến khích không? Hiện README mục 3 ghi "mặc định là không cộng" (placeholder). Cấu trúc tách test đã đúng với đề cương 5.1.
2. Lab làm trên lớp hay ở nhà, và hạn nộp cụ thể là bao nhiêu? Cách nộp là từng file hay nén zip? Bài giảng ghi "nộp notebook qua hệ thống của lớp"; README còn placeholder.
3. W18 có đưa vào đề cương mục 8.3 và bài giảng tuần 1 không? Bài giảng hiện không trích W18 (theo `reviews/LEC-01.md`), còn LAB-01 trích W18 nhiều lần. Chọn (a) thêm W18 vào 8.3, hoặc (b) để LAB-01 dùng placeholder như bài giảng.
4. Câu báo cáo 3 đã chuyển sang Bloom 2 ("giải thích"). Giảng viên xác nhận mức này, hay muốn nâng CLO1 và sửa `clo.json`?
5. Phiên bản NumPy và pytest dùng để công bố: chốt cụ thể, hay giữ placeholder cho đến khi có môi trường chuẩn của phòng máy?
