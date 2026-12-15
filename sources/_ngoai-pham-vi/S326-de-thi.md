<!-- source: S326 | 09-BS/Lap_trinh_AI/04_Goi_thuc_hanh/thi_sinh/AI01/DE_THI.md -->
# [S326] DE_THI.md

Quy chế bài thi: thi thực hành cá nhân 60 phút, không kể phát đề. Chỉ dùng dữ liệu, mã khởi tạo, tài liệu ngoại tuyến và API mô phỏng được cấp; không dùng Internet, trợ lý AI hoặc trao đổi bài. Gọi API mô phỏng theo B4 được phép. Không có thi viết/vấn đáp riêng. Thời gian gồm lưu và nộp.

# AI01 — Phân loại khách hàng rời dịch vụ
Lập trình cho AI và khoa học dữ liệu | CNTT114V1 | Thực hành A3 | 60 phút | 10 điểm

x1: Số lượt sử dụng trong tháng; x2: Số phút hỗ trợ trong tháng; y: Rời dịch vụ (1: có, 0: không). Dữ liệu tổng hợp, không phải người dùng thật; id là mã quan sát; region là nhóm A/B giả lập. x2 âm là lỗi.


B1 – CLO 1 (1,5 điểm; 8 phút). Hoàn thiện utils.py: clean_tags(values) bỏ phần tử không phải chuỗi, strip và lower chuỗi, bỏ chuỗi rỗng, loại trùng nhưng giữ thứ tự xuất hiện đầu tiên. save_json(path, data) ghi JSON UTF-8 bằng with, trả True khi thành công và False khi gặp OSError. Gọi hai hàm từ notebook với tags.json và lưu tags_clean.json; kiểm tra trường hợp rỗng và lỗi đường dẫn.

B2 – CLO 2 (1,5 điểm; 10 phút). Nạp CSV; bỏ dòng trùng id, chuyển x2 âm thành thiếu, điền x1/x2 thiếu bằng trung vị. Với train/test, chỉ học trung vị trên train rồi dùng lại cho test. Lưu clean.csv, tổng hợp số quan sát và trung bình x1 theo region vào summary.csv; vẽ scatter x1–x2 có nhãn trục, lưu eda.png và ghi một nhận xét dựa trên kết quả. Không dùng id/region làm đặc trưng. Tạo một commit Git sau bước này.

B3 – CLO 3 (2,5 điểm; 15 phút). Tạo pipeline StandardScaler + LogisticRegression(max_iter=1000, random_state=42); huấn luyện trên train với x1/x2 để dự đoán y. Trên test, tính ma trận nhầm lẫn theo [0,1], Precision, Recall, F1 cho lớp 1 ở ngưỡng 0,5. Lưu metrics.json và predictions.csv gồm id,y_true,y_pred. Diễn giải Recall theo bài toán và nêu một giới hạn.

B4 – CLO 5 (3,0 điểm; 18 phút). Hoàn thiện api_client.analyze(metrics,tags,exam_code,case="ok",timeout=0.5) theo API_CONTRACT.md: đọc khóa từ EXAM_API_KEY, POST JSON qua HTTP, có timeout và kiểm tra trạng thái/schema. Xử lý thành công, thiếu khóa, HTTP 429, JSON không hợp lệ, schema không hợp lệ và timeout; không làm dừng toàn notebook. Chạy sáu ca được cấp và lưu api_results.json. Không hard-code/in khóa; cấu hình .gitignore bỏ qua .env và bộ nhớ đệm. Trong README, nêu host–client–server và đề xuất một MCP tool phù hợp dữ liệu của mã đề; không cần cài MCP server.

B5 – CLO 4 (1,5 điểm; 9 phút, gồm nộp). Hoàn thiện README theo mẫu: mục tiêu, luồng dữ liệu → làm sạch → EDA → mô hình → API → báo cáo, kết quả số và giới hạn, nguồn/công cụ, cách chạy lại. Kiểm chứng phản hồi API bằng metrics.json; không coi văn bản mô phỏng là kết luận AI đã xác thực. Restart & Run All, lưu notebook; tạo commit hoàn thiện (ít nhất hai commit của sinh viên có thay đổi thực), xuất git_log.txt và lich_su.bundle bằng các lệnh được cấp; nộp một tệp ZIP chứa bài làm và kết quả.