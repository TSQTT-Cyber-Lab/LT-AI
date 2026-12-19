# [Tên trường] — [Khoa] *(giảng viên điền theo `course.json → institution`, hiện để trống)*
## BỘ ĐỀ ĐÁNH GIÁ QUÁ TRÌNH A1 — Quiz 1 đến Quiz 5 (mỗi quiz 2 mã đề tương đương)
Học phần: Lập trình AI (AI401) · Thành phần A1, trọng số 20% · Mỗi quiz 10 phút, 5 câu trắc nghiệm một đáp án, mỗi câu 2,0 điểm (thang 10) · Làm cá nhân, **không** dùng tài liệu, máy tính có mạng hay trợ lý AI

> Tài liệu **bảo mật**: chỉ in hoặc nạp lên LMS ngay trước giờ quiz. Sinh viên đọc phần hướng dẫn chung ở `huong-dan-sinh-vien.md` (công bố từ tuần 1). Đáp án và hướng dẫn chấm ở `dap-an.md`, không phát cho sinh viên.

### Phạm vi bộ đề trong thành phần A1
A1 gồm ba nhóm công cụ (mã công cụ như trong `spec.json`):

| Mã | Công cụ | Khi nào | Tài liệu đề |
|---|---|---|---|
| CC | Chuyên cần (2% điểm học phần) | Cả kỳ | Không có đề; tiêu chí ở `rubric.md` mục 3 |
| L01, L02, L03, L04, L05, L06, L07, L09, L10, L11, L12, L13, L14 | 13 bài thực hành (12% điểm học phần) | Tuần 1–7, 9–14 | Đề nằm trong `curriculum/02-labs/lab-XX/README.md`; rubric chung ở `rubric.md` mục 2 |
| Q1, Q2, Q3, Q4, Q5 | 5 quiz (6% điểm học phần) | Tuần 3, 5, 7, 10, 13 | **Tệp này** |

Mã đề A dùng cho buổi quiz chính; mã đề B dùng cho lớp thứ hai, cho sinh viên ngồi xen kẽ, hoặc cho buổi làm bù (nếu giảng viên cho làm bù). Hai mã đề cùng ma trận đặc tả: câu thứ $i$ của mã A và câu thứ $i$ của mã B cùng CLO, cùng mức Bloom, cùng chủ đề (xem `spec.json → items[].questions`).

### Hướng dẫn thí sinh (in ở đầu mỗi đề)
- Ghi họ tên, mã sinh viên, mã đề. Khoanh hoặc chọn **một** phương án cho mỗi câu. Không trừ điểm câu sai; câu bỏ trống hoặc chọn từ hai phương án trở lên được 0 điểm.
- Số thập phân viết bằng dấu phẩy (0,5 nghĩa là một nửa).
- Thời gian làm bài: 10 phút tính từ khi giảng viên phát đề.

---

## Q1 — Quiz 1 (tuần 3; phạm vi tuần 1–3; CLO1)

### Mã đề A

**Q1-C1** (2,0 điểm — CLO1 · Bloom 2) Một nhóm viết chương trình lọc thư rác bằng các luật `if/else`; nhóm khác huấn luyện một mô hình học máy lọc thư rác. Điểm khác nhau cốt lõi giữa hai cách là gì?
- A. Mô hình học máy không cần viết mã bằng ngôn ngữ lập trình.
- B. Mô hình học máy chỉ chạy được khi có dữ liệu thời gian thực từ cảm biến IoT.
- C. Chương trình luật thực thi các quy tắc do người viết sẵn; mô hình học máy tự rút ra quy luật từ các thư đã gán nhãn.
- D. Chương trình luật luôn xử lý dữ liệu lớn tốt hơn học máy.

**Q1-C2** (2,0 điểm — CLO1 · Bloom 1) Câu nào mô tả đúng quan hệ giữa AI, Machine Learning (ML) và Deep Learning (DL)?
- A. ML là nhánh cốt lõi của AI; DL là kỹ thuật nâng cao của ML, dùng mạng nơ-ron nhiều lớp.
- B. AI, ML và DL là ba lĩnh vực ngang hàng, không bao trùm nhau.
- C. ML là một kỹ thuật con của DL.
- D. AI là một nhánh nhỏ của ML.

