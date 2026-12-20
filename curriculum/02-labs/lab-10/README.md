# Bài thực hành tuần 10 — LLM cục bộ, đánh đổi API – cục bộ – fine-tune và dịch vụ FastAPI

Mã bài: LAB-10 · Học phần AI401 · Buổi thực hành tuần 10 (bài giảng: `curriculum/01-lectures/tuan-10.md`, LEC-10)
Cải biên từ: [S01, Chương 3, Bài thực hành Chương 3, tiêu chí 3 "Đánh giá Local LLM"] (vận hành mô hình trên LM Studio, ghi thông số phần cứng, VRAM/RAM và tokens/s) cho câu 2 báo cáo và phần chạy thật; [S01, Chương 3, Câu hỏi ôn tập, tự luận 2] (đánh đổi API thương mại và fine-tune nội bộ) cho câu 4 báo cáo; [S01, Chương 4, Module 4.3] (RESTful API bằng FastAPI) cho nhiệm vụ 3–4. Phần mã cải biên từ Ví dụ 1–6 và câu ôn tập 2–4, 6 của bài giảng tuần 10. Registry không có nguồn nhóm `exercise`/`exam`.

**Máy chấm không có GPU, không có LM Studio/Ollama, không có mạng, không có khoá API, không có Docker.** Mọi phần chấm tự động là hàm Python thuần và một ứng dụng FastAPI kiểm bằng `TestClient`; lời gọi HTTP tới "LM Studio" trong test đi qua `httpx.MockTransport`, cách HTTPX gợi ý để thay tầng truyền tải khi kiểm thử [W160]. Chạy với LM Studio thật là phần tuỳ chọn, **chưa chạy trên máy chấm và chưa chạy trong phiên biên soạn**.

## 1. Mục tiêu
- Tính kích thước tệp GGUF từ số tham số và bit/trọng số, suy ngược bit/trọng số hiệu dụng từ tệp thật, tính KV cache từ `config.json` và chọn kiểu lượng tử hoá vừa một ngân sách bộ nhớ [W75][W76][W79][W80][W96] — *CLO4 · Bloom 3*
- Tính tốc độ sinh, TTFT, thông lượng đầu–cuối và trung vị nhiều lần đo theo đúng định nghĩa của học phần; đọc khối `usage`/`stats` của LM Studio [S01, Chương 3, Bài thực hành Chương 3][W87] — *CLO4 · Bloom 3*
- Phân tích đánh đổi chi phí – bảo mật – độ trễ – chất lượng giữa API thương mại, LLM cục bộ và fine-tune: chi phí theo token, điểm hoà vốn, ràng buộc cứng trước rồi điểm có trọng số, kiểm tra độ nhạy [S01, Chương 3, Câu hỏi ôn tập][W95][W84] — *CLO4 · Bloom 4* (báo cáo câu 3–4)
- Xây lớp gọi LLM qua endpoint tương thích OpenAI `/v1/chat/completions` của LM Studio (tạo payload, đọc phản hồi, đổi lỗi mạng thành một ngoại lệ thống nhất) và kiểm thử bằng transport giả [W83][W87][W160] — *CLO6 · Bloom 3*
- Xây dịch vụ FastAPI có `/health` và `/chat`, thân yêu cầu Pydantic có ràng buộc, mô hình phản hồi lọc dữ liệu, mã 422/503, kiểm thử bằng `TestClient` với LLM giả [W88][W89][W90][W91][W92][W93][W94] — *CLO6 · Bloom 3*

CLO4 (Phân tích, Bloom 4) và CLO6 (Sáng tạo, Bloom 6) theo `clo.json`, tuần 10 gắn `["CLO4", "CLO6"]`. Lab chỉ đánh giá CLO6 ở mức Bloom 3 (dựng dịch vụ theo đặc tả); mức thiết kế (Bloom 6) của CLO6 được đánh giá ở đồ án A3 (đề cương mục 7.3, tiêu chí T4). Mức Bloom 4 của CLO4 nằm ở câu 3–4 của báo cáo, không ở test tự động.

## 2. Yêu cầu chuẩn bị
- Kiến thức: Tuần 10, mục 3.2–3.7, Ví dụ 1–6; Pydantic `BaseModel`, `Field`, mã lỗi `missing`, `string_too_short` (Tuần 6) [W52].
- Môi trường **phần chấm tự động**: Python 3 có `fastapi`, `pydantic` 2, `httpx`, `pytest`. Chỉ cần CPU, không cần mạng. Lời giải đã chạy với Python 3.13.18, FastAPI 0.168.3, Pydantic 2.13.5, httpx 0.29.0, pytest 9.1.1. `TestClient` cần `httpx` [W92]. Lệnh `fastapi dev` để chạy máy chủ thật [W88] không cần cho phần chấm; trên máy biên soạn, lệnh `fastapi` báo cần cài `pip install "fastapi[standard]"` (thông báo của chính lệnh), nên phần chạy máy chủ thật chưa được kiểm.
- Môi trường **phần tuỳ chọn chạy thật**: LM Studio trên máy đạt yêu cầu hệ thống (Windows x64 cần CPU hỗ trợ AVX2, khuyến nghị ≥16 GB RAM; macOS cần Apple Silicon) [W85], tải trước tệp `qwen2.5-0.5b-instruct-q4_k_m.gguf` (491 MB [W82]). Sau khi có tệp, LM Studio chạy được ngoại tuyến [W84]. [Cần bổ sung tài liệu: cấu hình phòng máy và phiên bản LM Studio cài được cho lớp; nếu phòng máy không cài được, giảng viên xác nhận dùng bộ số liệu giả lập `du_lieu/so_do_gia_lap.json` hay bộ số đo do giảng viên đo trước (bài giảng tuần 10, mục 3.4 và mục 9).]
- Dữ liệu trong `du_lieu/`:
  - `config_qwen2.5-7b-instruct.json`, `config_qwen2.5-0.5b-instruct.json`: các trường kiến trúc chép từ `config.json` của hai mô hình [W80][W72].
  - `so_do_gia_lap.json`: **số liệu giả lập** 2 cấu hình × 6 lần đo, tên trường theo REST API v0 của LM Studio [W87]; chỉ để luyện tính ở câu 2 khi không có máy chạy LM Studio, không phải số đo thật.

```text
lab-10/
├── README.md
├── du_lieu/                     # 2 config.json rút gọn + số liệu đo giả lập
├── starter/                     # phát cho sinh viên
│   ├── lab10.py                 # nhiệm vụ 1–3, 5: khung có TODO (bạn sửa file này)
│   ├── dich_vu.py               # nhiệm vụ 4, 5: ứng dụng FastAPI có TODO
│   ├── chay_lmstudio.py         # tuỳ chọn, chạy với LM Studio thật, không chấm
│   └── bao-cao.md               # mẫu báo cáo
├── solution/                    # lời giải và đáp án báo cáo của giảng viên, KHÔNG phát
└── tests/                       # pytest, chạy ngoại tuyến
```

## 3. Đề bài
Bạn hoàn thiện `starter/lab10.py` và `starter/dich_vu.py`, viết thêm tệp kiểm thử của riêng bạn `test_cua_toi.py`, rồi làm báo cáo. Giữ nguyên tên hàm, tên lớp, chữ ký, hằng số, `LMStudioClient.__init__` và đường dẫn endpoint. Không sửa `tests/`.

| Phần | Nội dung | Test | Tính điểm |
|---|---|---|---|
| Bắt buộc | Nhiệm vụ 1–4 (`tests/test_lab10.py`) | 37 | Tiêu chí A (6,0) và B (2,0) |
| Tuỳ chọn | Nhiệm vụ 5 (`tests/test_optional_lab10.py`) | 8 | Không |
| Bắt buộc, không chấm tự động | `test_cua_toi.py` (≥ 3 test) | — | Tiêu chí B |
| Bắt buộc, không chấm tự động | `bao-cao.md` câu 1–5 | — | Tiêu chí C (2,0) |
| Tuỳ chọn, không chấm | `chay_lmstudio.py` với LM Studio thật | — | Không (số đo thật dùng được cho câu 2) |

Với bản starter chưa sửa, cả 37 test bắt buộc đều FAIL (`NotImplementedError`). Quy ước chung: 1 GB = $10^9$ byte (trang tệp của Hugging Face hiển thị theo GB, bài giảng tuần 10 mục 3.2); tham số sai ném `ValueError`; không sửa dữ liệu đầu vào.

### Nhiệm vụ 1 (cơ bản) — bộ nhớ: `kich_thuoc_tep_gb`, `bit_hieu_dung`, `kv_cache_byte`, `kv_cache_tu_config`, `chon_cau_hinh` *(CLO4 · Bloom 3)* — bắt buộc, 12 test
- `kich_thuoc_tep_gb(so_tham_so, bit_moi_trong_so)`: $M_{\text{tệp}} \approx N \cdot b / 8$ byte, trả GB [W75][W76]. `bit_hieu_dung(kich_thuoc_gb, so_tham_so)`: $b_{\text{hd}} = 8M/N$ (bài giảng, mục 3.2). Tham số $\le 0$ ném `ValueError`.
- `kv_cache_byte(n_ctx, so_lop, so_head_kv, head_dim, byte_moi_gia_tri=2)`: $M_{KV} = 2 \cdot n_{ctx} \cdot L \cdot n_{kv} \cdot d_{head} \cdot b_{KV}$; hệ số 2 ứng với K và V; với GQA dùng số head K/V thay cho số head attention [W96]. Bốn tham số đầu phải là số nguyên $\ge 1$.
- `kv_cache_tu_config(config, n_ctx, byte_moi_gia_tri=2)`: đọc `num_hidden_layers`, `num_attention_heads`, `num_key_value_heads`, `hidden_size`; $d_{head}$ = `hidden_size` / số head **Q** (bài giảng, mục 3.3, Ví dụ 2) [W80]; thiếu khoá hoặc `hidden_size` không chia hết cho số head Q ném `ValueError`.
- `chon_cau_hinh(tep_gb, kv_byte, bo_nho_gb, dem_gb=0.0)`: trả tên các kiểu lượng tử hoá có tệp + KV cache + bộ đệm $\le$ `bo_nho_gb`, sắp theo kích thước tệp giảm dần. Bộ nhớ khi chạy gồm trọng số, KV cache và bộ đệm tính toán; bộ đệm không có công thức có nguồn nên là tham số do người dùng ước lượng (bài giảng, mục 3.3) [W86].

Kiểm tay: Qwen2.5-7B-Instruct, KV mỗi token 57.344 byte, ngữ cảnh 4.096 cho 234.881.024 byte (Ví dụ 2). Với 8 GB và ngữ cảnh 32.768, `Q6_K` (6,25 GB [W79]) không còn vừa vì KV cache thêm khoảng 1,88 GB.

### Nhiệm vụ 2 (vận dụng) — tốc độ và chi phí: `chi_so_toc_do`, `trung_vi_lan_do`, `chi_phi_api_usd`, `chi_phi_cuc_bo_thang`, `diem_hoa_von`, `diem_co_trong_so` *(CLO4 · Bloom 3)* — bắt buộc, 10 test
- `chi_so_toc_do(completion_tokens, time_to_first_token, generation_time, dau_cuoi_s=None)` trả `{"toc_do_sinh", "thoi_gian_xong", "thong_luong_dau_cuoi"}`: tốc độ sinh $v = n_{out}/t_{sinh}$; thời gian xong là `dau_cuoi_s` (đồng hồ phía client) nếu có, nếu không là TTFT + $t_{sinh}$; thông lượng đầu–cuối = $n_{out}$ / thời gian xong. Định nghĩa của học phần, tên trường theo LM Studio (bài giảng, mục 3.4) [W87].
- `trung_vi_lan_do(cac_lan, bo_lan_dau=True)`: mỗi phần tử là dict có `completion_tokens`, `time_to_first_token`, `generation_time`; bỏ lần khởi động, tính tốc độ **từng lần** rồi lấy trung vị; trả `{"ttft", "toc_do_sinh", "so_lan"}`. Không còn lần nào thì `ValueError` (quy trình đo, mục 3.4; Ví dụ 3).
- `chi_phi_api_usd(tok_vao, tok_ra, gia_vao, gia_ra)`: $C_{API} = (T_{vào} p_{vào} + T_{ra} p_{ra})/10^6$, giá theo 1 triệu token [W95]. `chi_phi_cuc_bo_thang(...)`: $C_{cb} = G_{máy}/n_{kh} + P \cdot h \cdot d \cdot g_{điện} + C_{vh}$. `diem_hoa_von(C, c)`: $Q^{*} = C_{cb}/c_{yc}$, với $c_{yc} \le 0$ ném `ValueError`. Ba công thức là mô hình chi phí giản lược của bài giảng (mục 3.5).
- `diem_co_trong_so(trong_so, diem, loai=())`: $S_j = \sum_i w_i s_{ij}$, $\sum_i w_i = 1$ (sai số $10^{-6}$), $s_{ij}$ nguyên 1–5; các phương án trong `loai` (bị ràng buộc cứng loại) bị bỏ **trước** khi xếp hạng; trả `[(phương_án, S)]` sắp $S$ giảm dần, đồng điểm theo tên. Thiếu trục, điểm ngoài 1–5, tên trong `loai` không có trong bảng điểm đều ném `ValueError` (mục 3.5, Ví dụ 6).

Kiểm tay: câu ôn tập 4 cho 50,0 token/s, 2,7 s, 44,44 token/s; Ví dụ 4 cho Flash-Lite 36,30 USD/tháng và điểm hoà vốn khoảng 90.008 yêu cầu/tháng; Ví dụ 6 cho C 4,10 > B 3,95 > A 3,10.

### Nhiệm vụ 3 (vận dụng) — lớp gọi LLM: `tao_payload`, `doc_phan_hoi`, `LMStudioClient.goi` *(CLO6 · Bloom 3)* — bắt buộc, 8 test
LM Studio có endpoint tương thích OpenAI `POST /v1/chat/completions`, ví dụ ở `http://localhost:1234/v1`, nên client chỉ cần đổi "base URL" [W83]; phản hồi có `choices[0].message.content`, `usage.completion_tokens` và `model` (cấu trúc theo ví dụ trong tài liệu LM Studio [W87]; bài giảng Ví dụ 5).
- `tao_payload(model, cau_hoi, max_tokens=256, temperature=0.2, he_thong=None)` trả đúng dict `{"model", "messages", "max_tokens", "temperature", "stream": False}`; `messages` là `[{"role": "user", "content": cau_hoi}]`, có thêm `{"role": "system", ...}` **đứng trước** nếu `he_thong` khác rỗng. `model` hoặc `cau_hoi` rỗng (kể cả chỉ có khoảng trắng), `max_tokens < 1`, `temperature` ngoài $[0; 2]$ ném `ValueError` (khoảng 0–2 là quy ước của dịch vụ ở Ví dụ 5).
- `doc_phan_hoi(d)` trả `{"text", "completion_tokens", "model"}`; thiếu `choices`, `choices` rỗng, `content` không phải chuỗi, thiếu `usage.completion_tokens`, thiếu `model`, hoặc `d` không phải dict thì ném `ValueError`.
- `LMStudioClient.goi(cau_hoi, max_tokens=256, temperature=0.2)`: gửi `POST {base_url}/chat/completions` với thân `tao_payload(self.model, ...)` bằng `self.http` (một `httpx.Client` truyền từ ngoài vào, nên test thay được bằng `httpx.MockTransport` [W160]). Lỗi kết nối, hết thời gian, mã 4xx/5xx (kể cả khi thân phản hồi là JSON hợp lệ), thân không phải JSON hoặc sai cấu trúc đều đổi thành `LLMKhongSanSang`. Đây là giao diện chung `goi(cau_hoi, max_tokens, temperature) -> dict` của mọi backend (bài giảng, mục 3.7).

### Nhiệm vụ 4 (vận dụng) — dịch vụ FastAPI: `YeuCauHoi`, `TraLoi`, `tao_ung_dung` *(CLO6 · Bloom 3)* — bắt buộc, 7 test
Thiết kế cải biên từ Ví dụ 5: thay biến toàn cục `GOI_LLM` bằng hàm dựng ứng dụng `tao_ung_dung(llm)`, trong đó `llm` là bất kỳ đối tượng nào có phương thức `goi(...)`. Endpoint hỏi đáp đổi tên từ `/v1/hoi` (bài giảng) thành `/chat`; lược đồ giữ nguyên.
- `YeuCauHoi`: `cau_hoi` chuỗi 1–2.000 ký tự; `max_tokens` nguyên 1–1.024, mặc định 256; `temperature` thực 0–2, mặc định 0,2 — khai báo bằng `Field` (`min_length`, `max_length`, `ge`, `le`) [W94]. FastAPI tự kiểm tra thân yêu cầu và trả 422 kèm `loc`, `type` [W89][W91]; khi đó `llm.goi` không được gọi.
- `TraLoi`: `tra_loi` (str), `mo_hinh` (str), `so_token_sinh` (int), `thoi_gian_s` (float, số giây xử lý, làm tròn 3 chữ số). Phản hồi phải đi qua mô hình này để chỉ trả đúng 4 trường, dù `llm.goi` trả thêm trường nội bộ (ví dụ khoá, prompt hệ thống) [W90].
- `GET /health` trả `{"trang_thai": "ok"}` và **không gọi** LLM (quy ước của bài: kiểm tra tiến trình còn sống không phụ thuộc máy chủ LLM).
- `POST /chat` gọi `llm.goi(cau_hoi, max_tokens, temperature)`. Khi `llm.goi` ném `LLMKhongSanSang`, `raise HTTPException(status_code=503, detail=THONG_BAO_503)` [W91] — thông điệp cố định, **không** chép thông điệp của ngoại lệ (có thể chứa địa chỉ máy chủ, tên lỗi nội bộ) ra ngoài (bài giảng, mục 3.7, "An toàn tối thiểu"). Chỉ bắt `LLMKhongSanSang`, không bắt `Exception`: ngoại lệ khác là lỗi lập trình, để FastAPI trả 500 thay vì che thành 503. Hàm xử lý khai báo bằng `def` vì lời gọi LLM đồng bộ là lời gọi chặn [W93].

### Nhiệm vụ 5 (mở rộng, tuỳ chọn) — `LLMGiaLap`, `chon_backend`, `chi_so_tu_stats`, `POST /tom-tat` — 8 test, không tính điểm
- `LLMGiaLap.goi`: như `llm_gia_lap` của Ví dụ 5 — văn bản `"[giả lập] Đã nhận câu hỏi dài {n} ký tự."`, `completion_tokens` là số từ của văn bản nhưng không vượt `max_tokens`, `model` là `"stub-0"`; câu hỏi chứa "sập" (không phân biệt hoa thường) ném `LLMKhongSanSang`.
- `chon_backend(env)`: `env["LLM_BACKEND"]` (bỏ khoảng trắng, không phân biệt hoa thường) là `gia_lap` (mặc định) hoặc `lmstudio` (đọc `LMSTUDIO_MODEL`, `LMSTUDIO_URL`); giá trị khác ném `ValueError`. Đây là cách chọn backend qua biến môi trường mà không đổi giao diện HTTP (bài giảng, câu ôn tập 10).
- `chi_so_tu_stats(phan_hoi, sai_so_tuong_doi=0.01)`: đọc `usage.completion_tokens` và khối `stats` của REST API v0 [W87], tự tính tốc độ sinh, trả `{"toc_do_sinh", "ttft", "tps_bao_cao", "khop_tps"}`; thiếu `stats` (ví dụ phản hồi của endpoint `/v1/...`) ném `ValueError`. Hai ví dụ trong tài liệu LM Studio cho một trường hợp khớp và một trường hợp không khớp công thức (bài giảng, mục 3.4).
- `POST /tom-tat` (câu ôn tập 6): `van_ban` 20–10.000 ký tự, `so_cau` 1–5 mặc định 3; trả `{"tom_tat", "so_cau"}`; prompt gửi LLM phải chứa văn bản và số câu.

