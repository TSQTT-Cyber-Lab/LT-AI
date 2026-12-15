<!-- source: S166 | 05-DE-TAI-DU-AN/A1/KiemTra_Python_Tuan6_MaDe02/De_kiem_tra_Python_tuan6_Ma_de_02_DAY_DU.docx -->
# [S166] De_kiem_tra_Python_tuan6_Ma_de_02_DAY_DU.docx

**TRƯỜNG ĐẠI HỌC VICTORIA THÁI BÌNH DƯƠNG**

**KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN**

**BÀI KIỂM TRA PYTHON – TUẦN 6 (A1.1)**

**MÃ ĐỀ 02 – QUẢN LÝ ĐIỂM SINH VIÊN**

*Lập trình cho AI và Khoa học dữ liệu (CNTT219V1261.1) – Ngày 28/09/2026*

**1. Thông tin bài kiểm tra**

|  |  |
| --- | --- |
| **Thời gian** | 60 phút, làm trên máy, cá nhân, gồm 3 bài lập trình |
| **Phạm vi** | Python Buổi 1–6: kiểu dữ liệu, nhập/xuất, rẽ nhánh, vòng lặp, hàm, list/tuple/set/dict, ngoại lệ, tệp văn bản và CSV |
| **Được dùng** | Python, trình soạn thảo/IDE bất kỳ hỗ trợ Python và tài liệu chính thức đã tải sẵn |
| **Không được dùng** | Trợ lý AI, Internet, thư viện ngoài Python chuẩn; không trao đổi bài |
| **Dữ liệu cho Bài 3** | Tệp diem\_danh.csv do giảng viên cung cấp, đặt cùng thư mục với bai\_lam.py |
| **Nộp bài** | Tệp bai\_lam.py, nộp lên LMS (mục Bài lập trình python của Buổi 6) |

**2. Quy định chung**

* Toàn bộ bài làm nằm trong một tệp bai\_lam.py. Bài làm không cần Internet.
* Tên hàm và tham số phải đúng như đề vì bài được chấm bằng cách gọi hàm. Không viết lệnh chạy ở cấp module (không gọi input() ngoài các hàm) để giảng viên có thể import bài làm.
* Tệp diem\_danh.csv được mã hóa UTF-8, không sửa nội dung tệp gốc.

**3. Câu hỏi**

**Bài 1 – Hàm và cấu trúc điều khiển (2,0 điểm, khoảng 10 phút)**

a) Viết hàm grade\_label(score) nhận một số và trả về chuỗi:

* "invalid" nếu điểm nằm ngoài đoạn [0, 10];
* "fail" nếu score < 5;
* "pass" nếu 5 <= score < 8;
* "good" nếu 8 <= score < 9;
* "excellent" nếu score >= 9.

b) Viết hàm check\_score\_from\_keyboard() đọc một điểm từ bàn phím bằng input(). Nếu người dùng nhập không phải số, hàm in thông báo lỗi dễ hiểu và trả về None. Nếu nhập số, hàm in nhãn xếp loại (gọi grade\_label) và trả về nhãn đó.

**Bài 2 – Tuple, set và dictionary (3,5 điểm, khoảng 20 phút)**

Cho danh sách:

students = [

("SV01", "An", 8.0),

("SV02", "Bình", 6.5),

("SV01", "An", 8.0),

("SV03", "Chi", 9.0),

]

Viết hàm student\_summary(students) trả về một dictionary gồm ba khóa:

* "unique\_ids": set các mã sinh viên được giữ lại;
* "scores": dictionary {mã: điểm (float)};
* "average": điểm trung bình của các sinh viên được giữ lại (0.0 nếu không còn ai), không làm tròn.

Với danh sách trên, kết quả là:

{

"unique\_ids": {"SV01", "SV02", "SV03"},

"scores": {"SV01": 8.0, "SV02": 6.5, "SV03": 9.0},

"average": 7.8333333333...,

}

Quy tắc lọc, áp dụng theo thứ tự các phần tử trong danh sách:

