# Phản biện ASM-A1 — lần 2
VERDICT: PASS
Điểm: chính xác 5/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi đã kiểm: `diff -r /tmp/A1.bak curriculum/03-assessments/A1` (de-bai, dap-an, spec.json, ma-tran-clo, README), toàn bộ 50 câu quiz hiện hành; đối chiếu `clo.json`, 16 câu trắc nghiệm S01 (`sources/md/S01-giao-trinh-lap-trinh-ai.md`), bài giảng tuần 5, 7, 9, 10. Script kiểm độc lập của người phản biện: `/tmp/rev2/check.py` (không dùng lại script của tác giả). `python scripts/verify.py ASM-A1`: PASS, 0 lỗi, 0 cảnh báo.

### Kiểm từng ý của lần 1
- **Blocking 1 (gần nguyên văn S01) — đã xử lý.** Q4-C3 (laptop 16 GB, 7B BF16), Q4-C6 (GPU 24 GB, 13B, QLoRA), Q3-C3 (temperature cho hai tác vụ) là câu tình huống mới; Q1-C1, Q1-C3, Q1-C7, Q1-C8, Q3-C8 cũng đã viết lại. difflib (câu dẫn + 4 phương án, đã chuẩn hoá) so với 16 câu S01: cao nhất 0,31 (Q2-C6 ~ S01 Ch.1 câu 2, chỉ chung khái niệm), các câu từng bị nêu đều < 0,25; tương đồng câu dẫn cao nhất 0,35; một phương án đơn lẻ giống nhất 0,51 (Q3-C10-A, không phải phương án S01 chép lại). Lời khẳng định ở `ma-tran-clo.md` mục 4 và `README.md` nay khớp thực tế (lệch nhỏ 0,30 so với 0,31 do cách chuẩn hoá).
- **Blocking 2 (lộ đáp án qua độ dài) — đã xử lý.** Đếm lại trên ký tự hiển thị: đáp án đúng dài nhất (hơn hẳn) 13/50 = 26%; hạng độ dài 1/2/3/4 = 14/13/14/9; khi dài nhất chỉ gấp phương án thứ hai tối đa 1,07 (Q2-C2); 0 câu có đáp án đúng dài > 1,3 lần phương án ngắn nhất; đáp án đúng là ngắn nhất (kể cả hoà) 13/50. Vị trí A 13 · B 12 · C 13 · D 12. Số liệu ở `dap-an.md` và `ma-tran-clo.md` mục 5 đúng.
- **Blocking 3 (Q3-C5 thiếu hiện tượng) — đã xử lý.** Câu dẫn nêu rõ "cả 5 lần đều cho ra văn bản giống hệt nhau" và "generation_config.json không đặt tham số giải mã nào"; đáp án D duy nhất đúng, khớp bài giảng tuần 7 mục 3.1 ([W55]: temperature chỉ có tác dụng khi `do_sample=True`).
- **Non-blocking 1–7 — đã xử lý hoặc có giải trình hợp lý.** 25 cặp A/B cùng CLO, cùng Bloom, có `topic` trong `spec.json`; Q4-C5 "trên 5.000"; CC giữ CLO6/1 làm giá trị giữ chỗ với `measures_clo: false` (chấp nhận vì `verify.py` đòi CLO); Q5 `source` W117 + `source_note`; Q5-C7-D nay là kết luận sai; Q5-C2/C7 thêm yếu tố phán đoán việc làm tiếp theo, Bloom 5 chấp nhận được; Q4-C6 nay đòi giải thích tính khả thi, Bloom 2 đúng.

### Tự giải lại và tính lại (Python/NumPy/pandas/scikit-learn)
Q3-C4 top-p 0,7 → 2 token [0,6667; 0,3333] (C); Q3-C9 top-p 0,8 → 3 token [0,4444; 0,3333; 0,2222] (A), cả theo quy ước HF `cumsum ≤ 1−p`; Q3-C8 softmax([2;1;0]) = 0,6652 → T=0,5: 0,8668 (D), phương án A là T=2 (0,5065); Q4-C2 32/8 = 4 → 2 (D); Q4-C3 7e9 × 2 B = 14 GB (B); Q4-C5 hoà vốn 300/(120/2000) = 5.000 (A); Q4-C6 13e9 × 4,5/8 = 7,31 GB, khớp $b = 4 + 0{,}5$ ở bài giảng tuần 9 mục 3.4 (C); Q4-C7 2 × 64 = 128 (A); Q4-C8 KV cache tuyến tính theo ngữ cảnh, ×4 (D; tuần 10 mục 3.3); Q4-C10 2 máy = 700 > 400 (B); Q5-C1 Hit@3 0,6, MRR 0,55 (C); Q5-C6 0,6; 0,54 (D); Q5-C2 p95 = 3,49 (B); Q5-C7 p95 = 1,38, TB 0,9417 (C); Q5-C3 bảng 16/0/3/1, κ = 0,3478, "3/4 câu bị judge cho đạt" đúng (A); Q5-C8 bảng 19/1/2/18, khớp 0,925, κ = 0,85 (C); Q5-C4 strict trượt, ba chế độ còn lại đạt (D); Q5-C9 chỉ superset đạt (A). Các câu khái niệm đã sửa (Q1-C1…C10, Q2-C1…C10, Q3-C1/C3/C5/C6/C7/C10, Q4-C1/C4/C9, Q5-C5/C10) đều có đúng một phương án đúng.

### Nhất quán hồ sơ
- Đáp án: bảng nhanh `dap-an.md` = đáp án từng câu `dap-an.md` = `answer_A/answer_B` trong `spec.json`: khớp 50/50.
- CLO/Bloom: tiêu đề câu trong `de-bai.md` = tiêu đề `dap-an.md` = `spec.json`: khớp 50/50; không câu nào vượt Bloom của CLO (`clo.json`); phân bố Bloom ở `ma-tran-clo.md` mục 3 khớp đếm thực tế.
- Nội dung khớp bài giảng: temperature chia logits, chỉ tác dụng khi lấy mẫu (tuần 7 mục 3.1, 3.3); top-k gán −∞ dưới logit thứ k (tuần 7, [W63]); QLoRA 4-bit, `lora_alpha/r` (tuần 9 mục 3.2–3.4); trọng số + KV cache, LM Studio ngoại tuyến (tuần 10 mục 3.1, 3.3); self-attention thay xử lý tuần tự (tuần 5).

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
1. [de-bai, toàn bộ] Dấu hiệu "từ tuyệt đối" còn nghiêng về phương án nhiễu: 14/150 phương án nhiễu chứa "luôn", "hoàn toàn", "chắc chắn", "mọi mức", "tuyệt đối", "bất kỳ"… so với 1/50 đáp án đúng. Không đủ để đoán đáp án (chỉ loại được 1 phương án ở khoảng 1/4 số câu) nhưng khi rà lần sau nên giảm, ví dụ thay bằng phát biểu sai có điều kiện.
2. [Q5-C3 / Q5-C8] Độ khó cặp chưa thật bằng nhau: đáp án Q5-C3 đòi suy ra "3/4 câu giảng viên chấm trượt bị judge cho đạt" từ biên 16/4, 19/1 và tỷ lệ khớp, còn Q5-C8 chỉ cần đọc κ = 0,85 so với mốc 0,8. Tương tự Q4-C1 (nhận định về LoRA) so với Q4-C6 (tình huống có số liệu). Mã B dùng cho làm bù/lớp khác nên có thể chấp nhận; nếu muốn cân hơn, thêm một bước suy luận cho Q5-C8 hoặc bớt cho Q5-C3.
3. [dap-an Q4-C3] Dẫn [W66, mục 3] (bài báo QLoRA) cho "BF16 = 2 byte/tham số"; bài giảng tuần 9 dẫn [W16] cho đúng ý này ("2 byte mỗi trọng số"). Nên đổi hoặc thêm [W16].
4. [ma-tran-clo mục 4, dap-an] Ghi chú tương đồng "cao nhất 0,30 (Q1-C3)" phụ thuộc cách chuẩn hoá; nên ghi kèm cách tính (chữ thường, bỏ ký hiệu Markdown) để người kiểm sau tái lập được.

