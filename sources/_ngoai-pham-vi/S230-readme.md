<!-- source: S230 | 09-BS/Lap_trinh_AI/04_Goi_thuc_hanh/giang_vien/AI01/README.md -->
# [S230] README.md

# AI01 – Reference answer
Đây là bài mẫu của giảng viên, không phải bài thi sinh viên.

## Mục tiêu và quy trình
Đọc dữ liệu tổng hợp được cấp → xử lý thiếu/trùng → EDA → huấn luyện/đánh giá mô hình → gửi chỉ số qua REST API mô phỏng → báo cáo.

## Kết quả
{"precision": 0.8387096774193549, "recall": 0.8387096774193549, "f1": 0.8387096774193549, "confusion_matrix": [[24, 5], [5, 26]]}
Sau làm sạch: 180 dòng. Dữ liệu tổng hợp chưa đại diện cho triển khai thực tế.

## API và MCP
Sáu ca API cho kết quả đúng hợp đồng. Dịch vụ trả văn bản cố định, không suy luận LLM; phải kiểm chứng mọi kết luận với metrics.json.
Host là ứng dụng AI; client bên trong host quản lý kết nối đến server; server có thể cung cấp tool summarize_metrics để đọc chỉ số của bài. Tool cần giới hạn tệp được truy cập. Endpoint REST mô phỏng không tự trở thành MCP server.

## Cách chạy và nguồn
Python, NumPy, Pandas, Matplotlib, scikit-learn, Requests; giám thị chạy dịch vụ mô phỏng và đặt biến môi trường theo tài liệu. Mở notebook trong thư mục mã đề, Restart & Run All.
Nguồn: dữ liệu tổng hợp do bộ đề tạo. Đáp án có hỗ trợ AI, đã được kiểm chứng bằng thực thi. Không có khóa thật hoặc dữ liệu cá nhân thật.
