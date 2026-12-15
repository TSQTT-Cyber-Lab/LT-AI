<!-- source: S78 | 03-BAI-TAP/_Ban-cu/W04_BT-buoi-4-2_ban-cu.docx -->
# [S78] W04_BT-buoi-4-2_ban-cu.docx

**Bài tập numpy 2**

### Mục tiêu của các bài tập

* Củng cố kiến thức về mảng NumPy, cách khởi tạo và các thuộc tính cơ bản.
* Rèn luyện kỹ năng thao tác trên mảng: truy cập, thay đổi phần tử, cắt lát.
* Áp dụng các hàm toán học và thống kê cơ bản của NumPy.
* Hiểu cách xử lý mảng đa chiều và thực hiện các phép toán trên đó.

### 1. Tạo và thao tác trên mảng 1 chiều

**Bài toán:**

1. Tạo một mảng NumPy 1 chiều arr gồm các số nguyên từ 1 đến 10.
2. In ra kích thước (shape) và kiểu dữ liệu (dtype) của arr.
3. Trích xuất và in ra các phần tử ở vị trí lẻ (index 1, 3, 5, ...).
4. Thay thế tất cả các số chẵn trong mảng bằng giá trị -1. In mảng mới ra màn hình.

**Gợi ý:** Sử dụng np.arange(), thuộc tính .shape và .dtype, và kỹ thuật slicing với bước nhảy.

**Lời giải chi tiết:**

Python

import numpy as np

# 1. Tạo mảng từ 1 đến 10
arr = np.arange(1, 11)
print(f"Mảng ban đầu: {arr}")

# 2. In kích thước và kiểu dữ liệu
print(f"Kích thước của mảng: {arr.shape}")
print(f"Kiểu dữ liệu của mảng: {arr.dtype}")

# 3. Trích xuất các phần tử ở vị trí lẻ (index 1, 3, 5...)
odd\_elements = arr[1::2]
print(f"Các phần tử ở vị trí lẻ: {odd\_elements}")

# 4. Thay thế các số chẵn bằng -1
arr[arr % 2 == 0] = -1
print(f"Mảng sau khi thay thế số chẵn: {arr}")

### 2. Khởi tạo mảng 2 chiều và tổng hợp dữ liệu

**Bài toán:**

1. Tạo một mảng NumPy 2 chiều matrix có kích thước 4x3 (4 hàng, 3 cột) với các giá trị ngẫu nhiên từ 1 đến 100.
2. In ra tổng giá trị của tất cả các phần tử trong matrix.
3. Tính và in ra giá trị trung bình của mỗi cột.
4. Tìm và in ra giá trị lớn nhất trên mỗi hàng.

**Gợi ý:** Sử dụng np.random.randint(), np.sum(), np.mean() với tham số axis, và np.max() với tham số axis.

**Lời giải chi tiết:**

Python

import numpy as np

# 1. Tạo mảng 4x3 với giá trị ngẫu nhiên
np.random.seed(42) # Cố định seed để kết quả có thể tái hiện
matrix = np.random.randint(1, 101, size=(4, 3))
print("Ma trận ban đầu:")
print(matrix)

# 2. Tính tổng tất cả các phần tử
total\_sum = np.sum(matrix)
print(f"\nTổng của tất cả các phần tử: {total\_sum}")

# 3. Tính giá trị trung bình của mỗi cột
mean\_per\_column = np.mean(matrix, axis=0)
print(f"Giá trị trung bình của mỗi cột: {mean\_per\_column}")

# 4. Tìm giá trị lớn nhất trên mỗi hàng
max\_per\_row = np.max(matrix, axis=1)
print(f"Giá trị lớn nhất trên mỗi hàng: {max\_per\_row}")

### 3. Thao tác trên mảng và điều kiện nâng cao

**Bài toán:**

1. Tạo một mảng NumPy 1 chiều scores gồm 15 phần tử với các số thực ngẫu nhiên từ 0.0 đến 10.0.
2. Tạo một mảng boolean passed có cùng kích thước, với giá trị True nếu điểm số >= 5.0 và False nếu ngược lại.
3. Sử dụng mảng passed để trích xuất và in ra tất cả các điểm số đạt.
4. Đếm và in ra số lượng sinh viên không đạt.

**Gợi ý:** Sử dụng np.random.uniform(), phép so sánh trực tiếp trên mảng NumPy, và np.sum() trên mảng boolean.

**Lời giải chi tiết:**

Python

import numpy as np

# 1. Tạo mảng điểm số ngẫu nhiên
np.random.seed(7)
scores = np.random.uniform(0.0, 10.0, size=15)
print("Điểm số của sinh viên:")
print(np.round(scores, 2))

# 2. Tạo mảng boolean
passed = scores >= 5.0
print("\nMảng boolean 'passed':")
print(passed)

# 3. Trích xuất các điểm số đạt
passing\_scores = scores[passed]
print(f"\nCác điểm số đạt: {np.round(passing\_scores, 2)}")

# 4. Đếm số sinh viên không đạt
failed\_count = np.sum(~passed)
# Hoặc: failed\_count = len(scores[scores < 5.0])
print(f"Số lượng sinh viên không đạt: {failed\_count}")

### 4. Nối và chia mảng

**Bài toán:**

1. Tạo hai mảng 1 chiều arr1 và arr2 với các số nguyên ngẫu nhiên từ 1 đến 10, mỗi mảng có 5 phần tử.
2. Nối hai mảng này thành một mảng mới combined\_arr.
3. Tạo một mảng 2 chiều matrix\_3x3 có kích thước 3x3 với các số nguyên từ 1 đến 9.
4. Chia matrix\_3x3 thành ba mảng con, mỗi mảng con chứa một hàng. In các mảng con ra màn hình.

**Gợi ý:** Sử dụng np.concatenate() và np.split().

**Lời giải chi tiết:**

Python

import numpy as np

# 1. Tạo hai mảng 1 chiều
np.random.seed(101)
arr1 = np.random.randint(1, 11, size=5)
arr2 = np.random.randint(1, 11, size=5)
print(f"Mảng 1: {arr1}")
print(f"Mảng 2: {arr2}")

# 2. Nối hai mảng
combined\_arr = np.concatenate((arr1, arr2))
print(f"\nMảng sau khi nối: {combined\_arr}")

# 3. Tạo mảng 3x3
matrix\_3x3 = np.arange(1, 10).reshape(3, 3)
print("\nMa trận 3x3:")
print(matrix\_3x3)

# 4. Chia mảng thành 3 mảng con theo hàng
split\_rows = np.split(matrix\_3x3, 3, axis=0)
print("\nCác mảng con sau khi chia theo hàng:")
for i, sub\_array in enumerate(split\_rows):
 print(f"Mảng con thứ {i+1}:\n{sub\_array}")

### 5. Phép toán ma trận cơ bản

**Bài toán:**

1. Tạo hai ma trận A và B có kích thước 2x2, với các giá trị là số nguyên từ 1 đến 4.
2. Thực hiện và in ra kết quả của các phép toán sau:
   * Cộng ma trận (A + B)
   * Nhân ma trận theo phần tử (A \* B)
   * Nhân ma trận thông thường (A @ B hoặc np.dot(A, B))
3. Tính ma trận chuyển vị của A và in ra.

**Gợi ý:** Phép toán trên ma trận NumPy được thực hiện tự động theo phần tử. Phép nhân ma trận sử dụng @ hoặc np.dot(). Ma trận chuyển vị sử dụng .T.

**Lời giải chi tiết:**

Python

import numpy as np

# 1. Tạo hai ma trận 2x2
A = np.arange(1, 5).reshape(2, 2)
B = np.arange(1, 5).reshape(2, 2)
print("Ma trận A:")
print(A)
print("\nMa trận B:")
print(B)

# 2. Các phép toán
print("\nPhép cộng ma trận A + B:")
print(A + B)

print("\nPhép nhân ma trận theo phần tử A \* B:")
print(A \* B)

print("\nPhép nhân ma trận A @ B:")
print(A @ B)

# 3. Ma trận chuyển vị
A\_transpose = A.T
print("\nMa trận chuyển vị của A:")
print(A\_transpose)

### 6. Thao tác trên mảng và sắp xếp

**Bài toán:**

1. Tạo một mảng NumPy 1 chiều data với 10 phần tử là số nguyên ngẫu nhiên từ 10 đến 50.
2. Sắp xếp mảng data theo thứ tự tăng dần và lưu vào mảng sorted\_data. In ra sorted\_data.
3. Sắp xếp mảng data theo thứ tự giảm dần và lưu vào reverse\_sorted\_data. In ra reverse\_sorted\_data.
4. Tìm và in ra 3 phần tử nhỏ nhất và 3 phần tử lớn nhất của mảng data ban đầu (không cần sắp xếp toàn bộ mảng).

**Gợi ý:** Sử dụng np.sort() và slicing, hoặc np.partition().

**Lời giải chi tiết:**

Python

import numpy as np

# 1. Tạo mảng ngẫu nhiên
np.random.seed(123)
data = np.random.randint(10, 51, size=10)
print(f"Mảng ban đầu: {data}")

# 2. Sắp xếp tăng dần
sorted\_data = np.sort(data)
print(f"Mảng sắp xếp tăng dần: {sorted\_data}")

# 3. Sắp xếp giảm dần
reverse\_sorted\_data = sorted\_data[::-1]
print(f"Mảng sắp xếp giảm dần: {reverse\_sorted\_data}")

# 4. Tìm 3 phần tử nhỏ nhất và lớn nhất
# Sử dụng partition để tìm k phần tử nhỏ nhất/lớn nhất hiệu quả hơn
smallest\_3 = np.partition(data, 3)[:3]
largest\_3 = np.partition(data, -3)[-3:]
print(f"\n3 phần tử nhỏ nhất: {np.sort(smallest\_3)}")
print(f"3 phần tử lớn nhất: {np.sort(largest\_3)}")

### 7. Thay đổi kích thước và hình dạng mảng

**Bài toán:**

1. Tạo một mảng NumPy 1 chiều arr gồm các số nguyên từ 1 đến 12.
2. Chuyển đổi arr thành một ma trận matrix\_2d có kích thước 3x4. In ra ma trận này.
3. Sau đó, biến đổi matrix\_2d thành một ma trận matrix\_3d có kích thước 2x2x3. In ra ma trận 3 chiều.
4. Cuối cùng, làm phẳng (flatten) matrix\_3d trở lại thành mảng 1 chiều arr\_flat. In ra arr\_flat.

**Gợi ý:** Sử dụng np.reshape(), np.ravel() hoặc .flatten().

**Lời giải chi tiết:**

Python

import numpy as np

# 1. Tạo mảng 1 chiều
arr = np.arange(1, 13)
print(f"Mảng ban đầu: {arr}")

# 2. Chuyển thành ma trận 3x4
matrix\_2d = arr.reshape(3, 4)
print("\nMa trận 2 chiều (3x4):")
print(matrix\_2d)

# 3. Chuyển thành ma trận 3 chiều 2x2x3
matrix\_3d = arr.reshape(2, 2, 3)
print("\nMa trận 3 chiều (2x2x3):")
print(matrix\_3d)

# 4. Làm phẳng ma trận trở lại 1 chiều
arr\_flat = matrix\_3d.ravel()
print(f"\nMảng sau khi làm phẳng: {arr\_flat}")

### 8. Ứng dụng thống kê trong NumPy

**Bài toán:**

1. Tạo một mảng NumPy data gồm 20 phần tử là các số thực ngẫu nhiên từ 100 đến 200.
2. Tính toán và in ra các giá trị sau:
   * Giá trị trung bình (mean)
   * Giá trị trung vị (median)
   * Độ lệch chuẩn (standard deviation)
3. Tìm và in ra giá trị nhỏ nhất và lớn nhất của mảng.
4. Chuẩn hóa (normalize) mảng data về khoảng [0, 1] theo công thức:
   X\_norm=(X−X\_min)/(X\_max−X\_min)

**Gợi ý:** Sử dụng np.mean(), np.median(), np.std(), np.min(), np.max().

**Lời giải chi tiết:**

Python

import numpy as np

# 1. Tạo mảng dữ liệu ngẫu nhiên
np.random.seed(88)
data = np.random.uniform(100, 200, size=20)
print("Dữ liệu ban đầu:")
print(np.round(data, 2))

# 2. Tính toán thống kê
mean\_val = np.mean(data)
median\_val = np.median(data)
std\_val = np.std(data)
print(f"\nGiá trị trung bình: {mean\_val:.2f}")
print(f"Giá trị trung vị: {median\_val:.2f}")
print(f"Độ lệch chuẩn: {std\_val:.2f}")

# 3. Tìm min và max
min\_val = np.min(data)
max\_val = np.max(data)
print(f"\nGiá trị nhỏ nhất: {min\_val:.2f}")
print(f"Giá trị lớn nhất: {max\_val:.2f}")

# 4. Chuẩn hóa dữ liệu
data\_norm = (data - min\_val) / (max\_val - min\_val)
print("\nDữ liệu sau khi chuẩn hóa về [0, 1]:")
print(np.round(data\_norm, 4))

### 9. Phép toán broadcast và mảng đa chiều

**Bài toán:**

1. Tạo một ma trận matrix có kích thước 3x3 với các giá trị từ 1 đến 9.
2. Tạo một mảng vector có 3 phần tử [10, 20, 30].
3. Cộng matrix với vector theo hàng. In ra kết quả.
4. Lặp lại bước 3 nhưng cộng matrix với vector theo cột. In ra kết quả.

**Gợi ý:** Broadcasting là cơ chế tự động của NumPy. Để cộng theo cột, bạn có thể cần phải thay đổi hình dạng của vector bằng reshape() hoặc `` thêm một chiều mới.

**Lời giải chi tiết:**

Python

import numpy as np

# 1. Tạo ma trận 3x3
matrix = np.arange(1, 10).reshape(3, 3)
print("Ma trận ban đầu:")
print(matrix)

# 2. Tạo vector
vector = np.array([10, 20, 30])
print(f"\nVector: {vector}")

# 3. Cộng vector vào mỗi hàng (tự động broadcasting)
result\_row = matrix + vector
print("\nKết quả cộng vector vào mỗi hàng:")
print(result\_row)

# 4. Cộng vector vào mỗi cột
# Cần reshape vector để nó có hình dạng (3, 1)
vector\_column = vector.reshape(3, 1)
result\_column = matrix + vector\_column
print("\nKết quả cộng vector vào mỗi cột:")
print(result\_column)

### 10. Kết hợp NumPy và các hàm toán học

**Bài toán:**

1. Tạo một mảng NumPy x gồm 100 phần tử, với các giá trị phân bố đều từ −2pi đến 2pi.
2. Tính toán và in ra giá trị của hàm số y=sin(x)+cos(2x).
3. Tìm và in ra giá trị tuyệt đối của tất cả các phần tử trong x.
4. Làm tròn tất cả các phần tử của y về 2 chữ số thập phân và in ra.

**Gợi ý:** Sử dụng np.linspace(), np.sin(), np.cos(), np.abs(), và np.round().

**Lời giải chi tiết:**

Python

import numpy as np

# 1. Tạo mảng x từ -2pi đến 2pi
x = np.linspace(-2 \* np.pi, 2 \* np.pi, 100)
print("Một vài phần tử đầu tiên của x:")
print(np.round(x[:5], 2))

# 2. Tính giá trị y = sin(x) + cos(2x)
y = np.sin(x) + np.cos(2 \* x)
print("\nMột vài phần tử đầu tiên của y:")
print(np.round(y[:5], 2))

# 3. Tính giá trị tuyệt đối của x
abs\_x = np.abs(x)
print("\nMột vài phần tử đầu tiên của |x|:")
print(np.round(abs\_x[:5], 2))

# 4. Làm tròn y về 2 chữ số thập phân
rounded\_y = np.round(y, 2)
print("\nMột vài phần tử đầu tiên của y sau khi làm tròn:")
print(rounded\_y[:5])