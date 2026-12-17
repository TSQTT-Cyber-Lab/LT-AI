# Phản biện LEC-05 — lần 2
VERDICT: REVISE
Điểm: chính xác 4/5 · căn chỉnh 3/5 · sư phạm 3/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi kiểm tra: `python scripts/verify.py LEC-05` (PASS, 0 lỗi, 1 cảnh báo: còn 2 placeholder `[Cần bổ sung…]`, dòng 79 và 100); đối chiếu `curriculum/00-syllabus/clo.json` (CLO1 = Hiểu, bloom_level 2), `curriculum/00-syllabus/de-cuong-chi-tiet.md` (tuần 5 dòng 63; dòng 111, 119 về quiz tuần 5 thuộc A1/CLO1; dòng 80 cho phép chuyển lab embedding sang tự học), `sources/registry.json` (W38–W41, md: null nên đối chiếu trực tiếp trang gốc), `sources/md/S01-giao-trinh-lap-trinh-ai.md` (Chương 2, Module 2.2, dòng 138–145), `curriculum/01-lectures/tuan-04.md` (mục 3.1 và 3.3 tồn tại, khớp cross-ref dòng 25–27 của bài 5).

## Kiểm tra từng ý của phản biện lần 1

- **Blocking 1 (dẫn sai sang câu hỏi 4): ĐÃ XỬ LÝ ĐÚNG.** Dòng 116 nay trỏ tới câu hỏi 8 (dòng 192). Câu 8 có trạng thái đúng sau hai lần gộp, cặp (h, ug) = 10 + 5 = 15 là lớn nhất (p+un 12, p+ug 5, ug+s 5, b+un 4), gộp thành "hug". Đã tính lại, đáp án đúng và khớp bảng W39 (ghi chú: W39 không có bảng vòng 3 dạng này, đáp án là phép tính từ tần suất đã cho, bài đã ghi đúng điều đó ở dòng 197).
- **Blocking 2 (Bloom vượt CLO1): XỬ LÝ MỘT PHẦN.** Mục 1 (dòng 18–22), Ví dụ 1–4, câu 1–8 nay đều ghi Bloom 2. Mục 9 phần lý thuyết không còn hoạt động Bloom 3. Tuy nhiên bảng thực hành (dòng 228–231) vẫn gắn CLO1 cho hoạt động Bloom 3. Xem blocking mới bên dưới.
- **N1 (LongTensor hoặc IntTensor): ĐÃ SỬA.** Dòng 66, 147 và câu 6 khớp với mục Input của [W41] ("IntTensor or LongTensor").
- **N2 (câu "Hiểu lầm"): ĐÃ SỬA.** Dòng 171 khớp cột "Thực tế" và khớp [W39] (bảng điểm WordPiece, mô tả Unigram).
- **N4 (suy diễn gắn nhãn nguồn): ĐÃ SỬA.** Dòng 173 ghi "Suy luận từ thiết kế"; dòng 160 không còn gán lý do cho [W39].
- **N7 (LAB-05 chưa tồn tại): ĐÃ SỬA** (dòng 224 ghi "dự kiến, chưa biên soạn"). Vẫn cần xem blocking mới, vì bảng TH vẫn gắn LAB-05 với CLO1.
- **N9 (ghi nhãn Ví dụ 2): ĐÃ SỬA** (dòng 118).
- **N3, N5, N6, N8: CHƯA SỬA** (đúng phạm vi tác giả ghi nhận). Đã nêu ở mục câu hỏi giảng viên.

## Kiểm tra độc lập lần 2 (đã đối chiếu nguồn)

Đã mở trang gốc và đối chiếu các trích dẫn sau (đều khớp):
1. [W39] ví dụ "annoyingly" → "annoying", "ly" hoặc "annoy", "ing", "ly" (dòng 38): khớp nguyên văn.
2. [W39] word-level: vocabulary phình to với love/loving/loved, `<unk>` (dòng 34): khớp; character-level: "l" mang ít nghĩa hơn "love" (dòng 36): khớp.
3. [W39] công thức |V| = base vocabulary + số merge (dòng 58): khớp.
4. [W39] BPE dùng bởi Llama, Gemma, Qwen2; WordPiece dùng bởi họ BERT (dòng 160): khớp.
5. [W39] ví dụ BPE: tần suất hug 10, pug 5, pun 12, bun 4, hugs 5; merge u+g rồi u+n; trạng thái sau hai lần gộp (dòng 111–114, câu 8 dòng 192): khớp từng chữ.
6. [W39] WordPiece: bảng u+g 20, u+n 16, h+u 15, g+s 5 (dòng 197 dùng bảng vòng 3 khác, đây là phép tính từ dữ liệu bài, không trích trực tiếp; đã ghi đúng ở dòng 197).
7. [W40] mục 3.2.1: "dot products grow large in magnitude ... extremely small gradients" và scale 1/√d_k (dòng 77): khớp.
8. [W40] mục 3.5: sin/cos theo chiều, "attend by relative positions" (dòng 94): khớp.
9. [W41] "a simple lookup table that stores embeddings of a fixed dictionary and size"; Input "IntTensor or LongTensor"; Output (*, H) với H = embedding_dim (dòng 60–66): khớp.
10. [S01, Module 2.2] self-attention, tokenization (từ hoặc subword), word embeddings, hai giai đoạn huấn luyện, DeepSeek R1 / Qwen / Llama, MMLU / HumanEval, Frontier Models GPT / Gemini / Claude (dòng 96–103): khớp nội dung.

