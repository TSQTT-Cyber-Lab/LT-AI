# Phản biện LEC-06 — lần 3

VERDICT: REVISE
Điểm: chính xác 4/5 · căn chỉnh 3/5 · sư phạm 3/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi đọc: `curriculum/01-lectures/tuan-06.md` (bản lượt 3); `curriculum/01-lectures/code/tuan-06/mock_llm.py`; `sources/registry.json` (S01, W09, W43, W44); `sources/md/S01-giao-trinh-lap-trinh-ai.md` (Module 2.1, 2.3, Câu hỏi ôn tập Chương 2, Bài thực hành Chương 2); `curriculum/00-syllabus/clo.json` (tuần 6, A2); `curriculum/00-syllabus/de-cuong-chi-tiet.md` (mục 5, 6, 8.3, 9, 10); `templates/lecture.md`; `reviews/LEC-06.md` lượt 2 (mục quyết định GV và phản hồi tác giả).

Giới hạn của lượt này: lệnh Bash bị từ chối quyền trong phiên, nên KHÔNG chạy được `scripts/verify.py LEC-06` và KHÔNG chạy được `mock_llm.py` hay đoạn mã Ví dụ 5 bằng `python -I`. Kết quả verify tự động là chưa có. Theo tiêu chí PASS, thiếu kết quả verify là đủ để không đặt PASS. Phần kiểm tra mã dưới đây là đọc và suy luận thủ công. Hệ quả: người điều phối cần chạy `python scripts/verify.py LEC-06` và chạy thử `mock_llm.py` trên máy có quyền Python trước lượt sau.

Kiểm tra ngẫu nhiên trích dẫn (đã đối chiếu với `sources/md/S01`, 7 mục):
- [S01, Chương 2, Module 2.3] 4 thành phần prompt (dòng 149), Few-shot (151), CoT và ToT (152), ReAct (153), Prompt Chaining và feedback loop (154): khớp.
- [S01, Chương 2, Bài thực hành, tiêu chí 2] (dòng 218) và [tiêu chí 3] JSON hợp lệ 100%, parse bằng Python (dòng 219): khớp.
- [S01, Chương 2, Module 2.1] cho Softmax: S01 chỉ nêu Softmax là hàm kích hoạt (dòng 131); chi tiết "sinh xác suất cho token tiếp theo" trong bài không có ở dòng đó (xem non-blocking).
- [W43] cho `genai.Client()`, `generate_content`, `GenerateContentConfig(temperature, response_mime_type)`, `response.text`, `GEMINI_API_KEY`: khớp bản ghi registry (dòng 393–400).
- [W44]: bản ghi registry (dòng 402–408) ghi trang hiện dùng Interactions API, không dùng `generate_content`. Bài ghi đúng điều này (dòng 67).

Kiểm tra mã thủ công (chưa chạy):
- Chuỗi PROMPT của Ví dụ 5 (dòng 179–181) và `PROMPT_GIAO_DICH` trong `mock_llm.py` (dòng 12–14): nội dung ba dòng giống nhau; không có khoảng trắng cuối dòng trong `mock_llm.py`. Chưa xác nhận từng byte bằng máy.
- `mock_llm(PROMPT)` trả về `{"so_tien_vnd": 1250000, "thoi_gian": "09:30", "noi_dung": "thanh toán học phí"}`. `kiem_tra_json` trả về dict tương ứng, không lỗi. Đầu ra in ra như dự kiến.
- Sửa một ký tự của prompt: `mock_llm` ném `ValueError("Không có mẫu cho prompt này")`, đúng như mô tả dòng 232.
- Nhánh `goi_gemini_demo`: không đặt `GEMINI_API_KEY` thì ném `RuntimeError` trước khi gọi mạng; hàm này không được gọi trong đoạn mã chạy được (chỉ nằm trong chú thích dòng 228). Đây là đúng với quyết định GV 3.
- Ví dụ 2 (3×12=36, 36−15=21), Ví dụ 3 (A, B, C kết quả), Ví dụ 4 (1.250.000 → 1250000), Câu 4 (4×9=36, 36−5=31), Câu 6 (`Thiếu khóa: con_hang`): đúng.

## Đối chiếu blocking lượt 2

| # | Nội dung lượt 2 | Trạng thái lượt 3 |
|---|---|---|
| 1 | Chưa chốt API và tên mô hình | Đã xử lý theo quyết định GV: dạy `generate_content` (W43); W44 nêu rõ là Interactions API và không dạy; `GEMINI_MODEL` đọc bằng `os.environ.get` kèm `RuntimeError`; tên mô hình ghi `[Cần bổ sung: tên mô hình]` (được quyết định cho phép). Nhãn `[Cần kiểm chứng]` còn ở dòng import `types` (xem non-blocking). Chưa đăng ký registry qua `sources.py` vì không chạy được lệnh. Coi như đã xử lý. |
| 2 | `mock_llm` chỉ có đặc tả; Ví dụ 5 thiếu `kiem_tra_json` | Đã xử lý cấu trúc: tệp `mock_llm.py` có mặt, mục 3.5 ghi đường dẫn và giao diện (dòng 79–86), Ví dụ 5 có định nghĩa `kiem_tra_json` (dòng 184–200). Nhưng phát sinh blocking mới (xem blocking 1 dưới đây): phạm vi của `mock_llm` không đủ cho hoạt động thực hành đã viết. |
| 3 | `mock_llm` chưa định nghĩa (lượt 1) | Đã có bản cài đặt (xem blocking 2 lượt 2). |
| 4 | Nhãn lớp đảo ngược tuần 6 sai | Đã sửa (mục 9 dòng 291), khớp đề cương mục 6. |
| 5 | Mục 10 ghi chú nội bộ | Đã bỏ. |

Góp ý lượt 2 đã xử lý: đáp án gợi ý đủ 8 câu; `os.environ.get` kèm thông báo (đã làm); quy ước giờ đã ghi; ToT chỉ nêu khái niệm (quyết định GV 5).

## Vấn đề bắt buộc sửa (blocking)

1. **[§9 Buổi thực hành, dòng 305, 310–313; §3.5 dòng 85; `mock_llm.py` dòng 17–19] Hoạt động thực hành yêu cầu sinh viên thiết kế chuỗi 3 prompt và thử đầu vào đúng/sai bằng `mock_llm`, nhưng `mock_llm` chỉ nhận đúng một prompt.**
   - Bằng chứng (1): `MAU` chỉ có một khóa (dòng 18, `PROMPT_GIAO_DICH`). Mọi prompt khác ném `ValueError` (dòng 24–25). Mục 3.5 dòng 85 viết "hiện có một mẫu … sinh viên không sửa tệp này trong bài tập".
   - Bằng chứng (2): mục 9 dòng 305 viết "sinh viên làm theo cặp, thiết kế chuỗi 3 prompt trích xuất JSON, dùng `mock_llm`". Dòng 310 yêu cầu "Hướng dẫn thiết kế chuỗi 3 prompt", dòng 311 "thử với đầu vào đúng và sai". Dòng 315 ghi toàn bộ hoạt động sinh viên dùng `mock_llm` (quyết định GV 2). Đề cương tuần 6 cũng ghi "thiết kế chuỗi 3 prompt trích xuất JSON" (`de-cuong-chi-tiet.md`, mục 5, tuần 6). Hai nguồn này mâu thuẫn với phạm vi mock.
   - Bằng chứng (3): `mock_llm` luôn trả JSON hợp lệ đúng schema, nên sinh viên không bao giờ gặp đầu ra lỗi khi chạy qua `mock_llm`. Vòng phản hồi (feedback loop) của mục 3.4 và Ví dụ 4 không được luyện tập trong buổi thực hành dù đây là trọng tâm của CLO3. Dòng 305 cũng cho phép thay bằng Ví dụ 4–5, nhưng đó chỉ là một prompt.
   - Đề xuất sửa: chọn một trong hai hướng (cần GV quyết, câu hỏi 1). (a) Mở rộng `MAU` với các prompt cố định của chuỗi 3 bước và ít nhất một đầu ra có lỗi chủ đích (ví dụ `"so_tien_vnd": "1250000"` dạng chuỗi), ghi danh sách trong mục 3.5, cập nhật phạm vi "chỉ các mẫu khai báo" và đưa đúng tệp cho sinh viên. (b) Giữ `mock_llm` một mẫu; đổi hoạt động thực hành thành: sinh viên thiết kế chuỗi trên giấy hoặc notebook, còn kiểm tra bằng `kiem_tra_json` trên các chuỗi đầu ra mẫu do GV cung cấp; sửa dòng 305, 310–313 cho khớp. Dù chọn hướng nào, cần đồng bộ với A2 trong `clo.json` (ghi "chuỗi prompt JSON bằng mock_llm cục bộ") và với đặc tả LAB-06.

## Góp ý nên sửa (non-blocking)

- **[Frontmatter dòng 6] Thời lượng còn ghi "giả định, đề cương mục 5 đang chờ xác nhận".** Quyết định GV 4 đã chốt 1 tiết = 50 phút. Nên ghi "1 tiết = 50 phút (GV xác nhận 2026-12-17)". Đề cương mục 10 điểm 1 vẫn ghi giả định, cần cập nhật khi duyệt.
- **[Dòng 77 và 209] Nhãn `[Cần kiểm chứng]` cho dòng `from google.genai import types`.** Đây là nhánh demo của GV, không nằm trong bài tập sinh viên và không được gọi khi chạy. Không chặn duyệt. Tuy vậy, quyết định GV 1 yêu cầu gỡ nhãn sau khi đối chiếu. Đề nghị GV chạy nhánh demo trên máy của mình và ghi kết quả ở dòng 315, hoặc giữ nhãn có chủ ý.
- **[Dòng 74 và 213] `[Cần bổ sung: tên mô hình]`.** Chấp nhận theo quyết định GV 1 (fallback). Không chặn. Khi GV xác nhận tên mô hình, đăng ký qua `python scripts/sources.py` (chưa làm được trong phiên này).
- **[Dòng 57, 251, 315] Ba nhãn còn lại (ToT, JSON bọc markdown, môi trường demo).** Theo quyết định GV 3 và 5, không chặn. Lưu ý: phản hồi tác giả lượt 2 ghi "4 placeholder", nhưng bài có 7 chỗ nhãn thuộc 5 nội dung (kể cả hai nhãn tên mô hình và nhãn import). Cập nhật số liệu khi ghi nhật ký.
- **[Dòng 69 và 249] "Trang di trú khuyến nghị mạnh chuyển sang google-genai [W43]".** Bản ghi W43 trong registry (dòng 393–400) không ghi nội dung này. Nội dung này nằm ở bản ghi W09 (dòng 87–94). Nên trích [W09; W43] hoặc đối chiếu lại W43.
- **[Dòng 52] Zero-shot "chưa có nguồn đăng ký".** S01 Chương 2, Câu hỏi ôn tập, có liệt kê "A. Zero-shot Prompting" (dòng 183 của `sources/md/S01`). Có thể trích [S01, Chương 2, Câu hỏi ôn tập] thay vì để trống nguồn.
- **[Dòng 27] Softmax trích [S01, Chương 2, Module 2.1].** S01 chỉ nhắc Softmax như hàm kích hoạt. Vế "cách mô hình sinh xác suất cho token tiếp theo" cần trích nguồn khác hoặc diễn đạt lại.
- **Trích dẫn "(Đề cương học phần, mục X)" chưa đăng ký mã** (dòng 87, 163, 269, 291, 315). Chưa xử lý từ lượt 2. Không phải nhận định chuyên môn, nên không chặn, nhưng CLAUDE.md §1 yêu cầu mã trong ngoặc vuông. Đề nghị đăng ký tài liệu nội bộ.
- **Đề cương mục 8.3 chưa liệt kê W43 và W44.** GV hoãn ở quyết định 6 nên không chặn. Ghi vào nhật ký để duyệt sau.
- **Trích dẫn theo chương/module thay vì số trang** (ví dụ [S01, Chương 2, Module 2.3]). Chấp nhận theo ghi chú trong registry về bản Markdown. Không chặn.

## Câu hỏi cho giảng viên (cần con người quyết)

1. **(Blocking 1) Phạm vi `mock_llm`.** Chọn (a) mở rộng `MAU` cho chuỗi 3 bước và đầu ra lỗi có chủ đích, hay (b) giữ một mẫu và đổi hoạt động thực hành thành kiểm tra `kiem_tra_json` trên chuỗi mẫu do GV cung cấp? Quyết định này cũng ảnh hưởng A2 (`clo.json`) và LAB-06.
2. **Nhãn import `types` và nhánh demo.** Chấp nhận nhãn đến khi GV chạy demo, hay GV muốn bỏ nhánh Gemini khỏi bài?
3. **Tên mô hình khuyến nghị cho `GEMINI_MODEL`.** GV có giá trị đã kiểm tra và ngày xác nhận không? Nếu có, cần đăng ký registry bằng `sources.py`.
4. **Đề cương mục 8.3 và mục 10 điểm 1.** Cập nhật ngay hay khi duyệt đề cương? Bao gồm W43, W44 và trạng thái đơn vị 50 phút.
5. **Trích dẫn zero-shot.** Chấp nhận trích S01 Chương 2 câu hỏi ôn tập, hay giữ như thuật ngữ phổ thông?

## Tóm tắt cho phiên sau

Sửa blocking 1 (chọn một trong hai hướng, cần GV quyết câu 1), rồi đồng bộ mục 9 và mục 3.5. Gỡ hoặc giữ có chủ ý nhãn import theo câu 2. Sửa frontmatter và trích dẫn W43/W09 và Softmax. Chạy `python scripts/verify.py LEC-06` (chưa có kết quả trong phiên này) và chạy thử `mock_llm.py` bằng `python -I` trước khi phản biện lần 4.
