---
id: LEC-05
week: 5
title: "Bài giảng tuần 5: Transformer, tokenization và embedding"
clos: [CLO1]
duration: "LT 2 giờ (100 phút) + TH 2 giờ (100 phút), quy ước 1 giờ = 1 tiết 50 phút"
sources: [S01, W38, W39, W40, W41]
---

# Tuần 5 — Transformer, tokenization và embedding

Ghi chú: tuần 4 đã dạy perceptron, hàm kích hoạt, lan truyền xuôi/ngược và PyTorch (xem Tuần 4). Tuần này dùng lại các khái niệm đó để giải thích cách một mô hình ngôn ngữ đọc văn bản: văn bản được tách thành token, mỗi token được biểu diễn bằng vector embedding, rồi cơ chế self-attention của Transformer tính mức liên quan giữa các token. Tuần 7 sẽ dạy cách mô hình sinh văn bản từ các phân phối xác suất (logits, Temperature, Top-k, Top-p).

Quy ước trích dẫn: `[S01, Chương 2, Module 2.2]` trỏ tới giáo trình S01. Bản Markdown của S01 không có số trang, nên trích theo chương và module. `[W38]`–`[W41]` là tài liệu chính thức được mở trang gốc ngày 2026-12-17 (xem mục 8). Các số liệu trong ví dụ có ghi "giả lập" là số do giảng viên tính để sinh viên kiểm chứng bằng tay.

## 1. Mục tiêu bài học
Sau buổi học, sinh viên có thể:
- Giải thích vì sao văn bản phải được tách thành token trước khi đưa vào mô hình, và phân biệt tokenization theo từ, theo ký tự và theo subword [S01, Chương 2, Module 2.2][W39] — *CLO1, Bloom 2*
- Theo dõi và giải thích một vòng merge của thuật toán Byte Pair Encoding (BPE) trên một tập từ có tần suất cho trước: nêu cặp được gộp, tần suất của cặp và lý do chọn [W39] — *CLO1, Bloom 2* (tự tính tay các vòng gộp trên tập từ mới là phần vận dụng thuộc LAB-05, dự kiến; không nằm trong mục tiêu buổi lý thuyết)
- Mô tả embedding như một bảng tra cứu vector và xác định shape đầu ra của `nn.Embedding` [W41] — *CLO1, Bloom 2*
- Giải thích công thức Scaled Dot-Product Attention và đọc, diễn giải từng bước tính đầu ra của attention cho hai token đã cho [W40] — *CLO1, Bloom 2*
- Nêu vai trò của positional encoding và hai giai đoạn huấn luyện pre-training, fine-tuning/alignment [S01, Chương 2, Module 2.2][W40] — *CLO1, Bloom 2*

## 2. Kiến thức tiên quyết
- Perceptron, hàm kích hoạt Softmax và tích vô hướng $w^Tx$ (xem Tuần 4, mục 3.1) [S01, Chương 2, Module 2.1].
- Mảng nhiều chiều, shape, phép nhân ma trận trên NumPy (xem Tuần 1) [S01, Chương 1, Module 1.2].
- Tensor và `nn.Module` trong PyTorch (xem Tuần 4, mục 3.3).

## 3. Nội dung

### 3.1 Vì sao cần tokenization
Mô hình không đọc chữ; nó chỉ xử lý số. Bước đầu tiên của NLP pipeline là tách văn bản thô thành các đơn vị token, rồi ánh xạ mỗi token sang một chỉ số trong từ vựng [S01, Chương 2, Module 2.2]. Ba cách tách phổ biến được thư viện Transformers mô tả là:

> **Tokenization theo từ (word-level):** tách theo khoảng trắng và dấu câu. Từ vựng rất lớn vì mỗi biến thể ("love", "loving", "loved") cần một token riêng; từ không có trong từ vựng thành `<unk>` [W39, mục "Word-level tokenization"].

> **Tokenization theo ký tự (character-level):** tách thành từng ký tự. Từ vựng nhỏ và không có `<unk>`, nhưng chuỗi dài hơn nhiều, và một ký tự như "l" mang ít nghĩa hơn "love" [W39, mục "Character-level tokenization"].

> **Tokenization theo subword:** giữ các từ phổ biến nguyên vẹn, tách từ hiếm thành các mảnh có nghĩa. Thư viện Transformers hỗ trợ ba thuật toán là BPE, Unigram và WordPiece [W39, mục "Tokenization algorithms"]. Ví dụ "annoyingly" có thể thành `["annoying", "ly"]` hoặc `["annoy", "ing", "ly"]` tùy từ vựng; nhờ vậy mô hình biểu diễn được từ chưa gặp bằng các mảnh đã biết [W39].

