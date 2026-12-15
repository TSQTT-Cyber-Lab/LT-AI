<!-- source: S40 | 01-BAI-GIANG/Slides/W10_Truc-quan-hoa-du-lieu.pptx -->
# [S40] W10_Truc-quan-hoa-du-lieu.pptx

<!-- Slide number: 1 -->

# Trực Quan Hóa Dữ Liệu với Matplotlib & Seaborn

### Notes:

<!-- Slide number: 2 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:04-d0shoa475iks832je3c0.png](Image1.jpg)

# Nội dung
Thực hành trực quan hóa

Giới thiệu Seaborn

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Giới thiệu Matplotlib

Giới thiệu về trực quan hóa dữ liệu

2

### Notes:

<!-- Slide number: 3 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
GIỚI THIỆU VỀ TRỰC QUAN HÓA DỮ LIỆU
3

### Notes:

<!-- Slide number: 4 -->

Ý nghĩa của trực quan hóa

Định nghĩa

Trực quan hóa dữ liệu là quá trình chuyển đổi dữ liệu thành hình ảnh để dễ dàng hiểu và phân tích. Giúp người dùng nhanh chóng nắm bắt thông tin.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Lợi ích
Ví dụ ứng dụng

Giúp phát hiện xu hướng, mẫu và quan hệ trong dữ liệu. Dễ dàng truyền đạt thông tin phức tạp cho người không chuyên.
Trong kinh doanh để theo dõi doanh thu, trong khoa học dữ liệu để phân tích mô hình, trong y tế để theo dõi sức khỏe bệnh nhân.
4

### Notes:

<!-- Slide number: 5 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
02

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
GIỚI THIỆU MATPLOTLIB
5

### Notes:

<!-- Slide number: 6 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Figure
Figure là khung tổng thể chứa tất cả các phần tử của biểu đồ. Có thể điều chỉnh kích thước và bố cục của figure.

Axes

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Các thành phần của biểu đồ
Axes là vùng vẽ biểu đồ, chứa dữ liệu và các phần tử như title, labels. Một figure có thể chứa nhiều axes.
Title và Labels
Title là tiêu đề biểu đồ, labels là nhãn trục. Chúng giúp người xem hiểu ý nghĩa của biểu đồ.
6

### Notes:

<!-- Slide number: 7 -->

Các loại biểu đồ cơ bản

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:28-d0shog475iks832je3h0.png](Image1.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:28-d0shog475iks832je3h0.png](Image2.jpg)
Line Plot
Histogram
Line plot là biểu đồ đường, dùng để thể hiện xu hướng của dữ liệu theo thời gian hoặc trục số.
Ví dụ: `plt.plot(x, y)` vẽ đường liên kết các điểm (x, y).
Histogram là biểu đồ tần số, dùng để thể hiện phân phối của dữ liệu.
Ví dụ: `plt.hist(data)` vẽ phân phối của dữ liệu.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:28-d0shog475iks832je3h0.png](Image3.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:28-d0shog475iks832je3h0.png](Image4.jpg)

Bar Chart
Scatter Plot
Bar chart là biểu đồ cột, dùng để so sánh các giá trị của các nhóm.
Ví dụ: `plt.bar(x, y)` vẽ các cột với chiều cao y tại vị trí x.
Scatter plot là biểu đồ tán xạ, dùng để thể hiện mối quan hệ giữa hai biến.
Ví dụ: `plt.scatter(x, y)` vẽ các điểm (x, y).
7

### Notes:

<!-- Slide number: 8 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
03

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
GIỚI THIỆU SEABORN
8

### Notes:

<!-- Slide number: 9 -->

Seaborn là gì

Định nghĩa

Seaborn là thư viện trực quan hóa dữ liệu cấp cao, xây dựng trên Matplotlib. Giúp vẽ biểu đồ đẹp và phức tạp hơn một cách dễ dàng.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Lợi ích

Seaborn cung cấp nhiều kiểu biểu đồ đẹp và hữu ích, như heatmap, pairplot. Dễ dàng tùy chỉnh và tích hợp với Pandas.
02

Ví dụ
Vẽ heatmap thể hiện ma trận tương quan của dữ liệu bằng `sns.heatmap(data.corr())`.

03

9

### Notes:

<!-- Slide number: 10 -->

Các loại biểu đồ phổ biến

02

01

03
Pairplot
Heatmap
Pairplot là biểu đồ thể hiện mối quan hệ giữa các cặp biến trong dữ liệu. Dùng để khám phá dữ liệu.
Ví dụ: `sns.pairplot(data)` sẽ vẽ các biểu đồ tán xạ và phân phối của các cặp biến.
Heatmap là biểu đồ thể hiện ma trận số liệu dưới dạng màu sắc. Dùng để thể hiện tương quan giữa các biến.
Ví dụ: `sns.heatmap(data.corr(), annot=True)` sẽ vẽ heatmap với giá trị tương quan.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Boxplot
Boxplot là biểu đồ hộp, dùng để thể hiện phân bố của dữ liệu theo nhóm.
Ví dụ: `sns.boxplot(x='group', y='value', data=data)` sẽ vẽ boxplot của dữ liệu theo nhóm.
10

