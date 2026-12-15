<!-- source: S428 | 90-LUU-TRU/Tai-lieu-hoc-phan-khac/Quan-tri-mang-va-ATTT/Bai_3_Dich_Vu_Mang.pdf -->
# [S428] Bai_3_Dich_Vu_Mang.pdf

Bài 3
Bài 3: Quản trị Dịch vụ Mạng
| DHCP - | DNS - Group Policy - | IIS - FTP - | Print Server |
| ------ | -------------------- | ----------- | ------------ |
3 tiết LT + 6 tiết TH

Mục tiêu học tập
Cài đặt DHCP Server cấp IP tự động
Cấu hình DNS Server tích hợp AD
Tạo và áp dụng GPO (Group Policy Object)
Triển khai IIS Web Server và FTP Server

3.1 DHCP
Dynamic Host Configuration Protocol

DHCP là gì?
Giao thức tự động cấp phát địa chỉ IP, subnet mask, gateway, DNS cho client, giảm công sức
quản trị mạng lớn.
Vi du:
• Mạng 500 máy không cần cấu hình IP thủ công
• Laptop di chuyển giữa các tầng tự động nhận IP mới
• IP lease tự động gia hạn hoặc thu hồi

Quy trình DORA (4 bước)
| Discover | Offer | Request | Acknowledge |
| -------- | ----- | ------- | ----------- |
Client broadcast tìm DHCP  Server đề xuất IP address Client chọn và yêu cầu IP Server xác nhận cấp IP cho
| server |     |     | client |
| ------ | --- | --- | ------ |

Cấu hình DHCP Scope
• IP Range: 192.168.1.100-200 (100 addresses)
• Subnet Mask: 255.255.255.0 (/24)
• Lease Duration: 8 ngày (mặc định)
• Default Gateway: 192.168.1.1
• DNS Server: 192.168.1.10 (DC)

DHCP Exclusion vs Reservation
DHCP Exclusion DHCP Reservation
• Loại trừ dải IP không cấp phát • IP cố định cho MAC address
• Dành cho server printer router • Đảm bảo thiết bị luôn cùng IP
• VD: 192.168.1.1-50 (static devices) • VD: Printer MAC -> 192.168.1.150
• Tránh conflict IP • Kết hợp ưu điểm static và dynamic

DHCP Failover & High Availability
• Hot Standby: 1 primary + 1 standby server
• Load Balance: 2 server chia tải 50/50
• Split Scope: chia range IP (80/20)
• DHCP Relay Agent: chuyển tiếp DHCP qua router

3.2 DNS
Domain Name System

DNS - Hệ thống phân giải tên miền
• Chức năng: tên miền → IP (Forward Lookup)
• Cấu trúc phân cấp: Root → TLD (.com .vn) → Authorita(cid:100)ve
• Recursive vs Iterative query
• DNS Cache giúp tăng tốc truy vấn
• Integrated AD DNS: vùng lưu trong AD database

Các loại bản ghi DNS
| Bản ghi |                  | Chức năng   |                            | Ví dụ      |
| ------- | ---------------- | ----------- | -------------------------- | ---------- |
| A       | hostname→IPv4    |             | web.tbd.edu.vn→10.0.0.5    |            |
| AAAA    | hostname→IPv6    |             | web.tbd.edu.vn→[::1]       |            |
| CNAME   |                  | alias       | www→web.tbd.edu.vn         |            |
| MX      |                  | Mail server | tbd.edu.vn→mail.tbd.edu.vn |            |
| PTR     | Reverse lookup   |             | 10.0.0.5→web.tbd.edu.vn    |            |
| SRV     | Service location |             |                            | _ldap._tcp |
| NS      | Name server      |             |                            | tbd.edu.vn |
| SOA     | Zone authority   |             | Zone start of authority    |            |

Forward Lookup Zone vs Reverse Lookup Zone
Forward Lookup Zone Reverse Lookup Zone
• Tên miền → IP address • IP address → Tên miền
• Bản ghi A, CNAME, MX, NS • Bản ghi PTR
• Phổ biến, truy vấn thường xuyên • Cần thiết cho email verification
• VD: web.tbd.edu.vn → 10.0.0.5 • VD: 10.0.0.5 → web.tbd.edu.vn

DNS Security (DNSSEC)
• DNS Spoofing/Cache Poisoning: giả mạo DNS response
• DNSSEC: ký số bản ghi DNS
• DNS over HTTPS (DoH): mã hóa truy vấn port 443
• DNS over TLS (DoT): mã hóa truy vấn port 853
• Response Rate Limiting (RRL): chống DDoS

3.3 Group Policy
GPO - Quản lý cấu hình tập trung

GPO - Quản lý cấu hình tập trung
• Áp dụng cho User và Computer
• Computer Configuration: settings khi máy khởi động
• User Configuration: settings khi user đăng nhập
• Thứ tự LSDOU: Local → Site → Domain → OU
• gpupdate /force để áp dụng ngay

GPO thường dùng
| Password Policy | Account Lockout | Software Deploy |
| --------------- | --------------- | --------------- |
Độ dài, độ phức tạp mật  Khóa sau N lần sai Cài phần mềm tự động
| khẩu                       |                    | MSI            |
| -------------------------- | ------------------ | -------------- |
| Desktop Restriction        | Drive Mapping      | Windows Update |
| Ẩn Control Panel, Registry | Map ổ mạng tự động | Cấu hình WSUS  |

Ví dụ thực tế: GPO cho phòng lab
• Chặn USB storage (Removable Storage Access)
• Đặt wallpaper và screensaver timeout
• Map network drive Z: → \\server\share
• Deploy 7-Zip qua Software Installation
• Redirect Desktop và Documents về server

3.4 IIS Web Server
Internet Information Services

IIS - Internet Information Services
• Web Server của Microsoft trên Windows
• Cài đặt: Add Role > Web Server (IIS)
• Website binding: IP + Port + Host Header
• Application Pool: worker process isolation
• Default Document: index.html, default.aspx

HTTP (Port 80) vs HTTPS (Port 443)
HTTP (Port 80) HTTPS (Port 443)
• Truyền dữ liệu plain text • Mã hóa TLS/SSL
• Không mã hóa • Cần SSL Certificate
• Nhanh nhưng không an toàn • Google ưu tiên SEO
• Dùng cho nội bộ • Bắt buộc cho production

SSL Certificate cho IIS
• Self-signed: test nội bộ (trình duyệt cảnh báo)
• Let's Encrypt: miễn phí auto-renew 90 ngày
• Commercial CA: DigiCert, Comodo, GlobalSign
• Wildcard cert: *.tbd.edu.vn (tất cả subdomain)
• Cấu hình HTTPS Binding + Redirect HTTP→HTTPS

3.5 FTP & Print
Server
File Transfer & Printing Services

FTP Active Mode vs FTP Passive Mode
FTP Active Mode FTP Passive Mode
• Server mở port 20 data • Server mở port ngẫu nhiên
• Client mở port ngẫu nhiên • Client kết nối đến port đó
• Vấn đề: firewall client chặn inbound • Thân thiện với firewall NAT
• Phù hợp mạng nội bộ • Phổ biến trên Internet

FTP Security
• FTPS (FTP over SSL): mã hóa TLS
• SFTP (SSH File Transfer): qua port 22 khác FTP
• User Isolation: mỗi user thấy folder riêng
• NTFS Permission: phân quyền Read/Write
• IP Restriction: chỉ cho phép IP tin cậy

Print Server
• Cài Role: Print and Document Services
• Chia sẻ máy in qua mạng
• Deploy máy in qua GPO tự động
• Phân quyền: Print, Manage Documents, Manage Printer
• Web Print Portal: IPP qua HTTP

Tổng kết bài học
✓ DHCP: cấp IP tự động (DORA), Failover, HA
✓ DNS: phân giải tên miền, bản ghi A/CNAME/MX, DNSSEC
✓ GPO: quản lý tập trung theo LSDOU
✓ IIS: Web Server, HTTPS, SSL Certificate
✓ FTP: Active/Passive, FTPS/SFTP bảo mật
✓ Print Server: chia sẻ máy in qua mạng

Thank You!
Bai tiep theo: An toàn & An ninh Thông tin
Quan tri mang & An toan thong tin