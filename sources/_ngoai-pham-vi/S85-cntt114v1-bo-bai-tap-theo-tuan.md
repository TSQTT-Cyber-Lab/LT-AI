<!-- source: S85 | 03-BAI-TAP/CNTT114V1_Bo-bai-tap-theo-tuan.docx -->
# [S85] CNTT114V1_Bo-bai-tap-theo-tuan.docx

Table of Contents

# BỘ BÀI TẬP THEO TUẦN

**Học phần:** CNTT114V1 — Lập trình cho AI và Khoa học dữ liệu **Phiên bản:** 2026 · Tính vào thành phần **A1.2** (10% điểm học phần)

## Quy định chung

| Mục | Quy định |
| --- | --- |
| Hạn nộp | 23h59 chủ nhật của tuần được giao |
| Nơi nộp | Google Classroom **và** push lên repo CNTT114V1-HoTen trên GitHub |
| Định dạng | Tệp .py hoặc notebook .ipynb **đã chạy, còn nguyên kết quả** |
| Tên tệp | W##\_MSSV\_HoTen.py hoặc .ipynb |
| Nộp trễ | Trừ 10%/ngày, quá 5 ngày tính 0 |
| Dùng AI | Được phép. **Bắt buộc** ghi ở đầu bài: dùng công cụ nào, cho phần nào, đã kiểm chứng thế nào. Không khai báo = 0 điểm bài đó |

**Thang điểm chung mỗi bài (10 điểm):**

| Tiêu chí | Điểm |
| --- | --- |
| Chạy đúng, cho kết quả đúng với mọi trường hợp thử | 4 |
| Xử lý đúng trường hợp biên và đầu vào không hợp lệ | 2 |
| Mã sạch: tên biến có nghĩa, có hàm, có chú thích chỗ cần, đã chạy ruff format | 2 |
| Giải thích cách làm bằng lời (trong docstring hoặc ô markdown) | 1 |
| Phần mở rộng | 1 |

Điểm A1.2 cuối kỳ = trung bình các bài, **bỏ 2 bài thấp nhất**.

**Nguyên tắc chấm quan trọng:** một bài chạy đúng nhưng sinh viên không giải thích được khi hỏi sẽ bị trừ điểm nặng. Với sự phổ biến của trợ lý lập trình AI, việc giải thích được mã là ranh giới đáng tin duy nhất.

# Tuần 1 — Thiết lập môi trường làm việc

**CLO 1** · Nộp ảnh chụp màn hình + link repo

1. Cài Python (khuyến nghị 3.14). Chụp màn hình kết quả python --version.
2. Tạo thư mục dự án, tạo **môi trường ảo** .venv, kích hoạt nó. Chụp màn hình có thấy dấu (.venv) ở đầu dòng lệnh.
3. Cài numpy và pandas trong môi trường ảo. Chụp kết quả pip list.
4. Tạo repo GitHub tên CNTT114V1-HoTen. Tạo tệp .gitignore chứa ít nhất .venv/ và .env. Commit và push tệp hello.py in ra họ tên và mã số của em.
5. Nộp link repo.

**Mở rộng (1 điểm):** viết tệp README.md trong repo, mô tả cấu trúc thư mục em định dùng cho cả học kỳ.

**Điểm bẫy khi chấm:** nếu thư mục .venv xuất hiện trong repo GitHub nghĩa là sinh viên chưa hiểu .gitignore — trừ điểm câu 4 và yêu cầu làm lại.

# Tuần 2 — Biến, kiểu dữ liệu và toán tử

**CLO 1** · Nộp .py

1. **Máy tính BMI.** Nhập cân nặng (kg) và chiều cao (m), tính BMI và in phân loại: gầy (<18,5), bình thường (18,5–24,9), thừa cân (25–29,9), béo phì (≥30). Kết quả BMI làm tròn 2 chữ số bằng f-string.
2. **Chuyển đổi nhiệt độ hai chiều.** Cho người dùng chọn chiều chuyển đổi (C→F hoặc F→C) rồi nhập giá trị.
3. **Giải phương trình bậc nhất** ax + b = 0. Xử lý đủ ba trường hợp: a ≠ 0 (một nghiệm), a = 0 và b = 0 (vô số nghiệm), a = 0 và b ≠ 0 (vô nghiệm).
4. **Tính tiền điện** theo bậc thang: 50 kWh đầu giá 1.984 đ, 50 kWh tiếp giá 2.050 đ, phần còn lại giá 2.380 đ. In chi tiết từng bậc và tổng tiền.

