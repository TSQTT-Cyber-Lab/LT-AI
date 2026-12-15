<!-- source: S79 | 03-BAI-TAP/_Ban-cu/W04_BT-buoi-4_ban-cu.docx -->
# [S79] W04_BT-buoi-4_ban-cu.docx

**Bài tập Tính Toán Số với NumPy**

### 📝 Bài tập về Tính toán số với NumPy

#### Bài 1: Tạo và in mảng NumPy cơ bản

* **Đề bài:**
  1. Tạo một mảng 1 chiều (vector) có 10 phần tử, chứa các số nguyên từ 0 đến 9.
  2. Tạo một mảng 2 chiều (ma trận) có kích thước 3x3, chứa tất cả các giá trị là 1.
  3. In ra màn hình cả hai mảng đã tạo.
* **Lời giải:**
  Python
  import numpy as np

  # 1. Tạo mảng 1 chiều
  array\_1d = np.arange(10)
  print("Mảng 1 chiều:")
  print(array\_1d)

  # 2. Tạo mảng 2 chiều
  array\_2d = np.ones((3, 3))
  print("\nMảng 2 chiều:")
  print(array\_2d)

#### Bài 2: Tạo mảng từ danh sách Python

* **Đề bài:**
  1. Cho một danh sách Python my\_list = [1, 2, 3, 4, 5].
  2. Chuyển đổi danh sách này thành một mảng NumPy.
  3. In ra kiểu dữ liệu (dtype) của mảng vừa tạo.
* **Lời giải:**
  Python
  import numpy as np

  my\_list = [1, 2, 3, 4, 5]

  # Chuyển đổi danh sách thành mảng NumPy
  np\_array = np.array(my\_list)

  print("Mảng NumPy từ danh sách:", np\_array)
  print("Kiểu dữ liệu của mảng:", np\_array.dtype)

#### Bài 3: Thao tác với kích thước mảng

* **Đề bài:**
  1. Tạo một mảng 1 chiều có 12 phần tử.
  2. Sử dụng phương thức reshape() để biến đổi mảng này thành một ma trận 3x4.
  3. Sử dụng thuộc tính shape để kiểm tra lại kích thước của mảng sau khi biến đổi.
* **Lời giải:**
  Python
  import numpy as np

  # 1. Tạo mảng 1 chiều
  array\_1d = np.arange(12)
  print("Mảng 1 chiều ban đầu:", array\_1d)

  # 2. Biến đổi thành ma trận 3x4
  array\_2d = array\_1d.reshape(3, 4)
  print("\nMa trận 3x4:")
  print(array\_2d)

  # 3. Kiểm tra kích thước
  print("\nKích thước của ma trận:", array\_2d.shape)

#### Bài 4: Truy cập và cắt mảng (Indexing and Slicing)

* **Đề bài:**
  1. Tạo một ma trận 4x4 chứa các số từ 1 đến 16.
  2. Lấy ra và in ra hàng thứ 3 của ma trận.
  3. Lấy ra và in ra cột thứ 2 của ma trận.
  4. Lấy ra và in ra một ma trận con 2x2 ở góc trên bên phải.
* **Lời giải:**
  Python
  import numpy as np

  # 1. Tạo ma trận 4x4
  matrix = np.arange(1, 17).reshape(4, 4)
  print("Ma trận ban đầu:")
  print(matrix)

  # 2. Lấy ra hàng thứ 3 (chỉ số 2)
  row\_3 = matrix[2, :]
  print("\nHàng thứ 3:", row\_3)

  # 3. Lấy ra cột thứ 2 (chỉ số 1)
  col\_2 = matrix[:, 1]
  print("\nCột thứ 2:", col\_2)

  # 4. Lấy ma trận con 2x2 ở góc trên bên phải
  sub\_matrix = matrix[0:2, 2:4]
  print("\nMa trận con 2x2:")
  print(sub\_matrix)

#### Bài 5: Phép toán trên mảng (Operations)

* **Đề bài:**
  1. Tạo hai mảng a và b kích thước 3x3, chứa các số ngẫu nhiên từ 1 đến 10.
  2. Tính và in ra tổng, hiệu, và tích của hai mảng (a + b, a - b, a \* b).
  3. Sử dụng hàm np.dot() để tính tích vô hướng của hai mảng này.
* **Lời giải:**
  Python
  import numpy as np

  # 1. Tạo hai mảng ngẫu nhiên
  np.random.seed(0) # Để kết quả ngẫu nhiên giống nhau
  a = np.random.randint(1, 10, size=(3, 3))
  b = np.random.randint(1, 10, size=(3, 3))
  print("Mảng a:\n", a)
  print("\nMảng b:\n", b)

  # 2. Các phép toán cơ bản
  print("\nTổng a + b:\n", a + b)
  print("\nHiệu a - b:\n", a - b)
  print("\nTích a \* b (element-wise):\n", a \* b)

  # 3. Tích vô hướng (Dot product)
  dot\_product = np.dot(a, b)
  print("\nTích vô hướng của a và b (a.b):\n", dot\_product)

#### Bài 6: Hàm thống kê cơ bản

* **Đề bài:**
  1. Tạo một mảng 1000 phần tử, chứa các số ngẫu nhiên từ 0 đến 100.
  2. Sử dụng các hàm của NumPy để tính và in ra:
     + Giá trị trung bình (mean)
     + Giá trị lớn nhất (max)
     + Giá trị nhỏ nhất (min)
     + Độ lệch chuẩn (std)
* **Lời giải:**
  Python
  import numpy as np

  # 1. Tạo mảng ngẫu nhiên
  random\_array = np.random.randint(0, 101, size=1000)

  # 2. Tính toán thống kê
  mean\_value = np.mean(random\_array)
  max\_value = np.max(random\_array)
  min\_value = np.min(random\_array)
  std\_value = np.std(random\_array)

  print(f"Giá trị trung bình: {mean\_value:.2f}")
  print(f"Giá trị lớn nhất: {max\_value}")
  print(f"Giá trị nhỏ nhất: {min\_value}")
  print(f"Độ lệch chuẩn: {std\_value:.2f}")

#### Bài 7: Thao tác với mảng Boolean (Boolean Indexing)

* **Đề bài:**
  1. Tạo một mảng 1 chiều có 10 phần tử, chứa các số nguyên ngẫu nhiên từ 1 đến 20.
  2. Sử dụng Boolean Indexing để lọc ra và in ra các phần tử lớn hơn 10.
  3. Lọc ra và in ra các phần tử chẵn trong mảng.
* **Lời giải:**
  Python
  import numpy as np

  # 1. Tạo mảng ngẫu nhiên
  np.random.seed(42) # Để kết quả ngẫu nhiên giống nhau
  random\_array = np.random.randint(1, 21, size=10)
  print("Mảng ban đầu:", random\_array)

  # 2. Lọc các phần tử lớn hơn 10
  greater\_than\_10 = random\_array[random\_array > 10]
  print("Các phần tử lớn hơn 10:", greater\_than\_10)

  # 3. Lọc các phần tử chẵn
  even\_numbers = random\_array[random\_array % 2 == 0]
  print("Các phần tử chẵn:", even\_numbers)

#### Bài 8: Broadcast

* **Đề bài:**
  1. Tạo một ma trận 3x3 matrix\_a.
  2. Tạo một vector 1x3 vector\_b.
  3. Thực hiện phép cộng matrix\_a + vector\_b và giải thích tại sao NumPy có thể thực hiện được phép toán này.
* **Lời giải:**
  Python
  import numpy as np

  # 1. Tạo ma trận 3x3
  matrix\_a = np.array([[1, 2, 3],
   [4, 5, 6],
   [7, 8, 9]])
  print("Ma trận A:\n", matrix\_a)

  # 2. Tạo vector 1x3
  vector\_b = np.array([10, 20, 30])
  print("\nVector B:", vector\_b)

  # 3. Thực hiện phép cộng
  result = matrix\_a + vector\_b
  print("\nKết quả A + B:\n", result)

  # Giải thích
  # NumPy thực hiện được phép toán này nhờ cơ chế Broadcasting.
  # Về cơ bản, vector\_b có kích thước (3,) được "mở rộng" tự động (broadcast)
  # thành một ma trận có kích thước (3, 3) bằng cách lặp lại chính nó
  # trên mỗi hàng, sau đó thực hiện phép cộng từng phần tử.

#### Bài 9: Xử lý mảng với các giá trị NaN

* **Đề bài:**
  1. Tạo một mảng chứa các giá trị số và một số giá trị NaN (Not a Number).
  2. Sử dụng np.isnan() để tìm ra vị trí của các giá trị NaN.
  3. Sử dụng np.nanmean() để tính giá trị trung bình của mảng mà bỏ qua các giá trị NaN.
* **Lời giải:**
  Python
  import numpy as np

  # 1. Tạo mảng có giá trị NaN
  data = np.array([10, 20, np.nan, 30, 40, np.nan, 50])
  print("Mảng dữ liệu ban đầu:", data)

  # 2. Tìm vị trí của NaN
  nan\_positions = np.isnan(data)
  print("\nCác vị trí có giá trị NaN (True):", nan\_positions)

  # 3. Tính trung bình bỏ qua NaN
  mean\_value = np.nanmean(data)
  print(f"\nGiá trị trung bình (bỏ qua NaN): {mean\_value:.2f}")

#### Bài 10: Xây dựng hàm chuẩn hóa dữ liệu

* **Đề bài:**
  1. Viết một hàm Python nhận vào một mảng NumPy.
  2. Hàm này sẽ thực hiện chuẩn hóa dữ liệu theo công thức **Z-Score Normalization**: (x - mean) / std\_dev.
  3. Sử dụng hàm này để chuẩn hóa một mảng dữ liệu mẫu.
* **Lời giải:**
  Python
  import numpy as np

  def z\_score\_normalize(data\_array):
   """
   Chuẩn hóa dữ liệu trong mảng NumPy bằng Z-Score Normalization.
   Công thức: (x - mean) / std\_dev
   """
   mean = np.mean(data\_array)
   std\_dev = np.std(data\_array)

   # Tránh chia cho 0 nếu std\_dev = 0
   if std\_dev == 0:
   return np.zeros\_like(data\_array)

   normalized\_data = (data\_array - mean) / std\_dev
   return normalized\_data

  # Mảng dữ liệu mẫu
  sample\_data = np.array([10, 20, 30, 40, 50])
  print("Dữ liệu ban đầu:", sample\_data)

  # Chuẩn hóa dữ liệu
  normalized\_data = z\_score\_normalize(sample\_data)
  print("\nDữ liệu sau khi chuẩn hóa:", normalized\_data)

  # Kiểm tra lại: trung bình nên gần 0, độ lệch chuẩn nên gần 1
  print(f"\nTrung bình sau chuẩn hóa: {np.mean(normalized\_data):.2f}")
  print(f"Độ lệch chuẩn sau chuẩn hóa: {np.std(normalized\_data):.2f}")