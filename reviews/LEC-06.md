# Phản biện LEC-06 — lần 6

VERDICT: REVISE
Điểm: chính xác 4/5 · căn chỉnh 3/5 · sư phạm 3/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi đọc: `curriculum/01-lectures/tuan-06.md` (bản lượt 7, 328 dòng); `curriculum/01-lectures/code/tuan-06/mock_llm.py` (98 dòng); `curriculum/00-syllabus/clo.json` (CLO3; assessments A2 dòng 64–65); `curriculum/00-syllabus/de-cuong-chi-tiet.md` (dòng 55, 64, 121, 131, 158, 178–181); `sources/registry.json` (S01, W09, W43, W44); `sources/md/S01-giao-trinh-lap-trinh-ai.md` (dòng 149–156, 215–219); `reviews/LEC-06.md` lần 5 (bản này được ghi đè).

Kết quả tự động: `python scripts/verify.py LEC-06` KHÔNG chạy được trong phiên này (lệnh Bash bị từ chối quyền), nên không có kết quả verify ở lần này. Đếm thủ công: 5 placeholder `[Cần bổ sung…]` (dòng 57, 74, 223, 261, 327 của `tuan-06.md`; khớp con số lần 5). `mock_llm.py` và khối mã Ví dụ 5 KHÔNG được chạy trong phiên này; kiểm bằng đọc mã: chuỗi `PROMPT` của Ví dụ 5 (dòng 184–188) trùng từng ký tự với `PROMPT_GIAO_DICH` (mock dòng 27–31); `PROMPT_BUOC_1`–`3` có lỗi đúng như dòng 312 mô tả (mock dòng 47–66).

## Đối chiếu blocking lần 5

| # | Nội dung lần 5 | Trạng thái lần 6 |
|---|---|---|
| 1 | §9 "Nếu chưa có LAB-06" dùng Ví dụ 4–5; Ví dụ 4 mang tên "Thiết kế chuỗi 2 bước" | Đã xử lý. Phương án dự phòng đã bỏ (dòng 317: LAB-06 không phải điều kiện); Ví dụ 4 đổi tên thành "Phân tích chuỗi trích xuất" (dòng 159). |
| 2 | Mục tiêu 5 Bloom 3 nhưng §9 ghi thao tác TH là Bloom 2 | Đã xử lý. Mục tiêu 5 là Bloom 2 (dòng 22), khớp dòng 317. |

Các non-blocking lần 5: 1 (Softmax, dòng 27 trỏ Tuần 7) đã sửa; 2 (nguồn cho "chất lượng ví dụ") đã bỏ mệnh đề; 3 (W09 cho google-genai, dòng 259) đã sửa; 4 (cụm "đến khi" trong TH, dòng 323) đã sửa nhưng CÒN ở dòng 303 (xem blocking 2); 6 (nhánh demo tách khối, dòng 214–239) đã sửa; 13 (Bloom "Phân biệt") đã sửa. Còn mở: 9, 10, 11, 12, 14 (xem non-blocking và câu hỏi).

## Kiểm tra trích dẫn ngẫu nhiên (đối chiếu trực tiếp nguồn, 6 mục)

- [S01, Chương 2, Module 2.3] Goal/Context/Input/Output, dòng 33 của bài ↔ S01 dòng 149: khớp.
- [S01, Chương 2, Module 2.3] Few-shot "định hướng chuẩn xác phong cách và logic" (dòng 52) ↔ S01 dòng 151: khớp.
- [S01, Chương 2, Module 2.3] Prompt Chaining "kèm vòng lặp phản hồi (feedback loop)" (dòng 61) ↔ S01 dòng 154: khớp.
- [S01, Chương 2, Bài thực hành, tiêu chí 2] "Few-shot và CoT giúp cải thiện rõ rệt chất lượng lập luận" (dòng 54) ↔ S01 dòng 218: khớp.
- [S01, Chương 2, Bài thực hành, tiêu chí 3] "JSON hợp lệ 100%, parse được bằng code Python" (dòng 63) ↔ S01 dòng 219: khớp.
- [W43], [W44], [W09] (dòng 67–73, 259, 295–297) ↔ ghi chú registry `sources/registry.json` (W09 dòng 87–93; W43 dòng 392–400; W44 dòng 402–409): khớp về nội dung API (`generate_content`, `GenerateContentConfig`, `response.text`, `GEMINI_API_KEY`; W44 nêu Interactions API). Bài đã nêu đúng rằng dòng import `types` không có trong W43 (dòng 77).

