---
tuan: 5
bai_giang: curriculum/01-lectures/tuan-05.md
lab: curriculum/02-labs/lab-05/README.md
clo: [CLO1]
so_slide: 27
tep_xuat: exports/slides/AI401_Tuan05_Transformer-Tokenization-Embedding.pptx
---

# Đặc tả slide tuần 5 — Transformer, tokenization và embedding

Đọc `_QUY-UOC-CHUNG.md` trước. Buổi LT 100 phút + phần mở đầu TH (Quiz 2 và LAB-05). Lớp học đảo ngược: sinh viên đã đọc Module 2.2 của S01 và mục 3.1–3.3 bài giảng. Mục 3.5 (mô hình đóng/mở, benchmark) là phần tự học, không làm slide. Số liệu Ví dụ 2 và Ví dụ 4 là giả lập.

### S01 · K1 · TRANSFORMER, TOKENIZATION VÀ EMBEDDING
- Thông điệp: mở đầu tuần 5.
- Chữ trên slide:
  - Tiêu đề: TRANSFORMER, TOKENIZATION VÀ EMBEDDING
  - Phụ đề: Lập trình AI · Tuần 5 · Khoa Hàng không và Công nghệ ứng dụng
- Hình: không (dùng nền bìa của mẫu)
- Ghi chú người nói: Tuần 4 đã học perceptron, hàm kích hoạt, lan truyền xuôi/ngược và PyTorch. Tuần này giải thích cách mô hình ngôn ngữ đọc văn bản: tách token, biểu diễn bằng embedding, rồi self-attention tính mức liên quan giữa các token. Tuần 7 học cách mô hình sinh văn bản.
- Nguồn: bài giảng, phần ghi chú đầu bài.

### S02 · K5 · MỤC TIÊU BÀI HỌC
- Thông điệp: năm mục tiêu, đều ở CLO1 mức Hiểu.
- Chữ trên slide:
  - Phân biệt tách token theo từ, ký tự, subword (CLO1)
  - Giải thích một vòng merge của BPE (CLO1)
  - Mô tả embedding, xác định shape của nn.Embedding (CLO1)
  - Diễn giải công thức Scaled Dot-Product Attention (CLO1)
  - Nêu vai trò positional encoding, pre-training, fine-tuning (CLO1)
- Hình: không
- Ghi chú người nói: Cả năm mục tiêu ở Bloom 2. Tự tính tay các vòng gộp BPE trên tập từ mới là phần vận dụng thuộc LAB-05, không nằm trong mục tiêu buổi lý thuyết.
- Nguồn: bài giảng mục 1.

### S03 · K4 · CNN, TRANSFORMER, DIFFUSION KHÁC GÌ?
- Thông điệp: câu hỏi mở đầu, nối mạch Tuần 4.
- Chữ trên slide:
  - Tiêu đề: CNN, TRANSFORMER, DIFFUSION KHÁC GÌ?
  - Mô tả: Nhắc lại Tuần 4, nêu 2–3 ý của bạn
- Hình: ảnh nền có sẵn của mẫu
- Ghi chú người nói: Câu hỏi mở đầu theo đề cương; sinh viên trả lời miệng 2–3 ý trong 5 phút. Phần Transformer sẽ được trả lời dần qua buổi học.
- Nguồn: bài giảng mục 9, buổi LT phút 0–5.

### S04 · K3 · TỪ VĂN BẢN ĐẾN TOKEN
- Thông điệp: ngăn phần 1.
- Chữ trên slide:
  - Tiêu đề: TỪ VĂN BẢN ĐẾN TOKEN
  - Phụ đề: Mô hình không đọc chữ, chỉ xử lý số
- Hình: không
- Ghi chú người nói: Chuyển sang tokenization.
- Nguồn: bài giảng mục 3.1.

### S05 · K5 · ĐƯỜNG ĐI CỦA MỘT CÂU
- Thông điệp: văn bản thành token, token thành chỉ số, chỉ số thành vector, rồi qua Transformer.
- Chữ trên slide:
  - Tách văn bản thô thành các token
  - Mỗi token ánh xạ sang một chỉ số trong từ vựng
  - Chỉ số được tra thành vector embedding
