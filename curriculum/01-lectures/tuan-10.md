---
id: LEC-10
week: 10
title: "Bài giảng tuần 10: LLM cục bộ, đánh đổi API - local - fine-tune và dịch vụ FastAPI"
clos: [CLO4, CLO6]
duration: "LT 2 giờ (100 phút) + TH 2 giờ (100 phút), quy ước 1 giờ = 1 tiết 50 phút"
sources: [S01, W52, W65, W71, W72, W73, W74, W75, W76, W77, W78, W79, W80, W81, W82, W83, W84, W85, W86, W87, W88, W89, W90, W91, W92, W93, W94, W95, W96, W150]
---

# Tuần 10 — LLM cục bộ, đánh đổi API – cục bộ – fine-tune và dịch vụ FastAPI

Ghi chú: tuần 7 đã chạy `generate()` trên `Qwen/Qwen2.5-0.5B-Instruct`; tuần 9 đã ước lượng bộ nhớ trọng số theo công thức $M \approx N \cdot b / 8$ và dựng phần "fine-tune" của khung đánh đổi (xem Tuần 7, Tuần 9). Tuần này hoàn thiện CLO4 với hai mảnh còn thiếu: (1) **chạy LLM cục bộ** bằng tệp GGUF đã lượng tử hoá trên LM Studio, đo bộ nhớ và tốc độ sinh; (2) **khung phân tích đánh đổi đầy đủ** giữa API thương mại, LLM cục bộ và fine-tune theo bốn trục chi phí – bảo mật – độ trễ – chất lượng. Phần thứ ba mở đầu CLO6: **bọc LLM thành dịch vụ HTTP bằng FastAPI**, dùng lại Pydantic của Tuần 6. Docker, Evals tự động và giám sát vận hành để ở Tuần 12 và Tuần 14 (xem Tuần 12, Tuần 14).

Quy ước trích dẫn: `[S01, Chương 3, Module 3.2]` trỏ tới giáo trình S01 (bản Markdown không có số trang). `[W52]`, `[W65]`, `[W71]`–`[W74]` đã dùng ở Tuần 6 và Tuần 9; `[W75]`–`[W96]` là tài liệu chính thức, tệp cấu hình hoặc trang tệp của mô hình, mở trang gốc qua WebFetch ngày 2026-12-18. Riêng bảng giá Gemini API [W95] được trả từ bản lưu đệm **không rõ ngày** và trang không ghi ngày cập nhật, nên mọi phép tính chi phí ở Ví dụ 4 và Ví dụ 6 phải được giảng viên kiểm lại giá trước buổi học. Máy biên soạn: Python 3.13.18, FastAPI 0.168.3, Pydantic 2.13.5, httpx 0.29.0, Starlette 1.7.0; **không có** PyTorch, GPU, LM Studio hay llama.cpp. Vì vậy: mã Python thuần ở Ví dụ 1, 2, 4 và mã FastAPI ở Ví dụ 5 **đã chạy**, kết quả chép nguyên văn; mã đo tốc độ ở mục 3.4/Ví dụ 3 là **mã minh hoạ, chưa chạy**; bài giảng **không có số đo tokens/s hay RAM/VRAM nào do giảng viên đo** — các số tốc độ dùng trong tính toán hoặc lấy từ ví dụ trong tài liệu LM Studio [W87], hoặc là **giả định** ghi rõ. Mọi tình huống doanh nghiệp, tải yêu cầu, giá máy, giá điện, tỉ giá là giả lập/giả định.

## 1. Mục tiêu bài học
Sau buổi học, sinh viên có thể:
- Giải thích GGUF là gì, lượng tử hoá trong llama.cpp làm gì và vì sao LM Studio chạy được mô hình ngoại tuyến trên máy cá nhân [S01, Chương 3, Module 3.2][W75][W76][W84] — *CLO4, Bloom 2*
- Tính kích thước tệp GGUF từ số tham số và bit/trọng số, suy ngược bit/trọng số hiệu dụng từ kích thước tệp thật, và chỉ ra giới hạn của ước lượng [W75][W76][W79] — *CLO4, Bloom 3*
- Ước lượng bộ nhớ khi chạy gồm trọng số và KV cache theo độ dài ngữ cảnh từ `config.json`, rồi chọn kiểu lượng tử hoá và mức GPU offload cho một cấu hình máy [W80][W86][W96] — *CLO4, Bloom 3*
- Thực hiện quy trình đo RAM/VRAM, thời gian tới token đầu (TTFT) và tokens/s trên LM Studio; tính và kiểm tra chỉ số tốc độ từ số liệu trả về [S01, Chương 3, Bài thực hành Chương 3][W86][W87] — *CLO4, Bloom 3*
- Phân tích đánh đổi chi phí – bảo mật – độ trễ – chất lượng giữa API thương mại, LLM cục bộ và fine-tune cho một bài toán doanh nghiệp, có tính chi phí theo token và điểm hoà vốn [S01, Chương 3, Câu hỏi ôn tập][W95][W84] — *CLO4, Bloom 4*
- Xây dựng dịch vụ FastAPI có endpoint, thân yêu cầu Pydantic có ràng buộc, mô hình phản hồi, xử lý lỗi bằng `HTTPException` và kiểm thử bằng `TestClient` [W88][W89][W90][W91][W92][W94] — *CLO6, Bloom 3*
- Thiết kế lớp bọc LLM cho dịch vụ sao cho đổi được giữa hàm giả lập, LM Studio và API thương mại mà không đổi giao diện HTTP [S01, Chương 4, Module 4.3][W83][W93] — *CLO6, Bloom 6*

## 2. Kiến thức tiên quyết
- Self-attention với các head Q, K, V (xem Tuần 5); tuần này dùng số head K/V để tính KV cache.
- Pydantic `BaseModel`, `Field`, `ValidationError`, mã lỗi như `missing` [W52] (xem Tuần 6, mục 3.5).
- Mô hình `Qwen/Qwen2.5-0.5B-Instruct`, tham số `temperature`, `max_new_tokens` (xem Tuần 7).
- Công thức bộ nhớ trọng số $M \approx N \cdot b / 8$, khái niệm bit/tham số, QLoRA 4-bit, khung Hiệu năng – Chi phí – Độ phức tạp (xem Tuần 9, mục 3.1 và 3.4).
- HTTP ở mức dùng: phương thức GET/POST, thân yêu cầu JSON, mã trạng thái (200, 404, 422, 503) [W88][W91].

## 3. Nội dung

### 3.1 Vì sao chạy LLM cục bộ: LM Studio, llama.cpp và GGUF
Giáo trình đặt nội dung "Triển khai & Thử nghiệm mô hình cục bộ (Local LLM)": dùng LM Studio để tải, quản lý các phiên bản mô hình lượng tử hoá (định dạng GGUF), chạy trực tiếp offline trên máy cá nhân, và đo thực tế mức tiêu thụ VRAM/RAM cùng tốc độ sinh từ (tokens/second) [S01, Chương 3, Module 3.2]. Tiêu chí 3 của bài thực hành Chương 3 chấm việc vận hành mô hình trên LM Studio, ghi đầy đủ thông số phần cứng, mức chiếm dụng VRAM/RAM và tokens/s thực tế (2,5 điểm) [S01, Chương 3, Bài thực hành Chương 3].

Ba thành phần cần phân biệt:
- **llama.cpp**: dự án C/C++ có mục tiêu suy luận LLM với thiết lập tối thiểu trên nhiều loại phần cứng; hỗ trợ lượng tử hoá số nguyên 1,5/2/3/4/5/6/8-bit và suy luận lai CPU+GPU để chạy một phần mô hình lớn hơn dung lượng VRAM [W77].
- **GGUF**: định dạng tệp nhị phân "optimized for quick loading and saving of models, making it highly efficient for inference purposes", do @ggerganov (tác giả llama.cpp) phát triển; khác safetensors (chỉ chứa tensor), GGUF chứa cả tensor lẫn một bộ metadata chuẩn hoá; mô hình từ PyTorch có thể chuyển sang GGUF [W75]. Trên Hugging Face Hub có thể lọc mô hình GGUF bằng `hf.co/models?library=gguf` [W75].
- **LM Studio**: ứng dụng máy tính để bàn chạy mô hình GGUF; ví dụ phản hồi trong tài liệu API của LM Studio ghi `model_info` có `format` là `gguf`, `quant` là `Q4_K_M` (danh sách mô hình `GET /api/v0/models` dùng tên khoá `quantization`) và `runtime` là một bản dựng llama.cpp [W87]. LM Studio có thể chạy hoàn toàn ngoại tuyến khi đã có tệp mô hình; nội dung chat "không rời thiết bị"; chỉ các thao tác tìm, tải mô hình, tải runtime và cập nhật ứng dụng mới cần mạng [W84].

Đổi lại, giới hạn lớn nhất của LLM cục bộ qua LM Studio là **cấu hình phần cứng (RAM/VRAM/GPU) của máy cá nhân** (đáp án câu trắc nghiệm 4, Chương 3) [S01, Chương 3, Câu hỏi ôn tập]. Yêu cầu hệ thống của LM Studio: trên Windows x64 cần CPU hỗ trợ AVX2, khuyến nghị ít nhất 16 GB RAM và GPU ít nhất 4 GB VRAM; trên macOS cần Apple Silicon, khuyến nghị 16 GB RAM trở lên [W85].

```mermaid
flowchart LR
  HF["Mô hình gốc trên Hub (safetensors, BF16)"] --> CV["Chuyển sang GGUF (F16)"]
  CV --> Q["llama-quantize: F16 -> Q4_K_M, Q8_0..."]
  Q --> F["Tệp .gguf (tensor + metadata)"]
  F --> LMS["LM Studio / llama.cpp: nạp vào RAM, offload một phần lên GPU"]
  LMS --> SV["Máy chủ cục bộ tương thích OpenAI (localhost)"]
  SV --> API["Dịch vụ FastAPI của nhóm (mục 3.6-3.7)"]
```

Trong thực tế, sinh viên thường **không** tự chuyển đổi: các nhà phát hành đăng sẵn bản GGUF, ví dụ `Qwen/Qwen2.5-0.5B-Instruct-GGUF` có các mức `q2_K, q3_K_M, q4_0, q4_K_M, q5_0, q5_K_M, q6_K, q8_0` [W81]. Lệnh lượng tử hoá trong README của llama.cpp có dạng `llama-quantize <tệp-bf16>.gguf <tệp-đích>.gguf Q4_K_M` [W76].

### 3.2 Lượng tử hoá trong GGUF và kích thước tệp
README công cụ lượng tử hoá của llama.cpp mô tả: lượng tử hoá giảm độ chính xác của trọng số (ví dụ từ số thực 32-bit xuống số nguyên 4-bit), làm mô hình nhỏ đi và có thể tăng tốc suy luận, nhưng có thể gây mất độ chính xác, thường đo bằng perplexity (ppl) hoặc KL divergence; dùng tệp importance matrix (`--imatrix`) có thể giảm mất mát này [W76].

Tài liệu GGUF của Hugging Face liệt kê các kiểu lượng tử hoá kèm số bit/trọng số [W75]; README llama.cpp đo **bit/trọng số hiệu dụng** (tổng bit của tệp chia cho số trọng số) trên Llama 3.1 8B [W76]:

| Kiểu | Mô tả [W75] | bit/trọng số danh nghĩa [W75] | bit/trọng số hiệu dụng, Llama 3.1 8B [W76] |
|---|---|---|---|
| F16 | Số thực 16-bit IEEE 754 | (16) | 16,0005 |
| Q8_0 | 8-bit, khối 32 trọng số (kiểu "legacy") | không ghi | 8,5008 |
| Q6_K | 6-bit, super-block | 6,5625 | 6,5633 |
| Q5_K (bản `Q5_K_M`) | 5-bit, super-block | 5,5 | 5,7036 |
| Q4_K (bản `Q4_K_M`) | 4-bit, super-block | 4,5 | 4,8944 |
| Q2_K | 2-bit, super-block | 2,625 | 3,1593 |

Hai quan sát từ bảng (suy luận của giảng viên trên số liệu nguồn): (1) với `Q6_K` hai cột gần như trùng nhau; (2) với các biến thể có hậu tố `_M` và với `Q2_K`, bit hiệu dụng **lớn hơn** bit danh nghĩa của kiểu gốc (4,8944 > 4,5; 3,1593 > 2,625), nghĩa là không phải mọi tensor trong tệp đều được lưu ở đúng kiểu gốc. Vì vậy khi ước lượng kích thước tệp nên dùng bit hiệu dụng:

$$
M_{\text{tệp}} \approx \frac{N \cdot b_{\text{hd}}}{8} \ \text{byte}
$$

Trong đó $N$ là số tham số của mô hình, $b_{\text{hd}}$ là bit/trọng số hiệu dụng. Ngược lại, từ kích thước tệp thật $M$ suy ra $b_{\text{hd}} = 8M/N$ (Ví dụ 1). Chú ý đơn vị: README llama.cpp dùng GiB ($2^{30}$ byte) [W76]; trang tệp của Hugging Face hiển thị "GB" (Ví dụ 1 cho thấy số F16 khớp với 1 GB $= 10^9$ byte).

