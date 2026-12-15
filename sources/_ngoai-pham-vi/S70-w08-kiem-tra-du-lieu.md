<!-- source: S70 | 02-THUC-HANH-LAB/Code-mau/W08_Kiem-tra-du-lieu.py -->
# [S70] W08_Kiem-tra-du-lieu.py

import csv
import os  # Thêm thư viện os để làm việc với đường dẫn file

file_path = 'G:/OneDrive - tcu.edu.vn/All of TBDU/CTDT/BG LT AI/Slides/demo.csv'  # Bạn có thể thay đổi đường dẫn ở đây

# Kiểm tra file có tồn tại không
if not os.path.exists(file_path):
    print(f"Lỗi: Không tìm thấy file tại đường dẫn '{file_path}'")
else:
    try:
        # Mở file với encoding='utf-8' để đọc tiếng Việt
        with open(file_path, mode='r', encoding='utf-8') as csv_file:
            csv_reader = csv.reader(csv_file, delimiter=',')
            line_count = 0

            for row in csv_reader:
                # Dòng đầu tiên là tiêu đề
                if line_count == 0:
                    print(f'Tên các cột là: {", ".join(row)}')
                # Các dòng dữ liệu
                else:
                    # Kiểm tra xem dòng có đủ 3 cột không
                    if len(row) >= 2:
                        print(f'\t{row[0]} phải đạt được {row[1]}')
                    else:
                        print(f"\tCảnh báo: Dòng {line_count + 1} không đủ dữ liệu.")

                line_count += 1

            print(f'Đã đọc xong {line_count} dòng.')

    except Exception as e:
        print(f"Đã có lỗi xảy ra: {e}")