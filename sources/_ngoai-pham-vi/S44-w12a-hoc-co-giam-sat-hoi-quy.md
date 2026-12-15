<!-- source: S44 | 01-BAI-GIANG/Slides/W12a_Hoc-co-giam-sat_Hoi-quy.pptx -->
# [S44] W12a_Hoc-co-giam-sat_Hoi-quy.pptx

<!-- Slide number: 1 -->

# Học Có Giám Sát - Hồi Quy (Regression)

### Notes:

<!-- Slide number: 2 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:04-d0shoa475iks832je3c0.png](Image1.jpg)

# Nội dung
Thực hành xây dựng mô hình hồi quy

Đánh giá mô hình hồi quy

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Hồi quy tuyến tính (Linear Regression)

Tổng quan về hồi quy

2

### Notes:

<!-- Slide number: 3 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
TỔNG QUAN VỀ HỒI QUY
3

### Notes:

<!-- Slide number: 4 -->

Định nghĩa hồi quy

02

01

03
Ý nghĩa thực tế

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Hồi quy được ứng dụng rộng rãi trong kinh tế, tài chính và khoa học dữ liệu.
Ví dụ
Bài toán hồi quy
Dựa trên dữ liệu về số giờ học, dự đoán điểm thi của sinh viên.
Hồi quy là phương pháp dự đoán giá trị liên tục từ dữ liệu. Ví dụ: dự đoán giá nhà từ diện tích.
4

### Notes:

<!-- Slide number: 5 -->

Các loại hồi quy

Hồi quy tuyến tính
Hồi quy tuyến tính là mô hình dự đoán giá trị liên tục dựa trên quan hệ tuyến tính giữa input và output.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Hồi quy phi tuyến tính

Hồi quy phi tuyến tính là mô hình dự đoán giá trị liên tục dựa trên quan hệ không tuyến tính.
02

Ứng dụng
Hồi quy tuyến tính thường được sử dụng trong dự đoán giá trị liên tục đơn giản.

03

5

### Notes:

<!-- Slide number: 6 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
02

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
HỒI QUY TUYẾN TÍNH (LINEAR REGRESSION)
6

### Notes:

<!-- Slide number: 7 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Định nghĩa
Hồi quy tuyến tính tìm đường thẳng tốt nhất phù hợp với dữ liệu.
Ví dụ: `y = ax + b`.

Mục tiêu

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Ý tưởng hồi quy tuyến tính
Mục tiêu là tìm `a` và `b` để giảm thiểu sai số giữa giá trị dự đoán và thực tế.
Ví dụ
Dựa trên dữ liệu về diện tích nhà và giá nhà, tìm đường thẳng phù hợp nhất.
7

### Notes:

<!-- Slide number: 8 -->

Phương trình hồi quy tuyến tính

Phương trình

Phương trình hồi quy tuyến tính: `y = ax + b`. Trong đó, `a` là hệ số, `b` là intercept.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Ý nghĩa
Ví dụ
`a` thể hiện quan hệ giữa input và output, `b` là giá trị khi input bằng 0.
Nếu `a = 2` và `b = 1`, thì `y = 2x + 1`.
8

### Notes:

<!-- Slide number: 9 -->

Huấn luyện mô hình hồi quy tuyến tính

02

01

03
Ví dụ

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Sử dụng Scikit-learn để huấn luyện mô hình Linear Regression trên dữ liệu Boston Housing.
Đánh giá mô hình
Huấn luyện mô hình
Đánh giá mô hình bằng các chỉ số như MAE, MSE, R-squared.
Huấn luyện mô hình bằng cách giảm thiểu sai số giữa giá trị dự đoán và thực tế.
9

### Notes:

<!-- Slide number: 10 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
03

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
ĐÁNH GIÁ MÔ HÌNH HỒI QUY
10

### Notes:

<!-- Slide number: 11 -->

