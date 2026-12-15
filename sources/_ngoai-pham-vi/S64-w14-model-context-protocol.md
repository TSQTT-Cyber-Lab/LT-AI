<!-- source: S64 | 01-BAI-GIANG/Slides-PDF/W14_Model-Context-Protocol.pdf -->
# [S64] W14_Model-Context-Protocol.pdf

TKRHƯOỜAN CGÔ NĐGẠ IN HGỌHCỆ T THHÁÔI NBGÌN THIN D ƯVÀƠ NBÁGN DẪN
TRƯỜNG ĐẠI HỌC THÁI BÌNH DƯƠNG
KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN
AI
MCP
MODEL CONTEXT PROTOCOL
VÀ ỨNG DỤNG TRONG AI
TS. PHAN THANH SƠN
son.pt@tbd.edu.vn
0989.937.737
Khánh Hoà, tháng 9 năm 2025

01 Giới thiệu về Model Context Protocol (MCP)
02 Kiến trúc của MCP
CONTENTS
03 Ứng dụng của MCP
04 Triển vọng tương lai của MCP
05 Kết luận

AI
Part 01
Giới thiệu về Model
Context Protocol (MCP)

Định nghĩa và vai trò của MCP
Lịch sử hình Mục đích của
MCP là gì
thành của MCP MCP
MCP là giao thức kết nối dành
MCP được thiết kế để cung cấp
MCP được Anthropic giới thiệu
cho AI, đặc biệt là các mô hình
ngữ cảnh (dữ liệu, công cụ, gợi
vào cuối tháng 11 năm 2024, lấy
ngôn ngữ lớn (LLMs), giúp dễ
ý) cho các mô hình AI, thu hẹp
cảm hứng từ Language Server
dàng truy cập và sử dụng dữ
khoảng cách giữa AI và các
Protocol (LSP).
liệu bên ngoài.
nguồn dữ liệu bên ngoài một
Tính đến tháng 3/2025 đã có
MCP giống như cổng USB-C
cách an toàn. Hướng tới việc
hơn 250 máy chủ (MCP Servers)
của AI, tạo ra một cổng vào duy
chuẩn hóa các tích hợp trong
được xây dựng, do Anthropic và
nhất để mọi trợ lý AI kết nối với
phát triển AI, giảm sự phân
cộng đồng cùng phát triển.
tệp, cơ sở dữ liệu, API hay công
mảnh và tạo ra một hệ sinh thái
cụ khác.
có thể kết hợp.

So sánh MCP với API truyền thống
Mục đích
MCP tập trung vào việc cung cấp ngữ cảnh cho các mô hình AI, đặc biệt
là LLMs, nhằm thu hẹp khoảng cách giữa AI và các nguồn dữ liệu bên
01
ngoài một cách an toàn.
API truyền thống là các giao diện chung, cho phép phần mềm gửi yêu cầu
và nhận phản hồi từ dịch vụ web hoặc hệ thống bên ngoài, không tập
trung vào việc cung cấp ngữ cảnh tiêu chuẩn hóa cho AI.
Giao tiếp
MCP sử dụng mô hình client- server với các kết nối an toàn, một – một,
02 dựa trên JSON- RPC 2.0. Hỗ trợ giao tiếp hai chiều, thời gian thực (SSE,
WebSockets) và STDIO.
API truyền thống thường sử dụng mô hình yêu cầu- phản hồi (REST,
SOAP), nơi AI cần biết cách gọi API, phân tích phản hồi và tích hợp thông
tin vào ngữ cảnh của mình.
Tiêu chuẩn hóa
MCP cung cấp một giao thức thống nhất, cho phép các máy chủ hoạt
động theo kiểu “cắm là chạy”, giảm sự phân mảnh và tạo ra hệ sinh thái
có thể kết hợp.
API truyền thống sử dụng nhiều giao thức khác nhau (REST, SOAP,
GraphQL…) và có thể yêu cầu tích hợp tùy chỉnh cho mỗi dịch vụ, dẫn đến
sự không đồng nhất và phức tạp trong tích hợp.

Mục đích
MCP tập trung vào việc cung cấp ngữ cảnh cho các mô hình AI, đặc biệt
là LLMs, nhằm thu hẹp khoảng cách giữa AI và các nguồn dữ liệu bên
01
ngoài một cách an toàn.
API truyền thống là các giao diện chung, cho phép phần mềm gửi yêu cầu
và nhận phản hồi từ dịch vụ web hoặc hệ thống bên ngoài, không tập
trung vào việc cung cấp ngữ cảnh tiêu chuẩn hóa cho AI.
Giao tiếp
MCP sử dụng mô hình client- server với các kết nối an toàn, một – một,
dựa trên JSON- RPC 2.0. Hỗ trợ giao tiếp hai chiều, thời gian thực (SSE,
02
WebSockets) và STDIO.
API truyền thống thường sử dụng mô hình yêu cầu- phản hồi (REST,
SOAP), nơi AI cần biết cách gọi API, phân tích phản hồi và tích hợp thông
tin vào ngữ cảnh của mình.
Tiêu chuẩn hóa
MCP cung cấp một giao thức thống nhất, cho phép các máy chủ hoạt
động theo kiểu “cắm là chạy”, giảm sự phân mảnh và tạo ra hệ sinh thái
03
có thể kết hợp.
API truyền thống sử dụng nhiều giao thức khác nhau (REST, SOAP,
GraphQL…) và có thể yêu cầu tích hợp tùy chỉnh cho mỗi dịch vụ, dẫn đến
sự không đồng nhất và phức tạp trong tích hợp.

Giao tiếp
MCP sử dụng mô hình client- server với các kết nối an toàn, một – một,
dựa trên JSON- RPC 2.0. Hỗ trợ giao tiếp hai chiều, thời gian thực (SSE,
WebSockets) và STDIO.
API truyền thống thường sử dụng mô hình yêu cầu- phản hồi (REST,
SOAP), nơi AI cần biết cách gọi API, phân tích phản hồi và tích hợp thông
tin vào ngữ cảnh của mình.
Tiêu chuẩn hóa
MCP cung cấp một giao thức thống nhất, cho phép các máy chủ hoạt
động theo kiểu “cắm là chạy”, giảm sự phân mảnh và tạo ra hệ sinh thái
03
có thể kết hợp.
API truyền thống sử dụng nhiều giao thức khác nhau (REST, SOAP,
GraphQL…) và có thể yêu cầu tích hợp tùy chỉnh cho mỗi dịch vụ, dẫn đến
sự không đồng nhất và phức tạp trong tích hợp.
Cấu trúc và thiết kế
MCP thiết kế dạng ngữ cảnh, tích hợp vào luồng hội thoại của mô hình,
linh hoạt và ít cứng nhắc về cấu trúc.Cho phép mô hình gọi các chức
năng và xử lý kết quả trong cùng một ngữ cảnh hội thoại, dễ dàng tích
hợp các chức năng mới mà không cần thay đổi lớn về kiến trúc.
API thiết kế theo endpoint cố định với cú pháp và cấu trúc nghiêm ngặt,
yêu cầu tuân thủ các giao thức, phương thức và định dạng dữ liệu đã
được xác định từ trước.Phân tách rõ ràng giữa request và response, yêu
cầu cập nhật rõ ràng cho mỗi chức năng mới.

Tiêu chuẩn hóa
MCP cung cấp một giao thức thống nhất, cho phép các máy chủ hoạt
động theo kiểu “cắm là chạy”, giảm sự phân mảnh và tạo ra hệ sinh thái
có thể kết hợp.
API truyền thống sử dụng nhiều giao thức khác nhau (REST, SOAP,
GraphQL…) và có thể yêu cầu tích hợp tùy chỉnh cho mỗi dịch vụ, dẫn đến
sự không đồng nhất và phức tạp trong tích hợp.
Cấu trúc và thiết kế
MCP thiết kế dạng ngữ cảnh, tích hợp vào luồng hội thoại của mô hình,
linh hoạt và ít cứng nhắc về cấu trúc.Cho phép mô hình gọi các chức
năng và xử lý kết quả trong cùng một ngữ cảnh hội thoại, dễ dàng tích
04
hợp các chức năng mới mà không cần thay đổi lớn về kiến trúc.
API thiết kế theo endpoint cố định với cú pháp và cấu trúc nghiêm ngặt,
yêu cầu tuân thủ các giao thức, phương thức và định dạng dữ liệu đã
được xác định từ trước.Phân tách rõ ràng giữa request và response, yêu
cầu cập nhật rõ ràng cho mỗi chức năng mới.
Tính tương tác
MCP cho phép tương tác hai chiều liên tục giữa mô hình LLM và các hệ
thống bên ngoài.Mô hình có thể phân tích, xử lý và tích hợp kết quả trong
cùng một ngữ cảnh hội thoại, hỗ trợ luồng công việc phức tạp với nhiều
lần tương tác qua lại.
API tương tác thường là một chiều: gửi request, nhận response.Các cuộc
gọi API riêng biệt nhau và không tự động duy trì ngữ cảnh giữa các lần
gọi, yêu cầu lập trình viên xử lý kết quả và quản lý luồng công việc.

Cấu trúc và thiết kế
MCP thiết kế dạng ngữ cảnh, tích hợp vào luồng hội thoại của mô hình,
linh hoạt và ít cứng nhắc về cấu trúc.Cho phép mô hình gọi các chức
năng và xử lý kết quả trong cùng một ngữ cảnh hội thoại, dễ dàng tích
hợp các chức năng mới mà không cần thay đổi lớn về kiến trúc.
API thiết kế theo endpoint cố định với cú pháp và cấu trúc nghiêm ngặt,
yêu cầu tuân thủ các giao thức, phương thức và định dạng dữ liệu đã
được xác định từ trước.Phân tách rõ ràng giữa request và response, yêu
cầu cập nhật rõ ràng cho mỗi chức năng mới.
Tính tương tác
MCP cho phép tương tác hai chiều liên tục giữa mô hình LLM và các hệ
thống bên ngoài.Mô hình có thể phân tích, xử lý và tích hợp kết quả trong
05
cùng một ngữ cảnh hội thoại, hỗ trợ luồng công việc phức tạp với nhiều
lần tương tác qua lại.
API tương tác thường là một chiều: gửi request, nhận response.Các cuộc
gọi API riêng biệt nhau và không tự động duy trì ngữ cảnh giữa các lần
gọi, yêu cầu lập trình viên xử lý kết quả và quản lý luồng công việc.
Khả năng mở rộng chức năng
MCP cho phép LLM mở rộng khả năng của mình thông qua việc gọi các
công cụ bên ngoài.Mô hình có thể "học" sử dụng các công cụ mới thông
qua mô tả và ví dụ, dễ dàng tích hợp các chức năng mới mà không cần
thay đổi lớn về kiến trúc.
API yêu cầu cập nhật rõ ràng cho mỗi chức năng mới.Cần định nghĩa
chính xác về endpoint, tham số và cấu trúc dữ liệu trả về, thường yêu cầu
tài liệu kỹ thuật chi tiết cho mỗi thay đổi.

Tính tương tác
MCP cho phép tương tác hai chiều liên tục giữa mô hình LLM và các hệ
thống bên ngoài.Mô hình có thể phân tích, xử lý và tích hợp kết quả trong
cùng một ngữ cảnh hội thoại, hỗ trợ luồng công việc phức tạp với nhiều
lần tương tác qua lại.
API tương tác thường là một chiều: gửi request, nhận response.Các cuộc
gọi API riêng biệt nhau và không tự động duy trì ngữ cảnh giữa các lần
gọi, yêu cầu lập trình viên xử lý kết quả và quản lý luồng công việc.
Khả năng mở rộng chức năng
MCP cho phép LLM mở rộng khả năng của mình thông qua việc gọi các
công cụ bên ngoài.Mô hình có thể "học" sử dụng các công cụ mới thông
06
qua mô tả và ví dụ, dễ dàng tích hợp các chức năng mới mà không cần
thay đổi lớn về kiến trúc.
API yêu cầu cập nhật rõ ràng cho mỗi chức năng mới.Cần định nghĩa
chính xác về endpoint, tham số và cấu trúc dữ liệu trả về, thường yêu cầu
tài liệu kỹ thuật chi tiết cho mỗi thay đổi.
Tính tự nhiên và dễ sử dụng
MCP tương tác gần với ngôn ngữ tự nhiên, giảm khoảng cách giữa con
người và hệ thống.Không yêu cầu người dùng hiểu về API hoặc cấu trúc
kỹ thuật phức tạp, tích hợp mượt mà vào trải nghiệm hội thoại.
API yêu cầu hiểu biết kỹ thuật để thiết kế và sử dụng.Cần làm việc với
JSON, XML hoặc các định dạng dữ liệu cụ thể khác, thường đòi hỏi công
cụ trung gian để kiểm thử và gỡ lỗi.

Khả năng mở rộng chức năng
MCP cho phép LLM mở rộng khả năng của mình thông qua việc gọi các
công cụ bên ngoài.Mô hình có thể "học" sử dụng các công cụ mới thông
qua mô tả và ví dụ, dễ dàng tích hợp các chức năng mới mà không cần
thay đổi lớn về kiến trúc.
API yêu cầu cập nhật rõ ràng cho mỗi chức năng mới.Cần định nghĩa
chính xác về endpoint, tham số và cấu trúc dữ liệu trả về, thường yêu cầu
tài liệu kỹ thuật chi tiết cho mỗi thay đổi.
Tính tự nhiên và dễ sử dụng
MCP tương tác gần với ngôn ngữ tự nhiên, giảm khoảng cách giữa con
người và hệ thống.Không yêu cầu người dùng hiểu về API hoặc cấu trúc
kỹ thuật phức tạp, tích hợp mượt mà vào trải nghiệm hội thoại.
07
API yêu cầu hiểu biết kỹ thuật để thiết kế và sử dụng.Cần làm việc với
JSON, XML hoặc các định dạng dữ liệu cụ thể khác, thường đòi hỏi công
cụ trung gian để kiểm thử và gỡ lỗi.

MCP phù hợp cho
Tương tác liên tục
MCP phù hợp cho các trường hợp
yêu cầu tương tác liên tục giữa AI và
Ứng dụng đa bước
các công cụ/dịch vụ khác.
Trợ lý AI linh hoạt
MCP phù hợp cho các ứng dụng
Hỗ trợ luồng công việc phức tạp,
MCP phù hợp cho trợ lý AI cần yêu cầu xử lý ngữ cảnh phức tạp và
giúp mô hình AI mở rộng khả năng
tương tác với hệ thống bên ngoài đa bước.
qua việc gọi công cụ bên ngoài.
một cách linh hoạt, xử lý ngữ cảnh Hỗ trợ luồng công việc phức tạp với
phức tạp và đa bước. nhiều lần tương tác qua lại, giúp mô
Hỗ trợ các luồng công việc phức tạp, hình AI mở rộng khả năng qua việc
giúp mô hình AI mở rộng khả năng gọi công cụ bên ngoài.
qua việc gọi công cụ bên ngoài.

API truyền thống phù hợp cho
Hệ thống quy trình rõ ràng Hệ thống yêu cầu hiệu suất cao
API phù hợp cho các hệ thống có quy trình API phù hợp cho các hệ thống yêu cầu hiệu
xác định rõ ràng và cấu trúc dữ liệu ổn định. suất cao và độ trễ thấp.
Phân tách rõ ràng giữa request và response,
Phân tách rõ ràng giữa request và response,
yêu cầu tuân thủ giao thức, phương thức và
yêu cầu tuân thủ giao thức, phương thức và
định dạng dữ liệu đã xác định.
định dạng dữ liệu đã xác định.
Tích hợp dịch vụ không
liên quan đến AI
API phù hợp cho các trường hợp tích hợp
giữa các dịch vụ không liên quan đến AI.
Phân tách rõ ràng giữa request và response,
yêu cầu tuân thủ giao thức, phương thức và
định dạng dữ liệu đã xác định.

Lợi ích của MCP
Giảm thời gian phát triển
Lập trình viên không cần xây dựng tích hợp riêng cho từng nguồn
dữ liệu hay công cụ vì đã có sẵn hàng trăm MCP Server cho các
nhiệm vụ phổ biến, chỉ việc kết nối là đã có thể hoạt động.
Tăng cường khả năng tương tác
Ứng dụng AI có thể kết nối liền mạch với file, cơ sở dữ liệu, API
hoặc bất kỳ công cụ nào tuân theo MCP mà không cần biết chi
tiết bên trong.
Tính mô đun hóa
Các chức năng chung như xác thực, ghi log, theo dõi tiến độ đều
được chuẩn hóa và tái sử dụng khắp hệ sinh thái, giúp code sạch
hơn và dễ bảo trì.

AI
Part 02
Kiến trúc của MCP

MCP Hosts
Vai trò của Hosts
Các Host là ứng dụng AI như chatbot (ví dụ Claude, ChatGPT, Gemini
Desktop), IDE tích hợp AI, có nhu cầu truy cập ngữ cảnh từ bên ngoài để tạo
phản hồi chính xác.
Khi cần dữ liệu hay công cụ, Host sẽ sử dụng Client nội bộ để khởi tạo phiên
kết nối đến Server phù hợp.
Ví dụ về Hosts
Một chatbot sử dụng MCP để truy cập dữ liệu từ cơ sở dữ liệu người dùng, từ
đó tạo ra phản hồi chính xác và kịp thời.

MCP Clients
Vai trò của Clients Ví dụ về Clients
MCP Client đóng vai trò quan trọng trong việc cải Một ứng dụng AI sử dụng MCP Client để kết nối với
thiện tương tác giữa người dùng và các mô hình MCP Server, từ đó truy cập dữ liệu từ cơ sở dữ liệu
ngôn ngữ lớn. người dùng.
MCP Client là thành phần nằm trong Host, làm MCP Client giúp bác sĩ truy cập thông tin bệnh án, hình
“cầu nối thông minh” thiết lập một kết nối 1-1 an ảnh y tế và tài liệu nghiên cứu trong một giao diện duy nhất.
toàn giữa Host và từng Server, duy trì phiên làm Các tổ chức tài chính sử dụng MCP Client để phân tích
việc riêng biệt. thị trường và đưa ra quyết định đầu tư.
Khi Host cần truy cập dữ liệu hoặc công cụ, Client MCP Client được sử dụng trong các nền tảng học tập
sẽ gửi request theo JSON-RPC đến Server, nhận để theo dõi tiến độ của học viên. Hệ thống phân tích
về response rồi trả lại cho Host để xử lý tiếp. khó khăn cụ thể mà học viên đang gặp phải, kết hợp
với lịch sử học tập và phong cách học của họ để đề
xuất tài liệu học tập phù hợp.

MCP Servers
Vai trò của Servers Ví dụ về Servers
Server là các chương trình tuân Một MCP Server cung cấp dữ
theo chuẩn MCP, cung cấp ba loại liệu từ cơ sở dữ liệu người dùng,
khả năng chính để AI sử dụng: từ đó AI có thể truy cập và sử
Resources (dữ liệu thô), Tools dụng dữ liệu để tạo ra phản hồi
(các hành động có thể thực thi) và chính xác.
Prompts (mẫu hội thoại hoặc Ứng dụng sẽ gửi yêu cầu đến
workflow đã tối ưu). MCP server để lấy danh sách tool
Các Server này kết nối với Local khả dụng. Ứng dụng sau đó gửi
Data Sources và Remote câu hỏi và tool đến LM.
Services để thực hiện chức năng
của mình.

