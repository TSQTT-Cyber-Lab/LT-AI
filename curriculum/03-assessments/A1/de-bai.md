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

Mã đề A dùng cho buổi quiz chính; mã đề B dùng cho lớp thứ hai, cho sinh viên ngồi xen kẽ, hoặc cho buổi làm bù (nếu giảng viên cho làm bù). Hai mã đề cùng ma trận đặc tả: câu thứ $i$ của mã A và câu thứ $i$ của mã B cùng CLO, cùng mức Bloom, cùng chủ đề và cùng số bước suy luận (chủ đề từng cặp ở `spec.json → items[].questions[].topic`). Các phương án của mỗi câu được viết song song về cấu trúc và độ dài (kết luận kèm lý do ở cả phương án đúng lẫn phương án nhiễu), nên độ dài phương án không gợi ý đáp án.

### Hướng dẫn thí sinh (in ở đầu mỗi đề)
- Ghi họ tên, mã sinh viên, mã đề. Khoanh hoặc chọn **một** phương án cho mỗi câu. Không trừ điểm câu sai; câu bỏ trống hoặc chọn từ hai phương án trở lên được 0 điểm.
- Số thập phân viết bằng dấu phẩy (0,5 nghĩa là một nửa).
- Thời gian làm bài: 10 phút tính từ khi giảng viên phát đề.

---

## Q1 — Quiz 1 (tuần 3; phạm vi tuần 1–3; CLO1)

### Mã đề A

**Q1-C1** (2,0 điểm — CLO1 · Bloom 2) Một bạn viết hàm lọc thư rác: nếu tiêu đề chứa "trúng thưởng" thì gắn nhãn spam. Ba tháng sau, kẻ gửi đổi cách viết và hàm bỏ sót nhiều thư. Nhóm khác huấn luyện mô hình từ 50.000 thư đã gán nhãn và huấn luyện lại mỗi tháng. Điều nào giải thích đúng khác biệt giữa hai cách?
- A. Hàm luật chạy chậm hơn vì phải dò từng từ khoá; mô hình chạy nhanh hơn vì không cần đọc nội dung thư.
- B. Hàm luật chỉ áp dụng quy tắc do người viết đặt ra; mô hình rút quy luật từ thư có nhãn và học lại khi có dữ liệu mới.
- C. Mô hình không thể bỏ sót thư rác nào, vì đã được huấn luyện trên hàng chục nghìn thư mẫu có gán nhãn sẵn.
- D. Cả hai cách đều là học máy, vì hàm luật cũng được viết ra từ kinh nghiệm quan sát rất nhiều thư rác nhận được trước đó.

**Q1-C2** (2,0 điểm — CLO1 · Bloom 1) Câu nào mô tả đúng quan hệ giữa AI, Machine Learning (ML) và Deep Learning (DL)?
- A. AI, ML và DL là ba lĩnh vực ngang hàng, mỗi lĩnh vực có thuật toán riêng và không bao trùm nhau.
- B. ML là một kỹ thuật con của DL, vì mọi mô hình học máy đều được xây dựng từ mạng nơ-ron nhiều lớp.
- C. AI là một nhánh nhỏ của ML, chuyên về các hệ thống luật do chuyên gia viết thay cho việc học từ dữ liệu.
- D. ML là nhánh cốt lõi của AI; DL là kỹ thuật nâng cao của ML, dùng mạng nơ-ron nhiều lớp.

**Q1-C3** (2,0 điểm — CLO1 · Bloom 2) Trường muốn nhóm các sinh viên có thói quen học tập giống nhau từ nhật ký truy cập LMS; dữ liệu **chưa có nhãn** nhóm. Chọn loại bài toán và cách làm phù hợp.
- A. Học không giám sát — phân cụm (Clustering)
- B. Học có giám sát — phân loại đậu/rớt
- C. Học có giám sát — hồi quy điểm trung bình
- D. Học không giám sát — giảm chiều bằng PCA

**Q1-C4** (2,0 điểm — CLO1 · Bloom 2) Một mô hình phân loại đạt Accuracy 98% trên tập train và 64% trên tập test. Nhận định và hướng xử lý nào đúng?
- A. Underfitting; nên tăng độ phức tạp của mô hình rồi huấn luyện thêm nhiều epoch trên tập train.
- B. Mô hình tốt; điểm train cao chứng tỏ mô hình đã học đủ, chênh lệch là do tập test quá khó.
- C. Overfitting; kiểm tra rò rỉ dữ liệu, thử regularization, chọn siêu tham số bằng cross-validation.
- D. Overfitting; thử nhiều mức regularization khác nhau và giữ cấu hình cho điểm trên tập test cao nhất.

**Q1-C5** (2,0 điểm — CLO1 · Bloom 2) Hệ thống cảnh báo sinh viên có nguy cơ rớt môn được kiểm trên 100 sinh viên: TP = 4, FP = 1, FN = 6, TN = 89, cho Accuracy 0,93; Precision 0,80; Recall 0,40. Nhận định nào đúng?
- A. Hệ thống bỏ sót 6 trong 10 sinh viên có nguy cơ; Accuracy cao chủ yếu nhờ số mẫu âm (TN) lớn.
- B. Precision 0,80 nghĩa là hệ thống tìm ra được 80% số sinh viên thật sự có nguy cơ rớt môn trong học kỳ.
- C. Recall 0,40 nghĩa là 40% số cảnh báo mà hệ thống đưa ra là cảnh báo nhầm, cần lọc lại bằng tay.
- D. Accuracy 0,93 cao hơn mốc 0,9 nên đã đủ căn cứ để kết luận hệ thống cảnh báo đang hoạt động tốt.

