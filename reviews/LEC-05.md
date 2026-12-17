# Phản biện LEC-05 — lần 3
VERDICT: REVISE
Điểm: chính xác 5/5 · căn chỉnh 4/5 · sư phạm 3/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi kiểm tra: đọc trực tiếp `curriculum/01-lectures/tuan-05.md` (bản sau lượt sửa 2); `curriculum/00-syllabus/clo.json`; `curriculum/00-syllabus/de-cuong-chi-tiet.md` (tuần 5 dòng 63, quiz dòng 110–111 và 119, phân bổ dòng 60, mục 8.3 dòng 158); `sources/registry.json` (W38–W41, md: null); `sources/md/S01-giao-trinh-lap-trinh-ai.md` (Module 2.1 dòng 131, Module 2.2 dòng 140–145); trang gốc W39 mở bằng WebFetch ngày 2026-12-17.

Lưu ý về verify.py: lệnh Bash bị từ chối trong phiên này nên không chạy được `python scripts/verify.py LEC-05`. Kết quả verify lần 2 trong `reviews/LEC-05.md` ghi 2 placeholder, nhưng bản hiện tại có 3 placeholder (dòng 79, 100, 163), nên kết quả cũ đã lỗi thời. Cần chạy lại verify.py ở phiên chính trước khi xét PASS.

## Kiểm tra từng ý của phản biện lần 2
- **Blocking 1 (bảng thực hành gắn CLO1 cho hoạt động Bloom 3): ĐÃ XỬ LÝ.** Dòng 228–233 đều Bloom 2; có ghi chú nêu hoạt động tự viết BPE thuộc LAB-05 (Bloom 3, không tính vào CLO1).
- **N-A (Ví dụ 1, bước 2): ĐÃ SỬA.** Dòng 112 ghi 20 (u+g) > 17 (p+u) > 16 (u+n) > 15 (h+u). Đã tính lại, đúng.
- **N-B (tiếng Việt suy luận từ W39): ĐÃ SỬA.** Dòng 158–159 ghi rõ đây là suy luận, W39 không khảo sát tiếng Việt.
- **N-C (chi phí theo token): ĐÃ SỬA** bằng placeholder dòng 163 và dùng "thường tăng".
- **N-D (câu 6 mục 7): ĐÃ SỬA.**
- **N3 (placeholder Q/K/V và khối Transformer): CHƯA SỬA** — đúng quy tắc thiếu nguồn, xem mục câu hỏi.
- **N5, N6, N8: CHƯA SỬA** — xem bên dưới.

## Kiểm tra độc lập (trích dẫn đã đối chiếu nguồn)
1. [W39] word-level: "love", "loving", "loved" phình từ vựng, `<unk>` với từ mới (dòng 34): khớp trang gốc.
2. [W39] character-level: "l" mang ít nghĩa hơn "love", không có `<unk>` (dòng 36): khớp.
3. [W39] ví dụ "annoyingly" → "annoying", "ly" hoặc "annoy", "ing", "ly" (dòng 38): khớp nguyên văn.
4. [W39] kích thước từ vựng BPE = base vocabulary + số merge (dòng 58, 178): khớp.
5. [W39] BPE dùng bởi Llama, Gemma, Qwen2; WordPiece thuộc họ BERT (dòng 160): khớp.
6. [W39] Ví dụ BPE: tần suất hug 10, pug 5, pun 12, bun 4, hugs 5; gộp "ug" rồi "un"; vocabulary sau hai lần gộp [b, g, h, n, p, s, u, ug, un] (dòng 111–114): khớp từng bước.
7. [W39] WordPiece dùng điểm tương quan thay vì tần suất thuần; Unigram loại token ít đóng góp (dòng 171): khớp mô tả.
8. [S01, Module 2.2] self-attention, tokenization (từ hoặc subword), word embeddings, hai giai đoạn huấn luyện, Frontier Models GPT/Gemini/Claude, DeepSeek R1/Qwen/Llama, MMLU/HumanEval (dòng 96–103): khớp dòng 140–145.
9. Tính lại số liệu: Ví dụ 2 (hàng 1 ≈ [1,660; 2,660], hàng 2 ≈ [2,340; 3,340]); câu 5 ≈ [0,670; 0,330]; câu 4 (vòng 1 pu 17, vòng 2 pun 12); câu 8 (h+ug 15, gộp "hug"); shape Ví dụ 3 (2,3,4) và câu 6 (4,6,8): tất cả đúng.
10. [W40] và [W41] (Scaled Dot-Product, √d_k, sin/cos, nn.Embedding (*, H)): chỉ đối chiếu ở lần 2 của phản biện trước, không mở lại trong lần này.

Không có lỗi chuyên môn nào được tìm thấy trong các trích dẫn đã kiểm tra.

## Vấn đề bắt buộc sửa (blocking)
1. **[Mục 9, bảng lý thuyết dòng 214–220; mục 1 dòng 18–22]** Nội dung buổi lý thuyết quá dày so với 100 phút. Khung 10–30 phút phải dạy ba cách tách token, ví dụ BPE ba bước và phân biệt ba thuật toán. Khung 45–70 phải dạy công thức attention, sơ đồ và Ví dụ 2 (bốn bước số học). Khung 70–85 phải dạy positional encoding, kiến trúc tổng quát và hai giai đoạn huấn luyện. Khung 85–95 còn có benchmark và Ví dụ 4. Trong khi đó chính bài viết nói tuần này "không so điểm benchmark" (dòng 103). Đề xuất sửa: chuyển phần benchmark và bức tranh mô hình đóng/mở (dòng 103, 221) sang tự học, hoặc rút Ví dụ 4 xuống thảo luận 2 phút; và ghi rõ trong khung 70–85 chỉ dạy khái niệm positional encoding, không kèm chứng minh (đã có dòng 94 nhưng chưa phản ánh trong kế hoạch).

2. **[Mục 9 dòng 210–224; so với đề cương tuần 5 dòng 63 và quiz dòng 110–111, 119]** Kế hoạch lên lớp không phản ánh mục tuần 5 đã nêu trong đề cương: (a) đề cương ghi "Quiz 2" trong tuần 5, và clo.json/đề cương dùng quiz tuần 5 làm minh chứng CLO1 trong A1, nhưng bài giảng không có khung thời gian nào cho quiz; (b) đề cương ghi lab "tokenizer và độ tương đồng embedding bằng Hugging Face", bài giảng ghi LAB-05 "dự kiến" và không nhắc độ tương đồng (cosine); (c) đề cương ghi câu hỏi đầu buổi "so sánh CNN/Transformer/Diffusion", bài giảng không có. Đề xuất sửa (chọn một): (i) thêm vào kế hoạch khung 5–10 phút cho Quiz 2 hoặc ghi rõ quiz diễn ra ở buổi thực hành, và ghi rõ lab LAB-05 có độ tương đồng cosine hay không; hoặc (ii) yêu cầu giảng viên cập nhật đề cương (mục 4 bên dưới), rồi bài giảng bám theo bản đã sửa. Không để cả hai nguồn nói khác nhau.

## Góp ý nên sửa (non-blocking)
- **N-1 [Mục 3.3, dòng 79]** Placeholder về phép chiếu tuyến tính tạo Q, K, V. Đúng quy tắc khi thiếu nguồn; verify.py đang cảnh báo. Cần giảng viên cung cấp nguồn hoặc chấp nhận ghi chú hiện tại.
- **N-2 [Mục 3.4, dòng 100]** Placeholder về khối encoder/decoder. Ghi chú đã nêu rõ không dạy chi tiết; chấp nhận được, nhưng nên xác nhận với đề cương.
- **N-3 [Ví dụ 4, dòng 163]** Placeholder về tính phí và độ trễ theo token, đã đúng quy tắc. Ghi "sẽ dùng ở tuần 10" đã có.
- **N-4 [Lỗi thường gặp, dòng 173]** Dòng ghi "Suy luận từ thiết kế trong [W40], mục 3.5" đã đúng. Không cần sửa.
- **N-5 [Đáp án câu 4, mục đáp án gợi ý]** Ghi chú "(u,n) chỉ có 4+12=16" tính trên vòng 1 trước khi gộp; cần thêm một dòng "trước khi gộp" để sinh viên không nhầm với vòng 2.
- **N-6 [Mục 1 và 9]** Mục 1 nói tự tính BPE là Bloom 3 thuộc LAB-05, đúng. Nên thêm một câu tương tự trong mục 1 để tránh sinh viên nghĩ mục tiêu bao gồm việc tự gộp.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Tuần 5 có Quiz 2 không, và đặt ở buổi lý thuyết hay thực hành? Quiz này là minh chứng CLO1 trong A1 nên cần quyết định (blocking 2).
2. Lab tuần 5 có đưa độ tương đồng embedding (cosine) như đề cương, hay cập nhật đề cương bỏ mục này?
3. Phép chiếu tuyến tính tạo Q, K, V từ embedding: nguồn nào sẽ đưa vào registry? Nếu chưa có, chấp nhận việc sinh viên chỉ học công thức với Q, K, V cho sẵn?
4. Câu hỏi mở đầu "so sánh CNN/Transformer/Diffusion" trong đề cương có giữ không? Nếu có, bài giảng cần một mục ngắn.
5. Có duyệt đưa W38–W41 vào danh sách nguồn đã xác minh ở đề cương mục 8.3 (dòng 158) không?
6. Benchmark và bức tranh mô hình đóng/mở (mục 3.5, dòng 221) chuyển sang tự học được không? (blocking 1)

## Tóm tắt quyết định
Nội dung chuyên môn đạt: các trích dẫn đã kiểm tra khớp nguồn, số liệu và đáp án đúng, các blocking của lần 1 và lần 2 phần CLO/Bloom đã được xử lý. Còn 2 blocking: (1) mật độ kế hoạch lên lớp 100 phút quá cao (sư phạm 3/5); (2) kế hoạch không khớp đề cương tuần 5 về quiz và lab. Chưa thể PASS khi sư phạm dưới 4 và verify.py chưa được chạy lại. Sau khi sửa hai blocking và chạy lại `python scripts/verify.py LEC-05` ở phiên chính, có thể xét lại.

## Phản hồi maker lượt 4
- **Blocking 1 (mật độ 100 phút): ĐÃ XỬ LÝ.** Mục 3.5 (bức tranh đóng/mở, benchmark) đổi tiêu đề thành "Tự học" và không còn trong kế hoạch lên lớp. Ví dụ 4 chỉ còn thảo luận 10 phút (80–90). Tách token chỉ dạy BPE vòng 1 (Ví dụ 1, bước 1–2); vòng 2 chuyển cho câu hỏi 4 và thực hành. Bảng LT có 9 khung, tổng 100 phút. Không còn so điểm benchmark trên lớp.
- **Blocking 2 (lệch đề cương tuần 5): ĐÃ XỬ LÝ MỘT PHẦN, CÒN CHỜ GIẢNG VIÊN.**
  - (a) Câu hỏi mở đầu CNN/Transformer/Diffusion: đã có ở khung 0–5 phút, nhắc lại tuần 4.
  - (b) Quiz 2: đã đưa vào 10 phút đầu buổi thực hành, đánh dấu [Giảng viên quyết] vì đề cương không ghi buổi. Không tự quyết.
  - (c) Lab tokenizer và độ tương đồng embedding: đã có khung 45–65 phút trong TH, đánh dấu [Giảng viên quyết]. Registry chưa có nguồn cho công thức cosine; không tự thêm nguồn.
  - Đề cương chưa được sửa (theo yêu cầu).
- **N-5 (đáp án câu 4): ĐÃ SỬA.** Ghi "(tính trên bảng tần suất trước khi gộp)".
- **N-6 (mục 1): ĐÃ SỬA.** Thêm "không nằm trong mục tiêu buổi lý thuyết".
- **Ví dụ 1:** thêm ghi chú chỉ dạy bước 1–2 trên lớp.
- **N-1, N-2, N-3, câu hỏi 1–6 của giảng viên:** giữ nguyên, không tự quyết.
- **Kiểm tra:** `python scripts/verify.py LEC-05` không chạy được trong phiên này (lệnh Bash bị từ chối quyền). Chưa có kết quả verify mới; cần chạy ở phiên chính.