## Câu hỏi cho giảng viên (cần con người quyết)
1. (Câu 11 mới của `README.md`, mở rộng câu hỏi 1 lần 1) Bộ đề không dùng lại câu S01 nào, trong khi đề cương 7.3 ghi "cải biên từ trắc nghiệm S01, xáo trộn vị trí đáp án". Thầy chấp nhận cách hiểu "dùng kiến thức S01, câu mới" hay muốn đưa lại một số câu S01? Nếu đưa lại, nên sửa đề cương 7.3 hoặc chấp nhận rủi ro sinh viên thuộc khoá đáp án.
2. Câu hỏi 2 và 3 của lần 1 (đề cương 7.2 với CLO6 trong Q5 và L05 cho CLO1; mười câu hỏi trong `README.md` về thang tiêu chí A, mẫu số, điểm cặp L06, trừ trễ, chuyên cần, làm bù, AI trong quiz, khoá API, làm tròn) vẫn chờ giảng viên chốt trước khi công bố `huong-dan-sinh-vien.md`.

---

# Phản biện ASM-A1 — lần 1
Điểm: chính xác 4/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 2/5 · hình thức 4/5

Phạm vi đã kiểm: README, huong-dan-sinh-vien, de-bai (50 câu), dap-an, rubric, ma-tran-clo, spec.json; đối chiếu `clo.json`, đề cương mục 7.1–7.3 và 9, README lab 02/06/09/12/14 (mục 6), bài giảng tuần 3, 5, 7, 10, 12, 13, trắc nghiệm S01 Chương 1 và 3. `python scripts/verify.py ASM-A1`: PASS, 0 ✗.

Đã kiểm và đạt:
- Công thức $A1 = 0{,}1\,CC + 0{,}6\,\bar L + 0{,}3\,\bar Q$ khớp đề cương 7.1/7.3 và `clo.json → assessments.A1` (2/20, 12/20, 6/20). Ví dụ tính 8,008 và 7,708 đúng.
- `spec.json`: 19 item, tổng 1,0 + 13 × 6/13 + 5 × 0,6 = 10,0; mỗi quiz có 5 cặp câu A/B cùng CLO, cùng Bloom.
- Tính lại bằng Python/pandas/scikit-learn toàn bộ câu có phép tính: Q1-C5, Q1-C10, Q2-C1, Q2-C10, Q3-C4, Q3-C9 (cả theo quy ước HF `cumsum ≤ 1−p`), Q4-C2, Q4-C5, Q4-C7, Q4-C10, Q5-C1, Q5-C6, Q5-C2 (3,49), Q5-C7 (1,38), Q5-C3 (κ = 0,3478; bảng nhầm lẫn suy ra duy nhất từ biên 16/4, 19/1, khớp 17). Q3-C2: `json.loads` báo "line 1 column 1 (char 0)". Tất cả đáp án khoá đúng và mỗi câu chỉ có một phương án đúng.
- Không câu nào vượt mức Bloom của CLO (CLO1 ≤ 2, CLO3 ≤ 3, CLO4 ≤ 4, CLO5 ≤ 5, CLO6 = 2).
- Nội dung quiz bám bài giảng tuần tương ứng (zero_grad, ReLU, nn.Embedding: tuần 4–5; Pydantic, json.loads, padding_side, thứ tự top-k → top-p: tuần 6–7 mục 3.3; lora_alpha, 4,5 bit, KV cache, hoà vốn, ràng buộc cứng Ví dụ 6: tuần 9–10; Hit@k/MRR, p95, kappa, thiên lệch vị trí: tuần 12; superset/strict mục 3.8: tuần 13). Thời điểm quiz khớp kế hoạch lên lớp.
- Mọi mã trích dẫn có trong `sources/registry.json`; kiểm ngẫu nhiên: [S01, Module 1.1] (Q1-C1), [S01, Ch.3 câu 3, 4], [W26] kappa > 0,8, [W114 mục 3.3/3.4], [W63] thứ tự bộ xử lý logits, [W27 mục 3.1] — khớp.
- Ngưỡng test tiêu chí A trong `rubric.md` bảng 2.1 khớp README L02, L06, L09, L12, L14. Không bịa quy định trường: mọi chỗ thiếu đều ghi `[Cần bổ sung tài liệu: ...]` và chuyển thành câu hỏi cho giảng viên.

