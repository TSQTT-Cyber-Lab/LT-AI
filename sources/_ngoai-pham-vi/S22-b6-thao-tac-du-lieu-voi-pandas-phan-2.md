<!-- source: S22 | 01-BAI-GIANG/LT AI_PDF/B6-THAO TÁC DỮ LIỆU VỚI PANDAS (PHẦN 2).pdf -->
# [S22] B6-THAO TÁC DỮ LIỆU VỚI PANDAS (PHẦN 2).pdf

TKRHƯOỜAN CGÔ NĐGẠ IN HGỌHCỆ T THHÁÔI NBGÌN THIN D ƯVÀƠ NBÁGN DẪN
TRƯỜNG ĐẠI HỌC THÁI BÌNH DƯƠNG
KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN
THAO TÁC DỮ LIỆU VỚI
PANDAS (PHẦN 2)
TS. Phan Thanh Sơn, 0989.937.737, son.pt@tbd.edu.vn
Khánh Hoà, tháng 9 năm 2025
Khánh Hoà, tháng 9 năm 2025

Nội dung
Thực hành
Gộp các DataFrame
Phép toán groupby
Thao tác với cột
Xử lý dữ liệu thiếu
2

01
XỬ LÝ DỮ LIỆU THIẾU
3

Kiểm tra dữ liệu thiếu
Hàm isnull()
Hàm `isnull()` trả về DataFrame cùng kích thước, chứa `True` nếu dữ liệu thiếu,
`False` nếu không.
Ví dụ: `df.isnull()` giúp ta nhanh chóng xác định dữ liệu thiếu.
Hàm notnull() Kiểm tra tổng số thiếu
Hàm `notnull()` trả về DataFrame Có thể sử dụng `df.isnull().sum()` để
cùng kích thước, chứa `True` nếu dữ
tính tổng số dữ liệu thiếu theo từng cột.
liệu không thiếu, `False` nếu thiếu.
Ví dụ: `df['age'].isnull().sum()` trả về số
Ví dụ: `df.notnull()` giúp ta lọc dữ liệu
lượng giá trị thiếu trong cột 'age'.
không thiếu.
4

Hàm dropna()
Hàm `dropna()` loại bỏ các dòng hoặc cột có dữ liệu thiếu.
Ví dụ: `df.dropna()` sẽ xoá các dòng có dữ liệu thiếu. Tham
số `axis=1` xoá cột.
Hàm fillna()
Xử lý
Hàm `fillna()` điền dữ liệu thiếu bằng giá trị cụ thể.
dữ liệu
Ví dụ: `df.fillna(0)` điền tất cả dữ liệu thiếu bằng 0.
thiếu
Ta cũng có thể điền bằng giá trị trung bình.
Điền giá trị trung bình
Để điền dữ liệu thiếu bằng giá trị trung bình, ta có thể
sử dụng `df['column'].fillna(df['column'].mean())`.
Ví dụ: Điền tuổi thiếu trong Titanic bằng tuổi trung bình.
5

02
THAO TÁC VỚI CỘT
6

Thêm cột
Thêm cột mới
Ta có thể thêm cột mới vào DataFrame bằng cách gán giá trị.
01
Ví dụ: `df['new_column'] = df['column1'] + df['column2']` sẽ tạo cột mới là
tổng của hai cột.
Thêm cột từ list
Ta cũng có thể thêm cột từ một list.
02
Ví dụ: `df['new_column'] = [1, 2, 3]` sẽ tạo cột mới với các giá trị
trong list.
Thêm cột từ function
Ta có thể sử dụng `apply()` để tạo cột mới từ một function.
03
Ví dụ: `df['new_column'] = df['column'].apply(lambda x: x * 2)` sẽ
tạo cột mới là gấp đôi cột cũ. 7

Xóa cột
02
01
03
Xóa nhiều cột
Ta có thể xoá nhiều cột
| Xóa cột bằng drop() |     |     |     | Kiểm tra cột đã xoá |     |     |     |
| ------------------- | --- | --- | --- | ------------------- | --- | --- | --- |
cùng lúc.
|         |      |                 |     | Sau  | khi  xoá  | cột,  | ta  có  |
| ------- | ---- | --------------- | --- | ---- | --------- | ----- | ------- |
| Ta  có  | thể  | xoá  cột  bằng  |     |      |           |       |         |
Ví dụ:
| hàm `drop()`.  |     |     |     | thể  | kiểm  | tra  | bằng  |
| -------------- | --- | --- | --- | ---- | ----- | ---- | ----- |
`df.drop(['column1',
|          |                     |     |     | `df.columns`  |     | để  | xem  |
| -------- | ------------------- | --- | --- | ------------- | --- | --- | ---- |
| Ví  dụ:  | `df.drop('column',  |     |     |               |     |     |      |
'column2'], axis=1)` sẽ
| axis=1)`  | sẽ  | xoá  | cột  | các cột còn lại. |     |     |     |
| --------- | --- | ---- | ---- | ---------------- | --- | --- | --- |
xoá hai cột 'column1' và
| 'column'.  |     | Tham  | số  |     |     |     |     |
| ---------- | --- | ----- | --- | --- | --- | --- | --- |
'column2'.
`axis=1` chỉ định xoá cột.
8

Đổi tên bằng rename()
Ta có thể đổi tên cột bằng hàm `rename()`.
| Ví             | dụ:  |     | `df.rename(columns={'old_name':  |           |      |             |        |
| -------------- | ---- | --- | -------------------------------- | --------- | ---- | ----------- | ------ |
| 'new_name'})`  |      |     | sẽ                               | đổi  tên  | cột  | 'old_name'  | thành  |
'new_name'.
Đổi tên nhiều cột
Đổi tên cột
Ta có thể đổi tên nhiều cột cùng lúc.
| Ví  | dụ:  |     | `df.rename(columns={'old_name1':  |     |     |     |     |
| --- | ---- | --- | --------------------------------- | --- | --- | --- | --- |
'new_name1', 'old_name2': 'new_name2'})` sẽ
đổi tên hai cột.
Kiểm tra tên cột mới
| Sau  | khi  | đổi  | tên,  | ta  có  | thể  | kiểm  | tra  bằng  |
| ---- | ---- | ---- | ----- | ------- | ---- | ----- | ---------- |
`df.columns` để xem tên cột đã thay đổi.
9

03
PHÉP TOÁN
GROUPBY
10

Tổng hợp dữ liệu
Hàm groupby()
Hàm `groupby()` giúp ta tổng hợp dữ liệu theo nhóm. Ví dụ:
`df.groupby('column')` sẽ nhóm dữ liệu theo cột 'column'.
Tính giá vé trung bình Tính tỉ lệ sống sót
Bạn có thể sử dụng `groupby()` để Bạn có thể sử dụng `groupby()` để
tính giá vé trung bình.
tính tỉ lệ sống sót.
Ví dụ:
Ví dụ:
`df.groupby('class')['fare'].mean()`
`df.groupby('sex')['survived'].mean()`
sẽ trả về giá vé trung bình theo
sẽ trả về tỉ lệ sống sót theo giới tính.
hạng khoang.
11

Áp dụng nhiều phép toán
Hàm agg()
Ta có thể sử dụng `agg()` để áp dụng nhiều phép toán.
01
Ví dụ: `df.groupby('column').agg(['mean', 'sum', 'count'])` sẽ trả về các giá
trị trung bình, tổng và số lượng.
Tính tổng doanh thu
Ta có thể sử dụng `groupby()` và `agg()` để tính tổng doanh thu
02
theo từng khu vực.
Ví dụ: `df.groupby('region')['revenue'].sum()` sẽ trả về tổng doanh thu.
Kiểm tra kết quả
Sau khi tính toán, ta có thể kiểm tra kết quả bằng `head()`
03
hoặc `tail()` để xem các giá trị đầu hoặc cuối.
12

04
GỘP CÁC
DATAFRAME
13

Gộp theo merge()
02
01
03
Gộp theo cột
|                            |                      |       |       | Ví  dụ:     | Gộp             | DataFrame  |         |                           |            |      |          |
| -------------------------- | -------------------- | ----- | ----- | ----------- | --------------- | ---------- | ------- | ------------------------- | ---------- | ---- | -------- |
| Định nghĩa merge()         |                      |       |       |             |                 |            |         | Kiểm tra kết quả gộp      |            |      |          |
|                            |                      |       |       | `df1`       | và  `df2`       | theo       | cột     |                           |            |      |          |
| Hàm `merge()` giúp ta gộp  |                      |       |       |             |                 |            |         | Sau                       | khi  gộp,  | ta   | có  thể  |
|                            |                      |       |       | 'id':       | `pd.merge(df1,  |            | df2,    |                           |            |      |          |
| hai                        | DataFrame            | theo  | cột   |             |                 |            |         | kiểm                      | tra  kết   | quả  | bằng     |
|                            |                      |       |       | on='id')`.  | Kết             | quả        | sẽ  là  |                           |            |      |          |
| chung.                     |                      |       |       |             |                 |            |         | `info()` để xem số lượng  |            |      |          |
|                            |                      |       |       | DataFrame   |                 | mới        | chứa    |                           |            |      |          |
| Ví                         | dụ:  `pd.merge(df1,  |       | df2,  |             |                 |            |         | dòng và cột.              |            |      |          |
dữ liệu từ cả hai.
| on='column')`  |     | sẽ  gộp  | `df1`  |     |     |     |     |     |     |     |     |
| -------------- | --- | -------- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
và `df2` theo cột 'column'.
14

Gộp theo concat()
Định nghĩa concat()
Hàm `concat()` giúp ta gộp hai DataFrame theo trục. Ví dụ: `pd.concat([df1,
df2], axis=0)` sẽ gộp `df1` và `df2` theo trục hàng.
| Gộp theo hàng |     |     |     |     |     |     | Kiểm tra kết quả gộp |     |     |     |     |
| ------------- | --- | --- | --- | --- | --- | --- | -------------------- | --- | --- | --- | --- |
Ví  dụ:  Gộp  DataFrame  `df1`  và  Sau khi gộp, ta có thể kiểm tra kết
| `df2`  | theo       | hàng:  | `pd.concat([df1,  |      |     |     |      |       |           |          |     |
| ------ | ---------- | ------ | ----------------- | ---- | --- | --- | ---- | ----- | --------- | -------- | --- |
|        |            |        |                   |      |     |     | quả  | bằng  | `info()`  | để  xem  | số  |
| df2],  | axis=0)`.  |        | Kết               | quả  | sẽ  | là  |      |       |           |          |     |
lượng dòng và cột.
DataFrame mới chứa dữ liệu từ cả
hai.
15

05
THỰC HÀNH
16

Bài tập điền tuổi thiếu
Điền giá trị tuổi bị thiếu trong Titanic bằng giá trị
trung bình.
Ví dụ: `df_titanic['age'].fillna(df_titanic['age'].mean(),
inplace=True)`.
Làm sạch
Kiểm tra tuổi đã điền
dữ liệu
Sau khi điền, ta có thể kiểm tra bằng
Titanic `df_titanic['age'].isnull().sum()` để xem còn
dữ liệu thiếu không.
Tính tỉ lệ sống sót
Sử dụng `groupby()` để tính tỉ lệ sống sót theo giới tính.
Ví dụ: `df_titanic.groupby('sex')['survived'].mean()`.
17

Tính tổng doanh thu
Bài tập tính doanh thu
Từ một bộ dữ liệu bán hàng, tính tổng doanh thu theo từng khu vực.
01
Ví dụ: `df_sales.groupby('region')['revenue'].sum()`.
Kiểm tra kết quả
02 Sau khi tính toán, ta có thể kiểm tra kết quả bằng `head()` để xem
các giá trị đầu.
Báo cáo kết quả
Báo cáo tổng doanh thu theo từng khu vực bằng cách in
03
kết quả ra màn hình.
18

Bài tập về nhà
Làm sạch dữ liệu Titanic
Điền giá trị tuổi bị thiếu trong Titanic
| bằng  | giá  trị  | trung  | bình  |     | và  tính  | tỉ  lệ  |
| ----- | --------- | ------ | ----- | --- | --------- | ------- |
sống sót theo giới tính.
Tính tổng doanh thu
| Từ    | một  bộ  | dữ   | liệu  | bán   | hàng,  | tính  |
| ----- | -------- | ---- | ----- | ----- | ------ | ----- |
| tổng  | doanh    | thu  | theo  | từng  | khu    | vực   |
và báo cáo kết quả.
19

Bài tập về nhà
1) Tạo DataFrame từ Dictionary
2) Tạo DataFrame từ List of Lists
3) Đọc và hiển thị dữ liệu từ file CSV
4) Truy cập và thay đổi dữ liệu trong DataFrame
5) Lọc dữ liệu cơ bản
6) Thêm cột mới vào DataFrame
7) Sắp xếp dữ liệu
8) Tính toán thống kê mô tả đơn giản
9) Xử lý dữ liệu bị thiếu (Missing Data)
10)Nhóm dữ liệu và tổng hợp (Groupby)

THANKS