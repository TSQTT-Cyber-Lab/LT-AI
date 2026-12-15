<!-- source: S83 | 03-BAI-TAP/_Ban-cu/W10_BT-Truc-quan-hoa_ban-cu.docx -->
# [S83] W10_BT-Truc-quan-hoa_ban-cu.docx

Các bài tập này được thiết kế theo thứ tự tăng dần độ khó, phù hợp với việc đánh giá năng lực sinh viên từ cơ bản đến nâng cao trong việc sử dụng Matplotlib và Seaborn để trực quan hóa dữ liệu.

**Bài tập 1: Phân tích dữ liệu bán hàng**

Đề bài: Cho dữ liệu bán hàng của một cửa hàng trong 12 tháng. Hãy tạo các biểu đồ cơ bản để thể hiện dữ liệu.

**Code python**

import matplotlib.pyplot as plt

import seaborn as sns

import pandas as pd

import numpy as np

# Dữ liệu mẫu

months = ['T1', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'T8', 'T9', 'T10', 'T11', 'T12']

sales = [120, 150, 180, 160, 200, 250, 300, 280, 220, 190, 170, 210]

# Yêu cầu:

# 1. Vẽ biểu đồ đường thể hiện xu hướng doanh thu theo tháng

# 2. Vẽ biểu đồ cột so sánh doanh thu các tháng

# 3. Thêm title và labels cho các biểu đồ

# 4. Hiển thị biểu đồ

**Đáp án mẫu:**

**Code python**

# 1. Biểu đồ đường

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)

plt.plot(months, sales, marker='o', linewidth=2, markersize=6)

plt.title('Xu hướng doanh thu theo tháng')

plt.xlabel('Tháng')

plt.ylabel('Doanh thu (triệu VND)')

plt.grid(True, alpha=0.3)

# 2. Biểu đồ cột

plt.subplot(1, 2, 2)

plt.bar(months, sales, color='skyblue', alpha=0.7)

plt.title('So sánh doanh thu các tháng')

plt.xlabel('Tháng')

plt.ylabel('Doanh thu (triệu VND)')

plt.tight\_layout()

plt.show()

**Bài tập 2: Phân tích dữ liệu học sinh**

Đề bài: Phân tích điểm số của 100 học sinh trong một kỳ thi.

**Code python**

# Tạo dữ liệu mẫu

np.random.seed(42)

scores = np.random.normal(75, 15, 100) # Điểm trung bình 75, độ lệch chuẩn 15

subjects = ['Toán', 'Lý', 'Hóa', 'Văn', 'Anh']

student\_scores = pd.DataFrame({

'Toán': np.random.normal(80, 12, 100),

'Lý': np.random.normal(75, 15, 100),

'Hóa': np.random.normal(78, 13, 100),

'Văn': np.random.normal(82, 10, 100),

'Anh': np.random.normal(76, 14, 100)

})

# Yêu cầu:

# 1. Vẽ histogram thể hiện phân bố điểm số tổng thể

# 2. Vẽ boxplot so sánh điểm số các môn học

# 3. Tạo heatmap thể hiện ma trận tương quan giữa các môn

# 4. Phân tích và nhận xét kết quả

**Bài tập 3: Trực quan hóa dữ liệu khách hàng**

Đề bài: Phân tích hành vi mua sắm của khách hàng qua biểu đồ tán xạ và pairplot.

**Code python**

# Tạo dữ liệu khách hàng

np.random.seed(123)

n\_customers = 200

customer\_data = pd.DataFrame({

'Tuổi': np.random.randint(18, 70, n\_customers),

'Thu\_nhập': np.random.normal(50, 20, n\_customers) \* 1000000, # VND

'Chi\_tiêu': np.random.normal(30, 15, n\_customers) \* 1000000, # VND

'Số\_lần\_mua': np.random.randint(1, 50, n\_customers),

'Điểm\_tín\_dụng': np.random.randint(300, 850, n\_customers)

})

# Yêu cầu:

# 1. Vẽ scatter plot thể hiện mối quan hệ giữa Thu nhập và Chi tiêu

# 2. Tạo pairplot cho tất cả các biến số

# 3. Phân tích mối tương quan giữa các biến

# 4. Đưa ra nhận xét về hành vi khách hàng

**Bài tập 4: Phân tích dữ liệu thời tiết**

Đề bài: Phân tích dữ liệu thời tiết của Khánh Hòa trong 365 ngày.

**Code python**

# Tạo dữ liệu thời tiết mô phỏng

dates = pd.date\_range('2024-01-01', periods=365, freq='D')

np.random.seed(2024)

weather\_data = pd.DataFrame({

'Ngày': dates,

'Nhiệt\_độ': 25 + 5 \* np.sin(2 \* np.pi \* np.arange(365) / 365) + np.random.normal(0, 2, 365),

'Độ\_ẩm': 70 + 10 \* np.sin(2 \* np.pi \* np.arange(365) / 365 + np.pi/4) + np.random.normal(0, 5, 365),

'Lượng\_mưa': np.maximum(0, np.random.exponential(2, 365)),

'Tháng': dates.month

})

# Yêu cầu:

# 1. Vẽ biểu đồ đường thể hiện sự biến đổi nhiệt độ theo thời gian

# 2. Tạo boxplot so sánh nhiệt độ các tháng trong năm

# 3. Vẽ scatter plot thể hiện mối quan hệ giữa nhiệt độ và độ ẩm

# 4. Phân tích xu hướng thời tiết và đưa ra nhận xét

**Bài tập 5: Dự án phân tích toàn diện**

Đề bài: Phân tích và đánh giá hiệu quả kinh doanh của một công ty qua nhiều góc độ.

**Code python**

# Dữ liệu kinh doanh đa chiều

np.random.seed(2025)

business\_data = pd.DataFrame({

'Tháng': range(1, 25), # 24 tháng

'Doanh\_thu': np.cumsum(np.random.normal(50, 20, 24)) + 1000,

'Chi\_phí': np.cumsum(np.random.normal(30, 15, 24)) + 600,

'Số\_KH\_mới': np.random.poisson(100, 24),

'Tỷ\_lệ\_churn': np.random.uniform(0.05, 0.25, 24),

'Điểm\_NPS': np.random.normal(70, 15, 24),

'Số\_SP\_bán': np.random.poisson(500, 24)

})

business\_data['Lợi\_nhuận'] = business\_data['Doanh\_thu'] - business\_data['Chi\_phí']

business\_data['ROI'] = business\_data['Lợi\_nhuận'] / business\_data['Chi\_phí'] \* 100

# Yêu cầu:

# 1. Tạo dashboard trực quan hóa với 6 biểu đồ khác nhau

# 2. Sử dụng ít nhất 4 loại biểu đồ khác nhau (line, bar, scatter, heatmap)

# 3. Phân tích xu hướng và mối tương quan giữa các chỉ số

# 4. Đánh giá hiệu quả kinh doanh và đưa ra khuyến nghị

# 5. So sánh ưu nhược điểm của từng phương pháp trực quan hóa đã sử dụng

**Gợi ý giải quyết bài tập 5:**

**Code python**

# Tạo dashboard 2x3

fig, axes = plt.subplots(2, 3, figsize=(18, 12))

# 1. Xu hướng doanh thu và lợi nhuận

axes[0, 0].plot(business\_data['Tháng'], business\_data['Doanh\_thu'], label='Doanh thu', marker='o')

axes[0, 0].plot(business\_data['Tháng'], business\_data['Lợi\_nhuận'], label='Lợi nhuận', marker='s')

axes[0, 0].set\_title('Xu hướng Doanh thu & Lợi nhuận')

axes[0, 0].legend()

# 2. Phân bố ROI

axes[0, 1].hist(business\_data['ROI'], bins=10, alpha=0.7, color='green')

axes[0, 1].set\_title('Phân bố ROI')

# 3. Mối quan hệ số KH mới và NPS

axes[0, 2].scatter(business\_data['Số\_KH\_mới'], business\_data['Điểm\_NPS'], alpha=0.6)

axes[0, 2].set\_title('Số KH mới vs Điểm NPS')

# Tiếp tục với 3 biểu đồ còn lại...

plt.tight\_layout()

plt.show()