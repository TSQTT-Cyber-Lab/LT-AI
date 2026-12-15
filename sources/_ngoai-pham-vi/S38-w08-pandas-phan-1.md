<!-- source: S38 | 01-BAI-GIANG/Slides/W08_Pandas-phan-1.pptx -->
# [S38] W08_Pandas-phan-1.pptx

<!-- Slide number: 1 -->
THAO TÁC DỮ LIỆU VỚI PANDAS (PHẦN 1)

<!-- Slide number: 2 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:04-d0shoa475iks832je3c0.png](Image1.jpg)

Nội dung
Giới thiệu Pandas

Series và DataFrame

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Đọc và ghi dữ liệu

Lọc dữ liệu
Truy cập dữ liệu

Các hàm kiểm tra dữ liệu cơ bản

Bài tập thực hành
2

### Notes:

<!-- Slide number: 3 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
01

![](Picture9.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
GIỚI THIỆU PANDAS
3

### Notes:

<!-- Slide number: 4 -->

Khái niệm Pandas

02

01

Ứng dụng
03
Pandas được sử dụng rộng rãi trong khoa học dữ liệu, tài chính, thống kê và nhiều lĩnh vực khác. Nó giúp xử lý dữ liệu lớn, thực hiện các phép toán phức tạp và trực quan hóa dữ liệu.
Lợi ích
Định nghĩa

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Pandas là thư viện Python mạnh mẽ, hỗ trợ phân tích dữ liệu. Nó cung cấp hai cấu trúc dữ liệu chính: Series và DataFrame, giúp lưu trữ và thao tác dữ liệu hiệu quả.
Pandas cho phép dễ dàng đọc, ghi dữ liệu từ nhiều định dạng như CSV, Excel. Nó có khả năng xử lý dữ liệu thiếu, dữ liệu trùng lặp và hỗ trợ các phép toán vector hóa.
4

### Notes:

<!-- Slide number: 5 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Cài đặt qua pip
Để cài đặt Pandas, bạn có thể sử dụng lệnh `pip install pandas`. Sau khi cài đặt, bạn có thể import vào script Python của mình.

Kiểm tra phiên bản

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Cài đặt Pandas
Bạn có thể kiểm tra phiên bản Pandas đã cài đặt bằng lệnh `pd.__version__`. Điều này giúp đảm bảo bạn đang sử dụng phiên bản phù hợp.
Import Pandas
Để sử dụng Pandas, bạn cần import nó vào script. Thông thường, chúng ta sử dụng lệnh `import pandas as pd`.
5

### Notes:

<!-- Slide number: 6 -->
# Cài đặt và kiểm tra phiên bản

![](Picture4.jpg)

![](Picture6.jpg)
6

<!-- Slide number: 7 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
02

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
SERIES VÀ DATAFRAME
7

### Notes:

<!-- Slide number: 8 -->

Series

Định nghĩa
Series là cấu trúc dữ liệu một chiều của Pandas, tương tự như một cột trong bảng. Nó có thể lưu trữ dữ liệu của bất kỳ kiểu nào.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Tạo Series

Bạn có thể tạo Series từ một list, dictionary hoặc array.
Ví dụ: `s = pd.Series([1, 2, 3])`.
02

Truy cập dữ liệu
Truy cập dữ liệu trong Series qua index. Ví dụ: `s[0]` sẽ trả về giá trị đầu tiên của Series.

03

8

### Notes:

<!-- Slide number: 9 -->
# Cách tạo Pandas Series
Ví dụ:
import pandas
dataset_languages = ['Python','C#','C++','PHP']
data = pandas.Series(dataset_languages)
print(data)

Kết quả :
0    Python
1        C#
2       C++
3       PHP
dtype: object
9

<!-- Slide number: 10 -->

DataFrame

Định nghĩa
DataFrame là cấu trúc dữ liệu hai chiều của Pandas, tương tự như một bảng. Nó có thể lưu trữ dữ liệu của nhiều kiểu khác nhau.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Tạo DataFrame
Truy cập dữ liệu

Bạn có thể tạo DataFrame từ một dictionary, list của dictionaries hoặc một array hai chiều.
Ví dụ: `df = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})`.
Truy cập dữ liệu trong DataFrame qua column name.
Ví dụ: `df['A']` sẽ trả về một Series chứa dữ liệu của cột A.
10

### Notes:

<!-- Slide number: 11 -->
# Series và DataFrame

![](Picture3.jpg)
11

<!-- Slide number: 12 -->
# Cách tạo DataFrames từ các Series
Ví dụ:
import pandas
data_series = { "Ngay1" :[500, 600, 800],"Soluong": [10, 20, 30]}
data = pandas.DataFrame(data_series)
print(data)
Kết quả :
   Ngay1  Soluong
0    500       10
1    600       20
2    800       30
12

<!-- Slide number: 13 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
03

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
ĐỌC VÀ GHI DỮ LIỆU
13

### Notes:

<!-- Slide number: 14 -->

Đọc dữ liệu từ CSV

Hàm read_csv
Để đọc dữ liệu từ file CSV, bạn sử dụng hàm `pd.read_csv('file.csv')`. Nó sẽ trả về một DataFrame.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Ví dụ

Đọc file Titanic.csv và lưu vào DataFrame
`df = pd.read_csv('titanic.csv')`.
02

Các tham số
Hàm `read_csv` có nhiều tham số như `sep`, `header`, `index_col` để tùy chỉnh cách đọc dữ liệu.

03

14

### Notes:

<!-- Slide number: 15 -->
# Ví dụ đọc file CSV trong Python
Ví dụ, tạo một file csv_demo.csv có nội dung như sau:
name,department,birthday month
Parker,Accounting,November
Smith,IT,October
Chương trình sau đọc file csv:
import csv
with open('D:/test/csv_demo.csv') as csv_file:
    csv_reader = csv.reader(csv_file, delimiter=',')
    line_count = 0
    for row in csv_reader:
        if line_count == 0:
            print(f'Tên các cột là: {", ".join(row)}')
            line_count += 1
        else:
            print(f'\t{row[0]} làm việc trong {row[1]}, và được sinh ra tháng {row[2]}.')
            line_count += 1
    print(f'Đã đọc {line_count} lines.')

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

![](Picture5.jpg)
15

<!-- Slide number: 16 -->

Đọc dữ liệu từ Excel

02

01

03
Ví dụ
Hàm read_excel
Các tham số

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Đọc file Iris.xlsx và lưu vào DataFrame `df = pd.read_excel('iris.xlsx')`
Để đọc dữ liệu từ file Excel, sử dụng hàm `pd.read_excel('file.xlsx’)`.
Nó cũng trả về một DataFrame.
Hàm `read_excel` có tham số `sheet_name` để chỉ định sheet cần đọc trong file Excel.
16

### Notes:

<!-- Slide number: 17 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Hàm to_csv
Để ghi dữ liệu từ DataFrame vào file CSV, bạn sử dụng hàm `df.to_csv('file.csv')`.

Ví dụ

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Ghi dữ liệu vào CSV
Ví dụ: Ghi DataFrame `df` vào file Titanic.csv: `df.to_csv('titanic.csv')`.
Các tham số
Hàm `to_csv` có tham số `index` để quyết định có ghi index vào file hay không.
17

### Notes:

<!-- Slide number: 18 -->

Ghi dữ liệu vào Excel

Hàm to_excel
Để ghi dữ liệu từ DataFrame vào file Excel, bạn sử dụng hàm `df.to_excel('file.xlsx')`.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Ví dụ
Các tham số
Ghi DataFrame `df` vào file Iris.xlsx: `df.to_excel('iris.xlsx')`.
Hàm `to_excel` có tham số `sheet_name` để đặt tên sheet trong file Excel.
18

### Notes:

<!-- Slide number: 19 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
04

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
TRUY CẬP DỮ LIỆU
19

### Notes:

<!-- Slide number: 20 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Định nghĩa
`loc` là phương pháp truy cập dữ liệu qua label. Bạn có thể truy cập dữ liệu qua index label hoặc column name.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
loc (location)
Ví dụ
Lấy dữ liệu của hàng có index label 'A' và cột 'B': `df.loc['A', 'B']`.
Ứng dụng
`loc` thường được sử dụng khi bạn muốn truy cập dữ liệu theo tên cột hoặc hàng.
20

### Notes:

<!-- Slide number: 21 -->

iloc

02

01

03
Ví dụ
Lấy dữ liệu của hàng có index 0 và cột 1: `df.iloc[0, 1]`.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Định nghĩa
Ứng dụng
`iloc` là phương pháp truy cập dữ liệu qua vị trí. Ta có thể truy cập dữ liệu qua số index hoặc số cột.
`iloc` thường được sử dụng khi muốn truy cập dữ liệu theo vị trí, không quan tâm đến tên cột hoặc hàng.
21

### Notes:

<!-- Slide number: 22 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
05

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
LỌC DỮ LIỆU
22

### Notes:

<!-- Slide number: 23 -->

Boolean Indexing

Định nghĩa
Lọc dữ liệu qua điều kiện logic. Bạn có thể sử dụng các toán tử so sánh như `>`, `<`, `==` để tạo điều kiện lọc dữ liệu.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Ví dụ

Lọc ra các hành khách nam trên 30 tuổi trong Titanic: `df[(df['sex'] == 'male') & (df['age'] > 30)]`.
02

Ứng dụng
Boolean Indexing giúp bạn lọc dữ liệu theo các điều kiện phức tạp, phù hợp với phân tích dữ liệu.

03

23

### Notes:

<!-- Slide number: 24 -->
# Ví dụ Boolean Array Indexing
import numpy as np
x = np.array([[ 0,  1,  2],[ 3,  4,  5],[ 6,  7,  8],[ 9, 10, 11]])
print ‘Mảng nhập vào là:'
print x
print '\n'
# Now we will print the items greater than 5
print ‘Các phần tử lớn hơn 5 là:'
print x[x > 5]
Kết quả :
Mảng nhập vào là :
[[ 0  1  2]
 [ 3  4  5]
 [ 6  7  8]
 [ 9 10 11]]
 Các phần tử lớn hơn 5 là:
[ 6  7  8  9 10 11]

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
24

<!-- Slide number: 25 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
06

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
CÁC HÀM KIỂM TRA DỮ LIỆU CƠ BẢN
25

### Notes:

<!-- Slide number: 26 -->

head()

Định nghĩa
Hàm `head()` trả về 5 dòng đầu tiên của DataFrame. Bạn có thể chỉ định số lượng dòng cần trả về.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Ví dụ
Ứng dụng
Lấy 3 dòng đầu tiên của DataFrame: `df.head(3)`.
`head()` giúp bạn nhanh chóng xem cấu trúc dữ liệu của DataFrame.
26

### Notes:

<!-- Slide number: 27 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Định nghĩa
Hàm `tail()` trả về 5 dòng cuối của DataFrame. Bạn có thể chỉ định số lượng dòng cần trả về.

Ví dụ

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
tail()
Lấy 3 dòng cuối của DataFrame: `df.tail(3)`.
Ứng dụng
`tail()` giúp kiểm tra dữ liệu cuối của DataFrame.
27

### Notes:

<!-- Slide number: 28 -->

info()

Định nghĩa
Hàm `info()` trả về thông tin về DataFrame, bao gồm số lượng dòng, cột, kiểu dữ liệu và số lượng dữ liệu không null.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Ví dụ

In thông tin của DataFrame: `df.info()`.
02

Ứng dụng
`info()` giúp bạn tổng quan về cấu trúc và chất lượng dữ liệu của DataFrame.

03

28

### Notes:

<!-- Slide number: 29 -->

describe()

02

01

03
Ví dụ

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
In thống kê mô tả của DataFrame: `df.describe()`.
Ứng dụng
Định nghĩa
`describe()` giúp bạn nhanh chóng hiểu về phân phối dữ liệu của DataFrame.
Hàm `describe()` trả về thống kê mô tả của DataFrame, bao gồm mean, std, min, max, quartiles.
29

### Notes:

<!-- Slide number: 30 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
07

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
BÀI TẬP THỰC HÀNH
30

### Notes:

<!-- Slide number: 31 -->

Đọc file CSV

Bài tập
Đọc file Titanic.csv và Iris.csv vào DataFrame.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Ví dụ
Kiểm tra
`df_titanic = pd.read_csv('titanic.csv')` và `df_iris = pd.read_csv('iris.csv')`.
Kiểm tra số lượng dòng, cột của DataFrame Titanic và Iris.
31

### Notes:

<!-- Slide number: 32 -->

Trích xuất dữ liệu

Bài tập
Trích xuất cột 'age' từ DataFrame Titanic và cột 'sepal_length' từ DataFrame Iris.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Ví dụ

`age = df_titanic['age']` và `sepal_length = df_iris['sepal_length']`.
02

Kiểm tra
Kiểm tra kiểu dữ liệu của cột 'age' và 'sepal_length'.

03

32

### Notes:

<!-- Slide number: 33 -->

Lọc dữ liệu

02

01

03
Ví dụ
`male_over_30 = df_titanic[(df_titanic['sex'] == 'male') & (df_titanic['age'] > 30)]`.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Kiểm tra
Bài tập
Kiểm tra số lượng dòng của DataFrame male_over_30.
Lọc ra các hành khách nam trên 30 tuổi trong Titanic.
33

### Notes:

<!-- Slide number: 34 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Bài tập
Tìm hiểu và báo cáo số lượng dòng, cột, kiểu dữ liệu, thống kê mô tả của DataFrame Titanic.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Thông tin cơ bản
Ví dụ
`df_titanic.info()` và `df_titanic.describe()`.
Kiểm tra
Kiểm tra kết quả của info() và describe().
34

### Notes:

<!-- Slide number: 35 -->

Bài tập về nhà

Thông tin cơ bản
Trích xuất dữ liệu
Tìm hiểu và báo cáo số lượng dòng, cột, kiểu dữ liệu, thống kê mô tả của DataFrame Titanic.
Lọc dữ liệu
Đọc file CSV
Trích xuất cột 'age' từ DataFrame Titanic và cột 'sepal_length' từ DataFrame Iris.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Lọc ra các hành khách nam trên 30 tuổi trong Titanic.
Đọc file Titanic.csv và Iris.csv vào DataFrame.
35

### Notes:

<!-- Slide number: 36 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:55-d0shoms75iks832je3m0.png](Image1.jpg)

THANKS

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
36

### Notes: