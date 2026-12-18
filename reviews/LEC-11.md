# Phản biện LEC-11 — lần 2
VERDICT: PASS
Điểm: chính xác 4/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 5/5

Phạm vi kiểm tra lượt 2: `diff /tmp/tuan-11.bak curriculum/01-lectures/tuan-11.md` (9 chỗ sửa: dòng 7, 46, 99, 150, 241, 274, 702, 725–726, 730/732); `sources/registry.json` các mục W07, W101, W118, W119 (đọc trực tiếp); `curriculum/01-lectures/tuan-09.md` (mục 3.1, dòng 36–49); metadata gói đã cài; trang nguồn mở lại bằng WebFetch ngày 2026-12-18.

`python scripts/verify.py LEC-11`: PASS, 0 lỗi, 1 cảnh báo (vẫn 2 đánh dấu `[Cần bổ sung…]` hợp lệ như lượt 1). Không có ✗.

## Kiểm tra từng ý của lượt 1
**B1 (yêu cầu Python, dòng 241 và 730) — đã xử lý.**
- Câu mới: "LangChain v1 bỏ hỗ trợ Python 3.9, mọi gói cần Python ≥3.10 [W07]; riêng các bản dùng trong bài, `langchain` 1.7.0 và `langchain-core` 1.9.5, khai báo `Requires-Python` là `>=3.11.0` (<4.0.0) trên PyPI [W118][W119]".
- [W118] https://pypi.org/project/langchain/ (WebFetch 2026-12-18, lưu đệm 2026-12-18): "langchain 1.7.0", "Released: Dec 15, 2026", Meta "Python <4.0.0, >=3.11.0". Khớp.
- [W119] https://pypi.org/project/langchain-core/ (WebFetch 2026-12-18, lưu đệm 2026-12-16): "langchain-core 1.9.5", "Released: Dec 14, 2026", "<4.0.0, >=3.11.0". Khớp.
- Metadata gói trên máy: `langchain` 1.7.0 và `langchain-core` 1.9.5 `Requires-Python <4.0.0,>=3.11.0` (cùng `langchain-text-splitters` 1.2.0; `langgraph` 1.3.4 `>=3.11`). Khớp. Registry W118/W119 ghi đúng số phiên bản, ngày phát hành, ngày truy cập; mục 8 (dòng 725–726) có đủ URL và ngày.
- **Đính chính lượt 1:** lần mở W07 hôm nay (WebFetch 2026-12-18, không kèm dấu lưu đệm, khác bản lưu đệm 2026-10-26 dùng ở lượt 1) trả về mục "Raised minimum Python version": "`langchain` 1.0 and `langchain-core` 1.0 require Python 3.10 or later." và "The minimum rises to Python 3.11 in `langchain` 1.5 and `langchain-core` 1.8."; câu "All LangChain packages" không còn trên trang. Nghĩa là câu gốc "từ 1.5/1.8 cần Python ≥3.11 [W07]" có nguồn trên bản trang hiện hành; nhận định B1 của lượt 1 dựa trên bản lưu đệm cũ. Bản sửa của maker vẫn đúng và có bằng chứng mạnh hơn (PyPI + metadata), nên không yêu cầu hoàn lại; chỉ còn một chỗ diễn đạt chưa sát trang W07 hiện hành (xem N1).

**B2 (câu trích W101, dòng 99) — đã xử lý.**
- Câu trích "should no longer be used…" đã bỏ. Diễn đạt mới: `PyPDFLoader` thuộc nhóm loader cộng đồng của `langchain-community`, "user-contributed and unverified"; ở mục PDF, hướng dẫn đối tác (Unstructured, Upstage Document Parse Loader, Docling) liệt kê trước [W101].
- Đối chiếu W101 (WebFetch 2026-12-18, lưu đệm 2026-10-27): "Community document loaders are user-contributed and unverified."; dòng bảng "`PyPDFLoader` | Load PDF files with `pypdf` (`langchain-community`) | Community"; "Hosted partner guides are listed first", ba mục đầu của PDF là Unstructured, Upstage Document Parse Loader, Docling; cụm "should no longer be used" không có trên trang. Khớp.
- Lời khuyên ưu tiên gói đối tác hoặc tự viết hàm nạp được tách rõ là khuyến nghị của giảng viên, không gán cho trang. Đúng cách.
- Ghi chú W101 trong registry đã sạch: chỉ còn các ý có trên trang và một câu ghi nhận bản ghi chú trước sai. Đạt.

**N1 lượt 1 (tệp `kho/`) — đã xử lý một phần, chấp nhận.** Dòng 274 cam kết LAB-11 cấp đủ `kho/cong-tac-phi.md`, `kho/bao-mat.md`. LAB-11 hiện `todo` (chưa có `curriculum/02-labs/lab-11/`), nên đây là ràng buộc chuyển sang LAB-11 (xem N3).

**N2 lượt 1 (Tuần 9 mục 3.1, dòng 46) — đã xử lý.** Tuần 9 mục 3.1 (dòng 36) có bảng so sánh với dòng RAG (dòng 44) và ý LIMA (dòng 49). Đúng.

**N3 lượt 1 (W104 "first", dòng 150) — đã xử lý.** "mô hình embedding đa phương thức đầu tiên của Gemini API" khớp câu "the first multimodal embedding model in the Gemini API" đã đối chiếu ở lượt 1.

**N4 lượt 1 (đáp án câu 7(c), dòng 702) — đã xử lý.** Chạy lại trong thư mục riêng (`python -I`, `langgraph-prebuilt` 1.1.3, mô hình giả lập `GenericFakeChatModel`): `from langgraph.prebuilt import create_react_agent` import được; `create_react_agent(m, tools=[], prompt="...")` tạo agent và `invoke` chạy; cảnh báo đúng nguyên văn `LangGraphDeprecatedSinceV10 | create_react_agent has been moved to `langchain.agents`. Please update your import to `from langchain.agents import create_agent`. Deprecated in LangGraph V1.0 to be removed in V2.0.` Câu trong bài (có "...") khớp. Inline code dùng hai dấu backtick bao backtick đơn là hợp lệ Markdown. Đã bỏ chú thích "chưa chạy thử".

**N5 lượt 1 (khối lượng buổi lý thuyết, dòng 732) — đã xử lý.** Thêm phương án chuyển đoạn "Ở quy mô lớn" (MIPS, DPR) sang tự đọc.

Không phát hiện lỗi mới do các chỗ sửa gây ra: danh sách `sources` ở frontmatter có W118, W119 và cả hai đã có trong registry (verify "Mọi mã trích dẫn có trong registry" ✓); mục 8 thêm đúng hai nguồn; không còn mốc "1.5/1.8" nào thiếu nguồn trong bài.

## Vấn đề bắt buộc sửa (blocking)
Không còn.

## Góp ý nên sửa (non-blocking)
1. [Mục 3.8 điểm 5, dòng 241] "LangChain v1 bỏ hỗ trợ Python 3.9, mọi gói cần Python ≥3.10 [W07]" — bản W07 hiện hành chỉ ghi "`langchain` 1.0 and `langchain-core` 1.0 require Python 3.10 or later", thêm "The minimum rises to Python 3.11 in `langchain` 1.5 and `langchain-core` 1.8" và "Python 3.9 reached end of life in October 2025"; không có "mọi gói". Đề xuất: "`langchain` 1.0/`langchain-core` 1.0 cần Python ≥3.10; từ `langchain` 1.5/`langchain-core` 1.8 nâng lên ≥3.11 [W07]; các bản dùng trong bài khai báo `>=3.11.0` [W118][W119]". Cập nhật ghi chú W07 trong registry bằng `sources.py` (ghi chú hiện chưa có ý về Python, ngày truy cập 2026-12-15).
2. [Đáp án câu 7(c), dòng 702] "nếu `langgraph` đã được kéo theo khi cài `langchain`" — điều kiện này luôn đúng: metadata `langchain` 1.7.0 khai báo phụ thuộc bắt buộc `langgraph<1.4.0,>=1.3.2`. Có thể viết thẳng "`langchain` 1.7.0 kéo theo `langgraph` (phụ thuộc bắt buộc) nên dòng import vẫn chạy…", cho sinh viên thấy vì sao máy "chỉ cài `langchain`" vẫn có `langgraph.prebuilt`.
3. [Dòng 274, ràng buộc cho LAB-11] Khi làm LAB-11, mã khởi đầu phải chứa nguyên văn `kho/cong-tac-phi.md` (353 ký tự) và `kho/bao-mat.md` (367 ký tự) sao cho Ví dụ 3–6 tái lập đúng "So tai lieu: 3 [367, 353, 479]" và 7 chunk; checker LAB-11 nên kiểm điểm này.

## Câu hỏi cho giảng viên (cần con người quyết)
1. (Giữ từ lượt 1) Lab tuần 11 dùng Gemini embedding thật (cần khoá API, gửi nội dung tài liệu ra máy chủ Google) hay embedding "đồ chơi" `NhungTuiAmTiet`? Lựa chọn quyết định ngưỡng 0,35 ở Ví dụ 4b có dùng được trong lab không.
2. (Giữ từ lượt 1) Phòng máy có Python ≥3.11 không? `langchain` 1.7.0/`langchain-core` 1.9.5 không cài được trên Python 3.10.

---

# Phản biện LEC-11 — lần 1 (lưu lại; kết luận lượt 1: REVISE)
Điểm: chính xác 3/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi kiểm tra: `curriculum/01-lectures/tuan-11.md` (763 dòng, 61.129 ký tự); `curriculum/00-syllabus/clo.json` (CLO6, tuần 10–12); `curriculum/00-syllabus/de-cuong-chi-tiet.md` (mục 5 dòng tuần 11, mục 7.3 rubric A3 T1a); `templates/lecture.md` (đủ 9 mục, đúng thứ tự); bài giảng tuần 5 (Lab 05 cosine), tuần 6 (mục 3.6, biến `MODEL`), tuần 9 (mục 3.1, 3.4), tuần 10 (mục 3.5, 3.7); `sources/registry.json` (S01, W07, W09, W42, W46, W97–W108); `sources/md/S01-giao-trinh-lap-trinh-ai.md` (dòng 313–320, 338, 394, 401, 406).

Môi trường chạy lại: Python 3.13.18, `langchain` 1.7.0, `langchain-core` 1.9.5, `langchain-text-splitters` 1.2.0, `langgraph` 1.3.4, NumPy 2.5.3 (khớp ghi chú đầu bài). Trích nguyên văn các khối `python` từ bài vào thư mục riêng (`nhung_gia.py`, `kho_rag.py`, Ví dụ 1, 2, 3, 4, 4b, 5, 6). Tệp `kho/nghi-phep.md` khớp từng ký tự với khối text trong bài; hai tệp `cong-tac-phi.md`, `bao-mat.md` **không có nguyên văn trong bài** nên dùng bản nháp của maker (độ dài 353 và 367 ký tự, khớp dòng "So tai lieu: 3 [367, 353, 479]"). Kết quả: **cả 7 khối "đã chạy" khớp từng ký tự** với phần kết quả chép trong bài. Hai lỗi import ở mục 3.8 (`langchain.chains`, `langchain.text_splitter`) tái hiện đúng `ModuleNotFoundError`. Kiểm thêm: điểm của `InMemoryVectorStore` là cosine (mã nguồn `langchain-core` 1.9.5 gọi `cosine_similarity`); với $s=400$, `nghi-phep.md` cho 2 chunk dài 351 và 125; văn bản chunk top-1 ở $s=100,o=0$, $s=100,o=30$, $s=60,o=20$ khớp đúng câu trích trong phần Phân tích Ví dụ 4.

Tính lại độc lập bằng Python:
- Ví dụ 1: số chunk 5/7/9/4, chunk cuối 200/100/200/250; 516/107 = 4,822; tổng ký tự với $(200,100)$ = 9 × 200 = 1.800. Đúng.
- Ví dụ 2: tích vô hướng 3, 1, 4, 10, 5; cosine 0,9487 / 0,3162 / 0,8 / 1 / 0,7071; Euclid 1 / 2,2361 / 1,4142 / 2,2361 / 2,2361; top-3 ba thước đo đúng như bài. Đúng.
- Ví dụ 4: 30/4 = 7,5 lần. Đúng.
- Đáp án câu 3: 15 / 12 / 23. Câu 4: 0,8165 / 1 / 0; (0,6; 0,8). Câu 6: 6.340.608 B; 1.585.152 B; 1,2288 GB; 0,3072 GB. Đúng.

`python scripts/verify.py LEC-11`: PASS, 0 lỗi, 1 cảnh báo (2 đánh dấu `[Cần bổ sung…]`: OCR PDF scan tiếng Việt; vector store lưu bền cho Docker — cả hai hợp lệ, để Tuần 14/giảng viên).

Đối chiếu trích dẫn (mở bằng WebFetch ngày 2026-12-18; công cụ trả bản lưu đệm, ghi kèm ngày):
1. [W97] (dòng 66–70, 76–84, 117–121; lưu đệm 2026-10-28): hai giới hạn "Finite context"/"Static knowledge", "fetching relevant external knowledge at query time"; mô tả 5 khối; bảng 2-Step High/Low/Fast, Agentic Low/High/Variable, Hybrid Medium/Medium/Variable; agentic RAG agent "decides" khi nào/như thế nào truy xuất. Khớp.
2. [W98] (dòng 91–96, 175, 180–186; lưu đệm 2026-10-28): `Document` có `page_content`, `metadata`, `id`; `metadata={"source": file_path, "page": i}`; 107 trang; `chunk_size=1000, chunk_overlap=200, add_start_index=True` → 516; `GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")`, `GOOGLE_API_KEY`; "providers implement different scores; the score here is a distance metric"; `search_type` similarity/mmr/similarity_score_threshold; "similar meanings are geometrically close". Khớp.
3. [W99] (dòng 110–118; lưu đệm 2026-10-28): separators mặc định `["\n\n", "\n", " ", ""]`; `chunk_size` "maximum size … determined by the length_function"; `chunk_overlap` "Target overlap"; "recommended one for generic text"; ngôn ngữ không có ranh giới từ thêm dấu câu vào separators. Khớp.
4. [W100] (dòng 129, 170): "stores embedded data and performs similarity search"; `add_documents`, `delete`, `similarity_search`; cosine/Euclid/dot product; lọc metadata "varies between implementations". Khớp.
5. [W102] (dòng 263–264): "An agent is a model calling tools in a loop until a given task is complete"; `"provider:model"` hoặc đối tượng mô hình; `system_prompt`; `agent.invoke({"messages": [...]})`. Khớp.
6. [W103] (dòng 234–238; lưu đệm 2026-10-28): `create_agent` "new standard … replacing langgraph.prebuilt.create_react_agent"; danh sách chuyển sang `langchain-classic` gồm `MultiQueryRetriever`/`langchain.retrievers`. Khớp.
7. [W104] (dòng 148–153, 72; lưu đệm 2026-11-02): `task_type` chỉ cho `gemini-embedding-001`, `RETRIEVAL_QUERY`/`RETRIEVAL_DOCUMENT`; `gemini-embedding-2` dùng `task: search result | query: {content}`; mặc định 3072, khuyến nghị 768/1536/3072; 001 phải tự chuẩn hoá khi khác 3072, embedding-2 tự chuẩn hoá; cosine "direction rather than magnitude", −1..1; hai không gian "incompatible". Khớp (một sắc thái ở N3).
8. [W105] (dòng 54–56, 196–200; ar5iv, lưu đệm 2026-12-10): bộ nhớ phi tham số là chỉ mục vector dày Wikipedia; BART-large ~400M; 21M đoạn 100 từ; MIPS, HNSW; $p_\eta(z|x) \propto \exp(\mathbf{d}(z)^\top \mathbf{q}(x))$ với BERT_d, BERT_q; mục 4.5: 82 nguyên thủ, 70%/68%, lệch "12% … 4%", câu "we can update RAG's world knowledge by simply replacing its non-parametric memory". Khớp từng số.
9. [W106] (dòng 212; lưu đệm 2026-10-28): "RAG applications are susceptible to indirect prompt injection"; "No prompt or delimiter strategy fully prevents indirect prompt injection"; "Validate agent outputs before surfacing them to users"; `chunk_size=1000, chunk_overlap=200`. Khớp.
10. [W108] (dòng 177): kiểm `GOOGLE_API_KEY` rồi `GEMINI_API_KEY`; từ 4.0.0 dùng SDK `google-genai`; `init_chat_model("google_genai:…")`. Khớp.
11. [W07] (dòng 233–241, 728; lưu đệm 2026-10-26): namespace gọn (agents, messages, tools, chat_models, embeddings); legacy chains, retrievers, indexing API, hub, community re-exports sang `langchain-classic`; import `create_agent` từ `langchain.agents`; `prompt` → `system_prompt`. Khớp. **Riêng yêu cầu Python: không khớp** (xem B1).
12. [W101] (dòng 99, 259; lưu đệm 2026-10-27): "standard interface for reading data from different sources", `load()`, `lazy_load()`. Khớp. **Câu trích nguyên văn về loader cộng đồng: không tìm thấy** (xem B2).
13. [S01] (dòng 66, 88, 108, 211, 224, 548): Module 4.1 "Giải quyết bài toán tri thức nội bộ doanh nghiệp… ảo giác… giới hạn tri thức tĩnh"; "chunk size… chunk overlap tối ưu để bảo toàn ngữ cảnh"; tự luận câu 1 Chương 4 (dòng 394); Module 4.3 "hiển thị trích dẫn nguồn minh bạch" (dòng 338); tiêu chí 1 đồ án "có trích dẫn nguồn và từ chối bịa đặt" (dòng 406). Khớp.

