---
id: LEC-02
week: 2
title: "Bài giảng tuần 2: Pandas, trực quan hoá và Data Pipeline"
clos: [CLO2]
duration: "LT 2 giờ (100 phút) + TH 2 giờ (100 phút), quy ước 1 giờ = 1 tiết 50 phút"
sources: [S01, W19, W20]
---

# Tuần 2 — Pandas, trực quan hoá và Data Pipeline

Ghi chú: tuần 1 đã dạy `ndarray`, vectorization, broadcasting, aggregation theo `axis` và boolean indexing trên NumPy (xem Tuần 1). Tuần này dùng lại các ý đó trên bảng dữ liệu có tên cột, nên không lặp lại chi tiết NumPy. Học máy với scikit-learn (quy trình train/dev/test, overfitting) được dạy ở Tuần 3; ở đây chỉ chuẩn bị dữ liệu. Trích dẫn `[S01, Module x.y]` trỏ tới mục của giáo trình S01; bản Markdown của S01 không có số trang. Trích dẫn `[W19, mục "..."]` và `[W20, mục "..."]` trỏ tới hai trang chính thức của pandas đã mở ngày 2026-12-15.

## 1. Mục tiêu bài học
Sau buổi học, sinh viên có thể:
- Tạo `DataFrame` và `Series` của pandas, xem nhanh dữ liệu bằng `head()`, `tail()`, `describe()`, và chọn cột, dòng bằng `loc`, `iloc` — *CLO2, Bloom 3*
- Nhận diện giá trị khuyết (`NaN`), đếm số lượng bằng `isna()`, và xử lý bằng `dropna()` hoặc `fillna()` với lý do rõ ràng — *CLO2, Bloom 3*
- Mô tả quy trình data pipeline từ dữ liệu thô đến bảng đặc trưng, gồm làm sạch, EDA và tạo đặc trưng — *CLO2, Bloom 2*
- Tạo ít nhất 2 đặc trưng mới từ các cột có sẵn và kiểm tra kết quả bằng code — *CLO2, Bloom 3*

## 2. Kiến thức tiên quyết
- NumPy: mảng, vectorization, boolean indexing, `axis` (xem Tuần 1). Pandas xây trên NumPy nên các ý này vẫn đúng với cột của `DataFrame`.
- Vector và ma trận ở mức trực giác [S01, Module 1.2]. Trung bình cộng và phân phối biến là nền để hiểu bước làm sạch và EDA [S01, Module 1.2].
- Python cơ bản: sinh viên đã đạt bài kiểm tra đầu vào (xem Tuần 1). Sinh viên chưa đạt cần tự học bổ sung trước buổi này.

## 3. Nội dung

### 3.1 DataFrame: bảng dữ liệu có tên cột
Pandas cung cấp hai cấu trúc chính: `Series` (một cột có chỉ số) và `DataFrame` (bảng gồm nhiều cột). Một `DataFrame` có thể tạo từ một dict mà khoá là tên cột và giá trị là danh sách các giá trị của cột đó [W19, mục "Object creation"]. Ví dụ cú pháp trong trang chính thức là `pd.DataFrame({"A": ..., "B": ...})` [W19, mục "Object creation"].

Sau khi tạo bảng, các lệnh xem nhanh là `df.head()` và `df.tail(3)` để xem đầu và cuối bảng; `df.describe()` tóm tắt thống kê của dữ liệu [W19, mục "Viewing data"].

Chọn dữ liệu có hai kiểu. Chọn theo tên nhãn dùng `df["A"]` (một cột, trả về `Series`) hoặc `df[["B", "A"]]` (nhiều cột), và `df.loc[...]` dùng nhãn dòng và cột. Chọn theo vị trí dùng `df.iloc[...]`, hoạt động giống cắt lát trong NumPy/Python [W19, mục "Selection by label" và "Selection by position"]. Lưu ý: khi cắt theo nhãn bằng `loc`, cả hai đầu mút đều được bao gồm, khác với `iloc` [W19, mục "Selection by label"].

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

### 3.2 Giá trị khuyết và cách xử lý
Với kiểu dữ liệu NumPy, `np.nan` biểu diễn giá trị thiếu và mặc định không được tính trong các phép toán [W19, mục "Missing data"]. Pandas dùng các giá trị thiếu khác nhau theo kiểu dữ liệu: `NaN` cho kiểu NumPy, `NaT` cho ngày giờ, và `NA` cho một số kiểu chuyên biệt [W20, mục "Values considered “missing”"]. Hai lệnh phát hiện là `isna()` và `notna()`; `isna()` cũng coi `None` là giá trị thiếu [W20, mục "Values considered “missing”"].

Hai cách xử lý chính:
- `dropna()` bỏ các dòng hoặc cột có giá trị thiếu [W20, mục "Dropping missing data"].
- `fillna(value)` thay giá trị thiếu bằng giá trị không thiếu, và có thể truyền dict để điền theo từng cột [W20, mục "Filling by value"].

Khi lấy tổng, các giá trị `NA` hoặc rỗng được coi là 0. Khi tính độ lệch chuẩn, `Series.std()` và `DataFrame.std()` của pandas bỏ qua giá trị thiếu mặc định, trong khi `numpy.std()` trả về `nan` nếu đầu vào có `nan` [W20, mục "Calculations with missing data"]. Điều này khác với NumPy đã học ở Tuần 1.

Trung bình trên các giá trị không thiếu được tính theo công thức sau, với $m$ là số giá trị không thiếu:

$$
\bar{x}=\frac{1}{m}\sum_{i\in\text{đã biết}} x_i
$$

Trong đó: $\bar{x}$ là trung bình; $m$ là số giá trị không thiếu; $x_i$ là các giá trị đã biết. Đây là hệ quả của quy tắc bỏ qua giá trị thiếu trong thống kê mô tả [W20, mục "Calculations with missing data"]. Công thức này khớp với công thức trung bình cộng ở Tuần 1 [S01, Module 1.2], chỉ khác ở mẫu số là $m$ thay vì $n$.

### 3.3 Làm sạch dữ liệu: ngoại lai và chuẩn hoá
Ngoài giá trị khuyết, làm sạch dữ liệu còn gồm hai việc: điều chỉnh hoặc loại bỏ điểm ngoại lai (outliers), và chuẩn hoá thang đo (normalization hoặc standardization) [S01, Module 1.2]. Giáo trình chỉ nêu tên hai việc này, chưa có ví dụ và quy tắc cụ thể. Quy tắc phát hiện ngoại lai và công thức chuẩn hoá cần tài liệu bổ sung.

[Cần bổ sung tài liệu: quy tắc phát hiện ngoại lai (ví dụ khoảng IQR hoặc z-score) có nguồn chính thức]

[Cần bổ sung tài liệu: công thức chuẩn hoá thang đo (z-score hoặc min-max) có nguồn chính thức]

Sơ đồ quy trình được giáo trình mô tả thành ba bước: làm sạch, EDA và tạo đặc trưng [S01, Module 1.2].

```mermaid
flowchart LR
  RAW["Dữ liệu thô (bảng)"] --> CLEAN["Làm sạch: giá trị khuyết, ngoại lai, thang đo"]
  CLEAN --> EDA["EDA: phân phối, tương quan, biểu đồ"]
  EDA --> FE["Feature Engineering: tạo đặc trưng mới"]
  FE --> OUT["Bảng đặc trưng cho mô hình (Tuần 3)"]
```

### 3.4 EDA và trực quan hoá
EDA (phân tích dữ liệu khám phá) khảo sát phân phối từng biến, tương quan giữa các thuộc tính và rút ra nhận định qua biểu đồ [S01, Module 1.2]. Giáo trình nêu Matplotlib và Seaborn cho việc này [S01, Module 1.2].

