# Research brief — Lập trình AI (AI401)

Ghi chú phương pháp: (1) Phần NotebookLM chưa thực hiện được vì MCP chưa xác thực; xem `sources/notebooklm/_CAN-CHAY-THU-CONG.md`. [Cần bổ sung tài liệu: kết quả NotebookLM]. (2) MCP Perplexity báo lỗi 401 (khoá API không hợp lệ), nên toàn bộ tra cứu web dùng WebSearch theo phương án dự phòng. Kết quả tìm kiếm chủ yếu là đoạn trích; các dữ kiện chưa mở được trang gốc được đánh dấu "cần xác minh". Truy vấn không chứa thông tin cá nhân. Ngày truy cập: 2026-12-15.

## Tóm tắt

1. Nguồn nội bộ duy nhất là giáo trình S01, 4 chương: nền tảng ML; Deep Learning, Transformer, Prompt Engineering; sinh văn bản, LoRA/QLoRA, LLM cục bộ; RAG, Agent, LLMOps, quản trị AI [S01]. Các module còn sơ sài, thiếu công thức và mã nguồn.
2. Các môn tham chiếu hàng đầu đã chuyển trọng tâm từ "mô hình" sang "xây và đánh giá hệ thống agent": Stanford CS329T xây dựng và đánh giá ứng dụng agentic theo đồ án [W03]; chuỗi MOOC Berkeley có tool use, RAG, đa tác tử, an toàn, đánh giá agent [W02].
3. CS224N vẫn là mẫu cho phần nền tảng DL/Transformer/LLM, có đồ án cuối kỳ mặc định hoặc tuỳ chọn [W01].
4. Hugging Face smol course và Agents Course là OER phù hợp cho phần fine-tuning (SFT, LoRA, DPO) và agent [W04][W05].
5. CS2023 của ACM/IEEE-CS/AAAI đổi tên khối kiến thức "Intelligent Systems" thành "Artificial Intelligence" và tăng nội dung CS Core cho AI [W06]. Số giờ chính thức cần đối chiếu báo cáo cuối.
6. LangChain v1: các chain cũ (LLMChain, ConversationChain) chuyển sang gói `langchain-classic`; `create_agent` thay `create_react_agent` [W07][W08]. S01 ghi "RAG với LangChain" nên mã mẫu phải viết lại theo API v1.
7. SDK Gemini: `google-generativeai` đã deprecated, dùng `google-genai` với đối tượng client [W09].
8. Fine-tuning hiện hành dùng TRL `SFTTrainer` + PEFT + `BitsAndBytesConfig` [W15]; hướng dẫn QLoRA chính thức của Google yêu cầu `peft>=0.19.0` và `transformers>=5.10.1` [W16], tức dòng transformers 5.x.
9. MCP là chủ đề S01 chưa có. Bản spec mới nhất tìm được là 2026-07-28 (kiến trúc stateless, kiểm tra tham số `iss`, chính sách deprecation), do Agentic AI Foundation thuộc Linux Foundation quản trị [W10][W11].
10. Bảo mật: OWASP Top 10 for LLM Applications có bản 2026, LLM01 vẫn là Prompt Injection [W12][W13]. Bản 2025 là bản đã đăng 11/2024 và nhiều tài liệu còn nhắc.
11. Pháp lý: Luật Trí tuệ nhân tạo số 134/2025/QH15 được Quốc hội thông qua 10/12/2025, hiệu lực 1/3/2026 theo báo chí; hệ thống đang vận hành có thời gian chuyển tiếp 12–18 tháng [W14]. Cần đối chiếu công báo.
12. Hạ tầng thực hành: Google không công bố hạn mức GPU miễn phí của Colab và loại GPU thay đổi theo thời gian [W17]. Lab fine-tuning không được giả định một GPU cố định.
13. Sức chứa: S01 có 4 giai đoạn, trong khi học phần chỉ 15 tuần (30 giờ lý thuyết, 30 giờ thực hành) [S01]. Cần cắt giảm hoặc dồn thời lượng, xem Đề xuất.

## Đối sánh chương trình

| Môn | Chủ đề chính | Thời lượng / hình thức | Đánh giá | Nguồn |
|---|---|---|---|---|
| Stanford CS224N | DL cho NLP, Transformer, LLM | Một học kỳ quarter; lịch tentative | Bài tập hàng tuần, tham gia (3% ở bản 2023–24), đồ án cuối kỳ mặc định (QA) hoặc tuỳ chọn; trọng số còn lại cần xác minh | [W01] |
| Stanford CS329T | Prompting, RAG, đánh giá agent, RL cho agent, MCP | Một học kỳ; theo đồ án | Bài tập Python (Gradescope) và đồ án; trọng số chưa xác minh | [W03] |
| Berkeley LLM Agents / Agentic AI MOOC | Nền tảng LLM, reasoning, planning, tool use, RAG, đa tác tử, an toàn, đánh giá agent | MOOC theo tuần với bài giảng khách mời | Chứng chỉ theo bậc; chi tiết chưa xác minh | [W02] |
| Hugging Face smol course | SFT, chat template, LoRA, DPO, đánh giá, agent | Tự học theo unit | Capstone/bài thực hành; không điểm số | [W04] |
| Hugging Face Agents Course | Khung agent, function-calling, bonus fine-tune LoRA | Tự học theo unit | Bài tập cuối xây agent chạy benchmark | [W05] |
| AI401 (S01 + course.json) | ML nền tảng, DL, LLM, fine-tuning, RAG, Agent, LLMOps | 15 tuần, 3 tín chỉ (30 lý thuyết + 30 thực hành) | A1 20%, A2 30% (tuần 8), A3 50% | [S01] |

Nhận xét: các môn quốc tế đều xoay quanh một đồ án cuối kỳ, khớp với phương án A3 dạng đồ án trong S01 (trợ lý AI doanh nghiệp) [S01][W03]. Không môn nào dạy nền tảng ML cổ điển và LLMOps trong cùng một học kỳ.

## Cập nhật chuyên môn

Nên đưa vào:
- LangChain v1 và `create_agent`; LangGraph khi cần điều phối tuỳ biến [W07][W08].
- `google-genai` cho phần Gemini đa phương thức [W09].
- Model Context Protocol, tối thiểu một buổi: khái niệm, so sánh với Function Calling, rủi ro bảo mật [W10][W11].
- OWASP Top 10 for LLM Applications bản 2026 làm khung cho Guardrails; prompt injection trực tiếp và gián tiếp, nguyên tắc quyền tối thiểu, người duyệt cho hành động đặc quyền [W12][W13].
- Đánh giá agent và RAG (Evals) như một chủ đề chính, theo hướng CS329T và Berkeley [W02][W03].
- Luật Trí tuệ nhân tạo 134/2025/QH15 cho phần đạo đức và quản trị, thay cho nội dung chung chung [W14].
- DPO/preference alignment là mở rộng tuỳ chọn sau SFT [W04].

Nên bỏ hoặc cảnh báo là lỗi thời:
- Mọi mã dùng `LLMChain`, `ConversationChain`, `create_react_agent`, `MessageGraph` [W07][W08].
- Mã dùng `google.generativeai`, `genai.configure`, `GenerativeModel` [W09]. Lưu ý: bản tóm tắt bên thứ ba nói `frequency_penalty` và `presence_penalty` không được hỗ trợ trực tiếp trong google-genai; cần kiểm tra tài liệu chính thức trước khi dựa vào.
- Các module `vertexai` generative (`generative_models`, `language_models`, v.v.) theo thông báo sẽ ngừng sau 24/6/2026 [W09] (đã qua mốc này).
- Tên mô hình và benchmark trong S01 (DeepSeek R1, Qwen, Llama, Gemini, MMLU, HumanEval) chưa kiểm chứng; không ghi phiên bản cụ thể trong bài giảng nếu chưa có nguồn web riêng.

## Khoảng trống

1. NotebookLM chưa chạy: thiếu khung đề cương, rà soát logic và trích xuất theo chủ đề từ S01. [Cần bổ sung tài liệu: kết quả NotebookLM]
2. Perplexity MCP lỗi khoá API; các nguồn W chủ yếu được xác nhận qua đoạn trích tìm kiếm. Cần giảng viên sửa khoá hoặc chấp nhận kiểm chứng bằng WebFetch ở bước viết bài giảng.
3. Chưa có trọng số đánh giá và bảng tuần chi tiết của CS224N, CS329T và Berkeley; bảng đối sánh còn thô. [Cần bổ sung tài liệu: syllabus đầy đủ]
4. Số giờ chính thức của khối AI trong CS2023 chưa đọc được (bản Alpha ghi 10 giờ CS Core và 10 giờ KA Core nhưng đó là bản nháp) [W06].
5. Chưa kiểm chứng phiên bản ổn định hiện tại của transformers, PEFT, bitsandbytes, FastAPI, LM Studio; chỉ có ngưỡng tối thiểu từ hướng dẫn Gemma [W16]. [Cần bổ sung tài liệu: bảng phiên bản]
6. Chưa tìm được bộ dữ liệu RAG/Evals mở cụ thể và danh sách mô hình nhỏ thích hợp cho 16 GB VRAM. [Cần bổ sung tài liệu]
7. Ngày hiệu lực Luật AI chỉ lấy từ báo chí; cần đối chiếu công báo [W14].
8. Mâu thuẫn: bản OWASP "2025" (đăng 11/2024) và bản "2026" cùng tồn tại; nhiều tài liệu bên thứ ba vẫn viết 2025 [W12]. Dùng bản 2026 nhưng ghi chú.
9. Giảng viên cần quyết: (a) mức tiên quyết Python và ML; (b) có dạy fine-tuning thật trên GPU hay chỉ demo; (c) có đưa MCP và DPO vào không; (d) bài thi A3 là đồ án hay thi; (e) tên đơn vị và tác giả trong `course.json` còn trống.

## Đề xuất

Thứ tự chủ đề 15 tuần (đề xuất để SYL-01 cân nhắc, sức chứa thực tế cần giảng viên duyệt):
- Tuần 1–3: Bức tranh AI, Python/NumPy/Pandas, pipeline dữ liệu, ML có giám sát và không giám sát, đánh giá mô hình (Chương 1 của S01, nén lại) [S01].
- Tuần 4–5: Mạng nơ-ron, PyTorch cơ bản, CNN; Transformer, tokenization, embedding [S01].
- Tuần 6: Prompt Engineering, prompt chaining, đầu ra JSON có cấu trúc [S01].
- Tuần 7: `generate()`, decoding, temperature, top-k, top-p; ôn tập [S01].
- Tuần 8: A2 giữa kỳ (theo `course.json`).
- Tuần 9–10: LoRA/QLoRA với TRL/PEFT trên mẫu nhỏ; LLM cục bộ (GGUF, LM Studio) [S01][W15][W16].
- Tuần 11–12: RAG với LangChain v1 và Gemini `google-genai`; đánh giá RAG [S01][W07][W09].
- Tuần 13: Agent, Function Calling, MCP, Handoff [S01][W10].
- Tuần 14: Guardrails và bảo mật theo OWASP; FastAPI, Docker, Evals [S01][W12].
- Tuần 15: Đạo đức, Luật AI Việt Nam, trình bày đồ án [S01][W14].

CLO gợi ý (động từ Bloom, mức 1–6; SYL-01 sẽ chuẩn hoá):
- CLO1 (Bloom 2): Giải thích quy trình ML end-to-end và các chỉ số đánh giá, nhận diện overfitting.
- CLO2 (Bloom 3): Triển khai mô hình ML/DL cơ bản bằng Python (scikit-learn, PyTorch).
- CLO3 (Bloom 3): Áp dụng kỹ thuật prompting và tham số decoding để điều khiển đầu ra LLM.
- CLO4 (Bloom 4): Phân tích đánh đổi giữa API thương mại, mô hình cục bộ và fine-tuning (LoRA/QLoRA).
- CLO5 (Bloom 5): Đánh giá chất lượng hệ thống RAG/Agent bằng bộ Evals và đề xuất cải tiến.
- CLO6 (Bloom 6): Thiết kế và triển khai trợ lý AI có Guardrails, đóng gói bằng FastAPI/Docker, tuân thủ đạo đức và quy định.

Ý tưởng bài đánh giá:
- A1 (20%): quiz cải biên từ trắc nghiệm của S01 (xáo vị trí đáp án), lab hằng tuần có test tự động, chuyên cần [S01].
- A2 (30%, tuần 8): bài thực hành giữa kỳ gồm pipeline ML với cross-validation trên số liệu mới cộng một chuỗi prompt trích xuất JSON; cải biên từ bài thực hành và tự luận Chương 1–2 của S01 (số liệu overfitting khác 99%/62%) [S01].
- A3 (50%): đồ án trợ lý AI doanh nghiệp (RAG + Agent + Guardrails + FastAPI/Docker + bộ Evals ít nhất 20 câu) dựa trên đồ án Chương 4 của S01, bổ sung một báo cáo đánh giá và đối chiếu OWASP [S01][W03][W12]. Phương án dự phòng: thi viết kết hợp thực hành ngắn.

Ý tưởng lab: (1) Fashion-MNIST/CIFAR-10 với CNN nhỏ [S01]; (2) so sánh ba chiến lược decoding [S01]; (3) LoRA/QLoRA 100–200 mẫu trên Colab, có phương án chạy CPU/API khi không có GPU [S01][W17]; (4) RAG có trích dẫn, so sánh chunk size/overlap [S01]; (5) tấn công và phòng thủ prompt injection trên agent mẫu [W13]; (6) dựng một MCP server nhỏ gọi từ agent [W10].
