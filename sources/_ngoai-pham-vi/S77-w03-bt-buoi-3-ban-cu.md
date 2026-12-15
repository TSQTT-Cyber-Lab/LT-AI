<!-- source: S77 | 03-BAI-TAP/_Ban-cu/W03_BT-buoi-3_ban-cu.docx -->
# [S77] W03_BT-buoi-3_ban-cu.docx

**bài tập thực hành các kiểu dữ liệu có cấu trúc list, tuple, dictionary, và set.**

### 📝 Bài tập về List (Danh sách)

#### Bài 1: Thao tác cơ bản với danh sách

* **Đề bài:** Viết chương trình thực hiện các yêu cầu sau trên một danh sách số nguyên:
  1. Khởi tạo danh sách numbers = [10, 20, 30, 40, 50].
  2. In ra phần tử ở vị trí thứ 3.
  3. Thêm số 60 vào cuối danh sách.
  4. Thay đổi phần tử đầu tiên thành 5.
  5. Xóa phần tử 30 khỏi danh sách.
  6. In ra danh sách sau khi đã thay đổi.
* **Lời giải:**

Python

# 1. Khởi tạo danh sách
numbers = [10, 20, 30, 40, 50]
print(f"Danh sách ban đầu: {numbers}")

# 2. In ra phần tử ở vị trí thứ 3 (chỉ số 2)
print(f"Phần tử ở vị trí thứ 3: {numbers[2]}")

# 3. Thêm 60 vào cuối danh sách
numbers.append(60)
print(f"Danh sách sau khi thêm 60: {numbers}")

# 4. Thay đổi phần tử đầu tiên thành 5
numbers[0] = 5
print(f"Danh sách sau khi thay đổi phần tử đầu tiên: {numbers}")

# 5. Xóa phần tử 30
numbers.remove(30)
print(f"Danh sách sau khi xóa 30: {numbers}")

# 6. In ra danh sách cuối cùng
print(f"Danh sách cuối cùng: {numbers}")

#### Bài 2: Tính toán và tìm kiếm

* **Đề bài:** Cho danh sách scores = [85, 92, 78, 90, 88].
  1. Tìm và in ra **giá trị lớn nhất** và **nhỏ nhất** trong danh sách.
  2. Tính và in ra **tổng** của tất cả các phần tử.
  3. Tính và in ra **điểm trung bình** của danh sách.
* **Lời giải:**

Python

scores = [85, 92, 78, 90, 88]
print(f"Danh sách điểm: {scores}")

# 1. Tìm giá trị lớn nhất và nhỏ nhất
max\_score = max(scores)
min\_score = min(scores)
print(f"Điểm cao nhất: {max\_score}")
print(f"Điểm thấp nhất: {min\_score}")

# 2. Tính tổng
total\_score = sum(scores)
print(f"Tổng điểm: {total\_score}")

# 3. Tính điểm trung bình
average\_score = total\_score / len(scores)
print(f"Điểm trung bình: {average\_score}")

#### Bài 3: Sắp xếp và đảo ngược danh sách

* **Đề bài:** Cho danh sách fruits = ["apple", "banana", "cherry", "date"].
  1. Sắp xếp danh sách theo thứ tự bảng chữ cái.
  2. Sắp xếp danh sách theo thứ tự bảng chữ cái ngược lại.
  3. Đảo ngược thứ tự của danh sách.
  4. Sử dụng phương thức copy() để tạo một bản sao độc lập của danh sách.
* **Lời giải:**

Python

fruits = ["apple", "banana", "cherry", "date"]
print(f"Danh sách trái cây ban đầu: {fruits}")

# 1. Sắp xếp theo thứ tự tăng dần
fruits.sort()
print(f"Sắp xếp tăng dần: {fruits}")

# 2. Sắp xếp theo thứ tự giảm dần
fruits.sort(reverse=True)
print(f"Sắp xếp giảm dần: {fruits}")

# 3. Đảo ngược thứ tự
fruits.reverse()
print(f"Đảo ngược danh sách: {fruits}")

# 4. Tạo bản sao
fruits\_copy = fruits.copy()
print(f"Bản sao của danh sách: {fruits\_copy}")

#### Bài 4: List comprehension

* **Đề bài:**
  1. Cho danh sách numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]. Sử dụng **list comprehension** để tạo một danh sách mới chỉ chứa các số chẵn.
  2. Sử dụng **list comprehension** để tạo một danh sách mới chứa bình phương của các số từ 1 đến 5.
* **Lời giải:**

Python

# 1. Lọc số chẵn
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even\_numbers = [num for num in numbers if num % 2 == 0]
print(f"Danh sách số chẵn: {even\_numbers}")

# 2. Bình phương các số
squares = [x\*\*2 for x in range(1, 6)]
print(f"Danh sách bình phương: {squares}")

#### Bài 5: Danh sách lồng nhau (Nested List)

* Đề bài: Cho một ma trận được biểu diễn bằng danh sách lồng nhau:
  matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]].
  1. In ra phần tử ở hàng thứ 2, cột thứ 3 (giá trị 6).
  2. Sử dụng vòng lặp để in ra từng hàng của ma trận.
  3. Sử dụng vòng lặp lồng nhau để in ra từng phần tử của ma trận.
* **Lời giải:**

Python

matrix = [[1, 2, 3],
 [4, 5, 6],
 [7, 8, 9]]

# 1. In ra phần tử ở hàng 2, cột 3 (chỉ số [1][2])
print(f"Phần tử ở hàng 2, cột 3: {matrix[1][2]}")

# 2. In ra từng hàng
print("Ma trận theo từng hàng:")
for row in matrix:
 print(row)

# 3. In ra từng phần tử
print("Ma trận theo từng phần tử:")
for row in matrix:
 for element in row:
 print(element, end=" ")
 print() # Xuống dòng sau mỗi hàng

### 📝 Bài tập về Tuple (Bộ)

#### Bài 1: Khởi tạo và truy cập

* **Đề bài:**
  1. Tạo một tuple colors chứa 3 màu: "red", "green", "blue".
  2. Truy cập và in ra phần tử đầu tiên và cuối cùng của tuple.
  3. Giải thích tại sao bạn không thể thay đổi giá trị của một phần tử trong tuple.
* **Lời giải:**

Python

# 1. Tạo tuple
colors = ("red", "green", "blue")
print(f"Tuple colors: {colors}")

# 2. Truy cập phần tử
print(f"Phần tử đầu tiên: {colors[0]}")
print(f"Phần tử cuối cùng: {colors[-1]}")

# 3. Giải thích về tính bất biến (immutability)
# tuple là kiểu dữ liệu bất biến (immutable), nghĩa là không thể
# thay đổi, thêm, hoặc xóa phần tử sau khi đã được tạo.
# Nếu cố gắng thực hiện, chương trình sẽ báo lỗi TypeError.
# Ví dụ: colors[0] = "yellow"
# Điều này sẽ gây ra lỗi TypeError: 'tuple' object does not support item assignment

#### Bài 2: Unpacking Tuple

* **Đề bài:** Cho một tuple person = ("Alice", 30, "New York").
  1. Sử dụng kỹ thuật unpacking để gán các giá trị của tuple vào các biến name, age, và city.
  2. In ra giá trị của các biến này.
* **Lời giải:**

Python

person = ("Alice", 30, "New York")
print(f"Tuple person: {person}")

# 1. Unpacking tuple
name, age, city = person

# 2. In ra các biến
print(f"Tên: {name}")
print(f"Tuổi: {age}")
print(f"Thành phố: {city}")

#### Bài 3: Tuple và hàm

* **Đề bài:** Viết một hàm get\_stats nhận vào một danh sách các số. Hàm này sẽ trả về một tuple chứa: (giá trị nhỏ nhất, giá trị lớn nhất, tổng).
  1. Sử dụng hàm này với danh sách data = [15, 20, 5, 30, 25].
  2. In ra kết quả trả về.
* **Lời giải:**

Python

def get\_stats(data\_list):
 """
 Trả về một tuple chứa giá trị nhỏ nhất, lớn nhất và tổng của danh sách.
 """
 min\_val = min(data\_list)
 max\_val = max(data\_list)
 total = sum(data\_list)
 return (min\_val, max\_val, total)

data = [15, 20, 5, 30, 25]
stats = get\_stats(data)

print(f"Danh sách dữ liệu: {data}")
print(f"Kết quả thống kê: {stats}")
print(f"Giá trị nhỏ nhất: {stats[0]}")
print(f"Giá trị lớn nhất: {stats[1]}")
print(f"Tổng: {stats[2]}")

#### Bài 4: Tuple lồng nhau

* **Đề bài:** Cho một danh sách các tuple students = [("Alice", 8.5), ("Bob", 9.0), ("Charlie", 7.8)]. Mỗi tuple chứa tên học sinh và điểm số.
  1. In ra tên của học sinh có điểm cao nhất.
  2. Tính và in ra điểm trung bình của tất cả học sinh.
* **Lời giải:**

Python

students = [("Alice", 8.5), ("Bob", 9.0), ("Charlie", 7.8)]
print(f"Danh sách học sinh: {students}")

# 1. Tìm học sinh có điểm cao nhất
highest\_score = 0
top\_student = ""
for name, score in students:
 if score > highest\_score:
 highest\_score = score
 top\_student = name
print(f"Học sinh có điểm cao nhất là: {top\_student} với điểm {highest\_score}")

# 2. Tính điểm trung bình
total\_score = 0
for name, score in students:
 total\_score += score
average\_score = total\_score / len(students)
print(f"Điểm trung bình của tất cả học sinh: {average\_score:.2f}")

#### Bài 5: Tuple làm key trong Dictionary

* **Đề bài:**
  1. Tạo một dictionary locations sử dụng tuple (latitude, longitude) làm key để lưu tên địa điểm.
  2. Thêm 3 địa điểm vào dictionary này, ví dụ: locations[(10.7626, 106.6601)] = "Sài Gòn".
  3. In ra tên địa điểm có tọa độ (10.7626, 106.6601).
  4. Giải thích tại sao tuple có thể làm key trong dictionary nhưng list thì không.
* **Lời giải:**

Python

# 1. Tạo dictionary với key là tuple
locations = {}

# 2. Thêm địa điểm
locations[(10.7626, 106.6601)] = "Sài Gòn"
locations[(21.0278, 105.8342)] = "Hà Nội"
locations[(16.0544, 108.2022)] = "Đà Nẵng"
print(f"Dictionary locations: {locations}")

# 3. In ra địa điểm
print(f"Địa điểm tại (10.7626, 106.6601) là: {locations[(10.7626, 106.6601)]}")

# 4. Giải thích
# Tuple có thể làm key vì nó là kiểu dữ liệu bất biến (immutable), nghĩa là không thể thay đổi
# sau khi tạo. Dictionary yêu cầu key phải là bất biến để đảm bảo rằng giá trị hash của key không thay đổi.
# List là kiểu dữ liệu có thể thay đổi (mutable), do đó không thể làm key trong dictionary.

### 📝 Bài tập về Dictionary (Từ điển)

#### Bài 1: Thao tác cơ bản

* **Đề bài:**
  1. Tạo một dictionary student\_info với các khóa: "name", "age", "major" và gán giá trị tương ứng.
  2. Thêm một khóa mới là "gpa" với giá trị là 3.8.
  3. Cập nhật tuổi của sinh viên thành 21.
  4. Xóa khóa "major" khỏi dictionary.
  5. In ra dictionary sau khi đã thay đổi.
* **Lời giải:**

Python

# 1. Tạo dictionary
student\_info = {
 "name": "Nguyễn Văn A",
 "age": 20,
 "major": "Khoa học Máy tính"
}
print(f"Thông tin sinh viên ban đầu: {student\_info}")

# 2. Thêm khóa mới
student\_info["gpa"] = 3.8
print(f"Thông tin sau khi thêm GPA: {student\_info}")

# 3. Cập nhật tuổi
student\_info["age"] = 21
print(f"Thông tin sau khi cập nhật tuổi: {student\_info}")

# 4. Xóa khóa
del student\_info["major"]
print(f"Thông tin sau khi xóa major: {student\_info}")

#### Bài 2: Duyệt Dictionary

* **Đề bài:** Cho dictionary product\_prices = {"apple": 1.5, "banana": 0.75, "cherry": 2.0}.
  1. Duyệt qua các khóa (keys) và in ra tên sản phẩm.
  2. Duyệt qua các giá trị (values) và in ra giá tiền của từng sản phẩm.
  3. Duyệt qua cả khóa và giá trị (items) và in ra "Sản phẩm [tên] có giá [giá]".
* **Lời giải:**

Python

product\_prices = {"apple": 1.5, "banana": 0.75, "cherry": 2.0}
print(f"Giá sản phẩm: {product\_prices}")

# 1. Duyệt qua các khóa
print("\nDanh sách sản phẩm:")
for product in product\_prices.keys():
 print(product)

# 2. Duyệt qua các giá trị
print("\nDanh sách giá:")
for price in product\_prices.values():
 print(price)

# 3. Duyệt qua cả khóa và giá trị
print("\nThông tin chi tiết:")
for product, price in product\_prices.items():
 print(f"Sản phẩm {product} có giá ${price}")

#### Bài 3: Đếm tần suất từ

* **Đề bài:** Viết chương trình để đếm tần suất xuất hiện của các từ trong một câu.
  1. Cho chuỗi sentence = "Python is a powerful language and Python is easy to learn".
  2. Tạo một dictionary word\_count để lưu tần suất.
  3. Chuyển câu thành chữ thường và tách thành danh sách các từ.
  4. Duyệt qua danh sách từ và cập nhật tần suất vào dictionary.
  5. In ra dictionary kết quả.
* **Lời giải:**

Python

sentence = "Python is a powerful language and Python is easy to learn"
print(f"Câu ban đầu: {sentence}")

# Chuyển thành chữ thường và tách từ
words = sentence.lower().split()
word\_count = {}

# Đếm tần suất
for word in words:
 if word in word\_count:
 word\_count[word] += 1
 else:
 word\_count[word] = 1

print(f"\nKết quả đếm tần suất từ: {word\_count}")

#### Bài 4: Dictionary comprehension

* **Đề bài:**
  1. Sử dụng **dictionary comprehension** để tạo một dictionary squares chứa bình phương của các số từ 1 đến 5, với key là số và value là bình phương của nó. Kết quả mong đợi: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}.
  2. Cho dictionary original\_dict = {'a': 1, 'b': 2, 'c': 3, 'd': 4}. Sử dụng **dictionary comprehension** để tạo một dictionary mới chỉ chứa các cặp key-value mà value là số chẵn.
* **Lời giải:**

Python

# 1. Tạo dictionary chứa bình phương
squares = {x: x\*\*2 for x in range(1, 6)}
print(f"Dictionary bình phương: {squares}")

# 2. Lọc các cặp có giá trị chẵn
original\_dict = {'a': 1, 'b': 2, 'c': 3, 'd': 4}
even\_values\_dict = {key: value for key, value in original\_dict.items() if value % 2 == 0}
print(f"Dictionary chỉ chứa giá trị chẵn: {even\_values\_dict}")

#### Bài 5: Lồng Dictionary

* **Đề bài:**
  1. Tạo một dictionary employees chứa thông tin của một vài nhân viên. Mỗi key là ID của nhân viên, và value là một dictionary khác chứa thông tin chi tiết (name, position, salary).
  2. Truy cập và in ra tên của nhân viên có ID là "E002".
  3. Cập nhật mức lương của nhân viên "E001" lên 55000.
* **Lời giải:**

Python

employees = {
 "E001": {"name": "Alice", "position": "Developer", "salary": 50000},
 "E002": {"name": "Bob", "position": "Designer", "salary": 48000},
 "E003": {"name": "Charlie", "position": "Manager", "salary": 60000},
}
print(f"Thông tin nhân viên: {employees}")

# 2. Truy cập tên nhân viên E002
print(f"\nTên của nhân viên E002: {employees['E002']['name']}")

# 3. Cập nhật lương của E001
employees["E001"]["salary"] = 55000
print(f"\nThông tin sau khi cập nhật lương E001: {employees}")

### 📝 Bài tập về Set (Tập hợp)

#### Bài 1: Khởi tạo và thao tác cơ bản

* **Đề bài:**
  1. Tạo một set fruits = {"apple", "banana", "cherry"}.
  2. Thêm một phần tử mới vào set: "orange".
  3. Sử dụng phương thức add() để thêm phần tử "apple" một lần nữa và quan sát kết quả.
  4. Xóa phần tử "banana" khỏi set.
  5. In ra set sau khi đã thay đổi.
* **Lời giải:**

Python

# 1. Tạo set
fruits = {"apple", "banana", "cherry"}
print(f"Set ban đầu: {fruits}")

# 2. Thêm một phần tử mới
fruits.add("orange")
print(f"Set sau khi thêm 'orange': {fruits}")

# 3. Thêm phần tử trùng lặp (không có tác dụng)
fruits.add("apple")
print(f"Set sau khi thêm 'apple' lần nữa: {fruits}")

# 4. Xóa phần tử
fruits.remove("banana")
print(f"Set sau khi xóa 'banana': {fruits}")

#### Bài 2: Phép toán tập hợp - Giao (Intersection)

* **Đề bài:** Cho hai set set1 = {1, 2, 3, 4, 5} và set2 = {4, 5, 6, 7, 8}.
  1. Sử dụng phương thức intersection() để tìm các phần tử chung giữa hai set.
  2. Sử dụng toán tử & để làm điều tương tự.
  3. In ra kết quả của phép giao.
* **Lời giải:**

Python

set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
print(f"Set 1: {set1}")
print(f"Set 2: {set2}")

# 1. Phép giao sử dụng phương thức
intersection\_set = set1.intersection(set2)
print(f"Phép giao (dùng method): {intersection\_set}")

# 2. Phép giao sử dụng toán tử
intersection\_set\_operator = set1 & set2
print(f"Phép giao (dùng operator): {intersection\_set\_operator}")

#### Bài 3: Phép toán tập hợp - Hợp (Union)

* **Đề bài:** Sử dụng set1 và set2 từ bài trước.
  1. Sử dụng phương thức union() để tìm tất cả các phần tử có trong cả hai set.
  2. Sử dụng toán tử | để làm điều tương tự.
  3. In ra kết quả của phép hợp.
* **Lời giải:**

Python

set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
print(f"Set 1: {set1}")
print(f"Set 2: {set2}")

# 1. Phép hợp sử dụng phương thức
union\_set = set1.union(set2)
print(f"Phép hợp (dùng method): {union\_set}")

# 2. Phép hợp sử dụng toán tử
union\_set\_operator = set1 | set2
print(f"Phép hợp (dùng operator): {union\_set\_operator}")

#### Bài 4: Phép toán tập hợp - Hiệu (Difference)

* **Đề bài:** Sử dụng set1 và set2 từ bài trước.
  1. Sử dụng phương thức difference() để tìm các phần tử chỉ có trong set1 mà không có trong set2.
  2. Sử dụng toán tử - để làm điều tương tự.
  3. In ra kết quả của phép hiệu.
* **Lời giải:**

Python

set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
print(f"Set 1: {set1}")
print(f"Set 2: {set2}")

# 1. Phép hiệu sử dụng phương thức
difference\_set = set1.difference(set2)
print(f"Các phần tử chỉ có trong Set 1: {difference\_set}")

# 2. Phép hiệu sử dụng toán tử
difference\_set\_operator = set1 - set2
print(f"Các phần tử chỉ có trong Set 1 (dùng operator): {difference\_set\_operator}")

#### Bài 5: Lọc các phần tử trùng lặp

* **Đề bài:**
  1. Cho một danh sách numbers = [1, 2, 2, 3, 4, 4, 4, 5].
  2. Sử dụng set để tạo một danh sách mới chỉ chứa các phần tử **duy nhất**.
  3. In ra danh sách mới đó.
* **Lời giải:**

Python

numbers = [1, 2, 2, 3, 4, 4, 4, 5]
print(f"Danh sách ban đầu: {numbers}")

# 1. Chuyển danh sách thành set để loại bỏ các phần tử trùng lặp
unique\_numbers\_set = set(numbers)

# 2. Chuyển set trở lại thành danh sách
unique\_numbers\_list = list(unique\_numbers\_set)

# 3. In ra danh sách mới
print(f"Danh sách các số duy nhất: {unique\_numbers\_list}")