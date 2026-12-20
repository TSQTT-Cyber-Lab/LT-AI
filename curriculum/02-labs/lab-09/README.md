# Bài thực hành tuần 9 — Tinh chỉnh LLM: LoRA/QLoRA, DPO (demo) và dữ liệu chỉ dẫn

Mã bài: LAB-09 · Học phần AI401 · Buổi thực hành tuần 9 (bài giảng: `curriculum/01-lectures/tuan-09.md`)
Cải biên từ: phần dữ liệu chỉ dẫn và cấu hình LoRA cải biên từ [S01, Chương 3, Bài thực hành Chương 3, Phần 2 và tiêu chí 2 "Fine-tuning LoRA/QLoRA"] (tập hỏi–đáp chuyên ngành 100–200 mẫu; "định dạng dữ liệu huấn luyện chuẩn xác; cấu hình đúng tham số LoRA (r, lora_alpha, target_modules)"). Điểm cải biên: bộ dữ liệu thu nhỏ còn 20 mẫu, không chấm kết quả huấn luyện (đề cương mục 5.1: tuần 9 chỉ demo). Các nhiệm vụ mã thiết kế mới, dựa trên Ví dụ 1–5 và câu ôn tập 3, 7 của bài giảng tuần 9 (registry không có nguồn nhóm `exercise`/`exam`). Tệp `du_lieu/chinh_sach_tour.jsonl` mở rộng từ 5 dòng của Ví dụ 5.

## 1. Mục tiêu
- Tính kích thước 7 lớp tuyến tính và số tham số huấn luyện của LoRA theo `r` và `target_modules` từ tệp `config.json` của một mô hình mở; tính hệ số co giãn `lora_alpha/r` [W65, mục 4.1][W68][W72] — *(CLO4 · Bloom 3)*
- Cài phép tính LoRA trên ma trận NumPy (chạy riêng nhánh và gộp $W = W_0 + \frac{\alpha}{r}BA$), ước lượng bộ nhớ trọng số ở 16-bit, 4-bit và 4-bit có Double Quantization [W65, mục 4.1][W66, mục 3] — *(CLO4 · Bloom 3)*
- Tính hàm mất mát DPO và các chỉ số `rewards/*` của `DPOTrainer` từ log-xác suất cho sẵn, đọc được một dòng log huấn luyện [W67, mục 4][W70] — *(CLO4 · Bloom 3)*
- Kiểm tra máy, thống kê và chia train/validation một bộ dữ liệu chỉ dẫn JSONL định dạng prompt-completion hội thoại; thiết kế bộ 20 mẫu chỉ dẫn cho đề tài đồ án [S01, Chương 3, Module 3.2][W69][W16] — *(CLO4 · Bloom 3)*
- Phân tích đánh đổi giữa prompt, LoRA/QLoRA và fine-tune toàn phần cho một tình huống doanh nghiệp, lập luận bằng số liệu tự tính (phiếu phân tích, câu 5) [S01, Chương 3, Module 3.2][W65][W66] — *(CLO4 · Bloom 4)*

Về mức Bloom: CLO4 ở mức Bloom 4 ("Phân tích đánh đổi ... giữa API thương mại, LLM cục bộ và tinh chỉnh (LoRA/QLoRA/DPO)", `clo.json`). Các nhiệm vụ mã (nhiệm vụ 1–4) và câu 1–4 của phiếu là bước tính toán Bloom 3 cung cấp số liệu cho phân tích, cùng cách gắn nhãn ở mục 1 bài giảng tuần 9; minh chứng Bloom 4 của bài này là câu 5 của phiếu. Nhãn này dùng thống nhất trong README, `starter/phieu-phan-tich.md` và `solution/dap-an-phieu.md`.

## 2. Yêu cầu chuẩn bị
- Kiến thức: Tuần 9 (`curriculum/01-lectures/tuan-09.md`, mục 3.2–3.7; Ví dụ 1–5). Log-xác suất của chuỗi (Tuần 7, mục 3.1). Chat template `role`/`content` và `json.loads` (Tuần 6). NumPy: `@`, `np.random.default_rng` (Tuần 1).
- Môi trường **phần chấm tự động** (nhiệm vụ 1–4): Python 3 có `numpy` và `pytest`. Chỉ cần CPU, không cần mạng, **không cần PyTorch hay GPU**. Bản biên soạn đã chạy với Python 3.13, NumPy 2.5.3, pytest 9.1.1.
- **Phần mở rộng** (không chấm, không bắt buộc): cần GPU hỗ trợ bitsandbytes 4-bit, PyTorch, `transformers`, `peft`, `trl`, `datasets`, `bitsandbytes` [W71]. Hướng dẫn QLoRA của Gemma ghi yêu cầu `peft>=0.19.0`, `transformers>=5.10.1` [W16]. [Cần bổ sung tài liệu: bảng phiên bản `transformers`/`trl`/`peft`/`bitsandbytes` và môi trường GPU chốt cho lớp (bài giảng tuần 9, mục 9).]
- Đầu ra notebook demo của giảng viên (bài giảng tuần 9, mục 3.6 và mục 9) dùng cho câu 1(d) và 2(c) của phiếu. [Cần bổ sung tài liệu: đầu ra đã lưu của notebook demo — số tham số huấn luyện, `get_memory_footprint()`, log loss SFT và `rewards/*` của DPO.] Nếu chưa có, bỏ qua hai ý này; điểm câu 1–2 tính trên các ý còn lại.
- Tệp có sẵn: `du_lieu/config_qwen2.5-0.5b-instruct.json` là bản rút gọn của `config.json` mô hình `Qwen/Qwen2.5-0.5B-Instruct`, chỉ giữ các khoá đã đối chiếu: `hidden_size` 896, `intermediate_size` 4864, `num_hidden_layers` 24, `num_attention_heads` 14, `num_key_value_heads` 2, `vocab_size` 151936, `tie_word_embeddings` true, `torch_dtype` bfloat16 [W72]. `du_lieu/chinh_sach_tour.jsonl` là dữ liệu giả lập có lỗi cài sẵn.

## 3. Đề bài
Bạn hoàn thiện `starter/lab09.py` gồm 14 hàm, chia 4 nhiệm vụ; viết bộ 20 mẫu chỉ dẫn `starter/bo_20_mau.jsonl`; điền phiếu phân tích. Giữ nguyên tên hàm và chữ ký. Được phép cải biên mã của bài giảng (hàm `so_tham_so_lora` ở Ví dụ 2, `gb` ở Ví dụ 3, `dpo` ở Ví dụ 4, `kiem_tra` ở Ví dụ 5), nhưng phải ghi chú phần cải biên.

| Phần | Nội dung | Số hàm | Test | Tính điểm |
|---|---|---|---|---|
| Bắt buộc | Nhiệm vụ 1–3 và bộ 20 mẫu (`tests/test_lab09.py`) | 12 | 33 | Tiêu chí A (6,0) và B (2,0) |
| Tuỳ chọn | Nhiệm vụ 4 (`tests/test_optional_lab09.py`) | 2 | 7 | Không |
| Bắt buộc, không chấm tự động | Phiếu phân tích câu 1–5 (`starter/phieu-phan-tich.md`) và chất lượng nội dung bộ 20 mẫu | — | — | Tiêu chí C (2,0) |
| Mở rộng, không bắt buộc | `starter/mo_rong_qlora_sft.py` (cần GPU, PyTorch) | — | — | Không |

`chuan_hoa_cau_hoi` đã cài sẵn trong khung (không tính vào 14 hàm).

### Nhiệm vụ 1 (cơ bản) — `kich_thuoc_lop`, `so_tham_so_lora`, `tong_tham_so_mo_hinh`, `he_so_lora` *(CLO4 · Bloom 3)* — bắt buộc, 11 test
LoRA đóng băng $W_0 \in \mathbb{R}^{d \times k}$ và huấn luyện $B \in \mathbb{R}^{d \times r}$, $A \in \mathbb{R}^{r \times k}$ [W65, mục 4.1], nên một lớp tuyến tính có $d_{in}$ đầu vào, $d_{out}$ đầu ra cần $r\,(d_{in} + d_{out})$ tham số; tổng trên mô hình $L$ khối là $N = L \sum_{m} r\,(d_{in,m} + d_{out,m})$ (bài giảng, mục 3.2; [W65, mục 5.1]).
- `kich_thuoc_lop(config)`: trả dict `{tên: (d_in, d_out)}` cho 7 lớp `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj` (tên theo tài liệu TRL cho mô hình kiểu Llama/Qwen [W15]). `head_dim` = `config["head_dim"]` nếu có (quy ước của bài), ngược lại `hidden_size / num_attention_heads`. Mô hình dùng GQA (14 head cho Q, 2 head cho KV [W73]) nên `k_proj`, `v_proj` có $d_{out}$ = `num_key_value_heads × head_dim`; `q_proj`, `o_proj` là `hidden_size × hidden_size`; `gate_proj`, `up_proj` là `hidden_size → intermediate_size`; `down_proj` ngược lại (bài giảng, Ví dụ 2, bước 1). Thiếu khoá, kích thước không dương, `hidden_size` không chia hết cho `num_attention_heads`, hoặc `num_attention_heads` không chia hết cho `num_key_value_heads`: `ValueError`.
- `so_tham_so_lora(config, r, target_modules)`: số tham số theo công thức trên. `target_modules` là danh sách tên trong 7 lớp (không rỗng, không trùng) hoặc chuỗi `"all-linear"`; trong PEFT, `"all-linear"` chọn mọi lớp Linear/Conv1D trừ lớp đầu ra [W68], ở đây tương ứng đủ 7 lớp của khối. `r` phải là số nguyên ≥ 1 (`True` không hợp lệ); sai thì `ValueError`.
- `tong_tham_so_mo_hinh(config, qkv_bias=True)`: tổng tham số mô hình gốc theo giả định của Ví dụ 2 bài giảng: mỗi khối gồm 7 ma trận trọng số, bias chỉ ở `q_proj`, `k_proj`, `v_proj` (khi `qkv_bias=True`), 2 vector chuẩn hoá dài `hidden_size`; toàn mô hình thêm embedding `vocab_size × hidden_size` và 1 vector chuẩn hoá cuối; nếu `tie_word_embeddings` không phải `True` thì cộng thêm `lm_head` cùng kích thước embedding. Model card ghi Qwen2.5 có QKV bias và dùng chung embedding [W73].
- `he_so_lora(r, lora_alpha, use_rslora=False)`: `lora_alpha / r`, hoặc `lora_alpha / sqrt(r)` khi `use_rslora=True` [W68]. `r <= 0` hoặc `lora_alpha <= 0`: `ValueError`.

Kiểm tay: Qwen2.5-0.5B-Instruct có tổng $494.032.768$ tham số, không tính embedding $357.898.112$, khớp 0,49B và 0,36B của model card [W73]; `r=8`, `["q_proj", "v_proj"]` cho $24 \times [8(896+896) + 8(896+128)] = 540.672$ (bài giảng, Ví dụ 2).

### Nhiệm vụ 2 (vận dụng) — `lora_forward`, `gop_lora`, `bo_nho_trong_so_gb`, `dpo_metrics` *(CLO4 · Bloom 3)* — bắt buộc, 11 test
- `lora_forward(x, W0, B, A, lora_alpha)`: $h = W_0 x + \frac{\alpha}{r} B (A x)$ với $r$ = số cột của $B$ [W65, mục 4.1][W68]. `gop_lora(W0, B, A, lora_alpha)`: trả ma trận mới $W = W_0 + \frac{\alpha}{r} BA$; sau khi gộp, suy luận như mô hình gốc nên không thêm độ trễ [W65, mục 4.1]. Hai hàm không sửa đầu vào; kích thước không khớp ($W_0$ là $d \times k$, $B$ là $d \times r$, $A$ là $r \times k$, $x$ có $k$ phần tử) ném `ValueError`. Khi $B = 0$ (giá trị khởi tạo của LoRA), $h = W_0 x$ [W65, mục 4.1].
- `bo_nho_trong_so_gb(so_tham_so, che_do, so_tham_so_16bit=0)`: $M = \frac{\sum N_i b_i}{8}$ byte, đổi ra GB với 1 GB $= 10^9$ byte (bài giảng, mục 3.4). Số bit/tham số theo `che_do` [W66, mục 3]:

  | `che_do` | bit/tham số | Ý nghĩa |
  |---|---|---|
  | `"bf16"`, `"fp16"` | 16 | 16-bit |
  | `"4bit"` | 4 | 4-bit, chưa tính hằng số lượng tử hoá |
  | `"4bit+hs"` | $4 + 32/64 = 4{,}5$ | mỗi khối 64 trọng số có 1 hằng số 32-bit |
  | `"4bit+dq"` | $4 + 8/64 + 32/(64 \cdot 256) \approx 4{,}127$ | Double Quantization: hằng số lượng tử hoá xuống 8-bit, khối 256 |

  `so_tham_so_16bit` tham số (ví dụ lớp embedding) được giữ 16-bit, phần còn lại theo `che_do`. `che_do` lạ, `so_tham_so <= 0`, `so_tham_so_16bit` ngoài $[0;\ $`so_tham_so`$]$: `ValueError`. Đây chỉ là bộ nhớ **trọng số**; con số thật phải đo, ví dụ bằng `model.get_memory_footprint()` [W71]. Transformers và TRL làm tròn phần tiết kiệm của DQ thành "khoảng 0,4 bit/tham số" [W71][W15].
- `dpo_metrics(policy_chosen, policy_rejected, ref_chosen, ref_rejected, beta=0.1)`: đầu vào là log-xác suất (tổng log-xác suất các token của câu trả lời) của mô hình đang huấn luyện $\pi_\theta$ và mô hình tham chiếu $\pi_{\mathrm{ref}}$, cho câu chosen $y_w$ và rejected $y_l$; số thực hoặc dãy cùng độ dài (một lô). Với $\hat r_w = \beta(\log\pi_\theta(y_w) - \log\pi_{\mathrm{ref}}(y_w))$, $\hat r_l$ tương tự, margin $m = \hat r_w - \hat r_l$, loss của mỗi mẫu là $-\log\sigma(m)$ [W67, mục 4, Eq. 7]. Trả dict trung bình trên lô với đúng 5 khoá theo tên log của `DPOTrainer`: `"loss"`, `"rewards/chosen"`, `"rewards/rejected"`, `"rewards/margins"`, `"rewards/accuracies"` (tỉ lệ mẫu có $\hat r_w > \hat r_l$, đồng hạng không tính) [W70]. `beta` mặc định 0,1 như TRL [W70]. Phải ổn định số khi $|m|$ lớn (gợi ý: $-\log\sigma(m) = \log(1 + e^{-m})$ = `np.logaddexp(0, -m)`). `beta <= 0`, dãy rỗng hoặc lệch độ dài: `ValueError`.

Kiểm tay: Ví dụ 1 bài giảng ($W_0$, $B = [1; 0; 2]$, $A = [0{,}5; -1; 0]$, `lora_alpha=2`, $x = [1; 2; 3]$) cho $h = [4; 5; -3]$; Qwen 0,5B: BF16 $0{,}9881$ GB, 4-bit có DQ $0{,}2549$ GB, giữ embedding 16-bit $0{,}4569$ GB (Ví dụ 3); DPO trường hợp (2) của Ví dụ 4 ($\beta = 0{,}1$): loss $0{,}5544$, margin $+0{,}3$.

### Nhiệm vụ 3 (vận dụng) — `kiem_tra_mau`, `doc_jsonl`, `thong_ke`, `chia_train_val` và bộ 20 mẫu *(CLO4 · Bloom 3)* — bắt buộc, 11 test
Bài dùng định dạng **prompt-completion hội thoại** của `SFTTrainer`: `{"prompt": [tin nhắn...], "completion": [tin nhắn assistant]}`, mỗi tin nhắn là `{"role": ..., "content": ...}`. Với định dạng này loss chỉ tính trên phần completion (mặc định `completion_only_loss=None`), còn với dữ liệu `messages` phải bật `assistant_only_loss=True` [W69] (bài giảng, mục 3.5, 3.7).
- `kiem_tra_mau(mau)`: trả **danh sách mã lỗi** (rỗng = hợp lệ), mỗi mã tối đa một lần, khoá thừa được bỏ qua, không sửa đầu vào. Bộ mã là quy ước của bài này:

  | Mã | Khi nào |
  |---|---|
  | `SAI_KIEU` | bản ghi không phải dict (khi đó trả đúng `["SAI_KIEU"]`); `prompt`/`completion` không phải list; tin nhắn không phải dict; `content` không phải chuỗi |
  | `THIEU_KHOA` | thiếu `prompt` hoặc `completion`; tin nhắn thiếu `role` hoặc `content` |
  | `VAI_TRO` | `role` ngoài `system`, `user`, `assistant`; tin nhắn `system` không đứng đầu `prompt` |
  | `NOI_DUNG_RONG` | `content` rỗng hoặc chỉ có khoảng trắng |
  | `CUOI_PROMPT` | `prompt` rỗng hoặc tin nhắn cuối của `prompt` không phải `user` |
  | `COMPLETION` | `completion` không gồm đúng 1 tin nhắn có `role` là `assistant` |

  **Quy tắc xét** (test so khớp đúng tập mã của từng bản ghi, nên phải theo đúng quy tắc này). Nguyên tắc chung: *một kiểm tra chỉ chạy khi giá trị nó đọc có mặt và đúng kiểu*. Nếu giá trị đó thiếu hoặc sai kiểu thì chỉ ghi `THIEU_KHOA` hoặc `SAI_KIEU`, các kiểm tra phụ thuộc vào giá trị đó bị bỏ qua; các kiểm tra không phụ thuộc vẫn chạy đủ (không dừng ở lỗi đầu tiên, trừ bước 1).
  1. Bản ghi không phải dict → trả đúng `["SAI_KIEU"]`, dừng.
  2. `prompt`: thiếu khoá → `THIEU_KHOA`; không phải list → `SAI_KIEU`. Trong hai trường hợp này **không** xét `CUOI_PROMPT` và không xét tin nhắn nào của `prompt`. (a) Là list rỗng → `CUOI_PROMPT`. Là list không rỗng: (b) xét từng tin nhắn theo bước 4; (c) tin nhắn từ vị trí thứ 2 trở đi có `role` là `system` → `VAI_TRO`; (d) tin nhắn cuối là dict có khoá `role` và `role` khác `user` → `CUOI_PROMPT`. Tin nhắn cuối không phải dict hoặc thiếu `role` thì bỏ qua (d).
  3. `completion`: thiếu khoá → `THIEU_KHOA`; không phải list → `SAI_KIEU`. Trong hai trường hợp này **không** xét `COMPLETION`. Là list: (a) xét từng tin nhắn theo bước 4; (b) số tin nhắn khác 1, kể cả list rỗng → `COMPLETION`; (c) đúng 1 tin nhắn, là dict có khoá `role` và `role` khác `assistant` → `COMPLETION`. Tin nhắn duy nhất không phải dict hoặc thiếu `role` thì bỏ qua (c).
  4. Một tin nhắn: không phải dict → `SAI_KIEU`, không xét gì thêm ở tin nhắn đó. Là dict: thiếu `role` và/hoặc `content` → `THIEU_KHOA`; khoá nào có mặt vẫn được xét: `role` có mặt mà ngoài 3 giá trị hợp lệ → `VAI_TRO`; `content` có mặt mà không phải chuỗi → `SAI_KIEU`; `content` là chuỗi rỗng hoặc chỉ khoảng trắng → `NOI_DUNG_RONG`.

  Thứ tự các mã trong danh sách **không** được chấm (test so sánh theo tập); nên giữ thứ tự phát hiện theo các bước trên. Ví dụ biên (dữ liệu giả lập, khác tệp `du_lieu/`; các dòng này được kiểm trong `test_kiem_tra_mau_bang_quy_tac_readme`):

  | Bản ghi (một dòng JSONL) | Tập mã kỳ vọng | Lý do |
  |---|---|---|
  | `{"prompt": [{"role": "user", "content": "Hỏi"}]}` | `THIEU_KHOA` | thiếu `completion`: không xét `COMPLETION` (bước 3) |
  | `{"completion": [{"role": "assistant", "content": "Đáp"}]}` | `THIEU_KHOA` | thiếu `prompt`: không xét `CUOI_PROMPT` (bước 2) |
  | `{"prompt": "Hỏi", "completion": "Đáp"}` | `SAI_KIEU` | cả hai sai kiểu: không xét `CUOI_PROMPT`, `COMPLETION` |
  | `{"prompt": {"role": "user", "content": "Hỏi"}, "completion": []}` | `SAI_KIEU`, `COMPLETION` | `prompt` là dict, không phải list; `completion` rỗng (3b) |
  | `{"prompt": [], "completion": [{"role": "assistant", "content": "Đáp"}]}` | `CUOI_PROMPT` | `prompt` rỗng |
  | `{"prompt": [{"role": "system", "content": "Trợ lý."}], "completion": [{"role": "assistant", "content": "Đáp"}]}` | `CUOI_PROMPT` | `system` đứng đầu là hợp lệ, nhưng tin nhắn cuối không phải `user` |
  | `{"prompt": ["Hỏi"], "completion": [{"role": "assistant", "content": "Đáp"}]}` | `SAI_KIEU` | tin nhắn cuối không phải dict: bỏ qua (2d) |
  | `{"prompt": [{"content": "Hỏi"}], "completion": [{"role": "assistant"}]}` | `THIEU_KHOA` | tin nhắn cuối thiếu `role`: bỏ qua (2d); `completion` thiếu `content` nhưng `role` đúng |
  | `{"prompt": [{"role": "user", "content": "Hỏi"}], "completion": [{"role": "user"}]}` | `THIEU_KHOA`, `COMPLETION` | thiếu `content`, nhưng `role` có mặt nên vẫn xét (3c) |
  | `{"prompt": [{"role": "khach", "content": " "}], "completion": [{"role": "assistant", "content": 7}]}` | `VAI_TRO`, `NOI_DUNG_RONG`, `CUOI_PROMPT`, `SAI_KIEU` | các kiểm tra độc lập đều chạy |
  | `{"prompt": [{"role": "user", "content": "Hỏi"}], "completion": [{"role": "assistant", "content": "Đáp"}, "Thêm"]}` | `SAI_KIEU`, `COMPLETION` | phần tử thứ 2 không phải dict; `completion` có 2 phần tử (3b) |
  | `[{"role": "user", "content": "Hỏi"}]` | `SAI_KIEU` | bản ghi là list (bước 1) |
  | `{"prompt": [{"role": "user", "content": "Hỏi"}], "completion": [{"role": "assistant", "content": "Đáp"}], "id": 5}` | (rỗng) | khoá thừa `id` được bỏ qua |
