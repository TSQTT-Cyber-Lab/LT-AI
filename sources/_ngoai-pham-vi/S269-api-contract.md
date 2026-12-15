<!-- source: S269 | 09-BS/Lap_trinh_AI/04_Goi_thuc_hanh/giang_vien/AI04/API_CONTRACT.md -->
# [S269] API_CONTRACT.md

# API contract – Exam mock v1
Dịch vụ mô phỏng nhà cung cấp AI, chạy HTTP thật ngoài tiến trình notebook; không gọi LLM thật, không gửi dữ liệu ra Internet. Giám thị khởi động trước giờ thi.

- EXAM_API_URL: địa chỉ gốc do giám thị đặt (mặc định http://127.0.0.1:8765).
- EXAM_API_KEY: khóa giả lập do giám thị cấp qua môi trường. Không hard-code hoặc in ra.
- POST /v1/analyze; header Authorization: Bearer <giá trị EXAM_API_KEY>.
- Header X-Exam-Case: ok | rate_limit | invalid_json | bad_schema | timeout.
- JSON yêu cầu: {"exam_code":"AI01", "metrics":{...}, "tags":["web","mobile"]}. Thay exam_code bằng mã đang làm; metrics lấy từ B3, tags từ B1. Không gửi dữ liệu từng người hoặc khóa trong JSON.
- Thành công HTTP 200: {"summary":"văn bản", "model":"exam-mock", "request_id":"fixed-demo"}.
- rate_limit: HTTP 429. invalid_json: HTTP 200 nhưng nội dung không parse được JSON. bad_schema: HTTP 200 với summary dạng số. timeout: chậm 1,5 giây; client kiểm tra bằng timeout=0.5.

## Kết quả hàm analyze
- Thành công: {"ok":true,"summary":<chuỗi không rỗng>}.
- Không có EXAM_API_KEY: {"ok":false,"error":"missing_key"}; không gửi HTTP.
- 429: {"ok":false,"error":"rate_limit","status":429}.
- HTTP lỗi khác: {"ok":false,"error":"http_error","status":<mã>}.
- JSON lỗi: {"ok":false,"error":"invalid_json"}.
- JSON không phải object hoặc summary không phải chuỗi không rỗng: {"ok":false,"error":"invalid_schema"}.
- Timeout: {"ok":false,"error":"timeout"}.
- Lỗi kết nối khác: {"ok":false,"error":"network_error"}.
Không yêu cầu retry. Phải kiểm tra trạng thái HTTP trước khi diễn giải JSON. Không trả nguyên văn exception có thể chứa cấu hình nhạy cảm.

Notebook đã cấp vòng lặp sáu ca: ok, rate_limit, invalid_json, bad_schema, timeout và missing_key. Sinh viên viết hàm xử lý; vòng lặp không chứa đáp án hàm.
Nguồn API library: https://requests.readthedocs.io/en/latest/user/quickstart/ (tham khảo chuẩn Requests; giao thức exam-mock do bộ đề định nghĩa).
