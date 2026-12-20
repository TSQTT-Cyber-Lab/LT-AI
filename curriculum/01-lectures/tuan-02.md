---
id: LEC-02
week: 2
title: "Bài giảng tuần 2: Pandas, trực quan hoá và Data Pipeline"
clos: [CLO2]
duration: "LT 2 giờ (100 phút) + TH 2 giờ (100 phút), quy ước 1 giờ = 1 tiết 50 phút"
sources: [S01, W19, W20, W21, W22, W23, W24, W25]
---

# Tuần 2 — Pandas, trực quan hoá và Data Pipeline

Ghi chú: tuần 1 đã dạy `ndarray`, vectorization, broadcasting, aggregation theo `axis` và boolean indexing trên NumPy (xem Tuần 1). Tuần này không dạy NumPy riêng; các ý đó được dùng lại trên bảng dữ liệu có tên cột. Học máy với scikit-learn (quy trình train/dev/test, overfitting, rò rỉ dữ liệu) được dạy ở Tuần 3; ở đây chỉ chuẩn bị dữ liệu.

Quy ước trích dẫn: `[S01, Module x.y]` trỏ tới mục của giáo trình S01 (bản Markdown không có số trang). `[W19]`, `[W20]` đã truy cập ngày 2026-12-16 (ngày ghi trong registry). `[W21]` đến `[W25]` đã mở trang gốc ngày 2026-12-17. Các ví dụ tính tay trong mục 4 dùng bảng giả lập nhỏ để sinh viên tự kiểm chứng kết quả; bộ dữ liệu thật của buổi thực hành là UCI Student Performance [W25].

## 1. Mục tiêu bài học
Sau buổi học, sinh viên có thể:
- Đọc file CSV bằng `pd.read_csv` và ghi bảng ra file bằng `DataFrame.to_csv` [W21] — *CLO2, Bloom 3*
- Tạo `DataFrame` và `Series` của pandas, xem nhanh dữ liệu bằng `head()`, `tail()`, `describe()`, và chọn cột, dòng bằng `loc`, `iloc` — *CLO2, Bloom 3*
- Nhận diện giá trị khuyết (`NaN`), đếm số lượng bằng `isna()`, và xử lý bằng `dropna()` hoặc `fillna()` với lý do rõ ràng — *CLO2, Bloom 3*
- Phát hiện ngoại lai bằng khoảng IQR và chuẩn hoá thang đo bằng z-score, kiểm tra kết quả bằng code — *CLO2, Bloom 3*
- Mô tả quy trình data pipeline từ dữ liệu thô đến bảng đặc trưng, gồm làm sạch, EDA và tạo đặc trưng — *CLO2, Bloom 2*
- Tạo ít nhất 2 đặc trưng mới từ các cột có sẵn và kiểm tra kết quả bằng code — *CLO2, Bloom 3*

## 2. Kiến thức tiên quyết
- NumPy: mảng, vectorization, boolean indexing, `axis` (xem Tuần 1). Pandas xây trên NumPy nên các ý này vẫn đúng với cột của `DataFrame`.
- Vector và ma trận ở mức trực giác [S01, Module 1.2]. Trung bình cộng và độ lệch chuẩn đã dùng trên NumPy (xem Tuần 1, phần aggregation).
- Python cơ bản: sinh viên đã đạt bài kiểm tra đầu vào (xem Tuần 1). Sinh viên chưa đạt cần tự học bổ sung trước buổi này.

## 3. Nội dung

### 3.1 Đọc và ghi dữ liệu
Pandas đọc file văn bản chủ yếu bằng `read_csv`, được trang chính thức mô tả là công cụ chính để đọc file văn bản [W21, mục "CSV & text files"]. Ghi ngược lại bằng `to_csv` cho `DataFrame` và `Series` [W21, mục "Writing out data"]. Khi không chắc dấu phân cách của file, có thể để pandas tự dò bằng `sep=None` cùng `engine="python"` [W21, mục "Automatically "sniffing" the delimiter"].

```python
import pandas as pd

df_doc = pd.read_csv("student-mat.csv", sep=None, engine="python")  # sep=None: tự dò dấu phân cách
df_doc.head()                              # kiểm tra 5 dòng đầu sau khi đọc
df_doc.to_csv("ban_sao.csv", index=False)  # ghi ra file; index=False: không ghi cột chỉ số
```

Bộ dữ liệu của buổi thực hành là UCI Student Performance, giấy phép CC BY 4.0. Trang gốc ghi bộ dữ liệu có 649 instance và file `student-mat.csv` nằm trong `student.zip` [W25]. Trang gốc không ghi số dòng riêng của `student-mat.csv`, nên sinh viên tự đo bằng `len(df)` và không dùng con số cố định trong bài. Trang gốc cũng ghi bộ này không có giá trị khuyết [W25]. Vì vậy, khi luyện làm sạch trên bộ này, sinh viên cần kiểm tra và ghi nhận kết quả `isna().sum()`; nếu cần luyện xử lý khuyết, giảng viên tạo khuyết nhân tạo và ghi rõ trong đề.

### 3.2 DataFrame: bảng dữ liệu có tên cột
Pandas cung cấp hai cấu trúc chính: `Series` (một cột có chỉ số) và `DataFrame` (bảng gồm nhiều cột). Một `DataFrame` có thể tạo từ một dict mà khoá là tên cột và giá trị là danh sách các giá trị của cột đó [W19, mục "Object creation"].

Sau khi tạo bảng, các lệnh xem nhanh là `df.head()` và `df.tail(3)` để xem đầu và cuối bảng; `df.describe()` tóm tắt thống kê của dữ liệu [W19, mục "Viewing data"].

Chọn cột theo tên bằng `df["A"]` (trả về `Series`) hoặc `df[["B", "A"]]` (trả về `DataFrame`). Chọn theo nhãn dòng và cột bằng `df.loc[...]`; chọn theo vị trí bằng `df.iloc[...]`, tương tự cắt lát trong Python [W19, mục "Selection by label" và "Selection by position"]. Khi cắt theo nhãn bằng `loc`, cả hai đầu mút đều được bao gồm, khác với `iloc` [W19, mục "Selection by label"].

Các ví dụ trong mục 4 dùng bảng `df` dưới đây:

```python
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Khang"],
    "diem_toan": [7.5, np.nan, 8.0, 4.5, np.nan, 6.0],
    "gio_hoc": [10, 6, np.nan, 3, 8, 5],
})
df.head()          # xem 5 dòng đầu
df["diem_toan"]    # chọn một cột -> Series
df.loc[0:2, ["ten", "diem_toan"]]  # nhãn: gồm cả dòng 2
df.iloc[0:2, 0:2]  # vị trí: không gồm dòng 2
```

### 3.3 Giá trị khuyết và cách xử lý
Với kiểu dữ liệu NumPy, `np.nan` biểu diễn giá trị thiếu và mặc định không được tính trong các phép toán [W19, mục "Missing data"]. Pandas dùng các giá trị thiếu khác nhau theo kiểu dữ liệu: `NaN` cho kiểu NumPy, `NaT` cho ngày giờ, và `NA` cho một số kiểu chuyên biệt [W20, mục "Values considered “missing”"]. Hai lệnh phát hiện là `isna()` và `notna()`; `isna()` cũng coi `None` là giá trị thiếu [W20, mục "Values considered “missing”"].

Hai cách xử lý chính:
- `dropna()` bỏ các dòng hoặc cột có giá trị thiếu [W20, mục "Dropping missing data"].
- `fillna(value)` thay giá trị thiếu bằng giá trị không thiếu, và có thể truyền dict để điền theo từng cột [W20, mục "Filling by value"].

Khi lấy tổng, các giá trị `NA` hoặc rỗng được coi là 0. Khi tính độ lệch chuẩn, `Series.std()` và `DataFrame.std()` của pandas bỏ qua giá trị thiếu mặc định, trong khi `numpy.std()` trả về `nan` nếu đầu vào có `nan` [W20, mục "Calculations with missing data"]. Điều này khác với NumPy đã học ở Tuần 1.

Trung bình trên các giá trị không thiếu được tính theo công thức sau, với $m$ là số giá trị không thiếu:

$$
\bar{x}=\frac{1}{m}\sum_{i\in\text{đã biết}} x_i
$$

Trong đó: $\bar{x}$ là trung bình; $m$ là số giá trị không thiếu; $x_i$ là các giá trị đã biết. Đây là hệ quả của quy tắc bỏ qua giá trị thiếu trong thống kê mô tả [W20, mục "Calculations with missing data"]. Công thức này giống công thức trung bình cộng ở Tuần 1, chỉ khác ở mẫu số là $m$ thay vì $n$.

