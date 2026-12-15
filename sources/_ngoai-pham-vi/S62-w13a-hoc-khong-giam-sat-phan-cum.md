<!-- source: S62 | 01-BAI-GIANG/Slides-PDF/W13a_Hoc-khong-giam-sat_Phan-cum.pdf -->
# [S62] W13a_Hoc-khong-giam-sat_Phan-cum.pdf

TKRHƯOỜAN CGÔ NĐGẠ IN HGỌHCỆ T THHÁÔI NBGÌN THIN D ƯVÀƠ NBÁGN DẪN
TRƯỜNG ĐẠI HỌC THÁI BÌNH DƯƠNG
KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN
HỌC KHÔNG GIÁM SÁT –
PHÂN CỤM (CLUSTERING)
TS. Phan Thanh Sơn, 0989.937.737, son.pt@tbd.edu.vn
Khánh Hoà, tháng 9 năm 2025
Khánh Hoà, tháng 9 năm 2025

Nội dung
Bài tập
Thực hành phân cụm
Thuật toán K-Means
Tổng quan về phân cụm
2

01
TỔNG QUAN VỀ
PHÂN CỤM
3

Định nghĩa phân cụm
Bài toán phân cụm
phân cụm là bài toán tìm các nhóm tự nhiên trong dữ liệu mà không
01
cần nhãn. Ví dụ: phân nhóm khách hàng dựa trên hành vi mua hàng.
Ý nghĩa thực tế
02 phân cụm giúp khám phá cấu trúc dữ liệu, phân khúc thị
trường, phân tích hình ảnh.
Ví dụ
Dựa trên dữ liệu về thu nhập và chi tiêu của khách
03
hàng, tìm các nhóm khách hàng có đặc điểm tương tự.
4
4

Các thuật toán phân cụm
02
01
03
Ý tưởng
|     |     |     |     | Ý  tưởng  | của  | K-Means  |     |     |     |     |     |
| --- | --- | --- | --- | --------- | ---- | -------- | --- | --- | --- | --- | --- |
Ví dụ
K-Means
|          |       |            |           | là  chọn  | số  cụm   | k,   | sau  |                             |     |          |       |
| -------- | ----- | ---------- | --------- | --------- | --------- | ---- | ---- | --------------------------- | --- | -------- | ----- |
| K-Means  |       | là  thuật  | toán      |           |           |      |      | Áp  dụng                    |     | K-Means  | trên  |
|          |       |            |           | đó  tìm   | các  tâm  | cụm  | để   |                             |     |          |       |
| phổ      | biến  | nhất,      | tìm  các  |           |           |      |      | dữ liệu Iris để tìm 3 loài  |     |          |       |
giảm thiểu khoảng cách
| tâm  | cụm  | để  phân  | nhóm  |     |     |     |     | hoa  | mà  | không  | cần  |
| ---- | ---- | --------- | ----- | --- | --- | --- | --- | ---- | --- | ------ | ---- |
từ các điểm đến tâm.
nhãn.
dữ liệu.
5
5

02
THUẬT TOÁN
K-MEANS
6

Cách hoạt động của K-Means
Quy trình
Quy trình của K-Means bao gồm: chọn số cụm k, khởi tạo tâm cụm, gán
nhãn cho các điểm, cập nhật tâm cụm, lặp lại cho đến khi hội tụ.
Ví dụ Lợi ích
Ví dụ: Áp dụng K-Means trên dữ K-Means đơn giản, dễ hiểu và
liệu Iris, khởi tạo 3 tâm cụm, gán
hiệu quả trong việc tìm các
nhãn cho các điểm, sau đó cập
nhóm tự nhiên.
nhật tâm cụm.
7
7

