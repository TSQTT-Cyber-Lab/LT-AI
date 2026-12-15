# Mẫu bộ hồ sơ đánh giá (A1 / A2 / A3)

Mỗi thành phần là một thư mục `curriculum/03-assessments/<A?>/` gồm 4 file:

## de-bai.md
```
# {TRƯỜNG} — {KHOA}
## ĐỀ {KIỂM TRA GIỮA KỲ | THI KẾT THÚC HỌC PHẦN | ...} — Đề số 1
Học phần: … · Thời gian: … phút · Hình thức: … · Được/Không được sử dụng tài liệu

**C1** (2,0 điểm — CLO1) …
**C2** (3,0 điểm — CLO2) …
```

## dap-an.md
```
## Đáp án & hướng dẫn chấm — Đề số 1
**C1** (2,0đ)
- Ý a: … (0,5đ)
- Ý b: … (1,5đ)
```

## rubric.md
Rubric phân tích cho câu/nhiệm vụ mở: tiêu chí × 4 mức (Giỏi / Khá / Đạt / Chưa đạt), mỗi ô mô tả hành vi quan sát được.

## spec.json — Ma trận đặc tả (bắt buộc, tổng 10 điểm)
```json
{
  "component": "A2",
  "form": "Thi viết tự luận",
  "duration_minutes": 90,
  "total_points": 10,
  "items": [
    {"id": "C1", "clo": "CLO1", "bloom": 2, "points": 2.0, "topic": "…", "source": "S03"},
    {"id": "C2", "clo": "CLO2", "bloom": 3, "points": 3.0, "topic": "…", "source": "S05"}
  ]
}
```

### Gợi ý theo thành phần
| | A1 – Quá trình | A2 – Giữa kỳ | A3 – Cuối kỳ |
|---|---|---|---|
| Mục đích | Theo dõi, phản hồi thường xuyên | Kiểm tra nửa đầu học phần | Tổng kết toàn bộ CLO |
| Công cụ | Quiz tuần, phiếu chấm lab, chuyên cần có tiêu chí | Bài kiểm tra / thực hành có giới hạn thời gian | Thi viết / đồ án / tiểu luận + vấn đáp |
| `items` | Mỗi công cụ là 1 item (Q1, L1, CC…) | Mỗi câu là 1 item | Mỗi câu / nhiệm vụ đồ án là 1 item |
| Bloom | 1–3 | 2–4 | 2–6, bắt buộc có ≥4 cho CLO bậc cao |
