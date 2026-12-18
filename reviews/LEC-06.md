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

## Phản hồi của tác giả

Lượt 4 (maker, 2026-12-18), theo quyết định GV phương án (a) cho blocking 1.

- **Blocking 1 (phạm vi `mock_llm`): Đã xử lý theo phương án (a).** `mock_llm.py` có thêm mẫu cho chuỗi 3 bước cố định (`PROMPT_BUOC_1`–`3`) và các đầu ra lỗi có chủ đích: `PROMPT_BUOC_1` bọc JSON trong markdown, `PROMPT_BUOC_2` có `so_tien_vnd` dạng chuỗi, `PROMPT_BUOC_3` đúng; thêm `PROMPT_GIAO_DICH_THIEU_KHOA` (thiếu `noi_dung`). Chữ ký `mock_llm(prompt: str) -> str` giữ nguyên. Prompt ngoài mẫu không còn ném `ValueError` mà trả chuỗi bắt đầu bằng `[mock_llm]` (theo yêu cầu GV). Docstring liệt kê các mẫu. Mục 3.5, lời giải Ví dụ 5 (bước 1), mục 9 (đoạn mô tả và bảng thời gian 0–100 phút, tổng vẫn 100) đã đồng bộ. A2 trong `clo.json` chỉ đọc, không đổi.
- **Frontmatter `duration`: Đã xử lý.** Ghi "1 tiết = 50 phút (GV xác nhận 2026-12-17)".
- **Mục 8 mô tả `mock_llm` "bản cài đặt tối thiểu": Đã xử lý** (đổi thành mô tả mẫu mở rộng).
- **Chưa xử lý trong lượt này (không chặn, để lượt sau hoặc GV quyết):** nhãn import `types` (câu 2 GV); tên mô hình (câu 3); trích W09/W43 cho khuyến nghị `google-genai`; Softmax [S01, Module 2.1]; zero-shot (câu 5); mã trích dẫn cho "(Đề cương học phần, mục X)"; mục 8.3 đề cương (câu 4).
- **Chưa xác minh:** chưa chạy được `scripts/verify.py LEC-06` và chưa chạy được `mock_llm.py` (lệnh Bash bị từ chối quyền trong phiên). Cần chạy `python curriculum/01-lectures/code/tuan-06/mock_llm.py` và `python scripts/verify.py LEC-06` trước khi phản biện lần 4.

---

# Phản biện LEC-06 — lần 4

VERDICT: REVISE
Điểm: chính xác 4/5 · căn chỉnh 3/5 · sư phạm 3/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi đọc: `curriculum/01-lectures/tuan-06.md` (bản lượt 4); `curriculum/01-lectures/code/tuan-06/mock_llm.py`; `course.json`; `curriculum/00-syllabus/clo.json` (CLO3, A2); `curriculum/00-syllabus/de-cuong-chi-tiet.md` (mục 5 tuần 6, 6, 7.3, 8, 10); `sources/registry.json` (S01, W09, W43, W44); `sources/md/S01-giao-trinh-lap-trinh-ai.md`; mục "Phản hồi của tác giả" lượt 4 trong file này.

Kết quả verify: `python scripts/verify.py LEC-06 --review` CHƯA CHẠY ĐƯỢC. Lệnh Bash bị từ chối quyền trong phiên này (cùng tình trạng lượt 3). Không chạy được `mock_llm.py` hay Ví dụ 5 bằng `python -I`. Phần kiểm tra mã bên dưới là đọc và suy luận thủ công. Theo tiêu chí PASS, thiếu kết quả verify là đủ để không đặt PASS. Người điều phối cần chạy `python scripts/verify.py LEC-06 --review` và `python -I curriculum/01-lectures/code/tuan-06/mock_llm.py` trên máy có quyền Python.

## Đối chiếu blocking lượt 3

| # | Nội dung lượt 3 | Trạng thái lượt 4 |
|---|---|---|
| 1 | `mock_llm` chỉ nhận một prompt, không đủ cho hoạt động TH | Đã xử lý theo phương án (a): `MAU` có 6 mẫu (`PROMPT_BUOC_1`–`3`, `PROMPT_GIAO_DICH_SAI`, `PROMPT_GIAO_DICH_THIEU_KHOA`); prompt lạ trả chuỗi `[mock_llm]` không ném lỗi (mock dòng 71–84); mục 3.5, Ví dụ 5 và mục 9 đã đồng bộ về tên mẫu. Tuy nhiên phương án (a) làm lộ vấn đề mới, xem blocking 1 bên dưới. |

Các mục khác đã xử lý: frontmatter ghi 1 tiết = 50 phút (GV xác nhận 2026-12-17); mục 8 mô tả mock đúng; mục 9 bảng thời gian lý thuyết 0–100 và thực hành 0–100 đều đủ 100 phút; mục 7 đáp án câu 4 (31), câu 6 (`Thiếu khóa: con_hang`) và Ví dụ 2–4 tính đúng khi đối chiếu code.

## Kiểm tra trích dẫn ngẫu nhiên (đối chiếu trực tiếp, 7 mục)

- [S01, Chương 2, Module 2.3]: 4 thành phần prompt, Few-shot, CoT & ToT, ReAct, Prompt Chaining (S01 dòng 151–154): khớp.
- [S01, Chương 2, Bài thực hành, tiêu chí 2 và 3] (S01 dòng 218–219): khớp, gồm "JSON hợp lệ 100%, parse được bằng code Python".
- [S01, Chương 2, Câu hỏi ôn tập] "Zero-shot": S01 dòng 183 có "A. Zero-shot Prompting". Bài giảng dòng 52 vẫn ghi "chưa có nguồn đăng ký" (non-blocking).
- [S01, Chương 2, Module 2.1] Softmax: S01 dòng 131 chỉ nêu Softmax là hàm kích hoạt; vế "sinh xác suất cho token tiếp theo" (bài giảng dòng 27) chưa có nguồn (non-blocking).
- [W43] `genai.Client()`, `generate_content`, `GenerateContentConfig(temperature, response_mime_type)`, `response.text`, `GEMINI_API_KEY`: khớp registry dòng 392–400.
- [W44] Interactions API, không dạy `generate_content` (bài dòng 67): khớp registry dòng 401–408.

## Kiểm tra mã (đọc thủ công)

- `mock_llm.py`: không có khoảng trắng cuối dòng (kiểm tra bằng Grep). Các khóa `MAU` đều là chuỗi phân biệt, không có khóa trùng. `JSON_BOC_MARKDOWN` và `PROMPT_BUOC_2` đúng ý đồ: bước 1 cho JSON bọc markdown (json.loads lỗi "Expecting value"), bước 2 cho `so_tien_vnd` là chuỗi, bước 3 đúng.
- Ví dụ 5 `PROMPT` và `PROMPT_GIAO_DICH` (mock dòng 27–31): dòng 186 của bài và mock dòng 30 trùng nhau theo kiểm tra Grep. Hai dòng còn lại khớp bằng đối chiếu mắt, chưa xác nhận từng byte. `verify.py` hoặc chạy thử cần xác nhận.
- Thông báo `[mock_llm] Không có mẫu cho prompt này...` khớp mô tả ở Ví dụ 5 bước 1 (dòng 237).
- Nhánh `goi_gemini_demo` không được gọi trong đoạn chạy được; đúng với quyết định demo của GV.

## Vấn đề bắt buộc sửa (blocking)

1. **[§9 Buổi thực hành, dòng 310, 315–316; §1 dòng 20; đề cương mục 5 tuần 6 dòng 64] Hoạt động thực hành đã đổi từ "thiết kế chuỗi 3 prompt" sang "chạy chuỗi 3 bước cố định", nhưng đề cương chưa đổi, mục tiêu CLO3 Bloom 3 không còn được đo bằng thực hành, và A2 phụ thuộc vào cùng cơ chế.**
   - Bằng chứng (1): dòng 310 "Sinh viên chạy chuỗi 3 bước cố định của `mock_llm` (`PROMPT_BUOC_1` đến `PROMPT_BUOC_3`)"; dòng 315 "Chạy bước 1 theo cặp ... ghi lỗi (bọc markdown)"; dòng 90 "Sinh viên dùng đúng các chuỗi này, không sửa nội dung prompt". Mỗi bước có lỗi được công bố trước trong bảng và docstring, nên thao tác là đọc và sao chép.
   - Bằng chứng (2): đề cương mục 5 tuần 6 (dòng 64) ghi hoạt động "Thực hành theo cặp, thiết kế chuỗi 3 prompt trích xuất JSON", chuẩn bị "Hoàn thiện chuỗi prompt, JSON parse được 100%". Bài giảng dòng 296 kế thừa cụm này. Mục tiêu dòng 20 vẫn là "Thiết kế chuỗi prompt ... CLO3, Bloom 3", nhưng chỉ được đo bằng Câu 5 (bài tập về nhà, dòng 271) mà không có hoạt động TH tương ứng.
   - Bằng chứng (3): mock trả đúng `MAU[prompt]` theo khóa là toàn bộ prompt. Thông báo lỗi nằm trong khóa, nên thay đổi nội dung feedback sẽ trả `[mock_llm]`. Vòng phản hồi thực tế chỉ là sao chép chuỗi do GV viết sẵn, không phải sinh viên thiết kế. Dòng 310 gọi đây là "luyện được vòng phản hồi" là nói quá. Thao tác này đo được ở mức Bloom 2 (áp dụng thao tác đã hướng dẫn), không phải Bloom 3 như dòng 310 nêu.
   - Bằng chứng (4): A2 (`clo.json`, A2; đề cương mục 7.3 Phần 3, dòng 131) yêu cầu "chạy chuỗi prompt trích xuất JSON hợp lệ bằng mock_llm cục bộ". Với `MAU` cố định, prompt nào sinh viên tự viết cũng trả `[mock_llm]`, nên A2 chỉ giải được bằng sao chép hằng số. Bài giảng dòng 310 nêu A2 dùng `mock_llm` nhưng không nói hạn chế này.
   - Đề xuất sửa (cần GV quyết, xem câu hỏi 1–2): (i) Giữ chuỗi cố định: viết lại §9 dòng 296, 310, 315–318 theo hướng "chạy, phân tích và sửa lỗi theo thông báo", bỏ "thiết kế" khỏi mục tiêu dòng 20 và đề cương mục 5 tuần 6; ghi rõ trong mục 3.5 rằng `mock_llm` chỉ phục vụ chuỗi khai báo. Câu 5 giữ làm bài thiết kế trên giấy. Đồng bộ đề cương mục 7.3 Phần 3 và LAB-06. Hoặc (ii) Mở rộng `mock_llm` để chấp nhận prompt do sinh viên viết theo một quy tắc được đặc tả (ví dụ khớp theo khóa thay vì khớp từng ký tự). Phương án này thay đổi tính xác định đã công bố ở dòng 84 và cần đặc tả mới trước khi sửa bài.

## Góp ý nên sửa (non-blocking)

- **[Dòng 76–77 và 214] Nhãn `[Cần kiểm chứng]` cho `from google.genai import types`** (còn từ lượt 3). Registry W43 không hiện dòng import này (W43 dòng 399). GV quyết câu 2.
- **[Dòng 74 và 218] `[Cần bổ sung: tên mô hình]`** (còn từ lượt 3). Chấp nhận theo quyết định GV; khi có giá trị, đăng ký bằng `python scripts/sources.py`. GV quyết câu 3.
- **[Dòng 69] "Trang di trú khuyến nghị mạnh chuyển ... [W43]".** Ghi chú W43 (registry dòng 399) không nêu khuyến nghị này; nội dung nằm ở W09 (dòng 93). Nên trích [W09; W43].
- **[Dòng 27] Softmax** (còn từ lượt 3). S01 dòng 131 chỉ nêu là hàm kích hoạt. Trích thêm nguồn khác hoặc diễn đạt lại vế "sinh xác suất token".
- **[Dòng 52] Zero-shot** (còn từ lượt 3). S01 dòng 183 có "A. Zero-shot Prompting" trong Câu hỏi ôn tập; trích [S01, Chương 2, Câu hỏi ôn tập] và bỏ cụm "chưa có nguồn đăng ký".
- **[Dòng 21] Mục tiêu "Viết hàm Python kiểm tra..."** (mới). Ví dụ 3 và 5 đưa sẵn hàm `kiem_tra_json`; sinh viên chỉ dự đoán và chạy. Đổi động từ thành "Sử dụng và giải thích" hoặc bổ sung bài viết hàm.
- **[Dòng 62, 298] Tham số giải mã thuộc CLO3** (mới, nhỏ). CLO3 nêu temperature, top-k, top-p, beam search, nhưng bài giảng để tuần 7. Nên ghi rõ CLO3 đạt đủ qua tuần 6–7 để tránh hiểu nhầm khi đối chiếu tuần.
- **Trích "(Đề cương học phần, mục X)" chưa đăng ký mã** (còn từ lượt 2–3; dòng 92, 168, 296, 320). CLAUDE.md §1 yêu cầu mã trong ngoặc vuông. Đăng ký tài liệu nội bộ qua `sources.py`.
- **Đề cương mục 1 (dòng 10 "giả định") và mục 10 điểm 1 (dòng 178)** vẫn ghi "giả định tiết 50 phút", trong khi bài giảng đã ghi GV xác nhận 2026-12-17. Cập nhật khi duyệt đề cương.
- **Đề cương tuần 6 (dòng 64) ghi hoạt động "nghiên cứu có căn cứ (NotebookLM, hoạt động tuỳ chọn)"** nhưng bài giảng không có. Nếu bỏ, ghi lý do vào nhật ký.

## Câu hỏi cho giảng viên (cần con người quyết)

1. **(Blocking 1) Hoạt động thực hành.** Chọn (i) giữ chuỗi cố định và cập nhật §9, mục tiêu dòng 20, đề cương mục 5 tuần 6 và mục 7.3 Phần 3, hay (ii) cho sinh viên tự viết prompt và mở rộng quy tắc khớp của `mock_llm` (thay đổi đặc tả công khai)?
2. **A2 (`clo.json`).** Chấp nhận việc A2 "chạy chuỗi prompt bằng mock_llm" chỉ khả thi bằng cách sao chép hằng số? Nếu không, `assessment-designer` cần đề bài khác hoặc mock mở rộng. Quyết định này vượt phạm vi LEC-06; checker không tự quyết.
3. **Nhãn import `types` và nhánh demo** (còn từ lượt 3): gỡ nhãn sau khi GV chạy demo, hay giữ nhãn có chủ ý?
4. **Tên mô hình `GEMINI_MODEL`** (còn từ lượt 3): có giá trị đã kiểm tra và ngày xác nhận không? Nếu có, đăng ký registry.
5. **Đề cương mục 5 tuần 6 và mục 10 điểm 1**: cập nhật ngay hay khi duyệt đề cương?

## Tóm tắt cho phiên sau

Sửa blocking 1 theo quyết định GV câu 1–2 và đồng bộ đề cương mục 5 tuần 6, mục 7.3 và `clo.json` nếu cần. Xử lý non-blocking về trích dẫn (W09/W43, Softmax, Zero-shot, mục tiêu "Viết hàm"). Trước lượt 5, chạy `python scripts/verify.py LEC-06 --review` và `python -I curriculum/01-lectures/code/tuan-06/mock_llm.py` trên máy có quyền Python.

Phản hồi của tác giả: (chưa có, chờ lượt 5)
