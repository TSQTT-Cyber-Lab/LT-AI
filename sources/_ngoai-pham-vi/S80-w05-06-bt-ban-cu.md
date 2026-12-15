<!-- source: S80 | 03-BAI-TAP/_Ban-cu/W05-06_BT_ban-cu.docx -->
# [S80] W05-06_BT_ban-cu.docx

**bài tập thực hành lập trình Python với thư viện Pandas**

### Bài tập 1: Đọc và khám phá dữ liệu cơ bản

**Mô tả:** Đọc tệp CSV có tên 'titanic.csv' vào một DataFrame. Sau đó, hiển thị 10 hàng đầu tiên và tóm tắt thông tin về DataFrame (số lượng giá trị không rỗng, kiểu dữ liệu, sử dụng bộ nhớ).

**Yêu cầu:**

1. Sử dụng thư viện Pandas để đọc tệp 'titanic.csv'.
2. In ra 10 hàng đầu tiên của DataFrame.
3. In ra tóm tắt thông tin của DataFrame.

**Lời giải chi tiết:**

Python

import pandas as pd

# Giả định có tệp 'titanic.csv' trong cùng thư mục
# Nếu không có, bạn có thể tạo một DataFrame mẫu để thực hành
# data = {'Name': ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J'], 'Age': [22, 38, 26, 35, 35, 29, 54, 2, 27, 14], 'Sex': ['male', 'female', 'female', 'female', 'male', 'male', 'male', 'male', 'female', 'female']}
# df\_titanic = pd.DataFrame(data)
# df\_titanic.to\_csv('titanic.csv', index=False)
# Đọc tệp CSV
df\_titanic = pd.read\_csv('titanic.csv')

# In ra 10 hàng đầu tiên
print("10 hàng đầu tiên của DataFrame:")
print(df\_titanic.head(10)) [cite: 7]

# In ra tóm tắt thông tin của DataFrame
print("\nTóm tắt thông tin của DataFrame:")
df\_titanic.info() [cite: 7]

### Bài tập 2: Truy cập và tính toán trên cột dữ liệu

**Mô tả:** Từ DataFrame df\_titanic ở trên, trích xuất cột 'Age' và tính tuổi trung bình của tất cả hành khách.

**Yêu cầu:**

1. Trích xuất cột 'Age' thành một Series riêng biệt.
2. Tính giá trị trung bình của Series đó.

**Lời giải chi tiết:**

Python

# Giả định df\_titanic đã được tạo từ Bài tập 1
# df\_titanic đã chứa dữ liệu từ tệp 'titanic.csv'

# Trích xuất cột 'Age'
age\_column = df\_titanic['Age'] [cite: 3]

# Tính tuổi trung bình
average\_age = age\_column.mean()

# In kết quả
print(f"Tuổi trung bình của hành khách là: {average\_age:.2f}")

### Bài tập 3: Lọc dữ liệu bằng loc (truy cập bằng nhãn)

**Mô tả:** Sử dụng phương thức loc để chọn tất cả các hàng có chỉ số từ 0 đến 5 và chỉ hiển thị các cột 'Name' và 'Sex'3.

**Yêu cầu:**

1. Sử dụng
   loc với cú pháp slicing để chọn hàng4.
2. Sử dụng loc để chọn một danh sách các cột cụ thể.

**Lời giải chi tiết:**

Python

# Giả định df\_titanic đã được tạo từ Bài tập 1

# Sử dụng loc để chọn hàng 0 đến 5 và các cột 'Name', 'Sex'
# Lưu ý: Với loc, chỉ số kết thúc (ở đây là 5) được bao gồm trong kết quả
subset\_df = df\_titanic.loc[0:5, ['Name', 'Sex']] [cite: 5]

# In DataFrame con đã lọc
print("DataFrame con từ hàng 0-5 và cột 'Name', 'Sex':")
print(subset\_df)

### Bài tập 4: Lọc dữ liệu bằng iloc (truy cập bằng vị trí số nguyên)

**Mô tả:** Sử dụng phương thức iloc để chọn 5 hàng đầu tiên và 3 cột đầu tiên của DataFrame df\_titanic5.

**Yêu cầu:**

1. Sử dụng
   iloc với cú pháp slicing để chọn hàng và cột6.
2. In DataFrame kết quả.

**Lời giải chi tiết:**

Python

# Giả định df\_titanic đã được tạo từ Bài tập 1

# Sử dụng iloc để chọn 5 hàng đầu tiên và 3 cột đầu tiên
# Lưu ý: Với iloc, chỉ số kết thúc (ở đây là 5 và 3) không được bao gồm
subset\_iloc\_df = df\_titanic.iloc[:5, :3] [cite: 5]

# In DataFrame con đã lọc
print("DataFrame con từ 5 hàng đầu tiên và 3 cột đầu tiên:")
print(subset\_iloc\_df)

### Bài tập 5: Lọc dữ liệu theo điều kiện (Boolean Indexing)

**Mô tả:** Lọc DataFrame df\_titanic để tìm tất cả hành khách là nữ (giá trị cột 'Sex' là 'female') và hiển thị 5 hàng đầu tiên của kết quả7777.

**Yêu cầu:**

1. Tạo một biểu thức Boolean để lọc các hàng.
2. Sử dụng biểu thức đó để lọc DataFrame.
3. Hiển thị 5 hàng đầu tiên của DataFrame đã lọc.

**Lời giải chi tiết:**

Python

# Giả định df\_titanic đã được tạo từ Bài tập 1

# Tạo một Series Boolean, trả về True cho những hàng có 'Sex' là 'female'
female\_mask = df\_titanic['Sex'] == 'female' [cite: 6]

# Lọc DataFrame bằng cách sử dụng Series Boolean này
female\_passengers = df\_titanic[female\_mask] [cite: 6]

# In 5 hàng đầu tiên của kết quả
print("5 hành khách nữ đầu tiên:")
print(female\_passengers.head())

### Bài tập 6: Lọc dữ liệu với nhiều điều kiện

**Mô tả:** Lọc DataFrame df\_titanic để tìm tất cả hành khách là nam (Sex='male') và trên 30 tuổi (Age > 30)8888.

**Yêu cầu:**

1. Sử dụng toán tử & (AND) để kết hợp hai điều kiện Boolean.
2. Lọc DataFrame và in kết quả.

**Lời giải chi tiết:**

Python

# Giả định df\_titanic đã được tạo từ Bài tập 1

# Lọc các hàng mà 'Sex' là 'male' và 'Age' lớn hơn 30
# Đặt mỗi điều kiện trong ngoặc đơn
male\_over\_30 = df\_titanic[(df\_titanic['Sex'] == 'male') & (df\_titanic['Age'] > 30)] [cite: 6, 11]

# In kết quả
print("Các hành khách nam trên 30 tuổi:")
print(male\_over\_30)

### Bài tập 7: Phân tích thống kê mô tả

**Mô tả:** Sử dụng phương thức describe() để tạo một bản tóm tắt thống kê mô tả cho các cột số trong DataFrame df\_titanic999.

**Yêu cầu:**

1. Gọi phương thức describe() trên DataFrame.
2. In kết quả ra màn hình.

**Lời giải chi tiết:**

Python

# Giả định df\_titanic đã được tạo từ Bài tập 1

# Tạo bản tóm tắt thống kê mô tả
descriptive\_stats = df\_titanic.describe() [cite: 7]

# In kết quả
print("Tóm tắt thống kê mô tả của các cột số:")
print(descriptive\_stats)

### Bài tập 8: Thêm một cột dữ liệu mới

**Mô tả:** Dựa vào DataFrame df\_titanic, hãy tạo một cột mới có tên 'Is\_Adult' với giá trị là True nếu tuổi của hành khách lớn hơn hoặc bằng 18, ngược lại là False.

**Yêu cầu:**

1. Sử dụng Boolean Indexing để tạo một Series các giá trị True/False.
2. Gán Series đó vào một cột mới trong DataFrame.

**Lời giải chi tiết:**

Python

# Giả định df\_titanic đã được tạo từ Bài tập 1

# Tạo cột 'Is\_Adult' dựa trên điều kiện tuổi
df\_titanic['Is\_Adult'] = df\_titanic['Age'] >= 18

# In 5 hàng đầu tiên để kiểm tra cột mới
print("DataFrame với cột 'Is\_Adult' mới:")
print(df\_titanic.head())

### Bài tập 9: Kết hợp lọc và tính toán

**Mô tả:** Tìm tất cả hành khách là trẻ em (tuổi dưới 18). Sau đó, tính và in ra số lượng trẻ em trên tàu.

**Yêu cầu:**

1. Lọc DataFrame để lấy tất cả các hàng của trẻ em.
2. Sử dụng thuộc tính .shape hoặc hàm len() để đếm số hàng.

**Lời giải chi tiết:**

Python

# Giả định df\_titanic đã được tạo từ Bài tập 1

# Lọc các hàng của trẻ em
children = df\_titanic[df\_titanic['Age'] < 18]

# Đếm số lượng trẻ em bằng cách lấy số hàng của DataFrame đã lọc
number\_of\_children = len(children)

# In kết quả
print(f"Tổng số trẻ em trên tàu là: {number\_of\_children}")

### Bài tập 10: Tóm tắt thông tin cho một nhóm dữ liệu cụ thể

**Mô tả:** Lọc ra tất cả các hành khách sống sót (cột 'Survived' có giá trị là 1). Sau đó, sử dụng phương thức

describe() để xem tóm tắt thống kê mô tả về tuổi của nhóm hành khách này10.

**Yêu cầu:**

1. Lọc DataFrame để lấy tất cả hành khách sống sót.
2. Trích xuất cột 'Age' từ DataFrame đã lọc.
3. Sử dụng phương thức describe() trên cột 'Age' đó.

**Lời giải chi tiết:**

Python

# Giả định df\_titanic đã được tạo từ Bài tập 1

# Lọc ra các hành khách sống sót
survivors = df\_titanic[df\_titanic['Survived'] == 1] [cite: 6]

# Trích xuất cột 'Age' của nhóm này và tính toán thống kê mô tả
age\_of\_survivors\_stats = survivors['Age'].describe() [cite: 7]

# In kết quả
print("Thống kê mô tả về tuổi của các hành khách sống sót:")
print(age\_of\_survivors\_stats)