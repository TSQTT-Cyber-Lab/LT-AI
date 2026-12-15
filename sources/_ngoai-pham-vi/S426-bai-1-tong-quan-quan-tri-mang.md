<!-- source: S426 | 90-LUU-TRU/Tai-lieu-hoc-phan-khac/Quan-tri-mang-va-ATTT/Bai_1_Tong_Quan_Quan_Tri_Mang.pdf -->
# [S426] Bai_1_Tong_Quan_Quan_Tri_Mang.pdf

Bài 1: Tổng quan về Quản trị Mạng và
Thiết bị Mạng
Học phần: Quản trị mạng & An toàn thông tin
3 tín chỉ (48 tiết) -3 tiết lý thuyết

Mục tiêu học tập
Phân biệt các loại mạng máy tính theo phạm vi và kiến trúc
Giải thích mô hình FCAPS và các công cụ quản trị mạng
So sánh các topo mạng phổ biến (Bus, Star, Ring, Mesh)
Phân tích chức năng Hub, Switch, Router và Access Point

1.1 Phân loại
mạng máy tính

Phân loại mạng máy tính
Theo phạm vi Theo kiến trúc
• LAN: Văn phòng, tòa nhà, tốc độ cao • Client-Server: Tập trung, dễ quản lý
• MAN: Thành phố, campus • Peer-to-Peer: Ngang hàng, đơn giản
• WAN: Quốc gia, toàn cầu, Internet • Hybrid: Kết hợp cả hai
• WLAN: Không dây, Wi-Fi

Xu hướng mạng 2024-2026
• SD-WAN thay thế MPLS cho linh hoạt cao hơn
• Wi-Fi 6E/7 mở rộng băng tần 6 GHz
• Zero Trust Architecture bảo mật toàn diện
• Cloud-managed networking (Meraki, Aruba Central)
• IoT & Edge Computing tích hợp mạng biên

Mô hình phân lớp OSI & TCP/IP
| Tầng OSI         | Chức năng               | TCP/IP tương ứng |
| ---------------- | ----------------------- | ---------------- |
| 7 - Application  | HTTP, SMTP, FTP, DNS    | Application      |
| 6 - Presentation | Mã hóa, nén, định dạng  | Application      |
| 5 - Session      | Quản lý phiên làm việc  | Application      |
| 4 - Transport    | TCP, UDP, cổng          | Transport        |
| 3 - Network      | IP, định tuyến          | Internet         |
| 2 - Data Link    | MAC, frame, VLAN        | Link             |
| 1 - Physical     | Cáp, tín hiệu, thiết bị | Link             |

Chi tiết các tầng quan trọng
• Physical (L1): Cáp, tín hiệu điện, hub, repeater
• Data Link (L2): MAC address, frame, switch, bridge
• Network (L3): IP address, routing, router, firewall
• Transport (L4): TCP/UDP, port, kiểm soát luồng
• Application (L7): HTTP, HTTPS, DNS, SMTP, FTP

1.2 Mô hình
FCAPS

Mô hình FCAPS - 5 chức năng quản trị
| Fault (Lỗi) | Configuration | Accounting |
| ----------- | ------------- | ---------- |
Giám sát lỗi, cảnh báo,  Quản lý cấu hình, backup,  Theo dõi tài nguyên,
| khắc phục sự cố           | cập nhật                  | billing, quota |
| ------------------------- | ------------------------- | -------------- |
| Performance               | Security                  |                |
| Đánh giá hiệu năng, SLA,  | Bảo mật, access control,  |                |
| thông lượng               | mã hóa                    |                |

Công cụ quản trị mạng phổ biến
• CLI tools: ping, traceroute, nslookup, netstat, ipconfig
• Monitoring: Nagios, Zabbix, PRTG, Grafana, Prometheus
• Packet Analysis: Wireshark, tcpdump, Snort
• Cloud tools: SolarWinds, Datadog, AWS CloudWatch

