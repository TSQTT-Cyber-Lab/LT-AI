# Phản biện LEC-01 — lần 4
VERDICT: PASS

Điểm: chính xác 4/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

Ghi chú về kiểm tra tự động: lệnh Bash bị từ chối quyền trong phiên phản biện này, nên không chạy được `python scripts/verify.py LEC-01` và `backlog.py get`. Điều kiện PASS còn lại là verify.py không có ✗. Phiên chính phải chạy `python scripts/verify.py LEC-01` và chỉ đặt `done` khi exit 0. Nếu verify có ✗, kết luận này phải đổi thành REVISE.

Phạm vi kiểm tra: `curriculum/01-lectures/tuan-01.md`, `curriculum/00-syllabus/de-cuong-chi-tiet.md` (mục 1, 3, 5, 8.3, 10), `clo.json`, `sources/registry.json`, `sources/md/S01-giao-trinh-lap-trinh-ai.md`. Mở trực tiếp W17 (Google Colab FAQ) qua WebFetch ngày 2026-12-16 để đối chiếu.

## Đối chiếu đã thực hiện
- W17 (Colab FAQ), 4 khẳng định trong bài giảng đối chiếu với trang gốc:
  - "hosted Jupyter Notebook service that requires no setup": khớp mục 3.4 (không cần cài đặt).
  - "Code is executed in a virtual machine private to your account": khớp mục 3.4 (máy ảo riêng của tài khoản).
  - "notebooks can run for at most 12 hours" (bản miễn phí, "depending on availability"): khớp về số giờ, nhưng bài giảng không ghi "bản miễn phí" (xem góp ý 1).
  - "Runtimes will time out if you are idle": khớp. Trang không nêu độ dài thời gian chờ, và bài giảng cũng không nêu.
- W17 trong đề cương mục 8.3 (dòng 158) đã có "[W17] (Google Colab FAQ)" trong danh sách "đã mở trang gốc". Blocking W17 của lần 3 được giải quyết theo quyết định của giảng viên.
- W18 không còn được trích trong `tuan-01.md` (grep không có kết quả; frontmatter chỉ còn `sources: [S01, W17]`). Blocking W18 của lần 3 được giải quyết theo quyết định của giảng viên.
- S01 (≥5 trích dẫn kiểm tra ngẫu nhiên):
  - Định nghĩa lập trình AI, Module 1.1 (dòng 29): khớp mục 3.1.
  - AI hẹp và ứng dụng, Module 1.1 (dòng 30, 36): khớp mục 3.3.
  - Vector và ma trận, Module 1.2 (dòng 41): khớp mục 2.
  - Overfitting, underfitting, Accuracy/Precision/Recall/F1, Module 1.3 (dòng 56–57): khớp mục 3.1, 4 (Ví dụ 1), 7.
  - Thiên kiến bắt nguồn từ dữ liệu huấn luyện, Module 4.4 (dòng 342): khớp đáp án câu 7 mục 7.
  - Câu 1 trắc nghiệm Chương 1 (dòng 64–72): phương án A là "không cần ngôn ngữ bậc cao", phương án D là "cần cảm biến IoT". Khớp mục 5 (hai dòng hiểu lầm đã ghi đúng phương án A và D).
- Số liệu và đáp án gợi ý, đều đã tự tính lại:
  - Ví dụ 2: `2*x+1` = [3, 5, 7, 9]; `M + [10,20,30]` = [[11,22,33],[14,25,36]]. Đúng.
  - Ví dụ 3: tổng 38.5, trung bình ≈ 6.42, lọc `>=5` cho 4 số, tỉ lệ 66.7%. Đúng.
  - Ví dụ bổ sung `axis`: `b.sum(axis=0)` = [3,3], `axis=1` = [2,4]. Đúng.
  - Câu 4: shape (2,2), ndim 2, sum axis=0 = [4,6], axis=1 = [3,7]. Đúng.
  - Câu 5: `3*arange(5)-2` = [-2,1,4,7,10]. Đúng.
- Kế hoạch lên lớp (mục 9): LT 0–100 phút và TH 0–100 phút đều liền mạch, tổng 200 phút, khớp 2 giờ LT + 2 giờ TH.
- CLO và Bloom (mục 1, 7) khớp `clo.json` (CLO1 Bloom 2, CLO2 Bloom 3). Ma trận tuần 1 của đề cương (mục 5.2) khớp `clos` trong frontmatter.
- Góp ý 5 của lần 3 (mục 2 ghi "quy định ở mục 9") đã sửa thành "xem buổi thực hành, mục 9".

## Vấn đề bắt buộc sửa (blocking)
Không còn vấn đề blocking nào trong phạm vi kiểm tra của phiên này.

