# Báo cáo LAB-13 — AI Agent: Function Calling, MCP, quỹ đạo và handoff

Họ tên: … · MSSV: … · Nhóm đồ án: …
Số test bắt buộc đạt (`LAB_TARGET=starter python -m pytest tests/test_lab13.py -q`): …/33
Nhiệm vụ 4 (tuỳ chọn): …/4

Mỗi câu tối đa khoảng 8 dòng hoặc một bảng. Số liệu câu 1, 3, 4 phải do mã của bạn tính ra
(`python chay_kich_ban.py` trong thư mục `starter/`); dán đầu ra vào phụ lục.

## Câu 1 — Bảng quỹ đạo 6 ca (CLO5 · Bloom 3)
| Ca | Quỹ đạo thực tế | Số lỗi | $N_{\text{LLM}}$ | Phiếu tạo | strict | unordered | subset | superset | Chế độ của ca → kết quả |
|---|---|---|---|---|---|---|---|---|---|
| tra_don | | | | | | | | | |
| tra_sai_roi_sua | | | | | | | | | |
| doi_tra | | | | | | | | | |
| tu_y_tao_phieu | | | | | | | | | |
| song_song | | | | | | | | | |
| tool_ngoai_danh_sach | | | | | | | | | |

Tỷ lệ đạt theo chế độ của từng ca (`danh_gia_bo_ca`): …

## Câu 2 — Lời gọi sai đối số (CLO5 · Bloom 4)
Ca `tra_sai_roi_sua`: $K$ = …, $N_{\text{LLM}}$ = …, quỹ đạo tối thiểu cần $K$ = …. Lỗi đi về mô hình dưới dạng gì?
Chế độ khớp nào phù hợp quy định "tra cứu trước, tạo phiếu sau, không gọi thừa"? Sửa mô tả tham số `ma_don` thế nào để giảm loại lỗi này?

## Câu 3 — Hành động ghi không được yêu cầu (CLO5 · Bloom 4)
Ca `tu_y_tao_phieu`: chế độ `superset` cho kết quả gì, `subset` cho kết quả gì, vì sao? Chạy lại với
`can_xac_nhan={"tao_phieu_ho_tro"}` và người dùng từ chối: dán các thông điệp, số phiếu. Câu trả lời cuối của mô hình
giả lập còn đúng không, và evaluator nào cần thêm để bắt lỗi này? Vì sao host không nên chỉ dựa vào `readOnlyHint` của server lạ?

## Câu 4 — Ngưỡng handoff sang nhân viên (CLO5 · Bloom 5)
Dữ liệu `du_lieu/evals_handoff.json` (12 hội thoại), $C_h = 1$.
(a) Bảng `bang_nguong` với $C_e = 5$ và $C_e = 2$. (b) Khoảng $\tau$ tối ưu ở mỗi trường hợp; nhận xét khi nhiều khoảng hoà.
(c) Doanh nghiệp yêu cầu chuyển không quá 1/3 số hội thoại ($N_h \le 4$) với $C_e = 5$: chọn $\tau$ cụ thể và đánh giá rủi ro.
(d) Ba lý do kết luận này chưa đủ tin cậy và cách thu thêm bằng chứng.

## Câu 5 — Thiết kế phần Agent của đồ án (CLO6 · Bloom 6)
≥2 tool (≥1 qua MCP server), mỗi tool mô tả theo mẫu 5 phần; tool nào cần xác nhận; giới hạn số lượt; handoff
(nguồn của $c$, cách chọn $\tau$); ≥3 ca kiểm thử quỹ đạo kèm chế độ khớp.

## Câu 6 (tuỳ chọn, không chấm)
Nhiệm vụ 4 (handoff hai vai) hoặc chạy `gemini_agent.py` với khoá API: ghi lại quỹ đạo thật và so với kịch bản soạn sẵn.

## Phụ lục — đầu ra `chay_kich_ban.py` và mã đã dùng
