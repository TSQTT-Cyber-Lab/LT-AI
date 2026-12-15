<!-- source: S10 | 01-BAI-GIANG/Kich-ban-giang-day/CNTT114V1_Kich-ban-giang-day-15-buoi.docx -->
# [S10] CNTT114V1_Kich-ban-giang-day-15-buoi.docx

Table of Contents

# KỊCH BẢN GIẢNG DẠY 15 BUỔI

**Học phần:** CNTT114V1 — Lập trình cho AI và Khoa học dữ liệu **Thời lượng mỗi buổi:** 4 tiết (180 phút, nghỉ giữa buổi 15 phút) · **Phiên bản:** 2026 Dùng kèm CNTT114V1\_De-cuong-chi-tiet\_2026.docx

## Cách dùng tài liệu này

Đây là học phần **thực hành**. Nguyên tắc xuyên suốt: **thời lượng live-coding phải nhiều hơn thời lượng chiếu slide**. Slide dùng để chốt khái niệm, không dùng để dạy cú pháp — cú pháp phải được gõ trước mặt sinh viên, kể cả những lúc gõ sai.

Ký hiệu: **[TG]** thời gian · **[SLIDE]** slide tương ứng · **[?]** câu hỏi dẫn dắt · **[CODE]** live-coding · **[CHỐT]** thông điệp phải đọng lại.

Slide cần soạn mới: **W02, W04, W06, W15** và mẫu slide báo cáo A2 ở buổi 11.

**Quy tắc lớp học nên công bố từ buổi 1:**

1. Mở máy tính từ phút đầu tiên. Không có buổi nào chỉ ngồi nghe.
2. Được dùng trợ lý AI, nhưng phải khai báo và phải giải thích được mã của mình.
3. Gõ theo giảng viên trong phần live-coding. Sinh viên nào không gõ sẽ không làm được bài tập.
4. Lỗi là chuyện bình thường. Ai gặp lỗi lạ thì giơ tay — cả lớp cùng đọc thông báo lỗi.

# BUỔI 1 — Giới thiệu học phần và thiết lập môi trường

**Mục tiêu:** mọi sinh viên rời lớp với môi trường Python chạy được và một repo GitHub đã có commit đầu tiên. **CLO 1.**

**[SLIDE] W01a, W01b**

| [TG] | Nội dung |
| --- | --- |
| 0–20 | Giới thiệu đề cương: cách tính điểm, lịch giao A2 (tuần 6) và A3 (tuần 11), quy định dùng AI, quy định không commit khóa API. Công bố 4 quy tắc lớp học. |
| 20–45 | **Khoa học dữ liệu là gì.** Ba ví dụ ngắn có số liệu. Phân biệt AI / ML / DL / DS. Năm vai trò nghề nghiệp và công cụ tương ứng. [?] *“Vì sao ngành này chọn Python chứ không phải Java hay C++?”* → hệ sinh thái thư viện, cú pháp gần với mô tả toán học, cộng đồng. |
| 45–60 | Nghỉ |
| 60–110 | **[CODE] Cài đặt môi trường — làm cùng cả lớp, từng bước một.** Cài Python 3.14 (hoặc kiểm tra bản có sẵn bằng python --version). Tạo thư mục dự án. **Tạo môi trường ảo**: python -m venv .venv rồi kích hoạt. Cài gói đầu tiên: pip install numpy. [CHỐT] *“Mỗi dự án một môi trường ảo. Cài thẳng vào Python hệ thống là nguyên nhân số một khiến máy hỏng ở buổi Pandas.”* Mở VS Code, chọn đúng interpreter. Chạy Jupyter Notebook. Mở Google Colab làm phương án dự phòng cho máy yếu. |
| 110–155 | **[CODE] Git và GitHub.** git init, git add, git commit, tạo repo trên GitHub, git remote add, git push. Tạo .gitignore với .venv/ và .env. [CHỐT] *“Từ hôm nay mọi bài tập đều nằm trong repo này. Cuối kỳ lịch sử commit là bằng chứng em đã làm bài.”* |
| 155–180 | Viết script Python đầu tiên hello.py, commit, đẩy lên GitHub. Kiểm tra từng sinh viên đã push thành công. Giao bài tập tuần 1. |

**Về nhà [A1.2]:** hoàn tất môi trường trên máy cá nhân, nộp link repo GitHub và ảnh chụp python --version cùng pip list.

**Sai lầm sinh viên thường mắc:**

* Cài Python từ Microsoft Store rồi không tìm thấy pip — hướng dẫn cài từ python.org và tick *“Add Python to PATH”*.
* Quên kích hoạt môi trường ảo rồi thắc mắc “em cài rồi mà báo không có thư viện”. Dạy cách nhận biết: dấu (.venv) ở đầu dòng lệnh.
* Commit cả thư mục .venv lên GitHub (hàng nghìn tệp). Bắt buộc tạo .gitignore ngay từ buổi 1.

# BUỔI 2 — Nền tảng Python

**Mục tiêu:** sinh viên viết được chương trình nhận đầu vào, tính toán và in kết quả có định dạng. **CLO 1.**

**[SLIDE] W02 — CẦN SOẠN MỚI** *(hiện nội dung này đang nằm chung trong W01b, tệp 39 MB quá nặng cho một buổi)*

| [TG] | Nội dung |
| --- | --- |
| 0–15 | Kiểm tra nhanh: 5 câu về buổi 1. Xử lý các máy chưa cài xong. |
| 15–45 | **[CODE] Biến và kiểu dữ liệu.** int, float, str, bool. type(). Ép kiểu và lỗi hay gặp: int("abc"). [?] *“10 / 3 cho kết quả gì? Còn 10 // 3?”* → phép chia luôn trả float, chia lấy nguyên dùng //. |
| 45–75 | **[CODE] Toán tử.** Số học, so sánh, logic (and, or, not). Thứ tự ưu tiên. Bẫy kinh điển: 0.1 + 0.2 != 0.3 — giải thích ngắn gọn về số thực dấu phẩy động, không đi sâu. |
| 75–90 | Nghỉ |
| 90–120 | **[CODE] Nhập/xuất và f-string.** input() luôn trả về chuỗi. print() với nhiều tham số. **f-string**: f"Tên: {ten}, điểm: {diem:.2f}". [CHỐT] *“Từ buổi này trở đi dùng f-string, không dùng phép cộng chuỗi hay %.”* |
| 120–140 | **Thụt lề và PEP 8.** Vì sao Python bắt buộc thụt lề. Quy ước đặt tên biến. Cài ruff và chạy ruff format để định dạng tự động. [CHỐT] *“Máy lo phần định dạng, em lo phần logic.”* |
| 140–180 | **Thực hành:** tính chỉ số BMI kèm phân loại; chuyển đổi nhiệt độ hai chiều; giải phương trình bậc nhất có xử lý trường hợp a = 0. Commit và push. |

**Về nhà [A1.2]:** bài tập tuần 2.

**Sai lầm sinh viên thường mắc:**

* Quên rằng input() trả về chuỗi → input() + 1 báo lỗi. Đây là lỗi số một của buổi này, nên chủ động gây lỗi trước mặt lớp.
* Dùng = thay == trong điều kiện.
* Đặt tên biến tiếng Việt có dấu hoặc trùng tên hàm dựng sẵn (list, str, sum).

# BUỔI 3 — Cấu trúc điều khiển

**Mục tiêu:** sinh viên viết được chương trình có rẽ nhánh và lặp, và tự gỡ được lỗi cú pháp thông thường. **CLO 1.**

**[SLIDE] W03**

| [TG] | Nội dung |
| --- | --- |
| 0–15 | Kiểm tra nhanh về buổi 2. |
| 15–50 | **[CODE] Rẽ nhánh.** if / elif / else. Điều kiện lồng nhau và cách tránh lồng quá sâu bằng cách thoát sớm. [?] Đưa một đoạn có if và elif viết sai thứ tự, hỏi lớp kết quả in ra là gì rồi mới chạy. |
| 50–90 | **[CODE] Vòng lặp for.** range() với 1, 2, 3 tham số. Duyệt trực tiếp trên chuỗi và danh sách. enumerate(). [CHỐT] *“Trong Python, duyệt trực tiếp trên phần tử tự nhiên hơn duyệt theo chỉ số.”* |
| 90–105 | Nghỉ |
| 105–135 | **[CODE] Vòng lặp while, break, continue.** Vòng lặp vô hạn và cách thoát. Vòng lặp lồng nhau với bảng cửu chương. |
| 135–160 | **Kỹ thuật gỡ lỗi — phần quan trọng nhất buổi này.** Đọc traceback từ **dưới lên**: dòng cuối là loại lỗi, dòng trên là vị trí. Ba loại lỗi hay gặp: SyntaxError, IndentationError, NameError. Dùng print() để kiểm tra giá trị biến. Đặt breakpoint trong VS Code và chạy từng dòng. |
| 160–180 | **Thực hành:** game đoán số có giới hạn lượt; kiểm tra số nguyên tố; in tam giác sao. |

**Về nhà [A1.2]:** bài tập tuần 3.

**Sai lầm sinh viên thường mắc:**

* Sai lệch chỉ số của range(n) — nghĩ là chạy tới n chứ không phải n-1.
* Sửa danh sách trong khi đang duyệt chính danh sách đó.
* Vòng lặp while không cập nhật biến điều kiện → treo máy. Dạy Ctrl+C để dừng.

# BUỔI 4 — Hàm, module và package

**Mục tiêu:** sinh viên đóng gói được logic thành hàm tái sử dụng và tổ chức mã thành module. **CLO 1.**

**[SLIDE] W04 — CẦN SOẠN MỚI**

| [TG] | Nội dung |
| --- | --- |
| 0–15 | Kiểm tra nhanh về buổi 3. |
| 15–30 | **Mở đầu bằng vấn đề.** Chiếu một script 60 dòng có ba đoạn giống nhau lặp lại. [?] *“Nếu phải sửa công thức, em sửa mấy chỗ? Nếu quên một chỗ thì sao?”* → dẫn tới nhu cầu về hàm. |
| 30–80 | **[CODE] Hàm.** def, tham số, return. Tham số mặc định. Tham số theo tên. Hàm không return trả về None. **Docstring**. **Gợi ý kiểu**: def tinh\_bmi(cannang: float, chieucao: float) -> float: — giải thích đây là chú thích cho người đọc và cho IDE, Python không ép buộc. |
| 80–100 | **[CODE] Phạm vi biến.** Biến cục bộ và toàn cục. Gây lỗi có chủ đích: sửa biến toàn cục trong hàm mà không khai báo global. [CHỐT] *“Hàm nên nhận đầu vào qua tham số và trả kết quả qua return, không nên đụng vào biến bên ngoài.”* |
| 100–115 | Nghỉ |
| 115–145 | **[CODE] Module và package.** Tách các hàm ra tệp utils.py, import từ tệp khác. if \_\_name\_\_ == "\_\_main\_\_": và ý nghĩa của nó. Cài gói bên ngoài bằng pip / uv. |
| 145–165 | **List comprehension.** Viết [x\*\*2 for x in range(10)] và đối chiếu với vòng lặp tương đương. Có điều kiện lọc. [CHỐT] *“Ngắn gọn chỉ có giá trị khi vẫn đọc được. Comprehension lồng ba tầng thì nên quay lại vòng lặp.”* |
| 165–180 | **assert để tự kiểm chứng.** Viết assert tinh\_bmi(60, 1.7) == pytest.approx(20.76). Giới thiệu ý tưởng kiểm thử. [CHỐT] *“Viết xong một hàm, việc tiếp theo là chứng minh nó đúng, không phải chạy thử bằng mắt.”* |

**Về nhà [A1.2]:** bài tập tuần 4 — viết module utils.py gồm 4 hàm, mỗi hàm có docstring và ít nhất 2 câu assert.

**Sai lầm sinh viên thường mắc:**

* Dùng print() trong hàm thay vì return, rồi không dùng được kết quả cho bước sau. Đây là hiểu nhầm quan trọng nhất của buổi.
* Đặt giá trị mặc định là danh sách rỗng (def f(x=[])) — bẫy kinh điển; nêu ngắn gọn và bảo dùng None.
* Quên return → hàm trả None mà sinh viên tưởng lỗi thư viện.

# BUỔI 5 — Cấu trúc dữ liệu

**Mục tiêu:** sinh viên chọn được cấu trúc dữ liệu phù hợp cho từng bài toán, không chỉ dùng danh sách cho mọi thứ. **CLO 1.**

**[SLIDE] W05**

| [TG] | Nội dung |
| --- | --- |
| 0–15 | Kiểm tra nhanh về buổi 4. |
| 15–45 | **[CODE] Chuỗi.** Chỉ số, cắt lát, chuỗi là bất biến. Các phương thức: split, join, strip, replace, lower, startswith. |
| 45–85 | **[CODE] Danh sách và tuple.** Khởi tạo, truy cập, cắt lát, append / insert / remove / pop, sort và sorted. Tuple bất biến — dùng khi nào (khóa của dict, trả nhiều giá trị từ hàm). **Bẫy tham chiếu:** b = a rồi sửa b thì a cũng đổi; dùng a.copy(). |
| 85–100 | Nghỉ |
| 100–140 | **[CODE] Set và dictionary.** Set: phần tử duy nhất, khử trùng lặp trong một dòng, phép hợp/giao/hiệu. Dict: cặp khóa-giá trị, get() với giá trị mặc định, duyệt items(). Ứng dụng: đếm tần suất từ. |
| 140–165 | **Bảng chọn cấu trúc dữ liệu.** Lập bảng trên bảng: cần thứ tự? cần sửa? cần tra cứu nhanh theo khóa? cần loại trùng? [?] *“Danh bạ điện thoại 10.000 người, tìm số theo tên — dùng list hay dict? Vì sao?”* → giải thích trực quan về chi phí tìm kiếm. |
| 165–180 | **Thực hành:** đếm tần suất từ trong đoạn văn; quản lý danh sách sinh viên bằng list of dict, lọc và sắp xếp theo điểm. |

**Về nhà [A1.2]:** bài tập tuần 5.

**Sai lầm sinh viên thường mắc:**

* Dùng list cho mọi bài toán, kể cả khi cần tra cứu theo khóa.
* Gán b = a tưởng là sao chép. Đây là lỗi rất khó phát hiện, phải minh họa trực quan.
* Sửa dict trong lúc đang duyệt nó.

# BUỔI 6 — Ngoại lệ, tệp tin và kiểm tra Python · **GIAO A2**

**Mục tiêu:** sinh viên viết được chương trình đọc/ghi tệp có xử lý lỗi; chốt năng lực Python nền tảng. **CLO 1.**

**[SLIDE] W06 — CẦN SOẠN MỚI**

| [TG] | Nội dung |
| --- | --- |
| 0–35 | **[CODE] Ngoại lệ.** try / except / else / finally. **Bắt đúng loại ngoại lệ**, không dùng except: trần. raise để báo lỗi chủ động. [CHỐT] *“except: pass là cách giấu lỗi, không phải cách xử lý lỗi.”* |
| 35–75 | **[CODE] Tệp tin.** open() và các chế độ; **câu lệnh with** và vì sao luôn dùng nó. Đọc toàn bộ, đọc từng dòng. Ghi và ghi nối. **pathlib**: Path("data") / "sales.csv" thay cho nối chuỗi thủ công — chạy đúng trên cả Windows và Linux. Đọc/ghi CSV bằng module csv. Vấn đề mã hóa tiếng Việt: luôn encoding="utf-8". |
| 75–90 | Nghỉ |
| 90–110 | **Ôn tập tổng hợp phần Python.** Một sơ đồ duy nhất nối toàn bộ 6 buổi: dữ liệu vào → cấu trúc lưu trữ → xử lý bằng hàm và vòng lặp → kết quả ra tệp. Giải đáp thắc mắc. |
| 110–170 | **KIỂM TRA PYTHON TRÊN MÁY — 60 phút.** 4 bài lập trình. Cho phép tra tài liệu chính thức (docs.python.org). **Không cho dùng trợ lý AI, không cho dùng Internet ngoài tài liệu chính thức.** Chiếm 40% điểm A1.1. |
| 170–180 | **GIAO ĐỀ TÀI A2.** Phát ngân hàng đề tài và rubric; giải thích hạn đăng ký và hạn nộp (tuần 11). |

**Về nhà:** đăng ký đề tài A2 trước chủ nhật.

# BUỔI 7 — Thư viện NumPy

**Mục tiêu:** sinh viên hiểu vì sao cần mảng NumPy thay vì danh sách Python và thao tác được trên mảng nhiều chiều. **CLO 2.**

**[SLIDE] W07**

| [TG] | Nội dung |
| --- | --- |
| 0–20 | Trả bài kiểm tra buổi 6, chữa những lỗi phổ biến nhất. |
| 20–45 | **[CODE] Mở đầu bằng đo đạc.** Cộng hai danh sách 10 triệu phần tử bằng vòng lặp Python, đo thời gian. Làm lại bằng NumPy, đo lại. Chiếu hai con số cạnh nhau. [CHỐT] *“Đây là lý do toàn bộ hệ sinh thái dữ liệu của Python xây trên NumPy.”* Giải thích ngắn: mảng NumPy là khối bộ nhớ liên tục cùng kiểu, phép toán chạy ở tầng C. |
| 45–85 | **[CODE] ndarray.** shape, dtype, ndim. Khởi tạo: array, zeros, ones, arange, linspace. Chỉ số và cắt lát mảng 1 chiều và 2 chiều. **Cắt lát trả về khung nhìn, không phải bản sao** — minh họa bằng cách sửa lát cắt rồi in mảng gốc. |
| 85–100 | Nghỉ |
| 100–140 | **[CODE] Phép toán và broadcasting.** Phép toán từng phần tử. reshape. Broadcasting: cộng vector vào ma trận — vẽ sơ đồ minh họa quy tắc. Hàm thống kê mean, sum, std và **tham số axis** — đây là chỗ sinh viên hay nhầm, minh họa bằng ma trận 3×4 và so sánh axis=0 với axis=1. |
| 140–180 | **Thực hành:** phép toán ma trận (cộng, nhân, chuyển vị); chuẩn hóa Z-score một cột dữ liệu điểm số; tìm phần tử thỏa điều kiện bằng chỉ số boolean. |

**Về nhà [A1.2]:** bài tập tuần 7. **Video tự học:** thư mục 08-VIDEO/NumPy-chi-tiet (12 video).

**Sai lầm sinh viên thường mắc:**

* Nhầm axis=0 với axis=1. Mẹo: axis là chiều bị *thu gọn*.
* Dùng vòng lặp Python trên mảng NumPy — mất hết lợi ích. Nhắc lại con số đo được ở đầu buổi.

# BUỔI 8 — Pandas phần 1

**Mục tiêu:** sinh viên nạp được dữ liệu thật vào DataFrame, khảo sát và lọc được theo điều kiện. **CLO 2.**

**[SLIDE] W08**

| [TG] | Nội dung |
| --- | --- |
| 0–15 | Kiểm tra nhanh về NumPy. |
| 15–40 | **Series và DataFrame.** Quan hệ với NumPy: DataFrame là bảng có nhãn hàng và nhãn cột. Chỉ mục (index) là gì và vì sao nó quan trọng. |
| 40–80 | **[CODE] Đọc dữ liệu.** read\_csv với các tham số hay dùng: sep, encoding, parse\_dates, na\_values. read\_excel. **Khảo sát bắt buộc sau khi đọc**: shape, head, info, describe, dtypes, isna().sum(). [CHỐT] *“Năm lệnh này chạy ngay sau mỗi lần đọc dữ liệu, không có ngoại lệ.”* |
| 80–95 | Nghỉ |
| 95–140 | **[CODE] Chọn và lọc dữ liệu.** Chọn cột bằng df["cot"] và df[["a","b"]]. **loc và iloc** — dành đủ thời gian, đây là chỗ nhầm nhiều nhất: loc theo nhãn, iloc theo vị trí. Lọc theo điều kiện; kết hợp nhiều điều kiện bằng & và | **có ngoặc đơn**. isin(), between(). |
| 140–165 | **[CODE] Ghi dữ liệu.** to\_csv, to\_excel, tham số index=False và vì sao thường cần nó. |
| 165–180 | **Thực hành trên Titanic:** lọc hành khách nam trên 30 tuổi hạng nhất; đếm số hành khách theo cảng lên tàu. |

**Về nhà [A1.2]:** bài tập tuần 8.

**Sai lầm sinh viên thường mắc:**

* Quên ngoặc đơn khi kết hợp điều kiện: df[df.a>1 & df.b<2] báo lỗi khó hiểu do thứ tự ưu tiên toán tử.
* Dùng and / or thay & / |.
* Nhầm loc với iloc.
* Lỗi mã hóa khi đọc CSV tiếng Việt — luôn thử encoding="utf-8" rồi encoding="latin-1".

# BUỔI 9 — Pandas phần 2

**Mục tiêu:** sinh viên làm sạch được dữ liệu thật và tổng hợp bằng groupby. **CLO 2.**

**[SLIDE] W09**

| [TG] | Nội dung |
| --- | --- |
| 0–15 | Kiểm tra nhanh về Pandas phần 1. |
| 15–60 | **[CODE] Dữ liệu thiếu.** isna, dropna, fillna. **So sánh hệ quả:** xóa dòng (mất bao nhiêu dữ liệu?), điền trung bình (làm hẹp phân phối), điền theo nhóm (tốt hơn nhưng phức tạp hơn). Làm cả ba trên cùng cột Age của Titanic và chiếu ba biểu đồ phân phối cạnh nhau. [CHỐT] *“Không có cách xử lý đúng tuyệt đối. Có cách được giải thích và cách không được giải thích.”* |
| 60–90 | **[CODE] Biến đổi cột.** Thêm cột dẫn xuất, xóa, đổi tên. astype. apply với hàm lambda — và cảnh báo rằng apply chậm, nên dùng thao tác vector hóa khi có thể. |
| 90–105 | Nghỉ |
| 105–150 | **[CODE] groupby** — phần quan trọng nhất buổi. Mô hình chia – áp dụng – gộp. groupby().mean(), .count(), .agg() với nhiều hàm. Nhóm theo nhiều cột. value\_counts(), sort\_values(). pivot\_table. |
| 150–170 | **[CODE] Gộp dữ liệu.** merge với how="inner"/"left"/"outer" — vẽ sơ đồ Venn cho từng kiểu. concat theo hàng và theo cột. |
| 170–180 | **Thực hành:** từ dữ liệu bán hàng, tính doanh thu theo khu vực và theo tháng; ghép bảng khách hàng với bảng đơn hàng. |

**Về nhà [A1.2]:** bài tập tuần 9.

# BUỔI 10 — Trực quan hóa dữ liệu

**Mục tiêu:** sinh viên chọn đúng loại biểu đồ và tạo được biểu đồ đọc được, có kết luận. **CLO 2.**

**[SLIDE] W10**

| [TG] | Nội dung |
| --- | --- |
| 0–20 | **Mở đầu bằng phản ví dụ.** Chiếu 4 biểu đồ có lỗi, hỏi *“biểu đồ nào đang nói dối?”*, để lớp tranh luận trước khi giảng. |
| 20–70 | **[CODE] Matplotlib.** Cấu trúc Figure và Axes. Vẽ biểu đồ đường, cột, histogram, phân tán. Tiêu đề, nhãn trục, đơn vị, chú giải. subplot để ghép nhiều biểu đồ. Lưu hình savefig với dpi=150 cho báo cáo. |
| 70–85 | Nghỉ |
| 85–125 | **[CODE] Seaborn.** histplot, boxplot, countplot, scatterplot, heatmap tương quan, pairplot. So sánh: cùng một biểu đồ viết bằng Matplotlib và bằng Seaborn — Seaborn ngắn hơn nhưng ít kiểm soát hơn. |
| 125–150 | **Nguyên tắc biểu đồ đọc được.** Chọn biểu đồ theo mục đích: so sánh → cột; phân phối → histogram/hộp; quan hệ → phân tán; xu hướng thời gian → đường; thành phần → cột chồng (tránh biểu đồ tròn nhiều lát). Không cắt cụt trục của biểu đồ cột. Bảng màu an toàn cho người mù màu. **Tiêu đề phải là câu kết luận**, không phải nhãn chung chung. |
| 150–180 | **Thực hành:** dựng 4 biểu đồ trên Titanic, mỗi biểu đồ trả lời một câu hỏi cho trước, tiêu đề là câu kết luận. Trình bày chéo theo cặp. |

**Về nhà [A1.2]:** bài tập tuần 10. Hoàn thiện A2 (nộp trước buổi 11).

# BUỔI 11 — Báo cáo A2 và Tổng quan Học máy · **GIAO A3**

**Mục tiêu:** đánh giá A2; sinh viên hiểu quy trình một dự án học máy và API của scikit-learn. **CLO 2, 3, 4.**

**[SLIDE] W11** *(và mẫu slide báo cáo A2 hiện đang rỗng, cần soạn)*

| [TG] | Nội dung |
| --- | --- |
| 0–75 | **Báo cáo A2.** Mỗi sinh viên 7 phút (5 trình bày + 2 hỏi). Chấm trực tiếp theo rubric. Sau mỗi 3 bài, chốt nhanh một bài học chung. |
| 75–90 | Nghỉ |
| 90–115 | **Từ phân tích sang dự đoán.** Quan hệ giữa khoa học dữ liệu và học máy. Ba nhóm: có giám sát, không giám sát, tăng cường — mỗi nhóm một ví dụ. Quy trình một dự án ML. |
| 115–160 | **[CODE] Scikit-learn.** **API nhất quán**: mọi mô hình đều có fit, predict; mọi bộ biến đổi đều có fit\_transform. Dựng một pipeline hoàn chỉnh trong 15 dòng: nạp dữ liệu → train\_test\_split → fit → predict → tính chỉ số. [CHỐT] *“Học một mô hình là học cả trăm mô hình, vì API giống hệt nhau.”* **Vì sao phải chia dữ liệu** và vì sao phải chia **trước** khi chuẩn hóa. Quá khớp và dưới khớp minh họa bằng đồ thị. |
| 160–180 | **GIAO ĐỀ TÀI A3.** Phát ngân hàng đề tài, rubric và bộ câu hỏi phản biện. Nhấn ba yêu cầu tối thiểu bắt buộc: mô hình ML được đánh giá đúng, **gọi ít nhất một API bên ngoài**, repo GitHub có lịch sử commit. |

**Về nhà:** chọn đề tài A3, nộp đề cương đồ án 1 trang trước buổi 12.

# BUỔI 12 — Hồi quy và Phân loại

**Mục tiêu:** sinh viên huấn luyện và đánh giá được mô hình hồi quy và phân loại, chọn đúng chỉ số. **CLO 3.**

**[SLIDE] W12a, W12b**

| [TG] | Nội dung |
| --- | --- |
| 0–15 | Duyệt nhanh đề cương A3 của sinh viên, góp ý điều chỉnh phạm vi. |
| 15–65 | **[CODE] Hồi quy.** LinearRegression trên California Housing. Đọc coef\_ và intercept\_; **diễn giải hệ số bằng câu tiếng Việt hoàn chỉnh** có mệnh đề “khi các yếu tố khác không đổi”. Chỉ số MAE, MSE, RMSE, R² — dùng cái nào khi nào. Báo cáo chỉ số trên **cả train và test**. |
| 65–80 | Nghỉ |
| 80–150 | **[CODE] Phân loại.** LogisticRegression, KNeighborsClassifier, DecisionTreeClassifier trên Titanic. Mã hóa biến hạng mục (get\_dummies hoặc OneHotEncoder); chuẩn hóa và **thứ tự đúng: chia trước, fit scaler trên train, transform lên test**. **Ma trận nhầm lẫn**: TP, FP, TN, FN và ý nghĩa nghiệp vụ từng ô. Accuracy, Precision, Recall, F1. **Tình huống bẫy:** bệnh hiếm tỉ lệ 1%, mô hình luôn dự đoán “không bệnh” đạt Accuracy 99% nhưng Recall bằng 0. [?] *“Với bài toán phát hiện gian lận, ưu tiên Precision hay Recall?”* |
| 150–180 | **Thực hành:** huấn luyện 3 mô hình phân loại trên cùng dữ liệu, lập bảng so sánh 4 chỉ số, và **giải thích vì sao mô hình có Accuracy cao nhất chưa chắc là mô hình nên chọn**. |

**Về nhà [A1.2]:** bài tập tuần 12.

**Sai lầm sinh viên thường mắc:**

* Chuẩn hóa toàn bộ dữ liệu trước khi chia train/test → rò rỉ dữ liệu, kết quả đẹp giả tạo.
* Dùng Accuracy làm chỉ số duy nhất trên dữ liệu mất cân bằng.
* Báo cáo chỉ số trên tập train và tưởng mô hình tốt.

# BUỔI 13 — Phân cụm, API và JSON

**Mục tiêu:** sinh viên chạy được K-Means và gọi được REST API có xử lý lỗi. **CLO 3, 5.**

**[SLIDE] W13a, W13b**

| [TG] | Nội dung |
| --- | --- |
| 0–15 | Kiểm tra nhanh về buổi 12. |
| 15–60 | **[CODE] Phân cụm.** KMeans trên Mall Customer Segmentation. **Chuẩn hóa là bắt buộc** — minh họa bằng cách chạy không chuẩn hóa để thấy kết quả bị cột thu nhập chi phối. Phương pháp Elbow chọn k. Trực quan hóa cụm. **Đặt tên và mô tả từng cụm** thành chân dung khách hàng. [CHỐT] *“Cụm không đặt tên được là cụm không dùng được.”* |
| 60–75 | Nghỉ |
| 75–120 | **[CODE] API và JSON.** API là gì, giải thích bằng ẩn dụ thực đơn nhà hàng. REST; phương thức GET/POST; mã trạng thái 200, 401, 404, 429, 500. **JSON** và ánh xạ sang dict/list. Thư viện requests: requests.get(), .status\_code, .json(). **Xử lý lỗi**: raise\_for\_status(), try/except, timeout. Cố tình gọi sai URL để tạo lỗi 404 trước mặt lớp. |
| 120–155 | **[CODE] Khóa API và bảo mật.** Đăng ký khóa; đọc khóa từ biến môi trường bằng os.getenv; tệp **.env** và thư viện python-dotenv; thêm .env vào **.gitignore**. [CHỐT] *“Khóa lộ trên GitHub bị quét tự động trong vài phút. Đây không phải cảnh báo lý thuyết.”* |
| 155–180 | **Thực hành:** viết script gọi API thời tiết công khai, xử lý JSON trả về, in bảng nhiệt độ 5 ngày, có xử lý lỗi mạng. |

**Về nhà [A1.2]:** bài tập tuần 13.

# BUỔI 14 — API mô hình ngôn ngữ lớn và MCP

**Mục tiêu:** sinh viên gọi được LLM API trả về dữ liệu có cấu trúc và giải thích được MCP. **CLO 5.**

**[SLIDE] W13b (phần LLM), W14**

| [TG] | Nội dung |
| --- | --- |
| 0–50 | **[CODE] Gọi API mô hình ngôn ngữ lớn.** Cấu trúc yêu cầu; vai trò system và user; tham số sinh. **Yêu cầu đầu ra JSON có cấu trúc** và vì sao điều này quan trọng khi tích hợp vào chương trình. Ví dụ ứng dụng: phân loại cảm xúc 100 bình luận tiếng Việt, trả về JSON để đưa vào DataFrame. |
| 50–75 | **Ba giới hạn phải biết.** (1) **Mô hình bịa thông tin** một cách trôi chảy — mọi con số phải kiểm chứng độc lập; (2) chi phí theo token và giới hạn tốc độ — cần xử lý lỗi 429 và thử lại có độ trễ tăng dần; (3) **kết quả không tái lập được** — cùng đầu vào có thể cho đầu ra khác. [CHỐT] *“Không đặt LLM ở khâu tính toán số liệu của chương trình.”* Quyền riêng tư: gửi dữ liệu cá nhân lên dịch vụ nước ngoài thuộc phạm vi Luật 91/2025/QH15. |
| 75–90 | Nghỉ |
| 90–150 | **[CODE] Model Context Protocol.** Vấn đề trước MCP: mỗi ứng dụng AI phải viết tích hợp riêng cho từng công cụ và nguồn dữ liệu — bài toán M × N. MCP chuẩn hóa thành M + N. Kiến trúc host – client – server. Ba nhóm thành phần: **Tools** (hành động), **Resources** (dữ liệu), **Prompts** (mẫu). Dựng một MCP server tối giản bằng Python có một tool tra\_cuu\_diem(mssv). Chạy thử và kết nối vào một ứng dụng AI. |
| 150–180 | **Thực hành và tổng kết.** Sinh viên chạy được MCP server mẫu. Tổng kết bức tranh nghề nghiệp; lộ trình học tiếp. Nhắc lịch bảo vệ A3 và bộ câu hỏi phản biện. |

**Về nhà [A1.2]:** **bài tập API bắt buộc** — tính vào A1.2 và là bài đánh giá CLO 5 duy nhất ngoài A3. Hoàn thiện A3.

# BUỔI 15 — Bảo vệ đồ án cuối kỳ

**Mục tiêu:** đánh giá A3. **CLO 3, 4, 5.**

**[SLIDE] W15 — CẦN SOẠN MỚI** *(tệp hiện tại 0 byte)*

| [TG] | Nội dung |
| --- | --- |
| 0–10 | Phổ biến thể lệ; công bố rubric; phân công phản biện chéo. |
| 10–160 | **Bảo vệ.** Mỗi sinh viên/nhóm: trình bày 15 phút (bài toán → dữ liệu → mô hình → **demo chạy thật** → kết quả và giới hạn), phản biện 15 phút. Bạn phản biện đặt tối thiểu 2 câu hỏi; giảng viên đặt câu hỏi từ bộ chuẩn. |
| 160–180 | Tổng kết học phần; công bố điểm dự kiến A1 và A2; giải đáp. |

**Bộ câu hỏi phản biện chuẩn:**

**Về mã nguồn** *(quan trọng nhất — lọc bài không tự làm)*

1. *(chỉ vào một đoạn mã cụ thể)* Đoạn này làm gì? Nếu xóa đi thì chương trình sai ở đâu?
2. Vì sao em chọn tham số này giá trị này? Đã thử giá trị khác chưa?
3. Repo của em có bao nhiêu commit? Commit đầu tiên và cuối cùng cách nhau bao lâu?

**Về dữ liệu và mô hình**

1. Dữ liệu của em có bao nhiêu dòng? Có bao nhiêu giá trị thiếu và em xử lý thế nào?
2. Em chia train/test ở bước nào? Chuẩn hóa trước hay sau khi chia? Vì sao thứ tự đó quan trọng?
3. Vì sao chọn chỉ số đánh giá này? Nếu dữ liệu mất cân bằng thì chỉ số đó còn đáng tin không?
4. Mô hình của em sai nhiều nhất ở nhóm dữ liệu nào? Em có biết vì sao không?

**Về API và tích hợp**

1. Em gọi API nào? Nếu API đó trả về lỗi 429 thì chương trình xử lý ra sao?
2. Khóa API của em lưu ở đâu? Cho xem .gitignore.
3. Nếu API này có phí và mỗi lần gọi tốn 500 đồng, chương trình của em gọi bao nhiêu lần cho một lượt chạy?

**Về pháp lý và tổng hợp**

1. Dữ liệu em dùng có chứa thông tin cá nhân không? Nếu có thì xử lý thế nào theo Luật 91/2025/QH15?
2. Nếu làm lại từ đầu, em thay đổi điều gì trước tiên? Vì sao?

## Phụ lục A — Danh mục slide cần bổ sung

| Slide | Trạng thái | Việc cần làm | Ưu tiên |
| --- | --- | --- | --- |
| W02 — Nền tảng Python | Nằm chung trong W01b (39 MB) | Tách ra thành slide riêng ~25 trang; giảm dung lượng ảnh | Cao |
| W04 — Hàm, module, package | Chưa có | Soạn mới ~25 trang | Cao |
| W06 — Ngoại lệ, tệp tin, ôn tập | Chưa có | Soạn mới ~20 trang + soạn đề kiểm tra Python | Cao |
| W15 — Ôn tập và bảo vệ | Tệp 0 byte | Soạn slide thể lệ bảo vệ và tổng kết | Cao |
| W11 — Mẫu báo cáo A2 | Tệp 0 byte | Soạn mẫu slide để sinh viên dùng khi báo cáo | Trung bình |
| W13b — API | Đã có | Bổ sung phần .env, .gitignore, xử lý lỗi 429 | Trung bình |
| W14 — MCP | Đã có | Bổ sung ví dụ MCP server hoàn chỉnh chạy được | Trung bình |

## Phụ lục B — Chuẩn bị kỹ thuật trước học kỳ

* Chuẩn bị sẵn bộ dữ liệu cho từng buổi trong 07-DU-LIEU-MAU/: Titanic, bán hàng, Mall Customer, tệp CSV bẩn có chủ đích.
* Tạo repo mẫu trên GitHub làm khuôn cho sinh viên fork ở buổi 1, đã có sẵn .gitignore và cấu trúc thư mục chuẩn.
* Đăng ký sẵn khóa API cho lớp dùng chung ở buổi 13–14 (API thời tiết miễn phí và một khóa LLM có hạn mức), hoặc hướng dẫn sinh viên tự đăng ký bậc miễn phí.
* Kiểm tra bộ notebook thực hành chạy được trên Google Colab — đây là phương án dự phòng cho sinh viên máy yếu.
* Soạn đề kiểm tra Python tuần 6 (4 bài, 60 phút) và lời giải chấm.