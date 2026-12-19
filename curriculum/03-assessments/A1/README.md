# A1 — Đánh giá quá trình (20%) · hồ sơ đánh giá AI401

Hạng mục backlog: ASM-A1. Thành phần, trọng số và CLO lấy từ `course.json → assessments.A1`, `clo.json → assessments.A1` và đề cương mục 7.

## Các tệp
| Tệp | Dành cho | Nội dung |
|---|---|---|
| `huong-dan-sinh-vien.md` | Sinh viên (công bố tuần 1) | Cách tính A1, lịch lab và quiz, cách chấm lab, quy định nộp bài, dùng AI, liêm chính, mẫu khai báo AI |
| `de-bai.md` | Giảng viên (bảo mật đến giờ quiz) | Đề 5 quiz, mỗi quiz 2 mã đề tương đương (A: C1–C5, B: C6–C10), 50 câu |
| `dap-an.md` | Giảng viên | Đáp án, căn cứ nguồn và lý do của từng phương án nhiễu; công thức quy đổi A1 và ví dụ tính |
| `rubric.md` | Giảng viên | Rubric chung cho lab, ngưỡng tiêu chí A của 13 lab, chuyên cần (đề xuất), quy tắc chấm quiz, trường hợp đặc biệt |
| `ma-tran-clo.md` | Giảng viên, kiểm định | Ma trận CLO × công cụ × Bloom, phần điểm theo CLO, phân bố Bloom của quiz, nguồn kiến thức |
| `spec.json` | Máy đọc (`verify.py`) | 19 item: CC (1,0), 13 lab (mỗi lab 6/13), 5 quiz (mỗi quiz 0,6); tổng 10 |

## Cách tính A1 (tóm tắt)
$A1 = 0{,}1 \cdot CC + 0{,}6 \cdot \bar{L} + 0{,}3 \cdot \bar{Q}$ (thang 10), tức chuyên cần 2%, lab 12%, quiz 6% của điểm học phần (đề cương mục 7.1, 7.3). Chi tiết và ví dụ ở `dap-an.md` Phần II.

## Câu hỏi cho giảng viên
Các điểm dưới đây người biên soạn không tự quyết. Bộ hồ sơ đang dùng phương án ghi trong ngoặc.

1. **Thang tiêu chí A của lab: theo dải hay theo tỉ lệ.** Theo dải (ví dụ L09: 33/33 → 6,0; 25–32 → 4,5) thì một test trượt mất 1,5 điểm; theo tỉ lệ $6{,}0 \times$ số test đạt / tổng số test, làm tròn 0,25, phân biệt mịn hơn (README LAB-09 mục 8, câu 3). Chọn một cách và áp dụng cho cả 13 lab. *(Đang theo dải như các README; công thức tỉ lệ ở `rubric.md` mục 2.2.)*
2. **Lab chưa chốt.** L01, L03, L04 đang `blocked`, L05 `needs_revision` (chờ giảng viên). Nếu một lab không được giao, lấy trung bình trên số lab thực giao hay giữ mẫu số 13? *(Đang dùng: trung bình trên số lab thực giao.)*
3. **Lab làm theo cặp (L06).** Hai người cùng điểm, hay điểm C cá nhân qua hỏi ngắn? *(Đề xuất: cùng điểm A, B; C có thể khác.)*
4. **Kênh nộp, hạn nộp và mức trừ điểm nộp trễ** cho từng lab (đề cương mục 9 ghi "công bố ở buổi đầu"; mọi README lab đều còn để trống). Đồng thời: chuyên cần đã tính "nộp lab đúng hạn", nếu lại trừ điểm lab khi trễ thì một lần trễ bị phạt hai lần; giữ cả hai hay bỏ một? *(Đang để `[Cần bổ sung]`.)*
5. **Công thức chuyên cần.** Đề cương chỉ ghi "tham gia và nộp lab đúng hạn". Có quy định của trường không? *(Đề xuất: 5 × tỉ lệ có mặt trên 30 buổi + 5 × tỉ lệ lab nộp đúng hạn.)*
6. **CLO của Quiz 5.** Đề cương mục 7.2 gắn quiz tuần 13 với CLO5; kế hoạch lên lớp tuần 13 ghi CLO5, CLO6. *(Đang dùng 4 câu CLO5 + 1 câu CLO6 Bloom 2 mỗi mã đề; nếu chỉ CLO5, thay câu 5 bằng một câu về ngưỡng handoff.)*
7. **Hình thức và làm bù quiz.** Giấy hay LMS; Quiz 4 có chuyển lên LMS ngoài giờ không (bài giảng tuần 10, mục 9); quy định vắng có phép. *(Mã đề B dùng được cho làm bù.)*
8. **Quy định dùng AI và tài liệu trong quiz.** Bài giảng tuần 3 ghi Quiz 1 "làm cá nhân, không dùng tài liệu". *(Đề xuất áp dụng cho Quiz 2–5, kèm không dùng trợ lý AI.)* Chế tài khi dùng AI mà không khai báo, hoặc không giải thích được mã nộp: đề cương chưa ghi.
9. **Khoá API trong mã nộp.** README L06 xếp tiêu chí B ở mức Chưa đạt; L10–L14 chỉ coi là điều kiện của mức Giỏi. Áp dụng thống nhất như L06? *(Đang ghi cả hai, đề xuất thống nhất như L06.)*
10. **Làm tròn điểm** A1 và điểm học phần theo quy chế nào? *(Đang giữ 2 chữ số thập phân; điểm từng lab làm tròn 0,5 theo README.)*
11. **Dùng lại câu trắc nghiệm S01.** Đề cương 7.3 cho phép "cải biên … xáo trộn vị trí đáp án", nhưng S01 có sẵn khoá đáp án. Có giữ được câu S01 chỉ đổi vị trí đáp án không? *(Bộ đề hiện không dùng lại câu S01 nào; nếu thầy muốn, có thể thay một câu Bloom 1–2 bằng câu S01 tương ứng.)*

## Các chỗ còn `[Cần bổ sung tài liệu: ...]`
Tên trường và khoa (`course.json → institution` trống); quy định chuyên cần và điều kiện dự thi; quy chế làm tròn điểm; kênh nộp, hạn nộp, mức trừ trễ; quy định làm bù quiz; quy định tổ chức quiz trực tuyến; cách chấm trong mức Chưa đạt của tiêu chí A; cách tính điểm bài làm theo cặp; chế tài vi phạm quy định dùng AI và liêm chính.

## Ghi chú biên soạn
- Câu hỏi quiz đều là câu mới, dùng kiến thức của S01 và các nguồn trong bài giảng; không câu nào chép hoặc gần nguyên văn trắc nghiệm S01 (lượt 2 đã viết lại Q3-C3, Q4-C3, Q4-C6; kiểm tương đồng ở `ma-tran-clo.md` mục 4). Phương án viết song song về độ dài, vị trí đáp án cân đều (mục 5 của `ma-tran-clo.md`). Registry không có nguồn nhóm `exam`/`exercise` cho học phần này.
- Số liệu tính toán trong đáp án (Precision/Recall, softmax, top-p/top-k, bộ nhớ, Hit@k, MRR, p95, kappa) đã kiểm lại bằng Python/NumPy/pandas/scikit-learn trước khi ghi.
- Các con số chi phí trong Q4-C5, Q4-C10 là giả định của đề, không phải giá thật của nhà cung cấp.