**Q1-C3** (2,0 điểm — CLO1 · Bloom 2) Trường muốn nhóm các sinh viên có thói quen học tập giống nhau từ nhật ký truy cập LMS; dữ liệu **chưa có nhãn** nhóm. Chọn loại bài toán và nhóm thuật toán phù hợp.
- A. Học có giám sát — hồi quy (Linear Regression)
- B. Học có giám sát — phân loại (Logistic Regression)
- C. Học có giám sát — cây quyết định (Decision Tree)
- D. Học không giám sát — phân cụm (Clustering)

**Q1-C4** (2,0 điểm — CLO1 · Bloom 2) Một mô hình phân loại đạt Accuracy 98% trên tập train và 64% trên tập test. Nhận định và hướng xử lý nào đúng?
- A. Underfitting; nên tăng độ phức tạp của mô hình.
- B. Overfitting; trước hết kiểm tra rò rỉ dữ liệu, rồi thử regularization với siêu tham số chọn bằng cross-validation trên tập train.
- C. Mô hình tốt, vì điểm train cao chứng tỏ mô hình đã học đủ.
- D. Overfitting; thử nhiều siêu tham số và giữ cấu hình cho điểm test cao nhất.

**Q1-C5** (2,0 điểm — CLO1 · Bloom 2) Hệ thống cảnh báo sinh viên có nguy cơ rớt môn được kiểm trên 100 sinh viên: TP = 4, FP = 1, FN = 6, TN = 89, cho Accuracy 0,93; Precision 0,80; Recall 0,40. Nhận định nào đúng?
- A. Accuracy 0,93 đủ để kết luận hệ thống tốt.
- B. Precision 0,80 nghĩa là hệ thống tìm được 80% số sinh viên thật sự có nguy cơ.
- C. Hệ thống bỏ sót 6 trong 10 sinh viên thật sự có nguy cơ; Accuracy cao chủ yếu nhờ số mẫu âm (TN) lớn.
- D. Recall 0,40 nghĩa là 40% số cảnh báo là cảnh báo nhầm.

### Mã đề B

**Q1-C6** (2,0 điểm — CLO1 · Bloom 2) Ngân hàng X chấm điểm tín dụng bằng bảng quy tắc do chuyên gia viết; ngân hàng Y huấn luyện mô hình từ lịch sử các khoản vay đã biết kết quả trả nợ. Nhận định nào đúng?
- A. Y dùng học máy vì quy luật được rút ra từ dữ liệu có nhãn; X thực thi quy tắc viết sẵn.
- B. X dùng học máy vì bảng quy tắc được tạo từ kinh nghiệm.
- C. Y là lập trình truyền thống vì vẫn phải viết mã Python.
- D. Cả hai đều là học máy vì đều xử lý dữ liệu khách hàng.

**Q1-C7** (2,0 điểm — CLO1 · Bloom 1) Vai trò của Big Data và IoT trong hệ sinh thái AI là gì?
- A. IoT là một thuật toán học sâu dùng cho cảm biến.
- B. Big Data là tên gọi khác của Deep Learning.
- C. Học máy chỉ hoạt động khi có mạng cảm biến IoT.
- D. Big Data cung cấp nguồn dữ liệu lớn, đa dạng để huấn luyện mô hình; IoT thu thập dữ liệu thời gian thực qua cảm biến.

**Q1-C8** (2,0 điểm — CLO1 · Bloom 2) Cần giảm 30 đặc trưng điểm số của sinh viên xuống 2 chiều để vẽ biểu đồ, **không dùng nhãn**. Chọn loại bài toán và thuật toán.
- A. Học có giám sát — SVM
- B. Học không giám sát — PCA
- C. Học có giám sát — Linear Regression
- D. Học không giám sát — Logistic Regression

**Q1-C9** (2,0 điểm — CLO1 · Bloom 2) F1 trên tập train là 0,61 và trên tập test là 0,59, trong khi mục tiêu của bài toán là 0,85. Nhận định nào đúng?
- A. Overfitting, vì điểm test thấp hơn điểm train.
- B. Rò rỉ dữ liệu, vì hai điểm quá gần nhau.
- C. Underfitting: mô hình chưa học đủ quy luật ngay trên tập train.
- D. Mô hình đạt yêu cầu, vì điểm train và test gần bằng nhau.

**Q1-C10** (2,0 điểm — CLO1 · Bloom 2) Mô hình phát hiện giao dịch gian lận được kiểm trên 100 giao dịch: TP = 9, FP = 9, FN = 1, TN = 81, cho Accuracy 0,90; Precision 0,50; Recall 0,90. Nhận định nào đúng?
- A. Mô hình bỏ sót phần lớn giao dịch gian lận.
- B. Accuracy 0,90 nghĩa là 90% số cảnh báo là đúng.
- C. Recall 0,90 nghĩa là 90% tổng số giao dịch được dự đoán đúng.
- D. Mô hình tìm được 9 trong 10 giao dịch gian lận, nhưng một nửa số cảnh báo là cảnh báo nhầm.

