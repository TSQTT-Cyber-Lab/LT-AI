---
id: LEC-01
week: 1
title: "Bài giảng tuần 1: Bức tranh AI và hệ sinh thái thư viện Python cho AI (NumPy)"
clos: [CLO1, CLO2]
duration: "LT 2 giờ (100 phút) + TH 2 giờ (100 phút), quy ước 1 giờ = 1 tiết 50 phút"
sources: [S01, W17]
---

# Tuần 1 — Bức tranh AI và hệ sinh thái thư viện Python cho AI (NumPy)

Ghi chú: tuần này là điểm bắt đầu của học phần. Pandas (tuần 2), học máy với scikit-learn (tuần 3), PyTorch (tuần 4) và Transformer (tuần 5) được dạy ở các tuần sau; xem Tuần 2, Tuần 3, Tuần 4, Tuần 5 khi cần. Trích dẫn `[S01, Module x.y]` trỏ tới mục của giáo trình S01; bản chuyển đổi Markdown của S01 không có số trang, nên tham chiếu theo Module.

## 1. Mục tiêu bài học
Sau buổi học, sinh viên có thể:
- Giải thích lập trình AI khác lập trình truyền thống ở chỗ nào: quy tắc cố định so với thuật toán học quy luật từ dữ liệu — *CLO1, Bloom 2*
- Mô tả quan hệ bao trùm giữa AI, Machine Learning, Deep Learning, Big Data và IoT, và nêu một ví dụ ứng dụng cho từng nhóm — *CLO1, Bloom 2*
- Sử dụng môi trường Jupyter/Colab để tạo notebook, chạy ô lệnh Python và đọc kết quả — *CLO2, Bloom 3*
- Tạo mảng NumPy, đọc các thuộc tính `shape`, `ndim`, `size`, `dtype`, và thay vòng lặp bằng phép toán theo phần tử — *CLO2, Bloom 3*
- Thực hiện aggregation (tổng hợp theo trục, `axis`) và lọc dữ liệu bằng điều kiện trên mảng hai chiều — *CLO2, Bloom 3*

## 2. Kiến thức tiên quyết
- Python cơ bản: biến, kiểu dữ liệu, list, vòng lặp `for`, hàm. Tuần 1 không dạy lại Python từ đầu (theo đề cương học phần, tuần 1); sinh viên chưa đạt bài kiểm tra đầu vào cần tự học Python bổ sung, xem buổi thực hành, mục 9.
- Vector và ma trận ở mức trực giác: vector là dãy số, ma trận là bảng số hai chiều [S01, Module 1.2]. Chứng minh toán không nằm trong tuần này.

## 3. Nội dung

### 3.1 AI khác lập trình truyền thống ở đâu
> Định nghĩa: Lập trình AI là quá trình xây dựng các hệ thống máy tính có khả năng mô phỏng trí thông minh con người (nhận diện hình ảnh, giọng nói, xử lý ngôn ngữ tự nhiên, tự học và dự đoán) dựa trên dữ liệu lớn và thuật toán, thay vì thực thi các quy tắc logic cố định (rule-based) được lập trình sẵn từng bước như phần mềm truyền thống [S01, Module 1.1].

Điểm cốt lõi nằm ở chỗ **ai là người viết quy luật**. Trong lập trình truyền thống, lập trình viên viết quy tắc và máy thực thi. Trong học máy, máy tự tìm quy luật từ dữ liệu [S01, Module 1.3].

```mermaid
flowchart LR
  subgraph TT["Lập trình truyền thống"]
    R1["Quy tắc do người viết"] --> P1["Chương trình"] --> O1["Kết quả"]
    D1["Dữ liệu"] --> P1
  end
  subgraph ML["Học máy"]
    D2["Dữ liệu"] --> L2["Thuật toán học"] --> M2["Mô hình (quy luật đã học)"]
    A2["Kết quả mẫu"] --> L2
    M2 --> O2["Dự đoán cho dữ liệu mới"]
  end
```

