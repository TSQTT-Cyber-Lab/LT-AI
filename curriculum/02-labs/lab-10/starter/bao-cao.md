# Báo cáo LAB-10 — LLM cục bộ, đánh đổi và dịch vụ FastAPI

Họ tên / MSSV: …………………… · Nhóm: …… · Công cụ AI đã dùng (nếu có) và phần được hỗ trợ: ……………………

Quy ước: mọi số liệu ở câu 1–3 phải do hàm trong `lab10.py` của bạn tính ra (dán lệnh gọi hoặc đoạn mã ngắn
vào phụ lục). Ghi rõ số nào là **giả định**, số nào là **đo thật**, số nào là **giả lập** (`du_lieu/so_do_gia_lap.json`).
Mỗi câu tối đa khoảng 10 dòng hoặc một bảng.

## Câu 1 — Bộ nhớ của Qwen2.5-0.5B-Instruct (CLO4 · Bloom 3)
(a) Bảng 8 tệp GGUF: kiểu · kích thước (MB) · bit/trọng số hiệu dụng · bit hiệu dụng của Llama 3.1 8B (nếu bảng llama.cpp có).

| Kiểu | Kích thước (MB) | b hiệu dụng (0,5B) | b hiệu dụng (Llama 3.1 8B) |
|---|---|---|---|
| q2_k | | | |
| … | | | |

(b) Nhận xét và giải thích chênh lệch:

(c) KV cache ở ngữ cảnh 4.096, 8.192, 32.768 (byte và MiB):

(d) Máy chỉ còn 1,0 GB cho mô hình (bộ đệm 0,2 GB): chọn tệp và `--context-length` nào? Vì sao?

## Câu 2 — Đo tốc độ (CLO4 · Bloom 3)
Nguồn số liệu: ☐ đo thật trên LM Studio (ghi cấu hình máy) ☐ số liệu giả lập `du_lieu/so_do_gia_lap.json`

| Cấu hình | Tệp GGUF | `--context-length` | `--gpu` | RAM/VRAM tăng thêm (GB) | TTFT trung vị (s) | Tốc độ sinh trung vị (token/s) | Thông lượng đầu–cuối trung vị (token/s) | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | |
| 2 | | | | | | | | |

Nhận xét (lần khởi động, lần bất thường, so sánh hai cấu hình):

## Câu 3 — Chi phí và điểm hoà vốn (CLO4 · Bloom 4)
Bảng chi phí tháng, chi phí mỗi 1.000 yêu cầu, điểm hoà vốn (yêu cầu/tháng và /ngày) cho 3 mô hình API:

Kiểm tra năng lực của máy cục bộ:

Phân tích (khi nào cục bộ rẻ hơn, giả định nào làm kết luận đổi):

## Câu 4 — Ma trận đánh đổi (CLO4 · Bloom 4)
Bước 1 — ràng buộc cứng:

Bước 2 — trọng số và lý do:

| Phương án | Bảo mật | Chất lượng | Chi phí | Độ trễ | S (từ `diem_co_trong_so`) | Căn cứ cho từng điểm |
|---|---|---|---|---|---|---|
| A | | | | | | |
| B | | | | | | |
| C | | | | | | |

Bước 3 — độ nhạy (trọng số nào thay đổi thì thứ hạng B/C đảo?):

Kết luận có điều kiện:

## Câu 5 — Dịch vụ FastAPI (CLO6 · Bloom 3)
(a) Bảng 5 yêu cầu bạn tự gửi tới `/chat` (thân yêu cầu · mã trạng thái · `type` của lỗi nếu có):

(b) Vì sao `/chat` khai báo bằng `def`, và vì sao bộ test không cần LM Studio:

(c) Thiết kế thêm backend API thương mại mà không đổi giao diện HTTP:

## Phụ lục
- Lệnh gọi hàm / đoạn mã đã dùng cho câu 1–4.
- (Nếu đo thật) đầu ra nguyên văn của `python chay_lmstudio.py`.