## Góp ý nên sửa (non-blocking)
1. **[Mục 3.4, dòng 77]** Bài giảng viết "notebook thường chạy tối đa 12 giờ". FAQ nói giới hạn này áp dụng cho bản miễn phí. Đề xuất: ghi rõ "bản miễn phí". Cũng nên sửa "Google không công bố hạn mức GPU". FAQ nói Google không công bố các giới hạn sử dụng, và loại GPU/TPU có sẵn thay đổi theo thời gian. Đề xuất: "Google không công bố các giới hạn sử dụng (trong đó có quota GPU); loại GPU/TPU có sẵn thay đổi theo thời gian [W17, mục "Resource Limits"]".
2. **[Mục 3.1, bảng, dòng 48; và dòng 31]** Khẳng định "máy tự tìm quy luật từ dữ liệu" được gắn [S01, Module 1.3]. Định nghĩa này nằm ở Module 1.1 (dòng 33). Module 1.3 chỉ nói về các nhóm thuật toán và đánh giá. Đề xuất: đổi thành [S01, Module 1.1].
3. **[Mục 3.5, dòng 80]** "NumPy cung cấp kiểu mảng nhiều chiều `ndarray`" được gắn [S01, Module 1.2]. S01 không có từ "ndarray" (đã tìm, không có kết quả). S01 chỉ nói "tính toán mảng đa chiều hiệu năng cao". Đề xuất: ghi "mảng đa chiều" theo đúng S01, hoặc thêm cờ `[Cần bổ sung tài liệu: ...]` cho thuật ngữ `ndarray`.
4. **[Đề cương mục 5, bảng tuần 1, dòng 59]** Bài giảng cite [W17] cho phần Colab, nhưng cột "Tài liệu" của tuần 1 chỉ ghi `[S01, Module 1.1–1.2]`. Đề xuất: thêm [W17] vào cột tài liệu tuần 1 để khớp với bài giảng (cần giảng viên duyệt thay đổi đề cương).
5. **[Mục 7, Đáp án gợi ý, dòng 169]** Đáp án gợi ý được đặt trong cùng file bài giảng. Nếu file này phát cho sinh viên thì đáp án bị lộ. Đề xuất: tách đáp án sang file dành cho giảng viên, xem câu hỏi 5.
6. **[Mục 5, dòng 149]** Hai dòng "Đáp án gây nhầm ở câu 1 trắc nghiệm" lấy trực tiếp từ câu hỏi trắc nghiệm của S01. Đề cương (mục 7.3) nói quiz tuần 3 là cải biên từ trắc nghiệm S01 với đáp án xáo trộn. Đề xuất: giảng viên xác nhận quiz tuần 3 không dùng nguyên văn câu 1 S01.

## Câu hỏi cho giảng viên (cần con người quyết)
1. **Nguồn cho lõi NumPy (mục 3.5, Ví dụ 2–3, mục 5, mục 6).** Hiện có 10 chỗ ghi `[Cần bổ sung tài liệu: ...]`, gồm ndarray, shape/ndim/size/dtype, vectorization, broadcasting, aggregation theo `axis`, boolean indexing. Đây là phần cốt lõi của CLO2 và không có nguồn trong `S01`. Giảng viên chọn: (a) chấp nhận bài giảng với các chỗ này cho đến khi bổ sung nguồn, hoặc (b) đưa W18 (NumPy absolute beginners) vào đề cương mục 8.3 và bảng tuần 1. Lưu ý: W18 đã có trong `registry.json` với ghi chú "đã mở trang gốc 2026-12-15", nhưng chưa có trong mục 8.3 của đề cương.
2. **Thời lượng kiểm tra đầu vào Python.** Bài giảng ghi 15 phút (mục 9, dòng 194). Đề cương mục 1 ghi 15–20 phút. Giảng viên chọn một giá trị và cập nhật cả hai nơi.
3. **Công thức tích vô hướng và trung bình cộng (mục 3.5, dòng 88–102).** Hiện không có nguồn toán nào trong S01 cho hai công thức này. Câu "`mean()` thực hiện đúng công thức này" cũng chưa có nguồn NumPy. Giảng viên chọn: giữ kèm nguồn toán, hoặc bỏ, vì đề cương ghi vector và ma trận chỉ "ở mức dùng thư viện".
4. **Lịch LAB-01.** Buổi TH (mục 9, dòng 196) và điều kiện ở dòng 200 phụ thuộc LAB-01 chưa được lập. Giảng viên quyết LAB-01 được lập và công bố trước buổi TH nào. Nếu không kịp, phương án thay thế cho khung 50–80 phút là gì.
5. **Đáp án gợi ý và file phát cho sinh viên** (góp ý 5): đáp án có nằm trong bản phát cho sinh viên không.