Trang "Plotting" của pandas minh hoạ cách vẽ trực tiếp từ `DataFrame` bằng `df.plot()`, và dùng `plt.legend(loc='best')` để đặt chú giải [W19, mục "Plotting"]. Mỗi cột của bảng thành một đường, trục hoành là chỉ số dòng:

```python
import matplotlib.pyplot as plt

df[["diem_toan", "gio_hoc"]].plot()   # mỗi cột là một đường, trục hoành là chỉ số dòng
plt.legend(loc="best")                 # đặt chú giải ở vị trí tốt nhất
plt.show()                             # hiển thị hình
```

Ví dụ: với bảng `df` ở mục 3.1, đoạn trên vẽ hai đường (điểm toán và giờ học) theo các dòng 0 đến 5. Biểu đồ này cho thấy vị trí các ô thiếu trước khi làm sạch; so sánh phân phối sau khi làm sạch là bước tiếp theo của EDA.

Biểu đồ phân phối một biến (histogram) và boxplot không có trong trang đã mở, nên chưa có ví dụ có nguồn:

[Cần bổ sung tài liệu: trang chính thức Matplotlib hoặc pandas cho histogram và boxplot của một cột, và heatmap tương quan giữa các cột số]

### 3.5 Feature Engineering
Feature Engineering là biến đổi dữ liệu thô thành đặc trưng đầu vào giàu thông tin hơn, và giáo trình nhấn mạnh việc này cải thiện trực tiếp chất lượng học của mô hình [S01, Module 1.2]. Với bảng pandas, đặc trưng mới thường là cột được tính từ các cột có sẵn, ví dụ tỉ lệ hoặc tích của hai cột.

Trang "Setting" của pandas minh hoạ việc gán cột mới bằng `df["F"] = s1`: vế trái là tên cột mới đặt trong dấu ngoặc vuông, vế phải là một `Series` có cùng số dòng với bảng [W19, mục "Setting"]. Ghép hai ý này cho cột đặc trưng tính từ cột có sẵn, với `df["ten_cot"]` là `Series` của cột, và `/`, `*` là phép toán theo từng dòng:

```python
df["khieu_nai_moi_thang"] = df["so_khieu_nai"] / df["so_thang"]   # tỉ lệ: cột tử chia cột mẫu, theo từng dòng
df["tong_chi_tieu"] = df["phi_thang"] * df["so_thang"]            # tích: hai cột nhân theo từng dòng
```

Trong đó: `df["so_khieu_nai"]` là `Series` chứa số khiếu nại của mọi dòng; dấu `/` chia từng phần tử của hai `Series` cùng chỉ số dòng; vế trái tạo cột mới `khieu_nai_moi_thang`. Ý tưởng phép toán theo phần tử đã học ở Tuần 1 trên NumPy. Trang "Operations" của pandas cũng minh hoạ phép toán giữa `DataFrame` và `Series` bằng `df.sub(s, axis="index")` [W19, mục "Operations"], nhưng ví dụ chia hoặc nhân giữa hai cột cụ thể chưa có trong trang đã mở:

[Cần bổ sung tài liệu: trang chính thức pandas về phép chia và nhân theo phần tử giữa hai cột Series]

Yêu cầu của lab là mỗi đặc trưng phải có cơ sở nghiệp vụ và phải chứng minh được tác động đến mô hình, phần này ở Tuần 3 [S01, Chương 1, Bài thực hành].

## 4. Ví dụ minh hoạ

### Ví dụ 1 — Đếm và điền giá trị khuyết trên bảng điểm
**Đề:** Bảng `df` (ở mục 3.1) có 6 sinh viên, cột `diem_toan` và `gio_hoc` có giá trị thiếu. Đếm số giá trị thiếu mỗi cột, tính điểm toán trung bình trên các giá trị đã biết, rồi điền giá trị thiếu của `diem_toan` bằng trung bình đó.

**Lời giải:**
- Bước 1 — đếm: `pd.isna(df)` tạo mặt nạ bool cho từng ô [W19, mục "Missing data"]; `isna()` là hàm phát hiện giá trị thiếu [W20, mục "Values considered “missing”"]. Cộng mặt nạ theo cột (`.sum()`) cho `diem_toan` = 2 (Bình, Hà) và `gio_hoc` = 1 (Chi). Bước cộng theo cột không có trong hai trang đã mở, cần tài liệu bổ sung [Cần bổ sung tài liệu: trang chính thức pandas cho `isna().sum()`].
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
**Đề:** Một công ty viễn thông muốn dự đoán khách hàng có khả năng rời bỏ dịch vụ (churn). Bảng giả lập có các cột `so_thang` (số tháng đã dùng), `so_khieu_nai` (số lần khiếu nại) và `phi_thang` (phí hàng tháng, nghìn đồng). Hãy tạo hai đặc trưng: `khieu_nai_moi_thang = so_khieu_nai / so_thang` và `tong_chi_tieu = phi_thang * so_thang`.

**Lời giải:**
- Bước 1: bối cảnh. Đề bài dùng dữ liệu giả lập, không phải dữ liệu khách hàng thật. Bài thực hành của giáo trình cũng nêu dự đoán khách rời bỏ dịch vụ (Churn Prediction) như một bộ dữ liệu bảng mẫu [S01, Chương 1, Bài thực hành].
- Bước 2: tạo đặc trưng. `khieu_nai_moi_thang` chuẩn hoá số khiếu nại theo thời gian dùng, nên hai khách có cùng số khiếu nại nhưng thời gian dùng khác nhau sẽ khác nhau về đặc trưng này. `tong_chi_tieu` ước lượng tổng phí đã trả, từ phí hàng tháng và số tháng.
- Bước 3: kiểm tra. Với khách có `so_thang = 0` (khách mới), phép chia ở đặc trưng đầu tiên không xác định. Cần xử lý trường hợp này trước khi dùng đặc trưng. [Cần bổ sung tài liệu: trang chính thức pandas về kết quả phép chia cho 0 và cách xử lý]

**Nhận xét:** ví dụ kết hợp ba việc của tuần này: đọc dữ liệu, xử lý trường hợp đặc biệt, và tạo đặc trưng có cơ sở nghiệp vụ. Cách làm này tương tự yêu cầu đặc trưng của bài thực hành giáo trình [S01, Chương 1, Bài thực hành].

## 5. Lỗi thường gặp và hiểu lầm

| Hiểu lầm | Thực tế | Cách nhận biết |
|---|---|---|
| `None` và `NaN` là hai thứ khác nhau khi kiểm tra thiếu | `isna()` và `notna()` đều coi `None` là giá trị thiếu [W20, mục "Values considered “missing”"] | `df.isna()` trên cột có `None` vẫn trả về `True` |
| Tổng của cột toàn giá trị thiếu là thiếu | Khi lấy tổng, giá trị `NA` được coi là 0 nên `pd.Series([np.nan]).sum()` cho `0.0` [W20, mục "Calculations with missing data"] | Kết quả 0 bất thường khi cột đầy `NaN` |
| `pandas.std()` và `numpy.std()` cho kết quả giống nhau khi có NaN | Pandas bỏ qua NaN mặc định; NumPy trả về `nan` [W20, mục "Calculations with missing data"] | So sánh hai kết quả trên cùng một mảng có NaN |
| `dropna()` luôn là cách an toàn | Bỏ dòng có thể mất nhiều dữ liệu, như Ví dụ 2 cho thấy (6 dòng còn 3) [W20, mục "Dropping missing data"] | Đếm số dòng trước và sau khi gọi `dropna()` |
| `fillna(giá_trị)` điền đúng mọi cột | Khi truyền một giá trị, mọi ô thiếu đều bị điền giống nhau; muốn điền khác nhau theo cột phải truyền dict [W20, mục "Filling by value"] | Kiểm tra `isna().sum()` sau khi điền |
| Đặc trưng tính bằng phép chia luôn hợp lệ | Khi mẫu số có thể bằng 0 (ví dụ `so_thang = 0`), cần kiểm tra riêng trước khi dùng đặc trưng (xem Ví dụ 3) [Cần bổ sung tài liệu: trang chính thức pandas về phép chia cho 0] | Đếm dòng có mẫu số bằng 0 trước khi tạo cột đặc trưng |

## 6. Tóm tắt
- `DataFrame` là bảng có tên cột; tạo từ dict, xem bằng `head()`, `describe()`, chọn bằng `loc` (nhãn, gồm cả đầu mút) hoặc `iloc` (vị trí) [W19].
- Giá trị thiếu là `NaN` (kiểu NumPy), `NaT` (ngày giờ) hoặc `NA`; đếm bằng `isna().sum()`; xử lý bằng `dropna()` hoặc `fillna()`, và phải chọn theo lý do [W20].
- Thống kê của pandas bỏ qua NaN mặc định, khác NumPy; cần ghi nhớ khi chuyển đổi giữa hai thư viện [W20].
- Data pipeline gồm làm sạch, EDA, và tạo đặc trưng; mỗi bước phải có lý do và kết quả kiểm tra được [S01, Module 1.2].
- Quy tắc ngoại lai, công thức chuẩn hoá, biểu đồ phân phối và boxplot, và phép chia/nhân theo phần tử giữa hai cột cần nguồn bổ sung trước khi đưa vào đánh giá. Gán cột mới và vẽ `df.plot()` đã có nguồn [W19].

## 7. Câu hỏi ôn tập
1. Cho `df` có cột `x = [1, NaN, 3]`. Viết lệnh đếm số giá trị thiếu, và giải thích vì sao `df["x"].mean()` cho kết quả 2,0 chứ không phải 4/3. *(CLO2 · Bloom 2)*
2. Phân biệt `loc` và `iloc` khi cắt dòng 0 đến 2. Dòng 2 có nằm trong kết quả không trong mỗi trường hợp? *(CLO2 · Bloom 2)*
3. Với bảng `df` ở Ví dụ 1, viết lệnh điền `gio_hoc` bằng giá trị trung bình của cột đó và kiểm tra bằng `isna().sum()`. *(CLO2 · Bloom 3)*
4. Trong Ví dụ 2, hãy viết `fillna` theo dict để điền đồng thời `diem_toan` bằng 6,5 và `gio_hoc` bằng trung bình của cột. Kết quả có còn giá trị thiếu không? *(CLO2 · Bloom 3)*
5. Một cột có 10 000 dòng, trong đó 3 000 dòng là `NaN`. Bạn sẽ chọn `dropna()` hay `fillna()`? Nêu hai lý do dựa trên tỉ lệ dữ liệu bị mất và ý nghĩa của cột. *(CLO2 · Bloom 3)*
6. Viết đoạn code tạo đặc trưng `khieu_nai_moi_thang` cho bảng churn ở Ví dụ 3, xử lý trường hợp `so_thang = 0` bằng cách thay thế bằng 0 hoặc loại dòng. Giải thích lựa chọn của bạn. *(CLO2 · Bloom 3)*
7. Một nhóm lập luận: "Điền trung bình trên toàn bộ dữ liệu trước khi chia tập train/test là an toàn vì trung bình không lộ nhãn." Hãy đánh giá lập luận này. *(CLO2 · Bloom 2)* [Cần bổ sung tài liệu: nguồn về rò rỉ dữ liệu khi điền khuyết trước khi chia tập]

## 8. Tài liệu tham khảo
- [S01] Giáo trình *Làm chủ AI: Từ cơ bản đến nâng cao*, Chương 1, Module 1.2 (Toán học, Python và xử lý dữ liệu), Module 1.3 (Học máy), Chương 1 mục bài thực hành. Bản Markdown không có số trang.
- [W19] pandas User Guide, "10 minutes to pandas", truy cập 2026-12-15. URL: https://pandas.pydata.org/docs/user_guide/10min.html
- [W20] pandas User Guide, "Working with missing data", truy cập 2026-12-15. URL: https://pandas.pydata.org/docs/user_guide/missing_data.html
- Xem Tuần 1 (NumPy, vectorization, aggregation theo `axis`) và Tuần 3 (chia train/dev/test, cross-validation).

## 9. Kế hoạch lên lớp
Tổng: LT 100 phút + TH 100 phút = 200 phút (khớp 2 giờ LT + 2 giờ TH).

**Buổi lý thuyết (100 phút)**

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–10 | Mở đầu bằng câu hỏi: "Bảng điểm có ô trống thì trung bình tính thế nào, và có nên bỏ dòng đó không?" | Trả lời nhanh, ghi lại dự đoán | CLO2 |
| 10–30 | Giới thiệu `Series` và `DataFrame`; trình bày `head()`, `describe()`, `loc` và `iloc` (mục 3.1); chạy trực tiếp trên lớp | Gõ lại các lệnh trên Colab, so sánh kết quả `loc` và `iloc` | CLO2 |
| 30–50 | Giảng giá trị thiếu, `isna()`, `dropna()`, `fillna()` và quy tắc bỏ qua NaN khi thống kê (mục 3.2); hướng dẫn Ví dụ 1 | Đếm NaN trong bảng mẫu, điền thử theo trung bình | CLO2 |
| 50–65 | Đặt vấn đề làm sạch ngoại lai và chuẩn hoá thang đo (mục 3.3); nêu hai nhóm lỗi thường gặp (mục 5) | Thảo luận cặp: khi nào bỏ dòng, khi nào điền | CLO2 |
| 65–85 | Trình bày EDA và Feature Engineering (mục 3.4, 3.5); làm Ví dụ 3 (bối cảnh churn) | Tự tạo một đặc trưng từ cột có sẵn trên bảng mẫu | CLO2 |
| 85–100 | Tóm tắt mục 6; 3 câu hỏi nhanh (câu 1, 2, 3 mục 7), không chấm điểm | Trả lời trên giấy hoặc trên lớp | CLO2 |

**Buổi thực hành (100 phút)**

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–10 | Mở notebook, nạp bộ dữ liệu bảng được giao ([Cần bổ sung tài liệu: bộ dữ liệu mở cho lab]) | Tạo notebook cá nhân, nạp dữ liệu, chạy `head()` | CLO2 |
| 10–35 | Hướng dẫn EDA cơ bản: `describe()`, biểu đồ phân phối và tương quan | Vẽ ít nhất 2 biểu đồ, ghi nhận xét | CLO2 |
| 35–60 | Hướng dẫn làm sạch: đếm NaN bằng `isna().sum()`, điền hoặc bỏ dòng có lý do | Viết ô làm sạch, ghi lý do cho từng cột | CLO2 |
| 60–80 | Hướng dẫn tạo đặc trưng mới theo nghiệp vụ (Ví dụ 3); kiểm tra trường hợp chia cho 0 | Tạo ít nhất 2 đặc trưng, kiểm tra kết quả | CLO2 |
| 80–95 | Chữa nhanh lỗi thường gặp (mục 5); kiểm tra notebook chạy từ đầu đến cuối | Hoàn thiện notebook, sửa lỗi | CLO2 |
| 95–100 | Hướng dẫn nộp notebook (.ipynb) qua hệ thống của lớp | Nộp bài đúng hạn | CLO2 |

Điều kiện: bài thực hành tuần 2 (LAB-02) phải được lập và công bố trước buổi thực hành. Chi tiết đề, rubric và test nằm ở LAB-02, không lặp lại ở đây.