Tính liên tục: Tuần 6 mục 3.6 có `genai.Client()` và biến `MODEL` (dòng 138–161) — bài dùng đúng; Tuần 10 mục 3.5 (khung đánh đổi, bảo mật dữ liệu) và 3.7 (đổi backend) — tham chiếu đúng; Tuần 9 nêu RAG ở mục 3.1 và Ví dụ, không ở mục 3.4 (N2). Căn chỉnh: frontmatter CLO6 ⊆ CLO tuần 11; 4 chủ đề của `clo.json` tuần 11 và cột lab/sản phẩm của đề cương ("Lab RAG có trích dẫn, thử chunk size/overlap"; "Nộp bản đề xuất kiến trúc") đều có mặt; mức Bloom 2→3→4→6 hợp với CLO6 (Bloom 6) ở tuần đầu của khối RAG; mốc đồ án 1 gắn T1a. Thời lượng: kế hoạch lý thuyết 100 phút, thực hành 100 phút, cộng đúng.

## Vấn đề bắt buộc sửa (blocking)
1. [Mục 3.8 điểm 5, dòng 241; mục 9, dòng 728] "từ `langchain` 1.5/`langchain-core` 1.8 cần Python ≥3.11 [W07]" — nguồn W07 không nói vậy. Bản W07 mở được (WebFetch 2026-12-18, lưu đệm 2026-10-26) ghi "requires `langchain>=1.0.0`, `langchain-core>=1.0.0`, and Python 3.10+" và "All LangChain packages now require Python 3.10 or higher"; tìm toàn trang không có "3.11", "1.5", "1.8". (Tôi không mở được trang trực tiếp: `docs.langchain.com` bị proxy chặn với curl.) Sự kiện "các bản đang dùng cần Python ≥3.11" là **đúng** theo metadata gói trên máy: `Requires-Python >=3.11.0` cho `langchain` 1.7.0, `langchain-core` 1.9.5, `langchain-text-splitters` 1.2.0; `>=3.11` cho `langgraph` 1.3.4 — nhưng mốc "từ 1.5/1.8" thì chưa có nguồn. Đề xuất: bỏ mốc 1.5/1.8 nếu không có nguồn; viết lại thành "các phiên bản dùng trong bài (`langchain` 1.7.0, `langchain-core` 1.9.5…) yêu cầu Python ≥3.11 (metadata gói)" và đăng ký nguồn bằng `python scripts/sources.py add` (ví dụ trang PyPI của `langchain`, trường Requires-Python); nếu giữ [W07] thì chỉ cho ý "v1 bỏ Python 3.9, cần ≥3.10". Sửa cả dòng 728.
2. [Mục 3.3, dòng 99; bảng chuyển đổi, dòng 259] Câu trích nguyên văn "should no longer be used. Prefer one of the partner packages above for new work" gán cho [W101] — không tìm thấy trong bản W101 mở được (lưu đệm 2026-10-27; tìm "no longer", "deprecated", "Prefer", "TextLoader": 0 kết quả). Trang chỉ ghi dòng bảng "`PyPDFLoader` | Load PDF files with `pypdf` (`langchain-community`) | Community", câu "Community document loaders are user-contributed and unverified", và ở mục PDFs xếp Unstructured, Upstage Document Parse Loader, Docling lên đầu ("Hosted partner guides are listed first"). Ghi chú của W101 trong registry cũng chứa câu trích này. Đề xuất: thay câu trích bằng nội dung trang có thật (loader cộng đồng "user-contributed and unverified", gói đối tác được liệt kê trước), giữ ý khuyên dùng gói đối tác như suy luận của giảng viên; nếu maker có bản trang khác chứa câu này thì lưu đoạn trích làm bằng chứng. Sửa ghi chú W101 bằng `sources.py`, không sửa tay JSON.

## Góp ý nên sửa (non-blocking)
1. [Mục 4, dòng 301; mục 9, dòng 748] Hai tệp `kho/cong-tac-phi.md`, `kho/bao-mat.md` chỉ được tóm tắt, nên sinh viên không tái lập được số liệu Ví dụ 3–6 (7 chunk, các điểm 0,6565…), trong khi hoạt động thực hành 0–10 phút yêu cầu "xác nhận 7 chunk và điểm như bài giảng". Đưa nguyên văn hai tệp vào bài (mỗi tệp ~360 ký tự) hoặc ghi rõ LAB-11 cung cấp thư mục `kho/`.
2. [Mục 3.1, dòng 46] "xem Tuần 9, mục 3.4" — mục 3.4 Tuần 9 là QLoRA; so sánh fine-tune với RAG nằm ở mục 3.1 (bảng dòng 44, ý LIMA dòng 49). Sửa thành "mục 3.1".
3. [Mục 3.5, dòng 150] "`gemini-embedding-2` là mô hình embedding đa phương thức mới nhất" — W104 ghi "the first multimodal embedding model in the Gemini API". Nên viết "mô hình embedding đa phương thức đầu tiên của Gemini API".
4. [Câu 7, đáp án dòng 702] Câu hỏi yêu cầu "dự đoán kết quả của mỗi dòng" nhưng đáp án (c) không nêu kết quả. Chạy thử trên máy (langgraph-prebuilt 1.1.3 được kéo theo `langchain`): `from langgraph.prebuilt import create_react_agent` vẫn import được, gọi với `prompt="..."` vẫn chạy nhưng phát cảnh báo `LangGraphDeprecatedSinceV10: create_react_agent has been moved to langchain.agents … to be removed in V2.0`. Bổ sung ý này vào đáp án và bỏ chú thích "chưa chạy thử".
5. [Mục 9, buổi lý thuyết] 100 phút cho 8 mục nội dung và 5 ví dụ là dày; nên đánh dấu rõ phần nào có thể chuyển sang tự đọc nếu lớp chậm (ví dụ mục 3.6 đoạn "Ở quy mô lớn" và công thức DPR).

## Câu hỏi cho giảng viên (cần con người quyết)
1. Lớp dùng Gemini embedding thật (cần khoá API, gửi nội dung tài liệu ra máy chủ Google) hay embedding "đồ chơi" `NhungTuiAmTiet` cho lab tuần 11? Lựa chọn này quyết định ngưỡng 0,35 ở Ví dụ 4b có dùng được trong lab hay phải hiệu chỉnh lại.
2. Phòng máy có Python ≥3.11 không? Các bản `langchain` 1.7.0/`langchain-core` 1.9.5 không cài được trên Python 3.10.
3. Thư mục `kho/` mẫu (ba tệp quy định giả lập) sẽ đặt trong bài giảng hay trong mã khởi đầu của LAB-11?