**Yêu cầu chung:** mọi đầu vào số phải được ép kiểu đúng và xử lý khi người dùng nhập chữ (dùng try/except nếu đã biết, hoặc ghi chú sẽ bổ sung ở tuần 6).

**Mở rộng (1 điểm):** bài 4 in kết quả dạng bảng thẳng cột bằng f-string có căn lề (:>10, :<15).

**Đáp án tham khảo bài 3:** phần nhiều sinh viên chỉ xử lý a ≠ 0. Hai trường hợp còn lại chính là chỗ phân biệt bài đạt và bài khá.

# Tuần 3 — Cấu trúc điều khiển

**CLO 1** · Nộp .py

1. **Game đoán số.** Máy chọn ngẫu nhiên một số 1–100 (dùng random.randint). Người chơi có tối đa 7 lượt. Mỗi lượt báo “lớn hơn” hoặc “nhỏ hơn”. Hết lượt thì thua và hiện đáp án.
2. **Kiểm tra số nguyên tố.** Viết chương trình kiểm tra một số có phải số nguyên tố không. Chỉ cần kiểm tra ước tới int(n\*\*0.5) + 1 — giải thích trong chú thích **vì sao** đủ.
3. **Bảng cửu chương.** In bảng cửu chương từ 2 đến 9, xếp thành các cột thẳng hàng bằng vòng lặp lồng nhau.
4. **Tam giác sao.** Nhập chiều cao n, in tam giác cân bằng dấu \*.
5. **Phân tích chuỗi.** Nhập một câu, đếm số nguyên âm, số phụ âm, số chữ số và số khoảng trắng.

**Mở rộng (1 điểm):** bài 1 — sau khi kết thúc, hỏi người chơi có muốn chơi lại không, và thống kê số ván thắng/thua.

**Sai lầm dự kiến khi chấm:**

* Bài 2: quên trường hợp n < 2 và n = 2.
* Bài 1: vòng lặp không giảm số lượt còn lại → lặp vô hạn.

# Tuần 4 — Hàm, module và kiểm chứng

**CLO 1** · Nộp 2 tệp: utils.py và main.py

**Yêu cầu chính:** viết module utils.py gồm **4 hàm**, mỗi hàm phải có **docstring** và **gợi ý kiểu**:

| Hàm | Mô tả |
| --- | --- |
| tinh\_bmi(can\_nang: float, chieu\_cao: float) -> float | Trả về BMI làm tròn 2 chữ số |
| phan\_loai\_bmi(bmi: float) -> str | Trả về chuỗi phân loại |
| la\_so\_nguyen\_to(n: int) -> bool | Kiểm tra số nguyên tố |
| dem\_ky\_tu(cau: str) -> dict | Trả về dict đếm nguyên âm, phụ âm, chữ số, khoảng trắng |

**Yêu cầu bổ sung:**

1. Mỗi hàm có **ít nhất 2 câu assert** kiểm chứng, đặt trong khối if \_\_name\_\_ == "\_\_main\_\_": của utils.py.
2. Tệp main.py import từ utils và dùng cả 4 hàm để làm một chương trình hoàn chỉnh.
3. Viết lại bài “tam giác sao” tuần 3 thành hàm ve\_tam\_giac(n: int) -> None.
4. Viết một hàm dùng **list comprehension** để lấy các số chia hết cho 3 và 5 trong khoảng 1–1000.

**Mở rộng (1 điểm):** thêm một hàm nhận tham số mặc định và một hàm trả về nhiều giá trị bằng tuple; giải thích trong docstring khi nào nên dùng.

**Điểm bẫy khi chấm:** hàm dùng print() thay vì return — đây là hiểu nhầm cốt lõi, trừ điểm và yêu cầu sửa. Kiểm tra bằng cách hỏi: *“em dùng kết quả của hàm này cho bước sau thế nào?”*

# Tuần 5 — Cấu trúc dữ liệu

**CLO 1** · Nộp .py hoặc .ipynb

1. **Đếm tần suất từ.** Nhập một đoạn văn, đưa về chữ thường, bỏ dấu câu, đếm tần suất mỗi từ bằng dict, in 5 từ xuất hiện nhiều nhất.
2. **Quản lý danh sách sinh viên.** Dùng list of dict, mỗi sinh viên có mssv, ho\_ten, diem. Viết các hàm: thêm sinh viên, tìm theo mssv, lọc sinh viên điểm ≥ 8, sắp xếp theo điểm giảm dần, tính điểm trung bình lớp.
3. **Khử trùng lặp.** Cho một danh sách có phần tử lặp, dùng set để lấy các phần tử duy nhất, **giữ nguyên thứ tự xuất hiện ban đầu**. (Gợi ý: set không giữ thứ tự, cần kết hợp với list.)
4. **Phép toán tập hợp.** Cho danh sách sinh viên đăng ký môn A và môn B. Tìm: học cả hai môn, chỉ học A, học ít nhất một môn.
5. **So sánh cấu trúc dữ liệu.** Viết đoạn mã tìm một phần tử trong danh sách 100.000 phần tử bằng list và bằng set, đo thời gian bằng time.perf\_counter(). Báo cáo chênh lệch và **giải thích vì sao**.

**Mở rộng (1 điểm):** bài 2 — thêm chức năng lưu danh sách ra tệp CSV và đọc lại (dùng module csv).

**Đáp án tham khảo bài 5:** tìm kiếm trong list phải duyệt tuần tự nên chi phí tăng theo số phần tử; set dùng bảng băm nên thời gian gần như không đổi. Chênh lệch thường vài trăm đến vài nghìn lần. Sinh viên phải báo cáo **số liệu đo được của chính mình**.

# Tuần 6 — Ngoại lệ và tệp tin

**CLO 1** · Nộp .py + tệp dữ liệu

1. **Nhập liệu an toàn.** Viết hàm nhap\_so\_nguyen(thong\_bao: str) -> int lặp lại việc hỏi cho tới khi người dùng nhập đúng số nguyên. Dùng try/except ValueError, **không dùng except: trần**.
2. **Máy tính chia an toàn.** Xử lý riêng ZeroDivisionError và ValueError, mỗi loại có thông báo riêng.
3. **Đọc và thống kê tệp văn bản.** Đọc một tệp .txt tiếng Việt (nhớ encoding="utf-8"), đếm số dòng, số từ, số ký tự. Xử lý trường hợp tệp không tồn tại bằng FileNotFoundError.
4. **Đọc/ghi CSV.** Đọc tệp sinhvien.csv (em tự tạo, ít nhất 10 dòng, có cột mssv, ho\_ten, diem), tính điểm trung bình, lọc sinh viên đạt (≥5) và **ghi ra tệp mới** sinhvien\_dat.csv.
5. **Dùng pathlib.** Viết lại đường dẫn tệp ở bài 3 và 4 bằng Path thay vì nối chuỗi. Giải thích trong chú thích vì sao cách này an toàn hơn khi chuyển máy.

**Mở rộng (1 điểm):** bài 4 — thêm raise ValueError khi tệp CSV thiếu cột bắt buộc, kèm thông báo nêu rõ thiếu cột nào.

**Lưu ý:** đây là bài tập cuối phần Python. Tuần này còn có **bài kiểm tra Python trên máy 60 phút** chiếm 40% điểm A1.1.

# Tuần 7 — NumPy

**CLO 2** · Nộp .ipynb

1. **Đo hiệu năng.** Cộng hai danh sách 5 triệu phần tử bằng vòng lặp Python, đo thời gian. Làm lại bằng mảng NumPy, đo lại. Báo cáo tỉ lệ chênh lệch và giải thích nguyên nhân trong 3–4 câu.
2. **Thao tác mảng.** Tạo ma trận 4×5 số ngẫu nhiên. Thực hiện: lấy hàng 2, lấy cột 3, lấy khối con 2×2 ở góc trên trái, chuyển vị, reshape thành 5×4, và **giải thích khác nhau giữa reshape và chuyển vị**.
3. **Bẫy khung nhìn.** Tạo mảng a, gán b = a[1:4], sửa một phần tử của b, in a. Giải thích kết quả. Sau đó làm lại với b = a[1:4].copy() và so sánh.
4. **Thống kê theo trục.** Cho ma trận điểm 5 sinh viên × 4 môn. Tính điểm trung bình mỗi sinh viên và điểm trung bình mỗi môn. **Chỉ rõ dùng axis nào cho từng trường hợp và vì sao.**
5. **Chuẩn hóa Z-score.** Viết hàm chuẩn hóa một cột về trung bình 0 độ lệch chuẩn 1. Kiểm chứng bằng assert rằng sau chuẩn hóa trung bình ≈ 0.
6. **Chỉ số boolean.** Từ mảng điểm, lọc ra các điểm ≥ 8 và đếm số lượng, không dùng vòng lặp.

**Mở rộng (1 điểm):** dùng broadcasting để chuẩn hóa toàn bộ ma trận điểm theo từng môn trong một dòng lệnh.

# Tuần 8 — Pandas phần 1

**CLO 2** · Nộp .ipynb

**Dữ liệu:** Titanic (titanic.csv trong 07-DU-LIEU-MAU/, hoặc tải từ Kaggle).

1. **Khảo sát bắt buộc.** Chạy đủ shape, head(), info(), describe(), dtypes, isna().sum(). Với mỗi lệnh, viết một câu nhận xét về điều em thấy được.
2. **Chọn dữ liệu.** Trích cột Name, Age, Sex, Survived. Lấy 10 hàng đầu bằng iloc và lấy các hàng có chỉ mục 100–110 bằng loc. **Giải thích khác nhau giữa hai cách.**
3. **Lọc theo điều kiện.** Lọc: hành khách nữ hạng 1; hành khách nam trên 30 tuổi; hành khách dưới 12 tuổi đã sống sót. Với mỗi kết quả, báo cáo số dòng.
4. **Kết hợp điều kiện.** Lọc hành khách vừa trên 60 tuổi vừa đi hạng 3. Chú ý dùng & và **có ngoặc đơn**.
5. **Ghi kết quả.** Ghi bảng hành khách sống sót ra titanic\_songsot.csv với index=False.
6. **Đọc tệp có vấn đề.** Trong 07-DU-LIEU-MAU/ có tệp du-lieu-ban.csv cố ý có dấu phân cách khác thường và giá trị thiếu ghi bằng chuỗi "N/A". Đọc đúng tệp này bằng cách chỉnh tham số của read\_csv.

**Mở rộng (1 điểm):** viết một hàm khao\_sat(df) in gọn toàn bộ 6 thông tin ở bài 1, dùng lại được cho mọi DataFrame.

# Tuần 9 — Pandas phần 2

**CLO 2** · Nộp .ipynb

1. **Ba chiến lược xử lý dữ liệu thiếu.** Với cột Age của Titanic, làm ba cách: xóa dòng, điền trung bình, điền trung vị theo nhóm (Pclass + Sex). Với mỗi cách, báo cáo số dòng còn lại và vẽ biểu đồ phân phối. **Kết luận: em chọn cách nào và vì sao.**
2. **Cột dẫn xuất.** Tạo cột NhomTuoi (trẻ em <12, thanh niên 12–25, trung niên 26–60, cao tuổi >60) và cột DiDdongHanh = SibSp + Parch.
3. **groupby.** Tính tỉ lệ sống sót theo: giới tính; hạng vé; nhóm tuổi; và **kết hợp giới tính × hạng vé**. Trình bày kết quả dạng bảng đọc được.
4. **agg nhiều hàm.** Với mỗi hạng vé, tính đồng thời số hành khách, tuổi trung bình, giá vé trung bình và giá vé cao nhất.
5. **merge.** Tự tạo một DataFrame phụ cang.csv ánh xạ mã cảng (C, Q, S) sang tên đầy đủ. Ghép vào bảng chính bằng merge. Thử cả how="inner" và how="left", giải thích khác nhau về số dòng kết quả.
6. **pivot\_table.** Lập bảng tỉ lệ sống sót với hàng là hạng vé, cột là giới tính.

**Mở rộng (1 điểm):** tìm và báo cáo một phát hiện trong dữ liệu mà đề bài không hỏi, kèm bằng chứng số liệu.

# Tuần 10 — Trực quan hóa dữ liệu

**CLO 2** · Nộp .ipynb + các tệp ảnh đã lưu

**Yêu cầu:** dựng **5 biểu đồ** trên Titanic. Mỗi biểu đồ phải có: đúng loại cho mục đích, nhãn hai trục kèm đơn vị, chú giải nếu có nhiều nhóm, và **tiêu đề là một câu kết luận** chứ không phải nhãn chung chung.

| # | Câu hỏi cần trả lời | Loại biểu đồ gợi ý |
| --- | --- | --- |
| 1 | Tuổi hành khách phân bố thế nào? | Histogram |
| 2 | Tỉ lệ sống sót khác nhau ra sao giữa các hạng vé? | Cột |
| 3 | Giá vé có khác biệt giữa các hạng không, và có ngoại lai không? | Biểu đồ hộp |
| 4 | Tuổi và giá vé có liên quan nhau không? | Phân tán |
| 5 | Các biến số trong dữ liệu tương quan với nhau thế nào? | Heatmap (Seaborn) |

**Yêu cầu bổ sung:**

1. Ghép biểu đồ 1 và 2 vào cùng một hình bằng subplot.
2. Lưu tất cả biểu đồ ra tệp PNG với dpi=150.
3. **Chữa một biểu đồ sai.** Trong 07-DU-LIEU-MAU/ có ảnh bieu-do-sai.png với trục y bị cắt cụt. Chỉ ra lỗi và vẽ lại bản đúng.

**Mở rộng (1 điểm):** kiểm tra bảng màu em dùng có an toàn cho người mù màu không (dùng công cụ mô phỏng trực tuyến), đính kèm ảnh kiểm tra.

**Điểm bẫy khi chấm:** biểu đồ không nhãn trục hoặc tiêu đề kiểu “Biểu đồ 1” thì trừ điểm dù mã chạy đúng.

# Tuần 12 — Học máy với Scikit-learn

**CLO 3** · Nộp .ipynb · *(Tuần 11 không có bài tập riêng do trùng lịch báo cáo A2)*

**Phần A — Hồi quy (4 điểm)**

1. Nạp bộ dữ liệu California Housing từ sklearn.datasets. Chia train/test 80/20 với random\_state cố định.
2. Huấn luyện LinearRegression. Báo cáo MAE, RMSE, R² **trên cả tập train và tập test**.
3. **Diễn giải 3 hệ số quan trọng nhất** bằng câu tiếng Việt hoàn chỉnh, mỗi câu có mệnh đề “khi các yếu tố khác không đổi”.
4. Nhận xét: chênh lệch R² giữa train và test có lớn không? Điều đó nói lên gì?

**Phần B — Phân loại (5 điểm)**

1. Trên Titanic đã làm sạch: mã hóa cột Sex và Embarked, chọn đặc trưng, chia train/test.
2. **Chuẩn hóa đúng thứ tự**: chia trước, fit scaler trên train, transform lên test. Viết chú thích giải thích vì sao không được fit trên toàn bộ dữ liệu.
3. Huấn luyện **3 mô hình**: LogisticRegression, KNeighborsClassifier, DecisionTreeClassifier. Lập bảng so sánh Accuracy, Precision, Recall, F1.
4. Vẽ ma trận nhầm lẫn cho mô hình tốt nhất. **Chỉ rõ ô nào là FP, ô nào là FN** và ý nghĩa nghiệp vụ của từng ô trong bài toán này.
5. **Câu hỏi trọng tâm:** giả sử đây là bài toán dự đoán ai cần được ưu tiên lên xuồng cứu sinh. Nên ưu tiên Precision hay Recall? Bảo vệ lựa chọn bằng lập luận về hậu quả, không phải bằng con số.

**Mở rộng (1 điểm):** thử class\_weight="balanced" và báo cáo thay đổi trên 4 chỉ số.

# Tuần 13 — Phân cụm và gọi API

**CLO 3, CLO 5** · Nộp .ipynb + .py

**Phần A — Phân cụm (4 điểm)**

1. Nạp bộ Mall Customer Segmentation. Chọn hai đặc trưng Annual Income và Spending Score.
2. **Chạy K-Means khi chưa chuẩn hóa và sau khi chuẩn hóa**, vẽ hai kết quả cạnh nhau. Giải thích khác biệt.
3. Vẽ biểu đồ Elbow cho k từ 1 đến 10. Chọn k và giải thích.
4. Trực quan hóa các cụm bằng màu khác nhau, đánh dấu tâm cụm.
5. **Đặt tên cho từng cụm** và viết chân dung 2–3 câu; đề xuất một hành động marketing cho mỗi cụm.

**Phần B — Gọi API (5 điểm)**

1. Viết script thoitiet.py gọi một API thời tiết công khai (ví dụ Open-Meteo, không cần khóa) lấy dự báo 5 ngày cho Nha Trang.
2. Xử lý JSON trả về, in bảng nhiệt độ cao nhất/thấp nhất từng ngày, định dạng thẳng cột.
3. **Xử lý lỗi đầy đủ**: timeout, raise\_for\_status(), bắt requests.exceptions.RequestException. Thử gọi một URL sai để chứng minh chương trình không sập.
4. Đọc một tham số cấu hình (ví dụ tên thành phố) từ **biến môi trường** qua os.getenv, có giá trị mặc định.

**Mở rộng (1 điểm):** lưu kết quả gọi API vào tệp CSV và vẽ biểu đồ đường nhiệt độ theo ngày.

# Tuần 14 — API mô hình ngôn ngữ lớn *(bài tập bắt buộc)*

**CLO 5** · Nộp .py + báo cáo ngắn 1 trang

**Đây là bài tập bắt buộc.** Không nộp bài này thì thành phần A1.2 bị tính điểm 0 cho phần CLO 5. Bài này cũng là bài đánh giá CLO 5 duy nhất ngoài A3.

1. **Chuẩn bị an toàn.** Đăng ký một khóa API mô hình ngôn ngữ lớn (bậc miễn phí). Lưu khóa trong tệp .env, đọc bằng python-dotenv. **Thêm .env vào .gitignore trước khi commit bất cứ thứ gì.** Nộp ảnh chụp nội dung .gitignore.
2. **Gọi API cơ bản.** Viết script gửi một câu hỏi và in phản hồi.
3. **Đầu ra có cấu trúc.** Cho một danh sách 20 bình luận tiếng Việt về một sản phẩm (tự viết hoặc lấy từ dữ liệu công khai). Yêu cầu mô hình phân loại cảm xúc từng bình luận và **trả về JSON đúng định dạng** [{"binh\_luan": "...", "cam\_xuc": "tich\_cuc|trung\_tinh|tieu\_cuc"}]. Đọc JSON vào DataFrame và vẽ biểu đồ cột phân bố cảm xúc.
4. **Xử lý lỗi và giới hạn tốc độ.** Bổ sung: timeout, thử lại tối đa 3 lần khi gặp mã 429, độ trễ tăng dần giữa các lần thử.
5. **Kiểm chứng.** Tự đọc và gán nhãn thủ công 20 bình luận đó. So sánh với kết quả của mô hình. Báo cáo: mô hình đúng bao nhiêu trên 20? Sai ở những bình luận nào và em nghĩ vì sao?
6. **Báo cáo 1 trang, trả lời đủ ba câu:**
   * 1. Chương trình của em gọi API bao nhiêu lần cho một lượt chạy? Nếu mỗi lần tốn 500 đồng thì chi phí một lượt là bao nhiêu?
     2. Nếu 20 bình luận này chứa tên và số điện thoại khách hàng thật, việc gửi chúng lên một dịch vụ đặt ở nước ngoài có vấn đề gì theo **Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15**? Em xử lý thế nào?
     3. Em có nên đặt lệnh gọi LLM này vào khâu tính toán số liệu của một chương trình báo cáo tự động không? Vì sao?

**Mở rộng (1 điểm):** cố tình hỏi mô hình một câu về dữ liệu mà nó không thể biết (ví dụ “doanh thu tháng 3 của cửa hàng là bao nhiêu”). Ghi lại phản hồi. Mô hình có bịa số không? Nếu có, chép nguyên văn vào báo cáo.

**Nguyên tắc chấm:** câu 5 và câu 6 quan trọng hơn phần mã. Sinh viên gọi được API nhưng không kiểm chứng kết quả và không trả lời được câu (b) thì chỉ đạt mức trung bình.

## Phụ lục — Ánh xạ bài tập với CLO

| Tuần | Bài tập | CLO 1 | CLO 2 | CLO 3 | CLO 4 | CLO 5 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Thiết lập môi trường và Git | ● |  |  | ● |  |
| 2 | Biến, kiểu dữ liệu, toán tử | ● |  |  |  |  |
| 3 | Cấu trúc điều khiển | ● |  |  |  |  |
| 4 | Hàm, module, kiểm chứng | ● |  |  |  |  |
| 5 | Cấu trúc dữ liệu | ● |  |  |  |  |
| 6 | Ngoại lệ và tệp tin | ● |  |  |  |  |
| 7 | NumPy |  | ● |  |  |  |
| 8 | Pandas phần 1 |  | ● |  |  |  |
| 9 | Pandas phần 2 |  | ● |  |  |  |
| 10 | Trực quan hóa |  | ● |  |  |  |
| 12 | Học máy Scikit-learn |  |  | ● |  |  |
| 13 | Phân cụm và gọi API |  |  | ● |  | ● |
| 14 | API mô hình ngôn ngữ lớn **(bắt buộc)** |  |  |  |  | ● |

CLO 1 và CLO 2 được phủ dày ở nửa đầu học kỳ. CLO 3 phủ bởi 2 bài. CLO 5 phủ bởi 2 bài, trong đó bài tuần 14 là bắt buộc. CLO 4 được đánh giá chủ yếu qua A2 và A3.