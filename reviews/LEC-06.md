# Phản biện LEC-06 — lần 5

VERDICT: REVISE
Điểm: chính xác 4/5 · căn chỉnh 3/5 · sư phạm 3/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi đọc: `curriculum/01-lectures/tuan-06.md` (bản lượt 6, 323 dòng); `curriculum/01-lectures/code/tuan-06/mock_llm.py`; `curriculum/00-syllabus/clo.json` (CLO3, A2); `curriculum/00-syllabus/de-cuong-chi-tiet.md` (dòng 64 tuần 6, dòng 121, 131 A2, dòng 181); `sources/registry.json` (S01, W09, W43, W44); `sources/md/S01-giao-trinh-lap-trinh-ai.md` (dòng 131, 149–154, 183, 218–219); `curriculum/01-lectures/tuan-04.md` (mục 3.1); `syllabus-backlog.json` (LAB-06); mục "Phản hồi của tác giả" lượt 4 của file này.

Kết quả tự động: `python scripts/verify.py LEC-06` chạy được trong phiên này: PASS, 0 lỗi, 1 cảnh báo (5 placeholder `[Cần bổ sung…]`). Lệnh `python -I curriculum/01-lectures/code/tuan-06/mock_llm.py` chạy được, cho đúng 6 đầu ra như mô tả. Khối mã Ví dụ 5 (lấy từ mục 4 của bài, kể cả phần định nghĩa nhánh demo nhưng không gọi nhánh này) chạy được khi mock nằm cùng thư mục, in đúng `{'so_tien_vnd': 1250000, 'thoi_gian': '09:30', 'noi_dung': 'thanh toán học phí'}`; biến `PROMPT` trùng từng ký tự với `PROMPT_GIAO_DICH` trong mã mock; sửa một ký tự thì mock trả chuỗi `[mock_llm]`. Các kiểm tra mã trên là thực chạy, không phải đọc suy luận như lần 3–4.

## Đối chiếu blocking lượt 4

| # | Nội dung lượt 4 | Trạng thái lượt 5 |
|---|---|---|
| 1 | §9 mâu thuẫn đề cương: TH "thiết kế chuỗi 3 prompt" đổi thành "chạy chuỗi cố định"; mục tiêu, §3.5, Câu 5, đề cương mục 5 tuần 6 (dòng 64) và mục 7.3 Phần 3 (dòng 131) | Đã xử lý phần lớn: mục tiêu 3–4 (dòng 20–21) đổi động từ; §3.5 có mục "Giới hạn của mock_llm" (dòng 92); §9 viết lại (dòng 312–320); Câu 5 chuyển thành thiết kế trên giấy (dòng 273) với đáp án đúng theo mock thực tế; dòng 64 đề cương và dòng 131 A2 đã ghi chuỗi cố định. **Còn sót hai điểm mới, xem blocking 1 và 2.** |

Các góp ý non-blocking lượt 4 (a)–(e) đã kiểm lại: (a) nhãn `[Cần kiểm chứng]` đã đổi thành ghi chú demo (dòng 77, 216); (b) trích `[W09; W43]` có ở dòng 69; (c) zero-shot có trích `[S01, Chương 2, Câu hỏi ôn tập]` (dòng 52), vế Softmax "sinh xác suất token" đã bỏ (dòng 27); (d) mục tiêu 4 đổi thành "Sử dụng và giải thích" (dòng 21); (e) §1 ghi "CLO3 được đánh giá đủ sau tuần 6–7" (dòng 12). Các mục "Chưa xử lý" của lượt 4 vẫn còn (xem non-blocking và câu hỏi).

Phản hồi của tác giả (lượt 4) về mục 9, mục 3.5, bảng thời gian 0–100 phút (LT và TH đều đủ 100 phút, kiểm lại được), đáp án Câu 4 (31), Câu 5 (`Expecting value: line 1 column 1 (char 0)`, đã kiểm bằng chạy thử) và Câu 6 (`Thiếu khóa: con_hang`) là đúng khi đối chiếu với mã.

## Kiểm tra trích dẫn ngẫu nhiên (đối chiếu trực tiếp `sources/md/S01`, 7 mục)

- [S01, Chương 2, Module 2.3]: 4 thành phần prompt, Few-shot, CoT & ToT, ReAct, Prompt Chaining (S01 dòng 149–154): khớp.
- [S01, Chương 2, Bài thực hành, tiêu chí 2 và 3] (S01 dòng 218–219): khớp, gồm "JSON hợp lệ 100%, parse được bằng code Python".
- [S01, Chương 2, Câu hỏi ôn tập] cho Zero-shot (S01 dòng 183, "A. Zero-shot Prompting"): khớp.
- [S01, Chương 2, Module 2.1] cho Softmax (S01 dòng 131): khớp với vai trò hàm kích hoạt; vế về token không còn trong bài.
- [W43] (`genai.Client()`, `generate_content`, `GenerateContentConfig(temperature, response_mime_type)`, `response.text`, `GEMINI_API_KEY`) và [W44] (Interactions API, không dạy `generate_content`): khớp ghi chú registry (dòng 392–408).
- [S01, Chương 2, Bài thực hành] trong §5 hàng "JSON mô hình trả về luôn parse được": khớp về nội dung tiêu chí.
- Hàng §5 "Few-shot luôn cho kết quả tốt hơn zero-shot": mệnh đề "chất lượng phụ thuộc vào chất lượng ví dụ" KHÔNG có trong S01 dòng 151, xem non-blocking 2.

## Kiểm tra nội bộ và mã (đã chạy)

- Chuỗi `PROMPT_BUOC_1` đến `_3` trong mock: bước 1 trả JSON bọc markdown (lỗi `Expecting value`), bước 2 trả `so_tien_vnd` là chuỗi, bước 3 đúng. Thông báo lỗi nằm sẵn trong nội dung prompt bước 2 và 3 (mock dòng 52–59), khớp đầu ra thật của bước trước.
- Ví dụ 2 (36 và 21), Ví dụ 3 (A, B, C), Ví dụ 4 (1.250.000 → 1250000 và lỗi `Sai kiểu tại so_tien_vnd`): đúng với mã `kiem_tra_json`.
- Câu 6: `Thiếu khóa: con_hang`, đúng.
- Nhánh `goi_gemini_demo` không được gọi trong đoạn chạy được; không đặt `GEMINI_API_KEY` thì ném `RuntimeError` trước khi gọi mạng.

## Vấn đề bắt buộc sửa (blocking)

1. **[§9 Buổi thực hành, dòng 312, phần "Nếu chưa có LAB-06"] Phương án dự phòng dùng Ví dụ 4–5 mâu thuẫn với quyết định GV và với chính bài.**
   - Bằng chứng (1): dòng 312 viết "Nếu chưa có LAB-06, buổi này dùng đề bài tương ứng mục 4 (Ví dụ 4–5) và câu hỏi 3, 5, 6". Đây không phải tình huống giả định: dòng 312 cũng ghi LAB-06 "chưa được biên soạn", và `syllabus-backlog.json` có mục LAB-06 chưa xong.
   - Bằng chứng (2): Ví dụ 4 có tiêu đề "Thiết kế chuỗi 2 bước" (dòng 162), tức yêu cầu thiết kế prompt, đúng điều dòng 312 và dòng 320 đã loại bỏ ("không phải thiết kế prompt mới: `mock_llm` chỉ trả lời các prompt khai báo trong `MAU`"). Ghi chú cuối bảng TH (dòng 322) cũng ghi quyết định GV là "chạy, phân tích và sửa lỗi theo thông báo".
   - Bằng chứng (3): Ví dụ 4 đòi prompt trích xuất số tiền, mà `mock_llm` không nhận prompt tự viết (dòng 92), nên đề bài dự phòng không chạy được trên `mock_llm`.
   - Đề xuất sửa: xóa điều kiện "Nếu chưa có LAB-06"; ghi thẳng buổi TH dùng `PROMPT_BUOC_1`–`3` và `PROMPT_GIAO_DICH`, `_SAI`, `_THIEU_KHOA` đã khai báo trong `MAU`. Nếu cần đề phòng thiếu LAB-06, dùng Ví dụ 5 (chạy một prompt đã khai báo) thay Ví dụ 4, và ghi rõ Ví dụ 4 chỉ là ví dụ lý thuyết trong buổi LT.

2. **[§1 dòng 21–22; §9 dòng 312] Hai mức Bloom khác nhau cho cùng một hoạt động thực hành.**
   - Bằng chứng (1): dòng 22, mục tiêu 5 "Gọi hàm `mock_llm(prompt)`… kiểm tra đầu ra bằng hàm Python… — *CLO3, Bloom 3*". Đây là đúng thao tác TH (dòng 316–318).
   - Bằng chứng (2): dòng 312 ghi "Thao tác thực hành đo CLO3 ở Bloom 2" và "Bloom 3 của CLO3 được đo bằng Câu 3, Câu 5 và Câu 6, không bằng thao tác chạy chuỗi". Mục tiêu 5 không được Câu 3, 5, 6 đo (các câu này không có yêu cầu gọi `mock_llm`).
   - Đề xuất sửa: đổi mục tiêu 5 thành Bloom 2, hoặc nếu giữ Bloom 3 thì gắn mục tiêu 5 với một câu hỏi cụ thể đo việc gọi và kiểm tra đầu ra (ví dụ Câu 6 mở rộng). Mục tiêu 4 (dự đoán lỗi với đầu vào mới, Bloom 3) đo được bằng Câu 6, giữ nguyên là được; ghi rõ điều đó.

## Góp ý nên sửa (non-blocking)

1. **[Dòng 27] Cross-reference Softmax "cách dùng Softmax trong mô hình ngôn ngữ xem Tuần 4, mục 3.1" không đúng chỗ.** `curriculum/01-lectures/tuan-04.md` mục 3.1 (dòng 34) chỉ nêu Softmax là hàm kích hoạt; dòng 123 của tuần 4 nói cách áp dụng Softmax vào đầu ra phân loại sẽ làm rõ ở LAB-04. Nên trỏ đến Tuần 7 (logits, `generate()`), hoặc bỏ cụm "mô hình ngôn ngữ".
2. **[Dòng 252] Hàng §5 "Few-shot luôn cho kết quả tốt hơn zero-shot" gắn `[S01, Chương 2, Module 2.3]` cho mệnh đề "chất lượng phụ thuộc vào chất lượng ví dụ".** S01 dòng 151 chỉ nói few-shot "định hướng chuẩn xác phong cách và logic", không nói điều này. Hoặc bỏ nguồn cho mệnh đề này, hoặc ghi là nhận định của người biên soạn.
3. **[Dòng 256] Hàng "Dùng gói google-generativeai là đủ" chỉ trích `[W43]`.** Khuyến nghị chuyển sang `google-genai` nằm ở W09 (ghi chú registry của W43 không có chữ "deprecated"). Sửa thành `[W09; W43]`, như đã làm ở dòng 69.
4. **[Dòng 318] "Chạy bước 2 và 3 đến khi JSON qua kiểm tra".** Với chuỗi cố định, bước 2 và 3 đạt ngay lần chạy đầu, không có vòng lặp. Sửa thành "chạy bước 2 và 3, kiểm tra JSON qua hàm kiểm tra", để sinh viên không kỳ vọng một vòng sửa thật.
5. **[Dòng 316–320, sư phạm] Vòng phản hồi trong TH là do GV viết sẵn.** Thông báo lỗi đã nằm trong `PROMPT_BUOC_2` và `PROMPT_BUOC_3` (mock dòng 52–59), nên sinh viên không tạo ra phản hồi nào. Bài đã nói rõ điều này (dòng 92, 312), nhưng dòng 320 yêu cầu sinh viên "viết 5–8 dòng" về bước nào sửa lỗi; nên thêm một câu hỏi bắt sinh viên tự viết một thông báo lỗi mới cho một đầu ra lỗi khác để đo đúng tinh thần vòng phản hồi (xem câu hỏi 1 bên dưới).
6. **[Dòng 175–236, khối mã Ví dụ 5] Nhánh demo nằm chung khối mã với bài tập.** Hàm `goi_gemini_demo` và dòng import `google.genai` nằm trong cùng khối mã sinh viên chạy ở TH (dòng 316). Nên tách nhánh demo thành khối riêng có chú thích "không chạy trong bài tập", để sinh viên không chạy nhầm và không gặp lỗi import khi chưa cài SDK.7. **[Dòng 77 và dòng 216] Nhãn trong nhánh demo.** Nhãn `[Cần kiểm chứng]` đã đổi thành ghi chú demo, không chặn. Khi GV chạy demo, ghi kết quả máy và phiên bản SDK vào dòng 322 (còn `[Cần bổ sung: ghi máy và phiên bản SDK…]`).
8. **Còn 5 placeholder `[Cần bổ sung…]`** (tên mô hình ×2, tài liệu ToT, lỗi phổ biến JSON, ghi máy và SDK). Verify cảnh báo, không lỗi; được GV chấp nhận theo quyết định lượt 2–4.
9. **Trích dẫn "(Đề cương học phần, mục X)" chưa đăng ký mã** (dòng 94, 170, 276, 298, 322). CLAUDE.md §1 yêu cầu trích bằng mã trong ngoặc vuông. Đã nêu từ lượt 2 và chưa xử lý. Cần đăng ký tài liệu nội bộ qua `python scripts/sources.py` (xem câu hỏi 4).
10. **Đề cương tuần 6 (dòng 64) ghi hoạt động "nghiên cứu có căn cứ (NotebookLM, hoạt động tuỳ chọn)"** nhưng bài giảng không có hoạt động này và không ghi lý do bỏ. Nêu lý do vào nhật ký hoặc bổ sung vào bài.
11. **Đề cương mục 1 và mục 10 điểm 1 (dòng 10, 178)** còn ghi "giả định tiết 50 phút", trong khi bài giảng đã ghi GV xác nhận 2026-12-17. Đồng bộ khi duyệt đề cương.
12. **Đề cương mục 8.3 chưa liệt kê W43 và W44** (GV hoãn ở quyết định 6). Ghi vào nhật ký để duyệt sau.
13. **Mục tiêu 2 gắn "Phân biệt…" với Bloom 3.** Động từ "phân biệt" thường đo ở Hiểu (2) hoặc Phân tích (4). Xác nhận mức hoặc đổi động từ cho khớp.
14. **Chuyển đổi tên mô hình `GEMINI_MODEL`** vẫn là `[Cần bổ sung]` (GV chấp nhận). Khi có giá trị, đăng ký registry bằng `python scripts/sources.py`.

## Câu hỏi cho giảng viên (cần con người quyết)

1. **Khớp Bloom của A2 Phần 3 với buổi thực hành (quan trọng; vượt phạm vi LEC-06).** Đề cương dòng 131 ghi Phần 3 của A2 (CLO3) là Bloom 3 và yêu cầu "chạy chuỗi 3 bước cố định của đề thi để trích xuất JSON", đồng thời có thao tác "viết 3–5 dòng nêu thông báo phản hồi". Bài giảng luyện đúng thao tác chạy chuỗi này ở Bloom 2 (dòng 312). Chọn: (a) giữ Bloom 3 cho A2 và bổ sung vào LEC-06 một hoạt động TH đo Bloom 3, ví dụ sinh viên tự viết thông báo lỗi trước khi chạy bước sửa, hoặc (b) hạ A2 Phần 3 xuống Bloom 2 và điều chỉnh bảng điểm A2. Quyết định này ảnh hưởng `clo.json` (A2) và đề thi do `assessment-designer` soạn; checker không tự quyết.
2. **Mức đạt CLO3 trong lớp tuần 6.** `clo.json` ghi CLO3 là "vận dụng kỹ thuật prompting… để điều khiển đầu ra của LLM, gọi LLM bằng mã Python". Với lựa chọn (i) giữ chuỗi cố định, tuần này sinh viên không tự thiết kế prompt chạy được trên mô hình và không gọi LLM thật (nhánh Gemini chỉ demo). Chấp nhận phần CLO3 này đo ở mức lý thuyết/giấy (Câu 3, 5, 6), hay cần một buổi có khóa API lớp hoặc một phương án khác? Lưu ý: đề cương dòng 181 ghi khóa API lớp chưa có tài liệu xác nhận.
3. **Nhãn import `types` và tên mô hình `GEMINI_MODEL`** (còn từ lượt 3–4): gỡ nhãn sau khi GV chạy demo, hay giữ có chủ ý? Có giá trị mô hình đã kiểm tra và ngày xác nhận không?
4. **Trích dẫn "(Đề cương học phần, mục X)"**: đăng ký thành tài liệu nội bộ qua `sources.py` để có mã, hay thay bằng mã đã có trong registry?
5. **Đề cương mục 8.3, mục 10 điểm 1, và hoạt động NotebookLM ở dòng 64**: cập nhật ngay khi duyệt, hay ghi lý do vào nhật ký?

## Tóm tắt cho phiên sau

Sửa blocking 1 (xóa phương án dự phòng dùng Ví dụ 4 ở dòng 312) và blocking 2 (đồng bộ Bloom mục tiêu 5 với §9). Xử lý non-blocking 1–4 (cross-reference Softmax, nguồn cho "chất lượng ví dụ", W09 cho google-genai, cụm "đến khi"). Câu hỏi 1 (Bloom A2 Phần 3) và câu hỏi 2 (CLO3 không có gọi LLM thật trong lớp) cần GV quyết trước khi phản biện lần 6; nếu GV chọn (a) ở câu 1, thêm hoạt động TH đo Bloom 3 vào §9 thay vì mục 5 cũ. `python scripts/verify.py LEC-06` đã PASS với 1 cảnh báo, chạy được trong lượt này.
