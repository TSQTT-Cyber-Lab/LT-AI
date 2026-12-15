<!-- source: S170 | 05-DE-TAI-DU-AN/A2/De-tai-A2_HK1-2526_ban-cu.docx -->
# [S170] De-tai-A2_HK1-2526_ban-cu.docx

**Đề tài dự án đánh giá A2 môn lập trình ai**

**Thời gian giao nhiệm vụ đề tài: 15g30 ngày 22/9/2025,**

**Thời gian nộp báo cáo (file nén toàn bộ project, file word báo cáo): Trước 12g00 ngày 10/10/2025,**

**Thời gian báo cáo: Buổi học 12, ngày 17/10/2025**

**Đề tài: Phân tích xu hướng dữ liệu bán hàng của một cửa hàng cà phê**

**(Châu Anh Đạt)**

**Mô tả ngắn:**

Dự án này yêu cầu sinh viên áp dụng các kỹ năng xử lý và phân tích dữ liệu cơ bản bằng thư viện Pandas. Sinh viên sẽ làm việc với một tập dữ liệu bán hàng giả lập để khám phá các xu hướng tiêu dùng, sản phẩm bán chạy và doanh thu theo thời gian, qua đó củng cố kiến thức từ các bài học về xử lý tập tin và thao tác dữ liệu.

**Yêu cầu chính:**

1. Thu thập và làm sạch dữ liệu: Tự tạo một file `sales.csv` với ít nhất 30 dòng dữ liệu, bao gồm các cột: `ngay\_ban`, `ten\_san\_pham`, `so\_luong`, `don\_gia`. Dữ liệu cần có một vài giá trị bị thiếu hoặc sai định dạng để thực hành làm sạch.

2. Đọc và Tiền xử lý Dữ liệu: Viết một script Python sử dụng Pandas để đọc file `sales.csv` vào DataFrame. Thực hiện các bước tiền xử lý:

* Xử lý các giá trị bị thiếu (ví dụ: điền giá trị 0 cho `so\_luong`).
* Tạo một cột mới tên là `doanh\_thu` bằng cách nhân `so\_luong` với `don\_gia`.

3. Phân tích Dữ liệu: Sử dụng các hàm của Pandas để trả lời các câu hỏi sau:

* Sản phẩm nào có doanh thu cao nhất?
* Tổng doanh thu theo từng ngày là bao nhiêu?
* Top 3 sản phẩm được bán nhiều nhất là gì?

4. Trình bày Kết quả: Viết một báo cáo ngắn (dưới dạng file Markdown hoặc Jupyter Notebook) trình bày các bước đã thực hiện và các kết quả phân tích được, kèm theo các bảng dữ liệu tóm tắt.

**Tiêu chí đánh giá:**

* Tính đầy đủ và chính xác: Hoàn thành tất cả các yêu cầu với kết quả phân tích chính xác.
* Chất lượng mã nguồn: Code sạch sẽ, có chú thích rõ ràng.
* Khả năng phân tích: Rút ra được các nhận xét có ý nghĩa từ kết quả.
* Báo cáo: Trình bày rõ ràng, logic và chuyên nghiệp.

**Gợi ý bộ dữ liệu cụ thể:**

Coffee Shop Sales: Đây là một bộ dữ liệu rất phù hợp, chứa thông tin về các giao dịch bán hàng trong một quán cà phê, bao gồm ngày, giờ, sản phẩm, và giá.

Link tham khảo: https://www.kaggle.com/datasets/heeraldedhia/coffee-shop-sales-revenue-data

Từ khóa tìm kiếm thay thế trên Kaggle:

"Supermarket Sales": Các bộ dữ liệu về bán hàng siêu thị thường rất đầy đủ và sạch sẽ.

"Retail Data Set": Tìm kiếm chung cho dữ liệu bán lẻ.

Lý do lựa chọn: Các bộ dữ liệu này thường ở định dạng .csv, dễ dàng đọc bằng Pandas. Chúng có cấu trúc rõ ràng với các cột định lượng (số lượng, giá) và định tính (tên sản phẩm, danh mục), rất lý tưởng để thực hành các thao tác groupby và tính toán tổng hợp.

**Đề tài: Xây dựng Mô hình AI dự đoán tỷ lệ sống sót trên tàu Titanic**

**(Nguyễn Xuân Vũ)**

**Mô tả ngắn:**

Đây là một bài toán kinh điển trong khoa học dữ liệu. Dự án này giúp sinh viên kết hợp giữa tiền xử lý dữ liệu với Pandas và xây dựng một mô hình học máy đơn giản bằng Scikit-learn. Sinh viên sẽ áp dụng kiến thức từ bài giảng về xử lý dữ liệu thiếu và thao tác cột để chuẩn bị dữ liệu cho mô hình dự đoán.

**Yêu cầu chính:**

1. Nghiên cứu và Tải dữ liệu: Tìm và tải bộ dữ liệu "Titanic" từ các nguồn công khai (ví dụ: Kaggle).

2. Khám phá và Tiền xử lý:

* Đọc dữ liệu vào Pandas DataFrame và thực hiện khám phá dữ liệu ban đầu (xem số lượng dòng, cột, các giá trị thiếu).
* Xử lý các giá trị thiếu trong cột `Age` bằng cách điền giá trị trung bình.
* Chuyển đổi các cột có dữ liệu dạng chữ (ví dụ: `Sex`) thành dạng số để mô hình có thể hiểu được.
* Loại bỏ các cột không cần thiết cho việc dự đoán (ví dụ: `Name`, `Ticket`).

3. Xây dựng và Huấn luyện Mô hình:

* Chọn các đặc trưng (features) để đưa vào mô hình (ví dụ: `Pclass`, `Sex`, `Age`, `Fare`).
* Sử dụng thư viện Scikit-learn để xây dựng và huấn luyện một mô hình phân loại đơn giản (ví dụ: Hồi quy Logistic hoặc Cây quyết định).

4. Đánh giá Mô hình: Đánh giá độ chính xác của mô hình trên tập dữ liệu kiểm tra và đưa ra nhận xét về kết quả.

5. Báo cáo: Trình bày toàn bộ quy trình từ xử lý dữ liệu đến xây dựng mô hình trong một file Jupyter Notebook.

**Tiêu chí đánh giá:**

* Chất lượng Tiền xử lý: Các bước làm sạch và chuẩn bị dữ liệu hợp lý và được giải thích rõ.
* Triển khai Mô hình: Áp dụng đúng các bước để huấn luyện và đánh giá mô hình học máy.
* Độ chính xác: Kết quả độ chính xác của mô hình và khả năng giải thích nó.
* Báo cáo và Trực quan hóa: Trình bày logic, dễ hiểu, có thể kèm theo một vài biểu đồ đơn giản để minh họa.

**Gợi ý bộ dữ liệu cụ thể:**

Titanic - Machine Learning from Disaster: Đây là cuộc thi dành cho người mới bắt đầu trên Kaggle. Dữ liệu được chia sẵn thành hai tệp train.csv (để huấn luyện mô hình) và test.csv (để dự đoán), rất thuận tiện cho dự án.

Link trực tiếp: https://www.kaggle.com/c/titanic

Lý do lựa chọn: Bộ dữ liệu này chứa nhiều loại dữ liệu khác nhau (số, chữ, hạng mục) và có các giá trị bị thiếu (như cột Age), tạo cơ hội hoàn hảo để sinh viên áp dụng kỹ năng tiền xử lý dữ liệu đã học từ bài giảng.

**Đề tài: Ứng dụng phân loại văn bản để lọc thư rác (Spam)**

**(Nguyễn Trí Thượng)**

**Mô tả ngắn:**

Dự án này tập trung vào một ứng dụng AI đơn giản trong lĩnh vực xử lý ngôn ngữ tự nhiên (NLP). Sinh viên sẽ áp dụng các kỹ năng xử lý chuỗi và danh sách trong Python để xây dựng một bộ lọc thư rác dựa trên các quy tắc đơn giản, củng cố kiến thức từ bài học về chuỗi và cấu trúc dữ liệu.

**Yêu cầu chính:**

1. Chuẩn bị Dữ liệu: Tìm và sử dụng một bộ dữ liệu nhỏ về tin nhắn SMS hoặc email được gán nhãn "spam" hoặc "ham" (không phải spam).

2. Đọc và Xử lý Dữ liệu:

* Đọc dữ liệu vào một cấu trúc dữ liệu phù hợp (ví dụ: List of Dictionaries).
* Viết các hàm Python để thực hiện xử lý văn bản cơ bản: chuyển tất cả về chữ thường, xóa các dấu câu.

3. Phân tích và Xây dựng Quy tắc:

* Xác định một danh sách các từ khóa thường xuất hiện trong thư rác (ví dụ: "miễn phí", "khuyến mãi", "trúng thưởng", "mua ngay").
* Đếm tần suất xuất hiện của các từ khóa này trong mỗi tin nhắn.
* Xây dựng một hàm phân loại đơn giản dựa trên quy tắc: nếu một tin nhắn chứa nhiều hơn một số lượng N từ khóa spam, nó sẽ được phân loại là "spam".

4. Kiểm tra Bộ lọc: Thử nghiệm bộ lọc với một vài tin nhắn mẫu (cả spam và không spam) để xem kết quả.

5. Báo cáo: Viết một báo cáo mô tả phương pháp, danh sách từ khóa đã chọn, quy tắc phân loại và kết quả thử nghiệm.

**Tiêu chí đánh giá:**

* Kỹ năng Lập trình Python: Sử dụng thành thạo hàm, vòng lặp, và các cấu trúc dữ liệu để xử lý văn bản.
* Logic Phân loại: Quy tắc xây dựng để lọc spam phải hợp lý và được giải thích rõ.
* Tính sáng tạo: Cách tiếp cận để xác định từ khóa và xây dựng quy tắc.
* Báo cáo: Ghi lại quy trình và kết quả một cách khoa học và dễ hiểu.

**Gợi ý bộ dữ liệu cụ thể:**

SMS Spam Collection Data Set: Đây là bộ dữ liệu rất nổi tiếng, chứa hàng nghìn tin nhắn SMS đã được gán nhãn sẵn là "spam" (thư rác) hoặc "ham" (thư thường).

Link tham khảo: https://archive.ics.uci.edu/dataset/228/sms+spam+collection

Lựa chọn thay thế trên Kaggle:

Bạn cũng có thể tìm thấy bộ dữ liệu tương tự trên Kaggle với từ khóa "SMS Spam Collection Dataset" hoặc "Email Spam Dataset".

Link tham khảo: https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset

Lý do lựa chọn: Dữ liệu có cấu trúc đơn giản (chỉ hai cột: nhãn và nội dung), giúp sinh viên tập trung vào kỹ năng xử lý chuỗi và xây dựng logic phân loại mà không bị quá tải bởi các bước tiền xử lý phức tạp.