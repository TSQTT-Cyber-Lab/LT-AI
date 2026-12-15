<!-- source: S58 | 01-BAI-GIANG/Slides-PDF/W10_Truc-quan-hoa-du-lieu.pdf -->
# [S58] W10_Truc-quan-hoa-du-lieu.pdf

TKRHƯOỜAN CGÔ NĐGẠ IN HGỌHCỆ T THHÁÔI NBGÌN THIN D ƯVÀƠ NBÁGN DẪN
TRƯỜNG ĐẠI HỌC THÁI BÌNH DƯƠNG
KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN
TRỰC QUAN HÓA DỮ LIỆU VỚI
MATPLOTLIB & SEABORN
TS. Phan Thanh Sơn, 0989.937.737, son.pt@tbd.edu.vn
Khánh Hoà, tháng 9 năm 2025
Khánh Hoà, tháng 9 năm 2025

Nội dung
Thực hành trực quan hóa
Giới thiệu Seaborn
Giới thiệu Matplotlib
Giới thiệu về trực quan hóa dữ liệu
2

01
GIỚI THIỆU VỀ TRỰC QUAN
HÓA DỮ LIỆU
3

Ý nghĩa của trực quan hóa
Định nghĩa
Trực quan hóa dữ liệu là quá trình chuyển đổi dữ liệu thành hình ảnh để dễ
dàng hiểu và phân tích. Giúp người dùng nhanh chóng nắm bắt thông tin.
| Lợi ích |     |     |     | Ví dụ ứng dụng |     |     |     |     |
| ------- | --- | --- | --- | -------------- | --- | --- | --- | --- |
Giúp phát hiện xu hướng, mẫu và  Trong  kinh  doanh  để  theo  dõi
| quan    | hệ  trong   | dữ  liệu.  | Dễ  dàng  |        |             |       |          |       |
| ------- | ----------- | ---------- | --------- | ------ | ----------- | ----- | -------- | ----- |
|         |             |            |           | doanh  | thu, trong  | khoa  | học  dữ  | liệu  |
| truyền  | đạt  thông  | tin  phức  | tạp  cho  |        |             |       |          |       |
để phân tích mô hình, trong y tế để
người không chuyên.
theo dõi sức khỏe bệnh nhân.
4

02
GIỚI THIỆU
MATPLOTLIB
5

Figure
| Figure  | là  khung  |     | tổng  | thể  | chứa  | tất  cả  | các  |
| ------- | ---------- | --- | ----- | ---- | ----- | -------- | ---- |
phần tử của biểu đồ. Có thể điều chỉnh kích
thước và bố cục của figure.
Axes
Các thành phần
Axes là vùng vẽ biểu đồ, chứa dữ liệu
của biểu đồ
|     | và  các  | phần  | tử  | như  | title,  | labels.  | Một  |
| --- | -------- | ----- | --- | ---- | ------- | -------- | ---- |
figure có thể chứa nhiều axes.
Title và Labels
Title là tiêu đề biểu đồ, labels là nhãn trục.
| Chúng  | giúp  | người  | xem  |     | hiểu  | ý  nghĩa  | của  |
| ------ | ----- | ------ | ---- | --- | ----- | --------- | ---- |
biểu đồ.
6

Các loại biểu đồ cơ bản
| Line Plot |     |     |     |     | Histogram |
| --------- | --- | --- | --- | --- | --------- |
Line plot là biểu đồ đường, dùng để  Histogram  là  biểu  đồ  tần  số,  dùng
thể hiện xu hướng của dữ liệu theo  để thể hiện phân phối của dữ liệu.
thời gian hoặc trục số.  Ví  dụ:  `plt.hist(data)`  vẽ  phân  phối
| Ví  dụ:  | `plt.plot(x,  | y)`  vẽ  | đường  | liên  | của dữ liệu. |
| -------- | ------------- | -------- | ------ | ----- | ------------ |
kết các điểm (x, y).
| Bar Chart |     |     |     |     | Scatter Plot |
| --------- | --- | --- | --- | --- | ------------ |
Bar chart là biểu đồ cột, dùng để so  Scatter plot là biểu đồ tán xạ, dùng để
sánh các giá trị của các nhóm.  thể hiện mối quan hệ giữa hai biến.
Ví  dụ:  `plt.bar(x,  y)`  vẽ  các  cột  với  Ví dụ: `plt.scatter(x, y)` vẽ các điểm (x, y).
chiều cao y tại vị trí x.
7

03
GIỚI THIỆU
SEABORN
8

Seaborn là gì
Định nghĩa
Seaborn là thư viện trực quan hóa dữ liệu cấp cao, xây dựng trên
01
Matplotlib. Giúp vẽ biểu đồ đẹp và phức tạp hơn một cách dễ dàng.
Lợi ích
02 Seaborn cung cấp nhiều kiểu biểu đồ đẹp và hữu ích, như
heatmap, pairplot. Dễ dàng tùy chỉnh và tích hợp với Pandas.
Ví dụ
Vẽ heatmap thể hiện ma trận tương quan của dữ liệu
03
bằng `sns.heatmap(data.corr())`.
9

Các loại biểu đồ phổ biến
02
01
03
Pairplot
Heatmap
|          |     |     |       |     |      | Pairplot  |     | là  biểu  | đồ  | thể  |     |     |     |
| -------- | --- | --- | ----- | --- | ---- | --------- | --- | --------- | --- | ---- | --- | --- | --- |
| Heatmap  |     | là  | biểu  | đồ  | thể  |           |     |           |     |      |     |     |     |
Boxplot
|       |      |       |           |       |     | hiện  | mối  | quan  | hệ     | giữa  |          |           |           |
| ----- | ---- | ----- | --------- | ----- | --- | ----- | ---- | ----- | ------ | ----- | -------- | --------- | --------- |
| hiện  | ma   | trận  | số  liệu  | dưới  |     |       |      |       |        |       |          |           |           |
|       |      |       |           |       |     |       |      |       |        |       | Boxplot  | là  biểu  | đồ  hộp,  |
|       |      |       |           |       |     | các   | cặp  | biến  | trong  | dữ    |          |           |           |
| dạng  | màu  | sắc.  | Dùng      |       | để  |       |      |       |        |       |          |           |           |
dùng để thể hiện phân bố
|      |       |        |       |       |     | liệu.  | Dùng  | để  | khám  | phá  |     |     |     |
| ---- | ----- | ------ | ----- | ----- | --- | ------ | ----- | --- | ----- | ---- | --- | --- | --- |
| thể  | hiện  | tương  | quan  | giữa  |     |        |       |     |       |      |     |     |     |
của dữ liệu theo nhóm.
dữ liệu.
các biến.
Ví dụ:
|                            |     |     |     |     |     | Ví  dụ:  | `sns.pairplot(data)`  |       |          |     |                            |     |     |
| -------------------------- | --- | --- | --- | --- | --- | -------- | --------------------- | ----- | -------- | --- | -------------------------- | --- | --- |
| Ví dụ:                     |     |     |     |     |     |          |                       |       |          |     | `sns.boxplot(x='group',    |     |     |
|                            |     |     |     |     |     | sẽ  vẽ   | các                   | biểu  | đồ  tán  | xạ  |                            |     |     |
| `sns.heatmap(data.corr(),  |     |     |     |     |     |          |                       |       |          |     | y='value', data=data)` sẽ  |     |     |
và phân phối của các cặp
| annot=True)` sẽ vẽ heatmap  |     |     |     |     |     |     |     |     |     |     | vẽ boxplot của dữ liệu  |     |     |
| --------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----------------------- | --- | --- |
biến.
| với giá trị tương quan. |     |     |     |     |     |     |     |     |     |     | theo nhóm. |     |     |
| ----------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------- | --- | --- |
10

04
THỰC HÀNH
TRỰC QUAN HÓA
11

Vẽ Histogram
Dùng Matplotlib vẽ biểu đồ phân phối tuổi của hành
khách Titanic.
Ví dụ: `plt.hist(df_titanic['age'].dropna(), bins=20)`
sẽ vẽ phân phối tuổi.
Vẽ biểu đồ
Thêm Title và Labels
phân phối tuổi
Thêm tiêu đề và nhãn trục cho biểu đồ.
Ví dụ: `plt.title('Phân phối tuổi của hành khách
Titanic')` và `plt.xlabel('Tuổi')`, `plt.ylabel('Số lượng')`.
Hiển thị biểu đồ
Hiển thị biểu đồ bằng lệnh `plt.show()` để xem kết quả.
12

Vẽ biểu đồ so sánh tỉ lệ sống sót
Vẽ Bar Chart
Dùng Matplotlib vẽ biểu đồ so sánh tỉ lệ sống sót giữa các hạng vé.
Ví dụ: `plt.bar(df_titanic['class'].unique(), df_titanic.groupby('class')['survived'].mean())`.
| Thêm Title và Labels |     |     |     | Hiển thị biểu đồ |     |     |     |     |     |
| -------------------- | --- | --- | --- | ---------------- | --- | --- | --- | --- | --- |
Thêm tiêu đề và nhãn trục cho biểu đồ.
|     |     |     |     | Hiển  | thị  | biểu  | đồ  | bằng  | lệnh  |
| --- | --- | --- | --- | ----- | ---- | ----- | --- | ----- | ----- |
Ví dụ: `plt.title('Tỉ lệ sống sót theo hạng
`plt.show()` để xem kết quả.
| vé')`  | và  | `plt.xlabel('Hạng  | vé')`,  |     |     |     |     |     |     |
| ------ | --- | ------------------ | ------- | --- | --- | --- | --- | --- | --- |
`plt.ylabel('Tỉ lệ sống sót')`.
13

Vẽ Heatmap thể hiện tương quan
Tính ma trận tương quan
Tính ma trận tương quan của dữ liệu bằng lệnh `corr_matrix =
01
df.corr()`.
Vẽ Heatmap
Dùng Seaborn vẽ heatmap thể hiện ma trận tương quan. Ví dụ:
02
`sns.heatmap(corr_matrix, annot=True)` sẽ vẽ heatmap với giá
trị tương quan.
Hiển thị biểu đồ
03 Hiển thị biểu đồ bằng lệnh `plt.show()` để xem kết quả.
14

Trực quan hóa dữ liệu Iris
02
01
03
Thêm Title
|     | Vẽ Pairplot |     |     |     | Thêm tiêu đề cho biểu đồ.  |     |     |     |     |     |
| --- | ----------- | --- | --- | --- | -------------------------- | --- | --- | --- | --- | --- |
Hiển thị biểu đồ
| Dùng  | Seaborn  |     | vẽ  pairplot  |     | Ví  dụ:  | `plt.title('Mối  | quan  |     |     |     |
| ----- | -------- | --- | ------------- | --- | -------- | ---------------- | ----- | --- | --- | --- |
Hiển thị biểu đồ bằng lệnh
| của dữ liệu Iris để tìm mối  |     |     |     |     | hệ giữa chiều dài và chiều  |     |     |               |          |      |
| ---------------------------- | --- | --- | --- | --- | --------------------------- | --- | --- | ------------- | -------- | ---- |
|                              |     |     |     |     |                             |     |     | `plt.show()`  | để  xem  | kết  |
| quan hệ giữa chiều dài và    |     |     |     |     | rộng của cánh hoa Iris')`.  |     |     |               |          |      |
quả.
| chiều  | rộng  | của  | cánh  | hoa.  |     |     |     |     |     |     |
| ------ | ----- | ---- | ----- | ----- | --- | --- | --- | --- | --- | --- |
Ví dụ: `sns.pairplot(df_iris)`
| sẽ  vẽ  | các  | biểu  | đồ  tán  | xạ  |     |     |     |     |     |     |
| ------- | ---- | ----- | -------- | --- | --- | --- | --- | --- | --- | --- |
và phân phối.
15

Hệ thống nội dung đã học
|     | 01  |     |            | 02  |     |         | 03  |     |     |           | 04  |     |     |
| --- | --- | --- | ---------- | --- | --- | ------- | --- | --- | --- | --------- | --- | --- | --- |
|     |     |     | Matplotlib |     |     | Seaborn |     |     |     | Thực hành |     |     |     |
Trực quan
hóa dữ liệu
|         |        |       | Matplotlib       |        | là    | Seaborn  |       | là   | thư  | Thực              | hành   |       | vẽ    |
| ------- | ------ | ----- | ---------------- | ------ | ----- | -------- | ----- | ---- | ---- | ----------------- | ------ | ----- | ----- |
| Trực    | quan   | hóa   |                  |        |       |          |       |      |      |                   |        |       |       |
|         |        |       |                  |        |       | viện     | cấp   |      | cao  |                   |        |       |       |
|         |        |       | thư viện cơ bản  |        |       |          |       |      |      | biểu              | đồ     | phân  |       |
| dữ      | liệu   | giúp  |                  |        |       |          |       |      |      |                   |        |       |       |
|         |        |       | để  vẽ           | các    | loại  | hơn,     | giúp  |      | vẽ   | phối              | tuổi,  |       | biểu  |
| chuyển  | đổi    | dữ    |                  |        |       |          |       |      |      |                   |        |       |       |
|         |        |       |                  |        |       | biểu     | đồ    | đẹp  | và   |                   |        |       |       |
|         |        |       | biểu             | đồ     | như   |          |       |      |      | đồ so sánh tỉ lệ  |        |       |       |
| liệu    | thành  | hình  |                  |        |       |          |       |      |      |                   |        |       |       |
|         |        |       | line             | plot,  | bar   | phức     | tạp   |      | hơn  | sống              | sót    |       | và    |
ảnh để dễ dàng
|       |     |       |             |     |     | một    | cách  |     | dễ   |          |     |        |      |
| ----- | --- | ----- | ----------- | --- | --- | ------ | ----- | --- | ---- | -------- | --- | ------ | ---- |
|       |     |       | chart,      |     |     |        |       |     |      | heatmap  |     |        | thể  |
| hiểu  | và  | phân  |             |     |     |        |       |     |      |          |     |        |      |
|       |     |       | histogram,  |     |     | dàng,  |       |     | như  | hiện     |     | tương  |      |
tích.
heatmap,
|     |     |     | scatter plot. |     |     |     |     |     |     | quan. |     |     |     |
| --- | --- | --- | ------------- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- |
pairplot.
16

Vẽ biểu đồ phân phối tuổi
Vẽ biểu đồ phân phối tuổi của hành khách
Titanic và so sánh tỉ lệ sống sót giữa các
hạng vé.
Bài tập về nhà
Vẽ heatmap
Vẽ heatmap thể hiện ma trận tương
quan của dữ liệu Titanic.
Trực quan hóa dữ liệu Iris
Trực quan hóa bộ dữ liệu Iris để tìm mối
quan hệ giữa chiều dài và chiều rộng của
các loại cánh hoa.
17

THANKS