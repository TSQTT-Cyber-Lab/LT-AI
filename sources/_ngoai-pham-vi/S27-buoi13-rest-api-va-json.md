<!-- source: S27 | 01-BAI-GIANG/Slides/Buoi13_REST-API-va-JSON.pptx -->
# [S27] Buoi13_REST-API-va-JSON.pptx

<!-- Slide number: 1 -->

![/tmp/deck/image1.jpg](Image0.jpg)

![/tmp/deck/image2.png](Image1.jpg)
TRƯỜNG ĐẠI HỌC VICTORIA THÁI BÌNH DƯƠNG
KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN
REST API VÀ JSON
Buổi 13 · Lập trình cho AI và Khoa học dữ liệu
TS. Phan Thanh Sơn · Khánh Hòa, tháng 10 năm 2026

### Notes:

<!-- Slide number: 2 -->
BUỔI 13 · CNTT219V1261.1
Nội dung buổi học

01
API và REST

02
Gọi API bằng requests

03
Xử lý lỗi và thử lại

04
Khóa API an toàn

05
Thực hành và bài tập tuần 13
2

### Notes:

<!-- Slide number: 3 -->

![/tmp/deck/image3.jpg](Image0.jpg)
01
API VÀ REST
3

### Notes:

<!-- Slide number: 4 -->
BUỔI 13 · CNTT219V1261.1
API là gì?
GET /v1/forecast?latitude=12.24…

Ứng dụng của bạn
Mã Python với requests

Máy chủ API
Ví dụ: Open-Meteo

200 OK · JSON
API là hợp đồng giao tiếp giữa hai phần mềm. Ứng dụng gửi yêu cầu HTTP, máy chủ trả về dữ liệu, thường ở dạng JSON.
4

### Notes:

<!-- Slide number: 5 -->
BUỔI 13 · CNTT219V1261.1
Phương thức HTTP và tài nguyên
| Phương thức | Ý nghĩa | Ví dụ |
| --- | --- | --- |
| GET | Lấy dữ liệu, không thay đổi máy chủ | GET /forecast |
| POST | Gửi dữ liệu để tạo mới | POST /messages |
| PUT / PATCH | Cập nhật toàn bộ hoặc một phần | PATCH /users/42 |
| DELETE | Xóa tài nguyên | DELETE /users/42 |
Học phần này chủ yếu dùng GET. Tham số truy vấn nằm sau dấu ?, ví dụ latitude=12.24.
5

### Notes:

<!-- Slide number: 6 -->
BUỔI 13 · CNTT219V1261.1
Mã trạng thái cần nhớ
| Mã | Ý nghĩa | Cách xử lý trong mã |
| --- | --- | --- |
| 200 | OK, yêu cầu thành công | Đọc response.json() |
| 400 | Yêu cầu sai tham số | Sửa tham số, không thử lại |
| 401 / 403 | Thiếu hoặc sai quyền, khóa API | Kiểm tra khóa, không thử lại |
| 404 | Sai URL hoặc tài nguyên không tồn tại | Kiểm tra URL, không thử lại |
| 429 | Vượt giới hạn tốc độ | Chờ rồi thử lại |
| 500 / 503 | Lỗi phía máy chủ, tạm thời | Có thể thử lại có giới hạn |
6

### Notes:

<!-- Slide number: 7 -->

![/tmp/deck/image3.jpg](Image0.jpg)
02
GỌI API BẰNG REQUESTS
7

### Notes:

<!-- Slide number: 8 -->
BUỔI 13 · CNTT219V1261.1
Gọi API an toàn

params tự mã hóa URL; không nối chuỗi bằng tay.
timeout bắt buộc để chương trình không treo.
raise_for_status biến lỗi HTTP thành ngoại lệ.
import requests

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 12.24,       # Nha Trang
    "longitude": 109.19,
    "daily": "temperature_2m_max,temperature_2m_min",
    "forecast_days": 5,
    "timezone": "Asia/Bangkok",
}

r = requests.get(url, params=params, timeout=10)
r.raise_for_status()         # 4xx, 5xx -> ngoại lệ
data = r.json()
8

### Notes:

<!-- Slide number: 9 -->
BUỔI 13 · CNTT219V1261.1
Đọc phản hồi JSON

Open-Meteo trả về các mảng song song, ghép bằng zip.
Kiểm tra độ dài các mảng bằng nhau trước khi ghép.
Khi cấu trúc JSON đổi, KeyError là dấu hiệu đầu tiên.
daily = data["daily"]

for ngay, tmax, tmin in zip(
        daily["time"],
        daily["temperature_2m_max"],
        daily["temperature_2m_min"]):
    print(f"{ngay}  max {tmax:5.1f}  min {tmin:5.1f}")
