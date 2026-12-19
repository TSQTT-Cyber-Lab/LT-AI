# Đáp án, hướng dẫn chấm và quy đổi điểm — A1 Đánh giá quá trình (AI401)

> Dành cho giảng viên, **không** phát cho sinh viên. Mã câu khớp `de-bai.md` và `spec.json`. Mỗi câu quiz 2,0 điểm, chấm đúng/sai (không có điểm thành phần, không trừ điểm câu sai). Phương án nhiễu được dựng từ mục "Lỗi thường gặp" của bài giảng tuần tương ứng và viết song song với phương án đúng; vị trí đáp án đúng đã xáo trộn, không phương án nào là "tất cả đều đúng".

## Phần I. Đáp án quiz

### Bảng đáp án nhanh

| Quiz | Mã đề A (C1–C5) | Mã đề B (C6–C10) |
|---|---|---|
| Q1 | B · D · A · C · A | C · B · D · A · B |
| Q2 | C · A · D · B · C | D · B · A · C · A |
| Q3 | D · B · A · C · D | B · C · D · A · B |
| Q4 | A · D · B · C · A | C · A · D · D · B |
| Q5 | C · B · A · D · C | D · C · C · A · B |

Điểm quiz (thang 10) = 2,0 × số câu đúng. Phân bố vị trí đáp án đúng trên 50 câu: A 13, B 12, C 13, D 12; trong mỗi mã đề không vị trí nào xuất hiện quá 2 lần.

**Kiểm soát lộ đáp án qua độ dài (lượt sửa 2).** Phương án nhiễu được viết song song với phương án đúng ("kết luận + lý do", lý do sai lấy từ mục "Lỗi thường gặp"). Đếm tự động trên số ký tự sinh viên nhìn thấy: phương án đúng dài nhất ở 13/50 câu (26%; 1 câu bốn phương án dài bằng nhau); phương án đúng dài nhất cũng chỉ dài hơn phương án dài thứ hai tối đa 1,07 lần; không câu nào có phương án đúng dài quá 1,3 lần phương án ngắn nhất. Xếp hạng độ dài của phương án đúng trong câu (1 = dài nhất): hạng 1: 14 câu, hạng 2: 13, hạng 3: 14, hạng 4: 9, nên chọn theo độ dài (dài nhất hay dài thứ hai) không hơn đoán ngẫu nhiên.

**Quan hệ với trắc nghiệm S01.** Không câu nào chép hoặc gần nguyên văn 16 câu trắc nghiệm của S01 (giáo trình có sẵn khoá đáp án). Các câu dưới đây chỉ dùng **kiến thức** của S01 (ghi nguồn [S01, Module …]); câu dẫn, tình huống và phương án đều mới. Độ tương đồng chuỗi (difflib) giữa mỗi câu và câu S01 gần nhất cao nhất 0,30 (trước khi sửa: 0,60).

### Q1 — Quiz 1 (CLO1)
**Q1-C1** (2,0đ; CLO1 · Bloom 2) — **B**. Lập trình truyền thống thực thi quy tắc logic cố định viết sẵn; học máy tự tìm quy luật từ dữ liệu [S01, Module 1.1], nên học lại được khi có dữ liệu mới. Câu mới (tình huống luật từ khoá bị qua mặt). A gán khác biệt cho tốc độ; C là hiểu lầm "mô hình học máy không sai"; D nhầm "viết từ kinh nghiệm" với "học từ dữ liệu".

**Q1-C2** (2,0đ; CLO1 · Bloom 1) — **D**. AI là lĩnh vực bao trùm; ML là nhánh cốt lõi của AI; DL là kỹ thuật nâng cao của ML dùng mạng nơ-ron nhiều lớp [S01, Module 1.1]. A là hiểu lầm "ba thứ ngang hàng" (bài giảng tuần 1 mục 5); B, C đảo quan hệ bao trùm.

