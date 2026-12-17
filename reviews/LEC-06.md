# Phản biện LEC-06 — lần 2

VERDICT: REVISE
Điểm: chính xác 3/5 · căn chỉnh 4/5 · sư phạm 3/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi đọc: `curriculum/01-lectures/tuan-06.md` (bản lượt 2); `reviews/LEC-06.md` (lượt 1); `curriculum/00-syllabus/clo.json` (tuần 6, 7, A2, A3); `curriculum/00-syllabus/de-cuong-chi-tiet.md` (mục 3, 5, 6, 8.3, 9, 10); `sources/registry.json` (S01, W07, W09, W43, W44, W15, W16); `sources/md/S01-giao-trinh-lap-trinh-ai.md` (Module 1.2, 2.1, 2.2, 2.3, Bài thực hành Chương 2); `templates/lecture.md`. Kết quả `verify.py LEC-06`: 0 lỗi, 1 cảnh báo (còn 4 đánh dấu `[Cần bổ sung…]`). Ghi chú: lệnh Bash đầu tiên bị từ chối quyền, các lệnh sau chạy bình thường. Tôi không mở lại trang web W43/W44; đối chiếu SDK dựa trên bản ghi trong registry (đã mở 2026-12-17) và chính nội dung bài.

Kiểm tra ngẫu nhiên trích dẫn (đã đối chiếu với nguồn, 6 mục):
- [S01, Chương 2, Module 2.3]: 4 thành phần prompt, nguyên tắc khẳng định, Few-shot, CoT/ToT, ReAct, Prompt Chaining và feedback loop: khớp.
- [S01, Chương 2, Bài thực hành, tiêu chí 2] (Few-shot và CoT) và [tiêu chí 3] (JSON hợp lệ 100%, parse bằng Python): khớp.
- [S01, Chương 2, Module 2.2] cho token, embedding, self-attention: khớp; [S01, Chương 2, Module 2.1] cho Softmax: khớp; [S01, Chương 1, Module 1.2] cho hàm và ngoại lệ: khớp.
- [W43] cho `genai.Client()`, `generate_content`, `types.GenerateContentConfig(temperature, response_mime_type)`, `response.text`, `GEMINI_API_KEY`: bản ghi registry khớp (ghi nhận đã mở 2026-12-17). Dòng import `types` không có trong bản ghi (bài đã đánh dấu).
- [W44]: bản ghi registry ghi trang này hiện hướng dẫn Interactions API, không dùng `generate_content` (xem blocking 1).
- [Đề cương, mục 6]: chỉ áp dụng lớp đảo ngược cho tuần 4–5 (CLO1): khớp với lời mục 9 của bài.
- [Đề cương, mục 9]: không đưa khóa API vào mã nguồn; không đưa dữ liệu cá nhân thật vào prompt dịch vụ ngoài: khớp.
- [Đề cương, mục 10, điểm 4]: khóa API chưa có tài liệu xác nhận, A2 dùng `mock_llm`: khớp.

Kiểm tra mã tay: Ví dụ 2 (3×12=36, 36−15=21), Ví dụ 3 (A cho dict; B báo `Sai kiểu tại gia_vnd`; C báo lỗi `json.loads`), Ví dụ 5 với `mock_llm` (đầu ra mẫu qua được `kiem_tra_json` với `SCHEMA_GIAO_DICH`), Câu 4 (4×9=36, 36−5=31), Câu 6 (thiếu `con_hang` là lỗi cấu trúc, thông báo `Thiếu khóa: con_hang`): đều đúng.

## Đối chiếu blocking lượt 1

| # | Nội dung lượt 1 | Trạng thái lượt 2 |
|---|---|---|
| 1 | SDK `google-genai` ghi [W09] nhưng registry không chứa chi tiết; ngày truy cập lệch | Đã xử lý phần nguồn: chi tiết trích [W43] (registry ghi đã mở 2026-12-17, khớp ngày trong bài); W09 chỉ còn là con trỏ; chi tiết chưa xác minh được đánh dấu `[Cần kiểm chứng]`. Còn mở: chọn API (xem blocking 1 mới) |
| 2 | Ví dụ 5 lỗi khóa JSON (`ten_san_pham` vs `so_tien_vnd`) | Đã sửa: `SCHEMA_GIAO_DICH` khớp `PROMPT`; đầu ra mẫu đi qua `kiem_tra_json` |
| 3 | `mock_llm` chưa được định nghĩa | Đã có đặc tả giao diện ở mục 3.5. Còn mở: chưa có bản cài đặt (xem blocking 2 mới) |
| 4 | Nhãn "lớp đảo ngược tuần 6" sai theo đề cương | Đã sửa: mục 9 ghi đúng là tuần 6 không có lớp đảo ngược |
| 5 | Mục 10 ghi chú nội bộ; còn placeholder | Đã bỏ mục 10 (đúng template). Còn 4 placeholder, mỗi cái có ghi trạng thái; xem góp ý non-blocking |

