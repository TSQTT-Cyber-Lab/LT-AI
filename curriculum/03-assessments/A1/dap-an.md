# Đáp án, hướng dẫn chấm và quy đổi điểm — A1 Đánh giá quá trình (AI401)

> Dành cho giảng viên, **không** phát cho sinh viên. Mã câu khớp `de-bai.md` và `spec.json`. Mỗi câu quiz 2,0 điểm, chấm đúng/sai (không có điểm thành phần, không trừ điểm câu sai). Phương án nhiễu được dựng từ mục "Lỗi thường gặp" của bài giảng tuần tương ứng; vị trí đáp án đúng đã xáo trộn, không phương án nào là "tất cả đều đúng".

## Phần I. Đáp án quiz

### Bảng đáp án nhanh

| Quiz | Mã đề A (C1–C5) | Mã đề B (C6–C10) |
|---|---|---|
| Q1 | C · A · D · B · C | A · D · B · C · D |
| Q2 | B · D · A · C · D | C · A · D · B · C |
| Q3 | B · C · A · D · B | D · A · C · B · A |
| Q4 | C · A · D · B · C | A · D · B · C · B |
| Q5 | B · A · D · C · B | C · B · A · D · A |

Điểm quiz (thang 10) = 2,0 × số câu đúng.

### Q1 — Quiz 1 (CLO1)
**Q1-C1** (2,0đ; CLO1 · Bloom 2) — **C**. Lập trình truyền thống thực thi quy tắc logic cố định viết sẵn; học máy tự tìm quy luật từ dữ liệu [S01, Module 1.1]. Cải biên từ S01 Chương 1, trắc nghiệm câu 1 (đổi ngữ cảnh sang lọc thư rác, đáp án đổi vị trí). A, B là hai hiểu lầm đã liệt kê ở bài giảng tuần 1 mục 5 (AI không cần ngôn ngữ lập trình; ML cần IoT); D trái với vai trò của Big Data trong ML [S01, Module 1.1].

**Q1-C2** (2,0đ; CLO1 · Bloom 1) — **A**. AI là lĩnh vực bao trùm; ML là nhánh cốt lõi của AI; DL là kỹ thuật nâng cao của ML dùng mạng nơ-ron nhiều lớp [S01, Module 1.1]. B là hiểu lầm "ba thứ ngang hàng" (tuần 1 mục 5); C, D đảo quan hệ bao trùm.

**Q1-C3** (2,0đ; CLO1 · Bloom 2) — **D**. Dữ liệu chưa gán nhãn, mục tiêu là khám phá cấu trúc ẩn: học không giám sát, phân cụm (Clustering) [S01, Module 1.3]. A, B, C đều là thuật toán học có giám sát, cần nhãn [S01, Module 1.3].

**Q1-C4** (2,0đ; CLO1 · Bloom 2) — **B**. Chênh lệch lớn giữa train và test là dấu hiệu overfitting; khắc phục bằng regularization để tăng khả năng tổng quát hoá [S01, Module 1.3], với siêu tham số chọn bằng cross-validation trên tập train; dùng tập test để chọn siêu tham số làm tập test mất tính độc lập [W27, mục 3.1]. D là đúng lỗi đó; A, C chẩn đoán sai hiện tượng.

**Q1-C5** (2,0đ; CLO1 · Bloom 2) — **C**. Recall = TP/(TP+FN) = 4/10 = 0,40: bỏ sót 6/10 mẫu dương; Accuracy = (TP+TN)/100 = 0,93 cao nhờ TN = 89 [W26, mục 3.4.4.2; 3.4.4.9.1]. B gán nghĩa của Recall cho Precision (Precision = TP/(TP+FP) = 4/5); D gán nghĩa của "1 − Precision" cho Recall. Các số đã cho sẵn nên câu đo mức hiểu (Bloom 2), không đo kỹ năng tính (CLO2).

**Q1-C6** (2,0đ; CLO1 · Bloom 2) — **A**. Cùng căn cứ với Q1-C1 [S01, Module 1.1]; ngữ cảnh chấm điểm tín dụng là ứng dụng tài chính – ngân hàng nêu trong giáo trình [S01, Module 1.1]. B nhầm nguồn gốc quy tắc; C nhầm "viết mã" với "lập trình truyền thống"; D nhầm "xử lý dữ liệu" với "học từ dữ liệu".

