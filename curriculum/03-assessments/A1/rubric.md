# Rubric A1 — Đánh giá quá trình (AI401)

Tệp này gom các tiêu chí chấm của A1 vào một chỗ: rubric chung cho 13 bài thực hành (mục 2), tiêu chí chuyên cần (mục 3), quy tắc chấm quiz (mục 4) và cách xử lý các trường hợp đặc biệt (mục 5). Căn cứ: đề cương mục 7.1, 7.3, 9 và mục 6 của README từng lab. Điểm nào đề cương không quy định được ghi là **đề xuất** hoặc `[Cần bổ sung tài liệu: ...]`, kèm câu hỏi cho giảng viên trong `README.md`.

## 1. Cấu trúc A1 (nhắc lại)
| Công cụ | Mã | Phần của điểm học phần | Thang | Quy về A1 |
|---|---|---|---|---|
| Chuyên cần | CC | 2% | 10 | × 0,1 |
| Bài thực hành (13 lab) | L01 … L14 | 12% | mỗi lab 10, lấy trung bình | × 0,6 |
| Quiz (5 lần) | Q1 … Q5 | 6% | mỗi quiz 10, lấy trung bình | × 0,3 |

## 2. Rubric chung cho bài thực hành
Đề cương mục 7.3: "mỗi lab chấm 10 điểm: chạy đúng test tự động 60%, chất lượng mã và nhận xét 40%". Các README đã cụ thể hoá thành ba tiêu chí, bốn mức như sau (chỉ tính phần bắt buộc; nhiệm vụ tuỳ chọn không nằm trong 10 điểm):

| Tiêu chí | Giỏi (100% điểm tiêu chí) | Khá (75%) | Đạt (50%) | Chưa đạt (0–25%) | Điểm |
|---|---|---|---|---|---|
| **A. Tính đúng đắn** — test tự động bắt buộc, chạy với `LAB_TARGET` trỏ tới bài nộp (6,0) | Đạt toàn bộ test bắt buộc | Đạt từ khoảng 75% đến dưới 100% số test (ngưỡng cụ thể ở bảng 2.1) | Đạt từ khoảng 50% đến dưới 75% số test | Đạt dưới khoảng 50% số test, hoặc mã lỗi khi import | 6,0 / 4,5 / 3,0 / 0–1,5 |
| **B. Chất lượng mã** (2,0) | Không sửa đầu vào; xử lý trường hợp biên và tham số sai theo đề; dùng lại hàm đã viết thay vì chép công thức; tên, docstring, chú thích rõ; ghi phần cải biên từ bài giảng; không có khoá API trong mã | Đúng kết quả nhưng thiếu một trường hợp biên, hoặc thiếu chú thích/docstring ở một hàm, hoặc thiếu ghi nguồn cải biên | Chạy được nhưng có lỗi thiết kế nêu trong README của lab (ví dụ rò rỉ dữ liệu khi CV ở L03, dùng thống kê của tập test ở L02, chép lặp công thức, sửa đầu vào ở một hàm) | Lỗi khi import, không chạy được, sai kiểu đầu vào/đầu ra; riêng L06: có khoá API trong mã (xem 5.4) | 2,0 / 1,5 / 1,0 / 0–0,5 |
| **C. Báo cáo / notebook** (2,0) | Đủ các câu bắt buộc; số liệu do mã tính và khớp lần chạy; lập luận có căn cứ (số liệu, nguồn đã học) | Đủ các câu nhưng một câu thiếu căn cứ hoặc số liệu | Làm được khoảng một nửa đến ba phần tư số câu, hoặc chỉ dán số liệu không phân tích | Thiếu phần lớn số câu, không nộp, hoặc sửa tay số liệu cho "đẹp" | 2,0 / 1,5 / 1,0 / 0–0,5 |

Tổng điểm lab = A + B + C, làm tròn đến 0,5 (theo README các lab). Mô tả chi tiết từng ô cho từng lab nằm trong README của lab đó; khi README và bảng chung khác nhau, **README của lab được ưu tiên** vì gắn với đề cụ thể.

### 2.1 Ngưỡng số test của tiêu chí A theo từng lab (trích từ README mục 6)
| Lab | CLO (Bloom) chấm trong lab | Số test bắt buộc | Giỏi | Khá | Đạt | Chưa đạt | Tình trạng |
|---|---|---|---|---|---|---|---|
| L01 | CLO2 (3); CLO1 (2) ở báo cáo | 21 | 21 | 16–20 | 11–15 | 0–10 | Chờ giảng viên (LAB-01 `blocked`) |
| L02 | CLO2 (3) | 19 | 19 | 15–18 | 10–14 | 0–9 | Đã duyệt |
| L03 | CLO2 (3); CLO1 (2) qua `diagnose_fit` | 23 | 23 | 17–22 | 12–16 | 0–11 | Chờ giảng viên (LAB-03 `blocked`) |
| L04 | CLO2 (3); CLO1 (2) ở nhận xét đường cong | 26 | 26 | 20–25 | 13–19 | 0–12 | Chờ giảng viên (LAB-04 `blocked`) |
| L05 | CLO1 (2) | 40 | 40 | 32–39 | 24–31 | 0–23 | Chờ giảng viên (LAB-05 `needs_revision`, thang tiêu chí A đang được xem lại) |
| L06 | CLO3 (3) | 32 | 32 | 24–31 | 16–23 | 0–15 | Đã duyệt; làm theo cặp |
| L07 | CLO3 (3) | 33 | 33 | 25–32 | 17–24 | 0–16 | Đã duyệt |
| L09 | CLO4 (3); Bloom 4 ở phiếu câu 5 | 33 | 33 | 25–32 | 17–24 | 0–16 | Đã duyệt |
| L10 | CLO4 (3–4); CLO6 (3) | 37 | 37 | 28–36 | 19–27 | 0–18 | Đã duyệt |
| L11 | CLO6 (3); báo cáo đến Bloom 6 | 35 | 35 | 27–34 | 18–26 | 0–17 | Đã duyệt |
| L12 | CLO5 (3–5); CLO6 (3) | 45 | 45 | 34–44 | 23–33 | 0–22 | Đã duyệt |
| L13 | CLO6 (3); CLO5 (3–5) | 33 | 33 | 25–32 | 17–24 | 0–16 | Đã duyệt |
| L14 | CLO6 (3); CLO5 (3–5) | 34 | 34 | 26–33 | 17–25 | 0–16 | Đã duyệt |

README không quy định cách chọn điểm cụ thể trong khoảng 0–1,5 của mức Chưa đạt [Cần bổ sung tài liệu: cách chấm trong mức Chưa đạt của tiêu chí A]. Đề xuất: 1,5 nếu đạt từ 25% số test, 0 nếu dưới 25% hoặc lỗi import.

### 2.2 Phương án thay thế: tiêu chí A theo tỉ lệ (chờ giảng viên chọn)
Thang theo dải ở bảng 2.1 làm một test trượt mất 1,5 điểm (README LAB-09 mục 8, câu 3). Phương án theo tỉ lệ:

$$
A = 6{,}0 \times \frac{\text{số test bắt buộc đạt}}{\text{tổng số test bắt buộc}}, \quad \text{làm tròn đến 0,25}
$$

Ví dụ L09 đạt 30/33 test: theo dải được 4,5; theo tỉ lệ $6{,}0 \times 30/33 = 5{,}45 \to 5{,}5$. Hiện **tất cả README dùng thang theo dải**; nếu giảng viên chọn tỉ lệ, áp dụng thống nhất cho cả 13 lab và sửa mục 6 của README (việc này thuộc các hạng mục LAB, không thuộc A1).

## 3. Tiêu chí chuyên cần (CC) — đề xuất, chờ giảng viên duyệt
Đề cương mục 7.3 ghi chuyên cần 2% gồm "tham gia và nộp lab đúng hạn" và mục 9 dẫn điều kiện dự thi theo quy chế trường [Cần bổ sung tài liệu: quy định chuyên cần và điều kiện dự thi của trường]. Cho đến khi có quy chế, đề xuất:

| Thành phần | Cách tính | Điểm tối đa |
|---|---|---|
| Có mặt | 5 × (số buổi có mặt / 30 buổi LT + TH) | 5,0 |
| Nộp lab đúng hạn | 5 × (số lab nộp đúng hạn / $n$ lab đã giao) | 5,0 |

Ghi chú:
- Đi muộn, về sớm, vắng có phép: [Cần bổ sung tài liệu: quy định của trường].
- Nộp trễ đã bị tính ở phần "nộp đúng hạn" của CC; nếu thêm mức trừ điểm trễ vào điểm lab (đề cương mục 9) thì sinh viên bị trừ hai lần cho cùng một lần trễ. Cần giảng viên chọn một trong hai cơ chế, hoặc xác nhận cố ý giữ cả hai (câu hỏi 4 trong `README.md`).
- CC không đo CLO nào; không dùng CC khi tính mức đạt CLO (trong `spec.json`, item CC có `measures_clo: false`).

## 4. Quy tắc chấm quiz
- 5 câu trắc nghiệm một đáp án, mỗi câu 2,0 điểm; đúng được 2,0, sai, bỏ trống hoặc chọn từ hai phương án trở lên được 0. Không có điểm thành phần.
- Hai mã đề A và B cùng ma trận đặc tả; điểm hai mã đề tương đương, không quy đổi.
- Thống kê câu sai nhiều nhất của Quiz 1–3 để chữa ở buổi ôn tập tuần 8 (bài giảng tuần 8, mục 9).
- Hình thức tổ chức (giấy hay LMS) do giảng viên chọn; bài giảng tuần 10 nêu khả năng chuyển Quiz 4 lên LMS ngoài giờ. Nếu làm trên LMS ngoài giờ, điều kiện "không dùng tài liệu, không dùng trợ lý AI" khó giám sát [Cần bổ sung tài liệu: quy định tổ chức quiz trực tuyến của học phần].

## 5. Trường hợp đặc biệt
### 5.1 Bài làm theo cặp (L06)
Đề cương tuần 6 ghi "thực hành theo cặp"; README LAB-06 yêu cầu ghi tên cả hai người trong `bao-cao.md` nhưng chưa quy định cách tính điểm [Cần bổ sung tài liệu: cách tính điểm cá nhân cho bài làm theo cặp]. Đề xuất mặc định: hai người cùng điểm A và B (cùng mã nguồn); điểm C có thể khác nhau nếu giảng viên hỏi ngắn từng người về báo cáo. Cần giảng viên xác nhận (câu hỏi 3 trong `README.md`).

### 5.2 Sử dụng trợ lý AI
Theo đề cương mục 9: được dùng trợ lý AI khi làm lab, với điều kiện ghi rõ công cụ và nội dung được hỗ trợ; sinh viên chịu trách nhiệm hiểu và giải thích được mã nộp. Khi chấm:
- Bài dùng AI mà **có** khai báo (theo mẫu ở `huong-dan-sinh-vien.md` mục 5): chấm bình thường theo rubric.
- Bài dùng AI mà **không** khai báo, hoặc sinh viên không giải thích được mã khi giảng viên hỏi: [Cần bổ sung tài liệu: chế tài của học phần/trường]. Đề cương chỉ nêu yêu cầu, chưa nêu mức xử lý.
- Quiz: làm cá nhân, không dùng tài liệu (bài giảng tuần 3, mục 9 ghi cho Quiz 1); đề xuất áp dụng cùng quy định, kèm không dùng trợ lý AI, cho Quiz 2–5.

### 5.3 Liêm chính học thuật
Đề cương mục 9: không sao chép mã hoặc báo cáo của người khác; mọi nguồn tham khảo phải ghi rõ. Hai bài nộp trùng nhau bất thường (ngoài phần mã khởi đầu cho sẵn): [Cần bổ sung tài liệu: quy trình xử lý vi phạm liêm chính của trường].

### 5.4 Bảo mật khi nộp bài
Đề cương mục 9 và README các lab: không nộp khoá API, tệp `.env`; không đưa dữ liệu cá nhân thật vào prompt gửi dịch vụ bên ngoài. Bài có khoá API trong mã: README L06 xếp tiêu chí B ở mức Chưa đạt; README L10–L14 coi "không có khoá API trong mã" là điều kiện của mức Giỏi. Đề xuất áp dụng thống nhất như L06 cho mọi lab (câu hỏi 9 trong `README.md`).
