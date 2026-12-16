# Phản biện LEC-01 — lần 2
VERDICT: REVISE
Điểm: chính xác 4/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 3/5

Ghi chú về kiểm tra tự động: `python scripts/verify.py LEC-01` không chạy được trong phiên phản biện này (lệnh Bash bị từ chối quyền), nên chưa có kết quả ✓/✗. Phải chạy trong phiên chính trước khi đặt `done`. Điều kiện PASS chưa đủ nếu chưa có kết quả này.

Đã kiểm tra lại: `curriculum/01-lectures/tuan-01.md` (bản sửa), `curriculum/00-syllabus/de-cuong-chi-tiet.md` (mục 5, 7, 8), `clo.json`, `sources/registry.json`, `sources/md/S01-giao-trinh-lap-trinh-ai.md`. Mở lại trực tiếp W17 (Colab FAQ) và W18 (NumPy absolute beginners) qua WebFetch để đối chiếu nguyên văn. Không đọc bản nháp hay nhận định trung gian của maker.

## Kiểm tra blocking vòng 1
1. **Mục 2, câu tiên quyết dẫn [S01, Module 1.2]** — Đã xử lý. Câu nay trích đề cương học phần (tuần 1), không trích S01. Mục 9 (TH, 10–25) có dòng về sinh viên chưa đạt tự học bù. Đạt.
2. **Mục 3.4, W17 (Colab FAQ)** — Xử lý một phần.
   - (a) Câu "mã chạy trên máy ảo riêng của tài khoản": nguyên văn FAQ ở mục **"Using Colab"** ("Code is executed in a virtual machine private to your account."). Đúng như bản sửa.
   - (b) Nhận định vòng 1 cho rằng câu "nên dùng runtime tiêu chuẩn" không có trong FAQ là **sai**. FAQ mục **"Resource Limits"** có: "we recommend switching to a standard runtime if you are not utilizing the GPU." Tác giả đã bỏ câu này. Việc bỏ là chấp nhận được, nhưng lý do không phải là thiếu căn cứ; đã ghi nhận để không lặp lại nhận định sai này.
   - (c) "12 giờ" và "hết thời gian chờ khi không hoạt động": đúng nguyên văn ("notebooks can run for at most 12 hours"; "Runtimes will time out if you are idle") ở mục "Resource Limits". Đúng như bản sửa.
   - (d) "Google không công bố hạn mức GPU, loại GPU thay đổi theo thời gian": đúng ("Colab does not publish these limits"; "vary over time"). Đúng như bản sửa.
   - Còn lại: (i) đoạn đầu mục 3.4 (định nghĩa Colab) được trích [W17, mục "Using Colab"], nhưng FAQ đưa định nghĩa này ở mục **"The Basics"** ("Colab is a hosted Jupyter Notebook service that requires no setup to use"; "without having to download, install, or run anything"). Đây là lỗi trích mục (xem blocking 2 bên dưới). (ii) Việc W17 có được dùng làm căn cứ vẫn chưa được giảng viên quyết (xem blocking 1 và câu hỏi 1).
3. **Mục 5, hai dòng có placeholder "[Cần bổ sung tài liệu … NotebookLM chưa chạy …]"** — Đã xử lý. Không còn placeholder hay cụm "NotebookLM chưa chạy" trong `tuan-01.md`. Hai dòng được thay bằng khẳng định có trích W18. Đối chiếu nguyên văn W18: "data * data" cho `[1, 4]`, đúng với khẳng định. Đạt.
4. **Mục 7, câu 7 gắn "Bloom 4" trái `clo.json`** — Đã xử lý. Câu 7 nay ghi "*(CLO1 · Bloom 2)*" với động từ "xác định / giải thích". Đáp án gợi ý khớp [S01, Module 4.4] (thiên kiến bắt nguồn từ dữ liệu huấn luyện) và [S01, Module 1.3] (sai số đo bằng chỉ số). Khớp `clo.json` CLO1 bloom_level 2. Đạt.
5. **Mục 3.1 khẳng định không nguồn** — Đã xử lý phần chính. Đã bỏ "quy tắc phình to, khó bảo trì". "Cần dữ liệu có nhãn" trích đúng [S01, Module 1.3] ("Huấn luyện trên dữ liệu đã gán nhãn"). "Quy tắc tay dễ giải thích" được ghi là nhận định sư phạm của giảng viên. Phần còn lại ghi ở góp ý non-blocking 2. Đạt về cơ bản.

