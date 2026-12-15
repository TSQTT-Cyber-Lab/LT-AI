<!-- source: S431 | 90-LUU-TRU/Tai-lieu-hoc-phan-khac/Quan-tri-mang-va-ATTT/Bai_6_Ma_Hoa_VPN.pdf -->
# [S431] Bai_6_Ma_Hoa_VPN.pdf

Bài 6: Mã hóa & VPN
| Symmetric - | Asymmetric - | Hash - IPSec - | VPN |
| ----------- | ------------ | -------------- | --- |
3 tiết LT + 3 tiết TH

Muc Dich Hoc Tap
So sánh mã hóa đối xứng và bất đối xứng
Giải thích hash function và digital signature
Phân tích giao thức IPSec
Cấu hình VPN Site-to-Site và Remote Access

6.1 Cryptography
Mật mã học

Muc Dich Mat Ma - CIAN
Confidentiality Integrity
Bảo mật: che giấu nội dung Toàn vẹn: phát hiện thay đổi
Authentication Non-repudiation
Xác thực: nguồn gốc dữ liệu Chống chối: bằng chứng hành động

Symmetric vs Asymmetric Encryption
Symmetric Encryption Asymmetric Encryption
• Cùng 1 khóa mã hóa & giải mã • Cặp khóa Public + Private Key
• AES (128/192/256-bit) tiêu chuẩn vàng • RSA (2048/4096-bit) phổ biến nhất
• 3DES (legacy đang bị loại bỏ) • ECC (Elliptic Curve) khóa ngắn
• ChaCha20 (nhanh trên mobile) • Ed25519 (EdDSA) hiện đại nhanh
• Nhanh, phù hợp dữ liệu lớn • Chậm hơn, dùng cho key exchange

AES - Advanced Encryption Standard
Thuật toán mã hóa đối xứng chuẩn quốc tế (NIST) sử dụng block cipher 128-bit với key
128/192/256-bit.
Vi du:
• AES-256-GCM: mã hóa + xác thực (AEAD)
• Dùng trong: TLS/SSL, Wi-Fi (WPA3), disk encryption
• BitLocker (Windows), FileVault (macOS)
• Hiệu năng: hardware acceleration (AES-NI)

Key Exchange Problem
• Symmetric: làm sao gửi khóa an toàn?
• Diffie-Hellman: trao đổi khóa qua kênh không an toàn
• ECDH (Elliptic Curve DH): hiệu quả hơn
• Perfect Forward Secrecy (PFS): mỗi session 1 khóa mới
• Hybrid: Asymmetric trao đổi key + Symmetric mã hóa data

6.2 Hash Function
Digital Signature & PKI

Hash Function - Hàm Băm
• One-way: không thể đảo ngược
• Fixed output: đầu ra cố định bất kể input
• Deterministic: cùng input luôn cùng output
• Collision resistant: khó tìm 2 input cùng hash
• SHA-256: 256-bit output (Bitcoin blockchain)
• SHA-3 (Keccak): thế hệ mới nhất
• MD5, SHA-1: deprecated (đã bị collision attack)

Hash Algorithms vs Applications
Hash Algorithms Hash Applications
• MD5: 128-bit (KHÔNG AN TOÀN) • Password storage (salted hash)
• SHA-1: 160-bit (KHÔNG AN TOÀN) • File integrity verification
• SHA-256: 256-bit (khuyến nghị) • Digital signatures
• SHA-3: 256/512-bit (mới nhất) • Blockchain mining
• BLAKE3: cực nhanh • HMAC (Hash-based Message Auth
Code)

Digital Signature - 4 Buoc
| Hash | Sign | Send | Verify |
| ---- | ---- | ---- | ------ |
Tạo message digest từ nội  Encrypt digest bằng  Gửi message + signature  Decrypt signature bằng
dung Private Key người gửi cho người nhận Public Key xác minh

PKI - Public Key Infrastructure
• CA (Certificate Authority): cấp phát chứng chỉ số
• Certificate: chứa Public Key + identity + CA signature
• CRL (Certificate Revocation List): danh sách thu hồi
• OCSP: kiểm tra trạng thái certificate online
• Chain of Trust: Root CA → Intermediate CA → End En(cid:113)ty

Hybrid Cryptography - Mã Hóa Lai
• Kết hợp ưu điểm Symmetric (nhanh) + Asymmetric (an toàn)
• TLS/SSL: RSA/ECDH trao đổi session key + AES mã hóa data
• PGP/GPG: mã hóa email
• SSH: kết nối remote an toàn
• IPSec: VPN encryption

6.3 VPN
Virtual Private Network

VPN la gi?
Tạo tunnel mã hóa qua mạng công cộng (Internet) để kết nối an toàn giữa các mạng hoặc người
dùng từ xa.
Vi du:
• Site-to-Site: kết nối 2 văn phòng
• Remote Access: nhân viên WFH truy cập LAN
• Client-to-Site: mobile/laptop kết nối VPN

VPN Types
| Site-to-Site VPN |     | Remote Access VPN |
| ---------------- | --- | ----------------- |
•  Kết nối 2 mạng LAN qua Internet •  Nhân viên từ xa kết nối LAN
| •  Router/Firewall hai đầu |     | •  VPN client trên laptop/phone |
| -------------------------- | --- | ------------------------------- |
•  Luôn bật (persistent tunnel) •  Kết nối khi cần (on-demand)
| •  VD: chi nhánh HN  | HCM | •  VD: WFH truy cập file server |
| -------------------- | --- | ------------------------------- |

IPSec - IP Security Protocol Suite
• Layer 3 VPN protocol
• AH (Authentication Header): integrity + authentication (không mã hóa)
• ESP (Encapsulating Security Payload): encryption + integrity + auth
• IKE (Internet Key Exchange): tự động trao đổi khóa
• SA (Security Association): thỏa thuận bảo mật giữa 2 bên

IPSec Modes
Transport Mode Tunnel Mode
• Mã hóa payload giữ nguyên IP header • Mã hóa toàn bộ IP packet thêm header
gốc mới
• Host-to-Host communication • Gateway-to-Gateway
• End-to-end encryption • Site-to-Site VPN
• VD: 2 server cùng mạng • VD: 2 router kết nối qua Internet

IKE - Internet Key Exchange (2 Phase)
| Phase 1 | Negotiate | Phase 2 | Data |
| ------- | --------- | ------- | ---- |
Thiết lập ISAKMP SA  Thương lượng thuật toán  Thiết lập IPSec SA cho  Truyền dữ liệu mã hóa
| tunnel bảo mật | mã hóa, hash, auth | data tunnel | qua tunnel |
| -------------- | ------------------ | ----------- | ---------- |

SSL/TLS VPN vs IPSec VPN
• SSL/TLS VPN: Layer 7, dễ triển khai chỉ cần browser
• IPSec VPN: Layer 3, bảo mật hơn nhưng cần client
• SSL VPN qua firewall dễ (port 443)
• IPSec hỗ trợ all traffic, SSL chủ yếu web
• Clients: OpenVPN, Cisco AnyConnect, GlobalProtect

WireGuard - VPN The He Moi
• Mã nguồn mở chỉ ~4000 dòng code
• Nhanh hơn OpenVPN và IPSec
• Sử dụng ChaCha20, Curve25519, BLAKE2s
• Đơn giản cấu hình (public/private key pair)
• Hỗ trợ: Linux, Windows, macOS, iOS, Android
• Tích hợp trong Linux kernel từ 5.6+

So Sanh VPN Protocols
| Tieu Chi      | IPSec        | OpenVPN    | WireGuard | SSL VPN    |
| ------------- | ------------ | ---------- | --------- | ---------- |
| Layer         | Layer 3      | Layer 3    | Layer 3   | Layer 7    |
| Toc do        | Cao          | Trung binh | Rat cao   | Trung binh |
| Bao mat       | Cao          | Cao        | Cao       | Trung binh |
| De trien khai | Kho          | Trung binh | De        | De         |
| Use Case      | Site-to-Site | All        | Modern    | Remote     |

Thuc Hanh VPN Setup
Windows Server RRAS: Site-to-Site IPSec
OpenVPN: cài server trên Ubuntu
WireGuard: point-to-point tunnel
Kiem tra: Wireshark bắt encrypted traffic
Verify: ping, traceroute, route print

Post-Quantum Cryptography
| 2024 | CRYSTAL | 256-bit | 2030+ |
| ---- | ------- | ------- | ----- |
S
NIST phê duyệt PQC Kyber + Dilithium AES-256 vẫn an toàn Quantum threat trở nên
thực tế

Tom Tat Bai Hoc
✓ Symmetric (AES): nhanh, dùng mã hóa data
✓ Asymmetric (RSA): an toàn, dùng key exchange
✓ Hash: SHA-256/SHA-3 + Digital Signature
✓ PKI: CA, Certificate, Chain of Trust
✓ IPSec: AH + ESP, Transport/Tunnel mode, IKE 2-phase
✓ VPN: Site-to-Site, Remote Access, WireGuard là trend

Cau hoi thao luan
Tại sao cần Hybrid Cryptography thay vì dùng 1 loại?
So sánh IPSec VPN và SSL/TLS VPN: cái nào tốt hơn?
WireGuard có thay thế OpenVPN không? Lợi ích & nhược điểm?
Post-Quantum Cryptography ảnh hưởng gì đến VPN?

Thank You!
Bai tiep theo: Firewall & IDS/IPS
Quan tri mang & An toan thong tin