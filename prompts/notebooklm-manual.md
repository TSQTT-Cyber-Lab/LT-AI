# Bộ prompt Gemini NotebookLM

Dùng qua MCP `notebooklm` (agent tự gửi) hoặc chạy thủ công trên notebooklm.google.com khi MCP không khả dụng.
Khi chạy thủ công: dán từng câu trả lời vào `sources/notebooklm/<ten>.md` (giữ nguyên trích dẫn của NotebookLM)
rồi chạy `python scripts/sources.py add --type notebooklm --title "<tên>" --file sources/notebooklm/<ten>.md`.

Thay `{COURSE}`, `{N}`, `{TOPIC}`, `{WEEK}` bằng giá trị thực.

---

## Giai đoạn 1 — Khung đề cương (`khung-de-cuong.md`)
```
Đóng vai chuyên gia thiết kế chương trình đào tạo đại học. Dựa HOÀN TOÀN vào các tài liệu nguồn trong sổ tay này,
thiết kế khung đề cương cho học phần "{COURSE}" gồm {N} tuần.
Đầu ra Markdown:
1. Mục tiêu đầu ra: 4–7 năng lực/kiến thức cốt lõi, mỗi ý bắt đầu bằng một động từ đo được.
2. Với mỗi tuần 1..{N}: tên bài; mục tiêu; các chủ đề chính (trích dẫn nguồn tương ứng); gợi ý 1–2 dạng bài tập.
3. Gợi ý hình thức đánh giá quá trình, giữa kỳ, cuối kỳ phù hợp nội dung.
Không bịa kiến thức ngoài nguồn. Phần nào nguồn còn thiếu, ghi "[Cần bổ sung tài liệu]".
```

## Giai đoạn 2 — Trích xuất kiến thức một chủ đề/tuần (`chu-de-<slug>.md`, `tuan-{WEEK}.md`)
```
Dựa vào các tài liệu nguồn, trích xuất và hệ thống hoá toàn bộ kiến thức cho "{TOPIC}" (tuần {WEEK}) dưới dạng
ghi chú kỹ thuật Markdown:
1. Khái niệm & định nghĩa chuẩn (trích nguyên văn hoặc sát nghĩa, kèm nguồn/trang).
2. Nguyên lý / lý thuyết cốt lõi: cơ chế, công thức, quy trình theo đúng logic tài liệu.
3. Ví dụ minh hoạ có sẵn trong tài liệu (kèm số trang/nguồn).
4. Lỗi sai & hiểu lầm phổ biến của người học (dựa trên các lưu ý trong tài liệu).
5. Từ khoá: thuật ngữ tiếng Anh kèm giải nghĩa tiếng Việt.
Trình bày gạch đầu dòng; không thêm kiến thức ngoài nguồn.
```

## Giai đoạn 3 — Ý tưởng câu hỏi & bài tập (`cau-hoi-tuan-{WEEK}.md`)
```
Từ nội dung "{TOPIC}" trong tài liệu nguồn, đề xuất:
1. 5 câu trắc nghiệm kiểm tra mức hiểu (4 phương án, đáp án đúng, giải thích dựa trên tài liệu; phương án nhiễu
   dựa trên hiểu lầm phổ biến).
2. 3 câu tự luận/tình huống yêu cầu vận dụng, kèm các ý bắt buộc trong đáp án (rubric).
3. 1 đề thực hành tổng hợp (mini-project/lab): đầu vào, các bước, kết quả mong đợi, dựa trên ví dụ trong tài liệu.
4. Liệt kê các bài tập/đề cũ trong nguồn liên quan chủ đề này (tên file, trang).
```

## Giai đoạn 4 — Rà soát logic đề cương (`ra-soat-logic.md`)
```
Rà soát khung đề cương {N} tuần của học phần "{COURSE}" dựa trên tài liệu nguồn:
1. Kiến thức nền tảng nào ở tuần sau được dùng nhưng chưa được dạy ở tuần trước?
2. Nội dung nào trùng lặp giữa các tuần?
3. Đề xuất thứ tự chủ đề từ dễ đến khó tự nhiên nhất, giải thích lý do.
4. Chủ đề quan trọng nào trong tài liệu nguồn bị bỏ sót?
```
