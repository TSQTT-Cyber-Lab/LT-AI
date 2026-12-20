# Phản biện ASM-A2 — lần 2
VERDICT: PASS
Điểm: chính xác 5/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 5/5 · hình thức 5/5

Phạm vi lượt 2: chỉ phần đã sửa (`diff -r /tmp/A2.bak curriculum/03-assessments/A2`: 19 tệp), đối chiếu với vấn đề blocking và 5 góp ý của lượt 1. Mọi lệnh chạy trong thư mục tạm, đã xoá; `__pycache__` phát sinh khi chạy kiểm cũng đã xoá.

### Kết quả tự chạy lại
- **Dữ liệu mã A:** `sinh_du_lieu.py` thêm 9 dòng khách mới chọn bằng `default_rng(seed + 1)`, seed chính 20260801 giữ nguyên. Sinh lại trong bộ nhớ: `don_hang.csv` SHA-256 `59a0c691…1d02`, `may_bom.csv` `3308180b…a799`; trùng tệp phát, `spec.json` dòng 51–52 và `coi-thi/kiem_tra_may.py` dòng 20–21. Có đúng 9 dòng `so_lan_mua_truoc = 0`, cả 9 đều `so_don_hoan_truoc = 0`; với `random_state=2026` có 5 dòng ở train, 4 ở test (khớp dap-an 2.2).
- **Chia trực tiếp ở mã A:** `so_don_hoan_truoc / so_lan_mua_truoc` sinh `NaN` (0/0), `make_pipeline(StandardScaler(), LogisticRegression())` báo `ValueError: Input X contains NaN` — cùng hành vi với mã B. Hai mã nay tương đương ở yêu cầu này.
- **Notebook lời giải:** `chay_notebook.py` trên A và B: 0 ô lỗi, đầu ra trùng từng byte với `ket-qua-loi-giai-A.txt` và `ket-qua-loi-giai-B.txt`. Đã đối chiếu từng số mới của mã A trong `dap-an.md`: C4 (0,2344/0,2333; trung vị 340,0 và 30,0; 72/60/48 khuyết; 14+18 ô không hợp lệ), C6 (LogReg 0,8385 ± 0,0144 · 0,7240 ± 0,0539 · 0,5067 ± 0,0382 · F1 0,5951 ± 0,0366; cây 0,8115 · 0,6509 · 0,4400 · F1 0,5211 ± 0,0262), C7 (chênh 0,0739 > 0,0366; `[[171, 13], [25, 31]]`; 0,8417/0,7045/0,5536/F1 0,6200), C8 (4/5, 15 lần gọi, tầng lỗi —/1/2/2/3), C9 (659/301, Greedy `giao`). Tất cả khớp; mã B không đổi.
- **`bien_the.py`:** chạy lại, đầu ra trùng từng byte với `ket-qua-bien-the.txt`; khoảng chấp nhận A (LogReg [0,5918; 0,5990], cây [0,4886; 0,5211]; F1 test LogReg 0,6200, cây [0,4773; 0,5208]) và S2/S3 (0,6275; 0,5201) khớp dap-an 2.3–2.5. Chênh lệch F1 nhỏ nhất trong biến thể hợp lệ ở A là 0,0739 (V1 0,1032, V3 0,0994), lớn hơn sd LogReg ở mọi biến thể → nhận xét "kết luận không phụ thuộc lựa chọn hợp lệ" vẫn đúng.
- **`kiem_tra_an.py`:** 3/3 ở cả A và B.
- Không còn số cũ của mã A (0,6009 · 0,6186 · 0,2365 · `[[173` · mã băm `02621e3d`) trong thư mục A2.

### Đối chiếu từng ý lượt 1
- **Blocking 1 (C5 chia cho 0) — đã xử lý.** Dữ liệu sửa như trên; `dap-an.md` 2.2 dòng 73 và `rubric.md` C5 mức 0,35 ghi rõ ý "không chia cho 0" chấm bằng **đọc mã ở cả hai mã đề**, dù số liệu in ra có `inf`/`NaN` hay không; lỗi kéo sang C6–C7 xử lý theo mục 0, không trừ hai lần. `ma-tran-clo.md` mục 3 cập nhật tỉ lệ lớp 23,4%, F1 0,595/0,521 và tình huống mẫu số 0 ở cả hai mã.
- **Góp ý 1 (`mock_llm`) — đã xử lý.** Cả hai `mock_llm.py`: `_la_thu_lai` chỉ nhận dòng bắt đầu bằng `LOI_TRUOC:` có nội dung; `_khoi` bỏ cặp thẻ chỉ chứa `...`/`…`; docstring cập nhật; vẫn chỉ import `json`, `re`. Đã thử lời giải có thêm câu "Nếu prompt có dòng LOI_TRUOC: thì sửa…" và thẻ mẫu `<tin_nhan>...</tin_nhan>`/`<phieu>...</phieu>`/`<ghi_chu>…</ghi_chu>` ở cả hai bước: kết quả vẫn 4/5, 15 lần gọi, tầng lỗi —/1/2/2/3 ở cả A và B. `dap-an.md` 3.1 dòng 144 nêu hai tình huống và cách chấm trường hợp còn lại.
- **Góp ý 2 (ddof) — đã xử lý.** Đề C6 (cả hai mã, notebook khung) ghi sd là `np.std` ddof = 0; dap-an 2.3 và rubric C6 chấp nhận ddof = 1. Tính lại từ các fold: F1 LogReg ddof = 1 là 0,0410 (A), 0,0527 (B); cây 0,0293, 0,0183 — khớp dap-an.
- **Góp ý 3 (P của M0) — đã xử lý.** Chú thích dưới bảng Phần 1 ở cả hai mã và trong notebook khung; dap-an Phần 1 dòng 23 chấp nhận "không xác định"/"0/0".
- **Góp ý 4 (thời lượng) — đã xử lý.** 15/40/35 phút nhất quán giữa `de-bai.md` (bảng cấu trúc), hai notebook khung, `spec.json` (parts 15/40/35; câu C1–C3 = 6+5+4, C4–C7 = 10+7+13+10, C8–C9 = 23+12) và `huong-dan-coi-thi.md` (nhắc giờ phút 20, 60, 85). Đề C8 thêm "không bắt buộc Pydantic; `json`, `isinstance`, `re.fullmatch` là đủ". Phương án cho mang mã LAB-06/07 đưa vào câu hỏi giảng viên số 2 (README).
- **Góp ý 5 (`alpha = 1/C`) — đã xử lý.** Chú thích ngay dưới bảng Phần 1 ở cả hai mã, dẫn [W164], đúng chiều ("`alpha` càng lớn thì điều chuẩn càng mạnh").
- **Notebook khung:** 0 output lưu sẵn ở cả hai mã; phần thay đổi chỉ là dòng thời lượng, chú thích bảng, câu ddof và câu Pydantic. Không có `median()`, `fillna`, `confusion_matrix(`, `np.where` hay số đáp án → không lộ lời giải.
- `python scripts/verify.py ASM-A2`: PASS (0 lỗi, 0 cảnh báo).

## Vấn đề bắt buộc sửa (blocking)
Không còn.

## Góp ý nên sửa (non-blocking)
1. [`mock_llm.py` · dap-an 3.1] Một dòng mẫu cố định kiểu `LOI_TRUOC: <thông báo lỗi nếu có>` luôn có trong prompt vẫn bị coi là thử lại. Dap-an dòng 144 đã xếp trường hợp này vào "lỗi đặc tả prompt" (trái yêu cầu "chỉ thêm khi `loi_truoc` khác rỗng"), nên chấp nhận được; chỉ lưu ý người chấm khi gặp kết quả 13 lần gọi.
2. [Sư phạm · Phần 3] Phần 3 vẫn là phần sát giờ nhất (C8 ~23 phút cho 4 hàm + 2 ý giải thích). Mức điểm sư phạm 4/5 phản ánh điểm này; quyết định cho mang mã LAB-06/07 đang chờ giảng viên (README câu 2).

## Câu hỏi cho giảng viên (cần con người quyết)
1. Các câu 1–8 trong `A2/README.md` vẫn chờ giảng viên quyết (giữ nguyên từ lượt 1); câu 2 nay có thêm phương án cho sinh viên chép sẵn mã LAB-06/LAB-07 của chính mình để giảm áp lực thời gian ở Phần 3.
2. Rủi ro sinh viên đọc `mock_llm.py` dạng mã nguồn (lượt 1, câu 2) vẫn còn; thầy quyết định phát mã nguồn hay `.pyc`.

---

## Lượt 1 (lưu lại)
Điểm: chính xác 5/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 3/5 · hình thức 4/5

Phạm vi đã kiểm: README, de-bai, dap-an, rubric, ma-tran-clo, spec.json, huong-dan-coi-thi, `coi-thi/kiem_tra_may.py` (đọc mã), `giang-vien/*.py`, hai notebook khung, hai `mock_llm.py`, hai tệp CSV; đối chiếu `clo.json → assessments.A2`, đề cương mục 7.2–7.3, quyết định phạm vi A2 không CNN (`course-progress.md`, 2026-12-20 12:30), bài giảng tuần 3, 6, 7, 8, LAB-03/06/07, `reviews/ASM-A1.md`.

### Kết quả tự chạy lại (thư mục tạm, đã xoá)
- Sinh lại dữ liệu từ `sinh_du_lieu.sinh_ma_de_A/B()` (seed 20260801, 20260802): SHA-256 `02621e3d…9764` và `3308180b…a799`, trùng tệp phát và `spec.json`.
- `giang-vien/chay_notebook.py` trên hai notebook lời giải: 0 ô lỗi; đầu ra trùng từng ký tự với `ket-qua-loi-giai-{A,B}.txt`. Mọi số trong `dap-an.md` khớp đầu ra: C4 (72/60/48 khuyết; 14+18 và 16+15 ô không hợp lệ; tỉ lệ nhãn 0,2365/0,2375 và 0,2396/0,2375; trung vị), C6 (F1 CV 0,6009 ± 0,0391 / 0,4678 ± 0,0544; 0,5792 ± 0,0471 / 0,4636 ± 0,0164), C7 (`[[173,10],[27,30]]`, F1 0,6186; `[[176,7],[24,33]]`, F1 0,6804), C8 (4/5, 15 lần gọi, tầng lỗi lần 1 —/1/2/2/3), C9 (bảng xác suất, 659/301 và 613/326, Greedy `giao`/`kiểm_tra`). Khoảng chấp nhận C9(b) tính lại đúng ($1000p \pm 3\sqrt{1000p(1-p)}$).
- Bảng Phần 1 sinh từ ma trận nhầm lẫn trong `noi_dung.py`; kiểm tay A-M1 (TN 632, FP 8, FN 144, TP 16) → Acc 0,810, P 0,667, R 0,100, F1 0,174: khớp.
- `kiem_tra_an.py` với lời giải: 3/3 dữ liệu ẩn ở cả A và B.
- `mock_llm.py`: chỉ import `json`, `re`; không mạng, không ngẫu nhiên, đầu ra là hàm thuần của prompt → tất định.
- Notebook khung: 0 output lưu sẵn; ô làm bài chỉ có chú thích hoặc `raise NotImplementedError`; không có `median()`, `fillna`, `confusion_matrix(`, công thức đặc trưng hay số đáp án → không lộ lời giải.
- `python scripts/verify.py ASM-A2`: PASS (0 lỗi, 0 cảnh báo).

### Khẳng định "scikit-learn 1.10 đổi `C` sang `alpha`" — ĐÚNG
- Chữ ký thật trên máy: `sklearn 1.10.0 (*, alpha=1.0, C='deprecated', l1_ratio=0.0, …)`; docstring: "`alpha`… Regularization strength that multiplies the penalty term… the new `alpha` is equivalent to `C=1/alpha`".
- Trang W164 (WebFetch, bản 1.10.0): "`C` was deprecated in version 1.10 and will be removed in 1.14. Use `alpha` instead. Note that the new `alpha` is equivalent to `C=1/alpha`."
- Đề dùng `alpha = 1000/2000` là "điều chuẩn rất mạnh" (đúng chiều), đáp án C3 chấp nhận "tăng `C`"; Phần 2 dùng tham số mặc định (alpha = 1 ≡ C = 1) nên không phụ thuộc phiên bản. Bài giảng tuần 3, 8 cũng dùng ký hiệu $\alpha$. Không gây nhầm.

### Đối chiếu khác
- Trọng số/CLO/Bloom: 3,0/4,0/3,0; CLO1/2/3; Bloom 2/3/3; 90 phút + 10 phút; ngoại tuyến — khớp `clo.json` và đề cương 7.3. Không câu nào vượt Bloom của CLO. Phần 2 không có CNN/PyTorch, khớp quyết định 2026-12-20 và LEC-08 §3.1.
- Điểm ý chi tiết trong `dap-an.md` cộng đúng điểm câu (C1 0,3×3+0,1; … C9 0,5+0,25+0,1+0,4); rubric 4 mức có mức điểm khớp trọng số.
- Kiểm ngẫu nhiên trích dẫn: [S01, Module 1.3] (S01 dòng 50–56, cân bằng độ phức tạp, overfitting/underfitting), [S01, Chương 1, Bài thực hành] ("chạy thông suốt từ đầu đến cuối", ≥2 đặc trưng, ≥2 thuật toán bằng CV), [W24] (σ ddof=0), [W26 §3.4.4.9], [W27 §3.1.1], [W64 §3.5], [W59 §3.3] — khớp ghi chú registry.
- Trùng lặp: n-gram 10 từ giữa `de-bai.md` và S01, README lab 01–07, A1: chỉ 2 cụm chung với LAB-03 ("kích thước và tỉ lệ nhãn 1 của hai tập") và 9 cụm với LAB-06 (liệt kê "4 thành phần vai trò ngữ cảnh mục tiêu"), là thuật ngữ/khung câu, không chép đề. Dữ liệu, `mock_llm` (đánh dấu `NHIEM_VU`, thẻ mới) và logits đều mới so với LAB-03/06/07 và S01.
- Khả thi 90 phút: Phần 1 (3 câu tự luận ngắn) và Phần 2 (≈ 4 ô mã, theo đúng khuôn LAB-03) vừa thời lượng; Phần 3 dày nhất (xem góp ý 4) nhưng các hàm tương ứng đã luyện ở LAB-06 (`kiem_tra_json`, `goi_co_thu_lai`, `chay_chuoi`) và LAB-07 (`decoding_distribution`, `sample_tokens`).

## Vấn đề bắt buộc sửa (blocking)
1. [C5 · dữ liệu mã A · `sinh_du_lieu.py` dòng 42 · `dap-an.md` 2.2 · `rubric.md` C5] **Hai mã đề không tương đương ở yêu cầu "không được chia cho 0", và rubric C5 không phân biệt được ở mã A.** Bằng chứng: `so_lan_mua_truoc = rng.poisson(8, N)` cho min = 1 trên 1200 dòng (0 dòng bằng 0), trong khi mã B có 9 máy `so_lan_bao_tri_12t = 0` (3 dòng chia ra `inf`, 6 dòng 0/0 ra `NaN`). Hệ quả: sinh viên mã A viết `so_don_hoan_truoc / so_lan_mua_truoc` không sinh `inf/NaN`, số liệu trùng biến thể hợp lệ V1, nên theo đúng câu chữ dap-an ("Chia trực tiếp làm xuất hiện `inf`/`NaN`: tối đa 0,2đ") và rubric (mức Đạt "chia cho 0 sinh `inf`/`NaN`") vẫn được đủ điểm; sinh viên mã B viết cùng mã thì `LogisticRegression` báo `ValueError: Input X contains NaN/infinity` ở C6 (đã thử), ảnh hưởng dây chuyền sang C6–C7 trong một bài thi có giới hạn giờ. Đây là chênh lệch độ khó thật, trái khẳng định "tương đương" ở `ma-tran-clo.md` mục 3. Đề xuất: sinh dữ liệu A sao cho có khoảng 0,5–1% dòng `so_lan_mua_truoc = 0` (kèm `so_don_hoan_truoc = 0`), chạy lại toàn bộ chuỗi (mã băm, lời giải, `bien_the.py`, bảng số trong dap-an/ma-tran); hoặc tối thiểu ghi rõ trong dap-an/rubric rằng ý "không chia cho 0" chấm bằng đọc mã ở cả hai mã đề (mẫu số không được bảo vệ → tối đa 0,2đ dù không sinh `inf`).

## Góp ý nên sửa (non-blocking)
1. [`mock_llm.py` · `dap-an.md` 3.1] `mock_llm` coi mọi prompt chứa chuỗi `LOI_TRUOC:` là lần thử lại, và `_khoi` lấy thẻ `<tin_nhan>/<phieu>/<ghi_chu>` **cuối cùng**. Sinh viên viết hướng dẫn cố định kiểu "nếu có dòng LOI_TRUOC: thì sửa…" trong `prompt_xuat_json`, hoặc nhắc lại "`<tin_nhan>...</tin_nhan>`" ở phần định dạng sau khối dữ liệu, sẽ nhận kết quả khác (ví dụ #2–#4 hợp lệ ngay lần 1, 13 lần gọi). Nên thêm vào dap-an một dòng nhận diện hai tình huống này và cách chấm (lỗi đặc tả prompt, trừ nhẹ ở ý prompt, không trừ dây chuyền).
2. [`dap-an.md` 2.3, C6] Độ lệch chuẩn tham chiếu dùng `np.std` (ddof=0); sinh viên dùng `pd.Series.std()` (ddof=1) sẽ có sd lớn hơn khoảng 1,118 lần. Nên ghi rõ chấp nhận cả hai và nêu giá trị ddof=1 (không đổi kết luận C7(b)).
3. [de-bai Phần 1, dòng M0] P = TP/(TP+FP) với M0 là 0/0; bảng ghi 0,000 theo quy ước `zero_division=0`. Nên thêm chú thích một dòng để tránh sinh viên cho là sai số liệu.
4. [Khả thi Phần 3] C8 được gợi ý 20 phút cho 4 hàm (prompt 4 thành phần ×2, kiểm tra 3 tầng, vòng phản hồi) cộng 2 ý giải thích, C9 10 phút cho 4 ý. Khả thi với sinh viên đã làm LAB-06/07 nhưng sát giờ; nên cân nhắc cho phép mở mã LAB-06/07 của chính sinh viên (gắn với câu hỏi giảng viên số 2 về tài liệu) hoặc ghi rõ trong đề rằng không bắt buộc dùng Pydantic, regex có thể dùng `re.fullmatch`.
5. [de-bai Phần 1] Có thể thêm chú thích "(`alpha` tương đương `C = 1/alpha` trong scikit-learn 1.10 [W164])" ngay tại bảng, cho sinh viên từng gặp `C` ở tài liệu khác; hiện chỉ có trong dap-an.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Các câu 1–8 trong `A2/README.md` (tên thành phần "Pipeline ML/DL" trong `clo.json`, tài liệu giấy, kênh nộp, phát `mock_llm.py` dạng mã nguồn hay `.pyc`, số mã đề, quy ước tiết 50 phút, phiên bản thư viện máy thi, ngưỡng đạt CLO) vẫn chờ giảng viên quyết; người phản biện không có ý kiến chặn với các phương án tạm.
2. Nếu phát `mock_llm.py` dạng mã nguồn, sinh viên đọc được điều kiện sinh lỗi (voucher, "GẤP"/"KHẨN"); dữ liệu ẩn giảm rủi ro "viết cứng" nhưng không ngăn việc biết trước kết quả 5 tin của đề. Thầy chấp nhận mức rủi ro này?

## Phản hồi của tác giả
Lượt sửa 2 (maker `assessment-designer`, 2026-12-20). Bản trước khi sửa lưu ở `/tmp/A2.bak`.

**Blocking 1 — C5 "không chia cho 0" ở hai mã đề: đã xử lý cả hai phương án.**
- `giang-vien/sinh_du_lieu.py`: mã A thêm 9 dòng (0,75%) `so_lan_mua_truoc = 0` và `so_don_hoan_truoc = 0` (khách mới), chọn bằng bộ sinh phụ `default_rng(seed + 1)` nên seed 20260801 giữ nguyên, dòng ngẫu nhiên chính không lệch (chỉ đúng 9 dòng CSV thay đổi). Sinh lại hai lần: SHA-256 `don_hang.csv` mới `59a0c691…1d02` (trùng nhau, đã cập nhật `spec.json` và `coi-thi/kiem_tra_may.py`); `may_bom.csv` không đổi `3308180b…a799`.
- Đã thử chia trực tiếp ở mã A: 9 giá trị `NaN` (0/0; 5 ở train, 4 ở test), `LogisticRegression` báo `ValueError` (X chứa NaN) như mã B. Tỉ lệ nhãn 1 toàn bộ mã A: 0,2342.
- `dap-an.md` 2.2 và `rubric.md` C5: ý "không chia cho 0" chấm bằng **đọc mã ở cả hai mã đề** (mẫu số không được bảo vệ → tối đa 0,2đ dù không sinh `inf`/`NaN`); lỗi kéo sang C6–C7 xử lý theo mục 0, không trừ hai lần. `ma-tran-clo.md` mục 3 ghi thêm tình huống mẫu số 0 giống nhau ở hai mã.
- Chạy lại toàn chuỗi: hai notebook lời giải 0 ô lỗi; đầu ra mã B trùng từng ký tự với bản cũ; `kiem_tra_an.py` 10/10 và 3/3 ở cả hai mã; `bien_the.py` sinh lại. Số mới của mã A trong `dap-an.md`, `ket-qua-*.txt`, lời giải C7:
  - C4: tỉ lệ nhãn 1 train/test 0,2344/0,2333; trung vị `gia_tri_don_k` 340,0, `khoang_cach_km` 30,0 (các cột khác như cũ); số ô khuyết 72/60/48 và ô không hợp lệ 14+18 không đổi.
  - C6: LogReg acc 0,8385 ± 0,0144, P 0,7240 ± 0,0539, R 0,5067 ± 0,0382, **F1 0,5951 ± 0,0366**; cây d4 acc 0,8115 ± 0,0101, P 0,6509 ± 0,0519, R 0,4400 ± 0,0514, **F1 0,5211 ± 0,0262**.
  - C7: chênh lệch F1 0,0739 > sd 0,0366 → chọn LogReg; test `[[171, 13], [25, 31]]`, acc 0,8417, P 0,7045, R 0,5536, **F1 0,6200** (lệch CV 0,025 < sd).
  - Khoảng chấp nhận (V0–V4): F1 CV LogReg [0,5918; 0,5990], cây [0,4886; 0,5211]; F1 test LogReg 0,6200 (mọi biến thể), cây [0,4773; 0,5208]. V1 (mẫu 0 → 0) nay khác V0 ở mã A (LogReg 0,5918). S3 (không tạo đặc trưng): LogReg F1 CV 0,5201.

**Non-blocking**
1. `mock_llm.py` (cả hai mã): chỉ coi là thử lại khi có **dòng bắt đầu bằng** `LOI_TRUOC:` kèm nội dung; `_khoi` bỏ qua các cặp thẻ chỉ chứa `...`/`…`; docstring đầu tệp ghi rõ. Đã thử lời giải có thêm câu "Nếu prompt có dòng LOI_TRUOC: thì sửa…" và nhắc lại `<tin_nhan>...</tin_nhan>`/`<phieu>...</phieu>`/`<ghi_chu>…</ghi_chu>`: kết quả trùng tham chiếu (4/5, 15 lần gọi) ở cả hai mã. C8 lời giải chạy lại không đổi số. `dap-an.md` 3.1 thêm dòng nhận diện hai tình huống và cách chấm tình huống còn lại (lỗi đặc tả prompt, trừ 0,05–0,1đ ở ý prompt, không trừ dây chuyền).
2. ddof: đề C6 ghi rõ sd là `.std()` của mảng do `cross_validate` trả về (ddof = 0); `dap-an.md` 2.3 và `rubric.md` C6 chấp nhận ddof = 1, nêu giá trị F1 khi ddof = 1 (A: LogReg 0,0410, cây 0,0293; B: 0,0527, 0,0183); kết luận C7(b) không đổi với cả hai cách.
3. P của M0 = 0/0: chú thích ngay dưới bảng Phần 1 trong đề (quy ước `zero_division=0`) và một dòng trong `dap-an.md` Phần 1 (chấp nhận "không xác định").
4. Thời lượng: gợi ý đổi thành Phần 1 ~15 / Phần 2 ~40 / Phần 3 ~35 phút (đề, notebook, `spec.json`: C1 6, C2 5, C3 4, C8 23, C9 12; mốc nhắc giờ trong `huong-dan-coi-thi.md` phút 20 và 60); đề C8 ghi "không bắt buộc Pydantic, `json`/`isinstance`/`re.fullmatch` là đủ"; README câu hỏi 2 thêm phương án cho chép mã LAB-06/07 của chính sinh viên (chờ giảng viên quyết).
5. Đề Phần 1 thêm chú thích "`alpha` tương đương `C = 1/alpha` [W164]" ngay dưới bảng (cả hai mã).

Notebook khung: 0 output, không có lời giải hay số đáp án mới; ô [CHO SẴN] chạy được, chỉ ô chạy chuỗi Phần 3 báo `NotImplementedError` (đúng thiết kế). `python scripts/verify.py ASM-A2`: PASS (0 lỗi, 0 cảnh báo).