Đã tính lại: Ví dụ 2 (Q=K=I, d_k=2): hàng 1 [1,660; 2,660], hàng 2 [2,340; 3,340], khớp. Câu 4 (tần suất vòng 1: pu 17 > un 16; vòng 2: pun 12 lớn nhất): khớp. Câu 5 (V = I, hàng 1 ≈ [0,670; 0,330]): khớp. Ví dụ 3 (shape (2,3,4)) và câu 6 (shape (4,6,8)): khớp PyTorch. Ví dụ 1 vòng 1 đúng: pu 17 > un 16 (không phải ug, vì ug chỉ là lựa chọn trên bảng tần suất) — xem lưu ý N-A bên dưới về cách trình bày.

Cross-ref với đề cương và clo.json: mã CLO, tuần, thời lượng 2 LT + 2 TH, phân bổ 100 phút + 100 phút khớp `clo.json` (week 5 clos ["CLO1"]) và đề cương dòng 63 (2 + 2).

## Vấn đề bắt buộc sửa (blocking)
1. **[Mục 9, bảng thực hành, dòng 228–231]** Hai hoạt động gắn cột CLO = "CLO1" là hoạt động Bloom 3: "Viết và chạy đoạn tra cứu embedding, ghi shape" (dòng 230) và "Hoàn thiện vòng gộp, đối chiếu với câu hỏi 4" (dòng 229, khi sinh viên tự làm vòng gộp trên tập mới). Cùng mục 9 dòng 224 lại khẳng định các hoạt động tự lập là "vận dụng (Bloom 3) thuộc LAB-05, không dùng làm chuẩn đánh giá CLO1". Hai đoạn đối lập nhau trong một tài liệu: bảng ghi CLO1 nhưng nội dung vượt Bloom 2 của CLO1 (`clo.json`, bloom_level 2). Đây là đúng lỗi blocking 2 ở lần 1, chỉ chuyển sang bảng thực hành. Đề xuất sửa (chọn một):
   - (a) Đổi cột CLO của hai dòng trên thành "LAB-05 (vận dụng, ngoài chuẩn CLO1)"; thêm một câu dưới bảng nêu rõ đây là hoạt động của LAB-05 và không tính vào đánh giá CLO1 tuần này; hoặc
   - (b) Hạ hoạt động xuống Bloom 2: sinh viên chạy đoạn tokenizer/embedding có sẵn và đọc, giải thích kết quả (số token, shape, cặp được gộp ở từng vòng do giảng viên in sẵn), không yêu cầu tự viết hay tự tính.
   Dòng 231 ("Viết 5–8 dòng nhận xét về tokenization tiếng Việt") cần ghi Bloom cụ thể (đề xuất Bloom 2: giải thích/nhận xét kết quả đã đo).

