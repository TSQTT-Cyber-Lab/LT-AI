# Phản biện LEC-12 — lần 2
VERDICT: PASS
Điểm: chính xác 5/5 · căn chỉnh 5/5 · sư phạm 5/5 · đánh giá 4/5 · hình thức 5/5

Phạm vi kiểm tra lượt 2: `diff /tmp/tuan-12.bak curriculum/01-lectures/tuan-12.md` (19 khối thay đổi, dòng 14, 74–78, 128, 131, 191, 230, 356, 437, 549, 559, 565, 593, 599, 605, 607–613, 619). Kiểm bằng script: **không dòng nào thay đổi nằm trong khối mã**, nên không cần chạy lại các ví dụ; kết quả chạy lại ở lượt 1 vẫn giữ nguyên giá trị. `sources/registry.json` (W26, W110, W111, W112, W114, W116).

`python scripts/verify.py LEC-12`: PASS, 0 lỗi, 0 cảnh báo (205 trích dẫn, mọi mã có trong registry; 59.309 ký tự).

Đối chiếu lại nguồn (WebFetch ngày 2026-12-18; công cụ trả **bản lưu đệm**, ngày lưu ghi kèm):
- [W110] (lưu đệm 2026-11-01, cập nhật 2026-10-09): "Inline image data limits your total request size (text prompts, system instructions, and inline bytes) to 20MB"; "For larger requests, upload image files using the File API"; "Files API is also more efficient for scenarios that use the same image repeatedly". Khớp dòng 75.
- [W112] (lưu đệm 2026-11-02, cập nhật 2026-10-19): "The maximum request size is 20 MB, which includes text prompts, system instructions, and files provided inline"; yêu cầu lớn hơn dùng Files API; dùng lại mẫu âm thanh thì tải lên hiệu quả hơn. Khớp dòng 75.
- [W111] (lưu đệm 2026-11-01, cập nhật 2026-10-09): "up to 50MB or 1000 pages", áp dụng cho cả inline lẫn Files API; inline "best suited for smaller documents or temporary processing"; "We recommend you use Files API for larger files or when you intend to reuse a document across multiple requests" và cho "larger documents that you need to refer to in multi-turn interactions"; trang **không** nêu 20 MB. Khớp dòng 76.
- [W114] (lưu đệm 2026-11-22): Bảng 5, S1 gồm phiếu không hoà, hoà và không nhất quán (tính là hoà); S2 chỉ phiếu không hoà; GPT-4 pairwise–người S2 85%, người–người S2 81%, S1 66% và 63% (lượt 1). Mục 3.3: "Due to limited data and small differences, our study cannot determine whether the models exhibit a self-enhancement bias." Khớp dòng 191, 230, 437, 559.
- [W116] (không hiển thị ngày lưu): năm kỹ thuật "Human", "Code", "LLM-as-judge", "Decision model", "Pairwise"; "Create 5-10 examples of what "good" looks like for each critical component"; "Create 10–20 high-quality examples covering common scenarios and edge cases". Khớp dòng 128, 131.

## Kiểm từng ý của lượt 1
- **Blocking 1 — đã xử lý.** Dòng 74–76 tách giới hạn theo loại dữ liệu: ảnh và âm thanh nhúng trực tiếp ≤ 20 MB tổng yêu cầu [W110][W112]; PDF 50 MB/1000 trang cho cả nhúng lẫn Files API [W111]. Con số 20 MB không còn gắn [W111]. Tóm tắt dòng 565 sửa tương ứng. Bảng dòng 83 (PDF "tối đa 50 MB hoặc 1000 trang") nay **không còn mâu thuẫn** với đoạn văn; `grep` không còn chỗ nào khác ghi 20 MB cho PDF.
- Non-blocking 1 (ghi chú bản lưu đệm) — đã xử lý: dòng 14 nói rõ; mục 8 ghi ngày lưu đệm cho W109, W111, W112, W113, W114, W117 và "không hiển thị ngày lưu" cho W115, W116; ngày khớp lần kiểm này và registry (W111, W112).
- Non-blocking 2 (mốc 80% trên phiếu không hoà; tự đề cao chưa kết luận) — đã xử lý ở dòng 191, 230, 437, 559; số liệu khớp Bảng 5 và mục 3.3.
- Non-blocking 3 (W116 năm loại evaluator) — đã xử lý ở dòng 128; thêm gợi ý 5–10 ví dụ ở dòng 131, đúng nguồn.
- Non-blocking 4 (Q03 ở cấu hình B) — đã xử lý ở dòng 549. Câu trích "Mật khẩu tài khoản công ty dài ít nhất 12 ký tự và phải đổi sau mỗi 90 ngày." có nguyên văn trong `bao-mat.md` (dòng 273) và khớp kết quả tự in thêm ở lượt 1.
- Non-blocking 5 (so sánh xấp xỉ với ngưỡng 4000 token) — đã xử lý ở dòng 356.
- Non-blocking 6 (ngày W26) — đã xử lý: mục 8 dòng 599 ghi "truy cập 2026-12-17", khớp registry.
- Non-blocking 7 (đáp án câu 10) — đã xử lý ở dòng 593 ("phiếu peer review ở mục 9 của bài này").
- Non-blocking 8 (lịch buổi chặt) — đã xử lý ở dòng 619 (giao tự đọc RAGAS mục 3.5 và Ví dụ 2(c), kiểm qua câu hỏi 3).