### Mã đề B

**Q1-C6** (2,0 điểm — CLO1 · Bloom 2) Ngân hàng X chấm điểm tín dụng bằng bảng quy tắc do chuyên gia viết; ngân hàng Y huấn luyện mô hình từ lịch sử các khoản vay đã biết kết quả trả nợ. Nhận định nào đúng?
- A. X dùng học máy, vì bảng quy tắc được các chuyên gia đúc kết từ kinh nghiệm cho vay nhiều năm.
- B. Y là lập trình truyền thống, vì nhóm vẫn phải viết mã Python để huấn luyện và chạy mô hình hằng ngày.
- C. Y dùng học máy, vì quy luật được rút ra từ các khoản vay có nhãn; X thực thi quy tắc viết sẵn.
- D. Cả hai đều là học máy, vì đều nhận dữ liệu khách hàng và trả về quyết định có cho vay hay không.

**Q1-C7** (2,0 điểm — CLO1 · Bloom 1) Vai trò của Big Data và IoT trong hệ sinh thái AI là gì?
- A. Big Data là tên gọi khác của Deep Learning; IoT là thư viện huấn luyện mô hình trên thiết bị nhỏ.
- B. Big Data cung cấp dữ liệu lớn, đa dạng để huấn luyện; IoT thu thập dữ liệu thời gian thực qua cảm biến.
- C. IoT là một thuật toán học sâu dành cho cảm biến; Big Data là phần cứng GPU dùng để lưu trữ mô hình.
- D. Big Data thay thế cho thuật toán học máy; IoT chỉ dùng để hiển thị kết quả của mô hình cho người dùng.

**Q1-C8** (2,0 điểm — CLO1 · Bloom 2) Cần giảm 30 đặc trưng điểm số của sinh viên xuống 2 chiều để vẽ biểu đồ, **không dùng nhãn**. Chọn loại bài toán và cách làm.
- A. Học có giám sát — Decision Tree
- B. Học không giám sát — phân cụm 2 nhóm
- C. Học có giám sát — hồi quy tuyến tính
- D. Học không giám sát — giảm chiều PCA

**Q1-C9** (2,0 điểm — CLO1 · Bloom 2) F1 trên tập train là 0,61 và trên tập test là 0,59, trong khi mục tiêu của bài toán là 0,85. Nhận định nào đúng?
- A. Underfitting: mô hình chưa học đủ quy luật ngay cả trên tập train.
- B. Overfitting, vì điểm trên tập test thấp hơn hẳn điểm trên tập train.
- C. Rò rỉ dữ liệu, vì điểm train và điểm test gần nhau một cách bất thường.
- D. Mô hình đạt yêu cầu, vì điểm train và điểm test gần như bằng nhau hoàn toàn.

**Q1-C10** (2,0 điểm — CLO1 · Bloom 2) Mô hình phát hiện giao dịch gian lận được kiểm trên 100 giao dịch: TP = 9, FP = 9, FN = 1, TN = 81, cho Accuracy 0,90; Precision 0,50; Recall 0,90. Nhận định nào đúng?
- A. Mô hình bỏ sót phần lớn giao dịch gian lận, vì Precision chỉ đạt mức 0,50 trên tập kiểm.
- B. Mô hình tìm được 9/10 giao dịch gian lận, nhưng một nửa số cảnh báo là nhầm.
- C. Accuracy 0,90 nghĩa là 90% số cảnh báo gian lận mà mô hình phát ra đều là đúng.
- D. Recall 0,90 nghĩa là 90% tổng số giao dịch trong tập kiểm được mô hình dự đoán đúng.

---

## Q2 — Quiz 2 (tuần 5; phạm vi tuần 4–5; CLO1)

### Mã đề A

**Q2-C1** (2,0 điểm — CLO1 · Bloom 2) Với $\text{ReLU}(x) = \max(0, x)$ và $\sigma(x) = 1/(1 + e^{-x})$, các giá trị $\text{ReLU}(-1{,}5)$, $\text{ReLU}(2)$ và $\sigma(0)$ lần lượt là
- A. 1,5; 2; 0,5
- B. −1,5; 2; 0
- C. 0; 2; 0,5
- D. 0; 2; 1

**Q2-C2** (2,0 điểm — CLO1 · Bloom 2) Vì sao trong vòng lặp huấn luyện PyTorch phải gọi `optimizer.zero_grad()` ở mỗi bước?
- A. Gradient được cộng dồn qua các lần `backward()`; không xoá thì bước cập nhật dùng tổng gradient nhiều batch.
- B. Để đặt lại toàn bộ trọng số của mạng về 0 trước khi tính lượt lan truyền tiến cho batch tiếp theo.
- C. Vì `loss.backward()` sẽ không tính gradient cho bất kỳ tham số nào nếu trước đó chưa gọi `zero_grad()`.
- D. Để optimizer tăng dần learning rate sau mỗi batch, giúp mô hình hội tụ nhanh hơn ở cuối epoch.

**Q2-C3** (2,0 điểm — CLO1 · Bloom 2) Huấn luyện một CNN 20 epoch: loss train giảm đều; loss trên tập kiểm định giảm đến epoch 6 rồi tăng dần. Nhận định và cách làm nào đúng?
- A. Underfitting; cần huấn luyện thêm khoảng 30 epoch nữa để loss kiểm định giảm trở lại.
- B. Overfitting từ khoảng epoch 6; thử từng epoch rồi giữ epoch có accuracy trên tập kiểm thử cao nhất.
- C. Mô hình đang học tốt, vì loss train vẫn giảm đều đến epoch cuối; nên huấn luyện tiếp như cũ.
- D. Overfitting từ khoảng epoch 6; chọn số epoch theo tập kiểm định, giữ tập kiểm thử cho lần đánh giá cuối.

**Q2-C4** (2,0 điểm — CLO1 · Bloom 2) Vì sao tokenization theo subword xử lý từ hiếm tốt hơn tokenization theo từ?
- A. Subword biến mỗi từ thành đúng một token, nên chuỗi token luôn ngắn nhất có thể.
- B. Subword tách từ hiếm thành các mảnh đã có trong từ vựng, nên tránh `<unk>` mà từ vựng không phình to.
- C. Subword tách mọi từ thành từng ký tự riêng lẻ, nên không bao giờ gặp từ ngoài từ vựng.
- D. Subword không cần xây dựng từ vựng trước, vì mô hình tự đoán được nghĩa của từ hiếm từ ngữ cảnh xung quanh.

**Q2-C5** (2,0 điểm — CLO1 · Bloom 2) Vì sao self-attention giúp Transformer nắm được ngữ cảnh xa tốt hơn cách xử lý tuần tự của RNN?
- A. Self-attention dùng các bộ lọc tích chập trượt qua câu, nên bao phủ được những từ nằm xa nhau.
- B. Self-attention chỉ xét token liền trước, nên không bị nhiễu bởi các token ở xa trong câu.
- C. Self-attention tính mức liên quan giữa mọi cặp token cùng lúc, không phải truyền tuần tự từng bước.
- D. Self-attention lưu một trạng thái ẩn và truyền lần lượt qua từng bước, nên nhớ ngữ cảnh lâu hơn.

### Mã đề B

**Q2-C6** (2,0 điểm — CLO1 · Bloom 2) Trong nút perceptron $z = w^Tx + b$, vai trò của $b$ là gì?
- A. Là learning rate, điều khiển độ lớn của mỗi bước cập nhật trọng số trong lúc huấn luyện.
- B. Là hàm kích hoạt phi tuyến, áp lên $w^Tx$ để nút học được các quan hệ không tuyến tính.
- C. Là số nơ-ron của lớp ẩn, quyết định có bao nhiêu tích vô hướng $w^Tx$ được tính ra.
- D. Là hệ số chặn (bias), cộng vào tích vô hướng $w^Tx$ để dịch điểm quyết định của nút.

**Q2-C7** (2,0 điểm — CLO1 · Bloom 2) Theo hướng dẫn của PyTorch, thứ tự đúng của một bước huấn luyện là
- A. `optimizer.step()` → dự đoán → tính loss → `loss.backward()` → `optimizer.zero_grad()`
- B. dự đoán → tính loss → `loss.backward()` → `optimizer.step()` → `optimizer.zero_grad()`
- C. dự đoán → `optimizer.step()` → tính loss → `loss.backward()` → `optimizer.zero_grad()`
- D. `loss.backward()` → dự đoán → tính loss → `optimizer.step()` → `optimizer.zero_grad()`

**Q2-C8** (2,0 điểm — CLO1 · Bloom 2) Sau 15 epoch, loss train và loss kiểm định đều còn cao, gần bằng nhau và gần như không giảm. Nhận định nào đúng?
- A. Underfitting: mô hình chưa học được quy luật ngay cả trên dữ liệu huấn luyện.
- B. Overfitting: cần thêm regularization mạnh hơn nữa để cả hai loss cùng giảm xuống.
- C. Rò rỉ dữ liệu: tập kiểm định đã bị lẫn vào tập train nên hai loss gần bằng nhau.
- D. Mô hình đã tối ưu, vì loss train và loss kiểm định bằng nhau và ổn định qua các epoch.

**Q2-C9** (2,0 điểm — CLO1 · Bloom 2) Tokenization theo ký tự không sinh `<unk>`. Nhược điểm chính của cách này là gì?
- A. Từ vựng phình rất lớn, vì mỗi tổ hợp ký tự mới lại cần thêm một mục riêng trong bảng.
- B. Không biểu diễn được chữ tiếng Việt có dấu, vì dấu thanh không phải là ký tự riêng.
- C. Chuỗi token dài hơn nhiều và mỗi ký tự mang ít nghĩa, nên hiệu năng thường kém.
- D. Mỗi từ chưa gặp lúc huấn luyện đều bị thay bằng `<unk>`, làm mất thông tin.

**Q2-C10** (2,0 điểm — CLO1 · Bloom 2) So với RNN, vì sao Transformer huấn luyện được song song trên toàn bộ các token của một câu?
- A. Self-attention tính quan hệ giữa mọi cặp token bằng phép tính ma trận, không chờ trạng thái của bước trước.
- B. Transformer bỏ qua hoàn toàn thứ tự từ trong câu, nên các token được xử lý độc lập, không hề liên hệ với nhau.
- C. Transformer chỉ dùng các lớp tích chập cục bộ, nên mỗi vị trí chỉ phụ thuộc vào vài token lân cận.
- D. RNN có nhiều tham số hơn Transformer, nên phải chia nhỏ và chạy tuần tự cho vừa bộ nhớ GPU.

---

## Q3 — Quiz 3 (tuần 7; phạm vi tuần 6–7; CLO3)

### Mã đề A

**Q3-C1** (2,0 điểm — CLO3 · Bloom 3) Prompt gốc: *"Tóm tắt email khiếu nại này, đừng viết dài."* Phương án viết lại nào có đủ 4 thành phần (Mục tiêu, Ngữ cảnh/Vai trò, Dữ liệu đầu vào, Định dạng đầu ra) và dùng ràng buộc khẳng định?
- A. "Bạn là nhân viên chăm sóc khách hàng. Tóm tắt email khiếu nại dưới đây thật ngắn cho bộ phận kỹ thuật, đừng dài dòng, đừng dùng thuật ngữ. Email: <<<…>>>."
- B. "Hãy tóm tắt email khiếu nại dưới đây để chuyển cho bộ phận kỹ thuật xử lý. Email: <<<…>>>. Đừng viết quá 2 câu cho mỗi ý và đừng bỏ sót bất kỳ ý quan trọng nào."
- C. "Bạn là chuyên gia chăm sóc khách hàng hàng đầu với 20 năm kinh nghiệm. Hãy tóm tắt thật đầy đủ email khiếu nại để chuyển cho bộ phận kỹ thuật, trả về kết quả dưới dạng JSON."
- D. "Bạn là nhân viên chăm sóc khách hàng. Tóm tắt email khiếu nại dưới đây cho bộ phận kỹ thuật. Email: <<<…>>>. Trả về JSON có khoá `van_de`, `yeu_cau`, mỗi khoá tối đa 2 câu."

**Q3-C2** (2,0 điểm — CLO3 · Bloom 3) Hàm kiểm tra đầu ra có ba tầng: (1) `json.loads`, (2) lớp Pydantic, (3) quy tắc nghiệp vụ. LLM trả về chuỗi `Đây là kết quả: {"muc_do": 2}`. Chuỗi này bị chặn ở đâu?
- A. Qua cả ba tầng, vì trong chuỗi có một đối tượng JSON hợp lệ chứa trường `muc_do`.
- B. Tầng 1: `json.loads` báo lỗi ở dòng 1, cột 1, vì chuỗi mở đầu bằng chữ, không phải giá trị JSON.
- C. Tầng 2: Pydantic báo lỗi vì chuỗi còn thiếu các trường bắt buộc khác của lớp đã khai báo trong mã.
- D. Tầng 3: quy tắc nghiệp vụ chặn lại vì giá trị `muc_do = 2` nằm ngoài miền cho phép.

**Q3-C3** (2,0 điểm — CLO3 · Bloom 2) Một ứng dụng dùng cùng một LLM, đã bật lấy mẫu (`do_sample=True`), cho hai việc: (1) trả lời câu hỏi về quy chế học vụ, cần câu trả lời ổn định giữa các lần hỏi; (2) gợi ý 10 khẩu hiệu cho ngày hội tuyển sinh, cần nhiều ý khác nhau. Cách đặt temperature nào hợp lý?
- A. Việc (1) dùng temperature thấp (khoảng 0,2) cho phân phối nhọn hơn; việc (2) dùng temperature cao hơn (khoảng 1,0) cho đầu ra đa dạng.
- B. Việc (1) dùng temperature cao (khoảng 1,3) để mô hình cân nhắc nhiều phương án; việc (2) dùng temperature thấp (0,2) cho ý sắc nét.
- C. Cả hai việc dùng temperature 1,3, vì temperature cao giúp mô hình suy luận nhanh hơn và trả lời chính xác hơn ở mọi tác vụ.
- D. Cả hai việc dùng temperature 0,2, vì temperature không ảnh hưởng độ đa dạng của đầu ra mà chỉ thay đổi độ dài câu trả lời.

**Q3-C4** (2,0 điểm — CLO3 · Bloom 3) Xác suất của 4 token kế tiếp là [0,50; 0,25; 0,15; 0,10]. Áp dụng top-p = 0,7 (giữ nhóm token nhỏ nhất có tổng xác suất tích luỹ đạt 0,7) rồi chuẩn hoá lại. Kết quả là
- A. Giữ 1 token: [1,0; 0; 0; 0]
- B. Giữ 3 token: [0,5556; 0,2778; 0,1667; 0]
- C. Giữ 2 token: [0,6667; 0,3333; 0; 0]
- D. Giữ 2 token, chưa chuẩn hoá: [0,50; 0,25; 0; 0]

**Q3-C5** (2,0 điểm — CLO3 · Bloom 2) Với một mô hình mà `generation_config.json` không đặt tham số giải mã nào (dùng mặc định của thư viện), lệnh `model.generate(**inputs, temperature=1.2)` được chạy 5 lần trên cùng một đầu vào, và **cả 5 lần đều cho ra văn bản giống hệt nhau**. Nguyên nhân là gì?
- A. Temperature 1,2 còn quá nhỏ; phải đặt từ 2,0 trở lên thì các lần chạy mới khác nhau.
- B. Phải đặt thêm `num_beams=1` thì temperature mới có tác dụng lên bước chọn token.
- C. Hàm `generate()` luôn tất định; muốn lấy mẫu phải tự viết một vòng lặp sinh token riêng.
- D. Chưa đặt `do_sample=True` nên vẫn là Greedy; temperature chỉ có tác dụng khi lấy mẫu.

### Mã đề B

**Q3-C6** (2,0 điểm — CLO3 · Bloom 3) Prompt: *"Bạn là trợ lý tuyển sinh. Hãy trích ngành và tổ hợp xét tuyển từ tin nhắn sau của thí sinh: <<<…>>>."* Kết quả cần được chương trình Python đọc tự động. Cần bổ sung gì?
- A. Thêm câu "Đừng trả lời sai và đừng bỏ sót thông tin" vào cuối prompt để mô hình cẩn thận hơn.
- B. Thêm định dạng đầu ra, ví dụ JSON có khoá `nganh` (chuỗi) và `to_hop` (danh sách chuỗi).
- C. Đổi vai trò thành "chuyên gia tuyển sinh hàng đầu thế giới" để mô hình trả lời chính xác hơn.
- D. Thêm 20 ví dụ few-shot đều cùng ngành Công nghệ thông tin để mô hình nắm cách trích xuất.

**Q3-C7** (2,0 điểm — CLO3 · Bloom 3) Lớp Pydantic khai báo `muc_do: int` (không ràng buộc khoảng); quy tắc nghiệp vụ yêu cầu 1 ≤ `muc_do` ≤ 3. LLM bật structured output trả về `{"muc_do": 9, ...}`, đủ các trường khác và đúng kiểu. Chuỗi này bị chặn ở đâu trong ba tầng (1) `json.loads`, (2) Pydantic, (3) quy tắc nghiệp vụ?
- A. Tầng 1, vì giá trị 9 nằm ngoài miền nên chuỗi không còn là JSON hợp lệ về mặt cú pháp.
- B. Tầng 2, vì Pydantic tự suy ra miền 1–3 từ tên trường `muc_do` và từ các ví dụ mẫu.
- C. Tầng 3; structured output và kiểu `int` bảo đảm cú pháp, kiểu, không bảo đảm đúng nghiệp vụ.
- D. Không bị chặn, vì structured output đã bảo đảm đầu ra đúng cả cú pháp lẫn nghĩa nghiệp vụ của trường.

**Q3-C8** (2,0 điểm — CLO3 · Bloom 2) Logits của 3 token là [2; 1; 0]. Trước softmax, logits được chia cho temperature $T$. So với $T = 1$, khi lấy mẫu với $T = 0{,}5$ thì phân phối thay đổi thế nào?
- A. Phẳng hơn: xác suất token đầu giảm từ khoảng 0,67 xuống 0,51, đầu ra đa dạng hơn.
- B. Không đổi: temperature chỉ đổi giá trị logits, còn xác suất sau softmax giữ nguyên.
- C. Nhọn hơn nhưng đảo thứ tự: token thứ hai trở thành token có xác suất cao nhất.
- D. Nhọn hơn: xác suất token đầu tăng từ khoảng 0,67 lên 0,87, đầu ra ổn định hơn.

**Q3-C9** (2,0 điểm — CLO3 · Bloom 3) Xác suất của 4 token là [0,40; 0,30; 0,20; 0,10]. Áp dụng top-p = 0,8 (giữ nhóm token nhỏ nhất có tổng xác suất tích luỹ đạt 0,8) rồi chuẩn hoá lại. Kết quả là
- A. Giữ 3 token: [0,4444; 0,3333; 0,2222; 0]
- B. Giữ 2 token: [0,5714; 0,4286; 0; 0]
- C. Giữ 3 token, chưa chuẩn hoá: [0,40; 0,30; 0,20; 0]
- D. Giữ cả 4 token như ban đầu: [0,40; 0,30; 0,20; 0,10]

**Q3-C10** (2,0 điểm — CLO3 · Bloom 2) Lệnh `model.generate(**inputs, do_sample=True, temperature=0.8, top_k=1)` được chạy 5 lần trên cùng một đầu vào, và **cả 5 lần đều cho ra văn bản giống hệt nhau**. Nguyên nhân là gì?
- A. Temperature 0,8 nhỏ hơn 1 nên `generate()` tự tắt lấy mẫu và chuyển sang Beam Search.
- B. `top_k=1` chỉ giữ token có xác suất cao nhất, nên lấy mẫu luôn ra token đó như Greedy.
- C. Khi đặt `do_sample=True`, thư viện tự cố định seed nên mọi lần chạy đều giống nhau.
- D. `top_k=1` chỉ loại đúng một token khỏi từ vựng, nên phân phối gần như không thay đổi.

---

## Q4 — Quiz 4 (tuần 10; phạm vi tuần 9–10; CLO4)

### Mã đề A

**Q4-C1** (2,0 điểm — CLO4 · Bloom 2) Nhận định nào về LoRA là đúng?
- A. LoRA đóng băng trọng số gốc, chỉ huấn luyện cặp ma trận hạng thấp; gộp $W = W_0 + BA$ thì suy luận như mô hình gốc.
- B. LoRA cập nhật toàn bộ trọng số gốc với learning rate rất nhỏ, nên tốn ít bộ nhớ GPU hơn hẳn so với fine-tune toàn phần.
- C. LoRA thêm các lớp mới vào mô hình, nên sau khi huấn luyện luôn suy luận nhanh hơn mô hình gốc ban đầu.
- D. LoRA chỉ dùng được khi trọng số gốc đã lượng tử hoá 4-bit, nếu không bộ nhớ GPU sẽ không đủ để huấn luyện.

**Q4-C2** (2,0 điểm — CLO4 · Bloom 3) Một bạn đổi `r` từ 8 lên 16 nhưng giữ `lora_alpha = 32` (cấu hình mặc định, không bật rsLoRA). Hệ số co giãn `lora_alpha/r` thay đổi thế nào và hệ quả là gì?
- A. Từ 4 lên 8; nhánh LoRA mạnh gấp đôi, nên lần chạy với `r = 16` chắc chắn cho kết quả tốt hơn.
- B. Không đổi; hệ số chỉ phụ thuộc `lora_alpha`, nên so hai lần chạy là thấy đúng tác động của `r`.
- C. Từ 0,25 lên 0,5; nhánh LoRA mạnh gấp đôi, nên cần giảm learning rate đi một nửa cho cân bằng.
- D. Từ 4 xuống 2; nhánh LoRA bị thu nhỏ một nửa, nên so hai lần chạy không tách được tác động của `r`.

**Q4-C3** (2,0 điểm — CLO4 · Bloom 2) Một sinh viên muốn chạy mô hình 7 tỷ tham số ở định dạng BF16 (2 byte/tham số) bằng LM Studio trên laptop 16 GB RAM, không có GPU rời. Mô hình không nạp được. Giải thích nào đúng nhất?
- A. LM Studio phải kết nối máy chủ của nhà phát triển để kích hoạt mô hình, nên laptop ngoại tuyến không nạp được.
- B. Riêng trọng số đã cần khoảng 14 GB, cộng hệ điều hành và KV cache là vượt 16 GB; nên dùng bản lượng tử hoá 4-bit.
- C. Mô hình 7 tỷ tham số chỉ chạy được qua API trả phí theo token, vì máy cá nhân không có dữ liệu huấn luyện gốc.
- D. BF16 chỉ là định dạng dùng khi huấn luyện, nên phải fine-tune lại bằng LoRA trước khi nạp mô hình để suy luận.

**Q4-C4** (2,0 điểm — CLO4 · Bloom 4) Một công ty bảo hiểm muốn trợ lý trả lời theo biểu phí cập nhật **hằng tuần** và luôn trả lời theo **một mẫu cố định** gồm 3 mục. Phương án nào có lập luận đúng nhất?
- A. Fine-tune LoRA lại mỗi tuần trên biểu phí mới, vì fine-tune là cách tốt nhất để mô hình biết được tài liệu mới.
- B. Fine-tune toàn phần một lần trên biểu phí hiện tại, vì mẫu trả lời cố định là yêu cầu quan trọng hơn biểu phí.
- C. Dùng RAG cho biểu phí vì tri thức đổi hằng tuần; dùng prompt có đầu ra cấu trúc hoặc LoRA cho mẫu trả lời cố định.
- D. Đưa toàn bộ biểu phí cũ vào một prompt dài và tăng temperature để mô hình tự linh hoạt với biểu phí của tuần mới.

**Q4-C5** (2,0 điểm — CLO4 · Bloom 4) Số liệu giả định: chi phí API tỉ lệ thuận với tải, 120 USD/tháng ở mức 2.000 yêu cầu/ngày; máy cục bộ có chi phí cố định 300 USD/tháng và đủ năng lực tới 8.000 yêu cầu/ngày. Dữ liệu không bị ràng buộc phải ở nội bộ. Nhận định nào có căn cứ?
- A. Hoà vốn ở 5.000 yêu cầu/ngày: dưới mức này API rẻ hơn; trên 5.000 đến 8.000 thì máy cục bộ rẻ hơn.
- B. Hoà vốn ở mức 2.500 yêu cầu/ngày: dưới mức này API rẻ hơn; trên 2.500 đến 8.000 thì máy cục bộ rẻ hơn.
- C. Máy cục bộ luôn rẻ hơn ở mọi mức tải, vì chạy cục bộ không trả phí theo từng token cho nhà cung cấp.
- D. API luôn rẻ hơn ở mọi mức tải, vì chi phí API ở mức 2.000 yêu cầu/ngày thấp hơn hẳn 300 USD/tháng của máy.

### Mã đề B

**Q4-C6** (2,0 điểm — CLO4 · Bloom 2) Nhóm chỉ có một GPU 24 GB VRAM và muốn tinh chỉnh một mô hình 13 tỷ tham số cho thuật ngữ y khoa; riêng trọng số BF16 của mô hình đã cần khoảng 26 GB. Phương án tinh chỉnh nào khả thi và vì sao?
- A. Fine-tune toàn phần ở BF16, vì chỉ cần giảm batch size xuống 1 là trọng số, gradient và optimizer vừa 24 GB.
- B. LoRA trên trọng số BF16, vì LoRA đóng băng trọng số gốc nên phần trọng số 26 GB không cần nạp lên GPU nữa.
- C. QLoRA: nạp trọng số gốc ở 4-bit (khoảng 7 GB) rồi chỉ huấn luyện các ma trận hạng thấp, nên vừa 24 GB.
- D. Bỏ tinh chỉnh, chỉ tăng temperature khi suy luận để mô hình tự dùng thuật ngữ y khoa linh hoạt hơn.

**Q4-C7** (2,0 điểm — CLO4 · Bloom 3) Cấu hình đang dùng: `r = 16`, `lora_alpha = 32` (không bật rsLoRA). Nhóm muốn tăng `r` lên 64 nhưng giữ nguyên hệ số co giãn `lora_alpha/r` để so sánh công bằng. Cần đặt `lora_alpha` bằng bao nhiêu?
- A. `lora_alpha = 128`, để `lora_alpha/r` vẫn bằng 2 như cấu hình cũ.
- B. `lora_alpha = 32`, giữ nguyên, vì hệ số chỉ phụ thuộc `lora_alpha`.
- C. `lora_alpha = 64`, vì đặt bằng đúng `r` là giữ nguyên độ lớn cập nhật.
- D. `lora_alpha = 8`, vì phải giảm 4 lần khi `r` tăng lên 4 lần.

**Q4-C8** (2,0 điểm — CLO4 · Bloom 2) Tăng độ dài ngữ cảnh khi nạp mô hình (`--context-length`) từ 4.096 lên 16.384 token. Bộ nhớ KV cache thay đổi thế nào?
- A. Không đổi, vì KV cache nằm sẵn trong tệp GGUF và kích thước tệp GGUF không đổi.
- B. Tăng 16 lần, vì KV cache tăng theo bình phương số token ngữ cảnh được cấp phát khi nạp mô hình.
- C. Giảm, vì mô hình chia ngữ cảnh dài thành nhiều đoạn nhỏ rồi xử lý lần lượt.
- D. Tăng khoảng 4 lần, vì KV cache tăng tuyến tính theo số token ngữ cảnh được cấp phát.

**Q4-C9** (2,0 điểm — CLO4 · Bloom 4) Một bệnh viện cần trợ lý tóm tắt bệnh án; quy định nội bộ: dữ liệu bệnh án **không được rời mạng nội bộ**; tải khoảng 300 yêu cầu/ngày. Lập luận nào đúng?
- A. Chọn API thương mại gói trả phí vì rẻ nhất; điều khoản gói trả phí bảo đảm dữ liệu không rời khỏi mạng nội bộ.
- B. Chọn phương án có điểm trung bình có trọng số cao nhất về chi phí, chất lượng; không cần xét riêng ràng buộc.
- C. Chọn API gói miễn phí vì tải chỉ 300 yêu cầu/ngày; ẩn tên bệnh nhân trước khi gửi đi là đủ đáp ứng quy định.
- D. Ràng buộc cứng nên loại API bên ngoài trước; chọn LLM cục bộ, rồi mới so chi phí, chất lượng phần còn lại.

**Q4-C10** (2,0 điểm — CLO4 · Bloom 4) Số liệu giả định: tải 8.000 yêu cầu/ngày; API tốn 400 USD/tháng ở tải này; một máy cục bộ tốn 350 USD/tháng nhưng chỉ phục vụ tối đa 6.000 yêu cầu/ngày. Không có ràng buộc dữ liệu nội bộ. Nhận định nào có căn cứ?
- A. Chọn cục bộ vì 350 USD/tháng thấp hơn 400 USD/tháng của API, dù tải vượt năng lực một máy.
- B. Cần 2 máy cục bộ (700 USD/tháng) nên API rẻ hơn ở tải này; kết luận đổi nếu có ràng buộc dữ liệu.
- C. Chọn cục bộ vì chỉ cần tăng độ dài ngữ cảnh lên 16.384 token là một máy phục vụ đủ 8.000 yêu cầu/ngày.
- D. Hai phương án có chi phí bằng nhau khi tính thêm điện năng, nên chọn phương án nào cũng có căn cứ.

---

## Q5 — Quiz 5 (tuần 13; phạm vi tuần 11–13; CLO5, một câu CLO6)

### Mã đề A

**Q5-C1** (2,0 điểm — CLO5 · Bloom 3) Retriever trả top-5 cho 5 câu hỏi; hạng của đoạn đúng đầu tiên lần lượt là 2, 1, 4, không có, 1. Hit@3 và MRR (quy ước: câu không có đoạn đúng được 0 điểm) là
- A. Hit@3 = 0,8; MRR = 0,55
- B. Hit@3 = 0,6; MRR = 0,6875
- C. Hit@3 = 0,6; MRR = 0,55
- D. Hit@3 = 0,6; MRR = 0,50

**Q5-C2** (2,0 điểm — CLO5 · Bloom 5) Độ trễ của 10 câu Evals (giây): 0,8; 0,9; 1,0; 1,0; 1,1; 1,1; 1,2; 1,3; 1,4; 5,2. Mục tiêu của nhóm: p95 ≤ 2 giây (p95 tính bằng nội suy tuyến tính như pandas). Kết luận và việc làm tiếp theo nào hợp lý nhất?
- A. Đạt, vì trung bình 1,5 giây ≤ 2 giây; báo cáo trung bình là đủ, không cần xem riêng từng câu chậm.
- B. Không đạt, vì p95 ≈ 3,49 giây > 2 giây; xem riêng câu 5,2 giây để tìm nguyên nhân rồi đo lại.
- C. Đạt, vì p50 = 1,1 giây ≤ 2 giây; câu 5,2 giây là ngoại lệ nên bỏ hẳn khỏi bộ Evals cho gọn.
- D. Không đạt, vì p95 = 5,2 giây; nới mục tiêu lên p95 ≤ 6 giây để lần đo sau đạt được.

**Q5-C3** (2,0 điểm — CLO5 · Bloom 5) Giảng viên và một LLM judge chấm độc lập 20 câu trả lời (đạt/không đạt): giảng viên cho 16 đạt, 4 không đạt; judge cho 19 đạt, 1 không đạt; tỷ lệ khớp 0,85; Cohen's kappa ≈ 0,35. Kết luận nào có căn cứ?
- A. Judge dễ dãi: κ ≈ 0,35 dưới mốc 0,8; 3/4 câu giảng viên chấm trượt bị judge cho đạt; sửa prompt judge rồi đo lại.
- B. Judge thay được người chấm, vì tỷ lệ khớp 85% cao hơn mốc 80% mà các nghiên cứu về LLM judge thường báo cáo.
- C. Kappa thấp chứng tỏ giảng viên chấm sai, vì judge nhất quán hơn khi cho 19/20 câu cùng một kết quả là đạt.
- D. Bỏ qua kappa, chỉ báo cáo tỷ lệ "đạt" do judge chấm, vì kappa chỉ dùng khi có từ ba người chấm trở lên.

**Q5-C4** (2,0 điểm — CLO5 · Bloom 4) Quy trình chăm sóc khách hàng bắt buộc **tra cứu đơn trước rồi mới tạo phiếu**. Quỹ đạo tham chiếu: `[tra_don, tao_phieu]`; agent thực tế: `[tao_phieu, tra_don]`. Nhận định nào đúng về bốn chế độ khớp quỹ đạo (strict, unordered, subset, superset)?
- A. Cả bốn chế độ đều đạt vì agent gọi đủ hai tool; quỹ đạo đạt, có thể dùng unordered cho quy trình này.
- B. strict đạt, unordered trượt vì thứ tự gọi khác tham chiếu; quỹ đạo đạt khi chấm theo chế độ strict.
- C. Chỉ superset đạt vì agent gọi ít nhất các tool tham chiếu; dùng superset là đủ cho quy trình này.
- D. strict trượt; unordered, subset, superset đạt; nghiệp vụ đòi đúng thứ tự nên dùng strict, quỹ đạo không đạt.

**Q5-C5** (2,0 điểm — CLO6 · Bloom 2) Trong Function Calling, ai thực thi hàm?
- A. Mô hình tự chạy hàm trên máy chủ của nhà cung cấp rồi trả kết quả cuối cùng cho ứng dụng.
- B. MCP server tự quyết định gọi hàm nào và tự chạy hàm đó mà không cần đến mô hình.
- C. Mô hình trả tên hàm, đối số và `id`; ứng dụng chạy hàm rồi gửi kết quả kèm đúng `id` lại.
- D. Người dùng phải tự chạy hàm trên máy của mình và gõ kết quả vào khung chat cho mô hình.

### Mã đề B

**Q5-C6** (2,0 điểm — CLO5 · Bloom 3) Retriever trả top-5 cho 5 câu hỏi; hạng của đoạn đúng đầu tiên lần lượt là 1, không có, 5, 2, 1. Hit@3 và MRR (quy ước: câu không có đoạn đúng được 0 điểm) là
- A. Hit@3 = 0,6; MRR = 0,675
- B. Hit@3 = 0,6; MRR = 0,50
- C. Hit@3 = 0,8; MRR = 0,54
- D. Hit@3 = 0,6; MRR = 0,54

**Q5-C7** (2,0 điểm — CLO5 · Bloom 5) Độ trễ của 12 câu Evals (giây): 0,6; 0,7; 0,7; 0,8; 0,8; 0,9; 0,9; 1,0; 1,0; 1,1; 1,2; 1,6. Mục tiêu: p95 ≤ 1,5 giây (nội suy tuyến tính như pandas). Kết luận và việc làm tiếp theo nào hợp lý nhất?
- A. Không đạt, vì có một lần 1,6 giây vượt ngưỡng; phải tối ưu cho đến khi mọi câu đều dưới 1,5 giây.
- B. Không đạt, vì p95 bằng giá trị lớn nhất 1,6 giây; cần giảm độ trễ toàn hệ thống trước khi chạy.
- C. Đạt, vì p95 ≈ 1,38 giây ≤ 1,5 giây; vẫn nên xem riêng câu 1,6 giây trước khi tăng tải thực tế.
- D. Không đạt, vì trung bình ≈ 0,94 giây lệch xa p95, chứng tỏ độ trễ không ổn định giữa các câu hỏi.

**Q5-C8** (2,0 điểm — CLO5 · Bloom 5) Giảng viên và một LLM judge chấm độc lập 40 câu trả lời (đạt/không đạt): giảng viên cho 20 đạt, 20 không đạt; judge cho 21 đạt, 19 không đạt; hai bên khớp ở 37 câu (tỷ lệ khớp 0,925); Cohen's kappa = 0,85. Kết luận nào có căn cứ?
- A. Chưa dùng được, vì tỷ lệ khớp 0,925 vẫn dưới 1; judge chỉ thay được người chấm khi khớp đủ 100%.
- B. Judge thiên lệch, vì kappa 0,85 thấp hơn tỷ lệ khớp 0,925; hai số lệch nhau là dấu hiệu chấm sai.
- C. Đồng thuận tốt: κ = 0,85 trên mốc 0,8; dùng judge cho vòng Evals này, vẫn kiểm lại mẫu định kỳ.
- D. Không kết luận được, vì kappa chỉ có nghĩa khi hai bên cho số câu "đạt" bằng nhau tuyệt đối.

**Q5-C9** (2,0 điểm — CLO5 · Bloom 4) Khách chỉ hỏi trạng thái đơn. Quỹ đạo tham chiếu: `[tra_don]`; agent thực tế: `[tra_don, tao_phieu]` (tự tạo phiếu, không hỏi xác nhận). Nhận định nào đúng?
- A. Chỉ superset đạt; quỹ đạo vẫn vi phạm nguyên tắc xác nhận trước hành động ghi, cần evaluator riêng.
- B. strict và unordered đều đạt, vì `tra_don` được gọi đúng ở vị trí đầu tiên như quỹ đạo tham chiếu.
- C. subset đạt, vì quỹ đạo thực tế có chứa `tra_don`; việc tạo thêm phiếu không ảnh hưởng kết quả.
- D. Không chế độ nào đạt, vì quỹ đạo thực tế dài hơn tham chiếu nên bị loại ở mọi chế độ so khớp.

**Q5-C10** (2,0 điểm — CLO6 · Bloom 2) Quan hệ giữa Model Context Protocol (MCP) và Function Calling là gì?
- A. MCP thay thế hoàn toàn Function Calling, nên mô hình không còn phải trả tên hàm và đối số nữa.
- B. MCP chuẩn hoá cách cung cấp tool cho ứng dụng; mô hình vẫn gọi tool qua cơ chế gọi hàm.
- C. MCP là một mô hình ngôn ngữ mới, được huấn luyện riêng để chọn và gọi đúng các tool.
- D. MCP chỉ dùng để lưu lịch sử hội thoại, còn việc gọi tool hoàn toàn do Function Calling.
