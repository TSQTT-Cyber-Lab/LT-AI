# Bài thực hành tuần 3 — Machine Learning với scikit-learn và đánh giá mô hình

Mã bài: LAB-03 · Học phần AI401 · Buổi thực hành tuần 3 (bài giảng: `curriculum/01-lectures/tuan-03.md`)
Cải biên một phần từ [S01, Chương 1, Bài thực hành]: giữ khung so sánh Logistic Regression và Decision Tree bằng cross-validation, và phân tích lỗi; đổi sang bộ dữ liệu UCI Student Performance [W25] và thêm các hàm tự viết để đo kỹ năng.

> **Quyết định thay giảng viên (19/12/2026).** Giảng viên giao người biên soạn "tự quyết theo logic" các câu hỏi còn mở của bài này. Các quyết định dưới đây do **người biên soạn đặt theo uỷ quyền của giảng viên**; giảng viên có thể đảo bất kỳ mục nào:
> 1. `NGUONG = 10` trên thang 0–20 của cột `G3` (mức đạt theo thang điểm của bộ dữ liệu), là quy ước của bài, không phải quy chế đào tạo.
> 2. Không đưa `G1`, `G2` vào `X` (tránh rò rỉ nhãn, xem bước 2).
> 3. Nhiệm vụ 3 là tuỳ chọn, **không cộng điểm**.
> 4. CLO1 được đo qua 5 test `diagnose_fit` trong tiêu chí A (không tách điểm riêng) và câu báo cáo 1–2.
> 5. `lab03.py` được phát cùng notebook; ô đầu của notebook nạp `lab03.py` có điều kiện, thiếu tệp thì in hướng dẫn thay vì báo lỗi.
> 6. Phiên bản thư viện ghi theo máy biên soạn (mục 2); giảng viên xác nhận.
> 7. `diagnose_fit` và `tinh_trang` dùng **F1** (dữ liệu lệch lớp).
> 8. CLO của bước 5 theo bảng thực hành ở mục 9 của `tuan-03.md` (CLO2).

## 1. Mục tiêu
- Phân biệt tập train và test trong quy trình ML end-to-end; nhận diện overfitting và underfitting qua chênh lệch điểm train và test; nêu hướng khắc phục gồm regularization — *(CLO1 · Bloom 2)* [S01, Module 1.3]
- Tính Accuracy, Precision, Recall và F1 từ ma trận nhầm lẫn bằng hàm tự viết, rồi đối chiếu với `sklearn.metrics` — *(CLO2 · Bloom 3)* [W26]
- Xây `Pipeline` có `StandardScaler`, đánh giá bằng 5-fold cross-validation chỉ trên tập train để tránh rò rỉ dữ liệu — *(CLO2 · Bloom 3)* [W24][W27]
- Áp dụng CV F1 để so sánh Logistic Regression và Decision Tree, chọn mô hình theo quy tắc đã cho, rồi áp dụng `error_indices` để mô tả các mẫu bị dự đoán sai — *(CLO2 · Bloom 3)* [S01, Module 1.3][W29]

**Cách đo mục tiêu:**
- CLO1 (Bloom 2) được đo bằng 5 test `diagnose_fit` (thuộc tiêu chí A, không tách điểm riêng) và câu báo cáo 1–2. Ánh xạ này dựa trên mô tả CLO1 trong `clo.json` ("nhận diện overfitting/underfitting"); cách đo do người biên soạn chốt theo uỷ quyền của giảng viên (quyết định 4 ở đầu bài).
- CLO2 (Bloom 3) được đo bằng 18 test còn lại (`confusion_counts`, `binary_metrics`, `make_model`, `compare_models_cv`, `choose_model`, `error_indices`), bước 1–8 của notebook và câu báo cáo 3–5. Bước 5 (huấn luyện, in F1 train/test) gắn CLO2 theo bảng thực hành ở mục 9 của `tuan-03.md`; phần diễn giải overfitting của bước này được chấm qua câu báo cáo 1 (CLO1).
- Ngoài phạm vi bài đo: phân biệt học có giám sát và không giám sát, vai trò của tập dev. Hai nội dung này được đo ở bài giảng và quiz.

## 2. Yêu cầu chuẩn bị
- Kiến thức: Tuần 3 (`curriculum/01-lectures/tuan-03.md`, mục 3.3–3.6 và Ví dụ 1–3). Tuần 2 về `DataFrame`, `read_csv`, xử lý giá trị khuyết và chuẩn hoá z-score (`curriculum/01-lectures/tuan-02.md`) [W19][W20].
- Môi trường: Python 3 có `numpy`, `pandas`, `scikit-learn`, `pytest`. Có thể làm trên Google Colab [W17] hoặc Jupyter cục bộ. Chỉ cần CPU.
- Phiên bản thư viện: bài được biên soạn và kiểm thử trên Python 3.13, scikit-learn 1.10.0, pandas 3.0.5, numpy 2.5.3, pytest 9.1.1 (máy biên soạn, 19/12/2026). *[Giảng viên xác nhận phiên bản dùng cho học phần, theo đề cương mục 6.]*
- Tệp được phát (đặt cùng thư mục với notebook; trên Colab thì tải lên mục Files của phiên):
  - `student-mat.csv`, lấy từ `student.zip` của UCI [W25], phân tách bằng dấu `;`. Cần cho cả bản lớp và bản hoàn chỉnh.
  - `lab03.py` (bản khung trong `starter/`), phát cùng notebook. Bản lớp **không** cần tệp này; bản hoàn chỉnh cần. Nếu thiếu, ô đầu của notebook chỉ in hướng dẫn tải tệp, các bước [Lớp] vẫn chạy.
  - Bộ test tự động không cần `student-mat.csv`: test tự sinh dữ liệu tổng hợp với `random_state` cố định.
- Nền tảng khái niệm: học có giám sát, train/test, overfitting, regularization [S01, Module 1.3]; ma trận nhầm lẫn và các chỉ số [W26, mục 3.4.4]; cross-validation và Pipeline [W27, mục 3.1 và 3.1.1]; StandardScaler [W24]; Decision Tree [W29, mục 1.10].

## 3. Đề bài
Bài gồm hai phần:
- **Phần code**: hoàn thiện `starter/lab03.py` gồm 7 hàm bắt buộc (nhiệm vụ 1 và 2) và 1 hàm tuỳ chọn (nhiệm vụ 3). Giữ nguyên tên và chữ ký hàm.
- **Phần notebook**: `starter/LAB03-khung.ipynb` có 8 bước. Mỗi bước được nhãn **[Lớp]** (làm trong buổi thực hành, dùng `sklearn` trực tiếp) hoặc **[Về nhà]** (dùng các hàm của `lab03.py`).

### Nhiệm vụ 1 (cơ bản) — `confusion_counts`, `binary_metrics`, `diagnose_fit` — 6,0 điểm (tiêu chí A, chung với nhiệm vụ 2)
*Thuộc tiêu chí A (6,0 điểm), 12 test trong `tests/test_lab03.py`. CLO2 · Bloom 3; riêng `diagnose_fit` là CLO1 · Bloom 2 (xem mục 1).*
- `confusion_counts(y_true, y_pred)`: trả về tuple `(TN, FP, FN, TP)` của bài toán nhị phân 0/1. Ném `ValueError` nếu hai dãy khác độ dài hoặc có nhãn ngoài {0, 1}. Hàng là nhãn thật, cột là nhãn dự đoán [W26, mục 3.4.4.6].
- `binary_metrics(y_true, y_pred)`: trả về `dict` với khoá `accuracy`, `precision`, `recall`, `f1`. Công thức theo [W26, mục 3.4.4.2 và 3.4.4.9]. Khi mẫu số bằng 0 thì chỉ số bằng 0.0. Ném `ValueError` nếu không có mẫu.
- `diagnose_fit(train_score, test_score, gap=0.10, low=0.70)`: điểm là tỉ lệ trong [0, 1]; trong bài này điểm là **F1** của lớp nhãn 1 (dữ liệu lệch lớp nên Accuracy dễ che chênh lệch; xem câu báo cáo 3). Trả về `"overfitting"` nếu train − test lớn hơn `gap`; `"underfitting"` nếu cả hai điểm dưới `low`; ngược lại `"hop_ly"`. Ném `ValueError` nếu điểm ngoài [0, 1]. Hai ngưỡng `gap` và `low` là quy ước của bài (không có nguồn chuẩn), bạn cần nêu lựa chọn trong báo cáo.

Ví dụ kiểm tay: ma trận TP = 10, FP = 5, FN = 10, TN = 75 cho `(75, 5, 10, 10)`, Accuracy 0,85, Precision 10/15, Recall 0,50 và F1 20/35 (câu hỏi ôn tập 3, bài giảng tuần 3).

### Nhiệm vụ 2 (vận dụng) — `make_model`, `compare_models_cv`, `choose_model`, `error_indices` — 6,0 điểm (tiêu chí A, chung với nhiệm vụ 1)
*Thuộc tiêu chí A (6,0 điểm, cùng với nhiệm vụ 1), 11 test. CLO2 · Bloom 3.*
- `make_model(name, seed=42)`: `"logistic"` trả về `Pipeline(StandardScaler(), LogisticRegression(max_iter=1000))`; `"tree"` trả về `DecisionTreeClassifier(random_state=seed)`. Tên khác thì ném `ValueError`. Đặt scaler trong Pipeline để tham số chuẩn hoá được học lại trong từng fold [W27, mục 3.1.1]. Decision Tree không yêu cầu chuẩn hoá theo mô tả "requires little data preparation" [W29, mục 1.10]; trang này không ghi trực tiếp "không cần scaler", nên đây là suy luận, cần nêu rõ trong báo cáo nếu dùng.
- `compare_models_cv(X, y, names=("logistic", "tree"), cv=5, scoring="f1", seed=42)`: đánh giá bằng k-fold phân tầng trên `X`, `y` (đưa vào là tập train). Trả về `{tên: (trung bình, độ lệch chuẩn)}` của các điểm F1 [W27, mục 3.1].
- `choose_model(cv_results)`: trả về `(tên_tốt_nhất, có_kết_luận)`. `có_kết_luận` là `True` khi chênh lệch trung bình giữa mô hình tốt nhất và mô hình xếp thứ hai lớn hơn độ lệch chuẩn của mô hình tốt nhất. Quy tắc này theo bài giảng tuần 3, Ví dụ 3, bước 3 ("chênh lệch nhỏ hơn độ lệch chuẩn thì chưa đủ căn cứ"). Ném `ValueError` nếu có ít hơn 2 mô hình.
- `error_indices(y_true, y_pred)`: trả về `{"fp": [...], "fn": [...]}`, là vị trí (từ 0) của các mẫu dự đoán sai. FP là dự đoán 1 nhưng thật là 0; FN là dự đoán 0 nhưng thật là 1 [W26, mục 3.4.4.6].

### Nhiệm vụ 3 (mở rộng, tuỳ chọn) — `train_and_report` — 0 điểm (không tính vào 10 điểm)
*Không tính vào 10 điểm và không cộng điểm khuyến khích; 7 test trong `tests/test_optional_pipeline.py`.*
- `train_and_report(X_train, y_train, X_test, y_test, names=("logistic", "tree"), cv=5, seed=42)`: CV F1 trên tập train, huấn luyện lại trên toàn bộ tập train, rồi đánh giá một lần trên tập test. Trả về `dict` theo tên mô hình với các khoá `cv_f1_mean`, `cv_f1_std`, `train_acc`, `train_f1`, `test_acc`, `test_f1`, `tinh_trang`. Giá trị `tinh_trang` lấy từ `diagnose_fit(train_f1, test_f1)`. Tập test chỉ dùng để báo cáo, không dùng để chọn mô hình [W27, mục 3.1].

### Phần notebook — chuẩn bị dữ liệu, so sánh mô hình và phân tích lỗi
*CLO2 · Bloom 3 (bước 1–8, câu báo cáo 3–5); CLO1 · Bloom 2 (câu báo cáo 1–2). Bước 5 gắn CLO2 theo mục 9 của `tuan-03.md`.*

1. **[Lớp]** Đọc `student-mat.csv` bằng `pd.read_csv(DATA, sep=";")` [W25]. Định nghĩa nhãn nhị phân `y = (G3 < NGUONG)`, trong đó `y = 1` là sinh viên có nguy cơ không đạt học phần.
   - `NGUONG = 10` trên thang 0–20 của cột `G3` là **quy ước của bài** (mức đạt theo thang điểm của bộ dữ liệu), không phải quy chế đào tạo của trường. Nếu dùng giá trị khác, ghi rõ trong báo cáo vì tỉ lệ nhãn và kết quả sẽ đổi theo.
   - *[Cần bổ sung: tỉ lệ nhãn 1 kỳ vọng khi chạy trên `student-mat.csv` với NGUONG = 10 — chưa có tệp dữ liệu trên máy biên soạn.]*
2. **[Lớp]** Chọn `X` là các cột số, **bỏ `G1`, `G2` và `G3`**. Nhãn được suy ra từ `G3`; `G1`, `G2` là điểm kỳ 1 và kỳ 2 của cùng học phần, và trang mô tả bộ dữ liệu ghi rõ `G3` tương quan mạnh với `G1`, `G2` [W25]. Đưa chúng vào là rò rỉ nhãn: điểm cao nhưng mô hình không còn ý nghĩa dự báo sớm. Ghi lý do này bằng một câu trong notebook.
3. **[Lớp]** Chia train/test 80/20 với `stratify=y` và `random_state=42`. In kích thước và tỉ lệ nhãn 1 của hai tập.
4. **[Lớp]** Đánh giá Logistic Regression và Decision Tree bằng `cross_val_score` 5-fold với `Pipeline`, chỉ trên tập train. Ghi trung bình và độ lệch chuẩn của CV F1 cho hai mô hình.
   **[Về nhà]** Thay bằng `compare_models_cv` rồi `choose_model`. Ghi lại cờ `có_kết_luận` và mô hình được chọn.
5. **[Lớp]** Huấn luyện Logistic Regression và Decision Tree. In **F1** trên train và trên test của từng mô hình (có thể in thêm Accuracy để so sánh), rồi nhận xét dấu hiệu overfitting bằng chênh lệch F1 train − test. Dùng F1 vì lớp nhãn 1 là lớp ít: Accuracy có thể cao cả khi lớp 1 bị bỏ sót (câu báo cáo 3).
   **[Về nhà]** Gọi `diagnose_fit(f1_train, f1_test, gap=..., low=...)` với `gap` và `low` ghi rõ trong notebook. Nếu đã làm nhiệm vụ 3, có thể gọi `train_and_report` để đối chiếu.
6. **[Lớp]** Trên tập test, tính `confusion_matrix` và 4 chỉ số bằng `sklearn.metrics` (`zero_division=0`) cho mô hình đã chọn.
   **[Về nhà]** Tính `binary_metrics` cho cùng mô hình và so với 4 chỉ số của `sklearn`. Hai bộ kết quả phải khớp.
7. **[Lớp]** Tìm các dòng bị dự đoán sai trên tập test và mô tả 5–8 dòng.
   **[Về nhà]** Dùng `error_indices` trên tập test, lấy các dòng sai từ `X_test` và mô tả 5–8 dòng.
8. **[Về nhà]** Rò rỉ dữ liệu: viết một đoạn "sai" (gọi `StandardScaler().fit` trên toàn bộ `X` trước khi chia fold) và một đoạn "đúng" (dùng `Pipeline`, theo mẫu trong bài giảng mục 3.6) [W27, mục 3.1.1]. Ghi một nhận xét về khác biệt, hoặc giải thích vì sao đoạn đúng vẫn cần thiết dù kết quả gần nhau.

**Phần báo cáo** — trả lời trong ô Markdown của notebook, mỗi câu tối đa khoảng 6 dòng, có số liệu từ notebook hoặc từ bảng cho sẵn trong đề:
1. *(CLO1 · Bloom 2)* Mô hình nào có dấu hiệu overfitting? Giải thích bằng chênh lệch F1 train/test và ngưỡng `gap` bạn dùng. Nêu một cách khắc phục có liên quan đến điều chuẩn hoặc giới hạn độ phức tạp [S01, Module 1.3]. Dùng Accuracy thay F1 mà kết luận vẫn đúng với số của mình thì bị trừ không quá một mức.
2. *(CLO1 · Bloom 2)* Vì sao không dùng tập test để chọn mô hình hoặc siêu tham số? Notebook của bạn đã tránh điều này ở bước nào? [W27, mục 3.1]
3. *(CLO2 · Bloom 3)* Một mô hình dự đoán toàn 0 trên 100 mẫu thử có ma trận nhầm lẫn cho sẵn: TN = 90, FP = 0, FN = 10, TP = 0 (không cần chạy lại mô hình). (a) Tính Accuracy, Precision, Recall và F1 theo công thức [W26]; ghi 0 khi mẫu số bằng 0. (b) Ghi Accuracy và F1 của mô hình đã chọn trên tập test lấy từ notebook. (c) Viết một câu, dùng số đã tính ở (a), nêu vì sao lớp nhãn 1 không được nhận diện dù Accuracy cao [W26][Ví dụ 3, bài giảng tuần 3].
4. *(CLO2 · Bloom 3)* Áp dụng quy tắc chọn mô hình: nêu giá trị `có_kết_luận` và mô hình được chọn. Nếu `có_kết_luận` là `False`, bạn làm gì tiếp theo?
5. *(CLO2 · Bloom 3)* Đếm số FP và FN của mô hình đã chọn trên tập test (dùng `error_indices`), mô tả 5–8 dòng mẫu sai, và nêu hậu quả nghiệp vụ của mỗi loại lỗi đối với phòng đào tạo.

## 4. Hướng dẫn thực hiện

**A. Trước buổi thực hành (không tính trong 100 phút)**
1. **Chuẩn bị môi trường.** Mở Colab hoặc Jupyter cục bộ, kiểm tra `import sklearn`, `import pandas`, `import pytest`. Trên máy cục bộ, cài thiếu bằng `pip install numpy pandas scikit-learn pytest`. Đặt `student-mat.csv` cạnh notebook (bản lớp chỉ cần tệp này). Có thể đặt sẵn `lab03.py` cạnh notebook cho phần về nhà; nếu chưa có, ô đầu của notebook chỉ in hướng dẫn.

**B. Trong buổi thực hành (100 phút, khớp mục 9 của `tuan-03.md`)**
Trong buổi, sinh viên chỉ làm **bản lớp** của notebook, tức các bước đánh dấu **[Lớp]** (bước 1–7), dùng `sklearn` trực tiếp. Trong buổi **không** viết hàm trong `starter/lab03.py`.

| Thời gian (phút) | Việc | Bước notebook |
|---|---|---|
| 0–10 | Quiz 1 (A1), không thuộc bài này | — |
| 10–25 | Đọc dữ liệu, định nghĩa nhãn, chọn `X`, chia train/test | 1–3 (bản lớp) |
| 25–50 | Huấn luyện Logistic Regression và Decision Tree, in F1 train/test | 5 (bản lớp) |
| 50–75 | CV 5-fold với `Pipeline`, ghi trung bình và độ lệch chuẩn | 4 (bản lớp) |
| 75–90 | Ma trận nhầm lẫn và 4 chỉ số trên tập test; mô tả các mẫu sai | 6, 7 (bản lớp) |
| 90–100 | Chạy Restart & Run All, nộp bản lớp (bản lớp không có kiểm tra tự động) | 1–7 (bản lớp) |

Tổng thời gian trong lớp: 100 phút, khớp mục 9 của `tuan-03.md`. Khung thời gian này không có việc viết hàm.

**C. Về nhà (sau buổi thực hành, đến hạn nộp bản hoàn chỉnh)**
Phần này gồm viết mã và hoàn thiện notebook. Làm theo thứ tự:
1. **Xem hành vi mong đợi trước khi viết hàm.** Từ thư mục bài lab, tắt sinh bytecode và chạy kiểm tra. Lúc này mọi test đều thất bại vì hàm chưa được cài đặt; đây là bình thường.
   - Git Bash: `PYTHONDONTWRITEBYTECODE=1 LAB_TARGET=starter python -m pytest tests/test_lab03.py -q`
   - PowerShell: `$env:PYTHONDONTWRITEBYTECODE=1; $env:LAB_TARGET="starter"; python -m pytest tests/test_lab03.py -q`
2. **Viết nhiệm vụ 1 trong `starter/lab03.py`.** Dùng `_checked_pair` có sẵn trong starter để kiểm tra đầu vào.
   - `confusion_counts`: đếm từng ô bằng mặt nạ logic `(t == 1) & (p == 0)` và tương tự. Đối chiếu với ví dụ TP = 10, FP = 5, FN = 10, TN = 75.
   - `binary_metrics`: viết theo công thức [W26]. Chú ý mẫu số bằng 0 và mẫu số của F1.
   - `diagnose_fit`: kiểm tra overfitting trước, rồi underfitting.
3. **Viết nhiệm vụ 2 trong `starter/lab03.py`** (`make_model`, `compare_models_cv`, `choose_model`, `error_indices`).
   - `make_model`: scaler nằm trong `make_pipeline`, không gọi `fit` của scaler riêng [W27, mục 3.1.1].
   - `compare_models_cv`: dùng `StratifiedKFold(n_splits=cv, shuffle=True, random_state=seed)` và `cross_val_score(..., scoring=scoring)` [W27, mục 3.1]. Độ lệch chuẩn lấy từ `scores.std()`.
   - `choose_model`: sắp xếp theo trung bình giảm dần; so sánh chênh lệch với độ lệch chuẩn của mô hình tốt nhất.
   - `error_indices`: dùng `np.flatnonzero` rồi `.tolist()` để trả về list số nguyên.
4. **Kiểm tra bản của bạn** sau nhiệm vụ 1 và 2. Mục tiêu: 23/23 test bắt buộc đạt. Không chạy không có `LAB_TARGET`, vì khi đó bộ test kiểm tra lời giải tham khảo.
5. **Làm nhiệm vụ 3 (tuỳ chọn)** khi 23 test bắt buộc đã đạt. Chạy `LAB_TARGET=starter python -m pytest tests/test_optional_pipeline.py -q`.
6. **Hoàn thiện notebook bản đầy đủ.** Thay các bước [Lớp] 4, 5, 6, 7 bằng bản **[Về nhà]** dùng hàm của `lab03.py`: bước 4 bằng `compare_models_cv` và `choose_model`; bước 5 bằng `diagnose_fit`, ghi rõ `gap` và `low`; bước 6 bằng `binary_metrics`, so với 4 chỉ số của `sklearn`; bước 7 bằng `error_indices`. Ô đầu của khung tự nạp `lab03.py` nếu tệp nằm cùng thư mục với notebook (hoặc trong `starter/` cạnh notebook); nếu thiếu, ô này in hướng dẫn, khi đó đặt `lab03.py` vào cùng thư mục (trên Colab: tải lên mục Files) rồi chạy lại ô đầu.
7. **Làm bước 8 [Về nhà]** (rò rỉ dữ liệu): viết đoạn "sai" và đoạn "đúng" với `Pipeline`.
8. **Viết 5 câu báo cáo** trong ô cuối notebook.
9. **Chạy notebook bản đầy đủ từ đầu đến cuối** (Kernel → Restart & Run All), để chắc chắn không có ô phụ thuộc trạng thái cũ.

**Hạn nộp bản hoàn chỉnh:** [Cần bổ sung: hạn nộp — giảng viên quyết.]

## 5. Sản phẩm nộp
- **Bản lớp** (nộp cuối buổi thực hành, trong 100 phút): `LAB03-<MaSV>-lop.ipynb`, chạy từ đầu đến cuối, gồm các bước [Lớp] 1–7. Chỉ cần `student-mat.csv`; không cần `lab03.py`.
- **Bản hoàn chỉnh** (nộp về nhà, hạn: [Cần bổ sung: hạn nộp — giảng viên quyết]; cần `lab03.py` cạnh notebook): `LAB03-<MaSV>.ipynb` đủ 8 bước, 5 câu báo cáo, bảng so sánh `binary_metrics` với `sklearn`; và `lab03.py` đã hoàn thiện nhiệm vụ 1–2 (nhiệm vụ 3 nếu làm).
- Tên file trên là đề xuất. *[Cần bổ sung tài liệu: giảng viên xác nhận cách nộp (file riêng hay nén thành `LAB03-<MaSV>.zip`) và tên file.]*
- Tự kiểm tra trước khi nộp: `LAB_TARGET=starter python -m pytest tests/test_lab03.py -q` phải đạt 23/23 test bắt buộc. Tệp `tests/test_optional_pipeline.py` là phần tuỳ chọn, không tính điểm.

## 6. Tiêu chí chấm (Rubric — tổng 10 điểm)

Thang điểm chỉ tính trên **phần bắt buộc** (nhiệm vụ 1–2). Nhiệm vụ 3 là phần tuỳ chọn, không tính vào 10 điểm. Tiêu chí A chấm theo số test đạt trên 23 test bắt buộc (`tests/test_lab03.py`). Tiêu chí B và C chấm theo đọc mã, notebook và báo cáo, đối chiếu với đáp án tham khảo dành cho giám khảo (`solution/dap-an-bao-cao.md`).

| Tiêu chí | Giỏi (100%) | Khá (75%) | Đạt (50%) | Chưa đạt (0–25%) | Điểm |
|---|---|---|---|---|---|
| **A. Tính đúng đắn** (test tự động, 23 test bắt buộc; 6,0 điểm) | 23/23 test đạt | 17–22 test đạt | 12–16 test đạt | 0–11 test đạt | 6,0 / 4,5 / 3,0 / 0–1,5 |
| **B. Mã nguồn và thiết kế** (2,0 điểm) | Không sửa đầu vào; scaler nằm trong `Pipeline`; xử lý đúng mẫu số bằng 0 và các trường hợp biên (sai độ dài, nhãn ngoài {0, 1}, ít hơn 2 mô hình); tên và docstring rõ | Đúng kết quả nhưng thiếu một trường hợp biên, hoặc thiếu docstring một hàm | Đúng một phần: dùng scaler ngoài Pipeline (rò rỉ khi CV), hoặc dùng tập test để chọn mô hình | Không chạy được, hoặc sai kiểu dữ liệu đầu vào/đầu ra | 2,0 / 1,5 / 1,0 / 0–0,5 |
| **C. Notebook và báo cáo** (2,0 điểm) | Notebook chạy Restart & Run All không lỗi; đủ 8 bước, đạt mọi dòng của bảng mục 1 trong đáp án (9 dòng); `X` không chứa `G1`, `G2`, `G3` và có câu nêu lý do; bảng `binary_metrics` khớp 4 số của `sklearn` đến 4 chữ số thập phân; 5/5 câu báo cáo có ít nhất một số liệu cụ thể (từ notebook hoặc bảng cho sẵn) và nêu `gap`, `low`, `NGUONG` đã dùng | Đủ 8 bước; đạt 7–8/9 dòng của bảng đáp án; 3–4/5 câu báo cáo có số liệu cụ thể | Đạt 5–6/9 dòng (ví dụ thiếu bước 7 hoặc 8); hoặc chỉ 2/5 câu có số liệu; hoặc notebook chỉ chạy được sau khi sửa tay; hoặc `X` có `G1`/`G2` (tối đa mức này, quy ước của người biên soạn theo uỷ quyền) | Đạt ≤ 4/9 dòng, không nộp notebook, hoặc `G3` nằm trong `X` | 2,0 / 1,5 / 1,0 / 0–0,5 |

Ghi chú:
- Tổng điểm = A + B + C, làm tròn đến 0,5.
- Nếu một hàm bắt buộc gây lỗi khi import hoặc không chạy được, tiêu chí B tối đa ở mức Chưa đạt.
- Phần tuỳ chọn (nhiệm vụ 3) không nằm trong thang 10 điểm và không cộng điểm khuyến khích (quyết định 3 ở đầu bài).
- Có `G1` hoặc `G2` trong `X`: tiêu chí C tối đa mức Đạt (rò rỉ nhãn theo quyết định 2).
