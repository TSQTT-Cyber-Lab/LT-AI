<!-- source: S45 | 01-BAI-GIANG/Slides/W12b_Hoc-co-giam-sat_Phan-loai.pptx -->
# [S45] W12b_Hoc-co-giam-sat_Phan-loai.pptx

<!-- Slide number: 1 -->

# Học Có Giám Sát-Phân Loại (classification)

### Notes:

<!-- Slide number: 2 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:04-d0shoa475iks832je3c0.png](Image1.jpg)

# Nội dung

Bài tập
Thực hành xây dựng mô hình phân loại

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Đánh giá mô hình phân loại

Tổng quan về phân loại

2

### Notes:

<!-- Slide number: 3 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
TỔNG QUAN VỀ PHÂN LOẠI
3

### Notes:

<!-- Slide number: 4 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Bài toán phân loại
Phân loại là bài toán dự đoán nhãn rời rạc từ dữ liệu. Ví dụ: phân loại email là spam hay không spam.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Định nghĩa phân loại
Ý nghĩa thực tế
Phân loại được ứng dụng rộng rãi trong y tế, tài chính, marketing.
Ví dụ
Dựa trên dữ liệu về kích thước cánh hoa và chiều dài đài hoa, dự đoán loài hoa Iris.
4

### Notes:

<!-- Slide number: 5 -->

Các thuật toán phân loại

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:28-d0shog475iks832je3h0.png](Image1.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:28-d0shog475iks832je3h0.png](Image2.jpg)
Hồi quy logistic
Cây quyết định
Hồi quy logistic là thuật toán phân loại dựa trên hàm logistic để dự đoán xác suất.
Cây quyết định là thuật toán phân loại dựa trên cây quyết định. Mỗi nhánh đại diện cho một quyết định.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:28-d0shog475iks832je3h0.png](Image3.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:28-d0shog475iks832je3h0.png](Image4.jpg)

K-Nearest Neighbors (KNN)
Ví dụ
KNN là thuật toán phân loại dựa trên láng giềng gần nhất. Dự đoán nhãn của điểm mới dựa trên láng giềng.
Sử dụng hồi quy logistic để phân loại khả năng sống sót trên tàu Titanic.
5

### Notes:

<!-- Slide number: 6 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
02

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
ĐÁNH GIÁ MÔ HÌNH PHÂN LOẠI
6

### Notes:

<!-- Slide number: 7 -->

Các chỉ số đánh giá

Accuracy
Accuracy đo lường tỷ lệ dự đoán chính xác.
Ví dụ: Accuracy = 0.9 nghĩa là 90% dự đoán chính xác.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Precision

Precision đo lường tỷ lệ dự đoán dương đúng.
Ví dụ: Precision = 0.85.
02

Recall
Recall đo lường tỷ lệ thực tế dương được dự đoán đúng. Ví dụ: Recall = 0.9.

03

7

### Notes:

<!-- Slide number: 8 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:37-d0shoic75iks832je3kg.jpeg](Image1.jpg)

Các chỉ số đánh giá

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
F1-score
F1-score là trung bình hài hòa của precision và recall.
Ví dụ: F1-score = 0.87.

Confusion Matrix
Confusion matrix là ma trận thể hiện số lượng dự đoán đúng và sai.
Ví dụ: Ma trận 2x2 cho phân loại nhị phân.

8

### Notes:

<!-- Slide number: 9 -->

Ý nghĩa của các chỉ số

02

01

03

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Precision
Precision cho biết tỷ lệ dự đoán dương đúng.
Recall
Accuracy
Recall cho biết tỷ lệ thực tế dương được dự đoán đúng.
Accuracy cho biết tổng thể mô hình dự đoán chính xác bao nhiêu.
9

### Notes:

<!-- Slide number: 10 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:43-d0shojs75iks832je3l0.png](Image1.jpg)

Ý nghĩa của các chỉ số

F1-score
F1-score cân bằng giữa precision và recall.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Confusion Matrix
Confusion matrix giúp hiểu chi tiết sai sót của mô hình.
10

### Notes:

<!-- Slide number: 11 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
03

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
THỰC HÀNH XÂY DỰNG MÔ HÌNH PHÂN LOẠI
11

### Notes:

<!-- Slide number: 12 -->

Xây dựng mô hình phân loại hoa Iris

Chuẩn bị dữ liệu
Đọc dữ liệu Iris từ file CSV. Ví dụ: `df = pd.read_csv('iris.csv')`.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Chia tập dữ liệu
Huấn luyện mô hình
Chia dữ liệu thành tập huấn luyện và tập kiểm tra.
Ví dụ: `X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)`.
Huấn luyện mô hình phân loại bằng Logistic Regression.
Ví dụ: `model = LogisticRegression().fit(X_train, y_train)`.
12

### Notes:

<!-- Slide number: 13 -->

Đánh giá mô hình phân loại hoa iris

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:37-d0shoic75iks832je3jg.jpeg](Image1.jpg)

Đánh giá hiệu năng
Dự đoán trên tập test

Đánh giá mô hình bằng accuracy, precision, recall, F1-score.
Ví dụ: `accuracy = accuracy_score(y_test, y_pred)`.
Dự đoán nhãn trên tập kiểm tra.
Ví dụ: `y_pred = model.predict(X_test)`.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
13

### Notes:

<!-- Slide number: 14 -->

Xây dựng mô hình dự đoán khả năng sống sót trên tàu Titanic

Chuẩn bị dữ liệu
Đọc dữ liệu Titanic từ file CSV.
Ví dụ: `df = pd.read_csv('titanic.csv')`.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Chia tập dữ liệu
Chia dữ liệu thành tập huấn luyện và tập kiểm tra.
Ví dụ: `X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)`.

02

Huấn luyện mô hình
Huấn luyện mô hình phân loại bằng KNN.
Ví dụ: `model = KNeighborsClassifier().fit(X_train, y_train)`.

03

14

### Notes:

<!-- Slide number: 15 -->

Đánh giá mô hình dự đoán khả năng sống sót
Đánh giá hiệu năng

Đánh giá mô hình bằng accuracy, precision, recall, F1-score.
Ví dụ: `precision = precision_score(y_test, y_pred)`.

Dự đoán trên tập test

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Dự đoán nhãn trên tập kiểm tra.
Ví dụ: `y_pred = model.predict(X_test)`.

15

### Notes:

<!-- Slide number: 16 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
So sánh Logistic Regression và KNN
So sánh hiệu quả của Logistic Regression và KNN trên cùng dữ liệu. Ví dụ: So sánh accuracy của hai mô hình.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
So sánh hiệu quả của các thuật toán
So sánh Decision Tree
So sánh hiệu quả của Decision Tree với hai thuật toán trên. Ví dụ: So sánh F1-score của Decision Tree.
Kết luận
Kết luận thuật toán nào hiệu quả hơn dựa trên các chỉ số đánh giá.
16

### Notes:

<!-- Slide number: 17 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
04

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
BÀI TẬP
17

### Notes:

<!-- Slide number: 18 -->

Xây dựng mô hình phân loại email spam

Chuẩn bị dữ liệu
Huấn luyện mô hình

Đọc dữ liệu email từ file CSV. Ví dụ: `df = pd.read_csv('emails.csv')`.
Huấn luyện mô hình phân loại bằng Logistic Regression. Ví dụ: `model = LogisticRegression().fit(X_train, y_train)`.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Chia tập dữ liệu
Đánh giá mô hình

Chia dữ liệu thành tập huấn luyện và tập kiểm tra. Ví dụ: `X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)`.
Đánh giá mô hình bằng accuracy, precision, recall, F1-score. Ví dụ: `recall = recall_score(y_test, y_pred)`.
18

### Notes:

<!-- Slide number: 19 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3dg.jpeg](Image3.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3d0.png](Image2.jpg)
“
Bài tập về nhà

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:27-d0shofs75iks832je3f0.png](Image1.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Xây Dựng Mô Hình Phân Loại Email Spam
Thực hành xây dựng mô hình phân loại email spam dựa trên dữ liệu cho trước.
“
19

### Notes:

<!-- Slide number: 20 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:55-d0shoms75iks832je3m0.png](Image1.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
THANKS

### Notes: