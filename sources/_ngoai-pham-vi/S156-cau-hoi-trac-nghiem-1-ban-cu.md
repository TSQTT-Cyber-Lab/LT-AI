<!-- source: S156 | 04-DANH-GIA/Ngan-hang-cau-hoi/_Ban-cu/Cau-hoi-trac-nghiem-1_ban-cu.docx -->
# [S156] Cau-hoi-trac-nghiem-1_ban-cu.docx

### Câu hỏi trắc nghiệm về lập trình Python

\*\*1. Trong Python, đâu là cách đúng để khai báo một danh sách (list) có 5 phần tử với giá trị mặc định là 0.0?\*\*

A. `lst = [0.0] \* 5`

B. `lst = (0.0) \* 5`

C. `lst = {0.0} \* 5`

D. `lst = [0.0, 0.0, 0.0, 0.0, 0.0]`

\*\*Đáp án:\*\* A

\*\*Giải thích:\*\*

[cite\\_start]Theo tài liệu, cách khai báo một list có N phần tử với giá trị mặc định là X là `lst = [X] \* N`[cite: 1991, 1992]. Phương án D cũng đúng về mặt kết quả, nhưng A là cách viết ngắn gọn và hiệu quả hơn.

\*\*2. Đoạn code sau sẽ in ra gì?\*\*

```python

x = 10

if x > 5:

print("A")

elif x == 10:

print("B")

else:

print("C")

```

A. A

B. B

C. C

D. A và B

\*\*Đáp án:\*\* A

\*\*Giải thích:\*\*

Biểu thức điều kiện `if` sẽ kiểm tra từ trên xuống dưới. Điều kiện đầu tiên `x > 5` là đúng (`10 > 5` là True) nên chương trình sẽ thực thi khối lệnh bên trong `if` và in ra "A". [cite\\_start]Các khối `elif` và `else` phía sau sẽ bị bỏ qua[cite: 5319].

\*\*3. Kết quả của đoạn code Python sau là gì?\*\*

```python

s = "Hello World"

print(s.find("o"))

print(s.rfind("o"))

```

A. `4` và `7`

B. `4` và `-1`

C. `4` và `4`

D. `0` và `10`

\*\*Đáp án:\*\* A

\*\*Giải thích:\*\*

[cite\\_start]Hàm `s.find("o")` trả về vị trí đầu tiên của ký tự "o" trong chuỗi, là 4 (chỉ số bắt đầu từ 0)[cite: 1277, 3066, 3069]. [cite\\_start]Hàm `s.rfind("o")` trả về vị trí cuối cùng của ký tự "o" trong chuỗi, là 7[cite: 3066, 3071].

\*\*4. Để khai báo một biến toàn cục (global variable) trong một hàm và thay đổi giá trị của nó, ta cần sử dụng từ khóa nào?\*\*

A. `global`

B. `var`

C. `public`

D. Không cần từ khóa nào cả.

\*\*Đáp án:\*\* A

\*\*Giải thích:\*\*

Theo tài liệu, để thay đổi giá trị của một biến toàn cục từ bên trong một hàm, bạn cần sử dụng từ khóa `global`. [cite\\_start]Nếu không, Python sẽ coi đó là một biến cục bộ mới[cite: 1364].

\*\*5. Trong Python, để đọc nội dung của một tệp tin văn bản, ta thường sử dụng phương thức nào của đối tượng file?\*\*

A. `fobj.read()`

B. `fobj.open()`

C. `fobj.close()`

D. `fobj.write()`

\*\*Đáp án:\*\* A

\*\*Giải thích:\*\*

[cite\\_start]Để đọc toàn bộ nội dung của một tệp tin văn bản, ta sử dụng phương thức `read()`[cite: 1511, 1513]. [cite\\_start]Phương thức `open()` dùng để mở tệp [cite: 1486][cite\\_start], `close()` để đóng tệp [cite: 1497][cite\\_start], và `write()` để ghi nội dung vào tệp[cite: 1551].

\*\*6. Giá trị của biểu thức `10 // 3` là bao nhiêu?\*\*

A. `3.3333333333333335`

B. `3`

C. `1`

D. `10`

\*\*Đáp án:\*\* B

\*\*Giải thích:\*\*

[cite\\_start]Toán tử `//` là phép chia lấy phần nguyên (floor division) trong Python[cite: 351, 5791]. Kết quả của `10` chia cho `3` lấy phần nguyên là `3`.

\*\*7. Vòng lặp `for` sau sẽ in ra những số nào?\*\*

```python

for n in range(1, 10, 2):

print(n, end=' ')

```

A. `1 2 3 4 5 6 7 8 9`

B. `1 3 5 7 9`

C. `1 2`

D. `10 8 6 4 2`

\*\*Đáp án:\*\* B

\*\*Giải thích:\*\*

[cite\\_start]Hàm `range(begin, end, step)` tạo ra một chuỗi số bắt đầu từ `begin`, kết thúc trước `end`, và mỗi bước nhảy là `step`[cite: 5461, 5465]. Trong trường hợp này, nó sẽ tạo ra các số `1`, `3`, `5`, `7`, `9`.

\*\*8. Điều gì sẽ xảy ra khi thực thi đoạn code sau?\*\*

```python

my\_tuple = (1, 2, 3)

del my\_tuple[0]

```

A. Chương trình sẽ xóa phần tử đầu tiên của tuple.

B. Chương trình sẽ in ra `(2, 3)`.

C. Chương trình sẽ báo lỗi `TypeError` vì tuple là bất biến.

D. Chương trình sẽ báo lỗi `IndexError`.

\*\*Đáp án:\*\* C

\*\*Giải thích:\*\*

[cite\\_start]Tuple là một cấu trúc dữ liệu bất biến (immutable), có nghĩa là bạn không thể thêm, xóa, hoặc sửa đổi các phần tử của nó sau khi đã tạo[cite: 962]. Do đó, lệnh `del my\_tuple[0]` sẽ gây ra lỗi `TypeError`.

\*\*9. Giả sử bạn có một danh sách `a = ['Fedora', 'is', 'cool']`. Bạn muốn kiểm tra xem chuỗi 'Linux' có tồn tại trong danh sách này hay không. Câu lệnh nào sau đây là đúng?\*\*

A. `'Linux' in a`

B. `'Linux' is in a`

C. `a.contains('Linux')`

D. `a.find('Linux')`

\*\*Đáp án:\*\* A

\*\*Giải thích:\*\*

[cite\\_start]Trong Python, để kiểm tra sự tồn tại của một phần tử trong một danh sách, ta sử dụng toán tử `in`[cite: 736, 740]. Câu lệnh `'Linux' in a` sẽ trả về `False` trong trường hợp này.

\*\*10. Biểu thức nào dùng để tính tổng các số từ 1 đến 10 theo công thức $1/x + 1/(x+1) + ... + 1/n$ trong Python?\*\*

A. `sum = 0.0; for i in range(1, 11): sum += 1.0/i`

B. `sum = 0; for i in range(1, 11): sum = sum + (1/i)`

C. `sum = 0.0; for i in range(10): sum += 1.0/(i+1)`

D. Cả A và C đều đúng.

\*\*Đáp án:\*\* D

\*\*Giải thích:\*\*

[cite\\_start]Theo tài liệu, để tính tổng `1/x+1/(x+1)+1/(x+2)+...+1/n` với `x=1` và `n=10`, cả hai đoạn code A và C đều thực hiện đúng logic đó[cite: 438, 439, 440]. A sử dụng `range(1, 11)` và cộng `1.0/i`, trong khi C sử dụng `range(10)` và cộng `1.0/(i+1)`. Cả hai đều lặp qua các giá trị từ 1 đến 10 và thực hiện phép cộng tương ứng.