# Ma trận đặc tả A1: CLO × công cụ × mức Bloom (AI401)

Căn cứ: `clo.json → assessments.A1` (CLO1–CLO6; tuần 1–7, 9–14; thành phần chuyên cần 2, bài thực hành 12, quiz 6), đề cương mục 7.2 (CLO nào được đo ở lab/quiz nào), mục 1 và mục 6 của README từng lab, `spec.json` của A1. Mức Bloom của CLO lấy từ `clo.json`: CLO1 = 2, CLO2 = 3, CLO3 = 3, CLO4 = 4, CLO5 = 5, CLO6 = 6.

## 1. Công cụ × CLO × Bloom

Ký hiệu: ● CLO chính của công cụ (dùng trong `spec.json → items[].clo`); ○ CLO phụ; số trong ô là mức Bloom được đo.

| Công cụ | Tuần | CLO1 (2) | CLO2 (3) | CLO3 (3) | CLO4 (4) | CLO5 (5) | CLO6 (6) | Minh chứng mức cao nhất |
|---|---|---|---|---|---|---|---|---|
| L01 | 1 | ○ 2 | ● 3 | | | | | Báo cáo CLO1; nhiệm vụ 1–2 (test) |
| L02 | 2 | | ● 3 | | | | | Nhiệm vụ 1–2, EDA |
| L03 | 3 | ○ 2 | ● 3 | | | | | `diagnose_fit` (CLO1); Pipeline + CV (CLO2) |
| L04 | 4 | ○ 2 | ● 3 | | | | | Nhận xét đường cong (CLO1); vòng lặp huấn luyện (CLO2) |
| L05 | 5 | ● 2 | | | | | | Nhiệm vụ 1–4, báo cáo 4 câu |
| L06 | 6 | | | ● 3 | | | | Chuỗi prompt JSON, báo cáo |
| L07 | 7 | | | ● 3 | | | | Giải mã bằng NumPy, Phần B |
| L09 | 9 | | | | ● 3–4 | | | Phiếu phân tích câu 5 (Bloom 4) |
| L10 | 10 | | | | ● 3–4 | | ○ 3 | Báo cáo câu 3–4 (Bloom 4); FastAPI (CLO6, Bloom 3) |
| L11 | 11 | | | | | | ● 3–6 | Báo cáo câu 5 (thiết kế, Bloom 6) |
| L12 | 12 | | | | | ● 3–5 | ○ 3–6 | Báo cáo câu 2–4 (Bloom 4–5); câu 5 (Bloom 6) |
| L13 | 13 | | | | | ○ 3–5 | ● 3–6 | Báo cáo câu 4 (ngưỡng handoff, Bloom 5); câu 5 (Bloom 6) |
| L14 | 14 | | | | | ○ 3–5 | ● 3–6 | Báo cáo câu 3 (Bloom 5); câu 5 (Bloom 6) |
| Q1 | 3 | ● 1–2 | | | | | | 5 câu, Bloom 1–2 |
| Q2 | 5 | ● 2 | | | | | | 5 câu, Bloom 2 |
| Q3 | 7 | | | ● 2–3 | | | | 3 câu Bloom 3 |
| Q4 | 10 | | | | ● 2–4 | | | 2 câu Bloom 4 (phân tích đánh đổi) |
| Q5 | 13 | | | | | ● 3–5 | ○ 2 | 2 câu Bloom 5; 1 câu CLO6 Bloom 2 |
| CC | 1–15 | | | | | | | Không đo CLO |

Đối chiếu đề cương mục 7.2: CLO1 ✓ quiz tuần 3, 5 (Q1, Q2; thêm L05 và phần CLO1 của L01, L03, L04); CLO2 ✓ lab tuần 1–4; CLO3 ✓ lab tuần 6–7, quiz tuần 7; CLO4 ✓ quiz tuần 10, lab tuần 9–10; CLO5 ✓ lab tuần 12–14, quiz tuần 13; CLO6 ✓ lab tuần 10–14. Khác biệt duy nhất: Q5 có 1/5 câu thuộc CLO6, theo kế hoạch lên lớp của bài giảng tuần 13 (Quiz 5 gắn CLO5, CLO6), trong khi đề cương mục 7.2 chỉ ghi CLO5 cho quiz tuần 13 (câu hỏi 6 trong `README.md`).

## 2. Phần điểm học phần theo CLO (ước lượng theo CLO chính)
Mỗi lab ≈ 0,923% (12%/13), mỗi quiz 1,2%; Q5 chia 4/5 cho CLO5 và 1/5 cho CLO6 theo số câu; lab nhiều CLO tính trọn cho CLO chính. Đây là ước lượng để kiểm độ cân đối, không phải cách cộng điểm.

| CLO | Lab (CLO chính) | Quiz | Tổng (% điểm học phần) | Tỉ lệ trong 18% có CLO |
|---|---|---|---|---|
| CLO1 | L05: 0,92 | Q1, Q2: 2,40 | 3,32 | 18,4% |
| CLO2 | L01–L04: 3,69 | — | 3,69 | 20,5% |
| CLO3 | L06, L07: 1,85 | Q3: 1,20 | 3,05 | 16,9% |
| CLO4 | L09, L10: 1,85 | Q4: 1,20 | 3,05 | 16,9% |
| CLO5 | L12: 0,92 | Q5 (4 câu): 0,96 | 1,88 | 10,4% |
| CLO6 | L11, L13, L14: 2,77 | Q5 (1 câu): 0,24 | 3,01 | 16,7% |
| *(CC)* | | | *2,00* | *không đo CLO* |

CLO5 có phần nhỏ nhất ở A1 khi tính theo CLO chính, nhưng còn được đo ở tiêu chí A của L13, L14 (nhiệm vụ 3 của mỗi lab) và chiếm 12,5% điểm học phần ở A3 (đề cương mục 7.3, tiêu chí T3). Bốn lab L01, L03, L04, L05 đang chờ giảng viên; nếu không giao, CLO1 ở A1 chỉ còn dựa vào Q1, Q2 và CLO2 chỉ còn L02.

## 3. Phân bố Bloom của câu hỏi quiz (mỗi mã đề, 25 câu)

| Quiz | Bloom 1 | Bloom 2 | Bloom 3 | Bloom 4 | Bloom 5 | CLO (Bloom của CLO) |
|---|---|---|---|---|---|---|
| Q1 | 1 (C2/C7) | 4 | | | | CLO1 (2) |
| Q2 | | 5 | | | | CLO1 (2) |
| Q3 | | 2 (C3, C5 / C8, C10) | 3 (C1, C2, C4 / C6, C7, C9) | | | CLO3 (3) |
| Q4 | | 2 (C1, C3 / C6, C8) | 1 (C2 / C7) | 2 (C4, C5 / C9, C10) | | CLO4 (4) |
| Q5 | | 1 (C5 / C10, CLO6) | 1 (C1 / C6) | 1 (C4 / C9) | 2 (C2, C3 / C7, C8) | CLO5 (5), CLO6 (6) |
| **Tổng** | **1** | **14** | **5** | **3** | **2** | |

Không câu nào vượt mức Bloom của CLO mà nó đo. Câu CLO6 trong Q5 chỉ ở Bloom 2 (hiểu cơ chế Function Calling, MCP); mức thiết kế (Bloom 6) của CLO6 được đo ở báo cáo câu 5 của L11–L14 và ở đồ án A3.

## 4. Nguồn kiến thức của câu hỏi quiz
| Quiz | Nguồn chính | Quan hệ với trắc nghiệm S01 |
|---|---|---|
| Q1 | [S01, Module 1.1, 1.3], [W26], [W27] | Dùng kiến thức S01 Module 1.1, 1.3; câu dẫn, tình huống và phương án mới |
| Q2 | [S01, Chương 2, Module 2.1, 2.2], [W28], [W31], [W32], [W36], [W37], [W39] | Câu mới |
| Q3 | [S01, Chương 2, Module 2.3; Chương 3, Module 3.1], [W43], [W45], [W51], [W52], [W54], [W55], [W58], [W59], [W63] | Câu mới; Q3-C3 (lượt 1 cải biên S01 Chương 3 câu 2) đã viết lại thành tình huống chọn temperature cho hai tác vụ |
| Q4 | [S01, Chương 3, Module 3.2], [W65], [W66], [W68], [W74], [W84], [W96] | Câu mới; Q4-C3, Q4-C6 (lượt 1 gần nguyên văn S01 Chương 3 câu 4, câu 3) đã viết lại thành tình huống laptop 16 GB và GPU 24 GB |
| Q5 | [S01, Chương 4, Module 4.3], [W10], [W23], [W26], [W114], [W117], [W120], [W121], [W127] | Câu mới |

Không câu nào chép hoặc gần nguyên văn 16 câu trắc nghiệm của S01 (giáo trình có sẵn khoá đáp án, nên câu chép lại chỉ đo việc thuộc đáp án). Kiểm bằng độ tương đồng chuỗi (difflib, câu dẫn + phương án) giữa từng câu quiz và câu S01 gần nhất: cao nhất 0,30 (Q1-C3, chỉ chung khái niệm học không giám sát); lượt 1 có Q4-C3 0,60, Q4-C6 0,57, Q3-C3 0,45. Đề cương mục 7.3 ghi quiz "cải biên từ trắc nghiệm S01, xáo trộn vị trí đáp án"; vì S01 chỉ có 16 câu và kèm sẵn đáp án, bộ đề dùng **kiến thức** của S01 và các nguồn đã dẫn trong bài giảng, không dùng lại câu S01. Nếu giảng viên muốn giữ một số câu S01 chỉ đổi vị trí đáp án, xem câu hỏi 11 trong `README.md`.

## 5. Tương đương giữa hai mã đề và kiểm soát độ dài phương án
- Câu thứ $i$ của mã A và mã B cùng CLO, cùng Bloom, cùng chủ đề (ghi ở `spec.json → items[].questions[].topic`) và cùng số bước suy luận. Lượt 2 đã cân lại 6 cặp lệch chủ đề của lượt 1 (Q2 C5/C10, Q3 C3/C8, Q3 C5/C10, Q4 C2/C7, Q4 C3/C8, Q5 C3/C8) và 2 cặp lệch độ khó (Q3 C4/C9: cả hai là top-p một bước; Q5 C1/C6: cả hai 5 câu hỏi, một hạng ngoài top-3).
- Độ dài phương án (đếm ký tự sinh viên nhìn thấy): phương án đúng dài nhất ở 13/50 câu (26%; lượt 1: 40/50); khi là dài nhất, chỉ dài hơn phương án thứ hai tối đa 1,07 lần (lượt 1: tới 4,36 lần); không câu nào có phương án đúng dài quá 1,3 lần phương án ngắn nhất. Hạng độ dài của phương án đúng (1 = dài nhất): 14 / 13 / 14 / 9 câu.
- Vị trí đáp án đúng: A 13, B 12, C 13, D 12; trong mỗi mã đề không vị trí nào quá 2 lần.
