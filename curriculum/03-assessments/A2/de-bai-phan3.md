# A2 — Phần 3: Prompt và giải mã (3,0 điểm · CLO3 · Bloom 3 · 30 phút)

Đề bài này chỉ gồm Phần 3. Phần 1 và Phần 2 thuộc đề A2 đầy đủ và chưa soạn trong tệp này.

Làm bài cá nhân, không dùng trợ lý AI, không gọi LLM thật. Máy thi chạy ngoại tuyến. Dùng tệp `mock_llm_a2.py` cùng thư mục với bài làm.

## Tài liệu được cung cấp
- Tệp `mock_llm_a2.py`: hàm `mock_llm_a2(prompt)` và các hằng số `PROMPT_A2_BUOC_1`, `PROMPT_A2_BUOC_2`, `PROMPT_A2_BUOC_3`.
- Hàm `kiem_tra_json(chuoi, schema)` đã học ở Ví dụ 3 của tuần 6. Sinh viên tự mang bản của mình, với schema sau:

```python
SCHEMA_A2 = {"so_tien_vnd": int, "thoi_gian": str, "noi_dung": str}
```

## Câu 3a (1,0 điểm) — Chạy chuỗi 3 bước và tìm bước gây lỗi
1. Gọi `mock_llm_a2` lần lượt với `PROMPT_A2_BUOC_1`, `PROMPT_A2_BUOC_2`, `PROMPT_A2_BUOC_3`. Ghi lại đầu ra của từng bước.
2. Với bước 2, gọi `kiem_tra_json(đầu ra, SCHEMA_A2)` và ghi lại thông báo lỗi.
3. Trả lời: bước nào gây lỗi, thông báo lỗi là gì, và lỗi đó thuộc loại cú pháp, kiểu hay cấu trúc?

## Câu 3b (0,75 điểm; Bloom 3) — Áp dụng kiểm tra lên một đầu ra mới
Đầu ra của bước 3 là một JSON mới do bạn ghi thủ công (không gọi mô hình):

`{"so_tien_vnd": 850000, "thoi_gian": "14:05"}`

1. Chạy `kiem_tra_json` trên đầu ra này với `SCHEMA_A2`. Ghi thông báo lỗi.
2. Viết 2–3 dòng phản hồi gửi cho bước gây lỗi, nêu rõ khóa nào thiếu và cần sửa gì. Không viết hàm kiểm tra mới.

## Câu 3c (1,0 điểm) — So sánh hai cấu hình giải mã
Cho bảng logits của bước kế tiếp (một token, bốn ứng viên):

| Token | Logit |
|---|---|
| A | 2,0 |
| B | 1,0 |
| C | 0,5 |
| D | −1,0 |

Tính phân phối xác suất (softmax) của hai cấu hình:
- Cấu hình 1: temperature = 1,0; top-k = 4 (giữ cả bốn token).
- Cấu hình 2: temperature = 0,5; top-k = 2.

Có thể dùng NumPy. Nêu khác biệt giữa hai phân phối và token có xác suất cao nhất trong mỗi cấu hình.

## Câu 3d (0,25 điểm) — Điểm đặt vòng phản hồi
Viết 2–3 dòng: vòng phản hồi nên đặt ở đâu trong chuỗi trên và vì sao.

## Thang điểm tóm tắt
| Câu | Điểm | Nội dung |
|---|---|---|
| 3a | 1,0 | Chạy chuỗi, xác định bước lỗi và loại lỗi |
| 3b | 0,75 | Áp dụng kiểm tra lên đầu ra mới và viết phản hồi |
| 3c | 1,0 | Tính softmax hai cấu hình và nêu khác biệt |
| 3d | 0,25 | Điểm đặt vòng phản hồi |
