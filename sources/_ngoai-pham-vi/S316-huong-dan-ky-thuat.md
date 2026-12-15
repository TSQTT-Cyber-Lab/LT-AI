<!-- source: S316 | 09-BS/Lap_trinh_AI/04_Goi_thuc_hanh/giang_vien/HUONG_DAN_KY_THUAT.md -->
# [S316] HUONG_DAN_KY_THUAT.md

# Hướng dẫn kỹ thuật cho giám thị

Gói giảng viên chứa đáp án. Không cấp thư mục này cho sinh viên.

## 1. Kiểm tra trước ngày thi
Cài trước Python, Jupyter, numpy, pandas, matplotlib, scikit-learn, requests và Git. Trong thư mục này chạy:

    python kiem_tra_dap_an.py

Lệnh chạy dịch vụ HTTP mô phỏng trên cổng trống, thực thi 6 đáp án và ghi báo cáo PASS/FAIL. Không gọi Internet hoặc API thương mại. Cần sửa môi trường nếu có FAIL trước khi thi. Đối chiếu Phien_ban_kiem_thu.txt; nên dùng môi trường ảo sạch và kiểm tra phụ thuộc thay vì sao chép mọi gói trên máy biên soạn.

## 2. Khởi động dịch vụ trên từng máy thi
Giám thị giữ một phiên riêng chạy:

    python mock_api_server.py --port 8765

Dịch vụ chỉ lắng nghe loopback 127.0.0.1. Có thể đổi cổng khi xung đột rồi đặt EXAM_API_URL tương ứng. Không cần mở ra mạng ngoài. Đây là mô phỏng nhà cung cấp AI, chỉ trả thông báo kiểm soát được, không chạy LLM.

## 3. Chuẩn bị thư mục và Git trước khi tính giờ
Sao chép đúng thư mục thi_sinh/AIxx cho mỗi sinh viên. Tại thư mục đó, dùng PowerShell và thay thông tin trong ngoặc nhọn bằng thông tin của thí sinh:

    git init
    git config --local user.name "{Họ tên hoặc MSSV}"
    git config --local user.email "{MSSV}@exam.invalid"
    git add .
    git commit -m "Giam thi cap khung bai thi"

exam.invalid là địa chỉ giả dùng trong phiên thi, không gửi thư. Commit khởi tạo không tính vào hai commit của sinh viên. Không dùng git config --global.

## 4. Khởi chạy Jupyter với môi trường giả lập
Từ PowerShell mới, đặt biến rồi mở Jupyter; notebook kế thừa môi trường này:

    $env:EXAM_API_URL='http://127.0.0.1:8765'
    $env:EXAM_API_KEY='exam-demo-key'
    $env:NO_PROXY='127.0.0.1,localhost'
    python -m jupyter notebook

exam-demo-key là khóa giả của dịch vụ thi, không dùng cho dịch vụ thật. Không yêu cầu sinh viên ghi khóa vào mã hoặc README. Kiểm tra /health qua trình duyệt và khả năng import thư viện, lưu tệp trước giờ. Có thể dùng IDE khác nếu kế thừa đúng môi trường và nộp đúng notebook.

## 5. Chấm và lưu trữ
Đọc rubric, kiểm tra notebook và kết quả; xác minh bundle với:

    git bundle verify lich_su.bundle

Muốn kiểm tra nội dung lịch sử, clone bundle vào thư mục chấm mới chưa tồn tại, rồi xem log/diff. Không chỉ dựa vào git_log.txt do thí sinh tự xuất. Chấm hai commit có thay đổi thực; không đòi lịch sử nhiều tuần trong A3. Không xuất/push bài thi lên kho công khai.

Khi kiểm thử lại đáp án, tệp đầu ra trong ket_qua có thể được ghi lại; notebook tham chiếu và lịch sử Git mẫu vẫn là bản kiểm chứng ban đầu. Các commit Reference Answer chỉ minh họa cách đóng gói lịch sử, không phải lịch sử bài của sinh viên.
