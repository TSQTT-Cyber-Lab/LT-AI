<!-- source: S432 | 90-LUU-TRU/Tai-lieu-hoc-phan-khac/Quan-tri-mang-va-ATTT/Bai_7_Firewall_IDS_IPS.pdf -->
# [S432] Bai_7_Firewall_IDS_IPS.pdf

Bai 7
Bài 7: Firewall & IDS/IPS
| Packet Filter - | Stateful - | Application - | NGFW - | IDS/IPS - | Snort |
| --------------- | ---------- | ------------- | ------ | --------- | ----- |
3 tiết LT + 3 tiết TH

Muc tieu hoc tap
So sánh các loại Firewall
Giải thích nguyên tắc IDS và IPS
Phân biệt HIDS và NIDS
Cấu hình Windows Firewall và Snort rules

7.1 Firewall
Tuong lua

Firewall la gi?
Hệ thống kiểm soát lưu lượng mạng vào/ra dựa trên bộ quy tắc bảo mật, đặt giữa mạng tin cậy
và không tin cậy
Vi du:
• Default Deny: chặn tất cả chỉ cho phép rõ ràng
• Default Allow: cho phép tất cả chỉ chặn rõ ràng
• Hardware firewall: Cisco ASA, Palo Alto, FortiGate
• Software firewall: Windows Firewall, iptables

The he Firewall
Gen 1: Packet  Gen 2: Stateful  Gen 3: Application  NGFW: Next-
| Filtering | Inspection | Layer | Generation |
| --------- | ---------- | ----- | ---------- |
Lọc IP/Port, Layer 3-4 Theo dõi trạng thái kết nối Deep Packet Inspection,  IPS + App Control + User
|     |     | Layer 7 | ID  |
| --- | --- | ------- | --- |

Packet Filtering Firewall (Gen 1)
• Hoạt động Layer 3-4, kiểm tra từng packet
• Lọc: IP nguồn/đích, port nguồn/đích, protocol
• Nhanh, đơn giản, ít tài nguyên
• KHÔNG theo dõi trạng thái kết nối
• Dễ bypass bằng IP spoofing
• Ví dụ: ACL trên router Cisco, iptables

Stateful Inspection Firewall (Gen 2)
• Theo dõi trạng thái kết nối (state table)
• Ví dụ: SYN → SYN-ACK → ACK (3-way handshake)
• Chặn SYN-ACK nếu không có SYN trước đó
• Phát hiện half-open connections (SYN flood)
• Tốn nhiều memory hơn Packet Filter
• Ví dụ: Check Point, Cisco ASA

Application Layer Firewall (Gen 3)
• Layer 7: hiểu nội dung application protocol
• Deep Packet Inspection (DPI) kiểm tra payload
• Phát hiện SQL Injection, XSS trong HTTP
• Kiểm tra malware trong file download
• Proxy-based: đứng giữa client và server
• Ví dụ: WAF (Web Application Firewall)

NGFW - Next-Generation Firewall
| App Control | User Identity | Threat Prevention |
| ----------- | ------------- | ----------------- |
•  Nhận diện ứng dụng  •  Xác thực user, không  •  IPS tích hợp, phát hiện
| Layer 7 | chỉ IP | malware |
| ------- | ------ | ------- |
•  Chặn Facebook,  •  Tích hợp AD/LDAP •  Sandboxing phân tích
| YouTube theo policy |     | file đáng ngờ |
| ------------------- | --- | ------------- |
•  Policy theo user/group:
•  Granular: cho phép  IT team vs Marketing •  Threat Intelligence
| Zoom nhưng chặn file  |     | feeds cập nhật |
| --------------------- | --- | -------------- |
sharing

Screened Subnet vs Dual-Homed Host
Screened Subnet (DMZ) Dual-Homed Host
• DMZ giữa 2 firewall • Firewall với 2 NIC
• Internet → FW1 → DMZ → FW2 → LAN • NIC1 → Internet, NIC2 → LAN
• Web Server, Mail Server đặt trong DMZ • Đơn giản, chi phí thấp
• Tốt nhất cho bảo mật phân lớp • Ít an toàn hơn Screened Subnet

Windows Firewall with Advanced Security
• Inbound Rules: kiểm soát traffic vào
• Outbound Rules: kiểm soát traffic ra
• Connection Security Rules: IPSec
• Profiles: Domain/Private/Public
• PowerShell: New-NetFirewallRule -DisplayName "Allow SSH" -Direction Inbound -Protocol
TCP -LocalPort 22 -Action Allow

7.2 IDS
Intrusion Detection System

IDS vs IPS
IDS: phát hiện và cảnh báo tấn công (passive) | IPS: phát hiện VÀ tự động chặn tấn công
(active/inline)
Vi du:
• IDS: out-of-band, không gián đoạn traffic
• IPS: inline, đặt giữa luồng traffic
• IDS: cảnh báo admin xử lý thủ công
• IPS: tự động drop/block gói tin tấn công

NIDS vs HIDS
| NIDS -                      | Network IDS | HIDS -                     | Host IDS |
| --------------------------- | ----------- | -------------------------- | -------- |
| •  Giám sát network traffic |             | •  Giám sát trên từng host |          |
•  Đặt tại choke point (switch SPAN port) •  Agent/service trên mỗi máy
•  Phát hiện tấn công network-level •  File integrity monitoring, log analysis
•  Ví dụ: Snort, Suricata, Zeek •  Ví dụ: OSSEC, Wazuh, Tripwire, AIDE

Signature-based vs Anomaly-based Detection
Signature-based Anomaly-based
• So khớp với chữ ký tấn công đã biết • So sánh với baseline bình thường
• Chính xác cao, false positive thấp • Phát hiện được zero-day, unknown
threats
• Cần update signature thường xuyên
• False positive cao, cần tuning
• KHÔNG phát hiện zero-day
• Machine learning, AI-based detection

Detection Issues
• True Positive: phát hiện đúng tấn công thật
• False Positive: báo động sai (benign traffic bị flag)
• True Negative: không báo động traffic bình thường
• False Negative: MISS tấn công thật (nguy hiểm nhất)
• Tuning: điều chỉnh giảm FP mà không tăng FN

7.3 Snort
Open Source IDS/IPS

Snort Architecture
• Packet Decoder: giải mã gói tin từ network interface
• Preprocessor: reassemble fragments, detect anomaly
• Detection Engine: rule matching, so khớp signatures
• Output: logging, alerting (syslog, PCAP, database)

Snort Rule Structure
• Format: action protocol src_ip src_port -> dst_ip dst_port (options)
• Actions: alert, log, pass, drop, reject, sdrop
• Ví dụ: alert tcp any any -> $HOME_NET 80 (msg:"HTTP Attack"; content:"/etc/passwd";
sid:1000001; rev:1;)
• Rule options: msg, content, sid, rev, classtype, priority

Vi du Snort Rules
• ICMP Ping: alert icmp any any -> $HOME_NET any (msg:"ICMP Ping"; sid:1000002;)
• SSH brute-force: alert tcp any any -> $HOME_NET 22 (msg:"SSH attempt"; threshold: type
both track by_src count 5 seconds 60; sid:1000003;)
• SQL Injection: alert tcp any any -> $HOME_NET 80 (msg:"SQLi"; content:"UNION SELECT";
nocase; sid:1000004;)

Suricata - Snort alternative
• Multi-threaded (nhanh hơn Snort trên multi-core)
• Tương thích Snort rules
• Hỗ trợ: IDS/IPS/NSM (Network Security Monitoring)
• Lua scripting cho custom detection
• EVE JSON logging format
• Tích hợp tốt với ELK Stack, SIEM

SIEM - Security Information & Event Management
• Thu thập log từ nhiều nguồn (Firewall, IDS, Server)
• Correlation: liên kết sự kiện, phát hiện pattern
• Dashboard real-time monitoring
• Alert & Notification khi phát hiện bất thường
• Ví dụ: Splunk, QRadar, Elastic SIEM, Wazuh
• SOC (Security Operations Center) sử dụng SIEM

Kien truc trien khai IDS/IPS
• IDS dat sau firewall (SPAN port)
• IPS dat inline truoc LAN
• NIDS giam sat tai network level
• HIDS agent tren tung server/host
[So do: Internet -> Firewall -> IDS/IPS -> Switch
-> LAN] • SIEM thu thap log tu tat ca

Thuc hanh Bai 7 (3 tiet)
Cấu hình Windows Firewall Inbound/Outbound Rules cho web server
Cài đặt Snort trên Ubuntu Linux (apt install snort)
Viết custom Snort rule phát hiện ICMP Ping và SSH brute-force
Test rules bằng nmap và hping3, kiểm tra alert log

Tong ket
✓ Firewall: Packet Filter → Stateful → Applica(cid:127)on → NGFW
✓ NGFW: App Control + User ID + Threat Prevention
✓ IDS: phát hiện, cảnh báo (passive) - IPS: phát hiện, chặn (active)
✓ Detection: Signature-based vs Anomaly-based
✓ Snort/Suricata: open source IDS/IPS, rule-based

Cau hoi thao luan
Default Deny vs Default Allow - khi nào dùng?
NGFW có thay thế hoàn toàn IDS/IPS standalone?
Signature-based vs Anomaly-based: ưu nhược điểm?
Làm sao giảm False Positive mà không tăng False Negative?

Thank You!
Bai tiep theo: Quan tri Su co & Du phong
Quan tri mang & An toan thong tin