---
tuan: 12
bai_giang: curriculum/01-lectures/tuan-12.md
lab: curriculum/02-labs/lab-12/README.md
clo: [CLO5, CLO6]
so_slide: 28
tep_xuat: exports/slides/AI401_Tuan12_Danh-gia-RAG-Memory-Da-phuong-thuc.pptx
---

# Đặc tả slide tuần 12 — Đánh giá RAG, chat memory và Gemini đa phương thức

Đọc `_QUY-UOC-CHUNG.md` trước. Buổi LT 100 phút + phần mở đầu TH. Mục 9 bài giảng ghi lịch khá chặt: nếu thiếu giờ, phần RAGAS (S17) và Ví dụ 2(c) (S10) chuyển sang tự đọc, kiểm lại bằng câu hỏi 3 ở đầu buổi TH.

### S01 · K1 · ĐÁNH GIÁ RAG, BỘ NHỚ, ĐA PHƯƠNG THỨC
- Thông điệp: mở đầu tuần 12, trả lời ba việc tuần 11 để ngỏ.
- Chữ trên slide:
  - Tiêu đề: ĐÁNH GIÁ RAG, BỘ NHỚ, ĐA PHƯƠNG THỨC
  - Phụ đề: Lập trình AI · Tuần 12 · Khoa Hàng không và Công nghệ ứng dụng
- Hình: không (dùng nền bìa của mẫu)
- Ghi chú người nói: Tuần 11 đã dựng pipeline RAG có trích dẫn và để ngỏ ba việc: hội thoại nhiều lượt, đầu vào không phải văn bản, và câu hỏi "pipeline này tốt đến đâu?". Trọng tâm tuần này là bộ Evals, phần nền của tiêu chí T3 trong đồ án A3; Evals cho agent, Guardrails và giám sát học tiếp ở tuần 13–14.
- Nguồn: bài giảng, phần ghi chú đầu bài.

### S02 · K5 · MỤC TIÊU BÀI HỌC
- Thông điệp: sau buổi học làm được 5 việc, thuộc CLO5 và CLO6.
- Chữ trên slide:
  - Giải thích Chat Memory theo thread và ba chiến lược (CLO6)
  - Cài hội thoại nhiều lượt, ước lượng token lịch sử (CLO6)
  - Gọi Gemini với ảnh, PDF, âm thanh; ước lượng token (CLO6)
  - Tính Hit@k, Recall@k, MRR, tỷ lệ đúng, p50/p95 (CLO5)
  - Thiết kế judge, đo kappa; phân tích lỗi, đánh giá cải tiến (CLO5)
- Hình: không
- Ghi chú người nói: Sáu mục tiêu của bài giảng gộp thành 5 dòng. Ba dòng đầu thuộc CLO6 (Bloom 2–3), hai dòng cuối thuộc CLO5, cao nhất là Bloom 5 ở phần đánh giá một đề xuất cải tiến bằng chạy lại Evals [W109][W110][W114][W116][W117].
- Nguồn: bài giảng mục 1.

### S03 · K4 · PIPELINE CHẠY ĐƯỢC, NHƯNG TỐT ĐẾN ĐÂU?
- Thông điệp: câu hỏi mở đầu, nối từ tuần 11.
- Chữ trên slide:
  - Tiêu đề: PIPELINE CHẠY ĐƯỢC, NHƯNG TỐT ĐẾN ĐÂU?
  - Mô tả: Đoán tỷ lệ trả lời đúng của pipeline nhóm mình
- Hình: ảnh nền có sẵn của mẫu
- Ghi chú người nói: Mỗi nhóm ghi ra con số dự đoán, giữ lại để so với kết quả chạy Evals ở buổi TH. Giới thiệu tiêu chí T3 của đồ án: bộ Evals ít nhất 20 câu, báo cáo tỷ lệ đúng và latency [S01, Chương 4, Bài thực hành Chương 4].
- Nguồn: bài giảng mục 9, buổi LT phút 0–5; mục 3.1.

### S04 · K3 · CHAT MEMORY
- Thông điệp: ngăn phần 1.
- Chữ trên slide:
  - Tiêu đề: CHAT MEMORY
  - Phụ đề: Hội thoại nhiều lượt và cái giá của lịch sử dài
- Hình: không
- Ghi chú người nói: Chuyển sang mục 3.2. Ba chủ đề của tuần gắn với nhau: thêm bộ nhớ hay thêm ảnh/PDF đều thay đổi hệ thống, và chỉ bộ Evals cho biết thay đổi đó làm hệ tốt lên hay tệ đi.
- Nguồn: bài giảng mục 3.1–3.2.

### S05 · K5 · BỘ NHỚ NGẮN HẠN THEO THREAD
- Thông điệp: mô hình không tự nhớ; ứng dụng phải lưu và gửi lại lịch sử theo thread_id.
- Chữ trên slide:
  - Mỗi lời gọi chỉ thấy tin nhắn gửi kèm
  - create_agent(..., checkpointer=InMemorySaver())
  - Cùng thread_id: chung lịch sử; khác: tách biệt
  - Không dùng chung một thread_id cho mọi người dùng
- Hình: MA — Ví dụ 1(a), 4 dòng kết quả chạy, chép nguyên văn từ "[sv-01] 'Xin chào, tôi tên là Lan.'  -> Chào Lan! (đã thấy 1 tin nhắn)" đến "[sv-01] 'Cảm ơn bạn.'                -> Chào Lan! (đã thấy 5 tin nhắn)"
- Ghi chú người nói: Định nghĩa bộ nhớ ngắn hạn và cơ chế checkpointer, thread_id theo [W109]; với google-genai, client.chats.create làm việc tương tự [W46]. Chạy trực tiếp Ví dụ 1 với mô hình giả lập MoHinhNhoTen; hỏi lớp vì sao lượt 3 của sv-01 "đã thấy 5 tin nhắn" (2 × 2 + 1), còn sv-02 chỉ thấy 1. Bỏ checkpointer thì câu thứ hai nhận "Tôi chưa biết tên bạn." (Ví dụ 1b). InMemorySaver mất dữ liệu khi tắt tiến trình; production dùng PostgresSaver [W109]. Dùng chung thread_id thì lịch sử người này lọt sang người khác. Hoạt động: câu hỏi ôn tập 1.
- Nguồn: [W46], [W109]

### S06 · K5 · LỊCH SỬ DÀI LÀ VẤN ĐỀ
- Thông điệp: token mỗi lượt tăng tuyến tính, tổng token cả phiên tăng theo n².
- Chữ trên slide:
  - s = 300, u = 50, a = 150, n = 20
  - Lượt 20: 4150 token; cả phiên: 45.000 token
  - Chỉ giữ 3 lượt gần nhất: 17.800, giảm khoảng 60,4%
- Hình: CONG-THUC — công thức ở mục 3.2, chép nguyên văn: `T_i = s + (u + a)(i - 1) + u, \qquad \sum_{i=1}^{n} T_i = n(s + u) + (u + a)\frac{n(n-1)}{2}`
- Ghi chú người nói: Đây là mô hình ước lượng đơn giản do bài đặt ra; s là system prompt và ngữ cảnh cố định, u là câu hỏi, a là câu trả lời. Tài liệu LangChain nêu lịch sử đầy đủ có thể vượt cửa sổ ngữ cảnh, làm mô hình bị phân tâm, chậm hơn và đắt hơn [W109]. Số liệu từ Ví dụ 2(a)(b); lượt 20 là lượt đầu vượt ngưỡng 4000 token của ví dụ SummarizationMiddleware (so sánh xấp xỉ). Hoạt động: câu hỏi ôn tập 2 theo cặp.
- Nguồn: [W109]

### S07 · K5 · BA CHIẾN LƯỢC GIỮ LỊCH SỬ GỌN
- Thông điệp: cắt rẻ nhưng quên hẳn, tóm tắt giữ ý nhưng tốn thêm một lượt gọi.
- Chữ trên slide:
  - Cắt: chỉ giữ tin nhắn gần nhất trước mỗi lần gọi
  - Xoá: RemoveMessage, lịch sử còn lại phải hợp lệ
  - Tóm tắt: SummarizationMiddleware thay phần lịch sử cũ
  - Câu nối tiếp: viết lại truy vấn trước khi truy xuất
- Hình: MA — Ví dụ 1(c), 4 dòng kết quả của `trim_messages`, chép nguyên văn từ "SystemMessage | Bạn là trợ lý quy định nội bộ." đến "HumanMessage | Nộp hồ sơ trong bao lâu?"
- Ghi chú người nói: Ba chiến lược theo [W109]: cắt bằng middleware @before_model; xoá bằng RemoveMessage, lịch sử còn lại phải bắt đầu bằng tin người dùng và mỗi lời gọi công cụ phải có kết quả; ví dụ tóm tắt trigger=("tokens", 4000), keep=("messages", 20). Kết quả Ví dụ 1(c) giữ đúng 4 tin nhắn nhưng tên "Lan" đã bị cắt. Câu "Còn phải đổi sau bao lâu?" gần như không có từ khoá; tăng cường truy vấn là một thành phần của Hybrid RAG [W97], tác động đo ở Ví dụ 6 (câu Q03).
- Nguồn: [W97], [W109]

### S08 · K3 · GEMINI ĐA PHƯƠNG THỨC
- Thông điệp: ngăn phần 2.
- Chữ trên slide:
  - Tiêu đề: GEMINI ĐA PHƯƠNG THỨC
  - Phụ đề: Ảnh, PDF, âm thanh qua google-genai
- Hình: không
- Ghi chú người nói: Chuyển sang mục 3.3. Giáo trình yêu cầu xử lý đồng thời văn bản, hình ảnh, âm thanh và video trong cùng một luồng ứng dụng [S01, Chương 4, Module 4.1].
- Nguồn: bài giảng mục 3.3.

### S09 · K5 · ẢNH, PDF, ÂM THANH
- Thông điệp: contents là danh sách phần; mỗi loại dữ liệu có giới hạn và chi phí token riêng.
- Chữ trên slide:
  - contents = văn bản, Part.from_bytes hoặc tệp Files API
  - Ảnh, âm thanh nhúng trực tiếp: tổng yêu cầu ≤ 20 MB
  - PDF ≤ 50 MB hoặc 1000 trang, cả hai cách gửi
  - Đặt prompt văn bản sau phần ảnh
- Hình: BANG — bảng thông số ở mục 3.3, giữ 3 cột Loại | Giới hạn | Token (bỏ cột MIME và cột Nguồn), 3 hàng Ảnh, PDF, Âm thanh, chép nguyên văn; ghi nguồn [W110][W111][W112] dưới bảng
- Ghi chú người nói: SDK google-genai là SDK được khuyến nghị thay google-generativeai [W09]. Files API dùng cho yêu cầu lớn hơn 20 MB và hiệu quả hơn khi dùng lại một tệp nhiều lần [W110][W112]; với PDF, Files API được khuyên cho tệp lớn hoặc hội thoại nhiều lượt [W111]. Chỉ PDF được hiểu theo dạng hiển thị, loại tài liệu khác bị trích thành văn bản thuần [W111]. Mã đọc ảnh hoá đơn và tóm tắt ghi âm trong bài giảng là mã minh hoạ, chưa chạy. Bảo mật: gửi ảnh hoá đơn, PDF quy chế hay ghi âm họp là gửi dữ liệu tới máy chủ Google; tài liệu mức Mật trong kho mẫu không được gửi qua dịch vụ AI trực tuyến.
- Nguồn: [W09], [W110], [W111], [W112]

### S10 · K5 · VÍ DỤ 2: TOKEN THEO LOẠI ĐẦU VÀO
- Thông điệp: một ghi âm 2,5 phút tốn token hơn cả lịch sử 19 lượt chat.
- Chữ trên slide:
  - Ảnh 960×540: 6 ô × 258 = 1548 token
  - PDF 12 trang: 12 × 258 = 3096 token
  - Ghi âm 150 giây: 150 × 32 = 4800 token
  - Chuyển tệp thành văn bản ngắn một lần, rồi đưa vào lịch sử
- Hình: BIEU-DO — thanh ngang, 5 thanh, số liệu Ví dụ 2: "Ảnh 300×200" 258; "Ảnh 960×540" 1548; "PDF 12 trang" 3096; "Lượt 20 của phiên chat (Ví dụ 2a)" 4150; "Ghi âm 2 phút 30 giây" 4800; trục là số token ước lượng; chú thích "ước lượng, công thức ô ảnh là xấp xỉ"
- Ghi chú người nói: Đơn vị cắt ảnh c ≈ ⌊min(W, H)/1,5⌋, chia mỗi chiều cho c rồi làm tròn lên: 960×540 cho c = 360, 3 × 2 = 6 ô [W110]; PDF 258 token mỗi trang [W111]; âm thanh 32 token mỗi giây [W112]. Tài liệu ghi công thức ô ảnh là xấp xỉ, nên đây là ước lượng để lập ngân sách, không phải hoá đơn. Nếu một tệp nằm trong lịch sử được gửi lại ở mỗi lượt thì chi phí của nó nhân theo số lượt. Hoạt động: câu hỏi ôn tập 3; nêu một đầu vào đa phương thức cho đề tài.
- Nguồn: [W109], [W110], [W111], [W112]

### S11 · K3 · BỘ EVALS VÀ CHỈ SỐ
- Thông điệp: ngăn phần 3.
- Chữ trên slide:
  - Tiêu đề: BỘ EVALS VÀ CHỈ SỐ
  - Phụ đề: Từ "RAG chạy được" đến "RAG đo được"
- Hình: không
- Ghi chú người nói: Chuyển sang mục 3.4–3.5. Giáo trình: "Xây dựng bộ kiểm thử đánh giá tự động trước khi phát hành (Start with evals)" [S01, Chương 4, Module 4.3].
- Nguồn: bài giảng mục 3.1, 3.4–3.5.

### S12 · K5 · BỘ EVALS GỒM GÌ
- Thông điệp: tập ví dụ có đầu ra tham chiếu cộng các evaluator, chạy lại mỗi khi đổi hệ thống.
- Chữ trên slide:
  - Ví dụ = đầu vào + đầu ra tham chiếu
  - Evaluator: mã, LLM judge, con người
  - Offline trước phát hành; kiểm thử hồi quy
  - Khởi đầu 10–20 ví dụ chất lượng cao
- Hình: SO-DO — khối mermaid ở mục 3.4, chép nguyên văn nhãn: "Câu hỏi vàng (input, lịch sử, đáp án chuẩn, bằng chứng, loại)" → "Hệ RAG (cấu hình A/B)" → "Kết quả: top-k + điểm, câu trả lời, thời gian"; từ đó tách hai nhánh "Evaluator mã: hạng bằng chứng, từ khoá, câu từ chối" và "LLM judge: đúng so với đáp án chuẩn, bám ngữ cảnh"; hai nhánh cùng vào "Bảng chỉ số: Hit@k, MRR, tỷ lệ đúng, từ chối, p50/p95" → "Phân tích lỗi -> đề xuất -> chạy lại (hồi quy)"
- Ghi chú người nói: Khái niệm dataset, example, reference output, năm cách chấm, offline/online, kiểm thử hồi quy theo [W116]; bài dùng ba loại evaluator: mã, LLM-as-judge và con người. Câu hỏi vàng gồm câu hỏi (kèm lịch sử nếu là câu nối tiếp), đáp án chuẩn, bằng chứng và loại; gán nhãn bằng chuỗi bằng chứng thay vì mã chunk giúp nhãn vẫn đúng khi đổi chunk_size.
- Nguồn: [W116]

### S13 · K5 · NĂM LOẠI CÂU HỎI VÀNG
- Thông điệp: bộ câu vàng phải phủ đủ năm loại, kể cả câu nối tiếp và ngoài phạm vi.
- Chữ trên slide:
  - Trực tiếp: luồng cơ bản
  - Diễn đạt khác: "password" thay "mật khẩu"
  - Nối tiếp: kiểm Chat Memory và truy xuất
  - Suy luận: 12 + 1 = 13 ngày phép
  - Ngoài phạm vi: kiểm từ chối
- Hình: không
- Ghi chú người nói: Lab tuần này ≥10 câu, đồ án ≥20 câu [S01, Chương 4, Bài thực hành Chương 4]; câu tấn công prompt injection để dành cho tuần 14. Chú ý cỡ mẫu: với 10 câu, mỗi câu là 10 điểm phần trăm. Hoạt động: mỗi nhóm viết 3 câu vàng thuộc 3 loại khác nhau cho đề tài.
- Nguồn: [S01, Chương 4, Bài thực hành Chương 4], [W116]

### S14 · K5 · CHỈ SỐ TRUY XUẤT
- Thông điệp: Hit@k cho biết có lấy được không, MRR cho biết lấy được ở hạng nào.
- Chữ trên slide:
  - Chỉ tính trên câu trong phạm vi
  - Hit@k: có ít nhất một đoạn đúng trong top-k
  - Recall@k: phần đoạn đúng lấy được, cho câu cần nhiều đoạn
  - MRR: nghịch đảo hạng đoạn đúng đầu tiên
- Hình: CONG-THUC — hai khối công thức đầu mục 3.5, chép nguyên văn, xếp dọc trong một ảnh: khối 1 `\text{Hit@}k = \frac{1}{|Q|}\sum_{q} \mathbb{1}\big[G_q \cap R_q^{(k)} \neq \varnothing\big], \qquad \text{Recall@}k = \frac{1}{|Q|}\sum_{q} \frac{|G_q \cap R_q^{(k)}|}{|G_q|}`; khối 2 `\text{Precision@}k = \frac{1}{|Q|}\sum_{q} \frac{|G_q \cap R_q^{(k)}|}{k}, \qquad \text{MRR} = \frac{1}{|Q|}\sum_{q} \frac{1}{r_q} \quad \Big(\tfrac{1}{\infty} := 0\Big)`
- Ghi chú người nói: Hit@k và Precision@k là quy ước của bài; Recall@k là recall quen thuộc ở tuần 3 [W26] giới hạn ở k đoạn đầu; MRR theo định nghĩa TREC, không có đoạn đúng thì điểm 0 [W117]. MRR quan trọng khi prompt ngắn hoặc mô hình chú ý nhiều hơn vào đoạn đầu.
- Nguồn: [W26], [W117]

### S15 · K5 · VÍ DỤ 3: TÍNH TAY HIT@K VÀ MRR
- Thông điệp: Hit@3 cao chưa chắc truy xuất tốt.
- Chữ trên slide:
  - Hit@1 = 0,4; Hit@3 = 0,8
  - Recall@3 = 0,7; Precision@3 ≈ 0,333
  - MRR ≈ 0,567: đoạn đúng thường không ở hạng 1
- Hình: BANG — bảng 5 câu của Ví dụ 3 (Câu | Đoạn đúng G_q | Top-5 trả về), 5 hàng, chép nguyên văn
- Ghi chú người nói: Cho sinh viên tìm hạng đoạn đúng đầu tiên trước: q1 = 1, q2 = 3, q3 = 1, q4 không có, q5 = 2. Recall@3 nhỏ hơn Hit@3 vì q3 cần hai đoạn mà chỉ lấy được một; Precision@3 thấp là bình thường khi mỗi câu chỉ có 1–2 đoạn đúng [W117][W26]. Hoạt động: câu hỏi ôn tập 4.
- Nguồn: [W26], [W117]

### S16 · K5 · ĐỘ TRỄ: TRUNG BÌNH, P50, P95
- Thông điệp: báo cáo p50 và p95, vì trung bình che các lần chậm bất thường.
- Chữ trên slide:
  - 20 câu: trung bình 2,015 giây
  - p50 = 1,35 giây; p95 = 6,935 giây
  - Mục tiêu p95 ≤ 3 giây: không đạt
  - Đo riêng thời gian truy xuất và gọi LLM
- Hình: CONG-THUC — công thức nội suy tuyến tính ở mục 3.5, chép nguyên văn: `Q(q) = x_{(\lfloor h \rfloor)} + \big(h - \lfloor h \rfloor\big)\big(x_{(\lfloor h \rfloor + 1)} - x_{(\lfloor h \rfloor)}\big)`
- Ghi chú người nói: Giáo trình yêu cầu giám sát liên tục độ trễ [S01, Chương 4, Module 4.3]; quantile của pandas mặc định nội suy tuyến tính, với h = (n − 1)q [W23]. Ví dụ 4: hai lần chậm 6,8 và 9,5 giây kéo trung bình lên 2,0; bỏ chúng thì còn 1,33. Với 20 mẫu, p95 nằm giữa hai giá trị lớn nhất nên rất nhạy với một lần chậm. Hiệu năng bước truy xuất cũng ảnh hưởng độ trễ [W97]; lần gọi đầu thường chậm hơn, nên chạy làm nóng trước khi đo. Hoạt động: câu hỏi ôn tập 5.
- Nguồn: [S01, Chương 4, Module 4.3], [W23], [W97]

### S17 · K5 · ĐÁNH GIÁ CÂU TRẢ LỜI
- Thông điệp: tỷ lệ đúng cần đáp án tham chiếu; faithfulness đo câu trả lời có bám ngữ cảnh.
- Chữ trên slide:
  - Tỷ lệ đúng; báo cáo riêng tỷ lệ từ chối đúng
  - Không cần tham chiếu: Relevance, Groundedness, Retrieval relevance
  - Faithfulness: phần phát biểu suy ra được từ ngữ cảnh
  - 4 phát biểu, 3 có căn cứ: F = 0,75
- Hình: CONG-THUC — công thức faithfulness ở mục 3.5, chép nguyên văn: `F = \frac{|V|}{|S|}`
- Ghi chú người nói: Evaluator Correctness của LangSmith cần đáp án tham chiếu; ba evaluator còn lại không cần [W115]. RAGAS đề xuất đánh giá không cần tham chiếu vì thực tế thường thiếu dữ liệu gán nhãn; S là tập phát biểu LLM tách từ câu trả lời, V là các phát biểu suy ra được từ ngữ cảnh [W113, mục 3]. Trên WikiEval, độ chính xác so với người chấm là 0,95 / 0,78 / 0,70 cho ba chỉ số [W113, mục 4, Bảng 1]: chỉ số tự động vẫn sai một phần. Nếu thiếu giờ, phần này giao tự đọc.
- Nguồn: [W113], [W115]

### S18 · K3 · LLM JUDGE VÀ PHÂN TÍCH LỖI
- Thông điệp: ngăn phần 4.
- Chữ trên slide:
  - Tiêu đề: LLM JUDGE VÀ PHÂN TÍCH LỖI
  - Phụ đề: Đo judge trước khi tin, sửa lỗi có căn cứ
- Hình: không
- Ghi chú người nói: Chuyển sang mục 3.6–3.7.
- Nguồn: bài giảng mục 3.6–3.7.

### S19 · K5 · LLM JUDGE: BA KIỂU, BỐN HẠN CHẾ
- Thông điệp: judge có thiên lệch; giảm thiểu bằng đổi chỗ, few-shot, tham chiếu và đầu ra cấu trúc.
- Chữ trên slide:
  - So cặp, chấm một câu, chấm có tham chiếu
  - Thiên lệch vị trí, độ dài, có thể tự đề cao
  - Năng lực hạn chế khi chấm toán, suy luận
  - Giảm thiểu: đổi chỗ, few-shot, CoT, đưa tham chiếu
- Hình: MA — lớp `PhanXet` ở mục 3.6 (3 dòng), chép nguyên văn
- Ghi chú người nói: Ba kiểu, bốn hạn chế và biện pháp theo Zheng và cộng sự [W114, mục 3.1, 3.3, 3.4]; về tự đề cao, bài báo nêu khả năng nhưng chưa kết luận được. Con số "trên 80% đồng thuận" là của so sánh cặp, chỉ tính phiếu không hoà (GPT-4 với người 85%, người với người 81%); tính cả phiếu hoà thì khoảng 66% và 63% [W114, mục 4.2, Bảng 5]. Theo hướng dẫn LangSmith, trường giải thích đặt trước kết luận để mô hình lập luận trước [W115]. Mã gọi judge bằng Gemini là mã minh hoạ, chưa chạy; trên lớp dùng judge giả lập cùng giao diện.
- Nguồn: [W114], [W115], [W43]

### S20 · K5 · VÍ DỤ 5: KAPPA VÀ JUDGE DỄ DÃI
- Thông điệp: tỷ lệ khớp cao vẫn có thể che một judge dễ dãi; kappa lộ ra điều đó.
- Chữ trên slide:
  - 12 câu, khớp 10/12: p_o = 0,833
  - p_e = 0,611; κ = 0,571, dưới mốc 0,8
  - Hai lần lệch: judge cho đạt câu người chấm trượt
- Hình: CONG-THUC — công thức Cohen's kappa nhị phân ở mục 3.6, chép nguyên văn: `\kappa = \frac{p_o - p_e}{1 - p_e}, \qquad p_e = p_1^{A} p_1^{B} + (1 - p_1^{A})(1 - p_1^{B})`
- Ghi chú người nói: cohen_kappa_score của scikit-learn so nhãn hai người gán; trên 0,8 thường coi là đồng thuận tốt [W26]; kết quả Ví dụ 5 trùng cohen_kappa_score (0,5714). Tỷ lệ khớp 83% không so trực tiếp được với "trên 80%" của bài báo vì cách đo khác [W114]. Hành động: đọc giải thích của câu 3 và 11, sửa prompt judge (so từng con số, thêm ví dụ few-shot có câu không đạt) rồi đo lại trên mẫu khác; 12 câu chỉ đủ phát hiện xu hướng. Hoạt động: câu hỏi ôn tập 6.
- Nguồn: [W26], [W114]

### S21 · K5 · CÂY QUYẾT ĐỊNH PHÂN TÍCH LỖI
- Thông điệp: mỗi câu sai thuộc một nhóm lỗi; cải tiến đổi một yếu tố rồi chạy lại toàn bộ.
- Chữ trên slide:
  - Nêu giả thuyết gắn với một nhóm lỗi
  - Chỉ đổi một yếu tố, chạy lại toàn bộ Evals
  - So từng câu: đạt thành trượt là hồi quy
  - Kiểm trên câu chưa dùng để chỉnh
- Hình: SO-DO — khối mermaid thứ hai ở mục 3.7, chép nguyên văn nhãn: "Câu sai" → "Ngoài phạm vi?" (hình thoi); cạnh "có, không từ chối" → "Lỗi ngưỡng / chính sách từ chối"; cạnh "không" → "Bằng chứng có trong top-k?" (hình thoi); từ đó cạnh "không" → "Lỗi truy xuất: lệch từ vựng, chunk, k, câu nối tiếp thiếu ngữ cảnh", cạnh "có nhưng hạng thấp" → "Lỗi xếp hạng / bị ngưỡng chặn nhầm", cạnh "có, hạng 1" → "Lỗi sinh: chọn sai câu, thiếu suy luận, không bám ngữ cảnh"
- Ghi chú người nói: Cây quyết định là quy trình của bài, dựa trên cột hang và dung của Ví dụ 6. Hướng cải tiến theo nhóm: câu nối tiếp thì thêm lịch sử hoặc viết lại truy vấn [W97][W109]; lệch từ vựng thì embedding ngữ nghĩa thật [W98]; hạng thấp thì kiểm tra rồi truy xuất lại [W97]; lỗi sinh thì mô hình mạnh hơn và judge có tham chiếu [W114]. Chỉnh ngưỡng theo chính bộ câu vàng là quá khớp, cùng lý do tách train/dev/test ở tuần 3 [W116].
- Nguồn: [W97], [W98], [W109], [W114], [W116]

### S22 · K5 · VÍ DỤ 6: CẤU HÌNH A VÀ B
- Thông điệp: ghép lịch sử sửa được câu nối tiếp; mức tăng 30% lên 50% chỉ là 2 câu.
- Chữ trên slide:
  - A (ngưỡng 0,25): Hit@3 0,875 · MRR 0,583 · đúng 3/10
  - B (thêm lịch sử, ngưỡng 0,27): MRR 0,646 · đúng 5/10
  - B đổi hai yếu tố; ngưỡng chọn sau khi xem điểm
- Hình: BANG — bảng "Phân tích lỗi cấu hình A" ở Ví dụ 6, giữ 3 cột Câu | Nhóm lỗi | Đề xuất (bỏ cột "Bằng chứng trong bảng"), 5 hàng Q03, Q05, Q07, Q08, Q09 (bỏ hàng Q04, Q06), chép nguyên văn, bỏ mã trích dẫn trong ô
- Ghi chú người nói: Bộ 10 câu vàng trên kho quy định giả lập, hệ RAG giả lập trích câu thay cho LLM, chấm bằng evaluator mã [S01, Chương 4, Bài thực hành Chương 4][W116][W117]. Hàng Q04, Q06 nói miệng: bằng chứng ở hạng 2–3 nhưng câu trích lấy từ đoạn hạng 1. Ở B, Q03 sửa nhờ lịch sử, Q09 sửa nhờ ngưỡng, không có hồi quy; nhưng từ chối đúng 1,0 là ước lượng lạc quan và Q05 vẫn bị chặn nhầm. Câu Q03 ở B chấm đạt vì câu trích tình cờ chứa "90 ngày": evaluator mã có giới hạn, cần judge hoặc người chấm một mẫu. Hoạt động: thảo luận câu hỏi ôn tập 8.
- Nguồn: [S01, Chương 4, Bài thực hành Chương 4], [W97], [W116], [W117], [W23]

### S23 · K5 · NHỮNG HIỂU LẦM THƯỜNG GẶP
- Thông điệp: bốn hiểu lầm về bộ nhớ và đánh giá.
- Chữ trên slide:
  - Mô hình không tự nhớ
  - Hit@3 cao chưa đủ
  - Judge cũng phải được kiểm
  - Đạt 100% trên bộ câu vàng có thể là quá khớp
- Hình: BANG — 4 hàng của bảng mục 5 (Hiểu lầm | Thực tế): "Mô hình tự nhớ các lượt trước", "Hit@3 cao là truy xuất tốt", "LLM judge khách quan, không cần kiểm", "Chỉnh cấu hình đến khi bộ câu vàng đạt 100% là xong"; chép nguyên văn, bỏ cột "Cách nhận biết"
- Ghi chú người nói: Hai hàng còn lại nói miệng: giữ toàn bộ lịch sử không an toàn nhất (Ví dụ 2) [W109]; báo cáo độ trễ trung bình là chưa đủ (Ví dụ 4) [W23].
- Nguồn: [W109], [W114], [W23]

### S24 · K5 · TÓM TẮT
- Thông điệp: 5 ý cần nhớ.
- Chữ trên slide:
  - Bộ nhớ theo thread: checkpointer + thread_id; cắt, xoá, tóm tắt
  - Gemini: ảnh 258 token/ô, PDF 258/trang, âm thanh 32/giây
  - Evals: ví dụ có tham chiếu + evaluator, chạy trước phát hành
  - Chỉ số: Hit@k, MRR, tỷ lệ đúng, từ chối đúng, p50/p95
  - Judge phải đo kappa; cải tiến đổi một yếu tố
- Hình: không
- Ghi chú người nói: Theo mục 6 bài giảng [W109][W110][W111][W112][W116][W117][W23][W114][W26].
- Nguồn: bài giảng mục 6.

### S25 · K5 · KIỂM TRA NHANH
- Thông điệp: 3 câu hỏi không chấm điểm.
- Chữ trên slide:
  - 1. Vì sao sv-02 không biết tên, còn sv-01 thì biết?
  - 2. Hạng đoạn đúng 1, 2, không có, 1, 4, 3: Hit@3, MRR?
  - 3. Đúng tăng 30% lên 50%: đã tốt hơn rõ rệt chưa?
- Hình: không
- Ghi chú người nói: Câu 1, 4, 8 mục 7. Đáp án: checkpointer lưu lịch sử theo thread_id, sv-02 là thread mới [W109]; Hit@3 = 4/6 ≈ 0,667, MRR ≈ 0,514; 20 điểm phần trăm chỉ là 2/10 câu, B đổi hai yếu tố và ngưỡng chọn sau khi xem điểm [W116].
- Nguồn: bài giảng mục 7.

### S26 · K3 · THỰC HÀNH
- Thông điệp: chuyển sang buổi TH.
- Chữ trên slide:
  - Tiêu đề: THỰC HÀNH
  - Phụ đề: LAB-12 · Bộ ≥10 câu Evals, đo và peer review
- Hình: không
- Ghi chú người nói: Buổi TH 100 phút. Lab chấm tự động trên kho mẫu bản tuần 12 và hệ RAG giả lập; chạy Evals trên pipeline của nhóm dời sang đồ án (mở rộng lên ≥20 câu).
- Nguồn: bài giảng mục 9; lab-12/README.md mục 4.1.

### S27 · K5 · LAB-12 ĐÁNH GIÁ RAG
- Thông điệp: lab bắt buộc về chỉ số, evaluator, chat memory và yêu cầu đa phương thức.
- Chữ trên slide:
  - Hoàn thiện starter/lab12.py: 25 hàm, 5 nhiệm vụ
  - 45 test bắt buộc; nhiệm vụ 5 tuỳ chọn
  - Viết ≥10 câu hỏi vàng đủ năm loại
  - Peer review chéo theo phiếu 5 mục
  - Nộp lab12.py, bộ câu hỏi vàng, bao-cao.md
- Hình: không
- Ghi chú người nói: Không đưa lời giải lên slide. Tự kiểm bằng `LAB_TARGET=starter python -m pytest tests/test_lab12.py -q`, mục tiêu 45/45. Phiếu peer review gồm Độ phủ, Nhãn, Chỉ số, Phân tích lỗi, Cải tiến, mỗi mục 0–2 điểm (bài giảng mục 9). Khối lượng làm ở nhà người biên soạn ước lượng khoảng 4–6,5 giờ, chưa đo trên sinh viên. Cách nộp và hạn nộp README còn ghi chờ giảng viên xác nhận.
- Nguồn: lab-12/README.md mục 1, 3, 4.1, 5; bài giảng mục 9.

### S28 · K6 · CẢM ƠN
- Thông điệp: kết thúc.
- Chữ trên slide: dùng nguyên slide cảm ơn của mẫu.
- Hình: không
- Ghi chú người nói: Nhắc mở rộng bộ Evals lên ≥20 câu cho đồ án; tuần 13 học Function Calling, MCP và đánh giá agent.
- Nguồn: bài giảng mục 9, mục 8 (phần "Xem Tuần ...").