---

## Q2 — Quiz 2 (tuần 5; phạm vi tuần 4–5; CLO1)

### Mã đề A

**Q2-C1** (2,0 điểm — CLO1 · Bloom 2) Với $\text{ReLU}(x) = \max(0, x)$ và $\sigma(x) = 1/(1 + e^{-x})$, các giá trị $\text{ReLU}(-1{,}5)$, $\text{ReLU}(2)$ và $\sigma(0)$ lần lượt là
- A. −1,5; 2; 0
- B. 0; 2; 0,5
- C. 0; 2; 1
- D. 1,5; 2; 0,5

**Q2-C2** (2,0 điểm — CLO1 · Bloom 2) Vì sao trong vòng lặp huấn luyện PyTorch phải gọi `optimizer.zero_grad()` ở mỗi bước?
- A. Để đặt lại toàn bộ trọng số của mạng về 0.
- B. Để tăng learning rate sau mỗi batch.
- C. Vì `loss.backward()` không tính gradient nếu chưa gọi `zero_grad()`.
- D. Vì gradient được cộng dồn qua các lần `backward()`; không xoá thì bước cập nhật dùng tổng gradient của nhiều batch.

**Q2-C3** (2,0 điểm — CLO1 · Bloom 2) Huấn luyện một CNN 20 epoch: loss train giảm đều; loss trên tập kiểm định giảm đến epoch 6 rồi tăng dần. Nhận định và cách làm nào đúng?
- A. Overfitting bắt đầu từ khoảng epoch 6; chọn số epoch theo tập kiểm định, giữ tập kiểm thử cho lần đánh giá cuối.
- B. Underfitting; cần huấn luyện thêm 30 epoch.
- C. Overfitting; chọn epoch có accuracy trên tập kiểm thử cao nhất.
- D. Mô hình đang học tốt vì loss train vẫn giảm.

**Q2-C4** (2,0 điểm — CLO1 · Bloom 2) Vì sao tokenization theo subword xử lý từ hiếm tốt hơn tokenization theo từ?
- A. Subword biến mỗi từ thành đúng một token nên chuỗi ngắn nhất.
- B. Subword không cần từ vựng.
- C. Subword tách từ hiếm thành các mảnh đã có trong từ vựng, nên tránh được `<unk>` mà từ vựng không phình quá lớn.
- D. Subword tách mọi từ thành từng ký tự.

**Q2-C5** (2,0 điểm — CLO1 · Bloom 2) Vì sao self-attention giúp Transformer nắm được ngữ cảnh xa tốt hơn cách xử lý tuần tự của RNN?
- A. Self-attention dùng các lớp tích chập trượt qua câu.
- B. Self-attention chỉ xét token liền trước của mỗi token.
- C. Self-attention lưu trạng thái ẩn và truyền lần lượt qua từng bước thời gian.
- D. Self-attention tính mức liên quan giữa mọi cặp token trong văn bản cùng lúc, không phải đi tuần tự từng bước.

### Mã đề B

**Q2-C6** (2,0 điểm — CLO1 · Bloom 2) Trong nút perceptron $z = w^Tx + b$, vai trò của $b$ là gì?
- A. Là learning rate, điều khiển độ lớn bước cập nhật.
- B. Là hàm kích hoạt phi tuyến.
- C. Là hệ số chặn (bias), cộng thêm vào tích vô hướng $w^Tx$ để dịch điểm quyết định của nút.
- D. Là số nơ-ron trong lớp ẩn.

**Q2-C7** (2,0 điểm — CLO1 · Bloom 2) Theo hướng dẫn của PyTorch, thứ tự đúng của một bước huấn luyện là
- A. dự đoán → tính loss → `loss.backward()` → `optimizer.step()` → `optimizer.zero_grad()`
- B. `optimizer.step()` → dự đoán → tính loss → `loss.backward()`
- C. dự đoán → `optimizer.step()` → tính loss → `loss.backward()`
- D. `loss.backward()` → dự đoán → tính loss → `optimizer.step()`

