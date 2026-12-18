# Báo cáo LAB-12 — Đánh giá RAG, chat memory và Gemini đa phương thức

Họ tên: … · MSSV: … · Nhóm đồ án: …
Số test bắt buộc đạt (`LAB_TARGET=starter python -m pytest tests/test_lab12.py -q`): …/45
Nhiệm vụ 5 (tuỳ chọn): …/4

Mỗi câu tối đa khoảng 8 dòng hoặc một bảng. Mọi số liệu phải do hàm của bạn tính ra; dán mã đã dùng vào phụ lục. Cấu hình A = `tao_he_thong(0.25, False)`, B = `tao_he_thong(0.27, True)`, $k = 3$.

## Câu 1 — Bảng Evals (CLO5 · Bloom 3)
Phân bố loại câu trong `cau_hoi_vang_cua_toi.json`: truc_tiep …, dien_dat_khac …, noi_tiep …, suy_luan …, ngoai_pham_vi … (tổng …).

| Bộ | Cấu hình | Hit@3 (/… câu trong phạm vi) | MRR | Tỷ lệ đúng (/…) | Đúng trong phạm vi (/…) | Từ chối đúng (/…) | F trung bình (/… câu có F) | p50 (ms) | p95 (ms) |
|---|---|---|---|---|---|---|---|---|---|
| Ví dụ 6 | A | | | | | | | | |
| Ví dụ 6 | B | | | | | | | | |
| Của tôi | A | | | | | | | | |
| Của tôi | B | | | | | | | | |

Lý do chọn mỗi câu nối tiếp và diễn đạt khác:

## Câu 2 — Phân tích lỗi (CLO5 · Bloom 4)
Bảng từng câu **sai** của cấu hình A trên bộ của bạn:

| id | loai | hang | top-1 | Câu trả lời (rút gọn) | Nhóm lỗi (cây quyết định mục 3.7) | Cột nào cho biết |
|---|---|---|---|---|---|---|
| | | | | | | |

## Câu 3 — Một thay đổi và kiểm thử hồi quy (CLO5 · Bloom 5)
Thay đổi đã chọn (chỉ **một** yếu tố) và nhóm lỗi nó nhắm tới:

| Bộ | Tỷ lệ đúng trước → sau | Câu cải thiện | Câu hồi quy |
|---|---|---|---|
| Ví dụ 6 | | | |
| Của tôi | | | |

Đánh giá kết luận (cỡ mẫu, cách chọn ngưỡng, cần kiểm thêm trên dữ liệu nào):

## Câu 4 — Hai evaluator và độ đồng thuận (CLO5 · Bloom 4)
(a) Các câu có `F` = 1 nhưng `dung` = False, và giải thích:

(b) Câu trả lời sai ý mà `cham_tu_khoa` vẫn chấm đạt (dán câu hỏi, câu trả lời, kết quả hàm):

(c) Nhãn tay độc lập (1 = đạt) cho ≥10 câu trả lời của cấu hình A:

| id | Nhãn tay | `cham_tu_khoa` |
|---|---|---|
| | | |

`cohen_kappa_nhi_phan` → $p_o$ = …, $p_e$ = …, $\kappa$ = … Nhận xét:

(d) Hai hạn chế của `giam_khao_gia_lap`; hai thiên lệch của LLM judge cần phòng và cách phòng:

## Câu 5 — Bộ nhớ và đầu vào đa phương thức cho đồ án (CLO6 · Bloom 6)
(a) $s$ = …, $u$ = …, $a$ = …, $n$ = …, $m$ = … Tổng token: gửi toàn bộ = …, giữ $m$ lượt = … Chiến lược chọn và thông tin không được mất khi cắt:

(b) Yêu cầu đa phương thức (loại tệp, kích thước, số trang/thời lượng, cách gửi); kết quả `kiem_tra_gioi_han` và `token_tep` của `xay_yeu_cau`; lựa chọn nhúng trực tiếp hay Files API và lý do:

(c) Dữ liệu của đồ án không được gửi tới Gemini:

## Câu 6 — Tuỳ chọn, không chấm
Nếu đã chạy `goi_gemini.py`: kappa giữa `judge_gemini` và nhãn tay câu 4 = … Nhận xét:

## Phụ lục — Mã đã dùng
```python
(dán ở đây)
```
