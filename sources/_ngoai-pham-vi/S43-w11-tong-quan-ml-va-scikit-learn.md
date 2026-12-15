<!-- source: S43 | 01-BAI-GIANG/Slides/W11_Tong-quan-ML-va-Scikit-learn.pptx -->
# [S43] W11_Tong-quan-ML-va-Scikit-learn.pptx

<!-- Slide number: 1 -->

# Tổng Quan về Machine Learning và Scikit-learn

### Notes:

<!-- Slide number: 2 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:04-d0shoa475iks832je3c0.png](Image1.jpg)

# Nội dung

Thực hành
Giới thiệu Scikit-learn

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Quy trình một dự án Machine Learning

Các khái niệm cơ bản về Machine Learning

machinelearningcoban.com/2016/12/26/introduce
2

### Notes:

<!-- Slide number: 3 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
CÁC KHÁI NIỆM CƠ BẢN VỀ MACHINE LEARNING
3

### Notes:

<!-- Slide number: 4 -->

Học có giám sát (Supervised Learning)

Định nghĩa
Học có giám sát là phương pháp ML sử dụng dữ liệu đã được gán nhãn để huấn luyện mô hình. Mục tiêu là dự đoán output từ input.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Ví dụ
Ứng dụng
Dựa trên dữ liệu về kích thước nhà và giá nhà, huấn luyện mô hình để dự đoán giá nhà từ kích thước.
Thường được sử dụng trong dự đoán giá trị liên tục/hồi quy (regression) và phân loại (classification).
4

### Notes:

<!-- Slide number: 5 -->

Học không giám sát (Unsupervised Learning)

02

01

03
Ví dụ
Phân cụm khách hàng dựa trên hành vi mua hàng mà không có nhãn trước.
Ứng dụng
Định nghĩa

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Thường được sử dụng trong phân cụm (clustering) và giảm chiều dữ liệu (dimensionality reduction).
Học không giám sát là phương pháp ML sử dụng dữ liệu không có nhãn. Mục tiêu là tìm ra cấu trúc và mẫu trong dữ liệu.
5

### Notes:

<!-- Slide number: 6 -->

Học tăng cường (Reinforcement Learning)

Định nghĩa
Học tăng cường là phương pháp ML mà agent học cách hành động trong môi trường để tối đa hóa phần thưởng.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Ví dụ

Robot học cách di chuyển trong môi trường để đạt tới đích với ít lỗi nhất.
02

Ứng dụng
Thường được sử dụng trong tự động hóa và trò chơi.

03

6

### Notes:

<!-- Slide number: 7 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
02

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
QUY TRÌNH MỘT DỰ ÁN MACHINE LEARNING
7

### Notes:

<!-- Slide number: 8 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Nguồn dữ liệu
Dữ liệu có thể thu thập từ cơ sở dữ liệu, API, web scraping hoặc file.

Ví dụ

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Thu thập dữ liệu
Thu thập dữ liệu về giá nhà từ Zillow API.
Kiểm tra dữ liệu
Kiểm tra dữ liệu thu thập được để đảm bảo chất lượng và đầy đủ.
8

### Notes:

<!-- Slide number: 9 -->

Tiền xử lý dữ liệu

Xử lý dữ liệu thiếu
Điền hoặc xoá dữ liệu thiếu để đảm bảo dữ liệu đầy đủ.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Chuẩn hóa dữ liệu
Mã hóa dữ liệu
Chuẩn hóa dữ liệu để các feature có cùng tỷ lệ.
Mã hóa dữ liệu phân loại thành số để phù hợp với mô hình.
9

### Notes:

<!-- Slide number: 10 -->

Huấn luyện mô hình

02

01

03
Huấn luyện mô hình
Sử dụng dữ liệu huấn luyện để huấn luyện mô hình.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Kiểm tra huấn luyện
Chọn mô hình
Kiểm tra quá trình huấn luyện để đảm bảo mô hình học được.
Chọn mô hình phù hợp với bài toán (ví dụ: Linear Regression cho regression).
10

### Notes:

<!-- Slide number: 11 -->

Đánh giá mô hình

Chia tập dữ liệu
Chia dữ liệu thành tập huấn luyện và tập kiểm tra.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Đánh giá mô hình

Đánh giá mô hình trên tập kiểm tra để kiểm tra hiệu quả.
02

Các chỉ số đánh giá
Sử dụng các chỉ số như accuracy, precision, recall, F1-score.

03

11

### Notes:

<!-- Slide number: 12 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Lưu mô hình
Lưu mô hình đã huấn luyện để sử dụng sau này.

Triển khai mô hình

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Triển khai mô hình
Triển khai mô hình vào ứng dụng thực tế.
Theo dõi mô hình
Theo dõi hiệu quả của mô hình trong thực tế.
12

### Notes:

<!-- Slide number: 13 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
03

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
GIỚI THIỆU SCIKIT-LEARN
13

### Notes:

<!-- Slide number: 14 -->

API nhất quán

Định nghĩa
Scikit-learn cung cấp API nhất quán với các phương pháp `fit`, `predict`, `transform`.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Ví dụ

Ví dụ: `model.fit(X_train, y_train)` để huấn luyện mô hình.
02

Lợi ích
Giúp việc sử dụng các mô hình trở nên dễ dàng và thống nhất.

03

14

### Notes:

<!-- Slide number: 15 -->

Chia tập dữ liệu

02

01

03
Ví dụ

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
`X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)` chia 20% dữ liệu làm kiểm tra.
Ứng dụng
Train_test_split
Thường được sử dụng để đánh giá mô hình.
Hàm `train_test_split` chia dữ liệu thành tập huấn luyện và tập kiểm tra.
15

### Notes:

<!-- Slide number: 16 -->

Import mô hình

Định nghĩa
Scikit-learn cung cấp nhiều mô hình sẵn sàng để import và sử dụng.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Ví dụ
Ứng dụng

`from sklearn.linear_model import LinearRegression` để import mô hình Linear Regression.
Giúp nhanh chóng bắt đầu với các mô hình khác nhau.
16

### Notes:

<!-- Slide number: 17 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
04

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
THỰC HÀNH
17

### Notes:

<!-- Slide number: 18 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Ví dụ
Sử dụng `train_test_split` để chia dữ liệu Iris. Ví dụ: `X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)`.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Chia tập dữ liệu Iris
Kiểm tra
Kiểm tra kích thước của các tập dữ liệu huấn luyện và kiểm tra.
Huấn luyện mô hình
Huấn luyện mô hình trên tập huấn luyện và kiểm tra trên tập kiểm tra.
18

### Notes:

<!-- Slide number: 19 -->

Import mô hình

02

01

03
Huấn luyện mô hình
Huấn luyện mô hình trên dữ liệu huấn luyện. Ví dụ: `model.fit(X_train, y_train)`.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Kiểm tra mô hình
Ví dụ
Kiểm tra mô hình trên dữ liệu kiểm tra. Ví dụ: `model.score(X_test, y_test)`.
Import mô hình Linear Regression từ Scikit-learn. Ví dụ: `from sklearn.linear_model import LinearRegression`.
19

### Notes:

<!-- Slide number: 20 -->

Bài tập: dữ liệu dự đoán giá nhà

Đọc dữ liệu

Đọc dữ liệu về giá nhà từ file CSV.
Ví dụ: `df = pd.read_csv('house_prices.csv')`.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Tiền xử lý dữ liệu

Xử lý dữ liệu thiếu, chuẩn hóa dữ liệu và mã hóa dữ liệu phân loại.
02

Chia tập dữ liệu
Chia dữ liệu thành tập huấn luyện và tập kiểm tra.
Ví dụ: `X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)`.

03

20

### Notes:

<!-- Slide number: 21 -->

Bài tập: dữ liệu dự đoán giá nhà
Huấn luyện mô hình

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:28-d0shog475iks832je3h0.png](Image1.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:31-d0shogs75iks832je3ig.png](Image3.jpg)
Huấn luyện mô hình Linear Regression trên dữ liệu huấn luyện.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:28-d0shog475iks832je3h0.png](Image2.jpg)
Đánh giá mô hình
Đánh giá mô hình trên dữ liệu kiểm tra và báo cáo hiệu quả.
21

### Notes:

<!-- Slide number: 22 -->

Bài tập về nhà

Chia tập dữ liệu Iris
Thực hành chia tập dữ liệu Iris và huấn luyện mô hình.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Import mô hình
Dữ liệu dự đoán giá nhà
Import mô hình Linear Regression và huấn luyện trên dữ liệu Iris.
Đọc và chuẩn bị dữ liệu cho bài toán dự đoán giá nhà.
22

### Notes:

<!-- Slide number: 23 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:55-d0shoms75iks832je3m0.png](Image1.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
THANKS

### Notes: