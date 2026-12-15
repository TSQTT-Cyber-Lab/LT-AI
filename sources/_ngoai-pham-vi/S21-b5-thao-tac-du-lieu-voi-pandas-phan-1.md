<!-- source: S21 | 01-BAI-GIANG/LT AI_PDF/B5-THAO TÁC DỮ LIỆU VỚI PANDAS (PHẦN 1).pdf -->
# [S21] B5-THAO TÁC DỮ LIỆU VỚI PANDAS (PHẦN 1).pdf

TKRHƯOỜAN CGÔ NĐGẠ IN HGỌHCỆ T THHÁÔI NBGÌN THIN D ƯVÀƠ NBÁGN DẪN
TRƯỜNG ĐẠI HỌC THÁI BÌNH DƯƠNG
KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN
THAO TÁC DỮ
LIỆU VỚI PANDAS
(PHẦN 1)
TS. Phan Thanh Sơn, 0989.937.737, son.pt@tbd.edu.vn
Khánh Hoà, tháng 9 năm 2025
Khánh Hoà, tháng 9 năm 2025

Nội dung
Giới thiệu Pandas
Series và DataFrame
Đọc và ghi dữ liệu
Truy cập dữ liệu
Lọc dữ liệu
Các hàm kiểm tra dữ liệu cơ bản
Bài tập thực hành
2

01
GIỚI THIỆU
PANDAS
3

Khái niệm Pandas
02
01
Ứng dụng
03
Lợi ích
|     |     |     |     |     | Pandas  |     | được  | sử  | dụng  |     |     |     |     |
| --- | --- | --- | --- | --- | ------- | --- | ----- | --- | ----- | --- | --- | --- | --- |
Định nghĩa
|         |     |      |       |         | rộng  | rãi  | trong  | khoa  | học  |                          |     |     |     |
| ------- | --- | ---- | ----- | ------- | ----- | ---- | ------ | ----- | ---- | ------------------------ | --- | --- | --- |
| Pandas  | là  | thư  | viện  | Python  |       |      |        |       |      | Pandas cho phép dễ dàng  |     |     |     |
dữ liệu, tài chính, thống
mạnh  mẽ, hỗ  trợ  phân  tích  đọc,  ghi  dữ  liệu  từ  nhiều
|      |            |       |       |           | kê     | và    | nhiều  | lĩnh  | vực     |                           |       |      |       |
| ---- | ---------- | ----- | ----- | --------- | ------ | ----- | ------ | ----- | ------- | ------------------------- | ----- | ---- | ----- |
| dữ   | liệu.  Nó  | cung  |       | cấp  hai  |        |       |        |       |         | định                      | dạng  | như  | CSV,  |
|      |            |       |       |           | khác.  | Nó    | giúp   | xử    | lý  dữ  |                           |       |      |       |
| cấu  | trúc       | dữ    | liệu  | chính:    |        |       |        |       |         | Excel. Nó có khả năng xử  |       |      |       |
|      |            |       |       |           | liệu   | lớn,  | thực   | hiện  | các     |                           |       |      |       |
Series  và  DataFrame,  giúp  lý  dữ  liệu  thiếu,  dữ  liệu
|     |     |     |     |     | phép  | toán  | phức  | tạp  | và  |     |     |     |     |
| --- | --- | --- | --- | --- | ----- | ----- | ----- | ---- | --- | --- | --- | --- | --- |
lưu  trữ  và  thao  tác  dữ  liệu  trùng  lặp  và  hỗ  trợ  các
trực quan hóa dữ liệu.
| hiệu quả. |     |     |     |     |     |     |     |     |     | phép toán vector hóa. |     |     |     |
| --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --------------------- | --- | --- | --- |
4

Cài đặt qua pip
| Để    | cài  đặt  | Pandas,   | bạn  | có   | thể  | sử  dụng  |      | lệnh  |
| ----- | --------- | --------- | ---- | ---- | ---- | --------- | ---- | ----- |
| `pip  | install   | pandas`.  | Sau  | khi  | cài  | đặt,      | bạn  | có    |
thể import vào script Python của mình.
Kiểm tra phiên bản
Cài đặt Pandas
Bạn có thể kiểm tra phiên bản Pandas đã cài đặt
bằng lệnh `pd.__version__`. Điều này giúp đảm
bảo bạn đang sử dụng phiên bản phù hợp.
Import Pandas
| Để       | sử  dụng  | Pandas,  | bạn    | cần  | import  |           | nó  | vào   |
| -------- | --------- | -------- | ------ | ---- | ------- | --------- | --- | ----- |
| script.  | Thông     | thường,  | chúng  |      | ta      | sử  dụng  |     | lệnh  |
`import pandas as pd`.
5

Cài đặt và kiểm tra phiên bản
6

02
SERIES VÀ
DATAFRAME
7

Series
Định nghĩa
Series là cấu trúc dữ liệu một chiều của Pandas, tương tự như một
01
cột trong bảng. Nó có thể lưu trữ dữ liệu của bất kỳ kiểu nào.
Tạo Series
02 Bạn có thể tạo Series từ một list, dictionary hoặc array.
Ví dụ: `s = pd.Series([1, 2, 3])`.
Truy cập dữ liệu
Truy cập dữ liệu trong Series qua index. Ví dụ: `s[0]`
03
sẽ trả về giá trị đầu tiên của Series.
8

Cách tạo Pandas Series
Ví dụ:
import pandas
dataset_languages = ['Python','C#','C++','PHP']
data = pandas.Series(dataset_languages)
print(data)
Kết quả :
0 Python
1 C#
2 C++
3 PHP
dtype: object
9

DataFrame
Định nghĩa
DataFrame là cấu trúc dữ liệu hai chiều của Pandas, tương tự như một
bảng. Nó có thể lưu trữ dữ liệu của nhiều kiểu khác nhau.
Tạo DataFrame Truy cập dữ liệu
Bạn có thể tạo DataFrame từ một Truy cập dữ liệu trong DataFrame
dictionary, list của dictionaries
qua column name.
hoặc một array hai chiều.
Ví dụ: `df['A']` sẽ trả về một Series
Ví dụ: `df = pd.DataFrame({'A': [1,
chứa dữ liệu của cột A.
2], 'B': [3, 4]})`.
10

Series và DataFrame
11

Cách tạo DataFrames từ các Series
Ví dụ:
import pandas
data_series = { "Ngay1" :[500, 600, 800],"Soluong": [10, 20, 30]}
data = pandas.DataFrame(data_series)
print(data)
Kết quả :
Ngay1 Soluong
0 500 10
1 600 20
2 800 30
12

03
ĐỌC VÀ GHI
DỮ LIỆU
13

Đọc dữ liệu từ CSV
Hàm read_csv
Để đọc dữ liệu từ file CSV, bạn sử dụng hàm `pd.read_csv('file.csv')`.
01
Nó sẽ trả về một DataFrame.
Ví dụ
02 Đọc file Titanic.csv và lưu vào DataFrame
`df = pd.read_csv('titanic.csv')`.
Các tham số
Hàm `read_csv` có nhiều tham số như `sep`, `header`,
03
`index_col` để tùy chỉnh cách đọc dữ liệu.
14

Ví dụ đọc file CSV trong Python
| Ví dụ, | tạo                      | một | file csv_demo.csv |       |     | có nội | dung | như sau: |
| ------ | ------------------------ | --- | ----------------- | ----- | --- | ------ | ---- | -------- |
|        | name,department,birthday |     |                   | month |     |        |      |          |
Parker,Accounting,November
Smith,IT,October
| Chương                            |             | trình          | sau đọc              | file    | csv:           |     |     |     |
| --------------------------------- | ----------- | -------------- | -------------------- | ------- | -------------- | --- | --- | --- |
| import                            | csv         |                |                      |         |                |     |     |     |
| with open('D:/test/csv_demo.csv') |             |                |                      |         | as csv_file:   |     |     |     |
| csv_reader                        |             | =              | csv.reader(csv_file, |         | delimiter=',') |     |     |     |
| line_count                        |             | =              | 0                    |         |                |     |     |     |
| for                               | row         | in csv_reader: |                      |         |                |     |     |     |
| if                                | line_count  |                | == 0:                |         |                |     |     |     |
|                                   | print(f'Tên |                | các cột              | là: {", | ".join(row)}') |     |     |     |
|                                   | line_count  |                | += 1                 |         |                |     |     |     |
else:
print(f'\t{row[0]} làm việc trong {row[1]}, và được sinh ra tháng {row[2]}.')
|            | line_count |     | += 1         |          |     |     |     |     |
| ---------- | ---------- | --- | ------------ | -------- | --- | --- | --- | --- |
| print(f'Đã |            | đọc | {line_count} | lines.') |     |     |     |     |
15

Đọc dữ liệu từ Excel
02
01
03
Ví dụ
Hàm read_excel
Các tham số
|     |     |     |     |     | Đọc  | file  Iris.xlsx  | và  lưu  |     |     |     |     |
| --- | --- | --- | --- | --- | ---- | ---------------- | -------- | --- | --- | --- | --- |
Để đọc dữ liệu từ file Excel,
|     |     |     |     |     |      |            |         | Hàm  | `read_excel`  |     | có  |
| --- | --- | --- | --- | --- | ---- | ---------- | ------- | ---- | ------------- | --- | --- |
|     |     |     |     |     | vào  | DataFrame  | `df  =  |      |               |     |     |
sử dụng hàm
tham số `sheet_name` để
pd.read_excel('iris.xlsx')`
`pd.read_excel('file.xlsx’)`.
|     |       |      |     |      |     |     |     | chỉ  định  | sheet  | cần  | đọc  |
| --- | ----- | ---- | --- | ---- | --- | --- | --- | ---------- | ------ | ---- | ---- |
| Nó  | cũng  | trả  | về  | một  |     |     |     |            |        |      |      |
trong file Excel.
DataFrame.
16

Hàm to_csv
| Để  | ghi  dữ  liệu  | từ  | DataFrame  |     | vào  | file  CSV,  |     |
| --- | -------------- | --- | ---------- | --- | ---- | ----------- | --- |
bạn sử dụng hàm `df.to_csv('file.csv')`.
Ví dụ
Ghi dữ liệu vào CSV
|     | Ví  dụ:  | Ghi  | DataFrame  |     | `df`  | vào  | file  |
| --- | -------- | ---- | ---------- | --- | ----- | ---- | ----- |
Titanic.csv: `df.to_csv('titanic.csv')`.
Các tham số
| Hàm  | `to_csv`  | có  | tham  | số  `index`  |     | để  quyết  |     |
| ---- | --------- | --- | ----- | ------------ | --- | ---------- | --- |
định có ghi index vào file hay không.
17

Ghi dữ liệu vào Excel
Hàm to_excel
Để ghi dữ liệu từ DataFrame vào file Excel, bạn sử dụng hàm
`df.to_excel('file.xlsx')`.
Ví dụ Các tham số
Ghi DataFrame `df` vào file Hàm `to_excel` có tham số
Iris.xlsx: `df.to_excel('iris.xlsx')`.
`sheet_name` để đặt tên sheet
trong file Excel.
18

04
TRUY CẬP
DỮ LIỆU
19

Định nghĩa
`loc` là phương pháp truy cập dữ liệu qua
label. Bạn có thể truy cập dữ liệu qua index
label hoặc column name.
loc (location)
Ví dụ
Lấy dữ liệu của hàng có index label 'A'
và cột 'B': `df.loc['A', 'B']`.
Ứng dụng
`loc` thường được sử dụng khi bạn muốn truy
cập dữ liệu theo tên cột hoặc hàng.
20

iloc
02
01
03
Ví dụ
Lấy dữ liệu của hàng có
Định nghĩa
Ứng dụng
|         |             |       |       | index  | 0  và  | cột  | 1:  |         |         |     |       |     |
| ------- | ----------- | ----- | ----- | ------ | ------ | ---- | --- | ------- | ------- | --- | ----- | --- |
| `iloc`  | là  phương  | pháp  | truy  |        |        |      |     |         |         |     |       |     |
|         |             |       |       |        |        |      |     | `iloc`  | thường  |     | được  | sử  |
`df.iloc[0, 1]`.
cập dữ liệu qua vị trí. Ta có
dụng khi muốn truy cập dữ
thể truy cập dữ liệu qua số
liệu theo vị trí, không quan
index hoặc số cột.
|     |     |     |     |     |     |     |     | tâm  | đến  | tên  | cột  | hoặc  |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | ---- | ---- | ---- | ----- |
hàng.
21

05
LỌC DỮ LIỆU
22

Boolean Indexing
Định nghĩa
Lọc dữ liệu qua điều kiện logic. Bạn có thể sử dụng các toán tử so
01
sánh như `>`, `<`, `==` để tạo điều kiện lọc dữ liệu.
Ví dụ
02 Lọc ra các hành khách nam trên 30 tuổi trong Titanic:
`df[(df['sex'] == 'male') & (df['age'] > 30)]`.
Ứng dụng
Boolean Indexing giúp bạn lọc dữ liệu theo các điều
03
kiện phức tạp, phù hợp với phân tích dữ liệu.
23

Ví dụ Boolean Array Indexing
import numpy as np
x = np.array([[ 0, 1, 2],[ 3, 4, 5],[ 6, 7, 8],[ 9, 10, 11]])
print ‘Mảng nhập vào là:'
print x
print '\n'
# Now we will print the items greater than 5
print ‘Các phần tử lớn hơn 5 là:'
print x[x > 5]
Kết quả :
Mảng nhập vào là :
[[ 0 1 2]
[ 3 4 5]
[ 6 7 8]
[ 9 10 11]]
Các phần tử lớn hơn 5 là:
[ 6 7 8 9 10 11]
24

06
CÁC HÀM KIỂM TRA
DỮ LIỆU CƠ BẢN
25

head()
Định nghĩa
Hàm `head()` trả về 5 dòng đầu tiên của DataFrame. Bạn có thể chỉ định số
lượng dòng cần trả về.
Ví dụ Ứng dụng
Lấy 3 dòng đầu tiên của `head()` giúp bạn nhanh chóng
DataFrame: `df.head(3)`.
xem cấu trúc dữ liệu của
DataFrame.
26

Định nghĩa
| Hàm  | `tail()`  |     | trả  | về  | 5  dòng  |     | cuối  | của  |
| ---- | --------- | --- | ---- | --- | -------- | --- | ----- | ---- |
DataFrame. Bạn có thể chỉ định số lượng
dòng cần trả về.
Ví dụ
tail()
|     | Lấy  | 3   | dòng  | cuối  | của  | DataFrame:  |     |     |
| --- | ---- | --- | ----- | ----- | ---- | ----------- | --- | --- |
`df.tail(3)`.
Ứng dụng
| `tail()`  | giúp  |     | kiểm  | tra  | dữ  | liệu  | cuối  | của  |
| --------- | ----- | --- | ----- | ---- | --- | ----- | ----- | ---- |
DataFrame.
27

info()
Định nghĩa
Hàm `info()` trả về thông tin về DataFrame, bao gồm số lượng dòng,
01
cột, kiểu dữ liệu và số lượng dữ liệu không null.
Ví dụ
02 In thông tin của DataFrame: `df.info()`.
Ứng dụng
`info()` giúp bạn tổng quan về cấu trúc và chất lượng
03
dữ liệu của DataFrame.
28

describe()
02
01
03
Ví dụ
Ứng dụng
|     | Định nghĩa |     |     | In  thống  | kê  mô  | tả  của  |     |     |     |     |
| --- | ---------- | --- | --- | ---------- | ------- | -------- | --- | --- | --- | --- |
DataFrame: `df.describe()`.
| Hàm         | `describe()`  |      | trả  về  |     |     |     | `describe()`  |        | giúp      | bạn  |
| ----------- | ------------- | ---- | -------- | --- | --- | --- | ------------- | ------ | --------- | ---- |
|             |               |      |          |     |     |     | nhanh         | chóng  | hiểu      | về   |
| thống       | kê            | mô   | tả  của  |     |     |     |               |        |           |      |
| DataFrame,  |               | bao  | gồm      |     |     |     | phân          | phối   | dữ  liệu  | của  |
DataFrame.
| mean,  | std,  | min,  | max,  |     |     |     |     |     |     |     |
| ------ | ----- | ----- | ----- | --- | --- | --- | --- | --- | --- | --- |
quartiles.
29

07
BÀI TẬP
THỰC HÀNH
30

Đọc file CSV
Bài tập
Đọc file Titanic.csv và Iris.csv vào DataFrame.
Ví dụ Kiểm tra
`df_titanic = Kiểm tra số lượng dòng, cột của
pd.read_csv('titanic.csv')` và
DataFrame Titanic và Iris.
`df_iris = pd.read_csv('iris.csv')`.
31

Trích xuất dữ liệu
Bài tập
Trích xuất cột 'age' từ DataFrame Titanic và cột 'sepal_length' từ
01
DataFrame Iris.
Ví dụ
02
`age = df_titanic['age']` và `sepal_length =
df_iris['sepal_length']`.
Kiểm tra
03 Kiểm tra kiểu dữ liệu của cột 'age' và 'sepal_length'.
32

Lọc dữ liệu
02
01
03
Ví dụ
`male_over_30 =
Bài tập Kiểm tra
df_titanic[(df_titanic['sex']
| Lọc  | ra  các  | hành  | khách  | Kiểm tra số lượng dòng  |     |
| ---- | -------- | ----- | ------ | ----------------------- | --- |
== 'male') &
| nam  | trên  | 30  tuổi  | trong  | của  | DataFrame  |
| ---- | ----- | --------- | ------ | ---- | ---------- |
(df_titanic['age'] > 30)]`.
| Titanic. |     |     |     | male_over_30. |     |
| -------- | --- | --- | --- | ------------- | --- |
33

Bài tập
Tìm hiểu và báo cáo số lượng dòng, cột, kiểu
dữ liệu, thống kê mô tả của DataFrame
Titanic.
Thông tin cơ bản
Ví dụ
`df_titanic.info()` và `df_titanic.describe()`.
Kiểm tra
Kiểm tra kết quả của info() và describe().
34

Bài tập về nhà
Thông tin cơ bản
Trích xuất dữ liệu
Tìm hiểu và báo
Đọc file CSV Lọc dữ liệu
cáo số lượng
Trích xuất cột 'age'
Lọc ra các hành
Đọc file Titanic.csv
dòng, cột, kiểu dữ
từ DataFrame
khách nam trên
và Iris.csv vào
liệu, thống kê mô
Titanic và cột
30 tuổi trong
DataFrame.
tả của DataFrame
'sepal_length' từ
Titanic.
Titanic.
DataFrame Iris.
35

THANKS
36