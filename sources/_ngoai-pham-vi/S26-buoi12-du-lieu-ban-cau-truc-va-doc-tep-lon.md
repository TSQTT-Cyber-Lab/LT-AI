<!-- source: S26 | 01-BAI-GIANG/Slides/Buoi12_Du-lieu-ban-cau-truc-va-doc-tep-lon.pptx -->
# [S26] Buoi12_Du-lieu-ban-cau-truc-va-doc-tep-lon.pptx

<!-- Slide number: 1 -->

![/tmp/deck/image1.jpg](Image0.jpg)

![/tmp/deck/image2.png](Image1.jpg)
TRƯỜNG ĐẠI HỌC VICTORIA THÁI BÌNH DƯƠNG
KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN
DỮ LIỆU BÁN CẤU TRÚC VÀ ĐỌC TỆP LỚN
Buổi 12 · Lập trình cho AI và Khoa học dữ liệu
TS. Phan Thanh Sơn · Khánh Hòa, tháng 10 năm 2026

### Notes:

<!-- Slide number: 2 -->
BUỔI 12 · CNTT219V1261.1
Nội dung buổi học

01
Dữ liệu bán cấu trúc

02
JSON trong Python

03
Dữ liệu lồng nhau và json_normalize

04
Đọc tệp lớn theo khối

05
Thực hành và bài tập tuần 12
2

### Notes:

<!-- Slide number: 3 -->

![/tmp/deck/image3.jpg](Image0.jpg)
01
DỮ LIỆU BÁN CẤU TRÚC
3

### Notes:

<!-- Slide number: 4 -->
BUỔI 12 · CNTT219V1261.1
Ba loại dữ liệu

Có cấu trúc
Bán cấu trúc
Phi cấu trúc
Bảng, cột cố định, kiểu dữ liệu rõ ràng
Ví dụ: CSV, Excel, bảng SQL
Có khóa và nhãn, cấu trúc linh hoạt
Có thể lồng nhau nhiều cấp
Ví dụ: JSON, XML
Văn bản tự do, ảnh, âm thanh
Cần tiền xử lý trước khi phân tích

Buổi này tập trung vào JSON, dạng bán cấu trúc phổ biến nhất khi làm việc với API.
4

### Notes:

<!-- Slide number: 5 -->

![/tmp/deck/image3.jpg](Image0.jpg)
02
JSON TRONG PYTHON
5

### Notes:

<!-- Slide number: 6 -->
BUỔI 12 · CNTT219V1261.1
JSON và kiểu dữ liệu Python tương ứng
| JSON | Python | Ví dụ |
| --- | --- | --- |
| object { } | dict | {"ten": "An"} → {"ten": "An"} |
| array [ ] | list | [1, 2, 3] → [1, 2, 3] |
| string | str | "Nha Trang" |
| number | int hoặc float | 42, 3.14 |
| true / false | True / False | true → True |
| null | None | null → None |
Khác biệt cần nhớ: JSON viết true/false/null; Python viết True/False/None.
6

### Notes:

<!-- Slide number: 7 -->
BUỔI 12 · CNTT219V1261.1
Đọc và ghi JSON

json.load / json.dump làm việc với tệp.
json.loads / json.dumps làm việc với chuỗi (chữ "s" là string).
ensure_ascii=False giữ nguyên tiếng Việt khi ghi.
Luôn chỉ rõ encoding="utf-8".
import json

with open("sinhvien.json", encoding="utf-8") as f:
    data = json.load(f)          # tệp -> dict/list

chuoi = json.dumps(data, ensure_ascii=False, indent=2)

