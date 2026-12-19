# Phản biện LAB-04 — lần 3
VERDICT: REVISE
Điểm: chính xác 4/5 · căn chỉnh 4/5 · sư phạm 3/5 · đánh giá 3/5 · hình thức 4/5

Phạm vi đọc (lần 3): `curriculum/02-labs/lab-04/README.md` (toàn bộ), `starter/lab04.py` (toàn bộ), `starter/LAB04-khung.ipynb` (17 cell), `solution/lab04.py` (toàn bộ), `tests/test_lab04.py`, `tests/test_optional_selection.py`, `tests/conftest.py`, `curriculum/01-lectures/tuan-04.md` (mục 3.3–3.4, 4 Ví dụ 1–3, 9), `curriculum/00-syllabus/clo.json`, `sources/registry.json` (W27, W28, W30–W37), `sources/md/S01-giao-trinh-lap-trinh-ai.md` (Module 1.3, Module 2.1, Bài thực hành Chương 2), `templates/lab.md`.

Kiểm tra đã chạy và giới hạn:
- `python scripts/verify.py LAB-04`: PASS, 0 lỗi, 1 cảnh báo (còn 10 đánh dấu `[Cần bổ sung…]`, tăng từ 9 ở lượt 2). Cảnh báo này không chặn.
- Solution: verify.py báo 30 passed (26 bắt buộc, 4 tuỳ chọn). Tôi đối chiếu lại đếm test: nhiệm vụ 1 có 14 test, nhiệm vụ 2 có 12 test, tổng 26. Khớp README.
- Starter: CHƯA chạy pytest. Hai lệnh Bash (có và không có `LAB_TARGET=starter`) bị từ chối quyền trong phiên này. Kết luận về starter là suy luận tĩnh: 9 hàm đều `raise NotImplementedError`.
- Notebook: CHƯA thực thi, và CHƯA kiểm bằng `nbformat.validate` (module không được cài trong môi trường). Kiểm cấu trúc bằng `json` thì được: nbformat 4.5, 17 cell, mọi cell có `id` và không trùng, mọi code cell có `execution_count: null` và `outputs: []`, kernelspec python3. Các cell được ghi thành một dòng mỗi cell, không thụt lề kiểu Jupyter. JSON hợp lệ nhưng diff khó đọc (xem N8).
- Trích dẫn kiểm ngẫu nhiên: S01 Module 2.1 (dòng 129–131: perceptron, ReLU, Sigmoid, Softmax, backprop) khớp; S01 Chương 2 Bài thực hành (dòng 217: CNN đạt tối thiểu 75% trên tập kiểm thử) khớp; S01 Module 1.3 (dòng 50–56: overfitting, regularization) khớp. W27, W30, W33, W34, W36, W37, W35 khớp với ghi chú registry. Lưu ý: chỉ đối chiếu ghi chú registry, chưa mở lại trang web gốc. Chưa kiểm nội dung W17, W18, W26 (README dòng 15, 16, 12).
- Kiểm số học Ví dụ 1 và 2 (LEC-04): z = 2·0,5 − 1·1,5 + 0,5 = 0; f'(0) = −6; w1 = 0,6. Chuỗi kích thước 28→24→12→8→4 đúng. Test `conv_output_size(26, 2, stride=2) == 13` đúng theo công thức.

## Trạng thái các blocking lượt 2

| # | Nội dung lượt 2 | Trạng thái lượt 3 |
|---|---|---|
| B1 | README dòng 48 và bước 7 mâu thuẫn về quy tắc tập kiểm thử | Một phần. Dòng 48 và bước 7 đã thống nhất theo phương án (a) "đánh giá một lần" và rubric C đã khớp. Còn mâu thuẫn mới ở mức quy trình, xem B1 bên dưới. |
| B2 | Notebook Phần G dùng `test_loader` | Đã xử lý. Cell-15 dùng `val_loader`; cell-8, README dòng 49 khớp. |
| B3 | Gợi ý `key=` của `best_epoch_by_validation` | Đã xử lý. Starter `lab04.py` dòng 114–122 không còn câu "Gợi ý". |

Blocking lượt 1 còn mở: starter lộ cơ chế của `softmax_probs` (xem B2 bên dưới). Lượt 1 đánh dấu việc này "sửa một phần".

## Vấn đề bắt buộc sửa (blocking)

B1. **[README.md dòng 48, 82; LAB04-khung.ipynb cell-0, cell-12, cell-13] Quy trình chạy notebook vẫn kích hoạt Phần F trước khi chốt cấu hình.**
   Bằng chứng:
   - Bước 7 (README dòng 82) yêu cầu "hoàn thiện các TODO và chạy Restart & Run All", rồi mới "Chốt số epoch… Sau đó chạy Phần F đúng một lần". Restart & Run All thực thi cả cell-13 (Phần F), vì cell-13 không có điều kiện chặn. Sinh viên làm đúng hướng dẫn sẽ đánh giá trên tập kiểm thử trước khi chốt số epoch.
   - Cell-0 cũng yêu cầu "chạy notebook từ đầu đến cuối (Restart & Run All)". Cell-12 viết "Chỉ chạy đúng một lần, sau khi đã chốt số epoch".
   - Bước 7 còn cho phép chạy lại: "Nếu lỡ chạy lại Phần F, ghi rõ trong báo cáo". Câu này mâu thuẫn với "đúng một lần" ở dòng 48 và cell-12.
   Đây là đúng loại mâu thuẫn B1 của lượt 1, chỉ chuyển sang chỗ khác. Mục tiêu tiêu chí B và C (không dùng tập kiểm thử để chọn cấu hình) không được bảo đảm nếu hướng dẫn chạy theo thứ tự đã viết.
   Đề xuất: (1) Trong bước 7 và cell-0, hướng dẫn chạy đến hết Phần E khi phát triển (chạy từng ô, hoặc Run All Above đến cell-11); chỉ Restart & Run All ở lần nộp cuối, sau khi chốt. (2) Thêm điều kiện chặn vào cell-13, ví dụ biến `RUN_TEST = False` đặt ở cell-9 và chỉ đổi thành `True` khi chốt, hoặc ghi rõ trong cell-12. (3) Bỏ câu "Nếu lỡ chạy lại Phần F…" hoặc viết lại: nếu chạy lại thì phải ghi số lần chạy trong báo cáo Phần H và không được sửa cấu hình theo kết quả. Lựa chọn (a) hay (b) là quyết định của giảng viên (xem Câu hỏi 3). Dù chọn phương án nào, ba chỗ trên phải nói cùng một điều.

B2. **[starter/lab04.py dòng 74; README.md dòng 34, 76] Starter vẫn nêu cơ chế ổn định số của `softmax_probs`, và README mâu thuẫn với chính nó.**
   Bằng chứng: docstring starter dòng 74 viết "Trừ max của từng dòng trước khi lấy exp để tránh tràn số". Đây chính là bước thiết kế then chốt của lời giải (solution dòng 95). README dòng 34 cũng viết "Phải ổn định số: trừ max của từng dòng trước khi lấy exp". Nhưng README dòng 76 lại yêu cầu "tự tìm cách ổn định số". Lượt 1 (blocking 2) yêu cầu không lộ lời giải, và việc này chưa xong ở `softmax_probs`. Hàm `cross_entropy_from_logits` (starter dòng 85) đã làm đúng: "tự tìm cách tính ổn định số".
   Đề xuất: bỏ cụm "Trừ max của từng dòng trước khi lấy exp" ở starter dòng 74, thay bằng "phải ổn định số (xem mục 4 của README)". Ở README dòng 34, bỏ cụm "trừ max của từng dòng trước khi lấy exp". Giữ nguyên dòng 76 và tên test `test_softmax_stable_for_large_logits` để sinh viên vẫn phải tự tìm cách.

## Góp ý nên sửa (non-blocking)

N1. **[starter/lab04.py dòng 96, 105; README.md dòng 78–79] Gợi ý `model.train()`/`model.eval()` vẫn còn (N2 lượt 1, chưa xử lý).** Rubric B (README dòng 98, mức Khá và Đạt) chấm đúng việc "thiếu `model.eval()`/`model.train()`", nên gợi ý trong docstring làm mất tác dụng của tiêu chí này. Đề xuất: giữ ở docstring hàm bằng một câu chung "đặt chế độ của mô hình đúng với huấn luyện hoặc đánh giá", bỏ ở README bước 4.

N2. **[tests/test_lab04.py dòng 191–201] Test "không tạo gradient khi evaluate" vẫn yếu (N3 lượt 1, chưa xử lý).** `p.grad is None` đúng ngay cả khi `evaluate` không gọi `backward()`, nên không phát hiện được việc quên `torch.no_grad()`. Đề xuất: bọc `loss_fn` trong test để ghi `torch.is_grad_enabled()` lúc `evaluate` gọi nó, và assert giá trị đó là `False`. Đây là chỗ tiêu chí B "evaluate không tạo gradient" cần test thật.

N3. **[curriculum/02-labs/lab-04/ .pytest_cache/, tests/__pycache__/, solution/__pycache__/] Artefact còn trong thư mục sản phẩm (N4 lượt 1, chưa xử lý).** Xoá trước khi đóng gói, hoặc thêm `.gitignore`.

N4. **[starter/LAB04-khung.ipynb cell-4 so với cell-5; README.md dòng 45] Phần B không khớp.** Markdown cell-4 yêu cầu "chọn x, w, b sao cho z = −3". Cell-5 đã đặt sẵn `x=[-3], w=[1], b=0`. TODO trong cell-5 đã đúng (chỉ cần thêm bộ z = 2). Đề xuất: sửa markdown cell-4 thành "kiểm tra bộ đã đặt sẵn cho z = −3, rồi tự chọn bộ cho z = 2".

N5. **[README.md dòng 53–61] Bảng thời gian vẫn chưa đo (N8 lượt 2).** Dòng 53 nêu "các khối thời gian giữ theo LEC-04 mục 9" và sau đó sắp lại nội dung. Đề xuất: đổi thành "khung thời gian tham khảo, chưa đo" và ghi rõ đây là điều chỉnh so với LEC-04.

N6. **[curriculum/01-lectures/tuan-04.md dòng 132] Ngoài phạm vi LAB-04 nhưng còn mở (N9 lượt 2).** Header Ví dụ 1 vẫn ghi `[W28]`, trong khi ghi chú registry của W28 nói về SGD, không nói về perceptron. Chuyển người phụ trách LEC-04.

N7. **[curriculum/02-labs/lab-04/ — README.md dòng 10, 17, 34, 35, 37, 88, 106; solution dòng 8, 102, 139] Số chỗ thiếu nguồn.** Verify báo 10 đánh dấu `[Cần bổ sung…]` trên toàn thư mục bài (lượt 2: 9). Đây là hệ quả đúng nguyên tắc "không tự điền", nhưng cần giảng viên hoặc `sources.py add` xử lý trước khi phát đề. Các số dòng README là theo lượt 3; kiểm lại trước khi sửa.

N8. **[starter/LAB04-khung.ipynb] Định dạng JSON.** Cell được ghi thành một dòng mỗi cell, không thụt lề kiểu Jupyter. Jupyter đọc được. Nhưng `git diff` khó đọc và khó duyệt bằng mắt. Đề xuất: lưu lại bằng `nbformat.write` hoặc `json.dump(indent=1)`, và chạy `nbformat.validate` khi có môi trường.

N9. **[README.md dòng 82] Nên thêm bước chạy kiểm tra trước khi phát đề.** Hiện chưa có bằng chứng starter chạy được (test báo NotImplementedError là kỳ vọng). Sau khi sửa B1 và B2, cần chạy: `LAB_TARGET=starter` pytest (kỳ vọng fail đúng nghĩa trước khi làm), và Restart & Run All sau khi điền TODO bằng solution, để kiểm tra đồ thị và Phần F không lỗi (xem N10 lượt 2).

## Câu hỏi cho giảng viên (cần con người quyết)

1. **Quy tắc tập kiểm thử (B1).** Xác nhận phương án (a): Phần F chạy đúng một lần, không điều chỉnh sau kết quả. Lượt 3 coi phương án này là mặc định. Dù chọn (a) hay (b), cần quyết: có cho phép chạy lại Phần F không, và nếu có thì ghi thế nào trong báo cáo.
2. **Điều kiện chặn Phần F trong notebook.** Giảng viên có đồng ý dùng biến cờ (ví dụ `RUN_TEST = False`) để ngăn chạy nhầm trong Restart & Run All không?
3. **Bản "trên lớp" có được chấm không** (README dòng 85–87)? Nếu có, tiêu chí nào áp dụng? Đồng bộ với LEC-04 dòng 260–261 (đang yêu cầu ghi accuracy kiểm thử và thu notebook trong buổi lớp).
4. **Chấm tiêu chí C khi accuracy 70–74,9%** (README dòng 106).
5. **Cộng điểm nhiệm vụ 3** (README dòng 105). Hiện để trống.
6. **Hạn nộp, cách nộp, và phiên bản PyTorch/torchvision** (README dòng 17, 63, 88). Vẫn là placeholder.
7. **Môi trường kiểm thử trước khi phát đề.** Giảng viên có máy hoặc Colab để chạy `LAB_TARGET=starter` pytest, chạy notebook, và đo thời gian mỗi epoch trên CPU không (README dòng 111)?

## Điều kiện để PASS ở lượt sau
- B1 và B2 được sửa theo đề xuất, hoặc giảng viên chọn phương án khác bằng văn bản.
- Chạy `LAB_TARGET=starter python -m pytest curriculum/02-labs/lab-04/tests -q` và ghi kết quả (kỳ vọng: 26 test bắt buộc không đạt đúng nghĩa trước khi làm).
- Chạy Restart & Run All notebook sau khi điền TODO bằng solution, không lỗi, và Phần F chỉ chạy khi có cờ cho phép.
- `python scripts/verify.py LAB-04` không có ✗ (hiện đạt).

## Phản hồi của tác giả (lượt thử mới)

Căn cứ: quyết định thay giảng viên ngày 2026-12-19 (`course-progress.md`, mục LAB-04).

- **B1 (phương án a, đánh giá kiểm thử đúng một lần).** Notebook cell-9 thêm cờ `DA_CHOT_EPOCH = False` (đổi bằng tay). Cell-13 (Phần F): cờ `False` thì in cảnh báo và bỏ qua; cờ `True` và chưa có `ket_qua_kiem_thu.json` thì đánh giá một lần và ghi tệp; tệp đã có thì chỉ đọc lại, không đánh giá thêm, cảnh báo nếu `EPOCHS` khác lúc đánh giá. Cell-0, cell-8, cell-12, README mục 3 (Phần F) và bước 7 (a–d: phát triển, chốt, đánh giá một lần, không xoá tệp) nói cùng một quy trình; Restart & Run All lúc phát triển không chạm tập kiểm thử. Bỏ câu "Nếu lỡ chạy lại Phần F…". Đã mô phỏng logic cell-13 với hàm `evaluate` giả qua 4 lần chạy (cờ False, True, True, True với EPOCHS khác): `evaluate` chỉ được gọi 1 lần. Mục 5 thêm `ket_qua_kiem_thu.json` vào sản phẩm nộp; rubric C (Giỏi) đối chiếu tệp này.
- **B2 (gợi ý trừ max).** Starter `softmax_probs` chỉ còn mục tiêu: logits rất lớn không sinh inf/nan (xem mục 4 README). README dòng 34 bỏ cụm "trừ max…", thay bằng mục tiêu ổn định số; bước 4 giữ "tự tìm cách ổn định số". Solution không đổi.
- **Câu hỏi 3–5 (theo quyết định).** Bản trên lớp nộp để theo dõi tiến độ, không chấm riêng (mục 3 bảng thời gian, mục 5, ghi chú rubric). Accuracy 70–74,9% chấm tiêu chí C theo chất lượng phân tích: mức Khá nếu phân tích đầy đủ có căn cứ, mức Đạt nếu chung chung; mức Giỏi cần ≥ 75%. Bỏ đánh dấu `[Cần bổ sung…]` về cách chấm C (còn 9 đánh dấu). Nhiệm vụ 3 tuỳ chọn, không cộng điểm khuyến khích.
- **Lệch với LEC-04.** README mục 3 thêm "Ghi chú lệch với LEC-04" (tuan-04.md mục 9, dòng 260–261: ghi accuracy kiểm thử trong buổi lớp, thu notebook cuối buổi) và nêu để sửa trong FIN-01; không sửa bài giảng.
- **N1.** Bỏ gợi ý đặt chế độ huấn luyện/đánh giá ở README bước 4; docstring starter chỉ còn câu chung "chế độ của mô hình phải đúng với việc huấn luyện/đánh giá".
- **N2.** `test_evaluate_does_not_update_weights_or_create_grads` bọc `loss_fn` để ghi `torch.is_grad_enabled()` và `logits.requires_grad` lúc `evaluate` tính loss, assert đều False. Số test bắt buộc vẫn 26.
- **N3.** Đã xoá `.pytest_cache` và các `__pycache__` trong thư mục bài.
- **N4.** Markdown cell-4 sửa: kiểm tra bộ đặt sẵn cho z = −3, rồi tự chọn bộ cho z = 2.
- **N5.** Bảng thời gian ghi rõ là khung tham khảo, chưa đo, và là điều chỉnh so với LEC-04.
- **N8.** Notebook lưu lại bằng `json.dump(indent=1)`, `source` dạng danh sách dòng như Jupyter; 17 cell, id không trùng, code cell không có output; mọi code cell parse được bằng `ast`. Chưa chạy `nbformat.validate` (không có module).
- **N9.** README mục 7 thêm danh sách kiểm tra bắt buộc trước khi phát đề (pytest solution 30/30, starter 26/26 không đạt, chạy notebook ba lần để kiểm cờ và tệp kết quả, đo thời gian epoch).
- **N6, N7.** Không xử lý trong lượt này: N6 thuộc LEC-04; N7 cần nguồn mới hoặc giảng viên xác nhận.
- **Giới hạn kiểm tra lượt này.** Máy biên soạn không có PyTorch (không được cài gói), nên `verify.py LAB-04` báo ✗ ở bước pytest do `ModuleNotFoundError: torch` khi thu thập test, với cả solution lẫn starter; đây là lỗi môi trường, không phải lỗi mã. `py_compile` của starter, solution, test đều đạt; solution không thay đổi so với lượt 3 (lượt 3 ghi nhận 30/30 trên máy có torch). Cần chạy lại verify trên máy có torch.
