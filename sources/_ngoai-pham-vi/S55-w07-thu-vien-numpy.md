<!-- source: S55 | 01-BAI-GIANG/Slides-PDF/W07_Thu-vien-NumPy.pdf -->
# [S55] W07_Thu-vien-NumPy.pdf

TKRHƯOỜAN CGÔ NĐGẠ IN HGỌHCỆ T THHÁÔI NBGÌN THIN D ƯVÀƠ NBÁGN DẪN
TRƯỜNG ĐẠI HỌC THÁI BÌNH DƯƠNG
KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN
THƯ VIỆN NUMPY
TRONG PYTHON
TS. Phan Thanh Sơn, 0989.937.737, son.pt@tbd.edu.vn
Khánh Hoà, tháng 9 năm 2025
Khánh Hoà, tháng 9 năm 2025

Nội dung
Indexing và Slicing mảng đa chiều
Phép toán trên mảng
Tạo mảng với NumPy
Giới thiệu NumPy
Các hàm thống kê cơ bản
Thực hành với NumPy
2

01
GIỚI THIỆU
NUMPY
3

Khái niệm NumPy (Numeric Python)
Định nghĩa
01
NumPy là thư viện cốt lõi của Python cho khoa học dữ liệu. Nó cung
cấp hỗ trợ mạnh mẽ cho mảng đa chiều và các phép toán trên chúng.
Ứng dụng
02 NumPy được sử dụng rộng rãi trong trí tuệ nhân tạo để xử lý dữ
liệu số học, từ ma trận đến các phép toán vector.
Lợi ích
NumPy giúp tăng tốc tính toán nhờ vectorization, giảm
03
thiểu vòng lặp và tận dụng các lệnh toán học tích hợp.
4

Đối tượng nd.array
Cấu trúc
Nd.array là đối tượng chính của NumPy, biểu diễn mảng đa chiều với các
thuộc tính như shape, dtype và data.
Tạo mảng Ví dụ
Có thể tạo mảng từ danh sách Tạo một mảng đơn giản:
Python, hoặc sử dụng các hàm
import numpy as np;
như np.zeros(), np.ones() để tạo
arr = np.array([1, 2, 3]);
mảng có kích thước cố định.
print(arr)
5

02
TẠO MẢNG VỚI
NUMPY
6

Các hàm tạo mảng
02
01
03
np.zeros() và
np.ones()
np.array() np.arange()
|             |         |         |          | np.zeros()  |                | tạo  | mảng  |                       |            |     |
| ----------- | ------- | ------- | -------- | ----------- | -------------- | ---- | ----- | --------------------- | ---------- | --- |
|             |         |         |          |             |                |      |       | np.arange()           | tạo  mảng  | số  |
| np.array()  |         | chuyển  | đổi  dữ  |             |                |      |       |                       |            |     |
|             |         |         |          | toàn        | 0,  np.ones()  |      | tạo   |                       |            |     |
| liệu        | Python  | thành   | mảng     |             |                |      |       | theo khoảng chỉ định. |            |     |
mảng toàn 1.
Ví dụ:
NumPy.
Ví dụ:
| Ví dụ:  |     |     |     |     |     |     |     | `arr = np.arange(0, 10, 2)`  |     |     |
| ------- | --- | --- | --- | --- | --- | --- | --- | ---------------------------- | --- | --- |
`zeros = np.zeros((2, 3));
tạo mảng [0, 2, 4, 6, 8].
| `arr  | =  np.array([[1,  |     | 2],  [3,  |     |     |     |     |     |     |     |
| ----- | ----------------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- |
ones = np.ones((2, 3))`.
4]])` tạo mảng 2 chiều.
7

Tạo mảng đa chiều
Ví dụ: `arr = np.array([[[1, 2], [3, 4]],
[[5, 6], [7, 8]]])` tạo mảng 3 chiều.
Kiểm tra shape
VÍ DỤ MINH HỌA
Ví dụ: `print(arr.shape)` trả về kích
thước của mảng.
Kiểm tra dtype
Ví dụ: `print(arr.dtype)` trả về kiểu
dữ liệu của các phần tử trong mảng.
8

Ví dụ sử dụng NumPy
import numpy as np #Khai báo thư viện
#Khởi tạo mảng một chiều với kiểu dữ liệu các phần tử là Integer
arr = np.array([1,3,4,5,6], dtype = int)
#Khởi tạo mảng một chiều với kiểu dữ liệu mặc định
arr = np.array([1,3,4,5,6])
print(arr)
#Khởi tạo mảng hai chiều
arr1 = np.array([(4,5,6), (1,2,3)], dtype = int)
print(arr1)
9

Thao tác với mảng
• dtype: Kiểu dữ liệu của phần tử trong mảng.
• shape: Kích thước của mảng.
• size: Số phần tử trong mảng.
• ndim: Số chiều của mảng.
print("Kiểu dữ liệu của phần tử trong mảng:", arr2.dtype)
print("Kích thước của mảng:", arr2.shape)
print("Số phần tử trong mảng:", arr2.size)
print("Số chiều của mảng:", arr2.ndim)
Output:
Kiểu dữ liệu của phần tử trong mảng: int32
Kích thước của mảng: (3, 2, 4)
Số phần tử trong mảng: 24
Số chiều của mảng: 3
10

Truy cập phần tử trong mảng
Các phần tử trong mảng được đánh số từ 0 trở đi
• arr[i]: Truy cập tới phần tử thứ i của mảng 1 chiều.
• arr1[i,j]: Truy cập tới phần tử hàng i, cột j của mảng 2 chiều.
• arr[a:b]: Truy cập tới các phần tử từ a đến b-1 trong mảng 1 chiều.
print("arr[2]=", arr[2])
print("arr1[1:2]=", arr1[1,2])
print("arr[0:3]=", arr[0:3])
Output
arr[2]= 4
arr1[1:2]= 3
arr[0:3]= [1 3 4]
11

03
PHÉP TOÁN
TRÊN MẢNG
12

Vectorization
Định nghĩa
Vectorization là kỹ thuật thực hiện phép toán trên toàn bộ mảng mà
01
không cần vòng lặp, giúp tăng hiệu năng.
Lợi ích
02 Vectorization tận dụng các lệnh toán học tích hợp của NumPy,
giảm thiểu vòng lặp và tăng tốc tính toán.
Ví dụ
Ví dụ: `arr1 = np.array([1, 2, 3]); arr2 = np.array([4, 5,
03
6]); print(arr1 + arr2)` trả về [5, 7, 9].
13

Các phép toán cơ bản
Phép cộng
Phép cộng mảng: `arr1 + arr2` trả về mảng kết quả.
Phép nhân Phép chia
Phép nhân mảng: `arr1 * arr2` Phép chia mảng: `arr1 / arr2` trả
trả về mảng kết quả.
về mảng kết quả.
14

Ví dụ minh họa
02
01
03
Tính trung bình
Tính tổng mảng Ví dụ: `arr = np.Array([1, Tính độ lệch chuẩn
2, 3, 4]);
Ví dụ: `arr = np.Array([1, Ví dụ: `arr = np.Array([1,
print(np.Mean(arr))`
2, 3, 4]); 2, 3, 4]);
trả về trung bình của
print(np.Sum(arr))` print(np.Std(arr))`
mảng.
trả về tổng các phần tử. trả về độ lệch chuẩn của
mảng.
15

04
INDEXING VÀ SLICING
MẢNG ĐA CHIỀU
16

Định nghĩa
Indexing là cách truy cập các phần tử trong
mảng qua chỉ số.
Ví dụ: `arr[0]` lấy phần tử đầu tiên.
Multi-Dimensional Indexing
Indexing
Trong mảng đa chiều, indexing có thể truy
cập phần tử qua nhiều chỉ số.
Ví dụ: `arr[0, 1]` lấy phần tử ở hàng 0, cột 1.
Ví dụ
Ví dụ: `arr = np.array([[1, 2], [3, 4]]);
print(arr[1, 0])` trả về 3.
17

Slicing
Định nghĩa
Slicing là cách lấy một phần của mảng qua đoạn chỉ số. Ví dụ: `arr[0:2]` lấy
các phần tử từ chỉ số 0 đến 1.
Multi-Dimensional Slicing Ví dụ
Trong mảng đa chiều, slicing có thể Ví dụ: `arr = np.Array([[1, 2, 3], [4,
lấy một phần của mảng qua các
5, 6]]);
đoạn chỉ số.
print(arr[:, 1])` trả về [2, 5].
Ví dụ: `arr[0:2, 0:2]` lấy các phần tử
từ hàng 0 đến 1, cột 0 đến 1.
18

05
CÁC HÀM THỐNG KÊ
CƠ BẢN
19

np.mean()
Định nghĩa
np.mean() tính trung bình của mảng. Ví dụ: `arr = np.array([1, 2, 3, 4]);
01
print(np.mean(arr))` trả về 2.5.
Ứng dụng
02 Trong AI, np.mean() giúp tính trung bình của các giá trị dữ liệu,
như trung bình điểm số.
Ví dụ
Ví dụ: `arr = np.array([[1, 2], [3, 4]]); print(np.mean(arr,
03
axis=0))` trả về trung bình theo cột.
20

np.sum()
02
01
03
Ứng dụng
|     |     |     |     | Trong  | AI,  | np.sum()  | giúp  |     |     |     |
| --- | --- | --- | --- | ------ | ---- | --------- | ----- | --- | --- | --- |
Định nghĩa Ví dụ
|           |       |       |      | tính   | tổng  | các  giá  | trị  dữ  |       |                   |           |
| --------- | ----- | ----- | ---- | ------ | ----- | --------- | -------- | ----- | ----------------- | --------- |
| np.sum()  | tính  | tổng  | của  |        |       |           |          | `arr  | =  np.array([[1,  | 2],  [3,  |
|           |       |       |      | liệu,  | như   | tổng      | lượng    |       |                   |           |
| mảng.     |       |       |      |        |       |           |          | 4]]); |                   |           |
bán.
Ví  dụ:  `arr =  np.array([1,  2,  print(np.sum(arr, axis=1))`
| 3, 4]); |     |     |     |     |     |     |     | trả về tổng theo hàng. |     |     |
| ------- | --- | --- | --- | --- | --- | --- | --- | ---------------------- | --- | --- |
print(np.sum(arr))`
trả về 10.
21

Định nghĩa
np.std() tính độ lệch chuẩn của mảng.
| Ví  | dụ:  | `arr  |     | =   | np.array([1,  |     |     | 2,  | 3,  | 4]);  |
| --- | ---- | ----- | --- | --- | ------------- | --- | --- | --- | --- | ----- |
print(np.std(arr))` trả về độ lệch chuẩn.
Ứng dụng
np.std()
|     | Trong  |     | AI,  | np.std()  |        | giúp  | tính  | độ    |        | biến  |
| --- | ------ | --- | ---- | --------- | ------ | ----- | ----- | ----- | ------ | ----- |
|     | động   |     | của  | dữ        | liệu,  | như   | độ    | lệch  | chuẩn  |       |
của điểm số.
Ví dụ
| Ví  | dụ:  | `arr  |     | =  np.array([[1,  |     |     |     | 2],  [3,  |     | 4]]);  |
| --- | ---- | ----- | --- | ----------------- | --- | --- | --- | --------- | --- | ------ |
print(np.std(arr, axis=0))`
trả về độ lệch chuẩn theo cột.
22

06
THỰC HÀNH VỚI
NUMPY
23

Thực hiện phép toán ma trận
02
01
03
Nhân ma trận
| Cộng ma trận | Ví             | dụ:  | `arr1     | =      | Chuyển vị ma trận |
| ------------ | -------------- | ---- | --------- | ------ | ----------------- |
|              | np.Array([[1,  |      | 2],  [3,  | 4]]);  |                   |
Ví  dụ:  `arr1  =  np.Array([[1,  Ví  dụ:  `arr  =  np.Array([[1,
|     | arr2  | =  np.Array([[5,  |     | 6],  |     |
| --- | ----- | ----------------- | --- | ---- | --- |
2], [3, 4]]); 2], [3, 4]]);
[7, 8]]);
arr2  =  np.Array([[5,  6],  [7,  print(arr.T)` trả về ma trận
|     | print(np.Dot(arr1,  |     | arr2))`  |     |     |
| --- | ------------------- | --- | -------- | --- | --- |
8]]);  chuyển vị.
trả về ma trận kết quả.
print(arr1 + arr2)` trả về ma
trận kết quả.
24

Tính toán thống kê
Tính trung bình
Ví dụ: `arr = np.array([1, 2, 3, 4]); print(np.mean(arr))` trả về trung bình của mảng.
| Tính độ lệch chuẩn |     |     |     | Ví dụ thực tế |     |     |     |     |     |
| ------------------ | --- | --- | --- | ------------- | --- | --- | --- | --- | --- |
Ví dụ: `arr = np.array([1, 2, 3, 4]);  Tính trung bình và độ lệch chuẩn của
| print(np.std(arr))`  | trả  | về  độ  | lệch  |       |     |       |        |          |     |
| -------------------- | ---- | ------- | ----- | ----- | --- | ----- | ------ | -------- | --- |
|                      |      |         |       | điểm  | số  | sinh  | viên:  | `scores  | =   |
chuẩn của mảng.
np.array([85, 90, 78, 92]);
print(np.mean(scores),
np.std(scores))`.
25

Bài tập minh họa
Chuẩn hóa dữ liệu
Đề bài: Chuẩn hóa dữ liệu (Z-score normalization) cho một cột dữ liệu
01
bằng NumPy.
Ví dụ
Ví dụ: `data = np.array([1, 2, 3, 4]); mean = np.mean(data); std
02
= np.std(data); normalized_data = (data - mean) / std;
print(normalized_data)` trả về dữ liệu đã chuẩn hóa.
Ứng dụng
Trong AI, chuẩn hóa dữ liệu giúp các thuật toán học
03
nhanh hơn và chính xác hơn.
26

THANKS