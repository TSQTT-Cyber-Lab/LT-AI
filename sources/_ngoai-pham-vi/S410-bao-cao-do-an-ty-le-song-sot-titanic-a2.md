<!-- source: S410 | 90-LUU-TRU/HK1-2025-2026/Bai-nop-sinh-vien/A2/Nguyễn Xuân Vũ_74803_assignsubmission_file/Báo cáo đồ án tỷ lệ sống sót titanic (A2).docx -->
# [S410] Báo cáo đồ án tỷ lệ sống sót titanic (A2).docx

TRƯỜNG : Đại học Thái Bình Dương

Khoa : Công nghệ thông tin & Bán dẫn

**BÁO CÁO ĐỒ ÁN MÔN HỌC**

Đề tài: Xây dựng Mô hình AI dự đoán tỷ lệ sống sót trên tàu Titanic

Giảng viên hướng dẫn: Phan Thanh Sơn

Sinh viên thực hiện : Nguyễn Xuân Vũ

MSSV : 230440

Lớp : DTTA1

**KHÁNH HOÀ - 2025**

**LỜI CAM ĐOAN**

Tôi xin cam đoan đồ án cơ sở mang đề tài “**Xây dựng mô hình AI dự đoán tỷ lệ sống sót trên tàu Titanic**” là công trình nghiên cứu của tôi.

Tôi đã tự đọc, dịch, tổng hợp các thông tin liên quan đến đề tài và được hoàn thành dưới sự hướng dẫn của TS. Phan Thanh Sơn.

Toàn bộ thông tin liên quan đến số liệu, tài liệu tham khảo trong đồ án đều được thu thập và sử dụng một cách trung thực cũng như trích dẫn đầy đủ tên các tác giả.

Kết quả nghiên cứu được hoàn thành trong đồ án cơ sở không hề sao chép từ bất cứ một công trình nghiên cứu nào khác đã từng được công bố ở bất cứ nơi nào khác trước đây.

**LỜI CẢM ƠN**

Lời đầu tiên em xin gửi lời cảm ơn chân thành đến Thầy TS. Phan Thanh Sơn là người hướng dẫn em thực hiện đồ án cơ sở này. Thầy là người trực tiếp hướng dẫn, gợi ý đồ án và tận tình dẫn dắt cho em trong suốt thời gian thực hiện đồ án cơ sở. Nếu không có sự chỉ bảo nhiệt tình và sự theo dõi sát sao, chắc chắn em không thể hoàn thành đồ án này.

Em cũng xin gửi lời cảm ơn quý thầy, cô trong khoa Công nghệ thông tin và Bán dẫn, Trường Đại học Thái Bình Dương đã giảng dạy, truyền thụ cho em những kiến thức và kinh nghiệm quý báu trong suốt những năm theo học tại trường.

Tuy nhiên, với vốn kiến thức còn hạn hẹp, khả năng áp dụng vào thực tiễn chưa được nhiều, quá trình thực hiện đồ án cơ sở của em không thể tránh khỏi những thiếu sót. Em rất mong nhận được những đóng góp, ý kiến của quý thầy, cô để em không ngừng trau dồi kiến thức, hoàn chỉnh khoá luận với kết quả tốt nhất.

Cuối cùng em xin chúc quý Thầy Cô và toàn thể cán bộ, nhân viên trong Trường Đại học Thái Bình Dương dồi dào sức khỏe và thành công trong công việc.

Xin trân thành cảm ơn!

**MỤC LỤC**

**LỜI CAM ĐOAN** ................................................................................................................... i

**LỜI CẢM ƠN** ........................................................................................................................ ii

**MỤC LỤC** ............................................................................................................................. iii

**DANH MỤC BẢNG** ............................................................................................................ iv

**MỞ ĐẦU** ................................................................................................................................. 1

1. Tính cấp thiết ................................................................................................................. 1
2. Mục đích nghiên cứu .................................................................................................... 1
3. Đối tượng nghiên cứu ................................................................................................... 2
4. Phạm vi nghiên cứu ..................................................................................................... 2
5. Phương pháp nghiên cứu .............................................................................................. 2
6. Kết cấu đồ án .............................................................................................................. 3

**Chương 1: TỔNG QUAN VỀ KHOA HỌC DỮ LIỆU VÀ BÀI TOÁN DỰ ĐOÁN** ...... 4 1.1. Giới thiệu về Khoa học Dữ liệu ..................................................................................... 4 1.2. Bài toán phân loại trong Học máy ................................................................................ 5 1.3. Mô hình Hồi quy Logistic (Logistic Regression) .......................................................... 6

**Chương 2: PHÂN TÍCH DỮ LIỆU VÀ XÂY DỰNG MÔ HÌNH** .................................. 7 2.1. Khám phá và Phân tích dữ liệu (EDA) ......................................................................... 7 2.2. Tiền xử lý dữ liệu ........................................................................................................ 8 2.3. Xây dựng mô hình ....................................................................................................... 9

**Chương 3: KẾT QUẢ THỬ NGHIỆM VÀ ĐÁNH GIÁ** .................................................. 10 3.1. Kết quả thử nghiệm ................................................................................................... 10 3.2. Đánh giá chi tiết ........................................................................................................ 10

**KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN** ......................................................................... 12

1. Kết quả đạt được ........................................................................................................ 12
2. Hạn chế ..................................................................................................................... 12
3. Hướng phát triển ........................................................................................................ 13

**TÀI LIỆU THAM KHẢO .................................................................................................... 14**

**DANH MỤC BẢNG**

**Bảng 2.1:** Thống kê sống sót theo Giới tính ..................................................................... 7

**Bảng 2.2:** Thống kê sống sót theo Hạng vé ....................................................................... 8

**Bảng 3.1: Ma trận nhầm lẫn kết quả dự đoán .................................................................. 11**

**MỞ ĐẦU**

**1. Tính cấp thiết**

Trong bối cảnh cuộc cách mạng công nghiệp 4.0, Trí tuệ nhân tạo (AI) và Học máy (Machine Learning) đang trở thành những công nghệ cốt lõi, được ứng dụng rộng rãi trong mọi lĩnh vực đời sống. Khả năng phân tích và đưa ra dự đoán từ dữ liệu lớn đã mở ra nhiều cơ hội mới. Việc trang bị kiến thức và kỹ năng thực hành về khoa học dữ liệu là yêu cầu cấp thiết đối với sinh viên ngành Công nghệ thông tin. Đề tài "Xây dựng mô hình AI dự đoán tỷ lệ sống sót trên tàu Titanic" sử dụng một bộ dữ liệu kinh điển, giúp sinh viên có cơ hội tiếp cận và thực hành toàn bộ quy trình của một dự án khoa học dữ liệu một cách trực quan và hiệu quả.

**2. Mục đích nghiên cứu**

Đề tài được thực hiện với các mục đích chính sau:

* Củng cố và áp dụng các kiến thức đã học về lập trình Python, thư viện xử lý dữ liệu (Pandas) và thư viện học máy (Scikit-learn) vào một bài toán thực tế.
* Nghiên cứu và thực hành quy trình chuẩn của một dự án học máy, bao gồm các bước: thu thập, khám phá dữ liệu, tiền xử lý, xây dựng mô hình, đánh giá và diễn giải kết quả.
* Xây dựng một sản phẩm phần mềm đơn giản có khả năng dự đoán, qua đó nâng cao kỹ năng giải quyết vấn đề và tư duy logic.

Chắc chắn rồi. Dưới đây là một bài báo cáo hoàn chỉnh, đầy đủ các phần từ trang bìa đến mục lục chi tiết, được soạn thảo dựa trên mẫu đề cương và các yêu cầu của bạn.

Bạn chỉ cần sao chép toàn bộ nội dung này, dán vào Word, sau đó cập nhật các thông tin cá nhân và số trang là có thể nộp.

**Trường Đại học Thái Bình Dương**

**Khoa Công nghệ thông tin và Bán dẫn**

**ĐỀ CƯƠNG ĐỒ ÁN CƠ SỞ**

**XÂY DỰNG MÔ HÌNH AI DỰ ĐOÁN TỶ LỆ SỐNG SÓT TRÊN TÀU TITANIC**

**Giảng viên hướng dẫn:** **TS. PHAN THANH SƠN** **Sinh viên thực hiện:** **[Tên đầy đủ của bạn]** **Lớp:** **[Tên lớp của bạn]** **Khoá:** **2022 - 2026**

**KHÁNH HOÀ - 2025**

**LỜI CAM ĐOAN**

Tôi xin cam đoan đồ án cơ sở mang đề tài “**Xây dựng mô hình AI dự đoán tỷ lệ sống sót trên tàu Titanic**” là công trình nghiên cứu của tôi.

Tôi đã tự đọc, dịch, tổng hợp các thông tin liên quan đến đề tài và được hoàn thành dưới sự hướng dẫn của TS. Phan Thanh Sơn.

Toàn bộ thông tin liên quan đến số liệu, tài liệu tham khảo trong đồ án đều được thu thập và sử dụng một cách trung thực cũng như trích dẫn đầy đủ tên các tác giả.

Kết quả nghiên cứu được hoàn thành trong đồ án cơ sở không hề sao chép từ bất cứ một công trình nghiên cứu nào khác đã từng được công bố ở bất cứ nơi nào khác trước đây.

**LỜI CẢM ƠN**

Lời đầu tiên em xin gửi lời cảm ơn chân thành đến Thầy TS. Phan Thanh Sơn là người hướng dẫn em thực hiện đồ án cơ sở này. Thầy là người trực tiếp hướng dẫn, gợi ý đồ án và tận tình dẫn dắt cho em trong suốt thời gian thực hiện đồ án cơ sở. Nếu không có sự chỉ bảo nhiệt tình và sự theo dõi sát sao, chắc chắn em không thể hoàn thành đồ án này.

Em cũng xin gửi lời cảm ơn quý thầy, cô trong khoa Công nghệ thông tin và Bán dẫn, Trường Đại học Thái Bình Dương đã giảng dạy, truyền thụ cho em những kiến thức và kinh nghiệm quý báu trong suốt những năm theo học tại trường.

Tuy nhiên, với vốn kiến thức còn hạn hẹp, khả năng áp dụng vào thực tiễn chưa được nhiều, quá trình thực hiện đồ án cơ sở của em không thể tránh khỏi những thiếu sót. Em rất mong nhận được những đóng góp, ý kiến của quý thầy, cô để em không ngừng trau dồi kiến thức, hoàn chỉnh khoá luận với kết quả tốt nhất.

Cuối cùng em xin chúc quý Thầy Cô và toàn thể cán bộ, nhân viên trong Trường Đại học Thái Bình Dương dồi dào sức khỏe và thành công trong công việc.

Xin trân thành cảm ơn!

**MỤC LỤC**

**LỜI CAM ĐOAN** ................................................................................................................... i

**LỜI CẢM ƠN** ........................................................................................................................ ii

**MỤC LỤC** ............................................................................................................................. iii

**DANH MỤC BẢNG** ............................................................................................................ iv

**MỞ ĐẦU** ................................................................................................................................. 1

1. Tính cấp thiết ................................................................................................................. 1
2. Mục đích nghiên cứu .................................................................................................... 1
3. Đối tượng nghiên cứu ................................................................................................... 2
4. Phạm vi nghiên cứu ..................................................................................................... 2
5. Phương pháp nghiên cứu .............................................................................................. 2
6. Kết cấu đồ án .............................................................................................................. 3

**Chương 1: TỔNG QUAN VỀ KHOA HỌC DỮ LIỆU VÀ BÀI TOÁN DỰ ĐOÁN** ...... 4 1.1. Giới thiệu về Khoa học Dữ liệu ..................................................................................... 4 1.2. Bài toán phân loại trong Học máy ................................................................................ 5 1.3. Mô hình Hồi quy Logistic (Logistic Regression) .......................................................... 6

**Chương 2: PHÂN TÍCH DỮ LIỆU VÀ XÂY DỰNG MÔ HÌNH** .................................. 7 2.1. Khám phá và Phân tích dữ liệu (EDA) ......................................................................... 7 2.2. Tiền xử lý dữ liệu ........................................................................................................ 8 2.3. Xây dựng mô hình ....................................................................................................... 9

**Chương 3: KẾT QUẢ THỬ NGHIỆM VÀ ĐÁNH GIÁ** .................................................. 10 3.1. Kết quả thử nghiệm ................................................................................................... 10 3.2. Đánh giá chi tiết ........................................................................................................ 10

**KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN** ......................................................................... 12

1. Kết quả đạt được ........................................................................................................ 12
2. Hạn chế ..................................................................................................................... 12
3. Hướng phát triển ........................................................................................................ 13

**TÀI LIỆU THAM KHẢO .................................................................................................... 14**

**DANH MỤC BẢNG**

**Bảng 2.1:** Thống kê sống sót theo Giới tính ..................................................................... 7

**Bảng 2.2:** Thống kê sống sót theo Hạng vé ....................................................................... 8

**Bảng 3.1: Ma trận nhầm lẫn kết quả dự đoán .................................................................. 11**

**MỞ ĐẦU**

**1. Tính cấp thiết**

Trong bối cảnh cuộc cách mạng công nghiệp 4.0, Trí tuệ nhân tạo (AI) và Học máy (Machine Learning) đang trở thành những công nghệ cốt lõi, được ứng dụng rộng rãi trong mọi lĩnh vực đời sống. Khả năng phân tích và đưa ra dự đoán từ dữ liệu lớn đã mở ra nhiều cơ hội mới. Việc trang bị kiến thức và kỹ năng thực hành về khoa học dữ liệu là yêu cầu cấp thiết đối với sinh viên ngành Công nghệ thông tin. Đề tài "Xây dựng mô hình AI dự đoán tỷ lệ sống sót trên tàu Titanic" sử dụng một bộ dữ liệu kinh điển, giúp sinh viên có cơ hội tiếp cận và thực hành toàn bộ quy trình của một dự án khoa học dữ liệu một cách trực quan và hiệu quả.

**2. Mục đích nghiên cứu**

Đề tài được thực hiện với các mục đích chính sau:

* Củng cố và áp dụng các kiến thức đã học về lập trình Python, thư viện xử lý dữ liệu (Pandas) và thư viện học máy (Scikit-learn) vào một bài toán thực tế.
* Nghiên cứu và thực hành quy trình chuẩn của một dự án học máy, bao gồm các bước: thu thập, khám phá dữ liệu, tiền xử lý, xây dựng mô hình, đánh giá và diễn giải kết quả.
* Xây dựng một sản phẩm phần mềm đơn giản có khả năng dự đoán, qua đó nâng cao kỹ năng giải quyết vấn đề và tư duy logic.

**3. Đối tượng nghiên cứu**

* **Các kỹ thuật:** Kỹ thuật tiền xử lý dữ liệu (xử lý giá trị thiếu, chuyển đổi dữ liệu), kỹ thuật phân chia dữ liệu (training/testing split), và kỹ thuật đánh giá mô hình (độ chính xác, ma trận nhầm lẫn).
* **Công nghệ:** Ngôn ngữ lập trình Python, thư viện Pandas, NumPy và đặc biệt là thư viện Scikit-learn để xây dựng mô hình Hồi quy Logistic.
* **Dữ liệu:** Bộ dữ liệu "Titanic - Machine Learning from Disaster" từ nền tảng Kaggle.

**4. Phạm vi nghiên cứu**

Đồ án tập trung vào việc áp dụng một mô hình học máy cơ bản là Hồi quy Logistic. Phạm vi xử lý dữ liệu giới hạn ở các kỹ thuật cơ bản như điền giá trị trung bình cho dữ liệu thiếu và chuyển đổi dữ liệu dạng chữ sang số. Đồ án không đi sâu vào các kỹ thuật Feature Engineering phức tạp hay so sánh hiệu năng của nhiều thuật toán khác nhau.

**5. Phương pháp nghiên cứu**

* **Phân tích và tổng hợp lý thuyết:** Nghiên cứu các tài liệu về khoa học dữ liệu, học máy, và thuật toán Hồi quy Logistic.
* **Phương pháp khảo sát và phân tích dữ liệu:** Sử dụng các công cụ thống kê và trực quan hóa để khám phá, phân tích bộ dữ liệu Titanic.
* **Phương pháp thực nghiệm:** Tiến hành xây dựng, huấn luyện và kiểm thử mô hình trên bộ dữ liệu đã được xử lý để đánh giá hiệu quả.

**6. Kết cấu đồ án**

Ngoài phần mở đầu và kết luận, đồ án gồm 3 chương chính:

* **Chương 1:** Tổng quan về Khoa học dữ liệu và bài toán dự đoán.
* **Chương 2:** Phân tích dữ liệu và xây dựng mô hình.
* **Chương 3:** Kết quả thử nghiệm và đánh giá.

**Chương 1: TỔNG QUAN VỀ KHOA HỌC DỮ LIỆU VÀ BÀI TOÁN DỰ ĐOÁN**

**1.1. Giới thiệu về Khoa học Dữ liệu**

Khoa học Dữ liệu là một lĩnh vực liên ngành sử dụng các phương pháp, quy trình, thuật toán và hệ thống khoa học để trích xuất kiến thức và thông tin chi tiết từ dữ liệu có cấu trúc và phi cấu trúc.

**1.2. Bài toán phân loại trong Học máy**

Học máy là một nhánh của Trí tuệ nhân tạo, cho phép máy tính "học" từ dữ liệu mà không cần lập trình tường minh. Bài toán phân loại (Classification) là một dạng bài toán học có giám sát, trong đó mục tiêu là dự đoán nhãn của một đối tượng dựa trên các đặc trưng của nó. Bài toán dự đoán sống sót trên tàu Titanic (Sống/Chết) là một bài toán phân loại nhị phân điển hình.

**1.3. Mô hình Hồi quy Logistic (Logistic Regression)**

Hồi quy Logistic là một thuật toán phân loại phổ biến, được sử dụng để dự đoán xác suất của một sự kiện nhị phân. Mặc dù tên gọi có chữ "hồi quy", đây thực chất là một mô hình phân loại. Thuật toán này đơn giản, hiệu quả và dễ diễn giải, là lựa chọn khởi đầu tốt cho nhiều bài toán.

**Chương 2: PHÂN TÍCH DỮ LIỆU VÀ XÂY DỰNG MÔ HÌNH**

**2.1. Khám phá và Phân tích dữ liệu (EDA)**

**2.1. Khám phá và Phân tích dữ liệu (EDA)**

Quá trình bắt đầu bằng việc tải và kiểm tra tổng quan bộ dữ liệu bằng thư viện Pandas.

**![A screenshot of a computer program  AI-generated content may be incorrect.](data:image/png;base64...)**

Kết quả khám phá cho thấy dữ liệu có các giá trị thiếu cần xử lý. Phân tích sâu hơn về mối quan hệ giữa các biến và tỷ lệ sống sót cho thấy các insight quan trọng. Phân tích cho thấy nữ giới có tỷ lệ sống sót cao hơn hẳn nam giới (~74% so với ~19%). Tương tự, hành khách ở khoang hạng 1 có tỷ lệ sống sót cao nhất (~63%), trong khi hành khách ở khoang hạng 3 có tỷ lệ thấp nhất (~24%).

***Bảng 2.1:*** *Thống kê sống sót theo Giới tính*

|  |  |  |  |
| --- | --- | --- | --- |
| **Giới tính** | **Tổng số** | **Sống sót** | **Tỷ lệ sống sót** |
| Nam (Male) | 577 | 109 | ~18.89% |
| Nữ (Female) | 314 | 233 | ~74.20% |

***Bảng 2.2:* *Thống kê sống sót theo Hạng vé***

|  |  |  |  |
| --- | --- | --- | --- |
| **Hạng vé** | **Tổng số** | **Sống sót** | **Tỷ lệ sống sót** |
| **Hạng 1** | 216 | 136 | ~62.96% |
| **Hạng 2** | 184 | 87 | ~47.28% |
| **Hạng 3** | 491 | 119 | ~24.24% |

**2.2. Tiền xử lý dữ liệu**

Để chuẩn bị dữ liệu cho mô hình, các bước sau đã được thực hiện:

* **Xử lý giá trị thiếu:** Các giá trị tuổi bị trống được điền bằng tuổi trung bình của toàn bộ hành khách.

Mã nguồn điền giá trị thiếu cho cột 'Age':

![A screenshot of a computer program  AI-generated content may be incorrect.](data:image/png;base64...)

* **Chuyển đổi dữ liệu:** Cột **Sex** được chuyển đổi từ dạng chữ sang dạng số để mô hình có thể xử lý.
* *Mã nguồn chuyển đổi cột 'Sex':*

![A screen shot of a computer  AI-generated content may be incorrect.](data:image/png;base64...)

**Loại bỏ cột không cần thiết:** Các cột không mang nhiều giá trị dự đoán đã được loại bỏ.

**Mã nguồn loại bỏ các cột không cần thiết:**

**![A black screen with text  AI-generated content may be incorrect.](data:image/png;base64...)**

* **2.3. Xây dựng mô hình**

Mô hình Hồi quy Logistic được lựa chọn. Dữ liệu được chia thành các đặc trưng (X) và biến mục tiêu (y), sau đó được tách thành tập huấn luyện và tập kiểm tra.

Mã nguồn chuẩn bị và chia dữ liệu:

![A computer screen shot of a program code  AI-generated content may be incorrect.](data:image/png;base64...)

Sau khi chia dữ liệu, mô hình được khởi tạo và huấn luyện trên tập huấn luyện.

Mã nguồn huấn luyện mô hình:

![A screenshot of a computer program  AI-generated content may be incorrect.](data:image/png;base64...)

**3.1. Kết quả thử nghiệm**

Sau khi huấn luyện, mô hình được sử dụng để dự đoán trên tập kiểm tra. Độ chính xác (Accuracy) được sử dụng làm thước đo chính.

**Mã nguồn dự đoán và tính toán độ chính xác:**

**![A screen shot of a computer code  AI-generated content may be incorrect.](data:image/png;base64...)**

**Kết quả độ chính xác cuối cùng của mô hình là: 81.01%.**

**3.2. Đánh giá chi tiết**

Để hiểu rõ hơn về hiệu suất, ma trận nhầm lẫn (Confusion Matrix) được sử dụng để phân tích các trường hợp dự đoán đúng và sai.

**Mã nguồn tính toán ma trận nhầm lẫn:**

**![A computer screen shot of a program code  AI-generated content may be incorrect.](data:image/png;base64...)**

***Bảng 3.1:*** *Ma trận nhầm lẫn kết quả dự đoán*

|  |  |  |
| --- | --- | --- |
|  | **Dự đoán: Không qua khỏi** | **Dự đoán: Sống sót** |
| **Thực tế: Không qua khỏi** | 90 (Đúng) | 15 (Sai) |
| **Thực tế: Sống sót** | 19 (Sai) | 55 (Đúng) |

**Kết quả từ bảng cho thấy mô hình hoạt động tốt trong việc xác định các trường hợp không qua khỏi (90/105 trường hợp), nhưng còn nhầm lẫn tương đối ở các trường hợp sống sót (dự đoán sai 19/74 trường hợp).**

**KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN**

**1. Kết quả đạt được**

Đồ án đã xây dựng thành công một mô hình học máy để dự đoán khả năng sống sót trên tàu Titanic, đạt độ chính xác **81.01%**. Đề tài đã hoàn thành các mục tiêu nghiên cứu, áp dụng thành công các kiến thức về xử lý dữ liệu và xây dựng mô hình.

**2. Hạn chế**

Mô hình vẫn còn một số hạn chế như: việc xử lý giá trị thiếu còn đơn giản, một số đặc trưng tiềm năng đã bị bỏ qua, và chỉ sử dụng một thuật toán cơ bản.

**3. Hướng phát triển**

Trong tương lai, đề tài có thể được cải thiện bằng cách:

* Áp dụng các kỹ thuật Feature Engineering để tạo ra các đặc trưng mới.
* Thử nghiệm và so sánh hiệu quả của các thuật toán phức tạp hơn như Random Forest, Gradient Boosting.
* Sử dụng các kỹ thuật xử lý dữ liệu thiếu nâng cao hơn.

**TÀI LIỆU THAM KHẢO**

1. Kaggle. (2012). *Titanic - Machine Learning from Disaster*. Retrieved from <https://www.kaggle.com/c/titanic>
2. McKinney, W. (2017). *Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython*. O'Reilly Media.
3. Pedregosa, F., Varoquaux, G., et al. (2011). *Scikit-learn: Machine Learning in Python*. Journal of Machine Learning Research, 12, 2825-2830.