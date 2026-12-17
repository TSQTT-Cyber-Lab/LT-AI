# Phản biện LEC-02 — lần 3

VERDICT: REVISE

Điểm: chính xác 3/5 · căn chỉnh 3/5 · sư phạm 3/5 · đánh giá 4/5 · hình thức 4/5

Ghi chú kiểm tra tự động: `python scripts/verify.py LEC-02` (chạy ở đầu phiên) cho PASS, 0 lỗi, 1 cảnh báo (7 placeholder `[Cần bổ sung tài liệu: ...]`). Các lệnh Bash sau đó bị từ chối quyền nên không chạy lại được. Kết luận REVISE dựa trên đối chiếu nội dung, không dựa trên verify.

Phạm vi đã đọc: `curriculum/01-lectures/tuan-02.md` (toàn bộ), `curriculum/00-syllabus/de-cuong-chi-tiet.md` (dòng 55, 60), `curriculum/00-syllabus/clo.json` (CLO2, tuần 2), `sources/registry.json` (W18–W25), `sources/md/S01-giao-trinh-lap-trinh-ai.md` (Module 1.2, Module 1.3, bài thực hành Chương 1), `reviews/LEC-02.md` lần 2 và phản hồi lượt sửa 2.

Lưu ý phạm vi kiểm chứng: nguồn W19–W25 là trang web, không có bản `sources/md`, nên chỉ đối chiếu được với ghi chú đã mở trang trong `registry.json`, không mở lại trang gốc trong phiên này.

## Đối chiếu trích dẫn (mẫu ngẫu nhiên, 7 mục)
- [S01, Module 1.2], dòng 44 và 46: Pandas, Matplotlib/Seaborn, làm sạch (khuyết, ngoại lai, chuẩn hoá). Khớp mục 3.4–3.5.
- [S01, Chương 1, bài thực hành], dòng 120: tiêu chí "Tiền xử lý & EDA" yêu cầu xử lý khuyết/ngoại lai và chuẩn hoá. Khớp mục 3.4 và mục 9.
- [W24] `registry.json` ghi "sigma là ddof=0". Khớp công thức z-score ở mục 3.4.
- [W22] `registry.json` ghi histogram, box plot, "Plotting with missing data". Khớp mục 3.5.
- [W25] `registry.json` ghi "649 instance", file `student-mat.csv` trong `student.zip`, không có giá trị khuyết. Chỉ số dòng bị gắn sai, xem blocking 1.
- [W23] `registry.json` ghi "trả về Series khi q là float". Đúng với `DataFrame.quantile`, không đúng với `Series.quantile`, xem blocking 2.
- Tính lại số liệu: Ví dụ 1 (tổng 26, m = 4, trung bình 6,5; thiếu 2 và 1), Ví dụ 2 (dropna còn 3 dòng), Ví dụ 4 (Q1 = 6,5, Q3 = 8, ngưỡng 4,25 và 10,25, chỉ 2 là ngoại lai), câu 1 (mean [1, NaN, 3] = 2,0), câu 4 (trung bình gio_hoc = 6,4), câu 7 (đổi 2 thành 6 thì không còn ngoại lai). Tất cả đúng.

## Vấn đề bắt buộc sửa (blocking)
1. **[Mục 3.1, dòng 43; đồng bộ với mục 9 TH dòng 275–276 và de-cuong dòng 60]** Bài viết ghi "bộ dữ liệu ... gồm 649 dòng" và ngay sau đó nêu file `student-mat.csv`. Bằng chứng: `registry.json` (W25) ghi "649 instance" cho cả bộ UCI, không ghi riêng cho `student-mat.csv`. Theo hiểu biết về bộ UCI Student Performance, `student.zip` chứa hai file: `student-mat.csv` (môn Toán, khoảng 395 dòng) và `student-por.csv` (môn Tiếng Bồ Đào Nha, 649 dòng). Nếu đúng, sinh viên chạy `len(df)` trên `student-mat.csv` sẽ không ra 649. Đề xuất: mở lại W25 để xác minh số dòng từng file. Sau đó ghi đúng số dòng theo file đang dùng trong TH, và đối chiếu với LAB-02 (kỳ vọng `len(df)` và `isna().sum()` bằng 0).
2. **[Mục 3.4, dòng 89; Ví dụ 4, dòng 205]** Đoạn ghi "Series.quantile(q) hoặc DataFrame.quantile(q) ... khi q là số thực, kết quả là một Series các phân vị theo cột", trích [W23]. Bằng chứng: `registry.json` (W23) chỉ mô tả `DataFrame.quantile`, và theo chính tài liệu đó, Series chỉ cho ra Series theo cột khi tính trên DataFrame. `Series.quantile(0,25)` trả về một số vô hướng, và Ví dụ 4 dùng đúng kiểu này trên cột `diem` (một Series). Trích dẫn W23 không hỗ trợ khẳng định cho `Series.quantile`. Đề xuất: tách hai hàm. Với Series, ghi kết quả là số vô hướng, và nếu cần trích dẫn thì đăng ký trang `Series.quantile` qua `sources.py add` (sau khi mở trang gốc). Với DataFrame, giữ W23. Không cần đổi số liệu của Ví dụ 4.
3. **[Mục 9, TH 10–35, dòng 276; mục 3.5, dòng ~141]** Kế hoạch thực hành yêu cầu "biểu đồ tương quan theo mục 3.5", nhưng mục 3.5 chỉ có placeholder cho ma trận tương quan và heatmap, không có nội dung dạy. Sinh viên được yêu cầu làm một việc mà bài giảng chưa dạy. Bằng chứng: dòng 141 là placeholder; de-cuong dòng 60 chỉ nêu histogram và boxplot. Đề xuất một trong hai: (a) thêm đoạn dạy tương quan kèm ví dụ và nguồn đã mở trang (ví dụ `DataFrame.corr` hoặc phần biểu đồ tương quan của Seaborn/Matplotlib), hoặc (b) bỏ biểu đồ tương quan khỏi TH 10–35 và khỏi LAB-02, và ghi rõ trong đề cương. Lab chỉ cần ≥2 biểu đồ nên lựa chọn (b) vẫn đủ điều kiện.

## Góp ý nên sửa (non-blocking)
1. **[Ví dụ 3, bước 2, dòng 196]** "khieu_nai_moi_thang không xác định" với `so_thang = 0`. Dòng này có `so_khieu_nai = 1`, nên pandas trả về `inf` chứ không phải NaN (chỉ `0/0` mới cho NaN). Đề xuất: nêu cụ thể "1/0 cho `inf` trong pandas, 0/0 cho NaN" và để trích dẫn nguồn cho hành vi này (placeholder hiện có ở dòng 197 nên giữ nguyên nếu chưa đăng ký nguồn).
2. **[Mục 3.3 dòng 70–76; mục 9 TH dòng 277]** `isna().sum()` được dùng trong thân bài và trong kế hoạch TH không có placeholder, trong khi Ví dụ 1 (dòng 165) đánh dấu cùng cú pháp là chưa có nguồn. Đề xuất: đồng nhất cách xử lý, hoặc đánh dấu ở cả hai chỗ, hoặc bổ sung nguồn.
3. **[Đầu bài, dòng 6; de-cuong dòng 55]** "quy ước 1 giờ = 1 tiết 50 phút" đọc dễ hiểu nhầm. Cách diễn đạt thông thường là "1 tiết = 50 phút". Đề cương ghi đây là giả định chờ xác nhận (mục xác nhận số 1). Đề xuất: giữ đồng bộ với đề cương và đổi câu chữ khi giảng viên xác nhận.
4. **[Mục 9 LT, dòng 266–268]** Khung 62–72 phút phải dạy IQR và z-score và làm Ví dụ 4. Khung 82–90 phút phải dạy FE và Ví dụ 3. Mức tải này sát giới hạn. Đề xuất: bớt một ví dụ tính tay hoặc chuyển Ví dụ 3 sang TH.
5. **[Registry, W19 và W20]** Ghi chú ghi "đã mở trang gốc 2026-12-15" nhưng `accessed` là 2026-12-16. Bài giảng dùng 2026-12-16 (dòng 14, 246). Đề xuất: đồng bộ ghi chú trong registry (việc này do người quản lý nguồn thực hiện, không do maker).
6. **[Mục 3.4, dòng 89]** Hệ số 1,5 của quy tắc IQR và tham số ddof của `std()` của pandas vẫn là placeholder. Chấp nhận tạm thời, nhưng nên đăng ký nguồn trước khi dùng lại trong tuần 3.
7. **[Mục 7 câu 5, dòng 237]** Động từ "chọn ... nêu hai lý do" thường thuộc Bloom 3–4. Nhãn Bloom 3 chấp nhận được, nhưng nên đối chiếu lại với cách gắn Bloom ở câu 2 và câu 7.
8. **Điểm mạnh cần giữ:** mục 3.1 đã có `read_csv`/`to_csv` với nguồn W21 đúng nội dung; mục 3.4–3.6 đã có nguồn cho z-score, `quantile`, `plot`, `isna`; các ví dụ 1, 2, 4 và câu 7 đã tính đúng; câu 7 chuyển sang tuần 3 đúng quyết định của giảng viên.

## Kiểm tra từng ý của lần 2
- Blocking 1 (đọc/ghi CSV): đã xử lý (mục 3.1, dòng 33–41). Phát sinh blocking 1 mới về số dòng.
- Blocking 2 (IQR và z-score): đã xử lý một phần, công thức z-score có nguồn W24, IQR có W23 nhưng còn lỗi nêu tại blocking 2 mới.
- Blocking 3 (EDA): histogram và boxplot đã có nguồn W22 và code. Tương quan vẫn là placeholder, và kế hoạch TH vẫn yêu cầu. Xem blocking 3.
- Blocking 4 (cột đặc trưng): đã xử lý một phần, phép chia/nhân giữa hai cột vẫn là placeholder (dòng 155). Chấp nhận được vì đã ghi rõ.
- Đã xử lý trong lần 2: câu 7 chuyển sang tuần 3; nhãn Bloom câu 2 đã sửa.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Lớp dùng `student-mat.csv` (môn Toán) hay `student-por.csv`? Số dòng kỳ vọng là bao nhiêu? Giảng viên xác nhận để tác giả sửa blocking 1 và đồng bộ với LAB-02.
2. Biểu đồ tương quan: giữ và đưa vào bài giảng (cần đăng ký nguồn mới), hay bỏ khỏi TH tuần 2 (blocking 3, phương án b)?
3. Hệ số 1,5 của IQR và tham số ddof: chấp nhận placeholder tạm thời, hay cho phép đăng ký thêm nguồn ngay trong lượt sửa này?
4. Giảng viên có xác nhận cách viết "1 giờ = 1 tiết 50 phút" (góp ý 3) không?