| Tiêu chí | Lập trình truyền thống | Lập trình AI / học máy |
|---|---|---|
| Nguồn quy luật | Lập trình viên viết tay | Thuật toán tự rút ra từ dữ liệu [S01, Module 1.1] |
| Khi quy luật phức tạp | Quy tắc logic cố định, được lập trình sẵn từng bước [S01, Module 1.1] | Thuật toán tự tìm quy luật từ dữ liệu, ví dụ nhận diện hình ảnh, giọng nói [S01, Module 1.1] |
| Đầu ra | Đúng theo quy tắc đã viết | Có thể sai số (nhận định sư phạm của giảng viên); các chỉ số đánh giá gồm Accuracy, Precision, Recall, F1-score [S01, Module 1.3] |

### 3.2 Hệ sinh thái AI – ML – DL – Big Data – IoT
- **AI (Trí tuệ nhân tạo):** lĩnh vực bao trùm, hướng tới máy móc thông minh [S01, Module 1.1].
- **Machine Learning:** nhánh cốt lõi của AI, cho phép máy tự tìm quy luật từ dữ liệu mà không cần lập trình chi tiết từng quy tắc [S01, Module 1.1].
- **Deep Learning:** kỹ thuật nâng cao của ML, dùng mạng nơ-ron nhiều lớp để xử lý dữ liệu phi cấu trúc phức tạp [S01, Module 1.1].
- **Big Data và IoT:** Big Data cung cấp nguồn dữ liệu lớn và đa dạng để huấn luyện mô hình; IoT tạo mạng cảm biến thu thập dữ liệu thời gian thực để AI phân tích và ra quyết định [S01, Module 1.1].

```mermaid
flowchart TB
  AI["AI: bao trùm"] --> ML["Machine Learning: học quy luật từ dữ liệu"]
  ML --> DL["Deep Learning: mạng nơ-ron nhiều lớp"]
  BD["Big Data: nguồn dữ liệu lớn"] --> ML
  IOT["IoT: cảm biến thu thập thời gian thực"] --> BD
```

Lưu ý: IoT không phải điều kiện để có ML. Sơ đồ chỉ thể hiện vai trò cung cấp dữ liệu [S01, Module 1.1].

### 3.3 Ứng dụng thực tiễn và AI hẹp
Phần lớn ứng dụng hiện nay thuộc nhóm **AI hẹp (Narrow AI)**: được tối ưu để làm tốt một nhóm nhiệm vụ cụ thể [S01, Module 1.1]. Các lĩnh vực tiêu biểu theo giáo trình:
- Y tế: chẩn đoán hình ảnh, hỗ trợ phát hiện bệnh.
- Tài chính – ngân hàng: phát hiện gian lận, chấm điểm tín dụng.
- Giáo dục: cá nhân hoá lộ trình học, chấm bài tự động.
- Sản xuất: AI camera kiểm soát lỗi sản phẩm, dự báo tồn kho.
- Đời sống: Face ID, gợi ý thương mại điện tử [S01, Module 1.1].

### 3.4 Môi trường làm việc: Jupyter và Google Colab
Notebook Jupyter (`.ipynb`) là định dạng nộp bài của học phần [S01, Chương 1 — Bài thực hành]. Google Colab là dịch vụ Jupyter Notebook chạy trên đám mây, không cần cài đặt [W17, mục "The Basics"]; mã chạy trên máy ảo riêng của tài khoản [W17, mục "Using Colab"]. Về giới hạn, FAQ nêu notebook thường chạy tối đa 12 giờ và sẽ hết thời gian chờ khi không hoạt động [W17, mục "Resource Limits"]; Google không công bố hạn mức GPU, và loại GPU có sẵn thay đổi theo thời gian [W17, mục "Resource Limits"]. Tuần này chỉ dùng CPU.

### 3.5 NumPy: mảng, vector và ma trận
NumPy cung cấp kiểu mảng nhiều chiều `ndarray`, tính toán hiệu năng cao trên mảng [S01, Module 1.2]. Đặc điểm: các phần tử cùng kiểu, kích thước cố định, hình dạng dạng chữ nhật [Cần bổ sung tài liệu: nguồn cho khẳng định này].

Thuộc tính cần nhớ [Cần bổ sung tài liệu: nguồn cho khẳng định này]:
- `ndim`: số chiều (trục).
- `shape`: tuple số phần tử theo từng chiều.
- `size`: tổng số phần tử.
- `dtype`: kiểu dữ liệu.

Vector là mảng một chiều; ma trận là mảng hai chiều. Với hai vector cùng độ dài $n$, tích vô hướng là

$$
\mathbf{a}\cdot\mathbf{b}=\sum_{i=1}^{n} a_i\,b_i
$$

Trong đó: $\mathbf{a}, \mathbf{b}$ là hai vector cùng độ dài $n$; $a_i, b_i$ là phần tử thứ $i$ của chúng; $\sum$ là phép cộng gộp qua mọi $i$.

Trung bình cộng của dãy $x_1,\dots,x_n$ là

$$
\bar{x}=\frac{1}{n}\sum_{i=1}^{n} x_i
$$

Trong đó: $\bar{x}$ là trung bình; $n$ là số phần tử; $x_i$ là phần tử thứ $i$. Trong NumPy, hàm `mean()` thực hiện đúng công thức này.

**Vectorization (phép toán theo phần tử):** các phép `+`, `-`, `*`, `/` áp dụng cho từng phần tử [Cần bổ sung tài liệu: nguồn cho khẳng định này]. Nhận định sư phạm của giảng viên: với biểu thức như `2*x+1`, người học nên viết trực tiếp trên mảng thay vì lặp qua từng phần tử. **Broadcasting:** NumPy tự mở rộng mảng nhỏ hơn khi các chiều tương thích (bằng nhau hoặc bằng 1); nếu không, báo `ValueError` [Cần bổ sung tài liệu: nguồn cho khẳng định này]. **Aggregation theo axis:** `axis=0` tính theo cột, `axis=1` tính theo hàng; không truyền `axis` thì tính trên toàn mảng [Cần bổ sung tài liệu: nguồn cho khẳng định này]. **Boolean indexing:** chọn phần tử theo điều kiện, ví dụ `a[a < 5]` [Cần bổ sung tài liệu: nguồn cho khẳng định này].

## 4. Ví dụ minh hoạ

### Ví dụ 1 — Quy tắc cố định hay quy luật học từ dữ liệu (ví dụ do giảng viên xây dựng)
**Đề:** Một cửa hàng muốn phân loại đơn hàng là "nghi gian lận" hay "bình thường". Hãy so sánh cách làm bằng lập trình truyền thống và bằng học máy.

**Lời giải:**
- Bước 1 (truyền thống): người viết liệt kê quy tắc, ví dụ "đơn trên 10 triệu và giao sang tỉnh khác trong 1 giờ là nghi ngờ". Mỗi quy tắc do người viết tay.
- Bước 2 (học máy): lấy lịch sử đơn đã được kiểm tra, mỗi đơn có nhãn "gian lận" hoặc "bình thường". Thuật toán tự tìm tổ hợp đặc điểm phân biệt hai nhóm, đúng theo tinh thần "máy tự tìm ra quy luật từ dữ liệu" [S01, Module 1.1].
- Bước 3 (so sánh): mô hình học được quy luật ẩn từ dữ liệu đã gán nhãn [S01, Module 1.3]; sai số của mô hình cần được đo bằng các chỉ số như Accuracy, Precision, Recall, F1-score [S01, Module 1.3]. Nhận định sư phạm của giảng viên (không phải khẳng định từ giáo trình): quy tắc viết tay dễ giải thích hơn nhưng khó bao quát hết các trường hợp.

**Nhận xét:** đây là phân biệt cốt lõi của tuần 1 (CLO1). Mục đích không phải chọn "cái nào tốt hơn", mà là nhận ra khi nào quy luật đủ rõ để viết tay.

### Ví dụ 2 — Vectorization và broadcasting trên NumPy
**Đề:** Cho `x = np.array([1, 2, 3, 4])`. Tính `y = 2*x + 1` bằng phép toán mảng, không dùng vòng lặp.

**Lời giải:**
- Bước 1: `2*x` nhân từng phần tử với 2 nhờ broadcasting của số vô hướng: `[2, 4, 6, 8]`.
- Bước 2: `+ 1` cộng 1 vào từng phần tử: `[3, 5, 7, 9]`.
- Bước 3: kết quả là `array([3, 5, 7, 9])`.

**Mở rộng:** cộng một vector độ dài 3 vào ma trận `M = np.array([[1, 2, 3], [4, 5, 6]])` (shape (2, 3)): `M + np.array([10, 20, 30])` cho `[[11, 22, 33], [14, 25, 36]]`. Vector (3,) được mở rộng theo hàng, khớp chiều cuối [Cần bổ sung tài liệu: nguồn cho khẳng định này].

**Nhận xét:** viết `2*x + 1` ngắn hơn và nhanh hơn vòng lặp; đây là lý do NumPy là nền cho các thư viện sau này.

### Ví dụ 3 — Điểm thi thử của lớp (bối cảnh Việt Nam)
**Đề:** Điểm thi thử của 6 sinh viên là `scores = np.array([7.5, 4.0, 8.5, 6.0, 9.0, 3.5])`. Tính điểm trung bình cả lớp, lọc các điểm đạt từ 5 trở lên và đếm số sinh viên đạt.

**Lời giải:**
- Bước 1 — trung bình: tổng $7.5+4.0+8.5+6.0+9.0+3.5 = 38.5$; $n = 6$; $\bar{x} = 38.5/6 \approx 6.42$. Lệnh `scores.mean()` cho cùng kết quả.
- Bước 2 — lọc bằng boolean indexing: `mask = scores >= 5` cho `[True, False, True, True, True, False]`; `scores[mask]` trả về `[7.5, 8.5, 6.0, 9.0]` [Cần bổ sung tài liệu: nguồn cho khẳng định này].
- Bước 3 — đếm: `(scores >= 5).sum()` = 4, vì `True` được tính là 1 (4 số `True`).
- Bước 4 — tỉ lệ đạt: $4/6 \approx 66.7\%$.

**Nhận xét:** ví dụ này gom ba thao tác của tuần 1 (aggregation, điều kiện, đếm) trên một mảng. Khi mở rộng ra điểm của cả lớp, chỉ cần thay mảng, không đổi logic. Ví dụ này là nền của lab LAB-01: lab phải được lập trước buổi thực hành (xem mục 9).

Ví dụ bổ sung về `axis`: với `b = np.array([[1, 1], [2, 2]])`, `b.sum(axis=0)` cho `[3, 3]` (cộng theo cột) và `b.sum(axis=1)` cho `[2, 4]` (cộng theo hàng) [Cần bổ sung tài liệu: nguồn cho khẳng định này].

## 5. Lỗi thường gặp và hiểu lầm

| Hiểu lầm | Thực tế | Cách nhận biết |
|---|---|---|
| AI, ML, DL là ba thứ ngang hàng | AI bao trùm; ML là nhánh cốt lõi của AI; DL là kỹ thuật nâng cao của ML [S01, Module 1.1] | Hỏi: "DL có phải là một loại ML không?" |
| ML chỉ chạy được khi có IoT | IoT chỉ là một nguồn thu thập dữ liệu; ML không phụ thuộc vào cảm biến [S01, Module 1.1] | đáp án gây nhầm ở câu 1 trắc nghiệm, Chương 1 của S01 (phương án D) |
| Lập trình AI không cần ngôn ngữ lập trình bậc cao | AI được xây dựng bằng lập trình (Python trong học phần này); khác biệt nằm ở nguồn quy luật [S01, Module 1.1] | đáp án gây nhầm ở câu 1 trắc nghiệm, Chương 1 của S01 (phương án A) |
| Dùng vòng lặp `for` trên từng phần tử là đủ, không cần mảng | NumPy thực hiện phép toán theo phần tử và tính toán mảng hiệu năng cao [S01, Module 1.2; Cần bổ sung tài liệu] | So sánh kết quả `2*x+1` với vòng lặp và đo thời gian |
| Nghĩ `*` giữa hai mảng là phép nhân ma trận | Với mảng NumPy, `*` nhân từng phần tử; ví dụ `data * data` cho kết quả theo phần tử [Cần bổ sung tài liệu: nguồn cho khẳng định này] | Đối chiếu kết quả `a * b` với tích từng cặp phần tử tương ứng |

## 6. Tóm tắt
- Lập trình AI học quy luật từ dữ liệu thay vì viết quy tắc tay [S01, Module 1.1].
- AI bao trùm ML; DL là mạng nơ-ron nhiều lớp trong ML; Big Data và IoT cung cấp dữ liệu [S01, Module 1.1].
- Jupyter/Colab là môi trường thực hành; Colab chạy trên đám mây, hạn mức thay đổi theo thời gian [W17].
- NumPy `ndarray` có `shape`, `ndim`, `size`, `dtype`; vector là mảng 1 chiều, ma trận là mảng 2 chiều [Cần bổ sung tài liệu: nguồn cho khẳng định này].
- Vectorization, broadcasting, aggregation theo `axis` và boolean indexing thay thế vòng lặp trong nhiều tác vụ [Cần bổ sung tài liệu: nguồn cho khẳng định này].

## 7. Câu hỏi ôn tập
1. Nêu khác biệt cốt lõi giữa lập trình truyền thống và học máy ở cách hình thành quy luật. *(CLO1 · Bloom 2)*
2. Sắp xếp AI, Machine Learning, Deep Learning, Big Data và IoT theo quan hệ bao trùm hoặc cung cấp dữ liệu, và giải thích một cặp. *(CLO1 · Bloom 2)*
3. Nêu định nghĩa AI hẹp (Narrow AI) và cho một ví dụ trong lĩnh vực tài chính hoặc giáo dục. *(CLO1 · Bloom 1)*
4. Cho `a = np.array([[1, 2], [3, 4]])`, hãy dự đoán kết quả `a.shape`, `a.ndim`, `a.sum(axis=0)` và `a.sum(axis=1)`, rồi kiểm tra bằng Colab. *(CLO2 · Bloom 3)*
5. Viết một đoạn NumPy tính `y = 3*x - 2` cho `x = np.arange(5)` không dùng vòng lặp `for`. Kết quả là gì? *(CLO2 · Bloom 3)*
6. Cho `scores = np.array([7.5, 4.0, 8.5, 6.0, 9.0, 3.5])`, viết điều kiện lọc điểm từ 5 trở lên và tính tỉ lệ đạt. Vì sao không nên đếm bằng tay khi mảng có 10 000 phần tử? *(CLO2 · Bloom 3)*
7. Một nhóm đề xuất dùng AI để chấm bài tự luận của lớp. Hãy xác định dữ liệu đầu vào cần có, giải thích vì sao cần dữ liệu có nhãn, và giải thích hai rủi ro cần xem xét trước khi áp dụng. *(CLO1 · Bloom 2)*

Đáp án gợi ý (giảng viên): (4) shape (2, 2); ndim 2; sum axis=0 = [4, 6]; sum axis=1 = [3, 7]. (5) `y = 3*np.arange(5) - 2` cho `[-2, 1, 4, 7, 10]`. (6) `x[x >= 5]`, tỉ lệ = `(x >= 5).mean()`; vòng lặp tay dễ sai và chậm, mảng hỗ trợ đếm trực tiếp. (7) Đầu vào: bài tự luận và điểm do giảng viên chấm để làm nhãn; nhãn cần có vì mô hình học quy luật từ dữ liệu đã gán nhãn [S01, Module 1.3]. Hai rủi ro: thiên kiến bắt nguồn từ dữ liệu huấn luyện [S01, Module 4.4]; và sai số của mô hình, phải đo bằng các chỉ số đánh giá [S01, Module 1.3].

## 8. Tài liệu tham khảo
- [S01] Giáo trình *Làm chủ AI: Từ cơ bản đến nâng cao*, Chương 1, Module 1.1 (Bức tranh toàn cảnh về AI), Module 1.2 (Toán học, Python và xử lý dữ liệu), Module 1.3 (Học máy), Module 4.4 (đạo đức, dùng cho câu hỏi 7). Bản Markdown không có số trang.
- [W17] Google Colaboratory — Frequently Asked Questions, truy cập 2026-12-15. URL: https://research.google.com/colaboratory/faq.html

## 9. Kế hoạch lên lớp
Tổng: LT 100 phút + TH 100 phút = 200 phút (khớp 2 giờ LT + 2 giờ TH).

**Buổi lý thuyết (100 phút)**

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–10 | Mở đầu bằng câu hỏi: "Làm sao điện thoại nhận ra khuôn mặt bạn, còn phần mềm kế toán thì không?" | Trả lời nhanh, ghi lại dự đoán | CLO1 |
| 10–30 | Trình bày định nghĩa lập trình AI, so sánh truyền thống và học máy; hướng dẫn Ví dụ 1 (mục 4) | Ghi chép; thảo luận cặp về đơn hàng gian lận | CLO1 |
| 30–50 | Giảng quan hệ AI–ML–DL–Big Data–IoT; trình chiếu sơ đồ mục 3.2 | Ghép thẻ khái niệm với sơ đồ | CLO1 |
| 50–65 | Điểm qua ứng dụng thực tiễn và AI hẹp (mục 3.3) | Nhóm 3 người nêu 1 ứng dụng trong ngành của mình | CLO1 |
| 65–85 | Giới thiệu `ndarray`, `shape`, `ndim`, `dtype`, vector và ma trận (mục 3.5); công thức tích vô hướng và trung bình | Theo dõi, chạy thử các lệnh trên Colab trong lớp | CLO2 |
| 85–100 | Tóm tắt mục 6; 3 câu hỏi nhanh (câu 1, 2, 3 mục 7), không chấm điểm | Trả lời trên giấy hoặc trên lớp | CLO1 |

**Buổi thực hành (100 phút)**

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–10 | Hướng dẫn Jupyter/Colab: tạo notebook, chạy ô, chọn runtime CPU (mục 3.4) | Tạo notebook cá nhân, chạy ô thử | CLO2 |
| 10–25 | Bài kiểm tra đầu vào Python, 15 phút, không tính điểm; sinh viên chưa đạt được hướng dẫn tự học bổ sung Python (theo đề cương học phần, tuần 1) | Làm bài kiểm tra; sinh viên chưa đạt ghi nhận nội dung cần tự học | CLO2 |
| 25–50 | Demo vectorization và broadcasting (Ví dụ 2), aggregation theo `axis` | Gõ lại và sửa kết quả theo mẫu | CLO2 |
| 50–80 | Hướng dẫn lab NumPy bắt buộc LAB-01: aggregation và boolean indexing (Ví dụ 3, bộ điểm thi); phát đề lab (điều kiện: LAB-01 đã lập và công bố trước buổi TH) | Làm lab; hỏi đáp khi gặp lỗi `shape` | CLO2 |
| 80–95 | Chữa nhanh lỗi thường gặp (mục 5); gợi ý phần mở rộng tuỳ chọn | Hoàn thiện lab, thử phần mở rộng | CLO2 |
| 95–100 | Hướng dẫn nộp notebook (.ipynb) qua hệ thống của lớp | Nộp bài đúng hạn | CLO2 |

Điều kiện: LAB-01 (bài thực hành tuần 1) phải được lập và công bố trước buổi thực hành; hiện LAB-01 ở trạng thái chưa lập. Nội dung chi tiết nằm ở LAB-01, không lặp lại ở đây.
