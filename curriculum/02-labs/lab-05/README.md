# Bài thực hành tuần 5 — Transformer, tokenization và embedding

Mã bài: LAB-05 · Học phần AI401 · Buổi thực hành tuần 5 (bài giảng: `curriculum/01-lectures/tuan-05.md`, LEC-05).
Cải biên từ bài tập cũ: không có (registry không có nguồn nhóm `exercise`/`exam`). Bài thiết kế mới theo khung thực hành của LEC-05 mục 9 và Ví dụ 1–4 của LEC-05, [S01, Chương 2, Module 2.2], [W39], [W40] và [W41].
Hình thức: chạy và giải thích **mã có sẵn** `lab05_san.py` (Python thuần, thư viện chuẩn), viết 7 hàm nhỏ đọc và diễn giải kết quả, kiểm tra bằng pytest tự động, cộng báo cáo `bao-cao.md`. Không dùng notebook. Không cần PyTorch, GPU, khoá API hay Internet để làm và chấm phần bắt buộc.

**Quyết định biên soạn (lượt sửa ngày 2026-12-19).** Các điểm sau do người biên soạn đặt theo uỷ quyền của giảng viên ("tự quyết theo logic", ghi trong `course-progress.md` ngày 2026-12-19); giảng viên có thể đảo bất kỳ điểm nào:
1. Giữ CLO1 ở mức Bloom 2 (Hiểu) như `clo.json`. Phần chấm điểm theo LEC-05 mục 9: chạy mã có sẵn rồi giải thích kết quả (Bloom 2). Việc tự viết BPE, cosine và láng giềng gần nhất chuyển thành nhiệm vụ 5 tuỳ chọn (Bloom 3), không tính điểm.
2. Lịch 100 phút bám khung LEC-05 mục 9; phần tuỳ chọn làm ở nhà.
3. Tiêu chí A chấm theo dải số test bắt buộc (25 test), cùng cách chia với các lab 6–14.
4. Công thức cosine được coi là kiến thức toán nền (tích vô hướng chia tích độ dài hai vector). S01 không có mục riêng về nội dung này; [W42] chỉ dùng để đối chiếu công thức.

## 1. Mục tiêu
Mọi nhiệm vụ bắt buộc gắn **CLO1 · Bloom 2 (Hiểu)**, đúng mức của CLO1 trong `clo.json`.
- Chạy tokenizer có sẵn, đếm số token theo từ và theo ký tự, đo tỉ lệ token ngoài từ vựng (`<unk>`) và giải thích vì sao hai cách tách cho số token khác nhau [S01, Chương 2, Module 2.2][W39] — *CLO1 · Bloom 2*
- Chạy các vòng Byte Pair Encoding (BPE) có sẵn, đọc bảng các vòng và giải thích vì sao cặp có tần suất lớn nhất được gộp (so với cặp đứng thứ hai) [W39] — *CLO1 · Bloom 2*
- Chạy hàm cosine có sẵn, xếp hạng các câu theo độ tương đồng với truy vấn và giải thích thứ tự đó — *CLO1 · Bloom 2*
- Dự đoán shape đầu ra của bảng tra cứu embedding theo quy tắc $(*, H)$, đối chiếu với mã có sẵn, và phân loại lỗi khi đưa chỉ số không hợp lệ [W41] — *CLO1 · Bloom 2*
- Tuỳ chọn, không tính điểm: tự viết lại BPE, cosine, láng giềng gần nhất, `bpe_encode` và self-attention $\text{softmax}(QK^T/\sqrt{d_k})V$ [W40] — *Bloom 3, vượt mức Bloom 2 của CLO1; không dùng làm minh chứng CLO1*

## 2. Yêu cầu chuẩn bị
- Kiến thức: Tuần 5 (`curriculum/01-lectures/tuan-05.md`): mục 3.1–3.3, Ví dụ 1–3; câu hỏi 4 và 8 mục 7 làm trước buổi thực hành. Giáo trình [S01, Chương 2, Module 2.2]. Kiến thức toán nền: tích vô hướng và độ dài vector (dùng cho cosine).
- Môi trường: Python 3.10 trở lên và `pytest`. Không cần GPU. Không cần Internet để chạy test.
- Phiên bản thư viện: [Cần bổ sung tài liệu: phiên bản Python và pytest của học phần, theo đề cương mục 6].
- Quy ước: chuỗi tiếng Việt ở dạng Unicode NFC (chữ có dấu là một ký tự). Tokenizer có sẵn tự chuẩn hoá NFC, nên chuỗi NFD vẫn cho cùng kết quả.
- Dữ liệu: các tập từ, câu và vector nằm trong đề bài. Không cần tải dữ liệu nào.

## 3. Đề bài
Gói phát gồm:
- `starter/lab05_san.py` — **mã có sẵn** do giảng viên cung cấp: `tokenize_word`, `tokenize_char`, `bpe_trace`, `in_bang_bpe`, `cosine`, lớp `EmbeddingTable` (`lookup`, `output_shape`). Bạn **chạy và đọc**, không sửa tệp này. Chạy thử: `python lab05_san.py` (trong thư mục `starter/`).
- `starter/lab05.py` — khung có TODO. Giữ nguyên tên hàm và chữ ký. Không sửa thư mục `tests/`.

**Phần bắt buộc** (nhiệm vụ 1–4): 7 hàm nhỏ gọi mã có sẵn rồi đọc, so sánh, diễn giải kết quả; kiểm tra bằng **25 test** trong `tests/test_lab05.py`. Điểm tính trên phần này (mục 6).
**Phần tuỳ chọn** (nhiệm vụ 5, làm ở nhà, không tính điểm): 8 hàm tự viết, **không gọi** `lab05_san.py`; 32 test trong ba tệp `tests/test_optional_*.py`.
Tổng cộng 15 hàm trong `starter/lab05.py`, khớp 15 chỗ `raise NotImplementedError`. Mọi hàm đều có đặc tả trong mục này và có test.

### Nhiệm vụ 1 (cơ bản) — đếm token và tỉ lệ `<unk>` — *(CLO1 · Bloom 2)* — bắt buộc, 8 test
- Chạy `tokenize_word` và `tokenize_char` có sẵn trên vài câu, quan sát danh sách token.
- `token_counts(text)`: trả về `{"word": số token theo từ, "char": số token theo ký tự}`, dùng hai tokenizer có sẵn. Đầu vào không phải `str` thì để `TypeError` của tokenizer lan ra. Ví dụ: `"I love NLP."` → `{"word": 4, "char": 9}`.
- `unk_rate(tokens, vocab)`: tỉ lệ token không có trong `vocab`. Danh sách rỗng trả về `0.0`.
- Báo cáo câu 1 (mục 5): đếm token hai câu và giải thích.

### Nhiệm vụ 2 (trung bình) — đọc và giải thích các vòng BPE — *(CLO1 · Bloom 2)* — bắt buộc, 6 test
Tập từ Ví dụ 1 của LEC-05, dạng `{tuple_token: tần_suất}`:
`{("h","u","g"):10, ("p","u","g"):5, ("p","u","n"):12, ("b","u","n"):4, ("h","u","g","s"):5}`.
- Chạy `in_bang_bpe(bpe_trace(words, 3))` có sẵn. `bpe_trace` trả về danh sách bản ghi, mỗi vòng một dict `{"round": k, "counts": {cặp: tần suất đếm trước khi gộp}, "pair": cặp được gộp}`. Quy tắc chọn của mã có sẵn: tần suất lớn nhất; hòa thì cặp nhỏ hơn theo thứ tự từ điển.
- `summarize_merges(trace)`: trả về `[(cặp, tần suất của cặp), ...]` theo thứ tự vòng. Danh sách rỗng trả về `[]`.
- `why_chosen(record)`: giải thích một vòng bằng cách so với cặp đứng thứ hai; trả về `(cặp, tần suất, cặp_thứ_hai, tần_suất_thứ_hai)`. Cặp thứ hai là cặp khác có tần suất lớn nhất, hòa thì lấy cặp nhỏ hơn theo từ điển. Vòng chỉ có một cặp trả về `(cặp, tần suất, None, None)`. Không sửa `record`.
- Đối chiếu: vòng 1 của Ví dụ 1 gộp `("u","g")` tần suất 20, cặp đứng thứ hai là `("p","u")` 17 (LEC-05 mục 4, bước 2). Vòng 2 và 3: báo cáo câu 2.
- Giới hạn của mã có sẵn: token mới được đặt tên bằng nối chuỗi `a + b`, nên hai cặp khác nhau như `("a","bc")` và `("ab","c")` cho cùng tên `"abc"`. Các tập từ trong bài không gặp trường hợp này.

### Nhiệm vụ 3 (cơ bản) — xếp hạng theo độ tương đồng cosine — *(CLO1 · Bloom 2)* — bắt buộc, 5 test
- Hàm `cosine(u, v)` có sẵn tính $\dfrac{u\cdot v}{\lVert u\rVert\,\lVert v\rVert}$ (kiến thức toán nền; đối chiếu công thức tại [W42]) và ném `ValueError` khi vector rỗng, khác số chiều hoặc là vector không.
- `rank_by_cosine(query, table)`: `table` là dict `{tên: vector}`. Trả về `[(tên, cosine), ...]` xếp giảm dần theo cosine; hòa điểm thì tên đứng trước theo từ điển. Bảng rỗng ném `ValueError`. Lỗi `ValueError` của `cosine` được để lan ra (không bỏ qua ứng viên lỗi).
- Vector giả lập dùng trong báo cáo câu 4 (không phải embedding từ mô hình thật; giá trị do giảng viên đặt):

| Ký hiệu | Câu | Vector |
|---|---|---|
| q (truy vấn) | "chuyển tiền" | [0.9, 0.1, 0.0] |
| A | "Tôi muốn chuyển khoản" | [0.8, 0.2, 0.1] |
| B | "Thời tiết hôm nay đẹp" | [0.0, 0.1, 0.9] |
| C | "Chuyển tiền liên ngân hàng" | [0.85, 0.15, 0.05] |

### Nhiệm vụ 4 (cơ bản) — shape và lỗi của bảng tra cứu embedding — *(CLO1 · Bloom 2)* — bắt buộc, 6 test
Lớp `EmbeddingTable` có sẵn mô phỏng `nn.Embedding` của PyTorch bằng list thuần [W41]: `lookup(ids)` trả về bản sao vector, ném `TypeError` khi chỉ số không phải `int` (kể cả số thực) và `IndexError` khi chỉ số ngoài `[0, num_embeddings)`; `output_shape(ids)` trả về `(batch, L, H)` (lô `[[]]` cho `(1, 0, H)`).
- `predict_shape(batch_shape, embedding_dim)`: dự đoán shape đầu ra theo quy tắc $(*, H)$: shape của lô chỉ số, thêm `embedding_dim` ở cuối. `embedding_dim` không phải số nguyên dương, hoặc một chiều của lô âm hay không phải số nguyên, thì ném `ValueError`. Ví dụ: `predict_shape((2, 3), 4)` → `(2, 3, 4)`, trùng `EmbeddingTable(10, 4).output_shape([[1, 5, 2], [7, 0, 3]])` (Ví dụ 3, LEC-05).
- `lookup_error_kind(table, ids)`: chạy `table.lookup(ids)` có sẵn và trả về `"TypeError"`, `"IndexError"` hoặc `None` (tra cứu thành công).

### Nhiệm vụ 5 (tuỳ chọn, làm ở nhà, không tính điểm) — tự viết lại — *(Bloom 3, vượt CLO1)* — 32 test
Tự viết, **không gọi** `lab05_san.py`; có thể đối chiếu kết quả với mã có sẵn sau khi viết xong.
- **5A.** `count_pairs(word_freqs)`, `merge_pair(word_freqs, pair)` (gộp trái sang phải, không chồng lấn, cộng tần suất khi trùng, không sửa đầu vào), `bpe_train(word_freqs, num_merges)` trả về `(merges, vocab)` (cùng quy tắc chọn và dừng sớm như `bpe_trace`; `num_merges < 0` ném `ValueError`); `bpe_encode(word, merges)` tách từ mới bằng các cặp đã học theo thứ tự học. Kiểm tra: `tests/test_optional_bpe_cosine.py` (13 test BPE) và `tests/test_optional_bpe_encode.py` (5 test).
- **5B.** `cosine_similarity(u, v)` và `most_similar(query, table)` (tên có cosine lớn nhất; hòa lấy tên đứng trước; bảng rỗng ném `ValueError`; lỗi vector lan ra). Kiểm tra: `tests/test_optional_bpe_cosine.py` (9 test cosine).
- **5C.** `softmax(row)` và `scaled_dot_product_attention(Q, K, V)` theo công thức của [W40] (mục 3.2.1). Đối chiếu Ví dụ 2 của LEC-05: $Q = K = I$, $V = \begin{pmatrix}1&2\\3&4\end{pmatrix}$ cho đầu ra khoảng $\begin{pmatrix}1{,}660 & 2{,}660\\ 2{,}340 & 3{,}340\end{pmatrix}$. Kiểm tra: `tests/test_optional_attention.py` (5 test).

### Phần tự làm ngoài lớp khác (không chấm)
- Chạy `torch.nn.Embedding(num_embeddings=10, embedding_dim=4)` với lô `(2, 3)` và so shape với `predict_shape` (Ví dụ 3, LEC-05). Cần PyTorch.
- Đếm token của hai câu ở báo cáo câu 1 bằng một tokenizer subword thật. Cần thư viện tokenizer và Internet lần đầu để tải. Mô hình và tokenizer cụ thể: [Cần bổ sung tài liệu: giảng viên quyết định, theo đề cương].
- Đọc phần tự học của LEC-05 mục 3.5 (mô hình đóng/mở, bảng benchmark MMLU, HumanEval). Phần này không có trong bài và không so điểm benchmark.

## 4. Hướng dẫn thực hiện
Phân bổ 100 phút trên lớp, bám khung LEC-05 mục 9 (cùng mốc thời gian và cùng thứ tự: tokenizer, BPE, cosine, embedding). Mỗi khối chỉ gồm việc chạy mã có sẵn và 1–2 hàm ngắn (mỗi hàm vài dòng), nên vừa thời lượng; giảng viên vẫn nên chạy thử một lần trước khi phát đề.

| Thời gian (phút) | Thời lượng | Hoạt động (khớp LEC-05 mục 9) | Mốc cần đạt |
|---|---|---|---|
| 0–10 | 10 | Quiz 2 (cá nhân; minh chứng CLO1 cho A1, không chấm trong bài này) | — |
| 10–25 | 15 | Bước 1–2: chạy kiểm tra ban đầu, chạy `python lab05_san.py`; giảng viên demo tách một câu tiếng Anh và một câu tiếng Việt; nhiệm vụ 1 | 8/8 test nhiệm vụ 1 đạt |
| 25–45 | 20 | Bước 3: nhiệm vụ 2. Giảng viên phát bảng in sẵn các vòng gộp của Ví dụ 1; sinh viên chạy `in_bang_bpe`, đối chiếu bảng và câu hỏi 4, viết `summarize_merges`, `why_chosen` | 6/6 test nhiệm vụ 2 đạt |
| 45–65 | 20 | Bước 4: nhiệm vụ 3. Chạy `cosine` có sẵn trên vector giả lập, so sánh hai cặp câu, viết `rank_by_cosine` | 5/5 test nhiệm vụ 3 đạt |
| 65–85 | 20 | Bước 5: nhiệm vụ 4. Dự đoán shape trước khi chạy `EmbeddingTable` có sẵn, rồi so; viết `predict_shape`, `lookup_error_kind` | 6/6 test nhiệm vụ 4 đạt |
| 85–100 | 15 | Bước 6–7: chạy toàn bộ test bắt buộc; viết báo cáo câu 1 (5–8 dòng giải thích số token đã đo); giảng viên nhận xét lỗi thường gặp (kiểu dữ liệu, shape) | 25/25 test; có câu 1 |
| **Tổng** | **100** | | |

**Làm ở nhà** (ngoài 100 phút): báo cáo câu 2–4; nhiệm vụ 5 (tuỳ chọn) và phần tự làm ở mục 3.

Khác biệt nhỏ còn lại so với LEC-05 mục 9 (ghi để sửa LEC-05 trong FIN-01, bài này không sửa LEC-05): LEC-05 dòng 241 dùng môi trường Colab có PyTorch và thư viện tokenizer, bài này dùng tokenizer và bảng tra cứu thuần Python có sẵn (demo `torch.nn.Embedding` chuyển về phần tự làm); LEC-05 dòng 245 ghi "nhắc nộp notebook", bài này không dùng notebook (nộp `lab05.py` và `bao-cao.md`); LEC-05 dòng 236 và 247 gắn việc tự viết BPE với LAB-05 ở mức Bloom 3, nay việc đó là nhiệm vụ 5 tuỳ chọn, khớp ý "không dùng làm chuẩn đánh giá CLO1"; LEC-05 dòng 243 còn chỗ cần nguồn cho cosine, bài này coi cosine là kiến thức toán nền.