**Q2-C8** (2,0 điểm — CLO1 · Bloom 2) Sau 15 epoch, loss train và loss kiểm định đều còn cao, gần bằng nhau và gần như không giảm. Nhận định nào đúng?
- A. Overfitting, cần thêm regularization mạnh hơn.
- B. Rò rỉ dữ liệu từ tập kiểm định sang tập train.
- C. Mô hình đã tối ưu vì hai loss bằng nhau.
- D. Underfitting: mô hình chưa học được quy luật ngay cả trên dữ liệu huấn luyện.

**Q2-C9** (2,0 điểm — CLO1 · Bloom 2) Tokenization theo ký tự không sinh `<unk>`. Nhược điểm chính của cách này là gì?
- A. Từ vựng phình rất lớn.
- B. Chuỗi token dài hơn nhiều và mỗi ký tự mang ít nghĩa, nên hiệu năng thường kém.
- C. Không biểu diễn được chữ có dấu.
- D. Mỗi từ mới đều thành `<unk>`.

**Q2-C10** (2,0 điểm — CLO1 · Bloom 2) Một lô chỉ số kiểu `LongTensor` có shape `(8, 12)` được đưa vào `nn.Embedding(num_embeddings=100, embedding_dim=16)`. Shape đầu ra là
- A. `(8, 16)`
- B. `(8, 12, 100)`
- C. `(8, 12, 16)`
- D. `(12, 16)`

---

## Q3 — Quiz 3 (tuần 7; phạm vi tuần 6–7; CLO3)

### Mã đề A

**Q3-C1** (2,0 điểm — CLO3 · Bloom 3) Prompt gốc: *"Tóm tắt email khiếu nại này, đừng viết dài."* Phương án viết lại nào có đủ 4 thành phần (Mục tiêu, Ngữ cảnh/Vai trò, Dữ liệu đầu vào, Định dạng đầu ra) và dùng ràng buộc khẳng định?
- A. "Tóm tắt email này thật ngắn, đừng dài dòng, đừng dùng thuật ngữ."
- B. "Bạn là nhân viên chăm sóc khách hàng. Hãy tóm tắt email khiếu nại dưới đây để chuyển cho bộ phận kỹ thuật. Email: <<<…>>>. Trả về JSON có khoá `van_de` và `yeu_cau`, mỗi giá trị tối đa 2 câu."
- C. "Bạn là chuyên gia. Tóm tắt email."
- D. "Email: <<<…>>>. Đừng viết quá 2 câu và đừng bỏ sót ý."

**Q3-C2** (2,0 điểm — CLO3 · Bloom 3) Hàm kiểm tra đầu ra có ba tầng: (1) `json.loads`, (2) lớp Pydantic, (3) quy tắc nghiệp vụ. LLM trả về chuỗi `Đây là kết quả: {"muc_do": 2}`. Chuỗi này bị chặn ở đâu?
- A. Qua cả ba tầng vì trong chuỗi có JSON hợp lệ.
- B. Tầng 2, vì thiếu trường bắt buộc.
- C. Tầng 1: `json.loads` báo lỗi ngay ở dòng 1, cột 1 vì chuỗi bắt đầu bằng chữ, không phải một giá trị JSON.
- D. Tầng 3, vì `muc_do = 2` vượt miền nghiệp vụ.

**Q3-C3** (2,0 điểm — CLO3 · Bloom 2) Khi đang lấy mẫu (sampling), tăng temperature từ 0,2 lên 1,3 thì hành vi sinh văn bản thay đổi thế nào?
- A. Phân phối xác suất được làm phẳng: đầu ra đa dạng hơn nhưng cũng dễ sinh thông tin sai lệch hơn.
- B. Phân phối nhọn hơn: đầu ra nhất quán và lặp lại nhiều hơn.
- C. Tốc độ suy luận tăng gấp đôi.
- D. Mô hình tự chuyển sang Beam Search.

**Q3-C4** (2,0 điểm — CLO3 · Bloom 3) Xác suất của 4 token kế tiếp là [0,50; 0,25; 0,15; 0,10]. Áp dụng top-p = 0,7 (giữ nhóm token nhỏ nhất có tổng xác suất tích luỹ đạt 0,7) rồi chuẩn hoá lại. Kết quả là
- A. Giữ 1 token: [1,0; 0; 0; 0]
- B. Giữ 3 token: [0,5556; 0,2778; 0,1667; 0]
- C. Giữ 2 token, không chuẩn hoá lại: [0,50; 0,25; 0; 0]
- D. Giữ 2 token: [0,6667; 0,3333; 0; 0]

**Q3-C5** (2,0 điểm — CLO3 · Bloom 2) Với một mô hình mà `generation_config.json` không đặt tham số giải mã nào (dùng mặc định của thư viện), lệnh `model.generate(**inputs, temperature=1.2)` chạy 5 lần cho cùng một văn bản. Nguyên nhân là gì?
- A. Temperature 1,2 quá nhỏ để thấy khác biệt.
- B. Chưa đặt `do_sample=True` nên vẫn là Greedy; temperature không có tác dụng.
- C. Phải đặt `num_beams=1` thì temperature mới có tác dụng.
- D. `generate()` luôn tất định, không thể lấy mẫu.

### Mã đề B

**Q3-C6** (2,0 điểm — CLO3 · Bloom 3) Prompt: *"Bạn là trợ lý tuyển sinh. Hãy trích ngành và tổ hợp xét tuyển từ tin nhắn sau của thí sinh: <<<…>>>."* Kết quả cần được chương trình Python đọc tự động. Cần bổ sung gì?
- A. Thêm câu "đừng trả lời sai".
- B. Đổi vai trò thành "chuyên gia hàng đầu thế giới".
- C. Thêm 20 ví dụ few-shot cùng một nhãn.
- D. Thêm định dạng đầu ra cụ thể, ví dụ JSON có khoá `nganh` (chuỗi) và `to_hop` (danh sách chuỗi).

**Q3-C7** (2,0 điểm — CLO3 · Bloom 3) Lớp Pydantic khai báo `muc_do: int` (không ràng buộc khoảng); quy tắc nghiệp vụ yêu cầu 1 ≤ `muc_do` ≤ 3. LLM bật structured output trả về `{"muc_do": 9, ...}`, đủ các trường khác và đúng kiểu. Chuỗi này bị chặn ở đâu trong ba tầng (1) `json.loads`, (2) Pydantic, (3) quy tắc nghiệp vụ?
- A. Qua tầng 1 và tầng 2, bị chặn ở tầng 3; structured output không bảo đảm giá trị đúng nghĩa nghiệp vụ.
- B. Tầng 1, vì 9 không phải JSON hợp lệ.
- C. Tầng 2, vì Pydantic tự biết miền 1–3.
- D. Không bị chặn, vì structured output đã bảo đảm đầu ra đúng.

**Q3-C8** (2,0 điểm — CLO3 · Bloom 2) Cấu hình `generate()` nào cho kết quả giống Greedy Search?
- A. `do_sample=True, temperature=0.7`
- B. `num_beams=4`
- C. `do_sample=False, num_beams=1`
- D. `do_sample=True, top_k=50`

**Q3-C9** (2,0 điểm — CLO3 · Bloom 3) Xác suất của 4 token là [0,40; 0,30; 0,20; 0,10]. Áp dụng top-k = 3 rồi top-p = 0,75 theo đúng thứ tự của `generate()` (top-p tính trên phân phối đã chuẩn hoá lại sau top-k). Phân phối cuối cùng là
- A. Giữ 3 token: [0,4444; 0,3333; 0,2222; 0]
- B. Giữ 2 token: [0,5714; 0,4286; 0; 0]
- C. Giữ 3 token: [0,40; 0,30; 0,20; 0]
- D. Giữ 1 token: [1,0; 0; 0; 0]

**Q3-C10** (2,0 điểm — CLO3 · Bloom 2) Chạy suy luận theo lô 2 prompt có độ dài khác nhau trên một mô hình decoder-only; prompt ngắn cho đầu ra lặp vô nghĩa. Cách sửa đúng là
- A. Đệm trái: tạo tokenizer với `padding_side="left"` (gán `pad_token` nếu tokenizer chưa có).
- B. Đệm phải để token đệm nằm sau prompt.
- C. Tăng temperature cho prompt ngắn.
- D. Đặt `num_beams=1`.

---

## Q4 — Quiz 4 (tuần 10; phạm vi tuần 9–10; CLO4)

### Mã đề A

**Q4-C1** (2,0 điểm — CLO4 · Bloom 2) Nhận định nào về LoRA là đúng?
- A. LoRA làm mô hình suy luận nhanh hơn mô hình gốc.
- B. LoRA cập nhật toàn bộ trọng số gốc với learning rate nhỏ.
- C. LoRA đóng băng trọng số gốc, chỉ huấn luyện cặp ma trận hạng thấp; sau khi gộp $W = W_0 + BA$, chi phí suy luận như mô hình gốc.
- D. LoRA chỉ dùng được khi mô hình đã lượng tử hoá 4-bit.

