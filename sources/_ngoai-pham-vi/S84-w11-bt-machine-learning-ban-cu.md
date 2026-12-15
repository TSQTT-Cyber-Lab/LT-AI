<!-- source: S84 | 03-BAI-TAP/_Ban-cu/W11_BT-Machine-Learning_ban-cu.docx -->
# [S84] W11_BT-Machine-Learning_ban-cu.docx

Các bài tập được thiết kế để đánh giá toàn diện khả năng của sinh viên trong việc áp dụng Machine Learning từ cơ bản đến nâng cao, phù hợp với nội dung bài giảng về tổng quan Machine Learning và Scikit-learn.

Bài tập 1: Khởi động với Scikit-learn (Cấp độ Remember & Understand)

Đề bài: Làm quen với các khái niệm cơ bản và API của Scikit-learn thông qua bộ dữ liệu Iris.

**Code python**

from sklearn import datasets

from sklearn.model\_selection import train\_test\_split

from sklearn.linear\_model import LogisticRegression

from sklearn.metrics import accuracy\_score, classification\_report

import pandas as pd

import numpy as np

# Tải dữ liệu Iris

iris = datasets.load\_iris()

X = iris.data # Features: chiều dài/rộng đài hoa và cánh hoa

y = iris.target # Target: 3 loại hoa (setosa, versicolor, virginica)

print("Thông tin về bộ dữ liệu:")

print(f"Số mẫu: {X.shape[0]}")

print(f"Số features: {X.shape[1]}")

print(f"Tên features: {iris.feature\_names}")

print(f"Tên các lớp: {iris.target\_names}")

# Yêu cầu:

# 1. Chia dữ liệu thành tập train (80%) và test (20%)

# 2. Khởi tạo mô hình Logistic Regression

# 3. Huấn luyện mô hình trên tập train

# 4. Dự đoán trên tập test và tính accuracy

# 5. In ra classification report

Đáp án mẫu:

**Code python**

# 1. Chia dữ liệu

X\_train, X\_test, y\_train, y\_test = train\_test\_split(

X, y, test\_size=0.2, random\_state=42

)

print(f"Kích thước tập train: {X\_train.shape}")

print(f"Kích thước tập test: {X\_test.shape}")

# 2. Khởi tạo mô hình

model = LogisticRegression(random\_state=42, max\_iter=200)

# 3. Huấn luyện mô hình

model.fit(X\_train, y\_train)

# 4. Dự đoán và tính accuracy

y\_pred = model.predict(X\_test)

accuracy = accuracy\_score(y\_test, y\_pred)

print(f"Độ chính xác: {accuracy:.4f}")

# 5. Classification report

print("\nBáo cáo phân loại:")

print(classification\_report(y\_test, y\_pred, target\_names=iris.target\_names))

Bài tập 2: Dự đoán giá nhà - Regression (Cấp độ Apply)

Đề bài: Xây dựng mô hình dự đoán giá nhà sử dụng Boston Housing dataset và Linear Regression.

**Code python**

from sklearn.datasets import load\_boston

from sklearn.linear\_model import LinearRegression

from sklearn.preprocessing import StandardScaler

from sklearn.metrics import mean\_squared\_error, r2\_score

import matplotlib.pyplot as plt

# Tạo dữ liệu giả lập (vì Boston dataset đã deprecated)

np.random.seed(42)

n\_samples = 506

features = ['CRIM', 'ZN', 'INDUS', 'CHAS', 'NOX', 'RM', 'AGE', 'DIS', 'RAD', 'TAX', 'PTRATIO', 'B', 'LSTAT']

# Tạo dữ liệu mô phỏng

house\_data = pd.DataFrame({

'CRIM': np.random.exponential(3, n\_samples), # Tỷ lệ tội phạm

'ZN': np.random.uniform(0, 100, n\_samples), # Tỷ lệ đất ở

'INDUS': np.random.uniform(0, 30, n\_samples), # Tỷ lệ công nghiệp

'NOX': np.random.uniform(0.3, 0.9, n\_samples), # Nồng độ NOx

'RM': np.random.normal(6.3, 0.7, n\_samples), # Số phòng trung bình

'AGE': np.random.uniform(0, 100, n\_samples), # Tuổi nhà

'DIS': np.random.uniform(1, 12, n\_samples), # Khoảng cách đến trung tâm

'TAX': np.random.uniform(200, 700, n\_samples), # Thuế

'PTRATIO': np.random.uniform(12, 22, n\_samples), # Tỷ lệ học sinh/giáo viên

'LSTAT': np.random.uniform(2, 38, n\_samples), # % dân số thu nhập thấp

})

# Tạo target dựa trên mối quan hệ logic

house\_data['PRICE'] = (

50 - house\_data['CRIM'] \* 2 +

house\_data['RM'] \* 8 -

house\_data['LSTAT'] \* 0.5 +

np.random.normal(0, 5, n\_samples)

)

house\_data['PRICE'] = np.clip(house\_data['PRICE'], 5, 50) # Giá từ 5-50k$

X = house\_data.drop('PRICE', axis=1)

y = house\_data['PRICE']

# Yêu cầu:

# 1. Chia dữ liệu train/test (80/20)

# 2. Chuẩn hóa dữ liệu bằng StandardScaler

# 3. Huấn luyện mô hình Linear Regression

# 4. Đánh giá mô hình bằng MSE và R² score

# 5. Vẽ biểu đồ so sánh giá thực tế vs dự đoán

Bài tập 3: So sánh các mô hình Classification (Cấp độ Apply & Analyze)

Đề bài: So sánh hiệu quả của 3 mô hình classification trên dữ liệu Wine dataset.

**Code python**

from sklearn.datasets import load\_wine

from sklearn.linear\_model import LogisticRegression

from sklearn.tree import DecisionTreeClassifier

from sklearn.ensemble import RandomForestClassifier

from sklearn.preprocessing import StandardScaler

from sklearn.metrics import accuracy\_score, precision\_recall\_fscore\_support

import pandas as pd

# Tải dữ liệu Wine

wine = load\_wine()

X, y = wine.data, wine.target

# Yêu cầu:

# 1. Chia dữ liệu train/test (70/30)

# 2. Chuẩn hóa dữ liệu

# 3. Huấn luyện 3 mô hình:

# - Logistic Regression

# - Decision Tree

# - Random Forest

# 4. So sánh hiệu quả các mô hình bằng accuracy, precision, recall, F1-score

# 5. Tạo bảng so sánh kết quả

# 6. Phân tích ưu nhược điểm từng mô hình

# Template code:

models = {

'Logistic Regression': LogisticRegression(random\_state=42, max\_iter=1000),

'Decision Tree': DecisionTreeClassifier(random\_state=42),

'Random Forest': RandomForestClassifier(random\_state=42, n\_estimators=100)

}

results = {}

# Viết code để huấn luyện và đánh giá từng mô hình

Bài tập 4: Pipeline và Cross-validation (Cấp độ Analyze)

Đề bài: Xây dựng pipeline hoàn chỉnh với cross-validation để đánh giá mô hình một cách chính xác.

**Code python**

from sklearn.model\_selection import cross\_val\_score, GridSearchCV

from sklearn.pipeline import Pipeline

from sklearn.preprocessing import StandardScaler, LabelEncoder

from sklearn.ensemble import RandomForestClassifier

from sklearn.datasets import make\_classification

import pandas as pd

# Tạo dữ liệu mô phỏng cho bài toán classification

X, y = make\_classification(

n\_samples=1000,

n\_features=20,

n\_informative=15,

n\_redundant=5,

n\_classes=3,

random\_state=42

)

# Yêu cầu:

# 1. Tạo Pipeline bao gồm StandardScaler và RandomForestClassifier

# 2. Sử dụng GridSearchCV để tìm tham số tối ưu:

# - n\_estimators: [50, 100, 200]

# - max\_depth: [3, 5, 7, None]

# - min\_samples\_split: [2, 5, 10]

# 3. Sử dụng 5-fold cross-validation

# 4. Đánh giá mô hình tốt nhất trên tập test

# 5. Phân tích tầm quan trọng của các features

pipe = Pipeline([

('scaler', StandardScaler()),

('rf', RandomForestClassifier(random\_state=42))

])

param\_grid = {

'rf\_\_n\_estimators': [50, 100, 200],

'rf\_\_max\_depth': [3, 5, 7, None],

'rf\_\_min\_samples\_split': [2, 5, 10]

}

# Viết code thực hiện GridSearchCV và phân tích kết quả

Bài tập 5: Dự án ML hoàn chỉnh - Phân tích khách hàng (Cấp độ Synthesize)

Đề bài: Thực hiện một dự án Machine Learning hoàn chỉnh từ thu thập dữ liệu đến triển khai mô hình.

**Code python**

import pandas as pd

import numpy as np

from sklearn.model\_selection import train\_test\_split, cross\_val\_score

from sklearn.preprocessing import StandardScaler, LabelEncoder

from sklearn.ensemble import RandomForestClassifier

from sklearn.linear\_model import LogisticRegression

from sklearn.metrics import classification\_report, confusion\_matrix

from sklearn.pipeline import Pipeline

import matplotlib.pyplot as plt

import seaborn as sns

# Tạo dữ liệu khách hàng mô phỏng

np.random.seed(2025)

n\_customers = 2000

customer\_data = pd.DataFrame({

'age': np.random.randint(18, 80, n\_customers),

'income': np.random.normal(50000, 25000, n\_customers),

'spending\_score': np.random.randint(1, 100, n\_customers),

'family\_size': np.random.randint(1, 8, n\_customers),

'education': np.random.choice(['High School', 'Bachelor', 'Master', 'PhD'], n\_customers),

'employment\_years': np.random.randint(0, 40, n\_customers),

'credit\_score': np.random.randint(300, 850, n\_customers),

})

# Tạo target variable dựa trên logic nghiệp vụ

customer\_data['will\_purchase'] = (

(customer\_data['income'] > 40000).astype(int) +

(customer\_data['spending\_score'] > 50).astype(int) +

(customer\_data['credit\_score'] > 650).astype(int) +

np.random.choice([0, 1], n\_customers, p=[0.3, 0.7])

) >= 2

# Thêm một số missing values

missing\_indices = np.random.choice(n\_customers, int(n\_customers \* 0.1), replace=False)

customer\_data.loc[missing\_indices, 'income'] = np.nan

# YÊU CẦU THỰC HIỆN:

print("=== DỰ ÁN PHÂN TÍCH KHÁCH HÀNG ===")

print("Mục tiêu: Dự đoán khách hàng có khả năng mua hàng hay không")

print("\nCác bước thực hiện:")

print("1. Khám phá và phân tích dữ liệu (EDA)")

print("2. Tiền xử lý dữ liệu")

print("3. Xây dựng và so sánh các mô hình")

print("4. Tối ưu hóa mô hình tốt nhất")

print("5. Đánh giá cuối cùng và kết luận")

# BƯỚC 1: KHÁM PHÁ DỮ LIỆU

# - Thống kê mô tả

# - Kiểm tra missing values

# - Phân tích phân phối target

# - Vẽ biểu đồ tương quan

# BƯỚC 2: TIỀN XỬ LÝ

# - Xử lý missing values

# - Encode categorical variables

# - Feature scaling

# - Feature engineering (nếu cần)

# BƯỚC 3: XÂY DỰNG MÔ HÌNH

# - Chia train/validation/test

# - Thử nghiệm ít nhất 3 mô hình khác nhau

# - So sánh hiệu quả bằng cross-validation

# BƯỚC 4: TỐI ỰU HÓA

# - Hyperparameter tuning cho mô hình tốt nhất

# - Feature selection

# BƯỚC 5: ĐÁNH GIÁ CUỐI CÙNG

# - Đánh giá trên test set

# - Phân tích confusion matrix

# - Feature importance

# - Kết luận và khuyến nghị

Hướng dẫn thực hiện Bài tập 5:

**Code python**

# BƯỚC 1: Khám phá dữ liệu

print("Thông tin cơ bản về dữ liệu:")

print(customer\_data.info())

print("\nThống kê mô tả:")

print(customer\_data.describe())

# Kiểm tra missing values

print(f"\nSố lượng missing values:\n{customer\_data.isnull().sum()}")

# Phân tích target

target\_dist = customer\_data['will\_purchase'].value\_counts()

print(f"\nPhân phối target:\n{target\_dist}")

# BƯỚC 2: Tiền xử lý

# Xử lý missing values

customer\_data['income'].fillna(customer\_data['income'].median(), inplace=True)

# Encode categorical

le = LabelEncoder()

customer\_data['education\_encoded'] = le.fit\_transform(customer\_data['education'])

# Chuẩn bị features

features = ['age', 'income', 'spending\_score', 'family\_size', 'education\_encoded',

'employment\_years', 'credit\_score']

X = customer\_data[features]

y = customer\_data['will\_purchase']

# BƯỚC 3 & 4: Xây dựng và tối ưu mô hình

# (Sinh viên tự thực hiện)