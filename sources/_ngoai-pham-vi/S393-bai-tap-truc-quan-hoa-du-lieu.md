<!-- source: S393 | 90-LUU-TRU/HK1-2025-2026/Bai-nop-sinh-vien/A1.5/Châu Anh Đạt_71727_assignsubmission_file/Bài_tập_trực_quan_hoá_dữ_liệu.ipynb -->
# [S393] Bài_tập_trực_quan_hoá_dữ_liệu.ipynb

```python
# This Python 3 environment comes with many helpful analytics libraries installed
# It is defined by the kaggle/python Docker image: https://github.com/kaggle/docker-python
# For example, here's several helpful packages to load

import numpy as np # linear algebra
import pandas as pd # data processing, CSV file I/O (e.g. pd.read_csv)

# Input data files are available in the read-only "../input/" directory
# For example, running this (by clicking run or pressing Shift+Enter) will list all files under the input directory

import os
for dirname, _, filenames in os.walk('/kaggle/input'):
    for filename in filenames:
        print(os.path.join(dirname, filename))

# You can write up to 20GB to the current directory (/kaggle/working/) that gets preserved as output when you create a version using "Save & Run All"
# You can also write temporary files to /kaggle/temp/, but they won't be saved outside of the current session
```

# Cell 0 — Khởi tạo môi trường & theme

```python
# Thư viện chung
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Cấu hình hiển thị
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams['figure.dpi'] = 120
plt.rcParams['axes.unicode_minus'] = False  # tránh lỗi dấu trừ

# Fix seed cho tính tái lập
np.random.seed(42)

print("Ready")
```

# Bài tập 1 — Phân tích dữ liệu bán hàng (line + bar)

```python
# Dữ liệu mẫu
months = ['T1','T2','T3','T4','T5','T6','T7','T8','T9','T10','T11','T12']
sales =  [120, 150, 180, 160, 200, 250, 300, 280, 220, 190, 170, 210]

# 1) Biểu đồ đường xu hướng
plt.figure(figsize=(12,5))
plt.subplot(1,2,1)
plt.plot(months, sales, marker='o', linewidth=2)
plt.title('Xu hướng doanh thu theo tháng')
plt.xlabel('Tháng'); plt.ylabel('Doanh thu (triệu VND)')
plt.grid(True, alpha=0.3)

# 2) Biểu đồ cột so sánh
plt.subplot(1,2,2)
plt.bar(months, sales, alpha=0.8)
plt.title('So sánh doanh thu các tháng')
plt.xlabel('Tháng'); plt.ylabel('Doanh thu (triệu VND)')
plt.tight_layout(); plt.show()
```

# Bài tập 2 — Phân tích dữ liệu học sinh (hist, boxplot, heatmap)

```python
# Tạo dữ liệu điểm
np.random.seed(42)
scores = np.random.normal(75, 15, 100)  # tổng thể
student_scores = pd.DataFrame({
    'Toán': np.random.normal(80, 12, 100),
    'Lý'  : np.random.normal(75, 15, 100),
    'Hóa' : np.random.normal(78, 13, 100),
    'Văn' : np.random.normal(82, 10, 100),
    'Anh' : np.random.normal(76, 14, 100),
})

# 1) Histogram phân bố điểm tổng thể
plt.figure(figsize=(12,4))
plt.subplot(1,3,1)
plt.hist(scores, bins=15, alpha=0.85)
plt.title('Phân bố điểm (tổng thể)')
plt.xlabel('Điểm'); plt.ylabel('Tần suất')

# 2) Boxplot so sánh theo môn
plt.subplot(1,3,2)
sns.boxplot(data=student_scores, width=0.5)
plt.title('Boxplot điểm theo môn')
plt.ylabel('Điểm')

# 3) Heatmap tương quan giữa các môn
plt.subplot(1,3,3)
corr = student_scores.corr(numeric_only=True)
sns.heatmap(corr, annot=True, fmt=".2f", vmin=-1, vmax=1, square=True)
plt.title('Tương quan giữa các môn')

plt.tight_layout(); plt.show()

# 4) Gợi ý phân tích nhanh
print("Mô tả nhanh theo môn:")
display(student_scores.describe().T[['mean','std','min','max']])
print("Tương quan mạnh nhất:", corr.stack().sort_values(ascending=False).drop_duplicates().head(5))
```

# Bài tập 3 — Dữ liệu khách hàng (scatter + pairplot)

```python
# Dữ liệu khách hàng
np.random.seed(123)
n_customers = 200
customer_data = pd.DataFrame({
    'Tuổi'         : np.random.randint(18, 70, n_customers),
    'Thu_nhập'     : np.random.normal(50, 20, n_customers) * 1_000_000,  # VND
    'Chi_tiêu'     : np.random.normal(30, 15, n_customers) * 1_000_000,  # VND
    'Số_lần_mua'   : np.random.randint(1, 50, n_customers),
    'Điểm_tín_dụng': np.random.randint(300, 850, n_customers)
})

# 1) Scatter Thu nhập vs Chi tiêu
plt.figure(figsize=(6,5))
plt.scatter(customer_data['Thu_nhập'], customer_data['Chi_tiêu'], alpha=0.6)
plt.title('Thu nhập vs Chi tiêu'); plt.xlabel('Thu nhập (VND)'); plt.ylabel('Chi tiêu (VND)')
plt.tight_layout(); plt.show()

# 2) Pairplot toàn bộ biến số
sns.pairplot(customer_data[['Tuổi','Thu_nhập','Chi_tiêu','Số_lần_mua','Điểm_tín_dụng']])
plt.show()

# 3) Ma trận tương quan + gợi ý nhận xét
corr_cust = customer_data.corr(numeric_only=True)
plt.figure(figsize=(6,5))
sns.heatmap(corr_cust, annot=True, fmt=".2f", vmin=-1, vmax=1, square=True)
plt.title('Tương quan các biến khách hàng'); plt.show()

display(corr_cust)
```

# Bài tập 4 — Dữ liệu thời tiết (line, boxplot theo tháng, scatter)

```python
# Tạo dữ liệu thời tiết Khánh Hòa (365 ngày)
dates = pd.date_range('2024-01-01', periods=365, freq='D')
np.random.seed(2024)
weather_data = pd.DataFrame({
    'Ngày'      : dates,
    'Nhiệt_độ'  : 25 + 5*np.sin(2*np.pi*np.arange(365)/365) + np.random.normal(0,2,365),
    'Độ_ẩm'     : 70 + 10*np.sin(2*np.pi*np.arange(365)/365 + np.pi/4) + np.random.normal(0,5,365),
    'Lượng_mưa' : np.maximum(0, np.random.exponential(2, 365)),
    'Tháng'     : dates.month
})

# 1) Line: biến đổi nhiệt độ theo thời gian
plt.figure(figsize=(12,3.8))
plt.plot(weather_data['Ngày'], weather_data['Nhiệt_độ'])
plt.title('Nhiệt độ theo thời gian (Khánh Hòa, 2024)')
plt.xlabel('Ngày'); plt.ylabel('°C')
plt.tight_layout(); plt.show()

# 2) Boxplot so sánh nhiệt độ theo tháng
plt.figure(figsize=(10,4))
sns.boxplot(x='Tháng', y='Nhiệt_độ', data=weather_data, width=0.6)
plt.title('Phân bố Nhiệt độ theo tháng'); plt.xlabel('Tháng'); plt.ylabel('°C')
plt.tight_layout(); plt.show()

# 3) Scatter: Nhiệt độ vs Độ ẩm
plt.figure(figsize=(6,5))
plt.scatter(weather_data['Nhiệt_độ'], weather_data['Độ_ẩm'], alpha=0.6)
plt.title('Nhiệt độ vs Độ ẩm'); plt.xlabel('°C'); plt.ylabel('%')
plt.tight_layout(); plt.show()

# 4) Gợi ý phân tích nhanh
print("Mô tả nhanh:")
display(weather_data[['Nhiệt_độ','Độ_ẩm','Lượng_mưa']].describe().T[['mean','std','min','max']])
```

# Bài tập 5 — Dashboard phân tích kinh doanh (6 biểu đồ)

```python
# Dữ liệu 24 tháng
np.random.seed(2025)
business_data = pd.DataFrame({
    'Tháng'       : np.arange(1, 25),
    'Doanh_thu'   : np.cumsum(np.random.normal(50, 20, 24)) + 1000,
    'Chi_phí'     : np.cumsum(np.random.normal(30, 15, 24)) + 600,
    'Số_KH_mới'   : np.random.poisson(100, 24),
    'Tỷ_lệ_churn' : np.random.uniform(0.05, 0.25, 24),
    'Điểm_NPS'    : np.random.normal(70, 15, 24),
    'Số_SP_bán'   : np.random.poisson(500, 24)
})
business_data['Lợi_nhuận'] = business_data['Doanh_thu'] - business_data['Chi_phí']
business_data['ROI'] = business_data['Lợi_nhuận'] / business_data['Chi_phí'] * 100
business_data['Quý'] = ((business_data['Tháng']-1)//3 + 1)

# 6 biểu đồ trong layout 2x3
fig, axes = plt.subplots(2, 3, figsize=(18, 10))

# (1) Line: Doanh thu & Lợi nhuận
axes[0,0].plot(business_data['Tháng'], business_data['Doanh_thu'], marker='o', label='Doanh thu')
axes[0,0].plot(business_data['Tháng'], business_data['Lợi_nhuận'], marker='s', label='Lợi nhuận')
axes[0,0].set_title('Xu hướng Doanh thu & Lợi nhuận'); axes[0,0].legend()

# (2) Hist: Phân bố ROI
axes[0,1].hist(business_data['ROI'], bins=10, alpha=0.8)
axes[0,1].set_title('Phân bố ROI'); axes[0,1].set_xlabel('ROI (%)')

# (3) Scatter: KH mới vs NPS
axes[0,2].scatter(business_data['Số_KH_mới'], business_data['Điểm_NPS'], alpha=0.7)
axes[0,2].set_title('Số KH mới vs Điểm NPS'); axes[0,2].set_xlabel('Số KH mới'); axes[0,2].set_ylabel('NPS')

# (4) Bar: Tỷ lệ churn theo Quý (trung bình)
churn_q = business_data.groupby('Quý')['Tỷ_lệ_churn'].mean()
axes[1,0].bar(churn_q.index.astype(str), churn_q.values)
axes[1,0].set_title('Tỷ lệ churn trung bình theo Quý'); axes[1,0].set_xlabel('Quý'); axes[1,0].set_ylabel('Churn')

# (5) Heatmap: Tương quan chỉ số chính
cols = ['Doanh_thu','Chi_phí','Lợi_nhuận','ROI','Số_KH_mới','Điểm_NPS','Số_SP_bán','Tỷ_lệ_churn']
corr_bus = business_data[cols].corr(numeric_only=True)
sns.heatmap(corr_bus, ax=axes[1,1], annot=True, fmt=".2f", vmin=-1, vmax=1, square=True)
axes[1,1].set_title('Ma trận tương quan')

# (6) Line: Số sản phẩm bán & đường trung bình trượt
axes[1,2].plot(business_data['Tháng'], business_data['Số_SP_bán'], marker='o', alpha=0.8, label='SP bán')
ma3 = business_data['Số_SP_bán'].rolling(3).mean()
axes[1,2].plot(business_data['Tháng'], ma3, linestyle='--', label='MA(3)')
axes[1,2].set_title('Số sản phẩm bán theo thời gian'); axes[1,2].legend()

plt.tight_layout(); plt.show()

# Gợi ý phân tích & khuyến nghị
display(business_data.describe().T[['mean','std','min','max']])
print("Top 5 tháng Lợi nhuận cao nhất:")
display(business_data.nlargest(5, 'Lợi_nhuận')[['Tháng','Lợi_nhuận','Doanh_thu','Chi_phí','ROI']])
```