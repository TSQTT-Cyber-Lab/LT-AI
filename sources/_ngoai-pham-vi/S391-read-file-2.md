<!-- source: S391 | 90-LUU-TRU/HK1-2025-2026/Bai-nop-sinh-vien/A1.4/Nguyễn Xuân Vũ_68894_assignsubmission_file/read_file (2).py -->
# [S391] read_file (2).py

import pandas as pd

# 1. Đọc dữ liệu từ file CSV
df = pd.read_csv("sales_group.csv")

print("Dữ liệu ban đầu:")
print(df)

# 2. Nhóm dữ liệu theo cột 'Loại sản phẩm' và tính tổng doanh thu
grouped = df.groupby("Loại sản phẩm")["Doanh thu"].sum()

print("\nTổng doanh thu theo từng loại sản phẩm:")
print(grouped)