Các độ đo đánh giá

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:28-d0shog475iks832je3h0.png](Image1.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:28-d0shog475iks832je3h0.png](Image2.jpg)
MAE (Mean Absolute Error)
R-squared
MAE đo lường sai số tuyệt đối trung bình giữa giá trị dự đoán và thực tế. Ví dụ: MAE = 2.
R-squared đo lường tỷ lệ biến động của dữ liệu được mô hình giải thích. Ví dụ: R-squared = 0.8.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:28-d0shog475iks832je3h0.png](Image3.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:28-d0shog475iks832je3h0.png](Image4.jpg)
MSE (Mean Squared Error)
Ví dụ
MSE đo lường bình phương sai số trung bình. Ví dụ: MSE = 4.
Đánh giá mô hình dự đoán giá nhà bằng MAE, MSE và R-squared.
11

### Notes:

<!-- Slide number: 12 -->

Ý nghĩa của các độ đo

R-squared
MAE
MAE cho biết trung bình mỗi dự đoán sai bao nhiêu.
R-squared cho biết mô hình giải thích được bao nhiêu phần trăm biến động của dữ liệu.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

MSE
Ví dụ
MSE cho biết trung bình mỗi dự đoán sai bao nhiêu khi tính bình phương.
Ví dụ: Một mô hình có MAE = 2, MSE = 4 và R-squared = 0.8 là mô hình tốt.
12

### Notes:

<!-- Slide number: 13 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
04

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
THỰC HÀNH XÂY DỰNG MÔ HÌNH HỒI QUY
13

### Notes:

<!-- Slide number: 14 -->

Xây dựng mô hình dự đoán giá nhà

Chuẩn bị dữ liệu

Đọc dữ liệu từ file CSV. Ví dụ: `df = pd.read_csv('boston_housing.csv')`.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Chia tập dữ liệu
Chia dữ liệu thành tập huấn luyện và tập kiểm tra.
Ví dụ: `X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)`.

02

Huấn luyện mô hình
Huấn luyện mô hình Linear Regression trên tập huấn luyện. Ví dụ: `model.fit(X_train, y_train)`.

03

14

### Notes:

<!-- Slide number: 15 -->

Đánh giá mô hình

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:37-d0shoic75iks832je3jg.jpeg](Image1.jpg)

Đánh giá hiệu năng
Dự đoán trên tập test

Đánh giá mô hình bằng MAE, MSE và R-squared.
Ví dụ: `mae = mean_absolute_error(y_test, y_pred)`.
Dự đoán giá nhà trên tập kiểm tra.
Ví dụ: `y_pred = model.predict(X_test)`.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
15

### Notes:

<!-- Slide number: 16 -->

Bài tập: dự đoán điểm thi

Đánh giá mô hình
Chia tập dữ liệu
Đánh giá mô hình bằng MAE, MSE và R-squared.
Ví dụ: `mse = mean_squared_error(y_test, y_pred)`.
Chuẩn bị dữ liệu
Chia dữ liệu thành tập huấn luyện và tập kiểm tra. Ví dụ: `X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)`.
Huấn luyện mô hình
Đọc dữ liệu về số giờ học và điểm thi của sinh viên. Ví dụ: `df = pd.read_csv('student_scores.csv')`.
Huấn luyện mô hình Linear Regression trên tập huấn luyện.
Ví dụ: `model.fit(X_train, y_train)`.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
16

### Notes:

<!-- Slide number: 17 -->

Bài tập về nhà
Xây dựng mô hình dự đoán điểm thi

Thực hành xây dựng mô hình dự đoán điểm thi của sinh viên dựa trên số giờ học.

Xây dựng mô hình dự đoán giá nhà

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Thực hành xây dựng mô hình dự đoán giá nhà từ dữ liệu Boston Housing.

17

### Notes:

<!-- Slide number: 18 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:55-d0shoms75iks832je3m0.png](Image1.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
THANKS

### Notes: