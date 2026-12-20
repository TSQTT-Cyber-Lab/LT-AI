# Đáp án và hướng dẫn chấm — A2 Giữa kỳ (AI401), Mã đề A và Mã đề B

> Tài liệu dành cho giảng viên, **không phát cho sinh viên**. Mọi con số dưới đây lấy từ lần chạy lời giải tham chiếu
> `giang-vien/loi-giai/A2_loi_giai_{A,B}.ipynb` bằng `giang-vien/chay_notebook.py` trên máy biên soạn ngày 2026-12-20
> (Python 3.13.18, numpy 2.5.3, pandas 3.0.5, scikit-learn 1.10.0); đầu ra nguyên văn ở `giang-vien/loi-giai/ket-qua-loi-giai-{A,B}.txt`.
> Khoảng chấp nhận cho Phần 2 lấy từ `giang-vien/bien_the.py` (đầu ra ở `ket-qua-bien-the.txt`). Dữ liệu là **giả lập**.
> Điểm từng ý ghi trong ngoặc; mức Giỏi/Khá/Đạt/Chưa đạt cho phần mở xem `rubric.md`.

## 0. Quy ước chấm chung
- Chấm trên notebook nộp sau khi giảng viên chạy lại từ đầu (`python giang-vien/chay_notebook.py <bài nộp> phat-cho-sinh-vien/ma-de-X --cho-phep-loi`, tương đương *Restart & Run All*). Ô lỗi khi chạy lại: ý phụ thuộc ô đó chỉ được tối đa mức Đạt (`rubric.md` mục 1).
- Số thập phân: chấp nhận dấu chấm hoặc phẩy, sai khác do làm tròn ở chữ số thứ 3 không trừ điểm.
- Lỗi dây chuyền: sai ở bước trước (ví dụ C4) mà các bước sau làm đúng trên kết quả sai của mình thì không trừ lại ở bước sau; số liệu sẽ nằm ngoài khoảng chấp nhận, giảng viên đối chiếu bảng "lựa chọn sai" ở mục 2.5.
- Phần 1 chấm theo ý, không bắt buộc đúng câu chữ; cần dẫn số liệu đúng của mã đề mình.

---

## 1. Phần 1 — Chẩn đoán overfitting/underfitting (3,0 điểm · CLO1 · Bloom 2)

Căn cứ: điểm train và điểm kiểm định đều thấp → underfitting; điểm train cao, điểm kiểm định thấp → overfitting [W64, mục 3.5]; cân bằng độ phức tạp mô hình, điều chuẩn [S01, Module 1.3]. Bảng chỉ số được tính từ ma trận nhầm lẫn giả lập trong `giang-vien/noi_dung.py`, Precision = TP/(TP+FP), Recall = TP/(TP+FN) [W26, mục 3.4.4.9].

### Số liệu then chốt

Dòng M0 của bảng trong đề có P = TP/(TP+FP) = 0/0 (M0 không dự đoán mẫu nào là lớp 1); đề ghi 0,000 theo quy ước `zero_division=0` của scikit-learn và đã chú thích ngay dưới bảng. Sinh viên ghi P của M0 là "không xác định" hoặc "0/0" cũng đúng; không trừ điểm ở C2.

| Mã đề | Mô hình | F1 train | F1 test | Δ F1 (train − test) | Acc test | R test | Kết luận đúng |
|---|---|---|---|---|---|---|---|
| A | M1 LogReg `alpha = 1000` | 0,174 | 0,130 | 0,044 | 0,800 | 0,075 | underfitting |
| A | M2 Cây không giới hạn độ sâu | 1,000 | 0,557 | 0,443 | 0,825 | 0,550 | overfitting |
| A | M3 Cây `max_depth = 4` | 0,766 | 0,727 | 0,039 | 0,895 | 0,700 | phù hợp |
| B | M1 Cây không giới hạn, `min_samples_leaf = 1` | 0,992 | 0,551 | 0,441 | 0,824 | 0,540 | overfitting |
| B | M2 LogReg `alpha = 2000` | 0,158 | 0,140 | 0,018 | 0,804 | 0,080 | underfitting |
| B | M3 Cây `max_depth = 5` | 0,776 | 0,735 | 0,041 | 0,896 | 0,720 | phù hợp |

Hai mã đề đảo vị trí mô hình underfitting và overfitting (A: M1 underfit, M2 overfit; B: M1 overfit, M2 underfit) để giảm nhìn bài.

