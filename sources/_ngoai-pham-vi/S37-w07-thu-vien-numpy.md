<!-- source: S37 | 01-BAI-GIANG/Slides/W07_Thu-vien-NumPy.pptx -->
# [S37] W07_Thu-vien-NumPy.pptx

<!-- Slide number: 1 -->
TRƯỜNG ĐẠI HỌC THÁI BÌNH DƯƠNG
KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN

![](GoogleShape82p14.jpg)
# THƯ VIỆN NUMPY TRONG PYTHON
TS. Phan Thanh Sơn, 0989.937.737, son.pt@tbd.edu.vn
Khánh Hoà, tháng 9 năm 2025

### Notes:

<!-- Slide number: 2 -->

Nội dung
Indexing và Slicing mảng đa chiều
Phép toán trên mảng

Tạo mảng với NumPy
Giới thiệu NumPy
Các hàm thống kê cơ bản
Thực hành với NumPy
2

### Notes:

<!-- Slide number: 3 -->

01

GIỚI THIỆU NUMPY
3

### Notes:

<!-- Slide number: 4 -->

Khái niệm NumPy (Numeric Python)

Định nghĩa

NumPy là thư viện cốt lõi của Python cho khoa học dữ liệu. Nó cung cấp hỗ trợ mạnh mẽ cho mảng đa chiều và các phép toán trên chúng.

01

Ứng dụng

NumPy được sử dụng rộng rãi trong trí tuệ nhân tạo để xử lý dữ liệu số học, từ ma trận đến các phép toán vector.

02
Lợi ích
NumPy giúp tăng tốc tính toán nhờ vectorization, giảm thiểu vòng lặp và tận dụng các lệnh toán học tích hợp.

03
4

### Notes:

<!-- Slide number: 5 -->

Đối tượng np.array

Cấu trúc
Nd.array là đối tượng chính của NumPy, biểu diễn mảng đa chiều với các thuộc tính như shape, dtype và data.

Tạo mảng
Ví dụ

Có thể tạo mảng từ danh sách Python, hoặc sử dụng các hàm như np.zeros(), np.ones() để tạo mảng có kích thước cố định.
Tạo một mảng đơn giản:
import numpy as np;
arr = np.array([1, 2, 3]);
print(arr)
5

### Notes:

<!-- Slide number: 6 -->

02

TẠO MẢNG VỚI NUMPY
6

### Notes:

<!-- Slide number: 7 -->

Các hàm tạo mảng

02

01

03
np.zeros() và np.ones()
np.arange()
np.array()

np.zeros() tạo mảng toàn 0, np.ones() tạo mảng toàn 1.
Ví dụ:
`zeros = np.zeros((2, 3)); ones = np.ones((2, 3))`.
np.arange() tạo mảng số theo khoảng chỉ định.
Ví dụ:
`arr = np.arange(0, 10, 2)` tạo mảng [0, 2, 4, 6, 8].
np.array() chuyển đổi dữ liệu Python thành mảng NumPy.
Ví dụ:
`arr = np.array([[1, 2], [3, 4]])` tạo mảng 2 chiều.
7

### Notes:

<!-- Slide number: 8 -->

Tạo mảng đa chiều
Ví dụ: `arr = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])` tạo mảng 3 chiều.

Kiểm tra shape

VÍ DỤ MINH HỌA
Ví dụ: `print(arr.shape)` trả về kích thước của mảng.
Kiểm tra dtype
Ví dụ: `print(arr.dtype)` trả về kiểu dữ liệu của các phần tử trong mảng.
8

### Notes:

<!-- Slide number: 9 -->
# Ví dụ sử dụng NumPy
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

### Notes:

<!-- Slide number: 10 -->
# Thao tác với mảng
dtype: Kiểu dữ liệu của phần tử trong mảng.
shape: Kích thước của mảng.
size: Số phần tử trong mảng.
ndim: Số chiều của mảng.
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

### Notes:

<!-- Slide number: 11 -->
# Truy cập phần tử trong mảng
Các phần tử trong mảng được đánh số từ 0 trở đi
arr[i]: Truy cập tới phần tử thứ i của mảng 1 chiều.
arr1[i,j]: Truy cập tới phần tử hàng i, cột j của mảng 2 chiều.
arr[a:b]: Truy cập tới các phần tử từ a đến b-1 trong mảng 1 chiều.
print("arr[2]=", arr[2])
print("arr1[1:2]=", arr1[1,2])
print("arr[0:3]=", arr[0:3])
Output
arr[2]= 4
arr1[1:2]= 3
arr[0:3]= [1 3 4]
11

### Notes:

<!-- Slide number: 12 -->

03

PHÉP TOÁN TRÊN MẢNG
12

### Notes:

<!-- Slide number: 13 -->

Vectorization

Định nghĩa
Vectorization là kỹ thuật thực hiện phép toán trên toàn bộ mảng mà không cần vòng lặp, giúp tăng hiệu năng.

01

Lợi ích

Vectorization tận dụng các lệnh toán học tích hợp của NumPy, giảm thiểu vòng lặp và tăng tốc tính toán.

02
Ví dụ
Ví dụ: `arr1 = np.array([1, 2, 3]); arr2 = np.array([4, 5, 6]); print(arr1 + arr2)` trả về [5, 7, 9].

03
13

### Notes:

<!-- Slide number: 14 -->

Các phép toán cơ bản

Phép cộng
Phép cộng mảng: `arr1 + arr2` trả về mảng kết quả.

Phép nhân
Phép chia
Phép nhân mảng: `arr1 * arr2` trả về mảng kết quả.
Phép chia mảng: `arr1 / arr2` trả về mảng kết quả.
14

### Notes:

<!-- Slide number: 15 -->

Ví dụ minh họa

02

01

03
Tính trung bình
Ví dụ: `arr = np.Array([1, 2, 3, 4]);
print(np.Mean(arr))`
trả về trung bình của mảng.

Tính độ lệch chuẩn
Ví dụ: `arr = np.Array([1, 2, 3, 4]);
print(np.Std(arr))`
trả về độ lệch chuẩn của mảng.
Tính tổng mảng
Ví dụ: `arr = np.Array([1, 2, 3, 4]);
print(np.Sum(arr))`
trả về tổng các phần tử.
15

### Notes:

<!-- Slide number: 16 -->

04

INDEXING VÀ SLICING MẢNG ĐA CHIỀU
16

### Notes:

<!-- Slide number: 17 -->

Định nghĩa
Indexing là cách truy cập các phần tử trong mảng qua chỉ số.
Ví dụ: `arr[0]` lấy phần tử đầu tiên.
Multi-Dimensional Indexing

Indexing
Trong mảng đa chiều, indexing có thể truy cập phần tử qua nhiều chỉ số.
Ví dụ: `arr[0, 1]` lấy phần tử ở hàng 0, cột 1.
Ví dụ
Ví dụ: `arr = np.array([[1, 2], [3, 4]]); print(arr[1, 0])` trả về 3.
17

### Notes:

<!-- Slide number: 18 -->

Slicing

Định nghĩa
Slicing là cách lấy một phần của mảng qua đoạn chỉ số. Ví dụ: `arr[0:2]` lấy các phần tử từ chỉ số 0 đến 1.

Multi-Dimensional Slicing
Ví dụ
Trong mảng đa chiều, slicing có thể lấy một phần của mảng qua các đoạn chỉ số.
Ví dụ: `arr[0:2, 0:2]` lấy các phần tử từ hàng 0 đến 1, cột 0 đến 1.
Ví dụ: `arr = np.Array([[1, 2, 3], [4, 5, 6]]);
print(arr[:, 1])` trả về [2, 5].
18

### Notes:

<!-- Slide number: 19 -->

05

CÁC HÀM THỐNG KÊ CƠ BẢN
19

### Notes:

<!-- Slide number: 20 -->

np.mean()

Định nghĩa
np.mean() tính trung bình của mảng. Ví dụ: `arr = np.array([1, 2, 3, 4]); print(np.mean(arr))` trả về 2.5.

01

Ứng dụng

Trong AI, np.mean() giúp tính trung bình của các giá trị dữ liệu, như trung bình điểm số.
02

Ví dụ
Ví dụ: `arr = np.array([[1, 2], [3, 4]]); print(np.mean(arr, axis=0))` trả về trung bình theo cột.

03

20

### Notes:

<!-- Slide number: 21 -->

np.sum()

02

01

03
Ứng dụng
Trong AI, np.sum() giúp tính tổng các giá trị dữ liệu, như tổng lượng bán.

Ví dụ
`arr = np.array([[1, 2], [3, 4]]);
print(np.sum(arr, axis=1))`
trả về tổng theo hàng.
Định nghĩa
np.sum() tính tổng của mảng.
Ví dụ: `arr = np.array([1, 2, 3, 4]);
print(np.sum(arr))`
trả về 10.
21

### Notes:

<!-- Slide number: 22 -->

Định nghĩa
np.std() tính độ lệch chuẩn của mảng.
Ví dụ: `arr = np.array([1, 2, 3, 4]); print(np.std(arr))` trả về độ lệch chuẩn.

Ứng dụng

np.std()
Trong AI, np.std() giúp tính độ biến động của dữ liệu, như độ lệch chuẩn của điểm số.
Ví dụ
Ví dụ: `arr = np.array([[1, 2], [3, 4]]); print(np.std(arr, axis=0))`
trả về độ lệch chuẩn theo cột.
22

### Notes:

<!-- Slide number: 23 -->

06

THỰC HÀNH VỚI NUMPY
23

### Notes:

<!-- Slide number: 24 -->

Thực hiện phép toán ma trận

02

01

03
Nhân ma trận

Chuyển vị ma trận
Cộng ma trận
Ví dụ: `arr1 = np.Array([[1, 2], [3, 4]]); arr2 = np.Array([[5, 6], [7, 8]]);
print(np.Dot(arr1, arr2))` trả về ma trận kết quả.
Ví dụ: `arr = np.Array([[1, 2], [3, 4]]);
print(arr.T)` trả về ma trận chuyển vị.
Ví dụ: `arr1 = np.Array([[1, 2], [3, 4]]);
arr2 = np.Array([[5, 6], [7, 8]]);
print(arr1 + arr2)` trả về ma trận kết quả.
24

### Notes:

<!-- Slide number: 25 -->

Tính toán thống kê

Tính trung bình
Ví dụ: `arr = np.array([1, 2, 3, 4]); print(np.mean(arr))` trả về trung bình của mảng.

Tính độ lệch chuẩn
Ví dụ thực tế

Ví dụ: `arr = np.array([1, 2, 3, 4]);
print(np.std(arr))` trả về độ lệch chuẩn của mảng.
Tính trung bình và độ lệch chuẩn của điểm số sinh viên: `scores = np.array([85, 90, 78, 92]);
print(np.mean(scores), np.std(scores))`.
25

### Notes:

<!-- Slide number: 26 -->

Bài tập minh họa

Chuẩn hóa dữ liệu
Đề bài: Chuẩn hóa dữ liệu (Z-score normalization) cho một cột dữ liệu bằng NumPy.

01

Ví dụ
Ví dụ: `data = np.array([1, 2, 3, 4]); mean = np.mean(data); std = np.std(data); normalized_data = (data - mean) / std; print(normalized_data)` trả về dữ liệu đã chuẩn hóa.

02

Ứng dụng
Trong AI, chuẩn hóa dữ liệu giúp các thuật toán học nhanh hơn và chính xác hơn.

03

26

### Notes:

<!-- Slide number: 27 -->

THANKS

### Notes: