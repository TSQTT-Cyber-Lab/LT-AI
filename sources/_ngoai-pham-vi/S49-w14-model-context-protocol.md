<!-- source: S49 | 01-BAI-GIANG/Slides/W14_Model-Context-Protocol.pptx -->
# [S49] W14_Model-Context-Protocol.pptx

<!-- Slide number: 1 -->

![](Picture1.jpg)

![](GoogleShape82p14.jpg)
TRƯỜNG ĐẠI HỌC VICTORIA THÁI BÌNH DƯƠNG
KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN
AI

MCP
MODEL CONTEXT PROTOCOLVÀ ỨNG DỤNG TRONG AI

        TS. PHAN THANH SƠN
        son.pt@tbd.edu.vn
        0989.937.737

![](Picture4.jpg)

![](Picture7.jpg)

![](Picture8.jpg)
Khánh Hoà, tháng 9 năm 2025

### Notes:
Trước đây, việc kết nối trí tuệ nhân tạo (AI) với các công cụ, ứng dụng hoặc cơ sở dữ liệu bên thứ ba thường yêu cầu viết code tùy chỉnh, sử dụng plugin cho từng nguồn dữ liệu hoặc API riêng biệt. Điều này gây ra không ít khó khăn và bất cập. Do đó, Model Context Protocol (MCP) – một giao thức mã nguồn mở đã ra đời, giúp AI truy cập nhiều nguồn ngữ cảnh khác nhau một cách thuận tiện và dễ dàng hơn.
Vậy MCP là gì và tại sao nó quan trọng cho việc tích hợp AI vào các công cụ mà chúng ta đang sử dụng?

<!-- Slide number: 2 -->

01
02
03
04
05

CONTENTS

<!-- Slide number: 3 -->

![](Picture1.jpg)
01
AI
Part
Giới thiệu về Model Context Protocol (MCP)

<!-- Slide number: 4 -->

Định nghĩa và vai trò của MCP

MCP là gì
MCP là giao thức kết nối dành cho AI, đặc biệt là các mô hình ngôn ngữ lớn (LLMs), giúp dễ dàng truy cập và sử dụng dữ liệu bên ngoài.
MCP giống như cổng USB‑C của AI, tạo ra một cổng vào duy nhất để mọi trợ lý AI kết nối với tệp, cơ sở dữ liệu, API hay công cụ khác.

Mục đích của MCP
MCP được thiết kế để cung cấp ngữ cảnh (dữ liệu, công cụ, gợi ý) cho các mô hình AI, thu hẹp khoảng cách giữa AI và các nguồn dữ liệu bên ngoài một cách an toàn. Hướng tới việc chuẩn hóa các tích hợp trong phát triển AI, giảm sự phân mảnh và tạo ra một hệ sinh thái có thể kết hợp.

Lịch sử hình thành của MCP
MCP được Anthropic giới thiệu vào cuối tháng 11 năm 2024, lấy cảm hứng từ Language Server Protocol (LSP).
Tính đến tháng 3/2025 đã có hơn 250 máy chủ (MCP Servers) được xây dựng, do Anthropic và cộng đồng cùng phát triển.

### Notes:
Có thể hình dung MCP như một cầu nối giao tiếp hai chiều giữa mô hình AI và các công cụ, dịch vụ và nguồn dữ liệu bên thứ ba. MCP giúp mô hình AI truy cập dữ liệu, hiểu rõ hơn về ngữ cảnh, từ đó phản hồi yêu cầu của người dùng chính xác và thông minh hơn.
MCP thực chất là một giao thức nguồn mở (open-source protocol), được thiết kế để kết nối các mô hình/trợ lý AI với các nguồn dữ liệu như CRM, Slack hoặc development server trong doanh nghiệp một cách an toàn và bảo mật.

<!-- Slide number: 5 -->

So sánh MCP với API truyền thống

Mục đích

MCP tập trung vào việc cung cấp ngữ cảnh cho các mô hình AI, đặc biệt là LLMs, nhằm thu hẹp khoảng cách giữa AI và các nguồn dữ liệu bên ngoài một cách an toàn.
API truyền thống là các giao diện chung, cho phép phần mềm gửi yêu cầu và nhận phản hồi từ dịch vụ web hoặc hệ thống bên ngoài, không tập trung vào việc cung cấp ngữ cảnh tiêu chuẩn hóa cho AI.
01

Giao tiếp

MCP sử dụng mô hình client- server với các kết nối an toàn, một – một, dựa trên JSON- RPC 2.0. Hỗ trợ giao tiếp hai chiều, thời gian thực (SSE, WebSockets) và STDIO.
API truyền thống thường sử dụng mô hình yêu cầu- phản hồi (REST, SOAP), nơi AI cần biết cách gọi API, phân tích phản hồi và tích hợp thông tin vào ngữ cảnh của mình.
02

Tiêu chuẩn hóa

MCP cung cấp một giao thức thống nhất, cho phép các máy chủ hoạt động theo kiểu “cắm là chạy”, giảm sự phân mảnh và tạo ra hệ sinh thái có thể kết hợp.
API truyền thống sử dụng nhiều giao thức khác nhau (REST, SOAP, GraphQL…) và có thể yêu cầu tích hợp tùy chỉnh cho mỗi dịch vụ, dẫn đến sự không đồng nhất và phức tạp trong tích hợp.
03

### Notes:

<!-- Slide number: 6 -->

Mục đích

MCP tập trung vào việc cung cấp ngữ cảnh cho các mô hình AI, đặc biệt là LLMs, nhằm thu hẹp khoảng cách giữa AI và các nguồn dữ liệu bên ngoài một cách an toàn.
API truyền thống là các giao diện chung, cho phép phần mềm gửi yêu cầu và nhận phản hồi từ dịch vụ web hoặc hệ thống bên ngoài, không tập trung vào việc cung cấp ngữ cảnh tiêu chuẩn hóa cho AI.
01

Giao tiếp

MCP sử dụng mô hình client- server với các kết nối an toàn, một – một, dựa trên JSON- RPC 2.0. Hỗ trợ giao tiếp hai chiều, thời gian thực (SSE, WebSockets) và STDIO.
API truyền thống thường sử dụng mô hình yêu cầu- phản hồi (REST, SOAP), nơi AI cần biết cách gọi API, phân tích phản hồi và tích hợp thông tin vào ngữ cảnh của mình.
02

Tiêu chuẩn hóa

MCP cung cấp một giao thức thống nhất, cho phép các máy chủ hoạt động theo kiểu “cắm là chạy”, giảm sự phân mảnh và tạo ra hệ sinh thái có thể kết hợp.
API truyền thống sử dụng nhiều giao thức khác nhau (REST, SOAP, GraphQL…) và có thể yêu cầu tích hợp tùy chỉnh cho mỗi dịch vụ, dẫn đến sự không đồng nhất và phức tạp trong tích hợp.
03

<!-- Slide number: 7 -->

Giao tiếp

MCP sử dụng mô hình client- server với các kết nối an toàn, một – một, dựa trên JSON- RPC 2.0. Hỗ trợ giao tiếp hai chiều, thời gian thực (SSE, WebSockets) và STDIO.
API truyền thống thường sử dụng mô hình yêu cầu- phản hồi (REST, SOAP), nơi AI cần biết cách gọi API, phân tích phản hồi và tích hợp thông tin vào ngữ cảnh của mình.
02

Tiêu chuẩn hóa

MCP cung cấp một giao thức thống nhất, cho phép các máy chủ hoạt động theo kiểu “cắm là chạy”, giảm sự phân mảnh và tạo ra hệ sinh thái có thể kết hợp.
API truyền thống sử dụng nhiều giao thức khác nhau (REST, SOAP, GraphQL…) và có thể yêu cầu tích hợp tùy chỉnh cho mỗi dịch vụ, dẫn đến sự không đồng nhất và phức tạp trong tích hợp.
03

Cấu trúc và thiết kế

MCP thiết kế dạng ngữ cảnh, tích hợp vào luồng hội thoại của mô hình, linh hoạt và ít cứng nhắc về cấu trúc.Cho phép mô hình gọi các chức năng và xử lý kết quả trong cùng một ngữ cảnh hội thoại, dễ dàng tích hợp các chức năng mới mà không cần thay đổi lớn về kiến trúc.
API thiết kế theo endpoint cố định với cú pháp và cấu trúc nghiêm ngặt, yêu cầu tuân thủ các giao thức, phương thức và định dạng dữ liệu đã được xác định từ trước.Phân tách rõ ràng giữa request và response, yêu cầu cập nhật rõ ràng cho mỗi chức năng mới.
04

<!-- Slide number: 8 -->

Tiêu chuẩn hóa

MCP cung cấp một giao thức thống nhất, cho phép các máy chủ hoạt động theo kiểu “cắm là chạy”, giảm sự phân mảnh và tạo ra hệ sinh thái có thể kết hợp.
API truyền thống sử dụng nhiều giao thức khác nhau (REST, SOAP, GraphQL…) và có thể yêu cầu tích hợp tùy chỉnh cho mỗi dịch vụ, dẫn đến sự không đồng nhất và phức tạp trong tích hợp.
03

Cấu trúc và thiết kế

MCP thiết kế dạng ngữ cảnh, tích hợp vào luồng hội thoại của mô hình, linh hoạt và ít cứng nhắc về cấu trúc.Cho phép mô hình gọi các chức năng và xử lý kết quả trong cùng một ngữ cảnh hội thoại, dễ dàng tích hợp các chức năng mới mà không cần thay đổi lớn về kiến trúc.
API thiết kế theo endpoint cố định với cú pháp và cấu trúc nghiêm ngặt, yêu cầu tuân thủ các giao thức, phương thức và định dạng dữ liệu đã được xác định từ trước.Phân tách rõ ràng giữa request và response, yêu cầu cập nhật rõ ràng cho mỗi chức năng mới.
04

Tính tương tác

MCP cho phép tương tác hai chiều liên tục giữa mô hình LLM và các hệ thống bên ngoài.Mô hình có thể phân tích, xử lý và tích hợp kết quả trong cùng một ngữ cảnh hội thoại, hỗ trợ luồng công việc phức tạp với nhiều lần tương tác qua lại.
API tương tác thường là một chiều: gửi request, nhận response.Các cuộc gọi API riêng biệt nhau và không tự động duy trì ngữ cảnh giữa các lần gọi, yêu cầu lập trình viên xử lý kết quả và quản lý luồng công việc.
05

<!-- Slide number: 9 -->

Cấu trúc và thiết kế

MCP thiết kế dạng ngữ cảnh, tích hợp vào luồng hội thoại của mô hình, linh hoạt và ít cứng nhắc về cấu trúc.Cho phép mô hình gọi các chức năng và xử lý kết quả trong cùng một ngữ cảnh hội thoại, dễ dàng tích hợp các chức năng mới mà không cần thay đổi lớn về kiến trúc.
API thiết kế theo endpoint cố định với cú pháp và cấu trúc nghiêm ngặt, yêu cầu tuân thủ các giao thức, phương thức và định dạng dữ liệu đã được xác định từ trước.Phân tách rõ ràng giữa request và response, yêu cầu cập nhật rõ ràng cho mỗi chức năng mới.
04

Tính tương tác

MCP cho phép tương tác hai chiều liên tục giữa mô hình LLM và các hệ thống bên ngoài.Mô hình có thể phân tích, xử lý và tích hợp kết quả trong cùng một ngữ cảnh hội thoại, hỗ trợ luồng công việc phức tạp với nhiều lần tương tác qua lại.
API tương tác thường là một chiều: gửi request, nhận response.Các cuộc gọi API riêng biệt nhau và không tự động duy trì ngữ cảnh giữa các lần gọi, yêu cầu lập trình viên xử lý kết quả và quản lý luồng công việc.
05

Khả năng mở rộng chức năng

MCP cho phép LLM mở rộng khả năng của mình thông qua việc gọi các công cụ bên ngoài.Mô hình có thể "học" sử dụng các công cụ mới thông qua mô tả và ví dụ, dễ dàng tích hợp các chức năng mới mà không cần thay đổi lớn về kiến trúc.
API yêu cầu cập nhật rõ ràng cho mỗi chức năng mới.Cần định nghĩa chính xác về endpoint, tham số và cấu trúc dữ liệu trả về, thường yêu cầu tài liệu kỹ thuật chi tiết cho mỗi thay đổi.
06

<!-- Slide number: 10 -->

Tính tương tác

MCP cho phép tương tác hai chiều liên tục giữa mô hình LLM và các hệ thống bên ngoài.Mô hình có thể phân tích, xử lý và tích hợp kết quả trong cùng một ngữ cảnh hội thoại, hỗ trợ luồng công việc phức tạp với nhiều lần tương tác qua lại.
API tương tác thường là một chiều: gửi request, nhận response.Các cuộc gọi API riêng biệt nhau và không tự động duy trì ngữ cảnh giữa các lần gọi, yêu cầu lập trình viên xử lý kết quả và quản lý luồng công việc.
05

Khả năng mở rộng chức năng

MCP cho phép LLM mở rộng khả năng của mình thông qua việc gọi các công cụ bên ngoài.Mô hình có thể "học" sử dụng các công cụ mới thông qua mô tả và ví dụ, dễ dàng tích hợp các chức năng mới mà không cần thay đổi lớn về kiến trúc.
API yêu cầu cập nhật rõ ràng cho mỗi chức năng mới.Cần định nghĩa chính xác về endpoint, tham số và cấu trúc dữ liệu trả về, thường yêu cầu tài liệu kỹ thuật chi tiết cho mỗi thay đổi.
06

Tính tự nhiên và dễ sử dụng

MCP tương tác gần với ngôn ngữ tự nhiên, giảm khoảng cách giữa con người và hệ thống.Không yêu cầu người dùng hiểu về API hoặc cấu trúc kỹ thuật phức tạp, tích hợp mượt mà vào trải nghiệm hội thoại.
API yêu cầu hiểu biết kỹ thuật để thiết kế và sử dụng.Cần làm việc với JSON, XML hoặc các định dạng dữ liệu cụ thể khác, thường đòi hỏi công cụ trung gian để kiểm thử và gỡ lỗi.
07

<!-- Slide number: 11 -->

Khả năng mở rộng chức năng

MCP cho phép LLM mở rộng khả năng của mình thông qua việc gọi các công cụ bên ngoài.Mô hình có thể "học" sử dụng các công cụ mới thông qua mô tả và ví dụ, dễ dàng tích hợp các chức năng mới mà không cần thay đổi lớn về kiến trúc.
API yêu cầu cập nhật rõ ràng cho mỗi chức năng mới.Cần định nghĩa chính xác về endpoint, tham số và cấu trúc dữ liệu trả về, thường yêu cầu tài liệu kỹ thuật chi tiết cho mỗi thay đổi.
06

Tính tự nhiên và dễ sử dụng

MCP tương tác gần với ngôn ngữ tự nhiên, giảm khoảng cách giữa con người và hệ thống.Không yêu cầu người dùng hiểu về API hoặc cấu trúc kỹ thuật phức tạp, tích hợp mượt mà vào trải nghiệm hội thoại.
API yêu cầu hiểu biết kỹ thuật để thiết kế và sử dụng.Cần làm việc với JSON, XML hoặc các định dạng dữ liệu cụ thể khác, thường đòi hỏi công cụ trung gian để kiểm thử và gỡ lỗi.
07

<!-- Slide number: 12 -->

MCP phù hợp cho

Tương tác liên tục
MCP phù hợp cho các trường hợp yêu cầu tương tác liên tục giữa AI và các công cụ/dịch vụ khác.
Hỗ trợ luồng công việc phức tạp, giúp mô hình AI mở rộng khả năng qua việc gọi công cụ bên ngoài.

Ứng dụng đa bước
MCP phù hợp cho các ứng dụng yêu cầu xử lý ngữ cảnh phức tạp và đa bước.
Hỗ trợ luồng công việc phức tạp với nhiều lần tương tác qua lại, giúp mô hình AI mở rộng khả năng qua việc gọi công cụ bên ngoài.

Trợ lý AI linh hoạt
MCP phù hợp cho trợ lý AI cần tương tác với hệ thống bên ngoài một cách linh hoạt, xử lý ngữ cảnh phức tạp và đa bước.
Hỗ trợ các luồng công việc phức tạp, giúp mô hình AI mở rộng khả năng qua việc gọi công cụ bên ngoài.

<!-- Slide number: 13 -->

API truyền thống phù hợp cho
Hệ thống yêu cầu hiệu suất cao

API phù hợp cho các hệ thống yêu cầu hiệu suất cao và độ trễ thấp.
Phân tách rõ ràng giữa request và response, yêu cầu tuân thủ giao thức, phương thức và định dạng dữ liệu đã xác định.

Hệ thống quy trình rõ ràng

API phù hợp cho các hệ thống có quy trình xác định rõ ràng và cấu trúc dữ liệu ổn định.
Phân tách rõ ràng giữa request và response, yêu cầu tuân thủ giao thức, phương thức và định dạng dữ liệu đã xác định.

Tích hợp dịch vụ không liên quan đến AI
API phù hợp cho các trường hợp tích hợp giữa các dịch vụ không liên quan đến AI.
Phân tách rõ ràng giữa request và response, yêu cầu tuân thủ giao thức, phương thức và định dạng dữ liệu đã xác định.

<!-- Slide number: 14 -->

Lợi ích của MCP

Giảm thời gian phát triển
Lập trình viên không cần xây dựng tích hợp riêng cho từng nguồn dữ liệu hay công cụ vì đã có sẵn hàng trăm MCP Server cho các nhiệm vụ phổ biến, chỉ việc kết nối là đã có thể hoạt động.

Tăng cường khả năng tương tác
Ứng dụng AI có thể kết nối liền mạch với file, cơ sở dữ liệu, API hoặc bất kỳ công cụ nào tuân theo MCP mà không cần biết chi tiết bên trong.

Tính mô‑đun hóa
Các chức năng chung như xác thực, ghi log, theo dõi tiến độ đều được chuẩn hóa và tái sử dụng khắp hệ sinh thái, giúp code sạch hơn và dễ bảo trì.

<!-- Slide number: 15 -->

![](Picture1.jpg)
02
AI
Part
Kiến trúc của MCP

<!-- Slide number: 16 -->

![](Picture1.jpg)

![](Picture3.jpg)

![](Picture6.jpg)

![](Picture4.jpg)

![](Picture2.jpg)

![](Picture11.jpg)

<!-- Slide number: 17 -->

MCP Hosts

Vai trò của Hosts
Các Host là ứng dụng AI như chatbot (ví dụ Claude, ChatGPT, Gemini Desktop), IDE tích hợp AI, có nhu cầu truy cập ngữ cảnh từ bên ngoài để tạo phản hồi chính xác.
Khi cần dữ liệu hay công cụ, Host sẽ sử dụng Client nội bộ để khởi tạo phiên kết nối đến Server phù hợp.

Ví dụ về Hosts

Một chatbot sử dụng MCP để truy cập dữ liệu từ cơ sở dữ liệu người dùng, từ đó tạo ra phản hồi chính xác và kịp thời.

<!-- Slide number: 18 -->

MCP Clients

Vai trò của Clients

MCP Client đóng vai trò quan trọng trong việc cải thiện tương tác giữa người dùng và các mô hình ngôn ngữ lớn.
MCP Client là thành phần nằm trong Host, làm “cầu nối thông minh” thiết lập một kết nối 1‑1 an toàn giữa Host và từng Server, duy trì phiên làm việc riêng biệt.
Khi Host cần truy cập dữ liệu hoặc công cụ, Client sẽ gửi request theo JSON‑RPC đến Server, nhận về response rồi trả lại cho Host để xử lý tiếp.

Ví dụ về Clients
Một ứng dụng AI sử dụng MCP Client để kết nối với MCP Server, từ đó truy cập dữ liệu từ cơ sở dữ liệu người dùng.
MCP Client giúp bác sĩ truy cập thông tin bệnh án, hình ảnh y tế và tài liệu nghiên cứu trong một giao diện duy nhất.
Các tổ chức tài chính sử dụng MCP Client để phân tích thị trường và đưa ra quyết định đầu tư.
MCP Client được sử dụng trong các nền tảng học tập để theo dõi tiến độ của học viên. Hệ thống phân tích khó khăn cụ thể mà học viên đang gặp phải, kết hợp với lịch sử học tập và phong cách học của họ để đề xuất tài liệu học tập phù hợp.

<!-- Slide number: 19 -->

MCP Servers

Vai trò của Servers
Server là các chương trình tuân theo chuẩn MCP, cung cấp ba loại khả năng chính để AI sử dụng: Resources (dữ liệu thô), Tools (các hành động có thể thực thi) và Prompts (mẫu hội thoại hoặc workflow đã tối ưu).
Các Server này kết nối với Local Data Sources và Remote Services để thực hiện chức năng của mình.
Ví dụ về Servers
Một MCP Server cung cấp dữ liệu từ cơ sở dữ liệu người dùng, từ đó AI có thể truy cập và sử dụng dữ liệu để tạo ra phản hồi chính xác.
Ứng dụng sẽ gửi yêu cầu đến MCP server để lấy danh sách tool khả dụng. Ứng dụng sau đó gửi câu hỏi và tool đến LM.

<!-- Slide number: 20 -->

Local Data Sources

Ví dụ về Local Data Sources
Vai trò của Local Data Sources
Local Data Sources bao gồm tệp trên ổ đĩa, cơ sở dữ liệu nội bộ hoặc dịch vụ mạng LAN mà Server có thể truy cập trực tiếp.
Ví dụ, một File System Server cho phép AI đọc, ghi và phân tích file cục bộ của người dùng.
Một File System Server cho phép AI đọc, ghi và phân tích file cục bộ của người dùng, từ đó AI có thể sử dụng dữ liệu để tạo ra phản hồi chính xác, phù hợp với người dùng.

<!-- Slide number: 21 -->

Remote Services

Remote Services là các API hoặc ứng dụng web trên Internet mà Server gọi đến để lấy dữ liệu hoặc thực hiện công việc.
Vai trò của Remote Services

Ví dụ về Remote Services
Một GitHub Server sử dụng API của GitHub để quản lý kho mã hoặc truy vấn các issue, từ đó AI có thể sử dụng dữ liệu để tạo ra phản hồi chính xác.

<!-- Slide number: 22 -->

![](Picture1.jpg)
03
AI
Part
Ứng dụng của MCP

### Notes:

<!-- Slide number: 23 -->

Kết nối với dữ liệu và công cụ bên ngoài
Lợi ích của kết nối với dữ liệu và công cụ bên ngoài
02

MCP giúp giảm bớt công sức lập trình và rút ngắn thời gian phát triển, từ đó giúp ứng dụng AI có khả năng tương tác với các nguồn dữ liệu và công cụ bên ngoài một cách linh hoạt và hiệu quả.
Ví dụ về kết nối với dữ liệu và công cụ bên ngoài
01

Giao thức này cho phép trợ lý AI (như Claude) truy cập file, cơ sở dữ liệu, API… Nhờ đó, AI có thể tóm tắt tài liệu, tạo issue trên GitHub hay thao tác trực tiếp với hệ thống của bạn.

### Notes:
Nếu không có MCP, các mô hình AI chỉ có thể sử dụng những gì chúng học được trong quá trình đào tạo. Điều này có nghĩa là chúng không thể:
Truy cập những nguồn thông tin hiện tại từ internet;
Lấy dữ liệu từ cơ sở dữ liệu để trả lời câu hỏi cụ thể;
Sử dụng các dịch vụ chuyên biệt, chẳng hạn như xử lý video;
Lưu thông tin vào tệp;
Kết nối với các công cụ bên ngoài để mở rộng khả năng của chúng.
Khi đó, MCP giúp khắc phục những hạn chế này bằng cách tạo điều kiện để các mô hình AI kết nối với các công cụ và dịch vụ bên thứ ba dễ dàng hơn. Nhờ vậy, từ một hệ thống tách biệt, các mô hình AI có thể trở thành ứng dụng mang tính kết nối, có thể giải quyết các vấn đề phức tạp của người dùng.
Theo đó, MCP mang lại cho người dùng, nhất là các doanh nghiệp, 5 lợi ích chính:
Tích hợp sẵn có: Thông qua MCP, AI có thể kết nối ngay lập tức với các công cụ và dịch vụ bên thứ ba mà không cần cấu hình phức tạp.
Linh hoạt: Doanh nghiệp có thể dễ dàng chuyển đổi giữa các nhà cung cấp công cụ AI mà không cần phải viết lại code kết nối.
Tiết kiệm ngân sách: Nhờ khả năng tối ưu quy trình và giảm nhu cầu phát triển tùy chỉnh, MCP có thể giúp doanh nghiệp cắt giảm đáng kể các khoản chi phí.
Bảo mật cao: MCP giúp bảo vệ dữ liệu nhạy cảm của người dùng hoặc doanh nghiệp khi giao tiếp với các dịch vụ bên thứ ba.
Khả năng mở rộng: Doanh nghiệp có thể nhanh chóng thêm các công cụ mới vào hệ sinh thái AI của mình (chỉ cần kết nối thêm một MCP Server khác).
Một ví dụ để dễ hình dung:
Giả sử mô hình AI nhận được một URL YouTube.
Thông qua MCP, mô hình sẽ kết nối với một dịch vụ có khả năng lấy transcript (bảng chú thích) từ YouTube.
Dịch vụ này sau đó trả lại transcript cho mô hình AI.
Mô hình AI sẽ tóm tắt nội dung của transcript.
Cuối cùng, thông qua một dịch vụ MCP khác, mô hình AI sẽ lưu bản tóm tắt vào một tệp.
Có thể thấy, nếu không có MCP, mỗi bước trong quy trình trên sẽ yêu cầu code tùy chỉnh và tích hợp riêng biệt. Nhưng nhờ có MCP, đây là quy trình chuẩn mà bất kỳ hệ thống AI nào cũng có thể áp dụng. Với MCP, việc kết nối và tương tác giữa AI và các công cụ bên ngoài trở nên đơn giản và thuận tiện hơn bao giờ hết!

<!-- Slide number: 24 -->

Tích hợp nhiều hệ thống khác nhau

Ví dụ về tích hợp nhiều hệ thống khác nhau
Thay vì phải xây dựng từng kết nối riêng lẻ, MCP chuẩn hóa giao tiếp giữa AI và các nguồn dữ liệu/công cụ. Điều này giúp giảm bớt công sức lập trình và rút ngắn thời gian phát triển.

Lợi ích của tích hợp nhiềuhệ thống khác nhau
MCP giúp ứng dụng AI có khả năng tương tác với các nguồn dữ liệu và công cụ bên ngoài một cách linh hoạt và hiệu quả, từ đó giúp giảm bớt công sức lập trình và rút ngắn thời gian phát triển.

<!-- Slide number: 25 -->

Thực hiện quy trình phức tạp đa bước

Ví dụ về thực hiện quy trình phức tạp đa bước
Một trợ lý AI dùng MCP có thể tự động hóa cả chuỗi công việc: lên lịch họp, đặt phòng, gửi email xác nhận, cập nhật ngân sách…

Lợi ích của thực hiện quy trình phức tạp đa bước

MCP giúp ứng dụng AI có khả năng thực hiện quy trình phức tạp đa bước một cách linh hoạt và hiệu quả, từ đó giúp giảm bớt công sức lập trình và rút ngắn thời gian phát triển.

<!-- Slide number: 26 -->

Các ứng dụng khác
Điều khiển robot và thiết bị thông minh.
Hợp tác giữa nhiều tác nhân AI
Tạo trợ lý AI cá nhân hóa
Quản trị và bảo mật cho doanh nghiệp
Ứng dụng trong thiết kế công nghiệp
Chatbot và trợ lý ảo thông minh
Hệ thống gợi ý (recommendation)
Hỗ trợ lập trình
Tự động hóa quy trình doanh nghiệp

<!-- Slide number: 27 -->

![](Picture1.jpg)
04
AI
Part
Triển vọng tương lai của MCP

<!-- Slide number: 28 -->

Phát triển hệ sinh thái

01

Ví dụ về phát triển hệ sinh thái
Giao thức này đã thu hút nhiều nhà phát triển, do cả Anthropic và cộng đồng đóng góp. Điều này cho thấy MCP đang được chấp nhận và mở rộng nhanh chóng.

02

Lợi ích của phát triển hệ sinh thái
MCP giúp ứng dụng AI có khả năng tương tác với các nguồn dữ liệu và công cụ bên ngoài một cách linh hoạt và hiệu quả, từ đó giúp giảm bớt công sức lập trình và rút ngắn thời gian phát triển.

<!-- Slide number: 29 -->

Tiềm năng trở thành chuẩn mực chung

Ví dụ về tiềm năng trở thành chuẩn mực chung

MCP có khả năng được các tổ chức như IEEE công nhận, đồng thời có thể mở rộng để quản lý dữ liệu đa phương thức (văn bản, hình ảnh, âm thanh).

Lợi ích của tiềm năng trở thành chuẩn mực chung

MCP giúp ứng dụng AI có khả năng tương tác với các nguồn dữ liệu và công cụ bên ngoài một cách linh hoạt và hiệu quả, từ đó giúp giảm bớt công sức lập trình và rút ngắn thời gian phát triển.

<!-- Slide number: 30 -->

Kết hợp với công nghệ khác

Lợi ích của kết hợp với công nghệ khác
MCP giúp ứng dụng AI có khả năng tương tác với các nguồn dữ liệu và công cụ bên ngoài một cách linh hoạt và hiệu quả, từ đó giúp giảm bớt công sức lập trình và rút ngắn thời gian phát triển.

Ví dụ về kết hợp với công nghệ khác
Trong tương lai, MCP có thể tích hợp với blockchain để tăng bảo mật, hay các nền tảng công nghiệp để tự động hóa thiết kế, sản xuất.

<!-- Slide number: 31 -->

Kích thích sáng tạo

Cơ hội cho lập trình viên
Việc làm chủ MCP sẽ giúp bạn tận dụng dữ liệu thời gian thực và tạo ra các giải pháp AI tiên tiến, đặc biệt là cộng đồng dev Việt Nam có thể tham gia đóng góp và phát triển các công cụ phù hợp với nhu cầu trong nước

Sáng tạo với AI
Với giao thức mở và tiêu chuẩn hóa, các nhà phát triển dễ dàng xây dựng thêm nhiều server phức tạp, mở rộng khả năng của AI, từ chatbot chuyên nghiệp đến hệ thống tự động hóa doanh nghiệp.

<!-- Slide number: 32 -->

![](Picture1.jpg)
05
AI
Part
Kết luận

<!-- Slide number: 33 -->

Lựa chọn phù hợp

01

02
Việc lựa chọn giữa MCP và API truyền thống phụ thuộc vào bản chất của ứng dụng và vai trò của AI trong hệ thống đó.
MCP phù hợp cho các trường hợp yêu cầu tương tác linh hoạt và ngữ cảnh phức tạp, trong khi API phù hợp cho các hệ thống có quy trình rõ ràng và yêu cầu hiệu suất cao.

### Notes:
Qua những tìm hiểu căn bản về MCP là gì, hy vọng mọi người hiểu rõ hơn về cách vận hành, lợi ích và ứng dụng của Model Context Protocol trong hệ sinh thái AI.
MCP không phải là một API khác; nó là một khuôn khổ kết nối linh động hơn, cho phép các công cụ AI thấu hiểu ngữ cảnh sâu sắc hơn và đưa ra phản hồi chính xác hơn.
Và chúng ta hãy cùng chờ xem, liệu trong tương lai gần, MCP có thể trở thành tiêu chuẩn giao diện mặc định cho các tương tác AI-to-tool, đa phương thức và tích hợp sâu hơn nữa hay không. Hành trình này chỉ mới bắt đầu, những ý tưởng đột phá hơn vẫn đang chờ ở phía trước.
Với tốc độ phát triển chóng mặt của AI như hiện nay, chúng ta đã chứng kiến sự chuyển đổi từ GenAI sang Agent AI và n8n framework, một công cụ tích hợp nhiều nền tảng và mô hình AI để giúp con người tự động hoá nhiều nhiệm vụ mà trước đây tốn rất nhiều công sức, trí tuệ, thời gian và tiền bạc để thực hiện…

<!-- Slide number: 34 -->

![](Picture1.jpg)
AI
Trân trọng cảm ơn