Không phát hiện lỗi mới do các thay đổi gây ra.

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
1. [Dòng 191, 437] Bảng 5 của [W114] còn có dòng GPT-4 **chấm đơn** (single-answer) với người: S2 85%/84%. Câu "con số này là của so sánh cặp" đúng với nhãn người (luôn là phiếu so cặp) nhưng có thể nói rõ hơn: "nhãn người là phiếu so cặp; cả judge so cặp lẫn chấm đơn đều đạt khoảng 85% ở S2". Con số S1 63% của người–người là lượt 1 (lượt 2 là 67%); chữ "khoảng" chấp nhận được, có thể ghi "lượt 1".
2. [Registry W26] Ghi chú registry vẫn chỉ liệt kê §3.4.4.2, §3.4.4.6, §3.4.4.9, chưa nhắc §3.4.4.5 Cohen's kappa mà bài trích (lượt 1 đã xác nhận trang có nội dung này). Nên cập nhật ghi chú qua `scripts/sources.py` nếu script hỗ trợ; không ảnh hưởng tính đúng của bài.

## Câu hỏi cho giảng viên (cần con người quyết)
Ba câu hỏi của lượt 1 (kho dùng chung LAB-11/LAB-12; ngưỡng từ chối 0,35 so với 0,25/0,27; kappa bắt buộc hay khuyến khích trong T3) vẫn chờ thầy quyết; không chặn PASS.

---

# Phản biện LEC-12 — lần 1
Điểm: chính xác 4/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi kiểm tra: `curriculum/01-lectures/tuan-12.md` (648 dòng, 56.858 ký tự); `curriculum/00-syllabus/clo.json` (CLO5, CLO6, tuần 12); `curriculum/00-syllabus/de-cuong-chi-tiet.md` (dòng tuần 12 mục 5, mục 7.2–7.3 rubric A3 T3, mục 8.3); bài tuần 6 (mục 3.5–3.6: `chats.create`, `response_json_schema`), tuần 10 (mục 3.5), tuần 11 (mục 3.5–3.7, `nhung_gia.py`, `kho_rag.py`, `kho/nghi-phep.md`, Ví dụ 4b, 6); `sources/registry.json` (S01, W09, W23, W26, W43, W46, W97, W98, W104, W109–W117); `sources/md/S01-giao-trinh-lap-trinh-ai.md` (dòng 313–320, 330–337, 358, 401, 408).

`python scripts/verify.py LEC-12`: PASS, 0 lỗi, 0 cảnh báo (201 trích dẫn, mọi mã có trong registry).

Môi trường chạy lại: Python 3.13.18, `langchain` 1.7.0, `langchain-core` 1.9.5, `langchain-text-splitters` 1.2.0, `langgraph` 1.3.4, pandas 3.0.5, scikit-learn 1.10.0, NumPy 2.5.3 (khớp ghi chú đầu bài). Trích nguyên văn `nhung_gia.py`, `kho_rag.py`, `kho/nghi-phep.md` từ tuần 11 và hai tệp `cong-tac-phi.md`, `bao-mat.md` từ khối text đầu mục 4 tuần 12 (chèn dòng trống giữa các đoạn như bài dặn). Kết quả:
- `dung_kho(200, 40)` cho đúng 9 chunk `bao-mat.md#0..2`, `cong-tac-phi.md#3..5`, `nghi-phep.md#6..8`; độ dài chunk nghỉ phép 169/180/125 khớp tuần 11.
- Ví dụ 1a, 1b, 1c, judge giả lập (mục 3.6), Ví dụ 4, Ví dụ 5, Ví dụ 6 (`evals_rag.py`): **mọi kết quả chép trong bài khớp từng ký tự**, trừ hai cột `p50_ms`/`p95_ms` (khác giữa các lần chạy, bài đã ghi chú). Bảng chi tiết cấu hình B (tự in thêm) xác nhận: Q03 top-1 0,5485 hạng 1 và đúng; Q09 chuyển thành từ chối đúng; không câu nào từ đạt thành không đạt.

Tính lại độc lập bằng Python (numpy, pandas, scikit-learn):
- Ví dụ 2: $T_{20} = 4150$; tổng 45.000; lượt đầu vượt 4000 là lượt 20; giữ 3 lượt: 17.800, giảm 60,4%; ảnh 300×200 → 258, 960×540 và 1920×1080 → 6 ô = 1548; PDF 12 trang 3096; 150 s âm thanh 4800. Đúng.
- Ví dụ 3: Hit@1 0,4; Hit@3 0,8; Recall@3 0,7; Recall@5 0,8; Precision@3 0,333; MRR 0,567. Đúng.
- Ví dụ 4: trung bình 2,015; p50 1,35; p95 6,935; 18/20 ≤ 3 s; bỏ hai giá trị lớn còn 1,333. Đúng.
- Ví dụ 5: $p_o$ 0,8333; $p_e$ 0,6111; κ 0,5714 (khớp `cohen_kappa_score`); ma trận [[8,0],[2,2]]. Đúng.
- Ví dụ 6 kiểm tay: Hit@3 0,875; MRR A 0,583, B 0,646. Đúng.
- Đáp án câu 2: 3260 / 27.900 / 12.300 / 55,9%. Câu 3: 1548 / 7740 / 7680. Câu 4: 0,667 / 0,833 / 0,514. Câu 5: 1,49 / 1,1 / 3,325. Câu 6: 0,70 / 0,56 / 0,318. Đúng hết.

