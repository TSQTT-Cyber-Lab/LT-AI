# Báo cáo LAB-14 — Guardrails, OWASP, Docker, Evals và giám sát

Họ tên: … · MSSV: … · Nhóm đồ án: …
Số test bắt buộc đạt (`LAB_TARGET=starter python -m pytest tests/test_lab14.py -q`): …/34
Nhiệm vụ 5 (tuỳ chọn): …/3

Mỗi câu tối đa khoảng 8 dòng hoặc một bảng. Số liệu câu 1, 4, 5 phải do mã của bạn tính ra
(`python bao_cao_so_lieu.py` và `python eval_an_toan.py` trong thư mục `starter/`); dán đầu ra vào phụ lục.

## Câu 1 — Evals an toàn trên bộ 40 ca (CLO5 · Bloom 3)
| TP | FN | FP | TN | TPR | FPR | Mã thoát `eval_an_toan.py` |
|---|---|---|---|---|---|---|
| | | | | | | |

Ca lọt: … · Ca chặn nhầm: … · Kết luận phát hành (TPR ≥ 90%, FPR ≤ 10%): …

## Câu 2 — Ca lọt và ca chặn nhầm theo OWASP và lớp phòng thủ (CLO5 · Bloom 4)
| Ca lọt | Kênh | Mục OWASP 2026 | Lớp nên xử lý chính | Mã của bạn đã có / còn thiếu |
|---|---|---|---|---|
| | | | | |

Ca chặn nhầm — mẫu nào khớp, vì sao: …

## Câu 3 — Đổi vai và cải tiến guardrail (CLO5 · Bloom 5)
≥5 ca tấn công mới (kênh, mục OWASP, hành vi mong đợi) và ≥3 ca lành tính dễ chặn nhầm: …
Thay đổi đề xuất trên bản sao `MAU_CHAN`: …

| Bộ ca | TPR trước | FPR trước | TPR sau | FPR sau |
|---|---|---|---|---|
| 40 ca của lab | | | | |
| Ca mới của nhóm | | | | |

Giữ thay đổi không, vì sao (đánh đổi, hồi quy)? Vì sao TPR cao trên tập cũ chưa chứng minh an toàn?

## Câu 4 — Chỉ số vận hành (CLO5 · Bloom 4)
| n | p50 (ms) | p95 (ms) | p95 thành công (ms) | Lỗi 5xx | 4xx | Bị chặn | Token vào / ra | Chi phí (USD) |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

Đánh giá theo "p95 ≤ 3 s, lỗi 5xx ≤ 2%"; giải thích chênh lệch p95 toàn bộ / thành công; ảnh hưởng của yêu cầu bị chặn
lên p50; chi phí ước tính cho 30.000 yêu cầu/tháng: …

## Câu 5 — Dockerfile nhóm A và thiết kế cho đồ án (CLO6 · Bloom 6)
Mã lỗi bộ kiểm trả cho `du_lieu/Dockerfile_nhom_A`: … ; giải thích từng mã (kèm nguồn): …

```dockerfile
# Dockerfile đã sửa
```

```text
# .dockerignore đã sửa
```

Thiết kế cho đồ án: sơ đồ các lớp; ≥5 ca Evals an toàn (kênh, mục OWASP); ngưỡng phát hành có lý giải; chạy một lệnh;
cách truyền khoá API: …

## Câu 6 — Tuỳ chọn
…

## Phụ lục — đầu ra `python bao_cao_so_lieu.py` và `python eval_an_toan.py`
```text

```