### 3.4 Làm sạch dữ liệu: ngoại lai và chuẩn hoá thang đo
Làm sạch dữ liệu gồm xử lý giá trị khuyết, điều chỉnh hoặc loại bỏ điểm ngoại lai (outliers), và chuẩn hoá thang đo [S01, Module 1.2]. Giáo trình chỉ nêu tên các việc này; quy tắc cụ thể dưới đây lấy từ tài liệu pandas và scikit-learn.

**Ngoại lai theo khoảng IQR.** Gọi $Q_1$ và $Q_3$ là phân vị 25% và 75% của cột. Pandas tính phân vị với $0 \le q \le 1$ và mặc định $q=0{,}5$. Với `DataFrame.quantile(q)`, khi `q` là số thực, kết quả là một `Series` các phân vị theo cột [W23]. Với `Series.quantile(q)`, kết quả là một số vô hướng [Cần bổ sung tài liệu: trang gốc pandas của `Series.quantile`]. Phép nội suy mặc định là tuyến tính (`interpolation='linear'`) [W23]. Khoảng tứ phân vị là $\text{IQR}=Q_3-Q_1$. Quy ước thường dùng: giá trị nhỏ hơn $Q_1-1{,}5\cdot\text{IQR}$ hoặc lớn hơn $Q_3+1{,}5\cdot\text{IQR}$ được coi là ngoại lai [Cần bổ sung tài liệu: nguồn cho hệ số 1,5 của quy tắc IQR].

$$
x \text{ là ngoại lai} \iff x < Q_1-1{,}5\cdot\text{IQR} \quad \text{hoặc} \quad x > Q_3+1{,}5\cdot\text{IQR}
$$

Trong đó: $x$ là một giá trị của cột; $Q_1$, $Q_3$ là phân vị 25% và 75%; $\text{IQR}=Q_3-Q_1$ là khoảng tứ phân vị. Ví dụ tính chi tiết nằm ở Ví dụ 4.

**Chuẩn hoá z-score.** `StandardScaler` của scikit-learn biến đổi mỗi giá trị theo công thức:

$$
z=\frac{x-\mu}{\sigma}
$$

Trong đó: $x$ là giá trị gốc; $\mu$ là trung bình và $\sigma$ là độ lệch chuẩn của tập được dùng để `fit`; $\sigma$ được tính với mẫu số $n$ (ddof = 0), tương đương `numpy.std(x, ddof=0)` [W24, mục "Formula"]. Quy trình: `fit` tính $\mu$ và $\sigma$ trên dữ liệu huấn luyện; `transform` áp dụng cùng $\mu$, $\sigma$ cho dữ liệu khác [W24, mục "fit/transform"]. Chi tiết chia tập train/test và rủi ro rò rỉ dữ liệu thuộc Tuần 3. Nếu tự tính z-score bằng `Series.std()` của pandas, cần kiểm tra tham số `ddof` để khớp với cách của scikit-learn [Cần bổ sung tài liệu: trang chính thức pandas về tham số ddof của `std()`].

Sơ đồ quy trình được giáo trình mô tả thành ba bước: làm sạch, EDA và tạo đặc trưng [S01, Module 1.2].

```mermaid
flowchart LR
  RAW["Đọc CSV -> DataFrame thô"] --> CLEAN["Làm sạch: giá trị khuyết, ngoại lai (IQR), thang đo (z-score)"]
  CLEAN --> EDA["EDA: phân phối, tương quan, biểu đồ"]
  EDA --> FE["Feature Engineering: tạo đặc trưng mới"]
  FE --> OUT["Bảng đặc trưng cho mô hình (Tuần 3)"]
```

### 3.5 EDA và trực quan hoá
EDA (phân tích dữ liệu khám phá) khảo sát phân phối từng biến, tương quan giữa các thuộc tính và rút ra nhận định qua biểu đồ [S01, Module 1.2]. Giáo trình nêu Matplotlib và Seaborn cho việc này [S01, Module 1.2]. Các ví dụ dưới đây dùng hàm vẽ của pandas.

Pandas vẽ histogram bằng `df.plot.hist()` (hoặc `df.plot(kind="hist")`) và boxplot bằng `df.plot.box()` (hoặc `df.plot(kind="box")`) [W22, mục "Other plots", "Histograms" và "Box plots"]. Khi vẽ, các giá trị thiếu của từng cột bị bỏ qua [W22, mục "Plotting with missing data"].

```python
import matplotlib.pyplot as plt

df["diem_toan"].plot.hist(bins=4)   # phân phối điểm toán; 2 ô thiếu bị bỏ khi vẽ
plt.show()
df["gio_hoc"].plot.box()            # boxplot giờ học: trung vị và khoảng tứ phân vị
plt.show()
```

Với bảng `df` ở mục 3.2, histogram của `diem_toan` dựa trên 4 giá trị đã biết (7,5; 8,0; 4,5; 6,0). Histogram cho biết hình dạng phân phối; boxplot cho biết trung vị và khoảng tứ phân vị.

Trang "Plotting" của pandas minh hoạ vẽ đường trực tiếp từ `DataFrame` bằng `df.plot()`, và dùng `plt.legend(loc='best')` để đặt chú giải [W19, mục "Plotting"]. Mỗi cột thành một đường, trục hoành là chỉ số dòng. Kiểu biểu đồ này chỉ cho thấy thứ tự dòng, không thay thế được histogram khi cần xem phân phối:

```python
df[["diem_toan", "gio_hoc"]].plot()   # mỗi cột là một đường, trục hoành là chỉ số dòng
plt.legend(loc="best")                 # đặt chú giải ở vị trí tốt nhất
plt.show()                             # hiển thị hình
```

Tuần này không dạy biểu đồ tương quan (ma trận hệ số tương quan, heatmap). Phần này để sang tuần sau khi có nguồn đã mở trang gốc.

### 3.6 Feature Engineering
Feature Engineering là biến đổi dữ liệu thô thành đặc trưng đầu vào giàu thông tin hơn, và giáo trình nhấn mạnh việc này cải thiện trực tiếp chất lượng học của mô hình [S01, Module 1.2]. Với bảng pandas, đặc trưng mới thường là cột được tính từ các cột có sẵn, ví dụ tỉ lệ hoặc tích của hai cột.

Trang "Setting" của pandas minh hoạ gán cột mới bằng `df["F"] = s1`: vế trái là tên cột mới đặt trong dấu ngoặc vuông, vế phải là một `Series`. Pandas ghép dữ liệu theo chỉ số (index) của bảng chứ không theo vị trí dòng [W19, mục "Setting"]. Ghép hai ý này cho cột đặc trưng tính từ cột có sẵn; `df["ten_cot"]` là `Series` của cột, và `/`, `*` là phép toán theo từng dòng:

```python
df["khieu_nai_moi_thang"] = df["so_khieu_nai"] / df["so_thang"]   # tỉ lệ: cột tử chia cột mẫu, theo từng dòng
df["tong_chi_tieu"] = df["phi_thang"] * df["so_thang"]            # tích: hai cột nhân theo từng dòng
```

Trong đó: `df["so_khieu_nai"]` là `Series` chứa số khiếu nại của mọi dòng; dấu `/` chia từng phần tử của hai `Series` theo chỉ số dòng; vế trái tạo cột mới `khieu_nai_moi_thang`. Ý tưởng phép toán theo phần tử đã học ở Tuần 1 trên NumPy. Trang "Operations" của pandas minh hoạ phép toán giữa `DataFrame` và `Series` bằng `df.sub(s, axis="index")` [W19, mục "Operations"], nhưng ví dụ chia hoặc nhân giữa hai cột cụ thể chưa có trong trang đã mở:

[Cần bổ sung tài liệu: trang chính thức pandas về phép chia và nhân theo phần tử giữa hai cột Series]

Yêu cầu của lab là mỗi đặc trưng phải có cơ sở nghiệp vụ và phải chứng minh được tác động đến mô hình, phần này ở Tuần 3 [S01, Chương 1, Bài thực hành].

## 4. Ví dụ minh hoạ

### Ví dụ 1 — Đếm và điền giá trị khuyết trên bảng điểm
**Đề:** Bảng `df` (ở mục 3.2) có 6 sinh viên, cột `diem_toan` và `gio_hoc` có giá trị thiếu. Đếm số giá trị thiếu mỗi cột, tính điểm toán trung bình trên các giá trị đã biết, rồi điền giá trị thiếu của `diem_toan` bằng trung bình đó.

**Lời giải:**
- Bước 1 — đếm: `pd.isna(df)` tạo mặt nạ bool cho từng ô [W19, mục "Missing data"]; `isna()` là hàm phát hiện giá trị thiếu [W20, mục "Values considered “missing”"]. Cộng mặt nạ theo cột (`.sum()`) cho `diem_toan` = 2 (Bình, Hà) và `gio_hoc` = 1 (Chi). Bước cộng theo cột không có trong hai trang đã mở [Cần bổ sung tài liệu: trang chính thức pandas cho `isna().sum()`].
- Bước 2 — trung bình: `df["diem_toan"].mean()` bỏ qua hai giá trị thiếu. Tổng các điểm đã biết là $7{,}5+8{,}0+4{,}5+6{,}0=26$, với $m=4$ giá trị, nên $\bar{x}=26/4=6{,}5$. Đây là kết quả của quy tắc bỏ qua giá trị thiếu trong thống kê mô tả [W20, mục "Calculations with missing data"].
- Bước 3 — điền: `df["diem_toan"] = df["diem_toan"].fillna(6.5)`. Hai điểm thiếu của Bình và Hà thành 6,5, còn các điểm khác không đổi. Hàm `fillna()` thay giá trị thiếu bằng giá trị không thiếu [W20, mục "Filling by value"].

**Nhận xét:** ví dụ này cho thấy hai việc: đếm trước khi xử lý, và chọn cách xử lý có lý do. Điền trung bình giữ được số dòng nhưng coi mọi ô thiếu đều có cùng một giá trị; việc đánh giá tác động của cách điền này đến mô hình thuộc Tuần 3.

### Ví dụ 2 — So sánh dropna() và fillna() trên cột điểm toán
**Đề:** Với cột `diem_toan` của `df` ở Ví dụ 1, so sánh số dòng còn lại khi dùng `dropna()` trên toàn bảng và khi điền 6,5 bằng `fillna()`.

**Lời giải:**
- Bước 1: `df.dropna()` giữ các dòng không có giá trị thiếu nào. Các dòng có thiếu là Bình (điểm toán), Chi (giờ học) và Hà (điểm toán). Còn lại 3 dòng: An, Dũng, Khang [W20, mục "Dropping missing data"].
- Bước 2: `df[["diem_toan"]].fillna(6.5)` không bỏ dòng nào, giữ đủ 6 dòng và thay hai ô thiếu của cột điểm toán bằng 6,5 [W20, mục "Filling by value"].
- Bước 3: kết luận: số dòng còn lại là 3 (dropna toàn bảng) và 6 (fillna trên cột). Lựa chọn phụ thuộc vào tỉ lệ dòng thiếu và ý nghĩa của cột. Vì `dropna()` trên toàn bảng loại cả Chi (thiếu giờ học, không phải điểm toán), bước làm sạch nên đặt theo từng cột khi cần.

**Nhận xét:** ví dụ này cho thấy `dropna()` nhạy với phạm vi cột được xét. Trong lab, sinh viên phải ghi lý do cho từng cột, không chọn một cách chung cho mọi cột.

### Ví dụ 3 — Dự đoán khách rời bỏ dịch vụ (bối cảnh Việt Nam)
**Đề:** Một công ty viễn thông muốn dự đoán khách hàng có khả năng rời bỏ dịch vụ (churn). Bảng giả lập 4 khách có các cột `so_thang` (số tháng đã dùng), `so_khieu_nai` (số lần khiếu nại) và `phi_thang` (phí hàng tháng, nghìn đồng):

```python
churn = pd.DataFrame({
    "so_thang":     [12, 24, 0, 6],
    "so_khieu_nai": [3, 2, 1, 0],
    "phi_thang":    [150, 200, 90, 120],
})
```

Hãy tạo hai đặc trưng: `khieu_nai_moi_thang = so_khieu_nai / so_thang` và `tong_chi_tieu = phi_thang * so_thang`.

**Lời giải:**
- Bước 1: bối cảnh. Đề bài dùng dữ liệu giả lập, không phải dữ liệu khách hàng thật. Bài thực hành của giáo trình cũng nêu dự đoán khách rời bỏ dịch vụ (Churn Prediction) như một bài toán bảng [S01, Chương 1, Bài thực hành].
- Bước 2: tính đặc trưng. Với khách 1, `khieu_nai_moi_thang` = 3/12 = 0,25 và `tong_chi_tieu` = 150 × 12 = 1 800. Khách 2: 2/24 ≈ 0,083 và 200 × 24 = 4 800. Khách 4: 0/6 = 0 và 120 × 6 = 720. Khách 3 có `so_thang = 0` (khách mới), nên `khieu_nai_moi_thang` không xác định, còn `tong_chi_tieu` = 90 × 0 = 0.
- Bước 3: kiểm tra trước khi dùng đặc trưng. `(churn["so_thang"] == 0).sum()` cho 1, nghĩa là có một dòng có mẫu số bằng 0. Cần quyết định xử lý dòng này (loại dòng, hoặc thay bằng một giá trị đã chọn và ghi lý do). [Cần bổ sung tài liệu: trang chính thức pandas về kết quả phép chia cho 0]

**Nhận xét:** ví dụ kết hợp ba việc của tuần này: đọc và kiểm tra dữ liệu, xử lý trường hợp đặc biệt, và tạo đặc trưng có cơ sở nghiệp vụ. Khi tỉ lệ khiếu nại trên mỗi tháng không xác định với khách mới, đặc trưng này không so sánh được với các khách khác nếu chưa xử lý.

### Ví dụ 4 — Tìm ngoại lai bằng khoảng IQR
**Đề:** Cho bảng `df_diem = pd.DataFrame({"diem": [7, 6, 8, 2, 9, 7, 8]})`. Dùng quy tắc IQR để tìm giá trị ngoại lai của cột `diem`.

**Lời giải:**
- Bước 1: sắp xếp các giá trị: 2, 6, 7, 7, 8, 8, 9 (n = 7). Với `quantile(0.25)` và nội suy tuyến tính [W23], vị trí là 0,25 × (7 − 1) = 1,5, nằm giữa giá trị thứ hai (6) và thứ ba (7), nên $Q_1 = 6{,}5$. Với `quantile(0.75)`, vị trí là 4,5, nằm giữa giá trị thứ năm (8) và thứ sáu (8), nên $Q_3 = 8$.
- Bước 2: $\text{IQR} = 8 - 6{,}5 = 1{,}5$. Ngưỡng dưới là $6{,}5 - 1{,}5 \times 1{,}5 = 4{,}25$; ngưỡng trên là $8 + 1{,}5 \times 1{,}5 = 10{,}25$.
- Bước 3: so sánh từng giá trị với hai ngưỡng. Giá trị 2 nhỏ hơn 4,25 nên là ngoại lai. Các giá trị 6 đến 9 nằm trong khoảng [4,25; 10,25].

**Nhận xét:** quy tắc chỉ đánh dấu giá trị ngoại lai, không tự động quyết định loại bỏ. Với điểm 2, cần xem lại bản ghi nhập liệu hoặc ý nghĩa thực tế trước khi loại; việc này được ghi rõ trong báo cáo của lab.

## 5. Lỗi thường gặp và hiểu lầm

| Hiểu lầm | Thực tế | Cách nhận biết |
|---|---|---|
| `None` và `NaN` là hai thứ khác nhau khi kiểm tra thiếu | `isna()` và `notna()` đều coi `None` là giá trị thiếu [W20, mục "Values considered “missing”"] | `df.isna()` trên cột có `None` vẫn trả về `True` |
| Tổng của cột toàn giá trị thiếu là thiếu | Khi lấy tổng, giá trị `NA` được coi là 0 nên `pd.Series([np.nan]).sum()` cho `0.0` [W20, mục "Calculations with missing data"] | Kết quả 0 bất thường khi cột đầy `NaN` |
| `pandas.std()` và `numpy.std()` cho kết quả giống nhau khi có NaN | Pandas bỏ qua NaN mặc định; NumPy trả về `nan` [W20, mục "Calculations with missing data"] | So sánh hai kết quả trên cùng một mảng có NaN |
| `dropna()` luôn là cách an toàn | Bỏ dòng có thể mất nhiều dữ liệu, như Ví dụ 2 cho thấy (6 dòng còn 3) [W20, mục "Dropping missing data"] | Đếm số dòng trước và sau khi gọi `dropna()` |
| `fillna(giá_trị)` điền đúng mọi cột | Khi truyền một giá trị, mọi ô thiếu đều bị điền giống nhau; muốn điền khác nhau theo cột phải truyền dict [W20, mục "Filling by value"] | Kiểm tra `isna().sum()` sau khi điền |
| Ngoại lai là giá trị phải loại bỏ | Quy tắc IQR chỉ đánh dấu giá trị nằm ngoài ngưỡng; quyết định loại hay giữ cần dựa trên ý nghĩa dữ liệu (Ví dụ 4) [W23] | Đối chiếu giá trị được đánh dấu với bản ghi gốc |
| Đặc trưng tính bằng phép chia luôn hợp lệ | Khi mẫu số có thể bằng 0 (ví dụ `so_thang = 0`), cần đếm và xử lý trước khi dùng đặc trưng (xem Ví dụ 3) [Cần bổ sung tài liệu: trang chính thức pandas về phép chia cho 0] | `(df["so_thang"] == 0).sum() > 0` |

## 6. Tóm tắt
- `read_csv` đọc file văn bản thành `DataFrame`; `to_csv` ghi ngược lại [W21].
- `DataFrame` là bảng có tên cột; tạo từ dict, xem bằng `head()`, `describe()`, chọn bằng `loc` (nhãn, gồm cả đầu mút) hoặc `iloc` (vị trí) [W19].
- Giá trị thiếu là `NaN` (kiểu NumPy), `NaT` (ngày giờ) hoặc `NA`; đếm bằng `isna().sum()`; xử lý bằng `dropna()` hoặc `fillna()`, và phải chọn theo lý do [W20].
- Thống kê của pandas bỏ qua NaN mặc định, khác NumPy; cần ghi nhớ khi chuyển đổi giữa hai thư viện [W20].
- Ngoại lai theo IQR dùng `quantile` [W23]; z-score theo công thức $z=(x-\mu)/\sigma$ với $\mu$, $\sigma$ lấy từ tập dùng để `fit` [W24].
- Data pipeline gồm làm sạch, EDA, và tạo đặc trưng; mỗi bước phải có lý do và kết quả kiểm tra được [S01, Module 1.2].
- Phép chia/nhân theo phần tử giữa hai cột còn chờ nguồn bổ sung (xem mục 3.6).

## 7. Câu hỏi ôn tập
1. Giải thích vì sao `df["x"].mean()` với `x = [1, NaN, 3]` cho kết quả 2,0 chứ không phải 4/3, và nêu lệnh đếm số giá trị thiếu của cột `x`. *(CLO2 · Bloom 2)*
2. Giải thích khác nhau giữa `loc` và `iloc` khi cắt dòng 0 đến 2 trên `df` ở mục 3.2. Trong mỗi trường hợp, dòng 2 có nằm trong kết quả không? *(CLO2 · Bloom 2)*
3. Với bảng `df` ở Ví dụ 1, viết lệnh điền `gio_hoc` bằng giá trị trung bình của cột đó và kiểm tra bằng `isna().sum()`. *(CLO2 · Bloom 3)*
4. Trong Ví dụ 2, viết `fillna` theo dict để điền đồng thời `diem_toan` bằng 6,5 và `gio_hoc` bằng trung bình của cột. Kết quả có còn giá trị thiếu không? *(CLO2 · Bloom 3)*
5. Một cột có 10 000 dòng, trong đó 3 000 dòng là `NaN`. Bạn sẽ chọn `dropna()` hay `fillna()`? Nêu hai lý do dựa trên tỉ lệ dữ liệu bị mất và ý nghĩa của cột. *(CLO2 · Bloom 3)*
6. Viết đoạn code tạo đặc trưng `khieu_nai_moi_thang` cho bảng `churn` ở Ví dụ 3, xử lý trường hợp `so_thang = 0` bằng cách loại dòng hoặc thay bằng một giá trị. Giải thích lựa chọn của bạn. *(CLO2 · Bloom 3)*
7. Trong Ví dụ 4, thay giá trị 2 bằng 6 rồi áp dụng quy tắc IQR: tính lại $Q_1$, $Q_3$, IQR (bằng tay hoặc bằng `quantile`) và khoảng $[Q_1-1{,}5\cdot\text{IQR};\ Q_3+1{,}5\cdot\text{IQR}]$, sau đó cho biết cột `diem` còn giá trị ngoại lai nào không. *(CLO2 · Bloom 3)*

Xem Tuần 3 cho câu hỏi về rò rỉ dữ liệu khi điền khuyết trước khi chia tập train/test.

## 8. Tài liệu tham khảo
- [S01] Giáo trình *Làm chủ AI: Từ cơ bản đến nâng cao*, Chương 1, Module 1.2 (Toán học, Python và xử lý dữ liệu), Chương 1 mục bài thực hành. Bản Markdown không có số trang.
- [W19] pandas User Guide, "10 minutes to pandas", truy cập 2026-12-16. URL: https://pandas.pydata.org/docs/user_guide/10min.html
- [W20] pandas User Guide, "Working with missing data", truy cập 2026-12-16. URL: https://pandas.pydata.org/docs/user_guide/missing_data.html
- [W21] pandas User Guide, "IO tools (text, CSV, HDF5, …)", truy cập 2026-12-17. URL: https://pandas.pydata.org/docs/user_guide/io.html
- [W22] pandas User Guide, "Chart visualization", truy cập 2026-12-17. URL: https://pandas.pydata.org/docs/user_guide/visualization.html
- [W23] pandas API reference, `DataFrame.quantile`, truy cập 2026-12-17. URL: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.quantile.html
- [W24] scikit-learn, `StandardScaler`, truy cập 2026-12-17. URL: https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html
- [W25] UCI Machine Learning Repository, "Student Performance", truy cập 2026-12-17. URL: https://archive.ics.uci.edu/dataset/320/student+performance
- Xem Tuần 1 (NumPy, vectorization, aggregation theo `axis`) và Tuần 3 (chia train/dev/test, cross-validation, rò rỉ dữ liệu).

## 9. Kế hoạch lên lớp
Tổng: LT 100 phút + TH 100 phút = 200 phút (khớp 2 giờ LT + 2 giờ TH).

**Buổi lý thuyết (100 phút)**

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–8 | Mở đầu bằng câu hỏi: "Bảng điểm có ô trống thì trung bình tính thế nào, và có nên bỏ dòng đó không?" | Trả lời nhanh, ghi lại dự đoán | CLO2 |
| 8–20 | Đọc và ghi CSV: `read_csv`, `to_csv` (mục 3.1); demo trên file mẫu | Gõ lại lệnh đọc file trên Colab | CLO2 |
| 20–35 | Giới thiệu `Series` và `DataFrame`; `head()`, `describe()`, `loc` và `iloc` (mục 3.2); chạy trực tiếp trên lớp | So sánh kết quả `loc` và `iloc` trên bảng mẫu | CLO2 |
| 35–50 | Giá trị thiếu, `isna()`, `dropna()`, `fillna()`, quy tắc bỏ qua NaN khi thống kê (mục 3.3); hướng dẫn Ví dụ 1 | Đếm NaN trong bảng mẫu, điền thử theo trung bình | CLO2 |
| 50–62 | Hướng dẫn Ví dụ 2: so sánh số dòng sau `dropna()` và `fillna()`; nêu lỗi thường gặp về thống kê và dropna (mục 5) | Thảo luận cặp: khi nào bỏ dòng, khi nào điền | CLO2 |
| 62–72 | Ngoại lai theo IQR và z-score (mục 3.4); Ví dụ 4 | Tính tay Q1, Q3 và ngưỡng trên bảng 7 giá trị | CLO2 |
| 72–82 | EDA: histogram, boxplot, biểu đồ đường (mục 3.5) | Vẽ histogram của một cột trên bảng mẫu | CLO2 |
| 82–90 | Feature Engineering (mục 3.6); Ví dụ 3 (bối cảnh churn) | Tự tạo một đặc trưng từ cột có sẵn trên bảng mẫu | CLO2 |
| 90–100 | Tóm tắt mục 6; 3 câu hỏi nhanh (câu 1, 2, 3 mục 7), không chấm điểm | Trả lời trên giấy hoặc trên lớp | CLO2 |

**Buổi thực hành (100 phút)**

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–10 | Hướng dẫn giải nén `student.zip`, đọc `student-mat.csv` bằng `read_csv` [W21, W25] | Tạo notebook cá nhân, nạp dữ liệu, chạy `head()` | CLO2 |
| 10–35 | Hướng dẫn EDA: `describe()`, histogram của `G3`, boxplot của `absences` [W22]; vẽ ít nhất 2 biểu đồ (histogram, boxplot) đã dạy ở mục 3.5 | Vẽ ít nhất 2 biểu đồ, ghi nhận xét | CLO2 |
| 35–60 | Hướng dẫn làm sạch: đếm NaN bằng `isna().sum()` (kỳ vọng 0 theo [W25]), ngoại lai IQR trên `absences` [W23], ghi lý do | Viết ô làm sạch, ghi lý do cho từng cột | CLO2 |
| 60–80 | Hướng dẫn tạo đặc trưng (ví dụ `G2 - G1`) và chuẩn hoá một cột bằng z-score [W24]; kiểm tra kết quả | Tạo ít nhất 2 đặc trưng, kiểm tra kết quả | CLO2 |
| 80–95 | Chữa nhanh lỗi thường gặp (mục 5); kiểm tra notebook chạy từ đầu đến cuối | Hoàn thiện notebook, sửa lỗi | CLO2 |
| 95–100 | Hướng dẫn nộp notebook (.ipynb) qua hệ thống của lớp | Nộp bài đúng hạn | CLO2 |

Điều kiện: bài thực hành tuần 2 (LAB-02) phải được lập và công bố trước buổi thực hành. Chi tiết đề, rubric và test nằm ở LAB-02, không lặp lại ở đây.