- Hình: SO-DO — khối mermaid mục 3.1, chép nhãn nguyên văn, trái sang phải: "Văn bản thô" → "Tokenizer: tách token" → "Chỉ số token (ID)" → "Embedding: tra vector" → "Khối Transformer: self-attention" → "Đầu ra: dự đoán token tiếp theo"
- Ghi chú người nói: Bước đầu tiên của NLP pipeline là tách văn bản thô thành token rồi ánh xạ sang chỉ số trong từ vựng [S01, Chương 2, Module 2.2]. Khối Transformer và attention được giải thích ở phần sau của buổi.
- Nguồn: [S01, Chương 2, Module 2.2]

### S06 · K2 · BA CÁCH TÁCH TOKEN
- Thông điệp: subword cân bằng giữa kích thước từ vựng và khả năng xử lý từ hiếm.
- Chữ trên slide:
  - Mô tả: "annoyingly" có thể thành ["annoying", "ly"]
  - Thẻ 1 (Navy): Theo từ: từ vựng lớn, từ mới thành <unk>
  - Thẻ 2 (Gold): Theo ký tự: không <unk>, chuỗi dài, ít nghĩa
  - Thẻ 3 (Crimson): Subword: giữ từ phổ biến, tách từ hiếm
- Hình: không (thẻ chỉ có chữ, bỏ ảnh của thẻ mẫu)
- Ghi chú người nói: Ba cách tách theo [W39, mục "Word-level tokenization", "Character-level tokenization", "Tokenization algorithms"]. Thư viện Transformers hỗ trợ ba thuật toán subword là BPE, Unigram và WordPiece. Tuỳ từ vựng, "annoyingly" cũng có thể thành ["annoy", "ing", "ly"] [W39].
- Nguồn: [W39]

### S07 · K3 · BPE VÀ EMBEDDING
- Thông điệp: ngăn phần 2.
- Chữ trên slide:
  - Tiêu đề: BPE VÀ EMBEDDING
  - Phụ đề: Gộp cặp phổ biến, tra bảng vector
- Hình: không
- Ghi chú người nói: Chuyển sang thuật toán BPE và lớp embedding.
- Nguồn: bài giảng mục 3.2.

### S08 · K5 · BYTE PAIR ENCODING
- Thông điệp: BPE lặp lại việc gộp cặp liền kề xuất hiện nhiều nhất.
- Chữ trên slide:
  - Bắt đầu từ các ký tự đơn lẻ
  - Lặp: gộp cặp liền kề xuất hiện nhiều nhất
  - Dừng khi đạt kích thước từ vựng mong muốn
  - Từ vựng cuối = số ký tự nền + số lần gộp
- Hình: CONG-THUC — công thức mục 3.2, chép nguyên văn: `|V| = |V_0| + M`
- Ghi chú người nói: Thuật toán theo [W39, mục "Byte pair encoding (BPE)"]. Giải thích ký hiệu: |V| là kích thước từ vựng cuối, |V_0| là số ký tự nền, M là số lần gộp; Transformers giải thích đúng công thức này khi mô tả BPE của GPT [W39].
- Nguồn: [W39]

### S09 · K5 · VÍ DỤ 1: VÒNG GỘP THỨ NHẤT
- Thông điệp: cặp "u"+"g" có tổng tần suất 20, lớn nhất, nên được gộp thành "ug".
- Chữ trên slide:
  - hug 10, pug 5, pun 12, bun 4, hugs 5
  - u+g: 10 + 5 + 5 = 20
  - Lớn hơn p+u 17, u+n 16, h+u 15
  - Gộp thành token mới "ug"
- Hình: BIEU-DO — biểu đồ cột ngang bốn cặp và tần suất ở bước 2 Ví dụ 1: u+g 20, p+u 17, u+n 16, h+u 15; cột u+g tô Gold, các cột khác Navy
- Ghi chú người nói: Viết mỗi từ thành ký tự tách rời rồi đếm cặp liền kề trên toàn tập từ [W39]. Trên lớp chỉ dạy vòng gộp thứ nhất; vòng thứ hai (gộp "un") để sinh viên đối chiếu ở câu hỏi 4 và buổi TH. Nhấn: thuật toán chỉ đếm tần suất, không hiểu nghĩa.
- Nguồn: bài giảng Ví dụ 1; [W39]

