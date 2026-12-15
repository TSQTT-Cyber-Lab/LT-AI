# Phản biện RES-01 — lần 1
VERDICT: REVISE
Điểm: chính xác 4/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 4/5 (chỉ phần ý tưởng A1–A3) · hình thức 4/5

verify.py: 0 lỗi, 2 cảnh báo (còn 5 dấu `[Cần bổ sung…]`; không có nguồn N..).

Đã đối chiếu: S01 (4 chương, số liệu 99%/62%, "RAG chuẩn với LangChain", LoRA/QLoRA, đồ án Chương 4 khớp). Đã mở trang gốc W07 (LLMChain/ConversationChain sang `langchain-classic`, `create_agent` thay `create_react_agent`: đúng), W10 (spec 2026-07-28 tồn tại, stateless: đúng), W12 (bản 2026, LLM01 Prompt Injection: đúng). W09 bị chuyển hướng sang aistudio.google.com/docs/migrate, chưa xác nhận được mốc 24/6/2026. Registry có đủ W01–W17 + URL.

## Vấn đề bắt buộc sửa (blocking)
1. [Toàn bộ brief; `sources/notebooklm/`] Sản phẩm bắt buộc của hạng mục research gồm `sources/notebooklm/N..md` (CLAUDE.md §2), nhưng thư mục chỉ có `_CAN-CHAY-THU-CONG.md`; không có mã N nào trong registry. Hệ quả: khung đề cương 15 tuần, rà soát logic và trích xuất 6 chủ đề từ S01 đều vắng. Phần "Đề xuất" (thứ tự tuần, CLO1–6, ý tưởng A1–A3, lab) vì thế chưa có căn cứ NotebookLM, chỉ là suy luận của maker từ S01. Brief đã khai báo trung thực, nhưng chưa đủ điều kiện PASS. Đề xuất: (a) thử lại `get_health`/`setup_auth`; nếu vẫn không xác thực được, giảng viên chạy thủ công 8 prompt trong `_CAN-CHAY-THU-CONG.md` rồi đăng ký N..; (b) hoặc giảng viên chấp nhận bằng văn bản việc bỏ NotebookLM để chuyển hạng mục sang `blocked` kèm ghi chú, không đặt `done`.
2. [Khoảng trống 2, mục Cập nhật chuyên môn] Các dữ kiện W được ghi là xác nhận "qua đoạn trích tìm kiếm" nhưng không đánh dấu từng dòng nào đã mở trang gốc, nào chưa. Với các mục chưa mở (W01 "3% tham gia", W06, W09 mốc 24/6/2026, W11, W14 ngày hiệu lực, W15, W16 ngưỡng phiên bản) cần gắn nhãn "cần xác minh" ngay tại câu, vì giai đoạn viết bài giảng sẽ trích lại. Hiện chỉ một số câu có nhãn. Đề xuất: mở trang gốc cho W09, W14, W16 (các mục ảnh hưởng trực tiếp lab và nội dung pháp lý) hoặc gắn nhãn đồng nhất.

## Góp ý nên sửa (non-blocking)
- Ghi trong registry/brief rằng W-nguồn lấy qua WebSearch (Perplexity lỗi 401) để tránh nhầm với nguồn Perplexity; hiện đã nêu ở dòng 3, nên lặp lại ở bảng nguồn.
- Bảng đối sánh còn nhiều ô "chưa xác minh" (trọng số CS224N/CS329T/Berkeley); nên điền hoặc rút gọn cột.
- Đề xuất tuần 1–3 nén toàn bộ Chương 1 và Python/NumPy/Pandas vào 3 tuần cùng lúc dạy CNN ở tuần 4–5: khối lượng nặng; SYL-01 cần kiểm tra khả thi 30 giờ lý thuyết + 30 giờ thực hành.
- Ý tưởng A2 dùng "chuỗi prompt trích xuất JSON" ở tuần 8, trong khi Prompt Engineering ở tuần 6: hợp lý, nhưng nên ghi rõ A2 chỉ phủ CLO1–3.
- Mục Luật AI: ngày hiệu lực lấy từ báo chí, đã cảnh báo; không đưa vào bài giảng trước khi đối chiếu công báo.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Có chạy NotebookLM thủ công (hoặc xác thực lại MCP) hay chấp nhận bỏ phần N cho hạng mục này?
2. Có sửa khoá API Perplexity để chạy lại truy vấn, hay chấp nhận WebSearch/WebFetch làm nguồn W?
3. Các quyết định ở Khoảng trống 9: mức tiên quyết, fine-tuning thật hay demo, có đưa MCP/DPO vào, A3 là đồ án hay thi, tên đơn vị/tác giả trong `course.json`.
