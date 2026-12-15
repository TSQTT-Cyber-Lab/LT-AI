<!-- source: S36 | 01-BAI-GIANG/Slides/W06_Ngoai-le-Tep-tin-Python.pdf -->
# [S36] W06_Ngoai-le-Tep-tin-Python.pdf

TRƯỜNG ĐẠI HỌC VICTORIA THÁI BÌNH DƯƠNG
KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN
NGOẠI LỆ, TỆP TIN
TRONG PYTHON
TS. Phan Thanh Sơn, 0989.937.737, son.pt@tbd.edu.vn
Khánh Hoà, tháng 9 năm 2026

Nội dung
4. pathlib thay cho nối chuỗi thủ
công
3. Làm việc với tệp
2. raise: báo lỗi chủ
động
1. Xử lý ngoại lệ
5. Đọc/ghi CSV
6. Thực hành, tổng kết
2

01
XỬ LÝ NGOẠI LỆ
3

Ngoại lệ là gì?
Định nghĩa
01 Ngoại lệ (exception) là lỗi xảy ra khi chương trình đang chạy. Nếu
| không | được | xử lý, | chương | trình | dừng | và in traceback. |     |     |     |     |
| ----- | ---- | ------ | ------ | ----- | ---- | ---------------- | --- | --- | --- | --- |
Vì sao cần xử lý
02 Dữ liệu thực tế hay thiếu, sai định dạng hoặc tệp không tồn tại. Xử
|     | lý ngoại | lệ  | giúp pipeline |     | AI không | sập giữa | chừng. |     |     |     |
| --- | -------- | --- | ------------- | --- | -------- | -------- | ------ | --- | --- | --- |
Đọc traceback
|     |     | Đọc | từ  | dưới lên: | dòng | cuối cho | biết loại | lỗi và | thông | điệp, |
| --- | --- | --- | --- | --------- | ---- | -------- | --------- | ------ | ----- | ----- |
03
|     |     | các | dòng | trên | chỉ ra lỗi | xảy ra | ở đâu. |     |     |     |
| --- | --- | --- | ---- | ---- | ---------- | ------ | ------ | --- | --- | --- |
4

Cấu trúc try / except / else / finally
def chia(a, b):
try:
kq = a / b
except ZeroDivisionError:
print("Lỗi: không thể chia cho 0")
else:
print("Kết quả:", kq)
finally:
print("Luôn chạy: kết thúc phép chia")
chia(10, 2)
chia(10, 0)
Output:
Kết quả: 5.0
Luôn chạy: kết thúc phép chia
Lỗi: không thể chia cho 0
Luôn chạy: kết thúc phép chia
5

Vai trò của từng khối
02
01
03
else
try / except finally
Chạy khi try KHÔNG có lỗi.
try: đặt đoạn mã có thể gây lỗi. Tách phần "thành công" khỏi Luôn chạy, dù có lỗi hay không.
except: chỉ chạy khi xảy ra đúng phần dễ lỗi. Dùng để dọn dẹp: đóng tệp, giải
loại lỗi đã nêu.
phóng tài nguyên.
6

Bắt đúng loại ngoại lệ
| Nguyên | tắc |     |     |     |     |     |     |     |     |     |
| ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Chỉ bắt loại lỗi bạn biết cách xử lý. Lỗi không lường trước nên nổi lên để
| được   | phát              | hiện sớm, | thay         | vì bị che | giấu. |           |            |            |           |     |
| ------ | ----------------- | --------- | ------------ | --------- | ----- | --------- | ---------- | ---------- | --------- | --- |
| Nên    |                   |           |              |           |       | Không     | nên        |            |           |     |
| except | ValueError:       |           |              |           |       | except:   |            |            |           |     |
| except | (KeyError,        |           | IndexError): |           |       | except    | Exception: | pass       |           |     |
| except | FileNotFoundError |           |              | as e:     |       |           |            |            |           |     |
|        |                   |           |              |           |       | Nuốt mọi  | lỗi, kể    | cả lỗi lập | trình (gõ | sai |
| Nêu    | rõ loại lỗi       | cần xử    | lý.          |           |       |           |            |            |           |     |
|        |                   |           |              |           |       | tên biến, | sai logic) | nên rất    | khó gỡ.   |     |
7

Các ngoại lệ thường gặp
• ValueError: đúng kiểu nhưng sai giá trị, ví dụ int("abc")
• TypeError: sai kiểu dữ liệu, ví dụ "a" + 1
• KeyError / IndexError: khóa hoặc chỉ số không tồn tại
• ZeroDivisionError: chia cho 0
• FileNotFoundError: không tìm thấy tệp
try:
int("abc")
except ValueError as e:
print(e)
Output:
invalid literal for int() with base 10: 'abc'
8

