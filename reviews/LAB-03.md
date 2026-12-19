# Phản biện LAB-03 — lần 3
VERDICT: REVISE
Điểm: chính xác 4/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 3/5

Lịch sử (đối chiếu với sản phẩm hiện tại):
| Mục lượt 2 | Trạng thái lượt 3 |
|---|---|
| Blocking 1 — câu báo cáo 3 vượt Bloom 3 | Đã đóng: README mục 3, câu 3 chỉ còn ghi số liệu đã cho (a), số của notebook (b), và giải thích ngắn (c). Notebook phần báo cáo câu 3 khớp. |
| Blocking 2 — README mục 4 lẫn trong lớp và về nhà | Đã đóng: mục 4 tách A (trước buổi), B (trong buổi, chỉ bước [Lớp] 1–7, khớp bảng mục 9 `tuan-03.md`), C (về nhà). Mục 5 tách bản lớp và bản hoàn chỉnh. |
| Non-blocking 1, 7 (tiêu đề nhiệm vụ có điểm) | Đã đóng. |
| Non-blocking 3, 8, 10 (`gap`/`low` docstring, phạm vi CLO1, lệnh tự kiểm tra) | Đã đóng. |
| Non-blocking 2 (`__pycache__`) | Chưa: `tests/__pycache__/conftest.cpython-313-pytest-9.0.2.pyc` vẫn còn. |
| Non-blocking 4, 5 (W28, W25) | Chưa xử lý ghi chú registry và các chỗ trích dẫn (xem non-blocking 1, 8). |
| Non-blocking 9 (rubric định tính), số kỳ vọng | Chưa: vẫn là placeholder, chấp nhận tạm. |

Kiểm tra lượt 3 (đọc trực tiếp, không chạy được):
- 23 test bắt buộc: `test_lab03.py` có 12 test cho nhiệm vụ 1 và 11 cho nhiệm vụ 2; khớp README. 5 test `diagnose_fit` khớp ánh xạ CLO1. 5 test tuỳ chọn trong `test_optional_pipeline.py`.
- Solution đúng với docstring và công thức: `binary_metrics` (mẫu số 0 cho 0.0), `diagnose_fit` (thứ tự overfitting → underfitting → hợp lý), `choose_model` (`>` độ lệch chuẩn), `error_indices`.
- Đáp án câu 3 đúng số học: TN=90, FP=0, FN=10, TP=0 cho Accuracy 0,90; Precision 0; Recall 0; F1 0.
- Trích dẫn S01 kiểm đối chiếu với `sources/md/S01-giao-trinh-lap-trinh-ai.md`: Module 1.3 (dòng 50–58) có overfitting, underfitting và regularization; Câu hỏi tự luận 2 (dòng 109) khớp ví dụ 99%/62%; Bài thực hành Chương 1 (dòng 111–123) khớp mô tả cải biên (LR và DT bằng cross-validation, phân tích lỗi).
- Trích dẫn W24–W29, W17, W19, W20, W25, W26 đối chiếu với ghi chú trong `sources/registry.json`: có mã, URL, ngày truy cập. Riêng W28 lệch (xem non-blocking 1). Chưa mở trực tiếp URL.

## Vấn đề bắt buộc sửa (blocking)
1. **[starter/LAB03-khung.ipynb, ô code đầu tiên (cell-1), dòng `import lab03 as L`] Import không có điều kiện làm hỏng toàn bộ phần [Lớp].** Bằng chứng: ô đầu tiên chạy vòng tìm `lab03.py` rồi `import lab03 as L` mà không bọc `try`. README mục 2 cho phép làm trên Google Colab và chỉ yêu cầu đặt `student-mat.csv` cạnh notebook; README không nói phải tải `lab03.py` cho bản lớp. Nếu thiếu `lab03.py`, hoặc chạy notebook từ thư mục khác, ô đầu báo `ModuleNotFoundError`, và các bước [Lớp] 1–7 không chạy được, trái với yêu cầu "chạy từ đầu đến cuối" của README mục 5. Đề xuất: chuyển `import lab03 as L` và vòng `sys.path` sang ô đầu của phần [Về nhà] (hoặc bọc `try/except` kèm thông báo rõ), và thêm vào README mục 2 và mục 5: bản lớp chỉ cần `student-mat.csv`; bản hoàn chỉnh cần `lab03.py` cạnh notebook.

## Góp ý nên sửa (non-blocking)
1. **[README mục 1 (mục tiêu 1), mục 2 (môi trường / nền tảng), câu báo cáo 1; `sources/registry.json` W28] Trích [W28] cho regularization không khớp ghi chú.** Ghi chú W28 chỉ nói về công thức cập nhật và tốc độ học. Regularization có nguồn ở [S01, Module 1.3] (dòng 56). Đề xuất: bỏ [W28] ở các chỗ nói về điều chuẩn, hoặc cập nhật ghi chú W28 qua `scripts/sources.py`. Cùng lỗi ở `tuan-03.md` mục 5 và 6.
2. **[README mục 1, mục tiêu 1] Vẫn còn "train, dev và test"**, trong khi bài không dùng tập dev; mục 1 cũng đưa "vai trò của tập dev" vào phần ngoài phạm vi. Đề xuất bỏ "dev" khỏi mục tiêu 1.
3. **[README mục 1 và `tuan-03.md` mục 9, bảng thực hành dòng 25–50] Lệch CLO của bước 5.** README gắn bước 5 (quan sát overfitting) với CLO1; bảng lịch thực hành gắn cùng hoạt động với CLO2. Đồng bộ một cách.
4. **[notebook bước 5 và nhiệm vụ 1 `diagnose_fit`] Không nêu "điểm" là Accuracy hay F1.** CV dùng F1 (bước 4), còn `train_and_report` tính `tinh_trang` từ Accuracy. Sinh viên có thể dùng F1 cho `diagnose_fit` và ra kết luận khác. Đề xuất ghi rõ trong bước 5: dùng Accuracy để chẩn đoán, và ghi chú lý do.
5. **[README mục 4, bảng buổi thực hành] Dòng "Kiểm tra tự động (nếu có)" không khớp:** bản lớp không có mã kiểm thử. Dòng 90–100 nên là "Restart & Run All, nộp bản lớp". Bảng còn ghi "9" cho việc chạy notebook, nhưng notebook không có bước 9.
6. **[solution/dap-an-bao-cao.md, câu 1] Dẫn `test_unrestricted_tree_fits_training_data`** là test thuộc `tests/test_optional_pipeline.py` (nhiệm vụ 3, tuỳ chọn). Sinh viên bỏ nhiệm vụ 3 sẽ không có test này. Đề xuất nêu rõ thuộc phần tuỳ chọn, hoặc dẫn đến test trong `test_lab03.py`.
7. **[tests/__pycache__/…pyc] Tệp cache còn trong thư mục bài** (lượt 2, non-blocking 2 chưa xử lý). `conftest.py` đã đặt `sys.dont_write_bytecode`, nhưng tệp cũ vẫn còn. Xoá thư mục này trước khi đánh dấu xong.
8. **[sources/registry.json W25; `tuan-03.md` dòng 100, 114, 192] Ghi chú nguồn chưa đủ.** W25 không ghi dấu phân tách `;` (cần cho `pd.read_csv(sep=";")`). Trong `tuan-03.md`, trích [W26, mục 3.4.4.9.1] nhưng ghi chú W26 chỉ có §3.4.4.9. Nằm ngoài LAB-03 nhưng cùng một đợt sửa.
9. **[dap-an-bao-cao.md mục 1 và câu 3(b); notebook bước 3] Số kỳ vọng còn để trống.** Chấp nhận tạm vì chưa có `student-mat.csv`. Trước khi dùng để chấm tiêu chí C (2,0 điểm), cần số thật từ lần chạy notebook.
10. **[README mục 6, tiêu chí C] Mức Giỏi/Khá còn định tính** ("số liệu từ notebook", "1–2 câu thiếu số liệu"). Đề xuất đếm được: ví dụ số câu báo cáo có số liệu cụ thể, số bước đạt mục 1 của đáp án.
11. **[starter/LAB03-khung.ipynb] Chưa parse JSON bằng công cụ.** Bash bị từ chối trong phiên này nên không chạy được `python -m json.tool`. Đọc thô thấy `"nbformat": 4` và 20 cell, có vẻ hợp lệ. Cần kiểm tra khi có quyền.

## Câu hỏi cho giảng viên (cần con người quyết)
1. `NGUONG = 10` (mặc định) có căn cứ quy chế nào không? Sau khi chốt, ghi tỉ lệ nhãn 1 kỳ vọng vào README và notebook bước 3.
2. Có đưa `G1`, `G2` vào `X` không? Hiện vẫn để sinh viên ghi lựa chọn.
3. Hạn nộp bản hoàn chỉnh; cách nộp (file riêng hay `LAB03-<MaSV>.zip`); nhiệm vụ 3 có cộng điểm khuyến khích không.
4. CLO1 chỉ được đo qua 5 test `diagnose_fit` trong tiêu chí A (6,0 điểm), không có điểm riêng. Chấp nhận, hay tách một tỉ lệ điểm riêng?
5. Với Colab, lớp có phát `lab03.py` cùng notebook không? Điều này quyết định cách sửa blocking 1.
6. Phiên bản scikit-learn, pandas, pytest của học phần (theo đề cương mục 6) để điền README mục 2.
7. `diagnose_fit` và `tinh_trang` dùng Accuracy hay F1? (Liên quan non-blocking 4.)
8. Có chấp nhận đáp án ở trạng thái chưa có số kỳ vọng cho đến khi có `student-mat.csv` không?

## Phạm vi kiểm tra
- Không chạy được (Bash bị từ chối): `scripts/verify.py LAB-03`, `scripts/backlog.py get LAB-03`, `python -m pytest`, kiểm tra JSON của notebook. Vì vậy chưa xác nhận được verify.py có ✗ hay không, và chưa xác nhận 23/23 test đạt.
- Đã đọc trực tiếp: README, starter và solution `lab03.py`, `tests/conftest.py`, notebook khung, `solution/dap-an-bao-cao.md`, `clo.json`, `tuan-03.md` (Ví dụ 3, mục 7, mục 9), `sources/md/S01` (Module 1.3, Câu hỏi tự luận 2, Bài thực hành Chương 1), ghi chú W17–W29 trong `sources/registry.json`.
- Chưa mở trực tiếp các URL W24–W29 để kiểm chứng ngoài registry.

## Phản hồi của tác giả (lượt thử mới)
Căn cứ: "Quyết định thay giảng viên cho LAB-01, 03, 04, 05" (`course-progress.md`, 19/12/2026). Các quyết định do người biên soạn đặt theo uỷ quyền của giảng viên, đã ghi thành khối riêng ở đầu `README.md`; giảng viên có thể đảo bất kỳ mục nào.

**Blocking 1 (đã sửa).** Ô đầu của `starter/LAB03-khung.ipynb` tìm `lab03.py` (`.`, `starter`, `../starter`), import trong `try/except ImportError`; thiếu tệp thì đặt `L = None` và in hướng dẫn (đặt `lab03.py` cạnh notebook, trên Colab tải lên mục Files rồi chạy lại ô). Đã chạy thử ô này trong thư mục tạm: không có `lab03.py` thoát mã 0 và in hướng dẫn; có `lab03.py` thì nạp được `L`. README mục 2, 4A, 4C bước 6, mục 5 và ô Markdown đầu của notebook ghi rõ: bản lớp chỉ cần `student-mat.csv`; `lab03.py` được phát cùng notebook và chỉ cần cho bản hoàn chỉnh. `python -m json.tool` xác nhận notebook là JSON hợp lệ (non-blocking 11).

**Câu hỏi cho giảng viên (đã chốt theo uỷ quyền).**
- Câu 1: `NGUONG = 10` trên thang 0–20 của `G3`, ghi là quy ước của bài (README bước 1, notebook ô đầu và bước 1). Tỉ lệ nhãn kỳ vọng vẫn để `[Cần bổ sung]` vì chưa có `student-mat.csv`.
- Câu 2: bỏ `G1`, `G2`, `G3` khỏi `X`, có giải thích rò rỉ nhãn (README bước 2, notebook bước 2, đáp án dòng 2, rubric C).
- Câu 3: nhiệm vụ 3 tuỳ chọn, không cộng điểm (README nhiệm vụ 3 và ghi chú mục 6). Hạn nộp và cách nộp vẫn chờ giảng viên.
- Câu 4: CLO1 đo qua 5 test `diagnose_fit` trong tiêu chí A và câu báo cáo 1–2, không tách điểm (README mục 1).
- Câu 5: theo blocking 1.
- Câu 6: README mục 2 ghi phiên bản máy biên soạn (Python 3.13, scikit-learn 1.10.0, pandas 3.0.5, numpy 2.5.3, pytest 9.1.1) kèm ghi chú để giảng viên xác nhận.
- Câu 7 và non-blocking 4: dùng F1. `diagnose_fit` không đổi (chỉ so hai số), docstring solution/starter và README ghi "điểm là F1". `train_and_report` thêm khoá `train_f1`, `tinh_trang = diagnose_fit(train_f1, test_f1)`. Notebook bước 5 in F1 train/test. Đáp án câu 1 và dòng bước 5 sửa theo F1.
- Câu 8: số kỳ vọng vẫn để trống đến khi có dữ liệu (non-blocking 9 giữ nguyên).

**Test sau khi đổi chỉ số.** `tests/test_optional_pipeline.py` thêm `train_f1` vào khoá bắt buộc và thêm 2 test: `test_diagnosis_uses_f1` (tinh_trang khớp `diagnose_fit(train_f1, test_f1)`) và `test_tree_overfitting_visible_with_f1` (trên fixture lệch lớp, cây có Accuracy train/test 1,00/0,90 → hop_ly nhưng F1 1,00/0,75 → overfitting). Hai đột biến viết trong `/tmp`: (A) `tinh_trang` dùng Accuracy → 2 test fail; (B) `train_f1` lấy F1 của tập test → 1 test fail. Bộ test bắt buộc (23) không đổi.

**Non-blocking.**
- 1 (W28): bỏ [W28] khỏi README (mục tiêu 1, nền tảng khái niệm, câu báo cáo 1) và đáp án câu 1. `tuan-03.md` và registry nằm ngoài phạm vi lượt này.
- 2 ("dev"): bỏ khỏi mục tiêu 1 và dòng nền tảng khái niệm.
- 3 (CLO bước 5): bước 5 gắn CLO2 theo `tuan-03.md` mục 9; CLO1 đo qua `diagnose_fit` và câu báo cáo 1–2.
- 5: dòng 90–100 sửa thành "Restart & Run All, nộp bản lớp (không có kiểm tra tự động)", cột bước ghi 1–7.
- 6: đáp án câu 1 không còn dẫn `test_unrestricted_tree_fits_training_data`; test minh hoạ được nêu rõ là thuộc phần tuỳ chọn.
- 7: đã xoá `tests/__pycache__`.
- 10: rubric C đếm được (số dòng đạt trên 9 dòng của bảng đáp án mục 1, số câu báo cáo có số liệu), README và đáp án khớp nhau. Thêm ghi chú: có `G1`/`G2` trong `X` thì C tối đa mức Đạt (quy ước của người biên soạn, theo quyết định 2).
- 8, 9: chưa xử lý (8 ngoài lab-03; 9 cần dữ liệu).

**Kết quả chạy.** Solution 30/30 (23 bắt buộc + 7 tuỳ chọn). `LAB_TARGET=starter`: 23/23 test bắt buộc fail, 7/7 tuỳ chọn fail hoặc lỗi. `python scripts/verify.py LAB-03`: PASS, 0 ✗, 1 cảnh báo (4 chỗ `[Cần bổ sung]` còn lại: tỉ lệ nhãn kỳ vọng, hạn nộp ×2, cách nộp).
