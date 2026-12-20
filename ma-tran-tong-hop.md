# Ma trận tổng hợp học phần AI401 — Lập trình AI (FIN-01)

Ngày lập: 2026-12-20. Căn cứ: `course.json`, `curriculum/00-syllabus/clo.json`, đề cương (`de-cuong-chi-tiet.md` mục 5, 5.2, 7.1–7.3), bài giảng `tuan-01..15.md` (mục 1, 7, 9), README 13 lab, `03-assessments/A1|A2|A3/spec.json` và `ma-tran-clo.md`, `syllabus-backlog.json`, `course-progress.md`.

Quy ước: `CLOx·n` = CLO x ở mức Bloom n; mức Bloom của CLO theo `clo.json`: CLO1 = 2, CLO2 = 3, CLO3 = 3, CLO4 = 4, CLO5 = 5, CLO6 = 6. Số test là số pytest thu được (`--collect-only`); riêng LAB-04 đếm tĩnh vì máy biên soạn không có PyTorch. Trích tự động bằng script; bài giảng và lab đang được sửa song song nên mục 3 phản ánh trạng thái lúc lập.

## 1. Ma trận Tuần × CLO × Bloom × hoạt động

| Tuần | CLO (đề cương 5.2) | Bài giảng: mục tiêu | Câu ôn tập | Lab (CLO·Bloom; số test) | Đánh giá trong tuần |
|---|---|---|---|---|---|
| 1 | CLO1, CLO2 | CLO1·2, CLO2·3 | 7 câu; CLO1·1–2, CLO2·3 | LAB-01: CLO1·2, CLO2·3; 21 bắt buộc + 6 tuỳ chọn | A1: L01 |
| 2 | CLO2 | CLO2·2–3 | 7 câu; CLO2·2–3 | LAB-02: CLO2·3; 19 + 6 | A1: L02 |
| 3 | CLO1, CLO2 | CLO1·2, CLO2·3 | 7 câu; CLO1·2, CLO2·3 | LAB-03: CLO1·2, CLO2·3; 23 + 7 | A1: L03, Quiz 1 (CLO1·1–2) |
| 4 | CLO1, CLO2 | CLO1·2, CLO2·3 | 7 câu; CLO1·2, CLO2·3 | LAB-04: CLO1·2, CLO2·3; 26 + 4 (blocked) | A1: L04 |
| 5 | CLO1 | CLO1·2 | 8 câu; CLO1·2 | LAB-05: CLO1·2; 25 + 32 (NV5 tuỳ chọn Bloom 3) | A1: L05, Quiz 2 (CLO1·2) |
| 6 | CLO3 | CLO3·2–3 | 9 câu; CLO3·2–3 | LAB-06: CLO3·3; 32 + 7 | A1: L06 |
| 7 | CLO3 | CLO3·2–3 | 9 câu; CLO3·2–3 | LAB-07: CLO3·3; 33 + 7 | A1: L07, Quiz 3 (CLO3·2–3) |
| 8 | CLO1, CLO2, CLO3 | CLO1·2, CLO2·3, CLO3·3 | 10 câu; CLO1·2, CLO2·3, CLO3·3 | — (giờ TH dùng cho A2) | A2: P1 CLO1·2 (3,0 đ), P2 CLO2·3 (4,0), P3 CLO3·3 (3,0) |
| 9 | CLO4 | CLO4·2–4 | 10 câu; CLO4·2–4 | LAB-09: CLO4·3–4; 33 + 7 | A1: L09; A3 giao đề, đăng ký nhóm (không điểm) |
| 10 | CLO4, CLO6 | CLO4·2–4, CLO6·3–6 | 10 câu; CLO4·2–4, CLO6·2–6 | LAB-10: CLO4·3–4, CLO6·3; 37 + 8 | A1: L10, Quiz 4 (CLO4·2–4); A3 báo cáo đánh đổi 1 trang (không điểm) |
| 11 | CLO6 | CLO6·2–6 | 10 câu; CLO6·2–6 | LAB-11: CLO6·3–6; 35 + 4 | A1: L11; A3 mốc 1 đề xuất kiến trúc (không điểm) |
| 12 | CLO5, CLO6 | CLO5·3–5, CLO6·2–3 | 10 câu; CLO5·3–5, CLO6·2–3 | LAB-12: CLO5·3–5, CLO6·3–6; 45 + 4 | A1: L12; A3 Evals nháp ≥10 câu, peer review |
| 13 | CLO5, CLO6 | CLO5·5, CLO6·2–3 | 10 câu; CLO5·4–5, CLO6·2–6 | LAB-13: CLO5·3–5, CLO6·3–6; 33 + 4 | A1: L13, Quiz 5 (CLO5·3–5, CLO6·2); A3 mốc 2 video 3 phút |
| 14 | CLO5, CLO6 | CLO5·2–5, CLO6·3–6 | 10 câu; CLO5·2–3, CLO6·3–6 | LAB-14: CLO5·3–5, CLO6·3–6; 34 + 3 | A1: L14; A3 bản tự kiểm (không nộp) |
| 15 | CLO5, CLO6 | CLO5·5, CLO6·2–6 | 8 câu; CLO5·3–5, CLO6·2–6 | — (giờ TH dùng bảo vệ A3) | A3: nộp cuối, bảo vệ vấn đáp (T1a–T6) |

Tiêu chí A3 dựa trên nội dung tuần (theo `A3/spec.json`): T1b tuần 6–7; T5 tuần 9–10; T4 tuần 10, 14; T1a tuần 11–12; T3 tuần 12–14; T2 tuần 13; T6 tuần 15. Câu A2 dựa trên tuần 2, 3, 6, 7 (không có nội dung tuần 4–5).

CLO trong front matter của 15 bài giảng và CLO của 13 lab khớp hoàn toàn với ma trận CLO × Tuần ở đề cương 5.2.

## 2. Ma trận CLO × công cụ đánh giá (% điểm học phần)

### 2.1 Phân bổ tính lại từ `spec.json`

A1: mỗi lab 12%/13 ≈ 0,923%, mỗi quiz 1,2% chia theo số câu của từng CLO; lab nhiều CLO tính trọn cho CLO chính (`items[].clo`), cùng cách với `A1/ma-tran-clo.md` mục 2. Chuyên cần 2% không đo CLO.

| CLO (Bloom) | A1: lab | A1: quiz | A1 cộng | A2 (phần) | A3 (tiêu chí) | Tổng học phần |
|---|---|---|---|---|---|---|
| CLO1 (2) | L05: 0,92 | Q1, Q2: 2,40 | 3,32 | P1: 9,0 | — | 12,32 |
| CLO2 (3) | L01–L04: 3,69 | — | 3,69 | P2: 12,0 | — | 15,69 |
| CLO3 (3) | L06, L07: 1,85 | Q3: 1,20 | 3,05 | P3: 9,0 | T1b: 2,5 | 14,55 |
| CLO4 (4) | L09, L10: 1,85 | Q4: 1,20 | 3,05 | — | T5: 7,5 | 10,55 |
| CLO5 (5) | L12: 0,92 | Q5 (4/5 câu): 0,96 | 1,88 | — | T3: 12,5 | 14,38 |
| CLO6 (6) | L11, L13, L14: 2,77 | Q5 (1/5 câu): 0,24 | 3,01 | — | T1a 7,5 + T2 10 + T4 5 + T6 5 = 27,5 | 30,51 |
| Chuyên cần | | | 2,00 | | | 2,00 |
| **Cộng** | 12,00 | 6,00 | **20,00** | **30,00** | **50,00** | **100,00** |

Nếu chia đều lab nhiều CLO cho mọi CLO được đo (`items[].clos`), phần A1 theo CLO là: CLO1 4,71; CLO2 2,31; CLO3 3,05; CLO4 2,58; CLO5 2,34; CLO6 3,01 (cộng 18,00). Đây là ước lượng để kiểm cân đối, không phải cách cộng điểm.

### 2.2 Đối chiếu đề cương mục 7.2

| CLO | A1 | A2 | A3 | Kết luận |
|---|---|---|---|---|
| CLO1 | Đề cương không chia % theo CLO → không đối chiếu số. Danh mục: đề cương ghi "quiz tuần 3, 5"; spec còn L05 (CLO chính) và L01, L03, L04 (CLO phụ) | 9% = 9% | — = — | Khớp số; lệch danh mục A1 (mục 3.2, số 9) |
| CLO2 | "lab tuần 1–4" = L01–L04 | 12% = 12% | — | Khớp |
| CLO3 | "lab 6–7, quiz 7" = L06, L07, Q3 | 9% = 9% | 2,5% = 2,5% | Khớp |
| CLO4 | "quiz 10, lab 9–10" = Q4, L09, L10 | — | 7,5% = 7,5% | Khớp |
| CLO5 | "lab 12–14, quiz 13" = L12 (chính), L13, L14 (phụ), Q5 | — | 12,5% = 12,5% | Khớp |
| CLO6 | "lab 10–14" = L10 (phụ), L11, L12 (phụ), L13, L14 | — | 27,5% = 27,5% | Khớp số; lệch danh mục: Q5 có 1 câu CLO6 (mục 3.2, số 8) |

Tổng: A1 20% (2/12/6 khớp `clo.json` và đề cương 7.1), A2 30%, A3 50%. Phần A2 và A3 theo CLO khớp đề cương 7.2 đến 0,0 điểm phần trăm; không có lệch về tỉ trọng.

## 3. Kiểm đồng bộ

### 3.1 Độ phủ và trần Bloom theo CLO

| CLO (mức) | Hoạt động dạy (tuần) | Công cụ đánh giá | Bloom cao nhất được dạy (mục tiêu / câu ôn tập) | Bloom cao nhất được đánh giá | Kết quả |
|---|---|---|---|---|---|
| CLO1 (2) | 1, 3, 4, 5, 8 | Q1, Q2, L05, L01/L03/L04 (phụ), A2 P1 | 2 / 2 | 2 | Đạt (câu 3 tuần 8 đã hạ về Bloom 2 trong FIN-01) |
| CLO2 (3) | 1, 2, 3, 4, 8 | L01–L04, A2 P2 | 3 / 3 | 3 | Đạt (câu 7 tuần 2 đã hạ về Bloom 3 trong FIN-01) |
| CLO3 (3) | 6, 7, 8 | L06, L07, Q3, A2 P3, A3 T1b | 3 / 3 | 3 | Đạt |
| CLO4 (4) | 9, 10 | L09, L10, Q4, A3 T5 | 4 / 4 | 4 | Đạt |
| CLO5 (5) | 12, 13, 14, 15 | L12, L13/L14 (phụ), Q5, A3 T3 | 5 / 5 | 5 | Đạt (câu 10 tuần 12 đã hạ về Bloom 5 trong FIN-01) |
| CLO6 (6) | 10, 11, 12, 13, 14, 15 | L10 (phụ), L11–L14, Q5 câu 5, A3 T1a, T2, T4, T6 | 6 / 6 | 6 | Đạt |

Mỗi CLO có ít nhất một hoạt động dạy và một công cụ đánh giá. Không công cụ đánh giá nào vượt mức Bloom của CLO; sau FIN-01 không còn câu ôn tập nào vượt trần (còn nhiệm vụ 5 tuỳ chọn của LAB-05, mục 3.2 số 7). Hai điểm phủ mỏng (không phải lệch văn bản):
- Phần "mạng CNN cơ bản (PyTorch)" của CLO2 chỉ được đo ở LAB-04 (≈0,92% điểm học phần), lab này đang blocked; A2 không có CNN theo quyết định 20/12.
- Phần "nguyên lý mạng nơ-ron và Transformer" của CLO1 chỉ được đo ở Q2, L05 và phần CLO1 của L04; A2 Phần 1 chỉ đo overfitting và chỉ số (nội dung tuần 3).

Lịch 100 phút: cả 30 buổi trong mục 9 của 15 bài giảng (15 LT + 15 TH) kết thúc đúng phút 100; A2 = 90 phút làm bài + 10 phút phát/nộp, khớp đề cương; thời lượng gợi ý từng phần 20/40/30 phút thống nhất ở mọi tệp A2 sau FIN-01. Số test bắt buộc/tuỳ chọn khai trong README khớp số test thu được ở cả 13 lab (LAB-04: 22 hàm + 1 parametrize × 4 = 26).