## Vấn đề bắt buộc sửa (blocking) — còn lại
1. **[Mục 3.4 (đoạn "Google Colab là dịch vụ…"), mục 6 (gạch đầu dòng thứ 3), frontmatter `sources`; đề cương mục 8.3]** Bài giảng vẫn dùng W17 làm căn cứ cho 4 khẳng định (định nghĩa Colab, VM riêng, 12 giờ, hết thời gian chờ, hạn mức GPU). Bằng chứng: `tuan-01.md` dòng 77 và 156; đề cương dòng 159 ghi W17 là "Chưa xác minh, chỉ gợi ý tham khảo, không dùng làm căn cứ kiến thức", và dòng 3 của đề cương quy định tương tự. Nội dung FAQ đã được xác nhận đúng (xem mục 2 kiểm tra vòng 1), nhưng quy định của đề cương chưa thay đổi. Đây là quyết định của giảng viên (câu hỏi 1). Đề xuất: (a) nếu giảng viên đưa W17 vào mục 8.3 là "đã mở trang gốc, ngày 2026-12-15" thì sửa 8.3 của đề cương và giữ nội dung; (b) nếu không thì bỏ các khẳng định dựa trên W17 và thay bằng `[Cần bổ sung tài liệu: …]`. Maker không thể tự giải quyết điểm này.
2. **[Mục 3.4, đoạn đầu]** Trích sai mục của W17. Bằng chứng: câu "Google Colab là dịch vụ Jupyter Notebook chạy trên đám mây, không cần cài đặt" được gắn `[W17, mục "Using Colab"]`, nhưng nguyên văn định nghĩa nằm ở mục **"The Basics"** ("Colab is a hosted Jupyter Notebook service that requires no setup to use"). Đề xuất: đổi thành `[W17, mục "The Basics"]` cho định nghĩa, giữ `[W17, mục "Using Colab"]` cho câu VM. Lỗi này là trích dẫn sai mục, sửa được ngay mà không cần quyết định của giảng viên. Lưu ý: nếu blocking 1 được giải quyết theo hướng (b) thì câu này cũng phải bỏ.
3. **[Frontmatter `sources`, mục 8, đề cương mục 8.3 và bảng tuần 1]** W18 không đồng bộ. Bằng chứng: frontmatter bài giảng ghi `sources: [S01, W17, W18]` và mục 8 có [W18]; đề cương mục 8.3 không liệt kê W18 trong danh sách "Đã mở trang gốc" và bảng tuần 1 chỉ ghi `[S01, Module 1.1–1.2]`. Nội dung W18 đã được xác nhận khớp với các khẳng định trong mục 3.5 và Ví dụ 2–3 (đã mở trang gốc theo registry, 2026-12-15). Đề xuất: giảng viên quyết định bổ sung W18 vào 8.3 và bảng tuần 1 (đề xuất của phản biện), hoặc bỏ các khẳng định dựa trên W18. Cùng quyết định với câu hỏi 2.

## Góp ý nên sửa (non-blocking)
1. **[Mục 3.5, đoạn "Vectorization"]** Viết "các phép `+`, `-`, `*`, `/` áp dụng cho từng phần tử, không cần viết vòng lặp [W18, mục "Basic array operations"]". Trang W18 không nói "không cần viết vòng lặp"; trang chỉ nói "Basic operations are simple" và đưa ví dụ `data * data`, `data / data`. Khẳng định theo phần tử là đúng với NumPy, nhưng phần "không cần vòng lặp" chưa có căn cứ nguyên văn. Đề xuất: bỏ cụm này hoặc đưa vào mục 4 như nhận định sư phạm có ví dụ `2*x+1`.
2. **[Mục 3.1, bảng cột "Đầu ra"; Ví dụ 1, bước 3]** "Có thể sai số" chưa có nguồn cụ thể. "cần đánh giá sai số bằng các chỉ số … trước khi triển khai [S01, Module 1.3]" mở rộng hơn nguyên văn: Module 1.3 nói về chọn chỉ số đánh giá và kiểm định chéo, không nói "trước khi triển khai". Đề xuất: bỏ "trước khi triển khai" hoặc ghi là nhận định sư phạm.
3. **[Mục 1, gạch đầu dòng 5; mục 3.5; Ví dụ 3, nhận xét]** Thuật ngữ *aggregation* chưa có giải nghĩa tiếng Việt lần đầu (CLAUDE.md mục 4). Đề xuất: *aggregation (tổng hợp theo trục)* ở lần xuất hiện đầu tiên.
4. **[Mục 9, TH 10–25]** Thời lượng kiểm tra đầu vào: bài giảng ghi 15 phút, đề cương mục 1 và bảng tuần 1 ghi 15–20 phút (xem câu hỏi 3).
5. **[Mục 3.5, công thức tích vô hướng và trung bình]** Chưa có nguồn toán. Xem câu hỏi 4.
6. **[Mục 5, hai dòng cuối bảng, cột "Cách nhận biết"]** Cụm "Phương án nhiễu trong câu hỏi ôn tập S01 Chương 1" là thuật ngữ nội bộ. Đã đối chiếu: nội dung đúng với S01 Chương 1 (câu 1, phương án A và D). Đề xuất: viết "đáp án gây nhầm ở câu 1 trắc nghiệm, Chương 1 của S01 (phương án A, D)".
7. **[Mục 9, câu cuối]** "Nội dung bài thực hành chi tiết nằm ở bài thực hành tuần 1 (LAB-01)": LAB-01 chưa có trong `curriculum/02-labs/`. Đề xuất: ghi "(LAB-01, hạng mục lab chưa lập)" để không hiểu là tài liệu đã có.
8. **[Frontmatter `duration`]** Khác mẫu `templates/lecture.md` nhưng có chú thích quy ước giờ; chấp nhận được. Giữ, và thống nhất với đề cương khi giảng viên quyết định quy ước giờ (đề cương mục 10, điểm xác nhận 1).

## Đã kiểm tra và không có lỗi (vòng 2)
- Số liệu Ví dụ 2 (`[3,5,7,9]`, `[[11,22,33],[14,25,36]]`) và Ví dụ 3 (tổng 38.5; trung bình ≈ 6.42; lọc `[7.5, 8.5, 6.0, 9.0]`; đếm 4; tỉ lệ 66.7%) đúng.
- `b.sum(axis=0)` = [3, 3] (cộng theo cột), `axis=1` = [2, 4] (cộng theo hàng), đúng với W18 và mục 3.5.
- Đáp án câu 4 (shape (2, 2), ndim 2, sum axis=0 = [4, 6], axis=1 = [3, 7]) và câu 5 (`[-2, 1, 4, 7, 10]`) đúng. Câu 6 đúng.
- Mục 3.5 khớp nguyên văn W18: định nghĩa array (cùng kiểu, kích thước cố định, hình chữ nhật), broadcasting (bằng nhau hoặc bằng 1; `ValueError`), boolean indexing `a[a < 5]` cho `[1 2 3 4]`.
- Mục 3.1, khẳng định "cần dữ liệu có nhãn": khớp [S01, Module 1.3]. Ví dụ 1 và mục 5 dòng "AI, ML, DL": khớp [S01, Module 1.1].
- Mục 9: LT 100 phút (0–10, 10–30, 30–50, 50–65, 65–85, 85–100) và TH 100 phút (0–10, 10–25, 25–50, 50–80, 80–95, 95–100) liền mạch, tổng 200 phút khớp 2 giờ LT + 2 giờ TH của `clo.json` và đề cương tuần 1.
- CLO và Bloom trong mục 1 (CLO1 Bloom 2, CLO2 Bloom 3) khớp `clo.json`. Các câu 1–6 khớp CLO2 hoặc CLO1 đúng Bloom.
- Công thức LaTeX và sơ đồ Mermaid không có lỗi cú pháp rõ ràng.

## Câu hỏi cho giảng viên (cần con người quyết)
1. **W17 (Colab FAQ):** Chọn một trong hai hướng. (a) Đưa W17 vào đề cương mục 8.3 là "đã mở trang gốc, ngày 2026-12-15" (phản biện đã xác nhận bốn khẳng định trong FAQ, cần sửa trích mục như blocking 2), rồi giữ nội dung. (b) Không dùng W17 làm căn cứ, bỏ hoặc thay các khẳng định dựa trên W17. Đây là blocking 1.
2. **W18 (NumPy absolute beginners):** Đưa W18 vào mục 8.3 "đã mở trang gốc" và bảng tuần 1 của đề cương không? Nội dung đã được đối chiếu và khớp. Đây là blocking 3.
3. **Thời lượng kiểm tra đầu vào Python:** 15 phút (bài giảng) hay 15–20 phút (đề cương)?
4. **Công thức tích vô hướng và trung bình cộng (mục 3.5):** giữ (kèm nguồn toán, ví dụ giáo trình toán hoặc tài liệu NumPy) hay bỏ, vì đề cương ghi "vector, ma trận ở mức dùng thư viện"?

## Kết luận vòng 2
- Blocking vòng 1 đã xử lý: 1, 3, 4, 5 (đạt); 2 xử lý một phần (phần nội dung đã đúng, còn quyết định của giảng viên và lỗi trích mục).
- Blocking còn lại: 3 (B1 quyết định W17; B2 trích sai mục W17; B3 đồng bộ W18).
- Maker có thể tự xử lý ngay B2 và góp ý 1–3, 6–7 mà không cần giảng viên. B1 và B3 chờ quyết định của giảng viên (câu 1, 2). Không đặt PASS trước khi verify.py chạy được và có kết quả không có ✗.