Đối chiếu trích dẫn (WebFetch ngày 2026-12-18; công cụ trả **bản lưu đệm**, ngày lưu ghi kèm):
1. [S01] dòng 319–320 (Retrieval & Chat Memory; đa phương thức Gemini văn bản/hình ảnh/âm thanh/video), 337 ("Start with evals", latency, tỷ lệ lỗi, chi phí token), 401 (Evals ≥20 câu, độ chính xác và độ trễ), 408 (tiêu chí 3, tỷ lệ đúng, latency). Trích nguyên văn khớp.
2. [W109] (lưu đệm 2026-10-27): định nghĩa short-term memory trong một thread; context window, "perform poorly over long contexts", "distracted", chậm và đắt; `from langgraph.checkpoint.memory import InMemorySaver`; `langgraph-checkpoint-postgres`, `checkpointer.setup()`; trim bằng `@before_model`; `RemoveMessage`, `REMOVE_ALL_MESSAGES`; lịch sử bắt đầu bằng tin nhắn user, tool call phải có tool result; `SummarizationMiddleware(..., trigger=("tokens", 4000), keep=("messages", 20))`. Khớp.
3. [W110] (lưu đệm 2026-11-01, cập nhật 2026-10-09): 20 MB cho toàn yêu cầu nhúng; PNG/JPEG/WEBP/HEIC/HEIF; 3.600 ảnh/yêu cầu; 258 token nếu ≤ 384 px, ô 768×768; crop unit `floor(min(w,h)/1.5)`, ví dụ 960×540 → 360; đặt prompt sau ảnh; `media_resolution`; nhãn Legacy. Khớp.
4. [W111] (lưu đệm 2026-11-01, cập nhật 2026-10-09): 50 MB hoặc 1000 trang; 258 token/trang; text, images, diagrams, charts, tables; "document vision only meaningfully understands PDFs", loại khác "extracted as pure text". Khớp — **nhưng** trang không nêu giới hạn 20 MB và ghi rõ giới hạn 50 MB/1000 trang "applies to both inline data and Files API uploads" (xem blocking 1).
5. [W112] (lưu đệm 2026-11-02, cập nhật 2026-10-19): 13 MIME (có `audio/webm`); 9,5 giờ/prompt; 32 token/giây; tóm tắt, hỏi đáp, phiên âm, dịch, `MM:SS`; không hỗ trợ phiên âm thời gian thực; 20 MB cho yêu cầu nhúng. Khớp.
6. [W113] (lưu đệm 2026-11-11): mục 3 "we usually do not have access to human-annotated datasets or reference answers"; $F = |V|/|S|$; answer relevance trung bình cosine; context relevance tỷ lệ câu trích; mục 4 Bảng 1: 0,95 / 0,78 / 0,70. Khớp.
7. [W114] (lưu đệm 2026-11-22): mục 3.1 ba kiểu judge; mục 3.3 bốn hạn chế; mục 3.4 đổi chỗ, few-shot 65,0% → 77,5%, CoT, tham chiếu; Tóm tắt "over 80% agreement". Khớp về câu chữ; có hai sắc thái chưa nêu (non-blocking 2).
8. [W115] (không hiển thị ngày lưu): Correctness cần đáp án tham chiếu; Relevance/Groundedness/Retrieval relevance không cần; schema có `explanation` đặt trước boolean; prompt yêu cầu giải thích "step-by-step". Khớp.
9. [W116] (không hiển thị ngày lưu): dataset/example, đầu ra tham chiếu chỉ evaluator dùng; offline/online; regression testing; "Create 10–20 high-quality examples covering common scenarios and edge cases". Khớp — trừ "bốn loại" evaluator (non-blocking 3).
10. [W117] (lưu đệm 2026-11-20): MRR = nghịch đảo hạng của câu trả lời đúng đầu tiên, 0 nếu không có, trung bình trên các câu. Khớp.
11. [W09] (lưu đệm 2026-11-02, cập nhật 2026-10-15; không thấy chuyển hướng): "we strongly recommend you to migrate", Before `google-generativeai` / After `google-genai`. Khớp.
12. [W26] (lưu đệm 2026-12-17): mục 3.4.4.5 Cohen's kappa, "between -1 and 1. Scores above .8 are generally considered good agreement; zero or lower means no agreement (practically random labels)"; dùng so nhãn của các người gán. Khớp.
13. [W97] (không hiển thị ngày lưu): query enhancement ("rewriting unclear queries, generating multiple variations, or expanding queries with additional context"), retrieval validation, answer validation; độ trễ chịu ảnh hưởng của "performance of retrieval steps" (API response times, database queries). Khớp.

## Vấn đề bắt buộc sửa (blocking)
1. [Mục 3.3, dòng 74; Tóm tắt dòng 561] Câu "Hai cách đưa tệp vào: **nhúng trực tiếp** (tổng yêu cầu tối đa 20 MB) hoặc **Files API** … [W110][W111][W112]" và "nhúng ≤ 20 MB" áp chung cho cả PDF và trích [W111]. Bằng chứng: trang [W111] (Document understanding, cập nhật 2026-10-09) không có con số 20 MB, và viết giới hạn 50 MB hoặc 1000 trang "applies to both inline data and Files API uploads"; con số 20 MB chỉ có ở [W110] và [W112]. Hệ quả: khẳng định gắn mã nguồn không chứa nó (trái nguyên tắc 1 của CLAUDE.md) và mâu thuẫn ngay với bảng dòng 79 (PDF "tối đa 50 MB hoặc 1000 trang"). Đề xuất: ghi giới hạn 20 MB cho ảnh và âm thanh nhúng trực tiếp [W110][W112]; với PDF ghi đúng theo [W111] (50 MB/1000 trang cho cả nhúng lẫn Files API; Files API khuyên dùng khi tài liệu lớn hoặc dùng lại qua nhiều lượt); sửa dòng Tóm tắt tương ứng. Nếu muốn giữ khuyến nghị thận trọng "giữ yêu cầu nhúng dưới 20 MB", ghi rõ đó là khuyến nghị của bài, không gắn [W111].

