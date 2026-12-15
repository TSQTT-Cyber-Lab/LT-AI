<!-- source: S433 | 90-LUU-TRU/Tai-lieu-hoc-phan-khac/Quan-tri-mang-va-ATTT/Bai_8_Quan_Ly_Su_Co.pdf -->
# [S433] Bai_8_Quan_Ly_Su_Co.pdf

Bài 8
Bài 8: Quản lý Sự cố & Dự phòng
| Incident Response - | Backup - | Recovery - | BCP - DRP |
| ------------------- | -------- | ---------- | --------- |
3 tiết LT + 3 tiết TH

Mục tiêu bài học
Thực hiện quy trình ứng phó sự cố NIST 6 bước
Thiết kế chiến lược backup Full/Diff/Inc
Tính toán RTO và RPO
Phân biệt BCP và DRP

8.1 Incident
Response
Ứng phó sự cố

Security Incident là gì?
Sự kiện vi phạm chính sách bảo mật hoặc đe dọa tính bảo mật, toàn vẹn, khả dụng của hệ thống
thông tin.
Vi du:
• Ransomware: mã hóa dữ liệu đòi tiền chuộc
• Data breach: rò rỉ dữ liệu khách hàng
• Unauthorized access: truy cập trái phép
• DDoS attack: hệ thống ngừng hoạt động
• Phishing thành công: nhân viên bị lừa

NIST Incident Response - 6 bước
Preparation: Chuẩn bị công cụ,
quy trình, đội ngũ CSIRT
Detection: Phát hiện, xác định,
phân tích mức độ sự cố
Containment: Cô lập, ngăn chặn
lan rộng
Eradication: Loại bỏ nguyên nhân
gốc rễ
Recovery: Phục hồi hệ thống
về bình thường
Lessons Learned: Rút kinh nghiệm,
cải tiến quy trình

Preparation - Chuẩn bị
• CSIRT (Computer Security Incident Response Team): đội xử lý sự cố
• Playbooks: quy trình xử lý cho từng loại sự cố
• Tools: EDR, SIEM, forensic tools
• Communication plan: ai liên hệ ai, escalation
• Training: diễn tập sự cố định kỳ (tabletop exercise)
• Legal: quy định báo cáo GDPR, PDPA

Detection & Analysis
• Nguồn phát hiện: IDS/IPS alert, Antivirus, EDR, SIEM
• Triage: đánh giá mức độ ưu tiên (P1-P4)
• Indicator of Compromise (IoC): hash, IP, domain
• MITRE ATT&CK mapping: xác định kỹ thuật tấn công
• Escalation: khi nào cần escalate lên management

Containment - Cô lập & Ngăn chặn
Short-term (Ngắn hạn) Long-term (Dài hạn)
• Ngắt kết nối mạng máy bị nhiễm • Patch hệ thống bị khai thác
• Disable tài khoản bị compromised • Reset toàn bộ password
• Block IP/domain tấn công trên firewall • Update firewall/IDS rules
• Mục tiêu: ngăn lan rộng NGAY • Mục tiêu: chuẩn bị cho eradication

Evidence Collection & Chain of Custody
• Order of Vola(cid:109)lity: CPU registers/cache → RAM → Network traffic → Hard disk → Logs
• Chain of custody: ai thu thập, khi nào, ở đâu
• Write blocker: đảm bảo evidence integrity
• Hash verification: MD5, SHA-256 đối chiếu
• Documentation: chi tiết tất cả bước thu thập

Recovery & Post-Incident
• Recovery: restore từ clean backup
• Verify: scan malware, kiểm tra integrity
• Monitor: tăng cường giám sát 30 ngày
• Post-Incident Report: timeline, root cause, impact
• Lessons Learned meeting: cải tiến quy trình
• Update playbooks và detection rules

8.2 Backup
Sao lưu dữ liệu

3-2-1 Backup Rule
Nguyên tắc vàng của backup: 3 bản sao dữ liệu, trên 2 loại phương tiện khác nhau, với 1 bản
offsite.
Vi du:
• 3 copies: production + local backup + cloud
• 2 media: NAS (disk) + tape hoặc cloud
• 1 offsite: AWS S3, Azure Blob hoặc văn phòng khác
• Mở rộng 3-2-1-1-0: thêm 1 bản immutable, 0 errors

Loại hình Backup
| Full Backup | Differential | Incremental |
| ----------- | ------------ | ----------- |
•  Sao lưu toàn bộ dữ liệu •  Khác biệt so với Full  •  Khác biệt từ lần backup
|     | gần nhất | trước |
| --- | -------- | ----- |
•  Thời gian backup: LÂU
| NHẤT | •  Backup: nhanh hơn Full | •  Backup: NHANH NHẤT,  |
| ---- | ------------------------- | ----------------------- |
ít dữ liệu
| •  Restore: NHANH NHẤT  | •  Restore: Full + Diff cuối  |                            |
| ----------------------- | ----------------------------- | -------------------------- |
| (1 file)                | cùng                          | •  Restore: Full + TẤT CẢ  |
Inc (lâu)
| •  Tốn dung lượng: NHẤT | •  Dung lượng tăng dần  |                          |
| ----------------------- | ----------------------- | ------------------------ |
|                         | theo ngày               | •  Risk: 1 Inc hỏng mất  |
chuỗi

So sánh chiến lược Backup
| Tiêu chí       | Full      | Differential     | Incremental      |
| -------------- | --------- | ---------------- | ---------------- |
| Tốc độ backup  | Chậm      | Trung bình       | Nhanh            |
| Tốc độ restore | Nhanh     | Trung bình       | Chậm             |
| Dung lượng     | Lớn       | Trung bình       | Nhỏ              |
| Độ phức tạp    | Thấp      | Trung bình       | Cao              |
| Khuyến nghị    | Hàng tuần | Hàng ngày + Full | Hàng ngày + Full |

Backup Strategy thực tế
• Hàng tuần: Full backup vào Chủ nhật
• Hàng ngày: Incremental hoặc Differential (T2-T7)
• Retention: giữ backup 30-90 ngày
• Test restore định kỳ (hàng tháng)
• Encryption: mã hóa backup AES-256
• Automation: Windows Server Backup, Veeam, Acronis

8.3 RTO & RPO
Recovery objectives

RTO vs RPO
RTO RPO
• Recovery Time Objective • Recovery Point Objective
• Thời gian tối đa chấp nhận downtime • Lượng dữ liệu tối đa chấp nhận mất
• VD: RTO = 4h → hệ thống hoạt động • VD: RPO = 1h → chấp nhận mất dữ liệu
trong 4h 1h
• Ảnh hưởng: chi phí giải pháp HA • Ảnh hưởng: tần suất backup
• RTO nhỏ → chi phí cao • RPO = 0 → real-time replication

RTO/RPO cho các hệ thống
| < 1h | < 4h | < 15 min | < 24h |
| ---- | ---- | -------- | ----- |
E-commerce website Email server Banking/Payment File server nội bộ

RAID - Redundant Array of Disks
• RAID 0: Striping, tăng tốc độ, KHÔNG dự phòng
• RAID 1: Mirroring, nhân đôi dữ liệu
• RAID 5: Striping + Parity, chịu lỗi 1 disk (min 3 disk)
• RAID 6: Double parity, chịu lỗi 2 disk
• RAID 10: Mirror + Stripe, hiệu năng + dự phòng
• LƯU Ý: RAID KHÔNG thay thế BACKUP!

High Availability (HA)
• Load Balancing: cân bằng tải (HAProxy, Nginx)
• Clustering: Windows Failover Cluster
• Failover: tự động chuyển sang standby
• Active-Active: cả 2 xử lý cùng lúc
• Active-Passive: 1 active, 1 standby
• Uptime SLA: 99.9% = 8.76h downtime/năm, 99.99% = 52.6 phút

8.4 BCP & DRP
Business Continuity & Disaster
Recovery

BCP vs DRP
BCP - Business Continuity DRP - Disaster Recovery
• Đảm bảo hoạt động kinh doanh liên tục • Khôi phục hệ thống IT sau thảm họa
• Business Impact Analysis (BIA) • Recovery procedures & runbooks
• Xác định critical business functions • Xác định recovery priorities
• Kế hoạch hoạt động thay thế • Test DRP hàng năm (DR drill)
• Phạm vi: TOÀN BỘ tổ chức • Phạm vi: hệ thống IT

DR Site Types
| Hot Site | Warm Site | Cold Site |
| -------- | --------- | --------- |
•  Sẵn sàng ngay lập tức •  Có hardware, cần setup •  Chỉ có cơ sở hạ tầng cơ
bản
| •  Hardware, software,  | •  Data được sync định kỳ |                        |
| ----------------------- | ------------------------- | ---------------------- |
| data luôn sync          |                           | •  Cần cài đặt mọi thứ |
•  RTO: 1-12 giờ
| •  RTO < 1 giờ |     | •  RTO: > 1 ngày |
| -------------- | --- | ---------------- |
•  Chi phí: TRUNG BÌNH
| •  Chi phí: CAO NHẤT |     | •  Chi phí: THẤP NHẤT |
| -------------------- | --- | --------------------- |

Cloud DR - Xu hướng mới
• DRaaS: Disaster Recovery as a Service
• AWS CloudEndure, Azure Site Recovery
• Hybrid DR: on-premise + cloud
• Immutable backup: không thể xóa/sửa (ransomware protection)
• Infrastructure as Code: nhanh chóng rebuild
• Cost-effective: pay-as-you-go thay vì maintain DR site

Thực hành Bài 8 (3 tiết TH)
Tạo kịch bản Incident Response cho ransomware attack
Cấu hình Windows Server Backup Full + Incremental
Test restore và verify data integrity
Tính RTO/RPO cho hệ thống web thương mại điện tử

Tóm tắt bài học
✓ Incident Response: NIST 6 bước (Prepara(cid:109)on → Lessons Learned)
✓ Backup: 3-2-1 Rule, Full/Differential/Incremental
✓ RTO: thời gian downtime chấp nhận | RPO: lượng data mất chấp nhận
✓ RAID: 0/1/5/6/10 (RAID KHÁC BACKUP!)
✓ BCP: liên tục kinh doanh | DRP: phục hồi IT
✓ DR Sites: Hot (nhanh, đắt) - Warm (trung bình) - Cold (lâu, rẻ)

Cau hoi thao luan
Quy trình xử lý như thế nào khi phát hiện ransomware?
Tại sao RAID không thay thế backup?
So sánh Hot/Warm/Cold site - khi nào dùng loại nào?
DRaaS có phải tương lai của Disaster Recovery?

Thank You!
Quan tri mang & An toan thong tin

Kết thúc học phần
Quản trị Mạng & An toàn Thông tin