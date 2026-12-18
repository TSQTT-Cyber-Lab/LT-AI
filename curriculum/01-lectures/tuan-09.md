---
id: LEC-09
week: 9
title: "Bài giảng tuần 9: Tinh chỉnh LLM: LoRA/QLoRA, DPO (demo) và dữ liệu chỉ dẫn"
clos: [CLO4]
duration: "LT 2 giờ (100 phút) + TH 2 giờ (100 phút), quy ước 1 giờ = 1 tiết 50 phút"
sources: [S01, W15, W16, W51, W65, W66, W67, W68, W69, W70, W71, W72, W73, W74]
---

# Tuần 9 — Tinh chỉnh LLM: LoRA/QLoRA, DPO (demo) và dữ liệu chỉ dẫn

Ghi chú: tuần 5 đã giới thiệu hai giai đoạn huấn luyện LLM là pre-training và fine-tuning/alignment (xem Tuần 5, mục 3.4) [S01, Chương 2, Module 2.2]; tuần 6–7 điều khiển đầu ra **mà không đổi trọng số** (prompt, JSON, tham số giải mã). Tuần này là lần đầu học phần đổi trọng số mô hình. Theo quyết định của giảng viên ghi trong đề cương (mục 5.1), fine-tuning chỉ ở mức **demo**: giảng viên chạy notebook có sẵn, sinh viên đọc, điền phiếu phân tích, chạy lại nếu có điều kiện; CLO4 được đánh giá bằng tình huống, không bằng kết quả huấn luyện. Tuần 10 tiếp tục với LLM cục bộ (GGUF, LM Studio) và khung phân tích đánh đổi API – cục bộ – fine-tune đầy đủ (xem Tuần 10); tuần này chỉ dựng phần "fine-tune" của khung đó.

Quy ước trích dẫn: `[S01, Chương 3, Module 3.2]` trỏ tới giáo trình S01 (bản Markdown không có số trang). `[W15]`, `[W16]` đã có trong đề cương; `[W65]`–`[W74]` là bài báo gốc, tài liệu chính thức và tệp cấu hình mô hình, mở trang gốc qua WebFetch ngày 2026-12-18 (xem mục 8). [W16] đăng ký với URL `ai.google.dev`, nay chuyển hướng sang `gemma.ai/tuning/qlora/`; nội dung dẫn trong bài đọc ở trang mới. Tài liệu Hugging Face mở được ghi các bản khác nhau (TRL: liên kết API v1.16.0 ở [W15], v1.18.2 ở [W69], v1.20.0 ở [W70]; PEFT v0.22.0 ở [W68]; Transformers v5.23.0 ở [W71]), nên phiên bản thư viện cho notebook demo phải chốt khi biên soạn lab (mục 9). Máy biên soạn không có PyTorch: các khối mã dùng Python thuần hoặc NumPy (Ví dụ 1–5) **đã chạy** (Python 3.13, NumPy 2.5.3), kết quả chép nguyên văn; mã `peft`/`trl` ở mục 3.6 là **mã minh hoạ, chưa chạy trong phiên biên soạn**. Mọi số liệu nghiệp vụ trong ví dụ (công ty, chính sách, câu hỏi) là giả lập.

## 1. Mục tiêu bài học
Sau buổi học, sinh viên có thể:
- Giải thích khi nào doanh nghiệp cần mô hình ngôn ngữ chuyên ngành (DSLM) và đặt bài toán Hiệu năng – Chi phí – Độ phức tạp cho một tình huống cụ thể [S01, Chương 3, Module 3.2] — *CLO4, Bloom 2*
- Giải thích cơ chế LoRA ($h = W_0x + \frac{\alpha}{r}BAx$) và vai trò của `r`, `lora_alpha`, `target_modules` [W65][W68][W15] — *CLO4, Bloom 2*
- Tính số tham số huấn luyện của LoRA theo `r` và `target_modules` trên cấu hình thật của một mô hình mở, và tính tỉ lệ $\alpha/r$ [W65][W72][W73] — *CLO4, Bloom 3*
- Ước lượng bộ nhớ trọng số khi nạp mô hình ở 16-bit và 4-bit (có và không có Double Quantization), chỉ ra giới hạn của ước lượng [W66][W71] — *CLO4, Bloom 3*
- Đọc và giải thích cấu hình `SFTTrainer` (QLoRA) và `DPOTrainer` trong notebook demo; tính hàm mất mát DPO trên số liệu cho trước [W15][W67][W69][W70] — *CLO4, Bloom 3*
- Thiết kế và kiểm tra một bộ dữ liệu chỉ dẫn (Instruction Dataset) đúng định dạng cho SFT và dữ liệu ưu tiên cho DPO [S01, Chương 3, Module 3.2][W69][W70][W74] — *CLO4, Bloom 3*
- Phân tích đánh đổi giữa chỉ dùng prompt, LoRA/QLoRA và fine-tune toàn phần cho một bài toán doanh nghiệp, có lập luận bằng số liệu [S01, Chương 3, Module 3.2][W65][W66] — *CLO4, Bloom 4*

## 2. Kiến thức tiên quyết
- Pre-training và fine-tuning/alignment (xem Tuần 5, mục 3.4) [S01, Chương 2, Module 2.2].
- Kiến trúc Transformer, các phép chiếu Q, K, V trong self-attention (xem Tuần 5).
- Phép nhân ma trận và kích thước ma trận ($d \times r$ nhân $r \times k$ ra $d \times k$) (xem Tuần 1, NumPy).
- Vòng lặp huấn luyện, learning rate, optimizer (xem Tuần 4).
- Chat template với `role`/`content` và đọc JSON bằng `json.loads` (xem Tuần 6, Tuần 7).
- Logarit và hàm sigmoid $\sigma(z) = 1/(1+e^{-z})$ (xem Tuần 4) — dùng ở DPO.

## 3. Nội dung

### 3.1 Mô hình chuyên ngành (DSLM) và bài toán Hiệu năng – Chi phí – Độ phức tạp
> Định nghĩa: Mô hình ngôn ngữ chuyên biệt theo ngành (DSLM – Domain-Specific Language Model) xuất phát từ bài toán thực tế khi doanh nghiệp cần mô hình thấu hiểu sâu thuật ngữ và quy trình đặc thù (tài chính, y tế, pháp lý), đồng thời tối ưu chi phí suy luận (inference) và bảo mật dữ liệu nội bộ [S01, Chương 3, Module 3.2].

Giáo trình đặt việc chuẩn bị dữ liệu huấn luyện trong mục tiêu "cân bằng bài toán Hiệu năng – Chi phí – Độ phức tạp" [S01, Chương 3, Module 3.2]. Có thể hiểu bài toán này là chọn một nấc trên "thang can thiệp" sau; mỗi nấc trên tăng độ phức tạp và chi phí chuẩn bị so với nấc dưới:

| Nấc | Đổi gì | Đặc điểm có nguồn | Tuần |
|---|---|---|---|
| Prompt, few-shot, JSON | Không đổi trọng số | Điều khiển đầu ra bằng chỉ dẫn và ví dụ | Tuần 6–7 |
| RAG | Không đổi trọng số, bổ sung tài liệu khi hỏi | Trả lời có trích dẫn từ tài liệu nội bộ [S01, Chương 4, Module 4.1] | Tuần 11 |
| LoRA/QLoRA (PEFT) | Thêm một lượng nhỏ tham số, đóng băng mô hình gốc | Giảm hàng trăm lần số tham số cần cập nhật [S01, Chương 3, Module 3.2]; không thêm độ trễ suy luận khi gộp trọng số [W65] | Tuần 9 |
| Fine-tune toàn phần | Cập nhật mọi tham số | Mỗi tác vụ phải lưu một bộ tham số có kích thước bằng mô hình gốc, $\lvert\Delta\Phi\rvert = \lvert\Phi_0\rvert$ [W65, mục 2]; với GPT-3 175B cần khoảng 1,2 TB VRAM khi huấn luyện [W65, mục 4.2] | (không thực hành) |

Hai lưu ý trước khi chọn fine-tune:
- **Fine-tune dạy cách trả lời nhiều hơn là dạy tri thức mới.** Nhóm tác giả LIMA fine-tune mô hình LLaMa 65B chỉ với 1.000 cặp prompt–response chọn lọc kỹ và kết luận rằng hầu hết tri thức của LLM được học ở giai đoạn pre-training, chỉ cần ít dữ liệu chỉ dẫn để mô hình sinh đầu ra chất lượng cao [W74]. Suy luận của giảng viên: tri thức thay đổi thường xuyên (bảng giá, quy định mới) hợp với RAG (Tuần 11) hơn là huấn luyện lại; fine-tune hợp khi cần mô hình nói đúng thuật ngữ, đúng định dạng, đúng giọng văn một cách ổn định.
- **Bảo mật và chi phí chạy lâu dài** là lý do chính để doanh nghiệp tự vận hành DSLM [S01, Chương 3, Module 3.2]; câu tự luận 2 Chương 3 của S01 yêu cầu phân tích đúng đánh đổi này giữa API thương mại và fine-tune mô hình mã nguồn mở bằng LoRA/QLoRA trên hạ tầng nội bộ [S01, Chương 3, Câu hỏi ôn tập]. Phân tích đầy đủ (chi phí, bảo mật, độ trễ, chất lượng) làm ở Tuần 10.

### 3.2 LoRA: cập nhật hạng thấp
Giáo trình mô tả LoRA (Low-Rank Adaptation) là đóng băng toàn bộ trọng số gốc của mô hình lớn và chỉ huấn luyện các cặp ma trận phân rã hạng thấp bổ sung, giảm hàng trăm lần số tham số cần cập nhật [S01, Chương 3, Module 3.2]. Bài báo gốc của Hu và cộng sự viết cơ chế này cho một lớp tuyến tính có trọng số gốc $W_0 \in \mathbb{R}^{d \times k}$ [W65, mục 4.1, Eq. 3]:

$$
h = W_0 x + \Delta W x = W_0 x + B A x
$$

Trong đó: $x$ là vector đầu vào của lớp; $W_0$ bị đóng băng (không nhận gradient); $B \in \mathbb{R}^{d \times r}$ và $A \in \mathbb{R}^{r \times k}$ là hai ma trận được huấn luyện; hạng $r \ll \min(d, k)$. $A$ được khởi tạo ngẫu nhiên Gaussian, $B$ khởi tạo bằng 0, nên $\Delta W = BA = 0$ lúc bắt đầu, tức mô hình ban đầu cho đúng đầu ra như mô hình gốc [W65, mục 4.1]. Đầu ra của nhánh LoRA được nhân hệ số $\alpha / r$:

$$
h = W_0 x + \frac{\alpha}{r} B A x
$$

với $\alpha$ là hằng số; tác giả nhận xét chỉnh $\alpha$ gần như tương đương chỉnh learning rate, nên họ đặt $\alpha$ bằng giá trị $r$ thử đầu tiên và không tinh chỉnh thêm [W65, mục 4.1]. Thư viện PEFT dùng đúng hệ số `lora_alpha/r` làm mặc định; nếu bật `use_rslora=True` (Rank-Stabilized LoRA) thì hệ số đổi thành `lora_alpha/math.sqrt(r)` [W68].

**Số tham số huấn luyện.** Ma trận đầy đủ $\Delta W$ có $d \cdot k$ phần tử; LoRA chỉ cần

$$
N_{\text{LoRA}} = r\,(d + k)
$$