Kết luận đối chiếu: không phát hiện bịa nguồn trong 6 mục đã kiểm.

## Kiểm tra kỹ thuật (đọc mã, không chạy)

- Ví dụ 3, đầu vào C: `json.loads` trên chuỗi bắt đầu bằng backtick → `Expecting value: line 1 column 1 (char 0)`. Đúng.
- Ví dụ 3, đầu vào B: `"5000"` là str, không phải int → `Sai kiểu tại gia_vnd`. Đúng.
- Câu 4: 4 × 9 = 36; 36 − 5 = 31. Đúng.
- Câu 6: mẫu thiếu `con_hang` → `Thiếu khóa: con_hang`, đúng, lỗi cấu trúc.
- Mock `PROMPT_GIAO_DICH_THIEU_KHOA` (mock dòng 41–44) trả JSON thiếu `noi_dung` (dòng 65); `kiem_tra_json` báo `Thiếu khóa: noi_dung`. Đúng với mô tả dòng 88.

## Vấn đề bắt buộc sửa (blocking)

1. **[Mục 9 buổi TH dòng 317; Ví dụ 3, Câu 5–6] A2 Phần 3 đo một kỹ năng mà LEC-06 không luyện — căn chỉnh và công bằng khảo thí.**
   - Bằng chứng (1): `curriculum/00-syllabus/de-cuong-chi-tiet.md` dòng 131 (A2 Phần 3, CLO3, Bloom 3, 3,0 điểm) yêu cầu sinh viên "viết thêm một hàm Python bổ sung vào hàm kiểm tra để bắt đúng lỗi đó và trả về thông báo phản hồi ngắn… (0,75 điểm; hoạt động Bloom 3, mới)" và "viết 2–3 dòng nêu điểm đặt vòng phản hồi". `clo.json` dòng 64 mô tả cùng hoạt động.
   - Bằng chứng (2): bài giảng tự nêu rằng hoạt động này "thuộc đề thi và không được luyện trong buổi tuần 6" (dòng 317). Trong bài, sinh viên chỉ đọc và chạy `kiem_tra_json` có sẵn (Ví dụ 3, dòng 128–149), dự đoán kết quả (dòng 154–155, Câu 6 dòng 277), và viết prompt trên giấy (Câu 3, 5). Không có câu nào yêu cầu sinh viên viết một hàm kiểm tra mới hoặc viết một thông báo phản hồi cho một lỗi mới. Câu 5 chỉ nêu điểm đặt vòng phản hồi bằng lời.
   - Bằng chứng (3): mock hiện có không có mẫu lỗi nào để viết hàm bổ sung mà `kiem_tra_json` chưa bắt (`PROMPT_GIAO_DICH_SAI`, `_THIEU_KHOA`, `PROMPT_BUOC_1`–`3` đều đã được hàm hiện tại bắt).
   - Hệ quả: A2 (30%, Bloom 3) đo một kỹ năng chưa được dạy hay luyện ở bất kỳ tuần nào. Đây là lỗi căn chỉnh giữa đánh giá và bài giảng, không phải lỗi bài giảng riêng lẻ.
   - Đề xuất sửa (bài giảng): thêm vào §9 buổi TH (hoặc vào Câu 6 mở rộng) một hoạt động sinh viên tự viết một hàm kiểm tra bổ sung (ví dụ kiểm tra định dạng `thoi_gian` HH:MM hoặc `so_tien_vnd` > 0) và một thông báo phản hồi ngắn, chạy trên một mẫu lỗi có chủ đích. Muốn có mẫu lỗi này phải thêm một khóa mới vào `MAU` trong `mock_llm.py`; việc này do giảng viên duyệt theo đúng cơ chế "giảng viên sửa MAU" đã ghi ở dòng 90. Ghi thời lượng vào bảng TH (dòng 321–325), vì bảng hiện đã kín 100 phút.
   - Ngoại lệ: nếu giảng viên quyết bỏ hoạt động viết hàm khỏi A2 Phần 3, thì blocking này được gỡ, và phải sửa đề cương dòng 131, `clo.json` dòng 64 và tiêu chí điểm 0,75 tương ứng. Quyết định này thuộc giảng viên (xem câu hỏi 1).

