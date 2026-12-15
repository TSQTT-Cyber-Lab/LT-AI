<!-- source: S15 | 01-BAI-GIANG/LT AI_PDF/B10-Học Có Giám Sát - Phân Loại.pdf -->
# [S15] B10-Học Có Giám Sát - Phân Loại.pdf

TKRHƯOỜAN CGÔ NĐGẠ IN HGỌHCỆ T THHÁÔI NBGÌN THIN D ƯVÀƠ NBÁGN DẪN
TRƯỜNG ĐẠI HỌC THÁI BÌNH DƯƠNG
KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN
HỌC CÓ GIÁM SÁT-PHÂN LOẠI
(CLASSIFICATION)
TS. Phan Thanh Sơn, 0989.937.737, son.pt@tbd.edu.vn
Khánh Hoà, tháng 9 năm 2025
Khánh Hoà, tháng 9 năm 2025

Nội dung
Bài tập
Thực hành xây dựng mô hình phân loại
Đánh giá mô hình phân loại
Tổng quan về phân loại
2

01
TỔNG QUAN VỀ
PHÂN LOẠI
3

Bài toán phân loại
Phân loại là bài toán dự đoán nhãn rời rạc
từ dữ liệu. Ví dụ: phân loại email là spam
hay không spam.
Định nghĩa
Ý nghĩa thực tế
phân loại
Phân loại được ứng dụng rộng rãi
trong y tế, tài chính, marketing.
Ví dụ
Dựa trên dữ liệu về kích thước cánh hoa
và chiều dài đài hoa, dự đoán loài hoa
Iris.
4

Các thuật toán phân loại
Hồi quy logistic Cây quyết định
Hồi quy logistic là thuật toán Cây quyết định là thuật toán phân
phân loại dựa trên hàm loại dựa trên cây quyết định. Mỗi
logistic để dự đoán xác suất. nhánh đại diện cho một quyết định.
K-Nearest Neighbors (KNN) Ví dụ
KNN là thuật toán phân loại dựa trên Sử dụng hồi quy logistic để phân
láng giềng gần nhất. Dự đoán nhãn loại khả năng sống sót trên tàu
của điểm mới dựa trên láng giềng. Titanic.
5

02
ĐÁNH GIÁ MÔ HÌNH
PHÂN LOẠI
6

Các chỉ số đánh giá
Accuracy
Accuracy đo lường tỷ lệ dự đoán chính xác.
01
Ví dụ: Accuracy = 0.9 nghĩa là 90% dự đoán chính xác.
Precision
02 Precision đo lường tỷ lệ dự đoán dương đúng.
Ví dụ: Precision = 0.85.
Recall
Recall đo lường tỷ lệ thực tế dương được dự đoán
03
đúng. Ví dụ: Recall = 0.9.
7

Các chỉ số
| F1-score | F1-score  | là  trung  | bình  | hài  | hòa  | của  |
| -------- | --------- | ---------- | ----- | ---- | ---- | ---- |
đánh giá
precision và recall.
Ví dụ: F1-score = 0.87.
| Confusion  | Confusion                   | matrix  | là  ma  | trận  | thể  hiện  | số  |
| ---------- | --------------------------- | ------- | ------- | ----- | ---------- | --- |
| Matrix     | lượng dự đoán đúng và sai.  |         |         |       |            |     |
Ví dụ: Ma trận 2x2 cho phân loại nhị phân.
8

Ý nghĩa của các chỉ số
02
01
03
Precision
|     |          |     |     |     | Precision  | cho  | biết  | tỷ  lệ  |     |        |     |     |
| --- | -------- | --- | --- | --- | ---------- | ---- | ----- | ------- | --- | ------ | --- | --- |
|     | Accuracy |     |     |     |            |      |       |         |     | Recall |     |     |
dự đoán dương đúng.
| Accuracy             |     | cho   | biết  | tổng  |     |     |     |     | Recall                 | cho  | biết  | tỷ  lệ  |
| -------------------- | --- | ----- | ----- | ----- | --- | --- | --- | --- | ---------------------- | ---- | ----- | ------- |
| thể                  | mô  | hình  | dự    | đoán  |     |     |     |     | thực tế dương được dự  |      |       |         |
| chính xác bao nhiêu. |     |       |       |       |     |     |     |     | đoán đúng.             |      |       |         |
9

