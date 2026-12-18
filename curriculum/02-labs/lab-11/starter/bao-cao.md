# Báo cáo LAB-11 — RAG có trích dẫn

Họ tên: … · MSSV: … · Nhóm đồ án: …
Số test bắt buộc đạt (`LAB_TARGET=starter python -m pytest tests/test_lab11.py -q`): …/35
Nhiệm vụ 4 (tuỳ chọn): …/4

Mỗi câu tối đa khoảng 8 dòng hoặc một bảng. Mọi số liệu phải do hàm của bạn tính ra; dán mã đã dùng vào phụ lục.

## Câu 1 — Bảng thí nghiệm (CLO6 · Bloom 3)
Kho: `du_lieu/kho/`; bộ câu hỏi: `du_lieu/cau_hoi_vang.json`. Ngưỡng dùng cho cột "chặn": `NhungTuiAmTiet` = …, `NhungHashing` = … (lấy từ câu 3).
"Số chunk LT" là `so_chunk_ly_thuyet(479, s, o)` cho tệp dài nhất `nghi-phep.md`; "Chunk thực" là số chunk của riêng tệp đó.

| Embedding | `chunk_size` | `chunk_overlap` | $k$ | Tổng số chunk | Chunk LT / thực (`nghi-phep.md`) | Hit@k (/6) | MRR | Câu ngoài phạm vi bị chặn (/2) | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| `NhungTuiAmTiet` | 200 | 40 | 1 | | | | | | |
| `NhungTuiAmTiet` | 200 | 40 | 3 | | | | | | |
| `NhungTuiAmTiet` | 100 | 0 | 1 | | | | | | |
| `NhungTuiAmTiet` | 100 | 0 | 3 | | | | | | |
| `NhungTuiAmTiet` | 60 | 20 | 1 | | | | | | |
| `NhungTuiAmTiet` | 60 | 20 | 3 | | | | | | |
| `NhungTuiAmTiet` | … | … | 1 | | | | | | |
| `NhungTuiAmTiet` | … | … | 3 | | | | | | |
| `NhungHashing` | (lặp lại các cấu hình trên) | | | | | | | | |

Nhận xét ngắn (vì sao số chunk thực khác số chunk lý thuyết; cấu hình nào tốt nhất theo Hit@k và MRR):

## Câu 2 — Câu Q2 và chunk overlap (CLO6 · Bloom 4)
Các chunk của `nghi-phep.md` ở $(100, 0)$ và $(100, 20)$ (in `page_content`):

```text
(dán ở đây)
```

Q2 có trúng không, vì sao; tăng overlap có cứu được không; nhận xét về cách gán nhãn:

## Câu 3 — Ngưỡng từ chối (CLO6 · Bloom 4)
Cấu hình $(200, 40)$.

| Câu | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 (ngoài) | Q8 (ngoài) |
|---|---|---|---|---|---|---|---|---|
| Điểm top-1 `NhungTuiAmTiet` | | | | | | | | |
| Điểm top-1 `NhungHashing` | | | | | | | | |

Ngưỡng chọn cho mỗi embedding và khoảng cách an toàn; ngưỡng của embedding này có dùng được cho embedding kia không; khoảng ngưỡng hợp lệ ở $(100, 0)$; khi đổi embedding hoặc cách chia đoạn cần làm gì:

## Câu 4 — Trích dẫn, từ chối và prompt injection (CLO6 · Bloom 4)
| Câu trả lời của LLM giả lập | `tra_loi` | `trich_dan` | `nguon` | `goi_llm` |
|---|---|---|---|---|
| Ví dụ 5, câu 1 (trích `[1]`) | | | | |
| Ví dụ 5, câu 2 (trích `[3]`) | | | | |
| Ví dụ 5, câu 3 (không trích) | | | | |
| Câu bịa có trích `[1]` (tự viết) | | | | |
| Q7 với ngưỡng đã chọn | | | | |

Kiểu lỗi `kiem_trich_dan` không bắt được; kịch bản indirect prompt injection và cách giảm thiểu:

## Câu 5 — Chốt cấu hình (CLO6 · Bloom 6)
| Tham số | Kho mẫu | Đồ án của nhóm (dự kiến) |
|---|---|---|
| `chunk_size`, `chunk_overlap` | | |
| $k$ | | |
| Ngưỡng | | |
| Embedding | | |
| Metadata giữ lại | | |
| Dữ liệu có được gửi ra API ngoài không | | |

Lý giải (dẫn số liệu câu 1–3):

## Câu 6 (tuỳ chọn, không chấm)
…

## Phụ lục — mã đã dùng
```python
# dán mã lập bảng câu 1, câu 3, câu 4
```
