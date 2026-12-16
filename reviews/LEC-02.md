# Phản biện LEC-02 — lần 2

VERDICT: REVISE

Điểm: chính xác 4/5 · căn chỉnh 2/5 · sư phạm 3/5 · đánh giá 3/5 · hình thức 4/5

Ghi chú kiểm tra tự động: lệnh Bash bị từ chối quyền trong phiên phản biện này, nên không chạy được `python scripts/verify.py LEC-02` và `backlog.py get LEC-02`. Kết quả verify của phiên chính chưa được xác nhận ở đây. Đếm thủ công: `curriculum/01-lectures/tuan-02.md` còn 9 placeholder `[Cần bổ sung tài liệu: ...]` (dòng 70, 72, 101, 115, 125, 147, 160, 176, 202). Kết luận REVISE không phụ thuộc kết quả verify.

Phạm vi kiểm tra: `curriculum/01-lectures/tuan-02.md` (toàn bộ), `curriculum/00-syllabus/clo.json` (CLO2, tuần 2), `curriculum/00-syllabus/de-cuong-chi-tiet.md` (mục 5 tuần 2, 5.1, 5.2, 7.2, 8.3), `sources/registry.json` (S01, W19, W20), `sources/md/S01-giao-trinh-lap-trinh-ai.md`, `reviews/LEC-02.md` lần 1 và phản hồi của tác giả.

Đối chiếu đã thực hiện trong lần này:
- S01 (mở `sources/md/S01-giao-trinh-lap-trinh-ai.md`), 6 trích dẫn kiểm tra:
  - Module 1.2 (dòng 44–48): Pandas, Matplotlib/Seaborn, làm sạch gồm khuyết, ngoại lai, chuẩn hoá, EDA, Feature Engineering. Khớp mục 3.3–3.5.
  - Module 1.2 (dòng 48): "giúp cải thiện trực tiếp chất lượng học của mô hình". Khớp mục 3.5.
  - Chương 1, bài thực hành (dòng 115, 120–121): đề Churn Prediction, tiêu chí "xử lý ngoại lai", "chuẩn hoá", "≥2 đặc trưng". Khớp Ví dụ 3 và mục 9.
  - Module 1.2 (dòng 40–44): không nêu "trung bình cộng" (xem góp ý 4). Trích dẫn "trung bình cộng ... [S01, Module 1.2]" ở mục 2 chưa khớp.
  - Module 1.3 (dòng 50–58): có nội dung train/dev/test, overfitting, cross-validation. Đây là nguồn đúng của câu hỏi 7, nhưng module này không được trích trong thân bài (góp ý 9).
- W19 (pandas "10 minutes to pandas"), mở lại trong phiên này. Đã khớp:
  - Mục "Plotting": cell `df.plot()` và `plt.legend(loc='best')` có trong trang. Mục 3.4 trích đúng.
  - Mục "Setting": trang ghi "Setting a new column automatically aligns the data by the indexes", tức ghép theo nhãn chỉ số, không theo vị trí. Mục 3.5 ghi "có cùng số dòng" là chưa chính xác (góp ý 1).
  - Mục "Operations": có `df.sub(s, axis="index")`. Mục 3.5 trích đúng.
- W20 (lần 1 đã mở và khớp): công thức trung bình, `isna()` với `None`, `sum` coi NA là 0, `std()` của pandas bỏ NaN.
- Tính lại số liệu: Ví dụ 1 (tổng 26, m = 4, trung bình 6,5, đếm thiếu diem_toan = 2, gio_hoc = 1). Ví dụ 2 (dropna còn 3 dòng An, Dũng, Khang; fillna giữ 6 dòng). Câu hỏi 1 (mean [1, NaN, 3] = 2,0). Câu hỏi 4 gio_hoc trung bình = 6,4, không sai. Tất cả đúng.
- Kế hoạch lên lớp mục 9: LT 0–100 và TH 0–100 đều cộng đủ 100 phút. Khớp de-cuong tuần 2 (LT 2, TH 2).
- Đối chiếu đề cương tuần 2 (de-cuong mục 5): bốn chủ đề gồm "Pandas DataFrame; làm sạch (giá trị khuyết, ngoại lai, chuẩn hoá); EDA với Matplotlib/Seaborn; Feature Engineering". Trong bài giảng hiện có: DataFrame và khuyết (đủ); FE (có, dạng gán cột); EDA (chỉ có một biểu đồ đường, không có Seaborn, không có phân phối hay tương quan); ngoại lai và chuẩn hoá (placeholder); đọc/ghi dữ liệu (không có). Clo.json tuần 2 có "Pandas DataFrame, đọc/ghi dữ liệu".

## Vấn đề bắt buộc sửa (blocking)

1. **[Mục 3.1 và toàn bài; clo.json tuần 2]** Chưa có nội dung đọc/ghi dữ liệu (`read_csv`, `to_csv`). Tìm trong `tuan-02.md` không có kết quả. Clo.json tuần 2 có chủ đề này, và TH 0–10 (mục 9) yêu cầu sinh viên "nạp bộ dữ liệu bảng". Lần 1 đã nêu. Tác giả để lại cho giảng viên quyết (xem câu hỏi 1). Trạng thái: chưa xử lý, chờ quyết định. Đề xuất: nếu giữ, thêm mục ngắn kèm ví dụ `pd.read_csv` và `to_csv` và đăng ký nguồn trang "Getting data in/out" của W19 (chưa xác minh tên mục, phải mở trang trước khi trích). Nếu bỏ, sửa clo.json và đề cương tuần 2 cho khớp.

2. **[Mục 3.3, dòng 70–72]** Quy tắc phát hiện ngoại lai (IQR hoặc z-score) và công thức chuẩn hoá vẫn là hai placeholder. Clo.json tuần 2 và S01 Module 1.2 đều có nội dung này, và tiêu chí "Tiền xử lý & EDA" của S01 Chương 1 yêu cầu xử lý ngoại lai và chuẩn hoá. Lần 1 đã nêu. Trạng thái: chưa xử lý, chờ quyết định (câu hỏi 1). Đề xuất: nếu giữ trong tuần 2, đăng ký nguồn chính thức (ví dụ pandas `quantile`, hoặc tài liệu scikit-learn về `StandardScaler`/`MinMaxScaler`) qua `sources.py add`, rồi viết quy tắc IQR, z-score và một ví dụ tính trên `df`. Nếu dời sang tuần 3, ghi rõ trong mục 3.3 và sửa đề cương.

3. **[Mục 3.4, dòng 84–101]** Lần 1 yêu cầu hàm vẽ và ví dụ. Tác giả đã thêm `df.plot()`, `plt.legend` và nguồn W19 "Plotting" (đã xác minh). Phần còn lại chưa đạt: (a) lab tuần 2 yêu cầu "vẽ ít nhất 2 biểu đồ" gồm phân phối và tương quan (mục 9 TH 35–60 và de-cuong mục 5 TH). Bài giảng chỉ có biểu đồ đường của hai cột theo chỉ số dòng, không phải phân phối và không phải tương quan. (b) Seaborn được nêu trong de-cuong và S01 Module 1.2 nhưng không xuất hiện trong bài giảng. (c) Histogram và boxplot vẫn là placeholder. Trạng thái: xử lý một phần. Đề xuất: đăng ký trang "Visualization" của pandas (có mục histogram và box plot; cần mở để xác minh tên mục) và một nguồn cho heatmap tương quan (Seaborn hoặc Matplotlib). Thêm ít nhất một đoạn code vẽ phân phối và một vẽ tương quan trên `df` có nhận xét, để bài giảng đủ làm mẫu cho lab.

4. **[Mục 7, câu 7, dòng 176]** Câu hỏi được gắn "(CLO2 · Bloom 2)" nhưng động từ là "Hãy đánh giá lập luận này". Theo clo.json, "Đánh giá" là Bloom 5 (CLO5). Ngoài ra nội dung rò rỉ dữ liệu khi điền khuyết trước khi chia tập thuộc tuần 3 (de-cuong tuần 3, "Chia train/dev/test"), không thuộc CLO2 tuần 2. Đây là lỗi gắn nhãn Bloom trong câu hỏi, và là lỗi căn chỉnh vì nội dung chưa được dạy trong tuần này. Trạng thái: mới phát hiện trong lần 2. Đề xuất: chuyển câu này sang tuần 3 (xem câu hỏi 3). Nếu giữ ở tuần 2, đổi nhãn thành Bloom 5 và giữ placeholder nguồn.

### Kiểm tra từng ý blocking của lần 1
- Lần 1 blocking 1 (đọc/ghi dữ liệu): chưa xử lý, chờ quyết định giảng viên. Vẫn là blocking.
- Lần 1 blocking 2 (ngoại lai và chuẩn hoá): chưa xử lý, chờ quyết định giảng viên. Vẫn là blocking.
- Lần 1 blocking 3 (hàm vẽ): xử lý một phần. Còn blocking 3 ở trên.
- Lần 1 blocking 4 (biểu thức tạo cột): đã xử lý. Dòng 109–110 có `df["khieu_nai_moi_thang"] = df["so_khieu_nai"] / df["so_thang"]` và `df["tong_chi_tieu"] = df["phi_thang"] * df["so_thang"]`, khớp W19 "Setting" và "Operations". Phần chia và nhân giữa hai cột vẫn là placeholder (góp ý 7).
- Lần 1 blocking 5 (câu 6, tên cột): đã xử lý. Dòng 175 dùng `khieu_nai_moi_thang`, khớp Ví dụ 3.