### S10 · K5 · EMBEDDING: BẢNG TRA CỨU
- Thông điệp: nn.Embedding nhận chỉ số và trả hàng tương ứng; đầu ra thêm chiều H ở cuối.
- Chữ trên slide:
  - Mỗi chỉ số token ứng với một vector
  - nn.Embedding: bảng tra cứu kích thước cố định
  - Đầu vào: LongTensor hoặc IntTensor
  - Bảng có num_embeddings hàng và H cột
- Hình: CONG-THUC — công thức mục 3.2, chép nguyên văn: `\text{Embedding}: \; (\text{batch}, L) \;\to\; (\text{batch}, L, H)`
- Ghi chú người nói: Vector embedding mang thông tin ngữ nghĩa [S01, Chương 2, Module 2.2]. Trang PyTorch mô tả nn.Embedding là "a simple lookup table that stores embeddings of a fixed dictionary and size"; shape đầu ra là (*, H) với * là shape đầu vào và H là embedding_dim [W41].
- Nguồn: [S01, Chương 2, Module 2.2], [W41]

### S11 · K5 · VÍ DỤ 3: TRA CỨU EMBEDDING
- Thông điệp: lô (2, 3) chỉ số cho đầu ra (2, 3, 4).
- Chữ trên slide:
  - Từ vựng 10 token, embedding 4 chiều
  - Lô 2 câu, mỗi câu 3 token: shape (2, 3)
  - Đầu ra: (batch, L, H) = (2, 3, 4)
  - Chỉ kiểm tra shape; giá trị khởi tạo ngẫu nhiên
- Hình: MA — khối mã Ví dụ 3, chép nguyên văn (8 dòng):
  ```python
  import torch
  import torch.nn as nn

  emb = nn.Embedding(num_embeddings=10, embedding_dim=4)  # bảng 10 x 4 [W41]
  ids = torch.tensor([[1, 5, 2],
                      [7, 0, 3]])                          # LongTensor (hoặc IntTensor), shape (2, 3)
  out = emb(ids)                                           # tra cứu từng chỉ số
  print(out.shape)                                         # torch.Size([2, 3, 4])
  ```
- Ghi chú người nói: Demo trên máy giảng viên; cho sinh viên dự đoán shape trước khi chạy. Kết quả đúng quy tắc (*, H) của [W41]. Giá trị vector thay đổi khi huấn luyện nên không đối chiếu từng số.
- Nguồn: bài giảng Ví dụ 3; [W41]

### S12 · K3 · SELF-ATTENTION
- Thông điệp: ngăn phần 3.
- Chữ trên slide:
  - Tiêu đề: SELF-ATTENTION
  - Phụ đề: Mọi token nhìn nhau cùng lúc
- Hình: không
- Ghi chú người nói: Chuyển sang cơ chế tự chú ý và công thức Scaled Dot-Product.
- Nguồn: bài giảng mục 3.3.

### S13 · K5 · SELF-ATTENTION LÀM GÌ
- Thông điệp: self-attention tính mức liên quan giữa mọi từ đồng thời, thay cho xử lý tuần tự.
- Chữ trên slide:
  - Tính mức liên quan giữa mọi từ cùng lúc
  - Thay cho xử lý tuần tự như RNN
  - Nắm bắt ngữ cảnh dài hạn
  - Transformer: chỉ dựa trên attention
- Hình: không
- Ghi chú người nói: Mô tả self-attention theo giáo trình [S01, Chương 2, Module 2.2]. Bài báo gốc giới thiệu Transformer là kiến trúc chỉ dựa trên attention, không dùng recurrence hay convolution [W38].
- Nguồn: [S01, Chương 2, Module 2.2], [W38]

### S14 · K5 · SCALED DOT-PRODUCT ATTENTION
- Thông điệp: softmax của QKᵀ chia √d_k cho trọng số, nhân với V cho đầu ra.
- Chữ trên slide:
  - Q: truy vấn; K: khóa; V: giá trị
  - QKᵀ: điểm tương đồng của mọi cặp
  - Softmax theo hàng: tổng mỗi hàng bằng 1
  - Chia √d_k để softmax không rơi vào vùng gradient nhỏ
- Hình: CONG-THUC — công thức mục 3.3, chép nguyên văn: `\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{Q K^{T}}{\sqrt{d_k}}\right) V`
- Ghi chú người nói: Công thức và lý do chia √d_k theo [W40, mục 3.2.1]: tích vô hướng lớn đẩy softmax vào vùng có gradient rất nhỏ. d_k là số chiều của khóa. Cách tạo Q, K, V từ embedding bằng phép chiếu tuyến tính chưa có nguồn; trong bài này Q, K, V được cho sẵn.
- Nguồn: [W40, mục 3.2.1]

