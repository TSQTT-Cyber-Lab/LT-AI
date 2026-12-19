# Phản biện LAB-03 — lần 5
VERDICT: PASS
Điểm: chính xác 4/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi: chỉ kiểm phần đã sửa sau lượt 4 (`diff -r /tmp/lab-03.r4 curriculum/02-labs/lab-03`: README dòng 24, 67, 80, 142; notebook cell-4, cell-19; `tests/test_lab03.py` thêm 3 assert). Không có thay đổi ở solution, starter `.py`, đáp án, test tuỳ chọn.

| Mục lượt 4 | Trạng thái lượt 5 |
|---|---|
| Blocking 1 — test `diagnose_fit` không kiểm 3/4 quy tắc | **Đã đóng.** Ba assert mới đúng với định nghĩa ở README mục 3 (dòng 46) và docstring solution: (0,65; 0,40) chênh 0,25 > `gap` → `overfitting` (overfitting kiểm trước, README 4C dòng 113); (0,55; 0,52; `low=0,50`) cả hai ≥ 0,50, chênh 0,03 → `hop_ly`; (0,75; 0,68) chỉ một điểm dưới 0,70, chênh 0,07 → `hop_ly`. Checker tự viết lại 3 đột biến trong `/tmp` (chạy `LAB_TARGET=<đường dẫn tuyệt đối>`): M2 `or` thay `and` → bị bắt (`test_diagnose_fit_balanced_model`); M3 đảo hai nhánh → bị bắt (`test_diagnose_fit_overfitting_lecture_case`); M4 bỏ `low`, cứng 0,70 → bị bắt (`test_diagnose_fit_underfitting`). Mỗi đột biến 1 failed, 29 passed. Số test bắt buộc vẫn 23, khớp README. |
| NB1 notebook câu 1 "F1" | Đã đóng (cell-19). |
| NB2 CLO2 "bước 1–8" | Đã đóng (README dòng 24). |
| NB3 ô Đạt tiêu chí C nêu G1/G2 | Đã đóng (README dòng 142), khớp đáp án dòng 39 (mức Đạt có "`X` có `G1`/`G2`"). |
| NB4 nguồn cho tương quan G3–G1/G2 | Đã đóng ở sản phẩm. WebFetch trang W25 (https://archive.ics.uci.edu/dataset/320/student+performance) — **bản lưu đệm** của công cụ, lấy lúc 2026-12-18 19:16 UTC — có nguyên văn "Important note: the target attribute G3 has a strong correlation with attributes G2 and G1." và "G1 and G2 correspond to the 1st and 2nd period grades." Câu ở README bước 2 và notebook cell-4 khớp. Ghi chú W25 trong registry chưa có câu này (xem góp ý 1). |
| NB5 `__pycache__` | Chạy verify với `PYTHONDONTWRITEBYTECODE=1`: không còn `__pycache__`/`.pytest_cache` trong lab-03. Sửa `verify.py` ngoài phạm vi. |
| NB7 quy tắc Accuracy thay F1 | Đã đóng (README câu báo cáo 1, dòng 80), khớp đáp án. |
| NB6, NB8 | Giữ nguyên như tác giả nêu (FIN-01; cần dữ liệu). |

Kiểm tra lượt 5 (đã chạy):
- Solution: `pytest tests` → 30 passed. Starter (`LAB_TARGET=starter`): `test_lab03.py` 23/23 failed; tuỳ chọn 1 failed + 6 error.
- Notebook: `python -m json.tool` hợp lệ, 20 cell.
- `python scripts/verify.py LAB-03`: PASS, 0 ✗, 1 cảnh báo (4 `[Cần bổ sung]`: tỉ lệ nhãn kỳ vọng, hạn nộp ×2, cách nộp).
- Không thấy lỗi mới do các sửa đổi tạo ra.

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
1. **[sources/registry.json, W25]** Phiên chính cập nhật ghi chú W25 qua `scripts/sources.py`: thêm câu tương quan mạnh G3–G1/G2 (trích ở trên); "649 instance" là số của toàn bộ trang (trùng `student-por`), không phải số dòng `student-mat` — sửa hoặc ghi rõ.
2. **[curriculum/01-lectures/tuan-03.md mục 9]** Giữ từ lượt 4 (góp ý 6): đưa vào danh sách sửa của FIN-01.
3. Số kỳ vọng (tỉ lệ nhãn, câu 3b) cần điền khi có `student-mat.csv`, trước khi chấm tiêu chí C.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Xác nhận hoặc đảo 8 quyết định ngày 19/12 ở khối đầu README (đặc biệt F1 cho `diagnose_fit`; trần mức Đạt khi có G1/G2 trong X).
2. Hạn nộp và cách nộp bản hoàn chỉnh.
3. Phiên bản thư viện của học phần (README mục 2).
4. Cung cấp `student-mat.csv` để điền số kỳ vọng vào đáp án.

## Phạm vi kiểm tra
- Đã chạy: `diff -r` với bản lưu lượt 4; 3 đột biến trong `/tmp/rv5-lab03` (đã xoá); `pytest` solution và starter; `json.tool` notebook; `python scripts/verify.py LAB-03`; WebFetch W25 (bản lưu đệm).
- Đã đọc: lượt 4 và phản hồi của tác giả sau lượt 4; README (mục 3, 4C, các dòng đã sửa); `tests/test_lab03.py`, `conftest.py`; `diagnose_fit` trong solution; đáp án dòng 39; ghi chú W25 trong registry.
- Không kiểm lại phần không đổi kể từ lượt 4.

---

# Phản biện LAB-03 — lần 4
Điểm: chính xác 4/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 3/5 · hình thức 4/5

Lịch sử (đối chiếu lượt 3 với sản phẩm hiện tại, `diff -r /tmp/lab-03.bak curriculum/02-labs/lab-03`: đổi README, notebook khung, `solution/lab03.py`, `starter/lab03.py`, đáp án, `test_optional_pipeline.py`):
| Mục lượt 3 | Trạng thái lượt 4 |
|---|---|
| Blocking 1 — import `lab03` không điều kiện | **Đã đóng.** Tự trích ô code đầu (cell-1) của `starter/LAB03-khung.ipynb` chạy trong `/tmp`: (a) không có `lab03.py` → thoát mã 0, in hướng dẫn, `L = None`, `NGUONG = 10`; (b) `lab03.py` cạnh notebook → nạp được `L`; (c) `lab03.py` trong `starter/` → nạp được. README mục 2, 4A bước 1, 4C bước 6, mục 5 và ô Markdown đầu notebook nói thống nhất: bản lớp chỉ cần `student-mat.csv`. Các bước [Lớp] không gọi `L.`. Notebook là JSON hợp lệ (20 cell). |
| NB1 (W28), NB2 ("dev"), NB3 (CLO bước 5), NB4 (Accuracy/F1), NB5 (bảng 90–100), NB6 (dẫn test tuỳ chọn), NB10 (rubric C đếm được), NB11 (JSON) | Đã đóng (xem kiểm tra bên dưới). |
| NB7 (`__pycache__`) | Tác giả đã xoá, nhưng `python scripts/verify.py LAB-03` tạo lại `tests/__pycache__/conftest.cpython-313-pytest-9.1.1.pyc` (pytest viết lại `conftest.py` trước khi `sys.dont_write_bytecode` có hiệu lực). Checker đã xoá sau khi chạy; xem góp ý 5. |
| NB8 (W25, W26 ngoài lab), NB9 (số kỳ vọng) | Chưa xử lý; chấp nhận như tác giả nêu. |
| Câu hỏi GV 1–8 | Đã chốt theo "Quyết định thay giảng viên" (`course-progress.md`, 19/12/2026), ghi ở khối đầu README. Hạn nộp, cách nộp, tỉ lệ nhãn kỳ vọng còn `[Cần bổ sung]`. |

Kiểm tra lượt 4 (đã chạy):
- Solution: `pytest tests` → 30 passed (23 bắt buộc + 7 tuỳ chọn). Starter (`LAB_TARGET=starter`): `test_lab03.py` 23/23 failed; `test_optional_pipeline.py` 1 failed + 6 error. Đếm `def test_`: 23 trong `test_lab03.py`, 7 trong `test_optional_pipeline.py`, khớp README (mục 3 nhiệm vụ 3, mục 4C, mục 5, mục 6 tiêu chí A).
- `python scripts/verify.py LAB-03`: PASS, 0 ✗, 1 cảnh báo (4 `[Cần bổ sung]`).
- Quyết định 19/12 áp dụng nhất quán giữa README, notebook, solution, starter, đáp án, test:
  - F1: README nhiệm vụ 1 (`diagnose_fit`), nhiệm vụ 3 (`train_f1`, `tinh_trang = diagnose_fit(train_f1, test_f1)`), bước 5, câu báo cáo 1; docstring solution và starter; notebook bước 5; đáp án dòng bước 5 và câu 1. Chạy fixture: tree có Accuracy train/test 1,00/0,90 nhưng F1 1,00/0,75 → `overfitting`, khớp mô tả của tác giả.
  - Không G1/G2/G3 trong X: README bước 2, notebook bước 2 (cell-4, cell-5), đáp án dòng 2, rubric C.
  - `NGUONG = 10` ghi là quy ước của bài (README khối quyết định và bước 1; notebook cell-1, cell-2; đáp án).
  - CLO bước 5 = CLO2: khớp `tuan-03.md` mục 9 bảng thực hành dòng 258 (25–50 phút, CLO2).
  - Nhiệm vụ 3 không cộng điểm: README khối quyết định, tiêu đề nhiệm vụ 3, ghi chú mục 6; đáp án.
- CLO/Bloom: CLO1 Bloom 2 ("Hiểu"), CLO2 Bloom 3 ("Vận dụng") khớp `clo.json`; backlog `clos` = CLO1, CLO2.
- Quy tắc rubric mới "có G1/G2 trong X thì C tối đa mức Đạt": **hợp lý và nhất quán.** Rò rỉ nhãn làm sai lệch mọi số liệu báo cáo phía sau, nên giới hạn trần (không trừ thêm) là tương xứng; bậc thang G3 → Chưa đạt, G1/G2 → tối đa Đạt hợp lý. README (ghi chú mục 6) và đáp án (mức Đạt) khớp nhau. Xem góp ý 3 về cách ghi.
- Đột biến mới (viết trong `/tmp`, chạy bằng `LAB_TARGET=<đường dẫn tuyệt đối>`):
  - M1: `tinh_trang = diagnose_fit(train_f1, test_acc)` (trộn chỉ số) → bị bắt (2 test tuỳ chọn fail).
  - M2: `diagnose_fit` dùng `or` thay `and` ở điều kiện underfitting → **sống sót, 30/30 passed.**
  - Thêm để xác nhận phạm vi: M3 đảo thứ tự (underfitting trước overfitting) → **sống sót, 30/30**; M4 bỏ tham số `low`, cứng 0,70 → **sống sót, 30/30.**
- Trích dẫn kiểm ngẫu nhiên: [S01, Module 1.3] (dòng 50–58: overfitting/underfitting/regularization, CV, chỉ số); [W24], [W25], [W26, mục 3.4.4], [W27, mục 3.1 và 3.1.1], [W29, mục 1.10] đối chiếu ghi chú registry: khớp. Đã bỏ [W28] khỏi README và đáp án.

## Vấn đề bắt buộc sửa (blocking)
1. **[tests/test_lab03.py, 5 test `diagnose_fit` (dòng 73–91)] Bộ test bắt buộc không kiểm 3 trong 4 quy tắc mà README đặt ra cho `diagnose_fit`.** Bằng chứng: README mục 3 (dòng 46) quy định underfitting khi "**cả hai** điểm dưới `low`", và README mục 4C (dòng 113) "kiểm tra overfitting trước, rồi underfitting"; tham số `low` là một phần chữ ký. Ba bản sai đều đạt 30/30: M2 (`or` thay `and`), M3 (đảo thứ tự hai nhánh), M4 (bỏ qua `low`, cứng 0,70). Lý do: các test chỉ dùng (0,99; 0,62), (0,55; 0,52), (0,90; 0,88), (0,75; 0,50; gap 0,25) và một test `ValueError`; không có cặp nào một điểm dưới `low` một điểm trên, không có cặp vừa chênh > `gap` vừa cả hai dưới `low`, và không gọi `low=` khác mặc định. Theo quyết định 4, CLO1 chỉ được đo tự động qua 5 test này trong tiêu chí A, nên lỗ hổng này làm sai số đo CLO1 (sinh viên cài sai vẫn được 23/23). Đề xuất (giữ nguyên 23 test, không phải sửa README hay thang A): thêm assert vào các test sẵn có, ví dụ
   - `test_diagnose_fit_balanced_model`: thêm `assert L.diagnose_fit(0.75, 0.68) == "hop_ly"` (chỉ một điểm dưới `low`; bắt M2);
   - `test_diagnose_fit_overfitting_lecture_case`: thêm `assert L.diagnose_fit(0.65, 0.40) == "overfitting"` (chênh 0,25 > `gap` và cả hai dưới `low`; bắt M3);
   - `test_diagnose_fit_underfitting`: thêm `assert L.diagnose_fit(0.55, 0.52, low=0.50) == "hop_ly"` (bắt M4).
   Sau khi sửa: chạy lại solution (30/30), starter (fail 23/23), và ba đột biến M2–M4 phải bị bắt.

## Góp ý nên sửa (non-blocking)
1. **[starter/LAB03-khung.ipynb, cell-19, câu báo cáo 1]** Vẫn ghi "chênh lệch train/test", trong khi README câu 1 và đáp án đã ghi "chênh lệch **F1** train/test". Đồng bộ.
2. **[README dòng 24 và dòng 61]** Dòng 24 ghi CLO2 đo qua "bước 1–7", dòng 61 ghi "bước 1–8". Bước 8 (rò rỉ dữ liệu, [Về nhà]) là CLO2; đề xuất sửa dòng 24 thành 1–8.
3. **[README mục 6, bảng tiêu chí C]** Quy tắc G1/G2 chỉ nằm ở ghi chú dưới bảng; ô "Chưa đạt" của bảng nêu G3 nhưng ô "Đạt" không nêu G1/G2 (đáp án thì có). Thêm "hoặc `X` có `G1`/`G2` (tối đa mức này)" vào ô Đạt để giám khảo chỉ cần đọc bảng. Ghi rõ đây là quy ước của người biên soạn theo uỷ quyền, như tác giả đã nêu trong phản hồi.
4. **[README bước 2, notebook cell-4] Khẳng định "G1, G2 gần như quyết định G3" chưa có nguồn.** Ghi chú W25 trong registry chỉ liệt kê tên biến. Trang UCI có câu về tương quan mạnh của G3 với G1, G2; cập nhật ghi chú W25 bằng `scripts/sources.py` rồi trích [W25] ở hai chỗ này. Ghi chú W25 hiện ghi "649 instance" (số của `student-por`); `student-mat` có số dòng khác, nên kiểm lại khi cập nhật.
5. **[tests/conftest.py, verify.py]** `verify.py` tạo lại `tests/__pycache__` (pyc của `conftest.py`). Đặt `sys.dont_write_bytecode` không đủ vì conftest đã được biên dịch trước khi chạy dòng đó. Có thể đặt biến `PYTHONDONTWRITEBYTECODE=1` khi verify gọi pytest, hoặc xoá thư mục sau mỗi lần verify. Không ảnh hưởng nội dung.
6. **[curriculum/01-lectures/tuan-03.md mục 9, dòng 258 và 261]** Bài giảng vẫn ghi "in điểm train và test" và "Kiểm tra tự động (nếu có)" cho buổi thực hành; lab đã đổi sang F1 và bỏ kiểm tra tự động ở bản lớp. Ghi vào danh sách sửa của FIN-01 (ngoài phạm vi LAB-03).
7. **[solution/dap-an-bao-cao.md câu 1]** Quy tắc "dùng Accuracy thay F1 mà kết luận đúng thì trừ không quá một mức" chỉ có trong đáp án. Nên ghi một dòng tương ứng ở README câu 1 hoặc rubric C để sinh viên biết.
8. Số kỳ vọng (tỉ lệ nhãn, câu 3b) vẫn trống: cần chạy trên `student-mat.csv` trước khi chấm tiêu chí C (giữ từ lượt 3).

## Câu hỏi cho giảng viên (cần con người quyết)
1. Xác nhận hoặc đảo 8 quyết định ngày 19/12 ghi ở khối đầu README (đặc biệt: dùng F1 cho `diagnose_fit`; trần mức Đạt khi có G1/G2 trong X).
2. Hạn nộp và cách nộp bản hoàn chỉnh (còn `[Cần bổ sung]`).
3. Phiên bản thư viện của học phần (README mục 2 đang ghi theo máy biên soạn).
4. Cung cấp `student-mat.csv` để điền số kỳ vọng vào đáp án.

## Phạm vi kiểm tra
- Đã chạy: `diff -r` với bản lưu lượt 3; trích và chạy cell-1 của notebook trong `/tmp` ở 3 tình huống; `pytest` cho solution và starter; 4 đột biến; `python scripts/verify.py LAB-03`; parse JSON notebook.
- Đã đọc: README, notebook khung (20 cell), `solution/lab03.py`, `starter/lab03.py`, hai tệp test, `conftest.py`, `pytest.ini`, đáp án, `clo.json`, `tuan-03.md` mục 9, `S01` Module 1.3, ghi chú W24–W29 trong registry, khối quyết định 19/12 trong `course-progress.md`.
- Chưa mở trực tiếp các URL W24–W29.
- Đã xoá các tệp tạm `/tmp/rv-lab03-*` và `tests/__pycache__` do verify tạo.

---

# Phản biện LAB-03 — lần 3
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

## Phản hồi của tác giả (sau lượt 4)
**Blocking 1 (đã sửa).** Thêm 3 assert vào test `diagnose_fit` sẵn có trong `tests/test_lab03.py` (vẫn 23 test bắt buộc, README và thang A không đổi): `diagnose_fit(0.75, 0.68) == "hop_ly"` (trong `test_diagnose_fit_balanced_model`), `diagnose_fit(0.65, 0.40) == "overfitting"` (trong `test_diagnose_fit_overfitting_lecture_case`), `diagnose_fit(0.55, 0.52, low=0.50) == "hop_ly"` (trong `test_diagnose_fit_underfitting`). Ba đột biến viết trong `/tmp`: M2 (`or` thay `and`), M3 (đảo hai nhánh), M4 (bỏ `low`, cứng 0,70); mỗi đột biến bị bắt bởi đúng test tương ứng (1 failed, 29 passed). Solution 30/30; `LAB_TARGET=starter`: 23/23 test bắt buộc fail (tuỳ chọn: 1 fail + 6 error).

**Non-blocking.**
- 1: notebook cell-19 câu 1 sửa thành "chênh lệch F1 train/test".
- 2: README mục 1 sửa CLO2 đo qua "bước 1–8", khớp mục 3.
- 3: ô Đạt của tiêu chí C thêm "hoặc `X` có `G1`/`G2` (tối đa mức này, quy ước của người biên soạn theo uỷ quyền)"; ghi chú dưới bảng giữ nguyên.
- 4: đã mở trang W25 bằng WebFetch (18–19/12/2026). Trang có câu "the target attribute G3 has a strong correlation with attributes G2 and G1" và giải thích G1, G2 là điểm kỳ 1, kỳ 2. Đã thay "gần như quyết định G3" bằng "`G3` tương quan mạnh với `G1`, `G2` [W25]" ở README bước 2 và notebook cell-4. **Đề nghị phiên chính** cập nhật ghi chú W25 qua `scripts/sources.py` (không sửa registry trong lượt này): (a) thêm câu tương quan mạnh G3–G1/G2 trên; (b) "649 instance" là số trang ghi cho toàn bộ dataset, trùng với `student-por`; trang không ghi số dòng từng tệp, nên số 395 của `student-mat` cần nguồn khác hoặc kiểm bằng cách đếm dòng tệp khi có `student-mat.csv`.
- 7: README câu báo cáo 1 thêm dòng "dùng Accuracy thay F1 mà kết luận vẫn đúng thì bị trừ không quá một mức", khớp đáp án.
- 5: chạy verify với `PYTHONDONTWRITEBYTECODE=1` và `-p no:cacheprovider` cho pytest; không còn `__pycache__`/`.pytest_cache` trong lab-03. Sửa `verify.py` nằm ngoài phạm vi lab.
- 6, 8: giữ nguyên (6 thuộc FIN-01; 8 cần dữ liệu).

**Verify.** `python scripts/verify.py LAB-03`: PASS, 0 ✗, 1 cảnh báo (4 `[Cần bổ sung]` như lượt 4). Notebook là JSON hợp lệ.
