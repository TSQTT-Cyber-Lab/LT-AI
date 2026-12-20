# Phản biện FIN-01 — lần 3
VERDICT: PASS
Điểm: chính xác 5/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi: phần sửa sau lượt 2 (`git diff 09dd40b 9ab7db4`: `tuan-10.md` 1 dòng, 4 tệp `exports/*.docx`), kiểm bằng python-docx và đọc thô `word/document.xml`.

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
1. Giữ ghi chú 5 lượt 2: DOCX vẫn dùng định dạng mặc định của pandoc (chưa theo mẫu trình bày của trường), sơ đồ Mermaid vẫn là khối mã. Giảng viên cần biết khi dùng bản xuất.
2. Góp ý 3–5 lượt 1 (tuần 14, lab-14) vẫn chưa xử lý, không chặn.

## Kết quả kiểm tra
- Blocking 1 lượt 2 (tiêu đề hỏng mã hoá): **đã xử lý**. Đoạn Title và `core_properties.title` của 4 tệp: "Bài giảng học phần Lập trình AI (tuần 1–15)", "Đề cương chi tiết học phần Lập trình AI", "Ma trận tổng hợp CLO học phần Lập trình AI", "MẬT: Ngân hàng đánh giá A1, A2, A3 (có đáp án)". Không còn U+FFFD ở đoạn văn, ô bảng, header/footer (python-docx) và không còn byte `EF BF BD` trong mọi phần `.xml` của cả 4 gói.
- Góp ý 1 lượt 2 (danh sách đáp án dồn đoạn): **đã xử lý**. Không còn đoạn thường nào chứa "- Câu n: … - Câu m:" hay mẫu "…: - x … - y"; 4 đoạn dài nhất (2.520–3.664 ký tự) đều là kiểu Source Code. Bài giảng đủ 15 Heading 1 "Tuần 1" … "Tuần 15".
- Góp ý 2 lượt 2 (`$= $` ở `tuan-10.md`): **đã xử lý**. Dòng 98 nay "$d_{head}$ là số chiều mỗi head (thường bằng `hidden_size` chia cho số head Q)", đúng nghĩa (head_dim = hidden_size / num_attention_heads). Ký tự `$` duy nhất còn trong văn bản bài giảng nằm trong khối mã Dockerfile, hợp lệ.
- Góp ý 3 lượt 2 (MẬT ở header): **đã xử lý**. Ngân hàng đánh giá có 1 section, header "MẬT: chỉ dành cho giảng viên", không bật trang đầu khác hay chẵn/lẻ khác, nên áp cho mọi trang.
- Góp ý 4 lượt 2 (mục lục): **đã xử lý**. Đoạn kiểu TOCHeading ở bài giảng và đề cương là "Mục lục" (chuỗi "Table of Contents" còn lại chỉ là thuộc tính `docPartGallery`, không hiển thị); ma trận tổng hợp không có mục lục.
- `python scripts/verify.py FIN-01`: PASS (2 ✓, 0 lỗi, 0 cảnh báo).

## Câu hỏi cho giảng viên (cần con người quyết)
- Như lượt 2: có cần bản DOCX theo mẫu trình bày của trường (font, lề, quốc hiệu) trước khi dùng chính thức không.

---

# Phản biện FIN-01 — lần 2
Điểm: chính xác 5/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 3/5

Phạm vi: chỉ phần sửa sau lượt 1 (`git diff fb78b10 HEAD`: `tuan-15.md`, `curriculum/00-syllabus/ma-tran-tong-hop.md`, 4 tệp `exports/*.docx`), không xét `syllabus-backlog.json`, `course-progress.md`.

## Vấn đề bắt buộc sửa (blocking)
1. [cả 4 tệp `exports/*.docx`, đoạn đầu tiên kiểu Title và `docProps/core.xml` → `dc:title`] Tiêu đề tài liệu bị hỏng mã hoá không khôi phục được: python-docx đọc ra "B��i gi���ng h���c ph���n L���p tr��nh AI (tu���n 1���15)", "����� c����ng chi ti���t…", "Ma tr���n t���ng h���p CLO…", "M���T: Ng��n h��ng ����nh gi�� A1, A2, A3 (c�� ����p ��n)"; trong `word/document.xml` là chuỗi byte `EF BF BD` (U+FFFD) thay cho mọi ký tự tiếng Việt có dấu. Đây là dòng đầu tiên người đọc thấy ở mọi sản phẩm xuất, và chữ "MẬT" trong tiêu đề ngân hàng đánh giá bị vỡ (Heading 1 "TÀI LIỆU MẬT…" ngay dưới vẫn đúng). Nội dung thân văn bản không bị ảnh hưởng. Nguyên nhân có thể là tiêu đề truyền qua `-M title=…`/biến môi trường không ở UTF-8. Đề xuất: truyền tiêu đề bằng khối YAML hoặc tệp `--metadata-file` mã hoá UTF-8, xuất lại 4 DOCX, kiểm bằng python-docx rằng đoạn Title và `dc:title` không còn U+FFFD.

## Góp ý nên sửa (non-blocking)
1. [`exports/lap-trinh-ai-bai-giang.docx`, đáp án câu ôn tập tuần 4–15 và một đoạn "Phân tích." tuần 14] 13 danh sách gạch đầu dòng bị dồn thành một đoạn dài ("Đáp án gợi ý (…): - Câu 1: … - Câu 2: …"; đoạn tuần 15 dài 1.277 ký tự, 9 công thức OMML vẫn còn) vì trong Markdown dòng in đậm đứng ngay trên danh sách, không có dòng trống. Nội dung đủ nhưng khó đọc. Đề xuất: thêm dòng trống trong nguồn hoặc xuất với `-f markdown+lists_without_preceding_blankline`; làm cùng lúc với blocking 1.
2. [`tuan-10.md` dòng 98] `$= $` (khoảng trắng trước `$` đóng) không được pandoc nhận là công thức, DOCX hiện nguyên "$= $". Lỗi nhỏ, sửa thành `$=$` hoặc viết chữ.
3. [ngân hàng đánh giá] Dấu MẬT chỉ có ở tiêu đề và Heading 1 đầu tài liệu; header/footer trống. Nên thêm "MẬT" vào header mọi trang (đúng ý "đánh dấu MẬT" khi in rời từng phần).
4. Mục lục tự sinh có tiêu đề tiếng Anh "Table of Contents"; nên đặt `toc-title: Mục lục`.
5. Ghi chú (không chặn): DOCX dùng định dạng mặc định của pandoc vì phiên không có skill `doc-format` (`course-next.md` bước 3 yêu cầu dùng skill này), nên chưa theo quy phạm trình bày của trường; các sơ đồ Mermaid hiện dưới dạng khối mã (27 khối trong bài giảng, 1 trong ngân hàng đánh giá), không phải hình vẽ. Giảng viên cần biết khi dùng bản xuất.

## Kết quả kiểm tra
- Blocking 1 lượt 1 (đáp án câu 6 tuần 15): **đã xử lý**. `tuan-15.md` dòng 362 nay ghi "trường vừa là nhà cung cấp (điểm b) vừa là bên triển khai (điểm c), khớp vai trò ở câu 5 [W148, tr.13]", nhất quán với câu 5 (công ty: nhà phát triển; trường: nhà cung cấp và bên triển khai) và với Điều 3 khoản 4, Điều 15 khoản 1 điểm b, c Luật 134/2025 theo W148 (đã đối chiếu ở lượt 1). Bản DOCX bài giảng chứa đúng câu mới.
- Blocking 2 lượt 1: **đã xử lý**. Ma trận ở `curriculum/00-syllabus/ma-tran-tong-hop.md`, bản ở gốc đã bỏ, không còn chỗ dẫn đường dẫn cũ (trừ lịch sử trong review/progress). `exports/` có 4 tệp: đề cương (62 đoạn, 10 bảng, đủ mục 1–10), bài giảng (15 Heading 1 "Tuần 1 …" đến "Tuần 15 …", 82 bảng, 1.502 công thức OMML, chỉ 1 chỗ `$` thô ở góp ý 2), ngân hàng đánh giá (76 bảng, 199 công thức; có đề, rubric, đáp án/hướng dẫn chấm, ma trận cho A1 (Quiz 1–5, đáp án Phần I), A2 (Mã đề A, B, đáp án mục 1–4), A3 (đề, rubric, hướng dẫn chấm, phiếu vấn đáp); có dòng "TÀI LIỆU MẬT"), ma trận tổng hợp (6 bảng). Không bảng nào có hàng lệch số cột.
- Hai góp ý ma trận lượt 1: **đã sửa** (mục 3.2 số 3 ghi "Ghi chú ở `lab-14/README.md` dòng 6 đã cập nhật trong FIN-01"; đoạn sau bảng 3.2 đổi thành "Đã đồng bộ trong FIN-01"). Góp ý 3–5 lượt 1 (tuần 14, lab-14) chưa thấy thay đổi, vẫn là không chặn.
- `python scripts/verify.py FIN-01`: PASS (2 ✓, 0 lỗi, 0 cảnh báo).

## Câu hỏi cho giảng viên (cần con người quyết)
- Có cần bản DOCX theo mẫu trình bày của trường (font, lề, quốc hiệu) trước khi dùng chính thức không; nếu có, cần cung cấp skill `doc-format` hoặc tệp mẫu `reference.docx`.

---

# Phản biện FIN-01 — lần 1
Điểm: chính xác 3/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi: phần sửa dồn của FIN-01 (`git diff 80ad71b HEAD -- curriculum ma-tran-tong-hop.md`, danh sách `/tmp/fin01-fixes.md`), không xét `syllabus-backlog.json`.

## Vấn đề bắt buộc sửa (blocking)
1. [`curriculum/01-lectures/tuan-15.md`, đáp án câu 6, dòng 362] Đáp án mới ghi "trường là bên triển khai (điểm c), công ty là nhà cung cấp (điểm b)". Mâu thuẫn với đáp án câu 5 ngay trên (dòng 361: "công ty: nhà phát triển; trường: nhà cung cấp (dùng dưới tên trường) và bên triển khai") và với định nghĩa Điều 3 khoản 4 Luật 134/2025 (nhà cung cấp là bên đưa hệ thống ra thị trường hoặc vào sử dụng dưới tên, thương hiệu của mình; đã đối chiếu W148, WebFetch 2026-12-20, bản lưu đệm cùng ngày, tr.5–6). Câu 6 nói rõ "trợ lý ở câu 5", nên công ty là nhà phát triển, không có nghĩa vụ giải trình theo điểm b. Đề xuất: "trường vừa là nhà cung cấp (điểm b) vừa là bên triển khai (điểm c); công ty là nhà phát triển".
2. [`ma-tran-tong-hop.md` đặt ở thư mục gốc] `python scripts/verify.py FIN-01` báo ✗ "Có ma trận tổng hợp…" vì `verify.py` (dòng 210) tìm `curriculum/00-syllabus/ma-tran-tong-hop.md`; đồng thời ✗ "Có file xuất DOCX/PDF trong exports/ (0)" (chưa có thư mục `exports/`, `output` của hạng mục là `exports/`). Theo CLAUDE.md, FIN-01 không thể `done` khi verify còn ✗. Đề xuất: chuyển (hoặc đặt bản chính) ma trận vào `curriculum/00-syllabus/`, cập nhật các chỗ dẫn đường dẫn; hoàn thành bước xuất DOCX vào `exports/` trước lượt phản biện sau.

## Góp ý nên sửa (non-blocking)
1. [`ma-tran-tong-hop.md` mục 3.2, số 3] Ghi "ghi chú ở `lab-14/README.md` dòng 6 … nay đã cũ, cần bỏ câu đó", nhưng chính FIN-01 đã sửa dòng 6 (nay: "Ví dụ 3 của bài giảng nay cũng dùng `from app.guard import ...`"). Cập nhật trạng thái.
2. [`ma-tran-tong-hop.md`, đoạn sau bảng 3.2] "Đã đồng bộ từ trước (không tính vào 15 chỗ trên): `tuan-04.md` mục 9 …; `tuan-05.md` mục 9 …" — diff cho thấy hai mục này được sửa trong FIN-01, không phải "từ trước". Sửa cách ghi.
3. [`tuan-14.md` dòng 237, 298] Hai khối thử `from guard import` của Ví dụ 1, 2 hợp ngữ cảnh (đã chạy: cả khi đặt cạnh `guard.py` lẫn `python app/t1.py` từ gốc đều chạy vì thư mục của script nằm trên `sys.path`), nhưng nên thêm một vế "chạy trong thư mục chứa `guard.py`" để sinh viên không nhầm với bố cục package ở Ví dụ 3, 6.
4. [`lab-14/solution/dap-an-bao-cao.md` câu 4] "kéo p50 xuống: Có 17 yêu cầu…" — viết hoa sau dấu hai chấm giữa câu; số liệu đã tính lại khớp (17 có gọi LLM, 15 thành công, p50 760 ms, p95 ≈1228 ms, 503/504 có 0 token).
5. [`lab-14` quy tắc `CACHE_SAI_THU_TU`] Regex `(?:^|\s)(?:-r|--requirement)(?:\s|=|$)` không nhận dạng dạng dính `-rrequirements.txt` hay `RUN` dạng exec; README ghi "kèm tuỳ chọn -r hoặc --requirement" nên không sai, có thể nêu rõ giới hạn trong README.

