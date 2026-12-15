<!-- source: S381 | 09-BS/Lap_trinh_AI/05_Thuyet_minh_va_to_chuc_thi_Lap_trinh_AI.docx -->
# [S381] 05_Thuyet_minh_va_to_chuc_thi_Lap_trinh_AI.docx

THUYẾT MINH CẬP NHẬT VÀ HƯỚNG DẪN TỔ CHỨC

Lập trình cho AI và khoa học dữ liệu • CNTT114V1 • 07/09/2026

# Căn cứ và phạm vi cập nhật

Áp dụng yêu cầu của giảng viên: A3 chỉ có một hình thức, 60 phút; kế thừa lựa chọn thi thực hành của yêu cầu trước. Chưa có số hiệu văn bản nội bộ kèm theo nên không tự bổ sung căn cứ hoặc trạng thái phê duyệt. Giữ nguyên văn 5 CLO, ma trận CLO–PLO, A1=20%, A2=30%, A3=50%, điều kiện A3 ≥ 4,0 và A\* ≤ 0,5 với tổng học phần không quá 10. Tệp nguồn để trống ngày phê duyệt; lấy CLO trong tệp làm căn cứ theo chỉ định của giảng viên, không xác nhận độc lập hồ sơ phê duyệt.

Mã trong tên tệp là CNTT219V12511 nhưng nội dung ghi CNTT114V1. Bộ tài liệu giữ CNTT114V1. Tên học phần chính thức trong nguồn là “Lập trình cho AI và khoa học dữ liệu”; giữ tên này thay vì rút gọn trong đề thi.

|  |  |
| --- | --- |
| **Vị trí** | **Điều chỉnh** |
| Mục 7 | Thay mô tả đồ án A3 bằng thi thực hành |
| Mục 11 | Cá nhân 60 phút; chương trình, dữ liệu, API, Git; bỏ báo cáo dài/demo/bảo vệ và điểm cộng MCP riêng |
| Bảng đánh giá/CLO | Bổ sung minh chứng A3 cho CLO1 và CLO2; CLO3/4/5 tiếp tục đánh giá |
| Tuần 11–15 | Bỏ giao đề tài/hoàn thiện đồ án/bảo vệ; thay bằng luyện thực hành, API và ôn tập |
| Các mục khác | Giữ chương trình, giờ học, CLO/PLO, A2 và A\* |

# Chuẩn đầu ra nguyên văn

CLO 1: Viết được chương trình Python có cấu trúc: dùng đúng kiểu dữ liệu và cấu trúc điều khiển; định nghĩa và tái sử dụng hàm; chọn đúng cấu trúc dữ liệu (list, tuple, set, dict) cho từng bài toán; xử lý ngoại lệ và đọc/ghi tệp tin; tổ chức mã nguồn theo module.

CLO 2: Sử dụng được NumPy, Pandas, Matplotlib và Seaborn để nạp, làm sạch, biến đổi, tổng hợp và trực quan hóa dữ liệu từ tệp CSV/Excel, và diễn giải kết quả bằng ngôn ngữ nghiệp vụ.

CLO 3: Xây dựng, huấn luyện và đánh giá được mô hình học máy cơ bản (hồi quy, phân loại, phân cụm) bằng scikit-learn; chọn đúng chỉ số đánh giá cho từng loại bài toán và giải thích được ý nghĩa của chúng.

CLO 4: Thực hiện được một dự án khoa học dữ liệu hoàn chỉnh theo quy trình xác định bài toán → thu thập và tiền xử lý → khám phá dữ liệu → mô hình hóa → báo cáo; quản lý mã nguồn bằng Git và trình bày kết quả một cách thuyết phục, tuân thủ liêm chính học thuật.

CLO 5: Tích hợp được dịch vụ AI bên ngoài vào ứng dụng Python qua REST API và JSON (bao gồm API mô hình ngôn ngữ lớn), quản lý khóa API an toàn, và giải thích được kiến trúc cùng vai trò của Model Context Protocol trong việc kết nối dữ liệu với ứng dụng AI.

# Ma trận minh chứng A3

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **Bước** | **CLO** | **Điểm** | **Phút** | **Minh chứng** |
| B1 | CLO 1 | 1,5 | 8 | Hàm, module, JSON, ngoại lệ |
| B2 | CLO 2 | 1,5 | 10 | Pandas, tổng hợp và biểu đồ |
| B3 | CLO 3 | 2,5 | 15 | scikit-learn, chỉ số, diễn giải |
| B4 | CLO 5 | 3,0 | 18 | HTTP/JSON, lỗi, khóa, MCP |
| B5 | CLO 4 | 1,5 | 9 | Tích hợp, Git, báo cáo, nộp |

