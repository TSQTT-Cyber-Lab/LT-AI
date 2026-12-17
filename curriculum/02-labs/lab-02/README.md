# Bài thực hành tuần 2 — Pandas, trực quan hoá và Data Pipeline

Mã bài: LAB-02 · Học phần AI401 · Buổi thực hành tuần 2 (bài giảng: `curriculum/01-lectures/tuan-02.md`)
Cải biên từ bài tập cũ: không có (registry không có nguồn nhóm `exercise`/`exam`; bài được thiết kế mới trên bộ dữ liệu UCI Student Performance [W25] và các ví dụ của bài giảng LEC-02).

## 1. Mục tiêu
- Đọc file CSV, kiểm tra cấu trúc bảng bằng `head()`, `describe()`, và chọn cột, dòng bằng `loc`, `iloc` — *(CLO2 · Bloom 3)*
- Đếm, điền giá trị khuyết và giải thích lựa chọn điền hay bỏ dòng cho từng cột — *(CLO2 · Bloom 3)*
- Phát hiện ngoại lai bằng khoảng IQR, chuẩn hoá z-score sao cho tập test không rò rỉ thống kê từ tập train — *(CLO2 · Bloom 3)*
- Tạo đặc trưng mới từ các cột có sẵn, kiểm tra kết quả bằng code và vẽ biểu đồ EDA (histogram, boxplot) để nhận xét — *(CLO2 · Bloom 3)*

## 2. Yêu cầu chuẩn bị
- Kiến thức: Tuần 2 (`curriculum/01-lectures/tuan-02.md`, mục 3.1–3.4 và 3.6; Ví dụ 1–4). Tuần 1 về NumPy: `axis`, broadcasting, boolean indexing (`curriculum/01-lectures/tuan-01.md`). Python cơ bản: hàm, ngoại lệ `ValueError`, `FileNotFoundError`. Nếu chưa vững Python cơ bản, xem nội dung tự học bổ sung ở `tuan-01.md`, mục 9.
- Môi trường: Python 3 có `pandas`, `numpy`, `matplotlib`, `pytest`. Có thể làm trên Google Colab (dịch vụ Jupyter không cần cài đặt) [W17] hoặc Jupyter cục bộ. Chỉ cần CPU.
- Phiên bản thư viện: [Cần bổ sung tài liệu: bảng phiên bản pandas, numpy, pytest của học phần, theo đề cương mục 6].
- Dữ liệu cho notebook: bộ UCI Student Performance, file `student-mat.csv` nằm trong `student.zip` [W25]. Bài này không cần dữ liệu để chạy test; các test tự tạo dữ liệu nhỏ.
- Nền tảng khái niệm: quy trình làm sạch, EDA, tạo đặc trưng [S01, Module 1.2]; đọc/ghi CSV [W21]; chọn cột và dòng [W19]; giá trị thiếu [W20]; phân vị [W23]; z-score và quy trình fit/transform [W24]; tiền xử lý học từ tập train [W27].

## 3. Đề bài
Bạn hoàn thiện file `starter/lab02.py` gồm 7 hàm, chia 3 nhiệm vụ tăng dần độ khó. Giữ nguyên tên hàm và chữ ký.

**Phần bắt buộc** là nhiệm vụ 1 và 2 (6 hàm, **19 test** tự động, tính điểm theo mục 6).
**Phần tuỳ chọn** là nhiệm vụ 3 (1 hàm, **6 test** riêng trong `tests/test_optional_pipeline.py`, không tính vào điểm bắt buộc).

### Nhiệm vụ 1 (cơ bản) — `load_grades`, `summarize_missing`, `fill_missing_mean` *(CLO2 · Bloom 3)* — bắt buộc, 9 test
- `load_grades(path, sep=None)`: đọc file CSV thành `DataFrame`, dùng dò dấu phân cách khi `sep=None`. Có thể đọc file dùng dấu `;` hoặc dấu `,`. File không tồn tại thì để lỗi `FileNotFoundError` truyền ra ngoài.
- `summarize_missing(df)`: trả về `Series` số giá trị thiếu của mọi cột (cột không thiếu ghi 0). `None` cũng được tính là thiếu.
- `fill_missing_mean(df, columns)`: trả về bản sao có các cột trong `columns` được điền bằng trung bình đã biết của cột đó. Các cột khác giữ nguyên, đầu vào không bị sửa. Cột không có giá trị đã biết nào thì ném `ValueError`.

### Nhiệm vụ 2 (vận dụng) — `iqr_outlier_mask`, `standardize_train_test`, `add_features` *(CLO2 · Bloom 3)* — bắt buộc, 10 test
- `iqr_outlier_mask(series, k=1.5)`: trả về `Series` kiểu `bool` cùng chỉ số, `True` tại giá trị ngoại lai theo quy tắc IQR với hệ số `k`. Giá trị thiếu không bị đánh dấu. Cột hằng số không có ngoại lai.
- `standardize_train_test(train, test)`: trả về tuple `(train_z, test_z)`. Trung bình và độ lệch chuẩn (ddof = 0) chỉ lấy từ `train`, rồi áp dụng cho cả hai tập [W24]. Nếu `train` có độ lệch chuẩn bằng 0 hoặc không xác định thì ném `ValueError`.
- `add_features(df)`: trả về bản sao có thêm hai cột đặc trưng bắt buộc:
  - `tien_bo` = `G2` − `G1` (chênh lệch giữa hai cột điểm đầu, có thể âm);
  - `diem_tb` = (`G1` + `G2` + `G3`) / 3.
  Cần giải thích cơ sở nghiệp vụ của hai đặc trưng này trong phần báo cáo (xem câu 3 mục 3) [Cần bổ sung tài liệu: ý nghĩa cột G1, G2, G3 theo mô tả biến của trang W25; registry chưa ghi rõ].

Ví dụ kiểm tay: với `[7, 6, 8, 2, 9, 7, 8]`, khoảng IQR cho ngoại lai là `[4,25; 10,25]`, nên chỉ giá trị `2` bị đánh dấu (xem Ví dụ 4, bài giảng LEC-02).

### Nhiệm vụ 3 (mở rộng, tuỳ chọn) — `clean_and_featurize` *(CLO2 · Bloom 3)* — 6 test, không tính điểm bắt buộc
- `clean_and_featurize(df)`: ghép các bước thành một pipeline: điền khuyết ba cột `G1`, `G2`, `G3` bằng trung bình (tái sử dụng `fill_missing_mean`), tạo hai đặc trưng (`add_features`), rồi đếm ngoại lai của cột `absences` (`iqr_outlier_mask`). Trả về tuple `(bảng_ra, báo_cáo)`.
- `báo_cáo` là `dict` có đúng 5 khoá: `so_dong_vao`, `so_dong_ra`, `thieu_truoc` (tổng ô thiếu của bảng vào), `thieu_sau` (tổng ô thiếu của bảng ra), `ngoai_lai_absences`. Pipeline không bỏ dòng nào.

### Phần thực hành trên notebook — EDA và báo cáo *(CLO2 · Bloom 3)*
Nộp kèm notebook `LAB02-<MaSV>.ipynb` gồm:
1. Đọc `student-mat.csv` bằng `load_grades`, in `head()` và `describe()`. Chọn một nhóm cột theo nhãn bằng `loc` (ví dụ `df.loc[:, ["G1", "G2", "G3"]]`) và một khối theo vị trí bằng `iloc` (ví dụ `df.iloc[:5, :3]`). Ghi một câu giải thích khác biệt: `loc` lấy theo nhãn, lát cắt có cả cận cuối; `iloc` lấy theo vị trí, cận cuối bị loại trừ [W19]. Vẽ ít nhất **một histogram** (cột `G3`) và **một boxplot** (cột `absences`) bằng hàm vẽ của pandas [W22]. Ghi một nhận xét cho mỗi biểu đồ.
2. Tạo khuyết nhân tạo có kiểm soát: sao chép bảng, rồi đặt `G1` thành thiếu ở các dòng có chỉ số chia hết cho 10 (`df.index % 10 == 0`). Ghi rõ số ô thiếu vì trang [W25] ghi bộ dữ liệu không có giá trị khuyết. Gọi `summarize_missing` trước và sau khi xử lý. Lưu ý: điền khuyết trên toàn bảng như bước này chỉ phục vụ EDA; khi huấn luyện mô hình, trung bình và độ lệch chuẩn phải học từ tập train rồi áp dụng cho tập test [W27].
3. **Làm sạch thủ công (bắt buộc):** điền `G1` đang thiếu bằng `fill_missing_mean(df, ["G1"])`; đánh dấu ngoại lai của `absences` bằng `iqr_outlier_mask(df["absences"])` và ghi số giá trị được đánh dấu. Gọi `summarize_missing` lần nữa để so sánh với bước 2.
4. **Pipeline gộp (tuỳ chọn, chỉ làm nếu đã làm nhiệm vụ 3):** chạy `clean_and_featurize` trên bảng đã tạo khuyết và in báo cáo. Bước này không tính vào điểm bắt buộc.

**Phần báo cáo** — trả lời trong ô Markdown của notebook, mỗi câu tối đa khoảng 6 dòng:
1. *(CLO2 · Bloom 3)* Với khuyết nhân tạo ở bước 2, bạn chọn `fill_missing_mean` hay `dropna()` cho cột `G1`? Lý do dựa trên tỉ lệ ô thiếu và ý nghĩa cột. Nêu một điểm yếu của cách chọn bạn không chọn.
2. *(CLO2 · Bloom 3)* `iqr_outlier_mask` đánh dấu bao nhiêu giá trị ngoại lai của `absences`? Với một giá trị được đánh dấu, bạn giữ hay loại, và dựa trên căn cứ nào (ý nghĩa dữ liệu, không chỉ dựa vào con số ngưỡng).
3. *(CLO2 · Bloom 3)* Giải thích vì sao `standardize_train_test` lấy thống kê từ `train` thay vì từ `test`, và đặc trưng `tien_bo` hoặc `diem_tb` có cơ sở nghiệp vụ gì. Căn cứ: [W24] và [W27].

**Thời lượng và phân công:** theo kế hoạch buổi thực hành của LEC-02 (mục 9), khoảng 100 phút trên lớp. Ước tính: nhiệm vụ 1–2 và notebook EDA ở lớp; nhiệm vụ 3 và hoàn thiện báo cáo ở nhà. [Cần bổ sung tài liệu: giảng viên xác nhận phân bổ thời gian, vì nhiệm vụ 1–2 cộng EDA có thể vượt 100 phút.]

## 4. Hướng dẫn thực hiện
1. **Chuẩn bị môi trường.** Mở Colab hoặc Jupyter cục bộ, kiểm tra `import pandas`, `import matplotlib`, `import pytest`. Trên máy cục bộ, cài thiếu bằng `pip install pandas numpy matplotlib pytest`.
2. **Lấy dữ liệu.** Tải `student.zip` từ trang [W25], giải nén và lấy `student-mat.csv`. Đặt file cạnh notebook.
3. **Lấy khung mã.** Mở `starter/lab02.py` và sửa trực tiếp. Làm nhiệm vụ 1 trước:
   - `load_grades`: tìm hiểu tham số `sep` và cách pandas tự dò dấu phân cách [W21]. Lưu ý: file dùng dấu `;` mà số thập phân viết kiểu `7,5` cần `decimal=","`; hàm `load_grades` không xử lý trường hợp này, nên khi gặp hãy đọc bằng `pd.read_csv(..., sep=";", decimal=",")` và ghi vào báo cáo.
   - `summarize_missing`: tìm hiểu hàm kiểm tra giá trị thiếu [W20] và cách cộng mặt nạ theo cột [Cần bổ sung tài liệu: trang chính thức pandas cho `isna().sum()`].
   - `fill_missing_mean`: tìm hiểu cách trung bình của pandas xử lý giá trị thiếu [W20], và trường hợp cột không có giá trị đã biết.
4. **Làm nhiệm vụ 2.**
   - `iqr_outlier_mask`: tìm hiểu cách tính phân vị với `quantile` và nội suy mặc định [W23]. So sánh một `Series` với một ngưỡng cho ra gì.
   - `standardize_train_test`: đọc phần `fit`/`transform` và tham số `ddof` của `StandardScaler` [W24]. Xác định tham số nào được tính từ `train`.
   - `add_features`: làm việc trên bản sao; phép toán giữa hai cột là phép toán theo từng dòng [Cần bổ sung tài liệu: trang chính thức pandas về phép trừ và cộng theo phần tử giữa hai cột Series].
5. **Kiểm tra bản của bạn** sau mỗi nhiệm vụ. Từ thư mục bài lab, chạy:
   - Linux/macOS/Git Bash: `LAB_TARGET=starter python -m pytest tests/test_lab02.py -q`
   - PowerShell: `$env:LAB_TARGET="starter"; python -m pytest tests/test_lab02.py -q`

   Mục tiêu: 19/19 test bắt buộc đạt. Không chạy không có `LAB_TARGET`, vì khi đó bộ test kiểm tra lời giải tham khảo.
6. **Làm nhiệm vụ 3 (tuỳ chọn)** khi 19 test bắt buộc đã đạt. Kiểm tra bằng `LAB_TARGET=starter python -m pytest tests/test_optional_pipeline.py -q`.
7. **Notebook EDA và khuyết nhân tạo.** Làm theo mục 3, phần thực hành trên notebook. Ghi số ô thiếu trước và sau khi xử lý.
8. **Viết báo cáo.** Trả lời 3 câu ở mục 3. Mỗi câu phải có lý do và căn cứ.
9. **Chạy notebook từ đầu đến cuối** (Runtime → Restart and run all trên Colab, hoặc Kernel → Restart & Run All cục bộ) để chắc chắn không có ô phụ thuộc trạng thái cũ.

## 5. Sản phẩm nộp
- `lab02.py`: hoàn thiện 6 hàm bắt buộc, giữ nguyên tên và chữ ký. Hàm nhiệm vụ 3 là tuỳ chọn, nên hoàn thiện nếu có thể.
- `LAB02-<MaSV>.ipynb`: notebook gồm đọc dữ liệu, ví dụ `loc` và `iloc` kèm câu giải thích, EDA với ít nhất một histogram và một boxplot, bước tạo khuyết nhân tạo, làm sạch thủ công bằng `fill_missing_mean` và `iqr_outlier_mask` (bắt buộc), kết quả `clean_and_featurize` (tuỳ chọn, nếu làm nhiệm vụ 3), và phần trả lời 3 câu báo cáo.
- Cách nộp và hạn nộp: [Cần bổ sung tài liệu: giảng viên xác nhận cách nộp (file riêng hay nén thành `LAB02-<MaSV>.zip`) và hạn nộp].
- Tự kiểm tra trước khi nộp: `LAB_TARGET=starter python -m pytest tests/test_lab02.py -q` phải đạt 19/19 test bắt buộc.

## 6. Tiêu chí chấm (Rubric — tổng 10 điểm)

Thang điểm chỉ tính trên **phần bắt buộc** (nhiệm vụ 1–2). Nhiệm vụ 3 là phần tuỳ chọn, không tính vào 10 điểm (xem mục 3). Tiêu chí A chấm theo số test đạt trên 19 test bắt buộc (`tests/test_lab02.py`). Tiêu chí B và C chấm theo đọc mã, notebook và báo cáo.

| Tiêu chí | Giỏi (100%) | Khá (75%) | Đạt (50%) | Chưa đạt (0–25%) | Điểm |
|---|---|---|---|---|---|
| **A. Tính đúng đắn** (test tự động, 19 test bắt buộc; 6,0 điểm) | 19/19 test đạt | 15–18 test đạt | 10–14 test đạt | 0–9 test đạt | 6,0 / 4,5 / 3,0 / 0–1,5 |
| **B. Mã nguồn và xử lý dữ liệu** (2,0 điểm) | Không sửa đầu vào; dùng thống kê từ `train` đúng cách; tên và docstring rõ; xử lý trường hợp biên (cột thiếu toàn bộ, sigma bằng 0) | Đúng kết quả nhưng thiếu một trường hợp biên, hoặc thiếu docstring một hàm | Đúng một phần: có hàm đúng nhưng dùng thống kê của `test` ở `standardize_train_test`, hoặc sửa đầu vào | Không chạy được, hoặc sai kiểu dữ liệu đầu vào/đầu ra | 2,0 / 1,5 / 1,0 / 0–0,5 |
| **C. Notebook, EDA và báo cáo CLO2** (2,0 điểm) | Có đủ histogram và boxplot kèm nhận xét; chọn cột/dòng bằng `loc` và `iloc` đúng, giải thích được khác biệt; làm sạch thủ công đúng bằng `fill_missing_mean` và `iqr_outlier_mask`, xử lý khuyết có lý do theo cột; trả lời đúng cả 3 câu, có căn cứ từ [W19], [W20], [W23], [W24], [W27] | Đủ biểu đồ, `loc`/`iloc` và 3 câu, nhưng lý do chung chung hoặc thiếu căn cứ | Đúng một phần (1–2 câu, thiếu biểu đồ, hoặc thiếu `loc`/`iloc`) | Sai, thiếu, hoặc không nộp | 2,0 / 1,5 / 1,0 / 0–0,5 |

Ghi chú:
- Tổng điểm = A + B + C, làm tròn đến 0,5.
- Nếu một hàm bắt buộc gây lỗi khi import hoặc không chạy được, tiêu chí B tối đa ở mức Chưa đạt.
- Phần tuỳ chọn (nhiệm vụ 3, 6 test trong `tests/test_optional_pipeline.py`) không nằm trong thang 10 điểm. Nếu giảng viên quyết định cộng điểm khuyến khích, sẽ ghi rõ tại đây.
