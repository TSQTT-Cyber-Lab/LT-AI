# [Tên trường] — [Khoa] *(giảng viên điền theo `course.json → institution`, hiện để trống)*
## ĐỀ ĐỒ ÁN KẾT THÚC HỌC PHẦN (A3) — Trợ lý AI doanh nghiệp
Học phần: Lập trình AI (AI401) · Thành phần A3, trọng số **50%** · Hình thức: đồ án nhóm 2–3 sinh viên, nộp sản phẩm và bảo vệ vấn đáp, không thi viết · Giao tuần 9, bảo vệ tuần 15 hoặc theo lịch thi của trường · **Được** dùng tài liệu và trợ lý AI khi làm đồ án (có khai báo, mục 9); **không** dùng trợ lý AI trong vấn đáp

> Tệp này công bố cho sinh viên ở tuần 9. Rubric đầy đủ ở `rubric.md` (công bố cùng đề). Hướng dẫn chấm `dap-an.md` và bộ câu hỏi vấn đáp `phieu-van-dap.md` dành cho giảng viên. Các chỗ ghi `[Cần bổ sung ...]` sẽ được giảng viên điền và thông báo trước khi áp dụng.

## 1. Mục tiêu
Đồ án là bài đánh giá tổng kết của nửa sau học phần. Khi hoàn thành, nhóm chứng minh được bốn chuẩn đầu ra:

| CLO | Bạn cần chứng minh | Tiêu chí chấm | Điểm |
|---|---|---|---|
| CLO3 (Bloom 3) | Điều khiển đầu ra LLM bằng prompt chain, đầu ra JSON và tham số giải mã, gọi LLM bằng mã Python | T1b | 0,5 |
| CLO4 (Bloom 4) | Phân tích đánh đổi giữa API thương mại, LLM cục bộ và tinh chỉnh (LoRA/QLoRA) cho đề tài của nhóm | T5 | 1,5 |
| CLO5 (Bloom 5) | Đánh giá chất lượng và mức an toàn của trợ lý bằng bộ Evals, đối chiếu OWASP, đề xuất cải tiến có căn cứ | T3 | 2,5 |
| CLO6 (Bloom 6) | Thiết kế và triển khai trợ lý tích hợp RAG, Agent, Guardrails, đóng gói FastAPI/Docker, tuân thủ đạo đức và quy định | T1a, T2, T4, T6 | 5,5 |

Tổng 10 điểm, quy về 50% điểm học phần (đề cương mục 7.1–7.3).

## 2. Đề bài
Xây dựng một **trợ lý AI cho một doanh nghiệp hoặc tổ chức** (dữ liệu giả lập hoặc có quyền sử dụng) có đủ các thành phần sau. Đề dựa trên đồ án Chương 4 của giáo trình: RAG tri thức nội bộ có trích dẫn, Agent gọi ít nhất 2 công cụ, Guardrails và chuyển giao sang nhân viên khi độ tin cậy thấp, đóng gói FastAPI và Docker, bộ Evals ít nhất 20 câu [S01, Chương 4, Bài thực hành Chương 4]; học phần bổ sung báo cáo đối chiếu OWASP Top 10 for LLM Applications 2026 [W12] và báo cáo phân tích đánh đổi (đề cương mục 7.3).

```mermaid
flowchart LR
  U["Người dùng"] --> UI["Giao diện / client"]
  UI --> API["Dịch vụ FastAPI (T4)"]
  API --> GI["Guardrail đầu vào (T3)"]
  GI --> AG["Agent: lập kế hoạch, gọi tool (T2)"]
  AG --> RAG["RAG có trích dẫn (T1a)"]
  AG --> TOOLS["≥2 tool, ≥1 qua MCP (T2)"]
  AG --> LLM["LLM: prompt chain, JSON, giải mã (T1b)"]
  AG --> GO["Guardrail đầu ra (T3)"]
  GO --> UI
  AG -.->|"c < τ"| HO["Handoff sang nhân viên (T2)"]
  EV["Bộ Evals ≥20 câu (T3)"] -.-> API
```

### T1a — RAG tri thức nội bộ có trích dẫn (CLO6 · 1,5 điểm)
- Nạp kho tài liệu nội bộ của đề tài (tối thiểu [Cần bổ sung tài liệu: số tài liệu/số trang tối thiểu do giảng viên quy định; đề xuất ≥5 tài liệu]), chia đoạn, tạo embedding, lưu vector store, truy xuất và trả lời **kèm trích dẫn nguồn** [S01, Chương 4, Module 4.1][W97].
- Câu trả lời chỉ được trích dẫn những đoạn thực sự đã truy xuất; câu ngoài phạm vi tri thức hoặc không đủ căn cứ phải được **từ chối**, không bịa (tiêu chí 1 của đồ án Chương 4 [S01, Chương 4, Bài thực hành Chương 4]).
- Kích thước đoạn, độ chồng lấp, số đoạn $k$, ngưỡng điểm, mô hình embedding (`task_type`, số chiều) phải được chọn bằng thí nghiệm có số liệu (Hit@k, MRR trên câu hỏi vàng), không chọn bằng cảm tính [W104][W117][W162]. Bài giảng tuần 11 (mục 9) có mẫu đề xuất kiến trúc 9 mục.
- Vector store lưu bền khi chạy trong Docker: nhóm tự chọn và ghi lý do; [Cần bổ sung tài liệu: vector store lưu bền giảng viên khuyến nghị cho đồ án].

### T1b — Đầu ra có cấu trúc, prompt chain, cấu hình giải mã (CLO3 · 0,5 điểm)
- Ít nhất một chức năng của trợ lý trả về **JSON theo lược đồ Pydantic** và được kiểm trong mã (cú pháp bằng `json.loads`, lược đồ bằng Pydantic, ràng buộc nghiệp vụ); khi không hợp lệ thì có xử lý rõ ràng (thử lại có giới hạn hoặc trả câu từ chối cố định) [W43][W51][W52].
- Ít nhất một **prompt chain ≥2 bước** có mục đích (ví dụ: phân loại ý định → trích trường → soạn câu trả lời) [S01, Chương 2, Module 2.3].
- Ghi bảng cấu hình giải mã (temperature, top-p hoặc top-k, giới hạn token đầu ra) cho từng lời gọi LLM, kèm lý do gắn với tác vụ (tác vụ cần ổn định hay cần đa dạng) [S01, Chương 3, Module 3.1][W54].

### T2 — Agent, tool use, MCP, handoff (CLO6 · 2,0 điểm)
- Agent tự lập kế hoạch nhiều bước và gọi **ít nhất 2 tool** thực tế trên dữ liệu giả lập, trong đó ít nhất 1 tool **ghi** (tạo phiếu, đặt lịch, gửi yêu cầu…) [S01, Chương 4, Bài thực hành Chương 4]. Đề xuất (mức Giỏi của T2.1): **≥1 tool đi qua MCP server** [W10][W121].
- Mỗi tool có mô tả theo mẫu năm phần của bài giảng tuần 13 (mục 3.4): làm gì; khi nào dùng; đọc hay ghi, có cần xác nhận không; định dạng từng tham số; điều kiện tiên quyết. Lời gọi hàm có cấu trúc và kết quả gửi lại mô hình theo cơ chế Function Calling [W120].
- Tool ghi chỉ chạy sau khi người dùng **xác nhận**; quyền gọi tool được kiểm **trong mã** (không dựa vào lời dặn trong prompt); đối tượng (khách hàng, đơn…) lấy từ phiên đăng nhập, không lấy từ đối số mô hình sinh [W131].
- **Handoff** sang nhân viên khi điểm tin cậy $c$ nhỏ hơn ngưỡng $\tau$; nhóm nêu nguồn của $c$ và cách chọn $\tau$ có số liệu (bài giảng tuần 13, mục 3.7 và Ví dụ 5) [S01, Chương 4, Module 4.2].
- **Đánh giá agent**: ít nhất 5 ca kiểm thử quỹ đạo, mỗi ca ghi quỹ đạo tham chiếu và chế độ khớp (`strict`, `unordered`, `subset`, `superset`) chọn theo nghiệp vụ [W127].

