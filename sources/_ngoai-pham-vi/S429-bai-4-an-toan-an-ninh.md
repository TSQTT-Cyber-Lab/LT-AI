<!-- source: S429 | 90-LUU-TRU/Tai-lieu-hoc-phan-khac/Quan-tri-mang-va-ATTT/Bai_4_An_Toan_An_Ninh.pdf -->
# [S429] Bai_4_An_Toan_An_Ninh.pdf

Bài 4: An toàn & An ninh Thông tin
| CIA Triad - | Threats - | Vulnerabilities - | Security Controls |
| ----------- | --------- | ----------------- | ----------------- |
3 tiết Lý thuyết

Mục tiêu bài học
Phân tích CIA Triad - ba trụ cột của bảo mật thông tin
Phân loại tấn công mạng phổ biến và vector tấn công
Đánh giá rủi ro bảo mật (Risk Assessment) - định lượng & định tính
Áp dụng phòng thủ theo chiều sâu (Defense in Depth) & Zero Trust

4.1 CIA Triad
Ba trụ cột bảo mật

CIA Triad - Ba trụ cột cơ bản
| Confidentiality | Integrity  | Availability |
| --------------- | ---------- | ------------ |
| (Bảo mật)       | (Toàn vẹn) | (Khả dụng)   |
•  Bảo mật thông tin •  Toàn vẹn dữ liệu •  Khả dụng hệ thống
24/7
| •  Chỉ người được phép  | •  Không bị sửa đổi trái  |                            |
| ----------------------- | ------------------------- | -------------------------- |
| truy cập                | phép                      | •  Truy cập bất cứ khi cần |
•  Encryption, Access  •  Hashing, Digital  •  Redundancy, Backup,
| Control | Signature | LB  |
| ------- | --------- | --- |
•  VD: AES-256, TLS/SSL •  VD: SHA-256, HMAC •  VD: 99.99% uptime

Mở rộng: Parkerian Hexad
Thêm 3 thuộc tính vào CIA Triad
• Possession (Quyền sở hữu vật lý) - ai có quyền sở hữu tài nguyên
• Authenticity (Xác thực nguồn gốc) - xác minh đúng đó là dữ liệu thực
• Utility (Tính hữu dụng) - dữ liệu có khả năng sử dụng được
• Non-repudiation (Chống chối bỏ) - không thể phủ nhận hành động
• AAA Framework: Authentication (xác thực), Authorization (phép cấp), Accounting (ghi nhật
ký)

4.2 Threats
Các mối đe dọa

Phân loại mối đe dọa chính
| Malware | Phishing | DDoS |
| ------- | -------- | ---- |
Virus, Worm, Trojan,  Email giả mạo, lừa đảo  Tấn công từ chối dịch vụ
| Ransomware, Spyware        | thông tin            | phân tán |
| -------------------------- | -------------------- | -------- |
| Insider Threat             | APT                  |          |
| Nhân viên nội bộ cố ý/vô ý | Advanced Persistent  |          |
Threat có chủ đích

Malware hiện đại (2024-2026)
• Ransomware-as-a-Service (RaaS): LockBit, Cl0p, BlackCat
• Fileless Malware: chạy trong memory không cần file
• Supply Chain Attack: tấn công chuỗi cung ứng (SolarWinds)
• AI-powered Malware: sử dụng AI tránh phát hiện
• Cryptojacking: đào tiền ảo trên máy nạn nhân

Phishing: Truyền thống vs Nâng cao
Phishing truyền thống Phishing nâng cao
• Email giả mạo ngân hàng • Spear Phishing: mục tiêu cụ thể
• Link giả website • Whaling: nhắm CEO, CFO
• Lỗi chính tả dễ nhận biết • Vishing: qua điện thoại
• Gửi hàng loạt không mục tiêu • Smishing: qua SMS
• AI Deepfake voice/video

Social Engineering - Tấn công xã hội
• Pretexting: giả danh IT support để lấy mật khẩu
• Baiting: USB chứa malware bỏ ở bãi xe
• Tailgating: theo chân người khác vào khu vực hạn chế
• Quid pro quo: đổi dịch vụ lấy thông tin nhạy cảm
• Watering Hole: nhiễm độc website mục tiêu thường truy cập

4.3 Vulnerabilities
& Risk Assessment

Lỗ hổng bảo mật phổ biến
• Phần mềm chưa vá (Unpatched): CVE chưa được cập nhật
• Cấu hình sai: default password, open port, exposed API
• OWASP Top 10: SQL Injection, XSS, Broken Authentication
• Zero-Day: lỗ hổng chưa có bản vá công bố
• Misconfigured Cloud: S3 bucket public, API key exposed

Risk Assessment - Đánh giá rủi ro
Quy trình xác định, đánh giá và ưu tiên xử lý rủi ro bảo mật cho tổ chức. Risk = Threat ×
Vulnerability × Impact
Vi du:
• Qualitative: High/Medium/Low matrix
• Quantitative: ALE = SLE × ARO (Annual Loss Expectancy)
• NIST Risk Management Framework (RMF)
• Risk Register: bảng theo dõi rủi ro

Thống kê An ninh mạng 2024
| $4.88M | 2,365 | 74 ngày | 68% |
| ------ | ----- | ------- | --- |
Chi phí TB/breach Vụ tấn công/ngày Thời gian phát hiện Do yếu tố con người

4.4 Security
Controls
Biện pháp bảo vệ

Ba loại Security Controls
| Preventive  | Detective   | Corrective  |
| ----------- | ----------- | ----------- |
| (Ngăn chặn) | (Phát hiện) | (Khắc phục) |
•  Ngăn chặn trước tấn  •  Phát hiện tấn công  •  Khắc phục sau tấn công
| công | đang xảy ra |     |
| ---- | ----------- | --- |
•  Backup restore, Patch
| •  Firewall, ACL, Antivirus | •  IDS/IPS, SIEM, Log  | mgmt |
| --------------------------- | ---------------------- | ---- |
monitoring
| •  MFA, Encryption |     | •  Incident response plan |
| ------------------ | --- | ------------------------- |
•  Security awareness  •  Honeypot, Network  •  Disaster recovery
TAP
training
•  SOC 24/7 monitoring

Defense in Depth - Phòng thủ nhiều lớp
Bảo vệ nhiều tầng nhằm tăng độ khó tấn công
• Physical: khóa phòng server, camera CCTV, báo động
• Network: Firewall, IDS/IPS, Segmentation, VPN
• Host: Antivirus, EDR, Patch management, OS hardening
• Application: WAF, Input validation, Secure coding
• Data: Encryption, DLP, Backup, Archiving
• Policy: Security awareness, Training, Compliance

Security Frameworks phổ biến
• NIST Cybersecurity Framework (CSF): Iden(cid:126)fy → Protect → Detect → Respond → Recover
• ISO 27001: Hệ thống quản lý An toàn Thông tin (ISMS)
• CIS Controls v8: 18 biện pháp ưu tiên
• MITRE ATT&CK: Ma trận kỹ thuật tấn công & phòng chống
• Zero Trust: Never trust, Always verify mọi request

Attack Vectors - Kênh tấn công
• Email: phishing, malware attachment (91% attacks)
• Web: drive-by download, SQL injection, XSS
• Network: MitM, packet sniffing, ARP poisoning, DNS spoofing
• Physical: USB drop, shoulder surfing, social engineering
• Supply Chain: compromised software updates, 3rd party

DoS/DDoS vs Man-in-the-Middle (MitM)
DoS / DDoS Man-in-the-Middle
• Tràn băng thông/tài nguyên • Nghe lén giữa đường truyền
• SYN Flood, UDP Flood, HTTP Flood • ARP Poisoning, DNS Spoofing
• DDoS amplification: DNS, NTP • SSL Stripping, Session hijacking
• Mitigate: CDN, Rate limiting, Scrubbing • Mitigate: HTTPS, Certificate pinning

Password Attacks - Tấn công mật khẩu
• Brute-force: thử tất cả tổ hợp ký tự
• Dictionary attack: dùng wordlist phổ biến
• Rainbow Table: bảng hash tính sẵn
• Credential Stuffing: dùng lại password bị leak từ breach khác
• Pass-the-Hash: dùng hash không cần password
• Phòng chống: MFA, strong password policy, salted hashing

Security Policies - Chính sách bảo mật
• Acceptable Use Policy: quy định sử dụng hệ thống
• Password Policy: theo NIST 800-63B (bỏ quy tắc phức tạp)
• Data Classification: Public, Internal, Confidential, Top Secret
• Incident Response Policy: quy trình xử lý sự cố bảo mật
• BYOD Policy: thiết bị cá nhân trong doanh nghiệp

Security Awareness Training
Con người là mắt xích yếu nhất (68% breaches)
• Đào tạo phishing simulation hàng quý
• Quy trình báo cáo sự cố bảo mật
• Clean desk policy - không để document công khai
• Password hygiene và MFA bắt buộc
• Social media awareness & OPSEC

Zero Trust Architecture
Mô hình bảo mật không tin tưởng bất kỳ ai kể cả trong mạng nội bộ - luôn xác minh mọi request
Vi du:
• Verify explicitly: xác thực mọi request dù nằm trong mạng
• Least privilege access: cấp quyền tối thiểu cần thiết
• Assume breach: luôn giả định hệ thống đã bị xâm nhập
• Micro-segmentation: phân đoạn mạng thành các vùng nhỏ

Tóm tắt bài học
✓ CIA Triad: Confidentiality, Integrity, Availability là nền tảng
✓ Threats đa dạng: Malware, Phishing, DDoS, APT, Insider, Social Engineering
✓ Risk = Threat × Vulnerability × Impact - cần đánh giá hệ thống
✓ Controls: Preventive (ngăn), Detective (phát hiện), Corrective (khắc phục)
✓ Defense in Depth + Zero Trust là xu hướng an ninh hiện đại

Cau hoi thao luan
Tại sao con người luôn là mắt xích yếu nhất trong chuỗi bảo mật?
So sánh Qualitative và Quantitative Risk Assessment - cách nào tốt hơn?
Zero Trust khác gì so với mô hình bảo mật truyền thống (perimeter-based)?
Làm sao tổ chức có thể ứng phó với Ransomware-as-a-Service (RaaS)?

Thank You!
Bai tiep theo: Kiểm soát Truy nhập & Chính sách An ninh
Quan tri mang & An toan thong tin