### Phần tuỳ chọn — chạy với LM Studio thật (không chấm)
`starter/chay_lmstudio.py` là **mã minh hoạ, chưa chạy** (máy biên soạn và máy chấm không có LM Studio). Sau khi nạp mô hình bằng `lms load <model_key> --context-length 4096 --gpu max --identifier qwen-lab` [W86] và bật máy chủ, script (1) gửi một yêu cầu qua dịch vụ của bạn với `LMStudioClient` thật; (2) đo 6 lần qua `POST /api/v0/chat/completions`, endpoint có khối `stats` [W87], rồi in trung vị. Số đo thật dùng cho câu 2 báo cáo thay cho số liệu giả lập. Có thể chạy máy chủ thật bằng `fastapi dev dich_vu.py` và thử ở `/docs` [W88].

### Báo cáo (`bao-cao.md`, mẫu trong `starter/bao-cao.md`) — mỗi câu tối đa khoảng 10 dòng hoặc một bảng
Phần lớn số liệu của báo cáo khác số liệu trong test; chỉ hai số trùng vì đã có sẵn trong bài giảng: b hiệu dụng của tệp q4_k_m ở câu 1(a) (Ví dụ 1, Nhận xét) và KV cache ở ngữ cảnh 4.096 ở câu 1(c) (Ví dụ 2, câu c). Mọi số ở câu 1–3 phải do hàm của bạn tính.

1. *(CLO4 · Bloom 3)* `Qwen/Qwen2.5-0.5B-Instruct` có 494.032.768 tham số (Tuần 9, Ví dụ 2) [W72][W73]. (a) Lập bảng bit/trọng số hiệu dụng cho 8 tệp GGUF: q2_k 415, q3_k_m 432, q4_0 429, q4_k_m 491, q5_0 490, q5_k_m 522, q6_k 650, q8_0 676 MB [W82]; đặt cạnh bảng Llama 3.1 8B của llama.cpp [W76]. (b) Nhận xét chênh lệch và nêu giả thuyết vì sao mô hình nhỏ lệch nhiều (gợi ý: tỉ lệ tham số của bảng embedding, `vocab_size` × `hidden_size` [W72]; kiểm chứng bằng trình xem metadata GGUF trên Hub [W75]). (c) Dùng `du_lieu/config_qwen2.5-0.5b-instruct.json`, tính KV cache (16-bit) ở ngữ cảnh 4.096, 8.192, 32.768. (d) Một máy chỉ còn 1,0 GB cho mô hình, ước lượng bộ đệm 0,2 GB: dùng `chon_cau_hinh` để chọn tệp và `--context-length`; nêu đánh đổi giữa bit cao hơn và ngữ cảnh dài hơn, và vì sao vẫn phải chạy `lms load --estimate-only` trước khi nạp [W76][W86].
2. *(CLO4 · Bloom 3)* Điền phiếu đo (mẫu ở bài giảng mục 9) cho 2 cấu hình: số đo thật của bạn (ghi CPU, RAM, GPU/VRAM, hệ điều hành) **hoặc** `du_lieu/so_do_gia_lap.json` (ghi rõ "số liệu giả lập"). Tính TTFT trung vị, tốc độ sinh trung vị và thông lượng đầu–cuối trung vị (dùng `dau_cuoi_s`), bỏ lần khởi động. Chỉ ra lần đo bất thường và cho biết nếu dùng trung bình hoặc không bỏ lần khởi động thì kết quả đổi thế nào. So sánh hai cấu hình [S01, Chương 3, Bài thực hành Chương 3][W87].
3. *(CLO4 · Bloom 4)* Chatbot tư vấn tuyển sinh của một trường (giả lập), tải giả định 800 yêu cầu/ngày, 30 ngày/tháng, mỗi yêu cầu 2.000 token vào và 400 token ra. API: Gemini 3.1 Flash-Lite (0,25 / 1,50 USD mỗi 1M token vào / ra), Gemini 3.5 Flash (1,50 / 9,00), Gemini 2.5 Flash-Lite (0,10 / 0,40) [W95]. Máy cục bộ (giả định): 45 triệu VND khấu hao 36 tháng, 300 W, 12 giờ/ngày, 3.000 VND/kWh, tỉ giá 26.000 VND/USD, chưa tính vận hành. (a) Tính chi phí tháng, chi phí mỗi 1.000 yêu cầu, điểm hoà vốn (yêu cầu/tháng và /ngày). (b) Làm lại với chi phí vận hành 1.000.000 VND/tháng. (c) Với tốc độ sinh trung vị của cấu hình 1 ở câu 2, máy cần bao nhiêu giờ sinh mỗi ngày, mỗi câu trả lời ít nhất bao lâu? (d) Phân tích: khi nào cục bộ rẻ hơn; ảnh hưởng của thinking tokens (giá ra gồm cả thinking tokens [W95]) và của tải tập trung theo mùa tuyển sinh. Giá lấy từ bản lưu đệm không rõ ngày của trang giá, phải kiểm lại trước khi dùng.
4. *(CLO4 · Bloom 4)* Tình huống (giả lập): một công ty lữ hành ở Nha Trang muốn trợ lý giúp nhân viên chăm sóc khách hàng trả lời về tour; prompt chèn lịch sử đặt tour gồm họ tên, số điện thoại khách; ban giám đốc yêu cầu **dữ liệu cá nhân khách hàng không rời hệ thống nội bộ**, nhưng thông tin tour (lịch trình, giá) là công khai. Ba phương án: (A) API thương mại gói trả phí; (B) Qwen2.5-7B-Instruct Q4_K_M chạy cục bộ; (C) như (B) cộng fine-tune QLoRA cho giọng văn, thuật ngữ của công ty. (a) Bước 1: ràng buộc cứng loại phương án nào, có cách thiết kế nào giữ được (A) không (ví dụ chỉ gửi phần thông tin công khai)? (b) Đặt trọng số 4 trục có lý do; cho điểm 1–5 có căn cứ (số liệu câu 1–3, bảng giá, điều khoản dữ liệu [W95][W84], chất lượng sau lượng tử hoá [W76]); tính bằng `diem_co_trong_so` với `loai` đúng. (c) Độ nhạy: thay đổi trọng số thế nào thì thứ hạng (B)/(C) đảo? (d) Kết luận có điều kiện [S01, Chương 3, Module 3.2; Câu hỏi ôn tập]. Không cần trích điều luật cụ thể; [Cần bổ sung tài liệu: văn bản pháp lý Việt Nam về bảo vệ dữ liệu cá nhân, chờ giảng viên cung cấp như bài giảng tuần 10 mục 3.5].
5. *(CLO6 · Bloom 3)* (a) Chạy dịch vụ của bạn với `LLMGiaLap` (hoặc LLM giả tự viết) qua `TestClient`, gửi 5 yêu cầu tới `/chat`: hợp lệ, thiếu `cau_hoi`, `max_tokens` = `"100"` (chuỗi), `temperature` = 3, câu hỏi làm LLM "sập"; lập bảng thân yêu cầu · mã trạng thái · `type` lỗi [W89][W91]. (b) Giải thích vì sao `/chat` dùng `def` chứ không `async def` [W93], và vì sao bộ test chạy được không cần LM Studio hay mạng [W92][W160]. (c) Mô tả (sơ đồ hoặc mã giả) cách thêm backend API thương mại có cùng phương thức `goi(...)` để chạy một bộ câu hỏi qua ba backend mà không đổi giao diện HTTP; khoá API đặt ở đâu [S01, Chương 4, Module 4.3][W83].

## 4. Hướng dẫn thực hiện

### 4.1 Phân bổ thời gian
Buổi thực hành 100 phút. Lịch dưới đây là dự kiến, **chưa đo trên lớp**. Khác biệt so với kế hoạch buổi thực hành ở mục 9 bài giảng tuần 10: bài giảng giao endpoint `POST /v1/tom-tat` và ≥ 3 hàm kiểm thử tự viết ở phút 20–55; bài này thay bằng nhiệm vụ 3–4 (`/chat` cùng lớp client) có bộ test chấm tự động, giữ yêu cầu ≥ 3 test tự viết (`test_cua_toi.py`), và chuyển `/tom-tat` thành nhiệm vụ 5 tuỳ chọn. Nhiệm vụ 1 và phần lớn nhiệm vụ 2 làm ở nhà.

| Thời gian (phút) | Hoạt động | Mốc cần đạt |
|---|---|---|
| 0–15 | Giảng viên chạy Ví dụ 5, mở `/docs`. Sinh viên kiểm tra môi trường, chạy `LAB_TARGET=starter python -m pytest tests/test_lab10.py -q` | Thấy 37 test FAIL do `NotImplementedError` |
| 15–50 | Nhiệm vụ 3 rồi nhiệm vụ 4; viết `test_cua_toi.py` (200, 422, 503) | Các test nhiệm vụ 3–4 đạt |
| 50–75 | Nhóm có LM Studio: chạy `chay_lmstudio.py`, điền phiếu đo. Nhóm không có: `chi_so_toc_do`, `trung_vi_lan_do` trên `so_do_gia_lap.json` | Có bảng câu 2 |
| 75–95 | Câu 4: bước 1 (ràng buộc cứng) và bảng 4 trục | Có bản nháp câu 4 |
| 95–100 | Ghi số test đạt, nhận việc về nhà | — |

**Làm ở nhà** (trước hạn nộp): nhiệm vụ 1, phần còn lại của nhiệm vụ 2 cho đủ 37/37 test; câu 1, 3, 5 và hoàn thiện câu 4; nhiệm vụ 5 nếu muốn.

### 4.2 Các bước
1. **Lấy khung mã.** Sửa trực tiếp `starter/lab10.py` và `starter/dich_vu.py`; chỉ dùng thư viện chuẩn, `httpx`, `fastapi`, `pydantic`. Ba hàm `_so_duong`, `_so_khong_am`, `_nguyen_duong` cho sẵn để kiểm tra tham số.
2. **Nhiệm vụ 3 trước nhiệm vụ 4.** Viết `tao_payload`, `doc_phan_hoi`, rồi `LMStudioClient.goi`: bọc phần gửi yêu cầu, `raise_for_status()` và `.json()` trong `try`, đổi `httpx.HTTPError` và lỗi đọc JSON thành `LLMKhongSanSang`. Tự thử bằng transport giả [W160]:
   ```python
   import httpx
   from lab10 import LMStudioClient
   def handler(request):
       return httpx.Response(200, json={"model": "m", "choices": [{"message": {"content": "Chào."}}],
                                        "usage": {"completion_tokens": 2}})
   c = LMStudioClient(model="qwen-lab", http_client=httpx.Client(transport=httpx.MockTransport(handler)))
   print(c.goi("Xin chào", 16, 0.2))
   ```
3. **Nhiệm vụ 4.** Khai báo trường Pydantic thay cho `pass  # TODO`; trong `/chat`, đo thời gian bằng `time.perf_counter()`, gọi `llm.goi`, `raise` (không `return`) `HTTPException` khi gặp `LLMKhongSanSang` [W91]; trả `TraLoi(...)` [W90]. Tự thử bằng `TestClient(tao_ung_dung(llm_gia))` [W92].
4. **Nhiệm vụ 1–2.** Đối chiếu với Ví dụ 1–4, 6 và câu ôn tập 2–4 của bài giảng. Với `kv_cache_tu_config`, nhớ $d_{head}$ chia cho số head Q; với `trung_vi_lan_do`, tính tốc độ từng lần trước; với `diem_co_trong_so`, loại phương án trước khi xếp hạng.
5. **Kiểm tra bản của bạn** từ thư mục bài lab:
   - Linux/macOS/Git Bash/Colab: `LAB_TARGET=starter python -m pytest tests/test_lab10.py -q`
   - PowerShell: `$env:LAB_TARGET="starter"; python -m pytest tests/test_lab10.py -q`
   - Một nhiệm vụ: thêm `-k kv`, `-k chi_phi`, `-k client`, `-k chat`, ...

   Không chạy thiếu `LAB_TARGET=starter`, vì khi đó bộ test kiểm tra lời giải tham khảo.
6. **Test tự viết.** Tạo `starter/test_cua_toi.py` với ≥ 3 hàm `test_...` dùng `TestClient` và một LLM giả của bạn: một yêu cầu hợp lệ (200), một yêu cầu vi phạm ràng buộc (422), một lần LLM hỏng (503). Chạy: `cd starter && python -m pytest test_cua_toi.py -q`.
7. **Nhiệm vụ 5 (tuỳ chọn):** `LAB_TARGET=starter python -m pytest tests/test_optional_lab10.py -q`.
8. **Báo cáo.** Điền `bao-cao.md`; dán lệnh gọi hàm vào phụ lục.

## 5. Sản phẩm nộp
- `lab10.py`, `dich_vu.py`: nhiệm vụ 1–4 hoàn thiện (nhiệm vụ 5 tuỳ chọn), giữ nguyên tên và chữ ký.
- `test_cua_toi.py`: ≥ 3 test (200, 422, 503).
- `bao-cao.md`: câu 1–5 và phụ lục; nếu đo thật, kèm đầu ra nguyên văn của `chay_lmstudio.py`.
- Không nộp `tests/`, `du_lieu/`, thư mục `__pycache__`.
- Cách nộp và hạn nộp: [Cần bổ sung tài liệu: giảng viên xác nhận cách nộp (file riêng hay nén `LAB10-<MaSV>.zip`) và hạn nộp].
- Tự kiểm tra trước khi nộp: `LAB_TARGET=starter python -m pytest tests/test_lab10.py -q` (mục tiêu 37/37).

## 6. Tiêu chí chấm (Rubric — tổng 10 điểm)

Theo đề cương mục 7.3, mỗi lab chấm 10 điểm: test tự động 60%, chất lượng mã và nhận xét 40%. Thang chỉ tính phần bắt buộc; nhiệm vụ 5 và phần chạy thật không tính điểm. Tiêu chí A chấm theo **số test đạt trên 37 test bắt buộc**; phần trăm ở tiêu đề cột là tỉ lệ điểm của tiêu chí, không phải tỉ lệ test. Theo đề cương mục 7.2, CLO4 ở A1 được minh chứng bằng phiếu phân tích đánh đổi của lab tuần 9–10, ở bài này là câu 3–4 của tiêu chí C.

| Tiêu chí | Giỏi (100% điểm) | Khá (75% điểm) | Đạt (50% điểm) | Chưa đạt (0–25% điểm) | Điểm |
|---|---|---|---|---|---|
| **A. Tính đúng đắn** (37 test bắt buộc; 6,0 điểm) | 37/37 test đạt | 28–36 test đạt | 19–27 test đạt | 0–18 test đạt | 6,0 / 4,5 / 3,0 / 0–1,5 |
| **B. Chất lượng mã và test tự viết** (2,0 điểm) | Dùng lại hàm đã viết (`kv_cache_byte`, `chi_so_toc_do`, `tao_payload`, `doc_phan_hoi`) thay vì chép công thức; không sửa đầu vào; `/chat` khai báo `def`, `raise HTTPException`, phản hồi qua `TraLoi`, thông điệp 503 không lộ chi tiết; chỉ bắt `LLMKhongSanSang` (không bắt `Exception`); không viết khoá hay địa chỉ máy thật vào mã; `test_cua_toi.py` có ≥ 3 test đúng ý (200, 422, 503) và chạy được không cần mạng | Đúng nhưng thiếu chú thích, hoặc `test_cua_toi.py` thiếu một trường hợp | Chạy được nhưng có đoạn chép lặp công thức, hoặc sửa đầu vào ở một hàm, hoặc test tự viết cần LM Studio mới chạy | Lỗi khi import, hoặc không có test tự viết | 2,0 / 1,5 / 1,0 / 0–0,5 |
| **C. Báo cáo** (2,0 điểm) | Đủ 5 câu; số liệu câu 1–3 đúng và do mã tính, ghi rõ giả định/đo thật/giả lập; câu 3 phân tích được khi nào cục bộ rẻ hơn và giả định nào làm đổi kết luận; câu 4 làm ràng buộc cứng trước, trọng số có lý do, điểm có căn cứ, có độ nhạy và kết luận có điều kiện; câu 5 đúng mã lỗi và giải thích được thiết kế đổi backend | Đủ 5 câu nhưng một câu thiếu căn cứ, hoặc câu 4 thiếu độ nhạy | Làm được 3–4 câu, hoặc câu 4 chỉ cho điểm không có căn cứ, hoặc dùng số liệu giả lập mà không ghi rõ | Thiếu từ 3 câu trở lên hoặc không nộp | 2,0 / 1,5 / 1,0 / 0–0,5 |

Ghi chú:
- Tổng điểm = A + B + C, làm tròn đến 0,5.
- Câu 2 chấm như nhau dù sinh viên đo thật hay dùng số liệu giả lập, miễn ghi rõ nguồn số liệu.
- Đáp án và hướng dẫn chấm báo cáo cho giảng viên: `solution/dap-an-bao-cao.md`. Thư mục `solution/` không phát cho sinh viên.

## 7. Tài liệu tham khảo
- [S01] Giáo trình "Làm chủ AI từ cơ bản đến nâng cao", Chương 3, Module 3.2; Câu hỏi ôn tập Chương 3 (tự luận 2); Bài thực hành Chương 3, tiêu chí 3 "Đánh giá Local LLM"; Chương 4, Module 4.3.
- [W52] Pydantic, "Validation Errors". [W72] `config.json` của `Qwen/Qwen2.5-0.5B-Instruct`. [W73] Model card `Qwen/Qwen2.5-0.5B-Instruct`.
- [W75] Hugging Face Hub, "GGUF". [W76] llama.cpp, `tools/quantize/README.md`. [W79] Danh sách tệp `Qwen/Qwen2.5-7B-Instruct-GGUF`. [W80] `config.json` của `Qwen/Qwen2.5-7B-Instruct`. [W82] Danh sách tệp `Qwen/Qwen2.5-0.5B-Instruct-GGUF`.
- [W83] LM Studio, "OpenAI Compatibility Endpoints". [W84] LM Studio, "Offline Operation". [W85] LM Studio, "System Requirements". [W86] LM Studio, "lms load". [W87] LM Studio, "REST API v0".
- [W88] FastAPI, "First Steps". [W89] "Request Body". [W90] "Response Model - Return Type". [W91] "Handling Errors". [W92] "Testing". [W93] "Concurrency and async / await". [W94] Pydantic, `Field`.
- [W95] Gemini API, "Pricing" (bản lưu đệm không rõ ngày, kiểm lại giá). [W96] Transformers, "Optimizing LLMs for Speed and Memory". [W160] HTTPX, "Transports" (MockTransport).
- URL và ngày truy cập: `sources/registry.json`; bài giảng tuần 10, mục 8.
