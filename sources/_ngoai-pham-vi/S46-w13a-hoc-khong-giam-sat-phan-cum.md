<!-- source: S46 | 01-BAI-GIANG/Slides/W13a_Hoc-khong-giam-sat_Phan-cum.pptx -->
# [S46] W13a_Hoc-khong-giam-sat_Phan-cum.pptx

<!-- Slide number: 1 -->

# Học Không Giám Sát – phân Cụm (Clustering)

### Notes:

<!-- Slide number: 2 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:04-d0shoa475iks832je3c0.png](Image1.jpg)

# Nội dung
Bài tập

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Thực hành phân cụm

Thuật toán K-Means

Tổng quan về phân cụm

2

### Notes:

<!-- Slide number: 3 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
TỔNG QUAN VỀ PHÂN CỤM
3

### Notes:

<!-- Slide number: 4 -->

Định nghĩa phân cụm

Bài toán phân cụm

phân cụm là bài toán tìm các nhóm tự nhiên trong dữ liệu mà không cần nhãn. Ví dụ: phân nhóm khách hàng dựa trên hành vi mua hàng.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Ý nghĩa thực tế

phân cụm giúp khám phá cấu trúc dữ liệu, phân khúc thị trường, phân tích hình ảnh.
02

Ví dụ
Dựa trên dữ liệu về thu nhập và chi tiêu của khách hàng, tìm các nhóm khách hàng có đặc điểm tương tự.

03

4
4

### Notes:

<!-- Slide number: 5 -->

Các thuật toán phân cụm

02

01

03
Ý tưởng

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Ý tưởng của K-Means là chọn số cụm k, sau đó tìm các tâm cụm để giảm thiểu khoảng cách từ các điểm đến tâm.
Ví dụ
K-Means
Áp dụng K-Means trên dữ liệu Iris để tìm 3 loài hoa mà không cần nhãn.
K-Means là thuật toán phổ biến nhất, tìm các tâm cụm để phân nhóm dữ liệu.
5
5

### Notes:

<!-- Slide number: 6 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
02

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
THUẬT TOÁN K-MEANS
6

### Notes:

<!-- Slide number: 7 -->

Cách hoạt động của K-Means

Quy trình
Quy trình của K-Means bao gồm: chọn số cụm k, khởi tạo tâm cụm, gán nhãn cho các điểm, cập nhật tâm cụm, lặp lại cho đến khi hội tụ.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Ví dụ
Lợi ích
Ví dụ: Áp dụng K-Means trên dữ liệu Iris, khởi tạo 3 tâm cụm, gán nhãn cho các điểm, sau đó cập nhật tâm cụm.
K-Means đơn giản, dễ hiểu và hiệu quả trong việc tìm các nhóm tự nhiên.
7
7

### Notes:

<!-- Slide number: 8 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Định nghĩa
Elbow method là phương pháp chọn số cụm k dựa trên tổng khoảng cách từ các điểm đến tâm cụm.

Ví dụ

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Lựa chọn số cụm (Elbow Method)
Ví dụ: Vẽ đồ thị tổng khoảng cách theo số cụm k, chọn số cụm khi đồ thị xuất hiện "góc khuỷu".
Ý nghĩa
Elbow method giúp chọn số cụm phù hợp, tránh chọn quá nhiều hoặc quá ít cụm.
8
8

### Notes:

<!-- Slide number: 9 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
03

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
THỰC HÀNH PHÂN CỤM
9

### Notes:

<!-- Slide number: 10 -->

Áp dụng K-Means trên dữ liệu Iris

Chuẩn bị dữ liệu
Đọc dữ liệu Iris từ file CSV. Ví dụ: `df = pd.read_csv('iris.csv')`.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Áp dụng K-Means

Áp dụng K-Means trên dữ liệu Iris mà không cần nhãn.
Ví dụ: `kmeans = KMeans(n_clusters=3).fit(df)`.
02

Kiểm tra kết quả
Kiểm tra kết quả phân cụm bằng cách so sánh với nhãn thực tế. Ví dụ: `df['cluster'] = kmeans.labels_`.

03

10

### Notes:

<!-- Slide number: 11 -->

Phân nhóm khách hàng

02

01

03
Áp dụng K-Means
Áp dụng K-Means để phân nhóm khách hàng.
Ví dụ: `kmeans = KMeans(n_clusters=3).fit(df[['income', 'spending']])`.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Kiểm tra kết quả
Chuẩn bị dữ liệu
Kiểm tra kết quả phân nhóm bằng cách vẽ biểu đồ scatter plot.
Ví dụ: `plt.scatter(df['income'], df['spending'], c=kmeans.labels_)`.
Đọc dữ liệu về thu nhập và chi tiêu của khách hàng.
Ví dụ: `df = pd.read_csv('customer_data.csv')`.
11

### Notes:

<!-- Slide number: 12 -->

Bài tập: Áp dụng K-Means để nén ảnh

Chuẩn bị dữ liệu
Đọc dữ liệu ảnh từ file. Ví dụ: `image = imread('image.jpg')`.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Áp dụng K-Means
Kiểm tra kết quả

Áp dụng K-Means để nén ảnh, giảm số lượng màu.
Ví dụ: `kmeans = KMeans(n_clusters=8).fit(image.reshape(-1, 3))`.
Kiểm tra kết quả nén ảnh bằng cách hiển thị ảnh.
Ví dụ: `plt.imshow(kmeans.cluster_centers_[kmeans.labels_].reshape(image.shape))`.
12

### Notes:

<!-- Slide number: 13 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Áp dụng K-Means trên dữ liệu Iris
Thực hành áp dụng K-Means trên dữ liệu Iris để tìm 3 loài hoa mà không cần nhãn.

Phân nhóm khách hàng

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Bài tập về nhà
Thực hành phân nhóm khách hàng dựa trên thu nhập và chi tiêu.
Áp dụng K-Means để nén ảnh
Thực hành áp dụng K-Means để nén ảnh, giảm số lượng màu.
13

### Notes:

<!-- Slide number: 14 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:55-d0shoms75iks832je3m0.png](Image1.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
THANKS

### Notes: