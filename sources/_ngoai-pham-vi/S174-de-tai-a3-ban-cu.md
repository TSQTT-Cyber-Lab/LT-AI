<!-- source: S174 | 05-DE-TAI-DU-AN/A3/De-tai-A3_ban-cu.docx -->
# [S174] De-tai-A3_ban-cu.docx

**Đề tài 1: Phân tích log truy cập website bằng Hadoop & Spark**

1. Mô tả

Phân tích dữ liệu log truy cập của một website để thống kê số lượng truy cập, các IP/máy chủ truy cập nhiều nhất, truy vấn lỗi (404/500), hoặc xác định khung giờ có truy cập cao điểm. Giúp ứng dụng thực tiễn trong giám sát bảo mật hoặc marketing.

1. Công nghệ sử dụng

* Hadoop HDFS để lưu trữ dữ liệu log lớn
* MapReduce để xử lý batch cơ bản các thống kê đơn giản
* Spark (PySpark/Spark SQL) để phân tích nâng cao, truy vấn tương tác

1. Hướng dẫn thực hiện

* Chuẩn bị môi trường: Cài đặt Hadoop và Spark trên máy thật/ảo (Local, Docker, cloud miễn phí như Google Colab hoặc AWS Free Tier).
* Thu thập dữ liệu: Tải log file Apache hoặc Nginx (có thể lấy dataset mẫu public hoặc log thực tế).
* Lưu trữ vào HDFS: Đưa các file log lên HDFS, kiểm tra phân vùng.
* Xử lý batch bằng MapReduce:
* Viết chương trình MapReduce để đếm số truy cập, phân loại status code.
* Chạy job MapReduce trên Hadoop để xác định các thống kê như IP truy cập nhiều, khung giờ nhiều truy vấn lỗi.
* Phân tích nâng cao bằng Spark:
* Dùng PySpark hoặc Spark SQL filter các truy cập bất thường, phố biến hóa dữ liệu log theo khung giờ.
* Trực quan hóa kết quả với matplotlib/seaborn hoặc export kết quả ra Excel.
* Kiểm tra & mở rộng:
* So sánh kết quả của MapReduce và Spark.
* Thêm cảnh báo real-time sử dụng Spark Streaming (nâng cao).

1. Tài liệu tham khảo

* Apache Hadoop Quickstart
* PySpark Quickstart

**Đề tài 2: Phân tích cảm xúc mạng xã hội sử dụng Spark Streaming**

1. Mô tả

Tạo pipeline phân tích sentiment của các bài đăng trên mạng xã hội hoặc comment YouTube/Twitter, stream dữ liệu thực thời, nhận diện chủ đề "hot" và báo cáo thống kê.

1. Công nghệ sử dụng

* Hadoop HDFS lưu trữ lịch sử dữ liệu
* Spark Streaming cho luồng dữ liệu real-time
* Spark MLlib cho sentiment analysis (machine learning cơ bản)
* API thu thập dữ liệu xã hội: Tweepy (Twitter), Youtube API

1. Hướng dẫn thực hiện

* Chuẩn bị môi trường:
* Cài Spark, tích hợp với Python (PySpark).
* Đăng ký Developer Key nếu dùng Twitter API.
* Thu thập dữ liệu:
* Sử dụng Tweepy hoặc Scrapy để lấy stream real-time từ Twitter/youtube.
* Lưu trữ dữ liệu thô trên HDFS.
* Spark Streaming:
* Thiết lập Spark Streaming nhận dữ liệu từ nguồn (Kafka, socket, hoặc trực tiếp từ API).
* Parse text, chuẩn hóa dữ liệu.
* Sentiment analysis:
* Sử dụng Spark MLlib với model sẵn có hoặc Naive Bayes/Logistic Regression để phân tích cảm xúc tích cực/trung tính/tiêu cực.
* Tổng hợp theo chủ đề, hashtag hoặc người dùng.
* Kiểm tra & báo cáo:
* Trực quan hóa xu hướng cảm xúc, xuất báo cáo định kỳ.
* Mở rộng:
* Thêm nhận diện chủ đề nóng bằng LDA/word frequency.
* Bổ sung dashboard realtime với Grafana.

1. Tài liệu tham khảo

Spark Streaming Guide

**Đề tài 3: Hệ thống dự báo doanh số bán hàng sử dụng Hadoop & Spark MLlib**

1. Mô tả

Xây dựng mô hình phân tích và dự báo doanh số bán hàng cho chuỗi cửa hàng hoặc sản phẩm dựa vào lịch sử giao dịch.

1. Công nghệ sử dụng

* HDFS lưu trữ dữ liệu bán hàng theo năm/tháng
* Spark SQL để truy vấn, tổng hợp dữ liệu
* Spark MLlib để xây dựng mô hình dự đoán (linear regression, time series)
* Python/Scala cho code mẫu

1. Hướng dẫn thực hiện

* Chuẩn bị môi trường: Set up Hadoop, Spark; cài đặt Jupyter Notebook hoặc sử dụng Google Colab (PySpark).
* Dữ liệu: Download dataset bán hàng (Kaggle, public dataset, hoặc tự giả lập).
* Tiền xử lý & lưu trữ: Đưa dữ liệu lên HDFS, chuẩn hóa định dạng ngày/tháng.
* Tổng hợp số liệu: Dùng Spark SQL để tổng hợp doanh số theo vùng, sản phẩm, time range.
* Dự báo doanh số (MLlib):
* Xây dựng mô hình Linear Regression, đánh giá kết quả (RMSE/MAE).
* Áp dụng với dữ liệu thực hoặc mô phỏng future prediction.
* Kiểm tra & trực quan hóa:
* Xuất dashboard/sơ đồ xu hướng tăng giảm.
* So sánh với số liệu thật nếu có.

1. Tài liệu tham khảo

Big Data Analytics Project – Dữ liệu bán hàng với Spark

**Đề tài 4: Xây dựng Recommendation System với Spark**

1. Mô tả

Ứng dụng recommendation engine (gợi ý phim/sách/sản phẩm) dựa trên lịch sử đánh giá người dùng (MovieLens, Amazon, Goodreads, Shopee…).

1. Công nghệ sử dụng

* Spark MLlib collaborative filtering (ALS algorithm)
* HDFS lưu tập dữ liệu đánh giá
* Spark SQL cho thao tác tập dữ liệu lớn

1. Hướng dẫn thực hiện

* Chuẩn bị môi trường: Spark (PySpark/Scala), Jupyter, máy thật hoặc cloud (AWS, Google Colab).
* Dữ liệu: MovieLens, Amazon Review hoặc Shopee dataset.
* Lưu trữ HDFS: Đưa dữ liệu user-item-rating lên HDFS.
* Phân tích dữ liệu: Spark SQL phân tích user, sản phẩm, phân phối rating.
* Xây dựng model ALS:
* Sử dụng MLlib để training/validation mô hình ALS collaborative filtering.
* Gợi ý cho người dùng mới/lâu năm đối tượng phù hợp.
* Đánh giá & cải tiến:
* Đánh giá model qua RMSE.
* Gợi ý mở rộng: Personalized recommendation, tích hợp real-time với Spark Streaming.

1. Tài liệu tham khảo

Spark MLlib ALS

**Đề tài 5: Quản lý và phân tích dữ liệu IoT cảm biến với Hadoop & Spark Streaming**

1. Mô tả

Thu thập dữ liệu từ nhiều cảm biến thông minh (nhiệt độ, độ ẩm, vị trí…), xử lý real-time để phát hiện bất thường, theo dõi thiết bị.

1. Công nghệ sử dụng

* HDFS để lưu trữ dữ liệu streaming từ cảm biến
* Apache Kafka (hoặc socket, MQTT broker) để nhận luồng dữ liệu
* Spark Streaming/PySpark Stream để xử lý real-time
* MLlib anomaly detection (nâng cao)
* Python cho demo code

1. Hướng dẫn thực hiện

* Chuẩn bị môi trường: Cài Spark, Kafka (tuỳ chọn), Python.
* Mô phỏng/thu thập dữ liệu cảm biến: Tự viết script gửi dữ liệu lên Kafka hoặc đọc file CSV real-time.
* Tiếp nhận & lưu trữ: Spark Streaming nhận dữ liệu từ Kafka/socket, output lên HDFS.
* Phân tích dữ liệu:
* Thống kê giá trị trung bình, phát hiện điểm ngoại lai (anomaly) bằng phương pháp thống kê hoặc MLlib.
* Có thể kết hợp biểu đồ real-time (matplotlib hoặc dashboard Grafana).
* Mở rộng:
* Sử dụng alert system gửi cảnh báo khi giá trị vượt ngưỡng.
* Tích hợp nhiều nguồn cảm biến cùng lúc (IoT scaling).

1. Tài liệu tham khảo

Big Data với Kafka, Spark Streaming

**Đề tài 6: Xây Dựng Hệ Thống Gợi Ý Phim Đơn Giản Bằng Spark MLlib**

1. Mô tả

Dự án này giới thiệu về Machine Learning trên dữ liệu lớn. Sử dụng thư viện Spark MLlib, bạn sẽ xây dựng một hệ thống gợi ý phim đơn giản dựa trên thuật toán Lọc cộng tác (Collaborative Filtering). Hệ thống sẽ học từ dữ liệu đánh giá phim của người dùng để dự đoán và gợi ý những bộ phim mà một người dùng cụ thể có thể sẽ thích.

1. Công nghệ sử dụng

* Xử lý & ML: Apache Spark, Spark MLlib.
* Ngôn ngữ: Python (PySpark).
* Thuật toán: Alternating Least Squares (ALS).

1. Hướng dẫn thực hiện

* Chuẩn bị môi trường và dữ liệu:
* Cài đặt Spark và PySpark.
* Tải bộ dữ liệu MovieLens (phiên bản "small" hoặc "latest-small" là đủ cho việc học). Bộ dữ liệu này chứa các file ratings.csv, movies.csv.
* Tải và chuẩn bị dữ liệu:
* Đọc file ratings.csv vào một Spark DataFrame. Dữ liệu bao gồm các cột: userId, movieId, rating.
* Chuyển đổi các cột userId và movieId sang kiểu số nguyên.
* Xây dựng và huấn luyện mô hình:
* Chia dữ liệu thành hai tập: huấn luyện (training) và kiểm tra (testing).
* Sử dụng lớp ALS từ pyspark.ml.recommendation để khởi tạo mô hình.
* Đánh giá & nâng cao
* Mỗi dự án cần kiểm tra đầu ra so với yêu cầu ban đầu, đối chiếu với quy mô dữ liệu và khả năng mở rộng.
* Đánh giá hiệu năng (thời gian chạy, tối ưu query, memory usage).
* Có thể bổ sung các phần benchmarking giữa MapReduce và Spark, thử trải nghiệm thêm với Spark Structured Streaming hoặc phân tích nâng cao MLlib.

1. Tham khảo thêm

Tài liệu lập trình Spark, Hadoop trên các nền tảng mở (Coursera, YouTube, Big Data official docs).

Các đề tài này đều có thể mở rộng theo mục đích nghiên cứu/thực hành và phù hợp với quy mô tài nguyên giới hạn như máy cá nhân, cluster mini hoặc hầu hết dịch vụ cloud miễn phí hiện nay