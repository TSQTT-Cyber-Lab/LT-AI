<!-- source: S427 | 90-LUU-TRU/Tai-lieu-hoc-phan-khac/Quan-tri-mang-va-ATTT/Bai_2_Windows_Server_Active_Directory.pdf -->
# [S427] Bai_2_Windows_Server_Active_Directory.pdf

Bài 2: Windows Server và Active
Directory
Học phần: Quản trị mạng & An toàn thông tin
3 tiết LT + 6 tiết TH

Mục tiêu học tập
Cài đặt và cấu hình Windows Server 2022/2025
Thiết lập Domain Controller với Active Directory
Quản lý User, Group, OU và Group Policy
Cấu hình Kerberos authentication

2.1 Windows
Server Overview

Windows Server 2022 Editions
| Essentials       | Standard           | Datacenter               |
| ---------------- | ------------------ | ------------------------ |
| •  Max 25 users  | •  2 VM license    | •  VM không giới hạn     |
| •  Không Hyper-V | •  Hyper-V support | •  Shielded VMs          |
| •  SMB nhỏ       | •  GUI hoặc Core   | •  Storage Spaces Direct |

Cài đặt Windows Server
Desktop Experience Server Core
• GUI đầy đủ • Chỉ command-line/PowerShell
• Dễ sử dụng cho người mới • Bảo mật tốt hơn
• Tốn tài nguyên hơn • Ít bề mặt tấn công
• Bề mặt tấn công lớn hơn • Tài nguyên tối ưu
• Quản lý qua Remote RSAT

Windows Server 2025 - Tính năng mới
• Hot Patching không cần restart
• SMB over QUIC cho remote access
• Active Directory modernization
• Improved Hyper-V performance
• Azure Arc integration sẵn

2.2 Workgroup vs
Domain

So sánh Workgroup và Domain
Workgroup Domain
• Peer-to-peer quản lý • Quản trị tập trung qua DC
• Mỗi máy tự quản lý user riêng • Single Sign-On (SSO)
• Phù hợp mạng nhỏ (<10 máy) • Group Policy áp dụng toàn domain
• Không tập trung chính sách • Phù hợp doanh nghiệp từ 10+ máy

2.3 Kiến trúc
Active Directory

Cấu trúc logic Active Directory
• Forest: tập hợp Tree chung Schema và Global Catalog
• Tree: các Domain quan hệ cha-con trust tự động
• Domain: đơn vị quản trị cơ bản (VD: tbd.edu.vn)
• OU (Organizational Unit): nhóm đối tượng để áp GPO

Cấu trúc vật lý Active Directory
• Site: vị trí địa lý (văn phòng chi nhánh)
• Subnet: mạng con liên kết với Site
• Domain Controller: lưu trữ AD database (NTDS.dit)
• Global Catalog: index tất cả đối tượng Forest
[Sơ đồ Site -DC - Global Catalog]
• Replication: đồng bộ giữa các DC

FSMO Roles - 5 vai trò đặc biệt
Flexible Single Master Operations
• Forest-level: Schema Master (quản lý schema AD)
• Forest-level: Domain Naming Master (thêm/xóa domain)
• Domain-level: RID Master (cấp phát RID cho SID)
• Domain-level: PDC Emulator (time sync, password change)
• Domain-level: Infrastructure Master (cross-domain reference)

Cài đặt Domain Controller
| Install AD DS Role | Promote to DC | Configure DNS | Verify |
| ------------------ | ------------- | ------------- | ------ |
Cài Role qua Server  Chạy wizard dcpromo tạo  DNS tích hợp AD được cài  Kiểm tra dcdiag repadmin
| Manager hoặc PowerShell | Forest/Domain mới | tự động | nltest |
| ----------------------- | ----------------- | ------- | ------ |

PowerShell quản trị Active Directory
• Install-WindowsFeature AD-Domain-Services
• Install-ADDSForest -DomainName "tbd.edu.vn"
• New-ADUser -Name "SinhVien01" -AccountPassword (ConvertTo-SecureString)
• Get-ADUser -Filter * | Select Name,SamAccountName
• Test-NetConnection -ComputerName DC01 -Port 389

Join Client vào Domain
• Cấu hình DNS client trỏ về DC
• System > About > Join domain
• Nhập tên domain và credential admin
• Restart và đăng nhập domain user
• Kiểm tra: whoami /all, gpresult /r

2.4 Quản trị User
Group OU

Đối tượng trong Active Directory
User Account Group
Tài khoản người dùng đăng nhập Nhóm user để phân quyền
Computer OU
Tài khoản máy tính trong domain Container tổ chức quản lý GPO

Loại Group trong Active Directory
Security Group Distribution Group
• Dùng phân quyền NTFS/Share • Dùng cho email distribution list
• Có SID được hệ thống nhận diện • Không có quyền bảo mật
• Domain Local/Global/Universal scope • Dùng với Exchange Server
• VD: IT_Admin, Finance_Users • VD: All_Staff, Marketing_Team

Chính sách mật khẩu (2024+)
• Minimum length: 12-14 ký tự (NIST khuyến nghị)
• Complexity: chữ hoa thường số ký tự đặc biệt
• Expiration: NIST 800-63B không bắt buộc đổi định kỳ
• Account lockout: 5 lần sai khóa 15-30 phút
• MFA: bổ sung Microsoft Authenticator hoặc FIDO2

2.5 Kerberos &
Authentication

Quy trình Kerberos Authentication
AS-REQ: Client gửi yêu cầu đến KDC
AS-REP: KDC trả TGT - Ticket Granting Ticket
TGS-REQ: Client gửi TGT yêu cầu Service Ticket
TGS-REP: KDC trả Service Ticket
AP-REQ: Client gửi ST đến Server
AP-REP: Server xác nhận truy cập

LDAP & Active Directory Services Ports
• LDAP: port 389 (query directory)
• LDAPS: port 636 (encrypted LDAP)
• Kerberos: port 88
• DNS: port 53
• Global Catalog: port 3268 (GC), 3269 (GC-SSL)
• SMB: port 445

Group Policy Object (GPO)
Cơ chế quản lý cấu hình tập trung cho user và computer trong Active Directory Domain.
Vi du:
• Password Policy & Account Lockout
• Software Deployment tự động
• Desktop Restriction (ẩn Control Panel)
• Drive Mapping & Printer deployment
• Windows Update (WSUS integration)

Thứ tự áp dụng GPO - LSDOU
• Local: chính sách máy local (ưu tiên thấp nhất)
• Site: chính sách Site
• Domain: chính sách Domain
• OU: chính sách OU (ưu tiên cao nhất)
• Conflict: GPO sau ghi đè GPO trước
• Enforce/Block Inheritance để thay đổi thứ tự

Tóm tắt nội dung
✓ Windows Server 2022/2025 là nền tảng doanh nghiệp
✓ Active Directory quản trị tập trung User, Computer, GPO
✓ FSMO 5 roles: Schema/DomainNaming/RID/PDC/Infrastructure
✓ Kerberos: ticket-based authentication an toàn
✓ GPO áp dụng theo thứ tự LSDOU

Cau hoi thao luan
Khi nào nên dùng Server Core thay Desktop Experience?
Giải thích 5 FSMO roles và tầm quan trọng?
Tại sao Kerberos an toàn hơn NTLM?
NIST 800-63B thay đổi gì về password policy?

Thank You!
Bai tiep theo: Quản trị Dịch vụ Mạng
Quan tri mang & An toan thong tin