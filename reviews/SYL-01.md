# Phản biện SYL-01 — lần 2
VERDICT: PASS
Điểm: chính xác 4/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

`python scripts/verify.py SYL-01`: PASS, 0 lỗi, 1 cảnh báo (còn 11 dấu `[Cần bổ sung…]`). Đây đều là thông tin chỉ giảng viên cung cấp được (PLO thật, quy chế, sĩ số, bộ dữ liệu, khoá API), đã gom ở mục "Các điểm cần giảng viên xác nhận".

## Kiểm tra việc xử lý lần 1
- Blocking 1 (CLO3 gán cho RAG): đã xử lý.
  - A3 tách thành T1a "RAG, trích dẫn, từ chối ngoài phạm vi" gán CLO6 (1,5 điểm) và T1b "JSON hợp lệ, prompt chain, cấu hình giải mã" gán CLO3 (0,5 điểm).
  - Tuần 11 (RAG) chỉ còn CLO6.
  - Ma trận 7.2 và `clo.json` khớp. CLO3 = 2,5%, CLO6 = 7,5 + 10 + 5 + 5 = 27,5%, CLO5 = 12,5%, CLO4 = 7,5%. Rubric A3: 1,5 + 0,5 + 2,0 + 2,5 + 1,0 + 1,5 + 1,0 = 10.
- Blocking 2 (A2 không khả thi): đã xử lý.
  - Đã nêu quy ước 1 giờ = tiết 50 phút nên 2 giờ TH = 100 phút. A2 gồm 90 phút làm bài và 10 phút phát/nộp bài. Các phần 20 + 40 + 30 = 90 phút.
  - Phần 3 dùng `mock_llm` cục bộ và logits mẫu bằng NumPy. Máy thi chạy ngoại tuyến nên không cần khoá API, và cũng không truy cập được trợ lý AI. Cách này nhất quán với mục 9.
- Các góp ý non-blocking đã xử lý:
  - Bloom của A2 Phần 1 hạ về "nhận diện và giải thích" (Bloom 2).
  - CLO4 đã bỏ khỏi tuần 15.
  - Tuần 13 đã có phương án giảm tải.
  - W14 không còn xuất hiện trong bảng tuần.
  - W01, W03, W06 đã tách sang mục 8.4.
  - Lab đã chia mức bắt buộc/tuỳ chọn.
  - Đã có giải nghĩa cho Guardrails, Evals, Handoff.

## Đối chiếu độc lập
- Khối lượng giờ: 15 × (2 LT + 2 TH) = 30 + 30; tổng theo khối ở 5.1 cộng đúng.
- Markdown ↔ `clo.json`:
  - 6 CLO (mô tả, Bloom, PLO) khớp.
  - Cột CLO của 15 tuần khớp ma trận 5.2.
  - Giờ, cờ lab, nguồn, trọng số và thành phần A1/A2/A3 khớp.
  - A2: 9 + 12 + 9 = 30.
  - A3: 7,5 + 2,5 + 10 + 12,5 + 5 + 7,5 + 5 = 50.
- Trích dẫn kiểm tra (≥5):
  - S01 Module 4.4: có bias, quyền riêng tư, deepfake, bản quyền, AI-Native.
  - S01 dòng 109: tình huống 99% train / 62% test.
  - Registry W07: `create_agent`, `langchain-classic`.
  - Registry W10/W11: MCP spec 2026-07-28, tài liệu chuyển đổi.
  - Registry W12: OWASP Top 10 for LLM 2026.
  - Registry W15: SFTTrainer, QLoRA, BitsAndBytesConfig.
  - Tất cả khớp. Các nội dung S01 không có (DPO, LangChain v1) được gán đúng cho W15/W07.

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
- [8.3 so với 8.4] 8.3 xếp W01, W03, W06 vào nhóm "dùng được làm căn cứ", trong khi 8.4 nói chỉ dùng đối sánh, không làm căn cứ nội dung. Nên thống nhất cách diễn đạt, ví dụ "dùng làm căn cứ đối sánh đề cương".
- [Tuần 15, cột CLO] CLO5 gán cho tuần 15 nhưng hoạt động (thảo luận đạo đức, bảo vệ) chưa nêu rõ việc đánh giá bằng Evals. Có thể ghi rõ "bảo vệ báo cáo đánh giá Evals" hoặc bỏ CLO5 khỏi tuần này.
- [A2 Phần 2] 40 phút cho làm sạch, đặc trưng, cross-validation hai thuật toán và chọn chỉ số khá chặt. Khi soạn A2 nên cung cấp notebook khung với phần dữ liệu đã nạp sẵn và thử giải đề để cân lại thời gian.
- [A2 Phần 3 so với CLO3] CLO3 có "gọi LLM bằng mã Python" nhưng A2 chỉ dùng `mock_llm`. Phần gọi LLM thật chỉ được đo qua lab A1 và A3 T1b, chấp nhận được; nên ghi rõ điều này ở 7.2.
- [Hình thức] Có thể gộp hai dòng tiêu đề cấp 1 nếu bản gốc còn tách.

## Câu hỏi cho giảng viên (cần con người quyết)
1. PLO thật của CTĐT, loại học phần và quy ước giờ tự học. Hiện đang dùng PLO1–PLO5 giả định.
2. Xác nhận 1 giờ = tiết 50 phút. Nếu là 60 phút thì A2 có thể kéo dài.
3. Khoá API LLM cho lớp ở lab tuần 6 và 11–14, và cấu hình phòng máy.
4. Hình thức đồ án A3: nhóm 2–3 người, chấm cá nhân qua vấn đáp, bắt buộc ≥1 tool qua MCP, lịch bảo vệ khi lớp đông.
5. Chấp nhận phương án cắt giảm ở tuần 4–5, 13 và 14, hay điều chỉnh khối lượng.