Ý nghĩa của các chỉ số
F1-score
F1-score cân bằng giữa precision và recall.
Confusion Matrix
Confusion matrix giúp hiểu chi tiết sai sót
của mô hình.
10

03
THỰC HÀNH XÂY DỰNG
MÔ HÌNH PHÂN LOẠI
11

Xây dựng mô hình phân loại hoa Iris
Chuẩn bị dữ liệu
Đọc dữ liệu Iris từ file CSV. Ví dụ: `df = pd.read_csv('iris.csv')`.
Chia tập dữ liệu Huấn luyện mô hình
Chia dữ liệu thành tập huấn Huấn luyện mô hình phân loại
luyện và tập kiểm tra.
bằng Logistic Regression.
Ví dụ: `X_train, X_test, y_train,
Ví dụ: `model =
y_test = train_test_split(X, y,
LogisticRegression().fit(X_train,
test_size=0.2)`.
y_train)`.
12

Đánh giá mô hình phân loại hoa iris
Đánh giá hiệu năng
Dự đoán trên tập test
| Dự  đoán                | nhãn  | trên  | tập  | Đánh giá mô hình bằng  |
| ----------------------- | ----- | ----- | ---- | ---------------------- |
| kiểm tra.               |       |       |      | accuracy, precision,   |
| Ví dụ: `y_pred =        |       |       |      | recall, F1-score.      |
| model.predict(X_test)`. |       |       |      | Ví dụ: `accuracy =     |
accuracy_score(y_test,
y_pred)`.
13

Xây dựng mô hình dự đoán khả năng sống sót
trên tàu Titanic
Chuẩn bị dữ liệu
Đọc dữ liệu Titanic từ file CSV.
01
Ví dụ: `df = pd.read_csv('titanic.csv')`.
Chia tập dữ liệu
Chia dữ liệu thành tập huấn luyện và tập kiểm tra.
02
Ví dụ: `X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)`.
Huấn luyện mô hình
Huấn luyện mô hình phân loại bằng KNN.
03
Ví dụ: `model = KNeighborsClassifier().fit(X_train, y_train)`.
14

Đánh giá mô hình dự đoán khả năng sống sót
Đánh giá hiệu
năng
Đánh giá mô hình
Dự đoán trên bằng accuracy,
precision, recall, F1-
tập test
score.
Dự đoán nhãn trên
Ví dụ: `precision =
tập kiểm tra.
precision_score(y_t
Ví dụ: `y_pred =
est, y_pred)`.
model.predict(X_test)
`.
15

So sánh Logistic Regression và KNN
So sánh hiệu quả của Logistic Regression và KNN
trên cùng dữ liệu. Ví dụ: So sánh accuracy của hai
mô hình.
So sánh hiệu quả So sánh Decision Tree
của các thuật toán So sánh hiệu quả của Decision Tree với hai
thuật toán trên. Ví dụ: So sánh F1-score của
Decision Tree.
Kết luận
Kết luận thuật toán nào hiệu quả hơn dựa trên
các chỉ số đánh giá.
16

04
BÀI TẬP
17

Xây dựng mô hình phân loại email spam
Chuẩn bị dữ liệu Huấn luyện mô hình
Huấn luyện mô hình phân loại bằng
Đọc dữ liệu email từ file CSV. Ví
Logistic Regression. Ví dụ: `model =
dụ: `df = pd.read_csv('emails.csv')`.
LogisticRegression().fit(X_train,
y_train)`.
Chia tập dữ liệu Đánh giá mô hình
Chia dữ liệu thành tập huấn luyện Đánh giá mô hình bằng accuracy,
và tập kiểm tra. Ví dụ: `X_train, precision, recall, F1-score. Ví dụ:
X_test, y_train, y_test = `recall = recall_score(y_test, y_pred)`.
train_test_split(X, y, test_size=0.2)`.
18

“
Bài tập về nhà
Xây Dựng Mô Hình Phân Loại Email Spam
Thực hành xây dựng mô hình phân loại
email spam dựa trên dữ liệu cho trước.
“
19

THANKS