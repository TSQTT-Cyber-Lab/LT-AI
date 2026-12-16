# Bài thực hành tuần 1 — Bức tranh AI và hệ sinh thái thư viện Python cho AI (NumPy)

Mã bài: LAB-01 · Học phần AI401 · Buổi thực hành tuần 1 (bài giảng: `curriculum/01-lectures/tuan-01.md`)

## 1. Mục tiêu
- Tạo mảng NumPy, đọc các thuộc tính `shape`, `ndim`, `size`, `dtype`, và thay vòng lặp bằng phép toán theo phần tử — *(CLO2 · Bloom 3)*
- Thực hiện tổng hợp theo trục (`axis`), lọc bằng điều kiện (boolean indexing) và căn chỉnh mảng bằng broadcasting trên mảng một và hai chiều — *(CLO2 · Bloom 3)*
- Giải thích khác biệt giữa lập trình truyền thống (quy tắc do người viết) và học máy (quy luật rút ra từ dữ liệu) qua một bài toán cụ thể — *(CLO1 · Bloom 2)*

## 2. Yêu cầu chuẩn bị
- Kiến thức: Tuần 1 (`curriculum/01-lectures/tuan-01.md`, mục 3.1 và 3.5). Python cơ bản: biến, list, vòng lặp `for`, hàm, ngoại lệ `ValueError`. Nếu chưa vững phần Python cơ bản, xem nội dung cần tự học bổ sung đã ghi ở bài kiểm tra đầu vào trong `tuan-01.md`, mục 9.
- Môi trường: Python 3 có `numpy` và `pytest`. Có thể làm trên Google Colab (dịch vụ Jupyter chạy trên đám mây, không cần cài đặt) [W17], hoặc Jupyter cục bộ. Chỉ cần CPU.
- Phiên bản thư viện cụ thể: [Cần bổ sung tài liệu: bảng phiên bản thư viện của học phần (NumPy, pytest), theo đề cương mục 6].
- Thư viện NumPy: thuộc tính ndarray, phép toán theo phần tử, `axis`, broadcasting và boolean indexing được trình bày trong tài liệu chính thức [W18].
- Giáo trình: AI là hệ thống học quy luật từ dữ liệu, khác với quy tắc viết tay [S01, Module 1.1]. NumPy phục vụ tính toán mảng đa chiều hiệu năng cao [S01, Module 1.2].

## 3. Đề bài
Bạn hoàn thiện file `starter/lab01.py` gồm 6 hàm, chia 3 nhiệm vụ tăng dần độ khó.

**Phần bắt buộc** là nhiệm vụ 1 và 2 (5 hàm, **21 test** tự động, tính điểm theo mục 6).
**Phần tuỳ chọn** là nhiệm vụ 3 (1 hàm, **6 test** riêng, không tính vào điểm bắt buộc), theo đề cương học phần mục 5.1 (phần mở rộng là tuỳ chọn). [Cần bổ sung tài liệu: giảng viên xác nhận phần tuỳ chọn có được cộng điểm khuyến khích hay không; mặc định là không cộng.]

### Nhiệm vụ 1 (cơ bản) — `describe_array`, `affine_transform` *(CLO2 · Bloom 3)* — bắt buộc, 9 test
- `describe_array(data)`: trả về dict với khoá `shape`, `ndim`, `size`, `dtype` (chuỗi) của mảng tạo từ `data`. Phải chấp nhận list lồng nhau và mảng rỗng.
- `affine_transform(x, a, b)`: tính `a*x + b` theo từng phần tử, **không dùng vòng lặp `for`**, trả về mảng mới, không sửa `x`.

### Nhiệm vụ 2 (vận dụng) — `column_means`, `row_sums`, `pass_statistics` *(CLO2 · Bloom 3)* — bắt buộc, 12 test
- `column_means(matrix)`: trung bình theo từng cột, ma trận `(m, n)` → mảng `(n,)`.
- `row_sums(matrix)`: tổng theo từng hàng, `(m, n)` → mảng `(m,)`.
- Cả hai ném `ValueError` nếu đầu vào không phải mảng 2 chiều hoặc không có hàng nào.
- `pass_statistics(scores, threshold)`: với mảng điểm 1 chiều không rỗng, trả về bộ `(điểm trung bình, số điểm >= threshold, tỉ lệ đạt)`. Ngưỡng là **bao gồm** (điểm bằng ngưỡng vẫn đạt). Mảng rỗng hoặc không phải 1 chiều thì ném `ValueError`.

Ví dụ kiểm tra tay: `scores = [7.5, 4.0, 8.5, 6.0, 9.0, 3.5]`, ngưỡng 5 cho điểm trung bình 38.5/6 ≈ 6.42, 4 sinh viên đạt, tỉ lệ 4/6.

### Nhiệm vụ 3 (mở rộng, tuỳ chọn) — `center_columns` *(CLO2 · Bloom 3)* — 6 test, không tính điểm bắt buộc
- `center_columns(matrix)`: căn giữa từng cột, tức trừ trung bình của mỗi cột khỏi mọi phần tử của cột đó. Dùng broadcasting, không dùng vòng lặp. Sau khi căn giữa, trung bình từng cột xấp xỉ 0. Đầu vào không hợp lệ thì ném `ValueError`.

Ví dụ: `center_columns([[1, 2], [3, 6]])` → `[[-1, -2], [1, 2]]`.

### Phần báo cáo — trong notebook *(CLO1 · Bloom 2)*
Trả lời 3 câu ngắn (mỗi câu tối đa khoảng 5 dòng) trong ô Markdown của notebook nộp:
1. *(CLO1 · Bloom 2)* Hàm `pass_statistics` dùng ngưỡng cố định do người viết chọn. Hãy phân loại: đây là lập trình truyền thống hay học máy? Nếu thay bằng một mô hình học từ dữ liệu điểm các khoá trước, bạn cần có dữ liệu gì? Trả lời dựa trên định nghĩa trong [S01, Module 1.1].
2. *(CLO1 · Bloom 2)* Hãy giải thích vì sao `affine_transform` chạy đúng trên mảng 1 000 phần tử mà không cần sửa mã. Mô tả vai trò của broadcasting khi `a` và `b` là số vô hướng.
3. *(CLO1 · Bloom 2)* Hãy mô tả một trường hợp mà chỉ "tỉ lệ đạt" không đủ để đánh giá lớp học (gợi ý: lớp có ít sinh viên, hoặc điểm sát ngưỡng). Giải thích chỉ số nào trong Accuracy, Precision, Recall, F1 ([S01, Module 1.3]) bổ sung thông tin còn thiếu và vì sao.

**Cải biên từ bài tập cũ:** không có. Registry không có nguồn nhóm `exercise`/`exam`; bài được thiết kế mới, bối cảnh bám Ví dụ 3 (điểm thi thử) của bài giảng tuần 1.

## 4. Hướng dẫn thực hiện
1. **Chuẩn bị môi trường.** Mở Colab (hoặc Jupyter cục bộ), kiểm tra `import numpy` và `import pytest`. Trên máy cục bộ, cài thiếu bằng `pip install numpy pytest`.
2. **Tạo notebook nộp bài.** Tạo `LAB01-<MaSV>.ipynb`. Ô đầu tiên dùng để chạy mã và kiểm tra.
3. **Lấy khung mã.** Đưa file `starter/lab01.py` vào cùng thư mục làm việc (trên Colab: upload file). Mở và sửa trực tiếp file này.
4. **Làm Nhiệm vụ 1 trước.** Viết `describe_array` và `affine_transform`. Gợi ý ở mức khái niệm:
   - `describe_array`: tìm hiểu cách NumPy đổi list lồng nhau thành `ndarray`, và các thuộc tính `shape`, `ndim`, `size`, `dtype` của `ndarray` [W18].
   - `affine_transform`: tìm hiểu cách NumPy áp dụng phép nhân và cộng với số vô hướng lên toàn bộ mảng (broadcasting) [W18]. Không dùng `for`.
5. **Làm Nhiệm vụ 2.** Gợi ý ở mức khái niệm:
   - `column_means` và `row_sums`: xem tham số `axis` của `mean` và `sum`. Cần xác định `axis` nào gộp theo hàng và `axis` nào gộp theo cột [W18]. Dùng hàm `_as_matrix` đã viết sẵn để kiểm tra đầu vào.
   - `pass_statistics`: tìm hiểu cách so sánh mảng cho ra mảng True/False và cách đếm phần tử True [W18]. Tỉ lệ = số đạt / số phần tử.
   - Chạy `LAB_TARGET=starter python -m pytest tests/test_lab01.py -q` để kiểm tra riêng nhiệm vụ 1–2 cho đến khi đạt đủ 21 test.
6. **Làm Nhiệm vụ 3 (tuỳ chọn).** `center_columns`: tìm hiểu shape của kết quả `mean` theo một chiều và cách NumPy broadcast khi trừ một vector vào ma trận [W18]. Kiểm tra bằng `LAB_TARGET=starter python -m pytest tests/test_optional_center_columns.py -q`.
7. **Tự kiểm tra bản của mình.** Từ thư mục chứa `starter/` và `tests/`, chạy:
   - Linux/macOS/Git Bash: `LAB_TARGET=starter python -m pytest tests -q`
   - PowerShell: `$env:LAB_TARGET="starter"; python -m pytest tests -q`

   Lệnh này chấm đúng bản trong `starter/`. Mục tiêu bắt buộc: 21 test của `test_lab01.py` đạt. Các test của phần tuỳ chọn có thể còn lỗi nếu bạn chưa làm nhiệm vụ 3. Không chạy không có `LAB_TARGET`, vì khi đó bộ test kiểm tra lời giải tham khảo.
8. **Hoàn thiện notebook.** Trong notebook, import hàm từ `lab01.py`, chạy thử với 2 đầu vào tự chọn (một mảng 1 chiều, một ma trận 2 chiều), và trả lời 3 câu báo cáo ở mục 3.
9. **Nộp bài** theo mục 5.

## 5. Sản phẩm nộp
- `lab01.py`: đã hoàn thiện 6 hàm, giữ nguyên tên hàm và chữ ký (nhiệm vụ 3 là tuỳ chọn, nhưng nên hoàn thiện nếu có thể).
- `LAB01-<MaSV>.ipynb`: notebook gồm ô chạy kiểm tra, ô demo với đầu vào tự chọn, và phần trả lời 3 câu báo cáo.
- Cách nộp: nộp hai file trên qua hệ thống của lớp, theo hướng dẫn nộp notebook ở `curriculum/01-lectures/tuan-01.md`, mục 9. [Cần bổ sung tài liệu: giảng viên xác nhận cách nộp (nộp riêng từng file hay nén thành `LAB01-<MaSV>.zip`) và hạn nộp do giảng viên quy định.]
- Tự kiểm tra trước khi nộp: `LAB_TARGET=starter python -m pytest tests/test_lab01.py -q` phải đạt 21/21 test bắt buộc.

## 6. Tiêu chí chấm (Rubric — tổng 10 điểm)

Thang điểm chỉ tính trên **phần bắt buộc** (nhiệm vụ 1–2). Nhiệm vụ 3 là phần tuỳ chọn, không tính vào 10 điểm (xem mục 3). Tiêu chí A chấm theo số test đạt trên 21 test bắt buộc (`tests/test_lab01.py`). Tiêu chí B và C chấm theo đọc mã và báo cáo.

| Tiêu chí | Giỏi (100%) | Khá (75%) | Đạt (50%) | Chưa đạt (0–25%) | Điểm |
|---|---|---|---|---|---|
| **A. Tính đúng đắn** (test tự động, 21 test bắt buộc; 6,0 điểm) | 21/21 test đạt | 16–20 test đạt | 11–15 test đạt | 0–10 test đạt | 6,0 / 4,5 / 3,0 / 0–1,5 |
| **B. Thực hành mảng NumPy và mã nguồn** (2,0 điểm) | Không dùng `for` cho phép toán vectorize được; không sửa đầu vào; đặt tên và docstring rõ | Có 1 chỗ dùng vòng lặp không cần thiết, hoặc thiếu docstring một hàm | Dùng vòng lặp cho phần lớn phép toán mảng; đúng kết quả | Không chạy được, hoặc sai kiểu dữ liệu đầu vào/đầu ra | 2,0 / 1,5 / 1,0 / 0–0,5 |
| **C. Báo cáo CLO1 và phân tích** (2,0 điểm) | Trả lời đúng cả 3 câu, có căn cứ từ [S01] và giải thích rõ | Đúng 3 câu nhưng thiếu căn cứ hoặc giải thích còn chung chung | Đúng một phần (1–2 câu) | Sai, thiếu, hoặc không nộp | 2,0 / 1,5 / 1,0 / 0–0,5 |

Ghi chú:
- Tổng điểm = A + B + C, làm tròn đến 0,5.
- Nếu một hàm bắt buộc gây lỗi khi import hoặc không chạy được, tiêu chí B tối đa ở mức Chưa đạt.
- Phần tuỳ chọn (nhiệm vụ 3, 6 test trong `tests/test_optional_center_columns.py`) không nằm trong thang 10 điểm. Nếu giảng viên quyết định cộng điểm khuyến khích, điều này sẽ được ghi rõ tại đây.
