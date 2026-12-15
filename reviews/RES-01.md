# Phản biện RES-01 — lần 3
VERDICT: PASS
Điểm: chính xác 4/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 4/5 (chỉ phần ý tưởng A1–A3) · hình thức 4/5

verify.py: 0 lỗi, 2 cảnh báo (còn 5 dấu `[Cần bổ sung…]`; không có nguồn N..). Cả hai cảnh báo đã được giải thích trong brief và nằm trong phạm vi quyết định của giảng viên.

## Xử lý ý kiến lần 2
- Blocking duy nhất (thiếu N..): ĐÃ XỬ LÝ bằng quyết định có thẩm quyền của giảng viên (2026-12-15) miễn nguồn N.. và chấp nhận WebSearch/WebFetch làm nguồn W. Đây là quyết định hợp lệ. Brief ghi rõ ở "Ghi chú phương pháp" mục 1–2 và mục "Quyết định của giảng viên", không bịa mã N, và phần "Đề xuất" được khai báo là suy luận của maker từ S01 và W.
- Các câu hỏi cho giảng viên lần 2 (mức tiên quyết, fine-tuning demo, MCP/DPO, A3 là đồ án, `institution`/`author`): đã được trả lời trong mục "Quyết định của giảng viên", và phần "Đề xuất" đã nhất quán với các quyết định này (lab LoRA/QLoRA chỉ demo, MCP bắt buộc ở tuần 13, A3 là đồ án).

## Kiểm tra tính trung thực trích dẫn (lần này)
- W07 (mở lại trang LangChain v1 migration): xác nhận `LLMChain`, `ConversationChain` thuộc nhóm legacy chuyển sang `langchain-classic`; `create_agent` được khuyến nghị thay `create_react_agent`. Khớp brief.
- S01 (đối chiếu `sources/md/S01-giao-trinh-lap-trinh-ai.md`): cấu trúc 4 chương với các Module 1.1–4.4 khớp tóm tắt mục 1; câu 2 Chương 1 có số liệu 99% train/62% test, khớp ý tưởng A2 "đổi số liệu khác 99%/62%"; `course.json` có 30 giờ LT + 30 giờ TH, 15 tuần, khớp mục 13.
- W15, W07, W10, W12 đã được xác nhận ở các lần trước; W01 chưa mở lại được lần này (WebFetch timeout), nhưng phần maker đã tự ghi nhãn "đã mở trang gốc" và lần 1 không phát hiện sai lệch.
- Tính trung thực của nhãn: các dữ kiện nhạy cảm (W09 mốc 24/6/2026, W14 ngày hiệu lực Luật AI) đều bị hạ nhãn "cần xác minh" và bị cấm đưa vào bài giảng; không phát hiện trích dẫn được ghi "đã mở" mà thực tế sai.

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
- Registry: URL W09 và W16 vẫn là URL cũ (đã chuyển hướng); nên cập nhật khi có dịp. Brief đã nêu ở Khoảng trống 8.
- Tuần 1–5 trong "Đề xuất" khá nặng (ML nền tảng + DL + Transformer + Python từ đầu, không giả định tiên quyết); SYL-01 phải kiểm tra khả thi 30 giờ LT + 30 giờ TH, có thể cần tách Python cơ bản thành tự học/lab.
- Khi sinh bài giảng, chỉ trích các dữ kiện mang nhãn "đã mở trang gốc"; W14 (Luật AI) cần đối chiếu công báo trước khi đưa vào tuần 15.
- Tên mô hình và benchmark trong S01 (DeepSeek R1, Qwen, Llama, MMLU, HumanEval) chưa kiểm chứng phiên bản; nên cập nhật ở giai đoạn bài giảng.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Điền `institution` và `author` trong `course.json` trước khi xuất DOCX (đã ghi trong quyết định, chỉ nhắc lại).
2. Số giờ dành cho Python/NumPy/Pandas ở tuần 1–3: học trên lớp hay yêu cầu tự học trước?