## Kết quả kiểm tra
- Bài giảng: các sửa ở tuần 2, 3, 4, 5, 6, 7, 8, 10, 12, 14 đúng; mức Bloom mới (tuần 2 câu 7 CLO2·3, tuần 8 câu 3 CLO1·2, tuần 12 câu 10 CLO5·5) khớp trần `clo.json`. Tuần 15: Điều 38 khoản 2 (kể cả ngoại lệ, tr.36–37), Điều 20 khoản 6 điểm b ("thuộc cơ quan, tổ chức đó", tr.25) khớp W150; Điều 15 khoản 1 điểm b, c khớp W148 tr.13 (WebFetch, cả hai là bản lưu đệm 2026-12-19/20, công cụ báo thấy toàn văn, chỉ trả trích đoạn ≤125 ký tự). Tuần 8: `alpha`, `C` deprecated từ 1.10, `alpha` ≡ `C=1/alpha` khớp chữ ký `LogisticRegression` trên máy (sklearn 1.10.0: `alpha=1.0, C='deprecated'`, cảnh báo khi đặt `C`) và W164 (bản lưu đệm 2026-12-19). Tuần 14 Ví dụ 3: dựng `/tmp` (app/__init__.py, app/guard.py = Ví dụ 1 + Ví dụ 2, eval_an_toan.py ở gốc), in đúng 7 dòng như bài, mã thoát 1.
- Lab 01, 09, 10, 11, 12, 13, 14: solution PASS 100% (test bắt buộc 21/33/37/35/45/33/34, toàn bộ 27/40/45/39/49/37/36+1 skip); starter FAIL toàn bộ test bắt buộc; số hàm test bắt buộc không đổi so với 80ad71b, khớp README; thang A không đổi. Đột biến tự viết (9, chép lab sang /tmp): lab-01 bỏ kiểm 0 hàng; lab-11 regex một chữ số, nguồn theo thứ tự xuất hiện; lab-12 `strip()` câu từ chối, đếm trên danh sách thay vì tập; lab-13 bỏ `name` của ToolMessage, chọn τ lớn khi hoà; lab-14 coi 3xx là thành công, bỏ điều kiện `-r` — tất cả bị bắt đúng test. Quy tắc `CACHE_SAI_THU_TU` mới khớp giữa README bảng 4a, docstring starter/solution, mã nguồn và bộ đọc độc lập test 4b. Bộ dữ liệu hoà ngưỡng mới của lab-13 không trùng `du_lieu/evals_handoff.json`.
- A2: 20/40/30 phút nhất quán ở `spec.json` (phần 20/40/30; câu 8+7+5, 10+7+13+10, 20+10), `de-bai.md`, `README.md`, `huong-dan-coi-thi.md`, `tao_notebook.py`, 2 notebook khung, 2 notebook lời giải, `tuan-08.md` mục 9; khớp đề cương 7.3 (dòng 131).
- `ma-tran-tong-hop.md` mục 2.1: tính lại bằng Python từ ba `spec.json` khớp mọi ô (CLO1 12,32; CLO2 15,69; CLO3 14,55; CLO4 10,55; CLO5 14,38; CLO6 30,51; ước lượng chia đều 4,71/2,31/3,05/2,58/2,34/3,01). Số test ở mục 1 khớp số đã chạy. Các mục đánh "đã xử lý" (1, 3 phần đầu, 4, 5, 6, 15) đã xử lý thật.
- `python scripts/verify.py all`: 33 PASS, 15 FAIL — cả 15 là SLD-01…15 (✗ "Đã ghi link thiết kế Canva", có từ trước, `canva.enabled=false`, ngoài phạm vi sửa); `all` không gồm FIN-01. `verify.py FIN-01`: FAIL 2 ✗ (blocking 2).

## Câu hỏi cho giảng viên (cần con người quyết)
- Không có câu hỏi mới ngoài mục 5 của `ma-tran-tong-hop.md`.
