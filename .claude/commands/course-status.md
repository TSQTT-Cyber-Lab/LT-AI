---
description: Báo cáo tiến độ học phần, hạng mục chờ duyệt/bị chặn và tình trạng kết nối MCP
---

1. Chạy `python scripts/backlog.py show` và `python scripts/verify.py all`.
2. Đọc 40 dòng cuối `course-progress.md`.
3. Kiểm tra nhanh MCP: có công cụ NotebookLM, Perplexity, Canva trong phiên này không (chỉ liệt kê, không gọi tốn phí).
4. Báo cáo ngắn gọn (tiếng Việt): % hoàn thành theo nhóm (đề cương / bài giảng / lab / đánh giá / slide),
   hạng mục đang chờ giảng viên, hạng mục `blocked` + lý do, câu hỏi tồn đọng cho giảng viên, MCP thiếu.