## Vấn đề bắt buộc sửa (blocking)
1. **[de-bai Q4-C3, Q4-C6; Q3-C3] Chép gần nguyên văn trắc nghiệm S01, trái với khẳng định của chính hồ sơ.** Q4-C3 trùng S01 Chương 3 câu 4 (cùng câu dẫn "Đâu là hạn chế lớn nhất khi vận hành LLM cục bộ … LM Studio?", cùng 4 phương án, chỉ đổi thứ tự); Q4-C6 trùng S01 Chương 3 câu 3 (cùng câu dẫn "lượng tử hoá trọng số gốc … ma trận hạng thấp bổ sung", cùng 4 phương án QLoRA / Full fine-tuning / Word2Vec / Grid Search). Q3-C3 chỉ đổi giá trị temperature, 4 phương án giữ nguyên ý của S01 Chương 3 câu 2. S01 là giáo trình sinh viên có trong tay, kèm sẵn đáp án (`sources/md/S01…md` dòng 289), nên các câu này đo việc thuộc khoá đáp án. Trong khi đó `ma-tran-clo.md` mục 4 và `README.md` ghi "không chép nguyên văn câu của S01". — Đề xuất: viết lại thành câu tình huống (ví dụ Q4-C3: laptop 16 GB RAM, mô hình 7B BF16, chọn ràng buộc quyết định; Q4-C6: cho cấu hình GPU và cỡ mô hình, chọn kỹ thuật tinh chỉnh khả thi), hoặc giữ câu S01 nhưng sửa lại khẳng định trong `ma-tran-clo.md`/`README.md` và để giảng viên quyết (đề cương 7.3 cho phép "cải biên … xáo trộn vị trí đáp án"). Q4-C6 hiện chỉ là nhận ra tên kỹ thuật từ định nghĩa, thực chất Bloom 1, không phải 2.
2. **[de-bai, toàn bộ] Lộ đáp án qua độ dài phương án.** Đếm tự động: 40/50 câu có đáp án đúng là phương án dài nhất, phần lớn dài gấp 1,5–4 lần phương án dài thứ hai (ví dụ Q5-C9 gấp 4,1; Q5-C3 gấp 3,6; Q5-C4 gấp 3,3; Q3-C1 gấp 2,9; Q4-C2 gấp 2,7). Sinh viên chỉ cần chọn phương án dài nhất là được khoảng 8/10, vi phạm tiêu chí "không lộ đáp án". Nguyên nhân: đáp án đúng chứa cả kết luận lẫn lý do, phương án nhiễu chỉ có một mệnh đề ngắn. — Đề xuất: viết các phương án song song về độ dài và cấu trúc (phương án nhiễu cũng có "kết luận + lý do", lý do sai theo mục "Lỗi thường gặp"), hoặc rút gọn đáp án đúng; mục tiêu: tỉ lệ đáp án dài nhất xấp xỉ 25%, không câu nào có đáp án dài gấp > 1,3 lần phương án khác.
3. **[de-bai Q3-C5] Câu dẫn không nêu hiện tượng cần giải thích.** "…chạy 5 lần cho cùng một văn bản. Nguyên nhân là gì?" — "cho cùng một văn bản" có thể đọc là "với cùng một văn bản đầu vào", khi đó câu hỏi "nguyên nhân" không có đối tượng. — Đề xuất: "…chạy 5 lần trên cùng một đầu vào và **cả 5 lần cho ra văn bản giống hệt nhau**. Nguyên nhân là gì?"