**Q4-C2** (2,0 điểm — CLO4 · Bloom 3) Một bạn đổi `r` từ 8 lên 16 nhưng giữ `lora_alpha = 32` (cấu hình mặc định, không bật rsLoRA). Hệ số co giãn `lora_alpha/r` thay đổi thế nào và hệ quả là gì?
- A. Từ 4 xuống 2; nhánh LoRA bị thu nhỏ một nửa, nên so hai lần chạy không tách được tác động riêng của `r`.
- B. Từ 4 lên 8; nhánh LoRA mạnh gấp đôi.
- C. Không đổi, vì `lora_alpha` giữ nguyên.
- D. Từ 0,25 lên 0,5.

**Q4-C3** (2,0 điểm — CLO4 · Bloom 2) Đâu là hạn chế lớn nhất khi vận hành LLM cục bộ bằng LM Studio?
- A. Phải trả phí API theo từng token.
- B. Dữ liệu bị gửi ra máy chủ bên ngoài.
- C. Không thể thử nhiều prompt khác nhau.
- D. Bị giới hạn bởi phần cứng của máy (RAM, VRAM, GPU).

**Q4-C4** (2,0 điểm — CLO4 · Bloom 4) Một công ty bảo hiểm muốn trợ lý trả lời theo biểu phí cập nhật **hằng tuần** và luôn trả lời theo **một mẫu cố định** gồm 3 mục. Phương án nào có lập luận đúng nhất?
- A. Fine-tune LoRA lại mỗi tuần trên biểu phí mới, vì fine-tune là cách tốt nhất để mô hình biết tài liệu mới.
- B. Dùng RAG cho biểu phí (tri thức thay đổi thường xuyên); dùng prompt có đầu ra cấu trúc hoặc LoRA cho mẫu trả lời (hành vi ổn định).
- C. Fine-tune toàn phần một lần, vì biểu phí ít khi quan trọng.
- D. Chỉ tăng temperature để mô hình linh hoạt với biểu phí mới.

**Q4-C5** (2,0 điểm — CLO4 · Bloom 4) Số liệu giả định: chi phí API tỉ lệ thuận với tải, 120 USD/tháng ở mức 2.000 yêu cầu/ngày; máy cục bộ có chi phí cố định 300 USD/tháng và đủ năng lực tới 8.000 yêu cầu/ngày. Dữ liệu không bị ràng buộc phải ở nội bộ. Nhận định nào có căn cứ?
- A. Cục bộ luôn rẻ hơn vì không trả phí theo token.
- B. API luôn rẻ hơn ở mọi mức tải.
- C. Điểm hoà vốn là 5.000 yêu cầu/ngày: dưới mức này API rẻ hơn; từ 5.000 đến 8.000 yêu cầu/ngày thì máy cục bộ rẻ hơn.
- D. Điểm hoà vốn là 2.500 yêu cầu/ngày.

### Mã đề B

**Q4-C6** (2,0 điểm — CLO4 · Bloom 2) Kỹ thuật nào lượng tử hoá trọng số gốc xuống 4-bit và chỉ huấn luyện các ma trận hạng thấp bổ sung, giúp fine-tune mô hình lớn trên GPU tiêu chuẩn?
- A. QLoRA
- B. Fine-tune toàn phần (Full fine-tuning)
- C. Word2Vec
- D. Grid Search

**Q4-C7** (2,0 điểm — CLO4 · Bloom 3) Ước lượng bộ nhớ trọng số của một mô hình 7 tỷ tham số ở BF16 (2 byte/tham số) và ở 4-bit có hằng số lượng tử hoá 0,5 bit/tham số (tức 4,5 bit/tham số). Lấy 1 GB = $10^9$ byte.
- A. 7 GB và 3,5 GB
- B. 14 GB và 3,5 GB
- C. 28 GB và 7 GB
- D. 14 GB và 3,9375 GB

**Q4-C8** (2,0 điểm — CLO4 · Bloom 2) Tăng độ dài ngữ cảnh khi nạp mô hình (`--context-length`) từ 4.096 lên 16.384 token. Bộ nhớ KV cache thay đổi thế nào?
- A. Không đổi, vì kích thước tệp GGUF không đổi.
- B. Tăng khoảng 4 lần, vì KV cache tăng tuyến tính theo số token ngữ cảnh.
- C. Tăng 16 lần, vì tăng theo bình phương số token.
- D. Giảm, vì mô hình chia nhỏ ngữ cảnh.