## Góp ý nên sửa (non-blocking)
1. **[Mục 3.5, dòng 106]** "vế phải là một `Series` có cùng số dòng với bảng". Theo W19 "Setting" (đã xác minh), pandas ghép theo nhãn chỉ số ("aligns the data by the indexes"), không theo vị trí. Đề xuất: viết "có cùng chỉ số (index) với bảng; pandas ghép theo nhãn chỉ số".
2. **[Mục 7, câu 2, dòng 171]** "Phân biệt `loc` và `iloc`" gắn Bloom 2. Động từ "phân biệt" thường thuộc Bloom 4 (Phân tích). Nên đổi động từ hoặc đổi nhãn. Cần thống nhất cách gắn Bloom trong cả mục 7.
3. **[Mục 3.1, dòng 33]** (lần 1 góp ý 1, chưa sửa) Lời "chọn theo tên nhãn dùng `df[...]`" vẫn gộp `df["A"]` với `loc`. Đề xuất tách hai cách.
4. **[Mục 2, dòng 23]** (lần 1 góp ý 4, chưa sửa) "Trung bình cộng và phân phối biến là nền ... [S01, Module 1.2]". Module 1.2 không nêu trung bình cộng (đã đọc lại, dòng 40–48). Đề xuất: bỏ "trung bình cộng" khỏi câu trích S01, hoặc trích Tuần 1 (mục 3.5 của LEC-01).
5. **[Ví dụ 3, bước 3, dòng 147; mục 5 dòng 160]** (lần 1 góp ý 5 và 13, chưa sửa) "Phép chia cho 0 không xác định" cần cụ thể hơn: trong pandas, `0/0` cho NaN và `x/0` với x khác 0 cho `inf`. Hai kết quả khác nhau và cần xử lý khác nhau. Cần nguồn; hiện có placeholder, nên nêu rõ hai trường hợp.
6. **[Ví dụ 3, bước 2, dòng 146]** (lần 1 góp ý 6, chưa sửa) "chuẩn hoá số khiếu nại theo thời gian dùng" dùng từ "chuẩn hoá" theo nghĩa tỉ lệ, trong khi mục 3.3 dùng cùng từ theo nghĩa normalization. Đề xuất: "tính tỉ lệ (rate)".
7. **[Mục 3.5, dòng 113]** Phép chia và nhân giữa hai cột vẫn là placeholder. Đề xuất giữ placeholder có ghi rõ, cùng với câu hỏi 2.
8. **[Mục 9, buổi LT 65–85]** (lần 1 góp ý 8, chưa sửa) Trong 20 phút phải làm EDA, Feature Engineering và Ví dụ 3. Nên tách, nhất là sau khi thêm nội dung theo blocking 2 và 3.
9. **[Mục 8, dòng 179]** (lần 1 góp ý 9, chưa sửa) S01 Module 1.3 được liệt kê nhưng không trích trong thân bài. Hoặc bỏ khỏi danh mục, hoặc trích khi nói về câu hỏi 7 (sau khi chuyển sang tuần 3).
10. **[Mục 8, dòng 180–181 và mục 1, dòng 12]** (lần 1 góp ý 10, chưa sửa) Bài giảng ghi "truy cập 2026-12-15" cho W19 và W20. `registry.json` ghi `accessed: 2026-12-16` cho cả hai. Ghi chú registry ghi "đã mở trang gốc 2026-12-15". Cần thống nhất một ngày.
11. **[Mục 9 TH 35–60 và TH 10–35]** Kế hoạch lab yêu cầu "biểu đồ phân phối và tương quan" và "đếm NaN bằng isna().sum()". Hai nội dung này chưa có trong LT (blocking 3 và placeholder ở Ví dụ 1). Đề xuất: sau khi giải quyết blocking 3, đối chiếu lại với LAB-02.
12. **[Mục 5 bảng, dòng 160]** Dòng "Đặc trưng tính bằng phép chia luôn hợp lệ" vẫn là placeholder. Xem góp ý 5.
13. **[Đề cương mục 5 bảng tuần 2, dòng 60]** (lần 1 góp ý 12, chưa sửa) Cột "Tài liệu" chỉ ghi [S01, Module 1.2], trong khi bài giảng trích thêm W19 và W20. Cần giảng viên duyệt cập nhật đề cương.
14. **[Mục 3.4, dòng 92]** Biểu đồ đường của điểm toán và giờ học không minh hoạ phân phối. Nên đặt sau histogram khi bổ sung blocking 3, để sinh viên thấy đúng loại biểu đồ cho từng việc.
15. **[Lần 1 góp ý 11 về W18]** Tuần 1 đã bỏ W18 theo quyết định giảng viên (`syllabus-backlog.json`, ghi chú LEC-01). Tuần 2 không trích NumPy nữa nên không còn cần W18. Có thể đóng góp ý này khi giảng viên xác nhận câu hỏi 5.
16. **Điểm mạnh cần giữ:** Ví dụ 1 và 2 tính đúng và có lý giải. Bảng lỗi thường gặp bám sát W20. Placeholder được ghi rõ, không điền nguồn giả. Gán cột mới và `df.plot()` đã có nguồn W19 đúng nội dung.

## Câu hỏi cho giảng viên (cần con người quyết)
1. **Phạm vi tuần 2.** Clo.json và de-cuong tuần 2 có đọc/ghi dữ liệu, ngoại lai và chuẩn hoá, nhưng bài giảng chưa có nội dung cho chúng (blocking 1 và 2). Giảng viên chọn: (a) đưa đủ vào tuần 2 và chấp nhận thêm nguồn, hoặc (b) dời một phần hoặc tất cả sang tuần 3 hoặc bỏ khỏi tuần 2, rồi sửa `clo.json` và đề cương.
2. **Nguồn cho EDA, ngoại lai, chuẩn hoá và tạo cột.** Đồng ý để maker đăng ký W-mới (pandas "Visualization", Seaborn hoặc Matplotlib cho heatmap, nguồn về IQR/z-score, pandas về phép chia giữa cột) qua `sources.py`, hay giảng viên muốn chọn nguồn khác?
3. **Câu 7 (rò rỉ dữ liệu).** Chuyển sang tuần 3, hay giữ ở tuần 2 với nhãn Bloom 5?
4. **Bộ dữ liệu cho lab tuần 2.** Đề cương mục 5 và bài giảng (mục 9, TH 0–10) đều ghi placeholder "bộ dữ liệu mở cho lab". Lớp dùng dữ liệu nào để bài giảng và LAB-02 khớp nhau? `df` trong bài giảng là dữ liệu giả lập.
5. **Nguồn NumPy.** Xác nhận đóng góp 15: tuần 2 không trích NumPy và W18 bị bỏ khỏi tuần 1, đồng nhất với quyết định của LEC-01?
6. **Cập nhật đề cương.** Cột "Tài liệu" tuần 2 (góp ý 13) và ngày truy cập W19/W20 (góp ý 10) có được giảng viên cho phép sửa không?

## Phản hồi của tác giả — lượt sửa 1 (LEC-02)

- **Blocking 3 (mục 3.4, hàm vẽ và ví dụ) — Đã xử lý.** Thêm `df.plot()` và `plt.legend(loc="best")` kèm đoạn code, trích [W19, mục "Plotting"] (đã mở lại trang ngày 2026-12-16 và xác nhận). Histogram và boxplot không có trong W19, nên giữ placeholder `[Cần bổ sung tài liệu: ...]`. Lab vẫn cần ≥2 biểu đồ; phần histogram/boxplot chờ nguồn để có ví dụ đủ hai biểu đồ phân phối.
- **Blocking 4 (mục 3.5, biểu thức tạo cột) — Đã xử lý một phần.** Thêm hai dòng `df["khieu_nai_moi_thang"] = df["so_khieu_nai"] / df["so_thang"]` và `df["tong_chi_tieu"] = df["phi_thang"] * df["so_thang"]`, trích cú pháp gán cột từ [W19, mục "Setting"] và phép toán giữa đối tượng và Series từ [W19, mục "Operations"]. Ví dụ chia/nhân cụ thể giữa hai cột Series không có trong W19, nên giữ placeholder có ghi rõ.
- **Blocking 5 (câu hỏi 6) — Đã xử lý.** Đổi `tong_khieu_nai_moi_thang` thành `khieu_nai_moi_thang`, khớp với Ví dụ 3.
- **Đồng bộ:** dòng cuối mục 6 được cập nhật để nêu rõ phần đã có nguồn và phần còn chờ.
- **Không sửa theo phạm vi giảng viên quyết:** blocking 1 (đọc/ghi CSV), blocking 2 (ngoại lai và chuẩn hoá, mục 3.3), câu hỏi 7 (rò rỉ dữ liệu), các góp ý non-blocking và câu hỏi cho giảng viên 1–5.
- `verify.py LEC-02`: PASS, 0 lỗi, 1 cảnh báo (9 placeholder còn lại, đều thuộc phạm vi chờ giảng viên hoặc phần đã ghi rõ ở trên).
