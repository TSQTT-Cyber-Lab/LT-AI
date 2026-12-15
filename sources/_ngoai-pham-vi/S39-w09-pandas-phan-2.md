<!-- source: S39 | 01-BAI-GIANG/Slides/W09_Pandas-phan-2.pptx -->
# [S39] W09_Pandas-phan-2.pptx

<!-- Slide number: 1 -->

# Thao Tác Dữ Liệu với Pandas (Phần 2)

### Notes:

<!-- Slide number: 2 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:04-d0shoa475iks832je3c0.png](Image1.jpg)

# Nội dung

Thực hành
Gộp các DataFrame

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Phép toán groupby

Thao tác với cột

Xử lý dữ liệu thiếu

2

### Notes:

<!-- Slide number: 3 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
XỬ LÝ DỮ LIỆU THIẾU
3

### Notes:

<!-- Slide number: 4 -->

Kiểm tra dữ liệu thiếu

Hàm isnull()
Hàm `isnull()` trả về DataFrame cùng kích thước, chứa `True` nếu dữ liệu thiếu, `False` nếu không.
Ví dụ: `df.isnull()` giúp ta nhanh chóng xác định dữ liệu thiếu.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Hàm notnull()
Kiểm tra tổng số thiếu

Hàm `notnull()` trả về DataFrame cùng kích thước, chứa `True` nếu dữ liệu không thiếu, `False` nếu thiếu.
Ví dụ: `df.notnull()` giúp ta lọc dữ liệu không thiếu.
Có thể sử dụng `df.isnull().sum()` để tính tổng số dữ liệu thiếu theo từng cột.
Ví dụ: `df['age'].isnull().sum()` trả về số lượng giá trị thiếu trong cột 'age'.
4

### Notes:

<!-- Slide number: 5 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Hàm dropna()
Hàm `dropna()` loại bỏ các dòng hoặc cột có dữ liệu thiếu.
Ví dụ: `df.dropna()` sẽ xoá các dòng có dữ liệu thiếu. Tham số `axis=1` xoá cột.

Hàm fillna()

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Xử lý dữ liệu thiếu
Hàm `fillna()` điền dữ liệu thiếu bằng giá trị cụ thể.
Ví dụ: `df.fillna(0)` điền tất cả dữ liệu thiếu bằng 0. Ta cũng có thể điền bằng giá trị trung bình.
Điền giá trị trung bình
Để điền dữ liệu thiếu bằng giá trị trung bình, ta có thể sử dụng `df['column'].fillna(df['column'].mean())`.
Ví dụ: Điền tuổi thiếu trong Titanic bằng tuổi trung bình.
5

### Notes:

<!-- Slide number: 6 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
02

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
THAO TÁC VỚI CỘT
6

### Notes:

<!-- Slide number: 7 -->

Thêm cột

Thêm cột mới

Ta có thể thêm cột mới vào DataFrame bằng cách gán giá trị.
Ví dụ: `df['new_column'] = df['column1'] + df['column2']` sẽ tạo cột mới là tổng của hai cột.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Thêm cột từ list
Ta cũng có thể thêm cột từ một list.
Ví dụ: `df['new_column'] = [1, 2, 3]` sẽ tạo cột mới với các giá trị trong list.

02
Thêm cột từ function
Ta có thể sử dụng `apply()` để tạo cột mới từ một function.
Ví dụ: `df['new_column'] = df['column'].apply(lambda x: x * 2)` sẽ tạo cột mới là gấp đôi cột cũ.

03

7

### Notes:

<!-- Slide number: 8 -->

Xóa cột

02

01

03
Xóa nhiều cột
Ta có thể xoá nhiều cột cùng lúc.
Ví dụ: `df.drop(['column1', 'column2'], axis=1)` sẽ xoá hai cột 'column1' và 'column2'.
Kiểm tra cột đã xoá
Xóa cột bằng drop()

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Sau khi xoá cột, ta có thể kiểm tra bằng `df.columns` để xem các cột còn lại.
Ta có thể xoá cột bằng hàm `drop()`.
Ví dụ: `df.drop('column', axis=1)` sẽ xoá cột 'column'. Tham số `axis=1` chỉ định xoá cột.
8

### Notes:

<!-- Slide number: 9 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Đổi tên bằng rename()
Ta có thể đổi tên cột bằng hàm `rename()`.
Ví dụ: `df.rename(columns={'old_name': 'new_name'})` sẽ đổi tên cột 'old_name' thành 'new_name'.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Đổi tên nhiều cột
Đổi tên cột
Ta có thể đổi tên nhiều cột cùng lúc.
Ví dụ: `df.rename(columns={'old_name1': 'new_name1', 'old_name2': 'new_name2'})` sẽ đổi tên hai cột.
Kiểm tra tên cột mới
Sau khi đổi tên, ta có thể kiểm tra bằng `df.columns` để xem tên cột đã thay đổi.
9

### Notes:

<!-- Slide number: 10 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
03

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
PHÉP TOÁN GROUPBY
10

### Notes:

<!-- Slide number: 11 -->

Tổng hợp dữ liệu

Hàm groupby()
Hàm `groupby()` giúp ta tổng hợp dữ liệu theo nhóm. Ví dụ: `df.groupby('column')` sẽ nhóm dữ liệu theo cột 'column'.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Tính giá vé trung bình
Tính tỉ lệ sống sót

Bạn có thể sử dụng `groupby()` để tính giá vé trung bình.
Ví dụ: `df.groupby('class')['fare'].mean()` sẽ trả về giá vé trung bình theo hạng khoang.
Bạn có thể sử dụng `groupby()` để tính tỉ lệ sống sót.
Ví dụ: `df.groupby('sex')['survived'].mean()` sẽ trả về tỉ lệ sống sót theo giới tính.
11

### Notes:

<!-- Slide number: 12 -->

Áp dụng nhiều phép toán

Hàm agg()

Ta có thể sử dụng `agg()` để áp dụng nhiều phép toán.
Ví dụ: `df.groupby('column').agg(['mean', 'sum', 'count'])` sẽ trả về các giá trị trung bình, tổng và số lượng.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Tính tổng doanh thu
Ta có thể sử dụng `groupby()` và `agg()` để tính tổng doanh thu theo từng khu vực.
Ví dụ: `df.groupby('region')['revenue'].sum()` sẽ trả về tổng doanh thu.

02
Kiểm tra kết quả
Sau khi tính toán, ta có thể kiểm tra kết quả bằng `head()` hoặc `tail()` để xem các giá trị đầu hoặc cuối.

03

12

### Notes:

<!-- Slide number: 13 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
04

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
GỘP CÁC DATAFRAME
13

### Notes:

<!-- Slide number: 14 -->

Gộp theo merge()

02

01

03
Gộp theo cột
Ví dụ: Gộp DataFrame `df1` và `df2` theo cột 'id': `pd.merge(df1, df2, on='id')`. Kết quả sẽ là DataFrame mới chứa dữ liệu từ cả hai.
Kiểm tra kết quả gộp
Định nghĩa merge()

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Sau khi gộp, ta có thể kiểm tra kết quả bằng `info()` để xem số lượng dòng và cột.
Hàm `merge()` giúp ta gộp hai DataFrame theo cột chung.
Ví dụ: `pd.merge(df1, df2, on='column')` sẽ gộp `df1` và `df2` theo cột 'column'.
14

### Notes:

<!-- Slide number: 15 -->

Gộp theo concat()

Định nghĩa concat()

Hàm `concat()` giúp ta gộp hai DataFrame theo trục. Ví dụ: `pd.concat([df1, df2], axis=0)` sẽ gộp `df1` và `df2` theo trục hàng.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Gộp theo hàng
Kiểm tra kết quả gộp
Ví dụ: Gộp DataFrame `df1` và `df2` theo hàng: `pd.concat([df1, df2], axis=0)`. Kết quả sẽ là DataFrame mới chứa dữ liệu từ cả hai.
Sau khi gộp, ta có thể kiểm tra kết quả bằng `info()` để xem số lượng dòng và cột.

15

### Notes:

<!-- Slide number: 16 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
05

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
THỰC HÀNH
16

### Notes:

<!-- Slide number: 17 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Bài tập điền tuổi thiếu
Điền giá trị tuổi bị thiếu trong Titanic bằng giá trị trung bình.
Ví dụ: `df_titanic['age'].fillna(df_titanic['age'].mean(), inplace=True)`.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Làm sạch dữ liệu Titanic
Kiểm tra tuổi đã điền
Sau khi điền, ta có thể kiểm tra bằng `df_titanic['age'].isnull().sum()` để xem còn dữ liệu thiếu không.
Tính tỉ lệ sống sót
Sử dụng `groupby()` để tính tỉ lệ sống sót theo giới tính.
Ví dụ: `df_titanic.groupby('sex')['survived'].mean()`.
17

### Notes:

<!-- Slide number: 18 -->

Tính tổng doanh thu

Bài tập tính doanh thu
Từ một bộ dữ liệu bán hàng, tính tổng doanh thu theo từng khu vực.
Ví dụ: `df_sales.groupby('region')['revenue'].sum()`.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Kiểm tra kết quả

Sau khi tính toán, ta có thể kiểm tra kết quả bằng `head()` để xem các giá trị đầu.
02

Báo cáo kết quả
Báo cáo tổng doanh thu theo từng khu vực bằng cách in kết quả ra màn hình.

03

18

### Notes:

<!-- Slide number: 19 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:43-d0shojs75iks832je3l0.png](Image1.jpg)

Bài tập về nhà

Làm sạch dữ liệu Titanic
Điền giá trị tuổi bị thiếu trong Titanic bằng giá trị trung bình và tính tỉ lệ sống sót theo giới tính.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Tính tổng doanh thu
Từ một bộ dữ liệu bán hàng, tính tổng doanh thu theo từng khu vực và báo cáo kết quả.
19

### Notes:

<!-- Slide number: 20 -->
# Bài tập về nhà
Tạo DataFrame từ Dictionary
Tạo DataFrame từ List of Lists
Đọc và hiển thị dữ liệu từ file CSV
Truy cập và thay đổi dữ liệu trong DataFrame
Lọc dữ liệu cơ bản
Thêm cột mới vào DataFrame
 Sắp xếp dữ liệu
Tính toán thống kê mô tả đơn giản
Xử lý dữ liệu bị thiếu (Missing Data)
Nhóm dữ liệu và tổng hợp (Groupby)

<!-- Slide number: 21 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:55-d0shoms75iks832je3m0.png](Image1.jpg)

THANKS

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

### Notes: