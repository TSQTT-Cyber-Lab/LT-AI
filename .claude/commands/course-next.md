---
description: Thực hiện 1 hạng mục backlog theo vòng Maker → Verify → Checker (mặc định: hạng mục kế tiếp)
argument-hint: "[ID, ví dụ LEC-03]"
---

Bạn là **điều phối viên** (phiên chính). Tuân thủ `CLAUDE.md`. Chỉ xử lý MỘT hạng mục.

1. **Chọn hạng mục.** ID = `$ARGUMENTS` nếu có, ngược lại lấy từ `python scripts/backlog.py next`.
   Nếu rỗng: chạy `python scripts/backlog.py show`, báo trạng thái (đang chờ duyệt / bị chặn / đã xong) và DỪNG.
   Đọc `python scripts/backlog.py get <ID>`, `course.json`, 30 dòng cuối `course-progress.md`.
2. **Bắt đầu:** `python scripts/backlog.py set <ID> in_progress`. Nếu trạng thái cũ là `needs_revision`,
   nhắc maker đọc `reviews/<ID>.md`.
3. **Maker:** gọi subagent theo `category` (bảng ở `CLAUDE.md` §2) với prompt gồm: ID, đường dẫn output,
   CLO, tuần, và yêu cầu "đọc định nghĩa agent của bạn và làm đúng quy trình". Với `final`, tự làm ở phiên chính:
   - Viết `curriculum/00-syllabus/ma-tran-tong-hop.md` (CLO × tuần/bài giảng × lab × câu hỏi A1/A2/A3, từ clo.json và các spec.json).
   - Chạy `python scripts/verify.py all` — mọi hạng mục khác phải PASS.
   - Dùng skill `doc-format` xuất `exports/<slug>-de-cuong.docx` (đề cương), `exports/<slug>-bai-giang.docx`
     (gộp các tuần), `exports/<slug>-ngan-hang-danh-gia.docx` (A1–A3, có đáp án — đánh dấu MẬT).
4. **Verify:** `python scripts/verify.py <ID>`. Nếu còn ✗: gửi lại đúng danh sách lỗi cho maker (tối đa 2 vòng).
   Vẫn ✗ → `python scripts/backlog.py set <ID> needs_revision --note "<lỗi>"`, ghi progress, DỪNG.
5. **Checker:** `python scripts/backlog.py set <ID> review` (slides: thêm `--url <link Canva>`), rồi gọi subagent
   `academic-reviewer` với ID — KHÔNG đưa nhận định của bạn hay của maker vào prompt.
6. **Kết luận:**
   - `python scripts/verify.py <ID> --review` PASS → `set <ID> done` (riêng SYL-01: `set SYL-01 needs_approval`
     và nhắc giảng viên đọc đề cương + `reviews/SYL-01.md` rồi chạy `python course.py approve <slug>`).
   - REVISE → `set <ID> needs_revision --note "<tóm tắt blocking>"`. Nếu số lần thử < 3 và còn ngữ cảnh,
     quay lại bước 3 một lần trong phiên này; nếu không, dừng để phiên sau xử lý.
   - Câu hỏi "cần giảng viên quyết" trong review → chép vào progress, mục "Vấn đề".
7. **Kết thúc phiên:** ghi khối nhật ký vào `course-progress.md` (mẫu ở `CLAUDE.md` §5);
   nếu là git repo: `git add -A && git commit -m "<ID>: <tiêu đề> (<trạng thái>)"`.
   Câu trả lời cuối: 3–6 dòng — ID, trạng thái, file sản phẩm, việc cần người làm.
