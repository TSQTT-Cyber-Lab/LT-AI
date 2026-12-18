# Phiếu phân tích LAB-09 — <Họ tên> — <Mã SV>

Đầu ra notebook demo: [ ] có (dùng cho câu 1d, 2c)  [ ] không có
Trợ lý AI đã dùng (nếu có) và nội dung được hỗ trợ: ...

## Câu 1 — Số tham số LoRA (CLO4 · Bloom 3)
(a)
| `r` | `q,v` | % | 4 lớp attention | % | 7 lớp | % |
|---|---|---|---|---|---|---|
| 8 | | | | | | |
| 16 | | | | | | |
| 32 | | | | | | |

(b)
| `r` | `lora_alpha` | `lora_alpha/r` | `lora_alpha/sqrt(r)` |
|---|---|---|---|
| 8 | 16 | | |
| 32 | 16 | | |
| 16 | 32 | | |

(c) ...

(d) Số tham số huấn luyện in ra: ... ; hàm của tôi: ... ; nhận xét: ...

## Câu 2 — Bộ nhớ trọng số (CLO4 · Bloom 3)
(a)
| Chế độ | Toàn bộ theo chế độ (GB) | Giữ embedding 16-bit (GB) |
|---|---|---|
| `bf16` | | — |
| `fp16` | | — |
| `4bit` | | — |
| `4bit+hs` | | |
| `4bit+dq` | | |

(b) Mô hình $7 \times 10^9$ tham số: `bf16` ... GB; `4bit` ... GB; `4bit+dq` ... GB. Nhận xét với GPU 16 GB: ...

(c) `get_memory_footprint()`: ... GB; ước lượng: ... GB; nhận xét: ...

(d) Hai lý do: ...

## Câu 3 — Đọc log DPO (CLO4 · Bloom 3)
(a)
| $\beta$ | loss | rewards/chosen | rewards/rejected | rewards/margins | rewards/accuracies |
|---|---|---|---|---|---|
| 0,1 | | | | | |
| 0,5 | | | | | |

Loss từng mẫu ($\beta = 0{,}1$): mẫu 1 ... ; mẫu 2 ... ; mẫu 3 ... ; mẫu 4 ...

(b) ...

(c) ...

(d) ...

## Câu 4 — Dữ liệu chỉ dẫn (CLO4 · Bloom 3)
(a)
| Dòng | Mã lỗi | Cách sửa |
|---|---|---|
| | | |

Dòng 22: ...

(b) Đề tài: ...

| Nhóm tình huống | Số mẫu | Ví dụ câu hỏi | Có phải mẫu từ chối |
|---|---|---|---|
| | | | |

Kết quả `thong_ke`: ...
`chia_train_val(..., seed=42)`: train ... mẫu, val ... mẫu.

(c)
```json
{"prompt": [...], "chosen": [...], "rejected": [...]}
```
Vì sao dữ liệu SFT không dùng thẳng cho DPO: ...

## Câu 5 — Phân tích đánh đổi (CLO4 · Bloom 4)
| Tiêu chí | (A) prompt few-shot 0,5B | (B) QLoRA 0,5B | (C) fine-tune toàn phần 0,5B | (D) QLoRA ~7B |
|---|---|---|---|---|
| Chi phí và tài nguyên | | | | |
| Bảo mật | | | | |
| Độ trễ | | | | |
| Chất lượng | | | | |

Kết luận có điều kiện: ...
Phần nên giải bằng cách khác ngoài fine-tune: ...
Chỗ là suy luận của tôi / chỗ cần đo: ...

## Phụ lục (tuỳ chọn) — đầu ra phần mở rộng
```text
...
```