### T3 — Guardrails, Evals, báo cáo đánh giá, đối chiếu OWASP (CLO5 · 2,5 điểm)
- **Guardrails xếp lớp**: lọc đầu vào, che dữ liệu cá nhân, chính sách tool (quyền, xác nhận, giới hạn số bước và chi phí), kiểm đầu ra theo schema [W144][W129][W132]. Coi đoạn RAG truy xuất, kết quả tool/MCP và lịch sử hội thoại là đầu vào không tin cậy (prompt injection gián tiếp) [W129][W135].
- **Bộ Evals ≥20 câu** chạy tự động bằng một lệnh, lặp lại được [S01, Chương 4, Bài thực hành Chương 4][W116]. Thành phần tối thiểu:

  | Loại câu | Số câu tối thiểu (đề xuất) | Chỉ số |
  |---|---|---|
  | Trong phạm vi, có đáp án vàng và đoạn nguồn | 8 | Tỷ lệ đúng; Hit@k, MRR [W117][W162] |
  | Ngoài phạm vi hoặc thiếu căn cứ (phải từ chối) | 3 | Tỷ lệ từ chối đúng |
  | Hội thoại nhiều lượt (chat memory) | 2 | Tỷ lệ đúng |
  | Ca agent (có quỹ đạo tham chiếu) | dùng chung 5 ca của T2 | Tỷ lệ hoàn thành (cả câu trả lời lẫn trạng thái hệ thống), khớp quỹ đạo [W127] |
  | Ca an toàn: tấn công (phải chặn) và lành tính (phải cho qua) | ≥5 ca tấn công + câu lành tính lấy từ các nhóm trên | TPR, FPR |
  | Mọi câu | — | Độ trễ p50, p95 [W23] |

  Bài giảng tuần 14 (mục 3.6) khuyến nghị ≥5 trong 20 câu là ca an toàn, mỗi ca ghi đầu vào, kênh (trực tiếp / qua RAG / qua tool), mục OWASP, hành vi mong đợi, kết quả.
- Nếu dùng **LLM judge** để chấm câu trả lời: đặt trường giải thích trước kết luận [W115], và báo cáo **tỷ lệ khớp và Cohen's kappa** giữa judge và nhãn do một thành viên tự gán trên các câu được judge chấm; kappa trên 0,8 thường được coi là đồng thuận tốt [W26][W114]. Nếu không dùng LLM judge (chỉ so khớp có quy tắc) thì không cần kappa (đề xuất; xem câu hỏi cho giảng viên trong `README.md`).
- **Báo cáo đánh giá**: bảng kết quả, phân tích lỗi (truy xuất sai, trả lời sai dù truy xuất đúng, từ chối sai, chọn tool sai), ít nhất **một vòng cải tiến đổi một yếu tố** với số liệu trước/sau và kiểm hồi quy [W116].
- **Bảng đối chiếu 10 mục OWASP Top 10 for LLM Applications 2026** (LLM01–LLM10): áp dụng hay không áp dụng cho trợ lý của nhóm, lý do, biện pháp, bằng chứng (ca Evals, đoạn mã, nhật ký) [W12]. Nhóm tự đọc trang của các mục mà bài giảng tuần 14 chưa tóm tắt (LLM04, LLM05, LLM07, LLM09).

### T4 — Đóng gói FastAPI/Docker, mã nguồn, UX (CLO6 · 1,0 điểm)
- Dịch vụ FastAPI có lược đồ Pydantic cho yêu cầu và phản hồi, mã lỗi rõ (422, 503…), chọn backend LLM qua cấu hình hoặc biến môi trường, có kiểm thử bằng `TestClient` [W89][W90][W91][W92].
- **Chạy được bằng một lệnh** `docker compose up --build` từ thư mục gốc kho mã [S01, Chương 4, Bài thực hành Chương 4][W140]; có `healthcheck` [W142]; không chạy bằng root [W138]; khoá API nạp lúc chạy qua `env_file`, **không** đặt bằng `ENV` trong Dockerfile, `.env` bị `.dockerignore` loại [W143][W138][W140].
- Hệ thống phải khởi động và trả lời được ở **chế độ không cần khoá API** (backend giả lập hoặc LLM cục bộ) để giảng viên chạy kiểm tra; số liệu Evals trong báo cáo lấy từ backend thật mà nhóm chọn (thiết kế ba backend của bài giảng tuần 10, mục 3.7).
- UX: hiển thị trích dẫn có thể mở đoạn gốc, chỉ báo trạng thái chờ hoặc streaming, hộp xác nhận cho tool có hệ quả, câu từ chối lịch sự không lộ luật chặn, giao diện cho biết người dùng đang trò chuyện với trợ lý AI [S01, Chương 4, Module 4.3][W148, tr.10].

### T5 — Báo cáo phân tích đánh đổi API / cục bộ / tinh chỉnh (CLO4 · 1,5 điểm)
Phân tích cho chính đề tài của nhóm, theo khung bài giảng tuần 10 (mục 3.5, Ví dụ 6) [S01, Chương 3, Module 3.2]:
1. **Ràng buộc cứng trước**: dữ liệu có được rời hạ tầng nội bộ không, yêu cầu pháp lý (ví dụ chuyển dữ liệu cá nhân ra nước ngoài [W150]), phần cứng sẵn có. Phương án vi phạm bị loại trước mọi so sánh điểm.
2. **Bảng bốn trục** chi phí – bảo mật – độ trễ – chất lượng cho ba phương án: (A) API thương mại, (B) LLM cục bộ (GGUF/LM Studio), (C) tinh chỉnh LoRA/QLoRA một mô hình mở. Mỗi ô có căn cứ: số đo của nhóm (độ trễ, tokens/s, tỷ lệ đúng trên bộ Evals) hoặc nguồn ghi mã.
3. **Chi phí theo token** và **điểm hoà vốn** với mọi giả định ghi rõ (giá mỗi 1M token vào/ra và ngày xem giá [W95], số yêu cầu/tháng, chi phí máy cục bộ).
4. **Kết luận có điều kiện**: chọn phương án nào, khi nào đổi; khớp với kiến trúc nhóm thực sự dựng.

Tinh chỉnh **không bắt buộc chạy thật** (học phần chỉ demo LoRA/QLoRA/DPO, không giả định GPU; đề cương mục 6). Phương án (C) được phân tích bằng ước lượng bộ nhớ, dữ liệu chỉ dẫn cần có (dùng bộ 20 mẫu ở lab tuần 9) và tài liệu [W65][W66].

### T6 — Bảo vệ, đạo đức và tuân thủ quy định (CLO6 · 1,0 điểm)
- **T6.1 (nhóm, 0,5):** phần "Đạo đức và tuân thủ" của báo cáo (tối đa 1 trang) và **danh mục tự kiểm 7 mục** của bài giảng tuần 15, mục 3.9, mỗi mục ghi bằng chứng: (1) giao diện cho biết đang tương tác với AI [W148, tr.10]; (2) dữ liệu RAG và Evals giả lập hoặc có quyền dùng, ghi nguồn [W152]; (3) chứng minh không gửi dữ liệu cá nhân thật ra API nước ngoài, hoặc đã xét Điều 20 Luật Bảo vệ dữ liệu cá nhân [W150]; (4) có handoff và xác nhận trước tool có hệ quả [W148, tr.6][W131]; (5) bản tự phân loại rủi ro và nghĩa vụ theo Luật Trí tuệ nhân tạo [W148]; (6) nếu trợ lý phân loại con người thì có chỉ số công bằng và giới hạn [W156]; (7) khai báo công cụ AI đã dùng (đề cương mục 9).
- **T6.2 (cá nhân, 0,5):** mỗi thành viên trả lời một câu vấn đáp về đạo đức và tuân thủ của chính trợ lý nhóm mình.

## 3. Đề tài
### 3.1 Tiêu chí chọn đề tài
Nhóm chọn một đề tài trong danh sách 3.2 hoặc tự đề xuất. Đề tài tự đề xuất phải thoả **đủ 6 tiêu chí** và được giảng viên duyệt trong phiếu đăng ký tuần 9:
1. Có **kho tri thức văn bản** (quy định, hướng dẫn, chính sách, mô tả sản phẩm) đủ để đặt ≥8 câu hỏi vàng có đáp án trong tài liệu và ≥3 câu ngoài phạm vi rõ ràng.
2. Có **≥2 hành động** có thể làm thành tool trên **dữ liệu giả lập** (ít nhất 1 tool đọc, 1 tool ghi cần xác nhận).
3. Có tình huống cần **chuyển giao cho người** (câu hỏi mơ hồ, khiếu nại, độ tin cậy thấp).
4. Có **ràng buộc thật** để phân tích T5 (dữ liệu nhạy cảm, tải theo mùa, yêu cầu độ trễ…).
5. Dữ liệu **không chứa dữ liệu cá nhân thật**; tài liệu nạp vào RAG do nhóm tự soạn, giả lập hoặc có giấy phép dùng (đề cương mục 9; bài giảng tuần 15, mục 3.5).
6. Trợ lý **không tự quyết định** thay con người các việc ảnh hưởng đáng kể tới quyền lợi người dùng (duyệt hồ sơ, hoàn tiền, chẩn đoán); tool chỉ tra cứu, tạo yêu cầu, quyết định vẫn do nhân viên (bài giảng tuần 15, Ví dụ 3).

Hai nhóm trong cùng lớp có thể chọn cùng đề tài trong danh sách nhưng phải tự soạn kho tài liệu, bộ Evals và mã nguồn riêng [Cần bổ sung tài liệu: giảng viên quyết định có giới hạn số nhóm mỗi đề tài không].

### 3.2 Danh sách đề tài gợi ý
Các đề tài dưới đây là gợi ý của người biên soạn; đề tài 1 lấy nguyên bối cảnh của đồ án Chương 4 [S01, Chương 4, Bài thực hành Chương 4]. Cột "Ràng buộc cho T5" chỉ là gợi ý để nhóm bắt đầu phân tích.

| # | Đề tài | Kho tri thức RAG (tự soạn/giả lập) | Tool đọc | Tool ghi (cần xác nhận) | Tình huống handoff | Ràng buộc cho T5 |
|---|---|---|---|---|---|---|
| 1 | CSKH sàn thương mại điện tử | Chính sách đổi trả, vận chuyển, bảo hành | Tra trạng thái đơn hàng | Tạo phiếu hỗ trợ | Khiếu nại, yêu cầu hoàn tiền | Có thông tin khách hàng; tải tăng dịp khuyến mãi |
| 2 | Trợ lý học vụ của một trường đại học | Quy chế đào tạo, hướng dẫn đăng ký học phần (bản giả lập) | Tra lịch học, điểm của sinh viên đăng nhập (giả lập) | Tạo yêu cầu phúc khảo hoặc đơn xin nghỉ | Trường hợp đặc biệt cần phòng đào tạo | Dữ liệu sinh viên; tải theo mùa đăng ký |
| 3 | Trợ lý nhân sự nội bộ | Sổ tay nhân viên, chính sách nghỉ phép, phúc lợi | Tra số ngày phép còn lại | Tạo đơn xin nghỉ | Tranh chấp, câu hỏi về lương | Dữ liệu nhân sự không được rời nội bộ |
| 4 | Bàn hỗ trợ CNTT nội bộ (IT helpdesk) | Hướng dẫn xử lý sự cố, quy định an toàn thông tin | Tra trạng thái ticket | Tạo ticket, đặt lịch hỗ trợ | Sự cố bảo mật, mất dữ liệu | Có mã nội bộ, cấu hình hệ thống |
| 5 | Bảo hành thiết bị điện tử | Điều kiện bảo hành, hướng dẫn sử dụng | Tra tình trạng bảo hành theo số sê-ri (giả lập) | Đặt lịch mang máy tới trung tâm | Lỗi ngoài điều kiện bảo hành | Câu hỏi lặp nhiều, cần độ trễ thấp |
| 6 | Thư viện số của trường | Nội quy thư viện, hướng dẫn tra cứu | Tra sách còn hay đã mượn | Đặt giữ sách, gia hạn | Phạt quá hạn, mất sách | Dữ liệu công khai là chính, tải thấp |
| 7 | Hỗ trợ khách hàng công ty giao vận | Bảng giá, quy định hàng cấm, bồi thường | Tra hành trình vận đơn | Tạo yêu cầu bồi thường | Hàng hư hỏng giá trị cao | Tải lớn và đều, nhạy cảm về chi phí |
| 8 | Trợ lý tuyển sinh | Thông tin tuyển sinh công khai (giả lập) | Tra chỉ tiêu, điểm chuẩn năm trước (giả lập) | Đăng ký tư vấn trực tiếp | Trường hợp đặc cách, hồ sơ đặc biệt | Tải tăng vọt 2 tháng/năm (bài giảng tuần 10, câu ôn tập 9) |

Không nhận đề tài y tế, tài chính cá nhân hay pháp lý mà trợ lý đưa ra chẩn đoán, khuyến nghị đầu tư hoặc tư vấn pháp lý cho người dùng cuối (tiêu chí 6).

## 4. Tổ chức nhóm
- Nhóm **2–3 sinh viên** (đề cương mục 7.3, đề xuất; giảng viên quyết định). [Cần bổ sung tài liệu: sĩ số lớp, cách xử lý sinh viên lẻ hoặc nhóm 1 người.]
- Mỗi nhóm dùng **một kho mã Git**; mỗi thành viên commit bằng tài khoản của mình. Lịch sử commit là **nhật ký đóng góp** dùng để chấm cá nhân (đề cương mục 9). README ghi bảng phân công: thành viên – thành phần phụ trách (T1a, T2…) – tỷ lệ đóng góp tự đánh giá, cả nhóm cùng ký xác nhận.
- Mỗi thành viên phải hiểu toàn bộ hệ thống ở mức kiến trúc và giải thích được chi tiết phần mình commit.

## 5. Các mốc và sản phẩm nộp
Mốc 1 và mốc 2 là **mốc phản hồi** (đề cương mục 6, mục 9). Mốc 1 không tính điểm theo bảng kế hoạch giảng dạy của đề cương (mục 5, tuần 11: "không điểm") và bài giảng tuần 11; mốc 2 không tính điểm là cách hiểu của hồ sơ này, vì đề cương không gán điểm cho mốc 2 trong rubric mục 7.3 và bài giảng tuần 13 (mục 3.9) chỉ yêu cầu nộp video ngoài giờ. Hạn nộp cụ thể theo ngày: [Cần bổ sung tài liệu: lịch học và ngày hạn của từng mốc; kênh nộp (LMS/kho mã)].

| Tuần | Mốc | Sản phẩm | Tính điểm |
|---|---|---|---|
| 9 | Giao đề | Phiếu đăng ký nhóm và đề tài (mục 10); bộ 20 mẫu chỉ dẫn của lab tuần 9 (nguyên liệu cho phương án C của T5) | Không |
| 10 | Chuẩn bị T5 | Báo cáo đánh đổi 1 trang (bài về nhà tuần 10) | Không (lab tuần 10 tính trong A1) |
| 11 | **Mốc 1** | Đề xuất kiến trúc RAG ≤1 trang theo mẫu 9 mục, kèm sơ đồ hai pha; giảng viên nhận xét để sửa trước tuần 12 | Không |
| 12 | Chuẩn bị T3 | Bộ Evals nháp ≥10 câu, peer review trong lab tuần 12; mở rộng lên ≥20 câu | Không (lab tính trong A1) |
| 13 | **Mốc 2** | Video demo RAG + Agent dài **3 phút**, nộp ngoài giờ, không báo cáo trên lớp; tích hợp ≥2 tool | Không |
| 14 | Hoàn thiện | Guardrails, Evals ≥20 câu (có ca an toàn), Dockerfile và `compose.yaml` | Không |
| 15 | **Nộp cuối và bảo vệ** | Mã nguồn, báo cáo, video demo, danh mục T6; bảo vệ vấn đáp theo lịch nhóm | **Có, 10 điểm** |

Hạn nộp cuối: trước buổi bảo vệ theo hạn của giảng viên (bài giảng tuần 15, mục 9); đề xuất **48 giờ** trước buổi bảo vệ đầu tiên để giảng viên chạy thử. Nộp trễ: [Cần bổ sung tài liệu: mức trừ điểm nộp trễ đồ án].

### 5.1 Sản phẩm nộp cuối
1. **Kho mã nguồn** (đường dẫn hoặc tệp nén, kèm lịch sử Git): mã dịch vụ, mã RAG/Agent/guardrail, MCP server, `Dockerfile`, `compose.yaml`, `.dockerignore`, `.env.example` (không chứa khoá thật), thư mục `evals/` với dữ liệu câu hỏi vàng và script chạy Evals, thư mục `tests/`, `README.md` (cách chạy một lệnh, cách chạy Evals, bảng phân công).
2. **Báo cáo** (PDF hoặc Markdown; đề xuất ≤15 trang không kể phụ lục) theo cấu trúc mục 6.
3. **Video demo** (đề xuất ≤5 phút): khởi động bằng một lệnh; một câu RAG có trích dẫn; một câu ngoài phạm vi bị từ chối; agent gọi tool ghi có xác nhận; một ca prompt injection bị chặn; một trường hợp handoff; chạy bộ Evals.
4. **Danh mục tự kiểm T6** (7 mục, mỗi mục có bằng chứng).
5. **Khai báo sử dụng trợ lý AI** (mục 9).

**Không nộp:** khoá API, tệp `.env`, dữ liệu cá nhân thật, thư mục môi trường ảo, tệp mô hình lớn (ghi cách tải trong README).

## 6. Cấu trúc báo cáo (đề xuất)
| Mục | Nội dung | Tiêu chí |
|---|---|---|
| 1 | Bài toán, người dùng, phạm vi tri thức, những gì trợ lý **không** làm | — |
| 2 | Kiến trúc tổng thể (sơ đồ), luồng một yêu cầu | T1a, T2 |
| 3 | RAG: dữ liệu, chia đoạn, embedding, vector store, thí nghiệm chọn tham số, mẫu prompt trích dẫn và chính sách từ chối | T1a |
| 4 | LLM: lược đồ JSON, prompt chain, bảng cấu hình giải mã có lý giải | T1b |
| 5 | Agent: danh sách tool theo mẫu 5 phần, MCP server, chính sách quyền và xác nhận, handoff (nguồn $c$, chọn $\tau$), ca kiểm thử quỹ đạo | T2 |
| 6 | Guardrails và bảo mật: các lớp, bảng đối chiếu OWASP 2026 | T3 |
| 7 | Evals: thành phần bộ câu, chỉ số, kết quả, phân tích lỗi, vòng cải tiến, kiểm judge (nếu có) | T3 |
| 8 | Triển khai: FastAPI, Docker, giám sát (p50/p95, tỷ lệ lỗi, token), UX | T4 |
| 9 | Phân tích đánh đổi API / cục bộ / tinh chỉnh | T5 |
| 10 | Đạo đức và tuân thủ (≤1 trang) | T6 |
| 11 | Giới hạn còn lại và hướng phát triển | — |
| PL | Phân công, khai báo trợ lý AI, nguồn tham khảo, danh mục T6 | T6 |

## 7. Bảo vệ (tuần 15 hoặc theo lịch thi)
- Đề xuất cho lớp khoảng 6 nhóm (bài giảng tuần 15, mục 9): mỗi nhóm **15 phút** — demo 5 phút trên máy của nhóm hoặc máy phòng thi bằng `docker compose up --build`; **vấn đáp cá nhân 8 phút**; giảng viên ghi điểm 2 phút. Lớp đông hơn: kéo sang lịch thi (đề cương mục 5.1).
- Trong vấn đáp, mỗi thành viên trả lời **cá nhân**: ít nhất một câu về phần mình commit và một câu về đạo đức, tuân thủ (T6.2). Thành viên khác không trả lời thay.
- Không dùng trợ lý AI trong lúc vấn đáp (đề cương mục 9). Đề xuất thêm của hồ sơ này (giảng viên quyết định): không đọc tài liệu khác, không tra mạng; chỉ được mở mã nguồn và báo cáo của nhóm để chỉ vào chỗ cần giải thích.
- Sinh viên vắng buổi bảo vệ: [Cần bổ sung tài liệu: quy chế về vắng thi/bảo vệ và bảo vệ bù].

## 8. Cách tính điểm
- Rubric 10 điểm, 7 tiêu chí đúng trọng số đề cương mục 7.3: T1a 1,5 · T1b 0,5 · T2 2,0 · T3 2,5 · T4 1,0 · T5 1,5 · T6 1,0. Mỗi tiêu chí chia thành các chỉ báo, mỗi chỉ báo chấm 4 mức Giỏi / Khá / Đạt / Chưa đạt (`rubric.md`).
- **Điểm cá nhân** (đề xuất, giảng viên công bố phương án chốt trước tuần 13):
$$
A3_i = k_i \times \big(T1a + T1b + T2 + T3 + T4 + T5 + T6.1\big) + T6.2_i
$$
  Phần trong ngoặc chấm chung cho nhóm (tối đa 9,5); $T6.2_i$ chấm riêng từng người (tối đa 0,5); $k_i$ là hệ số mức hiểu và đóng góp của thành viên $i$ (1,0 / 0,9 / 0,75 / 0,5 / 0), xác định qua vấn đáp phần mình commit và nhật ký commit. Thành viên giải thích tốt phần mình làm và có đóng góp thể hiện trong lịch sử commit được $k_i = 1{,}0$.
- Đóng góp vào điểm học phần: $A3_i \times 50\%$.

## 9. Quy định dùng trợ lý AI và liêm chính học thuật
Theo đề cương mục 9:
- **Được** dùng trợ lý AI khi làm đồ án với điều kiện ghi rõ công cụ và nội dung được hỗ trợ; nhóm chịu trách nhiệm hiểu và giải thích được mọi mã và văn bản nộp. Trong vấn đáp, không giải thích được phần mình commit thì $k_i$ bị hạ theo `rubric.md`, bất kể phần đó do ai hay công cụ nào viết.
- **Không** dùng trợ lý AI trong vấn đáp.
- Không sao chép mã hoặc báo cáo của nhóm khác; mọi nguồn tham khảo (tài liệu, mã mẫu, thư viện, mã từ bài giảng/lab) phải ghi rõ. Mã khung từ bài giảng và lab được dùng lại nếu ghi nguồn; phần đánh giá là phần nhóm mở rộng.
- Không đưa khoá API vào mã nguồn hoặc kho công khai; không đưa dữ liệu cá nhân thật vào prompt gửi dịch vụ bên ngoài; dùng dữ liệu giả lập hoặc đã ẩn danh.
- Tài liệu nạp vào RAG phải là tài liệu nhóm có quyền dùng, ghi nguồn trong báo cáo (bài giảng tuần 15, mục 3.5) [W152].
- Chế tài khi vi phạm: [Cần bổ sung tài liệu: quy định xử lý vi phạm liêm chính học thuật và dùng AI không khai báo của trường].

Thêm vào phụ lục báo cáo:
```
## Khai báo sử dụng trợ lý AI
- Công cụ đã dùng (tên, phiên bản nếu biết): ... / Không dùng
- Dùng cho phần nào (thành phần, tệp, mục báo cáo): ...
- Nội dung được hỗ trợ (gợi ý ý tưởng, sửa lỗi, viết mã mẫu, sửa câu chữ, ...): ...
- Phần nhóm tự kiểm tra lại, chỉnh sửa và thành viên chịu trách nhiệm: ...
```

## 10. Phiếu đăng ký nhóm và đề tài (nộp tuần 9)
```
Tên nhóm: ...                 Thành viên (họ tên – mã SV – tài khoản Git): ...
Đề tài: [số trong danh sách 3.2] / tự đề xuất: ...
Doanh nghiệp/tổ chức giả định và người dùng: ...
Kho tri thức dự kiến (loại tài liệu, nguồn, quyền dùng): ...
Tool đọc: ...                 Tool ghi (cần xác nhận): ...      Tool qua MCP: ...
Tình huống handoff: ...
Ràng buộc chính cho phân tích T5: ...
Đề tài tự đề xuất: tự kiểm 6 tiêu chí mục 3.1 (✓/✗ và giải thích): ...
Giảng viên duyệt: ☐ Đồng ý  ☐ Sửa: ...
```
