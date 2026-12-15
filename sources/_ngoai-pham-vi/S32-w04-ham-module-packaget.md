<!-- source: S32 | 01-BAI-GIANG/Slides/W04_Ham-module-packaget.pptx -->
# [S32] W04_Ham-module-packaget.pptx

<!-- Slide number: 1 -->

Folder
.py

HÀM, MODULE VÀ PACKAGE TRONG PYTHON
Nghệ thuật tổ chức mã nguồn: Từ những viên gạch nhỏ đến hệ thống lớn.

<!-- Slide number: 2 -->

Code kịch bản (Scripting)
Tư duy Kiến trúc sư (Architecture)

DRY (Don't Repeat Yourself): Không bao giờ viết một đoạn code hai lần.
Chia đề trị: Phá vỡ bài toán khổng lồ thành các khối logic đơn giản.
Dễ bảo trì: Sửa một chỗ, cập nhật toàn hệ thống.
Tái sử dụng: Dùng lại các khối logic cho các dự án tương lai.
Hàng ngàn dòng code rối rắm. Lặp lại logic liên tục.
Gần như không thể tìm và sửa lỗi (Debug).

<!-- Slide number: 3 -->

HÀM (FUNCTIONS): ĐƠN VỊ XỬ LÝ CƠ BẢN
Khối lệnh mã nguồn được đóng gói, có tên gọi, giải quyết một tác vụ
cụ thể và có thể gọi lại vô hạn lần.

Gemini Notebook

<!-- Slide number: 4 -->

Từ khóa định nghĩa: Bắt buộc phải có để khởi tạo hàm.

Tham số đầu vào (Inputs): Dữ liệu nạp vào cỗ máy.

Docstring: Tài liệu hóa chức năng của hàm.

Giá trị trả về: Giao lại kết quả. Nếu không
có return, hàm trả về None.

def tinh_tong(a, b):
 ""Mô tả: Trả về tổng của a và b""
 return a + b

ket_qua = tinh_tong(5, 7) # Output: 12

Gemini Notebook

<!-- Slide number: 5 -->

Quyền năng của
Tham số (Arguments)

Bắt buộc

Tham số mặc định (Default Values)
Mặc định
Tự động kích hoạt giá trự dự phòng nếu người dùng không cung cấp.

Ví dụ: def say_hello(name = "World" ):

**kwargs
Tham số động (Variable-Length)

*args: Hấp thụ vô số tham số dư thừa và gom thành một Tuple.

**kwargs: Thu thập các tham số dạng từ khóa và gom thành một Dictionary.

Quy tắc vàng về thứ tự (Từ trái sang phải):
HÀM XỬ LÝ
Bắt buộc → 2. Mặc định → 3. *args → 4. **kwargs
Gemini Notebook

<!-- Slide number: 6 -->

CẤP ĐỘ 2

MODULE: HỘP ĐỒ NGHỀ ĐỘC LẬP
Một tếp mã nguồn Python (.py) chứa các Hàm, Lớp (Classes), và Biến có chung một chủ đề logic. Mục đích: Tách chương trình lớn thành các phần dễ quản lý.

Gemini Notebook

<!-- Slide number: 7 -->

Nghệ thuật Import (Trích xuất Công cụ)

Cách 1: Mang cả hộp đồ nghề
import math → Gọi hàm: math.sqrt(16)
(An toàn nhất, tránh trùng lặp tên hàm)

Cách 2: Chỉ lấy đúng một công cụ
from math import sqrt → Gọi hàm: sqrt(16)
(Viết code ngắn gọn hơn, tiết kiệm tài nguyên nhớ)

Cách 3: Đổi tên (Alias) cho hộp đồ nghề
import numpy as np → Gọi hàm: np.array )
(Chuẩn mực công nghiệp để rút gọn các tên module dài)

Lưu ý: Python chỉ đánh giá module đúng một lần duy nhất trong một phiên chạy,
dù bạn import nó bao nhiêu lần.

Gemini Notebook

<!-- Slide number: 8 -->

mylib.py
Tạo công cụ (mylib.py)
Sử dụng công cụ (main.py)
Chỉ cần gọi tên tặp (bỏ đuôi .py) để import.
Bất kỳ tặp .py nào bạn viết đều tự động
trở thành một Module.

import mylib

def chao_mung(ten):
return f"Chào mừng {ten)!"
# Kích hoạt hàm từ hộp đồ nghề print(mylib.chao_mung:"Cường")

Gemini Notebook

<!-- Slide number: 9 -->

PACKAGE: TỔ HỢP CÔNG NGHIỆP
Cấu trúc phân cấp gom nhóm hàng tá, thậm chí hàng trăm Modules cô liên quan vào trong các thư mục lớn. Đây là cách các hệ thống phần mềm khổng lồ được xây dựng.

Gemini Notebook

<!-- Slide number: 10 -->

Linh hồn của Package:
Tệp __init__py

my-package/
[Thư mục gốc]

- Nhiệm vụ cốt lõi: Báo hiệu cho Python biết: "Đây không phải thư mục bình thường, đây là một Package có thể import!"
- Thời điểm kích hoạt: Được thực thi tự động ngay lần đầu tiên import bất kỳ thứ gì từ package này.
- Kiểm soát xuất khẩu: Định nghĩa biến __all__, quyết định chính xác module nào được phép phơi bày ra bên ngoài.

__init__py
[Chìa khóa]

module_1.py
[Công cụ]

module_2.py
[Công cụ]

Gemini Notebook

<!-- Slide number: 11 -->

Cú pháp Xuyên thấu (Import Path)
Dấu chấm . trong Python đóng vai trò y hệt dấu gạch chéo / trong đường dẫn thư mục.

Module
Function

Cấp độ 2: Xuyên thấu sâu (Lấy Hàm)
Cấp độ 1: Trích xuất nguyên Module
from my-package import module_1
from my-package(module_1 import tinh_tong

Gemini Notebook

<!-- Slide number: 12 -->

<!-- Slide number: 13 -->