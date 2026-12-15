<!-- source: S53 | 01-BAI-GIANG/Slides-PDF/W03_Cau-lenh-dieu-khien-va-vong-lap.pdf -->
# [S53] W03_Cau-lenh-dieu-khien-va-vong-lap.pdf

TKRHƯOỜAN CGÔ NĐGẠ IN HGỌHCỆ T THHÁÔI NBGÌN THIN D ƯVÀƠ NBÁGN DẪN
TRƯỜNG ĐẠI HỌC THÁI BÌNH DƯƠNG
KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN
PYTHON LẬP TRÌNH AI:
CÂU LỆNH ĐIỀU KHIỂN &
VÒNG LẶP
TS. Phan Thanh Sơn, 0989.937.737, son.pt@tbd.edu.vn
Khánh Hoà, tháng 9 năm 2025
Khánh Hoà, tháng 9 năm 2025

Nội dung
Câu lệnh điều khiển & vòng lặp trong AI
Ứng dụng câu lệnh điều khiển & vòng lặp
Vòng lặp
Câu lệnh điều khiển
2

01
CÂU LỆNH ĐIỀU KHIỂN
3

Biểu thức Boolean
Khái niệm
Biểu thức Boolean là nền tảng của lập trình AI. Giá trị True/False giúp
01
điều khiển luồng chương trình. Ví dụ: `x > y` trả về True nếu x lớn
hơn y.
Toán tử so sánh
02 Các toán tử so sánh như `==`, `!=`, `<`, `>`, `<=`, `>=` giúp kiểm
tra điều kiện. Ví dụ: `a == b` trả về False nếu a không bằng b.
Ví dụ minh họa
Ví dụ: `a = 10; b = 20; print(a < b)` trả về True. Biểu
03
thức Boolean là cơ sở để sử dụng lệnh if, else trong AI.
4

Câu lệnh if
Câu lệnh if chỉ thực thi khối lệnh khi điều
kiện là True. Ví dụ: `if score >= 8.0:
print("Giỏi")` giúp phân loại dữ liệu trong AI.
Câu lệnh if...Else
Câu lệnh if, if...else giúp thực thi lệnh khác khi điều kiện
không đúng. Ví dụ: `if dtb >= 5.0: print("Đậu")
if...Else,
else: print("Rớt")` phân loại kết quả.
if...Elif...Else
Câu lệnh if...Elif...Else
if...elif...else dùng cho nhiều điều kiện. Ví dụ: `if
dtb >= 9: print("Giỏi") elif dtb >= 7: print("Khá")
else: print("Trung bình")` giúp phân tích dữ liệu
phức tạp.
5

Biểu thức pass
| Khái niệm |           |       |        |      | Ví dụ        |          |      |         |
| --------- | --------- | ----- | ------ | ---- | ------------ | -------- | ---- | ------- |
| pass      | là  lệnh  |       | rỗng,  |      | Ví  dụ:      | `if      | age  | >  18:  |
| dùng      | để  giữ   | chỗ.  |        | Ví   | pass         |          |      | else:   |
|           |           |       |        |      | print("Chưa  |          |      | đủ      |
| dụ:       | `if  age  |       | >      | 18:  |              |          |      |         |
| pass`     | giúp      | bạn   |        | đặt  | tuổi")`      | giúp     | bạn  | tạm     |
|           |           |       |        |      | thời         | bỏ  qua  |      | logic   |
logic sau.
trong AI.
6

02
VÒNG LẶP
7

Vòng lặp while
Khái niệm
while lặp lại khi điều kiện đúng. Ví
dụ: `while i <= n: s += i; i += 1` tính
tổng từ 1 đến N.
Ví dụ minh họa
Ví dụ: `while True: s = input("Nhập
'k' để thoát"); if s == 'k': break` giúp
thoát vòng lặp vô tận.
8

Vòng lặp for
02
01
03
Hàm range()
range(stop), range(start,
Khái niệm Ví dụ minh họa
|      |        |        |             |     | stop),  | range(start,  | stop,    |                               |     |     |
| ---- | ------ | ------ | ----------- | --- | ------- | ------------- | -------- | ----------------------------- | --- | --- |
| for  | duyệt  | qua    | iterable.   | Ví  |         |               |          | Ví dụ: `numbers = [1, 5, 2,   |     |     |
|      |        |        |             |     | step)   | tạo  chuỗi    | số.  Ví  |                               |     |     |
| dụ:  | `for   | i  in  | range(10):  |     |         |               |          | 8, 3]; total = 0; for num in  |     |     |
dụ: `for i in range(1, 10,
| print(i)` in các số từ 0 đến 9. |     |     |     |     |     |     |     | numbers:  | total  | +=  num`  |
| ------------------------------- | --- | --- | --- | --- | --- | --- | --- | --------- | ------ | --------- |
2): print(i)` in số lẻ.
tính tổng danh sách.
9

03
ỨNG DỤNG CÂU LỆNH
ĐIỀU KHIỂN & VÒNG LẶP
10

Câu lệnh break, continue, vòng lặp lồng nhau
break và continue
break thoát vòng lặp, continue bỏ qua lần lặp. Ví dụ: `for i in range(1, 10): if
i % 2 == 0: continue; if i == 7: break; print(i)` in số lẻ đến 7.
Vòng lặp lồng nhau for/else và while/else
Ví dụ: `for i in range(n): for j in for/else chạy khi vòng lặp kết thúc tự
range(i + 1): print("*", end=" ");
nhiên. Ví dụ: `for i in range(2, 10): if 10 %
print()` vẽ tam giác vuông.
i == 0: break; else: print("10 là số nguyên
tố")` kiểm tra số nguyên tố.
11

Bài tập thực hành
Tính toán lợi nhuận
Đề bài: Tính tổng lợi nhuận từ danh sách sản
Phân loại email spam
|     |     |     |     |     |     |     |     | phẩm.  |     | Ví  dụ:  | `products  |     | =   | {"A":  | {"price":  |     | 100,  |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | --- | -------- | ---------- | --- | --- | ------ | ---------- | --- | ----- | --- |
"cost": 50}, "B": {"price": 150, "cost": 70}}; sales
| Đề       | bài:     | Duyệt  |          | danh         |          | sách    |     |                                |              |             |       |                      |              |         |     |                 |     |     |
| -------- | -------- | ------ | -------- | ------------ | -------- | ------- | --- | ------------------------------ | ------------ | ----------- | ----- | -------------------- | ------------ | ------- | --- | --------------- | --- | --- |
|          |          |        |          |              |          |         |     | =  [{"product":                |              |             | "A",  | "quantity":          |              | 10},    |     | {"product":     |     |     |
| email,   | in       | email  |          | spam         |          | chứa    |     |                                |              |             |       |                      |              |         |     |                 |     |     |
|          |          |        |          |              |          |         |     | "B",                           | "quantity":  |             | 5}];  | total_profit         |              | =       | 0;  | for  sale       |     | in  |
| "sale"   | hoặc     |        | "free    |              | offer".  |         | Ví  |                                |              |             |       |                      |              |         |     |                 |     |     |
|          |          |        |          |              |          |         |     | sales:                         |              | product_id  |       | =  sale["product"];  |              |         |     | quantity        |     | =   |
| dụ:      | `emails  |        | =        | ["exclusive  |          |         |     |                                |              |             |       |                      |              |         |     |                 |     |     |
|          |          |        |          |              |          |         |     | sale["quantity"];              |              |             |       |                      | unit_profit  |         |     |                 |     | =   |
| sale!",  | "free    |        | offer    |              | for      | you"];  |     |                                |              |             |       |                      |              |         |     |                 |     |     |
|          |          |        |          |              |          |         |     | products[product_id]["price"]  |              |             |       |                      |              |         |     |                 |     | -   |
| for      | email    | in     | emails:  |              | if       | "sale"  |     |                                |              |             |       |                      |              |         |     |                 |     |     |
|          |          |        |          |              |          |         |     | products[product_id]["cost"];  |              |             |       |                      |              | profit  |     | =  unit_profit  |     |     |
| in       | email    | or     | "free    |              | offer"   |         | in  |                                |              |             |       |                      |              |         |     |                 |     |     |
* quantity; total_profit += profit; print(profit)`.
email: print(email)`.

04
CÂU LỆNH ĐIỀU KHIỂN &
VÒNG LẶP TRONG AI
13

Ứng dụng trong AI
| Phân tích  | if, else, vòng lặp giúp phân tích   |     |     |     |     |
| ---------- | ----------------------------------- | --- | --- | --- | --- |
| dữ liệu    | dữ liệu trong AI. Ví dụ: phân loại  |     |     |     |     |
hình ảnh, lọc dữ liệu nhiễu.
| Huấn luyện  | Vòng  | lặp    | while,  | for  giúp  | lặp  lại   |
| ----------- | ----- | ------ | ------- | ---------- | ---------- |
| mô hình     | quá   | trình  | huấn    | luyện      | mô  hình.  |
Ví dụ: lặp qua các epoch để tối
ưu mô hình.
14

Bài tập minh hoạ
Kiểm tra số nguyên tố
Đề bài: Viết hàm kiểm tra số nguyên tố. Ví dụ: `def is_prime(n): if n <=
01
1: return False; for i in range(2, int(n**0.5) + 1): if n % i == 0: return
False; return True`.
Lọc sinh viên điểm cao
Đề bài: Lọc sinh viên có điểm trung bình > 8.0. Ví dụ: `students =
02
[{"name": "A", "score": 8.5}, {"name": "B", "score": 7.5}]; for student in
students: if student["score"] > 8.0: print(student["name"])`.
Game đoán số
Đề bài: Viết chương trình game đoán số. Ví dụ: `import random;
number = random.randint(1, 100); guess = None; while guess !=
03
number: guess = int(input("Guess a number: ")); if guess > number:
print("Too high") elif guess < number: print("Too low") else:
print("Correct!")`. 15

THANKS