Sơ đồ dưới đây thể hiện đường đi của một câu từ văn bản đến đầu ra của mô hình. Các khối Transformer và attention được mô tả chi tiết ở mục 3.3 và 3.4.

```mermaid
flowchart LR
  A["Văn bản thô"] --> B["Tokenizer: tách token"]
  B --> C["Chỉ số token (ID)"]
  C --> D["Embedding: tra vector"]
  D --> E["Khối Transformer: self-attention"]
  E --> F["Đầu ra: dự đoán token tiếp theo"]
```

### 3.2 Thuật toán BPE và embedding
**Byte Pair Encoding (BPE).** BPE bắt đầu từ các ký tự đơn lẻ rồi lặp lại việc gộp cặp ký tự liền kề xuất hiện nhiều nhất thành một token mới cho đến khi đạt kích thước từ vựng mong muốn [W39, mục "Byte pair encoding (BPE)"]. Kích thước từ vựng cuối cùng được tính theo công thức:

$$
|V| = |V_0| + M
$$

Trong đó: $|V|$ là kích thước từ vựng cuối; $|V_0|$ là số ký tự nền (base vocabulary); $M$ là số lần gộp (merge). Thư viện Transformers giải thích đúng công thức này khi mô tả BPE của GPT [W39].

**Embedding.** Mỗi token có chỉ số $i$ được biểu diễn bằng một vector $e_i$ trong không gian nhiều chiều, mang thông tin ngữ nghĩa [S01, Chương 2, Module 2.2]. Trong PyTorch, lớp `nn.Embedding` là "a simple lookup table that stores embeddings of a fixed dictionary and size": nó nhận chỉ số và trả về hàng tương ứng của bảng trọng số [W41]. Shape đầu ra là $(*, H)$, trong đó $*$ là shape của đầu vào và $H$ là `embedding_dim` [W41]:

$$
\text{Embedding}: \; (\text{batch}, L) \;\to\; (\text{batch}, L, H)
$$

Trong đó: $\text{batch}$ là số câu trong một lô; $L$ là số token mỗi câu; $H$ là số chiều của vector embedding; $(\text{batch}, L)$ là tensor chỉ số kiểu `LongTensor` (hoặc `IntTensor`) [W41]. Bảng trọng số có $\text{num\_embeddings}$ hàng, tương ứng với kích thước từ vựng, và $H$ cột [W41].

### 3.3 Self-attention và công thức Scaled Dot-Product
Giáo trình nêu cơ chế tự chú ý (self-attention) cho phép mô hình tính mức liên quan giữa mọi từ trong văn bản đồng thời, thay cho xử lý tuần tự như RNN, và nắm bắt ngữ cảnh dài hạn [S01, Chương 2, Module 2.2]. Bài báo gốc giới thiệu Transformer là kiến trúc chỉ dựa trên attention, không dùng recurrence hay convolution [W38].

Trong bài báo gốc, hàm attention được tính trên ma trận truy vấn $Q$ (queries), khóa $K$ (keys) và giá trị $V$ (values) [W40, mục 3.2.1]:

$$
\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{Q K^{T}}{\sqrt{d_k}}\right) V
$$

Trong đó: $Q$ là ma trận truy vấn, mỗi hàng là truy vấn của một token; $K$ là ma trận khóa, $K^T$ là ma trận chuyển vị; $V$ là ma trận giá trị; $d_k$ là số chiều của khóa; $QK^T$ cho điểm tương đồng giữa mọi cặp truy vấn–khóa; $\text{softmax}$ đưa mỗi hàng về phân phối xác suất có tổng bằng 1. Bài báo chia tích vô hướng cho $\sqrt{d_k}$ vì các tích vô hướng lớn đẩy softmax vào vùng có gradient rất nhỏ [W40, mục 3.2.1].

Cách tạo $Q$, $K$, $V$ từ embedding bằng phép chiếu tuyến tính chưa được trích trong nguồn đã đăng ký: [Cần bổ sung tài liệu: nguồn về phép chiếu tuyến tính tạo Q, K, V từ ma trận embedding]. Trong bài này, $Q$, $K$, $V$ được cho sẵn để tập trung vào công thức.

Luồng tính toán của một lớp attention được mô tả như sau:

```mermaid
flowchart LR
  Q["Q: truy vấn"] --> S["Tích QK^T: điểm tương đồng"]
  K["K: khóa"] --> S
  S --> N["Chia cho sqrt(d_k)"]
  N --> P["Softmax theo hàng: trọng số"]
  P --> O["Nhân với V: đầu ra"]
  V["V: giá trị"] --> O
```

### 3.4 Kiến trúc Transformer, positional encoding và huấn luyện LLM
Mô hình Transformer không có recurrence hay convolution, nên nó không biết thứ tự của token. Để khắc phục, bài báo gốc cộng vào embedding đầu vào một positional encoding có cùng số chiều $d_{model}$. Các chiều chẵn dùng hàm sin, chiều lẻ dùng hàm cos với các tần số khác nhau; cách này giúp mô hình dễ học attention theo vị trí tương đối [W40, mục 3.5]. Ở mức tuần này, sinh viên chỉ cần hiểu vai trò của positional encoding, không cần chứng minh công thức sin/cos.

Giáo trình mô tả LLM hiện đại được huấn luyện qua hai giai đoạn [S01, Chương 2, Module 2.2]:
- **Pre-training:** học quy luật ngôn ngữ và tri thức tổng quát trên hàng tỷ văn bản.
- **Fine-tuning / Alignment:** tinh chỉnh mô hình để tuân theo chỉ dẫn và giá trị an toàn.

Khối encoder/decoder chi tiết (residual connection, LayerNorm, Feed-forward) không được dạy ở mức chi tiết tuần này; sinh viên chỉ cần nhận ra vị trí của attention trong kiến trúc tổng thể. [Cần bổ sung tài liệu: nguồn về cấu trúc khối Transformer (residual, LayerNorm, Feed-forward) nếu giảng viên muốn đưa vào tuần này].

### 3.5 Tự học: bức tranh mô hình đóng/mở và benchmark
**Phần này không dạy trên lớp và không so điểm benchmark; sinh viên đọc ở nhà (xem mục 9).**

Giáo trình phân biệt nhóm mô hình tiên phong đóng (Frontier Models như GPT, Gemini, Claude) với nhóm mã nguồn mở có chi phí tối ưu (như DeepSeek R1, Qwen, Llama) và so sánh trên các hệ quy chiếu chuẩn như MMLU (tri thức tổng hợp) và HumanEval (lập trình) [S01, Chương 2, Module 2.2]. Tuần này không so điểm benchmark cụ thể và không ghi phiên bản mô hình, vì các con số thay đổi nhanh; sinh viên học cách đọc một bảng benchmark và đặt câu hỏi về điều kiện đo.

## 4. Ví dụ minh hoạ

### Ví dụ 1 — Một vòng BPE trên tập từ có tần suất [W39] (CLO1 · Bloom 2)
**Đề (theo ví dụ của [W39]):** Tập từ với tần suất: ("hug", 10), ("pug", 5), ("pun", 12), ("bun", 4), ("hugs", 5). Bảng ký tự nền là `["b", "g", "h", "n", "p", "s", "u"]`. Các bước gộp đầu tiên được trình bày để sinh viên theo dõi và giải thích.

*Trên lớp dạy bước 1–2 (vòng gộp thứ nhất). Bước 3–4 (vòng thứ hai) để sinh viên đối chiếu ở câu hỏi 4 và buổi thực hành.*

**Lời giải:**
- Bước 1: viết mỗi từ dưới dạng các ký tự tách rời: ("h" "u" "g", 10), ("p" "u" "g", 5), ("p" "u" "n", 12), ("b" "u" "n", 4), ("h" "u" "g" "s", 5) [W39].
- Bước 2: đếm cặp ký tự liền kề trên toàn bộ tập từ. Cặp "u"+"g" xuất hiện trong "hug", "pug", "hugs" với tổng tần suất 10 + 5 + 5 = 20. So sánh với các cặp khác: 20 (u+g) > 17 (p+u: "pug" 5 + "pun" 12) > 16 (u+n: "pun" 12 + "bun" 4) > 15 (h+u: "hug" 10 + "hugs" 5). Cặp "u"+"g" có tần suất lớn nhất nên được gộp thành "ug" [W39].
- Bước 3: cặp "u"+"n" xuất hiện trong "pun" và "bun" với tổng tần suất 12 + 4 = 16. Lưu ý: sau khi gộp "ug", "pug" thành "p" "ug" nên cặp "p"+"u" chỉ còn 12 (trong "pun"); cặp "u"+"n" 16 là cặp lớn nhất ở vòng này. Gộp thành "un" [W39].
- Bước 4: từ vựng sau hai lần gộp là `["b", "g", "h", "n", "p", "s", "u", "ug", "un"]` [W39].

**Nhận xét:** Thuật toán chỉ đếm tần suất, không hiểu nghĩa. Vì vậy "ug" có thể xuất hiện trong nhiều từ khác nhau như một mảnh chung. Vòng thứ ba được đưa vào câu hỏi 8, mục 7, dưới dạng đọc bảng tần suất đã cho để xác định cặp được gộp tiếp theo (xem câu hỏi 8, mục 7).

### Ví dụ 2 — Đọc từng bước tính attention cho hai token (số liệu giả lập, công thức từ [W40]) (CLO1 · Bloom 2)
**Đề:** Hai token, $d_k = 2$, với
$$
Q = \begin{pmatrix}1 & 0\\ 0 & 1\end{pmatrix},\quad
K = \begin{pmatrix}1 & 0\\ 0 & 1\end{pmatrix},\quad
V = \begin{pmatrix}1 & 2\\ 3 & 4\end{pmatrix}
$$
Theo dõi các bước tính đầu ra $\text{Attention}(Q,K,V)$ theo công thức ở mục 3.3 và xác nhận kết quả.

**Lời giải:**
- Bước 1, tích $QK^T$: vì $Q = K = I$ nên $QK^T = I = \begin{pmatrix}1 & 0\\ 0 & 1\end{pmatrix}$.
- Bước 2, chia cho $\sqrt{d_k} = \sqrt{2} \approx 1{,}4142$: ma trận điểm là $\begin{pmatrix}0{,}7071 & 0\\ 0 & 0{,}7071\end{pmatrix}$.
- Bước 3, softmax theo hàng. Hàng 1 là $[0{,}7071;\; 0]$: $e^{0{,}7071} \approx 2{,}0281$, $e^0 = 1$, tổng $3{,}0281$, nên trọng số là $[0{,}6698;\; 0{,}3302]$. Hàng 2 đối xứng là $[0{,}3302;\; 0{,}6698]$.
- Bước 4, nhân với $V$. Hàng 1: $0{,}6698\cdot[1,\,2] + 0{,}3302\cdot[3,\,4] \approx [1{,}660;\; 2{,}660]$. Hàng 2: $0{,}3302\cdot[1,\,2] + 0{,}6698\cdot[3,\,4] \approx [2{,}340;\; 3{,}340]$.

**Kết quả:** $\text{Attention}(Q,K,V) \approx \begin{pmatrix}1{,}660 & 2{,}660\\ 2{,}340 & 3{,}340\end{pmatrix}$.

**Nhận xét:** Mỗi token đầu ra là một tổ hợp của các giá trị $V$, với trọng số lớn hơn cho token có điểm tương đồng cao hơn. Token 1 được "chú ý" nhiều hơn tới chính nó vì điểm $0{,}7071$ lớn hơn điểm $0$.

### Ví dụ 3 — Tra cứu embedding bằng `nn.Embedding` [W41] (CLO1 · Bloom 2)
**Đề:** Một từ vựng 10 token, embedding 4 chiều. Hai câu có chỉ số token $[1, 5, 2]$ và $[7, 0, 3]$ được đưa vào thành lô kích thước $(2, 3)$. Xác định shape đầu ra.

**Lời giải:**
```python
import torch
import torch.nn as nn

emb = nn.Embedding(num_embeddings=10, embedding_dim=4)  # bảng 10 x 4 [W41]
ids = torch.tensor([[1, 5, 2],
                    [7, 0, 3]])                          # LongTensor (hoặc IntTensor), shape (2, 3)
out = emb(ids)                                           # tra cứu từng chỉ số
print(out.shape)                                         # torch.Size([2, 3, 4])
```

**Nhận xét:** Shape đầu ra là $(\text{batch}, L, H) = (2, 3, 4)$, đúng với quy tắc $(*, H)$ của tài liệu [W41]. Giá trị các vector được khởi tạo ngẫu nhiên và sẽ thay đổi khi huấn luyện, nên sinh viên không cần đối chiếu từng số, chỉ cần kiểm tra shape và chỉ số đầu vào.

### Ví dụ 4 — Tình huống chatbot tiếng Việt cho ngân hàng (giả lập, bối cảnh Việt Nam) (CLO1 · Bloom 2)
**Bối cảnh:** Một ngân hàng tại Việt Nam triển khai trợ lý trả lời khách hàng bằng tiếng Việt. Khách hỏi: "Tôi muốn chuyển khoản liên ngân hàng". Câu này có nhiều từ ghép như "chuyển khoản" và "liên ngân hàng".

