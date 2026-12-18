# Bài thực hành tuần 7 — Điều khiển sinh văn bản: generate() và chiến lược giải mã

Mã bài: LAB-07 · Học phần AI401 · Buổi thực hành tuần 7 (bài giảng: `curriculum/01-lectures/tuan-07.md`)
Cải biên từ: Phần B cải biên từ [S01, Bài thực hành Chương 3, Phần 1 và tiêu chí 1 "Thực nghiệm Decoding"] (cùng một prompt, 3 cấu hình Greedy, Beam Search, Sampling với `temperature=0.8`, `top_p=0.9`, xử lý lặp bằng `repetition_penalty`). Phần A thiết kế mới, dựa trên Ví dụ 1–4 và câu ôn tập 3–5 của bài giảng tuần 7 (registry không có nguồn nhóm `exercise`/`exam`).

## 1. Mục tiêu
- Cài bằng NumPy softmax có temperature, lọc top-k và lọc top-p trên logits, và chỉ ra token Greedy chọn [S01, Chương 3, Module 3.1][W59] — *(CLO3 · Bloom 3)*
- Cài `repetition_penalty` và ghép các bước theo đúng thứ tự của `generate()` (phạt → temperature → top-k → top-p → softmax), rồi lấy mẫu có seed và so tần suất với lý thuyết [W57][W58][W63] — *(CLO3 · Bloom 3)*
- Cài vòng lặp tự hồi quy Greedy có điều kiện dừng (EOS, `max_new_tokens`) và Beam Search trên mô hình đồ chơi, so sánh chuỗi hai chiến lược chọn [W54][W55] — *(CLO3 · Bloom 3)*
- Chạy `model.generate()` với 3 cấu hình trên một mô hình mã nguồn mở nhỏ, lập bảng so sánh định tính và chọn cấu hình giải mã cho tác vụ cụ thể [S01, Chương 3, Bài thực hành Chương 3][W54][W55][W56] — *(CLO3 · Bloom 3)*

Mọi mục tiêu thuộc CLO3 ("Vận dụng ... tham số giải mã (temperature, top-k, top-p, beam search) để điều khiển đầu ra của LLM, gọi LLM bằng mã Python", Bloom 3, `clo.json`).

## 2. Yêu cầu chuẩn bị
- Kiến thức: Tuần 7 (`curriculum/01-lectures/tuan-07.md`, mục 3.1–3.7; Ví dụ 1–4). Softmax (Tuần 4, mục 3.1: hàm kích hoạt; Tuần 5, mục 3.3: softmax trong attention). NumPy: `np.exp`, `np.argsort`, `np.cumsum`, `np.random.default_rng` (Tuần 1).
- Môi trường **Phần A** (nhiệm vụ 1–4, chấm tự động): Python 3 có `numpy` và `pytest`. Chỉ cần CPU, không cần mạng, không cần PyTorch. Bản biên soạn đã chạy với Python 3.13, NumPy 2.5.3, pytest 9.1.1.
- Môi trường **Phần B** (chạy `generate()` thật, không chấm tự động): cần `torch`, `transformers` và mạng để tải mô hình lần đầu; có thể dùng Google Colab [W17]. Mô hình gợi ý: `Qwen/Qwen2.5-0.5B-Instruct`, mô hình nhỏ dùng trong ví dụ mã của tài liệu Hugging Face [W54]. [Cần bổ sung tài liệu: mô hình nhỏ và môi trường chạy (Colab hay phòng máy có PyTorch) chốt cho lớp, đề cương mục 10, điểm cần xác nhận số 4.]
- Vì sao không dùng Gemini API: với Gemini 4 và Gemini 3.6 trở lên, `temperature`, `top_p`, `top_k` không còn tác dụng [W47].

## 3. Đề bài
Bạn hoàn thiện `starter/lab07.py` gồm 11 hàm, chia 4 nhiệm vụ, rồi làm Phần B và báo cáo. Giữ nguyên tên hàm và chữ ký. Được phép cải biên mã của bài giảng (hàm `phan_phoi_giai_ma` ở Ví dụ 1, `beam_search` ở Ví dụ 2), nhưng phải ghi chú phần cải biên.

| Phần | Nội dung | Số hàm | Test | Tính điểm |
|---|---|---|---|---|
| Bắt buộc | Nhiệm vụ 1–3 (`tests/test_lab07.py`) | 9 | 33 | Tiêu chí A (6,0) và B (2,0) |
| Tuỳ chọn | Nhiệm vụ 4 (`tests/test_optional_lab07.py`) | 2 | 7 | Không |
| Bắt buộc, không chấm tự động | Phần B (`starter/phan_b_generate.py`) và `bao-cao.md` câu 1–5 | — | — | Tiêu chí C (2,0) |

Quy ước chung cho mọi hàm nhận `logits`: đầu vào là dãy số 1 chiều không rỗng; hàm **không sửa** đầu vào; trả về mảng NumPy mới. Token bị loại được gán `-inf`, nên softmax cho xác suất 0.

### Nhiệm vụ 1 (cơ bản) — `softmax`, `top_k_filter`, `top_p_filter`, `greedy_pick` *(CLO3 · Bloom 3)* — bắt buộc, 12 test
- `softmax(logits, temperature=1.0)`: trả $\text{softmax}(z/T)$, công thức temperature của Holtzman và cộng sự [W59, mục 3.3]; trong Transformers, temperature là phép chia logits cho `temperature` [W58]. Trừ giá trị lớn nhất trước khi lấy `exp` để không tràn số. `temperature <= 0` ném `ValueError`; mọi phần tử là `-inf` ném `ValueError`.
- `top_k_filter(logits, k)`: giữ $k$ token có logit lớn nhất [S01, Chương 3, Module 3.1]; gán `-inf` cho token có logit **nhỏ hơn** logit lớn thứ $k$, nên token đồng hạng với ngưỡng được giữ [W58][W63]. `k` là `None` hoặc `0` thì không lọc (trong `generate()`, `top_k=0` bỏ hẳn bước top-k [W63]); `k` lớn hơn hoặc bằng số token thì không lọc; `k < 0` ném `ValueError`.
- `top_p_filter(logits, p, min_tokens_to_keep=1)`: lọc nucleus theo cách cài của Transformers: sắp logits **tăng** dần, lấy softmax rồi cộng dồn, loại token có tổng tích luỹ $\le 1 - p$, luôn giữ ít nhất `min_tokens_to_keep` token [W58]. Kết quả tương đương tập nhỏ nhất có tổng xác suất $\ge p$ của bài báo gốc [W59, mục 3.1]. `p` ngoài $(0; 1]$ ném `ValueError`.
- `greedy_pick(logits)`: trả chỉ số token có logit lớn nhất (Greedy luôn chọn token xác suất cao nhất [S01, Chương 3, Module 3.1][W54]). Quy ước của bài này khi đồng hạng: lấy chỉ số nhỏ nhất.

Kiểm tay: với logits Ví dụ 1 `[3.0, 2.0, 1.5, 0.5, -1.0]`, $T = 0{,}5$ cho `[0.8388, 0.1135, 0.0418, 0.0057, 0.0003]`, top-p 0,75 giữ 2 token `[0.7311, 0.2689, 0, 0, 0]` (bài giảng, Ví dụ 1, bước 3 và 6).

### Nhiệm vụ 2 (vận dụng) — `apply_repetition_penalty`, `decoding_distribution`, `sample_tokens` *(CLO3 · Bloom 3)* — bắt buộc, 12 test
- `apply_repetition_penalty(logits, prev_ids, penalty)`: với token có chỉ số trong `prev_ids`, logit âm **nhân** `penalty`, logit còn lại **chia** `penalty` [W58]; mỗi token bị phạt tối đa một lần dù xuất hiện nhiều lần [W57]. `penalty = 1.0` không đổi gì, `penalty > 1.0` là phạt [W56][W57]. `penalty <= 0` hoặc chỉ số ngoài từ điển ném `ValueError`. Lý do nhân logit âm: công thức gốc của CTRL chia mọi logit cho $\theta$ [W61, mục 4.1], làm logit âm *tăng* lên (bài giảng, mục 3.4).
- `decoding_distribution(logits, temperature=1.0, top_k=None, top_p=None, repetition_penalty=1.0, prev_ids=())`: trả phân phối lấy mẫu theo đúng thứ tự `_get_logits_processor` của Transformers: `repetition_penalty` → temperature → top-k → top-p [W63]; top-p lấy softmax trên logits đã qua top-k, tức tính trên phân phối **đã chuẩn hoá lại sau top-k** [W58][W63]. `top_p` là `None` hoặc `1.0` thì bỏ bước top-p. Thứ tự giữa phạt và temperature không làm đổi kết quả, vì hai phép giao hoán: $(z/\theta)/T = (z/T)/\theta$ và $(z\theta)/T = (z/T)\theta$ với $T > 0$. Thứ tự thật sự quan trọng là phạt **trước** top-k/top-p: phạt có thể đổi thứ hạng các token, nên đổi tập token được giữ lại. Lưu ý: trong `generate()`, temperature, top-k, top-p chỉ được áp khi `do_sample=True` [W55][W63]; hàm này mô tả phân phối của nhánh lấy mẫu.
- `sample_tokens(probs, n, seed)`: rút `n` token độc lập theo `probs` bằng `np.random.default_rng(seed)`; cùng `seed` phải cho cùng kết quả. `probs` có phần tử âm hoặc tổng khác 1 (sai số $10^{-6}$) ném `ValueError`.

Kiểm tay: Ví dụ 1 bước 8 — `top_k=3, top_p=0.85` phải ra `[0.7311, 0.2689, 0, 0, 0]` (2 token), không phải 3 token; Ví dụ 4 — phạt 1,2 cho token 0 và 4 ra `[0.4685, 0.2842, 0.1724, 0.0634, 0.0116]`; `top_k=1, repetition_penalty=2.0, prev_ids=[0]` phải dồn toàn bộ xác suất vào token 1 (logit 3,0 bị phạt còn 1,5 < 2,0), còn nếu lọc top-k trước rồi mới phạt thì sẽ ra token 0.

### Nhiệm vụ 3 (vận dụng) — `generate_greedy`, `beam_search` *(CLO3 · Bloom 3)* — bắt buộc, 9 test
Hai hàm làm việc với "mô hình đồ chơi" xác định (hàm Python trả logits hoặc log-xác suất), có trong `tests/toy_models.py`. Không có mô hình thật.
- `generate_greedy(next_logits_fn, prompt_ids, max_new_tokens, eos_id=None, repetition_penalty=1.0)`: vòng lặp tự hồi quy [S01, Chương 3, Module 3.1][W55]. Mỗi bước gọi `next_logits_fn(danh_sách_id)` với **toàn bộ** chuỗi hiện có (prompt + token đã sinh), áp `repetition_penalty` lên mọi token đã có, **kể cả prompt** (mặc định của Transformers với mô hình decoder-only [W57]), chọn argmax, nối vào chuỗi. Dừng khi sinh ra `eos_id` (giữ EOS trong kết quả) hoặc đủ `max_new_tokens`, tuỳ điều nào đến trước [W55]; `max_new_tokens` không tính token của prompt [W56]. Trả về **chỉ các token mới**: `generate()` thật của mô hình decoder-only trả cả prompt lẫn token mới, nên phải cắt bỏ phần prompt khi giải mã [W55]. `max_new_tokens < 0` hoặc prompt rỗng ném `ValueError`; không sửa `prompt_ids`.
- `beam_search(step_logprobs_fn, num_beams, num_steps)`: Beam Search độ dài cố định. Bắt đầu từ tiền tố rỗng `()`; mỗi bước mở rộng mọi beam với mọi token, điểm của chuỗi là tổng log-xác suất, giữ `num_beams` chuỗi điểm cao nhất [W54] (bài giảng, mục 3.1–3.2). Đồng điểm thì chuỗi nhỏ hơn (so sánh tuple) đứng trước. Trả `list[(tuple_token, điểm)]` sắp giảm dần theo điểm. `num_beams = 1` phải cho đúng chuỗi của Greedy [W54]. `num_beams < 1` hoặc `num_steps < 1` ném `ValueError`.
  - Đây là bản đơn giản hoá: không có EOS, không có `length_penalty` và `early_stopping` như `GenerationConfig` [W56].

Mô hình đồ chơi bigram (từ điển `<eos>, biển, đẹp, và, xanh, .`): với prompt `["biển"]`, Greedy không phạt lặp vô tận "đẹp và biển đẹp và …"; khi phạt 1,2 thì ra "đẹp và xanh . <eos>" và dừng. Test còn kiểm tra cây xác suất 2 bước của Ví dụ 2 (Beam chọn "Bx", $P = 0{,}36$) và một cây 3 bước trong đó beam rộng 2 bỏ sót chuỗi có xác suất cao nhất mà beam rộng 3 tìm được.

### Nhiệm vụ 4 (mở rộng, tuỳ chọn) — `pad_batch`, `generate_sampling` *(CLO3 · Bloom 3)* — 7 test, không tính điểm
- `pad_batch(batch, pad_id, side="left")`: đệm các chuỗi id cho bằng nhau, trả `(ids, attention_mask)` là hai mảng số nguyên 2 chiều (mask = 1 ở token thật). `side` khác `"left"`/`"right"` hoặc lô rỗng ném `ValueError`. Ý nghĩa: LLM không được huấn luyện để sinh tiếp từ token đệm, nên mô hình decoder-only cần đệm trái khi chạy theo lô [W55].
- `generate_sampling(next_logits_fn, prompt_ids, max_new_tokens, seed, eos_id=None, temperature=1.0, top_k=None, top_p=None, repetition_penalty=1.0)`: như `generate_greedy` nhưng mỗi bước rút một token từ `decoding_distribution(...)` bằng **một** bộ sinh `default_rng(seed)` dùng cho cả vòng lặp. Với `top_k=1`, kết quả phải trùng Greedy.

### Phần B — `model.generate()` trên mô hình mã nguồn mở nhỏ *(CLO3 · Bloom 3)* — bắt buộc, chấm qua báo cáo (câu 4), không chấm tự động
Chạy `starter/phan_b_generate.py` trên Colab hoặc máy có PyTorch. **Mã này là mã minh hoạ, chưa chạy trong phiên biên soạn** (máy biên soạn không có PyTorch), dựng theo mã mục 3.7 của bài giảng tuần 7 và các mẫu trong tài liệu Hugging Face [W54][W55]. Script làm ba việc:
1. In `model.generation_config` trước khi thực nghiệm. Giá trị trong `generation_config.json` của mô hình được dùng trước mặc định của thư viện [W56]; với `Qwen/Qwen2.5-0.5B-Instruct`, tệp này đặt `do_sample: true`, `temperature: 0.7`, `top_p: 0.8`, `top_k: 20`, `repetition_penalty: 1.1` [W62]. Vì vậy script đặt **tường minh** `do_sample` và `repetition_penalty` cho mọi cấu hình, và `temperature`, `top_p`, `top_k=0` cho cấu hình Sampling. Greedy và Beam không cần đặt `top_k`: khi `do_sample=False`, `generate()` không thêm các bước temperature, top-k, top-p [W63].
2. Cùng một prompt (dùng chat template [W55]), chạy Greedy (`do_sample=False, num_beams=1`), Beam (`num_beams=4`) và Sampling (`do_sample=True, temperature=0.8, top_p=0.9, top_k=0`), mỗi cấu hình với `repetition_penalty` 1,0 và 1,2, mỗi lần 2 seed cố định bằng `set_seed` [W58], `max_new_tokens=80`.
3. Chạy lô 2 prompt `"1, 2, 3"` và `"A, B, C, D, E"` với đệm phải rồi đệm trái (ví dụ lô của tài liệu [W55]).

Nếu lớp không có môi trường PyTorch, giảng viên phát đầu ra đã lưu của script (notebook chạy sẵn, phương án đã nêu ở mục 9 bài giảng tuần 7); sinh viên phân tích đầu ra đó cho câu 4 và ghi rõ "phân tích đầu ra do giảng viên cung cấp".

### Báo cáo (`bao-cao.md`, mẫu trong `starter/bao-cao.md`) — mỗi câu tối đa khoảng 8 dòng hoặc một bảng
Bảng logits dùng cho câu 1–2 (số liệu giả lập), prompt *"Món đặc sản Nha Trang nổi tiếng nhất là …"*:

| id | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Token | bún cá | nem nướng | bánh căn | yến sào | phở | pizza |
| Logit | 2,5 | 2,2 | 1,4 | 0,8 | −0,3 | −1,5 |

1. *(CLO3 · Bloom 3)* Dùng hàm của bạn, lập bảng phân phối (4 chữ số thập phân) cho: $T = 1$; (a) $T = 0{,}7$; (b) top-k $= 3$; (c) top-p $= 0{,}7$; (d) top-k $= 4$ rồi top-p $= 0{,}9$; (e) `repetition_penalty = 1.3` khi "bún cá" và "pizza" đã xuất hiện, $T = 1$. Với (d), gọi `sample_tokens(q, 1000, seed=2026)`, ghi tần suất từng token và so với xác suất lý thuyết. Với (e), Greedy chọn token nào trước và sau khi phạt?
2. *(CLO3 · Bloom 3)* Với cấu hình (d): nếu tính tổng tích luỹ của top-p trên phân phối đầy đủ (chưa chuẩn hoá lại sau top-k) thì giữ mấy token và phân phối ra sao? Giải thích vì sao `generate()` cho kết quả khác, dựa trên thứ tự áp dụng [W58][W63].
3. *(CLO3 · Bloom 3)* Chạy `generate_greedy` với mô hình bigram (`tests/toy_models.py`), prompt `[1]`, `max_new_tokens=10`, `eos_id=0`, lần lượt `repetition_penalty` 1,0 và 1,2; ghi chuỗi từ. Giải thích bằng số vì sao ở bước 3 token được chọn đổi từ "biển" sang "xanh", và vì sao kết quả sẽ khác nếu không tính token của prompt. Nêu một rủi ro khi đặt penalty quá cao cho văn bản cần lặp thuật ngữ [W57][W61].
4. *(CLO3 · Bloom 3)* Phần B: (a) ghi các tham số giải mã mặc định in ra từ `model.generation_config`; (b) lập bảng so sánh định tính 3 chiến lược × 2 mức penalty theo bốn tiêu chí: đa dạng giữa 2 seed, mức lặp, bám prompt, độ dài; giải thích tác động của từng siêu tham số (tiêu chí 1 của bài thực hành Chương 3 [S01]); (c) ghi đầu ra của lô với đệm phải và đệm trái, giải thích khác biệt [W55].
5. *(CLO3 · Bloom 3)* Đề xuất cấu hình `generate()` (chiến lược, các tham số chính, có đặt tường minh tham số nào không) cho: (a) chatbot ngân hàng trả lời câu hỏi thường gặp theo mẫu cố định; (b) dịch thông báo tuyển sinh của trường sang tiếng Anh; (c) sinh 3 lời chào khác nhau cho chatbot khách sạn ở Nha Trang. Lý giải dựa trên kết quả câu 1–4 và [S01, Chương 3, Module 3.1][W54][W55][W59].

## 4. Hướng dẫn thực hiện

