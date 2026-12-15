<!-- source: S09 | 01-BAI-GIANG/bai_giang_python_ham_module_package.txt -->
# [S09] bai_giang_python_ham_module_package.txt

# BÀI GIẢNG: HÀM, MODULE VÀ PACKAGE TRONG PYTHON

---

## PHẦN 1: HÀM TRONG PYTHON (FUNCTIONS)

### Slide 1: Khái niệm về Hàm
* **Định nghĩa**: Hàm là một khối lệnh mã nguồn được tổ chức để thực hiện một tác vụ cụ thể và có thể tái sử dụng.
* **Lợi ích**:
  * Tránh lặp lại code (DRY - Don't Repeat Yourself).
  * Giúp chương trình gọn gàng, dễ bảo trì và debug.
  * Chia nhỏ bài toán phức tạp thành các khối chức năng đơn giản.

### Slide 2: Cách định nghĩa và gọi hàm
* **Cú pháp**:
  ```python
  def ten_ham(tham_so):
      """Docstring: Mô tả chức năng của hàm"""
      # Khối lệnh thụt lề
      return gia_tri
  ```
* **Lệnh `return`**: Dùng để trả về kết quả từ hàm. Nếu không có `return`, hàm mặc định trả về `None`.
* **Ví dụ cơ bản**:
  ```python
  def tinh_tong(a, b):
      return a + b

  # Gọi hàm
  ket_qua = tinh_tong(5, 7)
  print(ket_qua) # Output: 12
  ```

### Slide 3: Tham số và Giá trị mặc định
* **Tham số có giá trị mặc định**: Được sử dụng khi người dùng không truyền giá trị vào khi gọi hàm.
  ```python
  def say_hello(name="World"):
      print(f"Hello, {name}!")
  ```
* **Tham số động**:
  * `*args`: Nhận danh sách tham số dưới dạng một `tuple`.
  * `**kwargs`: Nhận danh sách tham số dạng từ điển dưới dạng `dict`.

---

## PHẦN 2: MODULE TRONG PYTHON

### Slide 4: Module là gì?
* **Định nghĩa**: Một Module trong Python đơn giản là một tệp Python (phần mở rộng `.py`) chứa các định nghĩa hàm, lớp (classes) hoặc biến.
* **Ý nghĩa**:
  * Giúp chia nhỏ chương trình lớn thành các tệp nhỏ độc lập, dễ quản lý.
  * Cho phép tái sử dụng mã nguồn giữa các dự án khác nhau.

### Slide 5: Cách sử dụng (Import) Module
* **Cách 1: Import toàn bộ module**
  ```python
  import math
  print(math.sqrt(16)) # Output: 4.0
  ```
* **Cách 2: Import cụ thể một hàm**
  ```python
  from math import sqrt
  print(sqrt(16)) # Không cần tiền tố 'math.'
  ```
* **Cách 3: Đổi tên khi import bằng từ khóa `as`**
  ```python
  import numpy as np
  ```

### Slide 6: Tự tạo Module của riêng bạn
1. Tạo một tệp tên `mylib.py` chứa mã nguồn:
   ```python
   def chao_mung(ten):
       return f"Chào mừng {ten} đến với khóa học Python!"
   ```
2. Tạo tệp `main.py` ở cùng thư mục và import module trên:
   ```python
   import mylib
   print(mylib.chao_mung("Cường"))
   ```

---

## PHẦN 3: PACKAGE TRONG PYTHON

### Slide 7: Package là gì?
* **Định nghĩa**: Package là cách tổ chức các module thành một cấu trúc thư mục phân cấp (thư mục chứa nhiều module).
* **Tệp đặc biệt `__init__.py`**: 
  * Sự tồn tại của tệp `__init__.py` giúp Python nhận diện thư mục đó là một package.
  * Từ phiên bản Python 3.3+, tệp này không còn bắt buộc nhưng vẫn được khuyến khích để khởi tạo cấu trúc rõ ràng.

### Slide 8: Cấu trúc thư mục Package minh họa
Một package chuẩn sẽ có cấu trúc như sau:
```text
my_package/
│
├── __init__.py
├── module_1.py
└── module_2.py
```

### Slide 9: Cách Import từ Package
* **Cách 1: Import module từ package**
  ```python
  from my_package import module_1
  ```
* **Cách 2: Import hàm trực tiếp từ module bên trong package**
  ```python
  from my_package.module_1 import tinh_tong
  ```

---

## PHẦN 4: TỔNG KẾT & BÀI TẬP THỰC HÀNH

### Slide 10: Tổng kết kiến thức trọng tâm
* **Hàm (Function)**: Tái sử dụng code nội bộ trong một tệp mã nguồn.
* **Module**: Gom nhóm các hàm/biến có liên quan vào một tệp `.py` riêng biệt.
* **Package**: Gom nhóm các module thành một thư mục lớn hơn, phục vụ cho các dự án phức tạp.

### Slide 11: Bài tập thực hành
* **Bài tập 1**: Viết hàm `is_prime(n)` kiểm tra số nguyên tố. Lưu hàm này vào tệp `math_utils.py` (biến nó thành một module).
* **Bài tập 2**: Tạo một thư mục package tên `my_math`. Di chuyển `math_utils.py` vào trong đó. Tạo tệp `main.py` ở ngoài và thực hiện import hàm để kiểm tra các số từ 1 đến 20.