9

### Notes:

<!-- Slide number: 10 -->

![/tmp/deck/image3.jpg](Image0.jpg)
03
XỬ LÝ LỖI VÀ THỬ LẠI
10

### Notes:

<!-- Slide number: 11 -->
BUỔI 13 · CNTT219V1261.1
Bắt lỗi theo từng loại

Bắt các lỗi cụ thể trước, lỗi chung sau.
Timeout và HTTPError đều là con của RequestException.
Chương trình không sập khi API lỗi: đó là tiêu chí chấm B.
import requests

try:
    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
except requests.exceptions.Timeout:
    print("Quá thời gian chờ")
except requests.exceptions.HTTPError as e:
    print("Lỗi HTTP:", e.response.status_code)
except requests.exceptions.RequestException as e:
    print("Lỗi mạng hoặc yêu cầu:", e)
11

### Notes:

<!-- Slide number: 12 -->
BUỔI 13 · CNTT219V1261.1
Thử lại có kiểm soát

Chỉ thử lại với 429 và 5xx, lỗi 4xx khác là lỗi yêu cầu.
Giới hạn số lần, tăng dần thời gian chờ.
Lần cuối cùng thì để lỗi nổi lên, không nuốt lỗi.
import time

for lan in range(1, 4):              # tối đa 3 lần
    try:
        r = requests.get(url, params=params, timeout=10)
        if r.status_code == 429 or r.status_code >= 500:
            raise requests.exceptions.HTTPError(
                f"HTTP {r.status_code}", response=r)
        r.raise_for_status()
        break
    except requests.exceptions.RequestException:
        if lan == 3:
            raise
        time.sleep(2 ** lan)         # chờ 2, 4 giây
12

### Notes:

<!-- Slide number: 13 -->

![/tmp/deck/image3.jpg](Image0.jpg)
04
KHÓA API AN TOÀN
13

### Notes:

<!-- Slide number: 14 -->
BUỔI 13 · CNTT219V1261.1
Không bao giờ đặt khóa trong mã

Sai
Đúng

API_KEY = "<khóa-thật-của-bạn>"
r = requests.get(url, headers={
    "Authorization": "Bearer " + API_KEY})

# commit lên GitHub -> khóa bị lộ
# .env (không commit)
API_KEY=<khóa-của-bạn>

# .gitignore
.env

import os
key = os.getenv("API_KEY")
if not key:
    raise SystemExit("Thiếu API_KEY")
14

### Notes:

<!-- Slide number: 15 -->
BUỔI 13 · CNTT219V1261.1
Khi khóa API bị lộ
Thu hồi (revoke) khóa ngay trên bảng điều khiển của nhà cung cấp
Tạo khóa mới và cập nhật vào tệp .env trên máy
Xóa khóa khỏi lịch sử Git; coi khóa cũ là đã bị sao chép
Kiểm tra nhật ký truy cập để phát hiện lượt gọi bất thường
Xóa commit không đủ. Hành động đầu tiên luôn là thu hồi khóa. Khóa lộ trên kho công khai bị trừ điểm theo đề cương.
15

### Notes:

<!-- Slide number: 16 -->

![/tmp/deck/image3.jpg](Image0.jpg)
05
THỰC HÀNH VÀ BÀI TẬP
16

### Notes:

<!-- Slide number: 17 -->
BUỔI 13 · CNTT219V1261.1
Bài tập tuần 13 (10 điểm)

Phần A · 4 điểm
Phần B · 3 điểm
Phần C · 2 điểm
Viết thoitiet.py gọi API thời tiết không cần khóa
Dự báo 5 ngày cho Nha Trang
Bảng nhiệt độ cao nhất và thấp nhất
Thử URL sai, chương trình không sập
Bắt RequestException
Retry tối đa 3 lần với 429 và 5xx
Đọc tham số bằng os.getenv
Tệp .env nằm trong .gitignore
Không có khóa trong repo

Mở rộng (1 điểm): lưu kết quả vào tệp CSV bằng module csv. CLO 5, bài tập API bắt buộc.
17

### Notes:

<!-- Slide number: 18 -->
BUỔI 13 · CNTT219V1261.1
Trước khi nộp bài
Nộp .ipynb và .py qua LMS; kiểm tra không có khóa hay tệp .env trong bài nộp
Khai báo nguồn API và công cụ AI ở đầu bài
Giải thích được từng dòng mã, đặc biệt là phần xử lý lỗi
Chạy lại từ đầu, đảm bảo chương trình chạy khi không có mạng
Hạn nộp xem trong bài tập tuần 13 trên LMS.
18

### Notes: