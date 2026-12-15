<!-- source: S31 | 01-BAI-GIANG/Slides/W04_bai_giang_python_nang_cao.pptx -->
# [S31] W04_bai_giang_python_nang_cao.pptx

<!-- Slide number: 1 -->
Hàm, Module và Package trong Python
Từ cơ bản đến cấu trúc chương trình nâng cao

<!-- Slide number: 2 -->
1. Khái niệm về Hàm (Functions)
• Định nghĩa: Khối lệnh mã nguồn được tổ chức độc lập để thực hiện tác vụ cụ thể.
• Tính tái sử dụng: Viết một lần, gọi chạy nhiều lần ở bất kỳ đâu.
• Lợi ích lớn:
- Tránh trùng lặp code (DRY - Don't Repeat Yourself).
- Giúp chương trình mạch lạc, dễ quản lý, bảo trì và debug.

<!-- Slide number: 3 -->
2. Định nghĩa và Gọi Hàm
• Cú pháp cơ bản:
Sử dụng từ khóa 'def', theo sau là tên hàm, các tham số và dấu hai chấm (:). Khối lệnh bên trong phải thụt lề đầu dòng.
• Từ khóa 'return':
Dùng để trả về kết quả từ hàm và ngay lập tức thoát khỏi hàm.
def tinh_tong(a, b):    return a + bket_qua = tinh_tong(5, 7)  # ket_qua = 12

<!-- Slide number: 4 -->
3. Tham số & Giá trị mặc định
• Tham số mặc định (Default Parameters):
Cho phép hàm gán sẵn giá trị nếu người gọi không truyền vào.
• Tham số động linh hoạt:
- *args: Nhận một danh sách tham số vị trí dưới dạng Tuple.
- **kwargs: Nhận các tham số từ khóa dưới dạng Dictionary.
def xin_chao(ten="Bạn"):    print(f"Xin chào {ten}!")xin_chao()        # Đầu ra: Xin chào Bạn!xin_chao("An")   # Đầu ra: Xin chào An!

<!-- Slide number: 5 -->
4. Nâng cao: Biến cục bộ & Toàn cục
• Biến cục bộ (Local Variable):
Được khai báo bên trong hàm. Chỉ có giá trị sử dụng nội bộ trong hàm đó và biến mất khi hàm kết thúc.
• Biến toàn cục (Global Variable):
Được khai báo ngoài hàm. Có thể truy cập ở toàn bộ chương trình.
• Từ khóa 'global':
Sử dụng bên trong hàm khi bạn muốn sửa đổi trực tiếp giá trị của biến toàn cục.

<!-- Slide number: 6 -->
5. Ví dụ: Local vs Global Scope
x = 10  # Biến toàn cụcdef thay_doi():    global x    x = 20  # Thay đổi biến toàn cục x    y = 5   # Biến cục bộ ythay_doi()print(x)  # Kết quả: 20print(y)  # NameError: name 'y' is not defined

<!-- Slide number: 7 -->
6. Module trong Python
• Khái niệm: Module đơn giản là một tệp chứa mã nguồn Python (đuôi `.py`).
• Mục đích: Chia nhỏ chương trình lớn thành các file chức năng độc lập, dễ quản lý và sử dụng lại.
• Cách sử dụng (Import):
- import math -> Sử dụng qua tiền tố: math.sqrt(16)
- from math import sqrt -> Dùng trực tiếp hàm không cần tiền tố: sqrt(16)
- import numpy as np -> Đổi tên viết tắt tiện lợi.

<!-- Slide number: 8 -->
7. Tự tạo Module & Khối lệnh __main__
• Tạo module: Lưu các hàm mong muốn vào một file riêng, ví dụ `tinh_toan.py`.
• Sử dụng: Tại file `main.py` cùng thư mục, gọi `import tinh_toan`.
• Khối lệnh nâng cao `if __name__ == '__main__':`
Giúp kiểm soát mã nguồn. Khối lệnh bên trong chỉ chạy khi file đó được thực thi trực tiếp, không chạy khi bị file khác import.

<!-- Slide number: 9 -->
8. Package trong Python
• Khái niệm: Package là một thư mục chứa nhiều module (file .py) bên trong.
• Vai trò: Giúp tổ chức phân cấp thư mục mã nguồn cho các dự án phần mềm lớn.
• File đặc biệt `__init__.py`:
Đánh dấu thư mục là một package Python hợp lệ. Có thể để trống hoặc cấu hình khởi tạo mặc định.
• Cách gọi:
from my_package import my_module

<!-- Slide number: 10 -->
9. Tổng kết bài học
• Hàm (Functions): Khối mã tái sử dụng nội bộ tệp.
• Scope (Phạm vi): Phân biệt rõ ràng biến Local và Global để tránh lỗi logic.
• Module: Tách biệt mã nguồn ra các tệp `.py` riêng lẻ theo chức năng.
• Package: Gom nhóm quản lý các Module bằng cấu trúc thư mục.

<!-- Slide number: 11 -->
10. Bài tập Thực hành
• Bài tập 1:
Viết hàm kiểm tra số hoàn hảo. Lưu hàm này vào tệp `bo_cong_cu.py` làm module.
• Bài tập 2:
Sử dụng khối lệnh `if __name__ == '__main__':` trong tệp `bo_cong_cu.py` để test nhanh hàm vừa viết.
• Bài tập 3:
Tạo cấu trúc thư mục package `tien_ich/`, đưa module trên vào trong và viết file `chay_thu.py` ở ngoài để gọi thực thi.