## Góp ý nên sửa (non-blocking)
- **N-A [Ví dụ 1, bước 2, dòng 112]** Câu "Cặp u+g ... với tổng tần suất 20, nhiều nhất trong các cặp có u và g" dễ gây hiểu nhầm, vì sinh viên sẽ so sánh với cặp p+u 17 (dòng 113 chưa đề cập). Đề xuất: "nhiều nhất trong toàn bộ các cặp: 20 > 17 (p+u) > 16 (u+n)". Đây là điểm sư phạm quan trọng vì câu 4 dạy đúng việc so sánh này.
- **N-B [Ví dụ 4, dòng 158, 159]** Hai mệnh đề về tiếng Việt ("từ ghép tiếng Việt dễ làm từ vựng phình to", "tên sản phẩm mới có nguy cơ thành `<unk>`") được gắn nhãn [W39]. [W39] chỉ nói chung về tiếng Anh và tiếng Thổ Nhĩ Kỳ; không nói về tiếng Việt. Đề xuất ghi "suy luận từ [W39], mục Word-level" để không gán nhầm nguồn.
- **N-C [Ví dụ 4, dòng 163]** "Chi phí API và độ trễ tỷ lệ với số token" là khẳng định chuyên môn không có nguồn trích dẫn. Đề xuất hoặc gắn nguồn (S01 nhắc đo tokens/s ở Module 3.2, tương đối gián tiếp) hoặc hạ thành "thường tỷ lệ với số token, sẽ kiểm chứng ở tuần 10".
- **N-D [Mục 5, dòng 170; Mục 7 câu 6]** Mục 7 câu 6 hỏi "shape đầu ra là gì" với Bloom 2 là hợp lý, nhưng nên ghi rõ đây là áp dụng quy tắc (có thể coi là Bloom 2 giải thích). Chỉ là ghi chú, không bắt buộc.
- **N3 (còn mở)** Hai placeholder về Q/K/V (dòng 79) và khối Transformer (dòng 100). Đúng quy tắc khi thiếu nguồn, verify.py đang cảnh báo. Cần giảng viên cung cấp nguồn hoặc quyết định (xem câu hỏi 2).
- **N5 (còn mở)** Lệch đề cương dòng 63: đề cương ghi "lab tokenizer và độ tương đồng embedding", "Quiz 2" và câu hỏi đầu buổi "so sánh CNN/Transformer/Diffusion". Bài giảng không có các mục này. Đáng lưu ý: đề cương dòng 111, 119 và clo.json ghi CLO1 được đo bởi quiz tuần 3 và tuần 5, nên quiz tuần 5 là một minh chứng của CLO1 nhưng không có chỗ trong buổi học. Đây là câu hỏi giảng viên (câu 3).
- **N6 (còn mở)** Mật độ mục 9 dòng 214–220: khung 10–30 phút phải dạy ba cách tách và tính tay một vòng BPE; khung 70–85 dồn positional encoding, kiến trúc tổng quát và hai giai đoạn huấn luyện. Đề xuất chuyển benchmark và bức tranh mô hình đóng/mở (dòng 221) sang tự học.
- **N8 (còn mở)** W38–W41 chưa có trong danh sách nguồn đã xác minh ở đề cương mục 8.3 (dòng 158). Đề cương là việc của giảng viên duyệt.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Bảng thực hành (blocking 1): chọn (a) đánh dấu LAB-05 ngoài chuẩn CLO1, hay (b) hạ hoạt động xuống Bloom 2? Hoặc muốn nâng CLO1 lên Bloom 3 trong clo.json và đề cương (khi đó phải cập nhật SYL-01 và phần 1 của A2)?
2. Phép chiếu tuyến tính tạo Q, K, V từ embedding: nguồn nào sẽ đưa vào registry (giáo trình bổ sung, tài liệu PyTorch/Hugging Face)? Nếu chưa có, chấp nhận việc sinh viên chỉ học công thức với Q, K, V cho sẵn?
3. Tuần 5 có quiz 2 theo đề cương không? Nếu có, quiz nằm ở buổi nào (mục 9 hiện không có)? Quiz tuần 5 là minh chứng của CLO1 trong A1.
4. Lab embedding có đưa độ tương đồng (cosine) như đề cương hay cập nhật đề cương bỏ mục này?
5. Có duyệt việc thêm W38–W41 vào danh sách nguồn đã xác minh ở đề cương mục 8.3 không?

## Tóm tắt quyết định
Còn 1 vấn đề blocking (bảng thực hành gắn CLO1 cho hoạt động Bloom 3, mâu thuẫn với dòng 224 và với Bloom đã công bố của CLO1). Phần lý thuyết đã đạt: các trích dẫn kiểm tra đều khớp nguồn, các đáp án và phép tính đều đúng, blocking lần 1 đã xử lý đúng. Sau khi sửa blocking 1 và đóng N-A, N-B, N-C, có thể xét PASS nếu giảng viên quyết các câu hỏi 1–3 (N3, N5 có thể để mở nếu giảng viên chấp nhận ghi chú hiện tại).

## Phản hồi của tác giả

### Phản hồi lượt sửa 1
- **Blocking 1 (tham chiếu câu hỏi 4 sai): Đã xử lý.** Thêm câu hỏi 8 (mục 7) về vòng BPE thứ ba của Ví dụ 1, đáp án: cặp ("h","ug") 15 = 10+5, gộp thành "hug". Dòng Ví dụ 1 trỏ tới câu hỏi 8. Câu 4 được viết lại với bảng tần suất vòng 1 đã cho sẵn; mục 9 giao câu 4 và 8 làm trước buổi thực hành.
- **Blocking 2 (Bloom vượt CLO1): Đã xử lý theo hướng (a), không đổi clo.json và đề cương.** Mục tiêu 2 và 4 của mục 1 hạ xuống Bloom 2. Ví dụ 1 và 2 đổi nhãn sang Bloom 2. Câu 4, 5 viết lại thành dạng đọc bảng tần suất cho sẵn hoặc giải thích kết quả. Câu 7 đổi nhãn sang Bloom 2. Mục 9: hai hoạt động tính tay được diễn đạt lại theo Bloom 2; phần tự lập ghi rõ là vận dụng Bloom 3 thuộc LAB-05.
- **Non-blocking đã sửa:** N1, N2, N4, N7, N9 (xem mục kiểm tra lần 2 ở trên).
- **Chưa sửa (ngoài phạm vi maker):** N3, N5, N6, N8.

### Phản hồi lượt sửa 2
- Chưa có. Phản biện lần 2 mới: blocking 1 (bảng thực hành, mục 9 dòng 228–231) và các non-blocking N-A đến N-D.
