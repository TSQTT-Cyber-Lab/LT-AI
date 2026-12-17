---
id: SLD-02
week: 2
lecture: LEC-02
clo: [CLO2]
status: blocked-canva
---

# Slide tuần 2 — Pandas, trực quan hoá và Data Pipeline

**Trạng thái:** Dàn ý đã lập từ `curriculum/01-lectures/tuan-02.md` (LEC-02, đã duyệt). Chưa có thiết kế Canva.
**Lý do chưa có link Canva:** trong phiên này không có công cụ Canva nào (`mcp__claude_ai_Canva__*` và `mcp__canva__*` đều không khả dụng; tìm kiếm công cụ trả về không có kết quả). Không tạo link giả. Cần phiên chính đặt `blocked` cho SLD-02 cho đến khi kết nối lại Canva.

**Quy tắc dàn ý:** nội dung lấy từ bài giảng; mã nguồn trích dẫn [S01], [W19]–[W25] giữ nguyên như bài giảng. Công thức LaTeX và sơ đồ Mermaid không render trên Canva, nên ghi chú "chèn hình". Đoạn mã giữ nguyên để trình chiếu.

---

## Slide 1 — Bìa
- Tuần 2: Pandas, trực quan hoá và Data Pipeline
- Học phần Lập trình AI (AI401)
- Buổi lý thuyết 100 phút + thực hành 100 phút
- *Ghi chú người nói:* Giới thiệu tên buổi học và kết nối với tuần 1 (NumPy).
- *Gợi ý hình:* Ảnh bìa tối giản; biểu tượng bảng dữ liệu và biểu đồ.

## Slide 2 — Mục tiêu bài học
- Đọc và ghi CSV bằng `read_csv`, `to_csv` [W21]
- Tạo và chọn dữ liệu trong `DataFrame` bằng `loc`, `iloc` [W19]
- Đếm và xử lý giá trị khuyết có lý do rõ ràng [W20]
- Phát hiện ngoại lai (IQR) và chuẩn hoá z-score [W23, W24]
- Mô tả data pipeline và tạo ít nhất 2 đặc trưng
- *Ghi chú người nói:* Đọc 6 mục tiêu; nhấn mạnh mục tiêu cuối là kỹ năng thực hành.
- *Gợi ý hình:* Icon sáu bước hoặc danh sách có dấu tích.

## Slide 3 — Câu hỏi mở đầu
- Ô trống trong bảng điểm thì trung bình tính thế nào?
- Có nên bỏ cả dòng chứa ô trống không?
- *Ghi chú người nói:* Cho sinh viên 1 phút trả lời nhanh, ghi dự đoán lên bảng; không chấm điểm.
- *Gợi ý hình:* Bảng điểm 6 dòng có vài ô trống (dùng bảng mẫu của mục 3.2).

## Slide 4 — Kiến thức tiên quyết
- NumPy: mảng, vectorization, boolean indexing, `axis` (Tuần 1)
- Vector và ma trận ở mức trực giác [S01, Module 1.2]
- Trung bình cộng và độ lệch chuẩn đã dùng trên NumPy
- Chưa đạt kiểm tra đầu vào: tự học bổ sung trước buổi này
- *Ghi chú người nói:* Nhắc ngắn; NumPy không dạy lại, chỉ dùng tiếp trên bảng có tên cột.
- *Gợi ý hình:* Sơ đồ hai khối: NumPy (Tuần 1) → Pandas (Tuần 2).

## Slide 5 — Đọc và ghi CSV
- `pd.read_csv` là công cụ chính để đọc file văn bản [W21]
- `to_csv` ghi `DataFrame` ra file; `index=False` bỏ cột chỉ số [W21]
- `sep=None`, `engine="python"` tự dò dấu phân cách [W21]
- *Ghi chú người nói:* Chạy trực tiếp đoạn mã dưới đây trên Colab.
- *Gợi ý hình:* Ảnh chụp đoạn mã (giữ nguyên):

```python
import pandas as pd

df_doc = pd.read_csv("student-mat.csv", sep=None, engine="python")  # sep=None: tự dò dấu phân cách
df_doc.head()                              # kiểm tra 5 dòng đầu sau khi đọc
df_doc.to_csv("ban_sao.csv", index=False)  # ghi ra file; index=False: không ghi cột chỉ số
```

## Slide 6 — Bộ dữ liệu thực hành
- UCI Student Performance, giấy phép CC BY 4.0 [W25]
- File `student-mat.csv` nằm trong `student.zip` [W25]
- Trang gốc ghi bộ dữ liệu không có giá trị khuyết [W25]
- Số dòng: sinh viên tự đo bằng `len(df)`
- *Ghi chú người nói:* Nếu cần luyện xử lý khuyết, giảng viên tạo khuyết nhân tạo và ghi rõ trong đề.
- *Gợi ý hình:* Ảnh bìa bộ dữ liệu hoặc icon file CSV.

## Slide 7 — DataFrame và Series
- `Series`: một cột có chỉ số; `DataFrame`: bảng nhiều cột [W19]
- Tạo `DataFrame` từ dict: khoá là tên cột [W19]
- Xem nhanh: `head()`, `tail(3)`, `describe()` [W19]
- *Ghi chú người nói:* Chạy bảng `df` mục 3.2 trên lớp.
- *Gợi ý hình:* Sơ đồ bảng có tên cột, đánh dấu một cột là `Series`.

## Slide 8 — Chọn dữ liệu: loc và iloc
- `df["A"]` trả về `Series`; `df[["B","A"]]` trả về `DataFrame`
- `loc`: chọn theo nhãn, **gồm cả đầu mút** [W19]
- `iloc`: chọn theo vị trí, không gồm đầu mút [W19]
- *Ghi chú người nói:* Hỏi sinh viên: `loc[0:2]` có dòng 2 không? So với `iloc[0:2]`.
- *Gợi ý hình:* Bảng so sánh hai cột kết quả của `loc` và `iloc`.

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

## Slide 9 — Giá trị khuyết (NaN)
- `NaN` cho kiểu NumPy; `NaT` cho ngày giờ; `NA` cho kiểu riêng [W20]
- `isna()` và `notna()` phát hiện giá trị thiếu; `isna()` coi cả `None` là thiếu [W20]
- Luôn đếm trước khi xử lý: `isna().sum()`
- *Ghi chú người nói:* Nhấn mạnh "đếm trước, xử lý sau".
- *Gợi ý hình:* Bảng bản đồ ô trống (ô đỏ là `NaN`).

## Slide 10 — Hai cách xử lý khuyết
- `dropna()`: bỏ dòng hoặc cột có giá trị thiếu [W20]
- `fillna(value)`: thay giá trị thiếu; truyền dict để điền theo cột [W20]
- Chọn cách xử lý phải có lý do rõ ràng
- *Ghi chú người nói:* Đặt câu hỏi: khi nào bỏ dòng, khi nào điền? Thảo luận cặp.
- *Gợi ý hình:* Hai nhánh so sánh: `dropna()` | `fillna()`.

## Slide 11 — Thống kê và giá trị khuyết
- Tổng: giá trị `NA` được coi là 0 [W20]
- `Series.std()` của pandas bỏ qua NaN mặc định; NumPy trả về `nan` [W20]
- Khác với NumPy đã học ở Tuần 1
- Trung bình trên giá trị đã biết: $\bar{x}=\frac{1}{m}\sum_{i\in\text{đã biết}} x_i$, với $m$ là số giá trị không thiếu
- *Ghi chú người nói:* Công thức LaTeX không render trên Canva, nên chèn hình công thức đã xuất từ bài giảng.
- *Gợi ý hình:* **[chèn hình]** công thức trung bình trên $m$ giá trị đã biết.

## Slide 12 — Ví dụ 1: đếm và điền khuyết
- Bảng 6 sinh viên; `diem_toan` và `gio_hoc` có ô thiếu
- Đếm: `diem_toan` = 2, `gio_hoc` = 1
- Trung bình điểm toán đã biết: $(7{,}5+8{,}0+4{,}5+6{,}0)/4 = 6{,}5$
- Điền: `df["diem_toan"].fillna(6.5)`
- *Ghi chú người nói:* Điền trung bình giữ số dòng nhưng mọi ô thiếu có cùng giá trị; tác động đến mô hình là Tuần 3.
- *Gợi ý hình:* Bảng trước và sau khi điền (hai ô 6,5 được tô màu).

## Slide 13 — Ví dụ 2: dropna() hay fillna()
- `dropna()` toàn bảng: còn 3 dòng (An, Dũng, Khang)
- `fillna(6.5)` trên cột điểm toán: còn 6 dòng
- Phạm vi cột quyết định kết quả
- *Ghi chú người nói:* Trong lab, ghi lý do cho từng cột; không dùng một cách chung.
- *Gợi ý hình:* Hai bảng nhỏ đếm số dòng còn lại (3 và 6).

## Slide 14 — Ngoại lai và chuẩn hoá thang đo
- Làm sạch gồm: xử lý khuyết, điều chỉnh ngoại lai, chuẩn hoá [S01, Module 1.2]
- Ngoại lai theo IQR: ngưỡng $Q_1-1{,}5\cdot\text{IQR}$ và $Q_3+1{,}5\cdot\text{IQR}$
- Z-score: $z=(x-\mu)/\sigma$, $\mu$ và $\sigma$ lấy từ tập dùng để `fit` [W24]
- *Ghi chú người nói:* Quy tắc chỉ đánh dấu; quyết định loại hay giữ dựa trên ý nghĩa dữ liệu. Công thức LaTeX chèn hình.
- *Gợi ý hình:* **[chèn hình]** hai công thức IQR và z-score; hình boxplot minh hoạ ngưỡng.
- *Cần bổ sung tài liệu (ghi nhận từ bài giảng):* nguồn cho hệ số 1,5 của quy tắc IQR; trang pandas cho `Series.quantile`.

## Slide 15 — Ví dụ 4: tìm ngoại lai bằng IQR
- Dữ liệu: 7, 6, 8, 2, 9, 7, 8 (n = 7)
- $Q_1 = 6{,}5$; $Q_3 = 8$; IQR = 1,5
- Ngưỡng: [4,25; 10,25]; giá trị 2 là ngoại lai
- *Ghi chú người nói:* Sinh viên tính tay trên bảng 7 giá trị; kiểm tra bằng `quantile`.
- *Gợi ý hình:* Trục số có đánh dấu hai ngưỡng và điểm 2.

## Slide 16 — EDA và trực quan hoá
- EDA: khảo sát phân phối, tương quan, rút nhận định qua biểu đồ [S01, Module 1.2]
- `df.plot.hist()`: histogram; `df.plot.box()`: boxplot [W22]
- Giá trị thiếu bị bỏ qua khi vẽ [W22]
- *Ghi chú người nói:* Tuần này chưa dạy biểu đồ tương quan (heatmap); để tuần sau.
- *Gợi ý hình:* Ảnh chụp histogram và boxplot của cùng một cột.

```python
import matplotlib.pyplot as plt

df["diem_toan"].plot.hist(bins=4)   # phân phối điểm toán; 2 ô thiếu bị bỏ khi vẽ
plt.show()
df["gio_hoc"].plot.box()            # boxplot giờ học: trung vị và khoảng tứ phân vị
plt.show()
```

## Slide 17 — Data pipeline
- Đọc CSV → làm sạch → EDA → tạo đặc trưng → bảng đặc trưng
- Mỗi bước có lý do và kết quả kiểm tra được [S01, Module 1.2]
- Bảng đặc trưng dùng cho mô hình ở Tuần 3
- *Ghi chú người nói:* Chiếu lưu đồ, giải thích từng bước bằng một câu.
- *Gợi ý hình:* **[chèn hình]** lưu đồ `flowchart LR` (Mermaid không render trên Canva): RAW → CLEAN → EDA → FE → OUT.

## Slide 18 — Feature Engineering
- Biến đổi dữ liệu thô thành đặc trưng giàu thông tin hơn [S01, Module 1.2]
- Đặc trưng mới thường tính từ cột có sẵn theo từng dòng
- Gán cột mới: `df["F"] = s1` ghép theo chỉ số [W19]
- *Ghi chú người nói:* Đặc trưng phải có cơ sở nghiệp vụ; chứng minh tác động ở Tuần 3.
- *Gợi ý hình:* Hai cột gốc → một cột đặc trưng mới (sơ đồ mũi tên).

```python
df["khieu_nai_moi_thang"] = df["so_khieu_nai"] / df["so_thang"]   # tỉ lệ: cột tử chia cột mẫu, theo từng dòng
df["tong_chi_tieu"] = df["phi_thang"] * df["so_thang"]            # tích: hai cột nhân theo từng dòng
```

## Slide 19 — Ví dụ 3: dự đoán khách rời bỏ (bối cảnh giả lập)
- Bảng giả lập 4 khách; dữ liệu không phải khách hàng thật
- Tạo hai đặc trưng: tỉ lệ khiếu nại theo tháng và tổng chi tiêu
- Khách có `so_thang = 0`: mẫu số bằng 0, cần xử lý trước khi dùng
- *Ghi chú người nói:* Kiểm tra `(churn["so_thang"] == 0).sum()` = 1 trước khi tính.
- *Gợi ý hình:* Bảng 4 khách với cột đặc trưng mới; ô của khách mới được tô nổi bật.

## Slide 20 — Lỗi thường gặp
- `None` và `NaN` đều được `isna()` coi là thiếu [W20]
- `pandas.std()` và `numpy.std()` khác nhau khi có NaN [W20]
- `dropna()` không phải lúc nào cũng an toàn: bỏ dòng có thể mất nhiều dữ liệu
- Ngoại lai không phải lúc nào cũng phải loại bỏ
- *Ghi chú người nói:* Chọn 2 lỗi phổ biến nhất để nhắc lại; tham khảo mục 5 của bài giảng.
- *Gợi ý hình:* Bảng hai cột: "Hiểu lầm | Thực tế".

## Slide 21 — Tóm tắt
- `read_csv` đọc, `to_csv` ghi [W21]
- `loc` (nhãn, gồm đầu mút) và `iloc` (vị trí) [W19]
- Đếm NaN, xử lý bằng `dropna()` hoặc `fillna()` có lý do [W20]
- IQR dùng `quantile` [W23]; z-score dùng `fit` và `transform` [W24]
- *Ghi chú người nói:* Đọc nhanh bốn ý; nhắc sinh viên lưu bảng tóm tắt.
- *Gợi ý hình:* Bốn thẻ icon tương ứng bốn ý.

## Slide 22 — Câu hỏi ôn tập
- Vì sao `mean()` của `[1, NaN, 3]` cho 2,0?
- Dòng 2 có nằm trong `loc[0:2]` và `iloc[0:2]` không?
- Chọn `dropna()` hay `fillna()` cho cột 3 000/10 000 dòng thiếu?
- *Ghi chú người nói:* Hỏi nhanh 3 câu (câu 1, 2, 3 mục 7); không chấm điểm. Đáp án đầy đủ xem mục 7 bài giảng.
- *Gợi ý hình:* Biểu tượng dấu hỏi; slide có nền màu khác để nổi bật tương tác.

## Slide 23 — Thực hành tuần này
- Giải nén `student.zip`, đọc `student-mat.csv`
- Vẽ ít nhất 2 biểu đồ: histogram và boxplot
- Đếm NaN, xử lý IQR trên `absences`, ghi lý do
- Tạo ít nhất 2 đặc trưng và chuẩn hoá một cột bằng z-score
- Nộp notebook (.ipynb) đúng hạn
- *Ghi chú người nói:* Chi tiết đề, rubric nằm ở LAB-02, không lặp lại ở slide.
- *Gợi ý hình:* Lưu đồ 6 bước của buổi thực hành.

## Slide 24 — Cảm ơn và tài liệu tham khảo
- [S01] Giáo trình *Làm chủ AI*, Chương 1, Module 1.2
- [W19]–[W25]: pandas User Guide, API reference, scikit-learn, UCI
- Đọc thêm: Tuần 1 (NumPy) và Tuần 3 (train/dev/test, rò rỉ dữ liệu)
- *Ghi chú người nói:* Gợi ý sinh viên đọc lại mục 3 của bài giảng trước buổi thực hành.
- *Gợi ý hình:* Ảnh kết thúc tối giản.

---

## Trạng thái Canva
- Link thiết kế Canva: **chưa có** (công cụ Canva không khả dụng trong phiên này).
- Cần: kết nối lại MCP Canva, sau đó tạo bộ slide từ dàn ý trên và ghi link vào mục này.
- Số slide dàn ý: 24 (trong khoảng 12–25).
- Nguồn cần bổ sung (từ bài giảng, chưa có trong registry): nguồn cho hệ số 1,5 của IQR; trang pandas cho `Series.quantile`, `isna().sum()`, chia cho 0, `ddof` của `std()`, phép chia giữa hai cột.
