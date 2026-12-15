<!-- source: S430 | 90-LUU-TRU/Tai-lieu-hoc-phan-khac/Quan-tri-mang-va-ATTT/Bai_5_Kiem_Soat_Truy_Nhap.pdf -->
# [S430] Bai_5_Kiem_Soat_Truy_Nhap.pdf

Bài 5: Kiểm soát Truy nhập
AAA - Access Control Models - Authentication Methods
3 tiết Lý thuyết

Muc tieu hoc tap
Giai thich AAA Framework va cach hoat dong
So sanh DAC, MAC, RBAC, ABAC - uu va nhuoc diem
Phan tich MFA, Biometric, SSO - an toan va tien loi
Thiet ke chinh sach least privilege va separation of duties

5.1 AAA
Framework

| AAA Framework - Ba thanh phan |                     |                  |
| ----------------------------- | ------------------- | ---------------- |
| AAA -                         | AAA - Authorization | AAA - Accounting |
Authentication
•  Xac thuc danh tnh: Ban  •  Cap quyen truy cap:  •  Ghi log hanh dong: Ban
| la ai? | Ban duoc lam gi? | da lam gi? |
| ------ | ---------------- | ---------- |
•  Username/Password •  ACL, RBAC, Permissions •  Audit trail, SIEM
| •  MFA, Biometric | •  NTFS quyen           | •  Event Viewer login log |
| ----------------- | ----------------------- | ------------------------- |
| •  VD: Dang nhap  | Read/Write              | •  VD: Vi pham policy     |
| Windows AD        | •  VD: Phan quyen tren  | detection                 |
shared folder

RADIUS & TACACS+ - Remote Authentication Protocols
RADIUS (Remote Authentication Dial-In User Service)
• Port UDP 1812/1813 - Chi ma hoa password
• Stateless protocol, AP dung cho network access
•
TACACS+ (Terminal Access Controller Access-Control System Plus)
• TCP port 49 - Ma hoa toan bo, cua Cisco
• Stateful, tach Authentication/Authorization/Accounting
•
So sanh va Ap dung
• RADIUS: Wi-Fi enterprise, VPN, NAS access
• TACACS+: Dieu khien device admin (switch, router)
• VD thuc te: Wi-Fi enterprise dung RADIUS + Active Directory

5.2
Authentication -
Xac thuc

| 3 Yeu to Xac thuc - | Phan loai  |          |            |          |            |
| ------------------- | ---------- | -------- | ---------- | -------- | ---------- |
| Type 1 -            | Something  | Type 2 - | Something  | Type 3 - | Something  |
| You Know            |            | You Have |            | You Are  |            |
•  Password, PIN, Security  •  Smart card, Token, OTP  •  Van tay, Khuon mat,
| Question |     | app |     | Mong mat |     |
| -------- | --- | --- | --- | -------- | --- |
•  Pho bien nhat, nhung  •  An toan hon Type 1 •  Kho gia mao, unique
yeu nhat
|                        |     | •  FIDO2 Security Key    |     | •  Concern: Privacy, false  |     |
| ---------------------- | --- | ------------------------ | --- | --------------------------- | --- |
| •  De bi brute-force,  |     | •  Khon mat hon, co the  |     | positive                    |     |
phishing
|                       |     | bi trom |     | •  Khong the thay doi neu  |     |
| --------------------- | --- | ------- | --- | -------------------------- | --- |
| •  Tuy bien theo user |     |         |     | bi lo                      |     |

Multi-Factor Authentication (MFA)
Dinh nghia: Ket hop 2+ yeu to KHAC LOAI
•
2FA - Two-Factor Authentication
• Password + SMS OTP hoac Authenticator app (TOTP)
• Pho bien nhat trong doanh nghiep
•
3FA - Three-Factor Authentication
• Password + Smart Card + Fingerprint
• Ap dung cho he thong bao mat cao
•
FIDO2 / WebAuthn - Passwordless
• Xac thuc khong can mat khau, dung public key cryptography
•

FIDO2 & Passwordless Authentication
Chuan xac thuc khong can mat khau, su dung public key cryptography va thiet bi vat ly. Yeu to
quan trong: khong co password de bi phishing hoac brute-force.
Vi du:
• Windows Hello: Face/Fingerprint recognition
• YubiKey: USB security key cho nhieu ung dung
• Passkeys: Xac thuc tren iOS/Android
• Microsoft Entra ID (Azure AD): Passwordless sign-in