Chuẩn hóa điểm minh chứng A3: CLO1=B1/1,5×10; CLO2=B2/1,5×10; CLO3=B3/2,5×10; CLO4=B5/1,5×10; CLO5=B4/3×10. Tổng A3=B1+B2+B3+B4+B5. Không nhầm thứ tự B4 và B5. Ngưỡng đạt CLO toàn học phần và quy tắc tổng hợp các thành phần phải theo quy định đã phê duyệt, không tự đặt từ bộ đề này.

# Giới hạn độ phủ cần lưu ý

A3 lấy mẫu một họ mô hình trên mỗi đề; NumPy/Pandas/Matplotlib được dùng ở bài thi, Seaborn và Excel tiếp tục có minh chứng A1/A2. Bài 60 phút là quy trình thu gọn trên dữ liệu được cấp, không thay dự án dài hạn và thuyết trình của A2. Lịch sử Git phiên thi không chứng minh quá trình phát triển nhiều tuần.

Dịch vụ mô phỏng là tiến trình HTTP riêng, có xác thực giả lập và lỗi kiểm soát; kiểm tra được kỹ thuật REST/JSON và quản lý khóa nhưng không chứng minh đã tích hợp LLM thương mại thực. A1.2 tuần 13–14 phải tiếp tục thu minh chứng tích hợp dịch vụ AI bên ngoài như CLO5 yêu cầu. A3 chỉ yêu cầu giải thích và đề xuất MCP tool, đúng động từ “giải thích” trong CLO5; không bắt sinh viên triển khai MCP server trong 60 phút.

# Quy trình chuẩn bị và coi thi

* Cài Python phù hợp đề cương, Jupyter, NumPy, Pandas, Matplotlib, scikit-learn, Requests và Git trước thi. Phiên bản đề cương khuyến nghị được giữ nguyên; bản kiểm chứng dùng cấu hình máy hiện tại ghi trong Phien\_ban\_kiem\_thu.txt. Cần kiểm thử lại đúng ảnh máy phòng thi.
* Chỉ cấp một thư mục thi\_sinh/AIxx cho mỗi người. Giảng viên giữ riêng toàn bộ giang\_vien và tài liệu 03; không phát gói quản trị tổng hợp cho sinh viên.
* Chạy mock\_api\_server.py trên từng máy, chỉ bind 127.0.0.1; đặt EXAM\_API\_URL, EXAM\_API\_KEY và NO\_PROXY trong môi trường mà Jupyter kế thừa. Kiểm tra /health và sáu ca API trước thi. Không có chi phí API hoặc yêu cầu đăng nhập dịch vụ bên ngoài.
* Khởi tạo repo Git và cấu hình user.name/user.email cục bộ bằng thông tin thi trước khi tính giờ; tạo commit khởi tạo của giám thị. Thí sinh tạo thêm ít nhất hai commit thay đổi thực. Không cấu hình Git toàn cục và không push lên mạng.
* Trước giờ: kiểm tra notebook mở, import thư viện, đọc tệp, ghi thư mục và API hoạt động; chưa cho làm nhiệm vụ. Bắt đầu tính 60 phút sau khi phát và kiểm tra hạ tầng xong. 60 phút gồm lưu/nộp.
* Nếu máy chủ hoặc máy thi hỏng: ghi nhận thời điểm và lỗi, chuyển sang máy dự phòng có cấu hình giống nhau; bù giờ/thi bổ sung theo quy định Nhà trường. Không suy năng lực API từ sự cố dịch vụ ngoài mã của sinh viên.
* Thu ZIP, ghi nhận mã đề và thời điểm nộp; mở bundle kiểm tra lịch sử thực và .env không nằm trong tệp được theo dõi. Không chỉ chấm dựa vào ảnh chụp Git log.
* Chạy thử với sinh viên tương đương trước sử dụng chính thức. 60 phút và độ khó giữa các họ mô hình là mục tiêu thiết kế, chưa phải kết quả thi thử. Chỉ ghép trọn B1–B5 từ một mã đề để bảo đảm dữ liệu nhất quán.

# Kiểm chứng

Đã chạy toàn bộ 6 notebook đáp án, kiểm tra 36 ca API chính, thêm ca khóa sai HTTP 401, dữ liệu biên của hàm Python và lỗi ghi tệp; cả 6 đáp án hoàn thành. Đã kiểm tra tính duy nhất id, không thiếu đặc trưng, train/test tách biệt với đề có giám sát, tổng nhóm và Git bundle của 6 mã. Chưa thi thử với sinh viên và chưa kiểm tra trên ảnh máy phòng thi. Đã kiểm tra cấu trúc/nội dung DOCX; chưa kiểm tra trực quan phân trang trong Word ở phiên này, cần mở rà soát bố cục trước in.