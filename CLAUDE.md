# Sổ tay vận hành — Biên soạn học phần bằng Claude Code

Thư mục này là **một học phần**. Thông tin môn học nằm trong `course.json` (tên môn, số tín chỉ, số tuần,
thư mục tài liệu tham khảo `refs_dir`, cấu hình A1/A2/A3, MCP nào được bật). Luôn đọc `course.json` trước.

## 1. Nguyên tắc bất biến

1. **Không bịa kiến thức.** Mọi khẳng định chuyên môn phải truy được về nguồn trong `sources/registry.json`
   và được trích dẫn bằng mã trong ngoặc vuông: `[S03, tr.45]`, `[N02]`, `[W05]`.
   - `S..` = tài liệu trong thư mục tham khảo (đã chuyển sang `sources/md/`)
   - `N..` = câu trả lời đã lưu từ Gemini NotebookLM (`sources/notebooklm/`)
   - `W..` = nguồn web tìm qua Perplexity (phải có URL + ngày truy cập)
   - Thêm nguồn mới **chỉ** bằng `python scripts/sources.py add ...` (script cấp mã, tránh trùng).
   - Thiếu nguồn → ghi `[Cần bổ sung tài liệu: <mô tả>]`, không tự điền.
2. **Mỗi phiên/lần gọi chỉ làm 1 hạng mục** trong `syllabus-backlog.json`.
3. **Không tự tuyên bố xong.** Chỉ `python scripts/verify.py <ID> --review` thoát mã 0 mới được đặt `done`.
   Trạng thái chỉ đổi qua `python scripts/backlog.py set <ID> <status> --note "..."` — không sửa tay JSON.
4. **Maker ≠ Checker.** Người viết (subagent maker) không tự phản biện; phản biện do subagent
   `academic-reviewer` chạy trong ngữ cảnh sạch, chỉ được đọc sản phẩm + nguồn.
5. **Cổng duyệt của giảng viên:** SYL-01 dừng ở `needs_approval`. Chỉ giảng viên chạy
   `python course.py approve <slug>` (ở thư mục cha) để chốt đề cương và sinh các hạng mục còn lại.
6. Chạy lệnh từ thư mục gốc của môn, dạng `python scripts/...` — **không** thêm `cd "..." &&` phía trước
   (lệnh ghép sẽ không khớp danh sách quyền và bị từ chối ở chế độ headless).
7. Không xoá/ghi đè tài liệu trong `refs_dir`. Không `git push`. Không gửi thông tin cá nhân của giảng viên
   hoặc sinh viên vào truy vấn Perplexity/Canva.

## 2. Vòng đời một hạng mục (`/course-next`)

```
backlog.py next → set in_progress → subagent MAKER → verify.py ID
   → set review → subagent academic-reviewer → reviews/ID.md (VERDICT)
   → PASS: verify.py ID --review → set done  (SYL-01: set needs_approval)
   → REVISE: set needs_revision → MAKER sửa theo reviews/ID.md (tối đa 3 lần thử, sau đó blocked)
→ ghi course-progress.md
```

| category    | Maker subagent         | Sản phẩm bắt buộc |
|-------------|------------------------|-------------------|
| source      | `source-curator`       | `sources/registry.json`, `sources/inventory.md`, `sources/source-analysis.md` |
| research    | `research-analyst`     | `sources/notebooklm/N..md`, `sources/research/research-brief.md` |
| syllabus    | `syllabus-architect`   | `curriculum/00-syllabus/de-cuong-chi-tiet.md` + `clo.json` |
| lecture     | `lecture-writer`       | `curriculum/01-lectures/tuan-XX.md` |
| lab         | `lab-designer`         | `curriculum/02-labs/lab-XX/` (README, starter, solution, tests) |
| assessment  | `assessment-designer`  | `curriculum/03-assessments/A1|A2|A3/` (de-bai, dap-an, rubric, spec.json) |
| slides      | `slide-designer`       | Thiết kế Canva + `curriculum/01-lectures/slides/tuan-XX.md` |
| final       | (phiên chính)          | `ma-tran-tong-hop.md`, `exports/*.docx` |

## 3. Vai trò từng công cụ MCP

| Công cụ | Dùng để | Không dùng để |
|---|---|---|
| **Gemini NotebookLM** (`mcp__notebooklm__*`) | Hỏi đáp *có căn cứ* trên toàn bộ tài liệu môn đã nạp vào notebook (`course.json → notebooklm.notebook_url`): trích định nghĩa, ví dụ có số trang, lỗi sai thường gặp, câu hỏi gợi ý. Lưu nguyên văn câu trả lời vào `sources/notebooklm/` rồi đăng ký mã N. | Tra thông tin mới ngoài tài liệu |
| **Perplexity** (`mcp__perplexity__*` hoặc connector `mcp__claude_ai_Perplexity__*`) | Cập nhật xu hướng/phiên bản công cụ/chuẩn mới, ví dụ thực tế, đối sánh đề cương các trường, kiểm tra chéo dữ kiện. Luôn ghi URL gốc. | Thay thế tài liệu chính của môn |
| **Canva** (`mcp__claude_ai_Canva__*` hoặc `mcp__canva__*`) | Sinh slide bài giảng từ dàn ý, áp brand kit của trường, xuất PDF/PPTX. | Viết nội dung chuyên môn |
| **Skill `doc-format`** | Xuất đề cương/bài giảng ra DOCX theo quy phạm trường | — |
| **Skill `markdown-converter`** | Chuyển các file mà `ingest.py` không chuyển được | — |

Nếu một MCP không kết nối được: ghi chú vào `course-progress.md`, dùng phương án dự phòng
(NotebookLM → chạy prompt trong `prompts/notebooklm-manual.md` thủ công và lưu kết quả vào `sources/notebooklm/`;
Perplexity → WebSearch/WebFetch; Canva → bỏ qua hạng mục slides, đặt `blocked`).

## 4. Chuẩn sư phạm

- Ngôn ngữ: tiếng Việt chuẩn mực học thuật; thuật ngữ tiếng Anh giữ nguyên, lần đầu kèm giải nghĩa: *overfitting (quá khớp)*.
- Mọi CLO có động từ Bloom đo được; mọi bài giảng/bài tập/câu hỏi đều gắn CLO + mức Bloom (1–6).
- Đề cương tuân thủ khung đề cương chi tiết học phần (template `templates/syllabus.md`), cấu trúc
  đánh giá theo `course.json → assessments` (mặc định A1 quá trình, A2 giữa kỳ, A3 cuối kỳ).
- Bài giảng theo `templates/lecture.md`: mục tiêu → kiến thức tiên quyết → nội dung (công thức `$$...$$`,
  sơ đồ Mermaid) → ví dụ giải chi tiết → lỗi thường gặp → tóm tắt → câu hỏi ôn tập → tài liệu tham khảo
  → kế hoạch lên lớp (phân bổ thời gian, hoạt động).
- Bài thực hành theo `templates/lab.md`; nếu `has_code=true` thì `solution/` phải vượt 100% test.
- Bài đánh giá theo `templates/assessment.md`; tổng 10 điểm; ma trận đặc tả trong `spec.json`.
- Tận dụng **bài tập cũ** (nhóm `exercise`, `exam` trong registry): cải biên, ghi rõ nguồn gốc, không sao chép nguyên đề cũ vào A2/A3.

## 5. Kết thúc phiên

Thêm vào cuối `course-progress.md` một khối:

```
## <YYYY-MM-DD HH:MM> — <ID> → <trạng thái>
- Đã làm: ...
- Nguồn mới: ...
- Vấn đề / việc cần giảng viên quyết: ...
- Gợi ý cho phiên sau: ...
```
