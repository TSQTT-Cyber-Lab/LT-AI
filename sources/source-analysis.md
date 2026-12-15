# Phân tích nguồn — Lập trình AI (AI401)

Phạm vi: thư mục `refs-focus` (1 tệp). Mã nguồn dùng trong tài liệu này lấy từ `sources/registry.json`. Giáo trình không đánh số trang nên vị trí trích dẫn là chương/module (ví dụ `[S01]` ở Chương 3, Module 3.2).

## Tổng quan

| Mã | Loại | Nội dung chính | Độ tin cậy | Năm |
|---|---|---|---|---|
| S01 | Giáo trình (docx, 30.740 ký tự) | "Giáo trình: Làm chủ AI từ cơ bản đến nâng cao", gồm 4 chương theo lộ trình 4 giai đoạn: nền tảng KHDL và ML; Deep Learning, Transformer, LLM và Prompt Engineering; sinh văn bản, fine-tuning LoRA/QLoRA và LLM cục bộ; RAG, Agent, LLMOps và quản trị AI. Mỗi chương có lý thuyết theo module, câu hỏi trắc nghiệm có đáp án, câu hỏi tự luận, bài thực hành và rubric thang 10 [S01]. | Trung bình đến khá. Đây là giáo trình tóm lược cấu trúc nội bộ, không có tác giả, nhà xuất bản hay tài liệu tham khảo kèm theo, nên cần đối chiếu thêm các nguồn khác. | Không ghi (nhắc đến DeepSeek R1, Qwen, Llama và Gemini nên nhiều khả năng soạn 2025–2026) |

Ghi chú về thư mục `sources/_ngoai-pham-vi/`: đây là kho tài liệu cũ nằm ngoài `refs_dir`. Các tệp trong đó không có trong registry và không được dùng làm nguồn trích dẫn của hạng mục này. Muốn dùng lại thì phải đưa vào `refs-focus` rồi ingest để được cấp mã.

## Đề cương sơ bộ

Không có tệp nhóm `syllabus` trong `refs-focus`. Khung định hướng được suy ra từ bảng tổng quan 4 chương của S01 và từ `course.json`.

- Mục tiêu: người học hiểu bản chất thuật toán ML, giải mã cách LLM vận hành, kiểm soát và tinh chỉnh LLM, rồi xây dựng, đóng gói và vận hành hệ thống trợ lý AI doanh nghiệp an toàn [S01].
- Chủ đề theo 4 chương [S01]:
  1. Nền tảng KHDL và ML: toán, Python, tiền xử lý, EDA, Feature Engineering, thuật toán ML, đánh giá mô hình.
  2. Deep Learning và GenAI: mạng nơ-ron, CNN, RNN, GAN, Diffusion, Transformer, tokenization, embedding, Prompt Engineering, NotebookLM.
  3. Lập trình và tinh chỉnh LLM: `generate()`, decoding, temperature, top-k, top-p, LoRA/QLoRA, LM Studio, GGUF.
  4. Ứng dụng: RAG với LangChain, Gemini đa phương thức, AI Agent và LAM, Guardrails, Handoff, FastAPI, Docker, Evals, đạo đức và quản trị AI.
- Số tín chỉ, thời lượng, đánh giá lấy từ `course.json`, không phải từ S01. Học phần có 3 tín chỉ, 15 tuần, 30 giờ lý thuyết và 30 giờ thực hành. Đánh giá gồm A1 quá trình 20%, A2 giữa kỳ 30% (tuần 8), A3 cuối kỳ 50%. S01 không nêu số tín chỉ hay hình thức đánh giá của học phần, chỉ có rubric thang 10 cho từng bài thực hành.
- Lưu ý để SYL-01 quyết định: S01 gồm 4 giai đoạn và nhiều nội dung nâng cao (fine-tuning, LLMOps), trong khi học phần chỉ có 15 tuần. Cần cân đối mức độ sâu cho từng chương.

## Độ phủ

Chủ đề lấy theo khung 4 chương của S01. Độ phủ chỉ tính theo nội dung S01 mô tả. Nhiều module chỉ ở dạng mô tả khái niệm, chưa có ví dụ chi tiết, công thức hay mã nguồn.

| Chủ đề | Nguồn hỗ trợ | Mức |
|---|---|---|
| Bức tranh AI, ML, DL, Big Data, IoT | S01 (Module 1.1) | ~ sơ sài |
| Toán cho AI (đại số tuyến tính, xác suất, giải tích) | S01 (Module 1.2) | ~ sơ sài (không có công thức hay ví dụ) |
| Python, NumPy, Pandas, Matplotlib/Seaborn | S01 (Module 1.2) | ~ sơ sài (chỉ liệt kê, không có mã) |
| Data pipeline: làm sạch, EDA, Feature Engineering | S01 (Module 1.2) | ~ sơ sài |
| Thuật toán ML có giám sát và không giám sát | S01 (Module 1.3) | ~ sơ sài |
| Đánh giá mô hình: overfitting, regularization, cross-validation, chỉ số | S01 (Module 1.3) | ~ sơ sài |
| Mạng nơ-ron, CNN, RNN/LSTM, GAN, Diffusion, PyTorch/TensorFlow | S01 (Module 2.1) | ~ sơ sài |
| Transformer, self-attention, tokenization, embedding, pre-training/fine-tuning | S01 (Module 2.2) | ~ sơ sài (không có công thức attention) |
| Prompt Engineering: few-shot, CoT, ToT, ReAct, prompt chaining | S01 (Module 2.3) | ~ sơ sài |
| NotebookLM và nghiên cứu có căn cứ | S01 (Module 2.3) | ~ sơ sài |
| Hugging Face `generate()`, decoding, temperature, top-k, top-p | S01 (Module 3.1) | ~ sơ sài (không có mã, không có công thức softmax có nhiệt độ) |
| Fine-tuning LoRA/QLoRA, dữ liệu instruction | S01 (Module 3.2) | ~ sơ sài |
| LLM cục bộ: LM Studio, GGUF, đo VRAM và tokens/s | S01 (Module 3.2) | ~ sơ sài |
| RAG với LangChain, vector store, chat memory | S01 (Module 4.1) | ~ sơ sài |
| Gemini API đa phương thức | S01 (Module 4.1) | ~ sơ sài (một dòng) |
| AI Agent, Function Calling, Orchestration, Handoff, Guardrails | S01 (Module 4.2) | ~ sơ sài |
| LLMOps: FastAPI, Docker, Evals, monitoring | S01 (Module 4.3) | ~ sơ sài |
| Đạo đức, quản trị AI, tổ chức AI-Native | S01 (Module 4.4) | ~ sơ sài |
| Tham chiếu mã nguồn, phiên bản thư viện, hướng dẫn cài đặt | không có | ✗ |
| Model Context Protocol (MCP) | không có trong S01 | ✗ |

Chưa có chủ đề nào đạt mức ✓ (đủ) vì chỉ có một nguồn, ở dạng đề cương mở rộng.

## Bài tập & đề cũ tái sử dụng được

Tất cả nằm trong S01, nhóm `reference`. Registry không có nguồn nhóm `exercise` hay `exam`.

| Nguồn | Nội dung | Chủ đề | Ghi chú tái sử dụng |
|---|---|---|---|
| S01, Chương 1, trắc nghiệm | 4 câu có đáp án (1-B, 2-B, 3-D, 4-B) | Khái niệm ML, giải tích cho Gradient Descent, học không giám sát, Pandas | Dùng cho quiz A1 sau khi cải biên |
| S01, Chương 1, tự luận | 2 câu: hệ sinh thái AI-ML-DL-BigData-IoT; chẩn đoán overfitting 99% train / 62% test | Nền tảng ML, đánh giá mô hình | Cải biên số liệu cho A2 |
| S01, Chương 1, thực hành | Quy trình ML end-to-end (làm sạch, EDA, 2 đặc trưng, so sánh 2 thuật toán bằng cross-validation); rubric 3.0 / 2.0 / 3.0 / 2.0 | Chương 1 | Cơ sở cho lab nền tảng ML |
| S01, Chương 2, trắc nghiệm | 4 câu (1-B, 2-B, 3-B, 4-B) | Transformer, tokenization, CoT, NotebookLM | Quiz A1 |
| S01, Chương 2, tự luận | 2 câu: CNN, Transformer, Diffusion; JSON kết hợp CoT | Deep Learning, Prompt Engineering | Cải biên cho A2 |
| S01, Chương 2, thực hành | CNN trên CIFAR-10 hoặc Fashion-MNIST; chuỗi 3 prompt trích xuất JSON; rubric 4.0 / 3.5 / 2.5 | Chương 2 | Lab CNN và lab prompt chaining |
| S01, Chương 3, trắc nghiệm | 4 câu (1-B, 2-B, 3-B, 4-C) | Decoding, temperature, QLoRA, Local LLM | Quiz A1 |
| S01, Chương 3, tự luận | 2 câu: so sánh decoding; đánh đổi API thương mại và fine-tune nội bộ | Chương 3 | Cải biên cho A2 hoặc A3 |
| S01, Chương 3, thực hành | `generate()` với 3 chiến lược; LoRA/QLoRA 100–200 mẫu; LM Studio; rubric 3.5 / 4.0 / 2.5 | Chương 3 | Lab decoding và lab LoRA |
| S01, Chương 4, trắc nghiệm | 4 câu (1-B, 2-B, 3-B, 4-B) | RAG, Guardrails, AI Engineer, AI-Native | Quiz A1 |
| S01, Chương 4, tự luận | 2 câu: luồng RAG có trích dẫn, chunk size/overlap; lộ trình 4 bước chuyển đổi sang Agent | Chương 4 | Cải biên cho A3 |
| S01, Chương 4, đồ án | Trợ lý AI doanh nghiệp (RAG + Agent + Guardrails + FastAPI/Docker + Evals 20 câu); rubric 3.0 / 2.5 / 2.5 / 2.0 | Chương 4 | Cơ sở cho A3 dạng đồ án |

Điểm cần lưu ý khi cải biên:
- Đáp án trắc nghiệm của S01 đều dồn vào B ở Chương 2 và Chương 4 (và 3/4 ở Chương 1, Chương 3). Khi dùng lại cần xáo trộn vị trí đáp án.
- Rubric của Chương 4 có tổng 10 điểm (3.0 + 2.5 + 2.5 + 2.0). Các chương còn lại cũng cộng đủ 10.
- Không sao chép nguyên đề vào A2/A3, theo CLAUDE.md.

## Khoảng trống

1. Chỉ có 1 nguồn. Không có sách tham khảo gốc, slide, mã mẫu, đề cương học phần hay đề thi cũ trong `refs-focus`.
2. Mọi chủ đề ở mức sơ sài, thiếu: công thức (softmax có temperature, attention, hàm mất mát, Gradient Descent), ví dụ giải chi tiết, mã Python chạy được, số liệu minh họa. Các bài giảng LEC-XX sẽ phải bổ sung bằng NotebookLM (N..) và Perplexity (W..).
3. Thiếu hướng dẫn kỹ thuật cụ thể cho thực hành: phiên bản `transformers`, `peft`, `bitsandbytes`, `langchain`, `fastapi`; cấu hình GPU hay Colab; cách gọi Gemini API.
4. Độ tươi của nguồn: S01 không ghi năm. Lĩnh vực LLM thay đổi nhanh, nên cần kiểm chứng bằng Perplexity các mục có thể lỗi thời: tên và phiên bản mô hình (GPT, Gemini, Claude, DeepSeek R1, Qwen, Llama), API của LangChain, benchmark (MMLU, HumanEval), công cụ LM Studio.
5. Thiếu chủ đề so với xu hướng hiện nay: Model Context Protocol, đánh giá LLM nâng cao, bảo mật prompt injection chi tiết, khung pháp lý cụ thể của Việt Nam về AI.
6. Không có tiền đề lập trình: S01 liệt kê Python cơ bản trong Module 1.2 ở một đoạn, trong khi học phần 3 tín chỉ cần quyết định mức tiên quyết (giả định sinh viên đã học Python hay không).
7. Sức chứa: 4 giai đoạn với fine-tuning và LLMOps rất nhiều so với 15 tuần; SYL-01 cần chọn trọng tâm.
8. Mâu thuẫn giữa nguồn: không phát hiện, vì chỉ có một nguồn.

## Hướng dẫn nạp NotebookLM

`course.json → notebooklm.notebook_url` đã có URL (`https://notebook.google.com/notebook/f07a3608-9011-463c-acfb-8dd2a0897f32`). Giảng viên cần kiểm tra notebook này đã chứa các nguồn sau.

Tệp cần nạp:
1. `refs-focus/Giao_Trinh_Lap_trinh_AI.docx` (S01), hoặc bản Markdown `sources/md/S01-giao-trinh-lap-trinh-ai.md`.

Link, video, audio: không có.

Nên nạp thêm để tăng độ phủ (giảng viên quyết định, đặt vào `refs-focus` rồi chạy lại ingest để được cấp mã):
- Một sách giáo trình ML/Deep Learning chuẩn (ví dụ sách trong kho `_ngoai-pham-vi` nếu giảng viên xác nhận dùng được).
- Tài liệu chính thức của Hugging Face Transformers (decoding, `generate()`), PEFT/LoRA, LangChain, FastAPI và Gemini API.
- Đề cương học phần mẫu của khoa hoặc của các trường khác để đối sánh.

Lưu ý: không hỏi NotebookLM về thông tin ngoài tài liệu đã nạp; thông tin cập nhật dùng Perplexity (mã W).
