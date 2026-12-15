<!-- source: S390 | 90-LUU-TRU/HK1-2025-2026/Bai-nop-sinh-vien/A1.4/Nguyễn Xuân Vũ_68894_assignsubmission_file/read_file (1).py -->
# [S390] read_file (1).py

import numpy as np
import pandas as pd

# Tạo DataFrame
data = {'A': [1, 2, np.nan, 4],
        'B': [5, np.nan, np.nan, 8],
        'C': [9, 10, 11, 12]}
df = pd.DataFrame(data)

# 1. In ra DataFrame ban đầu
print("1. DataFrame ban đầu:")
print(df)
print("-" * 30) # Dòng ngăn cách cho dễ nhìn

# 2. Điền các giá trị thiếu trong cột 'B' bằng giá trị 0
# Chúng ta tạo bản sao để không ảnh hưởng đến DataFrame gốc cho bước 3
df_step2 = df.copy()
df_step2['B'] = df_step2['B'].fillna(0)
print("2. Sau khi điền giá trị 0 vào cột 'B':")
print(df_step2)
print("-" * 30)

# 3. Xóa tất cả các dòng có chứa bất kỳ giá trị thiếu nào
# Thao tác này thực hiện trên DataFrame gốc ban đầu
df_step3 = df.dropna()
print("3. Sau khi xóa tất cả các dòng chứa giá trị thiếu:")
print(df_step3)