2. **[Mục 9 dòng 303 "Chuẩn bị của sinh viên"] Bài tập về nhà yêu cầu "sửa theo thông báo lỗi đến khi JSON parse được 100%", mâu thuẫn với chính buổi TH.**
   - Bằng chứng (1): dòng 303 yêu cầu sửa "đến khi" JSON đạt. Dòng 323 và 317 ghi ngược lại: chuỗi cố định, bước 2 và 3 đạt ngay lần chạy đầu, "không có vòng lặp sửa", và sinh viên không viết prompt mới (dòng 312, 317, 320). Dòng 303 đã bị nêu từ lần 5 (non-blocking 4) và chưa sửa.
   - Bằng chứng (2): `mock_llm.py` dòng 66–68: `PROMPT_BUOC_1`–`3` trả đầu ra cố định (JSON bọc markdown, JSON sai kiểu, JSON đúng). Đầu ra không đổi theo vòng sửa nào, nên không có vòng "đến khi" đạt.
   - Bằng chứng (3): `de-cuong-chi-tiet.md` dòng 64 ghi "Hoàn thiện chuỗi 3 bước cố định, JSON parse được 100%", cũng chưa nói rõ chuỗi đã cố định nên không có việc sửa.
   - Đề xuất sửa: thay dòng 303 bằng "chạy chuỗi 3 bước cố định (`PROMPT_BUOC_1`–`3`), đọc thông báo lỗi của bước 1 và bước 2 và ghi bước nào gây lỗi" và bỏ "đến khi". Đồng bộ dòng 64 đề cương khi duyệt đề cương (ghi là "chạy chuỗi 3 bước cố định và ghi lỗi từng bước"). Nếu giảng viên muốn giữ việc "sửa" thật, phải nói rõ sinh viên viết prompt sửa, và việc đó là thiết kế prompt mới, đi ngược quyết định ngày 2026-12-18.

## Góp ý nên sửa (non-blocking)