**Phân tích:**
- Bước 1: nếu tokenization theo từ, các từ ghép tiếng Việt dễ làm từ vựng phình to, và một từ mới như tên sản phẩm mới có nguy cơ thành `<unk>` (suy luận áp dụng cho tiếng Việt từ mô tả chung trong [W39, mục "Word-level tokenization"]; [W39] không khảo sát tiếng Việt).
- Bước 2: nếu tokenization theo ký tự, câu dài hơn nhiều và từng ký tự mang ít nghĩa (suy luận áp dụng từ [W39, mục "Character-level tokenization"], không phải kết quả đo trên tiếng Việt).
- Bước 3: tokenization subword tách các mảnh thường gặp và giữ các từ phổ biến nguyên vẹn. [W39] liệt kê BPE (ví dụ Llama, Gemma, Qwen2) và WordPiece (họ BERT) là các thuật toán subword đang dùng trong thực tế.
- Bước 4: để biết số token thực tế của một câu tiếng Việt cụ thể, sinh viên đếm bằng tokenizer của mô hình đang dùng trong đồ án, không ước lượng bằng cảm tính.

**Nhận xét:** Chi phí API và độ trễ thường tăng theo số token [Cần bổ sung tài liệu: nguồn về cách nhà cung cấp mô hình tính phí theo token và độ trễ theo số token; sẽ dùng ở tuần 10]. Vì vậy cách tách token có liên hệ với CLO4 (đánh đổi chi phí và độ trễ, tuần 10). Tuần này chỉ nêu cơ chế, chưa so sánh chi phí.

## 5. Lỗi thường gặp và hiểu lầm

| Hiểu lầm | Thực tế | Cách nhận biết (nguồn) |
|---|---|---|
| Mỗi từ là một token | Tokenization theo từ làm từ vựng rất lớn và sinh `<unk>` với từ mới; subword tách từ hiếm thành các mảnh đã biết | Từ vựng phình to hoặc xuất hiện `<unk>` khi gặp từ mới ([W39], mục Word-level) |
| Tách theo ký tự luôn tốt hơn vì không có `<unk>` | Chuỗi dài hơn nhiều và từng ký tự mang ít nghĩa, nên hiệu năng thường kém | Số token của cùng một câu tăng mạnh ([W39], mục Character-level) |
| BPE, WordPiece và Unigram đều giống nhau | Ba thuật toán khác nhau: BPE gộp cặp phổ biến nhất, WordPiece chọn cặp có điểm thông tin cao, Unigram loại bỏ token ít đóng góp | Đối chiếu bảng điểm WordPiece và mô tả Unigram trong [W39] |
| Embedding là một phép tính trên số thực đầu vào | `nn.Embedding` là bảng tra cứu; đầu vào là chỉ số kiểu `LongTensor` (hoặc `IntTensor`), đầu ra là shape $(*, H)$ | Lỗi kiểu dữ liệu hoặc shape khi truyền tensor số thực ([W41]) |
| Transformer không cần thông tin vị trí vì attention nhìn toàn chuỗi | Không có recurrence hay convolution nên mô hình cần positional encoding để biết thứ tự | Suy luận từ thiết kế trong [W40], mục 3.5 (không phải câu trích nguyên văn): nếu không có positional encoding, đổi thứ tự token chỉ đổi thứ tự đầu ra tương ứng, mô hình không biết vị trí |
| Bỏ chia $\sqrt{d_k}$ cũng được vì chỉ là chi tiết | Tích vô hướng lớn đẩy softmax vào vùng gradient rất nhỏ | Softmax gần như one-hot với $d_k$ lớn ([W40], mục 3.2.1) |

## 6. Tóm tắt
- Văn bản được tách thành token theo từ, ký tự hoặc subword; subword (BPE, WordPiece, Unigram) cân bằng kích thước từ vựng và khả năng xử lý từ hiếm [W39][S01, Chương 2, Module 2.2].
- BPE gộp lặp lại cặp ký tự xuất hiện nhiều nhất; kích thước từ vựng bằng số ký tự nền cộng số lần gộp [W39].
- Embedding là bảng tra cứu biến chỉ số token thành vector; `nn.Embedding` cho đầu ra shape $(*, H)$ [W41].
- Self-attention: $\text{softmax}(QK^T/\sqrt{d_k})V$; chia $\sqrt{d_k}$ để softmax không bão hòa [W40].
- Transformer cần positional encoding vì không có recurrence hay convolution [W40][W38].
- LLM được pre-training trên lượng văn bản lớn, rồi fine-tuning/alignment để tuân theo chỉ dẫn [S01, Chương 2, Module 2.2].