* Bỏ bản ghi sai cấu trúc: không phải tuple/list đúng 3 phần tử, mã không phải chuỗi khác rỗng, điểm không chuyển được sang float.
* Bỏ bản ghi có điểm ngoài đoạn [0, 10]. Bản ghi bị bỏ không được tính là đã dùng mã đó.
* Mỗi mã sinh viên chỉ giữ bản ghi hợp lệ đầu tiên; các bản ghi sau có cùng mã bị bỏ, kể cả khi điểm khác.
* Hàm không được làm chương trình dừng khi gặp bản ghi lỗi.

**Bài 3 – Đọc CSV và xử lý ngoại lệ (4,5 điểm, khoảng 25 phút)**

Tệp diem\_danh.csv có dòng tiêu đề và các dòng dữ liệu, một số dòng cố ý bị lỗi:

student\_id,name,days\_present,total\_days

SV001,Nguyễn Văn An,14,15

...

Viết hàm read\_attendance(path="diem\_danh.csv") trả về list các dictionary theo thứ tự trong tệp, mỗi dictionary có các khóa:

{"student\_id": "SV001", "name": "Nguyễn Văn An",

"days\_present": 14, "total\_days": 15, "rate": 0.9333...}

trong đó days\_present, total\_days là số nguyên và rate = days\_present / total\_days. Yêu cầu:

* dùng module csv và câu lệnh with open(...) với encoding="utf-8" (không tự tách chuỗi bằng split(","));
* bỏ qua dòng trống, dòng thiếu hoặc thừa trường, dòng có mã hoặc tên rỗng;
* bỏ qua dòng mà days\_present hoặc total\_days không phải số nguyên;
* bỏ qua dòng có total\_days <= 0, days\_present < 0 hoặc days\_present > total\_days;
* bắt FileNotFoundError: in thông báo dễ hiểu và trả về list rỗng;
* bắt đúng loại ngoại lệ cần xử lý, không dùng except: trống.

**Thang điểm**

|  | **Bài 1** | **Bài 2** | **Bài 3** | **Tổng** |
| --- | --- | --- | --- | --- |
| Điểm | 2,0 | 3,5 | 4,5 | 10,0 |
| Thời gian gợi ý | 10 phút | 20 phút | 25 phút | 55 phút |

Còn lại khoảng 5 phút để chuẩn bị và nộp bài.

**4. Đáp án tham chiếu (tệp bai\_lam.py hoàn chỉnh)**

Chấm theo hành vi chương trình và cấu trúc mã, không bắt buộc giống từng dòng. Toàn bộ đáp án đã được chạy kiểm thử với các ca dưới đây.

import csv

def grade\_label(score):

if not 0 <= score <= 10:

return "invalid"

if score < 5:

return "fail"

if score < 8:

return "pass"

if score < 9:

return "good"

return "excellent"

def check\_score\_from\_keyboard():

try:

score = float(input("Nhập điểm: "))

except ValueError:

print("Điểm không hợp lệ: phải là một số")

return None

label = grade\_label(score)

print(label)

return label

def student\_summary(students):

scores = {}

for item in students:

if not isinstance(item, (tuple, list)) or len(item) != 3:

continue

student\_id, \_name, score = item

if not isinstance(student\_id, str) or not student\_id or student\_id in scores:

continue

try:

score = float(score)

except (TypeError, ValueError):

continue

if 0 <= score <= 10:

scores[student\_id] = score

average = sum(scores.values()) / len(scores) if scores else 0.0

return {"unique\_ids": set(scores), "scores": scores, "average": average}

def read\_attendance(path="diem\_danh.csv"):

result = []

try:

with open(path, "r", newline="", encoding="utf-8") as file:

for row in csv.DictReader(file):

if None in row: # dòng thừa trường

continue

try:

student\_id = row["student\_id"].strip()

name = row["name"].strip()

days = int(row["days\_present"])

total = int(row["total\_days"])

except (AttributeError, KeyError, TypeError, ValueError):

continue # thiếu trường hoặc không phải số nguyên

if not student\_id or not name or total <= 0 or not 0 <= days <= total:

continue