**Q1-C7** (2,0đ; CLO1 · Bloom 1) — **D**. Big Data cung cấp dữ liệu khổng lồ và đa dạng để huấn luyện; IoT tạo mạng cảm biến thu thập dữ liệu thời gian thực [S01, Module 1.1]. C là phương án nhiễu D của S01 Chương 1 câu 1 (hiểu lầm ML phụ thuộc IoT).

**Q1-C8** (2,0đ; CLO1 · Bloom 2) — **B**. Giảm chiều không dùng nhãn: học không giám sát, PCA [S01, Module 1.3]. Cải biên từ S01 Chương 1, trắc nghiệm câu 3 (thêm tình huống, ghép loại bài toán với thuật toán). D ghép sai Logistic Regression (thuật toán phân loại có giám sát) vào học không giám sát.

**Q1-C9** (2,0đ; CLO1 · Bloom 2) — **C**. Điểm thấp ngay trên tập train, train ≈ test và xa mục tiêu là dấu hiệu underfitting [S01, Module 1.3]. A chỉ nhìn chênh lệch 0,02 mà bỏ qua mức điểm tuyệt đối; D nhầm "train ≈ test" với "đạt".

**Q1-C10** (2,0đ; CLO1 · Bloom 2) — **D**. Recall = 9/10 = 0,90; Precision = 9/18 = 0,50 nên một nửa cảnh báo là nhầm [W26, mục 3.4.4.9.1]. B nhầm Accuracy với Precision; C nhầm Recall với Accuracy.

### Q2 — Quiz 2 (CLO1)
**Q2-C1** (2,0đ; CLO1 · Bloom 2) — **B**. $\text{ReLU}(x) = \max(0, x)$ cho 0 và 2 [W36]; $\sigma(0) = 1/(1 + e^0) = 0{,}5$ [W37]. A, D là lỗi giữ nguyên hoặc lấy trị tuyệt đối của đầu vào âm; C nhầm $e^0 = 0$.

**Q2-C2** (2,0đ; CLO1 · Bloom 2) — **D**. Gradient được cộng dồn qua các lần `backward()`, nên phải xoá trước mỗi lần tính mới [W31][W32]. A nhầm gradient với trọng số; C là hiểu lầm "gradient tự động được xoá" ở chiều ngược lại (bài giảng tuần 4 mục 5).

**Q2-C3** (2,0đ; CLO1 · Bloom 2) — **A**. Loss train giảm trong khi loss kiểm định tăng là dấu hiệu overfitting [S01, Module 1.3]; chọn cấu hình trên tập kiểm định, tập kiểm thử chỉ dùng đánh giá cuối, nếu không tập kiểm thử mất tính độc lập [W27, mục 3.1]. C là đúng lỗi dùng tập kiểm thử để chọn epoch (tuần 4 mục 5).

**Q2-C4** (2,0đ; CLO1 · Bloom 2) — **C**. Tách theo từ làm từ vựng rất lớn và sinh `<unk>` khi gặp từ mới; subword tách từ hiếm thành các mảnh đã biết [W39, mục Word-level]. D mô tả tách theo ký tự; A, B sai bản chất.

**Q2-C5** (2,0đ; CLO1 · Bloom 2) — **D**. Self-attention tính mức liên quan giữa mọi từ trong văn bản đồng thời, thay cho xử lý tuần tự, nên nắm được ngữ cảnh dài [S01, Chương 2, Module 2.2]. A mô tả CNN; C mô tả RNN/LSTM (trạng thái nhớ ẩn) [S01, Chương 2, Module 2.1].

**Q2-C6** (2,0đ; CLO1 · Bloom 2) — **C**. Nút perceptron gồm đầu vào, trọng số, bias và hàm kích hoạt; bias là hệ số chặn cộng vào $w^Tx$ [S01, Chương 2, Module 2.1][W28]. A nhầm với learning rate $\eta$ [W28, mục 1.5.8.1].

**Q2-C7** (2,0đ; CLO1 · Bloom 2) — **A**. Thứ tự trong vòng lặp huấn luyện của tài liệu PyTorch: dự đoán, tính loss, `backward()`, `step()`, `zero_grad()` [W32]. B, C cập nhật trước khi có gradient; D gọi `backward()` khi chưa có loss.

**Q2-C8** (2,0đ; CLO1 · Bloom 2) — **D**. Cả hai loss cao và không giảm: mô hình chưa học được quy luật, tức underfitting [S01, Module 1.3]. A chẩn đoán ngược; C nhầm "hai loss bằng nhau" với "tối ưu".

**Q2-C9** (2,0đ; CLO1 · Bloom 2) — **B**. Tách theo ký tự cho chuỗi dài hơn nhiều, mỗi ký tự mang ít nghĩa nên hiệu năng thường kém [W39, mục Character-level]. A, D là nhược điểm của tách theo từ.

**Q2-C10** (2,0đ; CLO1 · Bloom 2) — **C**. `nn.Embedding` là bảng tra cứu; đầu ra có shape $(*, H)$ với $H$ = `embedding_dim` [W41], nên $(8, 12) \to (8, 12, 16)$. B nhầm $H$ với số mục của bảng; A, D làm mất một chiều của lô.

### Q3 — Quiz 3 (CLO3)
**Q3-C1** (2,0đ; CLO3 · Bloom 3) — **B**. Prompt chuẩn gồm Mục tiêu, Ngữ cảnh & Vai trò, Dữ liệu đầu vào, Định dạng đầu ra; ưu tiên câu khẳng định thay vì phủ định [S01, Chương 2, Module 2.3]; tài liệu Gemini cũng khuyên nêu rõ định dạng đầu ra [W45]. A, D giữ ràng buộc phủ định; C thiếu dữ liệu và định dạng.

**Q3-C2** (2,0đ; CLO3 · Bloom 3) — **C**. `json.loads` chỉ nhận chuỗi là một văn bản JSON hợp lệ; chuỗi bắt đầu bằng chữ "Đây" làm lỗi ở dòng 1, cột 1, nên dừng ở tầng cú pháp [W51]. A là hiểu lầm "có JSON bên trong là được"; B, D không xét được vì chưa qua tầng 1.

**Q3-C3** (2,0đ; CLO3 · Bloom 2) — **A**. Temperature cao làm phẳng phân phối xác suất, đầu ra đa dạng hơn nhưng dễ sai lệch hơn [S01, Chương 3, Module 3.1]. Cải biên từ S01 Chương 3, trắc nghiệm câu 2 (đổi giá trị, đáp án đổi vị trí). B mô tả chiều giảm temperature.

**Q3-C4** (2,0đ; CLO3 · Bloom 3) — **D**. Top-p giữ nhóm token nhỏ nhất có tổng xác suất tích luỹ đạt ngưỡng $p$ [S01, Chương 3, Module 3.1]: tích luỹ 0,50 < 0,7; 0,75 ≥ 0,7 nên giữ 2 token, chuẩn hoá lại 0,50/0,75 = 0,6667 và 0,25/0,75 = 0,3333 [W58]. B giữ 3 token (dừng khi vượt 0,85 hoặc 0,9); C quên chuẩn hoá lại.

**Q3-C5** (2,0đ; CLO3 · Bloom 2) — **B**. Temperature chỉ có tác dụng khi `do_sample=True`; với cấu hình mặc định của thư viện, `generate()` vẫn là Greedy [W55][W54]. C nhầm vì `num_beams=1` cùng `do_sample=False` chính là Greedy [W54].

**Q3-C6** (2,0đ; CLO3 · Bloom 3) — **D**. Prompt thiếu thành phần Định dạng đầu ra; muốn chương trình đọc tự động cần định dạng có cấu trúc như JSON với khoá cụ thể [S01, Chương 2, Module 2.3][W45]. A là ràng buộc phủ định; C là lỗi few-shot cùng một nhãn, làm mô hình lặp nhãn của ví dụ [W45].

**Q3-C7** (2,0đ; CLO3 · Bloom 3) — **A**. Structured output bảo đảm JSON đúng cú pháp và khớp schema, không bảo đảm giá trị đúng nghĩa nghiệp vụ [W43]; Pydantic chỉ kiểm điều được khai báo (`int`, không có khoảng) [W52], nên giá trị 9 bị chặn ở tầng quy tắc nghiệp vụ. D là hiểu lầm "đã bật structured output thì không cần kiểm tra" (bài giảng tuần 6 mục 5).

**Q3-C8** (2,0đ; CLO3 · Bloom 2) — **C**. Greedy luôn chọn token có xác suất cao nhất [S01, Chương 3, Module 3.1]; trong `generate()`, `do_sample=False` với `num_beams=1` là Greedy [W54]. B là Beam Search; A, D là sampling.

**Q3-C9** (2,0đ; CLO3 · Bloom 3) — **B**. Top-k = 3 giữ [0,40; 0,30; 0,20], chuẩn hoá lại thành [0,4444; 0,3333; 0,2222]; top-p chạy sau top-k trên phân phối đã chuẩn hoá: tích luỹ 0,4444; 0,7778 ≥ 0,75 nên giữ 2 token, chuẩn hoá lại 0,40/0,70 = 0,5714 và 0,30/0,70 = 0,4286 [W58][W63]. A là kết quả khi tính tổng tích luỹ trên phân phối đầy đủ (0,40; 0,70; 0,90), đúng hiểu lầm ở bài giảng tuần 7 mục 5; C quên chuẩn hoá.

**Q3-C10** (2,0đ; CLO3 · Bloom 2) — **A**. Mô hình decoder-only phải đệm trái khi chạy theo lô; đệm phải làm hàng ngắn sinh tiếp sau token đệm [W55]. B là đúng lỗi gây ra hiện tượng.

### Q4 — Quiz 4 (CLO4)
**Q4-C1** (2,0đ; CLO4 · Bloom 2) — **C**. LoRA đóng băng trọng số gốc, chỉ huấn luyện cặp ma trận phân rã hạng thấp [S01, Chương 3, Module 3.2]; sau khi gộp $W = W_0 + BA$, suy luận không thêm độ trễ so với mô hình gốc [W65, mục 4.1]. A là hiểu lầm ở bài giảng tuần 9 mục 5; D nhầm LoRA với QLoRA.

**Q4-C2** (2,0đ; CLO4 · Bloom 3) — **A**. Hệ số thực là `lora_alpha/r`: 32/8 = 4, 32/16 = 2 [W68]; đổi đồng thời hạng và độ lớn cập nhật nên không tách được tác động riêng của `r` (bài giảng tuần 9, câu hỏi ôn tập 4). C là hiểu lầm "đổi `r` không ảnh hưởng `lora_alpha`"; D đảo phân số.

**Q4-C3** (2,0đ; CLO4 · Bloom 2) — **D**. LLM cục bộ bị giới hạn bởi cấu hình phần cứng RAM/VRAM/GPU [S01, Chương 3, Module 3.2]. Cải biên từ S01 Chương 3, trắc nghiệm câu 4 (đáp án đổi vị trí). A, B là đặc điểm của API thương mại, không phải của LLM cục bộ.

**Q4-C4** (2,0đ; CLO4 · Bloom 4) — **B**. Tri thức của LLM chủ yếu học ở pre-training; fine-tune với ít dữ liệu chủ yếu dạy cách trả lời [W74], nên tri thức thay đổi hằng tuần hợp với RAG còn mẫu trả lời cố định là hành vi ổn định; adapter LoRA không thêm độ trễ suy luận [W65, mục 4.1]; cân bằng hiệu năng – chi phí – độ phức tạp [S01, Chương 3, Module 3.2]. A là hiểu lầm "fine-tune là cách tốt nhất để mô hình biết tài liệu mới" (tuần 9 mục 5) và tốn chi phí huấn luyện lại hằng tuần.

**Q4-C5** (2,0đ; CLO4 · Bloom 4) — **C**. Chi phí API = 120/2.000 = 0,06 USD/tháng cho mỗi yêu cầu/ngày; hoà vốn khi 0,06·n = 300, tức n = 5.000 yêu cầu/ngày, trong năng lực 8.000 của máy cục bộ. Số liệu là giả định của đề; khung so sánh chi phí theo tải dựa trên bài toán cân bằng hiệu năng – chi phí [S01, Chương 3, Module 3.2]. A là hiểu lầm "chạy cục bộ luôn rẻ hơn API" (tuần 10 mục 5); D chia sai (300/120 × 1.000).

**Q4-C6** (2,0đ; CLO4 · Bloom 2) — **A**. QLoRA kết hợp lượng tử hoá mô hình gốc xuống 4-bit với LoRA, cho phép fine-tune mô hình hàng tỷ tham số trên GPU tiêu chuẩn [S01, Chương 3, Module 3.2][W66]. Cải biên từ S01 Chương 3, trắc nghiệm câu 3 (đáp án đổi vị trí).

**Q4-C7** (2,0đ; CLO4 · Bloom 3) — **D**. BF16: $7 \times 10^9 \times 2 = 14$ GB; 4-bit cộng hằng số lượng tử hoá: $7 \times 10^9 \times 4{,}5 / 8 = 3{,}9375$ GB [W66, mục 3] (cùng cách tính như bài giảng tuần 9, câu hỏi ôn tập 5). B bỏ qua hằng số lượng tử hoá (lỗi "4-bit đúng bằng $N \times 0{,}5$ byte" ở tuần 9 mục 5); A tính BF16 là 1 byte/tham số.

**Q4-C8** (2,0đ; CLO4 · Bloom 2) — **B**. KV cache tăng tuyến tính theo số token ngữ cảnh [W96]; 16.384/4.096 = 4. A là hiểu lầm "đủ RAM cho tệp GGUF là chạy được" (tuần 10 mục 5).

**Q4-C9** (2,0đ; CLO4 · Bloom 4) — **C**. Bảo mật dữ liệu nội bộ là lý do doanh nghiệp cân nhắc mô hình chuyên biệt triển khai nội bộ [S01, Chương 3, Module 3.2; Câu hỏi tự luận 2]; LM Studio chạy hoàn toàn ngoại tuyến khi đã có tệp mô hình [W84]. Ràng buộc cứng được kiểm trước điểm có trọng số (bài giảng tuần 10, Ví dụ 6). A sai vì gói trả phí vẫn gửi dữ liệu ra máy chủ bên ngoài; D bỏ qua ràng buộc cứng.

**Q4-C10** (2,0đ; CLO4 · Bloom 4) — **B**. Tải 8.000 vượt năng lực 6.000 của một máy, cần ⌈8.000/6.000⌉ = 2 máy, 700 USD/tháng > 400 USD/tháng của API. Số liệu là giả định của đề; khung phân tích dựa trên [S01, Chương 3, Module 3.2]. A chỉ so chi phí một máy, bỏ qua năng lực; C nhầm độ dài ngữ cảnh với năng lực phục vụ (tăng ngữ cảnh còn làm tăng KV cache [W96]).

### Q5 — Quiz 5 (CLO5; câu 5 của mỗi mã đề thuộc CLO6)
**Q5-C1** (2,0đ; CLO5 · Bloom 3) — **B**. Hit@3: các câu có hạng ≤ 3 là hạng 2, 1, 1 → 3/5 = 0,6. MRR = (1/2 + 1 + 1/4 + 0 + 1)/5 = 2,75/5 = 0,55; câu không có đoạn đúng được 0 theo định nghĩa TREC [W117]. D chia cho 4 (bỏ câu không có đoạn đúng): 2,75/4 = 0,6875; A tính Hit@5 thay Hit@3.

**Q5-C2** (2,0đ; CLO5 · Bloom 5) — **A**. Nội suy tuyến tính như `quantile` của pandas: $h = (n-1)q = 9 \times 0{,}95 = 8{,}55$, $p95 = 1{,}4 + 0{,}55 \times (5{,}2 - 1{,}4) = 3{,}49$ giây [W23]; trung bình 15,0/10 = 1,5 giây. Giáo trình yêu cầu giám sát độ trễ [S01, Chương 4, Module 4.3]; trung bình che lần chậm bất thường (bài giảng tuần 12 mục 5). B, C lấy sai đại lượng của mục tiêu; D không nội suy.

**Q5-C3** (2,0đ; CLO5 · Bloom 5) — **D**. Kappa trên 0,8 thường coi là đồng thuận tốt [W26]; ở đây $p_o = 17/20 = 0{,}85$, $p_e = 0{,}8 \times 0{,}95 + 0{,}2 \times 0{,}05 = 0{,}77$, $\kappa = (0{,}85 - 0{,}77)/0{,}23 \approx 0{,}35$. Judge cho "đạt" 3 trong 4 câu giảng viên chấm không đạt nên dễ dãi; LLM judge có thiên lệch, phải kiểm độ đồng thuận với người chấm trước khi tin [W114, mục 3.3]. A so con số 80% của bài báo (đo so sánh cặp) với chấm nhị phân, đúng cảnh báo ở bài giảng tuần 12 Ví dụ 5; C bỏ bước kiểm judge.

