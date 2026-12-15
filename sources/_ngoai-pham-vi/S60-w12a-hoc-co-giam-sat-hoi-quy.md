<!-- source: S60 | 01-BAI-GIANG/Slides-PDF/W12a_Hoc-co-giam-sat_Hoi-quy.pdf -->
# [S60] W12a_Hoc-co-giam-sat_Hoi-quy.pdf

TKRHƯOỜAN CGÔ NĐGẠ IN HGỌHCỆ T THHÁÔI NBGÌN THIN D ƯVÀƠ NBÁGN DẪN
TRƯỜNG ĐẠI HỌC THÁI BÌNH DƯƠNG
KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN
HỌC CÓ GIÁM SÁT - HỒI QUY
(REGRESSION)
TS. Phan Thanh Sơn, 0989.937.737, son.pt@tbd.edu.vn
Khánh Hoà, tháng 9 năm 2025
Khánh Hoà, tháng 9 năm 2025

Nội dung
Thực hành xây dựng
mô hình hồi quy
Đánh giá mô hình hồi quy
Hồi quy tuyến tính (Linear Regression)
Tổng quan về hồi quy
2

01
TỔNG QUAN
VỀ HỒI QUY
3

Định nghĩa hồi quy
02
01
03
Ý nghĩa thực tế
Hồi quy được ứng dụng
Ví dụ
Bài toán hồi quy
rộng rãi trong kinh tế, tài
| Hồi  quy                     | là  phương  | pháp  |        |           |      |     | Dựa  | trên  | dữ  liệu  | về  số  |
| ---------------------------- | ----------- | ----- | ------ | --------- | ---- | --- | ---- | ----- | --------- | ------- |
|                              |             |       | chính  | và  khoa  | học  | dữ  |      |       |           |         |
| dự đoán giá trị liên tục từ  |             |       |        |           |      |     | giờ  | học,  | dự  đoán  | điểm    |
liệu.
| dữ  liệu.  | Ví  dụ:  | dự  đoán  |     |     |     |     | thi của sinh viên. |     |     |     |
| ---------- | -------- | --------- | --- | --- | --- | --- | ------------------ | --- | --- | --- |
giá nhà từ diện tích.
4

Các loại hồi quy
Hồi quy tuyến tính
Hồi quy tuyến tính là mô hình dự đoán giá trị liên tục
01
dựa trên quan hệ tuyến tính giữa input và output.
Hồi quy phi tuyến tính
02 Hồi quy phi tuyến tính là mô hình dự đoán giá trị liên
tục dựa trên quan hệ không tuyến tính.
Ứng dụng
Hồi quy tuyến tính thường được sử dụng trong dự
03
đoán giá trị liên tục đơn giản.
5

02
HỒI QUY TUYẾN TÍNH
(LINEAR REGRESSION)
6

Định nghĩa
| Hồi  | quy  | tuyến  | tính  | tìm  | đường  | thẳng  | tốt  |
| ---- | ---- | ------ | ----- | ---- | ------ | ------ | ---- |
nhất phù hợp với dữ liệu.
Ví dụ: `y = ax + b`.
Mục tiêu
Ý tưởng hồi quy
|     | Mục  | tiêu  | là  tìm  | `a`  | và  `b`  | để  | giảm  |
| --- | ---- | ----- | -------- | ---- | -------- | --- | ----- |
tuyến tính
thiểu sai số giữa giá trị dự đoán và
thực tế.
Ví dụ
| Dựa  | trên  | dữ  | liệu  về  | diện  | tích  | nhà  | và  giá  |
| ---- | ----- | --- | --------- | ----- | ----- | ---- | -------- |
nhà, tìm đường thẳng phù hợp nhất.
7

Phương trình hồi quy tuyến tính
Phương trình
Phương trình hồi quy tuyến tính: `y = ax + b`. Trong đó, `a` là hệ số, `b` là
intercept.
Ý nghĩa Ví dụ
`a` thể hiện quan hệ giữa input Nếu `a = 2` và `b = 1`,
và output, `b` là giá trị khi input
thì `y = 2x + 1`.
bằng 0.
8