SNMP - Simple Network Management Protocol
Giao thức chuẩn để giám sát và quản lý thiết bị mạng từ xa, hỗ trợ đọc thông tin và thay đổi cấu
hình.
Vi du:
• SNMPv3 hỗ trợ bảo mật cao với mã hóa đầy đủ
• MIB (Management Information Base) định nghĩa các đối tượng
• OID (Object Identifier) định danh duy nhất cho từng thông số
• Trap: thiết bị báo cáo sự cố; Poll: quản lý chủ động hỏi

1.3 Topo mạng
(Network
Topology)

Bus Topology vs Star Topology
Bus Topology Star Topology
• Tất cả thiết bị kết nối vào 1 cáp chính • Tất cả kết nối qua switch/hub trung
tâm
• Ưu: đơn giản, tiết kiệm chi phí
• Ưu: dễ quản lý, dễ mở rộng
• Nhược: 1 lỗi ảnh hưởng toàn mạng
• Nhược: phụ thuộc thiết bị trung tâm
• Ít dùng trong mạng hiện đại
• Phổ biến nhất trong LAN hiện nay

Ring Topology vs Mesh Topology
Ring Topology Mesh Topology
• Dữ liệu truyền theo vòng tròn • Mọi thiết bị kết nối với nhau
• Token passing tránh xung đột • Full mesh: n*(n-1)/2 kết nối
• Dual ring tăng độ tin cậy • Partial mesh: chọn lọc kết nối
• Dùng trong FDDI, SONET • Dùng trong WAN, backbone, DC

Hybrid & Extended Star Topology
• Hybrid: Kết hợp nhiều topo cơ bản để tối ưu hiệu năng
• Star-Bus: Phổ biến trong campus network kết nối nhiều tòa nhà
• Spine-Leaf Topology: Data Center hiện đại, đảm bảo latency thấp
• Fat-Tree: HPC và Cloud, khả năng mở rộng cao

1.4 Thiết bị mạng
cơ bản

Thiết bị mạng cơ bản
| Hub (L1) | Switch (L2) | Router (L3) |
| -------- | ----------- | ----------- |
•  Layer 1 - Physical •  Layer 2 - Data Link •  Layer 3 - Network
•  Broadcast mọi port •  Học MAC address •  Định tuyến IP address
•  Không phân biệt MAC •  Bảng CAM chuyển  •  Static & Dynamic
|     | frame chính xác | routing |
| --- | --------------- | ------- |
•  Half-duplex gây xung
| đột | •  Full-duplex hỗ trợ  | •  Kết nối các mạng khác  |
| --- | ---------------------- | ------------------------- |
|     | VLAN                   | nhau                      |
•  Đã lỗi thời
|     | •  Thiết bị phổ biến nhất | •  NAT, PAT, firewall cơ  |
| --- | ------------------------- | ------------------------- |
bản

| So sánh Hub - |                  |              | Switch - |              |       | Router |                |            |                     |             |
| ------------- | ---------------- | ------------ | -------- | ------------ | ----- | ------ | -------------- | ---------- | ------------------- | ----------- |
|               |                  | Tiêu chí     |          |              | Hub   |        |                | Switch     |                     | Router      |
|               |                  | Tầng (Layer) |          | 1 (Physical) |       |        | 2 (Data Link)  |            |                     | 3 (Network) |
|               |                  | Địa chỉ      |          |              | Không |        | MAC Address    |            |                     | IP Address  |
|               | Broadcast Domain |              |          |              | 1     |        |                | 1          |                     | Nhiều       |
|               | Collision Domain |              |          |              | 1     |        | Mỗi port riêng |            | Mỗi interface riêng |             |
|               |                  | Tốc độ xử lý |          |              | Thấp  |        |                | Cao        |                     | Cao         |
|               |                  | Giá thành    |          |              | Rẻ    |        |                | Trung bình |                     | Cao         |

Layer 2 Switch - Tính năng nâng cao
• Managed vs Unmanaged: Quản lý trung tâm vs cắm và chạy
• VLAN (Virtual LAN): Phân đoạn mạng logic, cách ly traffic
• STP (Spanning Tree Protocol): Chống loop trong mạng dự phòng
• Port Security: Giới hạn MAC address trên port chống truy cập trái phép
• PoE (Power over Ethernet): Cấp nguồn điện qua cáp mạng

Layer 3 Switch & Multilayer Switch
• Kết hợp switching L2 + routing L3 trong một thiết bị
• Inter-VLAN routing: Định tuyến giữa các VLAN không cần router riêng
• DHCP Snooping: Bảo vệ khỏi rogue DHCP server
• Dynamic ARP Inspection: Ngăn chặn ARP spoofing
• Phổ biến trong mạng doanh nghiệp lớn, tiết kiệm chi phí

Router - Hoạt động định tuyến
• Routing Table: Bảng quyết định đường đi gói tin
• Static route: Cấu hình tuyến đường cố định thủ
công
• Dynamic route: RIP, OSPF, BGP, EIGRP học tuyến tự
[Sơ đồ định tuyến giữa các mạng] động
• Default gateway: Cổng thoát mặc định cho gói tin
không biết đường
• NAT/PAT: Chuyển đổi IP nội bộ sang public IP

Access Point & Chuẩn Wi-Fi
• 802.11n (Wi-Fi 4): 600 Mbps, 2.4/5 GHz, MIMO cơ bản
• 802.11ac (Wi-Fi 5): 6.9 Gbps, 5 GHz, MU-MIMO, beamforming
• 802.11ax (Wi-Fi 6): 9.6 Gbps, OFDMA, MU-MIMO nâng cao, hiệu suất cao
• Wi-Fi 6E: Mở rộng 6 GHz band, tránh tắc nghẽn, latency thấp
• Wi-Fi 7 (802.11be): 46 Gbps (2024+), 320 MHz bandwidth, QoS cải tiến

Chuẩn kết nối vật lý
| Loại cáp          | Tốc độ    | Khoảng cách       | Ứng dụng                |
| ----------------- | --------- | ----------------- | ----------------------- |
| Cat5e             | 1 Gbps    | 100m              | LAN cơ bản, IP Phone    |
| Cat6              | 10 Gbps   | 55m (full speed)  | LAN hiện đại, PoE       |
| Cat6a             | 10 Gbps   | 100m (full speed) | Data center, high-speed |
| Single-mode Fiber | 100 Gbps+ | 10+ km            | WAN, backbone dài       |
| Multi-mode Fiber  | 10 Gbps   | 2 km              | Campus backbone         |

PoE - Power over Ethernet
Công nghệ cấp nguồn điện qua cáp mạng Ethernet, giúp đơn giản hóa triển khai Access Point, IP
Phone, camera mà không cần dây điện riêng.
Vi du:
• PoE (802.3af): 15.4W tối đa, phù hợp với IP Phone
• PoE+ (802.3at): 30W tối đa, hỗ trợ camera HD
• PoE++ (802.3bt): 60-100W tối đa, Access Point cao cấp, thiết bị công suất cao
• Tiết kiệm chi phí cơ sở hạ tầng và linh hoạt triển khai

Tóm tắt Bài 1
✓ Phân loại mạng: LAN, MAN, WAN, WLAN + Client-Server, P2P, Hybrid
✓ FCAPS: 5 chức năng quản trị (Fault, Config, Accounting, Performance, Security)
✓ Topo phổ biến: Star (LAN), Mesh (WAN), Spine-Leaf (Data Center)
✓ Hub (L1) → Switch (L2) → Router (L3) → Access Point (WLAN)
✓ Wi-Fi 6/6E/7 và PoE là xu hướng mới năm 2024-2026

Cau hoi thao luan
Tại sao Star topology lại phổ biến nhất trong LAN hiện tại?
So sánh ưu nhược điểm giữa Switch Layer 2 và Layer 3?
Topology Spine-Leaf giải quyết vấn đề gì trong Data Center?
Wi-Fi 7 mang lại cải tiến gì so với Wi-Fi 6?

Thank You!
Bai tiep theo: Windows Server & Active Directory
Quan tri mang & An toan thong tin