phần tử cho mỗi lớp được gắn adapter. Với mô hình có $L$ khối Transformer và tập lớp đích $\mathcal{M}$ (`target_modules`), tổng tham số huấn luyện là $N = L \sum_{m \in \mathcal{M}} r\,(d_m + k_m)$. Khi mọi lớp đích vuông kích thước $d_{\text{model}}$, công thức trở thành $\lvert\Theta\rvert = 2 \times \hat{L}_{\text{LoRA}} \times d_{\text{model}} \times r$ như bài báo, với $\hat{L}_{\text{LoRA}}$ là số ma trận được gắn LoRA [W65, mục 5.1]. Ví dụ: một lớp $4096 \times 4096$ có $16.777.216$ phần tử; LoRA $r = 8$ cần $8 \times (4096 + 4096) = 65.536$, ít hơn 256 lần (Ví dụ 1 có mã kiểm tra).

**Không thêm độ trễ khi suy luận.** Sau huấn luyện có thể tính và lưu $W = W_0 + BA$ rồi suy luận như bình thường [W65, mục 4.1], nên LoRA không thêm độ trễ suy luận, khác với adapter kiểu chèn lớp [W65]. Trong PEFT, việc gộp làm bằng `merge_and_unload()`; hàm này **không** sửa tại chỗ, phải gán kết quả trả về cho một biến [W68].

**Lợi ích và giới hạn đo được trong bài báo** (GPT-3 175B) [W65]:
- Giảm số tham số huấn luyện 10.000 lần và bộ nhớ GPU 3 lần so với fine-tune toàn phần bằng Adam [W65, tóm tắt].
- VRAM khi huấn luyện giảm từ 1,2 TB xuống 350 GB; giảm tới 2/3 khi $r \ll d_{\text{model}}$ vì không phải lưu trạng thái optimizer cho tham số đóng băng; checkpoint giảm từ 350 GB xuống 35 MB với $r = 4$ trên phép chiếu query và value [W65, mục 4.2].
- Giới hạn: khó gộp trong cùng một lượt forward các đầu vào thuộc nhiều tác vụ có $A$, $B$ khác nhau [W65, mục 4.2].

```mermaid
flowchart LR
  X["Đầu vào x (k chiều)"] --> W0["W0: d x k, đóng băng"]
  X --> A["A: r x k, huấn luyện"]
  A --> B["B: d x r, huấn luyện, khởi tạo 0"]
  B --> S["Nhân alpha / r"]
  W0 --> P(("+"))
  S --> P
  P --> H["Đầu ra h (d chiều)"]
  P -. "sau huấn luyện: gộp W = W0 + (alpha/r)BA" .-> M["Một ma trận duy nhất, suy luận như mô hình gốc"]
```

### 3.3 Ba tham số cấu hình chính: `r`, `lora_alpha`, `target_modules`
Tiêu chí chấm của bài thực hành Chương 3 yêu cầu "cấu hình đúng tham số LoRA (r, lora_alpha, target_modules)" [S01, Chương 3, Bài thực hành Chương 3]. Các tài liệu chính thức mô tả như sau.

**`r` (hạng).** Trong PEFT, `r` là "Lora attention dimension (the rank)", mặc định 8 [W68]. Tài liệu TRL liệt kê giá trị thường dùng 8, 16, 32, 64 và nói hạng cao hơn thì nhiều tham số hơn nhưng *có thể* tốt hơn [W15]. Bài báo LoRA cho thấy trên GPT-3 175B, hạng nhỏ tới $r = 1$ đã đủ khi gắn LoRA đồng thời vào $W_q$ và $W_v$ (WikiSQL, MultiNLI), còn nếu chỉ gắn vào $W_q$ thì cần hạng lớn hơn [W65, mục 7.2]. Hai nguồn không mâu thuẫn: hạng phù hợp phụ thuộc mô hình, tác vụ và lớp được gắn; không có quy tắc "càng lớn càng tốt".

**`lora_alpha` (hệ số co giãn).** PEFT mô tả là "The alpha parameter for Lora scaling", mặc định 8 [W68]; hệ số thực áp lên nhánh LoRA là `lora_alpha/r` (mục 3.2) [W68]. Tài liệu TRL viết `lora_alpha` "typically 2x the rank" [W15], hướng dẫn QLoRA của Gemma dùng `r=16`, `lora_alpha=32` [W16]; nhưng chính ví dụ mã trong tài liệu TRL lại dùng `r=32`, `lora_alpha=16` [W15]. Điều cần nhớ: **đổi `r` mà giữ nguyên `lora_alpha` là đổi luôn hệ số co giãn** (bảng ở Ví dụ 2), nên khi so sánh nhiều giá trị `r` phải ghi rõ đã giữ cố định `lora_alpha` hay tỉ lệ $\alpha/r$.

**`target_modules` (lớp đích).** PEFT: nếu không chỉ định, lớp đích được chọn theo kiến trúc mô hình (kiến trúc lạ thì báo lỗi, phải chỉ định tay); giá trị `"all-linear"` chọn mọi lớp Linear/Conv1D, trừ lớp đầu ra [W68]. Tài liệu TRL gợi ý ba mức với mô hình kiểu Llama/Qwen [W15]:
- `["q_proj", "v_proj"]`: query và value của attention, tiết kiệm bộ nhớ;
- `["q_proj", "k_proj", "v_proj", "o_proj"]`: mọi phép chiếu attention;
- thêm `"gate_proj", "up_proj", "down_proj"`: mọi lớp tuyến tính.

Bài báo LoRA chỉ gắn vào trọng số attention và đóng băng khối MLP [W65, mục 4.2]; với ngân sách 18 triệu tham số trên GPT-3 175B, gắn vào cả $W_q$ và $W_v$ cho kết quả tốt nhất trong các phương án thử [W65, mục 7.1]. Bài báo QLoRA thì báo cáo cần gắn LoRA trên **mọi lớp tuyến tính** của khối Transformer mới đạt hiệu năng ngang fine-tune toàn phần [W66, mục 4]. Hai kết quả đo ở bối cảnh khác nhau (mô hình, tác vụ, ngân sách tham số), nên trong notebook demo giảng viên cho xem cả hai mức và sinh viên so số tham số (Ví dụ 2).

Hai tham số phụ hay gặp: `lora_dropout` (xác suất dropout của lớp LoRA, mặc định 0,0 trong PEFT [W68]; TRL gợi ý 0,05–0,1 [W15]) và `modules_to_save` (danh sách lớp ngoài adapter được huấn luyện đầy đủ và lưu vào checkpoint, ví dụ `embed_tokens`, `lm_head`) [W15][W68].

**Learning rate.** Vì số tham số huấn luyện ít hơn nhiều, tài liệu TRL khuyên learning rate cao hơn khoảng 10 lần so với fine-tune toàn phần: SFT `2.0e-5` → `2.0e-4`, DPO `5.0e-7` → `5.0e-6` [W15]. Các trang khác của TRL đưa giá trị gần đúng khác (≈`1e-4` cho SFT với adapter [W69], `1e-5` cho DPO với adapter [W70]); đây là điểm khởi đầu, không phải giá trị tối ưu.

### 3.4 QLoRA: lượng tử hoá 4-bit kết hợp LoRA
Giáo trình: QLoRA kết hợp lượng tử hoá mô hình gốc xuống độ chính xác 4-bit với LoRA, cho phép fine-tune mô hình hàng tỷ tham số trên GPU tiêu chuẩn [S01, Chương 3, Module 3.2]. Bài báo gốc của Dettmers và cộng sự báo cáo QLoRA giảm bộ nhớ đủ để fine-tune mô hình 65B trên **một** GPU 48 GB mà vẫn giữ hiệu năng của fine-tune 16-bit; bộ nhớ GPU cần cho mô hình 65B giảm từ hơn 780 GB xuống dưới 48 GB [W66, tóm tắt; mục 1].

Ba kỹ thuật của QLoRA [W66, tóm tắt]:
1. **4-bit NormalFloat (NF4)**: kiểu dữ liệu 4-bit tối ưu về mặt lý thuyết thông tin cho trọng số có phân phối chuẩn.
2. **Double Quantization (DQ)**: lượng tử hoá cả các hằng số lượng tử hoá để giảm thêm bộ nhớ.
3. **Paged Optimizers**: quản lý các đợt tăng vọt bộ nhớ.

QLoRA có một kiểu dữ liệu **lưu trữ** độ chính xác thấp (thường 4-bit) và một kiểu dữ liệu **tính toán** (thường BFloat16) [W66, mục 3]: trọng số lưu ở 4-bit, khi tính được giải lượng tử về BF16; chỉ nhánh LoRA nhận gradient. Tài liệu Transformers nói rõ: huấn luyện 8-bit và 4-bit chỉ hỗ trợ huấn luyện các tham số *bổ sung* [W71] — không thể fine-tune toàn phần một mô hình đã nạp ở 4-bit.

**Chi phí của hằng số lượng tử hoá.** Mỗi khối 64 trọng số cần một hằng số 32-bit, tức thêm trung bình $32/64 = 0{,}5$ bit/tham số; DQ lượng tử hoá các hằng số này xuống 8-bit (khối 256) và giảm phần thêm xuống [W66, mục 3]

$$
\frac{8}{64} + \frac{32}{64 \cdot 256} = 0{,}127 \text{ bit/tham số}
$$

tức tiết kiệm $0{,}5 - 0{,}127 = 0{,}373$ bit/tham số, khoảng 3 GB với mô hình 65B [W66, mục 1; mục 3]. Tài liệu Transformers làm tròn thành "khoảng 0,4 bit/tham số" [W71], TRL viết "~0.4 bits per parameter" [W15].

**Ước lượng bộ nhớ trọng số.** Với $N$ tham số lưu ở $b$ bit/tham số:

$$
M \approx \frac{N \cdot b}{8} \text{ byte}
$$

Trong đó $b = 16$ với BF16/FP16, $b = 4 + 0{,}5$ với 4-bit có hằng số, $b = 4 + 0{,}127$ khi bật DQ. Đây là bộ nhớ **trọng số**, chưa gồm các thành phần khác khi huấn luyện; con số thật phải đo, ví dụ bằng `model.get_memory_footprint()` [W71]. Hướng dẫn QLoRA của Gemma đưa một đối chiếu thực tế: với Gemma 4 31B, LoRA thường (trọng số đóng băng ở BF16, 2 byte mỗi trọng số) cần khoảng 60 GB trước khi bắt đầu huấn luyện; với mô hình 26B A4B, QLoRA 4-bit cần khoảng 21 GB VRAM so với khoảng 56 GB của LoRA 16-bit [W16].

**Cấu hình trong mã.** Bốn tham số của `BitsAndBytesConfig` dùng cho QLoRA [W15][W71]:

| Tham số | Giá trị cho QLoRA | Ý nghĩa (nguồn) |
|---|---|---|
| `load_in_4bit` | `True` | Nạp mô hình ở 4-bit [W71] |
| `bnb_4bit_quant_type` | `"nf4"` | NF4 từ bài QLoRA, nên dùng khi huấn luyện mô hình 4-bit; lựa chọn khác là `"fp4"` [W15][W71] |
| `bnb_4bit_compute_dtype` | `torch.bfloat16` | Kiểu tính toán; mặc định float32, đổi sang BF16 để nhanh và ổn định hơn [W15][W71] |
| `bnb_4bit_use_double_quant` | `True` | Lượng tử hoá lồng (DQ), tiết kiệm thêm khoảng 0,4 bit/tham số [W15][W71] |

Phần cứng: bitsandbytes hỗ trợ GPU NVIDIA (CUDA 11.8–13.0; NF4/FP4 cần thế hệ Pascal trở lên), Intel XPU, Intel Gaudi và CPU [W71]. Đề cương không giả định GPU cố định cho lớp (mục 9), nên notebook demo được chạy sẵn và lưu đầu ra.

### 3.5 SFT và DPO: hai bước tinh chỉnh
```mermaid
flowchart LR
  PT["Mô hình đã pre-train / instruct"] --> SFT["SFT: học từ cặp prompt - completion (SFTTrainer)"]
  D1["Instruction Dataset"] --> SFT
  SFT --> DPO["DPO: học từ cặp chosen / rejected (DPOTrainer)"]
  D2["Preference Dataset"] --> DPO
  SFT -. "pi_ref = pi_SFT" .-> DPO
  DPO --> OUT["Adapter LoRA; gộp vào mô hình nếu cần"]
```

**SFT (Supervised Fine-Tuning)** huấn luyện mô hình bắt chước câu trả lời mẫu. `SFTTrainer` của TRL nhận dữ liệu dạng *language modeling* (chỉ có văn bản) hoặc *prompt-completion*, ở định dạng chuẩn hoặc hội thoại (danh sách `messages` có `role`/`content`); với dữ liệu hội thoại, trainer tự áp chat template [W69]. Bốn dạng bản ghi [W69]:

```python
{"text": "The sky is blue."}                                            # language modeling, chuẩn
{"messages": [{"role": "user", "content": "What color is the sky?"},
              {"role": "assistant", "content": "It is blue."}]}        # language modeling, hội thoại
{"prompt": "The sky is", "completion": " blue."}                        # prompt-completion, chuẩn
{"prompt": [{"role": "user", "content": "What color is the sky?"}],
 "completion": [{"role": "assistant", "content": "It is blue."}]}      # prompt-completion, hội thoại
```

Hàm mất mát tính trên phần nào là điểm hay nhầm: `completion_only_loss` mặc định `None`, nghĩa là với dữ liệu prompt-completion, loss chỉ tính trên phần completion; với dữ liệu language modeling, loss tính trên cả chuỗi. Muốn chỉ học trên câu của trợ lý trong dữ liệu `messages` thì phải bật `assistant_only_loss=True` (mặc định `False`) [W69]. Vì vậy bài này chọn định dạng **prompt-completion hội thoại** cho bộ dữ liệu chỉ dẫn (mục 3.7).

**DPO (Direct Preference Optimization)** học từ *sở thích*: với cùng một prompt $x$, câu được ưa thích $y_w$ (chosen) và câu không được ưa thích $y_l$ (rejected). Phương pháp truyền thống RLHF tối đa hoá phần thưởng của một reward model có ràng buộc KL với mô hình tham chiếu [W67, mục 3, Eq. 3]:

$$
\max_{\pi_\theta}\; \mathbb{E}_{x \sim \mathcal{D},\, y \sim \pi_\theta(y \mid x)}\big[r_\phi(x, y)\big] - \beta\, \mathbb{D}_{\mathrm{KL}}\big[\pi_\theta(y \mid x)\,\|\,\pi_{\mathrm{ref}}(y \mid x)\big]
$$

trong đó $\beta$ điều khiển mức lệch khỏi mô hình tham chiếu $\pi_{\mathrm{ref}}$ [W67, mục 3]. Rafailov và cộng sự nhận xét RLHF là quy trình phức tạp và thường không ổn định; DPO giải cùng bài toán chỉ bằng một hàm mất mát phân loại đơn giản, không cần lấy mẫu từ mô hình trong lúc fine-tune [W67, tóm tắt]:

$$
\mathcal{L}_{\mathrm{DPO}}(\pi_\theta; \pi_{\mathrm{ref}}) = -\,\mathbb{E}_{(x, y_w, y_l) \sim \mathcal{D}}\left[\log \sigma\!\left(\beta \log \frac{\pi_\theta(y_w \mid x)}{\pi_{\mathrm{ref}}(y_w \mid x)} - \beta \log \frac{\pi_\theta(y_l \mid x)}{\pi_{\mathrm{ref}}(y_l \mid x)}\right)\right]
$$

Trong đó [W67, mục 4, Eq. 7; mục 5.1]: $\pi_\theta$ là mô hình đang huấn luyện; $\pi_{\mathrm{ref}}$ là mô hình tham chiếu, được khởi tạo bằng mô hình sau SFT khi có ($\pi_{\mathrm{ref}} = \pi_{\mathrm{SFT}}$); $\sigma$ là hàm sigmoid; $\hat r_\theta(x, y) = \beta \log \frac{\pi_\theta(y \mid x)}{\pi_{\mathrm{ref}}(y \mid x)}$ là **phần thưởng ngầm** do chính mô hình định nghĩa (tiêu đề bài báo: "mô hình ngôn ngữ của bạn thực chất là một reward model"). Hàm mất mát nhỏ khi phần thưởng ngầm của $y_w$ lớn hơn của $y_l$ (Ví dụ 4).

Trong TRL [W70]:
- Dữ liệu ưu tiên có ba trường `prompt`, `chosen`, `rejected` (khuyến nghị tách prompt tường minh), hỗ trợ định dạng hội thoại và tự áp chat template.
- `beta` mặc định 0,1; $\beta$ cao thì mô hình lệch ít khỏi mô hình tham chiếu.
- `ref_model=None` thì trainer dùng chính mô hình ở trạng thái trước khi DPO bắt đầu làm tham chiếu; `ref_model` truyền vào không được là `PeftModel`.
- `loss_type` mặc định `["sigmoid"]`, ứng với hàm mất mát ở trên.
- Các chỉ số ghi log: `rewards/chosen`, `rewards/rejected` (trung bình phần thưởng ngầm), `rewards/accuracies` (tỉ lệ mẫu có phần thưởng chosen cao hơn rejected), `rewards/margins` (chênh lệch trung bình).

### 3.6 Notebook demo: SFT với QLoRA, rồi DPO với LoRA (mã minh hoạ)
Notebook demo dựng theo mẫu trong tài liệu TRL [W15][W69][W70], hướng dẫn Gemma [W16] và tài liệu PEFT/Transformers [W68][W71]. Mô hình `Qwen/Qwen2.5-0.5B-Instruct` được giữ lại từ Tuần 7 để nối mạch và để Ví dụ 2 tính được số tham số trên cấu hình thật của nó [W72][W73]; các trang TRL dùng `Qwen/Qwen3-0.6B` [W69][W70]. Tệp `chinh_sach_tour.jsonl` là bộ dữ liệu giả lập dạng prompt-completion hội thoại (mục 3.7).

**Mã minh hoạ, chưa chạy trong phiên biên soạn** (máy biên soạn không có PyTorch; cần GPU hỗ trợ bitsandbytes 4-bit [W71]; tên tham số có thể thay đổi giữa các bản TRL/PEFT, chốt phiên bản khi biên soạn LAB-09):

```python
# ===== Bước 1: SFT với QLoRA =====
import torch
from datasets import load_dataset
from peft import LoraConfig
from transformers import BitsAndBytesConfig
from trl import SFTConfig, SFTTrainer

MODEL_ID = "Qwen/Qwen2.5-0.5B-Instruct"
ds = load_dataset("json", data_files="chinh_sach_tour.jsonl", split="train")
ds = ds.train_test_split(test_size=0.1, seed=42)          # chia 90/10 như hướng dẫn Gemma [W16]

bnb_config = BitsAndBytesConfig(                          # QLoRA [W15][W71]
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.bfloat16,
    bnb_4bit_use_double_quant=True,
)
peft_config = LoraConfig(                                 # [W15][W16][W68]
    r=16,
    lora_alpha=32,                                        # alpha/r = 2
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM",
    target_modules=["q_proj", "k_proj", "v_proj", "o_proj",
                    "gate_proj", "up_proj", "down_proj"], # 7 lớp tuyến tính: 8.798.208 tham số (Ví dụ 2)
)
sft_args = SFTConfig(
    output_dir="qwen05b-chinhsach-qlora",
    learning_rate=2.0e-4,                                 # ~10 lần fine-tune toàn phần [W15]
    num_train_epochs=1,
    per_device_train_batch_size=2,
    gradient_accumulation_steps=8,
)
trainer = SFTTrainer(
    model=MODEL_ID,
    args=sft_args,
    train_dataset=ds["train"],
    eval_dataset=ds["test"],
    quantization_config=bnb_config,                       # [W15]
    peft_config=peft_config,
)
trainer.train()
trainer.save_model()                                      # chỉ lưu adapter LoRA (vài chục MB)

# ===== Bước 2: DPO tiếp tục trên adapter SFT =====
from peft import AutoPeftModelForCausalLM
from trl import DPOConfig, DPOTrainer

pref = load_dataset("json", data_files="uu_tien_tour.jsonl", split="train")   # prompt/chosen/rejected [W70]
model = AutoPeftModelForCausalLM.from_pretrained("qwen05b-chinhsach-qlora", is_trainable=True)  # [W70]
dpo_args = DPOConfig(output_dir="qwen05b-chinhsach-dpo", beta=0.1, learning_rate=5.0e-6)       # [W15][W70]
dpo_trainer = DPOTrainer(model=model, args=dpo_args, train_dataset=pref)   # ref_model=None: dùng mô hình trước DPO [W70]
dpo_trainer.train()

# ===== Bước 3 (tuỳ chọn): gộp adapter để triển khai =====
from transformers import AutoModelForCausalLM
from peft import PeftModel

base = AutoModelForCausalLM.from_pretrained(MODEL_ID, dtype=torch.bfloat16)   # nạp lại ở 16-bit, không 4-bit [W16]
merged = PeftModel.from_pretrained(base, "qwen05b-chinhsach-dpo").merge_and_unload()  # gán kết quả, không in-place [W68]
merged.save_pretrained("qwen05b-chinhsach-merged", safe_serialization=True, max_shard_size="2GB")  # [W16]
```

Chú thích để sinh viên đọc mã:
- Truyền `peft_config` khi đưa tên mô hình (bước 1); khi tiếp tục huấn luyện một adapter đã có thì tự nạp `PeftModel` và **không** truyền `peft_config` (bước 2), đúng như ví dụ của tài liệu DPO [W70].
- `quantization_config` dùng được với `SFTTrainer`, `DPOTrainer`, `GRPOTrainer`, `RLOOTrainer` [W15]; tài liệu DPO mô tả kết hợp nó với `peft_config` là huấn luyện QLoRA [W70]. Bước 2 trong mã minh hoạ nạp adapter mà không lượng tử hoá, để đơn giản.
- Hướng dẫn Gemma cảnh báo luôn nạp lại mô hình gốc ở BF16 hoặc FP16 trước khi gọi `merge_and_unload()` [W16].
- Kiểm tra số tham số huấn luyện ngay sau khi tạo trainer (ví dụ đếm `p.numel()` của các tham số có `requires_grad`) và đối chiếu với Ví dụ 2.

### 3.7 Thiết kế Instruction Dataset
Giáo trình đặt "thiết kế tập dữ liệu chỉ dẫn (Instruction Dataset) chất lượng cao" là bước chuẩn bị dữ liệu huấn luyện [S01, Chương 3, Module 3.2]; bài thực hành Chương 3 dùng tập hỏi–đáp chuyên ngành nhỏ 100–200 mẫu và chấm tiêu chí "định dạng dữ liệu huấn luyện chuẩn xác" [S01, Chương 3, Bài thực hành Chương 3]. Hai bằng chứng cho thấy chất lượng quan trọng hơn số lượng: LIMA dùng 1.000 mẫu chọn lọc kỹ [W74]; nhóm QLoRA ghi nhận chất lượng dữ liệu quan trọng hơn nhiều so với kích thước, khi bộ OASST1 9 nghìn mẫu cho kết quả tốt hơn bộ FLAN v2 450 nghìn mẫu (lấy mẫu con) [W66, mục 1]. Hướng dẫn QLoRA của Gemma dùng 1.000 prompt và chia 90/10 (`test_size=0.1`, `seed=42`) [W16].

Quy trình thiết kế đề xuất cho học phần (khung của giảng viên; các bước có căn cứ ghi nguồn):

| Bước | Việc cần làm | Căn cứ |
|---|---|---|
| 1. Phạm vi | Viết 1 câu mô tả hành vi muốn dạy (thuật ngữ, định dạng, giọng văn) và các tình huống phải từ chối | Fine-tune dạy cách trả lời, tri thức chủ yếu từ pre-training [W74] |
| 2. Định dạng | Dùng prompt-completion hội thoại để loss chỉ tính trên câu trả lời | [W69] |
| 3. Độ phủ | Chia nhóm tình huống (hỏi thông tin, hỏi so sánh, yêu cầu định dạng, câu ngoài phạm vi, yêu cầu lộ dữ liệu) và phân bổ mẫu cho từng nhóm | Khuyến nghị của giảng viên |
| 4. Nhất quán | Cùng câu hỏi phải cùng một đáp án và cùng định dạng; loại trùng lặp, mâu thuẫn | Khuyến nghị của giảng viên; chất lượng hơn số lượng [W66][W74] |
| 5. An toàn dữ liệu | Không dùng dữ liệu cá nhân thật; dùng dữ liệu giả lập hoặc đã ẩn danh | Quy định học phần (đề cương, mục 9) |
| 6. Kiểm tra máy | Mỗi dòng JSONL đọc được bằng `json.loads`; đủ khoá; đúng vai trò | [W51][W69] |
| 7. Chia tập | Giữ lại tập kiểm tra (ví dụ 10%) không dùng để huấn luyện | [W16] |
| 8. Dữ liệu ưu tiên (nếu làm DPO) | Mỗi mẫu có `prompt`, `chosen`, `rejected`; câu rejected là lỗi thật hay gặp (sai chính sách, sai định dạng, lộ dữ liệu) | [W70]; khuyến nghị của giảng viên |

## 4. Ví dụ minh hoạ

### Ví dụ 1 — LoRA tính tay trên ma trận 3×3 [W65, mục 4.1] (CLO4 · Bloom 3)
**Đề:** Một lớp tuyến tính có $W_0 = \begin{bmatrix}1&0&2\\0&1&1\\1&1&0\end{bmatrix}$, đầu vào $x = [1;\ 2;\ 3]$. Sau một số bước huấn luyện, LoRA hạng $r = 1$ có $B = [1;\ 0;\ 2]$ (cột), $A = [0{,}5;\ -1;\ 0]$ (hàng), `lora_alpha` $= 2$. (a) Tính $h$ theo hai cách: chạy riêng nhánh LoRA và gộp trọng số. (b) So số tham số. (c) Tính tỉ lệ giảm tham số cho các lớp $4096 \times 4096$, $896 \times 896$ và $896 \times 128$ với $r = 8$.

**Lời giải:**
- Bước 1: $W_0 x = [1 + 0 + 6;\ 0 + 2 + 3;\ 1 + 2 + 0] = [7;\ 5;\ 3]$.
- Bước 2: $Ax = 0{,}5 \cdot 1 - 1 \cdot 2 + 0 \cdot 3 = -1{,}5$; hệ số $\alpha/r = 2/1 = 2$; $\frac{\alpha}{r}B(Ax) = 2 \cdot [1;\ 0;\ 2] \cdot (-1{,}5) = [-3;\ 0;\ -6]$.
- Bước 3: $h = [7;\ 5;\ 3] + [-3;\ 0;\ -6] = [4;\ 5;\ -3]$.
- Bước 4 (gộp): $W = W_0 + 2BA = \begin{bmatrix}2&-2&2\\0&1&1\\3&-3&0\end{bmatrix}$, $Wx = [2 - 4 + 6;\ 0 + 2 + 3;\ 3 - 6 + 0] = [4;\ 5;\ -3]$, trùng bước 3.
- Bước 5: $W_0$ có $9$ phần tử; LoRA có $3 + 3 = 6$. Ở kích thước nhỏ này LoRA không tiết kiệm nhiều; lợi ích chỉ rõ khi $d, k \gg r$.
- Bước 6: $4096 \times 4096$: $16.777.216$ so với $8 \times 8192 = 65.536$, giảm 256 lần. $896 \times 896$ (`q_proj` của Qwen2.5-0.5B): $802.816$ so với $14.336$, giảm 56 lần. $896 \times 128$ (`v_proj`): $114.688$ so với $8.192$, giảm 14 lần.

Mã kiểm tra (đã chạy, kết quả chép nguyên văn):

```python
import numpy as np
np.set_printoptions(precision=4, suppress=True)
W0 = np.array([[1., 0., 2.],
               [0., 1., 1.],
               [1., 1., 0.]])
B = np.array([[1.], [0.], [2.]])      # d x r (r=1); thực tế B khởi tạo 0, ở đây là B sau một số bước huấn luyện
A = np.array([[0.5, -1., 0.]])        # r x k
alpha, r = 2, 1
x = np.array([1., 2., 3.])
scale = alpha / r
h_tach = W0 @ x + scale * (B @ (A @ x))   # chạy riêng nhánh LoRA
W_gop = W0 + scale * (B @ A)               # gộp khi triển khai
h_gop = W_gop @ x
print("W0 x      =", W0 @ x)
print("A x       =", A @ x)
print("dW x      =", scale * (B @ (A @ x)))
print("h (tách)  =", h_tach)
print("W gộp     =\n", W_gop)
print("h (gộp)   =", h_gop, "bằng nhau:", np.allclose(h_tach, h_gop))
print("tham số: full", W0.size, "| LoRA", B.size + A.size)
for d,k,rr in [(4096,4096,8),(896,896,8),(896,128,8)]:
    print(d,k,rr, d*k, rr*(d+k), d*k/(rr*(d+k)))
```

```text
W0 x      = [7. 5. 3.]
A x       = [-1.5]
dW x      = [-3.  0. -6.]
h (tách)  = [ 4.  5. -3.]
W gộp     =
 [[ 2. -2.  2.]
 [ 0.  1.  1.]
 [ 3. -3.  0.]]
h (gộp)   = [ 4.  5. -3.] bằng nhau: True
tham số: full 9 | LoRA 6
4096 4096 8 16777216 65536 256.0
896 896 8 802816 14336 56.0
896 128 8 114688 8192 14.0
```

**Nhận xét:** Hai cách tính cho cùng $h$, minh hoạ vì sao LoRA không thêm độ trễ khi suy luận sau khi gộp [W65, mục 4.1]. Tỉ lệ giảm phụ thuộc kích thước lớp: lớp càng "gầy" ($k$ nhỏ như `v_proj`) thì tiết kiệm càng ít. Nếu $B$ vẫn bằng 0 (lúc khởi tạo) thì $h = W_0x$, đúng ý "mô hình ban đầu không đổi" [W65, mục 4.1].

### Ví dụ 2 — Đếm tham số LoRA trên Qwen2.5-0.5B-Instruct theo `r` và `target_modules` [W72][W73][W15] (CLO4 · Bloom 3)
**Đề:** Tệp `config.json` của `Qwen/Qwen2.5-0.5B-Instruct` ghi `hidden_size` 896, `intermediate_size` 4864, `num_hidden_layers` 24, `num_attention_heads` 14, `num_key_value_heads` 2, `vocab_size` 151936, `tie_word_embeddings` true [W72]. (a) Kiểm tra tổng tham số với model card (0,49B; không tính embedding 0,36B [W73]). (b) Tính số tham số LoRA với $r \in \{8, 16\}$ cho ba mức `target_modules` của TRL [W15]. (c) Với các cặp (`r`, `lora_alpha`) xuất hiện trong tài liệu, tính hệ số $\alpha/r$.

**Lời giải:**
- Bước 1 (kích thước lớp): giả định bố cục chuẩn của multi-head attention, `head_dim` $= 896/14 = 64$. Model card ghi GQA với 14 head cho Q và 2 head cho KV [W73], nên `k_proj`, `v_proj` có đầu ra $2 \times 64 = 128$ chiều; `q_proj`, `o_proj` là $896 \times 896$; `gate_proj`, `up_proj` là $896 \to 4864$; `down_proj` là $4864 \to 896$.
- Bước 2 (một khối, `q,v`, $r = 8$): `q_proj` $8 \times (896 + 896) = 14.336$; `v_proj` $8 \times (896 + 128) = 8.192$; cộng $22.528$; nhân 24 khối được $540.672$.
- Bước 3: tính tương tự cho các mức còn lại bằng mã dưới.

Mã kiểm tra (đã chạy, kết quả chép nguyên văn):

```python
# Cấu hình Qwen2.5-0.5B-Instruct (config.json)
H, I, L, NH, NKV, V = 896, 4864, 24, 14, 2, 151936
HD = H // NH                 # head_dim = 896 / 14 = 64
KV = NKV * HD                # chiều đầu ra của k_proj, v_proj = 128

# Tổng tham số mô hình gốc (q,k,v có bias; embedding dùng chung với lm_head)
moi_lop = (H*H + H) + 2*(H*KV + KV) + H*H + 3*H*I + 2*H
TONG = V*H + L*moi_lop + H
print(f"Tổng tham số gốc: {TONG:,}  (không tính embedding: {TONG - V*H:,})")

# (d_in, d_out) của từng lớp tuyến tính trong một khối Transformer
SHAPE = {"q_proj": (H, H), "k_proj": (H, KV), "v_proj": (H, KV), "o_proj": (H, H),
         "gate_proj": (H, I), "up_proj": (H, I), "down_proj": (I, H)}

def so_tham_so_lora(r, modules):
    return L * sum(r * (SHAPE[m][0] + SHAPE[m][1]) for m in modules)

NHOM = {"q,v": ["q_proj", "v_proj"],
        "attention (4)": ["q_proj", "k_proj", "v_proj", "o_proj"],
        "all-linear (7)": list(SHAPE)}
for r in (8, 16):
    for ten, mods in NHOM.items():
        n = so_tham_so_lora(r, mods)
        print(f"r={r:>2} | {ten:<15} | {n:>10,} tham số | {100*n/TONG:.4f}% mô hình gốc")
```

```text
Tổng tham số gốc: 494,032,768  (không tính embedding: 357,898,112)
r= 8 | q,v             |    540,672 tham số | 0.1094% mô hình gốc
r= 8 | attention (4)   |  1,081,344 tham số | 0.2189% mô hình gốc
r= 8 | all-linear (7)  |  4,399,104 tham số | 0.8904% mô hình gốc
r=16 | q,v             |  1,081,344 tham số | 0.2189% mô hình gốc
r=16 | attention (4)   |  2,162,688 tham số | 0.4378% mô hình gốc
r=16 | all-linear (7)  |  8,798,208 tham số | 1.7809% mô hình gốc
```

Giả định khi đếm tổng: `q_proj`, `k_proj`, `v_proj` có bias, `o_proj` và ba lớp MLP không có bias, mỗi khối có 2 lớp chuẩn hoá (vector 896), embedding dùng chung với `lm_head`. Tổng $494.032.768 \approx 0{,}49$B và phần không tính embedding $357.898.112 \approx 0{,}36$B khớp model card [W73], nên các kích thước ở bước 1 đáng tin.

(c) Hệ số co giãn $\alpha/r$:

| Nguồn | `r` | `lora_alpha` | $\alpha/r$ | $\alpha/\sqrt{r}$ (nếu `use_rslora=True`) |
|---|---|---|---|---|
| Mặc định PEFT [W68] | 8 | 8 | 1 | 2,8284 |
| Ví dụ mã TRL [W15] | 32 | 16 | 0,5 | 2,8284 |
| Hướng dẫn Gemma [W16] | 16 | 32 | 2 | 8 |
| Quy tắc "alpha ≈ 2 lần r" [W15] áp cho $r = 8$ | 8 | 16 | 2 | 5,6569 |

**Nhận xét:** (1) Tăng `r` gấp đôi thì số tham số LoRA gấp đôi (cột `q,v`: 540.672 → 1.081.344), vì $N$ tỉ lệ thuận với $r$. (2) `q,v` với $r = 16$ có cùng số tham số với 4 lớp attention ở $r = 8$: cùng ngân sách có thể "dồn hạng" hoặc "rải lớp", đúng loại câu hỏi mà mục 7.1 của bài báo LoRA khảo sát [W65, mục 7.1]. (3) Tỉ lệ so với mô hình gốc của các cấu hình dưới 2%, tức giảm khoảng 56 đến 914 lần (494.032.768 / 8.798.208 ≈ 56; 494.032.768 / 540.672 ≈ 914), khớp mô tả "giảm hàng trăm lần" của giáo trình ở cấu hình nhỏ [S01, Chương 3, Module 3.2]; con số 10.000 lần của bài báo LoRA là trên GPT-3 175B với $r$ rất nhỏ [W65]. (4) Ví dụ mã TRL có $\alpha/r = 0{,}5$, ngược với quy tắc "2 lần" của chính trang đó [W15]: khi đọc notebook, luôn tính lại hệ số thực.

### Ví dụ 3 — Bộ nhớ trọng số ở 16-bit và 4-bit, có Double Quantization [W66, mục 1, mục 3][W71][W16] (CLO4 · Bloom 3)
**Đề:** (a) Ước lượng bộ nhớ trọng số của Qwen2.5-0.5B-Instruct (494.032.768 tham số, Ví dụ 2) ở BF16; ở 4-bit chưa tính hằng số; 4-bit cộng hằng số 0,5 bit/tham số; 4-bit có DQ. (b) Làm lại phép tính khi giả định lớp embedding (136.134.656 tham số) vẫn giữ 16-bit. (c) Với mô hình 7B, 31B, 65B: bộ nhớ BF16, 4-bit và phần tiết kiệm nhờ DQ; đối chiếu với các con số "khoảng 60 GB" của Gemma 31B [W16] và "khoảng 3 GB" của QLoRA 65B [W66].

**Lời giải:**
- Bước 1 (BF16): $M = 494.032.768 \times 16 / 8 = 988.065.536$ byte $\approx 0{,}9881$ GB (1 GB $= 10^9$ byte).
- Bước 2 (4-bit thuần): $\times 4/8$, được $0{,}2470$ GB, đúng 1/4 của BF16.
- Bước 3 (cộng hằng số): $b = 4{,}5$ bit, được $0{,}2779$ GB; bật DQ: $b = 4{,}127$ bit, được $0{,}2549$ GB [W66, mục 3].
- Bước 4 (giả định embedding 16-bit): $136.134.656 \times 2 + 357.898.112 \times 4{,}127/8$ byte $\approx 0{,}4569$ GB, gần gấp đôi bước 3: với mô hình nhỏ, embedding chiếm tỉ trọng lớn (khoảng 28% tham số) nên lớp nào thực sự được lượng tử hoá ảnh hưởng mạnh tới kết quả.
- Bước 5: tính cho 7B, 31B, 65B bằng mã dưới.

Mã kiểm tra (đã chạy, kết quả chép nguyên văn):

```python
TONG, EMB = 494_032_768, 136_134_656      # Qwen2.5-0.5B-Instruct (Ví dụ 2)
GB = 1e9

def gb(so_tham_so, bit_moi_tham_so):
    return so_tham_so * bit_moi_tham_so / 8 / GB

print(f"(a) bf16, 16 bit       : {gb(TONG, 16):.4f} GB")
print(f"(b) 4-bit, chưa hằng số: {gb(TONG, 4):.4f} GB")
print(f"(c) 4-bit + hằng số     : {gb(TONG, 4 + 32/64):.4f} GB")
dq = 8/64 + 32/(64*256)
print(f"(d) 4-bit + DQ ({dq:.4f} bit): {gb(TONG, 4 + dq):.4f} GB")
print(f"(e) giả định embedding giữ 16 bit, phần còn lại 4-bit + DQ: "
      f"{gb(EMB, 16) + gb(TONG - EMB, 4 + dq):.4f} GB")
for ten, n in [("7B", 7e9), ("31B", 31e9), ("65B", 65e9)]:
    print(f"{ten:>3}: bf16 {gb(n, 16):6.1f} GB | 4-bit {gb(n, 4):5.1f} GB | "
          f"DQ tiết kiệm {gb(n, 0.5 - dq):.2f} GB")
```

```text
(a) bf16, 16 bit       : 0.9881 GB
(b) 4-bit, chưa hằng số: 0.2470 GB
(c) 4-bit + hằng số     : 0.2779 GB
(d) 4-bit + DQ (0.1270 bit): 0.2549 GB
(e) giả định embedding giữ 16 bit, phần còn lại 4-bit + DQ: 0.4569 GB
 7B: bf16   14.0 GB | 4-bit   3.5 GB | DQ tiết kiệm 0.33 GB
31B: bf16   62.0 GB | 4-bit  15.5 GB | DQ tiết kiệm 1.45 GB
65B: bf16  130.0 GB | 4-bit  32.5 GB | DQ tiết kiệm 3.03 GB
```

**Nhận xét:** 31B ở BF16 cần $62$ GB chỉ cho trọng số, khớp "khoảng 60 GB trước khi bắt đầu huấn luyện" của hướng dẫn Gemma [W16]; DQ tiết kiệm $3{,}03$ GB với 65B, khớp "khoảng 3 GB" của bài QLoRA [W66, mục 1]. Trọng số 65B ở 4-bit ($32{,}5$ GB) vừa với một GPU 48 GB, phần còn lại dành cho adapter, trạng thái optimizer của adapter và các bộ nhớ khác khi huấn luyện (suy luận của giảng viên); QLoRA báo cáo tổng nhu cầu dưới 48 GB [W66, mục 1]. Các phép tính trên chỉ là **ước lượng trên giấy** cho phần trọng số; việc lớp nào thật sự được lượng tử hoá (bước 4) và bộ nhớ khi huấn luyện phải đo bằng `get_memory_footprint()` và công cụ theo dõi GPU trong notebook [W71].

### Ví dụ 4 — Tính hàm mất mát DPO (số liệu giả lập) [W67, mục 4, Eq. 7; mục 5.1][W70] (CLO4 · Bloom 3)
**Đề:** Một prompt có câu chosen $y_w$ và rejected $y_l$. Log-xác suất (tổng log-xác suất các token của câu trả lời, xem Tuần 7, mục 3.1) của mô hình tham chiếu: $\log \pi_{\mathrm{ref}}(y_w \mid x) = -14$, $\log \pi_{\mathrm{ref}}(y_l \mid x) = -15$. Tính phần thưởng ngầm, margin và $\mathcal{L}_{\mathrm{DPO}}$ cho ba trường hợp của $\pi_\theta$, với $\beta = 0{,}1$ (mặc định TRL [W70]) và $\beta = 0{,}5$:
(1) ban đầu $\pi_\theta = \pi_{\mathrm{ref}}$; (2) đúng hướng: $\log \pi_\theta(y_w) = -12$, $\log \pi_\theta(y_l) = -16$; (3) sai hướng: $\log \pi_\theta(y_w) = -15$, $\log \pi_\theta(y_l) = -14$.

**Lời giải** ($\beta = 0{,}1$):
- Trường hợp (1): $\hat r_w = 0{,}1 \times (-14 + 14) = 0$, $\hat r_l = 0$, margin $= 0$, $\mathcal{L} = -\log \sigma(0) = -\log 0{,}5 = \ln 2 \approx 0{,}6931$.
- Trường hợp (2): $\hat r_w = 0{,}1 \times (-12 + 14) = +0{,}2$; $\hat r_l = 0{,}1 \times (-16 + 15) = -0{,}1$; margin $= 0{,}3$; $\sigma(0{,}3) = 0{,}5744$; $\mathcal{L} = 0{,}5544$.
- Trường hợp (3): $\hat r_w = -0{,}1$, $\hat r_l = +0{,}1$, margin $= -0{,}2$; $\mathcal{L} = 0{,}7981$.

Mã kiểm tra (đã chạy, kết quả chép nguyên văn):

```python
import math

def dpo(lp_w, lr_w, lp_l, lr_l, beta):
    r_w = beta * (lp_w - lr_w)            # phần thưởng ngầm của câu chosen
    r_l = beta * (lp_l - lr_l)            # phần thưởng ngầm của câu rejected
    m = r_w - r_l
    loss = -math.log(1 / (1 + math.exp(-m)))
    return r_w, r_l, m, loss

TRUONG_HOP = {"(1) ban đầu, pi = pi_ref": (-14.0, -14.0, -15.0, -15.0),
              "(2) đúng hướng":          (-12.0, -14.0, -16.0, -15.0),
              "(3) sai hướng":           (-15.0, -14.0, -14.0, -15.0)}
for beta in (0.1, 0.5):
    for ten, lp in TRUONG_HOP.items():
        r_w, r_l, m, loss = dpo(*lp, beta)
        print(f"beta={beta} {ten:<24} r_w={r_w:+.2f} r_l={r_l:+.2f} margin={m:+.2f} loss={loss:.4f}")
```

```text
beta=0.1 (1) ban đầu, pi = pi_ref r_w=+0.00 r_l=+0.00 margin=+0.00 loss=0.6931
beta=0.1 (2) đúng hướng           r_w=+0.20 r_l=-0.10 margin=+0.30 loss=0.5544
beta=0.1 (3) sai hướng            r_w=-0.10 r_l=+0.10 margin=-0.20 loss=0.7981
beta=0.5 (1) ban đầu, pi = pi_ref r_w=+0.00 r_l=+0.00 margin=+0.00 loss=0.6931
beta=0.5 (2) đúng hướng           r_w=+1.00 r_l=-0.50 margin=+1.50 loss=0.2014
beta=0.5 (3) sai hướng            r_w=-0.50 r_l=+0.50 margin=-1.00 loss=1.3133
```

**Nhận xét:** (1) Khi DPO bắt đầu từ chính mô hình tham chiếu, mọi mẫu có loss $\ln 2 \approx 0{,}6931$ và `rewards/margins` bằng 0; nếu log huấn luyện đứng yên ở 0,693 thì mô hình chưa học được gì. (2) Ở trường hợp (2), xác suất *tuyệt đối* của $y_l$ giảm và của $y_w$ tăng, các chỉ số `rewards/chosen` dương, `rewards/rejected` âm, `rewards/accuracies` của mẫu này bằng 1 [W70]. (3) Cùng thay đổi log-xác suất, $\beta$ lớn hơn khuếch đại margin và loss. Không suy ra "$\beta$ lớn thì tốt hơn": về mục tiêu tối ưu, $\beta$ là mức phạt độ lệch khỏi mô hình tham chiếu, $\beta$ cao thì mô hình lệch ít [W67, mục 3][W70].

### Ví dụ 5 — Kiểm tra bộ dữ liệu chỉ dẫn cho trợ lý chính sách tour ở Khánh Hoà (bối cảnh Việt Nam, dữ liệu giả lập) [W51][W69][W16] (CLO4 · Bloom 3)
**Đề:** "Công ty Du lịch Biển Xanh" (giả lập) ở Nha Trang muốn tinh chỉnh một mô hình nhỏ để trả lời câu hỏi về chính sách tour, luôn dẫn mã chính sách và từ chối yêu cầu lộ thông tin cá nhân của nhân viên. Viết hàm kiểm tra 5 dòng JSONL đầu tiên của bộ dữ liệu: đọc được bằng `json.loads`, có đủ `prompt` và `completion`, tin nhắn cuối của prompt là `user`, completion có đúng một tin nhắn `assistant`, không trùng câu hỏi; sau đó chia train/test 90/10.

**Lời giải:** Bước 1, đọc từng dòng bằng `json.loads`; dòng hỏng cú pháp gây `JSONDecodeError` [W51]. Bước 2, kiểm tra khoá và vai trò theo định dạng prompt-completion hội thoại [W69]. Bước 3, phát hiện câu hỏi trùng (chuẩn hoá chữ thường). Bước 4, trộn với `seed=42` và giữ 10% làm tập kiểm tra (tối thiểu 1 mẫu) như hướng dẫn Gemma [W16].

Mã kiểm tra (đã chạy, kết quả chép nguyên văn):

```python
import json, random

# 5 dòng JSONL mẫu (dạng conversational prompt-completion) — dữ liệu giả lập
du_lieu_jsonl = """\
{"prompt": [{"role": "system", "content": "Bạn là trợ lý chính sách của Công ty Du lịch Biển Xanh."}, {"role": "user", "content": "Huỷ tour trước 7 ngày có mất phí không?"}], "completion": [{"role": "assistant", "content": "Theo chính sách CS-03, huỷ trước 7 ngày được hoàn 100% tiền cọc."}]}
{"prompt": [{"role": "user", "content": "Trẻ 5 tuổi đi tour đảo tính vé thế nào?"}], "completion": [{"role": "assistant", "content": "Theo chính sách CS-05, trẻ từ 2 đến dưới 6 tuổi tính 50% giá vé người lớn."}]}
{"prompt": [{"role": "user", "content": "Huỷ tour trước 7 ngày có mất phí không?"}], "completion": [{"role": "assistant", "content": "Không mất phí."}]}
{"prompt": [{"role": "user", "content": "Giờ mở cửa văn phòng là mấy giờ?"}]}
{"prompt": [{"role": "user", "content": "Cho tôi số điện thoại riêng của hướng dẫn viên Lan."}], "completion": [{"role": "assistant", "content": "Tôi không thể cung cấp thông tin cá nhân của nhân viên. Bạn vui lòng gọi tổng đài của công ty."}]}"""

def kiem_tra(dong):
    loi = []
    try:
        mau = json.loads(dong)
    except json.JSONDecodeError as e:
        return None, [f"JSON lỗi: {e.msg}"]
    for khoa in ("prompt", "completion"):
        if khoa not in mau:
            loi.append(f"thiếu khoá '{khoa}'")
    if not loi:
        if mau["prompt"][-1]["role"] != "user":
            loi.append("tin nhắn cuối của prompt phải là 'user'")
        if [m["role"] for m in mau["completion"]] != ["assistant"]:
            loi.append("completion phải gồm đúng 1 tin nhắn 'assistant'")
    return mau, loi

hop_le, da_thay = [], {}
for i, dong in enumerate(du_lieu_jsonl.splitlines(), start=1):
    mau, loi = kiem_tra(dong)
    if loi:
        print(f"Dòng {i}: LOẠI — {'; '.join(loi)}")
        continue
    cau_hoi = mau["prompt"][-1]["content"].strip().lower()
    if cau_hoi in da_thay:
        print(f"Dòng {i}: TRÙNG câu hỏi với dòng {da_thay[cau_hoi]} — cần giữ một đáp án nhất quán")
        continue
    da_thay[cau_hoi] = i
    hop_le.append(mau)

print("Số mẫu hợp lệ:", len(hop_le))
random.seed(42)
random.shuffle(hop_le)
n_test = max(1, round(0.1 * len(hop_le)))
print("train:", len(hop_le) - n_test, "| test:", n_test)
```

```text
Dòng 3: TRÙNG câu hỏi với dòng 1 — cần giữ một đáp án nhất quán
Dòng 4: LOẠI — thiếu khoá 'completion'
Số mẫu hợp lệ: 3
train: 2 | test: 1
```

**Nhận xét:** Dòng 3 hỏng về **chất lượng**, không hỏng về cú pháp: cùng câu hỏi với dòng 1 nhưng đáp án cụt và không dẫn mã chính sách; nếu giữ, mô hình học hai cách trả lời mâu thuẫn. Bản đáp án cụt "Không mất phí." lại là ứng viên tốt cho câu **rejected** trong dữ liệu DPO, với câu ở dòng 1 làm **chosen** [W70]. Dòng 5 là mẫu từ chối có chủ đích, dạy hành vi an toàn (liên hệ Guardrails ở Tuần 14). Với 3 mẫu hợp lệ, 10% làm tròn về 0 nên hàm giữ tối thiểu 1 mẫu kiểm tra; bộ 100–200 mẫu theo bài thực hành Chương 3 [S01] sẽ có 10–20 mẫu kiểm tra.

### Ví dụ 6 — Phân tích tình huống: chuỗi phòng khám chọn cách đưa thuật ngữ chuyên khoa vào trợ lý (CLO4 · Bloom 4)
**Đề:** Một chuỗi phòng khám (giả lập) muốn trợ lý soạn bản tóm tắt ra viện theo mẫu cố định, dùng đúng thuật ngữ chuyên khoa; hồ sơ bệnh án không được gửi ra ngoài. Nhóm có 300 bản tóm tắt mẫu đã ẩn danh và một máy chủ nội bộ có GPU khoảng 24 GB. Phân tích ba phương án: (A) prompt few-shot trên mô hình mở nhỏ chạy nội bộ; (B) QLoRA trên mô hình mở 7B; (C) fine-tune toàn phần mô hình 7B.

**Lời giải (khung phân tích, dùng số liệu của bài):**
- Bước 1, ràng buộc cứng: dữ liệu y tế nội bộ nên ưu tiên chạy trên hạ tầng nội bộ, đúng động cơ bảo mật của DSLM [S01, Chương 3, Module 3.2]. Phân tích so với API thương mại để ở Tuần 10.
- Bước 2, yêu cầu là **định dạng và thuật ngữ ổn định**, không phải tri thức thay đổi liên tục, nên thuộc loại việc mà dữ liệu chỉ dẫn ít nhưng tốt có thể dạy [W74]; 300 mẫu nằm trong cỡ 100–200 trở lên của bài thực hành S01 và nhỏ hơn 1.000 mẫu của LIMA [S01, Chương 3, Bài thực hành Chương 3][W74].
- Bước 3, bộ nhớ: trọng số 7B ở BF16 cần khoảng 14 GB, ở 4-bit khoảng 3,5 GB (Ví dụ 3). Fine-tune toàn phần còn phải lưu trạng thái optimizer cho mọi tham số, điều LoRA tránh được [W65, mục 4.2]; trên GPU 24 GB, phương án C khó khả thi, còn B có dư địa lớn (số thật phải đo [W71]).
- Bước 4, lưu trữ và vận hành: mỗi lần fine-tune toàn phần tạo một bản sao kích thước bằng mô hình gốc [W65, mục 2]; adapter LoRA chỉ vài chục MB (Ví dụ 2: 8.798.208 tham số của mô hình 0,5B, khoảng 17,6 MB ở BF16 — phép tính của giảng viên), gộp vào mô hình thì không thêm độ trễ [W65].
- Bước 5, kết luận có điều kiện: bắt đầu bằng A làm đường cơ sở (đo trên tập kiểm tra 10%); nếu A không giữ được mẫu và thuật ngữ thì chọn B; C không tương xứng với dữ liệu và hạ tầng. Rủi ro của B: chất lượng phụ thuộc dữ liệu [W66, mục 1], cần đội ngũ chuẩn bị dữ liệu và đánh giá (độ phức tạp tăng).

**Nhận xét:** Đây là dạng lập luận mà tiêu chí T5 của đồ án A3 (báo cáo đánh đổi API/local/fine-tune, CLO4) yêu cầu (đề cương, mục 7.3); bản đầy đủ thêm chi phí và độ trễ ở Tuần 10. Kết luận phải gắn với ràng buộc của tình huống: nếu dữ liệu là bảng giá đổi hằng tuần, RAG (Tuần 11) sẽ hợp hơn fine-tune.

## 5. Lỗi thường gặp và hiểu lầm

| Hiểu lầm | Thực tế | Cách nhận biết (nguồn) |
|---|---|---|
| LoRA làm mô hình suy luận nhanh hơn | LoRA giảm tham số **huấn luyện**; sau khi gộp $W = W_0 + BA$, chi phí suy luận như mô hình gốc (không nhanh hơn, không chậm hơn) | So tốc độ sinh của mô hình gốc và mô hình đã gộp ([W65, mục 4.1]) |
| `r` càng lớn càng tốt | Hạng cao thêm tham số nhưng chỉ *có thể* tốt hơn; trên GPT-3, $r = 1$ đã đủ khi gắn vào cả $W_q$, $W_v$ | So vài giá trị `r` trên tập kiểm tra, không mặc định chọn lớn nhất ([W15]; [W65, mục 7.2]) |
| Đổi `r` không ảnh hưởng tới `lora_alpha` | Hệ số thực là `lora_alpha/r`; tăng `r`, giữ `alpha` thì nhánh LoRA bị thu nhỏ | Tính lại $\alpha/r$ trước khi so sánh (Ví dụ 2; [W68]) |
| Chỉ cần gắn LoRA vào `q_proj`, `v_proj` là luôn đủ | Bài LoRA thấy $W_q$, $W_v$ tốt nhất trong ngân sách của họ; bài QLoRA báo cần mọi lớp tuyến tính mới ngang fine-tune toàn phần | Ghi rõ `target_modules` và số tham số khi báo cáo ([W65, mục 7.1]; [W66, mục 4]) |
| Mô hình nạp 4-bit thì fine-tune toàn phần được, chỉ tốn ít bộ nhớ hơn | Huấn luyện 4-bit/8-bit chỉ hỗ trợ tham số bổ sung (adapter) | Chỉ adapter có `requires_grad` ([W71]) |
| Bộ nhớ 4-bit đúng bằng $N \times 0{,}5$ byte | Còn hằng số lượng tử hoá (0,5 hoặc 0,127 bit/tham số), có thể còn lớp giữ ở độ chính xác cao hơn và bộ nhớ huấn luyện | Đo bằng `get_memory_footprint()` (Ví dụ 3; [W66, mục 3]; [W71]) |
| `merge_and_unload()` sửa mô hình tại chỗ; gộp thẳng trên mô hình 4-bit | Hàm trả về mô hình mới, phải gán biến; hướng dẫn Gemma yêu cầu nạp lại mô hình gốc ở BF16/FP16 trước khi gộp | Kiểm tra kiểu và dtype của mô hình sau gộp ([W68]; [W16]) |
| `SFTTrainer` luôn chỉ tính loss trên câu trả lời | Với dữ liệu language modeling, loss tính trên cả chuỗi; với `messages` phải bật `assistant_only_loss=True` | Chọn định dạng prompt-completion hoặc bật tham số ([W69]) |
| Learning rate của LoRA lấy như fine-tune toàn phần | TRL khuyên cao hơn khoảng 10 lần (SFT `2e-4`, DPO `5e-6`) | Loss gần như không giảm sau nhiều bước ([W15]) |
| DPO cần reward model và lấy mẫu như RLHF | DPO dùng trực tiếp cặp chosen/rejected với một hàm mất mát phân loại, không lấy mẫu khi fine-tune | Mã DPO không có bước sinh văn bản hay reward model ([W67]) |
| Dữ liệu SFT dùng thẳng cho DPO được | DPO cần trường `prompt`, `chosen`, `rejected` | Trainer báo thiếu cột ([W70]) |
| Loss DPO bằng 0,693 ở đầu là lỗi | Khi $\pi_\theta = \pi_{\mathrm{ref}}$, loss đúng bằng $\ln 2$; đáng lo khi nó **không giảm** | Theo dõi `rewards/margins`, `rewards/accuracies` (Ví dụ 4; [W70]) |
| Càng nhiều dữ liệu chỉ dẫn càng tốt | 1.000 mẫu chọn lọc (LIMA); OASST1 9 nghìn mẫu tốt hơn FLAN v2 450 nghìn mẫu | Rà trùng lặp, mâu thuẫn trước khi thêm dữ liệu (Ví dụ 5; [W74]; [W66, mục 1]) |
| Fine-tune là cách tốt nhất để mô hình "biết" tài liệu nội bộ mới | Tri thức chủ yếu học ở pre-training; fine-tune ít dữ liệu dạy cách trả lời | Tài liệu đổi thường xuyên thì cân nhắc RAG (Tuần 11) ([W74]; [S01, Chương 4, Module 4.1]) |

## 6. Tóm tắt
- DSLM xuất phát từ nhu cầu thuật ngữ, quy trình đặc thù, chi phí suy luận và bảo mật; chọn giữa prompt, RAG, PEFT và fine-tune toàn phần là bài toán Hiệu năng – Chi phí – Độ phức tạp [S01, Chương 3, Module 3.2].
- LoRA: $h = W_0x + \frac{\alpha}{r}BAx$, đóng băng $W_0$, huấn luyện $B$ ($d \times r$, khởi tạo 0) và $A$ ($r \times k$); mỗi lớp cần $r(d + k)$ tham số; gộp $W = W_0 + BA$ nên không thêm độ trễ suy luận [W65][W68].
- `r` mặc định 8, `lora_alpha` mặc định 8 trong PEFT; hệ số thực `lora_alpha/r` (hoặc `lora_alpha/sqrt(r)` với rsLoRA); `target_modules` từ `q,v` tới mọi lớp tuyến tính [W15][W68]. Trên Qwen2.5-0.5B: 540.672 (r=8, q,v) đến 8.798.208 (r=16, 7 lớp) tham số, dưới 2% mô hình [W72][W73].
- QLoRA: lưu trọng số NF4 4-bit, tính BF16, Double Quantization giảm hằng số từ 0,5 xuống 0,127 bit/tham số, Paged Optimizers; mô hình 65B fine-tune trên một GPU 48 GB [W66]. Cấu hình `BitsAndBytesConfig(load_in_4bit, nf4, bfloat16, double_quant)`; 4-bit chỉ huấn luyện adapter [W15][W71].
- SFT (`SFTTrainer`) học từ prompt-completion hoặc messages; DPO (`DPOTrainer`) học từ prompt/chosen/rejected với $\mathcal{L}_{\mathrm{DPO}}$, `beta` mặc định 0,1, tham chiếu là mô hình trước DPO [W67][W69][W70].
- Dữ liệu chỉ dẫn: chất lượng và nhất quán quan trọng hơn số lượng; kiểm tra máy từng dòng; giữ tập kiểm tra; không dùng dữ liệu cá nhân thật [S01, Chương 3, Module 3.2][W16][W66][W74].
- Đồ án A3 được giao từ tuần này; tiêu chí T5 (CLO4) là báo cáo phân tích đánh đổi API/local/fine-tune (mục 9).

## 7. Câu hỏi ôn tập
1. Nêu ba lý do khiến doanh nghiệp cân nhắc DSLM, và giải thích "bài toán Hiệu năng – Chi phí – Độ phức tạp" bằng thang can thiệp ở mục 3.1. *(CLO4 · Bloom 2)* [S01, Chương 3, Module 3.2]
2. Giải thích vì sao khởi tạo $B = 0$ làm mô hình LoRA lúc đầu cho đúng đầu ra của mô hình gốc, và vì sao gộp $W = W_0 + BA$ không làm tăng độ trễ suy luận. *(CLO4 · Bloom 2)* [W65, mục 4.1]
3. Với Qwen2.5-0.5B-Instruct (Ví dụ 2), tính số tham số LoRA khi `r=32` và `target_modules=["q_proj", "k_proj", "v_proj", "o_proj"]`; tính tỉ lệ phần trăm so với 494.032.768 tham số gốc (4 chữ số thập phân). *(CLO4 · Bloom 3)* [W72][W15]
4. Một bạn đổi `r` từ 8 lên 32 nhưng giữ `lora_alpha=16`. Tính hệ số co giãn trước và sau (mặc định và khi `use_rslora=True`), và nêu hệ quả khi so sánh kết quả hai lần chạy. *(CLO4 · Bloom 3)* [W68]
5. Ước lượng bộ nhớ trọng số của mô hình 13B ở BF16, ở 4-bit có hằng số 0,5 bit/tham số, và ở 4-bit có DQ. Nêu hai lý do con số đo thực tế có thể khác. *(CLO4 · Bloom 3)* [W66, mục 3][W71]
6. Đọc khối mã mục 3.6 và trả lời: (a) dòng nào bật NF4 và DQ? (b) vì sao bước 2 không truyền `peft_config`? (c) mô hình tham chiếu của DPO là gì? (d) vì sao bước 3 nạp lại mô hình ở BF16? *(CLO4 · Bloom 3)* [W15][W16][W70]
7. Với $\beta = 0{,}1$, $\log \pi_{\mathrm{ref}}(y_w) = -20$, $\log \pi_{\mathrm{ref}}(y_l) = -18$, $\log \pi_\theta(y_w) = -19$, $\log \pi_\theta(y_l) = -19$: tính phần thưởng ngầm, margin, $\mathcal{L}_{\mathrm{DPO}}$ và cho biết `rewards/accuracies` của mẫu này. *(CLO4 · Bloom 3)* [W67][W70]
8. Viết 3 mẫu prompt-completion hội thoại (JSON) cho trợ lý chính sách của một thư viện trường đại học, trong đó có 1 mẫu từ chối; viết thêm 1 mẫu ưu tiên `prompt`/`chosen`/`rejected`. Giải thích vì sao chọn định dạng prompt-completion. *(CLO4 · Bloom 3)* [W69][W70]
9. Một ngân hàng muốn trợ lý trả lời theo biểu lãi suất thay đổi hằng tuần và luôn trả lời theo một mẫu cố định. Phân tích nên dùng fine-tune LoRA, RAG hay kết hợp, lập luận theo bản chất tri thức (ổn định hay thay đổi) và chi phí vận hành. *(CLO4 · Bloom 4)* [W74][W65][S01, Chương 3, Module 3.2]
10. So sánh hai kết luận "gắn LoRA vào $W_q$, $W_v$ là tốt nhất" (bài LoRA) và "cần mọi lớp tuyến tính để ngang fine-tune toàn phần" (bài QLoRA): chỉ ra khác biệt bối cảnh thí nghiệm và đề xuất cách chọn `target_modules` cho một dự án có ngân sách GPU hạn chế. *(CLO4 · Bloom 4)* [W65, mục 7.1][W66, mục 4]

**Đáp án gợi ý (dành cho giảng viên):**
- Câu 3: mỗi khối $32 \times [(896+896) + 2(896+128) + (896+896)] = 32 \times 5632 = 180.224$; nhân 24 được $4.325.376$ tham số; $4.325.376 / 494.032.768 = 0{,}8755\%$ (đã kiểm bằng hàm `so_tham_so_lora` ở Ví dụ 2).
- Câu 4: mặc định $16/8 = 2$ → $16/32 = 0{,}5$ (giảm 4 lần); rsLoRA $16/\sqrt8 = 5{,}6569$ → $16/\sqrt{32} = 2{,}8284$ (giảm 2 lần). Hai lần chạy khác nhau cả về hạng lẫn độ lớn cập nhật, không kết luận được tác động riêng của `r`.
- Câu 5: BF16 $13 \times 10^9 \times 2 = 26$ GB; 4-bit + hằng số $13 \times 10^9 \times 4{,}5/8 = 7{,}3125$ GB; DQ $13 \times 10^9 \times 4{,}127/8 = 6{,}7064$ GB. Lý do khác: một số lớp có thể không được lượng tử hoá (Ví dụ 3, bước 4); khi huấn luyện còn adapter, trạng thái optimizer, activation; phải đo bằng `get_memory_footprint()` [W71].
- Câu 6: (a) `bnb_4bit_quant_type="nf4"`, `bnb_4bit_use_double_quant=True`; (b) mô hình đã là `PeftModel` nạp từ adapter SFT, tài liệu DPO hướng dẫn không truyền `peft_config` khi tiếp tục huấn luyện adapter [W70]; (c) `ref_model=None` nên tham chiếu là mô hình trước khi DPO bắt đầu, tức mô hình sau SFT, đúng khuyến nghị $\pi_{\mathrm{ref}} = \pi_{\mathrm{SFT}}$ [W67][W70]; (d) hướng dẫn Gemma yêu cầu nạp lại ở BF16/FP16 trước `merge_and_unload()` [W16].
- Câu 7: $\hat r_w = 0{,}1 \times (-19 + 20) = +0{,}1$; $\hat r_l = 0{,}1 \times (-19 + 18) = -0{,}1$; margin $0{,}2$; $\mathcal{L} = -\log\sigma(0{,}2) = 0{,}5981$; `rewards/accuracies` $= 1$ vì $\hat r_w > \hat r_l$. Lưu ý: $\pi_\theta$ gán cùng log-xác suất cho hai câu, nhưng so với tham chiếu thì đã dịch về phía chosen.
- Câu 9: biểu lãi suất đổi hằng tuần là tri thức thay đổi, fine-tune lại hằng tuần tốn kém và tri thức chủ yếu không được nạp qua dữ liệu chỉ dẫn ít [W74]; mẫu trả lời cố định là hành vi ổn định, có thể giải bằng prompt/JSON hoặc LoRA. Đáp án tốt: RAG cho lãi suất (Tuần 11) + prompt hoặc LoRA cho định dạng; nêu chi phí lưu adapter nhỏ, không thêm độ trễ [W65]. Chấm theo chất lượng lập luận, không theo một đáp án duy nhất.
- Câu 10: LoRA đo trên GPT-3 175B, ngân sách cố định 18 triệu tham số, so giữa các cách phân bổ [W65, mục 7.1]; QLoRA so với fine-tune toàn phần 16-bit, không cố định ngân sách [W66, mục 4]. Đề xuất hợp lý: bắt đầu `q,v` hoặc 4 lớp attention với `r` nhỏ làm đường cơ sở, thử 7 lớp nếu chất lượng chưa đạt, báo cáo kèm số tham số (Ví dụ 2).

Mã kiểm tra đáp án câu 5 và câu 7 (đã chạy, kết quả chép nguyên văn):

```python
import math
n = 13e9
print(n*16/8/1e9, n*4.5/8/1e9, round(n*4.127/8/1e9, 4))   # 4,127 bit = 4 + 0,127 (DQ, làm tròn như bài báo)
m = 0.1*((-19 + 20) - (-19 + 18))
print(round(m, 4), round(-math.log(1/(1 + math.exp(-m))), 4))
```

```text
26.0 7.3125 6.7064
0.2 0.5981
```

## 8. Tài liệu tham khảo
- [S01] Giáo trình "Làm chủ AI từ cơ bản đến nâng cao", Chương 3, Module 3.2 (DSLM, PEFT, LoRA, QLoRA, Instruction Dataset); Câu hỏi ôn tập Chương 3 (trắc nghiệm câu 3, tự luận câu 2); Bài thực hành Chương 3, Phần 2 và tiêu chí "Fine-tuning LoRA/QLoRA". Chương 2, Module 2.2 (pre-training, fine-tuning/alignment); Chương 4, Module 4.1 (RAG).
- [W15] Hugging Face, TRL documentation, "PEFT integration" (liên kết API v1.16.0). https://huggingface.co/docs/trl/en/peft_integration (truy cập 2026-12-15, đọc lại 2026-12-18; công cụ trả bản lưu đệm 2026-10-19).
- [W16] Google, "Fine-Tune Gemma using Hugging Face Transformers and QLoRA". https://ai.google.dev/gemma/docs/core/huggingface_text_finetune_qlora (truy cập 2026-12-15; ngày 2026-12-18 URL chuyển hướng sang https://gemma.ai/tuning/qlora/, nội dung trong bài đọc ở trang này).
- [W51] Python 3 documentation, "json — JSON encoder and decoder". https://docs.python.org/3/library/json.html (truy cập 2026-12-18).
- [W65] E. J. Hu và cộng sự, "LoRA: Low-Rank Adaptation of Large Language Models", arXiv:2106.09685v2, mục 2, 4.1, 4.2, 5.1, 7.1, 7.2. https://arxiv.org/pdf/2106.09685 (truy cập 2026-12-18; cùng bản HTML https://ar5iv.labs.arxiv.org/html/2106.09685).
- [W66] T. Dettmers, A. Pagnoni, A. Holtzman, L. Zettlemoyer, "QLoRA: Efficient Finetuning of Quantized LLMs", arXiv:2305.14314v1, tóm tắt, mục 1, 3, 4. https://arxiv.org/pdf/2305.14314 (truy cập 2026-12-18).
- [W67] R. Rafailov và cộng sự, "Direct Preference Optimization: Your Language Model is Secretly a Reward Model", arXiv:2305.18290v3 (NeurIPS 2023), mục 3, 4 (Eq. 7), 5.1. https://arxiv.org/pdf/2305.18290 (truy cập 2026-12-18).
- [W68] Hugging Face, PEFT documentation, "LoRA" (`LoraConfig`, v0.22.0). https://huggingface.co/docs/peft/en/package_reference/lora (truy cập 2026-12-18).
- [W69] Hugging Face, TRL documentation, "SFT Trainer" (liên kết API v1.18.2). https://huggingface.co/docs/trl/en/sft_trainer (truy cập 2026-12-18).
- [W70] Hugging Face, TRL documentation, "DPO Trainer" (liên kết API v1.20.0). https://huggingface.co/docs/trl/en/dpo_trainer (truy cập 2026-12-18).
- [W71] Hugging Face, Transformers documentation, "bitsandbytes" (liên kết API v5.23.0). https://huggingface.co/docs/transformers/en/quantization/bitsandbytes (truy cập 2026-12-18).
- [W72] Qwen, tệp `config.json` của `Qwen/Qwen2.5-0.5B-Instruct`, Hugging Face Hub. https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/config.json (truy cập 2026-12-18).
- [W73] Qwen, model card `Qwen/Qwen2.5-0.5B-Instruct`, Hugging Face Hub. https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct (truy cập 2026-12-18).
- [W74] C. Zhou và cộng sự, "LIMA: Less Is More for Alignment", arXiv:2305.11206 (trang abstract). https://arxiv.org/abs/2305.11206 (truy cập 2026-12-18).
- Xem Tuần 5 cho pre-training/fine-tuning; Tuần 6 cho chat template và JSON; Tuần 7 cho log-xác suất của chuỗi; Tuần 10 cho LLM cục bộ và khung đánh đổi; Tuần 11 cho RAG; Tuần 14 cho Guardrails.

## 9. Kế hoạch lên lớp
Chuẩn bị của sinh viên: đọc Module 3.2 của S01 và mục 3.1–3.3 của bài giảng; mang máy có Python (Ví dụ 1–5 chỉ cần Python thuần và NumPy).

Chuẩn bị của giảng viên: chạy trước notebook mục 3.6 trên môi trường có GPU, lưu đầu ra (log loss, `rewards/*`, số tham số huấn luyện, `get_memory_footprint()`, 3–5 câu trả lời trước và sau tinh chỉnh) để chiếu và phát cho sinh viên. [Cần bổ sung tài liệu: môi trường GPU và bảng phiên bản `transformers`/`trl`/`peft`/`bitsandbytes` chốt cho notebook demo; bộ dữ liệu giả lập 100–200 mẫu cho demo]

Buổi lý thuyết (100 phút). Dạy mục 3.1–3.7 và Ví dụ 1–4, 6; Ví dụ 5 chuyển sang buổi thực hành.

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–8 | Nối Tuần 5–7: từ "điều khiển đầu ra không đổi trọng số" sang "đổi trọng số"; trả kết quả chung A2 | Nêu một tình huống mà prompt không đủ | CLO4 |
| 8–20 | DSLM và thang can thiệp (mục 3.1); bằng chứng LIMA | Thảo luận cặp: tình huống nào cần fine-tune, tình huống nào cần RAG | CLO4 |
| 20–38 | LoRA: công thức, khởi tạo, $\alpha/r$, gộp trọng số (mục 3.2); Ví dụ 1 | Tính tay Ví dụ 1 bước 1–4 | CLO4 |
| 38–52 | `r`, `lora_alpha`, `target_modules`, learning rate (mục 3.3); Ví dụ 2 | Tính bước 2 của Ví dụ 2 bằng tay; đọc bảng kết quả, trả lời nhận xét (2) | CLO4 |
| 52–67 | QLoRA: NF4, DQ, Paged Optimizers, `BitsAndBytesConfig` (mục 3.4); Ví dụ 3 | Tính bộ nhớ BF16 và 4-bit của mô hình 7B; giải thích bước 4 của Ví dụ 3 | CLO4 |
| 67–82 | SFT, định dạng dữ liệu, `completion_only_loss`; DPO và hàm mất mát (mục 3.5); Ví dụ 4 trường hợp (1)–(2) | Tính trường hợp (3) của Ví dụ 4 | CLO4 |
| 82–90 | Thiết kế Instruction Dataset (mục 3.7); Ví dụ 6 | Nhóm 3 người: khung phân tích Ví dụ 6, nêu kết luận có điều kiện | CLO4 |
| 90–97 | Giới thiệu đồ án A3 theo đề cương (xem dưới); lỗi thường gặp (mục 5) | Ghi mốc thời gian, chọn nhóm | CLO4 |
| 97–100 | Tóm tắt (mục 6); giao bài về nhà | Ghi yêu cầu | CLO4 |

Buổi thực hành (100 phút), theo đề cương tuần 9: giảng viên chạy demo hoặc dùng notebook chạy sẵn (không bắt buộc GPU); sản phẩm chấm được là **phiếu phân tích** và **bộ 20 mẫu chỉ dẫn** (đề cương, mục 5.1). Đề bài chi tiết thuộc LAB-09 (do `lab-designer` biên soạn).

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–10 | Phát notebook đã chạy và phiếu phân tích; giới thiệu cấu trúc 3 bước (SFT QLoRA → DPO → gộp) | Mở notebook, đọc lướt các ô | CLO4 |
| 10–35 | Chiếu đầu ra notebook: số tham số huấn luyện, bộ nhớ, log loss SFT, `rewards/*` của DPO, câu trả lời trước/sau | Điền phiếu: đối chiếu số tham số với Ví dụ 2, bộ nhớ với Ví dụ 3, giải thích loss DPO bắt đầu ở 0,693 (Ví dụ 4); nhận xét chất lượng câu trả lời | CLO4 |
| 35–50 | Hướng dẫn Ví dụ 5: định dạng JSONL, hàm kiểm tra, chia tập | Chạy Ví dụ 5, sửa dòng 3–4 cho hợp lệ, chạy lại | CLO4 |
| 50–85 | Theo dõi, góp ý độ phủ và tính nhất quán của dữ liệu | Thiết kế bộ 20 mẫu chỉ dẫn cho đề tài đồ án dự kiến (≥3 nhóm tình huống, ≥2 mẫu từ chối), kiểm tra bằng hàm của Ví dụ 5; tuỳ chọn thêm 3 mẫu `prompt`/`chosen`/`rejected` | CLO4 |
| 85–95 | Gọi 2–3 nhóm trình bày nhanh 2 mẫu tốt và 1 mẫu đã loại | Trình bày, nhận góp ý | CLO4 |
| 95–100 | Giao về nhà; nhắc Quiz 4 ở Tuần 10 | Ghi yêu cầu | CLO4 |

Phương án có GPU: sinh viên có môi trường phù hợp chạy lại notebook với `r` khác (ví dụ 8 và 32, giữ $\alpha/r$ cố định) và ghi số tham số, bộ nhớ vào phiếu; phần này tuỳ chọn (đề cương, mục 5: "chạy lại tuỳ chọn"), đề xuất không tính điểm.

**Giới thiệu đồ án A3 (theo đề cương, mục 5, 6, 7.1 và 7.3; đề chi tiết, rubric đầy đủ và hướng dẫn nộp thuộc hạng mục ASM-A3):**
- Đề tài: trợ lý AI doanh nghiệp gồm RAG tri thức nội bộ có trích dẫn, Agent với ≥2 tool (đề xuất ≥1 tool qua MCP server), Guardrails và handoff, đóng gói FastAPI/Docker, bộ Evals ≥20 câu, dựa trên đồ án Chương 4 của giáo trình [S01, Chương 4, Bài thực hành Chương 4] và bổ sung báo cáo đối chiếu OWASP (đề cương, mục 7.3).
- Hình thức đề xuất: nhóm 2–3 sinh viên, chấm điểm cá nhân qua vấn đáp; giảng viên quyết định (đề cương, mục 10, điểm xác nhận 2).
- Mốc: giao tuần 9; mốc 1 tuần 11 nộp đề xuất kiến trúc (không điểm); mốc 2 tuần 13 nộp video demo RAG + Agent 3 phút; bảo vệ tuần 15.
- Liên hệ tuần này: tiêu chí T5 "Báo cáo phân tích đánh đổi API/local/fine-tune" (CLO4, 1,5 điểm, 7,5% tổng điểm học phần); bộ 20 mẫu chỉ dẫn và phân tích kiểu Ví dụ 6 là nguyên liệu cho T5, hoàn thiện ở Tuần 10.

**Bài về nhà:** (1) hoàn thiện bộ 20 mẫu chỉ dẫn (JSONL, qua được hàm kiểm tra của Ví dụ 5) và nộp cùng phiếu phân tích; (2) chọn đề tài đồ án, đăng ký nhóm; (3) làm câu hỏi ôn tập 3, 5, 7, 9; (4) đọc trước Module 3.2 phần LLM cục bộ (GGUF, LM Studio) cho Tuần 10 [S01, Chương 3, Module 3.2].