### 3.2 Các chỗ lệch tìm thấy (15 chỗ; sau FIN-01 còn mở 10, trong đó số 2 và phần còn lại của số 3 là lệch có chủ đích)

| # | Loại | Chỗ lệch (lúc lập) | Nơi xuất hiện | Trạng thái (kiểm lại 2026-12-20) |
|---|---|---|---|---|
| 1 | Lịch A2 | Thời lượng gợi ý từng phần: 15/40/35 phút (spec theo câu: C1–C3 6/5/4; C8, C9 23/12) so với 20/40/30 phút (C1–C3 7/7/6; C8, C9 20/10). Lệch Phần 1 −5 phút, Phần 3 +5 phút. README A2 tự mâu thuẫn (bảng đầu 20/40/30, đoạn "lượt sửa 2" 15/40/35) | 15/40/35: `A2/spec.json`, `A2/de-bai.md`, `A2/huong-dan-coi-thi.md` (nhắc giờ phút 20, 60). 20/40/30: đề cương 7.3, `tuan-08.md` mục 9, `A2/ma-tran-clo.md` mục 1, bảng đầu `A2/README.md` | **Đã xử lý (FIN-01)**: theo đề cương 7.3, mọi nơi nay 20/40/30 phút: `spec.json` (phần 20/40/30; C1–C3 8/7/5, C8–C9 20/10), `de-bai.md`, `giang-vien/tao_notebook.py`, hai notebook khung và hai notebook lời giải (dòng hướng dẫn), `huong-dan-coi-thi.md` (nhắc giờ phút 25, 65, 85), README A2 (đoạn lượt sửa 2 ghi chú đã chỉnh, câu hỏi mở 2: C8 ~20, C9 ~10). Nội dung câu hỏi không đổi; `verify.py ASM-A2` PASS |
| 2 | Tên endpoint | Cùng dịch vụ hỏi đáp mang hai tên: `/v1/hoi`, `/v1/tom-tat` (bài giảng tuần 10, câu ôn 6–7, mục 9; bài giảng và LAB-14) và `/chat`, `/tom-tat` (LAB-10, có ghi chú đổi tên) | `tuan-10.md`, `lab-10/README.md` (mục 3, 4.1), `tuan-14.md`, `lab-14/README.md` | **Còn mở, lệch có chủ đích**: LAB-10 ghi rõ đổi `/v1/hoi` (bài giảng) thành `/chat`, lược đồ giữ nguyên (`lab-10/README.md` mục 3); tuần 14 và LAB-14 vẫn dùng `/v1/hoi`. Chờ giảng viên chọn giữ hay thống nhất (mục 5, câu 50) |
| 3 | Mã nguồn bài giảng ↔ lab | Bài giảng tuần 14 Ví dụ 3 còn `from guard import` (3 khối) trong khi Ví dụ 6 và LAB-14 dùng `from .guard` / `from app.guard`; cổng phát hành trả mã thoát 1 (bài giảng) so với 2 (LAB-14) | `tuan-14.md` (Ví dụ 3, mục giải thích Ví dụ 6), `lab-14/README.md` dòng 6 | **Đã xử lý một phần (FIN-01)**: Ví dụ 3 nay `from app.guard import kiem_dau_vao`, khớp bố cục Ví dụ 6 và LAB-14 (hai khối `from guard import` còn lại thuộc Ví dụ 1, 2, chạy độc lập cạnh `guard.py`, không lệch). **Còn mở, có chủ đích**: mã thoát cổng phát hành 1 (bài giảng) so với 2 (LAB-14, ghi rõ lý do). Ghi chú ở `lab-14/README.md` dòng 6 "khối Ví dụ 3 của bài giảng còn ghi `from guard import`" nay đã cũ, cần bỏ câu đó |
| 4 | Bloom vượt CLO | Câu ôn tập 7 gắn CLO2·Bloom 4 (CLO2 mức 3) | `tuan-02.md` mục 7 | **Đã xử lý (FIN-01)**: câu 7 nay yêu cầu áp dụng quy tắc IQR (tính lại Q1, Q3, IQR, khoảng, kết luận), CLO2·Bloom 3; `verify.py LEC-02` PASS |
| 5 | Bloom vượt CLO | Câu ôn tập 3 gắn CLO1·Bloom 3 (CLO1 mức 2) | `tuan-08.md` mục 7 | **Đã xử lý (FIN-01)**: câu 3 cho sẵn Accuracy, Precision, Recall, yêu cầu giải thích ý nghĩa và chọn chỉ số, CLO1·Bloom 2; đáp án gợi ý sửa theo; `verify.py LEC-08` PASS |
| 6 | Bloom vượt CLO | Câu ôn tập 10 gắn CLO5·Bloom 6 (CLO5 mức 5) | `tuan-12.md` mục 7 | **Đã xử lý (FIN-01)**: câu 10 đổi từ "thiết kế" sang "đánh giá bộ Evals hiện có theo tiêu chí và đề xuất cải tiến có căn cứ", CLO5·Bloom 5 (khớp T3 A3); đáp án gợi ý sửa theo; `verify.py LEC-12` PASS |
| 7 | Bloom vượt CLO | Nhiệm vụ 5 Bloom 3 trên CLO1 (mức 2); tuỳ chọn, không tính điểm, README tự ghi "vượt CLO1" | `lab-05/README.md` | Còn mở |
| 8 | CLO đánh giá ↔ đề cương | Quiz 5 có 1/5 câu CLO6 (Bloom 2); đề cương 7.2 chỉ gắn quiz tuần 13 với CLO5 (kế hoạch tuần 13 ghi CLO5, CLO6) | `A1/spec.json` Q5, đề cương 7.2, `tuan-13.md` mục 9 | Còn mở |
| 9 | Danh mục công cụ ↔ đề cương | Đề cương 7.2 ghi CLO1 ở A1 chỉ qua "quiz tuần 3, 5"; spec còn đo CLO1 ở L05 (CLO chính) và L01, L03, L04 | đề cương 7.2, `A1/spec.json`, `A1/ma-tran-clo.md` mục 1 | Còn mở |
| 10 | Trạng thái cũ | Trường `ref` ghi L01, L03 "backlog blocked", L05 "needs_revision"; ma trận A1 và README A1 câu 2 ghi "bốn lab L01, L03, L04, L05 đang chờ" — hiện chỉ LAB-04 blocked | `A1/spec.json`, `A1/ma-tran-clo.md` mục 2, `A1/README.md` câu 2 | Còn mở |
| 11 | Tên thành phần | `clo.json` gọi A2 Phần 2 là "Pipeline ML/DL (CLO2)" trong khi A2 không có DL/CNN | `clo.json → assessments.A2`, `A2/README.md` câu 1 | Còn mở |
| 12 | Tuần áp dụng | A1 áp dụng tuần 1–7, 9–14 (đề cương 7.1, `clo.json`); item chuyên cần trong spec tính tuần 1–15 | `A1/spec.json` item CC | Còn mở |
| 13 | Nguồn quiz ↔ đề cương | Đề cương 7.3 ghi quiz "cải biên từ trắc nghiệm S01, xáo trộn vị trí đáp án"; bộ quiz dùng câu mới hoàn toàn (không dùng lại câu S01) | đề cương 7.3, `A1/ma-tran-clo.md` mục 4, `A1/README.md` câu 11 | Còn mở |
| 14 | Lịch lab ↔ mục 9 bài giảng | 6 lab sắp lại buổi TH khác kế hoạch mục 9 của bài giảng (có ghi chú trong README; lịch lab "chưa đo trên lớp"): LAB-06 (lớp Pydantic lên phút 10–25), LAB-07, LAB-09, LAB-10 (`/tom-tat` thành tuỳ chọn), LAB-11 (kho mẫu thay tài liệu nhóm), LAB-12 (kho mẫu, RAG giả lập) | README mục 4.1 của các lab trên | **Còn mở**: các lab vẫn sắp lại buổi TH và có ghi chú trong README. Phía bài giảng, FIN-01 đã đồng bộ mục 9 tuần 3–5 với LAB-03, LAB-04, LAB-05 và bỏ "dự kiến, chưa biên soạn" ở tuần 6 (trỏ LAB-06); thứ tự phút trong mục 9 tuần 6, 7, 9–12 chưa đổi theo lab |
| 15 | Việc dồn chưa rõ | `course-progress.md` (19/12 10:03) ghi "tuan-03.md mục 9 sửa trong FIN-01", nội dung cần sửa chưa xác định | `course-progress.md` | **Đã xử lý (FIN-01)**: `tuan-03.md` mục 9 đã đồng bộ LAB-03 (bỏ `G1`, `G2`, `G3` khỏi `X`; in F1 train/test; nộp bản lớp không kiểm tự động; ghi chú tổng trỏ LAB-03) |

Đã đồng bộ từ trước (không tính vào 15 chỗ trên): `tuan-04.md` mục 9 khớp LAB-04 (đánh giá tập kiểm thử ở nhà, thu bản tiến độ); `tuan-05.md` mục 9 khớp LAB-05 (không còn ghi "chưa biên soạn", cosine là kiến thức toán nền); `tuan-08.md` không còn câu "cần giảng viên xác nhận" về CNN.

## 4. Tình trạng backlog

| Hạng mục | Trạng thái | Lượt thử | Ghi chú |
|---|---|---|---|
| SRC-01, RES-01, SYL-01 | done | 1, 3, 2 | Đề cương đã duyệt |
| LEC-01 … LEC-15 | done (15/15) | 1–3 | Một số góp ý dồn sang FIN-01 (mục 3.2, số 3–6, 15) |
| LAB-01, 02, 03, 05, 06, 07, 09, 10, 11, 12, 13, 14 | done (12/13) | 0–3 | Tuần 8 và 15 không có lab theo đề cương |
| LAB-04 | blocked | 2 | Chờ giảng viên chạy `python scripts/verify.py LAB-04` và `LAB_TARGET=starter pytest` trên máy có PyTorch, rồi gọi phản biện lượt mới |
| SLD-01 … SLD-15 | done (bỏ qua) | 0–1 | `canva.enabled = false`; SLD-01–03 trước đó ghi Canva không kết nối; không có sản phẩm slide |
| ASM-A1, ASM-A2, ASM-A3 | done | 1 | Câu hỏi giảng viên ở README từng thư mục (mục 5) |
| FIN-01 | in_progress | 1 | Ma trận này; sửa góp ý dồn; xuất DOCX |

## 5. Câu hỏi còn mở cho giảng viên (đã gộp trùng)

Viết tắt nơi xuất hiện: CP = `course-progress.md` (ngày giờ khối), A1/A2/A3 = `README.md` của thư mục đánh giá (câu số), ĐC = đề cương.

**5.1 Phòng máy, phiên bản Python/thư viện, hạ tầng**
1. Xác nhận phiên bản dùng cho học phần (máy biên soạn: Python 3.13, numpy 2.5.3, pandas 3.0.5, scikit-learn 1.10.0, pytest 9.1.1) và cấu hình phòng máy — A2 câu 7; ĐC mục 6; `lab-03/README.md` quyết định 6.
2. Chạy verify và test starter LAB-04 trên máy có PyTorch; đo thời gian mỗi epoch trên CPU — CP 19/12 09:51, 10:31; `lab-04/README.md` mục 7.
3. Phòng máy có LM Studio cho LAB-10 không — CP 19/12 08:34.
4. Phòng máy/máy chấm có Docker và mạng không; chạy thử `docker compose up --build` của LAB-14 — A3 câu 7; CP 19/12 09:11.
5. Cấu hình máy thi A2: quy trình ngắt mạng, tài khoản thi — A2 mục Cần bổ sung.
6. Khối lượng làm ở nhà: LAB-14 ước 5,5–7,8 giờ, LAB-12 có 23 hàm bắt buộc; giữ hay giảm (nhiệm vụ 4 LAB-12), khối lượng LAB-09 — CP 19/12 08:40, 09:11; CP 19/12 08:27.
7. Xác nhận 1 giờ = 1 tiết 50 phút (đã giữ theo quyết định 20/12; nếu 60 phút, A2 có thể dài hơn) — ĐC mục 10 câu 1; A2 câu 6; CP 20/12 12:30.

**5.2 Khoá API và mô hình**
8. Có cấp khoá API Gemini chung cho lab tuần 6, 11–14 và đồ án không; nếu không, lab chạy bằng `mock_llm`/backend giả lập — ĐC mục 10 câu 4; CP 18/12 10:40; A3 câu 7.
9. Chốt tên mô hình Gemini và giữ `generate_content` (đã gắn nhãn Legacy) hay chuyển Interactions API — CP 18/12 10:40.
10. Kiểm lại giá Gemini (W95) trước buổi tuần 10 — CP 18/12 17:20; CP 19/12 08:34.
11. Mô hình cho LAB-07 Phần B (Qwen2.5-0.5B-Instruct hay mô hình base) và phương án khi không có PyTorch — CP 18/12 11:00.
12. Vector store lưu bền khuyến nghị cho đồ án — A3 câu 8.

**5.3 Kênh nộp và hạn nộp**
13. Kênh nộp, hạn nộp, mức trừ trễ của 13 lab; có giữ cả trừ điểm trễ lẫn tính "nộp đúng hạn" vào chuyên cần không — A1 câu 4.
14. Kênh nộp bài A2 trong phòng máy ngoại tuyến — A2 câu 3.
15. Hạn và kênh nộp các mốc A3 và bản cuối; mốc không nộp có ảnh hưởng điểm không — A3 câu 6.
16. Quiz làm trên giấy hay LMS; Quiz 4 có chuyển lên LMS ngoài giờ không; làm bù — A1 câu 7.

**5.4 Quy chế trường và văn bản**
17. Quy định chuyên cần, điều kiện dự thi; công thức chuyên cần đề xuất (5 × tỉ lệ có mặt + 5 × tỉ lệ nộp lab đúng hạn) — A1 câu 5; ĐC mục 9.
18. Quy chế làm tròn điểm A1 và điểm học phần — A1 câu 10; A2, A3 mục Cần bổ sung.
19. Tài liệu giấy trong phòng thi A2 (đề xuất 1 tờ A4 ghi tay), quy chế thi và xử lý vi phạm — A2 câu 2, mục Cần bổ sung.
20. Quy định dùng tài liệu/AI trong quiz và chế tài dùng AI không khai báo, vi phạm liêm chính — A1 câu 8; A3 mục Cần bổ sung.
21. Vắng bảo vệ, bảo vệ bù, thành viên rời nhóm, Docker không chạy trên máy chấm (`A3/dap-an.md` Phần IV) — A3 câu 11.
22. Ngưỡng đạt CLO để báo cáo kiểm định (đề xuất ≥50% điểm phần tương ứng) — A2 câu 8.
23. PLO thật của CTĐT, loại học phần, khối kiến thức; điền `institution`, `author` trong `course.json` — ĐC mục 10 câu 1; A1, A2, A3 mục Cần bổ sung.
24. Văn bản pháp luật về AI và bảo vệ dữ liệu cá nhân cần đối chiếu công báo (bài giảng tuần 15, tuần 10 mục 3.5, LAB-10 câu 4) — ĐC mục 10 câu 5; CP 18/12 13:55, 17:20.
25. Bổ sung W18 (và các W đã dùng ở bài giảng) vào đề cương mục 8.3 — CP 19/12 09:31; CP 18/12 10:40.

**5.5 Chấm điểm A1**
26. Thang tiêu chí A của lab: theo dải hay theo tỉ lệ số test — A1 câu 1; `lab-09/README.md` mục 8.
27. Nếu LAB-04 không được giao: lấy trung bình trên số lab thực giao hay giữ mẫu số 13 — A1 câu 2.
28. LAB-06 làm theo cặp: cùng điểm hay điểm C cá nhân — A1 câu 3.
29. Quiz 5 giữ 1 câu CLO6 hay thay bằng câu CLO5 cho khớp đề cương 7.2 — A1 câu 6.
30. Khoá API trong mã nộp: thống nhất xếp tiêu chí B mức Chưa đạt như LAB-06 — A1 câu 9.
31. Có dùng lại câu trắc nghiệm S01 (chỉ đổi vị trí đáp án) không — A1 câu 11.
32. Trọng số phiếu phân tích LAB-09 (câu 5 là minh chứng Bloom 4 duy nhất của CLO4 trong lab) — CP 18/12 13:55; `lab-09/README.md` mục 8.

**5.6 Tổ chức và chấm A2**
33. ~~Chốt thời lượng gợi ý từng phần A2~~ — đã thống nhất 20/40/30 phút theo đề cương 7.3 trong FIN-01.
34. Phát `mock_llm.py` dạng mã nguồn hay `.pyc` — A2 câu 4.
35. Hai mã đề hay nhiều hơn (tuỳ sơ đồ phòng máy) — A2 câu 5.
36. Đổi tên thành phần "Pipeline ML/DL" trong `clo.json` thành "Pipeline ML" — A2 câu 1.

**5.7 Chấm điểm A3**
37. Cỡ nhóm 2–3, xử lý sinh viên lẻ, sĩ số và số nhóm (15 phút/nhóm cho khoảng 6 nhóm) — A3 câu 1; ĐC mục 5.1, mục 10 câu 2.
38. Chấm cá nhân bằng hệ số $k_i$ hay phương án B; tách T6 thành T6.1 nhóm 0,5 + T6.2 cá nhân 0,5 — A3 câu 2.
39. MCP bắt buộc hay khuyến khích (đang là điều kiện mức Giỏi của T2.1) — A3 câu 3; ĐC mục 10 câu 2.
40. Kappa bắt buộc khi nhóm dùng LLM judge — A3 câu 4.
41. Ngưỡng tỷ lệ đúng T1a.2 (80/60/40%) — A3 câu 5.
42. Danh sách 8 đề tài, giới hạn nhóm mỗi đề tài, loại trừ đề tài tư vấn y tế/tài chính/pháp lý — A3 câu 9.
43. Quy mô tối thiểu: ≥5 tài liệu trong kho RAG, báo cáo ≤15 trang, video ≤5 phút — A3 câu 10.
44. Bloom T4 = 3 và T6 = 5 — A3 câu 12.

**5.8 Quyết định người biên soạn đặt theo uỷ quyền ngày 19–20/12 (cần giảng viên xác nhận hoặc đảo)**
45. Nguyên tắc chung: giữ nguyên `clo.json` và đề cương; bài giảng đã done là căn cứ khi lab lệch; phần vượt 100 phút chuyển về nhà hoặc tuỳ chọn; thang A chấm theo dải số test — CP 19/12 09:27.
46. LAB-03: `NGUONG = 10` trên thang 20; không đưa G1, G2 vào X; nhiệm vụ 3 không cộng điểm; CLO1 đo qua test `diagnose_fit`; phát `lab03.py` cùng notebook; dùng F1 cho `diagnose_fit`; bước 5 gắn CLO2 — `lab-03/README.md` đầu bài; CP 19/12 09:27.
47. LAB-04: tập kiểm thử đánh giá đúng một lần (cờ `DA_CHOT_EPOCH`); bản trên lớp không chấm riêng; accuracy 70–74,9% vẫn chấm tiêu chí C (mức Khá/Đạt do người biên soạn đặt); nhiệm vụ 3 tuỳ chọn — CP 19/12 09:27, 09:51.
48. LAB-05: giữ CLO1 Bloom 2, phần tự viết (BPE, cosine, most_similar…) chuyển thành tuỳ chọn; thang A 25 / 19–24 / 13–18 / 0–12; cosine coi là kiến thức toán nền — CP 19/12 09:27, 10:10.
49. A2 Phần 2 không có CNN/PyTorch (hệ quả: phần CNN của CLO2 chỉ đo ở LAB-04, mục 3.1) — CP 20/12 12:30; A2 câu 1.
50. LAB-10 đổi `/v1/hoi` thành `/chat` (LAB-14 vẫn dùng `/v1/hoi`, mục 3.2, số 2): giữ hay thống nhất một tên — CP 19/12 08:34.

Tổng: 50 câu hỏi mở.