Huấn luyện mô hình hồi quy tuyến tính
02
01
03
Ví dụ
|                           |        |     |       | Sử  dụng  | Scikit-learn  |     | để    |                        |          |      |       |
| ------------------------- | ------ | --- | ----- | --------- | ------------- | --- | ----- | ---------------------- | -------- | ---- | ----- |
| Huấn luyện mô hình        |        |     |       |           |               |     |       | Đánh giá mô hình       |          |      |       |
|                           |        |     |       | huấn      | luyện         | mô  | hình  |                        |          |      |       |
| Huấn                      | luyện  | mô  | hình  |           |               |     |       | Đánh giá mô hình bằng  |          |      |       |
|                           |        |     |       | Linear    | Regression    |     | trên  |                        |          |      |       |
| bằng cách giảm thiểu sai  |        |     |       |           |               |     |       | các                    | chỉ  số  | như  | MAE,  |
dữ liệu Boston Housing.
| số  giữa  | giá  trị  | dự  | đoán  |     |     |     |     | MSE, R-squared. |     |     |     |
| --------- | --------- | --- | ----- | --- | --- | --- | --- | --------------- | --- | --- | --- |
và thực tế.
9

03
ĐÁNH GIÁ MÔ HÌNH
HỒI QUY
10

Các độ đo đánh giá
MAE (Mean Absolute Error) R-squared
MAE đo lường sai số tuyệt đối trung R-squared đo lường tỷ lệ biến động
bình giữa giá trị dự đoán và thực tế. của dữ liệu được mô hình giải thích.
Ví dụ: MAE = 2. Ví dụ: R-squared = 0.8.
MSE (Mean Squared Error) Ví dụ
MSE đo lường bình phương sai số Đánh giá mô hình dự đoán giá nhà
trung bình. Ví dụ: MSE = 4. bằng MAE, MSE và R-squared.
11

Ý nghĩa của các độ đo
MAE R-squared
MAE cho biết trung bình mỗi dự R-squared cho biết mô hình giải
đoán sai bao nhiêu. thích được bao nhiêu phần trăm
biến động của dữ liệu.
MSE Ví dụ
MSE cho biết trung bình mỗi dự Ví dụ: Một mô hình có MAE = 2,
đoán sai bao nhiêu khi tính bình MSE = 4 và R-squared = 0.8 là
phương. mô hình tốt.
12

04
THỰC HÀNH XÂY DỰNG
MÔ HÌNH HỒI QUY
13

Xây dựng mô hình dự đoán giá nhà
Chuẩn bị dữ liệu
Đọc dữ liệu từ file CSV. Ví dụ: `df = pd.read_csv('boston_housing.csv')`.
01
Chia tập dữ liệu
Chia dữ liệu thành tập huấn luyện và tập kiểm tra.
02
Ví dụ: `X_train, X_test, y_train, y_test = train_test_split(X, y,
test_size=0.2)`.
Huấn luyện mô hình
Huấn luyện mô hình Linear Regression trên tập huấn
03
luyện. Ví dụ: `model.fit(X_train, y_train)`.
14

Đánh giá mô hình
Đánh giá hiệu năng
Dự đoán trên tập test
Đánh giá mô hình bằng
Dự đoán giá nhà trên
MAE, MSE và R-
tập kiểm tra.
squared.
Ví dụ: `y_pred =
Ví dụ: `mae =
model.predict(X_test)`.
mean_absolute_error(y_
test, y_pred)`.
15

Bài tập: dự đoán điểm thi
Đánh giá mô hình
Chia tập dữ liệu
Đánh giá mô hình
Chuẩn bị dữ liệu
Chia dữ liệu thành Huấn luyện mô hình
bằng MAE, MSE
Đọc dữ liệu về số tập huấn luyện và
Huấn luyện mô
và R-squared.
giờ học và điểm tập kiểm tra. Ví dụ:
hình Linear
Ví dụ: `mse =
thi của sinh viên. `X_train, X_test,
Regression trên tập
mean_squared_er
Ví dụ: `df = y_train, y_test =
huấn luyện.
ror(y_test,
pd.read_csv('stud train_test_split(X, y,
Ví dụ:
y_pred)`.
ent_scores.csv')`. test_size=0.2)`.
`model.fit(X_train,
y_train)`.
16

Bài tập về nhà
Xây dựng mô
hình dự đoán
điểm thi
Thực hành xây
Xây dựng mô
dựng mô hình dự
hình dự đoán
đoán điểm thi của
giá nhà
sinh viên dựa trên
Thực hành xây
số giờ học.
dựng mô hình dự
đoán giá nhà từ dữ
liệu Boston
Housing.
17

THANKS