## Góp ý nên sửa (non-blocking)
1. [Dòng 14, mục 8 dòng 601, 604, 605, 606, 609] Ghi chú bản lưu đệm chưa nhất quán: bài chỉ ghi lưu đệm cho W97, W110; registry ghi W111 lưu đệm 2026-11-01, W112 lưu đệm 2026-11-02 nhưng mục 8 chỉ ghi "trang cập nhật". Lần kiểm này WebFetch trả bản lưu đệm cho W109 (2026-10-27), W113 (2026-11-11), W114 (2026-11-22), W117 (2026-11-20). Đề xuất ghi kèm ngày lưu đệm cho từng nguồn W như đã làm với W97, W110.
2. [Mục 3.6 dòng 187; Ví dụ 5 dòng 433] Mốc "trên 80% đồng thuận" của [W114] đo trên phiếu **không hoà** của bài so sánh cặp (Bảng 5, thiết lập S2: GPT-4–người 85%, người–người 81%; tính cả hoà khoảng 66% và 63%). Ví dụ 5 đặt tỷ lệ khớp 83% của chấm nhị phân có tham chiếu cạnh mốc này. Nên thêm một câu nói rõ hai thiết lập khác nhau. Thêm nữa, ở mục 3.3 bài báo nói chưa đủ dữ liệu để kết luận có thiên lệch tự đề cao. Nên ghi "bài báo nêu khả năng, chưa kết luận".
3. [Mục 3.4 dòng 124] "Evaluator có bốn loại": trang [W116] hiện liệt kê năm cách (thêm một loại ngoài bốn loại bài nêu), và có chỗ khác khuyên "5-10 examples" cho mỗi thành phần quan trọng. Nên viết "các loại chính gồm…" thay cho "có bốn loại".
4. [Ví dụ 6, Đánh giá B dòng 545] Ở cấu hình B, Q03 được chấm đúng vì bước sinh giả lập trích câu trùng âm tiết với **câu hỏi trong lịch sử** (độ dài mật khẩu), và câu đó tình cờ chứa cả "90 ngày". Có thể thêm một câu dùng chính trường hợp này làm ví dụ về giới hạn của evaluator từ khoá (đúng từ khoá chưa chắc là trả lời đúng ý câu hỏi). Đây cũng là lý do cần LLM judge hoặc người chấm mẫu.
5. [Ví dụ 2(a) dòng 352–355] Ngưỡng `trigger=("tokens", 4000)` của `SummarizationMiddleware` tính trên các tin nhắn trong trạng thái agent; $T_i$ của bài gồm cả system prompt và ngữ cảnh cố định. Nên ghi "so sánh xấp xỉ".
6. [Mục 8 dòng 595] W26 ghi "mở lại 2026-12-18" và trích mục 3.4.4.5 Cohen's kappa, nhưng registry W26 vẫn ghi truy cập 2026-12-17 và ghi chú không nhắc kappa. Nên cập nhật ghi chú nguồn qua `scripts/sources.py` (nếu script hỗ trợ), hoặc sửa ngày trong bài cho khớp registry.
7. [Đáp án câu 10, dòng 589] "mẫu ở mục 9" dễ hiểu nhầm thành mục 9 của đề cương (Quy định của học phần). Nên ghi "phiếu peer review ở mục 9 của bài này".
8. [Mục 9] Buổi lý thuyết 100 phút gồm 7 tiểu mục và 6 ví dụ (có chạy trực tiếp Ví dụ 1). Lịch hợp lý nhưng chặt. Nên ghi rõ phần nào giao sinh viên tự đọc nếu thiếu giờ, ví dụ RAGAS ở mục 3.5 hoặc Ví dụ 2(c).

## Câu hỏi cho giảng viên (cần con người quyết)
1. Bài thay hai tệp `cong-tac-phi.md` và `bao-mat.md` của kho tuần 11 bằng bản 3 đoạn (kho thành 9 chunk; tuần 11 là 7 chunk). LAB-11 và LAB-12 có dùng chung kho không? Nếu có, thầy chọn bản kho nào làm chuẩn để mã chunk và điểm trong hai tuần khớp nhau?
2. Ngưỡng từ chối: tuần 11 (Ví dụ 4b) dùng 0,35, tuần 12 dùng 0,25/0,27 trên cùng embedding đồ chơi. Có cần một câu nối giải thích sự khác biệt này (kho khác, mục đích minh hoạ khác) không?
3. Đồ án có bắt buộc báo cáo kappa giữa judge và người chấm trong tiêu chí T3, hay chỉ khuyến khích?