Local Data Sources
Ví dụ về Local Data Sources
Vai trò của Local Data Sources
Một File System Server cho phép AI đọc, ghi
Local Data Sources bao gồm tệp trên ổ đĩa, cơ
và phân tích file cục bộ của người dùng, từ đó
sở dữ liệu nội bộ hoặc dịch vụ mạng LAN mà
AI có thể sử dụng dữ liệu để tạo ra phản hồi
Server có thể truy cập trực tiếp.
chính xác, phù hợp với người dùng.
Ví dụ, một File System Server cho phép AI đọc,
ghi và phân tích file cục bộ của người dùng.

Remote Services
Vai trò của Remote Services Ví dụ về Remote Services
Remote Services là các API hoặc ứng dụng Một GitHub Server sử dụng API của GitHub
web trên Internet mà Server gọi đến để lấy để quản lý kho mã hoặc truy vấn các issue,
dữ liệu hoặc thực hiện công việc. từ đó AI có thể sử dụng dữ liệu để tạo ra
phản hồi chính xác.

AI
Part 03
Ứng dụng của MCP

Kết nối với dữ liệu và công cụ bên ngoài
Ví dụ về kết nối với dữ liệu Lợi ích của kết nối với dữ liệu
02
01
và công cụ bên ngoài và công cụ bên ngoài
Giao thức này cho phép trợ lý AI
MCP giúp giảm bớt công sức lập
(như Claude) truy cập file, cơ sở
trình và rút ngắn thời gian phát
dữ liệu, API… Nhờ đó, AI có thể
triển, từ đó giúp ứng dụng AI có
tóm tắt tài liệu, tạo issue trên
khả năng tương tác với các nguồn
GitHub hay thao tác trực tiếp với
dữ liệu và công cụ bên ngoài một
hệ thống của bạn.
cách linh hoạt và hiệu quả.

Tích hợp nhiều hệ thống khác nhau
Ví dụ về tích hợp nhiều Lợi ích của tích hợp nhiều
hệ thống khác nhau hệ thống khác nhau
Thay vì phải xây dựng từng kết nối MCP giúp ứng dụng AI có khả năng
riêng lẻ, MCP chuẩn hóa giao tiếp tương tác với các nguồn dữ liệu và
giữa AI và các nguồn dữ liệu/công công cụ bên ngoài một cách linh
cụ. Điều này giúp giảm bớt công sức hoạt và hiệu quả, từ đó giúp giảm
lập trình và rút ngắn thời gian phát bớt công sức lập trình và rút ngắn
triển. thời gian phát triển.

Thực hiện quy trình phức tạp đa bước
Ví dụ về thực hiện quy trình phức tạp đa bước
Một trợ lý AI dùng MCP có thể tự động hóa cả chuỗi công việc: lên
lịch họp, đặt phòng, gửi email xác nhận, cập nhật ngân sách…
Lợi ích của thực hiện quy trình phức tạp đa bước
MCP giúp ứng dụng AI có khả năng thực hiện quy trình phức
tạp đa bước một cách linh hoạt và hiệu quả, từ đó giúp giảm bớt
công sức lập trình và rút ngắn thời gian phát triển.