## Góp ý nên sửa (non-blocking)
1. [de-bai, `spec.json`] Khẳng định "câu thứ $i$ của mã A và B cùng chủ đề" không đúng ở 6/25 cặp: Q2 C5/C10 (self-attention so với shape `nn.Embedding`), Q3 C3/C8, Q3 C5/C10 (temperature thiếu `do_sample` so với hướng đệm), Q4 C2/C7 (`lora_alpha/r` so với bộ nhớ 4-bit), Q4 C3/C8, Q5 C3/C8 (đọc kappa so với giảm thiên lệch vị trí). Độ khó cũng lệch: Q3-C9 (top-k rồi top-p, hai bước) khó hơn Q3-C4; Q5-C6 (6 câu, 1/3, 1/5) khó hơn Q5-C1. Mã B dùng cho lớp khác/làm bù nên cần cân lại, hoặc sửa câu mô tả thành "cùng CLO, cùng Bloom, cùng phạm vi tuần".
2. [Q4-C5, phương án C] "từ 5.000 đến 8.000 yêu cầu/ngày thì máy cục bộ rẻ hơn": tại 5.000 hai phương án bằng nhau (300 = 300). Đổi thành "trên 5.000".
3. [`spec.json` item CC] Gán `"clo": "CLO6", "bloom": 1` cho chuyên cần trong khi `ma-tran-clo.md` và `rubric.md` mục 3 ghi CC không đo CLO. Công cụ tổng hợp mức đạt CLO nào bỏ qua `measures_clo` sẽ cộng 1,0 điểm chuyên cần vào CLO6. Nên dùng `null`/bỏ trường, hoặc ghi chú rõ đây chỉ là giá trị giữ chỗ cho `verify.py`.
4. [`spec.json` Q5] `"source": "W10"` ở cấp item không khớp nguồn thực của các câu (W117, W23, W114, W127, W120). Nên ghi nguồn chính hoặc danh sách.
5. [Q5-C7, phương án D] Kết luận đúng nhưng lý do sai ("không cần tính p95") — chấm sai được nhưng dễ phát sinh khiếu nại; nên đổi D thành kết luận sai.
6. [Q5-C2, Q5-C7] Gắn Bloom 5 cho câu chọn kết luận sau khi tính p95 là hơi cao (phần chính là tính và so ngưỡng, Bloom 3–4). Không vượt CLO5 nên không sai quy tắc, nhưng ma trận đang báo 2 câu Bloom 5 mỗi mã đề cho Q5; cân nhắc ghi Bloom 4 hoặc thêm yếu tố phán đoán (ví dụ chọn hành động cải tiến).
7. [Q4-C6] Nếu giữ câu này, ghi Bloom 1 cho đúng (xem blocking 1); ma trận Bloom ở `ma-tran-clo.md` mục 3 cần cập nhật theo.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Đề cương 7.3 ghi quiz "cải biên từ trắc nghiệm S01, xáo trộn vị trí đáp án", nhưng S01 chỉ có 16 câu và có sẵn đáp án trong giáo trình. Thầy chấp nhận (a) phần lớn câu mới dựa trên bài giảng như hiện tại, và (b) có được giữ câu S01 chỉ đổi vị trí đáp án hay phải cải biên thành tình huống?
2. Đề cương 7.2 chỉ ghi CLO5 cho quiz tuần 13 và không liệt kê L05 cho CLO1; hồ sơ đang thêm 1 câu CLO6 vào Q5 và tính L05 cho CLO1. Có sửa đề cương 7.2 cho khớp không? (Trùng câu hỏi 6 và mục 1 của `ma-tran-clo.md`.)
3. Mười câu hỏi trong `README.md` của A1 (thang tiêu chí A theo dải hay tỉ lệ, mẫu số khi lab không giao, điểm cặp L06, mức trừ trễ và phạt kép, công thức chuyên cần, hình thức/làm bù quiz, quy định AI trong quiz, khoá API, làm tròn) vẫn cần giảng viên chốt trước khi công bố `huong-dan-sinh-vien.md`.

## Phản hồi của tác giả
Lượt sửa 2 (maker `assessment-designer`). Chỉ sửa trong `curriculum/03-assessments/A1/` (de-bai, dap-an, spec.json, ma-tran-clo, README). Bản trước khi sửa lưu ở `/tmp/A1.bak`; script đếm độ dài ở `/tmp/a1w/lencheck.py`, `/tmp/a1w/ranks.py`.

