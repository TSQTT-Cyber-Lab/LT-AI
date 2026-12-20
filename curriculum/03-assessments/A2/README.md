# A2 — Đánh giá giữa kỳ (30%, tuần 8) · hồ sơ đánh giá AI401

Hạng mục backlog: ASM-A2 (maker lượt 1). Phạm vi, trọng số, CLO lấy từ `course.json → assessments.A2`, `clo.json → assessments.A2` và đề cương mục 7.2–7.3: bài 10 điểm, 90 phút + 10 phút phát/nộp, cá nhân, máy ngoại tuyến (không mạng, không khoá API, không trợ lý AI), dữ liệu và ngữ cảnh mới. **Phần 2 không có CNN/PyTorch** theo quyết định ghi trong `course-progress.md` ngày 2026-12-20 (giảng viên có thể đảo).

## Cấu trúc đề
| Phần | Câu | CLO | Bloom | Điểm | Phút | Hình thức |
|---|---|---|---|---|---|---|
| 1. Chẩn đoán overfitting/underfitting từ bảng train/test (giả lập) | C1–C3 | CLO1 | 2 | 3,0 | 20 | Trả lời trong ô Markdown |
| 2. Pipeline làm sạch → đặc trưng → CV 2 thuật toán → chọn chỉ số, đánh giá test | C4–C7 | CLO2 | 3 | 4,0 | 40 | Mã trên notebook khung + nhận xét |
| 3. Chuỗi 2 prompt xuất JSON với `mock_llm` cục bộ + 2 cấu hình giải mã (temperature, top-k) trên logits mẫu | C8–C9 | CLO3 | 3 | 3,0 | 30 | Mã (NumPy, thư viện chuẩn) + nhận xét |

Hai mã đề tương đương: **A** (đơn hàng thương mại điện tử bị hoàn trả; tin nhắn đổi/trả) và **B** (máy bơm trạm cấp nước gặp sự cố; phiếu báo sự cố). Cùng cấu trúc, cùng điểm từng câu, cùng loại tình huống; so sánh chi tiết ở `ma-tran-clo.md` mục 3.

## Danh mục tệp
| Tệp | Dành cho | Nội dung |
|---|---|---|
| `de-bai.md` | In/đọc đề (công bố khi thi) | Bản in của hai notebook khung, hướng dẫn thí sinh, bảng điểm |
| `phat-cho-sinh-vien/ma-de-{A,B}/` | Chép lên máy thi | `A2_khung.ipynb` (ô [CHO SẴN] + chỗ làm bài), dữ liệu CSV giả lập, `mock_llm.py` |
| `dap-an.md` | Giảng viên | Đáp án từng ý với số liệu đã chạy, khoảng chấp nhận, bảng biến thể, cách kiểm chứng |
| `rubric.md` | Giảng viên | Rubric 4 mức cho C1–C9, quy tắc chung khi chấm |
| `ma-tran-clo.md` | Giảng viên, kiểm định | Ma trận CLO × câu × Bloom, tương đương hai mã đề, nguồn gốc cải biên, kiểm trùng lặp |
| `spec.json` | Máy đọc (`verify.py`) | 9 item, tổng 10 điểm, seed, mã băm dữ liệu, môi trường |
| `huong-dan-coi-thi.md` | Giảng viên, kỹ thuật viên | Chuẩn bị máy ngoại tuyến, sơ đồ mã đề, lịch 100 phút, sau thi |
| `coi-thi/kiem_tra_may.py` | Kỹ thuật viên | Kiểm thư viện, mã băm tệp, `mock_llm`, máy không ra được Internet |
| `giang-vien/sinh_du_lieu.py` | Giảng viên | Sinh 2 tệp CSV giả lập, tất định (seed 20260801, 20260802) |
| `giang-vien/noi_dung.py` | Giảng viên | Một nguồn dữ kiện cho cả hai mã đề (bảng Phần 1, từ điển dữ liệu, tin nhắn, logits, dữ liệu ẩn) |
| `giang-vien/tao_notebook.py` | Giảng viên | Sinh notebook khung, notebook lời giải và `de-bai.md` từ `noi_dung.py` |
| `giang-vien/loi-giai/A2_loi_giai_{A,B}.ipynb` | Giảng viên | Lời giải tham chiếu đầy đủ |
| `giang-vien/loi-giai/ket-qua-*.txt` | Giảng viên | Đầu ra nguyên văn khi chạy lời giải, bảng biến thể, kiểm tra ẩn |
| `giang-vien/chay_notebook.py` | Giảng viên | Chạy notebook không cần jupyter (lấy số đáp án, chạy lại bài nộp) |
| `giang-vien/bien_the.py` | Giảng viên | Tính khoảng chấp nhận Phần 2 theo các lựa chọn hợp lệ/sai |
| `giang-vien/kiem_tra_an.py` | Giảng viên | Hỗ trợ chấm C8: 10 chuỗi kiểm `kiem_tra`, 3 dữ liệu ẩn kiểm `chay_chuoi` |

**Lượt sửa 2 (theo `reviews/ASM-A2.md` lần 1):** dữ liệu mã A thêm 9 dòng `so_lan_mua_truoc = 0` (tương đương 9 dòng mẫu số 0 của mã B ở C5), sinh lại CSV và mọi số mã A; `mock_llm` chỉ coi là thử lại khi có dòng bắt đầu bằng `LOI_TRUOC:` và bỏ qua thẻ mẫu `...`; đề thêm chú thích `alpha = 1/C`, P của M0 = 0/0, ddof của sd; thời lượng gợi ý 15/40/35 phút (FIN-01 đã chỉnh về 20/40/30 phút cho khớp đề cương 7.3).

Lời giải đã chạy trên máy biên soạn (Python 3.13.18, numpy 2.5.3, pandas 3.0.5, scikit-learn 1.10.0): hai notebook lời giải 0 ô lỗi; kiểm tra ẩn 10/10 và 3/3 ở cả hai mã; hai lần sinh dữ liệu cho cùng mã băm. Notebook khung: mọi ô [CHO SẴN] chạy được, chỉ ô chạy chuỗi của Phần 3 báo `NotImplementedError` khi chưa làm bài (đúng thiết kế).

## Câu hỏi cho giảng viên
Người biên soạn không tự quyết các điểm dưới đây; bộ hồ sơ đang dùng phương án trong ngoặc.
1. **Phạm vi Phần 2 không có CNN/PyTorch** (theo quyết định 2026-12-20). `clo.json` vẫn đặt tên thành phần con là "Phần 2 - Pipeline ML/DL (CLO2)"; có sửa tên thành "Pipeline ML" cho khớp không? *(Đang giữ nguyên `clo.json`, ASM-A2 không được sửa tệp này.)*
2. **Tài liệu giấy trong phòng thi:** được mở hay không? *(Đề ghi `[Cần bổ sung]`; đề xuất cho mang 1 tờ A4 ghi chú tay.)* Phần 3 sát giờ nhất (C8 ~20 phút, C9 ~10 phút theo đề cương 7.3: Phần 3 = 30 phút); nếu thầy cho phép, sinh viên chép sẵn mã LAB-06/LAB-07 của chính mình vào máy thi sẽ giảm áp lực thời gian mà không đổi nội dung đánh giá.
3. **Kênh nộp bài** trong phòng máy ngoại tuyến (thư mục mạng nội bộ, LMS nội bộ, hay thu bằng USB của giảng viên)? *(Đang để `[Cần bổ sung]`.)*
4. **Có phát `mock_llm.py` dạng mã nguồn đọc được không?** Sinh viên đọc mã có thể thấy điều kiện sinh lỗi; rủi ro được giảm bằng 3 dữ liệu ẩn khi chấm (`kiem_tra_an.py`). Nếu muốn chặt hơn, có thể phát bản `.pyc`. *(Đang phát mã nguồn, đề cho phép đọc phần mô tả đầu tệp.)*
5. **Hai mã đề hay nhiều hơn?** Sơ đồ xen kẽ A/B đủ cho phòng máy xếp hàng; nếu phòng xếp vòng tròn, có thể sinh mã C bằng cách thêm một mục vào `noi_dung.py` và đổi seed. *(Đang 2 mã.)*
6. **Thời lượng 1 giờ = 1 tiết 50 phút** (đề cương mục 10, câu 1; đã giữ theo quyết định 2026-12-20). Nếu là 60 phút, có thể thêm thời gian làm bài, không đổi cấu trúc.
7. **Phiên bản thư viện trên máy thi.** Số đếm lấy mẫu ở C9(b) khớp tuyệt đối khi dùng cùng numpy; đáp án đã ghi khoảng chấp nhận nếu khác phiên bản. LogisticRegression trong scikit-learn 1.10 dùng `alpha` (tham số `C` bị đánh dấu deprecated) [W164]; đề Phần 1 ghi `alpha`, đáp án chấp nhận cách nói "tăng `C`". Theo [W164], `alpha` là tham số mới thay `C`; nếu máy thi dùng phiên bản cũ hơn thì chỉ ảnh hưởng cách gọi tên trong Phần 1 (sinh viên quen `C`), không ảnh hưởng mã Phần 2 (dùng tham số mặc định).
8. **Ngưỡng đạt CLO** để báo cáo kiểm định (rubric mục 5 đề xuất ≥ 50% điểm phần tương ứng).

## Các chỗ còn `[Cần bổ sung tài liệu: ...]`
Tên trường, khoa (`course.json → institution` trống) — `de-bai.md`; quy định tài liệu được dùng — `de-bai.md`; quy chế thi, kiểm tra và xử lý vi phạm — `rubric.md`, `huong-dan-coi-thi.md`; quy chế làm tròn điểm — `rubric.md`; cấu hình phòng máy, quy trình ngắt mạng, tài khoản thi — `huong-dan-coi-thi.md`; kênh nộp bài — `huong-dan-coi-thi.md`; ngưỡng đạt CLO theo quy định đảm bảo chất lượng — `rubric.md`.

## Ghi chú biên soạn
- Nguồn mới: **W164** (scikit-learn `LogisticRegression` API: `C` là nghịch đảo độ mạnh điều chuẩn, deprecated từ 1.10, dùng `alpha` tương đương `C = 1/alpha`), đăng ký bằng `scripts/sources.py add` sau khi mở trang gốc ngày 2026-12-20. W29 (scikit-learn Decision Trees) được mở lại cùng ngày để xác nhận câu về overfitting ở mục 1.10 và gợi ý `max_depth`, `min_samples_leaf` ở mục 1.10.5.
- Tránh các lỗi ở `reviews/ASM-A1.md`: không có câu trắc nghiệm nên không có vấn đề "đáp án là phương án dài nhất"; câu tự luận không chép S01 (kiểm tương đồng ở `ma-tran-clo.md` mục 4); mọi dữ kiện cần để làm bài nằm trong đề (từ điển dữ liệu có khoảng giá trị hợp lệ, schema và quy tắc nghiệp vụ ghi rõ, lệnh lấy mẫu ghi rõ seed).
- Không sửa bài giảng; LEC-08 §3.1 ("CNN bằng PyTorch không nằm trong A2") khớp với hồ sơ này.
