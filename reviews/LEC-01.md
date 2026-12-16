# Phản biện LEC-01 — lần 3
VERDICT: REVISE
Điểm: chính xác 4/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 3/5

Ghi chú về kiểm tra tự động: `python scripts/verify.py LEC-01` không chạy được trong phiên phản biện này (lệnh Bash bị từ chối quyền), nên chưa có kết quả ✓/✗. Điều kiện PASS chưa đạt dù không kể kết quả verify, vì còn blocking. Phải chạy verify.py trong phiên chính trước khi đặt `done`.

Phạm vi kiểm tra vòng 3: `curriculum/01-lectures/tuan-01.md`, `curriculum/00-syllabus/de-cuong-chi-tiet.md` (mục 1, 4, 5, 7, 8), `clo.json`, `sources/registry.json`, `sources/md/S01-giao-trinh-lap-trinh-ai.md`, và mở trực tiếp W17 (Colab FAQ) và W18 (NumPy absolute beginners) qua WebFetch để đối chiếu. Đối chiếu đã thực hiện:
- S01 (≥5 trích dẫn ngẫu nhiên): định nghĩa lập trình AI (Module 1.1, dòng 29), ML và đánh giá (Module 1.3, dòng 53–57), thiên kiến bắt nguồn từ dữ liệu (Module 4.4, dòng 342), câu 1 trắc nghiệm Chương 1 với phương án A và D (dòng 64–72).
- W17: các trích dẫn đúng nguyên văn và đúng mục. "Colab is a hosted Jupyter Notebook service" ở mục "The Basics"; "Code is executed in a virtual machine private to your account" ở "Using Colab"; "at most 12 hours", "time out if you are idle", "does not publish these limits" ở "Resource Limits".
- W18: đối chiếu cả 5 khẳng định (đúng nguyên văn). Cùng kiểu, kích thước cố định, hình chữ nhật (mục "What is an array?"); `data * data` (mục "Basic array operations"); broadcasting và `ValueError` (mục "Broadcasting"); `a[a < 5]` cho `[1 2 3 4]` (mục "Indexing and slicing"); `b.sum(axis=0)` = [3, 3], `axis=1` = [2, 4].

## Kiểm tra blocking vòng 2
1. **W17 là căn cứ trái quy định đề cương (mục 3.4 dòng 77, mục 6 dòng 156; frontmatter `sources`).** Vẫn còn. Đề cương mục 8.3 dòng 159 ghi W17 là "chưa xác minh, không dùng làm căn cứ kiến thức". Nội dung W17 đã được xác nhận đúng (xem trên), nên đây là vấn đề quy định, không phải lỗi nội dung. Maker không tự quyết được. Chờ giảng viên (câu hỏi 1).
2. **Trích sai mục W17 (định nghĩa Colab).** Đã xử lý. Dòng 77 nay ghi `[W17, mục "The Basics"]` cho định nghĩa và `[W17, mục "Using Colab"]` cho câu VM. Khớp với nguyên văn FAQ.
3. **W18 không đồng bộ với đề cương.** Vẫn còn. Frontmatter `sources: [S01, W17, W18]` và mục 8 có W18. Đề cương mục 8.3 không liệt kê W18 trong danh sách "đã mở trang gốc" (registry có ghi W18 đã mở trang gốc ngày 2026-12-15), và bảng tuần 1 của đề cương chỉ ghi `[S01, Module 1.1–1.2]`. Nội dung W18 đã đúng. Cần quyết định của giảng viên (câu hỏi 2).

## Vấn đề bắt buộc sửa (blocking)
1. **[Mục 3.4, dòng 77; mục 6, dòng 156; frontmatter `sources`; đề cương mục 8.3, dòng 159]** Bài giảng dùng W17 làm căn cứ cho định nghĩa Colab, VM riêng, giới hạn 12 giờ, hết thời gian chờ, hạn mức GPU; đề cương ghi W17 "không dùng làm căn cứ kiến thức". Bằng chứng: tuan-01.md dòng 77, 156; de-cuong-chi-tiet.md dòng 3 và 159. Đề xuất: giảng viên chọn (a) đưa W17 vào đề cương mục 8.3 là "đã mở trang gốc, 2026-12-15" rồi giữ nội dung, hoặc (b) không dùng W17 làm căn cứ, thay các khẳng định bằng `[Cần bổ sung tài liệu: …]`. Đây là quyết định của giảng viên (SYL-01 đã duyệt, đổi đề cương cần giảng viên).

2. **[Frontmatter `sources`; mục 8 Tài liệu tham khảo; mục 3.5, Ví dụ 2–3, mục 5, mục 6; đề cương mục 8.3 và bảng tuần 1]** W18 được bài giảng dùng nhiều lần nhưng đề cương không liệt kê. Bằng chứng: tuan-01.md frontmatter và dòng 80–135 (trích W18); de-cuong-chi-tiet.md dòng 59 (tài liệu tuần 1 chỉ có S01) và dòng 158 (danh sách mở trang gốc không có W18). Đề xuất: giảng viên quyết (a) bổ sung W18 vào đề cương mục 8.3 "đã mở trang gốc, 2026-12-15" và vào bảng tuần 1, hoặc (b) bỏ các khẳng định dựa trên W18 và thay bằng `[Cần bổ sung tài liệu: …]`. Nội dung W18 đã khớp nguyên văn nên không có lỗi kiến thức.