- `doc_jsonl(van_ban)`: đọc từng dòng bằng `json.loads`; dòng không phải JSON hợp lệ gây `json.JSONDecodeError` [W51] và được ghi mã `JSON_LOI`. Trả `(hop_le, loi)`: `hop_le` là danh sách bản ghi hợp lệ theo thứ tự; `loi` là danh sách `(số_dòng, [mã])` theo thứ tự dòng. Số dòng là dòng vật lý, đếm từ 1, tính cả dòng trống; dòng trống hoặc chỉ khoảng trắng bị bỏ qua. Bản ghi hợp lệ có câu `user` cuối **trùng** với một bản ghi hợp lệ trước đó sau khi chuẩn hoá bằng `chuan_hoa_cau_hoi` (NFC, `casefold`, gộp khoảng trắng; đã cài sẵn) ghi mã `TRUNG` và bị loại, bản đầu tiên được giữ. Thứ tự ưu tiên trên một dòng: `JSON_LOI` (dừng) → mã của `kiem_tra_mau` (nếu có thì dừng) → `TRUNG`. Vì vậy mỗi dòng lỗi chỉ mang `["JSON_LOI"]`, hoặc các mã của `kiem_tra_mau`, hoặc `["TRUNG"]`, không bao giờ trộn `TRUNG` với mã khác; `TRUNG` chỉ so với các bản ghi **hợp lệ** trước đó, dòng lỗi không "giữ chỗ" cho câu hỏi của nó. Chuẩn hoá NFC cần thiết vì cùng một chữ tiếng Việt có dấu có thể được lưu ở hai dạng Unicode: dạng dựng sẵn (NFC, ví dụ `ẻ` là một ký tự U+1EBB) hoặc dạng tách (NFD, `e` + dấu hỏi tổ hợp U+0309); hai chuỗi trông giống hệt nhau nhưng phép so sánh `==` cho `False`.
- `thong_ke(danh_sach_mau, nguong_ngan=20)`: với danh sách bản ghi hợp lệ, trả dict `so_mau`, `so_co_system` (số mẫu có tin nhắn đầu là `system`), `so_luot_prompt_tb` (số tin nhắn trung bình trong `prompt`), `ky_tu_completion_tb`, `ky_tu_completion_min`, `ky_tu_completion_max` (độ dài nội dung câu trả lời tính bằng ký tự, vì bài không dùng tokenizer), `so_completion_ngan` (số câu trả lời có độ dài **nhỏ hơn hẳn** `nguong_ngan` ký tự, tức `len < nguong_ngan`, câu dài đúng bằng ngưỡng không tính; để phát hiện câu trả lời cụt như dòng 3 của Ví dụ 5). Danh sách rỗng: `ValueError`.
- `chia_train_val(danh_sach_mau, ti_le_val=0.1, seed=42)`: trộn bằng `np.random.default_rng(seed)` rồi tách `(train, val)` với `n_val = max(1, round(ti_le_val * n))` (hàm `round` của Python); hướng dẫn Gemma chia 90/10 với `seed=42` [W16]. Cùng seed phải cho cùng kết quả; hai tập rời nhau và đủ phần tử; không sửa danh sách gốc. `ti_le_val` ngoài $(0; 1)$, $n < 2$ hoặc `n_val >= n`: `ValueError`.
- **Bộ 20 mẫu** (`bo_20_mau.jsonl`, nộp kèm): ít nhất 20 mẫu prompt-completion hội thoại cho đề tài đồ án dự kiến của bạn, qua `doc_jsonl` không có lỗi. Test `test_bo_20_mau_cua_sinh_vien_hop_le` đọc tệp này trong thư mục đang chấm, kiểm bằng một hàm kiểm tra độc lập viết sẵn trong `tests/` (không dùng mã của bạn: mọi dòng khác rỗng là JSON đúng định dạng, không trùng câu hỏi sau chuẩn hoá, ≥ 20 mẫu), rồi kiểm thêm `doc_jsonl` của bạn trên chính tệp đó cũng không báo lỗi. Yêu cầu nội dung (chấm ở tiêu chí C, không chấm tự động), theo quy trình mục 3.7 bài giảng: ≥ 3 nhóm tình huống, ≥ 2 mẫu từ chối (ngoài phạm vi hoặc yêu cầu lộ thông tin cá nhân), cùng loại câu hỏi trả lời cùng định dạng, **chỉ dùng dữ liệu giả lập hoặc đã ẩn danh** (đề cương mục 9). Chất lượng và tính nhất quán quan trọng hơn số lượng [W74][W66, mục 1]. Tệp mẫu trong khung có 1 dòng ví dụ, thay bằng dữ liệu của bạn.

Kiểm tay: `doc_jsonl` trên `du_lieu/chinh_sach_tour.jsonl` (24 dòng, 1 dòng trống) cho 12 bản ghi hợp lệ và 11 dòng lỗi. Trong 11 dòng lỗi có 2 dòng mang mã `TRUNG`: dòng 3 trùng câu hỏi của dòng 1 (chỉ khác hoa thường và khoảng trắng); dòng 17 trùng câu hỏi của dòng 2 (dòng 17 lưu ở dạng NFD, dấu tách thành ký tự tổ hợp, còn dòng 2 ở dạng dựng sẵn NFC, nên chỉ phát hiện được sau chuẩn hoá). Mã của từng dòng lỗi không cho sẵn vì là đáp án câu 4(a); dùng bảng ví dụ biên ở trên để đối chiếu cách hiểu quy tắc.

### Nhiệm vụ 4 (mở rộng, tuỳ chọn) — `tach_messages`, `kiem_tra_mau_uu_tien` *(CLO4 · Bloom 3)* — 7 test, không tính điểm
- `tach_messages(mau)`: chuyển bản ghi `{"messages": [...]}` (dạng language modeling hội thoại [W69]) thành prompt-completion: `completion` là tin nhắn cuối (phải là `assistant`), `prompt` là mọi tin nhắn trước nó. Kết quả phải qua `kiem_tra_mau`, nếu không ném `ValueError`; không sửa đầu vào.
- `kiem_tra_mau_uu_tien(mau)`: kiểm tra mẫu ưu tiên cho DPO gồm `prompt`, `chosen`, `rejected` ở dạng hội thoại [W70]: thiếu khoá → `THIEU_KHOA` (không phải dict → `["SAI_KIEU"]`); `prompt` với `chosen`, `prompt` với `rejected` lần lượt dùng luật của `kiem_tra_mau` (`chosen`/`rejected` đóng vai `completion`); nếu hợp lệ mà nội dung `chosen` và `rejected` giống nhau sau `chuan_hoa_cau_hoi` → `GIONG_NHAU`. Ví dụ hợp lệ: câu ở dòng 1 Ví dụ 5 làm `chosen`, đáp án cụt "Không mất phí." làm `rejected` (bài giảng, Ví dụ 5, nhận xét).

### Phần mở rộng — chạy SFT với QLoRA trên bộ 20 mẫu (không chấm, không bắt buộc)
`starter/mo_rong_qlora_sft.py` dựng lại mã minh hoạ mục 3.6 bài giảng: nạp `Qwen/Qwen2.5-0.5B-Instruct` ở 4-bit NF4 có DQ, `bnb_4bit_compute_dtype=torch.bfloat16` [W15][W71], LoRA `r=16`, `lora_alpha=32`, 7 lớp tuyến tính [W15][W16], `learning_rate=2.0e-4` (khoảng 10 lần fine-tune toàn phần theo TRL [W15]), chia 90/10 `seed=42` [W16]; in số tham số có `requires_grad` và `get_memory_footprint()` cạnh kết quả hàm của bạn. **Mã minh hoạ, chưa chạy trong phiên biên soạn** (máy biên soạn không có PyTorch/GPU); cần GPU hỗ trợ bitsandbytes 4-bit [W71]; tên tham số có thể khác giữa các phiên bản TRL/PEFT. Với 4-bit, chỉ các tham số bổ sung (adapter) được huấn luyện [W71]. 20 mẫu chỉ đủ để xem quy trình chạy, không đủ để kết luận về chất lượng; bài thực hành gốc dùng 100–200 mẫu [S01, Chương 3, Bài thực hành Chương 3].

### Phiếu phân tích (`phieu-phan-tich.md`, mẫu trong `starter/phieu-phan-tich.md`) — mỗi câu tối đa khoảng 10 dòng hoặc một bảng
Mọi số liệu ở câu 1–4 phải do hàm của bạn tính ra.
1. *(CLO4 · Bloom 3)* **Số tham số LoRA.** (a) Lập bảng số tham số và tỉ lệ % so với mô hình gốc (4 chữ số thập phân) cho Qwen2.5-0.5B-Instruct với `r` ∈ {8, 16, 32} và 3 mức `target_modules` của TRL: `q,v`; 4 lớp attention; 7 lớp [W15]. (b) Tính `lora_alpha/r` và `lora_alpha/sqrt(r)` cho (r=8, α=16), (r=32, α=16), (r=16, α=32). (c) Bạn Minh so sánh hai lần chạy `r=8` và `r=32`, cùng `lora_alpha=16`, rồi kết luận "r lớn kém hơn". Chỉ ra vì sao kết luận chưa đủ căn cứ [W68]. (d) Nếu có đầu ra notebook demo: đối chiếu số tham số huấn luyện in ra với hàm của bạn; giải thích chênh lệch nếu có.
2. *(CLO4 · Bloom 3)* **Bộ nhớ trọng số.** (a) Bảng bộ nhớ của Qwen2.5-0.5B (494.032.768 tham số) ở 5 chế độ và khi giữ embedding (136.134.656 tham số) ở 16-bit với `"4bit+hs"` và `"4bit+dq"`. (b) Làm lại cho một mô hình giả định $7 \times 10^9$ tham số ở `"bf16"`, `"4bit"`, `"4bit+dq"`; nhận xét với một GPU 16 GB. (c) Nếu có đầu ra notebook: so `get_memory_footprint()` với ước lượng. (d) Nêu hai lý do con số đo thực tế khác ước lượng [W66, mục 3][W71].
3. *(CLO4 · Bloom 3)* **Đọc log DPO.** Lô 4 mẫu (số liệu giả lập), log-xác suất:

   | Mẫu | $\log\pi_\theta(y_w)$ | $\log\pi_\theta(y_l)$ | $\log\pi_{\mathrm{ref}}(y_w)$ | $\log\pi_{\mathrm{ref}}(y_l)$ |
   |---|---|---|---|---|
   | 1 | −20 | −25 | −21 | −24 |
   | 2 | −30 | −28 | −31 | −27 |
   | 3 | −15 | −18 | −15 | −18 |
   | 4 | −40 | −55 | −42 | −50 |

   (a) Tính 5 chỉ số của cả lô với $\beta = 0{,}1$ và $\beta = 0{,}5$, và loss của từng mẫu với $\beta = 0{,}1$. (b) Ở mẫu 2, mô hình vẫn gán log-xác suất cho $y_l$ cao hơn $y_w$; vì sao `rewards/accuracies` của mẫu này vẫn bằng 1? (c) Mẫu 3 nói gì về trạng thái của mô hình? Nếu log huấn luyện đứng yên ở loss 0,693 thì nghĩa là gì [W67][W70]? (d) Vì sao không kết luận "$\beta = 0{,}5$ tốt hơn vì loss nhỏ hơn" [W67, mục 3][W70]?
4. *(CLO4 · Bloom 3)* **Dữ liệu chỉ dẫn.** (a) Chạy `doc_jsonl` trên `du_lieu/chinh_sach_tour.jsonl`; với mỗi dòng lỗi ghi mã và cách sửa (một dòng mỗi lỗi). Dòng 22 qua được kiểm tra máy; nó có vấn đề gì và hàm nào của bạn giúp phát hiện? (b) Bộ 20 mẫu của bạn: mô tả đề tài trong 1 câu; bảng nhóm tình huống (tên nhóm, số mẫu, 1 ví dụ câu hỏi), chỉ rõ các mẫu từ chối; dán kết quả `thong_ke` và số mẫu train/val của `chia_train_val(..., seed=42)`. (c) Viết 1 mẫu `prompt`/`chosen`/`rejected` (JSON) cho đề tài của bạn, trong đó `rejected` là một lỗi thật hay gặp; giải thích vì sao dữ liệu SFT không dùng thẳng cho DPO được [W70].
5. *(CLO4 · Bloom 4)* **Phân tích đánh đổi.** Trường Đại học Hải Đăng (giả lập) muốn trợ lý trả lời câu hỏi quy chế học vụ của sinh viên, luôn dẫn mã điều khoản (QC-xx), trả lời theo mẫu cố định và từ chối yêu cầu thông tin cá nhân; dữ liệu sinh viên không được gửi ra ngoài trường; quy chế được sửa vài điều mỗi năm học; nhà trường có một máy chủ với 1 GPU 16 GB; nhóm phát triển có 20 mẫu và có thể viết thêm tới khoảng 150 mẫu trong 2 tuần. So sánh 4 phương án: (A) prompt few-shot trên Qwen2.5-0.5B-Instruct chạy nội bộ; (B) QLoRA trên Qwen2.5-0.5B-Instruct (`r=16`, 7 lớp); (C) fine-tune toàn phần Qwen2.5-0.5B-Instruct; (D) QLoRA trên một mô hình khoảng 7B. Lập bảng theo 4 tiêu chí của CLO4 (chi phí và tài nguyên, bảo mật, độ trễ, chất lượng), dùng số liệu câu 1–2; nêu kết luận **có điều kiện** (bắt đầu bằng gì, khi nào chuyển phương án) và chỉ ra phần nào của yêu cầu nên giải bằng cách khác ngoài fine-tune [S01, Chương 3, Module 3.2][W65][W66][W74]. Ghi rõ chỗ nào là suy luận của bạn, chỗ nào cần đo (độ trễ đo ở Tuần 10).

## 4. Hướng dẫn thực hiện

### 4.1 Phân bổ thời gian
Buổi thực hành 100 phút theo kế hoạch mục 9 của bài giảng tuần 9. Lịch dưới đây là dự kiến, **chưa đo trên lớp**. Khác biệt so với bài giảng: mục 9 chỉ yêu cầu điền phiếu từ đầu ra notebook, chạy Ví dụ 5 và viết bộ 20 mẫu; bài này tách các phép tính của Ví dụ 2–5 thành hàm có test để có phần chấm tự động theo đề cương mục 7.3, và chuyển nhiệm vụ 2 (LoRA trên ma trận, bộ nhớ, DPO) về nhà.

| Thời gian (phút) | Hoạt động | Mốc cần đạt |
|---|---|---|
| 0–10 | Kiểm tra môi trường (`numpy`, `pytest`); chạy `LAB_TARGET=starter python -m pytest tests/test_lab09.py -q`; nhận đầu ra notebook demo (nếu có) | Thấy 33 test FAIL (32 do `NotImplementedError`, 1 do bộ 20 mẫu chưa đủ: `AssertionError`) |
| 10–35 | Giảng viên chiếu đầu ra notebook demo; sinh viên làm nhiệm vụ 1 (cải biên hàm của Ví dụ 2) và câu 1 phiếu | Các test nhiệm vụ 1 đạt; có bảng câu 1(a) |
| 35–50 | `kiem_tra_mau`, `doc_jsonl` (cải biên hàm của Ví dụ 5); chạy trên `du_lieu/chinh_sach_tour.jsonl`; câu 4(a) | Có danh sách 11 dòng lỗi |
| 50–85 | Viết bộ 20 mẫu cho đề tài đồ án; kiểm tra bằng `doc_jsonl`; `thong_ke`, `chia_train_val` | `test_bo_20_mau_cua_sinh_vien_hop_le` đạt |
| 85–95 | 2–3 nhóm trình bày nhanh 2 mẫu tốt và 1 mẫu đã loại | — |
| 95–100 | Ghi lại số test đạt, nhận việc về nhà | — |

**Phần làm ở nhà** (trước hạn nộp): nhiệm vụ 2 cho đủ 33/33 test bắt buộc; câu 2, 3, 4(b)(c), 5 của phiếu; nhiệm vụ 4 và phần mở rộng nếu muốn.

Ước lượng thời gian làm ở nhà (ước lượng của người biên soạn, **chưa đo** trên sinh viên; không tính nhiệm vụ 4 và phần mở rộng):

| Việc | Ước lượng |
|---|---|
| Nhiệm vụ 2 (4 hàm, 11 test) | 90–120 phút |
| Hoàn thiện nhiệm vụ 1, 3 và bộ 20 mẫu nếu chưa xong trên lớp | 30–60 phút |
| Phiếu câu 2 và câu 3 (chạy hàm, lập bảng, giải thích) | 40–60 phút |
| Phiếu câu 4(b)(c) | 20–30 phút |
| Phiếu câu 5 (bảng 4 phương án × 4 tiêu chí, kết luận có điều kiện) | 45–60 phút |
| **Tổng** | **khoảng 3,8–5,5 giờ** |

Đề cương dự kiến 90 giờ tự học cho 15 tuần, khoảng 6 giờ mỗi tuần (bảng Thông tin chung của đề cương; con số còn chờ quy chế giờ tự học của trường). Khối lượng trên nằm trong ngân sách một tuần nếu không có bài khác cùng hạn; xem câu hỏi 2 ở mục 8.

### 4.2 Các bước
1. **Lấy khung mã.** Sửa trực tiếp `starter/lab09.py`. Không đổi tên hàm, chữ ký, không thêm thư viện ngoài NumPy và thư viện chuẩn.
2. **Nhiệm vụ 1.** Đọc cấu hình bằng `json.load(open("../du_lieu/config_qwen2.5-0.5b-instruct.json", encoding="utf-8"))`. Viết `kich_thuoc_lop` trước, rồi dùng lại trong `so_tham_so_lora` và `tong_tham_so_mo_hinh`. Đối chiếu với bảng kết quả của Ví dụ 2.
3. **Nhiệm vụ 2.** Trong `lora_forward`, tính `A @ x` trước (vector $r$ chiều) rồi mới nhân `B`; viết hàm kiểm tra kích thước dùng chung cho hai hàm LoRA. Với `dpo_metrics`, đưa đầu vào về mảng bằng `np.atleast_1d` để xử lý cả số lẫn dãy. Đối chiếu Ví dụ 3, Ví dụ 4 và câu ôn tập 7.
4. **Nhiệm vụ 3.** Viết `kiem_tra_mau` theo đúng bước 1–4 của quy tắc xét ở mục 3 (bản ghi → `prompt` → `completion`, mỗi tin nhắn theo bước 4); trước mỗi kiểm tra, hỏi "giá trị mình sắp đọc có mặt và đúng kiểu chưa?". Chạy thử các dòng trong bảng ví dụ biên (`-k bang_quy_tac`) trước khi chạy trên tệp dữ liệu. Bỏ mã trùng bằng `list(dict.fromkeys(loi))`. Trong `doc_jsonl`, dùng `enumerate(van_ban.splitlines(), start=1)` để có số dòng vật lý.
5. **Kiểm tra bản của bạn** sau mỗi nhiệm vụ, từ thư mục bài lab:
   - Linux/macOS/Git Bash/Colab: `LAB_TARGET=starter python -m pytest tests/test_lab09.py -q`
   - PowerShell: `$env:LAB_TARGET="starter"; python -m pytest tests/test_lab09.py -q`
   - Một nhiệm vụ: thêm `-k lora`, `-k bo_nho`, `-k dpo`, `-k jsonl`, `-k chia`, ...

   Không chạy thiếu `LAB_TARGET=starter`, vì khi đó bộ test kiểm tra lời giải tham khảo.
6. **Bộ 20 mẫu.** Viết mỗi mẫu trên **một dòng** (JSONL không cho xuống dòng giữa bản ghi; xuống dòng trong câu trả lời viết `\n`). Có thể sinh bằng Python (`json.dumps(mau, ensure_ascii=False)`) để tránh lỗi cú pháp. Nếu dùng trợ lý AI để gợi ý mẫu, ghi rõ trong phiếu (đề cương mục 9).
7. **Nhiệm vụ 4 (tuỳ chọn):** `LAB_TARGET=starter python -m pytest tests/test_optional_lab09.py -q`.
8. **Phần mở rộng (tuỳ chọn, cần GPU):** chép `lab09.py`, `bo_20_mau.jsonl`, `mo_rong_qlora_sft.py` và thư mục `du_lieu/` lên môi trường có GPU, chạy `python mo_rong_qlora_sft.py bo_20_mau.jsonl` từ thư mục chứa `lab09.py`, chép đầu ra vào phụ lục phiếu.
9. **Phiếu phân tích.** Điền `phieu-phan-tich.md` theo mẫu.

## 5. Sản phẩm nộp
- `lab09.py`: 12 hàm bắt buộc đã hoàn thiện (2 hàm nhiệm vụ 4 là tuỳ chọn), giữ nguyên tên và chữ ký.
- `bo_20_mau.jsonl`: bộ ≥ 20 mẫu chỉ dẫn cho đề tài đồ án, qua `doc_jsonl` không lỗi.
- `phieu-phan-tich.md`: trả lời câu 1–5; phụ lục đầu ra phần mở rộng nếu có làm.
- Không nộp thư mục `tests/`.
- Cách nộp và hạn nộp: [Cần bổ sung tài liệu: giảng viên xác nhận cách nộp (file riêng hay nén `LAB09-<MaSV>.zip`) và hạn nộp].
- Tự kiểm tra trước khi nộp: `LAB_TARGET=starter python -m pytest tests/test_lab09.py -q` (mục tiêu 33/33).

## 6. Tiêu chí chấm (Rubric — tổng 10 điểm)

Theo đề cương mục 7.3, mỗi lab chấm 10 điểm: test tự động 60%, chất lượng mã và nhận xét 40%. Đề cương mục 5.1 ghi sản phẩm chấm được của tuần 9 là phiếu phân tích và bộ 20 mẫu chỉ dẫn. Bài này ghép hai yêu cầu như sau (cần giảng viên xác nhận, mục 8 "Câu hỏi cho giảng viên"): 60% là 33 test tự động, gồm 32 test cho 12 hàm (phép tính của Ví dụ 1–5 và quy tắc kiểm tra dữ liệu) và 1 test kiểm tra máy bộ 20 mẫu; 40% là chất lượng mã (B) và phiếu phân tích cùng chất lượng nội dung bộ 20 mẫu (C). CLO4 vẫn được đánh giá bằng tình huống (câu 5), không bằng kết quả huấn luyện. Thang chỉ tính phần bắt buộc; nhiệm vụ 4 và phần mở rộng không tính điểm. Tiêu chí A chấm theo **số test đạt trên 33 test bắt buộc**, thang theo dải (chấm theo dải hay theo tỉ lệ là câu hỏi 3 ở mục 8); phần trăm ở tiêu đề cột là tỉ lệ điểm của tiêu chí, không phải tỉ lệ test.

| Tiêu chí | Giỏi (100% điểm) | Khá (75% điểm) | Đạt (50% điểm) | Chưa đạt (0–25% điểm) | Điểm |
|---|---|---|---|---|---|
| **A. Tính đúng đắn** (33 test bắt buộc; 6,0 điểm) | 33/33 test đạt | 25–32 test đạt | 17–24 test đạt | 0–16 test đạt | 6,0 / 4,5 / 3,0 / 0–1,5 |
| **B. Chất lượng mã** (2,0 điểm) | Dùng lại `kich_thuoc_lop` thay vì chép công thức; không sửa đầu vào; loss DPO ổn định số; kiểm tra tham số sai bằng `ValueError`; chú thích rõ, ghi phần cải biên từ bài giảng | Đúng nhưng thiếu chú thích hoặc thiếu ghi nguồn cải biên | Chạy được nhưng có đoạn chép lặp, khó đọc, hoặc sửa đầu vào ở một hàm | Lỗi khi import hoặc không chạy được | 2,0 / 1,5 / 1,0 / 0–0,5 |
| **C. Phiếu phân tích và nội dung bộ 20 mẫu** (2,0 điểm) | Đủ 5 câu; số liệu câu 1–4 đúng và do mã tính; câu 3 giải thích đúng mẫu 2 và mẫu 3; câu 5 có bảng 4 phương án × 4 tiêu chí, dùng số liệu, kết luận có điều kiện và tách được phần nên giải bằng cách khác; bộ 20 mẫu có ≥ 3 nhóm, ≥ 2 mẫu từ chối, nhất quán định dạng, dữ liệu giả lập | Đủ 5 câu nhưng một câu thiếu căn cứ, hoặc bộ 20 mẫu thiếu một yêu cầu nội dung | Làm được 3–4 câu, hoặc câu 5 chỉ nêu kết luận không có số liệu, hoặc bộ 20 mẫu lặp một kiểu câu hỏi | Thiếu từ 3 câu trở lên, không nộp bộ 20 mẫu, hoặc dùng dữ liệu cá nhân thật | 2,0 / 1,5 / 1,0 / 0–0,5 |

Ghi chú:
- Tổng điểm = A + B + C, làm tròn đến 0,5.
- Câu 1(d) và 2(c) chỉ chấm khi lớp có đầu ra notebook demo; nếu không, câu 1–2 chấm trên các ý còn lại.
- Khi chấm tiêu chí A, giảng viên chạy `tests/test_lab09.py` với `LAB_TARGET` trỏ tới thư mục bài nộp. Test bộ 20 mẫu dùng hàm kiểm tra độc lập trong `tests/`, nên một `doc_jsonl` lỏng của sinh viên không làm tệp sai định dạng qua được; nội dung bộ 20 mẫu (nhóm tình huống, mẫu từ chối, tính nhất quán) chấm ở tiêu chí C.
- Đáp án và hướng dẫn chấm phiếu cho giảng viên: `solution/dap-an-phieu.md`; bộ 20 mẫu tham khảo: `solution/bo_20_mau.jsonl`. Thư mục `solution/` không phát cho sinh viên.

## 7. Tài liệu tham khảo
- [S01] Giáo trình "Làm chủ AI từ cơ bản đến nâng cao", Chương 3, Module 3.2; Bài thực hành Chương 3, Phần 2 và tiêu chí 2.
- [W15] TRL, "PEFT integration". [W16] Google, "Fine-Tune Gemma using Hugging Face Transformers and QLoRA". [W51] Python, `json`.
- [W65] Hu và cộng sự, LoRA (arXiv:2106.09685). [W66] Dettmers và cộng sự, QLoRA (arXiv:2305.14314). [W67] Rafailov và cộng sự, DPO (arXiv:2305.18290).
- [W68] PEFT, `LoraConfig`. [W69] TRL, "SFT Trainer". [W70] TRL, "DPO Trainer". [W71] Transformers, "bitsandbytes".
- [W72] `config.json` của `Qwen/Qwen2.5-0.5B-Instruct`. [W73] Model card `Qwen/Qwen2.5-0.5B-Instruct`. [W74] Zhou và cộng sự, LIMA (arXiv:2305.11206).
- URL và ngày truy cập: `sources/registry.json`; bài giảng tuần 9, mục 8.

## 8. Câu hỏi cho giảng viên
Các điểm dưới đây người biên soạn không tự quyết; bài đang dùng phương án ghi trong ngoặc.
1. **Trọng số phiếu phân tích.** Đề cương mục 5.1 và 7.2 coi phiếu phân tích đánh đổi là minh chứng CLO4 chính của tuần 9, nhưng ở đây phiếu (gồm câu 5, minh chứng Bloom 4 duy nhất) chỉ nằm trong tiêu chí C (2,0 điểm) cùng bộ 20 mẫu, còn 6,0 điểm dành cho test (phép tính Bloom 3). Giữ A 6,0 / B 2,0 / C 2,0 theo đề cương mục 7.3, hay tăng trọng số phiếu (ví dụ tách C thành phiếu 1,5 và bộ 20 mẫu 0,5, hoặc giảm A)? (Đang giữ A 6,0 / B 2,0 / C 2,0.)
2. **Khối lượng.** 12 hàm có test, bộ 20 mẫu và 5 câu phiếu có vượt mức "giảng viên chạy demo, sinh viên đọc, điền phiếu, chạy lại tuỳ chọn" của tuần 9 trong đề cương không? Phần ở nhà ước lượng khoảng 3,8–5,5 giờ (mục 4.1). (Đang giữ, nhiệm vụ 2 làm ở nhà.)
3. **Thang tiêu chí A theo dải hay theo tỉ lệ.** Theo dải (33/33 → 6,0; 25–32 → 4,5; ...) thì một test trượt mất 1,5 điểm; theo tỉ lệ $6{,}0 \times \text{số test đạt}/33$ (làm tròn 0,25) phân biệt mịn hơn. (Đang dùng theo dải như các lab trước.)
4. **Ba điểm còn thiếu tài liệu:** phiên bản `transformers`/`trl`/`peft`/`bitsandbytes` và GPU của lớp (mục 2); đầu ra đã lưu của notebook demo cho câu 1(d), 2(c) (mục 2); cách nộp và hạn nộp (mục 5).
