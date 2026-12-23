---
tuan: 2
bai_giang: curriculum/01-lectures/tuan-02.md
lab: curriculum/02-labs/lab-02/README.md
clo: [CLO2]
so_slide: 28
tep_xuat: exports/slides/AI401_Tuan02_Pandas-va-Data-Pipeline.pptx
---

# Đặc tả slide tuần 2 — Pandas, trực quan hoá và Data Pipeline

Đọc `_QUY-UOC-CHUNG.md` trước. Buổi LT 100 phút + phần mở đầu TH. Tuần này chỉ đo CLO2.

### S01 · K1 · PANDAS VÀ DATA PIPELINE
- Thông điệp: mở đầu tuần 2.
- Chữ trên slide:
  - Tiêu đề: PANDAS VÀ DATA PIPELINE
  - Phụ đề: Lập trình AI · Tuần 2 · Khoa Hàng không và Công nghệ ứng dụng
- Hình: không (dùng nền bìa của mẫu)
- Ghi chú người nói: Tuần 1 đã học ndarray, vectorization, aggregation theo axis và boolean indexing; tuần này dùng lại các ý đó trên bảng có tên cột. Tuần này chỉ chuẩn bị dữ liệu; huấn luyện mô hình với scikit-learn ở Tuần 3.
- Nguồn: bài giảng, phần ghi chú đầu bài.

### S02 · K5 · MỤC TIÊU BÀI HỌC
- Thông điệp: sau buổi học làm được 5 nhóm việc, đều thuộc CLO2.
- Chữ trên slide:
  - Đọc, ghi CSV bằng read_csv và to_csv (CLO2)
  - Tạo DataFrame, xem nhanh, chọn bằng loc và iloc (CLO2)
  - Đếm và xử lý NaN bằng dropna, fillna có lý do (CLO2)
  - Tìm ngoại lai bằng IQR, chuẩn hoá bằng z-score (CLO2)
  - Mô tả pipeline, tạo ít nhất 2 đặc trưng mới (CLO2)
- Hình: không
- Ghi chú người nói: Sáu mục tiêu ở mục 1 bài giảng được gộp thành 5 dòng; năm mục ở Bloom 3, riêng mô tả pipeline ở Bloom 2. Nhấn rằng mỗi bước xử lý phải kiểm tra được bằng code [W21].
- Nguồn: bài giảng mục 1.

### S03 · K4 · BẢNG ĐIỂM CÓ Ô TRỐNG THÌ SAO?
- Thông điệp: câu hỏi mở đầu.
- Chữ trên slide:
  - Tiêu đề: BẢNG ĐIỂM CÓ Ô TRỐNG THÌ SAO?
  - Mô tả: Trung bình tính thế nào? Có nên bỏ dòng đó không?
- Hình: ảnh nền có sẵn của mẫu
- Ghi chú người nói: Cho sinh viên trả lời nhanh và ghi lại dự đoán. Quay lại câu hỏi này ở Ví dụ 1 và Ví dụ 2 (slide S12, S13).
- Nguồn: bài giảng mục 9, buổi LT phút 0–8.

### S04 · K3 · ĐỌC DỮ LIỆU VÀ DATAFRAME
- Thông điệp: ngăn phần 1.
- Chữ trên slide:
  - Tiêu đề: ĐỌC DỮ LIỆU VÀ DATAFRAME
  - Phụ đề: Từ file CSV đến bảng có tên cột
- Hình: không
- Ghi chú người nói: Chuyển sang đọc, ghi file và cấu trúc DataFrame.
- Nguồn: bài giảng mục 3.1–3.2.

### S05 · K5 · ĐỌC VÀ GHI FILE CSV
- Thông điệp: read_csv đọc, to_csv ghi; sep=None để pandas tự dò dấu phân cách.
- Chữ trên slide:
  - read_csv: công cụ chính đọc file văn bản
  - to_csv: ghi DataFrame hoặc Series ra file
  - sep=None cùng engine="python": tự dò dấu phân cách
  - Đọc xong luôn kiểm tra bằng head()
- Hình: MA — khối mã mục 3.1, chép nguyên văn (5 dòng):
  ```python
  import pandas as pd

  df_doc = pd.read_csv("student-mat.csv", sep=None, engine="python")  # sep=None: tự dò dấu phân cách
  df_doc.head()                              # kiểm tra 5 dòng đầu sau khi đọc
  df_doc.to_csv("ban_sao.csv", index=False)  # ghi ra file; index=False: không ghi cột chỉ số
  ```
- Ghi chú người nói: read_csv được trang chính thức mô tả là công cụ chính để đọc file văn bản [W21, mục "CSV & text files"]; ghi ngược lại bằng to_csv [W21, mục "Writing out data"]. Bộ dữ liệu buổi TH là UCI Student Performance, CC BY 4.0, trang gốc ghi 649 instance và không có giá trị khuyết [W25]. Trang gốc không ghi số dòng riêng của student-mat.csv, nên sinh viên tự đo bằng len(df).
- Nguồn: [W21], [W25]

### S06 · K5 · DATAFRAME VÀ SERIES
- Thông điệp: DataFrame là bảng nhiều cột, tạo được từ dict; Series là một cột có chỉ số.
- Chữ trên slide:
  - Series: một cột có chỉ số
  - DataFrame: bảng gồm nhiều cột
  - Tạo từ dict: khoá là tên cột
  - Xem nhanh: head(), tail(3), describe()
- Hình: MA — bảng `df` mẫu ở mục 3.2, chép nguyên văn các dòng tạo bảng và dòng `df.head()` (6 dòng, bỏ hai dòng import và ba dòng chọn dữ liệu cuối):
  ```python
  df = pd.DataFrame({
      "ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Khang"],
      "diem_toan": [7.5, np.nan, 8.0, 4.5, np.nan, 6.0],
      "gio_hoc": [10, 6, np.nan, 3, 8, 5],
  })
  df.head()          # xem 5 dòng đầu
  ```
- Ghi chú người nói: DataFrame tạo từ dict với khoá là tên cột [W19, mục "Object creation"]; head(), tail(3), describe() là các lệnh xem nhanh [W19, mục "Viewing data"]. Bảng này được dùng xuyên suốt các ví dụ của buổi, nên cho sinh viên chú ý hai ô thiếu của diem_toan và một ô thiếu của gio_hoc.
- Nguồn: [W19]

### S07 · K5 · CHỌN DỮ LIỆU: LOC VÀ ILOC
- Thông điệp: loc theo nhãn và gồm cả hai đầu mút; iloc theo vị trí như cắt lát Python.
- Chữ trên slide:
  - df["A"] trả về Series
  - df[["B", "A"]] trả về DataFrame
  - loc: theo nhãn, gồm cả hai đầu mút
  - iloc: theo vị trí, như cắt lát Python
- Hình: MA — ba dòng cuối khối mã mục 3.2, chép nguyên văn:
  ```python
  df["diem_toan"]    # chọn một cột -> Series
  df.loc[0:2, ["ten", "diem_toan"]]  # nhãn: gồm cả dòng 2
  df.iloc[0:2, 0:2]  # vị trí: không gồm dòng 2
  ```
- Ghi chú người nói: Khi cắt theo nhãn bằng loc, cả hai đầu mút đều được bao gồm, khác với iloc [W19, mục "Selection by label" và "Selection by position"]. Chạy trực tiếp hai lệnh trên lớp và cho sinh viên đếm số dòng trả về; đây cũng là câu ôn tập 2.
- Nguồn: [W19]

### S08 · K3 · GIÁ TRỊ KHUYẾT
- Thông điệp: ngăn phần 2.
- Chữ trên slide:
  - Tiêu đề: GIÁ TRỊ KHUYẾT
  - Phụ đề: Phát hiện, đếm và xử lý có lý do
- Hình: không
- Ghi chú người nói: Chuyển sang giá trị thiếu, phần trả lời câu hỏi mở đầu.
- Nguồn: bài giảng mục 3.3.

### S09 · K5 · NHẬN DIỆN GIÁ TRỊ THIẾU
- Thông điệp: pandas dùng NaN, NaT, NA tuỳ kiểu dữ liệu; isna() phát hiện cả None.
- Chữ trên slide:
  - NaN: kiểu dữ liệu NumPy
  - NaT: kiểu ngày giờ
  - NA: một số kiểu chuyên biệt
  - Phát hiện bằng isna() và notna()
  - None cũng được coi là thiếu
- Hình: không
- Ghi chú người nói: Với kiểu NumPy, np.nan biểu diễn giá trị thiếu và mặc định không được tính trong các phép toán [W19, mục "Missing data"]. Ba loại giá trị thiếu và hai hàm phát hiện theo [W20, mục "Values considered “missing”"].
- Nguồn: [W19], [W20]

### S10 · K5 · XỬ LÝ: BỎ HAY ĐIỀN
- Thông điệp: dropna() bỏ dòng hoặc cột, fillna() thay bằng giá trị; chọn theo lý do.
- Chữ trên slide:
  - dropna(): bỏ dòng hoặc cột có giá trị thiếu
  - fillna(value): thay bằng giá trị không thiếu
  - Truyền dict để điền khác nhau theo cột
  - Mỗi lựa chọn phải ghi lý do
- Hình: không
- Ghi chú người nói: dropna() theo [W20, mục "Dropping missing data"]; fillna() và cách truyền dict theo [W20, mục "Filling by value"]. Câu ôn tập 4 yêu cầu dùng fillna theo dict cho hai cột cùng lúc.
- Nguồn: [W20]

### S11 · K5 · THỐNG KÊ KHI CÓ GIÁ TRỊ THIẾU
- Thông điệp: pandas bỏ qua NaN khi thống kê, nên mẫu số trung bình là m chứ không phải n.
- Chữ trên slide:
  - Trung bình chỉ tính trên m giá trị đã biết
  - Khi lấy tổng, NA được coi là 0
  - pandas std() bỏ qua NaN mặc định
  - numpy.std() trả về nan, khác Tuần 1
- Hình: CONG-THUC — công thức mục 3.3, chép nguyên văn: `\bar{x}=\frac{1}{m}\sum_{i\in\text{đã biết}} x_i` (có chữ tiếng Việt trong `\text{}`, kiểm tra hiển thị dấu sau khi dựng; nếu mathtext lỗi thì dựng bằng LaTeX)
- Ghi chú người nói: Giải thích ký hiệu theo đoạn "Trong đó" của bài giảng: x̄ là trung bình, m là số giá trị không thiếu. Đây là hệ quả của quy tắc bỏ qua giá trị thiếu trong thống kê mô tả [W20, mục "Calculations with missing data"]. So với công thức trung bình Tuần 1 chỉ khác mẫu số.
- Nguồn: [W20]

### S12 · K5 · VÍ DỤ 1: ĐẾM VÀ ĐIỀN KHUYẾT
- Thông điệp: đếm trước khi xử lý; điền trung bình giữ số dòng.
- Chữ trên slide:
  - diem_toan thiếu 2 (Bình, Hà); gio_hoc thiếu 1 (Chi)
  - Trung bình đã biết: 26 / 4 = 6,5
  - Điền 6,5 cho Bình và Hà, điểm khác giữ nguyên
- Hình: MA — ba đoạn mã nội dòng trong Ví dụ 1, chép nguyên văn, mỗi đoạn một dòng:
  ```python
  pd.isna(df)
  df["diem_toan"].mean()
  df["diem_toan"] = df["diem_toan"].fillna(6.5)
  ```
- Ghi chú người nói: pd.isna(df) tạo mặt nạ bool cho từng ô [W19, mục "Missing data"], mean() bỏ qua hai giá trị thiếu [W20, mục "Calculations with missing data"], fillna() thay giá trị thiếu [W20, mục "Filling by value"]. Bước cộng mặt nạ theo cột (isna().sum()) chưa có nguồn trang chính thức, nói như thao tác thực hành. Quay lại câu hỏi mở đầu S03; tác động của cách điền đến mô hình thuộc Tuần 3.
- Nguồn: [W19], [W20]

### S13 · K5 · VÍ DỤ 2: DROPNA HAY FILLNA
- Thông điệp: dropna() trên toàn bảng mất cả dòng thiếu ở cột khác; làm sạch theo từng cột.
- Chữ trên slide:
  - dropna() toàn bảng: còn 3 dòng
  - fillna(6.5) trên cột điểm toán: giữ đủ 6 dòng
  - Chi bị loại dù chỉ thiếu giờ học
  - Ghi lý do riêng cho từng cột
- Hình: SO-DO — vẽ từ lời giải Ví dụ 2: một khối "df: 6 dòng" tách hai nhánh; nhánh trái "dropna(): An, Dũng, Khang (3 dòng)", nhánh phải "fillna(6.5) trên diem_toan: 6 dòng"; không thêm nút khác
- Ghi chú người nói: Các dòng có thiếu là Bình (điểm toán), Chi (giờ học) và Hà (điểm toán) [W20, mục "Dropping missing data"]. Lựa chọn phụ thuộc tỉ lệ dòng thiếu và ý nghĩa của cột. Cho thảo luận cặp: khi nào bỏ dòng, khi nào điền.
- Nguồn: bài giảng Ví dụ 2; [W20]

### S14 · K3 · LÀM SẠCH: NGOẠI LAI VÀ THANG ĐO
- Thông điệp: ngăn phần 3.
- Chữ trên slide:
  - Tiêu đề: LÀM SẠCH: NGOẠI LAI VÀ THANG ĐO
  - Phụ đề: Khoảng IQR và chuẩn hoá z-score
- Hình: không
- Ghi chú người nói: Giáo trình nêu làm sạch gồm xử lý khuyết, điều chỉnh hoặc loại ngoại lai, chuẩn hoá thang đo [S01, Module 1.2]; quy tắc cụ thể lấy từ tài liệu pandas và scikit-learn.
- Nguồn: [S01, Module 1.2]

### S15 · K5 · NGOẠI LAI THEO KHOẢNG IQR
- Thông điệp: IQR = Q3 − Q1; giá trị nằm ngoài hai ngưỡng được đánh dấu là ngoại lai.
- Chữ trên slide:
  - Q1, Q3: phân vị 25% và 75%
  - quantile(q) với 0 ≤ q ≤ 1, nội suy tuyến tính
  - IQR = Q3 − Q1
  - Quy ước thường dùng: hệ số 1,5
- Hình: CONG-THUC — công thức mục 3.4, chép nguyên văn: `x \text{ là ngoại lai} \iff x < Q_1-1{,}5\cdot\text{IQR} \quad \text{hoặc} \quad x > Q_3+1{,}5\cdot\text{IQR}`. Ghi nguồn dưới hình chỉ cho phần phân vị: [W23]; không ghi nguồn cho hệ số 1,5
- Ghi chú người nói: Phân vị và nội suy tuyến tính mặc định theo [W23]. Hệ số 1,5 của quy tắc IQR là quy ước thường dùng, bài giảng ghi chưa có nguồn, nên nói rõ với sinh viên đây là quy ước. Kết quả Series.quantile là số vô hướng cũng chưa có nguồn.
- Nguồn: [W23]; hệ số 1,5 chưa có nguồn

### S16 · K5 · VÍ DỤ 4: TÌM NGOẠI LAI
- Thông điệp: quy tắc IQR chỉ đánh dấu, không tự quyết định loại bỏ.
- Chữ trên slide:
  - Sắp xếp: 2, 6, 7, 7, 8, 8, 9
  - Q1 = 6,5; Q3 = 8; IQR = 1,5
  - Khoảng giữ lại: [4,25; 10,25]
  - Giá trị 2 bị đánh dấu, cần xem lại bản ghi
- Hình: SO-DO — trục số từ 0 đến 11 với 7 điểm của `df_diem` (2, 6, 7, 7, 8, 8, 9), hai vạch ngưỡng 4,25 và 10,25; điểm 2 tô Crimson, các điểm còn lại tô Navy; số liệu lấy từ lời giải Ví dụ 4
- Ghi chú người nói: Vị trí của quantile(0.25) là 0,25 × (7 − 1) = 1,5, nằm giữa giá trị thứ hai và thứ ba nên Q1 = 6,5; quantile(0.75) ở vị trí 4,5 nên Q3 = 8 [W23]. Cho sinh viên tính tay trước khi hiện kết quả. Trước khi loại điểm 2 phải xem lại bản ghi nhập liệu hoặc ý nghĩa thực tế.
- Nguồn: bài giảng Ví dụ 4; [W23]

### S17 · K5 · CHUẨN HOÁ Z-SCORE
- Thông điệp: z-score dùng μ, σ học từ tập fit, σ tính với mẫu số n.
- Chữ trên slide:
  - μ, σ lấy từ tập dùng để fit
  - σ tính với mẫu số n (ddof = 0)
  - fit tính μ, σ; transform áp dụng cho dữ liệu khác
  - Chia train/test và rò rỉ: Tuần 3
- Hình: CONG-THUC — công thức mục 3.4, chép nguyên văn: `z=\frac{x-\mu}{\sigma}`
- Ghi chú người nói: StandardScaler biến đổi theo công thức này, σ tính với ddof = 0, tương đương numpy.std(x, ddof=0) [W24, mục "Formula"]; quy trình fit/transform theo [W24, mục "fit/transform"]. Nếu tự tính bằng Series.std() của pandas cần kiểm tra tham số ddof; điểm này bài giảng ghi chưa có nguồn.
- Nguồn: [W24]

### S18 · K5 · DATA PIPELINE BA BƯỚC
- Thông điệp: dữ liệu thô đi qua làm sạch, EDA, tạo đặc trưng rồi mới đến mô hình.
- Chữ trên slide:
  - Làm sạch, EDA, tạo đặc trưng
  - Mỗi bước có lý do và kiểm tra được
  - Đầu ra là bảng đặc trưng cho Tuần 3
- Hình: SO-DO — khối mermaid ở cuối mục 3.4, chép nhãn nguyên văn, chiều trái sang phải: "Đọc CSV -> DataFrame thô" → "Làm sạch: giá trị khuyết, ngoại lai (IQR), thang đo (z-score)" → "EDA: phân phối, tương quan, biểu đồ" → "Feature Engineering: tạo đặc trưng mới" → "Bảng đặc trưng cho mô hình (Tuần 3)"
- Ghi chú người nói: Giáo trình mô tả quy trình thành ba bước: làm sạch, EDA và tạo đặc trưng [S01, Module 1.2]. Slide này nối phần làm sạch vừa học với hai phần tiếp theo.
- Nguồn: [S01, Module 1.2]

### S19 · K3 · EDA VÀ TẠO ĐẶC TRƯNG
- Thông điệp: ngăn phần 4.
- Chữ trên slide:
  - Tiêu đề: EDA VÀ TẠO ĐẶC TRƯNG
  - Phụ đề: Nhìn dữ liệu, rồi làm giàu dữ liệu
- Hình: không
- Ghi chú người nói: Chuyển sang trực quan hoá và Feature Engineering.
- Nguồn: bài giảng mục 3.5–3.6.

### S20 · K5 · HISTOGRAM VÀ BOXPLOT
- Thông điệp: histogram cho hình dạng phân phối, boxplot cho trung vị và khoảng tứ phân vị.
- Chữ trên slide:
  - plot.hist(): hình dạng phân phối
  - plot.box(): trung vị và khoảng tứ phân vị
  - Giá trị thiếu của từng cột bị bỏ khi vẽ
  - Biểu đồ đường không thay được histogram
- Hình: MA — khối mã thứ nhất mục 3.5, chép nguyên văn (5 dòng):
  ```python
  import matplotlib.pyplot as plt

  df["diem_toan"].plot.hist(bins=4)   # phân phối điểm toán; 2 ô thiếu bị bỏ khi vẽ
  plt.show()
  df["gio_hoc"].plot.box()            # boxplot giờ học: trung vị và khoảng tứ phân vị
  plt.show()
  ```
- Ghi chú người nói: EDA khảo sát phân phối, tương quan và rút nhận định qua biểu đồ; giáo trình nêu Matplotlib và Seaborn [S01, Module 1.2]. Hàm vẽ của pandas theo [W22, mục "Histograms", "Box plots", "Plotting with missing data"]; histogram diem_toan chỉ dựa trên 4 giá trị đã biết. Biểu đồ đường bằng df.plot() chỉ cho thấy thứ tự dòng [W19, mục "Plotting"]. Tuần này không dạy heatmap tương quan.
- Nguồn: [S01, Module 1.2], [W22], [W19]

