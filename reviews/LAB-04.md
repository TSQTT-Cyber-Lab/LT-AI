# Phản biện LAB-04 — lần 2
VERDICT: REVISE
Điểm: chính xác 4/5 · căn chỉnh 3/5 · sư phạm 3/5 · đánh giá 3/5 · hình thức 4/5

Lượt 1 (VERDICT: REVISE, 4 blocking) được giữ làm căn cứ đối chiếu. Kết quả kiểm tra từng blocking lượt 1 ở mục "Trạng thái blocking lượt 1" bên dưới.

Phạm vi đọc (lần 2): `curriculum/02-labs/lab-04/` (README.md, starter/lab04.py, starter/LAB04-khung.ipynb, solution/lab04.py, tests/test_lab04.py, tests/test_optional_selection.py, tests/conftest.py), `curriculum/01-lectures/tuan-04.md` (mục 9, dòng 240–263 và dòng 132), `curriculum/00-syllabus/clo.json`, `sources/registry.json` (W27, W28, W30–W37), `sources/md/S01-giao-trinh-lap-trinh-ai.md` (Module 2.1, dòng 129–136; Chương 2 Bài thực hành, dòng 208–217).

Kiểm tra đã chạy:
- `python scripts/verify.py LAB-04`: không có ✗. Có 1 cảnh báo: "Không còn đánh dấu '[Cần bổ sung…]' (hiện có 9)". Đây là cảnh báo, không phải lỗi. Số placeholder tăng từ 5 lên 9 vì các chỗ thiếu nguồn được ghi công khai.
- `python -m pytest curriculum/02-labs/lab-04/tests -q` (mặc định trỏ `solution/`): 30 passed (26 bắt buộc, 4 tuỳ chọn).
- `LAB_TARGET=starter python -m pytest ...`: bị từ chối quyền trong phiên này, nên KHÔNG chạy được. Kết luận về starter dưới đây là suy luận tĩnh từ mã (cả 9 hàm starter đều `raise NotImplementedError`).
- Notebook starter không được thực thi (cần tải Fashion-MNIST và điền TODO). Đánh giá notebook dựa trên đọc mã.
- Kiểm trích dẫn ngẫu nhiên (7 mục): W27 (registry: "mục 3.1 k-fold, test set giữ lại"), W30 (requires_grad, .backward(), .grad), W33/W34 (công thức H_out), W36/W37 (ReLU, Sigmoid), S01 Module 2.1 (dòng 131: perceptron, ReLU, Sigmoid, Softmax, autograd), S01 Chương 2 Bài thực hành (dòng 217: đạt tối thiểu 75% trên tập kiểm thử), W32 (xem non-blocking N1).

## Trạng thái blocking lượt 1

| # | Nội dung lượt 1 | Trạng thái lần 2 |
|---|---|---|
| 1 | Thời lượng 100 phút, LEC-04 mục 9 | Đã xử lý phía LAB-04: README dòng 52–63 có bảng phân bổ 5 khối, phương án (b), phần về nhà có thu. Phần còn lại (LEC-04 dòng 261 "thu nộp notebook", dòng 260 "ghi accuracy trên tập kiểm thử" trong lớp) là quyết định của giảng viên, README dòng 112 đã nêu rõ. Không còn là blocking của LAB-04. |
| 2 | Starter lộ lời giải | Phần lớn đã xử lý: `perceptron` (dòng 26) chỉ nêu tên API; `gradient_step` (dòng 39–40) không còn đoạn code; `cross_entropy_from_logits` (dòng 87) chỉ nêu hướng. `best_epoch_by_validation` sửa một phần, còn lại blocking mới B3. |
| 3 | Rubric và assert 75% | Assert đã bỏ (LAB04-khung.ipynb, cell-13 chỉ `print`); rubric C theo bậc (README dòng 99, 104). Phát sinh mâu thuẫn mới ở bước 7, xem blocking B1. |
| 4 | Trích dẫn W27/W28 | Đã xử lý: W28 không còn trong `lab-04/` (đã gỡ khỏi solution dòng 7). W27 chỉ còn ở nguyên tắc "không chọn cấu hình bằng tập kiểm thử", ghi rõ là suy luận. Chỗ thiếu nguồn ghi `[Cần bổ sung tài liệu: …]` (README dòng 10, 34, 35, 37; solution dòng 8, 102, 139). Còn một trích dẫn chưa khớp, xem N1 (W32). |

## Vấn đề bắt buộc sửa (blocking)

