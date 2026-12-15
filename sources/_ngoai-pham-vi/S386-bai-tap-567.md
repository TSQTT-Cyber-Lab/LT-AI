<!-- source: S386 | 90-LUU-TRU/HK1-2025-2026/Bai-nop-sinh-vien/A1.4/Châu Anh Đạt_68896_assignsubmission_file/Bài_tập_567.ipynb -->
# [S386] Bài_tập_567.ipynb

Bài tập 5: Lọc dữ liệu cơ bản

Sử dụng DataFrame sau:

import pandas as pd

data = {'Sản phẩm': ['A', 'B', 'C', 'D', 'E'],

        'Giá': [100, 250, 150, 500, 200],

        'Số lượng': [10, 5, 8, 3, 12]}

df = pd.DataFrame(data)

1.	Lọc và in ra các dòng có giá lớn hơn 200.

2.	Lọc và in ra các dòng có giá nhỏ hơn hoặc bằng 200 và số lượng lớn hơn 5.

Bài tập 6: Thêm cột mới vào DataFrame

Sử dụng DataFrame từ Bài tập 5.

1.	Thêm một cột mới tên là 'Thành tiền' bằng cách nhân cột 'Giá' với cột 'Số lượng'.

2.	In ra DataFrame sau khi đã thêm cột mới.

Bài tập 7: Sắp xếp dữ liệu

Sử dụng DataFrame từ Bài tập 5.

1.	Sắp xếp DataFrame theo cột 'Giá' theo thứ tự tăng dần.

2.	Sắp xếp DataFrame theo cột 'Số lượng' theo thứ tự giảm dần.

3.	In ra kết quả của cả hai lần sắp xếp.

```python
import pandas as pd

def tao_df():
    return pd.DataFrame({
        'Sản phẩm': ['A','B','C','D','E'],
        'Giá': [100,250,150,500,200],
        'Số lượng': [10,5,8,3,12]
    })

def ngan_gon():
    df = tao_df()
    print("DF ban đầu:\n", df, "\n", "-"*40, sep="")

    # (5.1) Lọc Giá > 200 (dùng query cho ngắn)
    kq_51 = df.query("Giá > 200")
    print("(5.1) Giá > 200:\n", kq_51, "\n", "-"*40, sep="")

    # (5.2) Lọc Giá <= 200 và Số lượng > 5
    # Lưu ý: cột có khoảng trắng cần dùng `backtick`
    kq_52 = df.query("Giá <= 200 and `Số lượng` > 5")
    print("(5.2) Giá <= 200 & SL > 5:\n", kq_52, "\n", "-"*40, sep="")

    # (6) Thêm cột 'Thành tiền'
    df2 = df.assign(**{'Thành tiền': df['Giá'] * df['Số lượng']})
    print("(6) Thêm 'Thành tiền':\n", df2, "\n", "-"*40, sep="")

    # (7.1) Sắp xếp Giá tăng dần
    sort_gia = df2.sort_values('Giá')
    print("(7.1) Sort Giá tăng dần:\n", sort_gia, "\n", "-"*40, sep="")

    # (7.2) Sắp xếp Số lượng giảm dần
    sort_sl = df2.sort_values('Số lượng', ascending=False)
    print("(7.2) Sort Số lượng giảm dần:\n", sort_sl, "\n", "-"*40, sep="")

if __name__ == "__main__":
    ngan_gon()
```