# Đáp án — A2 Phần 3 (3,0 điểm)

## Câu 3a (1,0 điểm)
- Đầu ra bước 1: `Số tiền: 850.000 VND; Thời gian: 14:05 ngày 14/11; Nội dung: tiền điện tháng 10` (văn bản thường, không phải JSON).
- Đầu ra bước 2: `{"so_tien_vnd": "850000", "thoi_gian": "14:05", "noi_dung": "tiền điện tháng 10"}`.
- Bước gây lỗi: **bước 2**. Thông báo: `Sai kiểu tại so_tien_vnd` (vì giá trị là chuỗi, không phải số nguyên).
- Loại lỗi: **kiểu dữ liệu**. JSON đã parse được và đủ khóa, chỉ sai kiểu.
- Thang chấm: đúng bước 0,4; đúng thông báo 0,3; đúng loại lỗi 0,3.

## Câu 3b (0,75 điểm; Bloom 3)
- `kiem_tra_json({"so_tien_vnd": 850000, "thoi_gian": "14:05"}, SCHEMA_A2)` báo `Thiếu khóa: noi_dung`.
- Phản hồi mẫu: "Đầu ra thiếu khóa noi_dung. Bổ sung khóa noi_dung là chuỗi (ví dụ: tiền điện tháng 10) rồi trả lại JSON đủ ba khóa."
- Thang chấm: đúng thông báo lỗi 0,3; phản hồi nêu đúng khóa thiếu và cách sửa 0,45.

## Câu 3c (1,0 điểm)
Tính softmax: exp(z_i) / Σ exp(z_j).

| Token | Cấu hình 1 (T=1,0; top-k=4) | Cấu hình 2 (T=0,5; top-k=2) |
|---|---|---|
| A | 0,6095 | 0,8808 |
| B | 0,2242 | 0,1192 |
| C | 0,1360 | — (bị loại bởi top-k) |
| D | 0,0303 | — (bị loại bởi top-k) |

- Khác biệt: cấu hình 2 làm phân phối nhọn hơn (T nhỏ) và chỉ giữ hai token cao nhất (top-k=2), nên xác suất của A tăng từ 0,61 lên 0,88.
- Token có xác suất cao nhất: **A** ở cả hai cấu hình.
- Thang chấm: đúng số cấu hình 1 là 0,4; đúng cấu hình 2 là 0,4; nêu đúng khác biệt 0,2.
- Chấp nhận sai số làm tròn ở chữ số thứ tư.

## Câu 3d (0,25 điểm)
Đặt vòng phản hồi sau bước 2, vì đó là bước sinh JSON và có thể sai kiểu; thông báo lỗi của kiểm tra JSON được đưa vào prompt của bước kế tiếp. Chấp nhận các cách diễn đạt tương đương nêu được cả hai ý này.
