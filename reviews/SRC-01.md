# Phản biện SRC-01 — lần 1
VERDICT: PASS
Điểm: chính xác 5/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 4/5 (đánh giá tái sử dụng bài tập cũ) · hình thức 4/5

`python scripts/verify.py SRC-01` cho kết quả PASS, 0 lỗi, 0 cảnh báo. Registry có 1 nguồn (S01), có `inventory.md` và `source-analysis.md` với đủ các mục "Tổng quan", "Độ phủ", "Khoảng trống".

Tôi đối chiếu `source-analysis.md` với `sources/md/S01-giao-trinh-lap-trinh-ai.md` ở 12 điểm. Mọi điểm đều khớp:
- Bảng 4 chương và 4 giai đoạn (dòng 11–17 của S01).
- Đáp án trắc nghiệm các chương: Ch1 1-B|2-B|3-D|4-B, Ch2 toàn B, Ch3 1-B|2-B|3-B|4-C, Ch4 toàn B. Nhận xét "dồn vào B" là đúng: Ch1 có 3/4 câu B, Ch3 có 3/4 câu B.
- Tổng rubric đều bằng 10: Ch1 3,0+2,0+3,0+2,0; Ch2 4,0+3,5+2,5; Ch3 3,5+4,0+2,5; Ch4 3,0+2,5+2,5+2,0.
- Tự luận Ch1: ca overfitting 99% train / 62% test.
- Thực hành Ch3: 3 chiến lược decoding, tập 100–200 mẫu, LM Studio.
- Đồ án Ch4: Evals ít nhất 20 câu, FastAPI và Docker.
- Module 2.3 có NotebookLM.
- Module 3.1 chỉ mô tả `generate()` mà không có mã hay công thức softmax có nhiệt độ.
- Gemini API chỉ có một dòng.
- S01 không đề cập MCP. Tôi đã tìm trong toàn văn và không thấy.
- Số ký tự 30.740 khớp với registry.
- Không có số trang trong tài liệu, nên cách trích dẫn theo chương/module là hợp lý và được nêu rõ ở dòng 3.

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
1. [source-analysis.md, dòng 11 và 99–101] Ghi chú về `sources/_ngoai-pham-vi/` chỉ gọi chung là "kho tài liệu cũ". Thư mục này có hàng trăm tệp liên quan trực tiếp đến môn. Ví dụ: S47/S63 (API cho AI), S49/S64 (Model Context Protocol), S217–S219 (đề cương và ngân hàng đề Lập trình AI A3), S435 (ML with Scikit-Learn, Keras, TensorFlow). Khoảng trống số 5 viết "thiếu MCP" và khoảng trống số 3 viết "thiếu hướng dẫn API". Cả hai chủ đề này thực ra đã có tài liệu nội bộ chưa được đăng ký. Nên ghi rõ vài nhóm tài liệu đáng chú ý trong thư mục đó để giảng viên cân nhắc đưa vào `refs-focus`. Việc loại chúng khỏi registry là đúng theo `refs_dir`.
2. [source-analysis.md, dòng 9] Cột "Năm" suy đoán "2025–2026" từ tên mô hình được nhắc đến. Suy luận này hợp lý và đã được ghi là "nhiều khả năng". Nên thêm "(suy luận, chưa kiểm chứng)" cho rõ.
3. [source-analysis.md, mục "Độ phủ"] Toàn bộ 17 dòng đều ở mức "~ sơ sài". Cột này kém phân biệt giữa các chủ đề. Nên thêm một cột ngắn "Cần bổ sung gì" cho SYL-01 và RES-01, ví dụ công thức attention, mã LoRA, phiên bản thư viện.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Thư mục `G:\Tailieu\All of TBDU\CTDT\BG LT AI` được cấp làm thư mục làm việc phụ. Nó có các thư mục `00-DE-CUONG-VA-KE-HOACH`, `01-BAI-GIANG`, `02-THUC-HANH-LAB`, `04-DANH-GIA`, `06-TAI-LIEU-THAM-KHAO`. Thầy/cô có muốn đưa các tài liệu này vào `refs-focus` rồi chạy lại ingest không? Hiện chỉ có 1 nguồn, nên độ phủ ở mọi chủ đề đều "sơ sài".
2. Học phần chỉ có 15 tuần nhưng S01 gồm 4 giai đoạn, trong đó có fine-tuning và LLMOps. Cần chốt trọng tâm và mức tiên quyết Python cho SYL-01.
3. Xác nhận notebook trong `course.json` đã nạp S01. Tôi không kiểm tra được vì phiên chạy không có tương tác.