Ví dụ quy mô: README llama.cpp ghi Llama 3.1 8B gốc 32,1 GB, bản Q4_K_M 4,9 GB; 70B: 280,9 GB xuống 43,1 GB [W76]. Mô hình lớn có thể được chia thành nhiều tệp `-0000k-of-0000n.gguf` do giới hạn tải lên, và model card ghi bước ghép bằng `llama-gguf-split --merge` là tuỳ chọn ("(Optional) Merge") [W78].

**Phân biệt với QLoRA ở Tuần 9.** 4-bit NF4 của bitsandbytes dùng để **huấn luyện** adapter trên mô hình nạp 4-bit [W71]; GGUF/llama.cpp dùng để **suy luận** hiệu quả [W75]. Hai hệ thống dùng kiểu dữ liệu khác nhau; số bit/tham số của Tuần 9 (4,5 hoặc 4,127) không áp trực tiếp cho tệp GGUF. Quy trình thường gặp (khung của giảng viên): fine-tune bằng QLoRA → gộp adapter vào mô hình BF16 (Tuần 9, mục 3.6) → chuyển sang GGUF và lượng tử hoá [W75][W76] → chạy cục bộ. Gộp LoRA không thêm độ trễ suy luận [W65].

### 3.3 Bộ nhớ khi chạy: trọng số, KV cache và GPU offload
Vì llama.cpp nạp toàn bộ mô hình vào bộ nhớ, cần đủ dung lượng đĩa để lưu và đủ RAM để nạp [W76]. Bộ nhớ khi suy luận gồm ba phần chính (khung của giảng viên):

$$
M_{\text{chạy}} \approx M_{\text{trọng số}} + M_{KV} + M_{\text{đệm}}
$$

**Trọng số.** Với tệp GGUF, $M_{\text{trọng số}}$ xấp xỉ kích thước tệp (mục 3.2). Quy tắc nhanh của Hugging Face cho mô hình chưa lượng tử hoá: $X$ tỷ tham số cần khoảng $2X$ GB VRAM ở bfloat16/float16 và $4X$ GB ở float32 [W96]. Với đầu vào ngắn (dưới 1024 token), bộ nhớ suy luận chủ yếu do trọng số [W96].

**KV cache.** Khi sinh tự hồi quy, mô hình lưu lại vector key và value của mọi token đã xử lý ở mọi lớp. Tài liệu Hugging Face viết số giá trị cần lưu bằng "hai lần độ dài chuỗi nhân số head attention nhân head dimension nhân số lớp" [W96]. Với Grouped-Query Attention (GQA), mô hình dùng $n_{kv} < n_{head}$ cặp phép chiếu key–value và giữ được gần hết lợi ích bộ nhớ, tốc độ của phương án dùng một cặp duy nhất [W96], nên trong công thức thay số head bằng số head K/V:

$$
M_{KV} = 2 \cdot n_{ctx} \cdot L \cdot n_{kv} \cdot d_{head} \cdot b_{KV}
$$

Trong đó: hệ số 2 ứng với K và V; $n_{ctx}$ là độ dài ngữ cảnh (số token prompt cộng token sinh); $L$ là số lớp; $n_{kv}$ là số head K/V; $d_{head}$ là số chiều mỗi head (thường bằng `hidden_size` chia cho số head Q); $b_{KV}$ là số byte mỗi giá trị (giả định 2 byte, tức lưu 16-bit; runtime có thể lưu kiểu khác). $M_{KV}$ **tăng tuyến tính theo độ dài ngữ cảnh**: cùng một mô hình, đặt `--context-length` 32.768 thay vì 4.096 làm KV cache lớn gấp 8 lần (Ví dụ 2). Tài liệu Hugging Face minh hoạ với mô hình `bigcode/octocoder`: nếu mỗi head có K/V riêng thì ở 16.000 token KV cache cần khoảng 15 GB ở float16; vì mô hình này thực tế dùng Multi-Query Attention (MQA, một cặp K/V chung cho mọi head), con số giảm xuống dưới 400 MB [W96]. Đây là ví dụ cùng chiều với Ví dụ 2: chia sẻ K/V (MQA, GQA) làm KV cache nhỏ đi nhiều lần so với phép tính dùng đủ mọi head.

**Bộ đệm tính toán** ($M_{\text{đệm}}$) phụ thuộc runtime và cấu hình, bài giảng không có công thức có nguồn; giá trị thật phải đo hoặc xem ước lượng của LM Studio. Lệnh `lms load --estimate-only <model_key>` in ước lượng bộ nhớ rồi thoát mà không nạp; bộ ước lượng tính tới độ dài ngữ cảnh, flash attention, mô hình có thị giác hay không, và phản ánh các cờ `--context-length`, `--gpu` [W86].

**GPU offload.** Cờ `--gpu` của `lms load` nhận giá trị 0–1, `off` hoặc `max`: `--gpu 0.5` offload 50% số lớp lên GPU, `--gpu max` offload toàn bộ, `--gpu off` chỉ chạy CPU [W86]. Đây là cách dùng khả năng suy luận lai CPU+GPU của llama.cpp khi mô hình lớn hơn VRAM [W77]. Lệnh chạy mẫu trong model card Qwen dùng cờ `-ngl 80` của `llama-cli` cho cùng mục đích [W78].

Về tốc độ, tài liệu Hugging Face nhận xét: trong giải mã tự hồi quy, các vector key–value phải được nạp lại ở mỗi bước, và băng thông bộ nhớ cho việc nạp lại liên tục này có thể thành nút thắt thời gian nghiêm trọng [W96]. Hệ quả để nhớ: mô hình nhỏ hơn (lượng tử hoá thấp bit hơn), ngữ cảnh ngắn hơn và đưa nhiều lớp lên GPU hơn thường giúp sinh nhanh hơn, nhưng mức tăng cụ thể **phải đo** trên máy thật (mục 3.4).

### 3.4 LM Studio: nạp mô hình, máy chủ cục bộ và đo tokens/s
**Các bước sử dụng** (theo tài liệu LM Studio):
1. Tìm và tải mô hình GGUF trong tab Discover (cần mạng) hoặc nạp tay tệp đã tải ở nơi khác [W84].
2. Nạp mô hình bằng giao diện hoặc CLI: `lms load <model_key> --context-length 4096 --gpu max --identifier qwen-lab` [W86]. Cờ `--ttl` cho phép tự gỡ mô hình sau một khoảng thời gian không dùng [W86].
3. Bật máy chủ cục bộ. Các endpoint tương thích OpenAI gồm `GET /v1/models`, `POST /v1/chat/completions`, `POST /v1/embeddings`, `POST /v1/completions`, `POST /v1/responses`; ví dụ trong tài liệu dùng `http://localhost:1234/v1` (giả định cổng 1234) và nói có thể dùng lại client OpenAI có sẵn bằng cách đổi "base URL" [W83]. Đây là điểm nối với FastAPI ở mục 3.7.
4. Ngoài ra LM Studio có REST API riêng. Bản v0 trả thêm khối `stats` gồm `tokens_per_second`, `time_to_first_token`, `generation_time`, `stop_reason` và khối `usage` (`prompt_tokens`, `completion_tokens`, `total_tokens`); trang tài liệu khuyên dùng API v1 cho dự án mới [W87] (đây là REST API v1 riêng của LM Studio, khác với các endpoint `/v1/...` tương thích OpenAI ở bước 3 dù trùng chữ "v1"). Bài này dùng v0 chỉ để đọc `stats` khi đo.

**Định nghĩa chỉ số đo** (dùng thống nhất trong lab và báo cáo đồ án; định nghĩa là của học phần, tên trường lấy từ [W87]):

| Chỉ số | Định nghĩa | Đơn vị |
|---|---|---|
| TTFT (time to first token) | Thời gian từ lúc gửi yêu cầu tới khi có token sinh đầu tiên; gồm xử lý prompt | giây |
| Tốc độ sinh | $v = n_{out} / t_{sinh}$, với $n_{out}$ = `completion_tokens`, $t_{sinh}$ = `generation_time` | token/s |
| Thời gian đầu–cuối | Đồng hồ phía client từ lúc gửi tới lúc nhận đủ phản hồi | giây |
| Thông lượng đầu–cuối | $n_{out}$ / thời gian đầu–cuối | token/s |
| RAM/VRAM | Bộ nhớ dùng thêm sau khi nạp mô hình so với trước khi nạp, ghi kèm `--context-length` và `--gpu` | GB |

Kiểm tra định nghĩa trên ví dụ của tài liệu: phản hồi mẫu của `/api/v0/completions` có `completion_tokens` 9, `generation_time` 0,156 s và `tokens_per_second` 57,69... [W87]; $9 / 0{,}156 = 57{,}69$, khớp định nghĩa tốc độ sinh. Phản hồi mẫu của `/api/v0/chat/completions` (53 token, TTFT 0,111 s, `generation_time` 0,954 s) ghi 51,437 token/s [W87], trong khi $53/0{,}954 = 55{,}56$ và $53/(0{,}954 + 0{,}111) = 49{,}77$; tài liệu không định nghĩa công thức, nên **báo cáo phải tự tính và nêu rõ định nghĩa** thay vì chép một con số mà không biết nó đo gì.

**Quy trình đo đề xuất** (khung của giảng viên cho lab tuần 10 và tiêu chí 3 của S01):
1. Ghi cấu hình máy: CPU, RAM, GPU và VRAM, hệ điều hành; tên tệp GGUF và kiểu lượng tử hoá; `--context-length`, `--gpu`.
2. Ghi bộ nhớ đang dùng trước khi nạp (Task Manager trên Windows, Activity Monitor trên macOS, hoặc công cụ giám sát GPU của hãng); chạy `lms load --estimate-only` để có ước lượng [W86]; nạp mô hình rồi ghi lại bộ nhớ.
3. Chạy một lần "khởi động" và bỏ kết quả; sau đó chạy cùng một prompt 5 lần với `temperature` thấp và `max_tokens` cố định, ghi `usage` và `stats` [W87] cùng thời gian đầu–cuối đo ở client.
4. Báo cáo trung vị của 5 lần; lặp lại với ít nhất 2 cấu hình (ví dụ `Q4_K_M` và `Q8_0`, hoặc `--gpu max` và `--gpu off`) để có so sánh.

**Mã minh hoạ, chưa chạy trong phiên biên soạn** (cần LM Studio đang chạy máy chủ ở cổng 1234 và một mô hình đã nạp; tên mô hình lấy theo identifier trong LM Studio [W83]):

```python
import statistics, time
import httpx

URL = "http://localhost:1234/api/v0/chat/completions"     # REST API v0 có khối stats [W87]
body = {"model": "qwen-lab",                                # identifier đặt bằng lms load --identifier [W86]
        "messages": [{"role": "user", "content": "Giải thích ngắn gọn lãi suất kép là gì."}],
        "temperature": 0.2, "max_tokens": 200, "stream": False}

ket_qua = []
for lan in range(6):                                        # lần 0 là khởi động, bỏ đi
    t0 = time.perf_counter()
    d = httpx.post(URL, json=body, timeout=300).json()
    dau_cuoi = time.perf_counter() - t0
    if "stats" not in d:                                    # khối stats là phần mở rộng của REST API riêng của LM Studio [W87]
        raise RuntimeError("Phản hồi không có khối 'stats': kiểm tra URL là /api/v0/chat/completions, "
                           "không phải endpoint tương thích OpenAI /v1/chat/completions")
    n_out, s = d["usage"]["completion_tokens"], d["stats"]
    if lan == 0:
        continue
    v = n_out / s["generation_time"]                        # tốc độ sinh theo định nghĩa của học phần
    ket_qua.append((s["time_to_first_token"], v, n_out / dau_cuoi))
    print(lan, n_out, s["time_to_first_token"], round(v, 2), s["tokens_per_second"], round(dau_cuoi, 3))

ttft, toc_do, thong_luong = (statistics.median(c) for c in zip(*ket_qua))
print(f"Trung vị: TTFT {ttft:.3f} s | sinh {toc_do:.1f} token/s | đầu-cuối {thong_luong:.1f} token/s")
```

[Cần bổ sung tài liệu: cấu hình phòng máy (RAM, GPU/VRAM) và phiên bản LM Studio cài được cho lớp; nếu phòng máy không cài được LM Studio, cần chốt phương án thay thế cho tiêu chí 3 của S01 (máy cá nhân của sinh viên hoặc bảng số đo do giảng viên đo trước); liên quan điểm 4 trong mục "Các điểm cần giảng viên xác nhận khi duyệt" của đề cương.]

### 3.5 Khung phân tích đánh đổi API – cục bộ – fine-tune
Câu tự luận 2 Chương 3 yêu cầu phân tích đánh đổi giữa gọi API mô hình thương mại bên ngoài và fine-tune một mô hình mã nguồn mở bằng LoRA/QLoRA triển khai trên hạ tầng nội bộ, cho một tổ chức tài chính cần bảo mật dữ liệu tuyệt đối và nắm vững thuật ngữ [S01, Chương 3, Câu hỏi ôn tập]. CLO4 mở rộng thành bốn trục chi phí, bảo mật, độ trễ, chất lượng (đề cương, CLO4). Bảng dưới là khung của học phần; mỗi ô có căn cứ ghi nguồn, phần còn lại là nhận định cần kiểm chứng bằng số đo.

| Trục | (A) API thương mại | (B) LLM mở chạy cục bộ (GGUF) | (C) Fine-tune (LoRA/QLoRA) rồi chạy nội bộ |
|---|---|---|---|
| Chi phí | Biến đổi theo token: trả theo triệu token vào và ra, giá ra cao hơn giá vào (ví dụ Gemini 3.5 Flash 1,50 USD vào, 9,00 USD ra mỗi 1M token; giá ra gồm cả thinking tokens) [W95] | Chủ yếu cố định: máy, điện, người vận hành; không trả theo token (khung của giảng viên, Ví dụ 4) | Như (B) cộng chi phí chuẩn bị dữ liệu, huấn luyện; adapter nhỏ, gộp được [W65]; thêm độ phức tạp [S01, Chương 3, Module 3.2] |
| Bảo mật | Dữ liệu gửi ra máy chủ ngoài; ở gói miễn phí của Gemini API, nội dung được dùng để cải thiện sản phẩm ("Yes"), ở gói trả phí thì "No" [W95] | Nội dung chat không rời thiết bị, chạy ngoại tuyến được [W84] | Như (B); thêm yêu cầu quản trị dữ liệu huấn luyện (ẩn danh hoá, xem Tuần 9, mục 3.7) |
| Độ trễ | Phụ thuộc mạng và hàng đợi của nhà cung cấp, nhóm không điều khiển được (phải đo) | Phụ thuộc phần cứng, kiểu lượng tử hoá, ngữ cảnh, offload (mục 3.3, 3.4) [S01, Chương 3, Câu hỏi ôn tập] | Như (B); LoRA đã gộp không thêm độ trễ suy luận [W65] |
| Chất lượng | Thường dùng được mô hình lớn hơn nhiều so với máy cá nhân chạy nổi (nhận định, phải đo bằng Evals) | Mô hình nhỏ, lượng tử hoá có thể mất độ chính xác (ppl, KL divergence) [W76] | Cải thiện thuật ngữ, định dạng, giọng văn; tri thức mới thì RAG hợp hơn [S01, Chương 3, Module 3.2][W74] |

Ba công thức chi phí dùng trong Ví dụ 4 và báo cáo đồ án:

$$
C_{API} = \frac{T_{vào} \cdot p_{vào} + T_{ra} \cdot p_{ra}}{10^6}
\qquad
C_{cb} = \frac{G_{máy}}{n_{kh}} + P \cdot h \cdot d \cdot g_{điện} + C_{vh}
\qquad
Q^{*} = \frac{C_{cb}}{c_{yc}}
$$

Trong đó: $T_{vào}$, $T_{ra}$ là số token vào và ra mỗi tháng; $p_{vào}$, $p_{ra}$ là giá mỗi 1M token [W95]; $G_{máy}$ là giá máy, $n_{kh}$ là số tháng khấu hao; $P$ là công suất tiêu thụ (kW), $h$ giờ chạy mỗi ngày, $d$ ngày mỗi tháng, $g_{điện}$ giá điện mỗi kWh; $C_{vh}$ là chi phí vận hành (người, bảo trì); $c_{yc}$ là chi phí API cho một yêu cầu; $Q^{*}$ là số yêu cầu mỗi tháng mà tại đó hai phương án tốn ngang nhau (điểm hoà vốn). Đây là mô hình chi phí giản lược của giảng viên: chưa tính khả năng phục vụ đồng thời, dự phòng, chênh lệch chất lượng. Trang giá ghi giá ra của Gemini gồm cả thinking tokens [W95]; nếu mô hình bật chế độ suy nghĩ, $T_{ra}$ phải cộng cả số token suy nghĩ chứ không chỉ token hiển thị trong câu trả lời.

Khi các phương án không bị loại bởi ràng buộc cứng, có thể so sánh bằng **điểm có trọng số** (khung của giảng viên):

$$
S_j = \sum_{i=1}^{4} w_i \, s_{ij}, \qquad \sum_i w_i = 1
$$

với $s_{ij} \in \{1, \dots, 5\}$ là điểm của phương án $j$ trên trục $i$ và $w_i$ là trọng số do bài toán quyết định. Điểm $s_{ij}$ phải có căn cứ (số đo, bảng giá, điều khoản dữ liệu); trọng số phải giải thích bằng yêu cầu nghiệp vụ.

```mermaid
flowchart TD
  S["Bài toán doanh nghiệp"] --> R{"Dữ liệu có được phép rời hạ tầng nội bộ?"}
  R -- "Không" --> L["Chỉ xét (B) cục bộ và (C) fine-tune nội bộ"]
  R -- "Có, theo điều khoản gói trả phí" --> A["Xét cả (A) API"]
  L --> H{"Phần cứng chạy nổi mô hình đủ tốt? (mục 3.3, đo ở mục 3.4)"}
  H -- "Không" --> U["Nâng cấp phần cứng, mô hình nhỏ hơn, hoặc xem lại ràng buộc"]
  H -- "Có" --> Q{"Đường cơ sở (B) đạt chất lượng trên tập kiểm tra?"}
  Q -- "Có" --> B["Chọn (B)"]
  Q -- "Không: sai thuật ngữ, định dạng" --> C["Chọn (C) LoRA/QLoRA (Tuần 9)"]
  Q -- "Không: thiếu tri thức nội bộ, thay đổi thường xuyên" --> G["Thêm RAG (Tuần 11)"]
  A --> T["Tính chi phí theo token, điểm hoà vốn, đo độ trễ, so điểm có trọng số"]
```

Căn cứ pháp lý cho nút "Dữ liệu có được phép rời hạ tầng nội bộ?" được trình bày ở Tuần 15, mục 3.3: theo Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15, dùng nền tảng ở nước ngoài để xử lý dữ liệu cá nhân thu thập tại Việt Nam là chuyển dữ liệu cá nhân xuyên biên giới, phải lập hồ sơ đánh giá tác động (Điều 20) [W150, tr.24–25]. Vì vậy, với phương án (A) gửi dữ liệu khách hàng tới API ở nước ngoài, phải xét Điều 20 trước khi so chi phí. Quy định riêng của ngành tài chính chưa được trình bày trong học phần.

### 3.6 FastAPI cơ bản: endpoint, Pydantic, phản hồi và lỗi
Giáo trình đặt kiến trúc dịch vụ ở Module 4.3: xây dựng RESTful API hiệu năng cao với FastAPI hoặc Flask, rồi container hoá bằng Docker [S01, Chương 4, Module 4.3]; đồ án tốt nghiệp yêu cầu đóng gói backend bằng FastAPI và Docker [S01, Chương 4, Đề bài Đồ án Tốt nghiệp]. Tuần này học phần FastAPI; Docker ở Tuần 14.

**Ứng dụng và endpoint.** Ứng dụng tối thiểu tạo `app = FastAPI()` và khai báo một hàm xử lý bằng decorator `@app.get("/")`; tài liệu gọi đây là *path operation decorator*: hàm bên dưới xử lý các yêu cầu tới đường dẫn `/` với *operation* `get`, trong đó "operation" là một phương thức HTTP; thường dùng POST để tạo dữ liệu, GET để đọc, PUT để cập nhật, DELETE để xoá [W88]. Chạy bằng `fastapi dev main.py`, mở `http://127.0.0.1:8000`; tài liệu tương tác tự sinh ở `/docs` (Swagger UI) và `/redoc`, lược đồ thô ở `/openapi.json` [W88].

**Thân yêu cầu bằng Pydantic.** Khai báo một lớp kế thừa `BaseModel` rồi dùng nó làm kiểu tham số của hàm xử lý; khi đó FastAPI đọc thân yêu cầu dạng JSON, chuyển kiểu khi cần, kiểm tra dữ liệu (sai thì trả lỗi chỉ rõ chỗ sai và sai gì), đưa dữ liệu vào tham số, và sinh JSON Schema vào lược đồ OpenAPI [W89]. Trường có giá trị mặc định thì không bắt buộc; không có mặc định thì bắt buộc; dùng `None` làm mặc định để trường là tuỳ chọn [W89]. Ràng buộc từng trường đặt bằng `Field`: `ge`, `le`, `gt`, `lt` chỉ áp cho số; `min_length`, `max_length` áp cho đối tượng có độ dài; `default`, `description`, `examples` [W94].

**Mô hình phản hồi.** Khai báo kiểu trả về của hàm (hoặc tham số `response_model` của decorator) để FastAPI kiểm tra dữ liệu trả về (nếu thiếu trường thì trả lỗi máy chủ thay vì trả dữ liệu sai), thêm JSON Schema của phản hồi vào OpenAPI, tuần tự hoá bằng Pydantic, và quan trọng nhất là **giới hạn, lọc** dữ liệu đầu ra theo kiểu đã khai báo, điều tài liệu nhấn mạnh là quan trọng cho bảo mật [W90]. Với dịch vụ LLM, điều này giúp không vô tình trả ra các trường nội bộ (prompt hệ thống, khoá, thông tin máy chủ).

**Lỗi.** Trả lỗi HTTP bằng cách `raise HTTPException(status_code=..., detail=...)`; vì là ngoại lệ nên dùng `raise` chứ không `return`, và việc xử lý yêu cầu dừng ngay; `detail` có thể là giá trị bất kỳ chuyển được sang JSON [W91]. Khi yêu cầu chứa dữ liệu không hợp lệ, FastAPI phát sinh `RequestValidationError` và có sẵn trình xử lý mặc định; ví dụ ghi đè trong tài liệu trả mã 422 kèm danh sách lỗi có `loc`, `msg`, `type` [W91]. Ví dụ 5 chạy thử xác nhận trình xử lý mặc định của FastAPI 0.168.3 trả mã 422 với mã lỗi Pydantic như `string_too_short`, `less_than_equal`, `missing` (cùng họ mã lỗi đã gặp ở Tuần 6 [W52]).

**`def` hay `async def`.** Nếu thư viện gọi bằng `await` thì khai báo `async def`; nếu dùng thư viện giao tiếp với hệ thống khác (CSDL, API, tệp) mà không hỗ trợ `await` thì khai báo `def` thường; không chắc thì dùng `def` [W93]. Hàm `def` được chạy trong một threadpool bên ngoài rồi được await, thay vì gọi trực tiếp (vốn sẽ chặn máy chủ) [W93]. Lời gọi LLM đồng bộ (ví dụ `httpx.post`, hoặc `client.models.generate_content` của Tuần 6) là lời gọi chặn, nên Ví dụ 5 dùng `def`.

**Kiểm thử.** `TestClient` (cần cài `httpx`, dựa trên HTTPX) nhận ứng dụng FastAPI và gửi yêu cầu như một client mà không cần bật máy chủ; hàm kiểm thử là `def` thường, đặt tên bắt đầu bằng `test_` theo quy ước pytest [W92].

| Mã trạng thái | Khi nào xảy ra trong dịch vụ của bài này | Nguồn |
|---|---|---|
| 200 | Yêu cầu hợp lệ, LLM trả lời | [W88] (phản hồi mặc định), kết quả chạy Ví dụ 5 |
| 422 | Thân yêu cầu sai kiểu, thiếu trường, vi phạm ràng buộc `Field` | [W91], kết quả chạy Ví dụ 5 |
| 503 | Dịch vụ tự `raise HTTPException(503)` khi máy chủ LLM không phản hồi (quy ước của bài) | [W91] |
| 405 | Gọi sai phương thức (ví dụ GET vào endpoint chỉ có POST) | kết quả chạy, câu hỏi 7 |

### 3.7 Bọc LLM thành dịch vụ
Thiết kế của học phần cho lab tuần 10 và đồ án (khung của giảng viên): dịch vụ HTTP có **một giao diện cố định** (endpoint, lược đồ yêu cầu và phản hồi), còn phần gọi LLM là một hàm có chữ ký thống nhất `goi(cau_hoi, max_tokens, temperature) -> dict` có thể đổi giữa ba hiện thực:

```mermaid
flowchart LR
  C["Client: web, Postman, bộ Evals"] -->|"POST /v1/hoi (JSON)"| F["FastAPI: kiểm tra bằng Pydantic"]
  F --> G["GOI_LLM(cau_hoi, max_tokens, temperature)"]
  G --> S1["llm_gia_lap: stub, không gọi mạng (kiểm thử, phòng máy)"]
  G --> S2["LM Studio: /v1/chat/completions trên localhost (cục bộ)"]
  G --> S3["API thương mại, ví dụ Gemini qua google-genai (Tuần 6)"]
  F -->|"TraLoi: tra_loi, mo_hinh, so_token_sinh, thoi_gian_s"| C
```

Lý do chọn thiết kế này:
- **Kiểm thử không cần mô hình:** hàm giả lập (stub) trả lời xác định, giống `mock_llm` ở A2, nên kiểm thử chạy được trên mọi máy (Ví dụ 5).
- **Đổi backend để so sánh đánh đổi:** cùng một bộ câu hỏi chạy qua stub, LM Studio và API cho số liệu độ trễ, số token cùng định dạng, phục vụ báo cáo T5 của đồ án và bộ Evals ở Tuần 12. Giám sát độ trễ, tỉ lệ lỗi, chi phí token là nội dung của Module 4.3 [S01, Chương 4, Module 4.3].
- **LM Studio nói "ngôn ngữ OpenAI":** endpoint `/v1/chat/completions` nhận `model`, `messages` và trả `choices[0].message.content`, `usage.completion_tokens` (cấu trúc theo ví dụ phản hồi trong tài liệu [W87]; danh sách endpoint tương thích ở [W83]).
- **An toàn tối thiểu:** khoá API đọc từ biến môi trường như Tuần 6, không viết vào mã; `Field(max_length=...)` chặn đầu vào quá dài; phản hồi đi qua mô hình `TraLoi` nên chỉ trả các trường đã khai báo [W90]; lỗi máy chủ LLM được đổi thành mã 503 có thông điệp ngắn, không lộ chi tiết nội bộ. Guardrails đầy đủ ở Tuần 14.

## 4. Ví dụ minh hoạ

### Ví dụ 1 — Kích thước tệp GGUF của Qwen2.5-7B-Instruct: ước lượng và đối chiếu tệp thật [W75][W76][W78][W79] (CLO4 · Bloom 3)
**Đề:** Model card `Qwen/Qwen2.5-7B-Instruct-GGUF` ghi 7,61B tham số [W78]. Trang tệp của kho ghi các tệp (một số kiểu chia nhiều phần): fp16 gồm 3,95 + 3,86 + 3,86 + 3,56 GB; q8_0 gồm 3,98 + 3,94 GB + 176 MB; q6_k gồm 3,95 + 2,3 GB; q5_k_m gồm 3,99 + 1,45 GB; q4_k_m gồm 3,99 GB + 690 MB; q2_k 3,02 GB [W79]. (a) Ước lượng kích thước theo bit danh nghĩa của kiểu gốc [W75] và tính sai số so với tệp thật. (b) Suy ngược bit/trọng số hiệu dụng và so với bảng Llama 3.1 8B của llama.cpp [W76]. (c) Máy có 8 GB RAM trống cho mô hình thì tải được những tệp nào (chỉ xét trọng số)?

**Lời giải:**
- Bước 1 (tính tay một dòng): Q4_K danh nghĩa $b = 4{,}5$ [W75]: $7{,}61 \times 10^9 \times 4{,}5 / 8 = 4{,}28 \times 10^9$ byte $= 4{,}28$ GB. Tệp thật $3{,}99 + 0{,}69 = 4{,}68$ GB. Sai số $(4{,}28 - 4{,}68)/4{,}68 = -8{,}5\%$.
- Bước 2 (bit hiệu dụng): $b_{\text{hd}} = 8 \times 4{,}68 \times 10^9 / (7{,}61 \times 10^9) = 4{,}920$; bảng Llama 3.1 8B ghi Q4_K_M 4,8944 [W76], hai mô hình khác nhau nhưng cùng cỡ cho kết quả gần nhau.
- Bước 3: tính các dòng còn lại bằng mã dưới.

Mã kiểm tra (đã chạy, kết quả chép nguyên văn):

```python
# Ví dụ 1 — Kích thước tệp GGUF: ước lượng theo bit/trọng số và đối chiếu tệp thật
N = 7.61e9                                    # Qwen2.5-7B-Instruct: 7,61B tham số
B_KIEU_GOC = {"F16": 16, "Q6_K": 6.5625, "Q5_K_M": 5.5, "Q4_K_M": 4.5, "Q2_K": 2.625}  # Q5_K, Q4_K, Q2_K
TEP_THAT_GB = {"F16": 3.95 + 3.86 + 3.86 + 3.56, "Q8_0": 3.98 + 3.94 + 0.176,
               "Q6_K": 3.95 + 2.3, "Q5_K_M": 3.99 + 1.45, "Q4_K_M": 3.99 + 0.69, "Q2_K": 3.02}
print(f"{'Kiểu':<8}{'b gốc':>8}{'Ước lượng':>11}{'Tệp thật':>10}{'Sai số':>9}{'b hiệu dụng':>13}")
for kieu, that in TEP_THAT_GB.items():
    hieu_dung = that * 1e9 * 8 / N            # bit/trọng số suy ngược từ kích thước tệp
    b = B_KIEU_GOC.get(kieu)
    if b is None:
        print(f"{kieu:<8}{'—':>8}{'—':>11}{that:>9.2f}G{'—':>9}{hieu_dung:>13.3f}")
        continue
    uoc = N * b / 8 / 1e9
    print(f"{kieu:<8}{b:>8.4f}{uoc:>10.2f}G{that:>9.2f}G{100*(uoc-that)/that:>8.1f}%{hieu_dung:>13.3f}")
```

```text
Kiểu       b gốc  Ước lượng  Tệp thật   Sai số  b hiệu dụng
F16      16.0000     15.22G    15.23G    -0.1%       16.011
Q8_0           —          —     8.10G        —        8.511
Q6_K      6.5625      6.24G     6.25G    -0.1%        6.570
Q5_K_M    5.5000      5.23G     5.44G    -3.8%        5.719
Q4_K_M    4.5000      4.28G     4.68G    -8.5%        4.920
Q2_K      2.6250      2.50G     3.02G   -17.3%        3.175
```

So với bảng của llama.cpp (Llama 3.1 8B): F16 16,0005; Q8_0 8,5008; Q6_K 6,5633; Q5_K_M 5,7036; Q4_K_M 4,8944; Q2_K 3,1593 [W76]. Bit hiệu dụng của Qwen2.5-7B lệch không quá khoảng 0,03 bit so với Llama 3.1 8B ở mọi kiểu: lớn nhất ở Q4_K_M ($4{,}920 - 4{,}8944 \approx 0{,}026$ bit), các kiểu còn lại lệch 0,007–0,016 bit.

**Trả lời (c):** với 8 GB cho trọng số, tải được Q2_K (3,02), Q4_K_M (4,68), Q5_K_M (5,44), Q6_K (6,25); Q8_0 (8,10 GB) vượt; F16 (15,23 GB) vượt xa. Đây mới là trọng số; còn KV cache và bộ đệm (Ví dụ 2).

**Nhận xét:**
- Bit danh nghĩa chỉ đúng cho kiểu "thuần" (F16, Q6_K); với `_K_M` và `Q2_K` phải dùng bit hiệu dụng, nếu không sẽ ước lượng thiếu tới 17%.
- **Cảnh báo với mô hình nhỏ.** `Qwen/Qwen2.5-0.5B-Instruct` có 494.032.768 tham số (Tuần 9, Ví dụ 2) [W72][W73]; tệp q4_k_m là 491 MB [W82]. Áp bit hiệu dụng 4,8944 cho ra $494.032.768 \times 4{,}8944 / 8 = 302{,}2$ MB, thiếu 38%; bit hiệu dụng thật là $8 \times 491 \times 10^6 / 494.032.768 = 7{,}95$. Bảng embedding chiếm $151.936 \times 896 = 136.134.656$ tham số, tức 27,6% mô hình [W72], nên chỉ cần một vài tensor lớn được lưu ở độ chính xác cao hơn là bit hiệu dụng tăng mạnh; đây là giả thuyết của giảng viên, kiểm chứng bằng cách đọc metadata tensor của tệp trong trình xem GGUF trên Hub [W75] (bài tập lab). Kết luận thực hành: với mô hình nhỏ, **đọc kích thước tệp thật** thay vì ước lượng.

### Ví dụ 2 — Bộ nhớ khi chạy Qwen2.5-7B-Instruct Q4_K_M theo độ dài ngữ cảnh [W80][W96][W86][W85] (CLO4 · Bloom 3)
**Đề:** `config.json` của `Qwen/Qwen2.5-7B-Instruct` ghi `num_hidden_layers` 28, `num_attention_heads` 28, `num_key_value_heads` 4, `hidden_size` 3584 [W80]. (a) Tính KV cache mỗi token và ở ngữ cảnh 4.096, 8.192, 32.768 token (giả định lưu 16-bit); so với trường hợp giả định không dùng GQA (28 head K/V). (b) Cộng với trọng số Q4_K_M (4,68 GB, Ví dụ 1). (c) Một laptop đạt đúng mức khuyến nghị của LM Studio trên Windows (16 GB RAM, GPU 4 GB VRAM [W85]) nên nạp thế nào?

**Lời giải:**
- Bước 1: $d_{head} = 3584 / 28 = 128$.
- Bước 2 (mỗi token, GQA): $2 \times 28 \times 4 \times 128 \times 2 = 57.344$ byte.
- Bước 3 (ngữ cảnh 4.096): $57.344 \times 4.096 = 234.881.024$ byte $\approx 0{,}23$ GB.

Mã kiểm tra (đã chạy, kết quả chép nguyên văn):

```python
# Ví dụ 2 — Bộ nhớ khi chạy: trọng số + KV cache (Qwen2.5-7B-Instruct, Q4_K_M)
L, NH, NKV, H = 28, 28, 4, 3584              # config.json: số lớp, head Q, head KV, hidden_size
HD = H // NH                                  # head_dim = 128
BYTE = 2                                      # giả định KV cache lưu ở 16-bit
TRONG_SO_GB = 3.99 + 0.69                     # tệp Q4_K_M (2 phần)

def kv_gb(ctx, so_head_kv):
    return 2 * ctx * L * so_head_kv * HD * BYTE / 1e9   # 2 = K và V

print(f"KV mỗi token (GQA): {2 * L * NKV * HD * BYTE:,} byte")
for ctx in (4096, 8192, 32768):
    g, m = kv_gb(ctx, NKV), kv_gb(ctx, NH)
    print(f"ctx={ctx:>6}: KV {g:5.2f} GB (GQA, 4 head KV) | {m:6.2f} GB nếu 28 head KV | "
          f"trọng số + KV = {TRONG_SO_GB + g:5.2f} GB")
```

```text
KV mỗi token (GQA): 57,344 byte
ctx=  4096: KV  0.23 GB (GQA, 4 head KV) |   1.64 GB nếu 28 head KV | trọng số + KV =  4.91 GB
ctx=  8192: KV  0.47 GB (GQA, 4 head KV) |   3.29 GB nếu 28 head KV | trọng số + KV =  5.15 GB
ctx= 32768: KV  1.88 GB (GQA, 4 head KV) |  13.15 GB nếu 28 head KV | trọng số + KV =  6.56 GB
```

**Trả lời (c)** (lập luận của giảng viên trên số liệu đã tính):
- Trọng số Q4_K_M 4,68 GB đã lớn hơn 4 GB VRAM, nên không offload toàn bộ được; dùng `--gpu` một phần, ví dụ `--gpu 0.5` (50% số lớp lên GPU) [W86], phần còn lại chạy CPU từ RAM 16 GB (suy luận lai CPU+GPU [W77]).
- Đặt `--context-length 4096` thay vì mức tối đa 32.768 của mô hình [W78]: tiết kiệm $1{,}88 - 0{,}23 = 1{,}65$ GB KV cache.
- Chạy `lms load --estimate-only` với đúng các cờ trên để xem ước lượng của LM Studio trước khi nạp [W86]; đo thật theo mục 3.4.
- Phương án khác: Q2_K (3,02 GB) có thể vừa 4 GB VRAM nếu ngữ cảnh ngắn, nhưng bit thấp hơn thường mất độ chính xác nhiều hơn [W76], phải kiểm chất lượng; hoặc dùng mô hình 0,5B (tệp q4_k_m 491 MB [W82]; KV ở ngữ cảnh 4.096 chỉ $2 \times 4096 \times 24 \times 2 \times 64 \times 2 = 50.331.648$ byte $= 48$ MiB theo [W72]) cho lab.

**Nhận xét:** GQA giảm KV cache đúng 7 lần ở đây ($28/4$); ở ngữ cảnh 32.768, không có GQA thì riêng KV cache (13,15 GB) đã gần gấp ba trọng số, khác hẳn trường hợp đầu vào ngắn, nơi bộ nhớ chủ yếu do trọng số [W96].

### Ví dụ 3 — Đọc và kiểm tra chỉ số tốc độ từ phản hồi của LM Studio [W87][S01, Chương 3, Bài thực hành Chương 3] (CLO4 · Bloom 3)
**Đề:** (a) Dùng ví dụ phản hồi của `/api/v0/completions` trong tài liệu LM Studio (`completion_tokens` 9, `generation_time` 0,156 s, `time_to_first_token` 0,299 s, `tokens_per_second` 57,69...) [W87], tính tốc độ sinh theo định nghĩa ở mục 3.4 và thời gian sinh tổng (TTFT cộng thời gian sinh). (b) Một nhóm đo được (số liệu giả lập để luyện tính) 5 lần chạy với `completion_tokens` = 200 và `generation_time` (s) lần lượt 4,1; 3,9; 4,0; 4,4; 3,8; TTFT (s) lần lượt 0,52; 0,48; 0,50; 0,95; 0,49. Tính tốc độ sinh từng lần, trung vị tốc độ và trung vị TTFT. (c) Vì sao dùng trung vị?

**Lời giải:**
- (a) $v = 9 / 0{,}156 = 57{,}69$ token/s, khớp trường `tokens_per_second` [W87]. Thời gian tới khi xong: $0{,}299 + 0{,}156 = 0{,}455$ s; ở đây TTFT lớn hơn thời gian sinh vì câu trả lời rất ngắn.
- (b) Tốc độ: $200/4{,}1 = 48{,}78$; $200/3{,}9 = 51{,}28$; $200/4{,}0 = 50{,}00$; $200/4{,}4 = 45{,}45$; $200/3{,}8 = 52{,}63$ token/s. Sắp xếp: 45,45; 48,78; **50,00**; 51,28; 52,63 → trung vị 50,00 token/s. TTFT sắp xếp: 0,48; 0,49; **0,50**; 0,52; 0,95 → trung vị 0,50 s.
- (c) Lần 4 có TTFT 0,95 s, gần gấp đôi các lần khác (có thể do máy bận việc khác); trung bình TTFT là $(0{,}52 + 0{,}48 + 0{,}50 + 0{,}95 + 0{,}49)/5 = 0{,}588$ s, bị kéo lên bởi một lần bất thường, còn trung vị 0,50 s không đổi. Đó là lý do quy trình mục 3.4 bỏ lần khởi động và báo trung vị.

**Nhận xét:** Từ tốc độ sinh có thể ước lượng thời gian chờ của người dùng: câu trả lời 300 token ở 50 token/s cần $300/50 = 6$ s sinh, cộng TTFT. Với trợ lý chat, nên bật chế độ phản hồi luồng (streaming) để người dùng thấy chữ ngay khi có token đầu; streaming là một yêu cầu UX của Module 4.3 [S01, Chương 4, Module 4.3].

### Ví dụ 4 — Chi phí API theo token so với một máy cục bộ (bối cảnh Việt Nam, số liệu giả định) [W95][S01, Chương 3, Câu hỏi ôn tập] (CLO4 · Bloom 4)
**Đề:** Một công ty bán lẻ ở TP. Hồ Chí Minh (giả lập) làm trợ lý trả lời nhân viên cửa hàng về quy trình nội bộ. Tải giả định: 2.000 yêu cầu/ngày, 22 ngày làm việc/tháng; mỗi yêu cầu 1.500 token vào (câu hỏi + đoạn tài liệu chèn vào prompt) và 300 token ra. So sánh: (A1) Gemini 3.1 Flash-Lite, 0,25 USD vào và 1,50 USD ra mỗi 1M token; (A2) Gemini 3.5 Flash, 1,50 và 9,00 USD [W95]; (B) một máy trạm chạy mô hình mở cục bộ. Giả định cho (B): giá máy 60 triệu VND khấu hao 36 tháng, công suất 400 W, chạy 10 giờ/ngày, giá điện 3.000 VND/kWh, tỉ giá 26.000 VND/USD, chưa tính công vận hành; tốc độ sinh giả định 40 token/s một luồng (phải đo ở lab). Tính chi phí tháng, chi phí mỗi 1.000 yêu cầu, điểm hoà vốn, và kiểm tra máy (B) có kịp sinh đủ token mỗi ngày không.

**Lời giải:**
- Bước 1 (token/tháng): vào $2.000 \times 1.500 \times 22 = 66$ triệu; ra $2.000 \times 300 \times 22 = 13{,}2$ triệu.
- Bước 2 (A1): $66 \times 0{,}25 + 13{,}2 \times 1{,}50 = 16{,}5 + 19{,}8 = 36{,}30$ USD/tháng.
- Bước 3 (B): khấu hao $60.000.000/36 = 1.666.667$ VND; điện $0{,}4 \times 10 \times 22 \times 3.000 = 264.000$ VND; cộng $1.930.667$ VND $\approx 74{,}26$ USD/tháng.
- Bước 4: tính các dòng còn lại bằng mã.

Mã kiểm tra (đã chạy, kết quả chép nguyên văn):

```python
# Ví dụ 4 — chi phí API theo token so với máy cục bộ
GIA = {  # USD / 1 triệu token (bảng giá Standard, trang giá Gemini API)
    "Gemini 3.1 Flash-Lite": (0.25, 1.50),
    "Gemini 3.5 Flash":      (1.50, 9.00),
}
YC_NGAY, TOK_VAO, TOK_RA, NGAY = 2000, 1500, 300, 22        # giả định tải
vao_thang = YC_NGAY * TOK_VAO * NGAY / 1e6                   # triệu token vào / tháng
ra_thang  = YC_NGAY * TOK_RA  * NGAY / 1e6
print(f"Token/tháng: vào {vao_thang:.1f} triệu, ra {ra_thang:.1f} triệu")

TY_GIA = 26_000                       # giả định VND/USD
MAY, THANG_KH = 60_000_000, 36        # giả định: máy trạm 60 triệu VND, khấu hao 36 tháng
CONG_SUAT_KW, GIO_NGAY, GIA_DIEN = 0.4, 10, 3_000            # giả định 400 W, 10 giờ/ngày, 3.000 VND/kWh
khau_hao = MAY / THANG_KH
dien = CONG_SUAT_KW * GIO_NGAY * NGAY * GIA_DIEN
cuc_bo_usd = (khau_hao + dien) / TY_GIA
print(f"Cục bộ: khấu hao {khau_hao:,.0f} + điện {dien:,.0f} = {khau_hao+dien:,.0f} VND/tháng ≈ {cuc_bo_usd:.2f} USD")

for ten, (gv, gr) in GIA.items():
    thang = vao_thang * gv + ra_thang * gr
    moi_yc = (TOK_VAO * gv + TOK_RA * gr) / 1e6
    hoa_von = cuc_bo_usd / moi_yc
    print(f"{ten:<22} {thang:7.2f} USD/tháng | {moi_yc*1000:.3f} USD/1000 yêu cầu | "
          f"hoà vốn ở {hoa_von:,.0f} yêu cầu/tháng ≈ {hoa_von/NGAY:,.0f}/ngày")

# Kiểm tra năng lực của một máy cục bộ (tốc độ giả định, phải đo ở lab)
TPS = 40                                      # giả định 40 token/s, một luồng
gio_sinh = YC_NGAY * TOK_RA / TPS / 3600
print(f"Thời gian sinh token mỗi ngày ở {TPS} token/s: {gio_sinh:.2f} giờ; "
      f"một câu trả lời {TOK_RA} token mất {TOK_RA/TPS:.1f} s chưa tính thời gian xử lý prompt")
```

```text
Token/tháng: vào 66.0 triệu, ra 13.2 triệu
Cục bộ: khấu hao 1,666,667 + điện 264,000 = 1,930,667 VND/tháng ≈ 74.26 USD
Gemini 3.1 Flash-Lite    36.30 USD/tháng | 0.825 USD/1000 yêu cầu | hoà vốn ở 90,008 yêu cầu/tháng ≈ 4,091/ngày
Gemini 3.5 Flash        217.80 USD/tháng | 4.950 USD/1000 yêu cầu | hoà vốn ở 15,001 yêu cầu/tháng ≈ 682/ngày
Thời gian sinh token mỗi ngày ở 40 token/s: 4.17 giờ; một câu trả lời 300 token mất 7.5 s chưa tính thời gian xử lý prompt
```

**Phân tích (Bloom 4):**
- Chi phí: với tải này, (A1) rẻ hơn (B) khoảng một nửa; (A2) đắt gần gấp ba (B). Kết luận "API rẻ hay đắt" **phụ thuộc mô hình được chọn và tải**: điểm hoà vốn của (B) so với A1 là khoảng 4.091 yêu cầu/ngày, so với A2 chỉ khoảng 682 yêu cầu/ngày.
- Cơ cấu chi phí: 66 triệu token vào chỉ chiếm $16{,}5/36{,}3 = 45\%$ chi phí của A1 dù nhiều gấp 5 lần token ra, vì giá ra cao gấp 6 lần giá vào [W95]. Rút ngắn đoạn tài liệu chèn vào prompt giảm chi phí ít hơn so với giới hạn độ dài câu trả lời.
- Năng lực: ở 40 token/s, máy (B) cần 4,17 giờ sinh thuần mỗi ngày trên 10 giờ chạy, nhưng tải dồn vào giờ cao điểm thì yêu cầu phải xếp hàng; mỗi câu trả lời mất ít nhất 7,5 s. Cần đo tốc độ thật và thử nhiều yêu cầu đồng thời trước khi kết luận.
- Giả định về token ra: 300 token ra là token hiển thị, chưa tính thinking tokens; trang giá ghi giá ra gồm cả thinking tokens [W95], nên nếu bật suy nghĩ thì $T_{ra}$, chi phí API và điểm hoà vốn đều thay đổi (chi phí API tăng, điểm hoà vốn giảm).
- Phần chưa tính: công vận hành của (B), chi phí khi máy hỏng, thinking tokens, khác biệt chất lượng giữa mô hình cục bộ và mô hình API (đo bằng Evals ở Tuần 12), và điều khoản dữ liệu: gói trả phí của Gemini API ghi nội dung không dùng để cải thiện sản phẩm, gói miễn phí thì có [W95].
- Kiểm lại giá: bảng giá API thay đổi theo thời gian; số trong ví dụ lấy từ bản lưu đệm không rõ ngày của trang giá [W95], phải cập nhật trước khi dùng cho báo cáo.

### Ví dụ 5 — Dịch vụ FastAPI bọc LLM, kiểm thử bằng TestClient [W88][W89][W90][W91][W92][W93][W94][W83][W87] (CLO6 · Bloom 3)
**Đề:** Viết dịch vụ có `GET /health` và `POST /v1/hoi`. Thân yêu cầu gồm `cau_hoi` (chuỗi 1–2.000 ký tự), `max_tokens` (1–1.024, mặc định 256), `temperature` (0–2, mặc định 0,2). Phản hồi gồm `tra_loi`, `mo_hinh`, `so_token_sinh`, `thoi_gian_s`. Khi máy chủ LLM không phản hồi, trả 503. Kiểm thử bằng `TestClient` với hàm LLM giả lập; sau đó thay bằng hàm gọi LM Studio.

**Lời giải — tệp `dich_vu_llm.py`** (đã chạy):

```python
# dich_vu_llm.py — bọc một LLM thành dịch vụ HTTP bằng FastAPI
import time
from typing import Callable

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


class YeuCauHoi(BaseModel):                       # thân yêu cầu (request body)
    cau_hoi: str = Field(min_length=1, max_length=2000, description="Câu hỏi của người dùng")
    max_tokens: int = Field(default=256, ge=1, le=1024)
    temperature: float = Field(default=0.2, ge=0.0, le=2.0)


class TraLoi(BaseModel):                          # mô hình phản hồi (response model)
    tra_loi: str
    mo_hinh: str
    so_token_sinh: int
    thoi_gian_s: float


class LLMKhongSanSang(Exception):
    """Lỗi khi máy chủ LLM (LM Studio, API...) không phản hồi."""


def llm_gia_lap(cau_hoi: str, max_tokens: int, temperature: float) -> dict:
    """Stub: trả lời xác định, không gọi mạng. Dùng để kiểm thử dịch vụ."""
    if "sập" in cau_hoi:                          # giả lập máy chủ LLM không phản hồi
        raise LLMKhongSanSang("không kết nối được máy chủ LLM")
    van_ban = f"[giả lập] Đã nhận câu hỏi dài {len(cau_hoi)} ký tự."
    return {"text": van_ban, "completion_tokens": len(van_ban.split()), "model": "stub-0"}


GOI_LLM: Callable[[str, int, float], dict] = llm_gia_lap   # đổi sang hàm gọi LM Studio khi chạy thật

app = FastAPI(title="Dịch vụ hỏi đáp nội bộ")


@app.get("/health")
def kiem_tra():
    return {"trang_thai": "ok"}


@app.post("/v1/hoi")
def hoi(yeu_cau: YeuCauHoi) -> TraLoi:            # def thường: lời gọi LLM là lời gọi chặn
    bat_dau = time.perf_counter()
    try:
        kq = GOI_LLM(yeu_cau.cau_hoi, yeu_cau.max_tokens, yeu_cau.temperature)
    except LLMKhongSanSang as e:
        raise HTTPException(status_code=503, detail=str(e))
    return TraLoi(tra_loi=kq["text"], mo_hinh=kq["model"],
                  so_token_sinh=kq["completion_tokens"],
                  thoi_gian_s=round(time.perf_counter() - bat_dau, 3))
```

Ghi chú: stub đếm **số từ** của câu trả lời giả lập thay cho số token (chỉ để có một số nguyên); backend thật lấy `usage.completion_tokens`. Chạy máy chủ thật bằng `fastapi dev dich_vu_llm.py` rồi mở `/docs` để thử [W88].

**Kiểm thử — tệp `thu_dich_vu.py`** (đã chạy; `thoi_gian_s` được thay bằng `"..."` vì đổi mỗi lần chạy):

```python
from fastapi.testclient import TestClient
from dich_vu_llm import app

client = TestClient(app)

r = client.get("/health")
print(r.status_code, r.json())

r = client.post("/v1/hoi", json={"cau_hoi": "Phí chuyển tiền liên ngân hàng là bao nhiêu?"})
kq = r.json(); kq["thoi_gian_s"] = "..."          # thời gian thay đổi mỗi lần chạy
print(r.status_code, kq)

r = client.post("/v1/hoi", json={"cau_hoi": "", "max_tokens": 5000})
print(r.status_code, [(e["loc"], e["type"]) for e in r.json()["detail"]])

r = client.post("/v1/hoi", json={"cau_hoi": "Máy chủ sập thì sao?"})
print(r.status_code, r.json())

print(sorted(client.get("/openapi.json").json()["paths"]))
```

```text
200 {'trang_thai': 'ok'}
200 {'tra_loi': '[giả lập] Đã nhận câu hỏi dài 44 ký tự.', 'mo_hinh': 'stub-0', 'so_token_sinh': 10, 'thoi_gian_s': '...'}
422 [(['body', 'cau_hoi'], 'string_too_short'), (['body', 'max_tokens'], 'less_than_equal')]
503 {'detail': 'không kết nối được máy chủ LLM'}
['/health', '/v1/hoi']
```

Đọc kết quả:
- Yêu cầu thứ ba vi phạm **hai** ràng buộc và FastAPI báo cả hai lỗi cùng lúc, mỗi lỗi có `loc` chỉ đúng trường trong `body` [W89][W91][W94]; hàm `hoi` không hề được gọi.
- Yêu cầu thứ tư cho thấy `HTTPException` đổi lỗi nội bộ thành mã 503 với `detail` là chuỗi [W91].
- `/openapi.json` liệt kê đủ hai endpoint, tức tài liệu `/docs` đã được sinh tự động [W88][W89].

**Thay stub bằng LM Studio — tệp `lmstudio_backend.py`** (đã chạy với hai tình huống: không có LM Studio, và máy chủ giả trả JSON theo cấu trúc trong tài liệu LM Studio [W87]; **chưa chạy với LM Studio thật**):

```python
# lmstudio_backend.py — gọi LM Studio qua endpoint tương thích OpenAI
import httpx
from dich_vu_llm import LLMKhongSanSang

LMSTUDIO_URL = "http://localhost:1234/v1/chat/completions"   # cổng 1234 như ví dụ trong tài liệu


def tao_ham_lmstudio(model_id: str, client: httpx.Client | None = None):
    client = client or httpx.Client(timeout=120.0)
    def goi(cau_hoi: str, max_tokens: int, temperature: float) -> dict:
        try:
            r = client.post(LMSTUDIO_URL, json={
                "model": model_id,
                "messages": [{"role": "user", "content": cau_hoi}],
                "max_tokens": max_tokens, "temperature": temperature})
            r.raise_for_status()
        except httpx.HTTPError as e:              # ConnectError, timeout, mã 4xx/5xx
            raise LLMKhongSanSang(f"LM Studio lỗi: {type(e).__name__}")
        d = r.json()
        return {"text": d["choices"][0]["message"]["content"],
                "completion_tokens": d["usage"]["completion_tokens"],
                "model": d["model"]}
    return goi
```

```python
# thu_backend.py
import httpx
from fastapi.testclient import TestClient
import dich_vu_llm
from lmstudio_backend import tao_ham_lmstudio

client = TestClient(dich_vu_llm.app)

# (1) Không có LM Studio đang chạy: lỗi kết nối -> 503
dich_vu_llm.GOI_LLM = tao_ham_lmstudio("qwen2.5-7b-instruct")
r = client.post("/v1/hoi", json={"cau_hoi": "Xin chào"})
print(r.status_code, r.json())

# (2) Máy chủ giả trả JSON theo cấu trúc trong tài liệu LM Studio
def gia_lap(request: httpx.Request) -> httpx.Response:
    return httpx.Response(200, json={
        "model": "qwen2.5-7b-instruct",
        "choices": [{"index": 0, "finish_reason": "stop",
                     "message": {"role": "assistant", "content": "Chào bạn."}}],
        "usage": {"prompt_tokens": 12, "completion_tokens": 4, "total_tokens": 16}})
gia = httpx.Client(transport=httpx.MockTransport(gia_lap))
dich_vu_llm.GOI_LLM = tao_ham_lmstudio("qwen2.5-7b-instruct", client=gia)
kq = client.post("/v1/hoi", json={"cau_hoi": "Xin chào"}).json(); kq["thoi_gian_s"] = "..."
print(kq)
```

```text
503 {'detail': 'LM Studio lỗi: ConnectError'}
{'tra_loi': 'Chào bạn.', 'mo_hinh': 'qwen2.5-7b-instruct', 'so_token_sinh': 4, 'thoi_gian_s': '...'}
```

**Nhận xét:** Giao diện HTTP không đổi khi đổi backend: cùng lược đồ yêu cầu, cùng lược đồ phản hồi, cùng mã 503 khi backend hỏng. Đó là điều kiện để chạy một bộ câu hỏi qua nhiều backend và so sánh ở báo cáo đánh đổi. Thông điệp lỗi chỉ ghi tên loại lỗi, không ghi địa chỉ hay chi tiết máy chủ.

### Ví dụ 6 — Phân tích tình huống: trợ lý phân tích báo cáo nội bộ của một tổ chức tài chính (cải biên từ S01, số liệu giả định) (CLO4 · Bloom 4)
**Đề:** Một công ty tài chính (giả lập) cần trợ lý tóm tắt và hỏi đáp trên báo cáo phân tích nội bộ; yêu cầu: **dữ liệu không được rời hạ tầng nội bộ**, dùng đúng thuật ngữ chuyên ngành (cải biên câu tự luận 2, Chương 3 [S01, Chương 3, Câu hỏi ôn tập]). Tải: 300 yêu cầu/ngày, 22 ngày/tháng, mỗi yêu cầu 6.000 token vào (đoạn báo cáo) và 500 token ra. Ba phương án: (A) Gemini 3.5 Flash qua API trả phí; (B) Qwen2.5-7B-Instruct Q4_K_M chạy trên một máy chủ nội bộ có GPU; (C) như (B) nhưng fine-tune QLoRA cho thuật ngữ (Tuần 9) rồi chuyển sang GGUF.

**Lời giải (khung 5 bước):**
- **Bước 1, ràng buộc cứng.** "Dữ liệu không rời hạ tầng nội bộ" loại (A) ngay, bất kể giá hay chất lượng; điều khoản "không dùng để cải thiện sản phẩm" của gói trả phí [W95] không thay đổi sự thật là dữ liệu vẫn được gửi ra ngoài. Đây là động cơ bảo mật mà giáo trình nêu cho DSLM [S01, Chương 3, Module 3.2]. (Để tham khảo: chi phí (A) là $39{,}6 \times 1{,}50 + 3{,}3 \times 9{,}00 = 89{,}10$ USD/tháng với 39,6 triệu token vào và 3,3 triệu token ra hiển thị, chưa tính thinking tokens mà trang giá tính vào giá ra [W95].)
- **Bước 2, bộ nhớ.** Mỗi yêu cầu cần ngữ cảnh $6.000 + 500 = 6.500$ token; KV cache $6.500 \times 57.344 = 0{,}37$ GB; đặt `--context-length 8192` thì KV $0{,}47$ GB, cộng trọng số được $5{,}15$ GB (Ví dụ 2). Máy chủ cần GPU có VRAM trên mức này để offload toàn bộ (`--gpu max` [W86]), còn bộ đệm tính toán phải đo.
- **Bước 3, độ trễ.** 500 token ra ở tốc độ giả định 40 token/s mất $500/40 = 12{,}5$ s, chưa kể xử lý 6.000 token prompt (phải đo TTFT, mục 3.4). Với tác vụ tóm tắt báo cáo (không phải chat thời gian thực), mức này có thể chấp nhận; cần xác nhận với người dùng nghiệp vụ.
- **Bước 4, chất lượng.** (B) là mô hình 7B lượng tử hoá 4-bit, có thể mất độ chính xác so với bản gốc [W76]; thuật ngữ chuyên ngành là loại hành vi mà fine-tune ít dữ liệu dạy được [W74], nên (C) có lợi thế nếu (B) sai thuật ngữ. Báo cáo thay đổi theo kỳ là tri thức thay đổi, nên đưa vào prompt (hoặc RAG, Tuần 11), không fine-tune vào trọng số.
- **Bước 5, điểm có trọng số** (trọng số và điểm là **minh hoạ do giảng viên gán**, không phải số đo; bài làm của sinh viên phải căn cứ số đo của mình). Trọng số: bảo mật 0,4; chất lượng 0,3; chi phí 0,15; độ trễ 0,15.

| Phương án | Bảo mật | Chất lượng | Chi phí | Độ trễ | $S_j$ | Ghi chú |
|---|---|---|---|---|---|---|
| (A) API | 1 | 5 | 4 | 4 | 3,10 | Bị loại ở bước 1 |
| (B) Cục bộ | 5 | 3 | 4 | 3 | 3,95 | Đường cơ sở |
| (C) Cục bộ + QLoRA | 5 | 4 | 3 | 3 | 4,10 | Thêm chi phí dữ liệu, huấn luyện |

Ví dụ (B): $0{,}4 \times 5 + 0{,}3 \times 3 + 0{,}15 \times 4 + 0{,}15 \times 3 = 2{,}0 + 0{,}9 + 0{,}6 + 0{,}45 = 3{,}95$.

**Kết luận có điều kiện:** triển khai (B) làm đường cơ sở, đo chất lượng thuật ngữ trên một tập câu hỏi kiểm tra; chỉ chuyển sang (C) khi (B) không đạt, vì (C) thêm độ phức tạp (dữ liệu chỉ dẫn, huấn luyện, chuyển đổi) [S01, Chương 3, Module 3.2]. Ngay cả khi (A) có điểm cao hơn, ràng buộc cứng vẫn thắng điểm có trọng số; vì thế bước 1 luôn làm trước.

**Nhận xét:** Đây là khung cho tiêu chí T5 "Báo cáo phân tích đánh đổi API/local/fine-tune" (CLO4, 7,5% tổng điểm học phần) của đồ án A3 (đề cương, mục 7.3) và cho bài về nhà tuần này.

## 5. Lỗi thường gặp và hiểu lầm

| Hiểu lầm | Thực tế | Cách nhận biết (nguồn) |
|---|---|---|
| Tệp `Q4_K_M` nặng đúng $N \times 4/8$ byte | Bit danh nghĩa của Q4_K là 4,5; bit hiệu dụng của Q4_K_M khoảng 4,89–4,92; mô hình nhỏ còn lệch nhiều hơn | So kích thước tệp thật với ước lượng (Ví dụ 1; [W75][W76]) |
| Đủ RAM cho tệp GGUF là chạy được | Còn KV cache tăng theo `--context-length` và bộ đệm tính toán | Dùng `lms load --estimate-only` trước khi nạp (Ví dụ 2; [W86][W96]) |
| Đặt ngữ cảnh tối đa cho "chắc ăn" | KV cache tăng tuyến tính: 32.768 token tốn gấp 8 lần 4.096 token | Bộ nhớ tăng mạnh khi tăng `--context-length` (Ví dụ 2; [W96]) |
| Lượng tử hoá không ảnh hưởng chất lượng | Có thể mất độ chính xác, đo bằng ppl hoặc KL divergence; bit thấp hơn thường mất nhiều hơn | So câu trả lời của hai mức lượng tử trên cùng tập câu hỏi ([W76]) |
| GPU yếu thì không chạy được LLM cục bộ | llama.cpp/LM Studio chạy lai CPU+GPU, offload một phần số lớp | `--gpu 0.5`, `--gpu off` ([W77][W86]) |
| `tokens_per_second` là một con số ai cũng hiểu giống nhau | Phải nêu định nghĩa (có tính TTFT hay không); ví dụ trong tài liệu LM Studio có số không khớp công thức đơn giản | Tự tính $n_{out}/t_{sinh}$ và ghi định nghĩa (mục 3.4; [W87]) |
| Đo một lần là đủ | Lần đầu thường có chi phí khởi động; có lần bất thường | Bỏ lần khởi động, báo trung vị 5 lần (Ví dụ 3) |
| Chạy cục bộ luôn rẻ hơn API | Tuỳ mô hình API và tải: ở Ví dụ 4, Flash-Lite rẻ hơn máy cục bộ, Flash đắt hơn | Tính điểm hoà vốn (Ví dụ 4; [W95]) |
| Dùng API gói miễn phí cho dữ liệu nội bộ là ổn | Ở gói miễn phí của Gemini API, nội dung được dùng để cải thiện sản phẩm | Đọc cột "Used to improve our products" trên trang giá ([W95]) |
| Gói API trả phí đáp ứng yêu cầu "dữ liệu không rời nội bộ" | Dữ liệu vẫn gửi ra máy chủ ngoài; điều khoản chỉ quy định cách dùng | Kiểm ràng buộc cứng trước điểm có trọng số (Ví dụ 6) |
| `return HTTPException(...)` để báo lỗi | Phải `raise`; `return` sẽ trả đối tượng như dữ liệu thường | Client nhận mã 200 thay vì mã lỗi ([W91]) |
| Phải tự viết mã kiểm tra kiểu và trả 422 | Khai báo `BaseModel` + `Field`, FastAPI tự kiểm tra và trả lỗi chi tiết | Xem `detail[].loc`, `type` (Ví dụ 5; [W89][W91][W94]) |
| Khai báo `async def` cho mọi endpoint gọi LLM | Nếu thư viện không hỗ trợ `await`, dùng `def` để chạy trong threadpool, tránh chặn máy chủ | Máy chủ không phục vụ yêu cầu khác khi đang chờ LLM ([W93]) |
| Trả nguyên `dict` từ LLM ra ngoài | Khai báo mô hình phản hồi để kiểm tra và lọc dữ liệu đầu ra | Phản hồi có trường lạ, lộ thông tin nội bộ ([W90]) |
| Kiểm thử dịch vụ phải bật mô hình thật | Dùng `TestClient` với hàm LLM giả lập | Kiểm thử chạy được không cần mạng, GPU (Ví dụ 5; [W92]) |

## 6. Tóm tắt
- LLM cục bộ: LM Studio tải và chạy mô hình lượng tử hoá GGUF ngoại tuyến; giới hạn chính là RAM/VRAM/GPU của máy [S01, Chương 3, Module 3.2; Câu hỏi ôn tập][W84][W85]. GGUF là định dạng nhị phân chứa tensor và metadata, tối ưu cho suy luận, gắn với llama.cpp [W75][W77].
- Lượng tử hoá giảm kích thước, có thể tăng tốc, có thể mất độ chính xác [W76]. Kích thước tệp $\approx N \cdot b_{\text{hd}}/8$; Q4_K_M khoảng 4,9 bit/trọng số hiệu dụng; Qwen2.5-7B: F16 15,23 GB, Q4_K_M 4,68 GB, Q2_K 3,02 GB [W75][W76][W79].
- Bộ nhớ khi chạy = trọng số + KV cache + bộ đệm; $M_{KV} = 2 \cdot n_{ctx} \cdot L \cdot n_{kv} \cdot d_{head} \cdot b_{KV}$, GQA giảm KV theo tỉ lệ $n_{head}/n_{kv}$; Qwen2.5-7B: 57.344 byte/token [W80][W96]. Dùng `--context-length`, `--gpu`, `--estimate-only` để điều chỉnh và ước lượng [W86].
- Đo: TTFT, tốc độ sinh $n_{out}/t_{sinh}$, thời gian đầu–cuối, RAM/VRAM; bỏ lần khởi động, báo trung vị, ghi rõ cấu hình và định nghĩa [W87].
- Đánh đổi: kiểm ràng buộc cứng trước (dữ liệu có được rời nội bộ không), rồi so chi phí theo token và điểm hoà vốn, độ trễ đo được, chất lượng đo bằng tập kiểm tra; điểm có trọng số chỉ dùng khi các phương án đều hợp lệ [S01, Chương 3, Câu hỏi ôn tập][W95].
- FastAPI: `@app.get/post`, thân yêu cầu `BaseModel` + `Field`, kiểu trả về/`response_model` để kiểm tra và lọc đầu ra, `raise HTTPException`, lỗi dữ liệu trả 422, `def` cho lời gọi chặn, `TestClient` để kiểm thử [W88]–[W94].
- Bọc LLM: giao diện HTTP cố định, backend đổi được (stub, LM Studio qua endpoint tương thích OpenAI, API) [W83][W87]; Docker và giám sát ở Tuần 14 [S01, Chương 4, Module 4.3].

## 7. Câu hỏi ôn tập
1. GGUF khác safetensors ở điểm nào? Vì sao một mô hình đã tải về LM Studio vẫn chạy được khi rút cáp mạng, và những thao tác nào khi đó không làm được? *(CLO4 · Bloom 2)* [W75][W84]
2. Một mô hình 13B tham số. Ước lượng kích thước tệp ở Q6_K theo bit danh nghĩa, và ở Q4_K_M theo bit hiệu dụng 4,8944 của bảng llama.cpp. Giải thích vì sao với Q4_K_M không nên dùng 4,5 bit. *(CLO4 · Bloom 3)* [W75][W76]
3. Với `Qwen/Qwen2.5-0.5B-Instruct` (`hidden_size` 896, 14 head Q, 2 head KV, 24 lớp), tính KV cache mỗi token và ở ngữ cảnh 32.768 token (16-bit), ghi kết quả bằng byte và MiB. *(CLO4 · Bloom 3)* [W72][W96]
4. Phản hồi LM Studio có `completion_tokens` 120, `time_to_first_token` 0,3 s, `generation_time` 2,4 s. Tính tốc độ sinh, thời gian từ lúc gửi tới khi xong (bỏ qua mạng) và thông lượng đầu–cuối. Vì sao hai tốc độ khác nhau? *(CLO4 · Bloom 3)* [W87]
5. Làm lại Ví dụ 4 với 5.000 yêu cầu/ngày (các giả định khác giữ nguyên). Tính chi phí tháng của hai mô hình Gemini và số giờ sinh token mỗi ngày của máy cục bộ ở 40 token/s. Một máy cục bộ còn đáp ứng được không? Đề xuất hướng xử lý. *(CLO4 · Bloom 4)* [W95]
6. Viết endpoint `POST /v1/tom-tat` nhận `van_ban` (chuỗi 20–10.000 ký tự) và `so_cau` (số nguyên 1–5, mặc định 3), trả về `tom_tat` (chuỗi) và `so_cau` (số nguyên), dùng hàm LLM giả lập; viết 2 hàm kiểm thử: một yêu cầu hợp lệ (mã 200) và một yêu cầu có `so_cau` = 9 (mã 422). *(CLO6 · Bloom 3)* [W89][W90][W92][W94]
7. Với dịch vụ ở Ví dụ 5, dự đoán mã trạng thái (và mã lỗi Pydantic nếu có) của: (a) `{"cau_hoi": "abc", "temperature": 3}`; (b) `{}`; (c) `{"cau_hoi": "ok", "max_tokens": "100"}`; (d) `{"cau_hoi": "Máy chủ sập?"}`; (e) gửi `GET /v1/hoi`. *(CLO6 · Bloom 3)* [W89][W91]
8. Giải thích vì sao endpoint gọi `httpx.post` (đồng bộ) tới LM Studio nên khai báo bằng `def` chứ không phải `async def`, và FastAPI xử lý hàm `def` thế nào. *(CLO6 · Bloom 2)* [W93]
9. Một trường đại học muốn chatbot tư vấn tuyển sinh trả lời từ thông tin tuyển sinh **công khai**, tải tăng vọt trong 2 tháng cao điểm và rất thấp các tháng còn lại. Phân tích theo bốn trục và kết luận nên chọn API thương mại hay LLM cục bộ; nêu rõ điều kiện làm kết luận thay đổi. So sánh với Ví dụ 6. *(CLO4 · Bloom 4)* [S01, Chương 3, Câu hỏi ôn tập][W95][W84]
10. Thiết kế giao diện dịch vụ (endpoint, lược đồ yêu cầu/phản hồi, mã lỗi) và cơ chế chọn backend (stub/LM Studio/API) cho đề tài đồ án của nhóm, sao cho bộ Evals ở Tuần 12 chạy được trên cả ba backend mà không sửa mã Evals. Trình bày bằng sơ đồ và lược đồ Pydantic. *(CLO6 · Bloom 6)* [S01, Chương 4, Module 4.3][W83][W90]

**Đáp án gợi ý (dành cho giảng viên):**
- Câu 1: GGUF chứa cả tensor và metadata chuẩn hoá, tối ưu nạp/lưu cho suy luận; safetensors chỉ chứa tensor [W75]. LM Studio chạy hoàn toàn ngoại tuyến khi đã có tệp mô hình; không tìm/tải được mô hình mới, không tải runtime, không cập nhật ứng dụng [W84].
- Câu 2: Q6_K: $13 \times 10^9 \times 6{,}5625/8 = 10{,}66$ GB; Q4_K_M: $13 \times 10^9 \times 4{,}8944/8 = 7{,}95$ GB. Dùng 4,5 bit sẽ ước lượng thiếu vì bit hiệu dụng của biến thể `_M` lớn hơn bit danh nghĩa của Q4_K (Ví dụ 1: thiếu 8,5% với Qwen2.5-7B) [W75][W76].
- Câu 3: $d_{head} = 896/14 = 64$; mỗi token $2 \times 24 \times 2 \times 64 \times 2 = 12.288$ byte; ở 32.768 token: $402.653.184$ byte $= 384$ MiB ($\approx 0{,}40$ GB).
- Câu 4: tốc độ sinh $120/2{,}4 = 50{,}0$ token/s; thời gian tới khi xong $0{,}3 + 2{,}4 = 2{,}7$ s; thông lượng đầu–cuối $120/2{,}7 = 44{,}44$ token/s; khác nhau vì thông lượng đầu–cuối tính cả TTFT (xử lý prompt).
- Câu 5: token/tháng: vào 165 triệu, ra 33 triệu; Flash-Lite $165 \times 0{,}25 + 33 \times 1{,}50 = 90{,}75$ USD; Flash $165 \times 1{,}50 + 33 \times 9{,}00 = 544{,}50$ USD; giờ sinh $5.000 \times 300 / 40 / 3600 = 10{,}42$ giờ, vượt 10 giờ chạy mỗi ngày ngay cả khi tải đều, nên một máy ở tốc độ giả định không đủ. Hướng xử lý đúng: đo tốc độ thật, xét phục vụ đồng thời, thêm máy (chi phí cục bộ tăng, so lại với Flash-Lite), giảm `max_tokens`, hoặc dùng mô hình nhỏ hơn rồi kiểm chất lượng. Chấm theo lập luận.
- Câu 6: lớp yêu cầu `van_ban: str = Field(min_length=20, max_length=10000)`, `so_cau: int = Field(default=3, ge=1, le=5)`; lớp phản hồi hai trường; hàm xử lý `def ... -> TomTat`; kiểm thử theo mẫu `TestClient` [W92]. Yêu cầu `so_cau=9` cho 422 với `type` `less_than_equal` (cùng cơ chế dòng 3 của Ví dụ 5).
- Câu 7 (đã chạy với `dich_vu_llm.py`): (a) 422, `temperature` → `less_than_equal`; (b) 422, `cau_hoi` → `missing`; (c) 200 — chuỗi `"100"` được chuyển thành số nguyên (FastAPI "chuyển kiểu khi cần" [W89]); (d) 503 với `detail` "không kết nối được máy chủ LLM"; (e) 405 `Method Not Allowed` vì đường dẫn chỉ khai báo POST.
- Câu 8: `httpx.post` không dùng `await` và chặn tới khi LM Studio trả lời; tài liệu FastAPI khuyên dùng `def` cho thư viện giao tiếp không hỗ trợ `await`; hàm `def` được chạy trong threadpool bên ngoài rồi được await, nên máy chủ vẫn phục vụ yêu cầu khác; nếu viết `async def` mà gọi hàm chặn thì sẽ chặn vòng sự kiện [W93].
- Câu 9: dữ liệu công khai nên ràng buộc bảo mật mềm (vẫn tránh gói miễn phí nếu câu hỏi có thông tin cá nhân của thí sinh, vì nội dung gói miễn phí được dùng để cải thiện sản phẩm [W95]); tải theo mùa hợp với chi phí biến đổi theo token của API hơn chi phí cố định của máy cục bộ (máy nhàn rỗi 10 tháng); độ trễ cao điểm của máy cục bộ là rủi ro (Ví dụ 4, năng lực). Kết luận hợp lý: API (gói trả phí), đổi kết luận nếu có yêu cầu dữ liệu không rời trường hoặc tải đều và lớn vượt điểm hoà vốn. Khác Ví dụ 6 ở chỗ không có ràng buộc cứng về dữ liệu. Chấm theo lập luận.
- Câu 10: chấm theo tiêu chí T4 "Đóng gói FastAPI/Docker chạy bằng một lệnh, mã nguồn, UX" (CLO6, phần FastAPI) của rubric đồ án A3 (đề cương, mục 7.3); phần chạy một bộ câu hỏi qua nhiều backend chỉ là nguồn số liệu cho báo cáo đánh đổi T5. Yêu cầu: có giao diện cố định, lược đồ Pydantic cho yêu cầu và phản hồi, mã lỗi rõ (422, 503), backend chọn qua cấu hình/biến môi trường, không viết khoá vào mã, phản hồi đi qua mô hình phản hồi [W90], có hàm giả lập để kiểm thử.

Mã kiểm tra đáp án câu 2–5 (đã chạy, kết quả chép nguyên văn):

```python
print(13e9*6.5625/8/1e9, 13e9*4.8944/8/1e9)                     # câu 2 (GB)
b = 2*24*2*64*32768*2; print(2*24*2*64*2, b, b/2**20)           # câu 3 (byte/token, byte, MiB)
print(120/2.4, 120/2.7)                                         # câu 4
v, o = 5000*1500*22/1e6, 5000*300*22/1e6                        # câu 5
print(v, o, v*0.25 + o*1.5, v*1.5 + o*9, 5000*300/40/3600)
```

```text
10.6640625 7.9534
12288 402653184 384.0
50.0 44.44444444444444
165.0 33.0 90.75 544.5 10.416666666666666
```

## 8. Tài liệu tham khảo
- [S01] Giáo trình "Làm chủ AI từ cơ bản đến nâng cao", Chương 3, Module 3.2 (Triển khai & Thử nghiệm mô hình cục bộ: LM Studio, GGUF, VRAM/RAM, tokens/s; DSLM); Câu hỏi ôn tập Chương 3 (trắc nghiệm câu 4, tự luận câu 2); Bài thực hành Chương 3, Phần 2 và tiêu chí 3 "Đánh giá Local LLM". Chương 4, Module 4.3 (FastAPI/Flask, Docker, Evals, giám sát độ trễ, tỉ lệ lỗi, chi phí token, streaming); Đề bài Đồ án Tốt nghiệp (đóng gói FastAPI và Docker, Evals ≥20 câu).
- [W52] Pydantic Docs, "Validation Errors". https://pydantic.dev/docs/validation/latest/errors/validation_errors (truy cập 2026-12-18; xem Tuần 6).
- [W65] E. J. Hu và cộng sự, "LoRA: Low-Rank Adaptation of Large Language Models", arXiv:2106.09685v2. https://arxiv.org/pdf/2106.09685 (truy cập 2026-12-18; xem Tuần 9).
- [W71] Hugging Face, Transformers, "bitsandbytes" (lượng tử hoá 4-bit/8-bit). https://huggingface.co/docs/transformers/en/quantization/bitsandbytes (truy cập 2026-12-18; xem Tuần 9).
- [W72] Qwen, tệp `config.json` của `Qwen/Qwen2.5-0.5B-Instruct`. https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/config.json (truy cập 2026-12-18; xem Tuần 9).
- [W73] Qwen, model card `Qwen/Qwen2.5-0.5B-Instruct`. https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct (truy cập 2026-12-18; xem Tuần 9).
- [W74] C. Zhou và cộng sự, "LIMA: Less Is More for Alignment", arXiv:2305.11206. https://arxiv.org/abs/2305.11206 (truy cập 2026-12-18; xem Tuần 9).
- [W75] Hugging Face, Hub documentation, "GGUF". https://www.huggingface.co/docs/hub/en/gguf (truy cập 2026-12-18).
- [W76] ggml-org, llama.cpp, `tools/quantize/README.md` (bảng bit/trọng số và kích thước Llama 3.1 8B). https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/tools/quantize/README.md (truy cập 2026-12-18).
- [W77] ggml-org, llama.cpp, README dự án. https://github.com/ggml-org/llama.cpp (truy cập 2026-12-18).
- [W78] Qwen, model card `Qwen/Qwen2.5-7B-Instruct-GGUF`. https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GGUF (truy cập 2026-12-18).
- [W79] Qwen, danh sách tệp nhánh `main` của `Qwen/Qwen2.5-7B-Instruct-GGUF`. https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GGUF/tree/main (truy cập 2026-12-18).
- [W80] Qwen, tệp `config.json` của `Qwen/Qwen2.5-7B-Instruct`. https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/raw/main/config.json (truy cập 2026-12-18).
- [W81] Qwen, model card `Qwen/Qwen2.5-0.5B-Instruct-GGUF`. https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF (truy cập 2026-12-18).
- [W82] Qwen, danh sách tệp của `Qwen/Qwen2.5-0.5B-Instruct-GGUF` tại commit `df5bf01`. https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/tree/df5bf01389a39c743ab467d734bf501681e041c5 (truy cập 2026-12-18).
- [W83] LM Studio Docs, "OpenAI Compatibility Endpoints". https://lmstudio.ai/docs/developer/openai-compat (truy cập 2026-12-18).
- [W84] LM Studio Docs, "Offline Operation". https://lmstudio.ai/docs/app/offline (truy cập 2026-12-18).
- [W85] LM Studio Docs, "System Requirements". https://lmstudio.ai/docs/app/system-requirements (truy cập 2026-12-18).
- [W86] LM Studio Docs, "lms load". https://lmstudio.ai/docs/cli/load (truy cập 2026-12-18).
- [W87] LM Studio Docs, "REST API v0". https://www.lmstudio.ai/docs/developer/rest/endpoints (truy cập 2026-12-18).
- [W88] FastAPI, "First Steps". https://fastapi.tiangolo.com/tutorial/first-steps/ (truy cập 2026-12-18).
- [W89] FastAPI, "Request Body". https://fastapi.tiangolo.com/tutorial/body/ (truy cập 2026-12-18).
- [W90] FastAPI, "Response Model - Return Type". https://fastapi.tiangolo.com/tutorial/response-model/ (truy cập 2026-12-18).
- [W91] FastAPI, "Handling Errors". https://fastapi.tiangolo.com/tutorial/handling-errors/ (truy cập 2026-12-18).
- [W92] FastAPI, "Testing". https://fastapi.tiangolo.com/tutorial/testing/ (truy cập 2026-12-18).
- [W93] FastAPI, "Concurrency and async / await". https://fastapi.tiangolo.com/async/ (truy cập 2026-12-18).
- [W94] Pydantic Docs (bản Dev), API `pydantic.fields.Field`. https://pydantic.dev/docs/validation/dev/api/pydantic/fields/ (truy cập 2026-12-18).
- [W95] Google, Gemini API, "Pricing". https://ai.google.dev/gemini-api/docs/pricing (truy cập 2026-12-18; công cụ trả bản lưu đệm không rõ ngày, trang không ghi ngày cập nhật — kiểm lại giá trước khi dùng).
- [W96] Hugging Face, Transformers v4.36.1, "Optimizing LLMs for Speed and Memory". https://huggingface.co/docs/transformers/v4.36.1/llm_tutorial_optimization (truy cập 2026-12-18).
- [W150] Công báo số 971+972 ngày 24-7-2025, Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 (PDF toàn văn), Điều 20 (tr.24–25). https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/6/45578/57730-1-2025971-97291-2025-qh15.pdf (truy cập 2026-12-18; xem Tuần 15).
- Xem Tuần 5 cho multi-head attention; Tuần 6 cho Pydantic và `google-genai`; Tuần 7 cho Qwen2.5-0.5B-Instruct và tham số sinh; Tuần 9 cho LoRA/QLoRA và bộ nhớ 4-bit; Tuần 11 cho RAG; Tuần 12 cho bộ Evals; Tuần 14 cho Docker, Guardrails và giám sát.

## 9. Kế hoạch lên lớp
Chuẩn bị của sinh viên: đọc Module 3.2 (phần LLM cục bộ) và Module 4.3 của S01, mục 3.1–3.3 của bài giảng; cài sẵn `fastapi`, `uvicorn`, `httpx` (và `pydantic` từ Tuần 6); nếu máy cá nhân đạt yêu cầu hệ thống [W85], cài LM Studio và tải trước tệp `qwen2.5-0.5b-instruct-q4_k_m.gguf` (491 MB [W82]) để không phụ thuộc mạng phòng máy.

Chuẩn bị của giảng viên: kiểm lại giá trên trang giá Gemini API [W95] và cập nhật Ví dụ 4, Ví dụ 6 nếu đổi; chuẩn bị một máy chạy LM Studio để trình diễn nạp mô hình, `--estimate-only`, đo tốc độ; đóng gói sẵn `dich_vu_llm.py`, `thu_dich_vu.py` cho sinh viên. [Cần bổ sung tài liệu: bộ số đo tham chiếu (RAM/VRAM, TTFT, tokens/s) do giảng viên đo trên máy phòng lab, dùng làm phương án thay thế khi sinh viên không có máy cài được LM Studio.]

Buổi lý thuyết (100 phút). Dạy mục 3.1–3.5, Ví dụ 1–4 và 6; Quiz 4 cuối buổi (đề thuộc hạng mục ASM-A1, cải biên từ trắc nghiệm S01 theo đề cương). Phương án giảm tải nếu lớp chậm (quyết định của giảng viên): chuyển Ví dụ 3 sang đầu buổi thực hành cùng phiếu đo, giao phần so sánh với trường hợp không GQA (28 head K/V) ở Ví dụ 2 thành tự đọc, hoặc chuyển Quiz 4 lên LMS ngoài giờ.

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–5 | Nối Tuần 9: từ "fine-tune" sang "chạy ở đâu và trả giá thế nào"; nêu câu hỏi tình huống tổ chức tài chính của S01 | Đoán nhanh: API hay cục bộ? (ghi lại để so cuối buổi) | CLO4 |
| 5–20 | LLM cục bộ, llama.cpp, GGUF, LM Studio, ngoại tuyến (mục 3.1); lượng tử hoá, bit danh nghĩa và hiệu dụng (mục 3.2); trình diễn trang tệp GGUF trên Hub | Ghi bảng kiểu lượng tử hoá | CLO4 |
| 20–32 | Ví dụ 1: tính tay dòng Q4_K_M, chiếu kết quả mã; cảnh báo mô hình nhỏ | Tính dòng Q6_K và Q2_K; trả lời câu (c) | CLO4 |
| 32–47 | Bộ nhớ khi chạy, KV cache, GQA, GPU offload (mục 3.3); Ví dụ 2; trình diễn `lms load --estimate-only` | Tính KV mỗi token của mô hình 7B; đề xuất cách nạp cho laptop 4 GB VRAM | CLO4 |
| 47–57 | LM Studio, máy chủ cục bộ, chỉ số đo và quy trình đo (mục 3.4); Ví dụ 3 | Tính trung vị ở Ví dụ 3 (b), giải thích (c) | CLO4 |
| 57–75 | Khung đánh đổi bốn trục, công thức chi phí, điểm hoà vốn (mục 3.5); Ví dụ 4 | Theo cặp: đọc kết quả Ví dụ 4, trả lời "khi nào cục bộ rẻ hơn?" | CLO4 |
| 75–85 | Ví dụ 6: ràng buộc cứng trước, điểm có trọng số sau | Nhóm 3 người: hoàn thành bước 1–5, so với dự đoán đầu buổi | CLO4 |
| 85–90 | Lỗi thường gặp (mục 5), tóm tắt (mục 6) | Đặt câu hỏi | CLO4 |
| 90–100 | Tổ chức Quiz 4 (thời lượng đề xuất 10 phút) | Làm quiz | CLO4 |

Buổi thực hành (100 phút), theo đề cương tuần 10: "lab chạy LLM cục bộ và bọc thành endpoint". Đề bài chi tiết, mã khởi đầu và bộ kiểm thử tự động thuộc LAB-10 (do `lab-designer` biên soạn).

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–20 | FastAPI cơ bản và thiết kế bọc LLM (mục 3.6–3.7); chạy Ví dụ 5 trực tiếp, mở `/docs` | Chạy `thu_dich_vu.py`, mở `/docs`, gửi thử một yêu cầu sai để xem 422 | CLO6 |
| 20–55 | Theo dõi, gỡ lỗi môi trường | Thêm endpoint `POST /v1/tom-tat` (câu hỏi 6) với hàm giả lập; viết ≥3 hàm kiểm thử bằng `TestClient` (200, 422, 503) | CLO6 |
| 55–80 | Hướng dẫn nhóm có LM Studio: nạp `qwen2.5-0.5b-instruct-q4_k_m.gguf`, bật máy chủ, đổi `GOI_LLM` sang `tao_ham_lmstudio`, đo theo mục 3.4 | Nhóm có LM Studio: đo 2 cấu hình, điền phiếu đo; nhóm không có: dùng bộ số đo tham chiếu của giảng viên, tính chỉ số và trung vị | CLO4, CLO6 |
| 80–95 | Giới thiệu mẫu báo cáo đánh đổi 1 trang (theo khung Ví dụ 6) | Phác thảo bước 1 (ràng buộc cứng) và bảng 4 trục cho đề tài đồ án | CLO4 |
| 95–100 | Giao bài về nhà; nhắc mốc 1 đồ án ở Tuần 11 | Ghi yêu cầu | CLO4, CLO6 |

Phiếu đo tốc độ và bộ nhớ (dùng trong lab và nộp kèm báo cáo):

| Cấu hình | Tệp GGUF | `--context-length` | `--gpu` | RAM/VRAM tăng thêm (GB) | TTFT trung vị (s) | Tốc độ sinh trung vị (token/s) | Ghi chú |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |
| 2 | | | | | | | |

**Bài về nhà:** (1) báo cáo đánh đổi 1 trang cho đề tài đồ án theo khung Ví dụ 6: ràng buộc cứng, bảng bốn trục có căn cứ, chi phí theo token và điểm hoà vốn với giả định ghi rõ, kết luận có điều kiện (nguyên liệu cho tiêu chí T5 của A3); (2) hoàn thiện dịch vụ FastAPI của lab, đủ kiểm thử; (3) làm câu hỏi ôn tập 2, 3, 5, 7, 9; (4) đọc trước Module 4.1 (RAG) của S01 cho Tuần 11 [S01, Chương 4, Module 4.1].