### Notes:

<!-- Slide number: 11 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
04

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
THỰC HÀNH TRỰC QUAN HÓA
11

### Notes:

<!-- Slide number: 12 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Vẽ Histogram
Dùng Matplotlib vẽ biểu đồ phân phối tuổi của hành khách Titanic.
Ví dụ: `plt.hist(df_titanic['age'].dropna(), bins=20)` sẽ vẽ phân phối tuổi.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Vẽ biểu đồ phân phối tuổi
Thêm Title và Labels
Thêm tiêu đề và nhãn trục cho biểu đồ.
Ví dụ: `plt.title('Phân phối tuổi của hành khách Titanic')` và `plt.xlabel('Tuổi')`, `plt.ylabel('Số lượng')`.
Hiển thị biểu đồ
Hiển thị biểu đồ bằng lệnh `plt.show()` để xem kết quả.
12

### Notes:

<!-- Slide number: 13 -->

Vẽ biểu đồ so sánh tỉ lệ sống sót

Vẽ Bar Chart
Dùng Matplotlib vẽ biểu đồ so sánh tỉ lệ sống sót giữa các hạng vé. Ví dụ: `plt.bar(df_titanic['class'].unique(), df_titanic.groupby('class')['survived'].mean())`.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Thêm Title và Labels
Hiển thị biểu đồ

Thêm tiêu đề và nhãn trục cho biểu đồ.
Ví dụ: `plt.title('Tỉ lệ sống sót theo hạng vé')` và `plt.xlabel('Hạng vé')`, `plt.ylabel('Tỉ lệ sống sót')`.
Hiển thị biểu đồ bằng lệnh `plt.show()` để xem kết quả.
13

### Notes:

<!-- Slide number: 14 -->

Vẽ Heatmap thể hiện tương quan

Tính ma trận tương quan

Tính ma trận tương quan của dữ liệu bằng lệnh `corr_matrix = df.corr()`.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Vẽ Heatmap

Dùng Seaborn vẽ heatmap thể hiện ma trận tương quan. Ví dụ: `sns.heatmap(corr_matrix, annot=True)` sẽ vẽ heatmap với giá trị tương quan.

02
Hiển thị biểu đồ
Hiển thị biểu đồ bằng lệnh `plt.show()` để xem kết quả.

03

14

### Notes:

<!-- Slide number: 15 -->

Trực quan hóa dữ liệu Iris

02

01

03
Thêm Title
Thêm tiêu đề cho biểu đồ. Ví dụ: `plt.title('Mối quan hệ giữa chiều dài và chiều rộng của cánh hoa Iris')`.
Vẽ Pairplot

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Hiển thị biểu đồ
Dùng Seaborn vẽ pairplot của dữ liệu Iris để tìm mối quan hệ giữa chiều dài và chiều rộng của cánh hoa. Ví dụ: `sns.pairplot(df_iris)` sẽ vẽ các biểu đồ tán xạ và phân phối.
Hiển thị biểu đồ bằng lệnh `plt.show()` để xem kết quả.
15

### Notes:

<!-- Slide number: 16 -->

Hệ thống nội dung đã học

01

02

03

04

Trực quan hóa dữ liệu
Matplotlib
Seaborn
Thực hành
Seaborn là thư viện cấp cao hơn, giúp vẽ biểu đồ đẹp và phức tạp hơn một cách dễ dàng, như heatmap, pairplot.
Matplotlib là thư viện cơ bản để vẽ các loại biểu đồ như line plot, bar chart, histogram, scatter plot.
Thực hành vẽ biểu đồ phân phối tuổi, biểu đồ so sánh tỉ lệ sống sót và heatmap thể hiện tương quan.
Trực quan hóa dữ liệu giúp chuyển đổi dữ liệu thành hình ảnh để dễ dàng hiểu và phân tích.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
16

### Notes:

<!-- Slide number: 17 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Vẽ biểu đồ phân phối tuổi
Vẽ biểu đồ phân phối tuổi của hành khách Titanic và so sánh tỉ lệ sống sót giữa các hạng vé.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Bài tập về nhà
Vẽ heatmap
Vẽ heatmap thể hiện ma trận tương quan của dữ liệu Titanic.
Trực quan hóa dữ liệu Iris
Trực quan hóa bộ dữ liệu Iris để tìm mối quan hệ giữa chiều dài và chiều rộng của các loại cánh hoa.
17

### Notes:

<!-- Slide number: 18 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:55-d0shoms75iks832je3m0.png](Image1.jpg)

THANKS

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

### Notes: