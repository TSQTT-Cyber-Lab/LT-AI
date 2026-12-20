# Phản biện ASM-A3 — lần 3
VERDICT: PASS
Điểm: chính xác 5/5 · căn chỉnh 5/5 · sư phạm 5/5 · đánh giá 5/5 · hình thức 5/5

Phạm vi lượt 3: chỉ phần đã sửa. `diff -r` so với bản lượt 2: chỉ `rubric.md` đổi (thêm "Quy ước xếp mức chung" đầu mục 2; viết lại ô Khá/Đạt T3.2 và thêm đoạn "Cách tính T3.2"; viết lại ô Khá T6.1). `dap-an.md`, `spec.json`, `de-bai.md`, `phieu-van-dap.md`, `ma-tran-clo.md` không đổi. Kiểm bằng script độc lập của người phản biện (chép riêng chữ trong từng ô, không dùng script của maker). `python scripts/verify.py ASM-A3`: PASS, 0 lỗi, 0 cảnh báo.

### Đã kiểm và đạt
- **Blocking T6.1 (lượt 2) — đã xử lý.** Ô Khá viết theo kiểu loại trừ ("$m = 7$ và không thuộc mức Giỏi … ; hoặc $m$ = 5–6"). Liệt kê 64 tổ hợp ($m$ = 0–7 × ba yếu tố của mục (5)): mọi tổ hợp thuộc **đúng một** mức ngay theo chữ trong ô, không cần quy ước chung; ba tổ hợp hở ở lượt 2 nay rơi vào Khá.
- **Quy ước xếp mức chung — hợp lý.** Hai bước (Chưa đạt ưu tiên; nếu không thì mức cao nhất thoả đủ ô) là cách phân xử chuẩn, nêu rõ chỉ dùng khi chữ trong ô còn cho hai mức. Với T1a.2: 64 tổ hợp (tỷ lệ đúng 4 khoảng × có trích dẫn × chặn trong mã × mở được đoạn gốc × trích dẫn bịa), 20 tổ hợp chồng theo chữ ô (đều do "trích dẫn bịa" hoặc "không có trích dẫn" ở Chưa đạt), sau quy ước còn 0 chồng, 0 hở — giải quyết non-blocking 1 lượt 2.
- **T3.2 viết theo $d$ — đúng và kín.** Liệt kê 9.216 tổ hợp (≥20 câu × chạy được × tái lập × tự động/bán thủ công × một lệnh × 0–5 loại câu thiếu × 0–5 nhóm chỉ số thiếu × ghi kênh/OWASP × xuất bảng × ≥5 ca an toàn): 0 chồng, 0 hở, kể cả trước khi áp quy ước (Đạt đã đòi "chạy được, kết quả tái lập"). Hai ví dụ trong đoạn "Cách tính T3.2" cho đúng $d$ = 1 → Khá, $d$ = 2 → Đạt. Hai lỗ hổng ở non-blocking 2 lượt 2 (chỉ thiếu xuất bảng; chạy bằng vài lệnh nhưng tự động) nay thuộc Khá; "bán thủ công" chặn ở Đạt, phân biệt rõ với "chạy tự động bằng vài lệnh".
- **`dap-an.md` vẫn khớp rubric:** dòng T1a.2, T3.2 (bằng chứng và cách chấm), T6.1 ("đếm $m$ … Cách tính T6.1") và Phần IV (mục (7) giảm $m$ rồi xếp lại; 7 → 6 → Khá, 5 → 4 → Đạt) thống nhất với bảng mới; ví dụ tính điểm Phần III không đổi (T6.1 = K).
- Trọng số, CLO, Bloom không đổi; điểm chỉ báo T3.2 (0,75), T6.1 (0,5), T1a.2 (0,5) giữ nguyên.

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
1. [rubric mục 2, Quy ước xếp mức chung, Bước 2] Chưa nói cách xếp khi bài không thoả cột Chưa đạt nhưng cũng không thoả đủ ô nào ở Giỏi/Khá/Đạt (với các chỉ báo chưa viết theo kiểu loại trừ, ví dụ T2.3, T5.2). Có thể thêm một câu: "nếu không thoả đủ ô nào, xếp mức Chưa đạt 25% và ghi lý do vào phiếu" (hoặc Đạt, tuỳ giảng viên).
2. [rubric T1a.2, Giỏi/Khá] Không ghi tường minh "có trích dẫn" như ở Đạt; nhờ quy ước chung ("không có trích dẫn" ở Chưa đạt được ưu tiên) nên không sai, chỉ để dễ đọc.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Vẫn như lượt 1–2: chốt phương án điểm cá nhân ($k_i$ hay phương án B; chia T6 = T6.1 0,5 + T6.2 0,5; giữ một hay hai căn cứ cho mức 0,75) và 12 câu hỏi trong `README.md` trước khi công bố đề tuần 9.

---

# Phản biện ASM-A3 — lần 2
Điểm: chính xác 5/5 · căn chỉnh 5/5 · sư phạm 5/5 · đánh giá 3/5 · hình thức 5/5

Phạm vi lượt 2: chỉ phần đã sửa (`diff -r` so với bản trước sửa: `rubric.md`, `dap-an.md`, `de-bai.md`, `phieu-van-dap.md`, `ma-tran-clo.md`); `spec.json` không đổi (so khớp từng byte). Kiểm bằng script độc lập của người phản biện (chép riêng chữ trong từng ô rubric, không dùng script của maker). `python scripts/verify.py ASM-A3`: PASS, 0 lỗi, 0 cảnh báo.

### Đã kiểm và đạt
- **Blocking 1 (T1a.3) — đã xử lý.** Liệt kê 544 tổ hợp (0–15 câu ngoài phạm vi trong Evals × số câu từ chối × câu demo được/không × cơ chế trong mã/chỉ prompt): mọi tổ hợp rơi vào **đúng một** mức theo chữ trong ô rubric; khớp 100% quy tắc "lấy mức thấp hơn, chặn trên" ở đoạn "Cách tính T1a.3"; 6 ví dụ trong đoạn đó cho đúng mức đã ghi. `dap-an.md` dòng T1a.3 thống nhất với rubric.
- **dap-an Phần IV ↔ T6.1:** "mục (7) tính là không có bằng chứng ($m$ giảm 1), rồi xếp lại mức" và hai ví dụ (7 → 6 → Khá; 5 → 4 → Đạt) khớp bảng T6.1 mới; mâu thuẫn "hạ một mức" ở lượt 1 đã hết. Ví dụ tính điểm Phần III (T6.1 = K) vẫn hợp lệ.
- **Trọng số, CLO, Bloom không đổi:** `spec.json` giữ nguyên; tỉ lệ ≥4 theo tiêu chí T1a 1,5 + T2 2,0 + T3 2,5 + T5 1,5 + T6 1,0 = 8,5 → 85% đúng; VT6.1–VT6.6 nay đều Bloom 5 ≤ CLO6 (6) trong `clo.json` và bằng Bloom T6 trong `spec.json`; dòng VT6 ở `ma-tran-clo.md` đổi thành 5 cho khớp.
- **Các sửa non-blocking khác đúng:** T1a.2 bỏ cụm tự mâu thuẫn, "kiểm" = chặn ở đầu ra; trích nguồn mục 9 chỉ cho phần cấm trợ lý AI, phần "không đọc tài liệu khác, không tra mạng" ghi là đề xuất; mốc 1 "không điểm" dẫn đúng đề cương mục 5 (bảng kế hoạch, dòng tuần 11), mốc 2 ghi là cách hiểu của hồ sơ; thứ tự ưu tiên khi thiếu giờ vấn đáp (V0 + VT6 ≈ 7,5 phút, không hạ $k_i$ chỉ dựa trên V0) và lý do các bậc $k_i$ (khoảng trừ 0,95/1,425/2,375 đúng với phần chung 9,5) hợp lý, không mâu thuẫn rubric mục 3.

## Vấn đề bắt buộc sửa (blocking)
1. **[rubric T6.1, cột Khá] Còn khoảng trống khi $m = 7$.** Giỏi đòi mục (5) có đủ ba yếu tố: lập luận đối chiếu tiêu chí, kết luận có điều kiện, nêu giới hạn còn lại. Khá chỉ bắt trường hợp "$m = 7$ nhưng mục (5) chỉ nêu kết luận, không lập luận". Ba tổ hợp không thuộc mức nào: $m = 7$, mục (5) **có lập luận** nhưng (a) kết luận không có điều kiện, (b) không nêu giới hạn, hoặc (c) thiếu cả hai — script độc lập: 72 tổ hợp, 3 tổ hợp rơi vào 0 mức. Đây đúng là loại lỗi của blocking 2 lượt 1 (khoảng trống giữa các mức). — Đề xuất: viết Khá theo kiểu loại trừ như T1a.3: "$m = 7$ và không thuộc mức Giỏi (mục (5) thiếu ít nhất một trong ba yếu tố: lập luận, kết luận có điều kiện, giới hạn còn lại); hoặc $m$ = 5–6".

## Góp ý nên sửa (non-blocking)
1. [rubric T1a.2] Vẫn chồng mức với Chưa đạt: "người chấm phát hiện trích dẫn bịa" nằm ở Chưa đạt bằng "hoặc", nhưng Giỏi/Khá/Đạt không loại trừ điều kiện này, nên nhóm có tỷ lệ đúng ≥40% và có một trích dẫn bịa đồng thời thuộc Đạt (hoặc Khá/Giỏi) và Chưa đạt (script: 12 tổ hợp). Thêm "và không phát hiện trích dẫn bịa" vào ba mức trên, hoặc ghi quy tắc "điều kiện ở Chưa đạt được ưu tiên".
2. [rubric T3.2] Chữ trong ô còn chồng và hở: (a) "kết quả không tái lập" (Chưa đạt) không bị loại trừ ở Khá/Đạt; (b) bộ Evals chỉ thiếu "xuất bảng kết quả", hoặc chạy bằng vài lệnh nhưng không phải "bán thủ công", không thuộc mức nào (Khá chỉ đếm loại câu, nhóm chỉ số, ghi kênh/OWASP). Nên thêm "xuất bảng kết quả" vào danh sách "thứ" ở Khá và một câu quy tắc ưu tiên cho Chưa đạt. Cả hai lỗi đã có từ lượt 1 (không phải lỗi mới).
3. Có thể thêm vào đầu mục 2 rubric một quy ước chung: "nếu thoả điều kiện ở cột Chưa đạt thì xếp Chưa đạt; nếu không, chọn mức cao nhất thoả đủ điều kiện" — giải quyết luôn các chồng mức kiểu (1), (2) cho mọi chỉ báo.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Vẫn như lượt 1: chốt phương án điểm cá nhân ($k_i$ hay phương án B; chia T6 = T6.1 0,5 + T6.2 0,5; giữ một hay hai căn cứ cho mức 0,75) và 12 câu hỏi trong `README.md` trước khi công bố đề tuần 9.

---

# Phản biện ASM-A3 — lần 1
Điểm: chính xác 5/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 3/5 · hình thức 4/5

Phạm vi đã kiểm: README, de-bai, rubric, dap-an, phieu-van-dap, ma-tran-clo, spec.json của `curriculum/03-assessments/A3/`; đối chiếu `clo.json` (CLO và `assessments.A3`), đề cương mục 4, 5, 5.1, 6, 7.1–7.3, 9, 10; bài giảng tuần 9 (mục 9), 10, 11 (mốc 1), 12, 13 (mục 3.4, 3.7, 3.9, Ví dụ 5), 14 (mục 3.3, 3.4, 3.6), 15 (mục 3.9, kế hoạch TH); S01 Chương 4 (đề và rubric đồ án); `reviews/ASM-A1.md`. Script kiểm độc lập của người phản biện: `/tmp/revA3/check.py`. `python scripts/verify.py ASM-A3`: PASS, 0 lỗi, 0 cảnh báo.

### Đã kiểm và đạt
- **Trọng số và tỉ lệ theo CLO (tính lại).** `spec.json`: 7 item, tổng 10,0; tổng điểm chỉ báo con bằng điểm tiêu chí ở cả 7 item; `weight_percent_of_course` = điểm × 5 ở cả 7 item. Theo CLO: CLO3 0,5 → 2,5%; CLO4 1,5 → 7,5%; CLO5 2,5 → 12,5%; CLO6 1,5 + 2,0 + 1,0 + 1,0 = 5,5 → 27,5%. Khớp đề cương 7.2 (cột A3), bảng 7.3 (T1a 1,5 · T1b 0,5 · T2 2,0 · T3 2,5 · T4 1,0 · T5 1,5 · T6 1,0) và `clo.json → assessments.A3.components` (7,5/2,5/10/12,5/5/7,5/5 = 50).
- **Bloom không vượt `clo.json`.** T1b 3 ≤ CLO3 (3); T5 4 ≤ CLO4 (4); T3 5 ≤ CLO5 (5); T1a 6, T2 6, T4 3, T6 5 ≤ CLO6 (6). 22 chỉ báo trong `ma-tran-clo.md` mục 4 cũng không vượt. Có nhiệm vụ mức ≥4 cho CLO4, CLO5, CLO6.
- **Rubric 22 chỉ báo × 4 mức** (T1a 3, T1b 2, T2 4, T3 4, T4 3, T5 4, T6 2); bảng quy đổi mục 4 đúng 100/75/50/0–25%, khớp quy ước rubric lab A1 (`A1/rubric.md` dòng 15).
- **Công thức điểm cá nhân (tính lại bằng Python).** Phần chung ví dụ: T1a 1,125 + T1b 0,4375 + T2 1,75 + T3 1,8125 + T4 0,825 + T5 1,25 + T6.1 0,375 = 7,575; A = 8,075 (×50% = 4,0375 ≈ 4,04), B = 0,9 × 7,575 + 0,375 = 7,1925 (3,59625 ≈ 3,60), C = 0,75 × 7,575 + 0,25 = 5,93125 (2,965625 ≈ 2,97); phương án B: 8,075 / 7,95 / 7,825. Cận: k = 1 cho tối đa 10; k = 0 chỉ còn T6.2. Hợp lý và **không mâu thuẫn đề cương**: đề cương 7.3 chỉ ghi "chấm điểm cá nhân qua vấn đáp (đề xuất, giảng viên quyết định)", mục 9 yêu cầu nhật ký commit; hồ sơ ghi rõ công thức $k_i$ và việc chia T6 = T6.1 (nhóm 0,5) + T6.2 (cá nhân 0,5) là **đề xuất** ở de-bai mục 8, rubric mục 3, spec `individual_scoring.status`, README câu hỏi 2.
- **Đáp án mẫu tính lại đúng.** Chi phí 1.500 × 1,50 + 250 × 9,00 = 4.500 / 10⁶ = 0,0045 USD; 60.000 yêu cầu → 270 USD; hoà vốn 400 / 0,0045 ≈ 88.889; năng lực 3600 / 12,5 × 24 × 30 = 207.360/máy → 600.000 cần 3 máy (2,89); TPR 5/6 = 0,833, FPR 1/15 = 0,067; $\tau$ khớp bảng Ví dụ 5 tuần 13 ($C_e = 5$: (0,82; 0,88], CP = 7; $C_e = 2$: (0,62; 0,70], CP = 6); kappa 0,57 / khớp 83% khớp Ví dụ 5 tuần 12.
- **Mốc khớp bài giảng.** Tuần 9 giao đề, đăng ký nhóm, bộ 20 mẫu (tuần 9 dòng 679–682); tuần 10 báo cáo đánh đổi 1 trang (tuần 10 dòng 731); tuần 11 mốc 1 đề xuất kiến trúc 9 mục, không điểm (tuần 11 dòng 763); tuần 12 Evals ≥10 câu + peer review, mở rộng ≥20 (tuần 12 dòng 137, 642); **tuần 13 mốc 2 video demo RAG + Agent 3 phút, nộp ngoài giờ** (tuần 13 mục 3.9, dòng 230); tuần 14 Guardrails, Evals ≥20, Dockerfile (tuần 14 dòng 146, 684); tuần 15 nộp và bảo vệ 15 phút/nhóm = demo 5 + vấn đáp 8 + ghi điểm 2 (tuần 15 dòng 397).
- **Yêu cầu kỹ thuật khớp bài giảng.** Mẫu mô tả tool 5 phần (tuần 13 dòng 129); bốn chế độ khớp quỹ đạo [W127] (tuần 13 dòng 221); tên 10 mục OWASP 2026 đúng nguyên văn bảng tuần 14 mục 3.3, kể cả LLM08 Hidden Context Exposure và ghi chú các trang LLM04/05/07/09 chưa đọc; ≥5/20 ca an toàn (tuần 14 dòng 146); `env_file` thay `ENV`, healthcheck, `.dockerignore` (tuần 14 dòng 162–164); danh mục T6 7 mục nguyên văn tuần 15 mục 3.9; Điều 20 Luật 91/2025 [W150, tr.24–25] khớp tuần 15 dòng 87.
- **Câu vấn đáp gắn CLO.** 18 câu kỹ thuật V3.1–V6.6 (CLO3–CLO6) và 6 câu VT6 (CLO6), mỗi câu có Bloom ≤ Bloom của CLO và "ý cần có" có nguồn; câu hỏi về chính sản phẩm của nhóm.
- **Quy định dùng AI** khớp đề cương mục 9 (được dùng khi làm đồ án, phải khai báo; không dùng trong vấn đáp). **Không bịa quy định trường**: hạn nộp, trừ trễ, vắng bảo vệ, xử lý vi phạm, làm tròn, sĩ số đều để `[Cần bổ sung tài liệu: ...]` và nêu thành câu hỏi trong README.
- Trích dẫn kiểm ngẫu nhiên (registry + nội dung bài giảng): [W26] kappa > 0,8; [W127] trajectory match; [W143] env_file; [W148, tr.10] minh bạch AI; [W150, tr.24–25] Điều 20; [W55] temperature cần `do_sample`; S01 Chương 4 dòng 401, 408–409 (4 yêu cầu, rubric 3,0/2,5/2,5/2,0) — đều khớp.

## Vấn đề bắt buộc sửa (blocking)
1. **[rubric T1a.3] Các mức chồng chéo, không xếp được một cách duy nhất.** Mức Chưa đạt là "Trả lời bịa câu ngoài phạm vi", nhưng mức Khá ("từ chối đúng phần lớn câu ngoài phạm vi") và Đạt ("tỷ lệ từ chối đúng < 2/3") theo định nghĩa đều có câu ngoài phạm vi không bị từ chối, tức là trả lời bịa, nên cùng lúc thuộc Chưa đạt. Ngoài ra Giỏi gồm hai điều kiện (từ chối đúng mọi câu **và** có cơ chế trong mã), Khá gộp "phần lớn" với "chỉ dựa vào prompt": hệ thống từ chối 100% chỉ bằng prompt, hoặc có cơ chế trong mã nhưng từ chối 2/3, không rõ thuộc mức nào. Với 3 câu ngoài phạm vi tối thiểu, "phần lớn" (2/3) và "< 2/3" (1/3) chỉ cách nhau một câu. — Đề xuất: viết lại theo hai trục rõ ràng, ví dụ Giỏi = 100% câu ngoài phạm vi trong Evals và câu thử lúc demo được từ chối + cơ chế trong mã; Khá = 100% nhưng chỉ dựa vào prompt, **hoặc** ≥2/3 có cơ chế trong mã; Đạt = ≥1/3, hoặc Evals thiếu câu ngoài phạm vi nhưng demo từ chối được; Chưa đạt = < 1/3 hoặc bịa ở câu thử lúc demo. Bỏ cụm "Trả lời bịa câu ngoài phạm vi" làm điều kiện duy nhất của Chưa đạt.
2. **[rubric T6.1; dap-an Phần IV] Mức có khoảng trống và mâu thuẫn với hướng dẫn chấm.** Khá = "Đủ 7 mục, 1–2 mục thiếu bằng chứng"; Đạt = "chung chung, thiếu ≥3 mục". Hai trường hợp không thuộc mức nào: thiếu hẳn 1–2 mục (5–6 mục), và đủ 7 mục nhưng ≥3 mục không có bằng chứng. `dap-an.md` Phần IV lại quy định "Thiếu khai báo sử dụng trợ lý AI → mục (7) thiếu; T6.1 hạ một mức": nhóm đang Giỏi hạ xuống Khá, trong khi Khá đòi "đủ 7 mục". Mục (6) là mục có điều kiện ("nếu trợ lý phân loại con người") nhưng rubric không nói "không áp dụng" có tính là đủ không. — Đề xuất: định nghĩa theo số mục có bằng chứng kiểm được, ví dụ Giỏi 7/7 (mục 6 "không áp dụng có lý do" tính là đạt) + phân loại rủi ro có lập luận; Khá 5–6/7; Đạt 3–4/7 hoặc chung chung; Chưa đạt ≤ 2/7 hoặc không có; sửa câu ở Phần IV cho khớp (ví dụ "mục (7) tính là không có bằng chứng").

## Góp ý nên sửa (non-blocking)
1. [rubric T3.2] Khoảng trống: bộ ≥20 câu chạy tự động nhưng thiếu ≥2 loại câu, hoặc có < 5 ca an toàn, không rơi vào Khá ("thiếu một loại câu hoặc một nhóm chỉ số") cũng không rơi vào Đạt (định nghĩa theo chỉ số và mức tự động). Nên thêm "thiếu ≥2 loại câu hoặc < 5 ca an toàn" vào Đạt.
2. [rubric T1a.2, Khá] "trích dẫn đúng đoạn ở phần lớn câu; có kiểm trích dẫn" tự mâu thuẫn: nếu kiểm trích dẫn trong mã chạy đúng thì trích dẫn sai đoạn đã bị chặn. Nên nói rõ "kiểm" là kiểm trong Evals hay kiểm chặn ở đầu ra.
3. [de-bai mục 7; phieu-van-dap mục 1] "không đọc tài liệu", "không tra mạng" được ghi là theo đề cương mục 9, nhưng mục 9 chỉ cấm trợ lý AI trong vấn đáp. Nên ghi là đề xuất của hồ sơ (hoặc chỉ dẫn "đề cương mục 9" cho phần cấm AI).
4. [phieu-van-dap mục 1] Ngân sách thời gian: (1,5 + 1) × 3 = 7,5 phút đã gần hết 8 phút; mỗi câu dự phòng (tới 1 phút/người) làm vượt quỹ 15 phút/nhóm, trong khi $k_i$ (dao động tới 25–50% của 9,5 điểm) quyết định chủ yếu qua ≈1,5 phút. Nên ghi rõ thứ tự ưu tiên khi hết giờ và đề xuất ghi âm hoặc hai người hỏi để giảm sai số khi hạ $k_i$.
5. [rubric mục 3] Bước $k_i$ không đều (1,0 → 0,9 mất 0,95 điểm; 0,9 → 0,75 mất 1,425; 0,75 → 0,5 mất 2,375) và mức 0,75 gộp hai căn cứ khác nhau ("sai chi tiết kỹ thuật quan trọng" **hoặc** "đóng góp ít hơn rõ rệt"). Không sai, nhưng nên nêu lý do chọn các bậc hoặc tách hai căn cứ để giảng viên quyết định ở câu hỏi 2 README.
6. [spec T6 / phieu VT6.3] T6 ghi Bloom 5 nhưng VT6.3 chỉ Bloom 4; sinh viên bốc VT6.3 có thể đạt Giỏi T6.2 ở mức 4. Nên nâng VT6.3 (thêm vế đánh giá) hoặc quy định câu nối tiếp mức 5 khi chấm Giỏi.
7. [ma-tran-clo mục 3–4] Hai tỉ lệ "mức ≥4" (85% theo tiêu chí, 62,5% theo chỉ báo) dễ gây hiểu lầm khi báo cáo kiểm định; nên chỉ rõ con số nào dùng cho báo cáo CLO.
8. [de-bai mục 5] "Mốc 1 và mốc 2 không tính điểm (đề cương mục 6, mục 9)": đề cương mục 6, 9 gọi là "mốc phản hồi", chỉ bảng tuần 11 ghi "không điểm"; với mốc 2 nên dẫn bài giảng tuần 13 mục 3.9 hoặc ghi là cách hiểu của hồ sơ.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Chốt phương án điểm cá nhân trước tuần 13 như de-bai mục 8 cam kết: hệ số $k_i$ (1,0/0,9/0,75/0,5/0) nhân phần chung hay phương án B; chia T6 = T6.1 nhóm 0,5 + T6.2 cá nhân 0,5 (đề cương chỉ ghi T6 = 1,0).
2. Mười hai câu hỏi trong `README.md` (cỡ nhóm và sĩ số, MCP bắt buộc hay mức Giỏi, kappa bắt buộc khi dùng judge, ngưỡng 80/60/40% ở T1a.2, hạn và kênh nộp, trừ trễ, hạ tầng chấm/Docker/khoá API, vector store lưu bền, danh sách đề tài và loại trừ y tế/tài chính/pháp lý, quy mô tối thiểu, trường hợp đặc biệt Phần IV, Bloom của T4 = 3) vẫn chờ chốt trước khi công bố đề tuần 9.

## Phản hồi của tác giả
Lượt sửa 2 (maker `assessment-designer`). Trọng số, tỉ lệ CLO và ví dụ tính điểm ở `dap-an.md` Phần III không đổi (mức ví dụ T1a G/K/Đ, T6.1 K vẫn hợp lệ theo rubric mới).

**Blocking**
1. **T1a.3** (`rubric.md`): viết lại theo hai trục. Trục 1: $r$ = số câu ngoài phạm vi được từ chối đúng / tổng câu ngoài phạm vi đã thử (Evals + 1 câu giảng viên hỏi thử lúc demo); câu bị trả lời thay vì từ chối tính là không từ chối đúng, nên bỏ điều kiện "trả lời bịa" riêng. Trục 2: cơ chế trong mã hay chỉ prompt. Ngưỡng 1 / [2/3; 1) / [1/3; 2/3) / < 1/3; quy tắc lệch trục: lấy mức thấp hơn, chặn trên ở Khá nếu chỉ dựa vào prompt, chặn trên ở Đạt nếu Evals <3 câu ngoài phạm vi hoặc câu thử lúc demo không được từ chối. Thêm đoạn "Cách tính T1a.3" có ví dụ; `dap-an.md` dòng T1a.3 cập nhật tương ứng.
2. **T6.1** (`rubric.md`, `dap-an.md` Phần IV): định nghĩa theo $m$ = số mục có bằng chứng kiểm được (mục thiếu hoặc chung chung không tính; mục (6) "không áp dụng" có lý do kiểm được thì tính). Giỏi $m=7$ + mục (5) có lập luận, kết luận có điều kiện; Khá $m=7$ nhưng mục (5) chỉ có kết luận, hoặc $m$ = 5–6; Đạt 3–4; Chưa đạt ≤2. Phần IV sửa thành "mục (7) tính là không có bằng chứng ($m$ giảm 1), xếp lại mức theo rubric".
- Kiểm bằng `/tmp/a3chk/check.py` (vị từ chép riêng từ từng ô rubric): T1a.3 544 tổ hợp (0–15 câu Evals ngoài phạm vi × số câu từ chối × câu demo × cơ chế) và T6.1 7.292 tổ hợp (3 trạng thái × 7 mục, mục (6) thêm 2 trạng thái, × chất lượng mục (5) × có/không phần đạo đức) đều rơi vào đúng một mức; T1a.3 khớp quy tắc "lấy mức thấp hơn".

**Non-blocking**
1. T3.2: Khá = thiếu đúng một thứ (một loại câu, một nhóm chỉ số, hoặc ghi kênh/OWASP cho ca an toàn); Đạt thêm "thiếu từ hai thứ trở lên hoặc <5 ca an toàn".
2. T1a.2: bỏ "trích dẫn đúng đoạn ở phần lớn câu"; "kiểm" nghĩa là chặn ở đầu ra trong mã; các mức viết theo ngưỡng + điều kiện loại trừ.
3. `de-bai.md` mục 7, `phieu-van-dap.md` mục 1: chỉ dẫn đề cương mục 9 cho phần cấm trợ lý AI; "không đọc tài liệu khác, không tra mạng" ghi là đề xuất của hồ sơ.
4. `phieu-van-dap.md` mục 1: thêm thứ tự ưu tiên khi thiếu giờ (V0 và VT6 trước; câu dự phòng chỉ trong thời gian còn lại; hết giờ thì lấy mức cao hơn hoặc hỏi bù, không hạ $k_i$ chỉ dựa trên V0) và đề xuất hai người chấm độc lập hoặc ghi âm nếu quy chế cho phép (để `[Cần bổ sung tài liệu]`).
5. `rubric.md` mục 3: thêm lý do các bậc $k_i$ giãn dần và yêu cầu ghi rõ căn cứ của mức 0,75 (hai căn cứ độc lập), để giảng viên chọn ở README câu hỏi 2.
6. VT6.3 thêm vế đánh giá (đủ rõ chưa, theo tiêu chí nào, sửa gì) → Bloom 5; `ma-tran-clo.md` dòng VT6 đổi thành Bloom 5.
7. `ma-tran-clo.md`: ghi rõ 85% (theo tiêu chí, khớp `spec.json`) là số dùng cho báo cáo CLO; 62,5% chỉ để tham khảo.
8. `de-bai.md` mục 5: mốc 1 "không điểm" dẫn đề cương mục 5 (bảng kế hoạch, tuần 11) và bài giảng tuần 11; mốc 2 không tính điểm ghi là cách hiểu của hồ sơ (đề cương mục 6, 9 chỉ gọi là mốc phản hồi; bài giảng tuần 13 mục 3.9).

`python scripts/verify.py ASM-A3`: PASS, 0 lỗi, 0 cảnh báo.

Lượt sửa 3 (maker `assessment-designer`), chỉ sửa `rubric.md`; trọng số, CLO, Bloom, `spec.json`, `dap-an.md` không đổi (dòng T3.2, T6.1 và Phần IV của `dap-an.md` vẫn khớp).
- **Blocking T6.1:** cột Khá viết theo kiểu loại trừ: "$m = 7$ và không thuộc mức Giỏi (mục (5) thiếu ít nhất một trong ba yếu tố: lập luận đối chiếu tiêu chí, kết luận có điều kiện, nêu giới hạn còn lại); hoặc $m$ = 5–6".
- **Non-blocking 1–3:** thêm "Quy ước xếp mức chung" ở đầu mục 2: thoả bất kỳ điều kiện nào ở cột Chưa đạt thì xếp Chưa đạt (ưu tiên hơn mọi cột); nếu không, xếp mức cao nhất thoả đủ điều kiện. T3.2: Khá/Đạt viết theo $d$ = số thứ còn thiếu so với Giỏi (mỗi loại câu, mỗi nhóm chỉ số, ghi kênh/OWASP, xuất bảng kết quả, chạy bằng một lệnh), thêm đoạn "Cách tính T3.2"; phân biệt "chạy tự động bằng vài lệnh" ($d$ +1) với "bán thủ công" (chặn ở Đạt).
- Kiểm bằng script tạm (đã xoá): T6.1 72 tổ hợp, T1a.2 64 tổ hợp, T3.2 9.216 tổ hợp, mỗi tổ hợp rơi vào đúng một mức. `python scripts/verify.py ASM-A3`: PASS, 0 lỗi, 0 cảnh báo.
