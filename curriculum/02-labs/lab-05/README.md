# Bài thực hành tuần 5 — Transformer, tokenization và embedding

Mã bài: LAB-05 · Học phần AI401 · Buổi thực hành tuần 5 (bài giảng: `curriculum/01-lectures/tuan-05.md`, LEC-05).
Cải biên từ bài tập cũ: không có (registry không có nguồn nhóm `exercise`/`exam`). Bài thiết kế mới dựa trên Ví dụ 1–4 của LEC-05, [S01, Chương 2, Module 2.2], [W39], [W40] và [W41].
Hình thức: mã Python thuần (thư viện chuẩn), kiểm tra bằng pytest tự động, cộng báo cáo `bao-cao.md`. Không dùng notebook. Không cần PyTorch, GPU, khoá API hay Internet để làm và chấm phần bắt buộc.

## 1. Mục tiêu
- Giải thích vì sao văn bản phải tách thành token, và đếm được số token theo từ và theo ký tự; đo tỉ lệ token ngoài từ vựng (`<unk>`) [S01, Chương 2, Module 2.2][W39] — *CLO1 · Bloom 2*
- Theo dõi và giải thích các bước đếm cặp, chọn cặp và gộp cặp của thuật toán Byte Pair Encoding (BPE) trên một tập từ có tần suất; nêu vì sao cặp có tần suất lớn nhất được gộp trước [W39] — *CLO1 · Bloom 2*
- Đọc shape đầu ra của lớp tra cứu embedding theo quy tắc $(*, H)$ và nêu lỗi khi đưa chỉ số không nguyên vào bảng tra cứu [W41] — *CLO1 · Bloom 2*
- Tính độ tương đồng cosine giữa hai vector embedding và chọn câu gần nhất với truy vấn — *CLO1 · Bloom 2*
- Tuỳ chọn, không tính điểm: áp dụng các cặp đã học cho từ mới; tính self-attention $\text{softmax}(QK^T/\sqrt{d_k})V$ và đối chiếu Ví dụ 2 của LEC-05 [W40] — *CLO1 · Bloom 3 (vượt Bloom 2 của CLO1; không tính điểm)*

## 2. Yêu cầu chuẩn bị
- Kiến thức: Tuần 5 (`curriculum/01-lectures/tuan-05.md`): mục 3.1–3.3, Ví dụ 1–3; câu hỏi 4 và 8 mục 7 làm trước buổi thực hành. Giáo trình [S01, Chương 2, Module 2.2].
- Môi trường: Python và `pytest`. Không cần GPU. Không cần Internet để chạy test.
- Phiên bản: Python: ________ (giảng viên điền). pytest: ________ (giảng viên điền, theo đề cương mục 6).
- Quy ước: mọi chuỗi tiếng Việt nhập vào hàm đều ở dạng Unicode NFC (chữ có dấu là một ký tự). Hàm nhận chuỗi NFD vẫn phải cho kết quả đúng, như ghi ở nhiệm vụ 1.
- Dữ liệu: các tập từ, câu và vector nằm trong đề bài. Không cần tải dữ liệu nào.

## 3. Đề bài
Bạn hoàn thiện file `starter/lab05.py`. Giữ nguyên tên hàm và chữ ký. Không sửa thư mục `tests/`.

**Phần bắt buộc** gồm nhiệm vụ 1–4: 10 hàm và phương thức (trong đó `lookup` và `output_shape` thuộc lớp `EmbeddingTable`), kiểm tra bằng **40 test** trong `tests/test_lab05.py`. Điểm tính trên phần này (mục 6).
**Phần tuỳ chọn** là nhiệm vụ 5 (3 hàm: `bpe_encode`, `softmax`, `scaled_dot_product_attention`; 10 test trong `tests/test_optional_bpe_encode.py` và `tests/test_optional_attention.py`). Không tính vào 10 điểm.
Tổng cộng 13 hàm và phương thức cần hoàn thiện, khớp đúng 13 chỗ `raise NotImplementedError` trong `starter/lab05.py`. Mọi hàm trong starter đều có đặc tả trong mục này và có test; không có hàm thừa.

### Nhiệm vụ 1 (cơ bản) — tokenization và tỉ lệ `<unk>` — *(CLO1 · Bloom 2)* — bắt buộc, 12 test
- `tokenize_word(text)`: tách theo từ và dấu câu, giữ nguyên chữ hoa/thường. Mỗi chuỗi chữ/số là một token; mỗi dấu câu hoặc ký hiệu đứng riêng là một token. Chuẩn hoá NFC trước khi tách. Đầu vào không phải `str` thì ném `TypeError`. Ví dụ: `"I love NLP."` → `["I", "love", "NLP", "."]`.
- `tokenize_char(text)`: tách thành từng ký tự (sau chuẩn hoá NFC), bỏ khoảng trắng. Ví dụ: `"ab c"` → `["a", "b", "c"]`.
- `unk_rate(tokens, vocab)`: tỉ lệ token không có trong `vocab`. Danh sách rỗng trả về `0.0`.
- Yêu cầu bổ sung (không có test, nộp trong `bao-cao.md`, câu 1): đếm token của câu tiếng Việt và câu tiếng Anh ở mục 5.

### Nhiệm vụ 2 (trung bình) — đếm cặp, gộp cặp và huấn luyện BPE — *(CLO1 · Bloom 2)* — bắt buộc, 13 test
Tập từ dùng trong test là Ví dụ 1 của LEC-05, dạng `{tuple_token: tần_suất}`:
`{("h","u","g"):10, ("p","u","g"):5, ("p","u","n"):12, ("b","u","n"):4, ("h","u","g","s"):5}`.
- `count_pairs(word_freqs)`: đếm tần suất các cặp liền kề trên toàn tập từ. Mỗi lần cặp xuất hiện trong một từ thì cộng tần suất của từ đó. Từ chỉ có một token không tạo cặp.
- `merge_pair(word_freqs, pair)`: gộp cặp thành một token mới trong mọi từ. Quét từ trái sang phải, không chồng lấn. Hai từ trùng nhau sau khi gộp thì cộng tần suất. Không sửa đầu vào.
- `bpe_train(word_freqs, num_merges)`: chạy `num_merges` vòng. Mỗi vòng chọn cặp có tần suất lớn nhất; khi hòa, chọn cặp nhỏ hơn theo thứ tự từ điển. Trả về `(merges, vocab)`: danh sách cặp theo thứ tự gộp và tập từ vựng gồm ký tự nền cùng các token đã tạo. Dừng sớm nếu hết cặp. `num_merges < 0` thì ném `ValueError`.
- Đối chiếu: vòng 1 của Ví dụ 1 có cặp `("u","g")` tần suất 20, lớn nhất (LEC-05 mục 4, bước 2). Hai vòng sau được kiểm tra trong `bao-cao.md`, câu 2.
- Giới hạn của cách biểu diễn token bằng chuỗi: hai cách gộp khác nhau có thể cho cùng một chuỗi. Ví dụ `("a","bc")` và `("ab","c")` cùng thành `"abc"` và không thể phân biệt trong từ vựng. Bài này không xử lý trường hợp đó; biểu diễn token bằng tuple là hướng mở rộng tuỳ chọn.

### Nhiệm vụ 3 (cơ bản) — bảng tra cứu embedding — *(CLO1 · Bloom 2)* — bắt buộc, 6 test
Lớp `EmbeddingTable` mô phỏng `nn.Embedding` của PyTorch bằng list thuần [W41]. Phương thức `__init__` đã viết sẵn; bạn hoàn thiện hai phương thức:
- `lookup(ids)`: `ids` là danh sách các dòng chỉ số nguyên (một lô). Trả về cấu trúc tương ứng, mỗi chỉ số thay bằng bản sao vector của hàng tương ứng trong bảng. Chỉ số không phải `int` (kể cả số thực) thì ném `TypeError`; chỉ số ngoài `[0, num_embeddings)` thì ném `IndexError`.
- `output_shape(ids)`: trả về `(batch, L, H)`: số dòng, độ dài dòng và `embedding_dim`. Lô rỗng (`[]`) hoặc các dòng khác độ dài thì ném `ValueError`.
- Biên: lô `[[]]` (một dòng rỗng) không phải lô rỗng theo đặc tả này. Mọi dòng có cùng độ dài 0, nên hàm trả về `(1, 0, H)`.
- Ví dụ: bảng 10 × 4, lô `[[1, 5, 2], [7, 0, 3]]` → shape `(2, 3, 4)`.

