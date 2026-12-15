<!-- source: S81 | 03-BAI-TAP/_Ban-cu/W08_BT-Pandas_ban-cu.docx -->
# [S81] W08_BT-Pandas_ban-cu.docx

**sử dụng thư viện pandas trong Python**

### Bài tập 1: Tạo DataFrame từ Dictionary

Tạo một DataFrame từ dictionary sau, sau đó hiển thị toàn bộ DataFrame.

import pandas as pd

data = {'Tên': ['An', 'Bình', 'Chi'],
 'Tuổi': [20, 21, 22],
 'Thành phố': ['Hà Nội', 'TP.HCM', 'Đà Nẵng']}

### Bài tập 2: Tạo DataFrame từ List of Lists

Tạo một DataFrame từ danh sách các danh sách sau. Gán tên cột là ['ID', 'Tên sản phẩm', 'Giá'] và hiển thị DataFrame.

import pandas as pd

data = [[1, 'Laptop', 15000000],
 [2, 'Chuột', 250000],
 [3, 'Bàn phím', 800000]]

### Bài tập 3: Đọc và hiển thị dữ liệu từ file CSV

Giả sử bạn có một file CSV tên là sales.csv với nội dung sau:

OrderID,Product,Quantity,Price
101,Laptop,2,15000000
102,Mouse,5,250000
103,Keyboard,3,800000
104,Monitor,1,5000000

Hãy sử dụng pandas để đọc file này và hiển thị 5 dòng đầu tiên của DataFrame.

### Bài tập 4: Truy cập và thay đổi dữ liệu trong DataFrame

Sử dụng DataFrame từ Bài tập 1.

1. Truy cập và in ra cột 'Tên'.
2. Thay đổi giá trị tuổi của 'An' từ 20 thành 23 và in lại DataFrame.

### Bài tập 5: Lọc dữ liệu cơ bản

Sử dụng DataFrame sau:

import pandas as pd

data = {'Sản phẩm': ['A', 'B', 'C', 'D', 'E'],
 'Giá': [100, 250, 150, 500, 200],
 'Số lượng': [10, 5, 8, 3, 12]}
df = pd.DataFrame(data)

1. Lọc và in ra các dòng có giá lớn hơn 200.
2. Lọc và in ra các dòng có giá nhỏ hơn hoặc bằng 200 và số lượng lớn hơn 5.

### Bài tập 6: Thêm cột mới vào DataFrame

Sử dụng DataFrame từ Bài tập 5.

1. Thêm một cột mới tên là 'Thành tiền' bằng cách nhân cột 'Giá' với cột 'Số lượng'.
2. In ra DataFrame sau khi đã thêm cột mới.

### Bài tập 7: Sắp xếp dữ liệu

Sử dụng DataFrame từ Bài tập 5.

1. Sắp xếp DataFrame theo cột 'Giá' theo thứ tự tăng dần.
2. Sắp xếp DataFrame theo cột 'Số lượng' theo thứ tự giảm dần.
3. In ra kết quả của cả hai lần sắp xếp.

### Bài tập 8: Tính toán thống kê mô tả đơn giản

Sử dụng DataFrame từ Bài tập 5.

1. Tính và in ra giá trị trung bình của cột 'Giá'.
2. Tính và in ra tổng của cột 'Số lượng'.
3. Sử dụng phương thức describe() để hiển thị các thống kê mô tả cho toàn bộ DataFrame.

### Bài tập 9: Xử lý dữ liệu bị thiếu (Missing Data)

Tạo một DataFrame có chứa các giá trị NaN (Not a Number).

import numpy as np
import pandas as pd

data = {'A': [1, 2, np.nan, 4],
 'B': [5, np.nan, np.nan, 8],
 'C': [9, 10, 11, 12]}
df = pd.DataFrame(data)

1. In ra DataFrame ban đầu.
2. Điền các giá trị thiếu trong cột 'B' bằng giá trị 0.
3. Xóa tất cả các dòng có chứa bất kỳ giá trị thiếu nào (dù chỉ là một).
4. In ra kết quả sau mỗi bước xử lý.

### Bài tập 10: Nhóm dữ liệu và tổng hợp (Groupby)

Sử dụng DataFrame sau:

import pandas as pd

data = {'Loại sản phẩm': ['Điện tử', 'Thời trang', 'Điện tử', 'Thời trang', 'Đồ gia dụng'],
 'Doanh thu': [150, 200, 120, 180, 50]}
df = pd.DataFrame(data)

1. Nhóm dữ liệu theo cột 'Loại sản phẩm'.
2. Tính tổng doanh thu cho mỗi loại sản phẩm.
3. In ra kết quả.