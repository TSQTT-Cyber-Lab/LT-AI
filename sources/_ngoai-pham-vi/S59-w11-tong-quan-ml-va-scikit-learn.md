<!-- source: S59 | 01-BAI-GIANG/Slides-PDF/W11_Tong-quan-ML-va-Scikit-learn.pdf -->
# [S59] W11_Tong-quan-ML-va-Scikit-learn.pdf

TKRHƯOỜAN CGÔ NĐGẠ IN HGỌHCỆ T THHÁÔI NBGÌN THIN D ƯVÀƠ NBÁGN DẪN
TRƯỜNG ĐẠI HỌC THÁI BÌNH DƯƠNG
KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN
TỔNG QUAN VỀ MACHINE
LEARNING VÀ SCIKIT-LEARN
TS. Phan Thanh Sơn, 0989.937.737, son.pt@tbd.edu.vn
Khánh Hoà, tháng 9 năm 2025
Khánh Hoà, tháng 9 năm 2025

Nội dung
Thực hành
Giới thiệu Scikit-learn
Quy trình một dự án Machine Learning
Các khái niệm cơ bản về Machine Learning
machinelearningcoban.com/2016/12/26/introduce
2

01
CÁC KHÁI NIỆM CƠ BẢN
VỀ MACHINE LEARNING
3

Học có giám sát (Supervised Learning)
Định nghĩa
Học có giám sát là phương pháp ML sử dụng dữ liệu đã được gán nhãn để
huấn luyện mô hình. Mục tiêu là dự đoán output từ input.
| Ví dụ |     |     |     |     | Ứng dụng |     |     |     |     |
| ----- | --- | --- | --- | --- | -------- | --- | --- | --- | --- |
Dựa  trên  dữ  liệu  về  kích  thước  Thường được sử dụng trong dự
| nhà  và  | giá  nhà,  | huấn  | luyện  | mô  |       |      |            |          |      |
| -------- | ---------- | ----- | ------ | --- | ----- | ---- | ---------- | -------- | ---- |
|          |            |       |        |     | đoán  | giá  | trị  liên  | tục/hồi  | quy  |
hình để dự đoán giá nhà từ kích
|     |     |     |     |     | (regression)  |     | và  | phân  | loại  |
| --- | --- | --- | --- | --- | ------------- | --- | --- | ----- | ----- |
thước.
(classification).
4

Học không giám sát (Unsupervised Learning)
02
01
03
Ví dụ
|      |            |       |      |     | Phân  | cụm   | khách  | hàng     |         |          |       |     |       |
| ---- | ---------- | ----- | ---- | --- | ----- | ----- | ------ | -------- | ------- | -------- | ----- | --- | ----- |
|      | Định nghĩa |       |      |     |       |       |        |          |         | Ứng dụng |       |     |       |
|      |            |       |      |     | dựa   | trên  | hành   | vi  mua  |         |          |       |     |       |
| Học  | không      | giám  | sát  | là  |       |       |        |          | Thường  |          | được  | sử  | dụng  |
hàng mà không có nhãn
| phương pháp ML sử dụng  |     |     |     |     |     |     |     |     | trong  |     | phân  |     | cụm  |
| ----------------------- | --- | --- | --- | --- | --- | --- | --- | --- | ------ | --- | ----- | --- | ---- |
trước.
| dữ                           | liệu  không  | có  | nhãn.  |     |     |     |     |     | (clustering) và giảm chiều  |       |                  |     |     |
| ---------------------------- | ------------ | --- | ------ | --- | --- | --- | --- | --- | --------------------------- | ----- | ---------------- | --- | --- |
| Mục tiêu là tìm ra cấu trúc  |              |     |        |     |     |     |     |     | dữ                          | liệu  | (dimensionality  |     |     |
| và mẫu trong dữ liệu.        |              |     |        |     |     |     |     |     | reduction).                 |       |                  |     |     |
5

Học tăng cường (Reinforcement Learning)
Định nghĩa
Học tăng cường là phương pháp ML mà agent học cách hành động
01
trong môi trường để tối đa hóa phần thưởng.
Ví dụ
02 Robot học cách di chuyển trong môi trường để đạt tới đích
với ít lỗi nhất.
Ứng dụng
Thường được sử dụng trong tự động hóa và trò chơi.
03
6

02
QUY TRÌNH MỘT DỰ ÁN
MACHINE LEARNING
7

Nguồn dữ liệu
Dữ liệu có thể thu thập từ cơ sở dữ liệu,
API, web scraping hoặc file.
Ví dụ
Thu thập dữ liệu
Thu thập dữ liệu về giá nhà từ Zillow
API.
Kiểm tra dữ liệu
Kiểm tra dữ liệu thu thập được để đảm
bảo chất lượng và đầy đủ.
8

Tiền xử lý dữ liệu
Xử lý dữ liệu thiếu
Điền hoặc xoá dữ liệu thiếu để đảm bảo dữ liệu đầy đủ.
Chuẩn hóa dữ liệu Mã hóa dữ liệu
Chuẩn hóa dữ liệu để các Mã hóa dữ liệu phân loại thành
feature có cùng tỷ lệ.
số để phù hợp với mô hình.
9

Huấn luyện mô hình
02
01
03
Huấn luyện mô hình
Sử dụng dữ liệu huấn
Chọn mô hình Kiểm tra huấn luyện
luyện để huấn luyện mô
Chọn mô hình phù hợp Kiểm tra quá trình huấn
hình.
với bài toán (ví dụ: Linear luyện để đảm bảo mô
Regression cho hình học được.
regression).
10

Đánh giá mô hình
Chia tập dữ liệu
Chia dữ liệu thành tập huấn luyện và tập kiểm tra.
01
Đánh giá mô hình
02
Đánh giá mô hình trên tập kiểm tra để kiểm tra hiệu quả.
Các chỉ số đánh giá
03 Sử dụng các chỉ số như accuracy, precision, recall,
F1-score.
11

Lưu mô hình
| Lưu  | mô  hình  |     | đã  huấn  |     | luyện  |     | để  sử  | dụng  |
| ---- | --------- | --- | --------- | --- | ------ | --- | ------- | ----- |
sau này.
Triển khai mô hình
Triển khai mô hình
|     | Triển  | khai  | mô  | hình  |     | vào  | ứng  | dụng  |
| --- | ------ | ----- | --- | ----- | --- | ---- | ---- | ----- |
thực tế.
Theo dõi mô hình
| Theo  | dõi  | hiệu  | quả  | của  | mô  | hình  | trong  |     |
| ----- | ---- | ----- | ---- | ---- | --- | ----- | ------ | --- |
thực tế.
12

03
GIỚI THIỆU
SCIKIT-LEARN
13

API nhất quán
Định nghĩa
Scikit-learn cung cấp API nhất quán với các phương pháp `fit`,
01
`predict`, `transform`.
Ví dụ
02
Ví dụ: `model.fit(X_train, y_train)` để huấn luyện mô hình.
Lợi ích
03 Giúp việc sử dụng các mô hình trở nên dễ dàng và
thống nhất.
14

Chia tập dữ liệu
02
01
03
Ví dụ
`X_train, X_test, y_train,
Train_test_split Ứng dụng
y_test =
Hàm `train_test_split` chia Thường được sử dụng
train_test_split(X, y,
dữ liệu thành tập huấn để đánh giá mô hình.
test_size=0.2)` chia 20%
luyện và tập kiểm tra.
dữ liệu làm kiểm tra.
15

Import mô hình
Định nghĩa
Scikit-learn cung cấp nhiều mô hình sẵn sàng để import và sử dụng.
Ví dụ Ứng dụng
`from sklearn.linear_model Giúp nhanh chóng bắt đầu với
import LinearRegression` để
các mô hình khác nhau.
import mô hình Linear
Regression.
16

04
THỰC HÀNH
17

Ví dụ
Sử dụng `train_test_split` để chia dữ liệu
Iris. Ví dụ: `X_train, X_test, y_train, y_test
= train_test_split(X, y, test_size=0.2)`.
Chia tập Kiểm tra
dữ liệu Iris Kiểm tra kích thước của các tập dữ
liệu huấn luyện và kiểm tra.
Huấn luyện mô hình
Huấn luyện mô hình trên tập huấn
luyện và kiểm tra trên tập kiểm tra.
18

Import mô hình
02
01
03
Huấn luyện mô hình
Huấn luyện mô hình trên
Ví dụ Kiểm tra mô hình
dữ liệu huấn luyện. Ví dụ:
Import mô hình Linear Kiểm tra mô hình trên dữ
`model.fit(X_train,
Regression từ Scikit- liệu kiểm tra. Ví dụ:
y_train)`.
learn. Ví dụ: `from `model.score(X_test,
sklearn.linear_model y_test)`.
import
LinearRegression`.
19

Bài tập: dữ liệu dự đoán giá nhà
Đọc dữ liệu
Đọc dữ liệu về giá nhà từ file CSV.
01
Ví dụ: `df = pd.read_csv('house_prices.csv')`.
Tiền xử lý dữ liệu
02 Xử lý dữ liệu thiếu, chuẩn hóa dữ liệu và mã hóa dữ
liệu phân loại.
Chia tập dữ liệu
Chia dữ liệu thành tập huấn luyện và tập kiểm tra.
03
Ví dụ: `X_train, X_test, y_train, y_test =
train_test_split(X, y, test_size=0.2)`.
20

Bài tập: dữ liệu dự đoán giá nhà
Huấn luyện mô hình
Huấn luyện mô hình Linear
Regression trên dữ liệu huấn luyện.
Đánh giá mô hình
Đánh giá mô hình trên dữ liệu kiểm
tra và báo cáo hiệu quả.
21

Bài tập về nhà
Chia tập dữ liệu Iris
Thực hành chia tập dữ liệu Iris và huấn luyện mô hình.
| Import mô hình |     |              |         | Dữ liệu dự đoán giá nhà          |
| -------------- | --- | ------------ | ------- | -------------------------------- |
| Import         | mô  | hình         | Linear  | Đọc và chuẩn bị dữ liệu cho bài  |
| Regression     | và  | huấn  luyện  | trên    |                                  |
toán dự đoán giá nhà.
dữ liệu Iris.
22

THANKS