## 7. Câu hỏi ôn tập
1. Phân biệt tokenization theo từ, theo ký tự và theo subword. Nêu một ưu điểm và một nhược điểm của mỗi cách. *(CLO1 · Bloom 2)* [W39]
2. Giải thích vì sao self-attention cho phép mô hình nắm ngữ cảnh xa mà không cần xử lý tuần tự như RNN. *(CLO1 · Bloom 2)* [S01, Chương 2, Module 2.2][W38]
3. Trong công thức $\text{softmax}(QK^T/\sqrt{d_k})V$, nêu vai trò của từng ký hiệu và giải thích vì sao phải chia cho $\sqrt{d_k}$. *(CLO1 · Bloom 2)* [W40, mục 3.2.1]
4. Cho tập từ ("bun", 4), ("pun", 12), ("pug", 5) đã tách thành ký tự, và bảng tần suất cặp ký tự ở vòng 1 đã tính sẵn: (p, u) 17; (u, n) 16; (b, u) 4; (u, g) 5. Nêu cặp được gộp ở vòng 1 và giải thích vì sao cặp này được chọn. Sau vòng 1, các từ là ("b" "u" "n", 4), ("pu" "n", 12), ("pu" "g", 5); nêu cặp có tần suất lớn nhất ở vòng 2 và tần suất của nó. *(CLO1 · Bloom 2)* [W39]
5. Trong Ví dụ 2, nếu thay $V$ bằng ma trận đơn vị $\begin{pmatrix}1 & 0\\ 0 & 1\end{pmatrix}$ (các điều kiện khác giữ nguyên), hàng 1 của đầu ra bằng gì? Dựa vào bước 3 của Ví dụ 2 (trọng số hàng 1 là $[0{,}6698;\; 0{,}3302]$), hãy giải thích vì sao và làm tròn đến 3 chữ số thập phân. *(CLO1 · Bloom 2)* [W40]
6. Một lô có shape $(4, 6)$ gồm chỉ số kiểu `LongTensor` (hoặc `IntTensor`) được đưa vào `nn.Embedding(num_embeddings=50, embedding_dim=8)`. Shape đầu ra là gì? Nếu thay đầu vào bằng tensor số thực, lỗi gì có thể xảy ra? *(CLO1 · Bloom 2: áp dụng quy tắc shape $(*, H)$ đã học và giải thích lỗi kiểu dữ liệu)* [W41]
7. Giải thích vì sao một mô hình chỉ được pre-training thường cần thêm giai đoạn fine-tuning/alignment trước khi dùng làm trợ lý. *(CLO1 · Bloom 2)* [S01, Chương 2, Module 2.2]
8. Cho trạng thái từ sau hai lần gộp của Ví dụ 1: ("h" "ug", 10), ("p" "ug", 5), ("p" "un", 12), ("b" "un", 4), ("h" "ug" "s", 5). Bảng tần suất cặp ở vòng 3 đã tính sẵn: (h, ug) 15; (p, un) 12; (p, ug) 5; (ug, s) 5; (b, un) 4. Nêu cặp được gộp ở vòng 3, tần suất của cặp và token mới được tạo ra. *(CLO1 · Bloom 2)* [W39]

**Đáp án gợi ý (dành cho giảng viên):**
- Câu 4: Vòng 1 (tính trên bảng tần suất trước khi gộp), cặp ("p","u") có tần suất $12 + 5 = 17$ lớn nhất, gộp thành "pu" (cặp ("u","n") chỉ có $4 + 12 = 16$). Vòng 2, các từ là ("b","u","n", 4), ("pu","n", 12), ("pu","g", 5); cặp ("pu","n") có tần suất 12 là lớn nhất, gộp thành "pun". Đáp án này là phép tính từ tần suất đã cho, không phải kết quả trong [W39].
- Câu 5: Vì $V = I$, hàng 1 của đầu ra đúng bằng vector trọng số hàng 1: $[0{,}6698\cdot 1 + 0{,}3302\cdot 0;\; 0{,}6698\cdot 0 + 0{,}3302\cdot 1] \approx [0{,}670;\; 0{,}330]$.
- Câu 8: Vòng 3 cặp ("h","ug") có tần suất $10 + 5 = 15$ lớn nhất (các cặp còn lại: p+un 12, p+ug 5, ug+s 5, b+un 4), gộp thành "hug". Đáp án là phép tính từ tần suất đã cho, không phải kết quả trực tiếp trong [W39].
- Câu 6: Shape đầu ra là $(4, 6, 8)$ theo quy tắc $(*, H)$ [W41]. Tensor số thực không phải chỉ số hợp lệ cho bảng tra cứu, PyTorch báo lỗi kiểu dữ liệu.
- Câu 7: Pre-training học tri thức tổng quát từ văn bản lớn, còn fine-tuning/alignment định hướng mô hình tuân theo chỉ dẫn và giá trị an toàn [S01, Chương 2, Module 2.2]. Sinh viên nêu được sự khác biệt về mục tiêu và dữ liệu.