### S15 · K5 · LUỒNG TÍNH MỘT LỚP ATTENTION
- Thông điệp: bốn bước: nhân Q với Kᵀ, chia √d_k, softmax, nhân V.
- Chữ trên slide:
  - Bước 1: tích QKᵀ
  - Bước 2: chia cho √d_k
  - Bước 3: softmax theo hàng
  - Bước 4: nhân với V
- Hình: SO-DO — khối mermaid mục 3.3, chép nhãn nguyên văn và giữ chiều mũi tên: "Q: truy vấn" → "Tích QK^T: điểm tương đồng"; "K: khóa" → "Tích QK^T: điểm tương đồng"; "Tích QK^T: điểm tương đồng" → "Chia cho sqrt(d_k)" → "Softmax theo hàng: trọng số" → "Nhân với V: đầu ra"; "V: giá trị" → "Nhân với V: đầu ra"
- Ghi chú người nói: Sơ đồ là luồng tính của công thức ở S14 [W40, mục 3.2.1]. Dùng sơ đồ này làm khung khi đọc Ví dụ 2 ở slide tiếp theo.
- Nguồn: [W40, mục 3.2.1]

### S16 · K5 · VÍ DỤ 2: ATTENTION CHO HAI TOKEN
- Thông điệp: mỗi đầu ra là tổ hợp các giá trị V; token 1 chú ý tới chính nó nhiều hơn.
- Chữ trên slide:
  - Q=K=I, V=[[1,2],[3,4]], d_k=2
  - Điểm sau khi chia: 0,7071 trên đường chéo
  - Trọng số hàng 1: [0,6698; 0,3302]
  - Đầu ra hàng 1 ≈ [1,660; 2,660]
- Hình: CONG-THUC — dòng "Kết quả" của Ví dụ 2, chép nguyên văn: `\text{Attention}(Q,K,V) \approx \begin{pmatrix}1{,}660 & 2{,}660\\ 2{,}340 & 3{,}340\end{pmatrix}` (dựng bằng LaTeX vì mathtext không hỗ trợ pmatrix)
- Ghi chú người nói: Đọc lần lượt 4 bước của lời giải theo luồng ở S15; công thức từ [W40], số liệu giả lập. e^0,7071 ≈ 2,0281 nên trọng số hàng 1 là 2,0281/3,0281 ≈ 0,6698. Token 1 được chú ý nhiều hơn tới chính nó vì điểm 0,7071 lớn hơn 0. Câu hỏi 5 dùng lại trọng số này với V = I.
- Nguồn: bài giảng Ví dụ 2; [W40]

### S17 · K3 · KIẾN TRÚC VÀ HUẤN LUYỆN LLM
- Thông điệp: ngăn phần 4.
- Chữ trên slide:
  - Tiêu đề: KIẾN TRÚC VÀ HUẤN LUYỆN LLM
  - Phụ đề: Thông tin vị trí và hai giai đoạn huấn luyện
- Hình: không
- Ghi chú người nói: Chuyển sang positional encoding, kiến trúc tổng quát và cách huấn luyện LLM.
- Nguồn: bài giảng mục 3.4.

### S18 · K5 · POSITIONAL ENCODING
- Thông điệp: Transformer không biết thứ tự token nên cần cộng thông tin vị trí vào embedding.
- Chữ trên slide:
  - Không recurrence, không convolution: không biết thứ tự
  - Cộng positional encoding vào embedding đầu vào
  - Cùng số chiều d_model với embedding
  - Chiều chẵn dùng sin, chiều lẻ dùng cos
  - Chỉ cần hiểu vai trò, không chứng minh
- Hình: HINH-GOC — Vaswani và cộng sự, "Attention Is All You Need" [W40], Hình 1 (kiến trúc mô hình Transformer), URL https://arxiv.org/html/1706.03762; ghi nguồn dưới hình "[W40], Hình 1". Nếu không tải được hình gốc thì để khung `[CHÈN HÌNH: Attention Is All You Need, Hình 1]` và ghi vào nhật ký
- Ghi chú người nói: Positional encoding theo [W40, mục 3.5]: các tần số khác nhau giúp mô hình dễ học attention theo vị trí tương đối. Dùng Hình 1 để chỉ vị trí của attention và chỗ cộng positional encoding trong kiến trúc tổng thể. Residual connection, LayerNorm, Feed-forward trên hình không dạy chi tiết tuần này; bài giảng ghi phần này chưa có nguồn đăng ký.
- Nguồn: [W40, mục 3.5], [W38]

### S19 · K2 · HAI GIAI ĐOẠN HUẤN LUYỆN LLM
- Thông điệp: pre-training học tri thức tổng quát; fine-tuning/alignment định hướng mô hình theo chỉ dẫn.
- Chữ trên slide:
  - Mô tả: LLM hiện đại được huấn luyện qua hai giai đoạn
  - Thẻ 1 (Navy): Pre-training: quy luật ngôn ngữ, tri thức tổng quát
  - Thẻ 2 (Gold): Fine-tuning / Alignment: tuân theo chỉ dẫn, giá trị an toàn
- Hình: không (thẻ chỉ có chữ, bỏ ảnh của thẻ mẫu)
- Ghi chú người nói: Hai giai đoạn theo giáo trình [S01, Chương 2, Module 2.2]; pre-training học trên hàng tỷ văn bản. Cho sinh viên phân biệt mục tiêu và dữ liệu của hai giai đoạn; đây cũng là câu hỏi ôn tập 7.
- Nguồn: [S01, Chương 2, Module 2.2]

### S20 · K5 · VÍ DỤ 4: CHATBOT TIẾNG VIỆT
- Thông điệp: số token thực tế phải đếm bằng tokenizer của mô hình, không ước lượng cảm tính.
- Chữ trên slide:
  - "Tôi muốn chuyển khoản liên ngân hàng"
  - Theo từ: từ ghép làm từ vựng phình to
  - Theo ký tự: câu dài, từng ký tự ít nghĩa
  - Subword: giữ từ phổ biến, tách mảnh thường gặp
  - Đếm bằng tokenizer thật, không ước lượng
- Hình: không
- Ghi chú người nói: Bối cảnh giả lập; thảo luận nhóm 2 phút. Bước 1 và 2 là suy luận áp dụng cho tiếng Việt từ mô tả chung của [W39], tài liệu này không khảo sát tiếng Việt. [W39] liệt kê BPE (Llama, Gemma, Qwen2) và WordPiece (họ BERT) là thuật toán subword đang dùng. Ý chi phí API và độ trễ tăng theo số token chưa có nguồn, để dành cho Tuần 10.
- Nguồn: bài giảng Ví dụ 4; [W39]

### S21 · K5 · NHỮNG HIỂU LẦM THƯỜNG GẶP
- Thông điệp: bốn hiểu lầm về token và embedding.
- Chữ trên slide:
  - Một từ chưa chắc là một token
  - Ba thuật toán subword khác nhau
  - Embedding nhận chỉ số, không nhận số thực
- Hình: BANG — 4 hàng đầu của bảng mục 5, cột Hiểu lầm | Thực tế, chép nguyên văn, bỏ cột "Cách nhận biết (nguồn)", ghi nguồn [W39], [W41] dưới bảng:

  | Hiểu lầm | Thực tế |
  |---|---|
  | Mỗi từ là một token | Tokenization theo từ làm từ vựng rất lớn và sinh `<unk>` với từ mới; subword tách từ hiếm thành các mảnh đã biết |
  | Tách theo ký tự luôn tốt hơn vì không có `<unk>` | Chuỗi dài hơn nhiều và từng ký tự mang ít nghĩa, nên hiệu năng thường kém |
  | BPE, WordPiece và Unigram đều giống nhau | Ba thuật toán khác nhau: BPE gộp cặp phổ biến nhất, WordPiece chọn cặp có điểm thông tin cao, Unigram loại bỏ token ít đóng góp |
  | Embedding là một phép tính trên số thực đầu vào | `nn.Embedding` là bảng tra cứu; đầu vào là chỉ số kiểu `LongTensor` (hoặc `IntTensor`), đầu ra là shape $(*, H)$ |
- Ghi chú người nói: Hai hàng còn lại nói miệng: Transformer cần positional encoding (suy luận từ thiết kế trong [W40, mục 3.5]), và không bỏ được phép chia √d_k [W40, mục 3.2.1].
- Nguồn: [W39], [W41]

### S22 · K5 · TÓM TẮT
- Thông điệp: 5 ý cần nhớ.
- Chữ trên slide:
  - Tách token theo từ, ký tự hoặc subword
  - BPE gộp lặp cặp phổ biến nhất
  - Embedding tra chỉ số thành vector, shape (*, H)
  - Attention: softmax(QKᵀ/√d_k)V
  - Cần positional encoding; pre-training rồi fine-tuning
- Hình: không
- Ghi chú người nói: Theo mục 6 bài giảng. Giao câu hỏi 4 và 8 làm trước buổi thực hành; nhắc đọc phần tự học mục 3.5 (mô hình đóng/mở, cách đọc bảng benchmark).
- Nguồn: [W38], [W39], [W40], [W41], [S01, Chương 2, Module 2.2]

### S23 · K5 · KIỂM TRA NHANH
- Thông điệp: 3 câu hỏi không chấm điểm.
- Chữ trên slide:
  - 1. Ưu, nhược điểm của tách theo từ, ký tự, subword?
  - 2. Vai trò từng ký hiệu; vì sao chia √d_k?
  - 3. Lô (4, 6) qua nn.Embedding(50, 8): shape đầu ra?
- Hình: không
- Ghi chú người nói: Câu 1, 3, 6 mục 7. Câu 3 hỏi thêm lỗi gì xảy ra nếu đưa tensor số thực vào. Đáp án gợi ý ở mục 7 bài giảng, không chiếu lên slide.
- Nguồn: bài giảng mục 7.

### S24 · K3 · THỰC HÀNH
- Thông điệp: chuyển sang buổi TH.
- Chữ trên slide:
  - Tiêu đề: THỰC HÀNH
  - Phụ đề: Quiz 2 và LAB-05
- Hình: không
- Ghi chú người nói: Buổi TH 100 phút, mở đầu bằng Quiz 2 (10 phút) rồi làm LAB-05.
- Nguồn: bài giảng mục 9.

### S25 · K5 · LAB-05: CHẠY VÀ GIẢI THÍCH MÃ
- Thông điệp: chạy mã có sẵn rồi viết hàm nhỏ diễn giải kết quả, đều ở mức Hiểu.
- Chữ trên slide:
  - Quiz 2: 10 phút đầu buổi, làm cá nhân
  - Chạy lab05_san.py có sẵn, Python thuần
  - Bốn nhiệm vụ: token, BPE, cosine, shape embedding
  - Bắt buộc: 7 hàm, 25 test tự động
  - Nhiệm vụ 5 tự viết lại: tuỳ chọn, không tính điểm
- Hình: không
- Ghi chú người nói: Không sửa lab05_san.py, chỉ chạy và đọc; viết hàm trong starter/lab05.py. Không cần PyTorch, GPU hay Internet cho phần bắt buộc. Quiz 2 là minh chứng CLO1 cho A1, không chấm trong bài lab. Không đưa lời giải lên slide.
- Nguồn: lab-05/README.md; bài giảng mục 9

### S26 · K5 · LAB-05: BÁO CÁO VÀ NỘP BÀI
- Thông điệp: nộp lab05.py và bao-cao.md; câu 1 báo cáo làm ngay trên lớp.
- Chữ trên slide:
  - Nộp LAB05-<MaSV>.zip gồm lab05.py, bao-cao.md
  - Báo cáo 4 câu; câu 1 làm trên lớp
  - Không dùng notebook
  - Vector cosine là giả lập, không phải embedding thật
  - Chấm: test 6 điểm, mã 2, báo cáo 2
- Hình: không
- Ghi chú người nói: Câu 1 đếm token câu tiếng Việt và câu tiếng Anh bằng token_counts; câu 2–4 làm ở nhà [W39][W41]. Tự kiểm tra bằng LAB_TARGET=starter python -m pytest tests/test_lab05.py -q, mục tiêu 25/25. Cách nộp và hạn nộp do giảng viên xác nhận (lab ghi cần bổ sung).
- Nguồn: lab-05/README.md

### S27 · K6 · CẢM ƠN
- Thông điệp: kết thúc.
- Chữ trên slide: dùng nguyên slide cảm ơn của mẫu.
- Hình: không
- Ghi chú người nói: Nhắc làm câu hỏi 4 và 8 trước buổi thực hành, và đọc phần tự học mục 3.5.
- Nguồn: không.