Định nghĩa
Elbow method là phương pháp chọn số
cụm k dựa trên tổng khoảng cách từ các
điểm đến tâm cụm.
Ví dụ
Lựa chọn số cụm
Ví dụ: Vẽ đồ thị tổng khoảng cách
(Elbow Method)
theo số cụm k, chọn số cụm khi đồ
thị xuất hiện "góc khuỷu".
Ý nghĩa
Elbow method giúp chọn số cụm phù hợp,
tránh chọn quá nhiều hoặc quá ít cụm.
8
8

03
THỰC HÀNH
PHÂN CỤM
9

Áp dụng K-Means trên dữ liệu Iris
Chuẩn bị dữ liệu
Đọc dữ liệu Iris từ file CSV. Ví dụ: `df = pd.read_csv('iris.csv')`.
01
Áp dụng K-Means
02 Áp dụng K-Means trên dữ liệu Iris mà không cần nhãn.
Ví dụ: `kmeans = KMeans(n_clusters=3).fit(df)`.
Kiểm tra kết quả
Kiểm tra kết quả phân cụm bằng cách so sánh với
03
nhãn thực tế. Ví dụ: `df['cluster'] = kmeans.labels_`.
10

Phân nhóm khách hàng
02
01
03
Áp dụng K-Means
|                  |     |     |     | Áp  dụng  | K-Means  | để  |                  |     |     |     |
| ---------------- | --- | --- | --- | --------- | -------- | --- | ---------------- | --- | --- | --- |
| Chuẩn bị dữ liệu |     |     |     |           |          |     | Kiểm tra kết quả |     |     |     |
phân nhóm khách hàng.
| Đọc dữ liệu về thu nhập  |     |     |     |     |     |     | Kiểm  | tra  kết  | quả  | phân  |
| ------------------------ | --- | --- | --- | --- | --- | --- | ----- | --------- | ---- | ----- |
Ví dụ: `kmeans =
| và  chi  | tiêu  | của  | khách  |     |     |     | nhóm  | bằng  | cách  | vẽ  |
| -------- | ----- | ---- | ------ | --- | --- | --- | ----- | ----- | ----- | --- |
KMeans(n_clusters=3).fi
| hàng.  |     |     |     |     |     |     | biểu đồ scatter plot.  |     |     |     |
| ------ | --- | --- | --- | --- | --- | --- | ---------------------- | --- | --- | --- |
t(df[['income',
| Ví dụ: `df =  |     |     |     |     |     |     | Ví dụ:  |     |     |     |
| ------------- | --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- |
'spending']])`.
| pd.read_csv('customer_ |     |     |     |     |     |     | `plt.scatter(df['income'],  |     |     |     |
| ---------------------- | --- | --- | --- | --- | --- | --- | --------------------------- | --- | --- | --- |
| data.csv')`.           |     |     |     |     |     |     | df['spending'],             |     |     |     |
c=kmeans.labels_)`.
11

Bài tập: Áp dụng K-Means để nén ảnh
Chuẩn bị dữ liệu
Đọc dữ liệu ảnh từ file. Ví dụ: `image = imread('image.jpg')`.
Áp dụng K-Means Kiểm tra kết quả
Áp dụng K-Means để nén ảnh, Kiểm tra kết quả nén ảnh bằng
giảm số lượng màu.
cách hiển thị ảnh.
Ví dụ: `kmeans =
Ví dụ:
KMeans(n_clusters=8).fit(image.
`plt.imshow(kmeans.cluster_cen
reshape(-1, 3))`.
ters_[kmeans.labels_].reshape(i
mage.shape))`.
12

Áp dụng K-Means trên dữ liệu Iris
Thực hành áp dụng K-Means trên dữ liệu
Iris để tìm 3 loài hoa mà không cần nhãn.
Phân nhóm khách hàng
Bài tập về nhà
Thực hành phân nhóm khách hàng
dựa trên thu nhập và chi tiêu.
Áp dụng K-Means để nén ảnh
Thực hành áp dụng K-Means để nén ảnh,
giảm số lượng màu.
13

THANKS