02
RAISE: BÁO LỖI
CHỦ ĐỘNG
9

raise: tự ném ngoại lệ
Định nghĩa
raise ném một ngoại lệ do chính bạn quyết định, khi phát hiện dữ liệu
01
| hoặc | trạng | thái không | hợp | lệ. |     |     |     |     |
| ---- | ----- | ---------- | --- | --- | --- | --- | --- | --- |
Khi nào dùng
02 Kiểm tra đầu vào của hàm: giá trị ngoài phạm vi, sai kiểu, thiếu
|     | cột dữ | liệu. Báo | lỗi | sớm (fail fast). |     |     |     |     |
| --- | ------ | --------- | --- | ---------------- | --- | --- | --- | --- |
Nguyên tắc
|     |     | Chọn | đúng | loại ngoại | lệ  | (ValueError, | TypeError...) | và  |
| --- | --- | ---- | ---- | ---------- | --- | ------------ | ------------- | --- |
03
|     |     | nêu | rõ giá | trị sai trong | thông | điệp. |     |     |
| --- | --- | --- | ------ | ------------- | ----- | ----- | --- | --- |
10

Ví dụ: kiểm tra dữ liệu cảm biến bằng raise
def doc_nhiet_do(text):
gia_tri = float(text)
if not -50 <= gia_tri <= 60:
raise ValueError(f"Nhiệt độ ngoài phạm vi: {gia_tri}")
return gia_tri
try:
doc_nhiet_do("120")
except ValueError as e:
print("Lỗi dữ liệu:", e)
Output:
Lỗi dữ liệu: Nhiệt độ ngoài phạm vi: 120.0
11

1. Ném ngoại lệ mới
| raise | ValueError("sai |        | giá         | trị") |     |     |
| ----- | --------------- | ------ | ----------- | ----- | --- | --- |
| Dừng  | hàm và          | chuyển | lỗi lên nơi | gọi.  |     |     |
2. Ném lại lỗi đang xử lý
Ba cách dùng raise
raise
| Đứng | một    | mình       | trong except: | ghi log | rồi cho | lỗi đi tiếp, |
| ---- | ------ | ---------- | ------------- | ------- | ------- | ------------ |
| giữ  | nguyên | traceback. |               |         |         |              |
3. Nối nguyên nhân
| raise   | RuntimeError("...") |           |            | from e |     |     |
| ------- | ------------------- | --------- | ---------- | ------ | --- | --- |
| Bọc lỗi | cấp                 | thấp bằng | lỗi có ngữ | cảnh.  |     |     |
12

03
LÀM VIỆC VỚI
TỆP
13

open(): các chế độ mở tệp
02
01
03
Chế độ 'w'
|          | Chế độ 'r'        |          | Ghi.    |          |     |            | Chế độ 'a' |          |
| -------- | ----------------- | -------- | ------- | -------- | --- | ---------- | ---------- | -------- |
|          |                   |          | Tạo tệp | mới hoặc | GHI |            |            |          |
|          |                   |          |         |          |     | Ghi nối    | vào cuối   | tệp.     |
| Đọc (mặc | định).            |          |         |          |     |            |            |          |
|          |                   |          | ĐÈ tệp  | cũ.      |     |            |            |          |
|          |                   |          |         |          |     | Giữ nguyên | nội        | dung cũ. |
| Báo      | FileNotFoundError |          |         |          |     |            |            |          |
| nếu tệp  | chưa              | tồn tại. |         |          |     |            |            |          |
14

Câu lệnh with
Định nghĩa
with tự động đóng tệp khi thoát khối lệnh, kể cả khi bên trong có ngoại lệ.
01
Cú pháp
02 with open("a.txt", encoding="utf-8") as f:
So với close() thủ công
Quên f.close() gây rò rỉ tài nguyên và có thể mất dữ liệu chưa ghi
03
xuống đĩa.
15

Ghi tệp văn bản
dong = ["Ngoại lệ", "Tệp tin", "CSV"]
with open("ghi_chu.txt", "w", encoding="utf-8") as f:
f.write("Buổi 6\n")
f.writelines(d + "\n" for d in dong)
with open("ghi_chu.txt", "a", encoding="utf-8") as f:
f.write("Thêm dòng cuối\n")
# ghi_chu.txt gồm 5 dòng: Buổi 6, Ngoại lệ, Tệp tin, CSV, Thêm dòng
cuối
16

Đọc tệp văn bản
with open("ghi_chu.txt", encoding="utf-8") as f:
noi_dung = f.read() # toàn bộ tệp thành 1 chuỗi
print(noi_dung.splitlines()[0])
with open("ghi_chu.txt", encoding="utf-8") as f:
for dong in f: # đọc từng dòng, tiết kiệm bộ nhớ
print(dong.rstrip("\n"))
Output:
Buổi 6
Buổi 6
Ngoại lệ
Tệp tin
CSV
Thêm dòng cuối
17

Lưu ý khi làm việc với tệp
| Luôn | chỉ định | encoding |     |     |     |     |     |     |
| ---- | -------- | -------- | --- | --- | --- | --- | --- | --- |
Mã hóa mặc định phụ thuộc hệ điều hành. Dùng encoding="utf-8" để tiếng Việt không bị lỗi
| khi chuyển | sang       | máy khác. |     |     |     |       |         |     |
| ---------- | ---------- | --------- | --- | --- | --- | ----- | ------- | --- |
| Chế        | độ 'w' ghi | đè        |     |     | Tệp | không | tồn tại |     |
Mở bằng 'w' xóa sạch nội dung cũ Mở 'r' một tệp chưa có sẽ gây
| ngay     | lập tức. Cần | giữ dữ | liệu thì | dùng |                    |         |             |           |
| -------- | ------------ | ------ | -------- | ---- | ------------------ | ------- | ----------- | --------- |
|          |              |        |          |      | FileNotFoundError. |         | Hãy bắt     | riêng lỗi |
| 'a' hoặc | ghi ra tệp   | khác.  |          |      |                    |         |             |           |
|          |              |        |          |      | này để             | báo cho | người dùng. |           |
18

04
PATHLIB
19

pathlib thay cho nối chuỗi thủ công
| Vấn | đề của | nối chuỗi |     |     |     |     |     |     |
| --- | ------ | --------- | --- | --- | --- | --- | --- | --- |
Windows dùng \, Linux/macOS dùng /. Nối chuỗi thủ công dễ sai và không chạy được trên
mọi máy.
| Cách     | cũ    |               |       | pathlib      |          |           |        |      |
| -------- | ----- | ------------- | ----- | ------------ | -------- | --------- | ------ | ---- |
| "data"   | + "/" | + ten         |       | Path("data") | /        | ten       |        |      |
| Dễ thiếu | hoặc  | thừa dấu phân | cách. |              |          |           |        |      |
|          |       |               |       | Tự chọn      | dấu phân | cách đúng | cho hệ | điều |
hành.
20

Path: tạo thư mục, ghi và đọc tệp
from pathlib import Path
thu_muc = Path("du_lieu")
thu_muc.mkdir(exist_ok=True) # tạo thư mục nếu chưa có
tep = thu_muc / "ket_qua.txt" # toán tử / để nối đường dẫn
tep.write_text("Xin chào", encoding="utf-8")
print(tep.exists(), tep.name, tep.suffix)
print(tep.read_text(encoding="utf-8"))
Output:
True ket_qua.txt .txt
Xin chào
21

Thuộc tính và phương thức hay dùng
02
01
03
Kiểm tra và tạo
|     |     |     | .exists(): | có tồn | tại? | Duyệt thư mục |     |     |     |
| --- | --- | --- | ---------- | ------ | ---- | ------------- | --- | --- | --- |
Thuộc tính
|        |         |     | .is_file() | / .is_dir() |     |             |         |     |     |
| ------ | ------- | --- | ---------- | ----------- | --- | ----------- | ------- | --- | --- |
|        |         |     |            |             |     | .iterdir(): | liệt kê | mục |     |
| .name: | tên tệp |     |            |             |     |             |         |     |     |
.mkdir(exist_ok=True)
|          |           |      |     |     |     | .glob("*.csv"): |     | lọc    | theo |
| -------- | --------- | ---- | --- | --- | --- | --------------- | --- | ------ | ---- |
| .stem:   | tên không | đuôi |     |     |     |                 |     |        |      |
| .suffix: | đuôi tệp  |      |     |     |     | mẫu             |     |        |      |
| .parent: | thư mục   | cha  |     |     |     | .rglob("*.py"): |     | tìm đệ | quy  |
22

05
ĐỌC/GHI CSV
23

Module csv: đọc và ghi bảng dữ liệu
reader / writer
Mỗi dòng là một list. Đơn giản, nhưng phải nhớ đúng thứ tự cột.
01
DictReader / DictWriter
02 Mỗi dòng là một dict theo tên cột. Dễ đọc, ít nhầm cột hơn.
newline=''
Luôn mở tệp CSV với newline="" để tránh dòng trống thừa trên
03
Windows.
24