### Blocking
1. **Câu gần nguyên văn S01 — đã viết lại.**
   - Q4-C3 → tình huống laptop 16 GB RAM, mô hình 7B BF16 (14 GB trọng số + KV cache), chọn giải thích đúng (CLO4 · Bloom 2).
   - Q4-C6 → tình huống GPU 24 GB, mô hình 13B (26 GB ở BF16, khoảng 7,3 GB ở 4-bit), chọn phương án tinh chỉnh khả thi và lý do: QLoRA (CLO4 · Bloom 2; nay đòi giải thích vì sao khả thi, không còn là nhận tên kỹ thuật).
   - Q3-C3 → tình huống chọn temperature cho hai tác vụ (quy chế học vụ cần ổn định; khẩu hiệu cần đa dạng) (CLO3 · Bloom 2).
   - Rà mọi câu từng ghi "cải biên từ S01": Q1-C1 (bộ phương án gần S01 Chương 1 câu 1) viết lại thành tình huống luật từ khoá bị qua mặt; Q1-C8 và Q1-C3 thay bộ phương án (không còn dùng bộ Linear/Logistic Regression/SVM/PCA của S01 Chương 1 câu 3); Q1-C7 bỏ phương án nhiễu lấy từ S01; Q3-C8 thay bằng câu mới về tác dụng của temperature.
   - Kiểm tương đồng chuỗi (difflib, câu dẫn + phương án) với 16 câu trắc nghiệm S01: cao nhất **trước 0,60** (Q4-C3), 0,57 (Q4-C6), 0,45 (Q3-C3) → **sau 0,30** (Q1-C3, chỉ chung khái niệm). Sửa lời khẳng định ở `ma-tran-clo.md` mục 4 và `README.md` cho đúng: mọi câu là câu mới, chỉ dùng kiến thức của S01; thêm câu hỏi 11 cho giảng viên (có muốn giữ câu S01 chỉ đổi vị trí đáp án không).
2. **Lộ đáp án qua độ dài — đã viết lại phương án cả 50 câu** theo dạng song song (phương án nhiễu cũng có "kết luận + lý do", lý do sai lấy từ "Lỗi thường gặp"). Đếm trên số ký tự sinh viên nhìn thấy:
   | Chỉ số | Trước | Sau |
   |---|---|---|
   | Đáp án đúng là phương án dài nhất (hơn hẳn) | 40/50 (80%) | 13/50 (26%) |
   | Hạng độ dài của đáp án đúng 1/2/3/4 (1 = dài nhất, kể cả hoà) | 41/4/3/2 | 14/13/14/9 |
   | Dài nhất / dài thứ hai, trung bình 50 câu | 1,84 | 1,05 |
   | Dài nhất / dài thứ hai, lớn nhất | 4,36 (Q5-C9) | 1,25 (câu số, đáp án đúng không dài nhất) |
   | Khi đáp án đúng dài nhất: gấp phương án thứ hai tối đa | 4,36 | 1,07 |
   | Số câu đáp án đúng dài > 1,3 lần phương án ngắn nhất | 42 | 0 |
   Vị trí đáp án đúng: trước A 12 · B 13 · C 13 · D 12; sau **A 13 · B 12 · C 13 · D 12**, trong mỗi mã đề không vị trí nào quá 2 lần. Bảng đáp án nhanh, đáp án từng câu trong `dap-an.md` và `answer_A/answer_B` trong `spec.json` đã đối chiếu tự động, khớp 50/50.
3. **Q3-C5 — đã bổ sung hiện tượng:** "…chạy 5 lần trên cùng một đầu vào, và **cả 5 lần đều cho ra văn bản giống hệt nhau**. Nguyên nhân là gì?" Đáp án D (chưa đặt `do_sample=True`, vẫn là Greedy) [W55][W54]; phương án "đặt `num_beams=1`" sai vì đó đã là mặc định.