**Q5-C4** (2,0đ; CLO5 · Bloom 4) — **C**. Định nghĩa bốn chế độ: strict cùng tool cùng thứ tự; unordered cùng tool, thứ tự tuỳ ý; subset không gọi tool ngoài tham chiếu; superset gọi ít nhất các tool tham chiếu [W127]. Quỹ đạo đảo thứ tự nên chỉ strict trượt; quy trình bắt buộc "tra cứu trước, tạo phiếu sau" cần strict (bài giảng tuần 13 mục 3.8). A chọn sai chế độ cho nghiệp vụ.

**Q5-C5** (2,0đ; CLO6 · Bloom 2) — **B**. Với Function Calling, mô hình trả tên hàm, đối số và `id`; ứng dụng thực thi rồi gửi kết quả kèm đúng `id` [W120]. A là hiểu lầm "mô hình tự chạy hàm" (tuần 13 mục 5).

**Q5-C6** (2,0đ; CLO5 · Bloom 3) — **C**. Hit@3: hạng 1, 3, 2, 1 → 4/6 = 0,6667. MRR = (1 + 0 + 1/3 + 1/2 + 1/5 + 1)/6 = 3,0333/6 = 0,5056 [W117]. B chia cho 5 (bỏ câu không có đoạn đúng); A tính Hit@5.

**Q5-C7** (2,0đ; CLO5 · Bloom 5) — **B**. $h = 11 \times 0{,}95 = 10{,}45$; $p95 = 1{,}2 + 0{,}45 \times (1{,}6 - 1{,}2) = 1{,}38$ giây ≤ 1,5 [W23]; trung bình 11,3/12 ≈ 0,94 giây. A, C dùng giá trị lớn nhất thay cho p95; D đúng kết luận nhưng sai lý do (trung bình không phải đại lượng của mục tiêu), nên không được điểm.

**Q5-C8** (2,0đ; CLO5 · Bloom 5) — **A**. Biện pháp giảm thiên lệch vị trí: gọi judge hai lần đổi chỗ và chỉ tính thắng khi nhất quán; thêm ví dụ few-shot [W114, mục 3.4]; kiểm độ đồng thuận với người chấm [W26]. C là thiên lệch độ dài, D có nguy cơ thiên lệch tự đề cao [W114, mục 3.3].

**Q5-C9** (2,0đ; CLO5 · Bloom 4) — **D**. Quỹ đạo có thêm `tao_phieu` nên strict, unordered trượt; subset trượt vì gọi tool ngoài tham chiếu; superset đạt [W127]. Agent tự tạo phiếu khi khách chỉ hỏi trạng thái vi phạm nguyên tắc xác nhận trước hành động ghi, nên cần evaluator riêng cho hành động ghi (bài giảng tuần 13, Ví dụ 4) [W120][W121]. B nhầm định nghĩa subset với superset.

**Q5-C10** (2,0đ; CLO6 · Bloom 2) — **A**. MCP chuẩn hoá cách cung cấp tool cho ứng dụng; mô hình vẫn gọi tool qua cơ chế gọi hàm của nhà cung cấp [W10][W121]. B là hiểu lầm "MCP thay thế Function Calling" (tuần 13 mục 5).

## Phần II. Quy đổi điểm A1

### 1. Công thức
Theo đề cương mục 7.1 và 7.3: chuyên cần 2%, bài thực hành 12%, quiz 6% của điểm học phần, cộng lại 20% là A1. Quy về thang 10 của A1 (chia cho 20):

$$
A1 = 0{,}1 \cdot CC + 0{,}6 \cdot \bar{L} + 0{,}3 \cdot \bar{Q}
$$

Trong đó $CC$ là điểm chuyên cần, $\bar{L}$ là trung bình điểm các lab, $\bar{Q}$ là trung bình điểm 5 quiz, cả ba trên thang 10. Đóng góp của A1 vào điểm học phần là $A1 \times 20\%$.

| Mã trong `spec.json` | Thành phần | Số điểm trên thang 10 của A1 | Phần của điểm học phần |
|---|---|---|---|
| CC | Chuyên cần | 1,0 | 2% |
| L01, L02, L03, L04, L05, L06, L07, L09, L10, L11, L12, L13, L14 | 13 lab, mỗi lab 6/13 ≈ 0,4615 | 6,0 | 12% (mỗi lab ≈ 0,923%) |
| Q1, Q2, Q3, Q4, Q5 | 5 quiz, mỗi quiz 0,6 | 3,0 | 6% (mỗi quiz 1,2%) |