## 8. Tài liệu tham khảo
- [S01] Giáo trình "Làm chủ AI từ cơ bản đến nâng cao", Chương 2, Module 2.1 và 2.2.
- [W38] Vaswani và cộng sự, "Attention Is All You Need" (arXiv:1706.03762), trang abstract. https://arxiv.org/abs/1706.03762 (truy cập 2026-12-17).
- [W39] Hugging Face Transformers, "Tokenizer summary" (tokenization algorithms). https://huggingface.co/docs/transformers/tokenizer_summary (truy cập 2026-12-17).
- [W40] Vaswani và cộng sự, "Attention Is All You Need", toàn văn HTML, mục 3.2.1 và 3.5. https://arxiv.org/html/1706.03762 (truy cập 2026-12-17).
- [W41] PyTorch, torch.nn.Embedding. https://docs.pytorch.org/docs/2.15/generated/torch.nn.Embedding.html (truy cập 2026-12-17).
- Xem Tuần 4 cho perceptron, Softmax và PyTorch; xem Tuần 7 cho Temperature, Top-k, Top-p; xem Tuần 10 cho đánh đổi chi phí và độ trễ.

## 9. Kế hoạch lên lớp
Chuẩn bị của sinh viên (lớp học đảo ngược, theo đề cương tuần 5): đọc Module 2.2 của S01 và mục 3.1–3.3 của bài giảng này trước buổi học.

Buổi lý thuyết (100 phút). Trên lớp chỉ dạy mục 3.1–3.4 và Ví dụ 1–4 (Ví dụ 4 chỉ thảo luận 10 phút). Mục 3.5 (bức tranh mô hình, benchmark) chuyển sang tự học.

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–5 | Câu hỏi mở đầu theo đề cương: so sánh CNN, Transformer và Diffusion (nhắc lại tuần 4) | Trả lời miệng 2–3 ý, ghi ý chính | CLO1 |
| 5–25 | Ba cách tách token (mục 3.1); BPE vòng gộp thứ nhất (Ví dụ 1, bước 1–2) | Đếm cặp ký tự trên bảng, nêu cặp được gộp và lý do | CLO1 |
| 25–35 | Embedding như bảng tra cứu; Ví dụ 3 (`nn.Embedding`) demo trên máy giảng viên | Dự đoán shape trước khi chạy, rồi so với kết quả | CLO1 |
| 35–55 | Công thức self-attention (mục 3.3) và sơ đồ luồng; Ví dụ 2 đọc từng bước trên bảng | Đối chiếu hàng 1 của Ví dụ 2 với công thức, giải thích vì sao token 1 được chú ý nhiều hơn | CLO1 |
| 55–70 | Positional encoding (chỉ khái niệm, không chứng minh); kiến trúc Transformer tổng quát (mục 3.4) | Ghi sơ đồ tổng quát, nêu vì sao cần positional encoding | CLO1 |
| 70–80 | Hai giai đoạn huấn luyện LLM: pre-training và fine-tuning/alignment | Phân biệt mục tiêu và dữ liệu của hai giai đoạn | CLO1 |
| 80–90 | Ví dụ 4: chatbot tiếng Việt, thảo luận cách tách một câu tiếng Việt | Thảo luận nhóm 2 phút | CLO1 |
| 90–95 | Tóm tắt mục 6; giao câu hỏi 4 và 8 làm trước buổi thực hành | Ghi câu hỏi cần hỏi khi làm lab | CLO1 |
| 95–100 | Hỏi đáp; nhắc đọc phần tự học bên dưới | Ghi câu hỏi còn lại | CLO1 |

**Tự học (ngoài 100 phút trên lớp):**
- Mục 3.5: đọc bức tranh mô hình đóng và mã nguồn mở, đọc bảng benchmark (MMLU, HumanEval) và ghi câu hỏi về điều kiện đo. Không so điểm benchmark cụ thể trong bài này.
- Bảng WordPiece và Unigram trong [W39]: đọc để phân biệt ba thuật toán subword; không cần tính tay.

**Quiz 2 (đề cương ghi trong tuần 5; minh chứng CLO1 cho A1, mục 7.2):** đề cương không ghi buổi cụ thể. Quyết định của bài giảng: đặt Quiz 2 ở 10 phút đầu buổi thực hành (xem bảng dưới), không lấy thời gian của buổi lý thuyết.

Buổi thực hành (100 phút): nội dung tokenizer và độ tương đồng embedding theo đề cương, thực hiện theo bài LAB-05 (`curriculum/02-labs/lab-05/`). Phần bắt buộc của LAB-05 là chạy và giải thích mã có sẵn (`lab05_san.py`, Python thuần), mức Bloom 2. Việc tự viết lại BPE, cosine hoặc self-attention là nhiệm vụ 5 tuỳ chọn của LAB-05 (Bloom 3, làm ở nhà, không tính điểm), không dùng làm chuẩn đánh giá CLO1 tuần này; chuẩn đó là mục 1 và câu hỏi 1–8, mục 7.

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–10 | Quiz 2 (10 phút, minh chứng CLO1 cho A1), theo mục Quiz 2 ở trên | Làm quiz cá nhân | CLO1 |
| 10–25 | Hướng dẫn môi trường (Python và `pytest`, không cần PyTorch hay GPU; tokenizer thuần Python có sẵn trong LAB-05); demo tách một câu tiếng Anh và một câu tiếng Việt | Chạy tokenizer có sẵn, ghi số token của từng câu | CLO1 |
| 25–45 | In sẵn bảng các vòng gộp BPE trên tập từ nhỏ (dạng Ví dụ 1); hướng dẫn chạy đoạn code BPE có sẵn và in cặp được gộp ở mỗi vòng | Chạy đoạn code, đối chiếu cặp được gộp với bảng in sẵn và câu hỏi 4, giải thích vì sao cặp đó được chọn (Bloom 2) | CLO1 |
| 45–65 | Hướng dẫn đo độ tương đồng giữa hai vector embedding bằng cosine, theo đề cương. Cosine (tích vô hướng chia tích độ dài hai vector) là kiến thức toán nền; LAB-05 dùng vector giả lập, không lấy embedding từ mô hình thật | Chạy hàm cosine có sẵn, đọc giá trị và so sánh hai cặp câu (Bloom 2) | CLO1 |
| 65–85 | Hướng dẫn quy tắc shape của `nn.Embedding` [W41]; chạy bảng tra cứu thuần Python có sẵn (mô phỏng `nn.Embedding`) với đầu vào batch; chạy `torch.nn.Embedding` thật là phần tự làm ngoài lớp | Dự đoán rồi chạy đoạn tra cứu, đọc shape đầu ra và giải thích theo quy tắc $(*, H)$ (Bloom 2) | CLO1 |
| 85–100 | Nhắc nộp `lab05.py` và `bao-cao.md` (không dùng notebook); nhận xét lỗi thường gặp (kiểu dữ liệu, shape) | Viết 5–8 dòng giải thích số token và kết quả đã đo: số token của câu tiếng Việt và câu tiếng Anh, vì sao khác nhau (Bloom 2) | CLO1 |

Ghi chú về mức Bloom của thực hành: các hoạt động trên ở mức Bloom 2 (chạy và giải thích kết quả có sẵn) để khớp CLO1 của tuần này. Hoạt động tự viết code BPE hoặc tự tính tần suất trên tập từ mới là vận dụng (Bloom 3), thuộc nhiệm vụ 5 tuỳ chọn của LAB-05; hoạt động đó không tính vào đánh giá CLO1 tuần này.

Ghi chú tổng: 100 phút lý thuyết + 100 phút thực hành = 2 giờ + 2 giờ, khớp đề cương tuần 5 (2 LT + 2 TH) [đề cương, mục 5 và mục 6]. Quiz 2 đặt ở 10 phút đầu buổi thực hành; lab độ tương đồng cosine giữ theo đề cương; cosine được coi là kiến thức toán nền và LAB-05 dùng vector giả lập. Theo đề cương, nếu lớp quá tải có thể chuyển phần lab embedding sang tự học.