### Nhiệm vụ 4 (cơ bản) — độ tương đồng cosine — *(CLO1 · Bloom 2)* — bắt buộc, 9 test
- `cosine_similarity(u, v)`: $\dfrac{u\cdot v}{\lVert u\rVert\,\lVert v\rVert}$. Ném `ValueError` nếu hai vector khác số chiều, rỗng, hoặc có vector không.
- `most_similar(query, table)`: `table` là dict `{tên: vector}`. Trả về tên có cosine với `query` lớn nhất. Khi hòa, lấy tên đứng trước theo thứ tự từ điển. Bảng rỗng ném `ValueError`. Nếu `query` hoặc một vector trong bảng khác số chiều, rỗng, hoặc là vector không, `cosine_similarity` ném `ValueError` và `most_similar` để lỗi đó lan ra ngoài (không bỏ qua ứng viên đó).
- Vector giả lập dùng trong báo cáo (không phải embedding từ mô hình thật; giá trị do giảng viên đặt):

| Ký hiệu | Câu | Vector |
|---|---|---|
| q (truy vấn) | "chuyển tiền" | [0.9, 0.1, 0.0] |
| A | "Tôi muốn chuyển khoản" | [0.8, 0.2, 0.1] |
| B | "Thời tiết hôm nay đẹp" | [0.0, 0.1, 0.9] |
| C | "Chuyển tiền liên ngân hàng" | [0.85, 0.15, 0.05] |

- Công thức cosine ở trên: [W42] (trang scikit-learn `sklearn.metrics.pairwise.cosine_similarity`, K(X, Y) = ⟨X, Y⟩ / (‖X‖·‖Y‖); truy cập 2026-12-17). Bài này không dùng embedding thật: vector ở bảng trên là giả lập.

### Nhiệm vụ 5 (tuỳ chọn, không tính điểm) — BPE cho từ mới và self-attention — *(CLO1 · Bloom 3, vượt CLO1; không tính điểm)* — 10 test
- **5A.** `bpe_encode(word, merges)`: tách một từ mới bằng các cặp đã học. Bắt đầu từ danh sách ký tự, rồi áp dụng lần lượt từng cặp trong `merges` theo đúng thứ tự học. Từ rỗng trả về `[]`. Kiểm tra: `LAB_TARGET=starter python -m pytest tests/test_optional_bpe_encode.py -q` (5 test).
- **5B.** `softmax(row)` và `scaled_dot_product_attention(Q, K, V)`: tính $\text{softmax}(QK^T/\sqrt{d_k})V$ theo đúng công thức của [W40] (mục 3.2.1). Đối chiếu với Ví dụ 2 của LEC-05: $Q = K = I$, $V = \begin{pmatrix}1&2\\3&4\end{pmatrix}$ cho đầu ra khoảng $\begin{pmatrix}1{,}660 & 2{,}660\\ 2{,}340 & 3{,}340\end{pmatrix}$. Kiểm tra: `LAB_TARGET=starter python -m pytest tests/test_optional_attention.py -q` (5 test).

### Phần tự làm ngoài lớp, không chấm (tuỳ chọn)
- Chạy `torch.nn.Embedding(num_embeddings=10, embedding_dim=4)` với lô `(2, 3)` và so shape với `output_shape` (Ví dụ 3, LEC-05). Cần PyTorch.
- Đếm token của cùng hai câu bằng một tokenizer subword thật. Tuỳ chọn, chưa có nguồn: chưa có tokenizer subword công khai nào được đăng ký trong `sources/registry.json`. [W39] mô tả các thuật toán BPE, WordPiece và Unigram nhưng không chỉ định một tokenizer cụ thể. Bỏ qua phần này nếu chưa có nguồn.
- Tự chọn một tập từ mới có ít nhất 5 từ, trong đó có ít nhất 2 từ tiếng Việt, rồi chạy `bpe_train` 3 vòng và ghi cặp, tần suất ở mỗi vòng.
- Đọc phần tự học của LEC-05 mục 3.5 (mô hình đóng/mở, bảng benchmark MMLU, HumanEval). Phần này không có trong bài và không so điểm benchmark.

## 4. Hướng dẫn thực hiện
Buổi thực hành 100 phút theo LEC-05 mục 9 gồm Quiz 2 (10 phút đầu) và hoạt động LAB-05 trên lớp khoảng 65 phút (phút 10–75). Hoạt động trên lớp là **chạy và giải thích** kết quả có sẵn (Bloom 2). Việc tự viết code và báo cáo làm về nhà. Phút 75–100 dành cho hỏi đáp.

**Lưu ý:** thời lượng dưới đây là dự kiến, **chưa đo trên lớp thực tế**. Cần chạy thử một lần trước khi phát đề và ghi thời gian thực tế vào bảng.

| Thời gian (phút) | Thời lượng | Hoạt động | Mốc cần đạt |
|---|---|---|---|
| 0–10 | 10 | Quiz 2 (cá nhân; theo LEC-05 mục 9; không thuộc bài này, không chấm ở đây) | — |
| 10–20 | 10 | Mở khung starter, chạy kiểm tra ban đầu (bước 1) | Thấy test FAIL đúng chỗ TODO |
| 20–35 | 15 | Chạy đoạn BPE có sẵn của Ví dụ 1 và in cặp được gộp ở mỗi vòng (bước 2, trên lớp) | Giải thích được vòng 1: cặp `("u","g")`, tần suất 20 |
| 35–47 | 12 | Chạy đoạn cosine có sẵn trên bảng vector giả lập (bước 4, trên lớp) | Đọc được cos(q, A), cos(q, B), cos(q, C) |
| 47–55 | 8 | Chạy đoạn tra cứu `nn.Embedding` có sẵn với lô 2 × 3 (bước 4, trên lớp) | Đọc được shape `(2, 3, 4)` và giải thích theo quy tắc $(*, H)$ (câu 3 báo cáo, làm trên lớp) |
| 55–65 | 10 | Nhận xét lỗi thường gặp (kiểu dữ liệu, shape); trả lời câu hỏi trực tiếp | Ghi được câu hỏi còn lại |
| 65–75 | 10 | Giao bài về nhà: bước 2–8 (nhiệm vụ 1–4, báo cáo, kiểm tra bắt buộc, tuỳ chọn) | Hiểu tiêu chí nộp (mục 5) |
| 75–100 | 25 | Hỏi đáp; ghi thời gian thực tế của từng hoạt động để hiệu chỉnh bảng này | — |
| **Tổng hoạt động LAB-05 trên lớp (10–75)** | **65** | | |

**Phần chuyển về nhà** (sau buổi học):
- Hoàn thiện nhiệm vụ 1–4 (10 hàm và phương thức, 40 test bắt buộc), gồm `bpe_train` (8 test của nhiệm vụ 2).
- Viết câu 1, 2 và 4 của báo cáo; hoàn thiện câu 3 (đã bắt đầu trên lớp, mốc 47–55 phút).
- Phần tuỳ chọn nhiệm vụ 5 và phần tự làm ở mục 3.

### 4.1 Quyết định của giảng viên và đồng bộ với LEC-05 mục 9
Quyết định ngày 2026-12-17: hoạt động trên lớp là chạy và giải thích kết quả có sẵn (Bloom 2, CLO1), khoảng 65 phút; việc tự viết code nhiệm vụ 1–4 chuyển về nhà và vẫn được chấm bằng 40 test (mục 6). LEC-05 mục 9 được đồng bộ theo khung này (phút 10–75).

- Đoạn code có sẵn cho các bước 20–55 phút (BPE, cosine, `nn.Embedding`) do giảng viên phát khi buổi học; không nằm trong gói sinh viên này. [Giảng viên điền: vị trí đoạn code có sẵn]
- Thời lượng 65 phút là ước tính và **chưa đo trên lớp thực tế**. Giảng viên cần chạy thử một lần trước khi phát đề và ghi thời gian thực tế vào mục 4.

Các bước làm:
1. **Kiểm tra ban đầu (trên lớp).** Từ thư mục của bài, chạy:
   - Git Bash/Linux/macOS: `LAB_TARGET=starter python -m pytest tests -q`
   - PowerShell: `$env:LAB_TARGET="starter"; python -m pytest tests -q`
   Kỳ vọng: các test đều FAIL với `NotImplementedError` tại đúng hàm còn TODO. Không có lệnh nào lấy lời giải tham khảo.
2. **Nhiệm vụ 1 (về nhà).** Hoàn thiện `tokenize_word`, `tokenize_char`, `unk_rate`. Kiểm tra: `LAB_TARGET=starter python -m pytest tests/test_lab05.py -q -k "tokenize or unk"`.
3. **Nhiệm vụ 2 (về nhà).** Hoàn thiện `count_pairs` và `merge_pair`, kiểm tra bằng `-k "count or merge"`. Sau đó hoàn thiện `bpe_train` (dùng hai hàm trên), kiểm tra bằng `-k bpe`. Trên lớp chỉ chạy đoạn BPE có sẵn và giải thích vòng 1.
4. **Nhiệm vụ 3 (về nhà).** Hoàn thiện `lookup` và `output_shape`, kiểm tra bằng `-k "lookup or output_shape"`. Trên lớp chỉ chạy đoạn tra cứu có sẵn.
5. **Nhiệm vụ 4 (về nhà).** Hoàn thiện `cosine_similarity` (kiểm tra điều kiện lỗi trước khi tính), rồi `most_similar`, kiểm tra bằng `-k "cosine or similar"`. Trên lớp chỉ chạy đoạn cosine có sẵn.
6. **Báo cáo (về nhà).** Viết `bao-cao.md` theo mục 5. Câu 3 bắt đầu trên lớp.
7. **Kiểm tra toàn bộ bắt buộc (về nhà).** `LAB_TARGET=starter python -m pytest tests/test_lab05.py -q`. Mục tiêu: 40/40 đạt.
8. **Tuỳ chọn.** Khi 40 test bắt buộc đã đạt, làm nhiệm vụ 5 và kiểm tra bằng hai file tuỳ chọn.

Lưu ý: test chỉ kiểm tra kết quả và hành vi, không kiểm tra cách bạn cài đặt. Hàm không được sửa đầu vào. Khi chạy không có `LAB_TARGET`, bộ test kiểm tra lời giải tham khảo, không phải bài của bạn.

## 5. Sản phẩm nộp
- `lab05.py`: hoàn thiện 10 hàm và phương thức bắt buộc (nhiệm vụ 1–4), giữ nguyên tên và chữ ký. Nhiệm vụ 5 (3 hàm) là tuỳ chọn.
- `bao-cao.md` gồm 4 câu, mỗi câu 3–6 dòng, kèm bảng số liệu do bạn đo hoặc tính:
  1. *(CLO1 · Bloom 2; làm về nhà)* Đếm token của câu tiếng Việt "Tôi muốn chuyển khoản liên ngân hàng." và câu tiếng Anh "I want to transfer money to another bank." bằng `tokenize_word` và `tokenize_char`. Ghi số token mỗi cách, giải thích vì sao khác nhau, nêu một ưu điểm và một nhược điểm của tách theo từ dựa trên số liệu đo được [W39].
  2. *(CLO1 · Bloom 2; làm về nhà)* Với tập từ của Ví dụ 1, nêu cặp được gộp ở vòng 1, tần suất và lý do chọn (lấy từ `count_pairs`). Nêu cặp ở vòng 2 và vòng 3 do `bpe_train` tạo ra, đối chiếu với câu hỏi 8 mục 7 của LEC-05.
  3. *(CLO1 · Bloom 2; làm trên lớp 47–55 phút, hoàn thiện về nhà)* Giải thích shape `(4, 6, 8)` của một lô 4 × 6 chỉ số với `embedding_dim = 8`, theo quy tắc $(*, H)$ [W41]. Vì sao tensor số thực không hợp lệ làm chỉ số tra cứu? Dẫn chiếu tới hành vi `TypeError` của `lookup`.
  4. *(CLO1 · Bloom 2; làm về nhà)* Tính cosine giữa truy vấn q và ba câu A, B, C ở bảng nhiệm vụ 4 (có thể dùng `cosine_similarity`). Cho biết câu nào gần truy vấn nhất và giải thích kết luận. Nêu rõ đây là vector giả lập, không phải embedding thật.
- Cách nộp: một file zip `LAB05-<MaSV>.zip`, chứa `lab05.py` và `bao-cao.md`. Hạn nộp: ________ (giảng viên điền).
- Tự kiểm tra trước khi nộp: `LAB_TARGET=starter python -m pytest tests/test_lab05.py -q` phải đạt 40/40 test bắt buộc.
- Gói phát cho sinh viên không gồm thư mục `solution/` và `solution/dap-an-bao-cao.md` (lời giải tham khảo và đáp án báo cáo, chỉ dành cho giảng viên).

## 6. Tiêu chí chấm (Rubric — tổng 10 điểm)
Thang điểm tính trên **phần bắt buộc** (nhiệm vụ 1–4, và `bao-cao.md`). Nhiệm vụ 5 là tuỳ chọn, không nằm trong 10 điểm. Tiêu chí A chấm theo số test đạt trên 40 test bắt buộc (`tests/test_lab05.py`). Tiêu chí B và C chấm theo đọc mã và báo cáo.

| Tiêu chí | Giỏi | Khá | Đạt | Chưa đạt | Điểm |
|---|---|---|---|---|---|
| **A. Tính đúng đắn** (test tự động, 40 test bắt buộc; 6,0 điểm) | 40 test đạt | 30–39 test đạt | 20–29 test đạt | 0–19 test đạt | 6,0 / 4,5 / 3,0 / 0–1,5 |
| **B. Mã nguồn** (2,0 điểm) | Không sửa đầu vào; `bpe_train` xử lý đúng hòa theo từ điển và dừng sớm; `lookup` trả về bản sao; có xử lý trường hợp biên (rỗng, vector không, `num_merges` âm, chỉ số ngoài khoảng); không dùng thư viện ngoài; tên và docstring rõ | Đúng kết quả nhưng thiếu một trường hợp biên hoặc thiếu docstring của một hàm | Đúng một phần: hàm đúng nhưng `merge_pair` gộp chồng lấn hoặc `bpe_train` không dừng sớm | Không chạy được, hoặc sai kiểu đầu vào/đầu ra | 2,0 / 1,5 / 1,0 / 0–0,5 |
| **C. Báo cáo và phân tích** (2,0 điểm) | Đủ 4 câu; số token đo được, có tên cách tách; giải thích vòng BPE bằng tần suất (đúng với Ví dụ 1); giải thích shape và lỗi kiểu bằng quy tắc $(*, H)$; cosine kèm nhận xét và nêu rõ vector giả lập | Đủ 4 câu nhưng một câu thiếu căn cứ hoặc số liệu không kèm cách đo | Thiếu một câu, hoặc hai câu chỉ nêu kết quả không giải thích | Thiếu hai câu trở lên, hoặc số liệu không đo được | 2,0 / 1,5 / 1,0 / 0–0,5 |

Ghi chú:
- Tổng điểm = A + B + C, làm tròn đến 0,5.
- Nếu một hàm bắt buộc gây lỗi khi import hoặc không chạy được, tiêu chí B tối đa ở mức Chưa đạt.
- Nhiệm vụ 5 (tuỳ chọn) không nằm trong 10 điểm. Nếu giảng viên quyết định cộng điểm khuyến khích, sẽ ghi rõ tại đây.
- Nhiệm vụ 1–4 đều có nhãn CLO1 · Bloom 2, theo quyết định của giảng viên ngày 2026-12-17. Việc tự viết code là phần làm về nhà và được chấm bằng test; minh chứng chuẩn của CLO1 tuần này vẫn là LEC-05 mục 1 và câu hỏi 1–8 mục 7.
- Đáp án tham chiếu cho câu 1–4 của báo cáo nằm ở `solution/dap-an-bao-cao.md`, chỉ dành cho giảng viên chấm; không phát cho sinh viên.
