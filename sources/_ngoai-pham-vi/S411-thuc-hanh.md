<!-- source: S411 | 90-LUU-TRU/HK1-2025-2026/Bai-nop-sinh-vien/A2/Nguyễn Xuân Vũ_74803_assignsubmission_file/thuc_hanh.ipynb -->
# [S411] thuc_hanh.ipynb

```python
# Import các thư viện cần thiết
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

```

```python
# Đọc dữ liệu từ file train.csv vào một DataFrame của Pandas
# DataFrame giống như một bảng Excel thông minh vậy
df_train = pd.read_csv('train.csv')
```

```python
# In ra 5 dòng đầu tiên để xem qua dữ liệu trông như thế nào
print("5 dòng dữ liệu đầu tiên:")
print(df_train.head())
```

```python
# Xem thông tin tổng quan về dữ liệu: số dòng, số cột, kiểu dữ liệu, và các giá trị thiếu
print("\nThông tin tổng quan (info):")
df_train.info()
```

```python
# Dùng describe() để xem các thống kê cơ bản cho các cột số
print("\nThống kê mô tả:")
print(df_train.describe())
```

```python
# Tính giá trị tuổi trung bình
mean_age = df_train['Age'].mean()
print(f"\nTuổi trung bình là: {mean_age:.2f}")
```

```python
# Điền giá trị trung bình vào những chỗ bị thiếu trong cột 'Age'
# inplace=True có nghĩa là thay đổi trực tiếp trên DataFrame gốc
df_train['Age'].fillna(mean_age, inplace=True)

```

```python
# Kiểm tra lại xem cột Age đã được điền đầy đủ chưa
print("\nThông tin sau khi điền giá trị thiếu cho 'Age':")
df_train.info()
```

```python
# Chuyển đổi cột 'Sex': 'male' -> 0, 'female' -> 1
# Chúng ta thường gán 'female' là 1 vì trong thực tế, phụ nữ có tỷ lệ sống sót cao hơn
df_train['Sex'] = df_train['Sex'].map({'male': 0, 'female': 1}).astype(int)
```

```python
# In ra xem kết quả
print("\nCột 'Sex' sau khi chuyển đổi:")
print(df_train.head())
```

```python
# Loại bỏ các cột không cần thiết
# Name, Ticket: quá đa dạng, khó tìm ra quy luật
# Cabin: thiếu quá nhiều dữ liệu
# PassengerId: chỉ là số thứ tự, không có ý nghĩa dự đoán
df_train = df_train.drop(['PassengerId', 'Name', 'Ticket', 'Cabin', 'Embarked'], axis=1)

```

```python
# In ra dữ liệu sau khi đã dọn dẹp
print("\nDữ liệu sau khi loại bỏ các cột không cần thiết:")
print(df_train.head())
```

```python
# Chọn các cột làm đặc trưng
features = ['Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare']
X = df_train[features]
```

```python
# Chọn cột mục tiêu
y = df_train['Survived']
```

```python
from sklearn.model_selection import train_test_split
```

```python
# Chia dữ liệu: 80% cho training, 20% cho testing
# random_state=42 để đảm bảo mỗi lần chạy code, kết quả chia đều như nhau
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
```

```python
from sklearn.linear_model import LogisticRegression
```

```python
# Khởi tạo mô hình
model = LogisticRegression()
```

```python
# Huấn luyện mô hình với dữ liệu training
# Đây là lúc mô hình "học" từ dữ liệu
model.fit(X_train, y_train)
```

```python
print("Mô hình đã được huấn luyện xong!")
```

```python
from sklearn.metrics import accuracy_score
```

```python
# Dùng mô hình đã huấn luyện để dự đoán trên tập dữ liệu kiểm tra (X_test)
y_pred = model.predict(X_test)

```

```python
# Tính toán độ chính xác
accuracy = accuracy_score(y_test, y_pred)
```

```python
print(f"Độ chính xác của mô hình trên tập kiểm tra là: {accuracy * 100:.2f}%")
```

```python
# Vẽ biểu đồ để xem tỷ lệ sống sót theo giới tính
sns.barplot(x='Sex', y='Survived', data=df_train)
plt.title('Tỷ lệ sống sót theo Giới tính (0 = Nam, 1 = Nữ)')
plt.show()
```