<!-- source: S68 | 02-THUC-HANH-LAB/Code-mau/W08_Doc-CSV.py -->
# [S68] W08_Doc-CSV.py

import csv
with open('csv_demo.csv', mode='r', encoding='utf-8') as csv_file:
    csv_reader = csv.reader(csv_file, delimiter=',')
    line_count = 0
    for row in csv_reader:
        if line_count == 0:
            print(f'Tên các cột là: {", ".join(row)}')
            line_count += 1
        else:
            print(f'\t{row[0]} có mã số sinh viên {row[1]}, đạt {row[2]} điểm.')
            line_count += 1
    print(f'Đã đọc {line_count} lines.')