1. **[Mục 1 dòng 20] "đọc thông báo lỗi và sửa theo đúng thông báo".** Với chuỗi cố định, sinh viên không sửa gì; prompt bước 2 và 3 đã viết sẵn. Đổi thành "đọc thông báo lỗi và xác định bước nào gây lỗi và bước nào nhận thông báo đó" để động từ khớp với hoạt động.
2. **[Câu 4 dòng 275 và đáp án dòng 286] "bước cần kiểm tra kỹ nhất là bước nhân"** là nhận định không có căn cứ. Ghi lý do hoặc bỏ phần này khỏi đáp án.
3. **[Dòng 94, 170, 279, 303, 327] Trích "(Đề cương học phần, mục X)" chưa đăng ký mã.** CLAUDE.md §1 yêu cầu trích bằng mã. Đã nêu từ lần 2 (lần 5 non-blocking 9). Đăng ký qua `python scripts/sources.py` hoặc bỏ ngoặc vuông và ghi tên mục khác.
4. **[Dòng 158 của đề cương; dòng 295–297 bài giảng] W43 và W44 chưa có trong danh sách "đã mở trang gốc" của đề cương mục 8.3.** Theo quy định của chính đề cương, dữ kiện web chỉ dùng khi nguồn được ghi nhận ở mục 8.3. Bài giảng dựa vào W43 cho toàn bộ mục 3.5. Cập nhật mục 8.3 khi duyệt đề cương (lần 5 non-blocking 12).
5. **[Dòng 296 và đề cương dòng 158] W09 mới "một phần" theo đề cương.** Bài giảng chỉ dùng W09 để trỏ đến trang di trú và đã ghi điều này (dòng 296). Chấp nhận nếu giảng viên đồng ý; ghi rõ trong mục 8.3.
6. **[Đề cương dòng 55 và 178; bài dòng 6] "giả định tiết 50 phút" vs "GV xác nhận 2026-12-17".** Đề cương vẫn ghi là giả định. Đồng bộ khi duyệt (lần 5 non-blocking 11).
7. **[Dòng 22] "minh hoạ"; dòng 328 "tuỳ chọn".** Thống nhất chính tả: "minh họa", "tùy chọn" (đang dùng lẫn cách viết).
8. **[Dòng 317] Tham chiếu nội bộ "(xem Tuần 8; `de-cuong-chi-tiet.md`, mục 7.3)".** Đây là đường dẫn tới tài liệu nội bộ, không phải trích dẫn theo mã (xem non-blocking 3). Sau khi sửa blocking 1 thì tham chiếu này có thể bỏ.
9. **[Dòng 327–328] Ghi chú cuối bảng TH còn placeholder `[Cần giảng viên quyết…]`.** Khi giảng viên quyết câu hỏi 3 thì xóa placeholder này.
10. **[Dòng 74, 223] Tên `GEMINI_MODEL` vẫn là placeholder.** Giảng viên đã chấp nhận. Khi có giá trị, ghi kèm ngày kiểm tra và đăng ký nguồn.
11. **[Dòng 77] Ghi chú "chưa kiểm chứng đầy đủ" về dòng import `types`.** Chấp nhận, nhưng ghi kết quả khi giảng viên chạy demo (dòng 327 đã có placeholder cho việc này).

## Câu hỏi cho giảng viên (cần con người quyết)

1. **(Gắn với blocking 1) A2 Phần 3 có hoạt động "viết thêm hàm kiểm tra bổ sung và thông báo phản hồi" (0,75 điểm, Bloom 3).** Chọn: (a) luyện hoạt động này trong buổi TH tuần 6 (phải thêm một mẫu lỗi vào `MAU` của `mock_llm.py`), hoặc (b) bỏ hoạt động khỏi A2 và điều chỉnh điểm, đề cương dòng 131, `clo.json` dòng 64. Lựa chọn của giảng viên quyết định blocking 1.
2. **CLO3 yêu cầu "gọi LLM bằng mã Python" (`clo.json` dòng 7), và đề cương tuần 6 ghi "gọi LLM bằng SDK google-genai" (đề cương dòng 64).** Tuần này chỉ có demo của giảng viên (nhánh Gemini, dòng 212–239), sinh viên không gọi LLM thật. Chấp nhận cách đo này cho CLO3, hay cần một buổi có khóa API lớp? Đề cương dòng 181 ghi khóa API lớp chưa có tài liệu xác nhận.
3. **Hoạt động "nghiên cứu có căn cứ (NotebookLM)" tuỳ chọn ở đề cương dòng 64 chưa đưa vào bài giảng (dòng 328).** Tổ chức hoạt động này, hay bỏ khỏi đề cương?
4. **W43, W44 chưa có trong mục 8.3 của đề cương** (non-blocking 4): cập nhật ngay khi duyệt, hay ghi lý do vào nhật ký?
5. **Trích "(Đề cương học phần, mục X)"** (non-blocking 3): đăng ký thành tài liệu nội bộ qua `sources.py`, hay thay bằng mã đã có?
6. **Tên mô hình `GEMINI_MODEL` và ngày xác nhận** (non-blocking 10): giảng viên cung cấp khi có, hay giữ placeholder đến khi chạy demo?

## Tóm tắt cho phiên sau