Góp ý lượt 1 đã xử lý: đáp án gợi ý đủ 8 câu; quy ước giờ viết lại ở frontmatter; mục 3.3 ghi rõ ToT là cách hiểu khái niệm; tham chiếu Tuần 13, 14 ghi "chưa biên soạn"; Ví dụ 5 chuyển sang buổi thực hành.

## Vấn đề bắt buộc sửa (blocking)

1. **[§3.5 dòng 67–76; Ví dụ 5 dòng 167–196; câu hỏi 8 dòng 236] Chưa chốt API và tên mô hình cho đoạn mã sinh viên phải chạy.** Bằng chứng: `registry.json` W44 (mở 2026-12-17) ghi trang bắt đầu nhanh hiện hướng dẫn Interactions API (`client.interactions.create`, `output_text`), không dùng `generate_content`; bài dạy `generate_content` theo W43 và tự thừa nhận ở dòng 76 `[Cần kiểm chứng: API nào sẽ dùng trong học phần]`. Dòng import `from google.genai import types` còn nhãn `[Cần kiểm chứng]` ngay trong khối mã (dòng 170). Tên mô hình đọc từ biến `GEMINI_MODEL` mà bài không cho giá trị khuyến nghị (dòng 75). Một bài giảng không thể đặt `done` khi chính đoạn mã của nó được ghi là chưa kiểm chứng. Đề xuất sửa: (a) giảng viên chốt API và tên mô hình (câu hỏi 1); (b) cập nhật Ví dụ 5 và mục 3.5 theo lựa chọn, ghi phiên bản và ngày kiểm tra vào registry bằng `python scripts/sources.py` (không sửa tay); (c) gỡ các nhãn `[Cần kiểm chứng]` khỏi khối mã sau khi đã đối chiếu; (d) nếu chưa có khóa để chạy nhánh API, ghi rõ trong mục 9 rằng nhánh này chỉ được giảng viên demo và đã kiểm tra trên máy nào.

2. **[§3.5 dòng 78–84; Ví dụ 5 dòng 182; §9 dòng 275] `mock_llm` chỉ có đặc tả, không có bản cài đặt; Ví dụ 5 và buổi thực hành không chạy được như đã viết.** Bằng chứng: tìm `mock_llm` trong toàn thư mục môn chỉ thấy các tài liệu văn bản (bài giảng, đề cương, clo.json, review, progress), không có tệp mã nào. Nguồn của hàm ghi `[Cần bổ sung tài liệu: tệp mock_llm …]` (dòng 84). Sinh viên được yêu cầu "Cài đặt và chạy Ví dụ 5 bằng `mock_llm`" (§9, 0–10 phút) nhưng không có tệp để chạy, và khối mã Ví dụ 5 dùng `kiem_tra_json` mà không chứa định nghĩa hàm (chỉ có chú thích "dùng lại của Ví dụ 3"). Đề xuất sửa: thêm vào mục 3.5 một bản cài đặt tối thiểu (dict ánh xạ prompt mẫu sang chuỗi JSON, `raise ValueError` với prompt ngoài mẫu) để Ví dụ 5 chạy được khi có một nhánh; hoặc ghi rõ tệp do giảng viên cung cấp, đường dẫn và ngày bàn giao (kèm nguồn `[Cần bổ sung…]` cho đến khi có tệp); và đưa định nghĩa `kiem_tra_json` vào khối mã Ví dụ 5 (hoặc ghi rõ phải sao chép từ Ví dụ 3).

## Góp ý nên sửa (non-blocking)

- **[Ví dụ 5 dòng 166, 185] Lỗi khi có khóa nhưng thiếu tên mô hình.** `os.environ["GEMINI_MODEL"]` ném `KeyError` nếu chỉ đặt khóa. Nên dùng `os.environ.get("GEMINI_MODEL")` kèm thông báo rõ, hoặc ghi "bắt buộc đặt GEMINI_MODEL" ngay trước khối mã.
- **[§9 bảng LT, dòng 259–269] Khối lượng buổi lý thuyết còn nặng.** 100 phút phải dạy mục 3.1–3.4, Ví dụ 1–4 và giới thiệu mục 3.5; Ví dụ 3 (dự đoán ba kết quả) chỉ có 20 phút cùng prompt chaining. Nên rút gọn Ví dụ 1 hoặc đưa phần dự đoán Ví dụ 3 sang đầu buổi thực hành, và ghi rõ thời lượng này đã được giảng viên cân nhắc.
- **[§3.2 dòng 52] Định nghĩa zero-shot không có nguồn.** "Prompt không có ví dụ nào được gọi là zero-shot" là định nghĩa phổ thông, không nằm trong S01 Module 2.3. Nên ghi là khái niệm chung hoặc bổ sung nguồn.
- **[Trích dẫn "(Đề cương học phần, mục X)"] Không theo mã registry.** Ở dòng 86, 162, 236, 257, 281. Verify không bắt lỗi, nhưng CLAUDE.md §1 yêu cầu mã trong ngoặc vuông. Nên đăng ký tài liệu nội bộ (ví dụ mã S hoặc ghi rõ là tài liệu của học phần) rồi trích theo mã.
- **[Đề cương mục 8.3] Chưa liệt kê W43, W44.** Đề cương quy định chỉ dùng nguồn web có nhãn "đã mở trang gốc" (mục 8.3). Bài dùng W43 (dạng mở rộng của W09 trong đề cương) và W44, nhưng hai mã này không có trong danh sách 8.3. Nên cập nhật đề cương (cần giảng viên duyệt, xem câu hỏi 2).
- **[§5 dòng 218; placeholder dòng 58, 75, 84] Bốn đánh dấu `[Cần bổ sung…]`.** Mỗi đánh dấu đã nêu trạng thái, nên chấp nhận được trong bản nháp; trước khi đặt `done` cần giảng viên quyết hoặc bổ sung nguồn (ToT, tên mô hình, tệp mock_llm, lỗi JSON bọc markdown). Lỗi JSON bọc markdown đã được Ví dụ 3 (đầu vào C) minh hoạ, nên có thể bỏ placeholder dòng 218 và ghi chú hiện có.
- **Thiếu đáp án gợi ý theo đơn vị?** Đã đủ 8 câu, không cần sửa.

## Câu hỏi cho giảng viên (cần con người quyết)

1. **Chọn API cho học phần.** Dùng `generate_content` (trang di trú W43) hay Interactions API (trang bắt đầu nhanh W44)? Và tên mô hình hiện hành đặt ở `GEMINI_MODEL` là gì, ngày xác nhận bao nhiêu? (Blocking 1.)
2. **Đề cương mục 8.3 và mục 5 tuần 6.** Có cập nhật đề cương để liệt kê W43, W44 và ghi rõ chọn API đã chốt không? Đề cương tuần 6 vẫn ghi "nghiên cứu có căn cứ (NotebookLM, hoạt động tuỳ chọn)" trong khi bài không còn mục N nào; giảng viên xác nhận đây là chấp nhận được.
3. **mock_llm.** Ai viết và lưu tệp này ở đâu? Có cho sinh viên không, hay chỉ giảng viên dùng? Việc cố định đặc tả trước khi `lab-designer` làm LAB-06 có cần không? (Blocking 2.)
4. **Khóa API cho lớp.** Có khóa `GEMINI_API_KEY` cho buổi demo Ví dụ 5 và buổi thực hành tuần 6 không, hay toàn bộ dùng `mock_llm`? Quyết định này cho biết Ví dụ 5 là demo hay bài tập của sinh viên; hiện đề cương mục 10 điểm 4 vẫn để chờ.
5. **Nguồn cho ToT.** Chấp nhận placeholder đến khi có tài liệu gốc (bài báo Tree of Thoughts) hay giảng viên chỉ định tài liệu? Nếu chấp nhận, bài nên ghi rõ "chỉ nêu khái niệm, không kiểm tra chi tiết thuật toán".
6. **Đơn vị giờ.** Một tiết là 50 phút hay 60 phút? Đề cương mục 5 vẫn ghi giả định 50 phút; nếu là 60 phút, bảng thời gian mục 9 của tuần 6 và A2 cần làm lại.

## Tóm tắt cho phiên sau (người viết sửa theo thứ tự)

Sửa blocking 2 trước (bổ sung bản cài đặt hoặc đặc tả giao nhận mock_llm, đưa định nghĩa `kiem_tra_json` vào Ví dụ 5). Sau đó chờ giảng viên trả lời câu hỏi 1 để sửa blocking 1 (chốt API, gỡ nhãn `[Cần kiểm chứng]`, ghi registry qua `scripts/sources.py`). Xử lý góp ý về khối lượng buổi lý thuyết và trích dẫn theo mã. Chạy lại `verify.py LEC-06` và phản biện lần 3 (n=3). Không đặt `done` khi chưa có quyết định của giảng viên về câu hỏi 1 và 3.
