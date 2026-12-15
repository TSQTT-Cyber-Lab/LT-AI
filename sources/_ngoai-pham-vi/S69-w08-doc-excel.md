<!-- source: S69 | 02-THUC-HANH-LAB/Code-mau/W08_Doc-Excel.py -->
# [S69] W08_Doc-Excel.py

import pandas as pd

file_path = 'demo_SV.xlsx'

try:
    # Đọc file excel vào một DataFrame
    # Pandas tự động nhận diện dòng đầu tiên là tên các cột
    df = pd.read_excel(file_path)

    # In tên các cột
    print(f"Tên các cột là: {', '.join(df.columns)}")

    # Lặp qua từng dòng trong DataFrame
    # df.iterrows() trả về cả chỉ số (index) và dữ liệu của dòng (row)
    for index, row in df.iterrows():
        # Truy cập dữ liệu bằng tên cột, an toàn và dễ đọc hơn nhiều!
              print(f"\t{row['Họ tên']} mã số sinh viên {row['MSSV']}, đạt {row['A1.1']} điểm.")

    # In ra tổng số dòng dữ liệu (không tính tiêu đề)
    print(f'Đã đọc {len(df)} dòng dữ liệu.')

except FileNotFoundError:
    print(f"Lỗi: Không tìm thấy file tại đường dẫn '{file_path}'")
except KeyError as e:
    print(f"Lỗi: Không tìm thấy tên cột {e}. Hãy kiểm tra lại tên cột trong file Excel.")
except Exception as e:
    print(f"Đã có lỗi xảy ra: {e}")