### 4.1 Phân bổ thời gian
Buổi thực hành 100 phút theo kế hoạch mục 9 của bài giảng tuần 7. Lịch dưới đây là dự kiến, **chưa đo trên lớp**. Khác biệt so với bài giảng: mục 9 chỉ yêu cầu dùng hàm `phan_phoi_giai_ma` và thêm `repetition_penalty` ở Phần A; bài này tách thành các hàm có test và thêm nhiệm vụ 3 (vòng lặp Greedy, Beam Search) làm ở nhà.

| Thời gian (phút) | Hoạt động | Mốc cần đạt |
|---|---|---|
| 0–10 | Kiểm tra môi trường: `numpy`, `pytest`; trên Colab cài `transformers`, `torch` và tải trước mô hình. Chạy `LAB_TARGET=starter python -m pytest tests/test_lab07.py -q` | Thấy 33 test FAIL do `NotImplementedError` |
| 10–35 | Phần A trên lớp: nhiệm vụ 1, `apply_repetition_penalty`, `decoding_distribution` (được cải biên từ `phan_phoi_giai_ma`); làm câu 1 báo cáo | Có bảng phân phối câu 1; các test nhiệm vụ 1 đạt |
| 35–70 | Phần B: chạy `phan_b_generate.py` (hoặc nhận đầu ra đã lưu của giảng viên) | Có đầu ra 3 chiến lược × 2 penalty và lô đệm phải/trái |
| 70–85 | Lập bảng so sánh định tính (câu 4) | Có bảng câu 4b |
| 85–95 | Quiz 3 (không thuộc bài này, không chấm ở đây) | — |
| 95–100 | Ghi lại số test đạt, nhận việc về nhà | — |

**Phần làm ở nhà** (trước hạn nộp): hoàn thiện `sample_tokens` và nhiệm vụ 3 cho đủ 33/33 test bắt buộc; câu 2, 3, 5 của báo cáo; nhiệm vụ 4 nếu muốn.

### 4.2 Các bước
1. **Lấy khung mã.** Sửa trực tiếp `starter/lab07.py`. Không đổi tên hàm, chữ ký, không thêm thư viện ngoài NumPy.
2. **Nhiệm vụ 1.** Bắt đầu với `softmax` (trừ max, chia temperature). Với `top_p_filter`, làm đúng 4 thao tác: `argsort` tăng dần → softmax trên logits đã sắp → `cumsum` → đánh dấu loại `<= 1 - p`, rồi bỏ đánh dấu cho `min_tokens_to_keep` phần tử cuối [W58]. Đối chiếu với Ví dụ 1 và Ví dụ 3 của bài giảng.
3. **Nhiệm vụ 2.** Trong `decoding_distribution`, viết đúng thứ tự phạt → chia temperature → top-k → top-p → softmax [W63]. Lỗi hay gặp: tính top-p trên phân phối đầy đủ (Ví dụ 1, bước 8). Với `sample_tokens`, tạo bộ sinh bằng `np.random.default_rng(seed)` bên trong hàm.
4. **Nhiệm vụ 3.** Trong `generate_greedy`, tập token bị phạt ở mỗi bước là prompt cộng mọi token đã sinh. Trong `beam_search`, giữ danh sách `(tuple, điểm)`; mỗi bước tạo mọi ứng viên rồi sắp theo khoá `(-điểm, tuple)`.
5. **Kiểm tra bản của bạn** sau mỗi nhiệm vụ, từ thư mục bài lab:
   - Linux/macOS/Git Bash/Colab: `LAB_TARGET=starter python -m pytest tests/test_lab07.py -q`
   - PowerShell: `$env:LAB_TARGET="starter"; python -m pytest tests/test_lab07.py -q`
   - Một nhiệm vụ: thêm `-k softmax`, `-k top_p`, `-k beam`, ...

   Không chạy thiếu `LAB_TARGET=starter`, vì khi đó bộ test kiểm tra lời giải tham khảo.
6. **Nhiệm vụ 4 (tuỳ chọn):** `LAB_TARGET=starter python -m pytest tests/test_optional_lab07.py -q`.
7. **Phần B.** Trên Colab: `pip install transformers` nếu thiếu, chạy `python phan_b_generate.py` (hoặc chép vào một ô notebook). Chép nguyên văn đầu ra vào phụ lục của `bao-cao.md`.
8. **Báo cáo.** Điền `bao-cao.md` theo mẫu; mỗi số liệu ở câu 1–3 phải do hàm của bạn tính ra.

## 5. Sản phẩm nộp
- `lab07.py`: 9 hàm bắt buộc đã hoàn thiện (2 hàm nhiệm vụ 4 là tuỳ chọn), giữ nguyên tên và chữ ký.
- `bao-cao.md`: trả lời câu 1–5, phụ lục là đầu ra nguyên văn của Phần B (hoặc ghi rõ đã dùng đầu ra do giảng viên cung cấp).
- Không nộp thư mục `tests/`.
- Cách nộp và hạn nộp: [Cần bổ sung tài liệu: giảng viên xác nhận cách nộp (file riêng hay nén `LAB07-<MaSV>.zip`) và hạn nộp].
- Tự kiểm tra trước khi nộp: `LAB_TARGET=starter python -m pytest tests/test_lab07.py -q` (mục tiêu 33/33).

## 6. Tiêu chí chấm (Rubric — tổng 10 điểm)

Theo đề cương mục 7.3, mỗi lab chấm 10 điểm: test tự động 60%, chất lượng mã và nhận xét 40%. Thang chỉ tính phần bắt buộc; nhiệm vụ 4 không tính điểm. Tiêu chí A chấm theo **số test đạt trên 33 test bắt buộc**; phần trăm ở tiêu đề cột là tỉ lệ điểm của tiêu chí, không phải tỉ lệ test.

| Tiêu chí | Giỏi (100% điểm) | Khá (75% điểm) | Đạt (50% điểm) | Chưa đạt (0–25% điểm) | Điểm |
|---|---|---|---|---|---|
| **A. Tính đúng đắn** (33 test bắt buộc; 6,0 điểm) | 33/33 test đạt | 25–32 test đạt | 17–24 test đạt | 0–16 test đạt | 6,0 / 4,5 / 3,0 / 0–1,5 |
| **B. Chất lượng mã** (2,0 điểm) | Đúng thứ tự phạt → temperature → top-k → top-p; không sửa đầu vào; trừ max trong softmax; kiểm tra tham số sai bằng `ValueError`; chú thích rõ, ghi phần cải biên từ bài giảng | Đúng nhưng thiếu chú thích hoặc thiếu ghi nguồn cải biên | Chạy được nhưng có đoạn chép lặp, khó đọc, hoặc sửa đầu vào ở một hàm | Lỗi khi import hoặc không chạy được | 2,0 / 1,5 / 1,0 / 0–0,5 |
| **C. Báo cáo và Phần B** (2,0 điểm) | Đủ 5 câu; số liệu câu 1–3 đúng và do mã tính; câu 4 có bảng 3 chiến lược × 2 penalty, nêu đúng tham số mặc định của mô hình và giải thích tác động từng siêu tham số; câu 5 lý giải gắn với đặc điểm tác vụ, có căn cứ | Đủ 5 câu nhưng một câu thiếu căn cứ hoặc bảng câu 4 thiếu một tiêu chí | Làm được 3–4 câu, hoặc câu 4 chỉ dán đầu ra không phân tích | Thiếu từ 3 câu trở lên hoặc không nộp | 2,0 / 1,5 / 1,0 / 0–0,5 |

Ghi chú:
- Tổng điểm = A + B + C, làm tròn đến 0,5.
- Câu 4 chấm như nhau dù sinh viên tự chạy Phần B hay phân tích đầu ra do giảng viên cung cấp.
- Đáp án và hướng dẫn chấm báo cáo cho giảng viên: `solution/dap-an-bao-cao.md` (không phát cho sinh viên). Thư mục `solution/` là lời giải tham khảo, không phát cho sinh viên.