result.append({

"student\_id": student\_id,

"name": name,

"days\_present": days,

"total\_days": total,

"rate": days / total,

})

except FileNotFoundError:

print(f"Không tìm thấy tệp: {path}")

return result

**5. Bộ ca kiểm thử dùng khi chấm**

**Bài 1**

| **Đầu vào** | **Kết quả mong đợi** |
| --- | --- |
| grade\_label(-0.1), grade\_label(10.01), grade\_label(float("nan")) | "invalid" |
| grade\_label(0), grade\_label(4.99) | "fail" |
| grade\_label(5), grade\_label(7.99) | "pass" |
| grade\_label(8), grade\_label(8.99) | "good" |
| grade\_label(9), grade\_label(10) | "excellent" |
| check\_score\_from\_keyboard(), nhập abc | In thông báo lỗi, trả về None |
| check\_score\_from\_keyboard(), nhập 8.5 | In good, trả về "good" |

**Bài 2**

| **Đầu vào** | **Kết quả mong đợi** |
| --- | --- |
| Danh sách mẫu trong đề | unique\_ids {SV01, SV02, SV03}; average 7.8333333 |
| [("SV01","An",11), ("SV01","An",8.0), ("SV02",), "x", ("SV03","C","abc"), ("SV04","D",nan), ("SV05","E","7"), ["SV06","F",5]] | scores {SV01: 8.0, SV05: 7.0, SV06: 5.0}; average 6.6666667 (bản ghi SV01 đầu tiên không hợp lệ nên không chiếm mã) |
| [] | unique\_ids rỗng, scores rỗng, average 0.0 |

**Bài 3**

Tệp phát cho sinh viên diem\_danh.csv (14 dòng dữ liệu) phải cho đúng 6 bản ghi:

| **Mã** | **Họ tên** | **days\_present** | **total\_days** | **rate** |
| --- | --- | --- | --- | --- |
| SV001 | Nguyễn Văn An | 14 | 15 | 0.9333 |
| SV002 | Trần Thị Bình | 12 | 15 | 0.8000 |
| SV003 | Lê Minh Châu | 15 | 15 | 1.0000 |
| SV004 | Phạm Quốc Dũng | 9 | 15 | 0.6000 |
| SV013 | Trịnh Bảo Quân | 15 | 15 | 1.0000 |
| SV014 | Trần, Gia Bảo | 14 | 15 | 0.9333 |

**Lý do loại các dòng còn lại:** SV005 (abc không phải số), SV006 (thiếu trường), SV007 (total\_days = 0), SV008 (16 > 15), SV009 (âm), SV010 (thừa trường), dòng trống, SV011 (tên rỗng), SV012 (7.5 không phải số nguyên). Dòng SV014 có dấu phẩy trong tên nằm trong dấu nháy nên vẫn hợp lệ, đây là chỗ phân biệt dùng csv với split(",").

Tệp chấm của giảng viên diem\_danh\_kiem\_thu\_GV.csv (15 dòng dữ liệu, cùng cấu trúc, dữ liệu khác) phải cho đúng 5 bản ghi:

| **Mã** | **Họ tên** | **days\_present** | **total\_days** | **rate** |
| --- | --- | --- | --- | --- |
| KT01 | Cao Thị Mai | 20 | 24 | 0.8333 |
| KT02 | Đinh Văn Long | 24 | 24 | 1.0000 |
| KT09 | Phan, Quốc Việt | 22 | 24 | 0.9167 |
| KT11 | Dương Anh Thư | 0 | 24 | 0.0000 |
| KT15 | Lưu Hoài An | 17 | 24 | 0.7083 |

Đường dẫn không tồn tại (ví dụ none.csv): in thông báo, trả về [].

**6. Rubric chấm điểm**

**Bài 1 (2,0 điểm)**

| **Tiêu chí** | **Điểm tối đa** | **Điểm đạt** |
| --- | --- | --- |
| grade\_label đúng 5 nhánh, đúng các giá trị biên (0, 5, 8, 9, 10) và điểm ngoài đoạn | 1,3 |  |
| check\_score\_from\_keyboard: đọc input, bắt ValueError, in lỗi và trả về None, không crash | 0,5 |  |
| Cấu trúc if rõ ràng, đặt tên hợp lý | 0,2 |  |

**Bài 2 (3,5 điểm)**

| **Tiêu chí** | **Điểm tối đa** | **Điểm đạt** |
| --- | --- | --- |
| unique\_ids và scores đúng với dữ liệu hợp lệ | 1,4 |  |
| Bỏ bản ghi sai cấu trúc, điểm không chuyển được hoặc ngoài [0, 10], không làm chương trình dừng | 0,8 |  |
| Giữ bản ghi hợp lệ đầu tiên của mỗi mã; bản ghi bị bỏ không chiếm mã | 0,6 |  |
| average đúng (sai số 1e-6), danh sách rỗng trả 0.0 | 0,5 |  |
| Dùng đúng set, dict, tuple, vòng lặp | 0,2 |  |

**Bài 3 (4,5 điểm)**

| **Tiêu chí** | **Điểm tối đa** | **Điểm đạt** |
| --- | --- | --- |
| Đọc đúng các dòng hợp lệ bằng csv và with open, đúng thứ tự (kiểm tra bằng tệp chấm ẩn) | 1,8 |  |
| Loại đủ các kiểu dòng lỗi: trống, thiếu/thừa trường, tên hoặc mã rỗng, không phải số nguyên, total\_days <= 0, days\_present < 0 hoặc > total\_days | 1,3 |  |
| Khóa và kiểu dữ liệu đúng (int, rate float) và trường hợp tên có dấu phẩy | 0,5 |  |
| FileNotFoundError: in thông báo dễ hiểu, trả về [] | 0,6 |  |
| Bắt đúng loại ngoại lệ, không dùng except: trống, không tách dòng thủ công | 0,3 |  |

**Quy tắc chấm**

* Chấm theo hành vi và cấu trúc mã; không bắt buộc giống đáp án từng dòng.
* Lỗi cú pháp làm chương trình không chạy: chấm phần kiểm tra được bằng đọc mã, tối đa 50% điểm của bài đó.
* Chỉ có kết quả cố định (hard-code), không xử lý tổng quát: không cho điểm phần chức năng tương ứng.
* Thiếu hoặc sai tên hàm so với đề: chấm bằng đọc mã, tối đa 50% điểm phần chức năng của bài đó.

**7. Ghi chú cho giảng viên**

* Hai tệp dữ liệu: diem\_danh.csv phát cho sinh viên (đặt cùng thư mục làm bài); diem\_danh\_kiem\_thu\_GV.csv chỉ dùng khi chấm, không phát. Tên khác nhau nhưng cùng cấu trúc, nên chấm bằng cách gọi read\_attendance(đường\_dẫn\_tệp\_GV).
* Mã hóa tệp: cả hai tệp là UTF-8 không BOM. Nếu mở lại và lưu bằng Excel, tệp thành UTF-8 có BOM, khi đó tên cột đầu bị đọc thành "\ufeffstudent\_id" và mọi dòng bị bỏ. Hãy giữ tệp gốc, hoặc dùng encoding="utf-8-sig" khi chấm.
* Chấm tự động: import bai\_lam, gọi các hàm với ca kiểm thử ở mục 5; với check\_score\_from\_keyboard() dùng chuyển hướng stdin. Bài làm có lệnh chạy ở cấp module có thể bị treo khi import, khi đó chấm bằng đọc mã.
* Thời lượng: 3 bài tổng 55 phút, còn 5 phút để nộp bài. Có thể hỏi nhanh 1–2 phút (giải thích một hàm hoặc sửa một input lỗi) để xác thực bài làm, không tính là phần thi riêng.
* Phát đề: in bản PDF đã khóa sao chép tại thời điểm bắt đầu. Đề không còn phần mã cá nhân, nên tính riêng của bài làm chủ yếu dựa vào tệp chấm ẩn. Biện pháp khóa chỉ hạn chế sao chép văn bản, không ngăn được việc chụp ảnh màn hình hoặc chép tay; vì vậy vẫn cần kiểm soát phòng thi như quy định.