<!-- source: S63 | 01-BAI-GIANG/Slides-PDF/W13b_API-cho-AI.pdf -->
# [S63] W13b_API-cho-AI.pdf

TKRHƯOỜAN CGÔ NĐGẠ IN HGỌHCỆ T THHÁÔI NBGÌN THIN D ƯVÀƠ NBÁGN DẪN
TRƯỜNG ĐẠI HỌC THÁI BÌNH DƯƠNG
KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN
API TRONG TRÍ TUỆ
NHÂN TẠO
TS. Phan Thanh Sơn, 0989.937.737, son.pt@tbd.edu.vn
Khánh Hoà, tháng 9 năm 2025
Khánh Hoà, tháng 9 năm 2025

NỘI DUNG
Khái niệm
Phân loại nhanh
Cơ chế lõi
Hiệu năng & chi phí
Bảo mật
Thực hành
2

01
KHÁI NIỆM API
3

Mục tiêu bài học
Bài học sẽ giúp học viên làm rõ mối liên hệ giữa
AI và API, nắm vững các loại giao diện chính và
thực hành gọi API thật trong vòng 100 phút.
Lợi ích tích hợp
Chuẩn đầu ra Tích hợp mô hình lớn AI thông qua API giúp
doanh nghiệp nhanh chóng triển khai, tiết
bài học
kiệm chi phí nghiên cứu và rút ngắn thời gian
ra mắt sản phẩm.
Động lực học tập
Hiểu rõ lợi ích của API AI sẽ tạo động lực cho
sinh viên tiếp tục học tập và ứng dụng kiến thức
vào thực tế.
4

API trong AI là gì?
API trong AI là plug-in chuẩn hóa cho khả năng AI. Nó giống như ổ điện giúp
bạn sử dụng điện mà không cần biết chi tiết về nhà máy phát điện. Có ba
nhóm API AI tiêu biểu: nhận dạng giọng nói, sinh ảnh, bổ sung văn bản.
5

02
PHÂN LOẠI API
6

API AI theo chức năng
Nhóm nhận thức
Nhóm sinh nội dung
Nhóm nhận thức bao gồm API nhận
Nhóm sinh nội dung bao gồm API
dạng giọng nói và thị giác. Ví dụ:
sinh văn bản, ảnh và video.
Google Cloud Speech-to-Text giúp
OpenAI DALL·E có thể tạo hình
chuyển đổi giọng nói thành
ảnh từ mô tả văn bản.
văn bản.
Nhóm nhận thức cao Nhóm ra quyết định
Nhóm nhận thức cao như Nhóm ra quyết định như API gợi ý
NLP và đồ thị tri thức. IBM Watson và học tăng cường. Amazon
Knowledge Graph là một ví dụ, Personalize giúp cá nhân hóa trải
giúp phân tích và liên kết dữ liệu. nghiệm người dùng.
7

Ba bậc mở theo mức độ
02
01
03
API cần đăng ký
|     |               |     |     |     | API  | cần  | đăng  | ký  | có  |     |           |     |     |     |
| --- | ------------- | --- | --- | --- | ---- | ---- | ----- | --- | --- | --- | --------- | --- | --- | --- |
|     | API công khai |     |     |     |      |      |       |     |     |     | API riêng |     |     |     |
sandbox và duyệt, ví dụ
| API     | công  | khai  |     | như  |       |         |       |        |     | API  | riêng  | chỉ   | dành  | cho   |
| ------- | ----- | ----- | --- | ---- | ----- | ------- | ----- | ------ | --- | ---- | ------ | ----- | ----- | ----- |
|         |       |       |     |      | dịch  | vụ  so  | khớp  | khuôn  |     |      |        |       |       |       |
| OpenAI  |       | GPT   | có  | thể  |       |         |       |        |     | nội  | bộ     | hoặc  | đối   | tác,  |
mặt, phù hợp với doanh
| dùng  | thử   | ngay,  | không  |      |         |     |      |      |      | đảm bảo an toàn dữ liệu  |     |     |     |     |
| ----- | ----- | ------ | ------ | ---- | ------- | --- | ---- | ---- | ---- | ------------------------ | --- | --- | --- | --- |
|       |       |        |        |      | nghiệp  | có  | yêu  | cầu  | bảo  |                          |     |     |     |     |
| cần   | đăng  | ký,    | phù    | hợp  |         |     |      |      |      | và tối ưu riêng.         |     |     |     |     |
mật.
với người mới bắt đầu.
8

03
CƠ CHẾ LÕI
9

REST và JSON
So sánh với SOAP và gRPC
Lý do REST thống trị
|       |             |          |     | SOAP       | quá  | nặng  | và    | gRPC   |
| ----- | ----------- | -------- | --- | ---------- | ---- | ----- | ----- | ------ |
| REST  | trở  thành  | chuẩn    |     |            |      |       |       |        |
|       |             |          |     | có  độ     | dốc  | học   | cao,  | trong  |
| thực  | tế  cho     | AI  API  | vì  |            |      |       |       |        |
|       |             |          |     | khi  REST  |      | và    | JSON  | phù    |
không trạng thái dễ mở
hợp với hiệu suất và dễ sử
| rộng,  | JSON  | nhẹ  | dễ  |     |     |     |     |     |
| ------ | ----- | ---- | --- | --- | --- | --- | --- | --- |
dụng.
đọc và HTTP phổ biến.
| Ví  dụ:  | API  | REST  | của  |     |     |     |     |     |
| -------- | ---- | ----- | ---- | --- | --- | --- | --- | --- |
OpenAI sử dụng JSON
để truyền dữ liệu.
10

Ba kiểu xác thực: Key, Token, OAuth
Key
Key nhanh nhưng dễ lộ, phù hợp với script nội bộ. Ví dụ: API Key của
Google Cloud.
Token OAuth
Token có hạn và thu hồi được, OAuth ủy quyền người dùng mà
phù hợp với ứng dụng di động.
không lộ mật khẩu, phù hợp với
Ví dụ: OAuth 2.0 Token của
đăng nhập nền tảng thứ ba.
Facebook API.
11

Vòng đời request-response
Client ghép URL và Header
01
Client ghép URL và Header để gửi yêu cầu đến server.
Phân giải DNS
02
Phân giải DNS để tìm địa chỉ IP của server.
Bắt tay TLS
03
Bắt tay TLS để đảm bảo an toàn kết nối.
12

Vòng đời request-response
| Server suy  | Server suy luận và xử lý yêu cầu, đây  |       |            |          |         |     |
| ----------- | -------------------------------------- | ----- | ---------- | -------- | ------- | --- |
| luận        | là bước thường gây độ trễ.             |       |            |          |         |     |
| Phân tích   | Phân                                   | tích  | gói  phản  | hồi  từ  | server  | để  |
| gói phản    | lấy kết quả.                           |       |            |          |         |     |
hồi
13

04
LẬP TRÌNH API
14

Lấy khóa OpenAI/Gemini trong 5 phút
Đăng ký tài khoản Tạo dự án và sao chép khóa
Đăng ký tài khoản OpenAI/Gemini Tạo dự án và sao chép khóa API
để bắt đầu lấy khóa API. để sử dụng.
Xác thực số điện thoại Bảo quản khóa
Xác thực số điện thoại để bảo mật Bảo quản khóa như mật khẩu
tài khoản. ngân hàng, tránh đẩy lên GitHub.
15

Gửi yêu cầu đầu tiên bằng curl
01
03
02
Lệnh curl
Kết quả trả về
Tham số quan trọng
| Sử  dụng  | lệnh  | curl  | để  gửi  | yêu  |     |     |     |     |     |     |     |
| --------- | ----- | ----- | -------- | ---- | --- | --- | --- | --- | --- | --- | --- |
Kết quả trả về bao gồm
Tham số model, prompt
cầu API. Ví dụ: curl -X POST -H
|                  |     |     |         |     |     |             |           |     | trường  | choices,  | chứa  |
| ---------------- | --- | --- | ------- | --- | --- | ----------- | --------- | --- | ------- | --------- | ----- |
|                  |     |     |         |     | và  | max_tokens  | là  quan  |     |         |           |       |
| "Authorization:  |     |     | Bearer  |     |     |             |           |     |         |           |       |
văn bản trả về từ AI.
|                |                    |          |               |     | trọng.  | Model           | chọn  | mô   |     |     |     |
| -------------- | ------------------ | -------- | ------------- | --- | ------- | --------------- | ----- | ---- | --- | --- | --- |
| YOUR_API_KEY"  |                    |          | -H  "Content- |     |         |                 |       |      |     |     |     |
|                |                    |          |               |     | hình    | AI,  prompt     | là    | đầu  |     |     |     |
| Type:          | application/json"  |          |               | -d  |         |                 |       |      |     |     |     |
|                |                    |          |               |     | vào     | và  max_tokens  |       | là   |     |     |     |
| '{"prompt":    |                    | "Hello,  | world!"}'     |     |         |                 |       |      |     |     |     |
giới hạn đầu ra.
https://api.openai.com/v1/engine
s/davinci-codex/completions
16

Gọi API trong Python
Xử lý ngoại lệ
|     |     |     |     |     | Chỉ  | cần  | bắt  |
| --- | --- | --- | --- | --- | ---- | ---- | ---- |
Script Python
|     |     |     |     |     | APIError  | cho  | xử  lý  |
| --- | --- | --- | --- | --- | --------- | ---- | ------- |
Sử dụng script Python tối giản:
|     |     |     |     |     | ngoại  | lệ,  giúp  | giảm  |
| --- | --- | --- | --- | --- | ------ | ---------- | ----- |
import openai, đặt khóa và gọi
áp lực tâm lý người
| Completion.create.  |     |     | Ví  | dụ:  |     |     |     |
| ------------------- | --- | --- | --- | ---- | --- | --- | --- |
mới.
| import  | openai;  | openai.api_key  |     |     |     |     |     |
| ------- | -------- | --------------- | --- | --- | --- | --- | --- |
= 'YOUR_API_KEY'; response
| =  openai.Completion.create  |     |     |           |     |     |     |     |
| ---------------------------- | --- | --- | --------- | --- | --- | --- | --- |
| (prompt='Hello,              |     |     | world!',  |     |     |     |     |
model='davinci')
17

Tạo route Flask
Tạo route Flask để nhận POST JSON từ client.
Gọi API và trả kết quả
Tích hợp API vào
Gọi API và trả kết quả cho client mà
microservice
không lộ khóa.
Flask
Ứng dụng thực tế
Frontend hoặc mini-app có thể gọi trực
tiếp mà không cần biết chi tiết về API.
18

05
HIỆU NĂNG & CHI PHÍ
19

Tính phí theo token và dự toán
Token là gì
Token  là đoạn từ chứ không phải số ký tự. Ví dụ: 'Hello' có 1 token, 'Xin
chào' có 2 token.
| Công thức tính phí |     |     |     |     | Dự toán chi phí |     |     |     |     |
| ------------------ | --- | --- | --- | --- | --------------- | --- | --- | --- | --- |
Chi phí = token đầu vào × đơn
|     |     |     |     |     | Sử  dụng  | liên  kết  | máy  | tính  | trực  |
| --- | --- | --- | --- | --- | --------- | ---------- | ---- | ----- | ----- |
giá + token đầu ra × đơn giá. Ví
|           |        |      |      |          | tuyến  | để  ước  | lượng  | chi  | phí  |
| --------- | ------ | ---- | ---- | -------- | ------ | -------- | ------ | ---- | ---- |
| dụ:  100  | token  | đầu  | vào  | và  200  |        |          |        |      |      |
trước khi phát triển.
| token  | đầu  | ra,  đơn  | giá  | 0.01  |     |     |     |     |     |
| ------ | ---- | --------- | ---- | ----- | --- | --- | --- | --- | --- |
USD/token.
20

Tối ưu độ trễ
Lưu cache kết quả
Trả về luồng
| Chọn node gần nhất |     |     |     |     |     | Rút gọn prompt |     |     | Lưu cache kết quả  |     |     |
| ------------------ | --- | --- | --- | --- | --- | -------------- | --- | --- | ------------------ | --- | --- |
để tái sử dụng mà
|                      |       |      | Trả   | về  luồng  | cho   |      |              |       |        |      |           |
| -------------------- | ----- | ---- | ----- | ---------- | ----- | ---- | ------------ | ----- | ------ | ---- | --------- |
|                      |       |      |       |            |       | Rút  | gọn  prompt  |       |        |      |           |
| Chọn                 | node  | gần  |       |            |       |      |              |       |        |      |           |
|                      |       |      |       |            |       |      |              |       | không  | cần  | gọi  lại  |
|                      |       |      | phép  | người      | dùng  |      |              |       |        |      |           |
| nhất để giảm độ trễ  |       |      |       |            |       | để   | giảm         | thời  |        |      |           |
API.
|     |     |     | thấy  | từng  | chữ  |     |     |     |     |     |     |
| --- | --- | --- | ----- | ----- | ---- | --- | --- | --- | --- | --- | --- |
gian suy luận.
mạng.
|     |     |     | xuất  | hiện,  | nâng  |     |     |     |     |     |     |
| --- | --- | --- | ----- | ------ | ----- | --- | --- | --- | --- | --- | --- |
cao trải nghiệm.
21

Mã lỗi và chiến lược thử lại
Lỗi phổ biến
01
Lỗi phổ biến: 401 khóa sai, 429 vượt tần suất, 500 server quá tải.
Chiến lược thử lại
02
Sử dụng backoff hàm mũ khi thử lại để giảm tải server.
Mã mẫu
Ví dụ mã Python: import time; def
retry_with_backoff(func, retries=3): for i in
03
range(retries): try: return func() except Exception as e:
time.sleep(2 ** i) raise e
22

06
BẢO MẬT
23

Xuất cảnh dữ liệu và tuân thủ giới hạn
02
01
03
Dữ liệu nhạy cảm
|                   |     |     |     | Ba  nhóm  | dữ  liệu  | nhạy  |     |              |     |     |     |
| ----------------- | --- | --- | --- | --------- | --------- | ----- | --- | ------------ | --- | --- | --- |
| Xuất cảnh dữ liệu |     |     |     |           |           |       |     | Nhà cung cấp |     |     |     |
cảm: thông tin cá nhân,
 trong nước
| Gọi  API  | ngoài  | nước  | có  |     |     |     |     |     |     |     |     |
| --------- | ------ | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
khuôn mặt, giọng nói.
| thể  kích          | hoạt  | đánh  | giá  |     |     |     | Cung  | cấp  | danh   | sách  | nhà  |
| ------------------ | ----- | ----- | ---- | --- | --- | --- | ----- | ---- | ------ | ----- | ---- |
| xuất cảnh dữ liệu. |       |       |      |     |     |     | cung  | cấp  | trong  | nước  | để   |
tránh rủi ro chính sách.
24

Biến môi trường
Startup có thể sử dụng biến môi trường để
quản lý khóa API.
Hệ thống quản lý khóa KMS
Quản lý khóa cấp
Doanh nghiệp vừa nên sử dụng KMS để
doanh nghiệp
quản lý khóa API.
Mô-đun bảo mật phần cứng HSM
Tài chính và doanh nghiệp lớn cần HSM để
đảm bảo an toàn khóa API.
25

07
XU HƯỚNG API
26

Xu hướng API AI thế hệ mới
Giao diện đa phương tiện thống nhất
API AI sẽ có giao diện đa phương tiện thống nhất, xử lý văn bản, ảnh
01
và giọng nói đồng thời.
Mô hình lớn cục bộ tư nhân
02 Mô hình lớn sẽ được triển khai cục bộ tư nhân, đảm bảo an
toàn dữ liệu.
Khả năng gọi hàm
API AI sẽ có khả năng gọi hàm, giúp lập trình viên dễ
03
dàng tích hợp và sử dụng.
27

THANKS