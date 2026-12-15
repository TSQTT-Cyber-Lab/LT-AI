<!-- source: S54 | 01-BAI-GIANG/Slides-PDF/W05_Cau-truc-du-lieu-co-ban.pdf -->
# [S54] W05_Cau-truc-du-lieu-co-ban.pdf

TKRHƯOỜAN CGÔ NĐGẠ IN HGỌHCỆ T THHÁÔI NBGÌN THIN D ƯVÀƠ NBÁGN DẪN
TRƯỜNG ĐẠI HỌC THÁI BÌNH DƯƠNG
KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN
CÁC KIỂU DỮ LIỆU CHUẨN
TRONG PYTHON
TS. Phan Thanh Sơn, 0989.937.737, son.pt@tbd.edu.vn
Khánh Hoà, tháng 9 năm 2025
Khánh Hoà, tháng 9 năm 2025

Nội dung
Cấu trúc dữ liệu dạng tập hợp
Cấu trúc dữ liệu tuần tự
Giới thiệu
Bài tập thực hành
Tổng kết và bài tập về nhà
2

01
GIỚI THIỆU
3

Hiểu cơ chế 4 cấu trúc dữ liệu
Hiểu rõ cơ chế hoạt động và phân biệt được 4 cấu
trúc dữ liệu cốt lõi: List, Tuple, Dictionary, và Set.
Thành thạo các thao tác cơ bản
Mục tiêu bài học
Thành thạo các thao tác cơ bản của List, Tuple,
Dictionary, và Set. Áp dụng kiến thức vào giải
quyết các bài toán thực tế đơn giản.
Áp dụng kiến thức vào bài toán thực tế
Áp dụng kiến thức vào giải quyết các bài toán
thực tế đơn giản như quản lý danh sách và đếm
tần suất.
4

Nội dung buổi học
02
01
03
Phần 2: Cấu trúc dữ
Phần 1: Cấu trúc dữ liệu
liệu dạng tập hợp
tuần tự
Phần 3: Bài tập thực
hành tại lớp
|         |       |          |       | ➢ Giới  | thiệu  | Dictionary  |     |     |     |     |     |
| ------- | ----- | -------- | ----- | ------- | ------ | ----------- | --- | --- | --- | --- | --- |
| ➢ Tổng  | quan  | về  Cấu  | trúc  |         |        |             |     |     |     |     |     |
và Set.
| dữ liệu.                     |     |     |     |         |       |      |       | Thực    | hành  | xây          | dựng  |
| ---------------------------- | --- | --- | --- | ------- | ----- | ---- | ----- | ------- | ----- | ------------ | ----- |
|                              |     |     |     | ➢ Thực  | hành  | các  | phép  |         |       |              |       |
| ➢ Giới thiệu List và Tuple.  |     |     |     |         |       |      |       | chương  |       | trình  quản  | lý    |
toán trên Set.
| ➢ So sánh List và Tuple. |     |     |     |     |     |     |     | sinh  | viên  | và  đếm  | tần  |
| ------------------------ | --- | --- | --- | --- | --- | --- | --- | ----- | ----- | -------- | ---- |
suất từ trong văn bản.
5

Ôn lại kiến thức cũ
Các khái niệm cơ bản
Ôn lại các khái niệm cơ bản: biến, kiểu dữ liệu
(int, float, string, bool).
https://tek4.vn/khoa-hoc/lap-trinh-python-can-
ban/bien-va-gan-gia-tri-cho-bien-trong-python
Toán tử và cấu trúc điều khiển
Ôn lại toán tử số học, so sánh, logic. Nhập/Xuất
dữ liệu: Hàm input() và print(). Cấu trúc điều
khiển: if, elif, else. Vòng lặp: for, while.
6

02
CẤU TRÚC DỮ LIỆU
TUẦN TỰ
7

Giới thiệu về Cấu trúc dữ liệu
Quan trọng của
Cấu trúc dữ liệu
|     |     |     |     |     | Lựa  | chọn  | đúng  | CTDL  |
| --- | --- | --- | --- | --- | ---- | ----- | ----- | ----- |
Định nghĩa
|     |     |     |     |     | giúp  | chương  | trình  | chạy  |
| --- | --- | --- | --- | --- | ----- | ------- | ------ | ----- |
Cấu trúc dữ liệu
|       |       |       |       |           | nhanh  | hơn,    | tốn  | ít  bộ  nhớ  |
| ----- | ----- | ----- | ----- | --------- | ------ | ------- | ---- | ------------ |
| Cấu   | trúc  | dữ    | liệu  | là  một   |        |         |      |              |
|       |       |       |       |           | hơn    | và  dễ  | bảo  | trì  hơn.    |
| cách  | tổ    | chức  | và    | lưu  trữ  |        |         |      |              |
Hôm nay chúng ta sẽ học
dữ liệu trong máy tính để
|     |     |     |     |     | 4  loại  | cốt  | lõi:  List,  | Tuple,  |
| --- | --- | --- | --- | --- | -------- | ---- | ------------ | ------- |
có thể truy cập và sửa đổi
Dictionary, và Set.
| một  | cách  |     | hiệu  | quả.  |     |     |     |     |
| ---- | ----- | --- | ----- | ----- | --- | --- | --- | --- |
Python cung cấp sẵn một
số CTDL rất mạnh mẽ và
dễ sử dụng.
8

List (Danh sách)
Khái niệm và Khởi tạo List
List là một tập hợp các đối tượng có thứ tự và có thể thay đổi (mutable). List có
thể chứa nhiều kiểu dữ liệu khác nhau. Khởi tạo List bằng dấu ngoặc vuông [].
| Truy cập và Cắt List |     |     |     |     |     | Các phương thức của List |     |     |
| -------------------- | --- | --- | --- | --- | --- | ------------------------ | --- | --- |
Truy  cập  phần  tử  List  bằng  chỉ  số  List  là  đối  tượng,  có  các  phương
thức như append, remove, pop, sort,
| (index)  | bắt  | đầu  | từ  | 0.  Cắt  | List  |     |     |     |
| -------- | ---- | ---- | --- | -------- | ----- | --- | --- | --- |
reverse.
| (Slicing)  | để  | lấy  ra  | một  | List  con  | từ  |          |               |               |
| ---------- | --- | -------- | ---- | ---------- | --- | -------- | ------------- | ------------- |
|            |     |          |      |            |     | Ví  dụ:  | n.append(6),  | n.remove(1),  |
List gốc.
last_item = n.pop().
9

Ví dụ về List
https://tek4.vn/khoa-hoc/lap-trinh-python-can-ban/kieu-du-lieu-list-trong-python
Ví dụ:
list1 = ['java', 'python', 1997, 2000];
list2 = [1, 2, 3, 4, 5 ];
list3 = ["a", "b", "c", "d"];
Truy cập các phần tử của List trong Python
Để truy cập các phần tử trong List, sử dụng cú pháp sau:
list1 = ['java', 'python', 'php', 'c++']
print(list1[1])
Kết quả:
python
10

Ví dụ về List
https://viettuts.vn/python-list
Để thay đổi giá trị của một item được chỉ định, ta dùng chỉ số và toán tử gán =, ví dụ:
| fruits    | = ["apple",  | "banana", | "guava"] |
| --------- | ------------ | --------- | -------- |
| fruits[1] | = "*orange*" |           |          |
print(fruits)
| Kết       | quả:        |          |     |
| --------- | ----------- | -------- | --- |
| ['apple', | '*orange*', | 'guava’] |     |
Ta có thể duyệt các phần tử của một list bằng cách sử dụng vòng lặp for . Ví dụ:
| fruits | = ["apple", | "banana", | "guava"] |
| ------ | ----------- | --------- | -------- |
| for x  | in fruits:  |           |          |
print(x)
| Kết | quả: |     |     |
| --- | ---- | --- | --- |
apple
banana
guava
11

Hàm Python List
Hàm len(list)
Hàm max(list)
Hàm min(list)
Hàm list(seq)
Hàm list.append(obj)
Hàm list.count(obj)
Hàm list.extend(seq)
Hàm list.index(obj)
Hàm list.insert(index, obj)
Hàm list.pop(obj=list[-1])
Hàm list.remove(obj)
Hàm list.reverse()
Hàm list.sort([func])
12

Tuple
|     | Khái niệm và  |     |     |     | So sánh List và  |     |     |     |
| --- | ------------- | --- | --- | --- | ---------------- | --- | --- | --- |
Tuple
sử dụng Tuple
| Tuple  | tương    | tự  như   | List,  | List    | là  | mutable,  | có  nhiều  |     |
| ------ | -------- | --------- | ------ | ------- | --- | --------- | ---------- | --- |
| nhưng  | là  một  | tập  hợp  | các    | phương  |     | thức.     | Tuple      | là  |
phần  tử  không  thể  thay  đổi  immutable,  ít  phương  thức
| (immutable). Tuple được bao  |     |     |     | hơn.  | Tuple  | nhanh  | hơn  | List  |
| ---------------------------- | --- | --- | --- | ----- | ------ | ------ | ---- | ----- |
quanh bởi dấu ngoặc tròn ().
|                             |     |     |     | một                           | chút.  | List  dùng  | khi  | cần  |
| --------------------------- | --- | --- | --- | ----------------------------- | ------ | ----------- | ---- | ---- |
| Tuple có thể được dùng làm  |     |     |     | thay đổi, Tuple dùng khi cần  |        |             |      |      |
| key cho Dictionary.         |     |     |     | dữ liệu không đổi.            |        |             |      |      |
13

Ví dụ về Tuple
https://tek4.vn/khoa-hoc/lap-trinh-python-can-ban/kieu-du-lieu-tuple-trong-python
Ví dụ: Các tuple cũng có thể được lồng vào nhau
tupl1 = ("apple", "banana", "guava")
tupl2 = ("kiwi", "cherry")
fruits = (tupl1, tupl2)
print (fruits)
Kết quả:
(('apple', 'banana', 'guava'), ('kiwi', 'cherry’))
Truy cập các giá trị của tuple sử dụng chỉ mục, bên trong dấu ngoặc vuông. Ví dụ:
fruits = ("apple", "banana", "guava", "kiwi", "cherry")
print (fruits[1])
Kết quả:
banana 14

Ví dụ về Tuple
Khi một tuple được tạo, ta không thể thay đổi giá trị của nó. Tuple là không thể
thay đổi hoặc bất biến. Để chuyển đổi tuple thành một list, thay đổi list và chuyển
đổi lại thành tuple.
Ví dụ:
x = ("apple", "banana", "cherry")
y = list(x)
y[1] = "kiwi"
x = tuple(y)
print(x)
Kết quả:
('apple', 'kiwi', 'cherry')
15

Các phương thức xử lý Tuple trong Python
Bảng dưới liệt kê các hàm đã được xây dựng sẵn để thao tác với Tuple trong
Python:
| STT |                | Hàm  |        |        |           | Miêu tả |     |
| --- | -------------- | ---- | ------ | ------ | --------- | ------- | --- |
| 1   | Hàm len(tuple) |      | Trả về | độ dài | của tuple |         |     |
2 Hàm max(tuple) Trả về item có giá trị lớn nhất từ một tuple đã cho
3 Hàm min(tuple) Trả về item có giá trị nhỏ nhất từ một tuple đã cho
| 4   | Hàm tuple(seq) |     | Chuyển | đổi | một dãy | thành | tuple |
| --- | -------------- | --- | ------ | --- | ------- | ----- | ----- |
16

03
CẤU TRÚC DỮ LIỆU
DẠNG TẬP HỢP
17

Dictionary
| Khái niệm và  | Dictionary  |     | là  một  | tập  | hợp  | không  | có  thứ  |
| ------------- | ----------- | --- | -------- | ---- | ---- | ------ | -------- |
tự, có thể thay đổi, lưu trữ dữ liệu dưới
(Từ điển)
khởi tạo
|     | dạng  | các  | cặp  | key:  | value.  | Key  | trong  |
| --- | ----- | ---- | ---- | ----- | ------- | ---- | ------ |
Dictionary
Dictionary phải là duy nhất và bất biến.
| Các thao tác  | Truy  | cập   | giá  | trị  Dictionary  |      | bằng       | key.  |
| ------------- | ----- | ----- | ---- | ---------------- | ---- | ---------- | ----- |
|               | Thêm  | hoặc  | cập  | nhật             | giá  | trị  bằng  | gán.  |
cơ bản với
Xóa phần tử bằng del. Duyệt Dictionary
Dictionary
bằng vòng lặp.
18

Ví dụ về Dictionary
https://tek4.vn/khoa-hoc/lap-trinh-python-can-ban/kieu-tu-dien-dictionary-trong-python
Truy cập các item của Dictionary bằng cách sử dụng khóa của nó, bên trong dấu
| ngoặc    | vuông, | ví dụ:   |         |
| -------- | ------ | -------- | ------- |
| dictCar  | =      | {        |         |
| "brand": |        | "Honda", |         |
| "model": |        | "Honda   | Civic", |
| "year":  |        | 1972     |         |
}
print(dictCar["model"])
| Kết quả: |       |     |     |
| -------- | ----- | --- | --- |
| Honda    | Civic |     |     |
19

Ví dụ về Dictionary
Ngoài ra cũng có thể sử dụng hàm get() để truy cập item của Dictionary trong Python
| như trong | ví dụ    | sau:    |
| --------- | -------- | ------- |
| dictCar = | {        |         |
| "brand":  | "Honda", |         |
| "model":  | "Honda   | Civic", |
| "year":   | 1972     |         |
}
print(dictCar.get("model"))
Kết quả:
| Honda Civic |     |     |
| ----------- | --- | --- |
20

Ví dụ về Dictionary
| Thay     | đổi giá | trị của  | một     | item cụ | thể bằng | khóa | của nó: |
| -------- | ------- | -------- | ------- | ------- | -------- | ---- | ------- |
| dictCar  | =       | {        |         |         |          |      |         |
| "brand": |         | "Honda", |         |         |          |      |         |
| "model": |         | "Honda   | Civic", |         |          |      |         |
| "year":  |         | 1972     |         |         |          |      |         |
}
| dictCar["year"] |     | =   | 2020 |     |     |     |     |
| --------------- | --- | --- | ---- | --- | --- | --- | --- |
print(dictCar)
| Kết       | quả:     |     |          |        |         |         |       |
| --------- | -------- | --- | -------- | ------ | ------- | ------- | ----- |
| {'brand': | 'Honda', |     | 'model': | 'Honda | Civic', | 'year': | 2020} |
21

Ví dụ về Dictionary
Khi duyệt một Dictionary bằng vòng lặp for, giá trị trả về là các khóa, khi đó ta có thể
| dùng     | hàm | get()    | để lấy  | giá trị | của khóa. |     |
| -------- | --- | -------- | ------- | ------- | --------- | --- |
| dictCar  | =   | {        |         |         |           |     |
| "brand": |     | "Honda", |         |         |           |     |
| "model": |     | "Honda   | Civic", |         |           |     |
| "year":  |     | 1972     |         |         |           |     |
}
| for      | x in dictCar: |       |                 |     |     |     |
| -------- | ------------- | ----- | --------------- | --- | --- | --- |
| print(x, |               | ": ", | dictCar.get(x)) |     |     |     |
| Kết      | quả:          |       |                 |     |     |     |
| brand    | : Honda       |       |                 |     |     |     |
| model    | : Honda       |       | Civic           |     |     |     |
| year     | : 1972        |       |                 |     |     | 22  |

Hàm Python Dict
| Hàm    | len(dict)             |               |               |               |
| ------ | --------------------- | ------------- | ------------- | ------------- |
| Hàm    | str(dict)             |               |               |               |
| Hàm    | type(variable)        |               |               |               |
| Phương | thức                  | dict.clear()  |               |               |
| Hàm    | dict.copy()           |               |               |               |
| Hàm    | fromkeys(seq,value1)/ |               |               | fromkeys(seq) |
| Hàm    | dict.get(key,         | default=None) |               |               |
| Hàm    | dict.has-key(key)     |               |               |               |
| Hàm    | dict.items()Hàm       |               | dict.keys()   |               |
| Hàm    | dict.setdefault(key,  |               | default=None) |               |
| Hàm    | dict.update(dict2)    |               |               |               |
| Hàm    | dict.values()         |               |               |               |
| Hàm    | dict()                |               |               |               |
23

Set (Tập hợp)
Khái niệm và Phép toán Set
Set là một tập hợp không có thứ tự
và không chứa các phần tử trùng lặp.
Set hỗ trợ các phép toán như hợp,
giao, hiệu.
Ví dụ về Set
Ví dụ: set_a = {1, 2, 3, 4}, set_b = {3,
4, 5, 6}. Hợp: set_a | set_b = {1, 2, 3,
4, 5, 6}. Giao: set_a & set_b = {3, 4}.
Hiệu: set_a - set_b = {1, 2}.
24

Ví dụ về Set
https://tek4.vn/khoa-hoc/lap-trinh-python-can-ban/kieu-du-lieu-tap-hop-set-trong-
python
Ta có thể sử dụng vòng lặp for để truy cập các phần tử của một Set. Ví dụ:
= {"apple", "cherry", "banana"}
for x in setFruits:
print(x)
Kết quả:
apple
cherry
banana
25

Ví dụ về Set
Hoặc cũng có thể sử dụng từ khóa in để kiểm tra xem phần tử có tồn tại trong Set
hay không.
setFruits = {"apple", "cherry", "banana"}
x = "apple" in setFruits
print(x)
Kết quả:
True
26

Ví dụ về Set
Để thêm một item vào một set, sử dụng hàm add(), thêm nhiều item vào một
set, sử dụng hàm update()
Ví dụ 1: sử dụng hàm add() để thêm một item vào một set:
setFruits = {"apple", "cherry", "banana"}
setFruits.add("kiwi")
print(setFruits)
Kết quả:
{'banana', 'kiwi', 'apple', 'cherry'}
Ví dụ 2: sử dụng hàm update() để thêm nhiều item vào một set:
setFruits = {"apple", "cherry", "banana"}
setFruits.update(["orange", "mango", "grapes"])
print(setFruits)
Kết quả:
{'grapes', 'orange', 'mango', 'cherry', 'apple', 'banana'}
27

Hàm Python Set
Hàm add()
Hàm clear()
Hàm copy()
Hàm difference()
Hàm difference_update()
Hàm discard()
Hàm intersection()
Hàm intersection_update()
Hàm isdisjoint()
Hàm issubset()
Hàm issuperset()
Hàm pop()
Hàm remove()
Hàm symmetric_difference()
Hàm symmetric_difference_update()
Hàm union()Hàm update()
28
Hàm set()

Phân biệt List, Tuple, Set và Dictionary
List: là tập hợp có thứ tự, có thể thay đổi. Cho phép chứa dữ liệu trùng lặp.
Tuple: là tập hợp có thứ tự, không thể thay đổi. Cho phép chứa dữ liệu trùng lặp.
Set: là tập hợp không có thứ tự, không có chỉ mục. Không cho phép chứa dữ liệu
trùng lặp.
Dictionary: là tập hợp không có thứ tự, có thể thay đổi và lập chỉ mục. Không cho
phép chứa dữ liệu trùng lặp.
Kiểu  Đặc trưng Có thể thay đổi  Có thứ tự Đặt trong dấu Constructor
| List | Chứa  | bất  kỳ  | kiểu  dữ  | liệu x | x   | []  | list() |
| ---- | ----- | -------- | --------- | ------ | --- | --- | ------ |
nào
| Tuple | Giá trị không thể thay đổi |     |     |     | x   | ()  | tuple() |
| ----- | -------------------------- | --- | --- | --- | --- | --- | ------- |
| Set   | Giá trị là duy nhất        |     |     | x   |     | {}  | set()   |
| Dict  | Key: Value                 |     |     | x   |     | {}  | dict()  |
29

04
BÀI TẬP
THỰC HÀNH
30

Bài 1: Quản lý danh sách sinh viên
|       | Yêu cầu bài tập |         |        |       | Code mẫu   |       |       |
| ----- | --------------- | ------- | ------ | ----- | ---------- | ----- | ----- |
| Viết  | một             | chương  | trình  | Khởi  | tạo  danh  | sách  | sinh  |
viên rỗng.
| Python  | để    | quản   | lý  danh  |       |        |     |      |
| ------- | ----- | ------ | --------- | ----- | ------ | --- | ---- |
| sách    | sinh  | viên.  | Chương    | Định  | nghĩa  |     | hàm  |
them_sinh_vien,
trình cho phép thêm sinh
hien_thi_danh_sach.
| viên  | mới,  | hiển   | thị  danh  |         |                 |        |      |
| ----- | ----- | ------ | ---------- | ------- | --------------- | ------ | ---- |
| sách  | sinh  | viên,  | tìm  kiếm  | Chương  | trình           | chính  | gọi  |
|       |       |        |            | hàm     | them_sinh_vien  |        | và   |
sinh viên theo mã số.
hien_thi_danh_sach.
31

Bài 2: Đếm tần suất từ
Yêu cầu bài tập
| Viết  | một  | chương  | trình  | đếm  |     | số  lần  | xuất  | hiện  |
| ----- | ---- | ------- | ------ | ---- | --- | -------- | ----- | ----- |
của mỗi từ trong một đoạn văn bản cho trước.
Sử dụng Dictionary để lưu trữ kết quả.
Code mẫu
| Code  | mẫu:   | Tách  | chuỗi  | thành  |      | danh  | sách      | các  |
| ----- | ------ | ----- | ------ | ------ | ---- | ----- | --------- | ---- |
| từ.   | Duyệt  | qua   | danh   | sách   | các  | từ    | và  đếm.  | In   |
kết quả.
32

05
BÀI TẬP VỀ NHÀ
33

Tổng kết
Tổng kết kiến thức
Tổng kết các đặc điểm chính của List, Tuple, Dictionary, Set. Ví dụ sử dụng của từng cấu trúc dữ liệu.
34

Bài tập về nhà
Mở rộng Bài thực hành 1
Thêm các chức năng Xóa sinh viên theo mã SV và Cập nhật thông tin sinh viên
01
theo mã SV.
Quản lý sản phẩm
Viết chương trình quản lý sản phẩm đơn giản (mã SP, tên SP, số lượng,
02
đơn giá) bằng list of dictionaries.
Lọc email trùng lặp
Cho hai danh sách email (dưới dạng List). Viết chương trình tìm
03
các email có mặt ở cả hai danh sách và tạo một danh sách mới
chứa tất cả các email không trùng lặp.
35

Bài tập về nhà
Tính toán trên danh sách số
Viết một chương trình thực hiện các yêu cầu sau:Tạo một danh sách numbers chứa
04
10 số nguyên bất kỳ.Tìm và in ra giá trị lớn nhất và giá trị nhỏ nhất trong danh
sách.Tính và in ra tổng của tất cả các số chẵn trong danh sách..
Xử lý thông tin điểm tọa độ
Cho một danh sách các điểm tọa độ, mỗi điểm được biểu diễn bằng một
05
tuple có 2 phần tử (x, y).Tạo một danh sách points chứa 3 tuple điểm tọa độ,
ví dụ: [(1, 2), (5, 8), (10, 3)]. Kiểm tra có tạo thành tam giác không
Xây dựng danh bạ điện thoại
Sử dụng dictionary để tạo một danh bạ điện thoại, ví dụ: {"Alice":
06
"123-456-7890", "Bob": "987-654-3210"}. Thêm một người mới
vào danh bạ. Cập nhật số điện thoại của một người đã có trong
36
danh bạ. Xóa một người khỏi danh bạ.

THANKS