## Góp ý nên sửa (non-blocking)
1. **[Mục 5, dòng 149, hai dòng "ML chỉ chạy được khi có IoT" và "Lập trình AI không cần ngôn ngữ bậc cao"]** Cột "Cách nhận biết" ghi chung "(phương án A, D)" cho cả hai dòng. Đối chiếu S01 (dòng 66, 72): dòng "ML chỉ chạy được khi có IoT" khớp phương án D; dòng "không cần ngôn ngữ bậc cao" khớp phương án A. Đề xuất: dòng 2 ghi "(phương án D)", dòng 3 ghi "(phương án A)".
2. **[Mục 9, TH 50–80, dòng 197; Ví dụ 3]** Buổi TH phụ thuộc vào "lab NumPy bắt buộc" và "phát đề lab", nhưng LAB-01 chưa được lập (dòng 201). Đề xuất: ghi rõ điều kiện "LAB-01 phải hoàn thành trước buổi TH tuần 1", hoặc thứ tự hạng mục để LAB-01 đi sau LEC-01 nhưng trước buổi học.
3. **[Mục 9, TH 10–25, dòng 195]** Thời lượng kiểm tra đầu vào: bài giảng ghi 15 phút, đề cương mục 1 ghi 15–20 phút (vòng 2 non-blocking 4, vẫn chưa xử lý). Xem câu hỏi 3.
4. **[Mục 3.5, dòng 88–92 và 96–100, công thức tích vô hướng và trung bình]** Vẫn chưa có nguồn toán (vòng 2 non-blocking 5). Xem câu hỏi 4.
5. **[Mục 2, dòng 23]** "quy định ở mục 9" — mục 9 là kế hoạch lên lớp, không có quy định. Đề xuất: "xem buổi thực hành, mục 9".
6. **[Mục 1 và mục 3.5]** Thuật ngữ *aggregation* đã có giải nghĩa ở mục 1 (dòng 20), đạt. Ghi nhận đã xử lý vòng 2 non-blocking 3.

## Đã xử lý từ vòng 2 (không còn lỗi)
- Vòng 2 non-blocking 1 (dòng 104: "không cần vòng lặp" nay là nhận định sư phạm, không gán cho W18): đạt.
- Vòng 2 non-blocking 2 (dòng 50, 114: "có thể sai số", bỏ "trước khi triển khai"): đạt.
- Vòng 2 non-blocking 6 (mục 5, dòng 149–150): đã viết lại theo "đáp án gây nhầm ở câu 1 trắc nghiệm, Chương 1 của S01". Đạt (còn góp ý 1 về phương án).
- Vòng 2 non-blocking 7 (LAB-01 đánh dấu "chưa lập", dòng 201): đạt.

## Đã kiểm tra và không có lỗi (vòng 3)
- Định nghĩa lập trình AI (dòng 29), nội dung Module 1.1–1.3 và 4.4 (dòng 53–57, 342): khớp S01.
- Ví dụ 2 (`[3,5,7,9]`, `[[11,22,33],[14,25,36]]`) và Ví dụ 3 (tổng 38.5; trung bình ≈ 6.42; lọc 4 số; đếm 4; tỉ lệ 66.7%): đúng.
- `b.sum(axis=0)` = [3, 3], `axis=1` = [2, 4]; câu 4 (shape (2,2), ndim 2, [4,6], [3,7]); câu 5 (`[-2,1,4,7,10]`); câu 6: đúng.
- CLO và Bloom ở mục 1 và mục 7 khớp clo.json (CLO1 Bloom 2, CLO2 Bloom 3).
- Mục 9: LT 100 phút (0–10, 10–30, 30–50, 50–65, 65–85, 85–100) và TH 100 phút (0–10, 10–25, 25–50, 50–80, 80–95, 95–100) liền mạch, tổng 200 phút, khớp 2 giờ LT + 2 giờ TH.
- Ma trận tuần 1 trong đề cương mục 5.2 (CLO1, CLO2) khớp frontmatter `clos`.
- Công thức LaTeX và sơ đồ Mermaid không có lỗi cú pháp rõ ràng.

## Câu hỏi cho giảng viên (cần con người quyết)
1. **W17 (Colab FAQ):** chọn (a) đưa W17 vào đề cương mục 8.3 là "đã mở trang gốc" và giữ nội dung, hoặc (b) bỏ các khẳng định dựa trên W17. Đây là blocking 1.
2. **W18 (NumPy absolute beginners):** có đưa W18 vào đề cương mục 8.3 và bảng tuần 1 không? Nội dung đã khớp nguyên văn. Đây là blocking 2.
3. **Thời lượng kiểm tra đầu vào Python:** 15 phút (bài giảng) hay 15–20 phút (đề cương)?
4. **Công thức tích vô hướng và trung bình cộng (mục 3.5):** giữ (kèm nguồn toán) hay bỏ, vì đề cương ghi vector, ma trận "ở mức dùng thư viện"?
5. **LAB-01:** lab NumPy của tuần 1 sẽ được lập trước buổi học nào? Buổi TH của LEC-01 phụ thuộc vào lab này (non-blocking 2).

## Kết luận vòng 3
- Blocking vòng 2: 2 của 3 blocking đã xử lý (mục 2 trích sai W17 đã sửa, đúng mục "The Basics"). Còn 2 blocking chờ quyết định của giảng viên: 1 (W17 là căn cứ trái quy định đề cương) và 2 (W18 chưa có trong đề cương).
- Maker không tự xử lý được hai blocking này. Sau khi giảng viên chọn phương án, maker sửa bài giảng hoặc đề cương tương ứng.
- Không đặt PASS: còn 2 blocking, và verify.py chưa có kết quả.
