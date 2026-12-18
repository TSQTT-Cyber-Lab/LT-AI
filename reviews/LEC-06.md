# Phản biện LEC-06 — lần 1
VERDICT: PASS
Điểm: chính xác 5/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi kiểm tra: `curriculum/01-lectures/tuan-06.md` (420 dòng); `curriculum/00-syllabus/clo.json` (CLO3, tuần 6); `curriculum/00-syllabus/de-cuong-chi-tiet.md` (dòng 12, 64, 75–86, 121, 131, 181); `templates/lecture.md`; `sources/registry.json` (S01, W09, W43–W53; các W đều `md: null`); `sources/md/S01-giao-trinh-lap-trinh-ai.md` (dòng 138–155, 206, 208–219). Mở trang gốc bằng WebFetch ngày 2026-12-18: W43, W44, W45, W46, W47, W49, W50, W52, W53. Chạy lại mã Ví dụ 2, Ví dụ 3 và đáp án câu 6, câu 7 ngoại tuyến (Python 3, Pydantic 2.13.5).

Kết quả `python scripts/verify.py LEC-06`: PASS, 0 lỗi, 1 cảnh báo (3 đánh dấu `[Cần bổ sung…]` ở dòng 161, 373, 409). Không có ✗. Cả ba đánh dấu đều đúng quy tắc thiếu nguồn (tên mô hình và khoá API chốt cho lớp; ví dụ chính thức gộp `system_instruction` với `response_json_schema`; cấu hình phòng máy), không phải lỗi của maker.

## Kiểm tra độc lập (trích dẫn đã đối chiếu nguồn)
1. [S01, Module 2.3] 4 thành phần Goal – Context/Role – Input Data – Structured Output; bắt đầu đơn giản, ràng buộc rõ, ưu tiên câu khẳng định (dòng 34–36): khớp nguyên văn S01 dòng 149.
2. [S01, Module 2.3] few-shot, CoT/ToT, ReAct, Prompt Chaining kèm feedback loop, NotebookLM grounded sources (dòng 50, 61, 65, 67, 78, 166): khớp S01 dòng 151–155.
3. [S01, Bài thực hành Chương 2] chuỗi 3 prompt Role-playing/Few-shot/CoT sang JSON; JSON hợp lệ 100% parse được bằng Python (dòng 107, 259): khớp S01 dòng 212, 219. Câu 9 cải biên đúng từ tự luận 2 (S01 dòng 206), có ghi nguồn.
4. [W43] "guarantees syntactically correct JSON, it does not guarantee the values are semantically correct… Always validate"; `response_mime_type`, `response_json_schema: Recipe.model_json_schema()`, `model_validate_json(response.text)`; dùng `description`, kiểu cụ thể (`integer`, `enum`); trang gắn nhãn Legacy; ví dụ dùng `gemini-3.8-flash` (dòng 110–112, 146–158, 161–162): khớp.
5. [W44] `minLength`/`maxLength` "not enforced during constrained decoding and are ignored by the server"; `minItems`/`maxItems` "are enforced" (dòng 112, 344): khớp.
6. [W45] định nghĩa zero-/few-shot; "always include few-shot examples"; quá nhiều ví dụ có thể overfit; định dạng ví dụ nhất quán; persona trong system instruction; chain và aggregate; structured output cho JSON Schema phức tạp; Gemini 2.5 và 3 tự sinh "thinking"; "State your goal clearly and concisely" (dòng 38–42, 50–53, 63, 78, 109): khớp.
7. [W46] `pip install -q -U google-genai`, `GEMINI_API_KEY`, `genai.Client()` không truyền khoá, `generate_content`, `response.text`, `chats.create`/`send_message` (dòng 125–128): khớp.
8. [W47] `types.GenerateContentConfig(system_instruction=...)`; Gemini 4 và 3.6+ bỏ qua `temperature`/`top_p`/`top_k`, cảnh báo deprecation, sẽ trả lỗi 400; Gemini 3 trước đó giữ mặc định (dòng 130, 163): khớp.
9. [W49] ToT tổng quát hoá CoT, tự đánh giá, nhìn trước/quay lui; Game of 24: GPT-4 CoT 4%, ToT 74% (dòng 65): khớp nguyên văn abstract.
10. [W50, mục 3.1–3.2] `search[entity]` trả 5 câu đầu hoặc gợi ý top-5 thực thể; `lookup[string]` trả câu tiếp theo chứa chuỗi (Ctrl+F); `finish[answer]`; quỹ đạo gồm nhiều bước thought-action-observation (dòng 67): khớp, số mục đúng.
11. [W52] `json_invalid`, `missing`, `int_parsing` (dòng 119, 253, 256, 312): khớp. (`literal_error` cũng có trên trang W52, xem N4.)
12. [W53] 3–5 ví dụ, relevant/diverse/structured trong thẻ `<example>`; chaining tường minh hữu ích khi cần kiểm tra đầu ra trung gian; self-correction nháp → rà soát → sửa, mỗi bước một lời gọi API; đặt đáp án trong `<answer>`; "think thoroughly" thường tốt hơn kế hoạch từng bước viết tay (dòng 54, 61, 63, 78, 324): khớp.
13. Chạy lại mã: Ví dụ 2 cho đúng 4 dòng kết quả như dòng 245–248; Ví dụ 3 cho đúng dòng 306–307; câu 6 (b) → `LOI_SCHEMA ['missing']`, (c) → `LOI_CU_PHAP` dòng 1 cột 1, khớp đáp án dòng 370. Tính lại số liệu: 0,98 × 0,95 × 0,90 = 0,8379; 0,98 × 0,95 × 0,999 ≈ 0,9301; 0,9⁴ = 0,6561; 0,9³ × 0,99 = 0,72171 ≈ 0,7217; Ví dụ 4: 72 − 15 + 24 = 81. Tất cả đúng.
14. Công thức mục 3.4 ($\prod p_i$, $1-(1-p)^k$) được ghi rõ là mô hình đơn giản hoá của giảng viên, không gán cho nguồn, có nêu giả định độc lập và giới hạn (cận trên lạc quan). Chấp nhận được.

Không tìm thấy lỗi chuyên môn hay trích dẫn sai nguồn trong các điểm đã kiểm tra.

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
1. [Ví dụ 3, dòng 281–291] Prompt B2 và B3 không đủ 4 thành phần mà chính bài giảng (mục 3.1) và rubric S01 (dòng 218: "Mỗi prompt có đủ 4 thành phần chuẩn") yêu cầu: B3 không có vai trò/ngữ cảnh, dữ liệu đầu vào không được đánh dấu ranh giới bằng thẻ như Ví dụ 1. Buổi thực hành (dòng 415) lại yêu cầu "mỗi prompt đủ 4 thành phần, dựa trên khung Ví dụ 3", nên sinh viên dễ chép khung thiếu. Đề xuất: bổ sung dòng vai trò và thẻ `<y_chinh>` cho B2, B3, hoặc ghi chú rằng mã rút gọn để dễ đọc và chỉ ra phần cần thêm.
2. [Ví dụ 3, dòng 264–277] `mock_llm` giữ trạng thái bằng biến toàn cục `_lan_goi_buoc3`; chạy lại ô trong notebook thì lần 1 đã hợp lệ và không còn minh hoạ vòng phản hồi. Đề xuất: đặt lại bộ đếm ở đầu `chay_chuoi` hoặc thêm một dòng nhắc chạy lại từ đầu.
3. [Mục 1 dòng 20 và câu 5 dòng 363] Mục tiêu ghi ToT/ReAct ở Bloom 2, nhưng câu 5 (viết quỹ đạo ReAct) gắn Bloom 3. Đề xuất: hạ câu 5 về Bloom 2 (giải thích/hoàn thiện quỹ đạo cho trước) hoặc ghi trong mục tiêu rằng sinh viên viết được quỹ đạo ReAct dạng văn bản ở Bloom 3.
4. [Dòng 253] Mã `literal_error` ghi "theo kết quả chạy", trong khi trang W52 có mô tả lỗi này ("input value is not one of the expected literal values"). Có thể trích [W52] trực tiếp.
5. [Mục 8 dòng 389; registry W53] URL W53 (`.../chain-prompts`) có liên kết canonical là `https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices`. Nội dung đã khớp, nhưng nên cập nhật URL hoặc ghi chú chuyển hướng như đã làm với W09. Cụm "với mô hình có chế độ thinking" (dòng 63) là diễn giải; nguồn đặt ý này trong mục hướng dẫn về thinking, không sai.
6. [Kế hoạch LT dòng 402–405] 100 phút cho 6 mục và 4 ví dụ là sát: Ví dụ 3 (chuỗi + vòng phản hồi, nội dung trọng tâm của lab và A2 Phần 3) chỉ có 8 phút, trong khi CoT/ToT/ReAct có 18 phút. Cân nhắc rút ToT/ReAct xuống mức giới thiệu 10 phút để Ví dụ 3 có khoảng 15 phút.
7. [Câu hỏi ôn tập] Có đáp án gợi ý cho câu 5–9; câu 1–4 chưa có. Không bắt buộc với bài giảng, nhưng nên bổ sung ý chính để dùng lại cho quiz tuần 7.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Chốt tên mô hình Gemini và nguồn khoá API cho lớp (dòng 161, 409; đề cương mục 10, điểm 4). Nếu không có khoá, toàn bộ lab tuần 6 chạy bằng `mock_llm`: thầy có chấp nhận phương án này cho phần bài thực hành của A1 không?
2. Tài liệu chính thức đã gắn nhãn Legacy cho `generate_content` và có Interactions API mới (dòng 162). Giữ `generate_content` theo đề cương hay chuyển sang Interactions API (ảnh hưởng tuần 11–14)?
3. W47 cho biết Gemini 4 và 3.6+ bỏ qua `temperature`/`top_p`/`top_k` (dòng 163). Thầy đồng ý để Tuần 7 làm thực nghiệm giải mã trên mô hình mã nguồn mở hoặc logits mẫu, không qua Gemini API?
