---
description: Hỏi nhanh tri thức môn học — NotebookLM trước (có căn cứ), Perplexity bổ sung — và lưu thành nguồn trích dẫn được
argument-hint: "<câu hỏi>"
---

Câu hỏi: $ARGUMENTS

1. Hỏi NotebookLM (notebook trong `course.json`). Lưu câu hỏi + câu trả lời nguyên văn vào
   `sources/notebooklm/<slug-cau-hoi>.md`, đăng ký `python scripts/sources.py add --type notebooklm ...`.
2. Nếu câu hỏi cần thông tin mới/ngoài tài liệu, hoặc NotebookLM trả lời "không có trong nguồn": hỏi Perplexity,
   đăng ký từng URL hữu ích bằng `python scripts/sources.py add --type web ...`.
3. Trả lời ngắn gọn bằng tiếng Việt, có mã trích dẫn [N..]/[W..], nêu rõ chỗ hai nguồn mâu thuẫn.
Không thay đổi backlog.