**C1** (1,0đ)
- Mô hình underfitting, kết luận đúng và dẫn ≥ 2 số (F1 train, F1 test đều thấp; hoặc Recall train thấp) (0,3đ).
- Mô hình overfitting, kết luận đúng và dẫn ≥ 2 số (F1/Acc train ≈ 1, F1 test thấp hơn nhiều, Δ ≈ 0,44) (0,3đ).
- Mô hình phù hợp, kết luận đúng và dẫn ≥ 2 số (Δ nhỏ ≈ 0,04 và F1 test cao nhất) (0,3đ).
- Lập luận dựa trên **cả mức điểm lẫn chênh lệch** (không chỉ một tiêu chí): chỉ ra mô hình underfitting và mô hình phù hợp có Δ gần như nhau (A: 0,044 so với 0,039; B: 0,018 so với 0,041), khác nhau ở mức F1 (0,1đ).
- Chấp nhận: dùng Accuracy để kết luận overfitting cho mô hình cây không giới hạn (Acc train 1,000/0,997 so với test 0,825/0,824) vẫn đúng. Kết luận mô hình underfitting là "phù hợp" chỉ vì Δ Accuracy nhỏ (0,010/0,004): 0 điểm ý đó (đây là phương án nhiễu chủ đích của bảng).

**C2** (1,0đ)
- (a) (0,6đ) Ba ý, mỗi ý 0,2đ: lớp 0 chiếm 80% nên M0 luôn đoán 0 đã đạt Accuracy 0,800 mà Recall = 0; mô hình underfitting có Accuracy test (A: 0,800; B: 0,804) chỉ ngang M0 nhưng Recall test 0,075/0,080 và F1 test 0,130/0,140, tức bỏ sót khoảng 92% mẫu lớp 1; vì vậy Accuracy cao đến từ lớp đa số, không phản ánh khả năng phát hiện lớp 1 [W26, mục 3.4.4.2 và 3.4.4.9].
- (b) (0,4đ) Chọn **F1 (kèm Recall) của lớp 1** (0,2đ); lý do: dữ liệu lệch lớp và mục tiêu là phát hiện lớp 1, Accuracy bị lớp đa số chi phối (0,2đ). Chấp nhận Recall làm chỉ số chính nếu nêu kèm Precision hoặc lý do chi phí bỏ sót; chấp nhận "Precision và Recall" nếu giải thích.

**C3** (1,0đ) — mỗi mô hình 0,5đ (nguyên nhân gắn với cấu hình 0,25đ + biện pháp cụ thể 0,25đ).
- Mô hình underfitting (LogReg `alpha` 1000/2000): hệ số điều chuẩn `alpha` rất lớn (mặc định là 1,0; scikit-learn 1.10 dùng `alpha` tương đương `C = 1/alpha`, giá trị `C` nhỏ là điều chuẩn mạnh) [W164] → trọng số bị ép gần 0, mô hình quá đơn giản; biện pháp: giảm `alpha` (tăng `C`) chọn bằng cross-validation, hoặc thêm đặc trưng có thông tin [S01, Module 1.3]. Ghi "tăng `C`" cũng đúng.
- Mô hình overfitting (cây không giới hạn độ sâu): cây quá phức tạp, ghi nhớ cả nhiễu của tập train; biện pháp: giới hạn `max_depth`, tăng `min_samples_leaf` hoặc tỉa cây, chọn giá trị bằng cross-validation [W29, mục 1.10 và 1.10.5]. Chấp nhận "thêm dữ liệu train".
- Không cho điểm biện pháp chung chung không gắn cấu hình ("dùng mô hình tốt hơn", "chỉnh tham số"). Biện pháp "chọn cấu hình theo điểm test" là sai quy trình: trừ 0,1đ nếu có [W64, mục 3.5.1].

---

## 2. Phần 2 — Pipeline ML có cross-validation (4,0 điểm · CLO2 · Bloom 3)

Mã tham chiếu: các ô C4–C7 trong `giang-vien/loi-giai/A2_loi_giai_{A,B}.ipynb`. Căn cứ: làm sạch giá trị khuyết bằng `fillna` [W20, mục "Filling by value"][S01, Module 1.2]; tiền xử lý phải học trên tập train và áp dụng cho dữ liệu giữ lại, nên đặt trong `Pipeline` [W27, mục 3.1.1]; `StandardScaler` dùng $\mu$, $\sigma$ học khi `fit` [W24]; k-fold CV, báo cáo trung bình và độ lệch chuẩn [W27, mục 3.1]; quy trình so sánh ít nhất 2 thuật toán bằng cross-validation và chọn đúng chỉ số theo [S01, Chương 1, Bài thực hành].

### 2.1 C4 — Làm sạch (1,0đ)

| Ý | Kết quả đúng — Mã đề A | Kết quả đúng — Mã đề B | Điểm |
|---|---|---|---|
| (a) Số giá trị khuyết | `khoang_cach_km` 72, `thoi_gian_giao_ngay` 60, `danh_gia_shop` 48, các cột khác 0 | `do_rung_mm_s` 72, `tuoi_may_thang` 60, `nhiet_do_tb_c` 48, các cột khác 0 | 0,2 |
| (b) Giá trị không hợp lệ → NaN | `gia_tri_don_k` 14 ô (giá trị 99999), `so_san_pham` 18 ô (giá trị 0) | `gio_chay_tb_ngay` 16 ô (giá trị 30), `nhiet_do_tb_c` 15 ô (giá trị −999) | 0,3 |
| (c) Chia train/test | `(960, 8)`, `(240, 8)`; tỉ lệ nhãn 1: 0,2344 và 0,2333 | `(960, 8)`, `(240, 8)`; tỉ lệ nhãn 1: 0,2396 và 0,2375 | 0,2 |
| (d) Trung vị train dùng để điền | `gia_tri_don_k` 340,0; `so_san_pham` 5,0; `khoang_cach_km` 30,0; `thoi_gian_giao_ngay` 3,0; `danh_gia_shop` 4,3 | `tuoi_may_thang` 62,0; `gio_chay_tb_ngay` 13,7; `nhiet_do_tb_c` 58,0; `do_rung_mm_s` 3,0 | 0,3 |

- (c): số cột 8 khi `X` còn cột chuỗi; nếu sinh viên đã tạo đặc trưng trước khi chia (C5 làm sớm, hợp lệ vì đặc trưng tính theo từng dòng) thì số cột khác, không trừ.
- (d): điểm chỉ đạt đủ khi trung vị **tính trên `X_train`** rồi áp cho cả hai tập (không rò rỉ) [W27, mục 3.1.1]. Điền trung vị trên toàn bộ dữ liệu trước khi chia: tối đa 0,1đ cho ý (d). Lưu ý: với bộ dữ liệu này, cách sai đó cho **cùng** số liệu CV và test với lời giải (mục 2.5, S1) nên phải đọc mã, không chấm theo số. Dùng `SimpleImputer(strategy="median")` đặt trong `Pipeline` cũng được đủ điểm (học trên từng fold, chặt chẽ hơn).
- (b): đổi không hợp lệ thành NaN rồi điền ở (d) là đúng yêu cầu; xoá các dòng không hợp lệ: tối đa 0,15đ (đề yêu cầu đổi thành NaN).

### 2.2 C5 — Tạo đặc trưng (0,75đ)
- Hai đặc trưng đúng định nghĩa, áp cho **cả** `X_train` và `X_test`, không chia cho 0 (0,4đ). Lời giải dùng `tu / (mau + 1)`; cách "mẫu bằng 0 thì tỉ lệ bằng 0" cũng đúng (số liệu khác, xem mục 2.5 V1).
- **Ý "không chia cho 0" chấm bằng đọc mã, giống nhau ở cả hai mã đề.** Mẫu số không được bảo vệ (chia trực tiếp `tu / mau`, không `+1`, không `np.where`/`replace` cho mẫu số 0): tối đa 0,2đ cho ý 0,4đ ở trên, **kể cả khi** số liệu in ra không có `inf`/`NaN`. Hai tệp dữ liệu có cùng tình huống: mã A có 9 dòng `so_lan_mua_truoc = 0` (khách mới, `so_don_hoan_truoc = 0`; 5 dòng rơi vào train, 4 vào test) nên chia trực tiếp cho 9 giá trị `NaN` (0/0); mã B có 9 máy `so_lan_bao_tri_12t = 0` (3 dòng `inf`, 6 dòng `NaN`). Ở cả hai mã, `LogisticRegression` ở C6 báo `ValueError` (X chứa `NaN`/`inf`, đã chạy thử); phần lỗi phát sinh ở C6–C7 xử lý theo mục 0 (lỗi dây chuyền và ô lỗi khi chạy lại), không trừ hai lần cho cùng một lỗi.
  - A: `ty_le_hoan_truoc = so_don_hoan_truoc / (so_lan_mua_truoc + 1)`, `la_cod = (phuong_thuc_tt == "COD").astype(int)`.
  - B: `su_co_moi_bao_tri = so_su_co_12t / (so_lan_bao_tri_12t + 1)`, `la_may_phat = (nguon_dien == "may_phat").astype(int)`.
- Bỏ cột chuỗi, mọi cột còn lại là số, `X_train.shape` = `(960, 9)` (A) hoặc `(960, 8)` (B, bỏ cả `nguon_dien`, `khu_vuc`) (0,15đ). Chấp nhận mã hoá thêm cột phân loại bằng `pd.get_dummies` (số cột khác).
- Một câu lý do nghiệp vụ cho mỗi đặc trưng (0,2đ). Ý đúng (A): khách có lịch sử hoàn trả nhiều so với số lần mua dễ hoàn đơn tiếp; khách trả tiền khi nhận (COD) chưa mất tiền nên dễ từ chối nhận hơn. (B): máy hay sự cố so với số lần bảo trì có tình trạng xấu hơn; máy chạy máy phát chịu nguồn điện kém ổn định hơn. Đặc trưng tạo mới cải thiện chất lượng học của mô hình theo [S01, Module 1.2]; số liệu kiểm chứng: bỏ hai đặc trưng thì F1 CV của Logistic Regression giảm từ 0,5951 xuống 0,5201 (A) và từ 0,5792 xuống 0,5059 (B) (mục 2.5, S3) — giảng viên có thể dùng khi nhận xét, không bắt sinh viên tính.

### 2.3 C6 — Cross-validation hai thuật toán (1,25đ)

Kết quả tham chiếu (trung bình ± độ lệch chuẩn của 5 fold; độ lệch chuẩn là `.std()` của mảng numpy do `cross_validate` trả về, tức `np.std` ddof = 0, mẫu số $k$, như đề C6 đã ghi):

| Mã đề | Mô hình | accuracy | precision | recall | **f1** |
|---|---|---|---|---|---|
| A | LogReg (Pipeline) | 0,8385 ± 0,0144 | 0,7240 ± 0,0539 | 0,5067 ± 0,0382 | **0,5951 ± 0,0366** |
| A | Cây `max_depth=4` | 0,8115 ± 0,0101 | 0,6509 ± 0,0519 | 0,4400 ± 0,0514 | **0,5211 ± 0,0262** |
| B | LogReg (Pipeline) | 0,8292 ± 0,0190 | 0,7084 ± 0,0617 | 0,4913 ± 0,0468 | **0,5792 ± 0,0471** |
| B | Cây `max_depth=4` | 0,7896 ± 0,0237 | 0,6238 ± 0,1200 | 0,3783 ± 0,0295 | **0,4636 ± 0,0164** |

- **ddof:** sinh viên đổi sang `pd.Series(...).std()` (ddof = 1, mẫu số $k-1$) vẫn được đủ điểm; mọi sd khi đó lớn hơn $\sqrt{5/4} \approx 1{,}118$ lần. Giá trị F1 tương ứng với ddof = 1: A — LogReg 0,0410, cây 0,0293; B — LogReg 0,0527, cây 0,0183. Kết luận C7(b) không đổi với cả hai cách tính (mục 2.5, nhận xét).
- `StandardScaler` nằm **trong** `Pipeline` với Logistic Regression (0,35đ) [W27, mục 3.1.1][W24]. Chuẩn hoá cả `X_train` trước khi gọi CV: tối đa 0,15đ cho ý này (rò rỉ giữa các fold).
- CV đúng: `StratifiedKFold(5, shuffle=True, random_state=SEED)`, chạy **chỉ trên `X_train`, `y_train`** (0,4đ). Chạy CV trên toàn bộ `X`, `y` (lẫn tập test): tối đa 0,1đ. Dùng `cross_val_score` lặp 4 lần thay `cross_validate`: đủ điểm.
- In đủ 4 chỉ số, trung bình ± sd, cả hai mô hình (0,5đ; thiếu mỗi chỉ số −0,1đ, thiếu sd −0,2đ).
- **Khoảng chấp nhận F1 CV** (các lựa chọn hợp lệ V0–V4 ở mục 2.5): A — LogReg [0,5918; 0,5990], cây [0,4886; 0,5211]; B — LogReg [0,5652; 0,5792], cây [0,4072; 0,4636]. Ngoài khoảng: tìm nguyên nhân ở C4–C5 (lỗi dây chuyền, không trừ lại ở C6 nếu mã C6 đúng).

### 2.4 C7 — Chọn chỉ số, chọn mô hình, đánh giá trên test (1,0đ)
- (a) (0,35đ) Chỉ số chính **F1 của lớp 1**, lý do dựa trên dữ kiện của đề: lớp 1 khoảng 23% (A) / 24% (B) (Accuracy bị lớp 0 chi phối) và chi phí bỏ sót lớp 1 lớn hơn chi phí báo nhầm (nên quan tâm Recall), nhưng vẫn cần Precision → F1 [W26, mục 3.4.4.9][S01, Chương 1, Bài thực hành]. Chọn Recall có lý do chi phí: tối đa 0,25đ; chọn Accuracy: 0đ ý (a).
- (b) (0,25đ) Áp quy tắc: chọn **Logistic Regression**; A: chênh lệch F1 0,5951 − 0,5211 = 0,0739 > sd 0,0366; B: 0,5792 − 0,4636 = 0,1156 > sd 0,0471 → đủ căn cứ. Kết luận này đúng với mọi lựa chọn hợp lệ ở mục 2.5 (xem nhận xét dưới bảng biến thể).
- (c) (0,25đ) Huấn luyện lại trên **toàn bộ** `X_train`, dự đoán `X_test` **một lần**: A — ma trận nhầm lẫn `[[171, 13], [25, 31]]`, accuracy 0,8417, precision 0,7045, recall 0,5536, **F1 0,6200**; B — `[[176, 7], [24, 33]]`, accuracy 0,8708, precision 0,8250, recall 0,5789, **F1 0,6804**. Khoảng chấp nhận F1 test LogReg (V0–V4): A 0,6200 (mọi biến thể hợp lệ cho cùng giá trị); B [0,6526; 0,6931]. Dùng tập test để chọn mô hình hoặc chỉnh tham số: 0đ ý (c) [W64, mục 3.5.1].
- (d) (0,15đ) Câu so sánh test với CV. A: F1 test 0,6200 gần F1 CV 0,5951 (lệch 0,025 < sd 0,037). B: F1 test 0,6804 cao hơn F1 CV khoảng 0,10 (hơn 2 sd), giải thích hợp lý: tập test nhỏ (240 mẫu, 57 mẫu lớp 1) nên dao động; không kết luận "mô hình tốt hơn dự kiến" để chỉnh tiếp. Ý chính cần có: tập test chỉ dùng để báo cáo [W64, mục 3.5.1][W27, mục 3.1].

### 2.5 Bảng biến thể (từ `giang-vien/bien_the.py`)
Định dạng: accuracy CV · F1 CV ± sd · F1 test.

| Biến thể | Hợp lệ? | A — LogReg | A — Cây d4 | B — LogReg | B — Cây d4 |
|---|---|---|---|---|---|
| V0 lời giải tham chiếu | có | 0,8385 · 0,5951 ± 0,0366 · 0,6200 | 0,8115 · 0,5211 ± 0,0262 · 0,4773 | 0,8292 · 0,5792 ± 0,0471 · 0,6804 | 0,7896 · 0,4636 ± 0,0164 · 0,5106 |
| V1 tỉ lệ "mẫu 0 → 0" | có | 0,8365 · 0,5918 ± 0,0362 · 0,6200 | 0,8031 · 0,4886 ± 0,0804 · 0,5208 | 0,8240 · 0,5652 ± 0,0349 · 0,6526 | 0,7729 · 0,4072 ± 0,0226 · 0,4494 |
| V2 `SimpleImputer` trong Pipeline | có | như V0 | như V0 | như V0 | như V0 |
| V3 `get_dummies` cột phân loại | có | 0,8396 · 0,5990 ± 0,0322 · 0,6200 | 0,8063 · 0,4996 ± 0,0490 · 0,5055 | 0,8208 · 0,5702 ± 0,0423 · 0,6931 | 0,7896 · 0,4585 ± 0,0275 · 0,5106 |
| V4 cây đặt trong Pipeline có scaler | có | như V0 | như V0 | như V0 | 0,7885 · 0,4626 ± 0,0175 · 0,5106 |
| S1 điền trung vị trước khi chia | **sai** (rò rỉ) | như V0 | như V0 | như V0 | như V0 |
| S2 không đổi giá trị không hợp lệ | **sai** | 0,8375 · 0,5956 ± 0,0377 · 0,6275 | như V0 | 0,8177 · 0,5419 ± 0,0321 · 0,5745 | 0,7875 · 0,4606 ± 0,0103 · 0,4946 |
| S3 không tạo 2 đặc trưng | **thiếu** | 0,8229 · 0,5201 ± 0,0495 · 0,5474 | 0,8042 · 0,4945 ± 0,0917 · 0,6038 | 0,8156 · 0,5059 ± 0,0275 · 0,6000 | 0,7677 · 0,4078 ± 0,0667 · 0,4235 |

Nhận xét cho người chấm: S1 cho đúng số liệu của V0 (trung vị toàn bộ trùng trung vị train ở các cột này), nên lỗi rò rỉ chỉ phát hiện được khi đọc mã. Chênh lệch F1 CV giữa hai mô hình nhỏ nhất trong các biến thể hợp lệ là 0,0739 (A-V0, V2, V4) và 0,1117 (B-V3), luôn lớn hơn sd lớn nhất của Logistic Regression (0,0366 ở A, 0,0471 ở B; nếu tính ddof = 1 là 0,0410 và 0,0527), nên kết luận chọn Logistic Regression không phụ thuộc lựa chọn hợp lệ hay cách tính sd. Ở mã A, S2 cho số liệu CV gần V0 (khác ở F1 test 0,6275) nên lỗi này cũng cần đọc mã C4(b) để phát hiện.

---

## 3. Phần 3 — Chuỗi prompt JSON và giải mã (3,0 điểm · CLO3 · Bloom 3)

### 3.1 C8 — Chuỗi 2 prompt với `mock_llm` (1,75đ)
Căn cứ: prompt 4 thành phần (mục tiêu, ngữ cảnh/vai trò, dữ liệu đầu vào, định dạng đầu ra) và prompt chaining có vòng phản hồi [S01, Chương 2, Module 2.3]; tách thành chuỗi lời gọi, kiểm tra đầu ra trung gian [W45][W53]; `json.loads` ném `JSONDecodeError` khi chuỗi không phải JSON hợp lệ [W51]; lỗi schema thiếu trường / sai kiểu [W52]; structured output không bảo đảm đúng ngữ nghĩa nên phải kiểm tra trong ứng dụng [W43]; tiêu chí "JSON hợp lệ 100%" của [S01, Chương 2, Bài thực hành].

**Kết quả đúng (giống nhau ở hai mã đề, khác nội dung):**

| # | Hợp lệ | Số lần gọi bước 2 | Tầng lỗi lần 1 | Chuyển người | Nguyên nhân lần 1 — Mã A | Nguyên nhân lần 1 — Mã B |
|---|---|---|---|---|---|---|
| 1 | có | 1 | — | không | — | — |
| 2 | có | 2 | 1 | không | JSON bọc trong khối mã Markdown (tin có "GẤP") | JSON bọc trong khối mã Markdown (phiếu có "KHẨN") |
| 3 | có | 2 | 2 | không | `so_tien` = "không rõ" (chuỗi, không phải `int`) | `muc_do` = "chưa rõ" (chuỗi, không phải `int`) |
| 4 | có | 2 | 2 | không | thiếu khoá `can_goi_lai` (yêu cầu huỷ đơn) | thiếu khoá `can_dung_may` (mất điện) |
| 5 | **không** | 3 | 3 | **có** | `so_tien` = −135000, vi phạm R2 ở cả 3 lần | `muc_do` = 0, vi phạm R2 ở cả 3 lần |

Tổng: 4/5 bản ghi hợp lệ; tổng số lần gọi `mock_llm` = 5 (bước 1) + 1 + 2 + 2 + 2 + 3 = **15**. Bảng in ra hiển thị `tang_loi_lan_1` của #1 là `NaN` (pandas đổi `None` trong cột số), không trừ điểm. Bốn đối tượng hợp lệ:
- A: `{'ma_don': 'DH0417', 'loai_yeu_cau': 'doi_hang', 'so_tien': 259000, 'can_goi_lai': False}`, `{'ma_don': 'DH0588', 'loai_yeu_cau': 'tra_hang', 'so_tien': 1250000, 'can_goi_lai': True}`, `{'ma_don': 'DH0631', 'loai_yeu_cau': 'tra_hang', 'so_tien': 0, 'can_goi_lai': False}`, `{'ma_don': 'DH0702', 'loai_yeu_cau': 'huy_don', 'so_tien': 480000, 'can_goi_lai': False}`.
- B: `{'ma_may': 'MB0213', 'loai_su_co': 'ro_ri', 'muc_do': 1, 'can_dung_may': False}`, `{'ma_may': 'MB0347', 'loai_su_co': 'qua_nhiet', 'muc_do': 3, 'can_dung_may': True}`, `{'ma_may': 'MB0452', 'loai_su_co': 'rung_bat_thuong', 'muc_do': 2, 'can_dung_may': False}`, `{'ma_may': 'MB0518', 'loai_su_co': 'mat_dien', 'muc_do': 2, 'can_dung_may': False}`.

**Hướng dẫn chấm C8** (ý chi tiết, mức ở `rubric.md`):
- Prompt (0,5đ): `prompt_trich_y` đủ 4 thành phần (0,2đ), `prompt_xuat_json` mô tả đủ 4 khoá + kiểu + "chỉ trả JSON" (0,15đ), đúng dòng đánh dấu, thẻ `<tin_nhan>`/`<phieu>`, `<ghi_chu>` chứa **đầu ra bước 1** (không phải văn bản gốc) và dòng `LOI_TRUOC:` khi thử lại (0,15đ). Nếu bước 2 nhận văn bản gốc thay vì ghi chú, `mock_llm` trả câu "Tôi cần ghi chú..." → mọi bản ghi lỗi tầng 1, chuỗi sai; tối đa 0,2đ phần prompt.
- `kiem_tra` ba tầng (0,5đ): tầng 1 bằng `json.loads`/`JSONDecodeError` (0,15đ); tầng 2 kiểm thiếu/thừa khoá, kiểu (lưu ý `bool` là lớp con của `int` trong Python, nên kiểm `so_tien`/`muc_do` cần loại `bool` — không bắt buộc), nhãn ngoài danh sách (0,2đ); tầng 3 đủ R1–R3 (0,15đ). Dùng Pydantic cho tầng 2 được đủ điểm [W52].
- Vòng phản hồi (0,4đ): bước 1 gọi đúng một lần (0,1đ); bước 2 tối đa 3 lần, đưa thông báo lỗi vào `LOI_TRUOC:` (0,2đ); hết lượt đánh dấu `chuyen_nguoi=True`, `ket_qua=None`, không trả bản ghi lỗi (0,1đ).
- Kết quả và giải thích (0,35đ): bảng đúng như trên, 15 lần gọi (0,15đ); (i) đúng tầng lỗi của 5 dữ liệu (0,1đ); (ii) #5 đúng cú pháp, đúng schema nhưng sai nghĩa nghiệp vụ, lỗi do suy luận của mô hình nên thử lại vẫn lặp lại; ghi vào hệ thống sẽ tạo bản ghi hoàn tiền/điều phối sai → chuyển người [W43] (0,1đ).
- **Hai tình huống prompt dễ gặp** (`mock_llm` đã được làm chắc ở lượt sửa 2 nên không đổi kết quả): (1) hướng dẫn cố định kiểu "nếu có dòng LOI_TRUOC: thì sửa…" đặt giữa câu — `mock_llm` chỉ coi là thử lại khi có một **dòng bắt đầu bằng** `LOI_TRUOC:` kèm nội dung; (2) nhắc lại thẻ mẫu `<tin_nhan>...</tin_nhan>`/`<phieu>...</phieu>`/`<ghi_chu>…</ghi_chu>` ở phần định dạng — các cặp thẻ chỉ chứa `...`/`…` bị bỏ qua. Đã chạy thử lời giải có thêm cả hai kiểu câu này: kết quả trùng bảng trên (4/5, 15 lần gọi) ở cả hai mã. Nếu bài nộp vẫn ra kết quả khác vì prompt luôn có dòng `LOI_TRUOC: ...` ngay từ lần 1 (trái đặc tả C8: chỉ thêm khi `loi_truoc` khác rỗng) hoặc đặt dữ liệu thật trong nhiều cặp thẻ, coi là lỗi đặc tả prompt: trừ 0,05–0,1đ ở ý prompt, không trừ dây chuyền ở ý kết quả nếu `kiem_tra` và vòng phản hồi đúng.
- Sinh viên tự gỡ khối mã Markdown trước `json.loads` (trái yêu cầu chung của Phần 3): #2 hợp lệ ở lần 1, tổng 14 lần gọi; trừ 0,1đ ở ý vòng phản hồi, phần còn lại chấm bình thường.
- **Công cụ hỗ trợ:** `python giang-vien/kiem_tra_an.py <bài nộp> A|B` chạy `kiem_tra` của sinh viên trên 10 chuỗi soạn sẵn và `chay_chuoi` trên 3 dữ liệu ẩn (không có trong đề). Lời giải tham chiếu đạt 10/10 và 3/3 (`ket-qua-kiem-tra-an-{A,B}.txt`). Mã "viết cứng" theo 5 dữ liệu của đề sẽ sai ở dữ liệu ẩn: khi đó ý vòng phản hồi và `kiem_tra` tối đa mức Đạt.

### 3.2 C9 — Hai cấu hình giải mã trên logits mẫu (1,25đ)
Căn cứ: temperature làm sắc nét hoặc làm phẳng phân phối, top-k giới hạn k token đứng đầu [S01, Chương 3, Module 3.1]; công thức $P_T \propto \exp(z_l/T)$ [W59, mục 3.3]; top-k random sampling [W60, mục 5.4]; trong `generate()` khối temperature → top-k chỉ áp khi lấy mẫu [W63][W55]. Cài đặt như bài giảng tuần 7 và LAB-07 (chia T, gán `-inf` ngoài top-k, softmax).

**(a) Bảng xác suất (lời giải tham chiếu):**

| Mã A — token | X (T = 0,5; k = 3) | Y (T = 1,5; k = 6) | | Mã B — token | X (T = 0,6; k = 3) | Y (T = 1,4; k = 6) |
|---|---|---|---|---|---|---|
| giao | 0,6819 | 0,3379 | | kiểm_tra | 0,6370 | 0,3608 |
| hoàn_tiền | 0,2054 | 0,2265 | | bảo_trì | 0,2768 | 0,2524 |
| xử_lý | 0,1127 | 0,1855 | | thay_thế | 0,0862 | 0,1531 |
| kiểm_tra | 0 | 0,1163 | | dừng | 0 | 0,1151 |
| đổi | 0 | 0,0780 | | vệ_sinh | 0 | 0,0698 |
| huỷ | 0 | 0,0559 | | theo_dõi | 0 | 0,0488 |
| gửi_lại | 0 | 0 | | sửa | 0 | 0 |
| `<eos>` | 0 | 0 | | `<eos>` | 0 | 0 |

**(b) Lấy mẫu 1000 lần, `rng = np.random.default_rng(2026)` mới cho mỗi cấu hình:** A — X: 3 token khác nhau, `giao` 659/1000; Y: 6 token, `giao` 301/1000. B — X: 3 token, `kiểm_tra` 613/1000; Y: 6 token, `kiểm_tra` 326/1000. Đúng lệnh của đề thì số đếm khớp tuyệt đối (cùng numpy 2.5.3). Nếu sinh viên gọi khác (dùng chung một `rng`, hoặc `rng.choice` với tham số khác), chấp nhận số token khác nhau đúng (3 và 6) và tần suất token đầu trong khoảng $1000p \pm 3\sqrt{1000p(1-p)}$: A-X [638; 726], A-Y [293; 383], B-X [591; 683], B-Y [315; 406].

**(c)** Greedy chọn `giao` (A) / `kiểm_tra` (B) ở cả hai cấu hình; chia cho $T > 0$ không đổi thứ tự logit và top-k luôn giữ token lớn nhất, nên token Greedy không đổi; temperature, top-k chỉ có tác dụng khi lấy mẫu [W59, mục 3.3][W55].

**(d)** X: xác suất token đầu 0,68/0,64, chỉ 3 token khả dĩ → đầu ra ổn định; Y: token đầu 0,34/0,36, 6 token khả dĩ → đa dạng hơn, dễ chọn từ kém phù hợp. Tình huống câu trả lời tự động cho khách (A) / báo cáo bảo trì (B) cần nhất quán, chính xác → chọn **X**. Chấp nhận chọn Y nếu lập luận theo mục tiêu "đa dạng cách diễn đạt" và vẫn nêu đúng đánh đổi.

Điểm C9: (a) hàm đúng thứ tự T → top-k → softmax và bảng đúng (0,5đ; top-k làm trước chia T cho cùng kết quả, không trừ; quên softmax lại sau top-k: tối đa 0,2đ); (b) lấy mẫu đúng và số liệu trong khoảng (0,25đ); (c) Greedy và giải thích (0,1đ); (d) mô tả khác biệt bằng số liệu và lựa chọn có lý do (0,4đ).

---

## 4. Kiểm chứng đáp án
```bash
python giang-vien/sinh_du_lieu.py       # sinh lại CSV, so mã băm trong spec.json
python giang-vien/tao_notebook.py       # sinh notebook khung, notebook lời giải, de-bai.md
python giang-vien/chay_notebook.py giang-vien/loi-giai/A2_loi_giai_A.ipynb phat-cho-sinh-vien/ma-de-A
python giang-vien/chay_notebook.py giang-vien/loi-giai/A2_loi_giai_B.ipynb phat-cho-sinh-vien/ma-de-B
python giang-vien/bien_the.py
python giang-vien/kiem_tra_an.py giang-vien/loi-giai/A2_loi_giai_A.ipynb A
```
(chạy từ thư mục `curriculum/03-assessments/A2/`). Lần chạy ngày 2026-12-20 (lượt sửa 2, sau khi thêm 9 dòng mẫu số 0 vào dữ liệu mã A và làm chắc `mock_llm`): hai notebook lời giải 0 ô lỗi; đầu ra mã B không đổi; mã băm CSV trùng sau hai lần sinh liên tiếp; `kiem_tra_an.py` 10/10 và 3/3 ở cả hai mã.