**Q4-C9** (2,0 điểm — CLO4 · Bloom 4) Một bệnh viện cần trợ lý tóm tắt bệnh án; quy định nội bộ: dữ liệu bệnh án **không được rời mạng nội bộ**; tải khoảng 300 yêu cầu/ngày. Lập luận nào đúng?
- A. Chọn API thương mại gói trả phí vì rẻ nhất; điều khoản gói trả phí bảo đảm dữ liệu không rời nội bộ.
- B. Chọn API gói miễn phí vì tải thấp.
- C. "Không rời mạng nội bộ" là ràng buộc cứng nên loại API bên ngoài trước; chọn LLM cục bộ (có thể kèm LoRA cho thuật ngữ), rồi mới so chi phí và chất lượng giữa các phương án còn lại.
- D. Chọn phương án có điểm trung bình có trọng số cao nhất, không cần xét ràng buộc riêng.

**Q4-C10** (2,0 điểm — CLO4 · Bloom 4) Số liệu giả định: tải 8.000 yêu cầu/ngày; API tốn 400 USD/tháng ở tải này; một máy cục bộ tốn 350 USD/tháng nhưng chỉ phục vụ tối đa 6.000 yêu cầu/ngày. Không có ràng buộc dữ liệu nội bộ. Nhận định nào có căn cứ?
- A. Chọn cục bộ vì 350 < 400 USD.
- B. Cần 2 máy cục bộ (700 USD/tháng) nên API (400 USD/tháng) rẻ hơn ở tải này; kết luận đổi nếu xuất hiện ràng buộc dữ liệu phải ở nội bộ.
- C. Chọn cục bộ vì chỉ cần tăng độ dài ngữ cảnh là một máy phục vụ được 8.000 yêu cầu/ngày.
- D. Hai phương án có chi phí bằng nhau.

---

## Q5 — Quiz 5 (tuần 13; phạm vi tuần 11–13; CLO5, một câu CLO6)

### Mã đề A

**Q5-C1** (2,0 điểm — CLO5 · Bloom 3) Retriever trả top-5 cho 5 câu hỏi; hạng của đoạn đúng đầu tiên lần lượt là 2, 1, 4, không có, 1. Hit@3 và MRR (quy ước: câu không có đoạn đúng được 0 điểm) là
- A. Hit@3 = 0,8; MRR = 0,55
- B. Hit@3 = 0,6; MRR = 0,55
- C. Hit@3 = 0,6; MRR = 0,65
- D. Hit@3 = 0,8; MRR = 0,6875

**Q5-C2** (2,0 điểm — CLO5 · Bloom 5) Độ trễ của 10 câu Evals (giây): 0,8; 0,9; 1,0; 1,0; 1,1; 1,1; 1,2; 1,3; 1,4; 5,2. Mục tiêu của nhóm: p95 ≤ 2 giây (p95 tính bằng nội suy tuyến tính như pandas). Kết luận nào đúng?
- A. Không đạt: p95 ≈ 3,49 giây > 2 giây; trung bình 1,5 giây che mất một lần chậm.
- B. Đạt, vì trung bình 1,5 giây ≤ 2 giây.
- C. Đạt, vì p50 = 1,1 giây.
- D. Không đạt, vì p95 bằng giá trị lớn nhất 5,2 giây.

**Q5-C3** (2,0 điểm — CLO5 · Bloom 5) Giảng viên và một LLM judge chấm độc lập 20 câu trả lời (đạt/không đạt): giảng viên cho 16 đạt, 4 không đạt; judge cho 19 đạt, 1 không đạt; tỷ lệ khớp 0,85; Cohen's kappa ≈ 0,35. Kết luận nào có căn cứ?
- A. Judge thay được người chấm, vì tỷ lệ khớp 85% cao hơn 80%.
- B. Kappa thấp chứng tỏ giảng viên chấm sai.
- C. Bỏ kappa, chỉ cần báo cáo tỷ lệ đúng do judge chấm.
- D. Judge dễ dãi: kappa ≈ 0,35 dưới mốc 0,8, phần lớn sự khớp đến từ việc cả hai hay cho "đạt", 3 trong 4 câu giảng viên chấm không đạt bị judge cho đạt; cần sửa prompt judge và đo lại trên mẫu khác trước khi dùng.