### Non-blocking
1. **Cân lại 6 cặp A/B lệch chủ đề:** Q2-C10 → self-attention so với RNN (song song hoá); Q3-C8 → tác dụng của temperature (logits [2; 1; 0], $T = 0{,}5$); Q3-C10 → `do_sample=True, top_k=1` cho đầu ra giống hệt (cùng chủ đề với Q3-C5); Q4-C7 → tính `lora_alpha` để giữ `lora_alpha/r`; Q4-C3 nay cùng chủ đề bộ nhớ chạy cục bộ với Q4-C8; Q5-C8 → đọc kappa (40 câu, κ = 0,85). Cân độ khó: Q3-C9 thành top-p một bước như Q3-C4; Q5-C6 thành 5 câu hỏi, một hạng ngoài top-3, như Q5-C1. Chủ đề từng cặp ghi ở `spec.json → questions[].topic`.
2. **Q4-C5:** đổi thành "trên 5.000 đến 8.000"; lời giải ghi rõ tại 5.000 hai phương án bằng nhau (300 = 300).
3. **CC trong spec:** không thể để `clo: null` vì `verify.py` kiểm mọi item có CLO thuộc A1; giữ CLO6/1 làm giá trị giữ chỗ, ghi chú rõ trong `note` và giữ `measures_clo: false` để công cụ tổng hợp bỏ qua.
4. **Q5 source:** đổi `source` cấp item thành W117 (câu 1) và thêm `source_note` trỏ tới nguồn từng câu.
5. **Q5-C7 phương án D:** đổi thành kết luận sai ("Không đạt, vì trung bình lệch xa p95…"); chỉ C đúng cả kết luận lẫn lý do.
6. **Bloom 5 của Q5-C2, Q5-C7:** giữ Bloom 5 (theo yêu cầu giữ nguyên CLO/Bloom) nhưng thêm yếu tố phán đoán: câu hỏi "kết luận **và việc làm tiếp theo** nào hợp lý nhất", phương án nhiễu gồm bỏ dữ liệu chậm, nới mục tiêu cho vừa số đo, tối ưu mọi câu.
7. **Q4-C6:** đã viết lại (xem blocking 1), Bloom 2 nay đúng với yêu cầu giải thích; ma trận Bloom ở `ma-tran-clo.md` mục 3 không đổi số lượng.

### Kiểm lại
- Tự giải lại mọi câu đã sửa; tính lại bằng Python/NumPy/pandas/scikit-learn: Q1-C5 (0,93; 0,80; 0,40), Q1-C10 (0,90; 0,50; 0,90), Q2-C1 (0; 2; 0,5), Q3-C2 (`json.loads`: "Expecting value: line 1 column 1 (char 0)"), Q3-C4 (2 token, [0,6667; 0,3333]), Q3-C8 (T = 1: [0,6652; 0,2447; 0,0900]; T = 0,5: [0,8668; 0,1173; 0,0159]; T = 2: [0,5065; 0,3072; 0,1863]), Q3-C9 (3 token, [0,4444; 0,3333; 0,2222]), Q4-C2 (4 → 2), Q4-C3 (14 GB), Q4-C5 (hoà vốn 5.000), Q4-C6 (26 GB; 7,3125 GB), Q4-C7 (128), Q4-C10 (2 máy, 700 USD), Q5-C1 (0,6; 0,55; nhiễu 0,8 / 0,6875 / 0,50), Q5-C6 (0,6; 0,54; nhiễu 0,8 / 0,675 / 0,50), Q5-C2 (p95 = 3,49; TB 1,5; p50 1,1), Q5-C7 (p95 = 1,38; TB 0,9417), Q5-C3 (κ = 0,3478), Q5-C8 (bảng 19/1/2/18, khớp 0,925, κ = 0,85).
- Mọi mã nguồn trích trong de-bai, dap-an, ma-tran-clo, spec.json có trong `sources/registry.json` (thêm W59 cho temperature). Thay K-Means/Random Forest (không có trong bài giảng tuần 1–3) bằng "phân cụm (Clustering)"/"Decision Tree" theo [S01, Module 1.3].
- `python scripts/verify.py ASM-A1`: PASS (0 lỗi, 0 cảnh báo).