### S21 · K5 · TẠO ĐẶC TRƯNG MỚI
- Thông điệp: đặc trưng mới là cột tính từ cột có sẵn, phải có cơ sở nghiệp vụ.
- Chữ trên slide:
  - Biến dữ liệu thô thành đặc trưng giàu thông tin
  - Gán cột mới: df["F"] = s1
  - Pandas ghép theo chỉ số, không theo vị trí
  - Mỗi đặc trưng cần cơ sở nghiệp vụ
- Hình: MA — hai dòng mã mục 3.6, chép nguyên văn:
  ```python
  df["khieu_nai_moi_thang"] = df["so_khieu_nai"] / df["so_thang"]   # tỉ lệ: cột tử chia cột mẫu, theo từng dòng
  df["tong_chi_tieu"] = df["phi_thang"] * df["so_thang"]            # tích: hai cột nhân theo từng dòng
  ```
- Ghi chú người nói: Giáo trình nhấn mạnh Feature Engineering cải thiện trực tiếp chất lượng học của mô hình [S01, Module 1.2]. Cách gán cột mới và ghép theo chỉ số theo [W19, mục "Setting"]. Phép chia, nhân theo phần tử giữa hai cột Series chưa có nguồn trang chính thức, nói như ý tưởng phép toán theo phần tử đã học ở Tuần 1. Việc chứng minh tác động đến mô hình ở Tuần 3 [S01, Chương 1, Bài thực hành].
- Nguồn: [S01, Module 1.2], [W19]

### S22 · K5 · VÍ DỤ 3: KHÁCH RỜI BỎ DỊCH VỤ
- Thông điệp: tạo đặc trưng bằng phép chia phải kiểm tra mẫu số bằng 0 trước.
- Chữ trên slide:
  - Khách 1: 3/12 = 0,25 và 150 × 12 = 1 800
  - Khách 3: so_thang = 0, tỉ lệ không xác định
  - Đếm dòng có mẫu số 0 trước khi dùng
  - Dữ liệu giả lập, không phải khách thật
- Hình: MA — khối mã tạo bảng `churn` trong Ví dụ 3, chép nguyên văn (5 dòng):
  ```python
  churn = pd.DataFrame({
      "so_thang":     [12, 24, 0, 6],
      "so_khieu_nai": [3, 2, 1, 0],
      "phi_thang":    [150, 200, 90, 120],
  })
  ```
- Ghi chú người nói: Bài thực hành giáo trình nêu dự đoán khách rời bỏ dịch vụ như một bài toán bảng [S01, Chương 1, Bài thực hành]. Kiểm tra bằng (churn["so_thang"] == 0).sum() cho 1. Kết quả pandas khi chia cho 0 chưa có nguồn trang chính thức, nên chỉ nói cần quyết định xử lý dòng này và ghi lý do.
- Nguồn: bài giảng Ví dụ 3; [S01, Chương 1, Bài thực hành]

### S23 · K5 · NHỮNG HIỂU LẦM THƯỜNG GẶP
- Thông điệp: bốn hiểu lầm hay gặp khi làm việc với giá trị thiếu.
- Chữ trên slide:
  - isna() coi None là thiếu
  - Thống kê pandas khác NumPy khi có NaN
  - Đếm số dòng trước và sau dropna()
- Hình: BANG — 4 hàng đầu của bảng mục 5 (Hiểu lầm | Thực tế), chép nguyên văn, bỏ cột "Cách nhận biết" và mã trích dẫn trong ô, ghi nguồn [W20] dưới bảng:

  | Hiểu lầm | Thực tế |
  |---|---|
  | `None` và `NaN` là hai thứ khác nhau khi kiểm tra thiếu | `isna()` và `notna()` đều coi `None` là giá trị thiếu |
  | Tổng của cột toàn giá trị thiếu là thiếu | Khi lấy tổng, giá trị `NA` được coi là 0 nên `pd.Series([np.nan]).sum()` cho `0.0` |
  | `pandas.std()` và `numpy.std()` cho kết quả giống nhau khi có NaN | Pandas bỏ qua NaN mặc định; NumPy trả về `nan` |
  | `dropna()` luôn là cách an toàn | Bỏ dòng có thể mất nhiều dữ liệu, như Ví dụ 2 cho thấy (6 dòng còn 3) |
- Ghi chú người nói: Ba hàng còn lại nói miệng: fillna một giá trị điền giống nhau mọi cột [W20, mục "Filling by value"]; ngoại lai theo IQR chỉ đánh dấu [W23]; đặc trưng tính bằng phép chia cần xử lý mẫu số 0 (chưa có nguồn).
- Nguồn: [W20, mục "Values considered “missing”", "Calculations with missing data", "Dropping missing data"]

### S24 · K5 · TÓM TẮT
- Thông điệp: 5 ý cần nhớ.
- Chữ trên slide:
  - read_csv đọc, to_csv ghi; loc theo nhãn, iloc theo vị trí
  - Đếm NaN trước, chọn dropna hay fillna theo lý do
  - Thống kê của pandas bỏ qua NaN, khác NumPy
  - Ngoại lai theo IQR; z-score dùng μ, σ của tập fit
  - Pipeline: làm sạch, EDA, tạo đặc trưng
- Hình: không
- Ghi chú người nói: Theo mục 6 bài giảng. Nhắc rằng phép chia, nhân theo phần tử giữa hai cột vẫn chờ nguồn bổ sung.
- Nguồn: [W19], [W20], [W21], [W23], [W24], [S01, Module 1.2]

### S25 · K5 · KIỂM TRA NHANH
- Thông điệp: 3 câu hỏi không chấm điểm.
- Chữ trên slide:
  - 1. Vì sao mean() của [1, NaN, 3] bằng 2,0?
  - 2. loc và iloc khác nhau khi cắt dòng 0 đến 2?
  - 3. Điền gio_hoc bằng trung bình rồi kiểm tra thế nào?
- Hình: không
- Ghi chú người nói: Câu 1, 2, 3 mục 7; trả lời trên giấy hoặc trên lớp. Câu 1 cần nêu thêm lệnh đếm số giá trị thiếu; câu 3 kiểm tra bằng isna().sum().
- Nguồn: bài giảng mục 7.

### S26 · K3 · THỰC HÀNH
- Thông điệp: chuyển sang buổi TH.
- Chữ trên slide:
  - Tiêu đề: THỰC HÀNH
  - Phụ đề: LAB-02 trên bộ UCI Student Performance
- Hình: không
- Ghi chú người nói: Buổi TH 100 phút: nạp student-mat.csv, EDA, làm sạch, tạo đặc trưng, nộp notebook.
- Nguồn: bài giảng mục 9.

### S27 · K5 · LAB-02: NHIỆM VỤ VÀ NỘP BÀI
- Thông điệp: lab gồm 7 hàm, phần bắt buộc 19 test, kèm notebook EDA và báo cáo.
- Chữ trên slide:
  - Hoàn thiện 7 hàm trong starter/lab02.py
  - Bắt buộc: nhiệm vụ 1 và 2, 19 test tự động
  - Notebook: EDA, khuyết nhân tạo, làm sạch, báo cáo 3 câu
  - Nộp lab02.py và LAB02-<MaSV>.ipynb
  - Chấm: test 6 điểm, mã 2, notebook và báo cáo 2
- Hình: không
- Ghi chú người nói: Nhiệm vụ 3 (clean_and_featurize) là tuỳ chọn, không tính vào 10 điểm. Bộ dữ liệu gốc không có giá trị khuyết [W25], nên notebook tạo khuyết nhân tạo có kiểm soát ở cột G1. Tự kiểm tra bằng LAB_TARGET=starter python -m pytest tests/test_lab02.py -q trước khi nộp. Cách nộp và hạn nộp: giảng viên xác nhận (lab ghi cần bổ sung). Không đưa lời giải lên slide.
- Nguồn: lab-02/README.md

### S28 · K6 · CẢM ƠN
- Thông điệp: kết thúc.
- Chữ trên slide: dùng nguyên slide cảm ơn của mẫu.
- Hình: không
- Ghi chú người nói: Nhắc chuẩn bị tuần 3 (scikit-learn): bảng dữ liệu đã làm sạch tuần này sẽ được dùng để huấn luyện mô hình.
- Nguồn: không.
