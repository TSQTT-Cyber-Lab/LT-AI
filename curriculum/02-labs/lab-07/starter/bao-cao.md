# Báo cáo LAB-07 — <Họ tên> — <Mã SV>

Phần B: [ ] tự chạy trên ............ (Colab / máy cá nhân)  [ ] phân tích đầu ra do giảng viên cung cấp

## Câu 1 — Bảng phân phối (4 chữ số thập phân)

| Cấu hình | bún cá | nem nướng | bánh căn | yến sào | phở | pizza |
|---|---|---|---|---|---|---|
| $T = 1$ | | | | | | |
| (a) $T = 0{,}7$ | | | | | | |
| (b) top-k = 3 | | | | | | |
| (c) top-p = 0,7 | | | | | | |
| (d) top-k = 4, top-p = 0,9 | | | | | | |
| (e) penalty 1,3 (bún cá, pizza), $T = 1$ | | | | | | |

Tần suất 1000 lần lấy mẫu cấu hình (d), `seed=2026`: ...
So với lý thuyết: ...
Greedy trước / sau khi phạt (e): ...

## Câu 2 — Top-p tính trên phân phối nào?
...

## Câu 3 — Mô hình bigram và repetition_penalty
- penalty 1,0: ...
- penalty 1,2: ...
- Giải thích bước 3: ...
- Nếu không tính prompt: ...
- Rủi ro khi penalty quá cao: ...

## Câu 4 — Phần B
(a) Tham số mặc định của mô hình: ...

(b)
| Chiến lược | penalty | Đa dạng giữa 2 seed | Mức lặp | Bám prompt | Độ dài | Nhận xét |
|---|---|---|---|---|---|---|
| Greedy | 1,0 | | | | | |
| Greedy | 1,2 | | | | | |
| Beam (4) | 1,0 | | | | | |
| Beam (4) | 1,2 | | | | | |
| Sampling | 1,0 | | | | | |
| Sampling | 1,2 | | | | | |

(c) Lô đệm phải / đệm trái: ...

## Câu 5 — Chọn cấu hình theo tác vụ
(a) ...
(b) ...
(c) ...

## Phụ lục — Đầu ra nguyên văn của Phần B
```text

```

## Công cụ AI đã dùng (nếu có)
...
