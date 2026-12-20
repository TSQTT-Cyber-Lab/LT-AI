# Phản biện ASM-A2 — lần 1
VERDICT: REVISE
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