Các ứng dụng khác
| ❖ Điều    |       | khiển |      | robot |       | và              | thiết |         | bị thông |        | minh. |
| --------- | ----- | ----- | ---- | ----- | ----- | --------------- | ----- | ------- | -------- | ------ | ----- |
| ❖ Hợp     |       | tác   | giữa |       | nhiều |                 | tác   | nhân    |          | AI     |       |
| ❖ Tạo     |       | trợ   | lý   | AI    | cá    | nhân            |       | hóa     |          |        |       |
| ❖ Quản    |       | trị   | và   | bảo   |       | mật             | cho   | doanh   |          | nghiệp |       |
| ❖ Ứng     |       | dụng  |      | trong |       | thiết           |       | kế công |          | nghiệp |       |
| ❖ Chatbot |       |       | và   | trợ   |       | lý ảo           | thông |         | minh     |        |       |
| ❖ Hệ      | thống |       |      | gợi   | ý     | (recommendation |       |         |          |        |       |
| ❖ Hỗ      | trợ   |       | lập  | trình |       |                 |       |         |          |        |       |
| ❖ Tự      | động  |       | hóa  |       | quy   | trình           |       | doanh   |          | nghiệp |       |

AI
Part 04
Triển vọng tương lai
của MCP

Phát triển hệ sinh thái
01 Ví dụ về phát triển hệ sinh thái
Giao thức này đã thu hút nhiều nhà phát triển, do cả Anthropic và cộng đồng đóng góp.
Điều này cho thấy MCP đang được chấp nhận và mở rộng nhanh chóng.
02 Lợi ích của phát triển hệ sinh thái
MCP giúp ứng dụng AI có khả năng tương tác với các nguồn dữ liệu và công cụ bên
ngoài một cách linh hoạt và hiệu quả, từ đó giúp giảm bớt công sức lập trình và rút
ngắn thời gian phát triển.

Tiềm năng trở thành chuẩn mực chung
Ví dụ về tiềm năng trở thành
chuẩn mực chung
| MCP  | có  khả  | năng  | được  | các  tổ  | chức  | như  |     |     |     |     |     |
| ---- | -------- | ----- | ----- | -------- | ----- | ---- | --- | --- | --- | --- | --- |
IEEE công nhận, đồng thời có thể mở rộng
| để  quản  | lý  | dữ  liệu  | đa  | phương  | thức  | (văn  |     |     |     |     |     |
| --------- | --- | --------- | --- | ------- | ----- | ----- | --- | --- | --- | --- | --- |
bản, hình ảnh, âm thanh).
Lợi ích của tiềm năng trở
thành chuẩn mực chung
MCP giúp ứng dụng AI có khả năng tương
tác với các nguồn dữ liệu và công cụ bên
ngoài một cách linh hoạt và hiệu quả, từ đó
|     |     |     |     |     |     |     | giúp  giảm  | bớt  công  | sức  lập  | trình  | và  rút  |
| --- | --- | --- | --- | --- | --- | --- | ----------- | ---------- | --------- | ------ | -------- |
ngắn thời gian phát triển.

Kết hợp với công nghệ khác
Ví dụ về kết hợp với công nghệ khác Lợi ích của kết hợp với công nghệ khác
Trong tương lai, MCP có thể tích hợp với MCP giúp ứng dụng AI có khả năng tương tác
blockchain để tăng bảo mật, hay các nền tảng với các nguồn dữ liệu và công cụ bên ngoài
công nghiệp để tự động hóa thiết kế, sản xuất. một cách linh hoạt và hiệu quả, từ đó giúp
giảm bớt công sức lập trình và rút ngắn thời
gian phát triển.

Kích thích sáng tạo
Cơ hội cho lập trình viên
Sáng tạo với AI
Với giao thức mở và tiêu chuẩn hóa, các nhà  Việc làm chủ MCP sẽ giúp bạn tận dụng dữ
|       |        |           |            |       |        | liệu thời | gian thực | và tạo | ra các | giải pháp | AI  |
| ----- | ------ | --------- | ---------- | ----- | ------ | --------- | --------- | ------ | ------ | --------- | --- |
| phát  | triển  | dễ  dàng  | xây  dựng  | thêm  | nhiều  |           |           |        |        |           |     |
server phức tạp, mở rộng khả năng của AI, từ  tiên tiến, đặc biệt là cộng đồng dev Việt Nam
chatbot chuyên nghiệp đến hệ thống tự động  có thể tham gia đóng góp và phát triển các
| hóa doanh nghiệp. |     |     |     |     |     | công cụ | phù hợp | với nhu | cầu trong | nước |     |
| ----------------- | --- | --- | --- | --- | --- | ------- | ------- | ------- | --------- | ---- | --- |

AI
Part 05
Kết luận

Lựa chọn phù hợp
Việc lựa chọn giữa MCP và API truyền thống phụ
01
thuộc vào bản chất của ứng dụng và vai trò của AI
trong hệ thống đó.
MCP phù hợp cho các trường hợp yêu cầu tương
02
tác linh hoạt và ngữ cảnh phức tạp, trong khi API
phù hợp cho các hệ thống có quy trình rõ ràng và
yêu cầu hiệu suất cao.

AI
Trân trọng cảm ơn