Biometric Authentication - Uu diem vs Han che
Uu diem Han che
• Unique cho moi ca nhan, khong the • FAR (False Accept Rate): nhan nham -
giong nhau nguy hiem
• Khong the quen nhu mat khau • FRR (False Reject Rate): tu choi nham -
khong tien loi
• Kho sao chep, gia mao
• Khong the thay doi neu bi lo (van tay di
• Nhanh chong va tien loi trong su dung
doi)
• Privacy concerns - du lieu sinh trac bay
gio

Biometric - Crossover Error Rate (CER/EER)
CER (Equal Error Rate / EER) la diem giao cua FAR va FRR
• CER cang thap, he thong cang chinh xac
• Dia chi diem toi uu giua nhan nham va tu choi nham
•
So sanh cac loai biometric (Approximate CER)
• Fingerprint: ~2% (pho bien, can bang)
• Iris scan: ~0.01% (chinh xac cao nhat)
• Face recognition: ~1-5% (kho dung trong dieu kien khac nhau)
• Voice recognition: ~5-10% (yeu nhat, dung trong en)

Single Sign-On (SSO) - Dang nhap mot lan
Dinh nghia: Dang nhap 1 lan, truy cap nhieu ung dung khong can dang nhap lai
•
SAML 2.0 (Security Assertion Markup Language)
• XML-based, dung cho enterprise (Active Directory FS)
• Identity Provider (IdP) cap phep cho Service Provider (SP)
•
OAuth 2.0 - Authorization framework
• Cung cap quyen, khong cung cap danh tinh (nen dung voi OpenID Connect)
• Google Sign-In, GitHub authentication
•
OpenID Connect - Identity layer tren OAuth 2.0
• Them thong tin nguoi dung vao OAuth 2.0
•

5.3 Access Control
Models

4 Mo hinh Kiem soat Truy nhap
| DAC - Discretionary        | MAC -                       | Mandatory       |
| -------------------------- | --------------------------- | --------------- |
| Owner quyet dinh quyen han | He thong quyet dinh (label) |                 |
| RBAC - Role-Based          | ABAC -                      | Attribute-Based |
| Theo vai tro (role)        | Theo thuoc tinh (policy)    |                 |

DAC (Discretionary) vs MAC (Mandatory)
DAC - Discretionary Access MAC - Mandatory Access
Control Control
• Owner file quyet dinh phan quyen • He thong quyet dinh (security
label/classification)
• Linh hoat, de su dung
• Top Secret > Secret > Confidential >
• VD: NTFS permissions, Linux chmod
Unclassified
• Yeu diem: Owner co the cap quyen bua
• Bell-LaPadula: no read up, no write
ba, khong co quyen nhan
down
• VD: SELinux, quan doi, chinh phu

RBAC (Role-Based) vs ABAC (Attribute-Based)
RBAC - Role-Based Access ABAC - Attribute-Based Access
Control Control
• Phan quyen theo vai tro (role) • Phan quyen theo thuoc tinh chi tiet
• De quan ly trong doanh nghiep • Linh hoat nhat, chi tiet nhat
• VD: Admin, Manager, Employee, Guest • VD: department=IT AND location=HN
AND time=8-17
• Dung AD Groups, Azure AD Roles
• Cloud-native (AWS IAM Policy, Azure
• Tinh huong: VP phan quyen theo chuc
RBAC)
danh
• Tinh huong: Truy cap theo thoi gian va
dia diem

Vi du thuc te: Phan quyen trong Active Directory
Cau truc OU (Organizational Unit)
• OU: IT_Department -> Group: IT_Admins
• OU: Finance -> Group: Finance_Users
•
RBAC trong AD
• IT_Admins -> Full Control on servers, Active Directory
• Finance_Users -> Read only on shared folder \\server\Finance
•
Group Policy Object (GPO) - Tien hanh MAC
• Block USB ports for Finance_Users (prevent data loss)
• Enforce password policy cho All Users
• Disable PowerShell for non-admin users

5.4 Security
Principles

Least Privilege vs Separation of Duties (SoD)
Least Privilege - Quyen toi thieu Separation of Duties - Phan tach
nhiem vu
• Chi cap quyen toi thieu can thiet • Phan tach nhiem vu chong gian lan
• Khong dung Admin account hang ngay • Nguoi tao PO khac nguoi duyet
• Service account chi quyen vua du • Developer khac Production deployer
• Dinh ky review va thu hoi quyen het • DBA khac Security auditor
han

Need to Know & Dual Control - An toan bao mat
Need to Know - Chi truy cap thong tin can thiet
• Employee chi doc thong tin cua phong cua ho
• Network admin khong can doc email nhan vien
•
Dual Control - 2 nguoi cung thuc hien thao tac quan trong
• CEO + Treasurer cap phep rut tien lon
• DBA + Security phat hanh certificate
•
Job Rotation - Luan chuyen cong viec
• Phat hien gian lan, thay do tron trong he thong
•
Mandatory Vacation - Nghi phep bat buoc
• Phat hien hoat dong bat thuong, trom password

Password Policy hien dai (NIST 800-63B)
Yeu cau MAT KHAU
• Minimum 8 ky tu (khuyen nghi 12+)
• KHONG bat buoc doi dinh ky (thay vec phan)!
• KHONG yeu cau complexity rules cung nhac (AaaBb123!)
•
Bat buoc TAI KHOAN va NG DUNG
• Kiem tra password against breached list (Have I Been Pwned)
• Cho phep paste password (password manager friendly!)
• Kich hoat MFA (quan trong hon password phuc tap)
•
THAY DOI PHAP LY
• Truoc NIST: Bat buoc doi mat khau 90 ngay -> TAI TRO
• Sau NIST 2017: Chi doi mat khau khi bi lo hoac nhan y user

Privileged Access Management (PAM)
Giai phap quan ly, kiem soat va giam sat tai khoan dac quyen (admin, root) trong to chuc. Dam
bao chi co nguoi dung dang tap trung duoc cap quyen va tat ca hanh dong deu bi theo doi.
Vi du:
• Giai phap PAM: CyberArk, BeyondTrust, Thycotic, Microsoft PAM
• Just-in-Time (JIT) access: Cap quyen khi can thuc hien, thu hoi ngay sau
• Session recording & monitoring: Ghi chep tat ca phien lam viec root
• Password vaulting: Luu tru mat khau an toan, tu dong doi va xoay

So sanh 4 Mo hinh Kiem soat Truy nhap
| Tieu chi           | DAC         | MAC      | RBAC         | ABAC     |
| ------------------ | ----------- | -------- | ------------ | -------- |
| Ai quyet dinh?     | Owner       | He thong | Admin        | Policy   |
| Tinh linh hoat     | Cao         | Thap     | Trung binh   | Cao nhat |
| Do phuc tap        | Thap        | Cao      | Trung binh   | Cao      |
| Truong hop su dung | File system | Quan doi | Doanh nghiep | Cloud    |
| Vi du              | NTFS chmod  | SELinux  | AD Groups    | AWS IAM  |

Xu huong Identity & Access Control 2024-2026
1. Passwordless Authentication
• FIDO2, Passkeys, Windows Hello the te mat khau
•
2. Identity-as-a-Service (IDaaS)
• Okta, Microsoft Entra ID (Azure AD), Ping Identity
•
3. Continuous Authentication / Adaptive Authentication
• Xac minh lieu tuc (IP, device, location, behavior)
•
4. Decentralized Identity (DID)
• Blockchain-based identity, khong can IdP tap trung
•
5. AI-driven Access Decisions

Tom tat - Bai 5: Kiem soat Truy nhap
✓ AAA: Authentication (ban la ai?) + Authorization (ban duoc lam gi?) + Accounting (ban da lam
gi?)
✓ MFA: 2+ yeu to KHAC LOAI - Security > Complexity. FIDO2 la tuong lai passwordless
✓ Access Control Models: DAC (owner), MAC (label), RBAC (role), ABAC (attribute) - RBAC pho
bien nhat
✓ Principles: Least Privilege (chi quyen can thiet) + Separation of Duties (phan tach nhiem vu)
✓ Xu huong: Passwordless (FIDO2, Passkeys), ABAC (cloud), PAM (admin access), Zero Trust
(kiem tra tuc luc)

Cau hoi thao luan
Tai sao NIST 800-63B khong con bat buoc doi mat khau dinh ky? (TH ra sao de phat
hien trom?)
So sanh RBAC va ABAC - khi nao su dung cai nao trong doanh nghiep?
Passwordless authentication co the the the hon hoan toan password duoc khong?
Least Privilege ap dung the nao cho Cloud (AWS IAM, Azure RBAC)?

Thank You!
Bai tiep theo: Ma hoa va VPN
Quan tri mang & An toan thong tin