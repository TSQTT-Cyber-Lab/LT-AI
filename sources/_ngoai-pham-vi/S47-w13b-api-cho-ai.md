<!-- source: S47 | 01-BAI-GIANG/Slides/W13b_API-cho-AI.pptx -->
# [S47] W13b_API-cho-AI.pptx

<!-- Slide number: 1 -->

# API Trong Trí Tuệ Nhân Tạo

### Notes:

<!-- Slide number: 2 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:04-d0shoa475iks832je3c0.png](Image1.jpg)

NỘI DUNG
Khái niệm

Phân loại nhanh

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Cơ chế lõi

Hiệu năng & chi phí

Bảo mật

Thực hành

2

### Notes:

<!-- Slide number: 3 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
KHÁI NIỆM api
3

### Notes:

<!-- Slide number: 4 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Mục tiêu bài học
Bài học sẽ giúp học viên làm rõ mối liên hệ giữa AI và API, nắm vững các loại giao diện chính và thực hành gọi API thật trong vòng 100 phút.

Lợi ích tích hợp

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Tích hợp mô hình lớn AI thông qua API giúp doanh nghiệp nhanh chóng triển khai, tiết kiệm chi phí nghiên cứu và rút ngắn thời gian ra mắt sản phẩm.
Chuẩn đầu ra bài học
Động lực học tập
Hiểu rõ lợi ích của API AI sẽ tạo động lực cho sinh viên tiếp tục học tập và ứng dụng kiến thức vào thực tế.
4

### Notes:

<!-- Slide number: 5 -->

API trong AI là gì?
API trong AI là plug-in chuẩn hóa cho khả năng AI. Nó giống như ổ điện giúp bạn sử dụng điện mà không cần biết chi tiết về nhà máy phát điện. Có ba nhóm API AI tiêu biểu: nhận dạng giọng nói, sinh ảnh, bổ sung văn bản.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:28-d0shog475iks832je3hg.png](Image2.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:27-d0shofs75iks832je3gg.png](Image1.jpg)
5

### Notes:

<!-- Slide number: 6 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
02

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Phân loại api
6

### Notes:

<!-- Slide number: 7 -->

API AI theo chức năng
Nhóm nhận thức

Nhóm sinh nội dung

Nhóm nhận thức bao gồm API nhận dạng giọng nói và thị giác. Ví dụ: Google Cloud Speech-to-Text giúp chuyển đổi giọng nói thànhvăn bản.
Nhóm sinh nội dung bao gồm API sinh văn bản, ảnh và video. OpenAI DALL·E có thể tạo hình ảnh từ mô tả văn bản.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Nhóm nhận thức cao
Nhóm ra quyết định

Nhóm nhận thức cao nhưNLP và đồ thị tri thức. IBM Watson Knowledge Graph là một ví dụ, giúp phân tích và liên kết dữ liệu.
Nhóm ra quyết định như API gợi ý và học tăng cường. Amazon Personalize giúp cá nhân hóa trải nghiệm người dùng.
7

### Notes:

<!-- Slide number: 8 -->

Ba bậc mở theo mức độ

02

01

03

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
API cần đăng ký
API cần đăng ký có sandbox và duyệt, ví dụ dịch vụ so khớp khuôn mặt, phù hợp với doanh nghiệp có yêu cầu bảo mật.
API riêng
API công khai
API riêng chỉ dành cho nội bộ hoặc đối tác, đảm bảo an toàn dữ liệu và tối ưu riêng.
API công khai như OpenAI GPT có thể dùng thử ngay, không cần đăng ký, phù hợp với người mới bắt đầu.
8

### Notes:

<!-- Slide number: 9 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
03

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Cơ chế lõi
9

### Notes:

<!-- Slide number: 10 -->

REST và JSON

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:37-d0shoic75iks832je3jg.jpeg](Image1.jpg)

So sánh với SOAP và gRPC
Lý do REST thống trị

SOAP quá nặng và gRPC có độ dốc học cao, trong khi REST và JSON phù hợp với hiệu suất và dễ sử dụng.
REST trở thành chuẩn thực tế cho AI API vì không trạng thái dễ mở rộng, JSON nhẹ dễ đọc và HTTP phổ biến. Ví dụ: API REST của OpenAI sử dụng JSON để truyền dữ liệu.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
10

### Notes:

<!-- Slide number: 11 -->

Ba kiểu xác thực: Key, Token, OAuth
Key

Key nhanh nhưng dễ lộ, phù hợp với script nội bộ. Ví dụ: API Key của Google Cloud.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Token
OAuth

Token có hạn và thu hồi được, phù hợp với ứng dụng di động. Ví dụ: OAuth 2.0 Token của Facebook API.
OAuth ủy quyền người dùng mà không lộ mật khẩu, phù hợp với đăng nhập nền tảng thứ ba.
11

### Notes:

<!-- Slide number: 12 -->

Vòng đời request-response

Client ghép URL và Header

Client ghép URL và Header để gửi yêu cầu đến server.
01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Phân giải DNS

02

Phân giải DNS để tìm địa chỉ IP của server.
Bắt tay TLS

03
Bắt tay TLS để đảm bảo an toàn kết nối.

12

### Notes:

<!-- Slide number: 13 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:37-d0shoic75iks832je3kg.jpeg](Image1.jpg)

Vòng đời request-response

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Server suy luận
Server suy luận và xử lý yêu cầu, đây là bước thường gây độ trễ.

Phân tích gói phản hồi
Phân tích gói phản hồi từ server để lấy kết quả.

13

### Notes:

<!-- Slide number: 14 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
04

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Lập trình api
14

### Notes:

<!-- Slide number: 15 -->

Lấy khóa OpenAI/Gemini trong 5 phút

Đăng ký tài khoản
Tạo dự án và sao chép khóa

Đăng ký tài khoản OpenAI/Gemini để bắt đầu lấy khóa API.
Tạo dự án và sao chép khóa API để sử dụng.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Xác thực số điện thoại

Bảo quản khóa

Bảo quản khóa như mật khẩu ngân hàng, tránh đẩy lên GitHub.
Xác thực số điện thoại để bảo mật tài khoản.
15

### Notes:

<!-- Slide number: 16 -->

Gửi yêu cầu đầu tiên bằng curl

01

03
02
Lệnh curl
Kết quả trả về

Tham số quan trọng
Sử dụng lệnh curl để gửi yêu cầu API. Ví dụ: curl -X POST -H "Authorization: Bearer YOUR_API_KEY" -H "Content-Type: application/json" -d '{"prompt": "Hello, world!"}' https://api.openai.com/v1/engines/davinci-codex/completions
Kết quả trả về bao gồm trường choices, chứa văn bản trả về từ AI.
Tham số model, prompt và max_tokens là quan trọng. Model chọn mô hình AI, prompt là đầu vào và max_tokens là giới hạn đầu ra.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
16

### Notes:

<!-- Slide number: 17 -->

Gọi API trong Python

Xử lý ngoại lệ
Chỉ cần bắt APIError cho xử lý ngoại lệ, giúp giảm áp lực tâm lý người mới.
Script Python

Sử dụng script Python tối giản: import openai, đặt khóa và gọi Completion.create. Ví dụ: import openai; openai.api_key = 'YOUR_API_KEY'; response = openai.Completion.create (prompt='Hello, world!', model='davinci')

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

17

### Notes:

<!-- Slide number: 18 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Tạo route Flask
Tạo route Flask để nhận POST JSON từ client.

Gọi API và trả kết quả

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Tích hợp API vào microservice Flask
Gọi API và trả kết quả cho client mà không lộ khóa.
Ứng dụng thực tế
Frontend hoặc mini-app có thể gọi trực tiếp mà không cần biết chi tiết về API.
18

### Notes:

<!-- Slide number: 19 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
05

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Hiệu năng & Chi phí
19

### Notes:

<!-- Slide number: 20 -->

Tính phí theo token và dự toán

Token là gì
Token là đoạn từ chứ không phải số ký tự. Ví dụ: 'Hello' có 1 token, 'Xin chào' có 2 token.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Công thức tính phí
Dự toán chi phí
Chi phí = token đầu vào × đơn giá + token đầu ra × đơn giá. Ví dụ: 100 token đầu vào và 200 token đầu ra, đơn giá 0.01 USD/token.
Sử dụng liên kết máy tính trực tuyến để ước lượng chi phí trước khi phát triển.
20

### Notes:

<!-- Slide number: 21 -->

Tối ưu độ trễ

Lưu cache kết quả
Trả về luồng
Lưu cache kết quả để tái sử dụng mà không cần gọi lại API.
Rút gọn prompt
Chọn node gần nhất
Trả về luồng cho phép người dùng thấy từng chữ xuất hiện, nâng cao trải nghiệm.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Rút gọn prompt để giảm thời gian suy luận.
Chọn node gần nhất để giảm độ trễ mạng.
21

### Notes:

<!-- Slide number: 22 -->

Mã lỗi và chiến lược thử lại

Lỗi phổ biến

01
Lỗi phổ biến: 401 khóa sai, 429 vượt tần suất, 500 server quá tải.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Chiến lược thử lại

02

Sử dụng backoff hàm mũ khi thử lại để giảm tải server.
Mã mẫu
Ví dụ mã Python: import time; def retry_with_backoff(func, retries=3): for i in range(retries): try: return func() except Exception as e: time.sleep(2 ** i) raise e

03

22

### Notes:

<!-- Slide number: 23 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
06

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Bảo mật
23

### Notes:

<!-- Slide number: 24 -->

Xuất cảnh dữ liệu và tuân thủ giới hạn

02

01

03

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Dữ liệu nhạy cảm
Ba nhóm dữ liệu nhạy cảm: thông tin cá nhân, khuôn mặt, giọng nói.
Nhà cung cấp trong nước
Xuất cảnh dữ liệu
Gọi API ngoài nước có thể kích hoạt đánh giá xuất cảnh dữ liệu.
Cung cấp danh sách nhà cung cấp trong nước để tránh rủi ro chính sách.
24

### Notes:

<!-- Slide number: 25 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Biến môi trường
Startup có thể sử dụng biến môi trường để quản lý khóa API.

Hệ thống quản lý khóa KMS

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Quản lý khóa cấp doanh nghiệp
Doanh nghiệp vừa nên sử dụng KMS để quản lý khóa API.
Mô-đun bảo mật phần cứng HSM
Tài chính và doanh nghiệp lớn cần HSM để đảm bảo an toàn khóa API.
25

### Notes:

<!-- Slide number: 26 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
07

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Xu hướng api
26

### Notes:

<!-- Slide number: 27 -->

Xu hướng API AI thế hệ mới

Giao diện đa phương tiện thống nhất
API AI sẽ có giao diện đa phương tiện thống nhất, xử lý văn bản, ảnh và giọng nói đồng thời.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Mô hình lớn cục bộ tư nhân

Mô hình lớn sẽ được triển khai cục bộ tư nhân, đảm bảo an toàn dữ liệu.
02

Khả năng gọi hàm
API AI sẽ có khả năng gọi hàm, giúp lập trình viên dễ dàng tích hợp và sử dụng.

03

27

### Notes:

<!-- Slide number: 28 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:55-d0shoms75iks832je3m0.png](Image1.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
THANKS

### Notes: