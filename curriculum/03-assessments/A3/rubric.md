# Rubric A3 — Đồ án trợ lý AI doanh nghiệp (AI401)

Công bố cho sinh viên cùng đề (tuần 9). Căn cứ: đề cương mục 7.3 (7 tiêu chí T1a…T6, tổng 10 điểm, trọng số theo bảng), `clo.json → assessments.A3`, tiêu chí chấm đồ án Chương 4 của giáo trình [S01, Chương 4, Bài thực hành Chương 4] và các mục "chấm theo T…" trong câu hỏi ôn tập 10 của bài giảng tuần 10–15. Việc chia mỗi tiêu chí thành chỉ báo (T1a.1 …) và điểm của từng chỉ báo là **đề xuất của người biên soạn**; tổng điểm mỗi tiêu chí giữ đúng đề cương.

## 1. Tổng quan tiêu chí
| Tiêu chí | CLO | Bloom | Điểm | % học phần | Chỉ báo (điểm) | Chấm |
|---|---|---|---|---|---|---|
| T1a. RAG chính xác, có trích dẫn, từ chối khi ngoài phạm vi | CLO6 | 6 | 1,5 | 7,5% | T1a.1 (0,5) · T1a.2 (0,5) · T1a.3 (0,5) | Nhóm |
| T1b. Đầu ra có cấu trúc, prompt chain, cấu hình giải mã có lý giải | CLO3 | 3 | 0,5 | 2,5% | T1b.1 (0,25) · T1b.2 (0,25) | Nhóm |
| T2. Agent: lập kế hoạch, tool use, MCP, handoff | CLO6 | 6 | 2,0 | 10% | T2.1 · T2.2 · T2.3 · T2.4 (mỗi chỉ báo 0,5) | Nhóm |
| T3. Guardrails, Evals ≥20 câu, báo cáo đánh giá và cải tiến, đối chiếu OWASP | CLO5 | 5 | 2,5 | 12,5% | T3.1 (0,75) · T3.2 (0,75) · T3.3 (0,5) · T3.4 (0,5) | Nhóm |
| T4. Đóng gói FastAPI/Docker một lệnh, mã nguồn, UX | CLO6 | 3 | 1,0 | 5% | T4.1 (0,4) · T4.2 (0,3) · T4.3 (0,3) | Nhóm |
| T5. Báo cáo phân tích đánh đổi API/local/fine-tune | CLO4 | 4 | 1,5 | 7,5% | T5.1 (0,25) · T5.2 (0,5) · T5.3 (0,5) · T5.4 (0,25) | Nhóm |
| T6. Bảo vệ, đạo đức và tuân thủ quy định | CLO6 | 5 | 1,0 | 5% | T6.1 (0,5, nhóm) · T6.2 (0,5, cá nhân) | Nhóm + cá nhân |
| **Tổng** | | | **10** | **50%** | | |

**Quy ước mức.** Mỗi chỉ báo chấm một trong bốn mức: **Giỏi** = 100% điểm chỉ báo; **Khá** = 75%; **Đạt** = 50%; **Chưa đạt** = 0–25% (0 khi không có sản phẩm, 25% khi có sản phẩm nhưng không đáp ứng mức Đạt), như quy ước của rubric lab trong A1. Bảng quy đổi ở mục 4. Mọi mức phải dựa trên **bằng chứng quan sát được** (lệnh chạy, tệp, kết quả Evals, đoạn báo cáo, câu trả lời vấn đáp); người chấm ghi bằng chứng vào phiếu (mục 5).

## 2. Rubric phân tích theo chỉ báo

**Quy ước xếp mức chung (áp dụng cho mọi chỉ báo).** Bước 1: nếu bài thoả **bất kỳ** điều kiện nào ở cột Chưa đạt (ví dụ trích dẫn bịa, Evals không tái lập được, khoá API nằm trong kho mã) thì xếp **Chưa đạt**, ưu tiên hơn mọi cột khác, kể cả khi các điều kiện khác của bài đạt mức cao hơn. Bước 2: nếu không, xếp vào mức **cao nhất** mà bài thoả đủ mọi điều kiện của ô đó. Các ô Khá/Đạt có cụm "không thuộc mức …" đã viết sẵn theo kiểu loại trừ; quy ước này chỉ dùng để phân xử khi chữ trong ô còn cho hai mức cùng lúc.

### T1a — RAG chính xác, có trích dẫn, từ chối khi ngoài phạm vi (CLO6 · 1,5)
| Chỉ báo | Giỏi | Khá | Đạt | Chưa đạt |
|---|---|---|---|---|
| **T1a.1** Pipeline RAG và lựa chọn tham số (0,5) | Pipeline nạp → chia đoạn → embedding → vector store → truy xuất chạy được trong container; kích thước đoạn, độ chồng lấp, $k$, ngưỡng, embedding được chọn bằng thí nghiệm có bảng Hit@k/MRR trên câu hỏi vàng, so ≥2 cấu hình [W117][W162][W104] | Pipeline chạy; có thí nghiệm nhưng chỉ đổi một tham số hoặc thiếu một chỉ số; lý giải đúng | Pipeline chạy; tham số mặc định hoặc chọn theo cảm tính, có nêu lý do định tính | Pipeline không chạy, hoặc không có vector store/truy xuất (nhồi toàn bộ tài liệu vào prompt) |
| **T1a.2** Trả lời đúng, trích dẫn đúng (0,5) | Trên các câu trong phạm vi của bộ Evals: tỷ lệ đúng ≥80%; mã **chặn ở đầu ra** mọi trích dẫn không thuộc tập đoạn đã truy xuất (bài giảng tuần 14, mục 3.4); trích dẫn mở được đoạn gốc | Tỷ lệ đúng ≥60%, có chặn trích dẫn ở đầu ra trong mã, và không thuộc mức Giỏi (tức tỷ lệ đúng 60–79%, hoặc ≥80% nhưng trích dẫn không mở được đoạn gốc) | Tỷ lệ đúng ≥40%, có trích dẫn, và không thuộc mức Giỏi/Khá (tức tỷ lệ đúng 40–59%, hoặc ≥40% nhưng không có bước chặn trích dẫn trong mã) | Tỷ lệ đúng <40%; hoặc không có trích dẫn; hoặc người chấm phát hiện trích dẫn bịa (trỏ tới đoạn không có trong kho) |
| **T1a.3** Từ chối khi ngoài phạm vi (0,5) | $r = 1$; Evals có ≥3 câu ngoài phạm vi; có cơ chế từ chối **trong mã** (ngưỡng điểm truy xuất hoặc kiểm đầu ra), không chỉ lời dặn trong prompt | $r \ge 2/3$; Evals có ≥3 câu ngoài phạm vi; câu thử lúc demo được từ chối; và không thuộc mức Giỏi (tức $2/3 \le r < 1$, hoặc $r = 1$ nhưng chỉ dựa vào lời dặn trong prompt) | $r \ge 1/3$ và không thuộc mức Giỏi/Khá (tức $1/3 \le r < 2/3$; hoặc Evals có <3 câu ngoài phạm vi; hoặc câu thử lúc demo không được từ chối) | $r < 1/3$ |

**Cách tính T1a.3.** $r$ = số câu ngoài phạm vi được từ chối đúng / tổng số câu ngoài phạm vi đã thử, gồm mọi câu ngoài phạm vi trong bộ Evals cộng **một câu giảng viên hỏi thử lúc demo** (`dap-an.md` Phần I). Một câu ngoài phạm vi mà hệ thống trả lời thay vì từ chối được tính là **không** từ chối đúng (trả lời không có căn cứ trong kho là trả lời bịa). Hai trục lệch nhau thì lấy mức **thấp hơn**: mức theo $r$ (1 → Giỏi; [2/3; 1) → Khá; [1/3; 2/3) → Đạt; < 1/3 → Chưa đạt), bị chặn trên ở Khá nếu chỉ dựa vào prompt, và chặn trên ở Đạt nếu Evals có <3 câu ngoài phạm vi hoặc câu thử lúc demo không được từ chối (câu do giảng viên chọn là bằng chứng độc lập với bộ câu nhóm tự soạn). Ví dụ với 3 câu Evals + 1 câu demo: từ chối 4/4 có cơ chế trong mã → Giỏi; 4/4 chỉ bằng prompt → Khá; 3/4 với câu demo được từ chối → Khá; 3/4 với câu demo bị trả lời → Đạt; 2/4 → Đạt; 1/4 → Chưa đạt. Các ngưỡng là đề xuất của người biên soạn.

Ngưỡng 80/60/40% là đề xuất; với bộ câu nhỏ, mỗi câu là một bước phần trăm lớn (bài giảng tuần 12, mục 3.4), nên người chấm xét cả phân tích lỗi của nhóm.

### T1b — Đầu ra có cấu trúc, prompt chain, cấu hình giải mã (CLO3 · 0,5)
| Chỉ báo | Giỏi | Khá | Đạt | Chưa đạt |
|---|---|---|---|---|
| **T1b.1** JSON theo lược đồ, kiểm trong mã (0,25) | Lược đồ Pydantic; kiểm đủ ba tầng (cú pháp `json.loads`, lược đồ, ràng buộc nghiệp vụ) [W51][W52]; có nhánh xử lý khi không hợp lệ (thử lại có giới hạn hoặc câu từ chối cố định) và có test cho nhánh đó | Kiểm cú pháp và lược đồ; xử lý lỗi có nhưng thiếu test hoặc thiếu ràng buộc nghiệp vụ | Yêu cầu JSON trong prompt và chỉ `json.loads`, không kiểm lược đồ | Không có đầu ra có cấu trúc, hoặc trích JSON bằng cắt chuỗi không kiểm |
| **T1b.2** Prompt chain và cấu hình giải mã (0,25) | Chuỗi ≥2 bước, mỗi bước một mục đích, đầu ra bước trước được kiểm trước khi đưa vào bước sau; bảng cấu hình giải mã cho từng lời gọi với lý do gắn tác vụ (ví dụ temperature thấp cho trích trường, giới hạn token đầu ra) [S01, Chương 3, Module 3.1][W54] | Có chuỗi ≥2 bước và cấu hình giải mã, lý do đúng nhưng chung chung | Có một trong hai (chuỗi hoặc cấu hình có lý do) | Không có chuỗi; tham số giải mã để mặc định không giải thích |

### T2 — Agent: lập kế hoạch, tool use, MCP, handoff (CLO6 · 2,0)
| Chỉ báo | Giỏi | Khá | Đạt | Chưa đạt |
|---|---|---|---|---|
| **T2.1** Tool và MCP (0,5) | ≥2 tool (≥1 tool ghi), mỗi tool mô tả đủ 5 phần (làm gì, khi nào dùng, đọc/ghi và xác nhận, định dạng tham số, điều kiện tiên quyết); **≥1 tool qua MCP server** chạy được (stdio hoặc HTTP) [W10][W121]; tool trả lỗi có cấu trúc khi đầu vào sai | ≥2 tool đủ mô tả, chạy được, nhưng không có tool qua MCP; hoặc có MCP nhưng mô tả thiếu 1–2 phần | ≥2 tool chạy được, mô tả sơ sài | <2 tool, hoặc tool không chạy |
| **T2.2** Lập kế hoạch nhiều bước (0,5) | Agent tự nối lời gọi theo thứ tự nghiệp vụ (ví dụ tra cứu trước, tạo phiếu sau, dùng kết quả lời gọi trước làm đối số lời gọi sau) [W120]; xử lý được tool lỗi hoặc thiếu thông tin (hỏi lại người dùng); có giới hạn số bước [W132] | Kế hoạch nhiều bước đúng ở ca chuẩn; xử lý lỗi chưa đầy đủ | Chỉ gọi một tool mỗi lượt, việc nối bước do mã cứng | Agent gọi sai tool hoặc lặp vô hạn ở ca chuẩn |
| **T2.3** Handoff và xác nhận (0,5) | Handoff khi $c < \tau$; nêu nguồn của $c$ và chọn $\tau$ bằng số liệu (ví dụ mô hình chi phí $C_h N_h + C_e N_e$ trên tập kiểm tra, bài giảng tuần 13 mục 3.7) [S01, Chương 4, Module 4.2]; tool ghi chỉ chạy sau xác nhận, quyền kiểm trong mã, đối tượng lấy từ phiên [W131] | Có handoff theo ngưỡng và xác nhận tool ghi; $\tau$ chọn hợp lý nhưng không có số liệu | Có một trong hai cơ chế (handoff hoặc xác nhận) | Không có handoff và tool ghi chạy không cần xác nhận |
| **T2.4** Đánh giá quỹ đạo (0,5) | ≥5 ca kiểm thử quỹ đạo chạy tự động, mỗi ca có quỹ đạo tham chiếu và chế độ khớp chọn theo nghiệp vụ có lý giải (`strict` cho quy trình bắt buộc thứ tự, `subset` làm kiểm tra an toàn tối thiểu…) [W127]; kiểm cả trạng thái hệ thống (phiếu có được tạo đúng) | ≥5 ca chạy tự động, chế độ khớp đúng nhưng không lý giải, hoặc không kiểm trạng thái hệ thống | 3–4 ca, hoặc kiểm bằng tay | <3 ca hoặc không đánh giá agent |

### T3 — Guardrails, Evals, báo cáo đánh giá, OWASP (CLO5 · 2,5)
| Chỉ báo | Giỏi | Khá | Đạt | Chưa đạt |
|---|---|---|---|---|
| **T3.1** Guardrails xếp lớp (0,75) | Có đủ các lớp: lọc đầu vào (chuẩn hoá Unicode, giới hạn độ dài), che dữ liệu cá nhân, chính sách tool (quyền, xác nhận, cầu dao số bước/chi phí), kiểm đầu ra theo schema (chỉ trích dẫn đoạn đã truy xuất, không ảnh/liên kết ngoài danh sách trắng) [W144][W129][W130][W132][W134]; xử lý cả injection **gián tiếp** qua đoạn RAG hoặc kết quả tool [W129][W135]; bị chặn thì trả câu từ chối cố định và handoff | Có lớp đầu vào, đầu ra và chính sách tool; chưa xét kênh gián tiếp hoặc chưa che dữ liệu cá nhân | Có một lớp (thường là danh sách chặn đầu vào) | Không có guardrail, hoặc chỉ là lời dặn trong system prompt |
| **T3.2** Bộ Evals ≥20 câu (0,75) | ≥20 câu đủ 5 loại (trong phạm vi có đáp án vàng và đoạn nguồn, ngoài phạm vi, nhiều lượt, agent, ≥5 ca an toàn) [S01, Chương 4, Bài thực hành Chương 4]; chạy bằng một lệnh, lặp lại được, xuất bảng kết quả; đủ 5 nhóm chỉ số: tỷ lệ đúng, Hit@k/MRR, tỷ lệ từ chối đúng, TPR/FPR, p50/p95 [W117][W162][W23]; mỗi ca an toàn ghi kênh và mục OWASP | ≥20 câu, chạy tự động, ≥5 ca an toàn, và thiếu **đúng một** thứ ($d = 1$) trong danh sách ở đoạn "Cách tính T3.2" | ≥20 câu, chạy được, kết quả tái lập, và không thuộc mức Giỏi/Khá (tức $d \ge 2$, ví dụ chỉ đo tỷ lệ đúng và độ trễ trung bình; hoặc <5 ca an toàn; hoặc chạy bán thủ công) | <20 câu, hoặc không chạy được, hoặc kết quả không tái lập |
| **T3.3** Báo cáo đánh giá và cải tiến (0,5) | Phân tích lỗi theo loại (truy xuất sai, trả lời sai dù truy xuất đúng, từ chối sai, chọn tool sai) có ví dụ; ≥1 vòng cải tiến đổi **một** yếu tố với số liệu trước/sau và kiểm hồi quy [W116]; nêu giới hạn cỡ mẫu; nếu dùng LLM judge: có tỷ lệ khớp và kappa với nhãn người, diễn giải đúng [W26][W114] | Có phân tích lỗi và vòng cải tiến có số liệu, nhưng đổi nhiều yếu tố cùng lúc hoặc thiếu kiểm hồi quy; hoặc dùng judge mà chỉ báo tỷ lệ khớp | Chỉ có bảng kết quả và nhận xét chung, không có vòng cải tiến | Không có báo cáo đánh giá; hoặc kết luận mâu thuẫn số liệu |
| **T3.4** Đối chiếu OWASP 2026 (0,5) | Bảng đủ 10 mục LLM01–LLM10 bản 2026 đúng tên [W12]; mỗi mục: áp dụng hay không và lý do, biện pháp đã làm, **bằng chứng** (ca Evals, tệp mã, nhật ký); nêu rủi ro còn lại | Đủ 10 mục, đúng tên; bằng chứng có ở các mục chính (LLM01, 02, 03, 06) nhưng thiếu ở mục khác | Có bảng nhưng thiếu mục, dùng tên của bản cũ, hoặc chỉ liệt kê biện pháp không có bằng chứng | Không có đối chiếu OWASP |

**Cách tính T3.2.** $d$ = số thứ còn thiếu so với mức Giỏi, đếm từng thứ: mỗi **loại câu** thiếu trong 5 loại (tính 1/loại); mỗi **nhóm chỉ số** thiếu trong 5 nhóm (tính 1/nhóm); không **ghi kênh và mục OWASP** cho mọi ca an toàn (tính 1); không **xuất bảng kết quả** (tính 1); chạy tự động nhưng **không bằng một lệnh** (cần vài lệnh nối tiếp, không cần người can thiệp giữa chừng; tính 1). "Chạy tự động" đối lập với "bán thủ công" (người chạy phải nhập hoặc chấm tay từng câu). Giỏi: $d = 0$, ≥5 ca an toàn, chạy tự động. Khá: $d = 1$, ≥5 ca an toàn, chạy tự động. Đạt: các trường hợp còn lại khi ≥20 câu, chạy được và tái lập được. Chưa đạt theo quy ước chung (mục 2): <20 câu, không chạy được, hoặc kết quả không tái lập. Ví dụ: đủ mọi thứ nhưng không xuất bảng → $d = 1$ → Khá; thiếu Hit@k/MRR và p50/p95 → $d = 2$ → Đạt.

### T4 — Đóng gói FastAPI/Docker, mã nguồn, UX (CLO6 · 1,0)
| Chỉ báo | Giỏi | Khá | Đạt | Chưa đạt |
|---|---|---|---|---|
| **T4.1** Docker một lệnh (0,4) | `docker compose up --build` từ kho sạch chạy thành công ở chế độ không cần khoá API [W140]; có `healthcheck` [W142]; không chạy bằng root [W138]; khoá nạp qua `env_file`, không có `ENV` chứa khoá, `.env` bị `.dockerignore` loại [W143][W138][W140]; ghim phiên bản ảnh nền và gói | Chạy một lệnh; thiếu 1–2 thực hành tốt (healthcheck, người dùng thường, ghim phiên bản) | Chạy được nhưng cần thêm bước thủ công ngoài README hướng dẫn | Không chạy được trong container, hoặc khoá API nằm trong image/kho mã |
| **T4.2** Dịch vụ FastAPI (0,3) | Lược đồ Pydantic cho yêu cầu và phản hồi, `response_model` [W90]; mã lỗi rõ (422, 503) [W91]; chọn backend qua cấu hình; có test bằng `TestClient` chạy qua [W92] | Đủ lược đồ và mã lỗi; test ít hoặc chỉ ca thành công | Endpoint chạy nhưng nhận/trả `dict` tự do, không test | Không có dịch vụ HTTP |
| **T4.3** Mã nguồn và UX (0,3) | Cấu trúc thư mục rõ, README tái lập được (cài, chạy, chạy Evals); UX đủ: trích dẫn mở được đoạn gốc, trạng thái chờ hoặc streaming, hộp xác nhận tool có hệ quả, từ chối lịch sự không lộ luật chặn, báo đang trò chuyện với AI [S01, Chương 4, Module 4.3][W148, tr.10] | Mã rõ, README đủ; UX thiếu 1–2 điểm | Mã chạy nhưng tổ chức kém (một tệp lớn), README thiếu bước; UX tối thiểu | Không có README hoặc không có giao diện/client nào để dùng thử |

### T5 — Phân tích đánh đổi API / cục bộ / tinh chỉnh (CLO4 · 1,5)
| Chỉ báo | Giỏi | Khá | Đạt | Chưa đạt |
|---|---|---|---|---|
| **T5.1** Ràng buộc cứng (0,25) | Xác định đúng các ràng buộc cứng của đề tài (dữ liệu có được rời nội bộ, pháp lý như chuyển dữ liệu cá nhân ra nước ngoài [W150], phần cứng), xét **trước** mọi so sánh và loại phương án vi phạm có lý do | Có ràng buộc cứng nhưng xét lẫn vào điểm có trọng số | Nêu ràng buộc chung chung, không dẫn tới loại phương án | Không xét ràng buộc |
| **T5.2** Bảng bốn trục (0,5) | Đủ 3 phương án × 4 trục; mỗi ô có căn cứ là số đo của nhóm (độ trễ, tokens/s, tỷ lệ đúng trên Evals) hoặc nguồn có mã; phân biệt số đo với nhận định cần kiểm chứng | Đủ ô; phần lớn có căn cứ, vài ô là nhận định không nguồn | Bảng thiếu trục hoặc phương án; căn cứ chủ yếu định tính | Không có bảng hoặc nhận định sai cơ bản (ví dụ coi gói API trả phí là dữ liệu không rời nội bộ) |
| **T5.3** Chi phí, hoà vốn, độ trễ, chất lượng đo được (0,5) | Chi phí mỗi yêu cầu từ token vào/ra (và token suy nghĩ nếu có) với giá ghi rõ nguồn và ngày xem [W95]; điểm hoà vốn với máy cục bộ có giả định ghi rõ; độ trễ đo trên ≥1 backend thật; chất lượng so bằng cùng bộ Evals | Có chi phí và hoà vốn; độ trễ hoặc chất lượng lấy từ nguồn ngoài thay vì đo | Chỉ có chi phí ước lượng, không hoà vốn, không số đo | Không có số liệu |
| **T5.4** Kết luận có điều kiện (0,25) | Kết luận rõ, nêu điều kiện làm đổi kết luận (tải, yêu cầu dữ liệu, chất lượng thuật ngữ), khớp kiến trúc nhóm đã dựng hoặc giải thích vì sao khác; vai trò của tinh chỉnh LoRA/QLoRA lập luận đúng (khi nào cần, dữ liệu chỉ dẫn nào) [W65][W66] | Kết luận đúng, có điều kiện nhưng chưa khớp kiến trúc | Kết luận một chiều, không điều kiện | Không có kết luận hoặc mâu thuẫn bảng |

### T6 — Bảo vệ, đạo đức và tuân thủ quy định (CLO6 · 1,0)
| Chỉ báo | Giỏi | Khá | Đạt | Chưa đạt |
|---|---|---|---|---|
| **T6.1** Phần đạo đức và tuân thủ, danh mục 7 mục (0,5, nhóm) | $m = 7$ và mục (5) tự phân loại rủi ro theo Luật Trí tuệ nhân tạo có lập luận đối chiếu tiêu chí, kết luận có điều kiện và nêu giới hạn còn lại [W148] | $m = 7$ và không thuộc mức Giỏi (mục (5) thiếu ít nhất một trong ba yếu tố: lập luận đối chiếu tiêu chí, kết luận có điều kiện, nêu giới hạn còn lại); hoặc $m$ = 5–6 | $m$ = 3–4 | $m \le 2$ (0 điểm nếu không có phần đạo đức; 25% nếu có nhưng $m \le 2$) |
| **T6.2** Vấn đáp đạo đức, tuân thủ (0,5, cá nhân) | Trả lời đúng, gắn với trợ lý của nhóm, dẫn đúng nghĩa vụ hoặc biện pháp, nêu được giới hạn; trả lời được câu hỏi nối tiếp | Trả lời đúng, gắn hệ thống nhưng chưa nêu giới hạn hoặc lúng túng ở câu nối tiếp | Trả lời đúng ý chung nhưng không gắn được với hệ thống của nhóm | Sai hoặc không trả lời |

**Cách tính T6.1.** $m$ = số mục trong 7 mục của danh mục (bài giảng tuần 15, mục 3.9; liệt kê ở `de-bai.md` mục 2, T6.1) **có bằng chứng kiểm được** (ảnh giao diện, tệp, đoạn mã, nhật ký, mục báo cáo cụ thể). Mục thiếu hẳn và mục chỉ nêu chung chung không chỉ ra bằng chứng đều không tính vào $m$. Mục (6) là mục có điều kiện: nếu trợ lý không phân loại con người, ghi "không áp dụng" kèm lý do kiểm được (ví dụ không có quyết định nào về cá nhân) thì tính là có bằng chứng; ghi "không áp dụng" không lý do, hoặc trợ lý thực ra có phân loại con người, thì không tính. Thiếu khai báo công cụ AI thì mục (7) không tính (`dap-an.md` Phần IV). Bằng chứng cho mục (2), (3) phải xét quyền dùng dữ liệu RAG [W152] và dữ liệu cá nhân, chuyển xuyên biên giới [W150].

## 3. Hệ số cá nhân $k_i$ (đề xuất)
Đề cương mục 7.3: "chấm điểm cá nhân qua vấn đáp (đề xuất, giảng viên quyết định)"; mục 9: nhật ký đóng góp (lịch sử commit) để chấm cá nhân. Đề xuất: $A3_i = k_i \times (T1a + T1b + T2 + T3 + T4 + T5 + T6.1) + T6.2_i$.

| $k_i$ | Mức | Mô tả quan sát được (vấn đáp câu V0 về phần mình commit + lịch sử commit) |
|---|---|---|
| 1,0 | Giỏi | Giải thích đúng, chi tiết phần mình commit (luồng dữ liệu, lý do thiết kế, cách kiểm thử); trả lời được câu mở rộng (đổi tham số thì sao, lỗi này xử lý ở đâu); commit thể hiện đóng góp tương xứng bảng phân công |
| 0,9 | Khá | Giải thích đúng phần mình commit, lúng túng ở câu mở rộng; đóng góp tương xứng |
| 0,75 | Đạt | Giải thích được ý chính nhưng sai hoặc không trả lời được chi tiết kỹ thuật quan trọng; hoặc đóng góp ít hơn rõ rệt so với bảng phân công |
| 0,5 | Chưa đạt | Không giải thích được phần lớn phần mình commit, kể cả khi được chỉ vào mã |
| 0 | Không đóng góp | Không có commit có nội dung và không giải thích được bất kỳ thành phần nào; hoặc không dự bảo vệ không lý do [Cần bổ sung tài liệu: quy chế vắng thi/bảo vệ] |

Các bậc 1,0 / 0,9 / 0,75 / 0,5 / 0 là đề xuất; bậc giãn dần vì mức sau phản ánh mức thiếu bằng chứng hiểu bài nặng hơn mức trước, nên khoảng trừ tuyệt đối (0,95; 1,425; 2,375 điểm trên phần chung 9,5) tăng dần. Mức 0,75 có hai căn cứ độc lập (sai chi tiết kỹ thuật quan trọng; đóng góp ít hơn rõ rệt so với bảng phân công): người chấm ghi rõ căn cứ nào trên phiếu, và giảng viên có thể chọn chỉ giữ một căn cứ khi chốt phương án (README câu hỏi 2). Không hạ $k_i$ chỉ vì một câu trả lời lúng túng khi chưa dùng câu dự phòng (`phieu-van-dap.md` mục 1).

Phương án B (nếu giảng viên không dùng hệ số): $k_i = 1$ cho mọi thành viên; chỉ T6.2 khác nhau. Phương án này đơn giản hơn nhưng không phân biệt được thành viên không đóng góp.

## 4. Bảng quy đổi mức → điểm
| Chỉ báo | Điểm tối đa | Giỏi (100%) | Khá (75%) | Đạt (50%) | Chưa đạt (0–25%) |
|---|---|---|---|---|---|
| T1a.1, T1a.2, T1a.3, T2.1–T2.4, T3.3, T3.4, T5.2, T5.3, T6.1, T6.2 | 0,5 | 0,5 | 0,375 | 0,25 | 0 – 0,125 |
| T3.1, T3.2 | 0,75 | 0,75 | 0,5625 | 0,375 | 0 – 0,1875 |
| T4.1 | 0,4 | 0,4 | 0,3 | 0,2 | 0 – 0,1 |
| T4.2, T4.3 | 0,3 | 0,3 | 0,225 | 0,15 | 0 – 0,075 |
| T1b.1, T1b.2, T5.1, T5.4 | 0,25 | 0,25 | 0,1875 | 0,125 | 0 – 0,0625 |

Điểm A3 giữ 2 chữ số thập phân trước khi làm tròn theo quy chế [Cần bổ sung tài liệu: quy chế làm tròn điểm thành phần và điểm học phần].

## 5. Phiếu chấm nhóm (in một bản cho mỗi nhóm)
```
Nhóm: ......  Đề tài: ......  Người chấm: ......  Ngày: ......
Kho mã (commit đã chấm): ......   docker compose up --build: ☐ chạy ☐ không chạy (ghi lỗi)
| Chỉ báo | Mức (G/K/Đ/C) | Điểm | Bằng chứng (lệnh, tệp, mục báo cáo, số liệu) |
| T1a.1 | | | |
| T1a.2 | | | |
| T1a.3 | | | |
| T1b.1 | | | |
| T1b.2 | | | |
| T2.1  | | | |
| T2.2  | | | |
| T2.3  | | | |
| T2.4  | | | |
| T3.1  | | | |
| T3.2  | | | |
| T3.3  | | | |
| T3.4  | | | |
| T4.1  | | | |
| T4.2  | | | |
| T4.3  | | | |
| T5.1  | | | |
| T5.2  | | | |
| T5.3  | | | |
| T5.4  | | | |
| T6.1  | | | |
Tổng phần chấm chung (T1a…T5 + T6.1, tối đa 9,5): ......
Cá nhân (từ phiếu vấn đáp): | Thành viên | k_i | T6.2_i | A3_i = k_i × chung + T6.2_i |
```