### 2. Bài thực hành ($\bar{L}$)
- Mỗi lab chấm 10 điểm theo rubric trong README của lab: A test tự động 6,0; B chất lượng mã 2,0; C báo cáo 2,0; làm tròn đến 0,5 (đề cương mục 7.3; xem `rubric.md` mục 2).
- $\bar{L} = \frac{1}{n}\sum_i L_i$, với $n$ là số lab giảng viên công bố tính điểm (mặc định 13: tuần 1–7 và 9–14; tuần 8 là A2, tuần 15 là bảo vệ A3, không có lab). Lab đã giao mà không nộp được 0 và vẫn tính vào mẫu số.
- Bốn lab tuần 1, 3, 4, 5 (L01, L03, L04, L05) đang chờ giảng viên quyết định nội dung và thang điểm (backlog: LAB-01, LAB-03, LAB-04 `blocked`, LAB-05 `needs_revision`). Nếu lab nào không được giao trong học kỳ, $n$ giảm tương ứng (đề xuất, xem câu hỏi 2 trong `README.md`).
- Nộp trễ: [Cần bổ sung tài liệu: mức trừ điểm nộp trễ "công bố ở buổi đầu" theo đề cương mục 9]. Trừ vào điểm lab trước khi lấy trung bình.

### 3. Quiz ($\bar{Q}$)
- Mỗi quiz 10 điểm = 2,0 × số câu đúng; $\bar{Q} = (Q_1 + Q_2 + Q_3 + Q_4 + Q_5)/5$.
- Vắng quiz không phép: 0 điểm. Vắng có phép: [Cần bổ sung tài liệu: quy định làm bù hoặc miễn quiz của trường/học phần]. Bộ đề có sẵn mã đề B tương đương để làm bù nếu giảng viên cho phép.

### 4. Chuyên cần ($CC$)
Đề cương chỉ ghi "tham gia và nộp lab đúng hạn" và chưa có quy định của trường [Cần bổ sung tài liệu: quy định chuyên cần của trường]. Công thức **đề xuất** (chờ giảng viên duyệt, `rubric.md` mục 3):

$$
CC = 5 \cdot \frac{\text{số buổi có mặt}}{30} + 5 \cdot \frac{\text{số lab nộp đúng hạn}}{n}
$$

(30 buổi = 15 tuần × 2 buổi LT, TH; $n$ như ở mục 2.)

### 5. Ví dụ tính (số liệu minh hoạ)
Sinh viên có mặt 28/30 buổi, nộp đúng hạn 12/13 lab; điểm 13 lab: 8,0; 9,0; 7,5; 8,5; 7,0; 9,5; 8,0; 6,5; 7,5; 8,0; 8,5; 7,0; 9,0; điểm 5 quiz: 8; 6; 10; 8; 6.
- $CC = 5 \times 28/30 + 5 \times 12/13 = 4{,}667 + 4{,}615 = 9{,}28$
- $\bar{L} = 104{,}0/13 = 8{,}00$; $\bar{Q} = 38/5 = 7{,}60$
- $A1 = 0{,}1 \times 9{,}28 + 0{,}6 \times 8{,}00 + 0{,}3 \times 7{,}60 = 0{,}928 + 4{,}800 + 2{,}280 = 8{,}008 \approx 8{,}01$
- Đóng góp vào điểm học phần: $8{,}008 \times 20\% \approx 1{,}60$ điểm (trên thang 10 của học phần).

Nếu sinh viên này không nộp lab tuần 9 (L09 = 0): $\bar{L} = 97{,}5/13 = 7{,}50$, $A1 = 0{,}928 + 4{,}50 + 2{,}28 = 7{,}708 \approx 7{,}71$. Cách làm tròn A1 và điểm học phần theo quy chế của trường [Cần bổ sung tài liệu: quy chế làm tròn điểm thành phần]; trong khi chờ, giữ 2 chữ số thập phân.

## Phần III. Hướng dẫn chấm bài thực hành
Chấm theo bảng tiêu chí trong `curriculum/02-labs/lab-XX/README.md` mục 6 và đáp án tham khảo trong `solution/` của từng lab (không phát cho sinh viên). Quy tắc chung, ngưỡng số test của tiêu chí A cho từng lab và cách xử lý các trường hợp đặc biệt (bài làm theo cặp ở L06, khai báo dùng AI, nghi sao chép) ở `rubric.md`.