**Q1-C3** (2,0đ; CLO1 · Bloom 2) — **A**. Dữ liệu chưa gán nhãn, mục tiêu là khám phá nhóm ẩn: học không giám sát, phân cụm (Clustering) [S01, Module 1.3]. B, C là bài toán có giám sát, cần nhãn; D cũng không giám sát nhưng giảm chiều không tạo ra nhóm [S01, Module 1.3].

**Q1-C4** (2,0đ; CLO1 · Bloom 2) — **C**. Chênh lệch lớn giữa train và test là dấu hiệu overfitting; khắc phục bằng regularization để tăng khả năng tổng quát hoá [S01, Module 1.3]; siêu tham số chọn bằng cross-validation, không chọn theo tập test, nếu không tập test mất tính độc lập [W27, mục 3.1]. D là đúng lỗi chọn theo tập test; A, B chẩn đoán sai hiện tượng.

**Q1-C5** (2,0đ; CLO1 · Bloom 2) — **A**. Recall = TP/(TP+FN) = 4/10 = 0,40: bỏ sót 6/10 mẫu dương; Accuracy = (TP+TN)/100 = 0,93 cao nhờ TN = 89 [W26, mục 3.4.4.2; 3.4.4.9.1]. B gán nghĩa của Recall cho Precision (Precision = 4/5); C gán nghĩa của "1 − Precision" cho Recall; D lấy Accuracy làm căn cứ trên dữ liệu mất cân bằng. Các số đã cho sẵn nên câu đo mức hiểu (Bloom 2), không đo kỹ năng tính (CLO2).

**Q1-C6** (2,0đ; CLO1 · Bloom 2) — **C**. Cùng căn cứ với Q1-C1 [S01, Module 1.1]; chấm điểm tín dụng là ứng dụng tài chính – ngân hàng nêu trong giáo trình [S01, Module 1.1]. A nhầm nguồn gốc quy tắc; B nhầm "viết mã" với "lập trình truyền thống"; D nhầm "xử lý dữ liệu" với "học từ dữ liệu".

**Q1-C7** (2,0đ; CLO1 · Bloom 1) — **B**. Big Data cung cấp dữ liệu khổng lồ và đa dạng để huấn luyện; IoT tạo mạng cảm biến thu thập dữ liệu thời gian thực [S01, Module 1.1]. A, C, D gán sai bản chất (đồng nhất Big Data với DL hoặc phần cứng; coi IoT là thuật toán, thư viện hay công cụ hiển thị).

**Q1-C8** (2,0đ; CLO1 · Bloom 2) — **D**. Giảm chiều không dùng nhãn: học không giám sát, PCA [S01, Module 1.3]. B cũng không giám sát nhưng phân cụm cho ra nhãn nhóm, không cho toạ độ 2 chiều để vẽ; A, C là thuật toán có giám sát, cần nhãn [S01, Module 1.3]. Câu mới (ghép nhiệm vụ với loại bài toán và kỹ thuật), không dùng bộ phương án của S01 Chương 1 câu 3.

**Q1-C9** (2,0đ; CLO1 · Bloom 2) — **A**. Điểm thấp ngay trên tập train, train ≈ test và xa mục tiêu là dấu hiệu underfitting [S01, Module 1.3]. B chỉ nhìn chênh lệch 0,02 mà bỏ qua mức điểm tuyệt đối; D nhầm "train ≈ test" với "đạt"; C không có căn cứ (hai điểm gần nhau không phải dấu hiệu rò rỉ).

**Q1-C10** (2,0đ; CLO1 · Bloom 2) — **B**. Recall = 9/10 = 0,90; Precision = 9/18 = 0,50 nên một nửa cảnh báo là nhầm [W26, mục 3.4.4.9.1]. A suy sai "bỏ sót" từ Precision; C nhầm Accuracy với Precision; D nhầm Recall với Accuracy.