with open("ket_qua.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
7

### Notes:

<!-- Slide number: 8 -->
BUỔI 12 · CNTT219V1261.1
Truy cập dữ liệu lồng nhau

Truy cập bằng khóa (chuỗi) hoặc chỉ số (số nguyên).
Khóa không tồn tại làm chương trình lỗi KeyError.
Dùng .get(khóa, mặc định) khi dữ liệu có thể thiếu trường.
data = {
  "sinh_vien": [
    {"ma": "SV01", "diem": {"python": 8.5, "pandas": 9.0}}
  ]
}

sv = data["sinh_vien"][0]
print(sv["diem"]["python"])      # 8.5
print(sv.get("email", "chưa có"))  # khóa không tồn tại
8

### Notes:

<!-- Slide number: 9 -->

![/tmp/deck/image3.jpg](Image0.jpg)
03
DỮ LIỆU LỒNG NHAU VÀ LÀM PHẲNG
9

### Notes:

<!-- Slide number: 10 -->
BUỔI 12 · CNTT219V1261.1
Từ JSON lồng nhau đến bảng

record_path tách mỗi phần tử của "diem" thành một dòng.
meta giữ lại các cột cấp cha (ma_sv, ten).
Kết quả: 3 dòng, không phải 2 dòng.
import pandas as pd

data = [
  {"ma_sv": "SV01", "ten": "An",
   "diem": [{"mon": "Python", "d": 8.5},
            {"mon": "Pandas", "d": 9.0}]},
  {"ma_sv": "SV02", "ten": "Bình",
   "diem": [{"mon": "Python", "d": 7.0}]},
]

df = pd.json_normalize(data, record_path="diem",
                       meta=["ma_sv", "ten"])
print(df)
10

### Notes:

<!-- Slide number: 11 -->
BUỔI 12 · CNTT219V1261.1
Kết quả sau json_normalize
| mon | d | ma\_sv | ten |
| --- | --- | --- | --- |
| Python | 8.5 | SV01 | An |
| Pandas | 9.0 | SV01 | An |
| Python | 7.0 | SV02 | Bình |
Mỗi dòng là một môn học của một sinh viên. Cột d có thể là chuỗi trong dữ liệu thật: kiểm tra kiểu trước khi tính toán.
11

### Notes:

<!-- Slide number: 12 -->
BUỔI 12 · CNTT219V1261.1
Kiểm tra sau khi làm phẳng

Kiểm tra số dòng
Kiểm tra kiểu và cột
Đếm số dòng kỳ vọng trước khi xử lý tiếp
Ví dụ: assert len(df) == 3
Số dòng tăng là bình thường khi có danh sách con
Cột còn là list: làm phẳng tiếp
Số lưu dạng chuỗi: pd.to_numeric(errors="coerce")
Giá trị thiếu: đếm bằng isna().sum()
12

### Notes:

<!-- Slide number: 13 -->

![/tmp/deck/image3.jpg](Image0.jpg)
04
ĐỌC TỆP LỚN THEO KHỐI
13

### Notes:

<!-- Slide number: 14 -->
BUỔI 12 · CNTT219V1261.1
Vì sao cần đọc theo khối?

Vấn đề
Giải pháp
Điều kiện
pd.read_csv nạp toàn bộ tệp vào RAM
Tệp vài GB có thể vượt bộ nhớ máy
Tham số chunksize
Trả về bộ lặp các DataFrame nhỏ
Xử lý từng khối rồi gộp kết quả
Kết quả phải gộp được từ các khối
Tổng, đếm: gộp dễ
Trung vị, giá trị duy nhất: cần cách khác
14

### Notes:

<!-- Slide number: 15 -->
BUỔI 12 · CNTT219V1261.1
Mẫu xử lý theo khối

Mỗi khối chỉ giữ trong bộ nhớ một lần lặp.
Khai báo dtype để mọi khối có cùng kiểu.
Chọn chunksize theo RAM máy, thường 10^5 đến 10^6 dòng.
import pandas as pd

tong = 0.0
for khoi in pd.read_csv("giao_dich.csv",
                        chunksize=100_000,
                        dtype={"doanh_thu": "float64"}):
    tong += khoi["doanh_thu"].sum()

print(f"Tổng doanh thu: {tong:,.0f}")
15

### Notes:

<!-- Slide number: 16 -->
BUỔI 12 · CNTT219V1261.1
Kiểm chứng kết quả đọc theo khối
So tổng theo khối với tổng khi đọc toàn bộ tệp (trên tệp đủ nhỏ để thử)
Đếm tổng số dòng qua các khối và đối chiếu với số dòng của tệp gốc
Ghi rõ sai số làm tròn của số thực khi so sánh (không so sánh bằng ==)
Ghi chú trong báo cáo: chunksize đã dùng và lý do chọn
16

### Notes:

<!-- Slide number: 17 -->

![/tmp/deck/image3.jpg](Image0.jpg)
05
THỰC HÀNH VÀ BÀI TẬP
17

### Notes:

<!-- Slide number: 18 -->
BUỔI 12 · CNTT219V1261.1
Bài tập tuần 12 (10 điểm)

Phần A · 4 điểm
Phần B · 3 điểm
Phần C · 3 điểm
Tự tạo tệp JSON lồng nhau tối thiểu 3 cấp
Làm phẳng bằng json_normalize
Giải thích thay đổi số dòng
Tự tạo CSV tối thiểu 1 triệu dòng
Đọc theo khối và tính tổng
So sánh với đọc toàn bộ tệp
Đưa hàm vào io_utils.py
Tối thiểu 2 kiểm thử assert
Git: tối thiểu 2 commit

CLO 2, 3. Tự tạo dữ liệu để không phụ thuộc tệp ngoài. Khai báo nguồn và công cụ AI ở đầu bài nộp.
18

### Notes:

<!-- Slide number: 19 -->
BUỔI 12 · CNTT219V1261.1
Trước khi nộp bài
Nộp .ipynb và .py qua LMS đúng hạn; trễ 1 ngày trừ 10%, quá 5 ngày tính 0 điểm
Khai báo nguồn dữ liệu, thư viện và công cụ AI ở phần đầu bài
Giải thích được từng dòng mã khi được hỏi
Chạy lại notebook từ đầu trước khi nộp
Hạn nộp và chi tiết chấm xem trong bài tập tuần 12 trên LMS.
19

### Notes: