# Phản biện RES-01 — lần 2
VERDICT: REVISE
Điểm: chính xác 4/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 4/5 (chỉ phần ý tưởng A1–A3) · hình thức 4/5

verify.py: 0 lỗi, 2 cảnh báo (còn 5 dấu `[Cần bổ sung…]`; không có nguồn N..).

Đã đối chiếu lại: W15 (mở trang TRL PEFT integration: `SFTTrainer` nhận `peft_config` và `quantization_config`, `BitsAndBytesConfig` nf4, `DPOTrainer` dùng được với LoRA, dữ liệu `trl-lib/Capybara` và `ultrafeedback_binarized`: khớp đúng brief). Các mục W07/W10/W12 đã được xác nhận ở lần 1. Brief và bảng kiểm chứng nhất quán nhau ở các mục đã mở.

## Xử lý ý kiến lần 1
- Blocking 2 (nhãn kiểm chứng W): ĐÃ XỬ LÝ. Có quy ước nhãn (dòng 6), bảng tình trạng W01–W17, từng câu đều gắn nhãn "đã mở trang gốc" hoặc "cần xác minh". Các mục nhạy cảm (W09 mốc 24/6/2026, W14 ngày hiệu lực) được hạ xuống đúng mức và bị cấm đưa vào bài giảng. Đạt.
- Blocking 1 (thiếu N..): CHƯA XỬ LÝ. `sources/notebooklm/` vẫn chỉ có `_CAN-CHAY-THU-CONG.md`, registry không có mã N. Nguyên nhân là MCP NotebookLM chưa xác thực trong phiên không tương tác, không thuộc khả năng của maker. Brief khai báo trung thực (dòng 4, Khoảng trống 1) nhưng sản phẩm bắt buộc theo CLAUDE.md §2 vẫn thiếu.
- Non-blocking lần 1: đã nhắc lại nguồn W không phải Perplexity (dòng 5 và tiêu đề bảng); đã gỡ cột/hàng "chưa xác minh" khỏi bảng đối sánh; đã ghi A2 chỉ phủ CLO1–3; đã cảnh báo Luật AI. Tuần 1–5 vẫn nặng nhưng brief đã giao SYL-01 kiểm tra.

## Vấn đề bắt buộc sửa (blocking)
1. [Toàn bộ brief; `sources/notebooklm/`] Không có `N..md` nào. Phần "Đề xuất" (thứ tự 15 tuần, CLO1–6, A1–A3, lab) chỉ là suy luận từ S01 và W, chưa có căn cứ NotebookLM. Việc này cần con người, maker không tự giải quyết được. Đề xuất: giảng viên chạy `setup_auth` hoặc chạy thủ công các prompt trong `_CAN-CHAY-THU-CONG.md`, lưu kết quả và đăng ký bằng `python scripts/sources.py add`, rồi chạy lại phản biện. Nếu giảng viên đồng ý bỏ phần N, đặt hạng mục `blocked` kèm ghi chú theo CLAUDE.md §3 thay vì `done`.

## Góp ý nên sửa (non-blocking)
- Registry: ghi chú W09 vẫn viết "google-generativeai deprecated" trong khi brief đã xác nhận trang không dùng từ này. Nên sửa cho khớp. Ghi chú W16 và URL W09/W16 cũng cần cập nhật khi có dịp (đã nêu ở Khoảng trống 8).
- Ghi chú W14 trong registry đã có cảnh báo "cần đối chiếu công báo": giữ nguyên.
- Tóm tắt mục 5 và Khoảng trống 4 hơi lặp; có thể gộp.
- Khi sinh bài giảng, chỉ trích các dữ kiện mang nhãn "đã mở trang gốc".

## Câu hỏi cho giảng viên (cần con người quyết)
1. Chạy NotebookLM thủ công (hoặc xác thực lại MCP), hay chấp nhận bỏ phần N và chuyển RES-01 sang `blocked`/chấp nhận có điều kiện?
2. Chấp nhận WebSearch/WebFetch làm nguồn W thay Perplexity (khoá API lỗi 401) hay sửa khoá để chạy lại?
3. Các quyết định ở Khoảng trống 9: mức tiên quyết, fine-tuning thật hay demo, có đưa MCP/DPO vào, A3 là đồ án hay thi, tên đơn vị/tác giả trong `course.json`.