Đọc CSV bằng DictReader
# diem.csv: ten,diem | An,8.5 | Bình,7 | Chi,9.25
import csv
with open("diem.csv", newline="", encoding="utf-8") as f:
for hang in csv.DictReader(f):
print(hang["ten"], float(hang["diem"]))
Output:
An 8.5
Bình 7.0
Chi 9.25
25

Ghi CSV bằng DictWriter
• fieldnames: danh sách tên cột, quyết định thứ tự cột
• writeheader(): ghi dòng tiêu đề; writerows(): ghi nhiều dòng
import csv
rows = [{"ten": "An", "diem": 8.5}, {"ten": "Bình", "diem": 7.0}]
with open("diem_moi.csv", "w", newline="", encoding="utf-8") as f:
w = csv.DictWriter(f, fieldnames=["ten", "diem"])
w.writeheader()
w.writerows(rows)
Nội dung diem_moi.csv:
ten,diem
An,8.5
Bình,7.0
26

06
THỰC HÀNH VÀ
TỔNG KẾT
27

Thực hành: hàm đọc điểm từ CSV an toàn
import csv
from pathlib import Path
def doc_diem(duong_dan):
tep = Path(duong_dan)
hop_le, dong_loi = [], []
try:
with open(tep, newline="", encoding="utf-8") as f:
for so_dong, h in enumerate(csv.DictReader(f), start=2):
try:
hop_le.append((h["ten"], float(h["diem"])))
except (KeyError, ValueError):
dong_loi.append(so_dong)
except FileNotFoundError:
raise FileNotFoundError(f"Không thấy tệp: {tep}") from None
return hop_le, dong_loi
28

Chạy thử hàm doc_diem
# diem_loi.csv: ten,diem | An,8.5 | Bình,7 |
Dũng,abc
print(doc_diem("diem_loi.csv"))
try:
doc_diem("khong_co.csv")
except FileNotFoundError as e:
print(e)
Output:
([('An', 8.5), ('Bình', 7.0)], [4])
Không thấy tệp: khong_co.csv
# Dòng 4 (Dũng, abc) sai định dạng: được ghi nhận, chương trình không sập.
29

Bài tập
Đề bài
Viết hàm tinh_trung_binh(duong_dan) trả về điểm trung bình từ tệp CSV, bỏ qua
01
các dòng lỗi.
Gợi ý
Tái dùng doc_diem(). Nếu không có dòng hợp lệ nào, dùng raise ValueError.
02
Ứng dụng trong AI
Làm sạch dữ liệu thô trước khi nạp vào NumPy, Pandas hoặc mô
03
hình học máy.
30

Tổng kết
| Ghi | nhớ |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Bắt đúng loại lỗi · raise để báo lỗi chủ động · with + encoding="utf-8" · Path thay cho nối chuỗi · csv với
newline=""
| Lỗi thường     |       | gặp             |            |       | Ôn để       | kiểm tra    |         |             |      |
| -------------- | ----- | --------------- | ---------- | ----- | ----------- | ----------- | ------- | ----------- | ---- |
| except:        | trống | hoặc except     | Exception: | pass; |             |             |         |             |      |
|                |       |                 |            |       | Buổi 1–6:   | môi trường, | kiểu dữ | liệu, cấu   | trúc |
| quên encoding; |       | quên newline="" | khi ghi    | CSV.  |             |             |         |             |      |
|                |       |                 |            |       | điều khiển, | hàm, cấu    | trúc dữ | liệu, ngoại | lệ,  |
tệp.
31

Kiểm tra Python trên máy
| Thông | tin |     |     |     |     |     |     |
| ----- | --- | --- | --- | --- | --- | --- | --- |
Cuối buổi (11g00, phòng A202): 60 phút, 4 bài lập trình. Đề mở trên LMS,
| nộp bài  | trên LMS. |          |         |        |       |          |         |
| -------- | --------- | -------- | ------- | ------ | ----- | -------- | ------- |
| Được     | dùng      |          |         | Không  | được  | dùng     |         |
| Tài liệu | chính     | thức của | Python. |        |       |          |         |
|          |           |          |         | Trợ lý | AI và | các công | cụ sinh |
| VS Code, | Jupyter   | hoặc     | IDE bất |        |       |          |         |
mã.
| kỳ hỗ trợ | Python. |     |     |     |     |     |     |
| --------- | ------- | --- | --- | --- | --- | --- | --- |
32

CẢM ƠN!