B1. **[README.md dòng 48 và dòng 82, bước 7] Quy tắc đánh giá tập kiểm thử mâu thuẫn trong chính README.**
   Bằng chứng: dòng 48 yêu cầu Phần F "đánh giá **một lần** trên tập kiểm thử sau khi đã chốt số epoch". Dòng 82 (bước 7) lại viết: "Nếu Phần F chưa đạt 75%, điều chỉnh tiếp chỉ dựa trên tập kiểm định, và ghi trong báo cáo mọi lần chạy Phần F." Hai câu này không thể cùng đúng. Sinh viên được hướng dẫn chạy lại Phần F sau khi đã thấy kết quả kiểm thử, và việc quyết định điều chỉnh bị kích hoạt bởi kết quả kiểm thử. Điều này trái với tiêu chí B mức Giỏi ("không dùng tập kiểm thử để chọn cấu hình", README dòng 98) và với rubric C ("chốt cấu hình trước khi đánh giá kiểm thử", dòng 99).
   Đề xuất: viết lại bước 7 theo một quy tắc duy nhất. Ví dụ: "Chốt số epoch và cấu hình hoàn toàn trên tập kiểm định. Chạy Phần F đúng một lần. Nếu chưa đạt 75%, ghi kết quả trung thực và phân tích nguyên nhân trong Phần H, không sửa mô hình sau khi xem kết quả kiểm thử." Đồng thời sửa dòng 48 cho khớp. Quy tắc này có thể cần giảng viên xác nhận (xem Câu hỏi 6).

B2. **[starter/LAB04-khung.ipynb, cell-8 (markdown Phần D) và cell-15 (code Phần G)] Notebook dùng tập kiểm thử ngoài Phần F, trái với quy tắc đã nêu.**
   Bằng chứng: cell-8 ghi "Tập kiểm thử chỉ dùng ở Phần F, một lần duy nhất." Nhưng cell-15 (Phần G) chạy `xb, yb = next(iter(test_loader))` để lấy ảnh kiểm thử, và Phần G nằm sau Phần F. Đây là lần dùng tập kiểm thử thứ hai, mâu thuẫn trực tiếp với cell-8 và với README dòng 48.
   Đề xuất: đổi Phần G sang `val_loader` (ảnh kiểm định), hoặc sửa cell-8 và README để nói rõ Phần G dùng ảnh kiểm định. Nếu giữ tập kiểm thử ở Phần G thì phải ghi rõ đây không dùng để chọn cấu hình.

B3. **[starter/lab04.py dòng 123] Gợi ý của `best_epoch_by_validation` vẫn chỉ ra cơ chế lời giải.**
   Bằng chứng: dòng 123 viết "Gợi ý: xem tham số key của hàm min. Hàm cần trả về chỉ số của epoch, không phải giá trị loss." Lượt 1 (blocking 2) yêu cầu bỏ hẳn gợi ý cho hàm này, vì đây là hàm một dòng. Lời giải tham khảo là `min(range(len(history)), key=lambda i: history[i]["val_loss"])` (solution dòng 168). Gợi ý hiện tại chỉ ra đúng `key=` và `min`, nên chưa đạt tiêu chí "starter không lộ lời giải". Lần sửa này là sửa một phần.
   Đề xuất: xoá câu "Gợi ý: …" ở dòng 123. Dòng 119–120 đã nêu đủ ràng buộc (chỉ đọc `val_loss`).

## Góp ý nên sửa (non-blocking)

N1. **[README.md dòng 10] Trích dẫn [W32] chưa khớp (lượt 1, N6, chưa xử lý).** README viết "áp dụng Softmax và hàm mất mát cross-entropy trên logits [W32]". Ghi chú registry của W32 chỉ liệt kê `model(X)`, loss_fn, backward, step, zero_grad, không nhắc Softmax hay logits. Đề xuất: tách thành hai phần. Phần vòng lặp giữ [W31][W32]. Phần Softmax/CE trên logits ghi `[Cần bổ sung tài liệu: …]` hoặc thêm nguồn mới qua `scripts/sources.py add`.

N2. **[starter/lab04.py dòng 52, 98, 107] Gợi ý còn lộ một phần (lượt 1, N11, chưa xử lý).** Dòng 52 gợi ý "dùng phép chia nguyên //". Dòng 98 và 107 nêu sẵn `model.train()` và `model.eval()`. Đây là gợi ý nhỏ, nhưng tiêu chí B mức Giỏi đang chấm đúng các điểm này. Nên bỏ hoặc ghi rõ đây là chủ đích.

N3. **[tests/test_lab04.py dòng 113–117 và 191–201] Test chưa phát hiện được lỗi thường gặp (lượt 1, N12, một phần).** Dòng 113–117 chỉ kiểm tra logits có giá trị ngoài [0,1]; yếu. Dòng 201 kiểm `p.grad is None`, điều này luôn đúng nếu không gọi `backward()`. Vì vậy test không phát hiện được `evaluate` quên `torch.no_grad()`. Đề xuất: bọc `loss_fn` để ghi `torch.is_grad_enabled()` hoặc `requires_grad` của đầu vào trong lúc gọi `evaluate`. Dòng 185–188 đã được cải thiện (so với `nn.CrossEntropyLoss`).

N4. **[curriculum/02-labs/lab-04/] Artefact trong thư mục sản phẩm (lượt 1, N13, chưa xử lý).** Còn `.pytest_cache/`, `tests/__pycache__/`, `solution/__pycache__/`. Xoá trước khi đóng gói, hoặc thêm `.gitignore`.

N5. **[starter/LAB04-khung.ipynb, cell-4 và cell-5 (Phần B)] TODO không có việc để làm.** Markdown yêu cầu "chọn x, w, b sao cho z = -3". Nhưng cell-5 đã có sẵn `x=[-3], w=[1], b=0` (đúng z = -3), còn TODO lại bảo "đổi x, w, b để z = -3". Markdown cũng yêu cầu thử thêm z = 2, nhưng cell-5 chưa có. Đề xuất: để trống x, w, b, hoặc ghi rõ TODO là thêm trường hợp z = 2.

N6. **[starter/LAB04-khung.ipynb, cell-9; README dòng 60, 87] Bản "trên lớp" không chạy được 1 epoch.** README yêu cầu chạy "1 epoch" trong buổi học và nộp bản "chạy đến hết Phần D (1 epoch)". Nhưng cell-9 đặt `EPOCHS = 5` và không có cách chuyển sang 1. Đề xuất: ghi `EPOCHS = 1  # bản lớp; bản về nhà đặt số epoch đã chốt` hoặc thêm hướng dẫn rõ.

N7. **[starter/LAB04-khung.ipynb, cell-12 và cell-16] Báo cáo Phần H không hỏi về ngưỡng 75%.** Phần F ghi kết quả đạt/chưa đạt "được ghi trong báo cáo Phần H", nhưng 4 câu hỏi ở cell-16 không hỏi điều này. Đề xuất: thêm vào câu 1 "so với ngưỡng 75%: đạt hay chưa đạt".

N8. **[README.md dòng 53–61] Bảng phân bổ thời gian chưa đo và có chỗ không khớp LEC-04 mục 9.** README nói "Các khối thời gian giữ theo LEC-04 mục 9", nhưng nội dung từng khối đã được sắp lại (ví dụ: LEC-04 đặt vòng lặp huấn luyện ở 35–60, bảng này đặt Softmax/CE/build_cnn ở 35–60 và vòng lặp ở 60–85). README đã nói "nội dung từng khối được sắp lại", nên đây là góp ý về cách diễn đạt. Thời gian thực tế cần đo (README dòng 111).

N9. **[curriculum/01-lectures/tuan-04.md dòng 132] Ngoài phạm vi LAB-04, nhưng liên quan đến W28 đã gỡ khỏi lab.** Header Ví dụ 1 ghi `[S01, Chương 2, Module 2.1][W28][W36][W37]` để gắn cho perceptron. Ghi chú registry của W28 là trang scikit-learn SGD mục 1.5.8.1, không định nghĩa perceptron. Chuyển người phụ trách LEC-04 để sửa.

N10. **Điều kiện trước khi PASS.** Starter chưa được chạy trong phiên này (xem phần đầu). Trước khi chốt PASS cần: (a) chạy `LAB_TARGET=starter python -m pytest curriculum/02-labs/lab-04/tests -q`, kỳ vọng các test bắt buộc không đạt vì `NotImplementedError` (suy luận tĩnh: `test_build_cnn_rejects_32x32_input` và `test_train_one_epoch_empty_raises` gọi `build_cnn()` ngoài khối `raises`, nên báo lỗi thay vì fail đúng nghĩa); (b) chạy Restart & Run All notebook sau khi điền TODO bằng solution, để kiểm tra đồ thị và Phần F không lỗi.

## Câu hỏi cho giảng viên (cần con người quyết)

1. **Đồng bộ LEC-04 với phương án (b).** `tuan-04.md` dòng 260 yêu cầu "ghi accuracy trên tập kiểm thử" trong lớp. Dòng 261 ghi "thu nộp notebook" và "nộp notebook" ở 85–100 phút. Với phương án (b) của README, buổi lớp chỉ thu bản tiến độ, phần còn lại thu về nhà. Xác nhận phương án này và sửa LEC-04, hay chọn phương án khác. Đây không phải blocking của LAB-04 vì README đã nêu rõ.
2. **Bản "trên lớp" có được chấm không?** README dòng 85–87 chưa nói rõ. Nếu có chấm thì tiêu chí nào áp dụng.
3. **Quy tắc tập kiểm thử (B1).** Chọn một trong hai: (a) Phần F chạy đúng một lần, không điều chỉnh sau kết quả, chấm theo bậc; (b) cho phép chạy lại Phần F sau khi điều chỉnh trên tập kiểm định, và ghi rõ mọi lần chạy. Lựa chọn này ảnh hưởng đến tiêu chí C và cách hiểu "đánh giá một lần".
4. **Chấm tiêu chí C khi accuracy 70–74,9%** (README dòng 106). Giáo trình chỉ nêu ngưỡng 75% tối thiểu.
5. **Cộng điểm nhiệm vụ 3** (README dòng 105). Hiện để trống.
6. **Hạn nộp, cách nộp, và phiên bản PyTorch/torchvision** (README dòng 17, 63, 88). Vẫn là placeholder.
7. **Môi trường kiểm tay trước khi phát đề.** Giảng viên có máy hoặc Colab để chạy notebook, `LAB_TARGET=starter` và đo thời gian mỗi epoch trên CPU không (README dòng 111)?