### Q2 — Quiz 2 (CLO1)
**Q2-C1** (2,0đ; CLO1 · Bloom 2) — **C**. $\text{ReLU}(x) = \max(0, x)$ cho 0 và 2 [W36]; $\sigma(0) = 1/(1 + e^0) = 0{,}5$ [W37]. A lấy trị tuyệt đối, B giữ nguyên đầu vào âm; D nhầm $e^0 = 0$.

**Q2-C2** (2,0đ; CLO1 · Bloom 2) — **A**. Gradient được cộng dồn qua các lần `backward()`, nên phải xoá trước mỗi lần tính mới [W31][W32]. B nhầm gradient với trọng số; C là hiểu lầm ở chiều ngược lại (bài giảng tuần 4 mục 5); D nhầm với bộ điều chỉnh learning rate.

**Q2-C3** (2,0đ; CLO1 · Bloom 2) — **D**. Loss train giảm trong khi loss kiểm định tăng là dấu hiệu overfitting [S01, Module 1.3]; chọn cấu hình trên tập kiểm định, tập kiểm thử chỉ dùng đánh giá cuối, nếu không tập kiểm thử mất tính độc lập [W27, mục 3.1]. B là đúng lỗi dùng tập kiểm thử để chọn epoch (tuần 4 mục 5); A, C chẩn đoán sai.

**Q2-C4** (2,0đ; CLO1 · Bloom 2) — **B**. Tách theo từ làm từ vựng rất lớn và sinh `<unk>` khi gặp từ mới; subword tách từ hiếm thành các mảnh đã biết [W39, mục Word-level]. C mô tả tách theo ký tự; A, D sai bản chất.

**Q2-C5** (2,0đ; CLO1 · Bloom 2) — **C**. Self-attention tính mức liên quan giữa mọi từ trong văn bản đồng thời, thay cho xử lý tuần tự, nên nắm được ngữ cảnh dài [S01, Chương 2, Module 2.2]. A mô tả CNN; D mô tả RNN/LSTM (trạng thái nhớ ẩn) [S01, Chương 2, Module 2.1]; B mô tả mô hình chỉ nhìn một bước.

**Q2-C6** (2,0đ; CLO1 · Bloom 2) — **D**. Nút perceptron gồm đầu vào, trọng số, bias và hàm kích hoạt; bias là hệ số chặn cộng vào $w^Tx$ [S01, Chương 2, Module 2.1][W28]. A nhầm với learning rate $\eta$ [W28, mục 1.5.8.1]; B nhầm với hàm kích hoạt; C nhầm với số nơ-ron.

**Q2-C7** (2,0đ; CLO1 · Bloom 2) — **B**. Thứ tự trong vòng lặp huấn luyện của tài liệu PyTorch: dự đoán, tính loss, `backward()`, `step()`, `zero_grad()` [W32]. A, C cập nhật trước khi có gradient; D gọi `backward()` khi chưa có loss. (Bốn phương án có cùng độ dài.)

**Q2-C8** (2,0đ; CLO1 · Bloom 2) — **A**. Cả hai loss cao và không giảm: mô hình chưa học được quy luật, tức underfitting [S01, Module 1.3]. B chẩn đoán ngược; C, D nhầm "hai loss bằng nhau" với rò rỉ hoặc tối ưu.

**Q2-C9** (2,0đ; CLO1 · Bloom 2) — **C**. Tách theo ký tự cho chuỗi dài hơn nhiều, mỗi ký tự mang ít nghĩa nên hiệu năng thường kém [W39, mục Character-level]. A, D là nhược điểm của tách theo từ; B sai sự thật.

**Q2-C10** (2,0đ; CLO1 · Bloom 2) — **A**. Self-attention xử lý mọi từ đồng thời thay cho xử lý tuần tự [S01, Chương 2, Module 2.2], nên không phải chờ trạng thái ẩn của bước trước như RNN [S01, Chương 2, Module 2.1]. B sai (Transformer vẫn giữ thông tin thứ tự); C mô tả CNN; D gán nguyên nhân cho số tham số. Câu này thay câu shape `nn.Embedding` của lượt 1 để cặp C5/C10 cùng chủ đề "self-attention so với RNN".