Hai blocking còn lại: (1) căn chỉnh A2 Phần 3 với bài giảng: hoạt động viết hàm kiểm tra bổ sung chưa được luyện, cần giảng viên chọn (a) hoặc (b) ở câu hỏi 1; (2) mâu thuẫn ở dòng 303 về "sửa đến khi" với chuỗi cố định. Đã xử lý tốt từ lần 5: phương án LAB-06 dự phòng (blocking 1 lần 5), Bloom mục 5 (blocking 2 lần 5), Ví dụ 4 đổi tên, nhánh demo tách khối. `verify.py LEC-06` chưa chạy được trong phiên này: cần chạy lại `python scripts/verify.py LEC-06 --review` ở phiên có quyền Bash, và chạy `python -I curriculum/01-lectures/code/tuan-06/mock_llm.py` để xác nhận 6 đầu ra sau khi sửa `MAU`.

## Phản hồi của tác giả (lượt 7)

- Blocking 1 (A2 Phần 3): **Chờ giảng viên quyết.** Không sửa đề cương dòng 131, `clo.json` dòng 64, `MAU`, hay điểm. Đã thêm dòng `[Cần giảng viên quyết: ...]` tại mục 9 (buổi TH), kèm hai phương án (a) và (b) của câu hỏi 1.
- Blocking 2 (dòng 303): **Đã xử lý.** Dòng 303 nay ghi "chạy chuỗi 3 bước cố định (`PROMPT_BUOC_1`–`PROMPT_BUOC_3`), đọc thông báo lỗi của bước gây lỗi và ghi bước nào gây lỗi". Cụm "đến khi" không còn trong bài. Đồng bộ thêm: mục 1 dòng 20, dòng 317 (TH), dòng 89 (mô tả `PROMPT_BUOC_2`–`3` đổi "sửa lần…" thành "nhận thông báo lỗi…"), Câu 9 và đáp án (dòng 280, 291), dòng 325. Dòng 64 của đề cương vẫn ghi "JSON parse được 100%" và cần đồng bộ khi GV duyệt đề cương (không sửa ở đây).
- Non-blocking 1 (mục 1 dòng 20): **Đã áp.** Đổi thành "đọc thông báo lỗi, xác định được bước gây lỗi và bước nhận thông báo đó".
- Non-blocking 2 (Câu 4, đáp án): **Đã áp (bỏ).** Bỏ nhận định "bước nhân cần kiểm tra kỹ nhất" ở câu hỏi và đáp án; đáp án giữ hai phép tính 4 × 9 = 36 và 36 − 5 = 31.
- Non-blocking 3, 4, 5: **Giữ nguyên, chờ GV** (câu hỏi 4 và 5 của review).
- Non-blocking 6 (tiết 50 phút): **Giữ nguyên.** Đồng bộ đề cương dòng 55, 178 khi GV duyệt đề cương, không sửa trong bài.
- Non-blocking 7 (chính tả): **Đã áp.** "minh họa" (dòng 22, mục 4 tiêu đề), "tùy chọn" (dòng 328).
- Non-blocking 8 (tham chiếu nội bộ dòng 317): **Đã áp.** Bỏ "`de-cuong-chi-tiet.md`, mục 7.3", giữ "(xem Tuần 8)" theo quy ước xem tuần khác.
- Non-blocking 9 (placeholder dòng 327–328): **Giữ nguyên.** Câu hỏi 3 (NotebookLM tùy chọn) chưa được GV quyết.
- Non-blocking 10 (`GEMINI_MODEL`): **Giữ nguyên.** Câu hỏi 6 chưa được GV quyết.
- Non-blocking 11 (ghi kết quả demo `types`): **Giữ nguyên**, placeholder dòng 327 còn đó.
- Câu hỏi 2–6: **Giữ nguyên hiện trạng**, chờ giảng viên.
- `verify.py LEC-06` và `python -I mock_llm.py` **chưa chạy được** trong lượt này (lệnh Bash bị từ chối quyền). Cần chạy lại ở phiên có quyền Bash.
