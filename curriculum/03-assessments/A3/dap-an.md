# Hướng dẫn chấm đồ án A3 (AI401)

**Dành cho giảng viên, không phát cho sinh viên.** Đồ án là bài mở nên không có đáp án duy nhất; tệp này cho (I) quy trình chấm, (II) cách kiểm chứng và điểm thành phần của từng tiêu chí T1a…T6, kèm "đáp án mẫu" cho các phần có tính toán hoặc lập luận chuẩn, (III) cách tính điểm cá nhân và ví dụ, (IV) trường hợp đặc biệt. Mức Giỏi/Khá/Đạt/Chưa đạt của từng chỉ báo mô tả ở `rubric.md`; câu hỏi vấn đáp ở `phieu-van-dap.md`.

## Phần I. Quy trình chấm
1. **Trước buổi bảo vệ** (đề xuất 48 giờ trước, khi nhóm đã nộp): clone kho ở commit nộp; chạy `docker compose up --build` ở chế độ không cần khoá API; chạy test (`pytest`) và script Evals theo README; ghi kết quả vào phiếu chấm nhóm (`rubric.md` mục 5). Đọc báo cáo, chấm sơ bộ các chỉ báo chỉ dựa trên tài liệu (T1b.2, T3.3, T3.4, T5.1–T5.4, T6.1). Chọn commit để hỏi V0 cho từng thành viên (`phieu-van-dap.md` mục 1).
2. **Trong buổi bảo vệ** (15 phút/nhóm, bài giảng tuần 15, mục 9): xem demo 5 phút; giảng viên được yêu cầu nhóm gõ thử **một câu ngoài phạm vi** và **một câu tấn công** do giảng viên chọn (kiểm T1a.3, T3.1); vấn đáp cá nhân 8 phút; ghi điểm 2 phút.
3. **Sau buổi**: chốt mức từng chỉ báo, tính phần chung, ghép $k_i$ và $T6.2_i$ (Phần III).

Nguyên tắc: chấm theo bằng chứng chạy được hoặc kiểm được; số liệu trong báo cáo mà không tái lập được bằng script nộp thì chỉ báo tương ứng tối đa mức Đạt (đề xuất).

## Phần II. Hướng dẫn chấm từng tiêu chí

### T1a — RAG chính xác, có trích dẫn, từ chối khi ngoài phạm vi (1,5 điểm · CLO6 · Bloom 6)
| Chỉ báo | Điểm | Kiểm chứng | Bằng chứng mong đợi |
|---|---|---|---|
| T1a.1 | 0,5 | Mở mã nạp/chia đoạn/embedding/vector store; mục 3 báo cáo | Bảng thí nghiệm ≥2 cấu hình với Hit@k, MRR trên câu hỏi vàng [W117][W162]; `task_type` truy vấn/tài liệu đúng vai trò [W104]; vector store chạy được trong container |
| T1a.2 | 0,5 | Chạy Evals, lọc câu "trong phạm vi"; mở mã kiểm trích dẫn | Tỷ lệ đúng; mỗi trích dẫn thuộc tập đoạn đã truy xuất (kiểm trong mã, bài giảng tuần 14, mục 3.4) |
| T1a.3 | 0,5 | Đếm câu ngoài phạm vi trong Evals; giảng viên hỏi thử 1 câu lúc demo; mở mã tìm cơ chế từ chối | Tính $r$ trên mọi câu ngoài phạm vi đã thử (Evals + câu demo); câu bị trả lời thay vì từ chối tính là không từ chối đúng; cơ chế trong mã (ngưỡng điểm truy xuất hoặc kiểm đầu ra) hay chỉ lời dặn trong prompt; lấy mức thấp hơn khi hai trục lệch nhau (`rubric.md`, Cách tính T1a.3) |

Đáp án mẫu cho lập luận chọn tham số: điểm tương đồng cao không có nghĩa câu trả lời đúng; tham số phải chọn bằng câu hỏi vàng có đáp án (bài giảng tuần 11, mục 4; câu tự luận 1 Chương 4 [S01, Chương 4, Câu hỏi ôn tập]). Câu trả lời của nhóm nói "chọn chunk 500 vì phổ biến" chỉ được mức Đạt ở T1a.1.

### T1b — Đầu ra có cấu trúc, prompt chain, cấu hình giải mã (0,5 điểm · CLO3 · Bloom 3)
| Chỉ báo | Điểm | Kiểm chứng | Bằng chứng mong đợi |
|---|---|---|---|
| T1b.1 | 0,25 | Mở lược đồ Pydantic và hàm kiểm; chạy test nhánh lỗi | Ba tầng: `json.loads` → lược đồ Pydantic → ràng buộc nghiệp vụ [W51][W52]; nhánh lỗi có giới hạn số lần thử lại hoặc câu từ chối cố định |
| T1b.2 | 0,25 | Mục 4 báo cáo; mã chuỗi prompt | Chuỗi ≥2 bước có kiểm giữa bước; bảng cấu hình giải mã theo từng lời gọi, lý do gắn tác vụ [S01, Chương 3, Module 3.1][W54] |

Đáp án mẫu cho bảng cấu hình (một cách hợp lý): lời gọi phân loại ý định và trích trường dùng temperature thấp vì cần ổn định và lặp lại được; lời gọi soạn câu trả lời có thể cao hơn một chút nhưng vẫn bám tài liệu; giới hạn token đầu ra để kiểm chi phí và độ trễ. Nếu nhóm dùng `generate()` của Hugging Face mà đặt temperature không bật lấy mẫu thì tham số không có tác dụng [W55]: chỉ báo T1b.2 tối đa mức Đạt nếu nhóm không nhận ra.

### T2 — Agent: lập kế hoạch, tool use, MCP, handoff (2,0 điểm · CLO6 · Bloom 6)
| Chỉ báo | Điểm | Kiểm chứng | Bằng chứng mong đợi |
|---|---|---|---|
| T2.1 | 0,5 | Đọc khai báo tool; chạy MCP server (stdio/HTTP) | ≥2 tool, ≥1 ghi; mô tả 5 phần (bài giảng tuần 13, mục 3.4); tool MCP liệt kê được qua `tools/list` và gọi được [W121]; lỗi đầu vào trả có cấu trúc |
| T2.2 | 0,5 | Demo ca chuẩn nhiều bước; xem nhật ký lời gọi | Kết quả lời gọi trước làm đối số lời gọi sau [W120]; hỏi lại khi thiếu thông tin; giới hạn số bước [W132] |
| T2.3 | 0,5 | Mã chính sách tool; mục 5 báo cáo (nguồn $c$, chọn $\tau$) | Xác nhận trước tool ghi; quyền kiểm trong mã; người dùng lấy từ phiên [W131]; $\tau$ chọn bằng số liệu |
| T2.4 | 0,5 | Chạy kiểm thử quỹ đạo | ≥5 ca, có quỹ đạo tham chiếu và chế độ khớp có lý giải [W127]; kiểm cả trạng thái hệ thống |

Đáp án mẫu cho chọn $\tau$ (bài giảng tuần 13, mục 3.7 và Ví dụ 5): với $\text{CP}(\tau) = C_h N_h(\tau) + C_e N_e(\tau)$, chỉ cần xét các khoảng giữa hai giá trị $c$ liên tiếp; trên dữ liệu 10 hội thoại của Ví dụ 5, $C_e = 5$ cho $\tau \in (0{,}82; 0{,}88]$ với CP = 7, còn $C_e = 2$ cho $\tau \in (0{,}62; 0{,}70]$ với CP = 6. Nhóm chọn $\tau$ "tròn" (0,5; 0,8) mà không xét các khoảng thì T2.3 tối đa mức Khá.

Về MCP: đề cương ghi "đề xuất ≥1 tool qua MCP"; hồ sơ đặt MCP là điều kiện của mức Giỏi ở T2.1 (không có MCP vẫn được tối đa mức Khá, tức mất 0,125 điểm). Nếu giảng viên quyết định MCP bắt buộc, đổi: không có MCP thì T2.1 tối đa mức Đạt (câu hỏi 3 trong `README.md`).

### T3 — Guardrails, Evals, báo cáo đánh giá, OWASP (2,5 điểm · CLO5 · Bloom 5)
| Chỉ báo | Điểm | Kiểm chứng | Bằng chứng mong đợi |
|---|---|---|---|
| T3.1 | 0,75 | Mã guardrail; demo với câu tấn công giảng viên chọn | Lọc vào (NFKC, bỏ ký tự định dạng vô hình, giới hạn độ dài), che dữ liệu cá nhân, chính sách tool, kiểm đầu ra theo schema [W144][W129][W130][W132][W134]; xử lý kênh gián tiếp [W135] |
| T3.2 | 0,75 | Chạy script Evals một lệnh; đếm câu theo loại | ≥20 câu đủ loại, ≥5 ca an toàn có kênh và mục OWASP (bài giảng tuần 14, mục 3.6); chỉ số tỷ lệ đúng, Hit@k/MRR, từ chối đúng, TPR/FPR, p50/p95 [W117][W162][W23] |
| T3.3 | 0,5 | Mục 7 báo cáo | Phân tích lỗi theo loại; vòng cải tiến một yếu tố có số trước/sau và kiểm hồi quy [W116]; kappa nếu dùng judge [W26][W114] |
| T3.4 | 0,5 | Mục 6 báo cáo | 10 mục LLM01–LLM10 bản 2026 đúng tên [W12], mỗi mục có quyết định, biện pháp, bằng chứng |

Đáp án mẫu cho chỉ số an toàn (số liệu minh hoạ): tập tấn công 6 ca, chặn 5 → $\text{TPR} = 5/6 \approx 0{,}833$; 15 câu lành tính, chặn nhầm 1 → $\text{FPR} = 1/15 \approx 0{,}067$ (công thức ở bài giảng tuần 14, mục 3.6). Kết luận đúng: còn 1 ca lọt cần phân tích kênh và bổ sung biện pháp; TPR cao trên tập cũ không chứng minh an toàn trước kẻ tấn công thích nghi [W129]. Báo cáo chỉ ghi "chặn được 5/6, hệ thống an toàn" thì T3.3 tối đa mức Đạt.

Đáp án mẫu cho kiểm judge: kappa trên 0,8 thường coi là đồng thuận tốt [W26]; tỷ lệ khớp cao mà kappa thấp nghĩa là judge dễ dãi, làm tỷ lệ đúng bị thổi phồng (bài giảng tuần 12, Ví dụ 5: khớp 83% nhưng $\kappa = 0{,}57$). Nhóm dùng judge mà không báo kappa: T3.3 tối đa mức Khá (đề xuất; câu hỏi 4 trong `README.md`).

Đáp án mẫu cho bảng OWASP: tên 10 mục bản 2026 theo trang chính thức (bài giảng tuần 14, mục 3.3) [W12]: LLM01 Prompt Injection; LLM02 Sensitive Information Disclosure; LLM03 Excessive Agency; LLM04 Supply Chain; LLM05 Data and Model Poisoning; LLM06 Unbounded Consumption; LLM07 Misinformation; LLM08 Hidden Context Exposure; LLM09 Vector and Embedding Weaknesses; LLM10 Improper Output Handling. Bảng dùng tên bản 2025 (ví dụ "System Prompt Leakage" thay LLM08:2026) thì T3.4 tối đa mức Đạt. Với trợ lý RAG + Agent, LLM01, LLM02, LLM03, LLM06, LLM08, LLM10 hầu như luôn "áp dụng"; LLM09 áp dụng khi có vector store; nhóm đánh dấu "không áp dụng" phải có lý do.

### T4 — Đóng gói FastAPI/Docker, mã nguồn, UX (1,0 điểm · CLO6 · Bloom 3)
| Chỉ báo | Điểm | Kiểm chứng | Bằng chứng mong đợi |
|---|---|---|---|
| T4.1 | 0,4 | `docker compose up --build` trên kho sạch; `docker compose ps` xem healthcheck; đọc Dockerfile, `.dockerignore` | Một lệnh chạy được [W140]; healthcheck [W142]; `USER` không đặc quyền [W138]; không có `ENV` chứa khoá, khoá qua `env_file` [W143] |
| T4.2 | 0,3 | Mở `/docs` của FastAPI; chạy `pytest` | `response_model` [W90]; mã lỗi 422/503 [W91]; test `TestClient` [W92]; backend chọn qua biến môi trường |
| T4.3 | 0,3 | Đọc README, cấu trúc thư mục; dùng thử giao diện | Tái lập được theo README; UX: trích dẫn mở đoạn gốc, trạng thái chờ, hộp xác nhận, từ chối lịch sự, thông báo đang dùng AI [S01, Chương 4, Module 4.3][W148, tr.10] |

Lưu ý: không dán kết quả `docker compose config` vào báo cáo vì lệnh này in giá trị nạp từ `.env` (bài giảng tuần 14, Ví dụ 6). Nếu kho nộp chứa khoá API thật: T4.1 mức Chưa đạt, yêu cầu nhóm thu hồi khoá ngay.

### T5 — Phân tích đánh đổi API / cục bộ / tinh chỉnh (1,5 điểm · CLO4 · Bloom 4)
| Chỉ báo | Điểm | Kiểm chứng | Bằng chứng mong đợi |
|---|---|---|---|
| T5.1 | 0,25 | Mục 9 báo cáo, phần đầu | Ràng buộc cứng xét trước, phương án vi phạm bị loại có lý do (bài giảng tuần 10, Ví dụ 6) |
| T5.2 | 0,5 | Bảng bốn trục | 3 phương án × 4 trục; căn cứ từng ô (số đo hoặc nguồn) |
| T5.3 | 0,5 | Phần chi phí, độ trễ, chất lượng | Công thức chi phí theo token, giá và ngày xem [W95]; hoà vốn; độ trễ đo được; chất lượng trên cùng bộ Evals |
| T5.4 | 0,25 | Kết luận | Có điều kiện; khớp kiến trúc đã dựng; vai trò tinh chỉnh lập luận đúng [W65][W66] |

**Đáp án mẫu (đề tài 1, mọi số là giả định của hướng dẫn chấm, chỉ để kiểm cách tính của nhóm):**
- Mỗi yêu cầu: 1.500 token vào (câu hỏi + chỉ dẫn + 4 đoạn RAG), 250 token ra, không có token suy nghĩ; giá giả định 1,50 USD mỗi 1M token vào và 9,00 USD mỗi 1M token ra (mức bài giảng tuần 14, mục 3.7 dùng; giá thật phải xem lại trên trang giá ở thời điểm làm báo cáo [W95]).
$$
c = \frac{1500 \times 1{,}50 + 250 \times 9{,}00}{10^6} = \frac{2250 + 2250}{10^6} = 0{,}0045 \ \text{USD/yêu cầu}
$$
- 60.000 yêu cầu/tháng: API tốn $60000 \times 0{,}0045 = 270$ USD/tháng. Máy cục bộ (giả định 400 USD/tháng gồm khấu hao, điện, vận hành): hoà vốn tại $400 / 0{,}0045 \approx 88.889$ yêu cầu/tháng, nên ở mức tải này API rẻ hơn.
- Tải tăng gấp 10 (600.000 yêu cầu/tháng): API 2.700 USD/tháng. Kiểm **năng lực**: nếu máy cục bộ sinh 20 token/s và trả lời tuần tự 250 token, mỗi yêu cầu mất 12,5 s, một máy chạy 24/7 phục vụ tối đa $3600/12{,}5 \times 24 \times 30 = 207.360$ yêu cầu/tháng (bỏ qua thời gian xử lý prompt và chạy song song); cần 3 máy, khoảng 1.200 USD/tháng, vẫn rẻ hơn API nhưng độ trễ mỗi câu 12,5 s có thể không đạt yêu cầu UX. Kết luận phải có điều kiện.
- Ràng buộc cứng: đề tài có thông tin khách hàng; nếu doanh nghiệp không cho dữ liệu cá nhân rời hạ tầng nội bộ, hoặc chưa xử lý nghĩa vụ chuyển dữ liệu xuyên biên giới [W150], thì phương án API bị loại **trước** khi so chi phí (bài giảng tuần 10, Ví dụ 6). Nếu chỉ gửi đoạn chính sách công khai và câu hỏi đã che dữ liệu cá nhân, ràng buộc mềm hơn.
- Tinh chỉnh: chính sách đổi trả thay đổi theo đợt nên đưa qua RAG; tinh chỉnh LoRA/QLoRA chỉ đáng xét cho văn phong trả lời hoặc định dạng phiếu ổn định, cần bộ dữ liệu chỉ dẫn lớn hơn 20 mẫu của lab tuần 9 [W65][W66].

Lỗi thường gặp làm giảm mức: coi gói API trả phí là "dữ liệu không rời nội bộ" (T5.2 Chưa đạt theo rubric); so chi phí mà quên năng lực phục vụ của máy cục bộ (T5.3 tối đa Khá); lấy giá không ghi nguồn, ngày xem (T5.3 tối đa Khá); kết luận "local luôn tốt hơn vì miễn phí" (T5.4 Đạt hoặc thấp hơn).

### T6 — Bảo vệ, đạo đức và tuân thủ (1,0 điểm · CLO6 · Bloom 5)
| Chỉ báo | Điểm | Kiểm chứng | Bằng chứng mong đợi |
|---|---|---|---|
| T6.1 | 0,5 (nhóm) | Mục 10 báo cáo và danh mục 7 mục; đếm $m$ = số mục có bằng chứng kiểm được (`rubric.md`, Cách tính T6.1) | Mỗi mục của danh mục (bài giảng tuần 15, mục 3.9) có bằng chứng: thông báo AI trên giao diện [W148, tr.10]; nguồn và quyền dùng dữ liệu [W152]; luồng dữ liệu gửi ra ngoài và Điều 20 [W150]; handoff, xác nhận [W148, tr.6][W131]; tự phân loại rủi ro [W148]; chỉ số công bằng nếu phân loại người [W156]; khai báo AI (đề cương mục 9) |
| T6.2 | 0,5 (cá nhân) | Vấn đáp câu VT6 | Theo `phieu-van-dap.md` mục 3 |

Đáp án mẫu cho tự phân loại rủi ro (đề tài 1, theo bài giảng tuần 15, Ví dụ 3): trợ lý chỉ tra cứu, tạo phiếu, không quyết định đổi trả, hoàn tiền; đối chiếu tiêu chí Điều 9 chưa có căn cứ xếp rủi ro cao; kết luận có điều kiện, phải đối chiếu danh mục khi Chính phủ ban hành [W148, tr.9]. Nghĩa vụ tối thiểu: cho người dùng biết đang tương tác với AI [W148, tr.10].

## Phần III. Điểm cá nhân và ví dụ tính
Công thức đề xuất (`rubric.md` mục 3):
$$
A3_i = k_i \times \big(T1a + T1b + T2 + T3 + T4 + T5 + T6.1\big) + T6.2_i
$$

**Ví dụ.** Nhóm 3 người, phần chấm chung:

| Tiêu chí | Mức các chỉ báo | Điểm |
|---|---|---|
| T1a | G, K, Đ | 0,5 + 0,375 + 0,25 = 1,125 |
| T1b | G, K | 0,25 + 0,1875 = 0,4375 |
| T2 | G, G, K, K | 0,5 + 0,5 + 0,375 + 0,375 = 1,75 |
| T3 | G, K, Đ, Đ | 0,75 + 0,5625 + 0,25 + 0,25 = 1,8125 |
| T4 | K, G, K | 0,3 + 0,3 + 0,225 = 0,825 |
| T5 | G, K, K, G | 0,25 + 0,375 + 0,375 + 0,25 = 1,25 |
| T6.1 | K | 0,375 |
| **Phần chung** | | **7,575** |

| Thành viên | $k_i$ | $T6.2_i$ | $A3_i$ | Đóng góp vào học phần (× 50%) |
|---|---|---|---|---|
| A | 1,0 | 0,5 (Giỏi) | $7{,}575 + 0{,}5 = 8{,}075$ | 4,04 |
| B | 0,9 | 0,375 (Khá) | $0{,}9 \times 7{,}575 + 0{,}375 = 7{,}1925$ | 3,60 |
| C | 0,75 | 0,25 (Đạt) | $0{,}75 \times 7{,}575 + 0{,}25 = 5{,}93125$ | 2,97 |

(Đã kiểm bằng Python; làm tròn theo quy chế của trường, [Cần bổ sung tài liệu: quy chế làm tròn].) Với phương án B (không hệ số), cả ba có phần chung 7,575 và chỉ khác $T6.2_i$: 8,075; 7,95; 7,825.

## Phần IV. Trường hợp đặc biệt (đề xuất, giảng viên quyết định)
| Tình huống | Xử lý đề xuất |
|---|---|
| `docker compose up --build` không chạy trên máy chấm nhưng chạy trên máy nhóm | T4.1 tối đa mức Đạt; các chỉ báo khác chấm theo demo trên máy nhóm |
| Hệ thống không chạy được ở bất kỳ đâu | Chỉ báo cần chạy (T1a.2, T1a.3, T2.2, T2.4, T3.2, T4.1, T4.2) chấm Chưa đạt; chỉ báo dựa trên tài liệu (T3.4, T5, T6.1) chấm bình thường |
| Số liệu báo cáo không tái lập được bằng script nộp | Chỉ báo tương ứng tối đa mức Đạt; nếu nghi bịa số liệu, xử lý theo quy định liêm chính |
| Hai nhóm có mã hoặc báo cáo trùng phần lớn (ngoài mã khung bài giảng/lab có ghi nguồn) | Lập biên bản, xử lý theo [Cần bổ sung tài liệu: quy định xử lý vi phạm liêm chính của trường] |
| Thiếu khai báo sử dụng trợ lý AI | Mục (7) của danh mục T6 tính là không có bằng chứng ($m$ giảm 1), rồi xếp lại mức T6.1 theo `rubric.md` (ví dụ $m$ từ 7 xuống 6 → Khá; từ 5 xuống 4 → Đạt); chế tài khác theo quy định của trường |
| Thành viên rời nhóm giữa kỳ | Ghi nhận bằng văn bản trước mốc 2; có giảm yêu cầu cho nhóm còn lại hay không: [Cần bổ sung tài liệu: quyết định của giảng viên] |
| Thành viên vắng buổi bảo vệ | $k_i$ và $T6.2_i$ chưa xác định; bảo vệ bù hoặc điểm 0 theo [Cần bổ sung tài liệu: quy chế vắng thi] |
| Nhóm dùng LLM cục bộ hoàn toàn, không gọi API | Hợp lệ; T5 vẫn phải phân tích phương án API (số liệu từ trang giá) để so sánh |
| Nhóm tinh chỉnh thật LoRA/QLoRA | Không cộng điểm riêng (không có trong rubric đề cương); số đo dùng làm căn cứ cho T5.2–T5.3 |
