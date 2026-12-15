# Research brief — Lập trình AI (AI401)

Ghi chú phương pháp:
1. NotebookLM: theo quyết định của giảng viên (2026-12-15), phần NotebookLM được bỏ qua và nguồn N.. được miễn; không có mã N nào và không bịa N... Các nội dung đáng lẽ lấy từ N được trích trực tiếp từ giáo trình [S01] hoặc gắn [Cần bổ sung tài liệu: ...]. Xem mục "Quyết định của giảng viên".
2. Mọi nguồn W (W01–W17) được lấy qua WebSearch/WebFetch, KHÔNG phải qua Perplexity; giảng viên đã chấp nhận WebSearch/WebFetch làm nguồn W (2026-12-15), giữ nguyên nhãn kiểm chứng.
3. Quy ước nhãn tại từng dữ kiện W: **[đã mở trang gốc]** = đã dùng WebFetch đọc trang nguồn (hoặc được người phản biện xác nhận) và dữ kiện khớp; **[cần xác minh — chưa mở trang gốc]** = chỉ có đoạn trích tìm kiếm hoặc trang gốc không xác nhận được. Bài giảng không trích lại dữ kiện mang nhãn "cần xác minh" khi chưa mở trang gốc.
4. Truy vấn không chứa thông tin cá nhân. Ngày truy cập: 2026-12-15.

Bảng tình trạng kiểm chứng nguồn W (lấy qua WebSearch/WebFetch, không phải Perplexity):

| Mã | Tình trạng | Ghi chú |
|---|---|---|
| W01 | đã mở trang gốc | Winter 2026: bài tập 48%, đồ án 49%, tham gia 3% |
| W03 | đã mở trang gốc (một phần) | Có chủ đề, lịch đồ án; trang không có trọng số điểm |
| W06 | đã mở trang gốc (một phần) | Có khối "Artificial Intelligence (AI)"; không nêu đổi tên hay số giờ |
| W07, W10, W12 | đã mở trang gốc (người phản biện) | Khớp |
| W09 | đã mở trang gốc (một phần) | URL chuyển sang `aistudio.google.com/docs/migrate`; không có chữ "deprecated", không có mốc 24/6/2026 |
| W11 | đã mở trang gốc (một phần) | Là bản release candidate; không nhắc `iss`, AAIF/Linux Foundation |
| W14 | cần xác minh | Trang trả HTTP 403 cho WebFetch |
| W15 | đã mở trang gốc | Khớp |
| W16 | đã mở trang gốc (một phần) | URL chuyển sang `gemma.ai/tuning/qlora/` (chân trang "Google DeepMind") |
| W02, W04, W05, W08, W13, W17 | cần xác minh — chưa mở trang gốc | Chỉ có đoạn trích tìm kiếm |

## Tóm tắt

1. Nguồn nội bộ duy nhất là giáo trình S01, 4 chương: nền tảng ML; Deep Learning, Transformer, Prompt Engineering; sinh văn bản, LoRA/QLoRA, LLM cục bộ; RAG, Agent, LLMOps, quản trị AI [S01]. Các module còn sơ sài, thiếu công thức và mã nguồn.
2. Các môn tham chiếu hàng đầu chuyển trọng tâm từ "mô hình" sang "xây và đánh giá hệ thống agent": Stanford CS329T gồm prompting, RAG, đánh giá agent (kể cả LLM judge), MCP, bảo mật agent và đồ án theo kỳ, không có thi [W03] [đã mở trang gốc]; chuỗi MOOC Berkeley có tool use, RAG, đa tác tử, an toàn, đánh giá agent [W02] [cần xác minh — chưa mở trang gốc].
3. CS224N vẫn là mẫu cho nền tảng DL/Transformer/LLM; bản Winter 2026: bài tập 48%, đồ án cuối kỳ 49%, tham gia 3% [W01] [đã mở trang gốc].
4. Hugging Face smol course và Agents Course là OER phù hợp cho fine-tuning (SFT, LoRA, DPO) và agent [W04][W05] [cần xác minh — chưa mở trang gốc].
5. CS2023 có khối kiến thức "Artificial Intelligence (AI)" [W06] [đã mở trang gốc]. Việc đổi tên từ "Intelligent Systems", tăng nội dung CS Core và số giờ chính thức chưa xác nhận được từ trang này [cần xác minh — chưa mở trang gốc].
6. LangChain v1: chain cũ (LLMChain, ConversationChain) chuyển sang `langchain-classic`; `create_agent` thay `create_react_agent` [W07] [đã mở trang gốc]; LangGraph v1 [W08] [cần xác minh — chưa mở trang gốc]. S01 ghi "RAG với LangChain" nên mã mẫu phải viết lại theo API v1.
7. SDK Gemini: trang di trú khuyến nghị mạnh việc chuyển từ `google-generativeai` sang `google-genai`; ví dụ "After" dùng `google-genai` [W09] [đã mở trang gốc]. Trang không dùng từ "deprecated" nên không viết "đã deprecated" trong bài giảng.
8. Fine-tuning hiện hành: TRL `SFTTrainer` nhận `peft_config` và `quantization_config` (`BitsAndBytesConfig`, nf4) [W15] [đã mở trang gốc]. Hướng dẫn QLoRA cho Gemma yêu cầu `transformers>=5.10.1`, `trl>=0.16.0`, `peft>=0.19.0`, bitsandbytes không ghim phiên bản [W16] [đã mở trang gốc].
9. MCP là chủ đề S01 chưa có. Bản spec 2026-07-28 tồn tại, kiến trúc stateless [W10] [đã mở trang gốc, người phản biện]. Bài blog AAIF mô tả đây là release candidate: bỏ bước initialize, `server/discover`, bắt buộc kiểm tra issuer theo RFC 9207, chính sách deprecation tối thiểu 12 tháng, đề xuất deprecate Roots/Sampling/Logging/DCR/HTTP+SSE, sớm nhất 28/7/2027 [W11] [đã mở trang gốc]. Trang không nhắc Agentic AI Foundation hay Linux Foundation [cần xác minh — chưa mở trang gốc về quản trị].
10. Bảo mật: OWASP Top 10 for LLM Applications có bản 2026, LLM01 là Prompt Injection [W12] [đã mở trang gốc, người phản biện]; toàn văn LLM01 bản 2023–24 [W13] [cần xác minh — chưa mở trang gốc].
11. Pháp lý: Luật Trí tuệ nhân tạo số 134/2025/QH15, thông qua 10/12/2025, hiệu lực 1/3/2026, chuyển tiếp 12–18 tháng cho hệ thống đang vận hành [W14] [cần xác minh — chưa mở trang gốc; trang trả 403, số liệu từ đoạn trích/báo chí]. Không đưa vào bài giảng trước khi đối chiếu công báo.
12. Hạ tầng thực hành: Google không công bố hạn mức GPU miễn phí của Colab, loại GPU thay đổi theo thời gian [W17] [cần xác minh — chưa mở trang gốc]. Lab fine-tuning không giả định một GPU cố định.
13. Sức chứa: S01 có 4 giai đoạn, học phần chỉ 15 tuần (30 giờ lý thuyết, 30 giờ thực hành) [S01]. Cần cắt giảm hoặc dồn thời lượng, xem Đề xuất.

## Đối sánh chương trình

| Môn | Chủ đề chính | Thời lượng / hình thức | Đánh giá | Nguồn |
|---|---|---|---|---|
| Stanford CS224N (Winter 2026) | DL cho NLP, Transformer, LLM | Một học kỳ quarter | Bài tập 48% (4 bài), đồ án cuối kỳ 49%, tham gia 3% | [W01] [đã mở trang gốc] |
| Stanford CS329T | Prompting, RAG, đánh giá agent, MCP, RL cho agent, bảo mật agent | Một học kỳ; theo đồ án | Homework + đồ án (đề xuất, giữa kỳ, bán kết, hội chợ, báo cáo); không thi; trang không nêu trọng số | [W03] [đã mở trang gốc] |
| Berkeley Agentic AI MOOC | LLM, reasoning, planning, tool use, RAG, đa tác tử, an toàn, đánh giá agent | MOOC theo tuần | Chứng chỉ theo bậc | [W02] [cần xác minh — chưa mở trang gốc] |
| Hugging Face smol course | SFT, chat template, LoRA, DPO, đánh giá, agent | Tự học theo unit | Capstone/thực hành, không điểm | [W04] [cần xác minh — chưa mở trang gốc] |
| AI401 (S01 + course.json) | ML nền tảng, DL, LLM, fine-tuning, RAG, Agent, LLMOps | 15 tuần, 3 tín chỉ (30 LT + 30 TH) | A1 20%, A2 30% (tuần 8), A3 50% | [S01] |

Đã bỏ cột/hàng "chưa xác minh" (Agents Course W05) để bảng gọn; W05 vẫn dùng làm OER cho agent [cần xác minh — chưa mở trang gốc].

Nhận xét: CS224N và CS329T đều có đồ án chiếm tỷ trọng lớn hoặc là trục chính, khớp với phương án A3 dạng đồ án trong S01 [S01][W01][W03]. Không môn nào dạy nền tảng ML cổ điển và LLMOps trong cùng một học kỳ (nhận xét của maker từ các nguồn đã mở).

## Cập nhật chuyên môn

Nên đưa vào:
- LangChain v1 và `create_agent`; LangGraph khi cần điều phối tuỳ biến [W07] [đã mở trang gốc]; [W08] [cần xác minh — chưa mở trang gốc].
- `google-genai` cho phần Gemini đa phương thức [W09] [đã mở trang gốc].
- Model Context Protocol, tối thiểu một buổi: khái niệm, so sánh với Function Calling, rủi ro bảo mật; ghi rõ spec 2026-07-28 là bản mới, một số tài liệu mô tả là release candidate [W10] [đã mở trang gốc], [W11] [đã mở trang gốc]. CS329T cũng có chủ đề MCP và viết mô tả tool [W03] [đã mở trang gốc].
- OWASP Top 10 for LLM Applications bản 2026 làm khung Guardrails [W12] [đã mở trang gốc]; prompt injection trực tiếp/gián tiếp, quyền tối thiểu, người duyệt cho hành động đặc quyền [W13] [cần xác minh — chưa mở trang gốc].
- Đánh giá agent và RAG (Evals, LLM judge) như chủ đề chính [W03] [đã mở trang gốc]; [W02] [cần xác minh — chưa mở trang gốc].
- Luật Trí tuệ nhân tạo 134/2025/QH15 cho phần đạo đức và quản trị [W14] [cần xác minh — chưa mở trang gốc].
- DPO/preference alignment là mở rộng tuỳ chọn sau SFT: TRL có `DPOTrainer` dùng được với LoRA [W15] [đã mở trang gốc]; [W04] [cần xác minh — chưa mở trang gốc].

Nên bỏ hoặc cảnh báo là lỗi thời:
- Mọi mã dùng `LLMChain`, `ConversationChain`, `create_react_agent`, `MessageGraph` [W07] [đã mở trang gốc]; [W08] [cần xác minh — chưa mở trang gốc].
- Mã dùng `google.generativeai`, `genai.configure`, `GenerativeModel`: trang chính thức chỉ "khuyến nghị mạnh" chuyển sang `google-genai` [W09] [đã mở trang gốc].
- Các module `vertexai` generative ngừng sau 24/6/2026: trang W09 không nêu mốc này, chỉ có trong đoạn trích tìm kiếm trước đó [W09] [cần xác minh — chưa mở trang gốc]. Không đưa vào bài giảng nếu chưa có nguồn chính thức khác.
- Ghi chú về `frequency_penalty`/`presence_penalty`: trang W09 không nói rõ có hỗ trợ hay không (chỉ có trong ví dụ Go) [W09] [đã mở trang gốc]; phải kiểm tra tài liệu tham chiếu API trước khi dựa vào.
- Tên mô hình và benchmark trong S01 (DeepSeek R1, Qwen, Llama, Gemini, MMLU, HumanEval) chưa kiểm chứng; không ghi phiên bản cụ thể nếu chưa có nguồn web riêng.

## Khoảng trống

1. Không có nguồn N..: giảng viên đã miễn (xem "Quyết định của giảng viên"). Khung đề cương, rà soát logic và trích xuất theo chủ đề lấy trực tiếp từ S01; phần "Đề xuất" là suy luận của maker từ S01 và W.
2. Nguồn W lấy qua WebSearch/WebFetch (đã được giảng viên chấp nhận). Đã mở trang gốc cho W01, W03, W06, W09, W11, W15, W16 (cùng W07, W10, W12 do người phản biện). Chưa mở được: W14 (403), W02, W04, W05, W08, W13, W17 [cần xác minh — chưa mở trang gốc].
3. Trọng số điểm chi tiết của CS329T và Berkeley chưa có; CS224N đã có (W01). [Cần bổ sung tài liệu: syllabus đầy đủ]
4. Số giờ chính thức của khối AI trong CS2023 và việc đổi tên từ "Intelligent Systems" chưa xác nhận được; trang W06 chỉ liệt kê khối AI [W06] [cần xác minh — chưa mở trang gốc].
5. Chưa kiểm chứng phiên bản ổn định hiện tại của bitsandbytes, FastAPI, LM Studio; ngưỡng tối thiểu transformers/trl/peft chỉ từ hướng dẫn Gemma, và trang TRL/PEFT nêu ví dụ dùng bản 1.20.0 [W15][W16] [đã mở trang gốc]. [Cần bổ sung tài liệu: bảng phiên bản]
6. Chưa tìm được bộ dữ liệu RAG/Evals mở cụ thể và danh sách mô hình nhỏ cho 16 GB VRAM. (TRL dùng `trl-lib/Capybara` và `trl-lib/ultrafeedback_binarized` làm dữ liệu ví dụ SFT/DPO [W15] [đã mở trang gốc].) [Cần bổ sung tài liệu]
7. Ngày hiệu lực Luật AI chỉ lấy từ đoạn trích/báo chí; trang gốc W14 trả 403; cần đối chiếu công báo [W14] [cần xác minh — chưa mở trang gốc].
8. Mâu thuẫn: bản OWASP "2025" (đăng 11/2024) và "2026" cùng tồn tại; dùng bản 2026 nhưng ghi chú [W12] [đã mở trang gốc]. Mâu thuẫn khác: W16 từng ở `ai.google.dev`, nay chuyển sang `gemma.ai`; W09 chuyển sang `aistudio.google.com`; registry vẫn giữ URL cũ (không đổi ở hạng mục này).

## Quyết định của giảng viên

Các quyết định có thẩm quyền ngày 2026-12-15 (thay thế "Khoảng trống 9" trước đây):
1. Bỏ qua NotebookLM: miễn nguồn N..; không đặt `blocked`, không tạo mã N. Nội dung cần thì trích [S01, ...] hoặc gắn [Cần bổ sung tài liệu: ...].
2. Bỏ qua Perplexity: chấp nhận WebSearch/WebFetch làm nguồn W (có URL, ngày truy cập, giữ nhãn kiểm chứng).
3. Không quy định mức tiên quyết Python/ML; đề cương xuất phát từ S01 (tuần đầu phải tự đủ nền tảng).
4. Fine-tuning (LoRA/QLoRA): chỉ demo, không yêu cầu sinh viên huấn luyện thật trên GPU.
5. Đưa MCP và DPO vào nội dung.
6. A3 là đồ án (không phải thi).
7. `institution` và `author` trong `course.json`: để trống, giảng viên tự điền sau.
8. (Bổ sung 2026-12-15, thay thế điều 3 về tuần đầu) Python cơ bản do sinh viên tự học trước khi vào môn; trên lớp tuần 1–3 chỉ giới thiệu các thư viện làm việc với AI (NumPy, Pandas, ... theo S01), không dạy cú pháp Python cơ bản. Đề cương phải nêu rõ yêu cầu tự học này (kèm tài liệu/bài kiểm tra đầu vào gợi ý) và dồn thời lượng tuần 1–3 cho thư viện AI.
9. Giảng viên sẽ duyệt đề cương (SYL-01) và yêu cầu chạy tiếp toàn bộ các hạng mục còn lại.

## Đề xuất

Thứ tự chủ đề 15 tuần (đề xuất để SYL-01 cân nhắc, nhất quán với các quyết định của giảng viên; suy luận của maker từ S01 và W; tuần 1–5 khá nặng, SYL-01 cần kiểm tra khả thi 30 giờ LT + 30 giờ TH):
- Tuần 1–3: (không giả định tiên quyết Python/ML) Bức tranh AI, Python/NumPy/Pandas, pipeline dữ liệu, ML có giám sát và không giám sát, đánh giá mô hình (Chương 1 của S01, nén lại) [S01].
- Tuần 4–5: Mạng nơ-ron, PyTorch cơ bản, CNN; Transformer, tokenization, embedding [S01].
- Tuần 6: Prompt Engineering, prompt chaining, đầu ra JSON có cấu trúc [S01].
- Tuần 7: `generate()`, decoding, temperature, top-k, top-p; ôn tập [S01].
- Tuần 8: A2 giữa kỳ (theo `course.json`).
- Tuần 9–10: LoRA/QLoRA và DPO ở mức demo (giảng viên chạy hoặc notebook chạy sẵn, không bắt buộc GPU); LLM cục bộ (GGUF, LM Studio) [S01][W15] [đã mở trang gốc][W16] [đã mở trang gốc].
- Tuần 11–12: RAG với LangChain v1 và Gemini `google-genai`; đánh giá RAG [S01][W07] [đã mở trang gốc][W09] [đã mở trang gốc].
- Tuần 13: Agent, Function Calling, MCP (bắt buộc), Handoff [S01][W10] [đã mở trang gốc].
- Tuần 14: Guardrails và bảo mật theo OWASP; FastAPI, Docker, Evals [S01][W12] [đã mở trang gốc].
- Tuần 15: Đạo đức, Luật AI Việt Nam, trình bày đồ án [S01][W14] [cần xác minh — chưa mở trang gốc].

CLO gợi ý (động từ Bloom, mức 1–6; SYL-01 sẽ chuẩn hoá):
- CLO1 (Bloom 2): Giải thích quy trình ML end-to-end và các chỉ số đánh giá, nhận diện overfitting.
- CLO2 (Bloom 3): Triển khai mô hình ML/DL cơ bản bằng Python (scikit-learn, PyTorch).
- CLO3 (Bloom 3): Áp dụng kỹ thuật prompting và tham số decoding để điều khiển đầu ra LLM.
- CLO4 (Bloom 4): Phân tích đánh đổi giữa API thương mại, mô hình cục bộ và fine-tuning (LoRA/QLoRA).
- CLO5 (Bloom 5): Đánh giá chất lượng hệ thống RAG/Agent bằng bộ Evals và đề xuất cải tiến.
- CLO6 (Bloom 6): Thiết kế và triển khai trợ lý AI có Guardrails, đóng gói bằng FastAPI/Docker, tuân thủ đạo đức và quy định.

Ý tưởng bài đánh giá:
- A1 (20%): quiz cải biên từ trắc nghiệm của S01 (xáo vị trí đáp án), lab hằng tuần có test tự động, chuyên cần [S01].
- A2 (30%, tuần 8): bài thực hành giữa kỳ gồm pipeline ML với cross-validation trên số liệu mới cộng một chuỗi prompt trích xuất JSON; cải biên từ bài thực hành và tự luận Chương 1–2 của S01 (số liệu overfitting khác 99%/62%) [S01]. A2 chỉ phủ CLO1–3 (CLO4–6 dạy sau tuần 8, đo ở A3).
- A3 (50%): đồ án trợ lý AI doanh nghiệp (RAG + Agent + Guardrails + FastAPI/Docker + bộ Evals ít nhất 20 câu) dựa trên đồ án Chương 4 của S01, bổ sung báo cáo đánh giá và đối chiếu OWASP; phủ CLO4–6 (và CLO1–3 ở mức tích hợp) [S01][W03] [đã mở trang gốc][W12] [đã mở trang gốc]. A3 là đồ án theo quyết định của giảng viên (bỏ phương án thi).

Ý tưởng lab: (1) Fashion-MNIST/CIFAR-10 với CNN nhỏ [S01]; (2) so sánh ba chiến lược decoding [S01]; (3) demo LoRA/QLoRA và DPO 100–200 mẫu bằng notebook chạy sẵn (sinh viên đọc, chạy lại tuỳ chọn, không đánh giá bằng huấn luyện thật) [S01][W17] [cần xác minh — chưa mở trang gốc]; (4) RAG có trích dẫn, so sánh chunk size/overlap [S01]; (5) tấn công và phòng thủ prompt injection trên agent mẫu [W13] [cần xác minh — chưa mở trang gốc]; (6) dựng một MCP server nhỏ gọi từ agent [W10] [đã mở trang gốc].
