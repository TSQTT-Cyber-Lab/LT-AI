---
description: Chạy phản biện độc lập (academic-reviewer) cho một hạng mục, không đổi nội dung
argument-hint: "<ID>"
---

Gọi subagent `academic-reviewer` cho hạng mục `$ARGUMENTS` (không kèm nhận định riêng). Sau đó:
- Chạy `python scripts/verify.py $ARGUMENTS --review` và tóm tắt kết luận + các vấn đề blocking.
- Nếu hạng mục đang `done` mà review là REVISE: `python scripts/backlog.py set $ARGUMENTS needs_revision --note "phản biện lại"`.
- Ghi một dòng vào `course-progress.md`.