Các bước làm:
1. **Kiểm tra ban đầu.** Từ thư mục của bài, chạy:
   - Git Bash/Linux/macOS: `LAB_TARGET=starter python -m pytest tests/test_lab05.py -q`
   - PowerShell: `$env:LAB_TARGET="starter"; python -m pytest tests/test_lab05.py -q`
   Kỳ vọng: 25 test FAIL với `NotImplementedError` tại đúng hàm còn TODO.
2. **Nhiệm vụ 1.** Trong `starter/`, chạy `python lab05_san.py`. Hoàn thiện `token_counts`, `unk_rate`. Kiểm tra: `LAB_TARGET=starter python -m pytest tests/test_lab05.py -q -k "token_counts or unk"`.
3. **Nhiệm vụ 2.** Chạy `in_bang_bpe(bpe_trace(words, 3))`, đối chiếu với bảng in sẵn. Hoàn thiện `summarize_merges`, `why_chosen`. Kiểm tra bằng `-k "summarize or why"`.
4. **Nhiệm vụ 3.** Chạy `cosine` trên các cặp vector ở bảng nhiệm vụ 3. Hoàn thiện `rank_by_cosine`, kiểm tra bằng `-k rank`.
5. **Nhiệm vụ 4.** Ghi ra giấy shape dự đoán, rồi chạy `EmbeddingTable(10, 4).output_shape(...)` để so. Hoàn thiện `predict_shape`, `lookup_error_kind`, kiểm tra bằng `-k "predict or lookup"`.
6. **Báo cáo.** Viết `bao-cao.md` theo mục 5 (câu 1 trên lớp, câu 2–4 ở nhà).
7. **Kiểm tra toàn bộ bắt buộc.** `LAB_TARGET=starter python -m pytest tests/test_lab05.py -q`. Mục tiêu: 25/25 đạt.
8. **Tuỳ chọn (ở nhà).** Làm nhiệm vụ 5 và kiểm tra bằng từng tệp `tests/test_optional_*.py`, ví dụ `LAB_TARGET=starter python -m pytest tests/test_optional_attention.py -q`.

Lưu ý: test chỉ kiểm tra kết quả và hành vi, không kiểm tra cách bạn cài đặt. Hàm không được sửa đầu vào. Khi chạy không có `LAB_TARGET`, bộ test kiểm tra lời giải tham khảo, không phải bài của bạn.

## 5. Sản phẩm nộp
- `lab05.py`: hoàn thiện 7 hàm bắt buộc (nhiệm vụ 1–4), giữ nguyên tên và chữ ký. Nhiệm vụ 5 (8 hàm) là tuỳ chọn. Không nộp `lab05_san.py` (dùng bản của giảng viên khi chấm).
- `bao-cao.md` gồm 4 câu, mỗi câu 3–6 dòng, kèm bảng số liệu do bạn chạy hoặc tính:
  1. *(CLO1 · Bloom 2; làm trên lớp, 85–100 phút)* Đếm token của câu tiếng Việt "Tôi muốn chuyển khoản liên ngân hàng." và câu tiếng Anh "I want to transfer money to another bank." bằng `token_counts`. Ghi số token mỗi cách, giải thích vì sao khác nhau, nêu một ưu điểm và một nhược điểm của tách theo từ dựa trên số liệu đo được [W39].
  2. *(CLO1 · Bloom 2; làm ở nhà)* Chạy `bpe_trace` có sẵn 3 vòng trên tập từ Ví dụ 1. Với mỗi vòng, nêu cặp được gộp và tần suất (`summarize_merges`), và giải thích vì sao cặp đó được chọn bằng cách so với cặp đứng thứ hai (`why_chosen`). Đối chiếu với câu hỏi 8 mục 7 của LEC-05.
  3. *(CLO1 · Bloom 2; làm ở nhà)* Giải thích shape `(4, 6, 8)` của một lô 4 × 6 chỉ số với `embedding_dim = 8`, theo quy tắc $(*, H)$ [W41] (dùng `predict_shape` và `EmbeddingTable` có sẵn). Vì sao số thực không hợp lệ làm chỉ số tra cứu? Dẫn chiếu kết quả `lookup_error_kind`.
  4. *(CLO1 · Bloom 2; làm ở nhà)* Xếp hạng ba câu A, B, C theo cosine với truy vấn q ở bảng nhiệm vụ 3 bằng `rank_by_cosine`. Cho biết câu nào gần truy vấn nhất và giải thích kết luận. Nêu rõ đây là vector giả lập, không phải embedding thật.
- Tên file nộp: `LAB05-<MaSV>.zip`, chứa `lab05.py` và `bao-cao.md`. Cách nộp và hạn nộp: [Cần bổ sung tài liệu: giảng viên xác nhận cách nộp và hạn nộp].
- Tự kiểm tra trước khi nộp: `LAB_TARGET=starter python -m pytest tests/test_lab05.py -q` phải đạt 25/25 test bắt buộc.
- Gói phát cho sinh viên gồm `starter/` (cả `lab05_san.py`) và `tests/`, không gồm thư mục `solution/` (lời giải tham khảo `solution/lab05.py` và đáp án báo cáo `solution/dap-an-bao-cao.md`, chỉ dành cho giảng viên).

## 6. Tiêu chí chấm (Rubric — tổng 10 điểm)
Thang điểm tính trên **phần bắt buộc** (nhiệm vụ 1–4 và `bao-cao.md`), mọi tiêu chí đo CLO1 · Bloom 2. Nhiệm vụ 5 không nằm trong 10 điểm. Tiêu chí A chấm theo số test đạt trên 25 test bắt buộc (`tests/test_lab05.py`), dải chia như các lab 6–14 (Khá từ khoảng 75%, Đạt từ khoảng 50% số test, làm tròn lên). Tiêu chí B và C chấm theo đọc mã và báo cáo.

| Tiêu chí | Giỏi | Khá | Đạt | Chưa đạt | Điểm |
|---|---|---|---|---|---|
| **A. Tính đúng đắn** (25 test bắt buộc; 6,0 điểm) | 25/25 test đạt | 19–24 test đạt | 13–18 test đạt | 0–12 test đạt | 6,0 / 4,5 / 3,0 / 0–1,5 |
| **B. Mã nguồn** (2,0 điểm) | Gọi đúng mã có sẵn, không sửa hay chép lại `lab05_san.py`; không sửa đầu vào (`record`, `table`); để lỗi của mã có sẵn lan ra đúng đặc tả; docstring hoặc chú thích nói rõ hàm diễn giải kết quả nào | Đúng kết quả nhưng thiếu một trường hợp biên hoặc thiếu chú thích ở một hàm | Đúng một phần: chép lại thuật toán thay vì gọi mã có sẵn, hoặc nuốt lỗi (bắt mọi ngoại lệ) | Không chạy được, hoặc sai kiểu đầu vào/đầu ra | 2,0 / 1,5 / 1,0 / 0–0,5 |
| **C. Báo cáo và giải thích** (2,0 điểm) | Đủ 4 câu; số token đo được, có tên cách tách; giải thích từng vòng BPE bằng tần suất so với cặp thứ hai (đúng Ví dụ 1); giải thích shape và lỗi kiểu bằng quy tắc $(*, H)$; thứ tự cosine kèm nhận xét và nêu rõ vector giả lập | Đủ 4 câu nhưng một câu thiếu căn cứ hoặc số liệu không kèm cách đo | Thiếu một câu, hoặc hai câu chỉ nêu kết quả không giải thích | Thiếu hai câu trở lên, hoặc số liệu không đo được | 2,0 / 1,5 / 1,0 / 0–0,5 |

Ghi chú:
- Tổng điểm = A + B + C, làm tròn đến 0,5.
- Nếu một hàm bắt buộc gây lỗi khi import hoặc không chạy được, tiêu chí B tối đa ở mức Chưa đạt.
- Theo LEC-05 mục 9, minh chứng chuẩn của CLO1 tuần này là mục 1 và câu hỏi 1–8 mục 7 của bài giảng; bài thực hành bổ sung minh chứng ở cùng mức Bloom 2.
- Nhiệm vụ 5 (tuỳ chọn, Bloom 3) không nằm trong 10 điểm. Nếu giảng viên quyết định cộng điểm khuyến khích, sẽ ghi rõ tại đây.
- Đáp án tham chiếu câu 1–4 của báo cáo: `solution/dap-an-bao-cao.md` (chỉ dành cho giảng viên).
