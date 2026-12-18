# ĐỀ CƯƠNG CHI TIẾT HỌC PHẦN LẬP TRÌNH AI (AI401)

> Quy ước nguồn: `[S01]` là giáo trình trong thư mục tham khảo; `[W..]` là nguồn web lấy qua WebSearch/WebFetch (ngày truy cập 2026-12-15) theo quyết định của giảng viên. Học phần không có nguồn `N..` (giảng viên đã miễn NotebookLM). Dữ kiện web chỉ được dùng khi nguồn mang nhãn "đã mở trang gốc" (xem mục 8.3); nguồn chưa xác minh chỉ được liệt kê, không dùng làm căn cứ.

## 1. Thông tin chung
| Mục | Nội dung |
|---|---|
| Tên học phần (Việt/Anh) | Lập trình AI / Artificial Intelligence Programming |
| Mã học phần | AI401 |
| Số tín chỉ | 3 tín chỉ. LT: 30 / TH: 30 / Tự học: dự kiến 90 giờ (đề xuất; [Cần bổ sung tài liệu: quy chế tính giờ tự học của trường]) |
| Loại học phần | [Cần bổ sung tài liệu: khung CTĐT, loại học phần và khối kiến thức]. Trình độ: Đại học; ngôn ngữ lập trình: Python |
| Học phần tiên quyết / học trước | Không quy định học phần tiên quyết (quyết định của giảng viên). Yêu cầu năng lực đầu vào: sinh viên tự học Python cơ bản trước tuần 1, gồm cấu trúc dữ liệu, vòng lặp, hàm, lập trình hướng đối tượng cơ bản, xử lý tệp và ngoại lệ [S01, Module 1.2]. Tuần 1–3 trên lớp không dạy cú pháp Python. Bài kiểm tra đầu vào Python (15–20 phút, không tính điểm) ở đầu tuần 1; sinh viên chưa đạt tự học bù theo danh mục tài liệu giảng viên cung cấp ([Cần bổ sung tài liệu: giáo trình/khoá học Python cơ bản để tự học]) |
| Đơn vị phụ trách | (giảng viên điền sau, theo `course.json → institution`) |
| Giảng viên biên soạn | (giảng viên điền sau, theo `course.json → author`) |

## 2. Mô tả học phần
Học phần thuộc nhóm lập trình ứng dụng trí tuệ nhân tạo, theo lộ trình bốn giai đoạn của giáo trình: nền tảng khoa học dữ liệu và học máy; học sâu, Transformer và Prompt Engineering; lập trình, tinh chỉnh và vận hành mô hình ngôn ngữ lớn (LLM); phát triển ứng dụng RAG, AI Agent và triển khai production [S01]. Sinh viên dùng Python và các thư viện NumPy, Pandas, scikit-learn, PyTorch, Hugging Face Transformers, LangChain để xây dựng quy trình ML end-to-end, điều khiển đầu ra của LLM bằng prompt và tham số giải mã, phân tích phương án API thương mại, LLM cục bộ và tinh chỉnh (LoRA/QLoRA, DPO ở mức demo), rồi tích hợp RAG, Agent, Model Context Protocol (MCP) và Guardrails (rào chắn an toàn cho đầu vào/đầu ra của mô hình) vào một trợ lý AI đóng gói bằng FastAPI/Docker, đo chất lượng bằng Evals (bộ câu hỏi kiểm thử tự động có đáp án chuẩn). Phần cuối học phần bàn về bảo mật theo OWASP, đạo đức và quản trị AI [S01][W12]. Học phần kết thúc bằng một đồ án tích hợp, phù hợp xu hướng các môn đối sánh lấy đồ án làm trục đánh giá (nguồn đối sánh, xem 8.4).

## 3. Mục tiêu học phần
PLO dưới đây là PLO giả định (PLO1–PLO5) [Cần bổ sung tài liệu: danh sách PLO của CTĐT]:
PLO1 vận dụng kiến thức nền tảng toán, khoa học dữ liệu và CNTT; PLO2 phân tích, đánh giá vấn đề và phương án giải pháp; PLO3 thiết kế, phát triển hệ thống/ứng dụng; PLO4 sử dụng thành thạo ngôn ngữ lập trình, thư viện và công cụ hiện đại; PLO5 tuân thủ đạo đức nghề nghiệp, pháp luật và trách nhiệm xã hội.

| Mục tiêu | Mô tả | PLO |
|---|---|---|
| G1 | Trang bị nền tảng ML, học sâu và kiến trúc Transformer, cùng kỹ năng Python với các thư viện AI | PLO1, PLO4 |
| G2 | Rèn kỹ năng điều khiển LLM bằng prompt và tham số giải mã; phân tích phương án API, cục bộ, tinh chỉnh | PLO4, PLO2 |
| G3 | Rèn năng lực xây dựng và đánh giá hệ thống RAG/Agent bằng Evals | PLO2, PLO3 |
| G4 | Hình thành thái độ triển khai AI an toàn, đạo đức, đúng quy định | PLO3, PLO5 |

## 4. Chuẩn đầu ra học phần (CLO)
| CLO | Mô tả (động từ Bloom đo được) | Mức Bloom | PLO |
|---|---|---|---|
| CLO1 | Giải thích quy trình ML end-to-end, nguyên lý mạng nơ-ron và kiến trúc Transformer (tokenization, embedding, self-attention), đồng thời nhận diện overfitting/underfitting qua các chỉ số đánh giá (Accuracy, Precision, Recall, F1) | 2 – Hiểu | PLO1 |
| CLO2 | Triển khai bằng Python pipeline xử lý dữ liệu và mô hình ML (NumPy, Pandas, scikit-learn) có kiểm định chéo, cùng mạng CNN cơ bản (PyTorch), kèm báo cáo kết quả | 3 – Vận dụng | PLO4 |
| CLO3 | Vận dụng kỹ thuật prompting (few-shot, CoT, prompt chaining, đầu ra JSON) và tham số giải mã (temperature, top-k, top-p, beam search) để điều khiển đầu ra của LLM, gọi LLM bằng mã Python | 3 – Vận dụng | PLO4 |
| CLO4 | Phân tích đánh đổi (chi phí, bảo mật, độ trễ, chất lượng) giữa API thương mại, LLM cục bộ và tinh chỉnh (LoRA/QLoRA/DPO) cho một bài toán doanh nghiệp cụ thể | 4 – Phân tích | PLO2 |
| CLO5 | Đánh giá chất lượng và mức an toàn của hệ thống RAG/Agent bằng bộ Evals (tỷ lệ đúng, độ trễ, kịch bản prompt injection theo OWASP) và đề xuất cải tiến có căn cứ | 5 – Đánh giá | PLO2 |
| CLO6 | Thiết kế và triển khai trợ lý AI doanh nghiệp tích hợp RAG, Agent (Function Calling/MCP), Guardrails, đóng gói bằng FastAPI/Docker, tuân thủ đạo đức và quy định về AI | 6 – Sáng tạo | PLO3, PLO5 |

Phân bố Bloom 2–3–3–4–5–6 phù hợp học phần ứng dụng ở mức nâng cao: nền tảng (CLO1–3) dạy trước giữa kỳ, bậc cao (CLO4–6) dạy sau giữa kỳ và đo chủ yếu bằng đồ án.

### 4.1 Ma trận CLO × PLO
(Mức đóng góp: I – Giới thiệu, R – Củng cố, M – Thành thạo)

| CLO | PLO1 | PLO2 | PLO3 | PLO4 | PLO5 |
|---|---|---|---|---|---|
| CLO1 | I | | | | |
| CLO2 | | | | I | |
| CLO3 | | | | R | |
| CLO4 | | R | | | |
| CLO5 | | M | | | |
| CLO6 | | | M | | R |

## 5. Nội dung chi tiết và kế hoạch giảng dạy
Cột "Chuẩn bị của SV" gồm bài tập về nhà. LT và TH tính theo giờ, quy ước giả định 1 giờ = 1 tiết 50 phút (xem mục xác nhận số 1), nên 2 giờ TH = 100 phút; mọi tuần 2 giờ LT + 2 giờ TH, tổng 30 + 30 giờ. "Lab" nghĩa là tuần có bài thực hành riêng để sinh ra lab trong hạng mục LAB; tuần 8 (A2) và tuần 15 (bảo vệ A3) dùng giờ TH cho đánh giá nên không có lab riêng. Các mã W trong bảng đều thuộc nhóm đã mở trang gốc (xem 8.3); nguồn chưa xác minh không được dùng trong bảng.

| Tuần | Bài / Chủ đề | Nội dung chính | CLO | LT | TH | Hoạt động dạy – học | Chuẩn bị của SV | Tài liệu |
|---|---|---|---|---|---|---|---|---|
| 1 | Bức tranh AI và hệ sinh thái thư viện Python cho AI (NumPy) | AI so với lập trình truyền thống; AI-ML-DL-Big Data-IoT; ứng dụng thực tiễn; môi trường Jupyter/Colab; NumPy (mảng, vector hoá); vector, ma trận ở mức dùng thư viện | CLO1, CLO2 | 2 | 2 | Thuyết giảng tích cực, kiểm tra đầu vào Python (không điểm), lab NumPy có hướng dẫn | Hoàn thành lab; tự học Python bù nếu chưa đạt đầu vào | [S01, Module 1.1–1.2] |
| 2 | Pandas, trực quan hoá và Data Pipeline | Đọc/ghi CSV (`read_csv`, `to_csv`); DataFrame; làm sạch (giá trị khuyết; ngoại lai theo IQR; chuẩn hoá z-score); EDA với biểu đồ của pandas (histogram, boxplot; Seaborn nêu trong S01 nhưng chưa dùng trong bài giảng); Feature Engineering | CLO2 | 2 | 2 | Live coding; lab dọn dữ liệu và EDA trên bộ UCI Student Performance (`student-mat.csv`) | Hoàn thành EDA, tạo ≥2 đặc trưng | [S01, Module 1.2], [W19], [W20], [W21], [W22], [W23], [W24], [W25] |
| 3 | Machine Learning với scikit-learn và đánh giá mô hình | Học có giám sát và không giám sát; Gradient Descent trực quan; train/dev/test; overfitting, regularization; cross-validation; Accuracy/Precision/Recall/F1; Error Analysis. Quiz 1 | CLO1, CLO2 | 2 | 2 | Giải bài tập tình huống (99% train / 62% test, số liệu cải biên), lab so sánh 2 thuật toán bằng cross-validation | Hoàn thành notebook ML end-to-end | [S01, Module 1.3] |
| 4 | Mạng nơ-ron và PyTorch: tensor, autograd, CNN | Perceptron, hàm kích hoạt, forward/backprop (khái niệm); Tensor, Autograd, vòng lặp huấn luyện; CNN; RNN/LSTM, GAN, Diffusion chỉ ở mức tổng quan | CLO1, CLO2 | 2 | 2 | Lớp học đảo ngược (xem video/đọc trước), lab CNN Fashion-MNIST từ notebook khung | Vẽ loss/accuracy qua epoch; đạt ≥75% trên tập kiểm thử | [S01, Module 2.1] |
| 5 | Transformer, tokenization và embedding | Self-attention, kiến trúc Transformer; tokenization subword; embeddings; pre-training và fine-tuning/alignment; mô hình đóng và mã nguồn mở (không ghi phiên bản). Quiz 2 | CLO1 | 2 | 2 | Thuyết giảng có trực quan hoá, lab tokenizer và độ tương đồng embedding bằng Hugging Face | Trả lời câu hỏi so sánh CNN/Transformer/Diffusion | [S01, Module 2.2] |
| 6 | Prompt Engineering và đầu ra có cấu trúc | Prompt 4 thành phần; few-shot, CoT, ToT, ReAct; prompt chaining; đầu ra JSON kiểm tra bằng Python; gọi LLM bằng `google-genai`; nghiên cứu có căn cứ (NotebookLM, hoạt động tuỳ chọn) | CLO3 | 2 | 2 | Thực hành theo cặp, chạy và sửa chuỗi 3 prompt cố định của `mock_llm` | Chạy chuỗi 3 bước cố định, ghi bước gây lỗi và thông báo lỗi tương ứng | [S01, Module 2.3], [W09] |
| 7 | Điều khiển sinh văn bản: generate() và chiến lược giải mã | Logits, vòng lặp tự hồi quy; Greedy, Beam, Sampling; temperature, top-k, top-p; repetition_penalty; max_new_tokens, EOS; left/right padding. Quiz 3 | CLO3 | 2 | 2 | Thí nghiệm có đối chứng trên mô hình nhỏ chạy CPU/Colab, lab so sánh 3 cấu hình | Bảng so sánh định tính 3 chiến lược; ôn tập giữa kỳ | [S01, Module 3.1] |
| 8 | Đánh giá giữa kỳ A2 | LT: ôn tập hệ thống CLO1–3, chữa quiz; TH: bài thực hành giữa kỳ tại phòng máy, 90 phút làm bài + 10 phút phát/nộp bài (vừa 2 giờ TH = 100 phút) | CLO1, CLO2, CLO3 | 2 | 2 | Làm bài cá nhân có giám sát, máy chạy ngoại tuyến (không cần khoá API, không mạng), không dùng trợ lý AI | Không có | [S01] |
| 9 | Tinh chỉnh LLM: LoRA/QLoRA, DPO (demo) và dữ liệu chỉ dẫn | DSLM; LoRA (r, lora_alpha, target_modules), QLoRA (4-bit); SFT với `SFTTrainer`, DPO với `DPOTrainer`; thiết kế Instruction Dataset; giao đề đồ án A3 | CLO4 | 2 | 2 | Giảng viên chạy demo hoặc notebook chạy sẵn (không bắt buộc GPU); sinh viên đọc, điền phiếu phân tích, chạy lại tuỳ chọn | Thiết kế bộ 20 mẫu chỉ dẫn; chọn đề tài đồ án | [S01, Module 3.2], [W15], [W16] |
| 10 | LLM cục bộ, đánh đổi API – local – fine-tune và dịch vụ FastAPI | GGUF, lượng tử hoá, LM Studio; đo VRAM/RAM, tokens/s; khung phân tích đánh đổi; FastAPI cơ bản. Quiz 4 | CLO4, CLO6 | 2 | 2 | Phân tích tình huống tổ chức tài chính (cải biên từ S01), lab chạy LLM cục bộ và bọc thành endpoint | Báo cáo đánh đổi 1 trang cho đề tài đồ án | [S01, Module 3.2, 4.3] |
| 11 | RAG: nạp tài liệu, chia đoạn, embedding và vector store (LangChain v1) | Kiến trúc RAG; Document Loaders; chunk size/overlap; embeddings, vector store, retrieval, trích dẫn nguồn; LangChain v1 (`create_agent`, chain cũ ở `langchain-classic`). Mốc đồ án 1: đề xuất kiến trúc (không điểm) | CLO6 | 2 | 2 | Lab RAG có trích dẫn, thử chunk size/overlap | Nộp bản đề xuất kiến trúc đồ án | [S01, Module 4.1], [W07], [W09] |
| 12 | Đánh giá RAG, chat memory và Gemini đa phương thức | Chat Memory; Gemini đa phương thức qua `google-genai`; bộ Evals cho RAG (câu hỏi vàng, tỷ lệ đúng, độ trễ, LLM judge); phân tích lỗi truy xuất | CLO5, CLO6 | 2 | 2 | Lab xây bộ ≥10 câu Evals và đo; peer review kết quả | Mở rộng bộ Evals cho đồ án | [S01, Module 4.1, 4.3], [W09] |
| 13 | AI Agent: Function Calling, MCP, Orchestration và Handoff | Chatbot so với Agent; Planning, Tool Use; Function Calling và MCP (spec 2026-07-28 là bản mới, một số tài liệu mô tả là release candidate); mô tả tool; Orchestration và Handoff (chuyển giao tác tử/người khi độ tin cậy thấp) chỉ ở mức khái niệm, giao đọc trước; đánh giá agent. Quiz 5 (10 phút). Mốc đồ án 2: nộp video demo RAG + Agent 3 phút, không báo cáo trên lớp | CLO5, CLO6 | 2 | 2 | Lab dựng MCP server nhỏ và gọi từ agent | Tích hợp ≥2 tool vào đồ án | [S01, Module 4.2], [W07], [W10], [W11] |
| 14 | Guardrails, bảo mật OWASP, Docker, Evals và giám sát | Guardrails đầu vào/đầu ra; prompt injection; OWASP Top 10 for LLM Applications bản 2026; Docker; Evals tự động; giám sát độ trễ, lỗi, chi phí token; UX sản phẩm AI | CLO5, CLO6 | 2 | 2 | Lab tấn công và phòng thủ prompt injection trên agent mẫu; viết Dockerfile | Hoàn thiện đồ án, Evals ≥20 câu | [S01, Module 4.2–4.3], [W12] |
| 15 | Đạo đức, quản trị AI, khung pháp lý và bảo vệ đồ án | LT: thiên kiến, quyền riêng tư, deepfake, bản quyền; quản trị AI; tổ chức AI-Native; khung pháp lý AI tại Việt Nam. TH: bảo vệ đồ án A3 | CLO5, CLO6 | 2 | 2 | Thảo luận tình huống; bảo vệ theo lịch nhóm | Nộp mã nguồn, báo cáo, video demo | [S01, Module 4.4]; [Cần bổ sung tài liệu: văn bản pháp luật về AI tại Việt Nam] |

### 5.1 Kiểm tra khả thi 30 giờ LT + 30 giờ TH
Tổng giờ theo khối chủ đề: nền tảng và thư viện (tuần 1–3) 6 LT + 6 TH; học sâu và Transformer (tuần 4–5) 4 + 4; prompt và giải mã (tuần 6–7) 4 + 4; giữa kỳ (tuần 8) 2 + 2; tinh chỉnh và LLM cục bộ (tuần 9–10) 4 + 4; RAG (tuần 11–12) 4 + 4; Agent, bảo mật, vận hành (tuần 13–14) 4 + 4; đạo đức và bảo vệ (tuần 15) 2 + 2. Cộng đúng 30 + 30.

Các điểm nặng và cách xử lý:
- Tuần 1–3: ba tuần chứa toàn bộ Chương 1 của S01. Nhờ Python cơ bản được tự học trước (quyết định của giảng viên), tuần 1–3 chỉ dạy thư viện AI; toán được dạy qua công cụ (NumPy, Gradient Descent trực quan) thay vì chứng minh. Rủi ro còn lại: sinh viên chưa đạt đầu vào Python sẽ không theo kịp tuần 2.
- Tuần 4–5: mạng nơ-ron, CNN, PyTorch và Transformer dồn trong 8 giờ. Giải pháp: RNN/LSTM, GAN, Diffusion chỉ giới thiệu khái niệm; backprop dạy mức trực quan; lab CNN dùng notebook khung; công thức self-attention dạy ở mức đọc hiểu, không chứng minh. Nếu vẫn quá tải, chuyển phần lab embedding sang tự học.
- Tuần 13: Function Calling, MCP, Orchestration, Handoff, đánh giá agent, dựng MCP server và Quiz 5 trong 4 giờ là nặng; giảm tải: Orchestration và Handoff chỉ ở mức khái niệm (đọc trước, hỏi đáp 15 phút), Quiz 5 giới hạn 10 phút, MCP server dùng mẫu chạy sẵn để sinh viên chỉ thêm 1 tool, mốc đồ án 2 nộp bằng video 3 phút ngoài giờ.
- Tuần 14: Guardrails, OWASP, Docker, Evals dồn một tuần; giảm tải bằng cách đưa FastAPI vào tuần 10 và Evals nền tảng vào tuần 12.
- Tuần 9: fine-tuning chỉ ở mức demo (quyết định của giảng viên) nên tuần này chủ yếu là phân tích, không huấn luyện thật; vì vậy không bị thiếu giờ nhưng phải đảm bảo CLO4 được đánh giá bằng tình huống, không bằng kết quả huấn luyện.
- Bài lab ở tuần 1–3 chia mức bắt buộc (phần có test tự động, tính điểm) và tuỳ chọn (phần mở rộng); tuần 9 chỉ demo nên sản phẩm chấm được là phiếu phân tích và bộ 20 mẫu chỉ dẫn.
- Tuần 15: bảo vệ đồ án trong 2 giờ TH chỉ đủ cho lớp nhỏ. [Cần bổ sung tài liệu: sĩ số lớp]; nếu lớp đông, bảo vệ theo nhóm và kéo sang lịch thi.

### 5.2 Ma trận CLO × Tuần
| CLO | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | T10 | T11 | T12 | T13 | T14 | T15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CLO1 | ● | | ● | ● | ● | | | ● | | | | | | | |
| CLO2 | ● | ● | ● | ● | | | | ● | | | | | | | |
| CLO3 | | | | | | ● | ● | ● | | | | | | | |
| CLO4 | | | | | | | | | ● | ● | | | | | |
| CLO5 | | | | | | | | | | | | ● | ● | ● | ● |
| CLO6 | | | | | | | | | | ● | ● | ● | ● | ● | ● |

## 6. Phương pháp giảng dạy và học tập
- Thuyết giảng tích cực kèm live coding (CLO1, CLO2, CLO3): mỗi buổi lý thuyết có một ví dụ chạy được ngay trên lớp.
- Thực hành có hướng dẫn với notebook khung và test tự động (CLO2, CLO3): sinh viên hoàn thành phần còn thiếu, nhận phản hồi tức thì từ test.
- Lớp học đảo ngược cho tuần 4–5 (CLO1): sinh viên đọc/xem trước, buổi LT dành cho hỏi đáp và trực quan hoá.
- Học dựa trên tình huống (CLO4): phân tích đánh đổi API, cục bộ, tinh chỉnh cho bối cảnh tài chính, y tế, pháp lý [S01, Module 3.2].
- Học qua dự án (CLO5, CLO6): đồ án A3 giao từ tuần 9, có hai mốc phản hồi (tuần 11, 13), peer review bộ Evals ở tuần 12.
- Demo theo phiếu cho tinh chỉnh (CLO4): giảng viên hoặc notebook chạy sẵn minh hoạ LoRA/QLoRA/DPO, không yêu cầu GPU; chỉ chốt phiên bản thư viện khi biên soạn lab [Cần bổ sung tài liệu: bảng phiên bản thư viện, cấu hình phòng máy, khoá API cho lớp].
- Tự học Python và thư viện: gợi ý có kiểm tra đầu vào ở tuần 1.

## 7. Đánh giá học phần
### 7.1 Cấu trúc điểm
| Thành phần | Hình thức | Thời điểm | CLO | Trọng số |
|---|---|---|---|---|
| A1 – Đánh giá quá trình | Chuyên cần (2%), bài thực hành hằng tuần (12%), quiz (6%) | Tuần 1–7, 9–14 (quiz tuần 3, 5, 7, 10, 13) | CLO1–CLO6 | 20% |
| A2 – Đánh giá giữa kỳ | Bài kiểm tra/thực hành tại phòng máy, cá nhân | Tuần 8 | CLO1, CLO2, CLO3 | 30% |
| A3 – Đánh giá cuối kỳ | Đồ án trợ lý AI doanh nghiệp (giao tuần 9, bảo vệ tuần 15), không thi viết | Tuần 15 / theo lịch thi của trường | CLO3, CLO4, CLO5, CLO6 | 50% |

Tổng 100%. Trọng số lấy đúng `course.json`; A3 là đồ án theo quyết định của giảng viên.

### 7.2 Ma trận CLO × thành phần đánh giá
| CLO | A1 (20%) | A2 (30%) | A3 (50%) | Hình thức tương xứng mức Bloom |
|---|---|---|---|---|
| CLO1 (2) | ✓ quiz tuần 3, 5 | ✓ Phần 1 (9% tổng điểm) | | Câu hỏi giải thích và tình huống chẩn đoán |
| CLO2 (3) | ✓ lab tuần 1–4 | ✓ Phần 2 (12%) | | Thực hành pipeline có chạy được |
| CLO3 (3) | ✓ lab tuần 6–7, quiz tuần 7 | ✓ Phần 3 (9%) | ✓ T1b (2,5%) | Thực hành prompt/giải mã; đầu ra có cấu trúc trong đồ án |
| CLO4 (4) | ✓ quiz tuần 10, lab tuần 9–10 | | ✓ (7,5%) | Phân tích tình huống, báo cáo đánh đổi |
| CLO5 (5) | ✓ lab tuần 12–14, quiz tuần 13 | | ✓ (12,5%) | Đánh giá bằng bộ Evals và báo cáo OWASP |
| CLO6 (6) | ✓ lab tuần 10–14 | | ✓ (27,5%) | Đồ án thiết kế và triển khai, bảo vệ vấn đáp |

Phần trăm trong cột A2 và A3 là phần đóng góp vào tổng 100% điểm học phần, tính từ rubric ở 7.3 (A2: 3,0/4,0/3,0 trên 10 điểm × 30%; A3: tổng 10 điểm × 50%). Phần của A1 không chia riêng theo CLO vì phụ thuộc nội dung quiz và lab từng tuần. CLO4 chỉ có hai nguồn minh chứng: A1 (lab tuần 9–10 chấm phiếu phân tích đánh đổi, quiz tuần 10) và A3 T5 (7,5%); CLO4 không còn gán cho tuần 15.

### 7.3 Tiêu chí / rubric tóm tắt cho từng thành phần
**A1 (20%)**: chuyên cần 2% (tham gia và nộp lab đúng hạn, [Cần bổ sung tài liệu: quy định chuyên cần của trường]); bài thực hành 12% (lấy trung bình các lab tuần 1–7, 9–14; mỗi lab chấm 10 điểm: chạy đúng test tự động 60%, chất lượng mã và nhận xét 40%); quiz 6% (5 quiz ngắn tuần 3, 5, 7, 10, 13, cải biên từ trắc nghiệm S01, xáo trộn vị trí đáp án) [S01].

**A2 (30%, tuần 8)**: bài 10 điểm, làm tại phòng máy trong 90 phút (cộng 10 phút phát/nộp bài, vừa 2 giờ TH = 100 phút theo quy ước tiết 50 phút), cá nhân, không dùng trợ lý AI, dữ liệu và ngữ cảnh mới (không dùng lại đề cũ). Máy thi chạy ngoại tuyến, cài sẵn thư viện, nên không cần khoá API và mạng, đồng thời không truy cập được trợ lý AI trực tuyến. Phần 1 (3,0; CLO1; 20 phút; Bloom 2): từ số liệu train/test mới, nhận diện overfitting/underfitting và giải thích nguyên nhân bằng các chỉ số. Phần 2 (4,0; CLO2; 40 phút; Bloom 3): pipeline làm sạch, đặc trưng, so sánh 2 thuật toán bằng cross-validation, chọn chỉ số phù hợp trên notebook khung. Phần 3 (3,0; CLO3; 30 phút; Bloom 3): chạy chuỗi 3 bước cố định của đề thi để trích xuất JSON từ một thông báo có sẵn trong đề; chuỗi và prompt do đề thi cung cấp, sinh viên không viết prompt mới; chạy bằng tệp `mock_llm` riêng của đề thi do giảng viên cung cấp (không phải tệp của tuần 6; chỉ trả lời theo mẫu prompt của đề, không gọi mạng); dùng hàm kiểm tra JSON để xác định bước gây lỗi và thông báo lỗi (1,0 điểm); chạy hàm kiểm tra JSON đã học (Ví dụ 3) trên một đầu ra mới của đề thi, ghi thông báo lỗi và viết 2–3 dòng phản hồi tương ứng gửi cho bước gây lỗi (0,75 điểm; hoạt động Bloom 3, áp dụng thao tác đã luyện trong tuần 6); áp dụng hai cấu hình giải mã cho trước (temperature, top-k) trên bảng logits mẫu bằng NumPy và nêu khác biệt phân phối xác suất (1,0 điểm); viết 2–3 dòng nêu điểm đặt vòng phản hồi (0,25 điểm). Đề thi không gọi LLM thật: mọi đầu ra đều lấy từ tệp `mock_llm` của đề. Đề thi không dùng lại prompt hay dữ liệu của tuần 6. Cải biên từ bài thực hành và tự luận Chương 1–3 của S01 [S01].

**A3 (50%, đồ án)**: sản phẩm gồm mã nguồn, báo cáo, video demo, bảo vệ vấn đáp. Đề: trợ lý AI doanh nghiệp gồm RAG tri thức nội bộ có trích dẫn, Agent với ≥2 tool (đề xuất: ≥1 tool đi qua MCP server), Guardrails và handoff, đóng gói FastAPI/Docker, bộ Evals ≥20 câu, dựa trên đồ án Chương 4 của S01 và bổ sung báo cáo đánh giá đối chiếu OWASP [S01][W12]. Hình thức nhóm 2–3 sinh viên, chấm điểm cá nhân qua vấn đáp (đề xuất, giảng viên quyết định). Rubric 10 điểm:

| Tiêu chí | CLO | Điểm | Trọng số tổng |
|---|---|---|---|
| T1a. RAG chính xác, có trích dẫn, từ chối khi ngoài phạm vi | CLO6 | 1,5 | 7,5% |
| T1b. Đầu ra có cấu trúc (JSON hợp lệ), prompt chain và cấu hình giải mã có lý giải | CLO3 | 0,5 | 2,5% |
| T2. Agent: lập kế hoạch, tool use, MCP, handoff | CLO6 | 2,0 | 10% |
| T3. Guardrails, bộ Evals ≥20 câu, báo cáo đánh giá và cải tiến, đối chiếu OWASP | CLO5 | 2,5 | 12,5% |
| T4. Đóng gói FastAPI/Docker chạy bằng một lệnh, mã nguồn, UX | CLO6 | 1,0 | 5% |
| T5. Báo cáo phân tích đánh đổi API/local/fine-tune | CLO4 | 1,5 | 7,5% |
| T6. Bảo vệ, đạo đức và tuân thủ quy định | CLO6 | 1,0 | 5% |

## 8. Tài liệu học tập
### 8.1 Giáo trình chính
1. [S01] Giáo trình "Làm chủ AI từ cơ bản đến nâng cao" (tệp `Giao_Trinh_Lap_trinh_AI.docx`), 4 chương theo lộ trình 4 giai đoạn. Giáo trình không ghi tác giả, nhà xuất bản, năm và không đánh số trang, nên trích dẫn theo chương/module; nhiều module còn sơ sài, thiếu công thức và mã nguồn [Cần bổ sung tài liệu: giáo trình ML/DL tham khảo có mã nguồn; tài liệu chính thức scikit-learn, PyTorch, Hugging Face Transformers].

### 8.2 Tài liệu tham khảo
1. [W07] LangChain v1, Migration guide.
2. [W09] Migrate to the Google GenAI SDK.
3. [W15] TRL documentation, PEFT integration (SFTTrainer, DPOTrainer, QLoRA).
4. [W12] OWASP Top 10 for LLM Applications (bản 2026).
5. [W10] Model Context Protocol, đặc tả (spec 2026-07-28; [W11] mô tả đây là release candidate, chốt phiên bản khi biên soạn bài giảng).

### 8.3 Tài nguyên trực tuyến
Tình trạng kiểm chứng (ngày truy cập 2026-12-15, qua WebSearch/WebFetch theo quyết định của giảng viên):
- Đã mở trang gốc, dùng được làm căn cứ: [W01], [W03], [W06] (một phần), [W07], [W09] (một phần; URL chuyển sang `aistudio.google.com`), [W43] (trang di trú google-genai, ngày 2026-12-17; căn cứ cho mục 3.5 tuần 6), [W44] (trang bắt đầu Gemini API, ngày 2026-12-17; chỉ dùng để ghi nhận Interactions API, bài không dạy), [W10], [W11] (một phần, bản release candidate), [W12], [W15], [W16] (một phần; URL chuyển sang `gemma.ai`), [W17] (Google Colab FAQ). Riêng W10: spec 2026-07-28; W11 nêu đây là release candidate nên bài giảng phải ghi rõ và chốt lại phiên bản spec khi biên soạn.
- Chưa xác minh, chỉ gợi ý tham khảo, không dùng làm căn cứ kiến thức: [W02], [W04], [W05], [W08], [W13], [W14]. Riêng W14 (Luật Trí tuệ nhân tạo): trang trả lỗi truy cập, ngày thông qua/hiệu lực chỉ từ đoạn trích; không đưa vào bài giảng trước khi đối chiếu công báo.

### 8.4 Nguồn đối sánh đề cương (không phải tài liệu học tập của sinh viên)
- [W01] Stanford CS224N, NLP with Deep Learning; [W03] Stanford CS329T, Building and evaluating agentic systems; [W06] ACM/IEEE-CS/AAAI CS2023, khối kiến thức Artificial Intelligence. Chỉ dùng để đối sánh cấu trúc môn và đồ án, không dùng làm căn cứ nội dung bài giảng.

## 9. Quy định của học phần
- Chuyên cần: tham gia đầy đủ buổi lý thuyết và thực hành; điều kiện dự đánh giá theo quy chế đào tạo của trường [Cần bổ sung tài liệu: quy chế đào tạo của trường].
- Nộp bài: lab nộp qua kho mã/hệ thống lớp theo hạn của tuần; nộp trễ bị trừ điểm theo mức công bố ở buổi đầu. Đồ án có hai mốc phản hồi (tuần 11, 13), nộp cuối ở tuần 15.
- Liêm chính học thuật: không sao chép mã hoặc báo cáo của người khác; mọi nguồn tham khảo phải ghi rõ; đồ án nhóm phải có nhật ký đóng góp (lịch sử commit) để chấm cá nhân.
- Sử dụng công cụ AI: được dùng trợ lý AI khi làm lab và đồ án với điều kiện ghi rõ công cụ và nội dung được hỗ trợ; sinh viên chịu trách nhiệm hiểu và giải thích được mã nộp. Không dùng trợ lý AI trong A2 (máy thi ngoại tuyến, không cần khoá API) và trong vấn đáp.
- Bảo mật: không đưa khoá API vào mã nguồn hoặc kho công khai; không đưa dữ liệu cá nhân thật vào prompt gửi dịch vụ bên ngoài; dùng dữ liệu giả lập hoặc đã ẩn danh.
- Hạ tầng: không giả định GPU cố định; lab mặc định chạy được trên CPU/Colab hoặc notebook chạy sẵn.

## 10. Thông tin phê duyệt
| Ngày biên soạn | Người biên soạn | Trưởng bộ môn | Trưởng khoa |
|---|---|---|---|
| 2026-12-15 | (giảng viên điền sau) | | |

### Các điểm cần giảng viên xác nhận khi duyệt
1. Danh sách PLO thật của CTĐT (đang dùng PLO1–PLO5 giả định), loại học phần, khối kiến thức, quy ước giờ tự học. Đơn vị tiết 50 phút đã được giảng viên xác nhận ngày 2026-12-17.
2. Điều kiện đồ án A3: nhóm 2–3 người, chấm cá nhân bằng vấn đáp; yêu cầu ≥1 tool qua MCP; lịch bảo vệ khi lớp đông.
3. Tuần 4–5 và tuần 14 là các tuần nặng; chấp nhận phương án cắt giảm ở 5.1 hay điều chỉnh.
4. Khoá API LLM (Gemini hoặc tương đương) cho lab tuần 6 và 11–14, cấu hình phòng máy, bộ dữ liệu mở cho lab: chưa có tài liệu xác nhận. A2 không phụ thuộc khoá API (dùng `mock_llm` cục bộ).
5. Nội dung khung pháp lý AI Việt Nam (tuần 15) cần văn bản gốc đối chiếu trước khi viết bài giảng.