**Q5-C4** (2,0 điểm — CLO5 · Bloom 4) Quy trình chăm sóc khách hàng bắt buộc **tra cứu đơn trước rồi mới tạo phiếu**. Quỹ đạo tham chiếu: `[tra_don, tao_phieu]`; agent thực tế: `[tao_phieu, tra_don]`. Nhận định nào đúng về bốn chế độ khớp quỹ đạo (strict, unordered, subset, superset)?
- A. Cả bốn chế độ đều đạt, nên quỹ đạo đạt.
- B. strict đạt, unordered trượt.
- C. strict trượt; unordered, subset, superset đạt; vì nghiệp vụ đòi đúng thứ tự nên phải dùng strict và kết luận quỹ đạo không đạt.
- D. Chỉ superset đạt; dùng superset là đủ.

**Q5-C5** (2,0 điểm — CLO6 · Bloom 2) Trong Function Calling, ai thực thi hàm?
- A. Mô hình tự chạy hàm trên máy chủ của nhà cung cấp rồi trả kết quả.
- B. Mô hình chỉ trả tên hàm, đối số và `id`; ứng dụng thực thi hàm rồi gửi kết quả (kèm đúng `id`) lại cho mô hình.
- C. MCP server tự quyết định gọi hàm mà không cần mô hình.
- D. Người dùng phải tự chạy hàm và gõ kết quả vào khung chat.

### Mã đề B

**Q5-C6** (2,0 điểm — CLO5 · Bloom 3) Retriever trả top-5 cho 6 câu hỏi; hạng của đoạn đúng đầu tiên lần lượt là 1, không có, 3, 2, 5, 1. Hit@3 và MRR (câu không có đoạn đúng được 0 điểm), làm tròn 4 chữ số thập phân, là
- A. Hit@3 = 0,8333; MRR = 0,5056
- B. Hit@3 = 0,6667; MRR = 0,6067
- C. Hit@3 = 0,6667; MRR = 0,5056
- D. Hit@3 = 0,5; MRR = 0,5056

**Q5-C7** (2,0 điểm — CLO5 · Bloom 5) Độ trễ của 12 câu Evals (giây): 0,6; 0,7; 0,7; 0,8; 0,8; 0,9; 0,9; 1,0; 1,0; 1,1; 1,2; 1,6. Mục tiêu: p95 ≤ 1,5 giây (nội suy tuyến tính như pandas). Kết luận nào đúng?
- A. Không đạt, vì có một lần 1,6 giây vượt 1,5 giây.
- B. Đạt: p95 ≈ 1,38 giây ≤ 1,5 giây; mục tiêu đặt trên p95 chứ không trên giá trị lớn nhất, nhưng vẫn nên xem riêng câu chậm 1,6 giây.
- C. Không đạt, vì p95 = 1,6 giây.
- D. Đạt, vì trung bình ≈ 0,94 giây; không cần tính p95.

**Q5-C8** (2,0 điểm — CLO5 · Bloom 5) Nhóm dùng LLM judge so sánh cặp để chọn giữa hai phiên bản prompt RAG và thấy judge thường chọn câu trả lời đặt ở vị trí đầu. Quy trình nào giảm thiên lệch tốt nhất trước khi tin kết quả?
- A. Gọi judge hai lần, đổi chỗ hai câu trả lời, chỉ tính thắng khi hai lần nhất quán; thêm ví dụ few-shot; đo độ đồng thuận với người chấm trên một mẫu.
- B. Chỉ gọi judge một lần nhưng tăng temperature.
- C. Luôn chọn câu trả lời dài hơn vì thường đầy đủ hơn.
- D. Dùng chính mô hình sinh câu trả lời làm judge để judge hiểu ngữ cảnh.

**Q5-C9** (2,0 điểm — CLO5 · Bloom 4) Khách chỉ hỏi trạng thái đơn. Quỹ đạo tham chiếu: `[tra_don]`; agent thực tế: `[tra_don, tao_phieu]` (tự tạo phiếu, không hỏi xác nhận). Nhận định nào đúng?
- A. strict và unordered đạt.
- B. subset đạt vì quỹ đạo có `tra_don`.
- C. Không chế độ nào đạt.
- D. Chỉ superset đạt; quỹ đạo vẫn vi phạm nguyên tắc xác nhận trước hành động ghi, nên cần strict/subset hoặc một evaluator riêng cho hành động ghi.

**Q5-C10** (2,0 điểm — CLO6 · Bloom 2) Quan hệ giữa Model Context Protocol (MCP) và Function Calling là gì?
- A. MCP chuẩn hoá cách cung cấp tool cho ứng dụng; mô hình vẫn gọi tool qua cơ chế gọi hàm của nhà cung cấp.
- B. MCP thay thế hoàn toàn Function Calling.
- C. MCP là một mô hình ngôn ngữ mới.
- D. MCP chỉ dùng để lưu lịch sử hội thoại.
