# Hướng dẫn A1 — Đánh giá quá trình · Lập trình AI (AI401)

*Công bố cho sinh viên từ buổi đầu tiên. Các mục có ghi `[Cần bổ sung ...]` sẽ được giảng viên điền và thông báo trước khi áp dụng.*

## 1. A1 là gì và chiếm bao nhiêu điểm
A1 chiếm **20%** điểm học phần (đề cương mục 7.1), gồm ba phần:

| Phần | Phần của điểm học phần | Bạn cần làm gì |
|---|---|---|
| Chuyên cần | 2% | Có mặt các buổi lý thuyết và thực hành; nộp lab đúng hạn |
| Bài thực hành (lab) | 12% | 13 lab ở các tuần 1–7 và 9–14; mỗi lab chấm 10 điểm |
| Quiz | 6% | 5 quiz ngắn ở tuần 3, 5, 7, 10, 13; mỗi quiz 10 điểm |

Công thức (mọi điểm trên thang 10):

$$
A1 = 0{,}1 \times \text{Chuyên cần} + 0{,}6 \times \text{Trung bình điểm lab} + 0{,}3 \times \text{Trung bình điểm quiz}
$$

Ví dụ: chuyên cần 9,28; trung bình lab 8,00; trung bình quiz 7,60 thì $A1 = 0{,}928 + 4{,}80 + 2{,}28 \approx 8{,}01$, đóng góp khoảng 1,60 điểm vào điểm học phần.

**Lưu ý:** lab đã giao mà không nộp được 0 điểm và vẫn tính vào trung bình; vắng quiz không phép được 0 điểm.

## 2. Lịch các bài đánh giá A1
| Tuần | Lab (nộp theo hạn của tuần) | Quiz | Nội dung quiz |
|---|---|---|---|
| 1 | Lab 1 — NumPy | | |
| 2 | Lab 2 — Pandas, làm sạch dữ liệu, EDA | | |
| 3 | Lab 3 — scikit-learn, cross-validation, chỉ số đánh giá | **Quiz 1** (10 phút đầu buổi thực hành) | Tuần 1–3 |
| 4 | Lab 4 — PyTorch, CNN | | |
| 5 | Lab 5 — Tokenization, embedding | **Quiz 2** (10 phút đầu buổi thực hành) | Tuần 4–5 |
| 6 | Lab 6 — Prompt, đầu ra JSON (làm theo cặp) | | |
| 7 | Lab 7 — Chiến lược giải mã | **Quiz 3** (cuối buổi thực hành) | Tuần 6–7 |
| 8 | *(Giữa kỳ A2, không có lab)* | | |
| 9 | Lab 9 — LoRA/QLoRA, DPO, dữ liệu chỉ dẫn | | |
| 10 | Lab 10 — LLM cục bộ, FastAPI | **Quiz 4** (cuối buổi lý thuyết, hoặc trên LMS nếu giảng viên thông báo) | Tuần 9–10 |
| 11 | Lab 11 — RAG có trích dẫn | | |
| 12 | Lab 12 — Đánh giá RAG, chat memory | | |
| 13 | Lab 13 — Agent, MCP | **Quiz 5** (10 phút đầu buổi lý thuyết) | Tuần 11–13 |
| 14 | Lab 14 — Guardrails, Docker, Evals | | |
| 15 | *(Bảo vệ đồ án A3, không có lab)* | | |

Thời điểm quiz lấy theo kế hoạch lên lớp của từng bài giảng; giảng viên có thể điều chỉnh và sẽ báo trước.

## 3. Bài thực hành được chấm thế nào
Mỗi lab có tệp `README.md` gồm đề bài, sản phẩm nộp và bảng tiêu chí chấm 10 điểm. Theo đề cương mục 7.3, 60% điểm dựa vào test tự động, 40% dựa vào chất lượng mã và báo cáo:

| Tiêu chí | Điểm | Chấm dựa trên |
|---|---|---|
| A. Tính đúng đắn | 6,0 | Số test tự động bắt buộc mà bài của bạn vượt qua |
| B. Chất lượng mã | 2,0 | Đọc mã: không sửa dữ liệu đầu vào, xử lý trường hợp biên, tên và chú thích rõ, không có khoá API |
| C. Báo cáo / notebook | 2,0 | Đủ các câu, số liệu do mã của bạn tính, lập luận có căn cứ |

- Chỉ phần **bắt buộc** được tính điểm; nhiệm vụ tuỳ chọn không cộng vào 10 điểm.
- Trước khi nộp, tự chạy bộ test theo lệnh ghi ở mục "Sản phẩm nộp" của README (ví dụ `LAB_TARGET=starter python -m pytest tests/test_lab06.py -q`).
- Bài lỗi khi import (chạy không được) gần như mất trọn tiêu chí A và B.

## 4. Quiz
- 5 câu trắc nghiệm một đáp án, mỗi câu 2,0 điểm, làm trong 10 phút; câu sai không bị trừ điểm.
- Làm cá nhân, không dùng tài liệu, không dùng điện thoại, máy tính có mạng hay trợ lý AI.
- Câu hỏi bám câu hỏi ôn tập và mục "Lỗi thường gặp" của các bài giảng trong phạm vi quiz; một số câu cần tính nhanh (ví dụ Precision/Recall, top-p, Hit@k, p95) với số liệu nhỏ.
- Vắng có phép: [Cần bổ sung tài liệu: quy định làm bù hoặc miễn quiz]. Liên hệ giảng viên ngay khi biết sẽ vắng.

## 5. Quy định nộp bài, dùng AI và liêm chính học thuật
**Nộp bài.** Lab nộp qua kho mã/hệ thống lớp theo hạn của tuần (đề cương mục 9). Kênh nộp, cách đặt tên tệp và hạn nộp cụ thể: [Cần bổ sung tài liệu: kênh nộp, quy ước tên tệp và hạn nộp của từng lab]. Nộp trễ bị trừ điểm theo mức giảng viên công bố ở buổi đầu: [Cần bổ sung tài liệu: mức trừ điểm nộp trễ].

**Không nộp:** khoá API, tệp `.env`, thư mục `tests/`, `__pycache__/`, dữ liệu cá nhân thật. Dùng dữ liệu giả lập hoặc đã ẩn danh khi gửi prompt tới dịch vụ bên ngoài (đề cương mục 9).

**Dùng trợ lý AI.** Bạn **được** dùng trợ lý AI khi làm lab, với điều kiện ghi rõ công cụ và nội dung được hỗ trợ; bạn chịu trách nhiệm hiểu và giải thích được mã nộp (đề cương mục 9). Giảng viên có thể yêu cầu bạn giải thích một đoạn mã bất kỳ. **Không** dùng trợ lý AI trong quiz, trong bài giữa kỳ A2 và trong vấn đáp đồ án. Thêm mục sau vào cuối `bao-cao.md` hoặc notebook của mỗi lab:

```
## Khai báo sử dụng trợ lý AI
- Công cụ đã dùng (tên, phiên bản nếu biết): ... / Không dùng
- Dùng cho phần nào (nhiệm vụ, hàm, câu báo cáo): ...
- Nội dung được hỗ trợ (gợi ý ý tưởng, sửa lỗi, viết mã mẫu, sửa câu chữ, ...): ...
- Phần tôi tự kiểm tra lại và đã chỉnh sửa: ...
```

**Liêm chính học thuật.** Không sao chép mã hoặc báo cáo của người khác; mọi nguồn tham khảo phải ghi rõ (đề cương mục 9). Với lab làm theo cặp (Lab 6), ghi họ tên và mã sinh viên của cả hai người; cách tính điểm cá nhân cho bài làm theo cặp: [Cần bổ sung tài liệu: quy định của giảng viên].

## 6. Chuyên cần
Đề cương tính 2% cho "tham gia và nộp lab đúng hạn"; điều kiện dự thi theo quy chế của trường [Cần bổ sung tài liệu: quy định chuyên cần và điều kiện dự thi]. Cách tính điểm chuyên cần cụ thể sẽ được giảng viên công bố ở buổi đầu.