### Q3 — Quiz 3 (CLO3)
**Q3-C1** (2,0đ; CLO3 · Bloom 3) — **D**. Prompt chuẩn gồm Mục tiêu, Ngữ cảnh & Vai trò, Dữ liệu đầu vào, Định dạng đầu ra; ưu tiên câu khẳng định thay vì phủ định [S01, Chương 2, Module 2.3]; tài liệu Gemini cũng khuyên nêu rõ định dạng đầu ra [W45]. A, B giữ ràng buộc phủ định và thiếu định dạng đầu ra; C thiếu dữ liệu đầu vào, định dạng mơ hồ.

**Q3-C2** (2,0đ; CLO3 · Bloom 3) — **B**. `json.loads` chỉ nhận chuỗi là một văn bản JSON hợp lệ; chuỗi bắt đầu bằng chữ "Đây" làm lỗi "Expecting value: line 1 column 1 (char 0)", nên dừng ở tầng cú pháp [W51]. A là hiểu lầm "có JSON bên trong là được"; C, D không xét được vì chưa qua tầng 1.

**Q3-C3** (2,0đ; CLO3 · Bloom 2) — **A**. $T < 1$ dồn xác suất về token có xác suất cao (phân phối nhọn, đầu ra ổn định); $T > 1$ làm phẳng phân phối, đầu ra đa dạng hơn nhưng dễ sai lệch hơn [S01, Chương 3, Module 3.1][W59, mục 3.3]; tài liệu Hugging Face gợi ý giá trị cao cho tác vụ sáng tạo, thấp cho tác vụ cần chính xác [W55]. B đảo chiều tác dụng; C, D gán cho temperature tác dụng không có. Câu mới (tình huống chọn temperature cho hai tác vụ), thay câu cải biên S01 Chương 3 câu 2 của lượt 1.

**Q3-C4** (2,0đ; CLO3 · Bloom 3) — **C**. Top-p giữ nhóm token nhỏ nhất có tổng xác suất tích luỹ đạt ngưỡng $p$ [S01, Chương 3, Module 3.1]: tích luỹ 0,50 < 0,7; 0,75 ≥ 0,7 nên giữ 2 token, chuẩn hoá lại 0,50/0,75 = 0,6667 và 0,25/0,75 = 0,3333 [W58]. B giữ 3 token (dừng khi vượt 0,85); D quên chuẩn hoá lại; A nhầm với Greedy.

**Q3-C5** (2,0đ; CLO3 · Bloom 2) — **D**. Hiện tượng: năm lần chạy cùng đầu vào cho văn bản giống hệt. Temperature chỉ có tác dụng khi `do_sample=True`; với cấu hình mặc định của thư viện, `generate()` vẫn là Greedy nên tất định [W55][W54]. B sai vì mặc định đã là `num_beams=1`, và `num_beams=1` cùng `do_sample=False` chính là Greedy [W54]; A, C sai sự thật.

**Q3-C6** (2,0đ; CLO3 · Bloom 3) — **B**. Prompt thiếu thành phần Định dạng đầu ra; muốn chương trình đọc tự động cần định dạng có cấu trúc như JSON với khoá cụ thể [S01, Chương 2, Module 2.3][W45]. A là ràng buộc phủ định; C chỉ đổi vai trò; D là lỗi few-shot cùng một nhãn, làm mô hình lặp nhãn của ví dụ [W45].

**Q3-C7** (2,0đ; CLO3 · Bloom 3) — **C**. Structured output bảo đảm JSON đúng cú pháp và khớp schema, không bảo đảm giá trị đúng nghĩa nghiệp vụ [W43]; Pydantic chỉ kiểm điều được khai báo (`int`, không có khoảng) [W52], nên giá trị 9 bị chặn ở tầng quy tắc nghiệp vụ. D là hiểu lầm "đã bật structured output thì không cần kiểm tra" (bài giảng tuần 6 mục 5); A, B gán sai chức năng của tầng 1, tầng 2.

**Q3-C8** (2,0đ; CLO3 · Bloom 2) — **D**. Bộ xử lý temperature chia logits cho $T$ [W58]; $T < 1$ làm phân phối nhọn hơn [W59, mục 3.3]. Tính lại: softmax([2; 1; 0]) = [0,6652; 0,2447; 0,0900]; softmax([4; 2; 0]) = [0,8668; 0,1173; 0,0159]. A là kết quả của $T = 2$ ([0,5065; 0,3072; 0,1863]), tức đảo chiều tác dụng; B, C sai vì chia cho cùng một số dương giữ nguyên thứ tự nhưng đổi xác suất. Câu mới, cùng chủ đề temperature với Q3-C3 (thay câu cấu hình Greedy của lượt 1).

**Q3-C9** (2,0đ; CLO3 · Bloom 3) — **A**. Tích luỹ 0,40; 0,70 < 0,8; 0,90 ≥ 0,8 nên giữ 3 token, chuẩn hoá lại chia cho 0,90: [0,4444; 0,3333; 0,2222; 0] [S01, Chương 3, Module 3.1][W58]. B dừng khi tổng tích luỹ còn dưới ngưỡng (0,70); C quên chuẩn hoá; D giữ toàn bộ. Lượt 2 đổi thành một bước top-p (như Q3-C4) để hai mã đề cùng độ khó; lượt 1 là top-k rồi top-p (hai bước).

**Q3-C10** (2,0đ; CLO3 · Bloom 2) — **B**. Top-k gán $-\infty$ cho mọi token có logit nhỏ hơn logit thứ $k$ [W63]; với `top_k=1` chỉ còn token có xác suất cao nhất, nên lấy mẫu luôn ra token đó, giống Greedy. A sai: `do_sample=True` thì khối Temperature/Top-k/Top-p được dùng, không chuyển sang Beam Search [W63]; C sai sự thật; D hiểu ngược ý nghĩa của $k$. Câu mới, cùng chủ đề "cấu hình `generate()` làm đầu ra tất định" với Q3-C5 (thay câu hướng đệm của lượt 1).

### Q4 — Quiz 4 (CLO4)
**Q4-C1** (2,0đ; CLO4 · Bloom 2) — **A**. LoRA đóng băng trọng số gốc, chỉ huấn luyện cặp ma trận phân rã hạng thấp [S01, Chương 3, Module 3.2]; sau khi gộp $W = W_0 + BA$, suy luận không thêm độ trễ so với mô hình gốc [W65, mục 4.1]. C là hiểu lầm "LoRA làm suy luận nhanh hơn" (bài giảng tuần 9 mục 5); D nhầm LoRA với QLoRA; B mô tả fine-tune toàn phần.

**Q4-C2** (2,0đ; CLO4 · Bloom 3) — **D**. Hệ số thực là `lora_alpha/r`: 32/8 = 4, 32/16 = 2 [W68]; đổi đồng thời hạng và độ lớn cập nhật nên không tách được tác động riêng của `r` (bài giảng tuần 9, câu hỏi ôn tập 4). B là hiểu lầm "hệ số chỉ phụ thuộc `lora_alpha`"; A tính ngược chiều; C đảo phân số.

**Q4-C3** (2,0đ; CLO4 · Bloom 2) — **B**. LLM cục bộ bị giới hạn bởi phần cứng RAM/VRAM [S01, Chương 3, Module 3.2]; trọng số BF16: $7 \times 10^9 \times 2 = 14$ GB [W66, mục 3]; KV cache cần thêm bộ nhớ [W96]; bản 4-bit chỉ khoảng $7 \times 10^9 \times 4{,}5/8 \approx 3{,}94$ GB. A sai vì LM Studio chạy ngoại tuyến khi đã có tệp mô hình [W84]; C, D gán sai nguyên nhân. Câu mới (tình huống laptop 16 GB), thay câu cải biên S01 Chương 3 câu 4 của lượt 1.

**Q4-C4** (2,0đ; CLO4 · Bloom 4) — **C**. Tri thức của LLM chủ yếu học ở pre-training; fine-tune với ít dữ liệu chủ yếu dạy cách trả lời [W74], nên tri thức thay đổi hằng tuần hợp với RAG còn mẫu trả lời cố định là hành vi ổn định; adapter LoRA không thêm độ trễ suy luận [W65, mục 4.1]; cân bằng hiệu năng – chi phí – độ phức tạp [S01, Chương 3, Module 3.2]. A là hiểu lầm "fine-tune là cách tốt nhất để mô hình biết tài liệu mới" (tuần 9 mục 5); B bỏ qua tri thức thay đổi; D dùng biểu phí cũ và nhầm tác dụng của temperature.

**Q4-C5** (2,0đ; CLO4 · Bloom 4) — **A**. Chi phí API = 120/2.000 = 0,06 USD/tháng cho mỗi yêu cầu/ngày; hoà vốn khi 0,06·n = 300, tức n = 5.000 yêu cầu/ngày (tại đúng 5.000 hai phương án bằng nhau, 300 = 300), trong năng lực 8.000 của máy cục bộ. Số liệu là giả định của đề; khung so sánh chi phí theo tải dựa trên bài toán cân bằng hiệu năng – chi phí [S01, Chương 3, Module 3.2]. C là hiểu lầm "chạy cục bộ luôn rẻ hơn API" (tuần 10 mục 5); B chia sai (300/120 × 1.000); D ngoại suy từ một mức tải.

**Q4-C6** (2,0đ; CLO4 · Bloom 2) — **C**. QLoRA lượng tử hoá mô hình gốc xuống 4-bit rồi huấn luyện LoRA, cho phép fine-tune mô hình hàng tỷ tham số trên GPU tiêu chuẩn [S01, Chương 3, Module 3.2][W66]; trọng số 4-bit: $13 \times 10^9 \times 4{,}5/8 \approx 7{,}3$ GB. B sai vì LoRA đóng băng nhưng vẫn phải nạp trọng số gốc (26 GB > 24 GB); A bỏ qua gradient và trạng thái optimizer; D không phải tinh chỉnh. Câu mới (tình huống cấu hình GPU và cỡ mô hình), thay câu cải biên S01 Chương 3 câu 3 của lượt 1; câu đòi giải thích vì sao phương án khả thi nên ở Bloom 2.

**Q4-C7** (2,0đ; CLO4 · Bloom 3) — **A**. Giữ `lora_alpha/r` = 32/16 = 2 khi `r` = 64 thì `lora_alpha` = 2 × 64 = 128 [W68]. B là hiểu lầm "hệ số chỉ phụ thuộc `lora_alpha`"; C cho hệ số 1; D cho hệ số 0,125. Câu mới, cùng chủ đề `lora_alpha/r` với Q4-C2 (thay câu ước lượng bộ nhớ 4-bit của lượt 1, nay nằm trong lời giải Q4-C3, Q4-C6).

**Q4-C8** (2,0đ; CLO4 · Bloom 2) — **D**. KV cache tăng tuyến tính theo số token ngữ cảnh [W96]; 16.384/4.096 = 4. A là hiểu lầm "đủ RAM cho tệp GGUF là chạy được" (tuần 10 mục 5); B nhầm với độ phức tạp tính toán của attention; C sai sự thật.

**Q4-C9** (2,0đ; CLO4 · Bloom 4) — **D**. Bảo mật dữ liệu nội bộ là lý do doanh nghiệp cân nhắc mô hình chuyên biệt triển khai nội bộ [S01, Chương 3, Module 3.2; Câu hỏi tự luận 2]; LM Studio chạy hoàn toàn ngoại tuyến khi đã có tệp mô hình [W84]. Ràng buộc cứng được kiểm trước điểm có trọng số (bài giảng tuần 10, Ví dụ 6). A, C sai vì mọi gói API bên ngoài vẫn gửi dữ liệu ra máy chủ bên ngoài; B bỏ qua ràng buộc cứng.

**Q4-C10** (2,0đ; CLO4 · Bloom 4) — **B**. Tải 8.000 vượt năng lực 6.000 của một máy, cần ⌈8.000/6.000⌉ = 2 máy, 700 USD/tháng > 400 USD/tháng của API. Số liệu là giả định của đề; khung phân tích dựa trên [S01, Chương 3, Module 3.2]. A chỉ so chi phí một máy, bỏ qua năng lực; C nhầm độ dài ngữ cảnh với năng lực phục vụ (tăng ngữ cảnh còn làm tăng KV cache [W96]); D đưa thêm giả định không có trong đề.

### Q5 — Quiz 5 (CLO5; câu 5 của mỗi mã đề thuộc CLO6)
**Q5-C1** (2,0đ; CLO5 · Bloom 3) — **C**. Hit@3: các câu có hạng ≤ 3 là hạng 2, 1, 1 → 3/5 = 0,6. MRR = (1/2 + 1 + 1/4 + 0 + 1)/5 = 2,75/5 = 0,55; câu không có đoạn đúng được 0 theo định nghĩa TREC [W117]. B chia cho 4 (bỏ câu không có đoạn đúng): 0,6875; A tính Hit@5; D cắt MRR ở hạng 3 (bỏ 1/4): 2,5/5 = 0,50.

**Q5-C2** (2,0đ; CLO5 · Bloom 5) — **B**. Nội suy tuyến tính như `quantile` của pandas: $h = (n-1)q = 9 \times 0{,}95 = 8{,}55$, $p95 = 1{,}4 + 0{,}55 \times (5{,}2 - 1{,}4) = 3{,}49$ giây [W23]; trung bình 1,5 giây, p50 = 1,1 giây. Giáo trình yêu cầu giám sát độ trễ [S01, Chương 4, Module 4.3]; trung bình che lần chậm bất thường (bài giảng tuần 12 mục 5). Phần phán đoán: việc tiếp theo hợp lý là điều tra câu chậm rồi đo lại, không bỏ dữ liệu (C) hay nới mục tiêu cho vừa số đo (D). A, C lấy sai đại lượng của mục tiêu; D không nội suy.

**Q5-C3** (2,0đ; CLO5 · Bloom 5) — **A**. Kappa trên 0,8 thường coi là đồng thuận tốt [W26]; ở đây $p_o = 17/20 = 0{,}85$, $p_e = 0{,}8 \times 0{,}95 + 0{,}2 \times 0{,}05 = 0{,}77$, $\kappa = (0{,}85 - 0{,}77)/0{,}23 \approx 0{,}35$ (scikit-learn: 0,3478). Bảng nhầm lẫn suy ra duy nhất: cả hai đạt 16, giảng viên trượt – judge đạt 3, cả hai trượt 1. Judge cho "đạt" 3 trong 4 câu giảng viên chấm không đạt nên dễ dãi; LLM judge có thiên lệch, phải kiểm độ đồng thuận với người chấm trước khi tin [W114, mục 3.3]. B so con số 80% của bài báo (đo so sánh cặp) với chấm nhị phân, đúng cảnh báo ở bài giảng tuần 12 Ví dụ 5; C, D bỏ bước kiểm judge.

**Q5-C4** (2,0đ; CLO5 · Bloom 4) — **D**. Định nghĩa bốn chế độ: strict cùng tool cùng thứ tự; unordered cùng tool, thứ tự tuỳ ý; subset không gọi tool ngoài tham chiếu; superset gọi ít nhất các tool tham chiếu [W127]. Quỹ đạo đảo thứ tự nên chỉ strict trượt; quy trình bắt buộc "tra cứu trước, tạo phiếu sau" cần strict (bài giảng tuần 13 mục 3.8). A, C chọn sai chế độ cho nghiệp vụ; B đảo kết quả strict/unordered.

**Q5-C5** (2,0đ; CLO6 · Bloom 2) — **C**. Với Function Calling, mô hình trả tên hàm, đối số và `id`; ứng dụng thực thi rồi gửi kết quả kèm đúng `id` [W120]. A là hiểu lầm "mô hình tự chạy hàm" (tuần 13 mục 5); B, D gán vai trò thực thi sai chủ thể.

**Q5-C6** (2,0đ; CLO5 · Bloom 3) — **D**. Hit@3: hạng 1, 2, 1 → 3/5 = 0,6. MRR = (1 + 0 + 1/5 + 1/2 + 1)/5 = 2,7/5 = 0,54 [W117]. A chia cho 4 (bỏ câu không có đoạn đúng): 0,675; C tính Hit@5; B cắt MRR ở hạng 3 (bỏ 1/5): 2,5/5 = 0,50. Lượt 2 đổi thành 5 câu hỏi, có một hạng nằm ngoài top-3, cùng cấu trúc và độ khó với Q5-C1.

**Q5-C7** (2,0đ; CLO5 · Bloom 5) — **C**. $h = 11 \times 0{,}95 = 10{,}45$; $p95 = 1{,}2 + 0{,}45 \times (1{,}6 - 1{,}2) = 1{,}38$ giây ≤ 1,5 [W23]; trung bình 11,3/12 ≈ 0,94 giây. Phần phán đoán: đạt mục tiêu nhưng vẫn xem riêng câu chậm trước khi tăng tải. A, B dùng giá trị lớn nhất thay cho p95; D kết luận sai từ một đại lượng không phải mục tiêu. Cả bốn phương án đều có kết luận khác nhau về căn cứ; chỉ C có cả kết luận lẫn lý do đúng (sửa góp ý 5 của lượt 1).

**Q5-C8** (2,0đ; CLO5 · Bloom 5) — **C**. Bảng nhầm lẫn: cả hai đạt 19, giảng viên đạt – judge trượt 1, giảng viên trượt – judge đạt 2, cả hai trượt 18 (khớp 37/40 = 0,925). $p_e = 0{,}5 \times 0{,}525 + 0{,}5 \times 0{,}475 = 0{,}5$; $\kappa = (0{,}925 - 0{,}5)/0{,}5 = 0{,}85$ (scikit-learn: 0,85), trên mốc 0,8 [W26]; vẫn nên kiểm lại định kỳ vì LLM judge có thiên lệch [W114, mục 3.3]. A đòi khớp tuyệt đối; B hiểu sai: kappa luôn nhỏ hơn tỷ lệ khớp khi $p_e > 0$ vì đã trừ phần khớp ngẫu nhiên; D đặt điều kiện không có. Câu mới, cùng chủ đề đọc kappa với Q5-C3 (thay câu thiên lệch vị trí của lượt 1).

**Q5-C9** (2,0đ; CLO5 · Bloom 4) — **A**. Quỹ đạo có thêm `tao_phieu` nên strict, unordered trượt; subset trượt vì gọi tool ngoài tham chiếu; superset đạt [W127]. Agent tự tạo phiếu khi khách chỉ hỏi trạng thái vi phạm nguyên tắc xác nhận trước hành động ghi, nên cần evaluator riêng cho hành động ghi (bài giảng tuần 13, Ví dụ 4) [W120][W121]. C nhầm định nghĩa subset với superset; B, D hiểu sai strict/unordered và superset.

**Q5-C10** (2,0đ; CLO6 · Bloom 2) — **B**. MCP chuẩn hoá cách cung cấp tool cho ứng dụng; mô hình vẫn gọi tool qua cơ chế gọi hàm của nhà cung cấp [W10][W121]. A là hiểu lầm "MCP thay thế Function Calling" (tuần 13 mục 5); C, D sai bản chất.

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
