---
id: LEC-07
week: 7
title: "Bài giảng tuần 7: Điều khiển sinh văn bản: generate() và chiến lược giải mã"
clos: [CLO3]
duration: "LT 2 giờ (100 phút) + TH 2 giờ (100 phút), quy ước 1 giờ = 1 tiết 50 phút"
sources: [S01, W47, W54, W55, W56, W57, W58, W59, W60, W61, W62, W63]
---

# Tuần 7 — Điều khiển sinh văn bản: generate() và chiến lược giải mã

Ghi chú: tuần 5 đã giải thích Transformer và softmax trong self-attention; tuần 6 dạy cách điều khiển đầu ra bằng prompt và JSON có cấu trúc (xem Tuần 5, Tuần 6). Tuần này dạy phần còn lại của CLO3: mô hình chọn token kế tiếp như thế nào, và các tham số giải mã (Greedy, Beam Search, Sampling, Temperature, Top-k, Top-p, `repetition_penalty`, `max_new_tokens`, EOS, hướng đệm) thay đổi lựa chọn đó ra sao.

Vì sao không thực nghiệm qua Gemini API: trang Text generation của Gemini API ghi rằng `temperature`, `top_p`, `top_k` không còn tác dụng với Gemini 4 và Gemini 3.6 trở lên (trả cảnh báo deprecation, sẽ trả lỗi 400 ở bản phát hành sau), và khuyên giữ mặc định với các mô hình Gemini 3 trước đó [W47]. Do đó, đúng như Tuần 6 đã báo trước, tuần này thực nghiệm trên (1) bảng logits mẫu bằng NumPy và (2) hàm `generate()` của thư viện Hugging Face Transformers trên một mô hình mã nguồn mở nhỏ, đúng hướng của giáo trình [S01, Chương 3, Module 3.1; Bài thực hành Chương 3].

Quy ước trích dẫn: `[S01, Chương 3, Module 3.1]` trỏ tới giáo trình S01 (bản Markdown không có số trang). `[W47]` và `[W54]`–`[W63]` là tài liệu chính thức, mã nguồn, tệp cấu hình mô hình hoặc bài báo gốc, mở trang gốc qua WebFetch (W47 ngày 2026-12-18, xem Tuần 6; W54–W63 ngày 2026-12-18; xem mục 8). Riêng [W63] (mã nguồn `generation/utils.py` v5.27.1): trang GitHub chỉ hiển thị phần đầu tệp, nên khối `_get_logits_processor` được đọc trên tệp cùng phiên bản của gói `transformers` 5.27.1 cài trên máy biên soạn. Tài liệu Hugging Face mở được ở các bản v5.23.0–v5.27.0 (mỗi trang ghi bản khác nhau, xem mục 8); máy biên soạn cài `transformers` 5.27.1 nhưng không có PyTorch, nên chỉ chạy được phần NumPy. Logits trong ví dụ là số do giảng viên đặt (giả lập), không lấy từ mô hình thật. Mã NumPy ở Ví dụ 1 và Ví dụ 2 đã được chạy thử (Python 3.13, NumPy 2.5.3), kết quả in ra chép nguyên văn; mã `model.generate()` ở mục 3.7 là **mã minh hoạ, chưa chạy trong phiên biên soạn**.

## 1. Mục tiêu bài học
Sau buổi học, sinh viên có thể:
- Giải thích vòng lặp tự hồi quy (autoregressive) của `generate()`: từ logits trên toàn bộ từ điển tới việc chọn token kế tiếp và điều kiện dừng [S01, Chương 3, Module 3.1][W55] — *CLO3, Bloom 2*
- Tính tay và bằng NumPy phân phối xác suất của token kế tiếp sau Temperature, Top-k, Top-p trên một bảng logits cho trước, và chỉ ra token được Greedy chọn [S01, Chương 3, Module 3.1][W59] — *CLO3, Bloom 3*
- So sánh Greedy và Beam Search trên một cây xác suất nhỏ, chỉ ra trường hợp Beam Search tìm được chuỗi có xác suất tổng cao hơn [W54] — *CLO3, Bloom 3*
- Tính tác động của `repetition_penalty` lên logits và xác suất [W57][W58][W61] — *CLO3, Bloom 3*
- Cấu hình `generate()` cho 3 chiến lược (Greedy, Beam, Sampling) với `max_new_tokens`, EOS và đệm trái khi chạy theo lô, rồi lập bảng so sánh định tính đầu ra [S01, Chương 3, Bài thực hành Chương 3][W54][W55][W56] — *CLO3, Bloom 3*
- Chọn cấu hình giải mã phù hợp cho một tác vụ cụ thể (trích xuất, tóm tắt, sáng tác) và lý giải lựa chọn [S01, Chương 3, Module 3.1][W55][W59] — *CLO3, Bloom 3*

## 2. Kiến thức tiên quyết
- Hàm softmax đưa một vector số thực về phân phối xác suất có tổng bằng 1 (xem Tuần 4, mục 3.1: hàm kích hoạt; Tuần 5, mục 3.3: softmax trong attention).
- Token và tokenizer: văn bản được tách thành token và ánh xạ sang chỉ số trong từ điển (xem Tuần 5, mục 3.1) [S01, Chương 2, Module 2.2].
- Prompt, chat và vai trò (system/user) (xem Tuần 6).
- NumPy: mảng, `np.exp`, `np.argsort`, `np.cumsum`, `rng.choice` (xem Tuần 1).
- Logarit: $\log(ab) = \log a + \log b$ (dùng ở Beam Search).

## 3. Nội dung

### 3.1 Logits và vòng lặp tự hồi quy
Giáo trình mô tả cơ chế bên trong `generate()`: mô hình tính phân phối xác suất (logits) trên toàn bộ từ điển và chọn token kế tiếp theo vòng lặp tự hồi quy [S01, Chương 3, Module 3.1]. Tài liệu Hugging Face nêu: LLM được huấn luyện để sinh token kế tiếp từ prompt và các token chính nó đã sinh, cho tới độ dài định trước hoặc tới khi gặp token kết thúc chuỗi (EOS) [W55].

Chính xác hơn, ở mỗi bước $t$ mô hình trả về một vector **logits** $z \in \mathbb{R}^{|V|}$ (điểm thô, chưa chuẩn hoá, một số cho mỗi token trong từ điển $V$). Xác suất token kế tiếp là softmax của logits:

$$
P(x_t = v_l \mid x_{1:t-1}) = \frac{\exp(z_l)}{\sum_{l'=1}^{|V|} \exp(z_{l'})}
$$

Trong đó: $x_{1:t-1}$ là chuỗi đã có (prompt cộng các token đã sinh); $v_l$ là token thứ $l$ của từ điển; $z_l$ là logit của token đó; mẫu số cộng trên toàn bộ từ điển nên các xác suất có tổng bằng 1. Công thức này là trường hợp $T = 1$ của công thức temperature (mục 3.3) trong bài báo Holtzman và cộng sự [W59, mục 3.3]. Xác suất của cả chuỗi là tích các xác suất từng bước, nên dùng tổng log-xác suất để tránh số quá nhỏ:

$$
\log P(x_{1:T}) = \sum_{t=1}^{T} \log P(x_t \mid x_{1:t-1})
$$

Chiến lược giải mã là quy tắc biến phân phối ở mỗi bước thành **một** token được chọn. Thư viện Transformers cho phép chen các bộ xử lý logits (`LogitsProcessor`) để sửa phân phối token kế tiếp trước khi chọn [W55]; Temperature, Top-k, Top-p và `repetition_penalty` đều là những bộ xử lý như vậy [W57][W58].

```mermaid
flowchart LR
  P["Prompt đã tokenize"] --> M["Mô hình: logits z trên toàn từ điển"]
  M --> L["Bộ xử lý logits: repetition_penalty, temperature, top-k, top-p"]
  L --> S{"Chiến lược chọn"}
  S -- "greedy: argmax" --> T["Token mới"]
  S -- "sampling: rút ngẫu nhiên" --> T
  T --> D{"EOS hoặc đủ max_new_tokens?"}
  D -- "chưa" --> A["Nối token vào chuỗi"] --> M
  D -- "rồi" --> O["Giải mã token ra văn bản"]
```

Beam Search không chọn từng token độc lập mà giữ nhiều chuỗi song song (mục 3.2), nên không nằm gọn trong sơ đồ trên; điều kiện dừng thì giống nhau.

### 3.2 Greedy Search và Beam Search
**Greedy Search** luôn chọn token có xác suất cao nhất tại mỗi bước; ưu điểm là nhanh và nhất quán, nhược điểm là dễ rơi vào vòng lặp từ ngữ và thiếu tự nhiên [S01, Chương 3, Module 3.1]. Đây là chiến lược mặc định của thư viện; nếu `GenerationConfig` của mô hình không đặt khác, `generate()` chỉ sinh tối đa 20 token mới [W54][W55]. Lưu ý: tệp `generation_config.json` của từng mô hình có thể đặt khác mặc định thư viện, ví dụ `Qwen/Qwen2.5-0.5B-Instruct` bật sẵn lấy mẫu (`do_sample: true`) [W56][W62], nên với mô hình đó `generate()` không truyền tham số sẽ lấy mẫu chứ không phải Greedy (mục 3.5). Tài liệu Hugging Face nhận xét Greedy hợp với đầu ra ngắn, không cần sáng tạo, nhưng bắt đầu tự lặp khi chuỗi dài [W54].

**Beam Search** duy trì đồng thời $k$ chuỗi ứng viên (beams) tiềm năng nhất để tối ưu xác suất tổng thể của cả câu; giáo trình đánh giá cách này hiệu quả cho dịch máy và tóm tắt [S01, Chương 3, Module 3.1]. Tài liệu Hugging Face mô tả: Beam Search theo dõi nhiều chuỗi ở mỗi bước, sau cùng chọn chuỗi có xác suất *tổng thể* cao nhất, nên có thể "nhìn trước" và chọn chuỗi có tổng xác suất cao dù token đầu có xác suất thấp hơn; phù hợp tác vụ bám đầu vào như mô tả ảnh, nhận dạng tiếng nói. Bật bằng `num_beams` > 1; `num_beams=1` tương đương Greedy [W54][W56]. Ở mỗi bước, điểm của một beam là tổng log-xác suất ở mục 3.1, và chỉ $k$ chuỗi có điểm cao nhất được giữ lại.

Hai tham số đi kèm Beam Search trong `GenerationConfig` [W56]:
- `length_penalty`: số mũ áp lên độ dài chuỗi, điểm (log-likelihood, số âm) được chia cho độ dài mũ `length_penalty`; giá trị > 0 khuyến khích chuỗi dài hơn, < 0 khuyến khích chuỗi ngắn hơn.
- `early_stopping`: `True` dừng ngay khi có đủ `num_beams` ứng viên hoàn chỉnh; `False` dùng heuristic dừng khi khó tìm được ứng viên tốt hơn; `"never"` là Beam Search chuẩn, chỉ dừng khi chắc chắn không còn ứng viên tốt hơn.

Mặt trái của các phương pháp "tối đa hoá xác suất": Holtzman và cộng sự chỉ ra rằng dùng likelihood làm mục tiêu giải mã (như Beam Search) cho văn bản nhạt, rời rạc hoặc mắc vào vòng lặp [W59]; Fan và cộng sự cũng ghi nhận Beam Search có xu hướng sinh cụm từ phổ biến và văn bản lặp từ tập huấn luyện, trong khi lấy mẫu hiệu quả hơn cho sinh truyện [W60, mục 5.4]. Hai nhận định này không mâu thuẫn với giáo trình: Beam hợp với tác vụ có "đáp án gần đúng" bám sát đầu vào (dịch, tóm tắt), kém hợp với sáng tác mở.

### 3.3 Sampling, Temperature, Top-k, Top-p
**Sampling** chọn token dựa trên phân phối xác suất đã điều chỉnh, tạo sự đa dạng cho hội thoại và sáng tác [S01, Chương 3, Module 3.1]. Tài liệu Hugging Face gọi đây là multinomial sampling: mọi token có xác suất khác 0 đều có cơ hội được chọn; bật bằng `do_sample=True` và `num_beams=1` [W54]. Với `num_beams` > 1 và `do_sample=True`, mô hình lấy mẫu ở từng bước nhưng vẫn cắt tỉa các chuỗi xác suất thấp giữa các bước [W54].

**Temperature** làm sắc nét hoặc làm phẳng phân phối [S01, Chương 3, Module 3.1]. Công thức trong bài báo gốc [W59, mục 3.3]:

$$
P_T(x_t = v_l \mid x_{1:t-1}) = \frac{\exp(z_l / T)}{\sum_{l'} \exp(z_{l'} / T)}
$$

Trong đó $T > 0$ là temperature. $T < 1$ dồn xác suất về các token có xác suất cao (phân phối nhọn hơn); bài báo ghi nhận hạ temperature cải thiện chất lượng nhưng giảm đa dạng [W59, mục 3.3]. $T > 1$ làm phẳng phân phối; giáo trình nói câu trả lời đa dạng, sáng tạo hơn nhưng cũng dễ sinh thông tin sai lệch hơn [S01, Chương 3, Câu hỏi ôn tập, câu 2]. Trong mã nguồn Transformers, bộ xử lý temperature đơn giản là chia logits cho `temperature` [W58]. Nếu `generation_config.json` của mô hình không đặt, giá trị mặc định là 1,0 [W56]. Tài liệu Hugging Face gợi ý giá trị cao (> 0,8) cho tác vụ sáng tạo, giá trị thấp (< 0,4) cho tác vụ cần "suy nghĩ", và lưu ý temperature **chỉ có tác dụng khi `do_sample=True`** [W55].

**Top-k** giới hạn việc lấy mẫu trong $k$ token đứng đầu [S01, Chương 3, Module 3.1]; xác suất các token còn lại được chuẩn hoá lại cho tổng bằng 1. Fan và cộng sự dùng top-k với $k = 10$ để giảm rủi ro rút phải token xác suất thấp [W60, mục 5.4]. Mặc định `top_k` = 50 nếu `generation_config.json` không đặt [W56].

**Top-p (Nucleus Sampling)** chọn nhóm token nhỏ nhất có tổng xác suất tích luỹ đạt ngưỡng $p$ [S01, Chương 3, Module 3.1]. Định nghĩa trong bài báo gốc [W59, mục 3.1]: tập nhân (nucleus) $V^{(p)} \subset V$ là tập nhỏ nhất thoả

$$
\sum_{x \in V^{(p)}} P(x \mid x_{1:t-1}) \ge p
$$

và phân phối được chuẩn hoá lại trên tập đó:

$$
P'(x \mid x_{1:t-1}) =
\begin{cases}
\dfrac{P(x \mid x_{1:t-1})}{\sum_{x' \in V^{(p)}} P(x' \mid x_{1:t-1})} & \text{nếu } x \in V^{(p)} \\[2mm]
0 & \text{ngược lại}
\end{cases}
$$

Trong đó $p \in (0, 1]$; $p = 1$ giữ cả từ điển (mặc định `top_p` = 1,0 [W56]). Điểm mạnh của Top-p là kích thước tập ứng viên **co giãn theo ngữ cảnh**: Holtzman và cộng sự lập luận $k$ cố định không tối ưu, vì khi phân phối phẳng (nhiều lựa chọn hợp lý) $k$ nhỏ cắt mất lựa chọn tốt, còn khi phân phối nhọn thì $k$ lớn lại kéo cả token kém vào và việc chuẩn hoá lại làm tăng xác suất của chúng [W59, mục 3.2] (Ví dụ 3). Bài báo báo cáo cấu hình $p = 0{,}95$ [W59, Bảng 1] và nêu $p$ thường nằm trong $[0{,}9; 1)$ [W59, Hình 9]. Trong mã nguồn Transformers, Top-p được cài bằng cách sắp xếp xác suất tăng dần, tính tổng tích luỹ và loại các token có tổng tích luỹ $\le 1 - p$, luôn giữ tối thiểu `min_tokens_to_keep` token [W58].

**Thứ tự áp dụng trong `generate()`.** Trong mã nguồn Transformers v5.27.1, hàm `_get_logits_processor` thêm `RepetitionPenaltyLogitsProcessor` (nếu `repetition_penalty` khác 1,0) trước; sau đó, **chỉ khi `do_sample=True`**, lần lượt thêm Temperature (nếu khác 1,0) → Top-k (nếu `top_k` khác `None` và khác 0) → Top-p (nếu `top_p` < 1,0) [W63]. Mỗi bộ xử lý nhận logits đầu ra của bộ trước: Top-k gán $-\infty$ cho các token có logit nhỏ hơn logit thứ $k$ [W63], còn Top-p lấy softmax trên chính logits đầu vào đó rồi mới cộng dồn [W58]. Hệ quả quan trọng: khi gộp hai bộ lọc, **tổng tích luỹ của top-p được tính trên phân phối đã chuẩn hoá lại sau top-k**, không phải trên phân phối đầy đủ (Ví dụ 1, bước 8; câu 3d). Token cuối cùng được rút từ softmax của các logits còn lại. Hai hệ quả khác: đặt `top_k=0` là bỏ hẳn bước Top-k; và vì khối Temperature/Top-k/Top-p chỉ được thêm khi `do_sample=True`, Greedy không chịu tác động của chúng [W63], khớp với lưu ý của tài liệu [W55]. Các ví dụ và hàm NumPy của bài theo đúng thứ tự này: chia temperature → lọc top-k (gán $-\infty$) → softmax trên phần còn lại, lọc top-p → softmax lần cuối → rút mẫu.

### 3.4 `repetition_penalty`: chống lặp văn bản
Giáo trình nêu cách khắc phục hiện tượng lặp văn bản vô tận bằng `repetition_penalty` [S01, Chương 3, Module 3.1]. Kỹ thuật này bắt nguồn từ "penalized sampling" của mô hình CTRL: logit của các token đã xuất hiện bị giảm bởi hệ số $\theta$; tác giả nhận thấy giải mã gần greedy với $\theta \approx 1{,}2$ cân bằng tốt giữa sinh trung thực và không lặp, còn $\theta = 1$ trở về lấy mẫu chuẩn [W61, mục 4.1].

Trong Transformers [W56][W57][W58]:
- `repetition_penalty = 1.0` là không phạt; > 1,0 phạt token đã xuất hiện (càng lớn phạt càng mạnh); từ 0 đến 1,0 là *thưởng* cho việc lặp.
- Mỗi token bị phạt tối đa một lần, và với mô hình decoder-only, các token được xét **gồm cả prompt** theo mặc định. Ví dụ trong tài liệu cho thấy khi tự tạo `RepetitionPenaltyLogitsProcessor` có thể truyền `prompt_ignore_length` (độ dài prompt) để không phạt token của prompt [W57].
- Cách áp dụng: với token đã xuất hiện, logit dương bị chia cho penalty, logit âm bị nhân với penalty (để luôn làm giảm xác suất):

$$
z'_l =
\begin{cases}
z_l / \theta & \text{nếu token } l \text{ đã xuất hiện và } z_l > 0 \\
z_l \cdot \theta & \text{nếu token } l \text{ đã xuất hiện và } z_l < 0 \\
z_l & \text{nếu token } l \text{ chưa xuất hiện}
\end{cases}
$$

Trong đó $\theta$ là `repetition_penalty`. Lưu ý so với bài báo CTRL: công thức gốc chia logit cho $\theta$ ở mọi trường hợp [W61, mục 4.1]; nếu chia một logit âm cho $\theta > 1$, logit sẽ *tăng* lên, nên Transformers nhân với $\theta$ khi logit âm [W58].

Một lựa chọn khác trong `GenerationConfig` là `no_repeat_ngram_size`: nếu đặt số nguyên $n > 0$, mọi n-gram kích thước $n$ chỉ được xuất hiện một lần [W56]. Cách này chặn cứng, nên dễ làm hỏng văn bản cần lặp tên riêng; dùng thận trọng.

### 3.5 `max_new_tokens`, EOS và hướng đệm khi suy luận theo lô
Giáo trình yêu cầu kiểm soát độ dài và điểm dừng bằng `max_new_tokens` và EOS token, đồng thời xử lý đúng hướng đệm (left-padding và right-padding) khi suy luận theo lô [S01, Chương 3, Module 3.1].

- **`max_new_tokens`**: số token tối đa được sinh thêm, không tính token của prompt; `max_length` (tính cả prompt) chỉ còn để tương thích ngược, nên dùng `max_new_tokens` [W56]. Nếu không đặt, `generate()` trả tối đa 20 token theo mặc định (trừ khi `GenerationConfig` của mô hình đặt khác), nên tài liệu khuyên luôn đặt tay [W55].
- **EOS (`eos_token_id`)**: token làm việc sinh dừng lại; có thể là một danh sách nhiều token [W55][W56], ví dụ `generation_config.json` của Qwen2.5-0.5B-Instruct đặt `eos_token_id: [151645, 151643]` [W62]. Việc sinh dừng khi gặp EOS hoặc khi đủ `max_new_tokens`, tuỳ điều nào đến trước (mục 3.1) [W55].
- **Hướng đệm**: các prompt trong một lô có độ dài khác nhau nên phải đệm (pad) cho bằng nhau. LLM không được huấn luyện để sinh tiếp từ token đệm, nên với mô hình decoder-only phải đặt `padding_side="left"` [W55]. Ví dụ của tài liệu dùng Mistral-7B với lô `["1, 2, 3", "A, B, C, D, E"]`: đệm phải cho đầu ra hỏng `'1, 2, 33333333333'`, đệm trái cho `'1, 2, 3, 4, 5, 6,'` [W55]. Nhiều tokenizer không có token đệm riêng; ví dụ của tài liệu gán `tokenizer.pad_token = tokenizer.eos_token` [W55].

Minh hoạ (chỉ số token giả lập, `P` là token đệm; mô hình sinh tiếp **sau vị trí cuối cùng** của mỗi hàng):

| Cách đệm | Hàng 1: "1, 2, 3" | Hàng 2: "A, B, C, D, E" | Hệ quả |
|---|---|---|---|
| Phải (`right`) | `1 , 2 , 3 P P P P` | `A , B , C , D , E` | Hàng 1 phải sinh tiếp sau chuỗi `P`, đầu ra hỏng |
| Trái (`left`) | `P P P P 1 , 2 , 3` | `A , B , C , D , E` | Cả hai hàng đều kết thúc bằng token thật, sinh tiếp đúng |

**Mặc định của mô hình ghi đè mặc định của thư viện.** Nếu không truyền `generation_config`, `generate()` lấy cấu hình từ tệp `generation_config.json` của mô hình (nếu có); tham số truyền thẳng vào `generate()` ghi đè các giá trị đó, còn tham số không được đặt ở đâu mới nhận mặc định của thư viện [W56]. Tệp `generation_config.json` của `Qwen/Qwen2.5-0.5B-Instruct` đặt `do_sample: true`, `temperature: 0.7`, `top_p: 0.8`, `top_k: 20`, `repetition_penalty: 1.1` và không đặt `max_new_tokens` hay `max_length` [W62]. Với mô hình này: gọi `generate()` không kèm tham số giải mã là **lấy mẫu**, không phải Greedy; lệnh chỉ truyền `temperature` vẫn kèm top-k 20, top-p 0,8 và penalty 1,1; bỏ `repetition_penalty` khỏi lệnh gọi **không** có nghĩa là "không phạt". Vì vậy trước khi thực nghiệm, hãy in `model.generation_config` (thuộc tính chứa cấu hình mặc định của mô hình [W54]) và đặt tường minh mọi tham số giải mã cần so sánh (mục 3.7).

Ngoài ra, mô hình chat yêu cầu đầu vào theo **chat template** (có `role` và `content`); truyền prompt như một chuỗi đơn có thể không cho kết quả mong đợi. Tài liệu dùng `tokenizer.apply_chat_template(messages, add_generation_prompt=True, return_tensors="pt")` [W55].

### 3.6 Chọn chiến lược theo tác vụ
Bảng dưới tổng hợp từ các nguồn đã dẫn; "gợi ý" là điểm khởi đầu để thử nghiệm, không phải giá trị tối ưu.

| Tác vụ | Gợi ý khởi đầu | Căn cứ |
|---|---|---|
| Trích xuất, phân loại, đầu ra JSON (Tuần 6) | Greedy (`do_sample=False`), `max_new_tokens` vừa đủ | Greedy nhanh, nhất quán [S01, Module 3.1]; hợp đầu ra ngắn, không cần sáng tạo [W54] |
| Dịch máy, tóm tắt | Beam Search (`num_beams` > 1), cân nhắc `length_penalty` | [S01, Module 3.1]; tác vụ bám đầu vào [W54][W56] |
| Hội thoại, sáng tác | Sampling với temperature khoảng 0,8 và `top_p` khoảng 0,9 | Cấu hình Sampling của bài thực hành Chương 3 [S01]; temperature > 0,8 cho tác vụ sáng tạo [W55]; $p$ trong $[0{,}9; 1)$ [W59, Hình 9] |
| Đầu ra bị lặp | Thêm `repetition_penalty` khoảng 1,1–1,2 | > 1,0 khi thấy lặp [W55]; ví dụ 1,1 trong tài liệu [W57]; $\theta \approx 1{,}2$ [W61] |

Mọi kết luận về chất lượng phải kiểm chứng trên chính mô hình và tác vụ của mình (buổi thực hành).

### 3.7 Gọi `generate()` trên mô hình mã nguồn mở nhỏ (mã minh hoạ)
Bài thực hành Chương 3 của giáo trình yêu cầu dùng `transformers` và `generate()` trên một mô hình mã nguồn mở bản nhỏ (ví dụ Qwen hoặc Llama), thực nghiệm cùng một prompt với 3 cấu hình (Greedy, Beam Search, Sampling với `temperature=0.8`, `top_p=0.9`) và xử lý lặp từ bằng `repetition_penalty` [S01, Chương 3, Bài thực hành Chương 3]. Đoạn mã sau dựng theo các mẫu trong tài liệu Hugging Face [W54][W55]; tên mô hình `Qwen/Qwen2.5-0.5B-Instruct` là mô hình nhỏ dùng trong ví dụ mã của [W54]. Vì `generation_config.json` của mô hình này bật sẵn lấy mẫu với `top_k` 20, `top_p` 0,8 và `repetition_penalty` 1,1 [W62] (mục 3.5), mọi cấu hình dưới đây đều đặt tường minh `do_sample` và `repetition_penalty`, còn cấu hình Sampling đặt thêm `top_k=0` (Greedy và Beam không cần `top_k` vì khi `do_sample=False` các bước Temperature, Top-k, Top-p không được thêm [W63], xem mục 3.3); nếu không, cấu hình "Sampling của S01" thực chất sẽ là `temperature=0.8` + `top_p=0.9` + `top_k=20`, và cấu hình "không phạt" vẫn bị phạt 1,1.

**Mã minh hoạ, chưa chạy trong phiên biên soạn** (máy biên soạn không có PyTorch; cần chạy trên Colab hoặc máy có `torch`):

```python
from transformers import AutoModelForCausalLM, AutoTokenizer, set_seed

MODEL_ID = "Qwen/Qwen2.5-0.5B-Instruct"        # giảng viên chốt mô hình cho lớp (xem mục 9)
tok = AutoTokenizer.from_pretrained(MODEL_ID, padding_side="left")   # đệm trái [W55]
model = AutoModelForCausalLM.from_pretrained(MODEL_ID)
print(model.generation_config)   # xem mặc định của mô hình trước khi thực nghiệm [W54][W62]

messages = [{"role": "system", "content": "Bạn là hướng dẫn viên du lịch."},
            {"role": "user", "content": "Viết 3 câu giới thiệu biển Nha Trang cho du khách."}]
inputs = tok.apply_chat_template(messages, add_generation_prompt=True,
                                 return_tensors="pt", return_dict=True)   # chat template [W55]

PHAT = 1.0   # repetition_penalty: 1.0 = không phạt; phải đặt tường minh vì mặc định của mô hình là 1.1 [W62]
cau_hinh = {
    "greedy":   dict(do_sample=False, num_beams=1),                     # Greedy [W54]
    "beam":     dict(do_sample=False, num_beams=4),                     # num_beams > 1 [W54]
    "sampling": dict(do_sample=True, temperature=0.8, top_p=0.9,        # cấu hình của S01
                     top_k=0),                                          # top_k=0: tắt top-k 20 của mô hình [W62][W63]
}
for ten, kw in cau_hinh.items():
    set_seed(0)                                          # cố định seed để so sánh lặp lại được [W58]
    out = model.generate(**inputs, max_new_tokens=80, repetition_penalty=PHAT, **kw)
    moi = out[0, inputs["input_ids"].shape[1]:]          # bỏ phần prompt, chỉ giữ token mới
    print(f"--- {ten} (repetition_penalty={PHAT}) ---\n{tok.decode(moi, skip_special_tokens=True)}")
```

Ghi chú: (1) `generate()` trả về cả token prompt lẫn token mới, nên cắt bỏ phần prompt trước khi giải mã; (2) với `do_sample=True`, mỗi lần chạy cho kết quả khác nhau, nên khi so sánh cần chạy vài lần hoặc cố định seed bằng `set_seed(...)` của Transformers, như ví dụ trong mã nguồn `TemperatureLogitsWarper` (`set_seed(0)  # for reproducibility`) [W58]; (3) để xử lý lặp từ theo yêu cầu của S01, chạy lại vòng lặp với `PHAT = 1.2` (khoảng gợi ý ở mục 3.6) và so với `PHAT = 1.0`; nếu muốn giữ đúng mặc định của mô hình thì ghi rõ trong báo cáo là `top_k=20`, `repetition_penalty=1.1` [W62]; (4) chạy theo lô nhiều prompt thì giữ `padding_side="left"` và truyền `padding=True` cho tokenizer [W55]. [Cần bổ sung tài liệu: mô hình nhỏ chốt cho lớp và môi trường chạy (Colab hoặc phòng máy có PyTorch), đề cương mục 10, điểm cần xác nhận số 4.]

## 4. Ví dụ minh hoạ

### Ví dụ 1 — Một bước giải mã trên bảng logits mẫu (bối cảnh Việt Nam, số liệu giả lập) [S01, Chương 3, Module 3.1][W59] (CLO3 · Bloom 3)
**Đề:** Với prompt *"Du khách đến Nha Trang thường nhắc tới …"*, giả sử mô hình chỉ còn 5 token ứng viên với logits:

| Token | biển | hải sản | yến sào | núi | mưa |
|---|---|---|---|---|---|
| Logit $z$ | 3,0 | 2,0 | 1,5 | 0,5 | −1,0 |

(a) Greedy chọn token nào? (b) Tính phân phối với $T = 1$, $T = 0{,}5$, $T = 2$. (c) Phân phối sau top-k ($k = 3$) và sau top-p ($p = 0{,}75$). (d) Kết hợp $T = 0{,}5$ với top-p $= 0{,}9$. (e) Gộp top-k ($k = 3$) với top-p ($p = 0{,}85$), $T = 1$, theo quy ước của Transformers.

**Lời giải:**
- Bước 1 (Greedy): argmax của logits là "biển" (3,0). Greedy luôn chọn "biển", dù chạy bao nhiêu lần [S01, Chương 3, Module 3.1].
- Bước 2 ($T = 1$): $e^{3} = 20{,}0855$; $e^{2} = 7{,}3891$; $e^{1{,}5} = 4{,}4817$; $e^{0{,}5} = 1{,}6487$; $e^{-1} = 0{,}3679$; tổng $33{,}9729$. Chia ra: $P = [0{,}5912;\ 0{,}2175;\ 0{,}1319;\ 0{,}0485;\ 0{,}0108]$.
- Bước 3 ($T = 0{,}5$): $z/T = [6;\ 4;\ 3;\ 1;\ -2]$, $e^{z/T} = [403{,}4288;\ 54{,}5982;\ 20{,}0855;\ 2{,}7183;\ 0{,}1353]$, tổng $480{,}9661$, nên $P_{0,5} = [0{,}8388;\ 0{,}1135;\ 0{,}0418;\ 0{,}0057;\ 0{,}0003]$. "biển" tăng từ 0,5912 lên 0,8388: phân phối nhọn hơn [W59, mục 3.3].
- Bước 4 ($T = 2$): $z/T = [1{,}5;\ 1;\ 0{,}75;\ 0{,}25;\ -0{,}5]$, tổng $e^{z/T} = 11{,}2075$, nên $P_{2} = [0{,}3999;\ 0{,}2425;\ 0{,}1889;\ 0{,}1146;\ 0{,}0541]$. Phân phối phẳng hơn; "mưa" (ít liên quan) tăng từ 1,08% lên 5,41%.
- Bước 5 (top-k, $k = 3$, $T = 1$): giữ biển, hải sản, yến sào, tổng $0{,}5912 + 0{,}2175 + 0{,}1319 = 0{,}9406$; chuẩn hoá lại: $[0{,}6285;\ 0{,}2312;\ 0{,}1402;\ 0;\ 0]$.
- Bước 6 (top-p, $p = 0{,}75$, $T = 1$): sắp giảm dần và cộng dồn: $0{,}5912 \to 0{,}8087 \to \dots$. Tổng đạt $\ge 0{,}75$ ngay khi có 2 token, nên $V^{(0,75)} = \{\text{biển}, \text{hải sản}\}$ [W59, mục 3.1]; chuẩn hoá lại: $0{,}5912/0{,}8087 = 0{,}7311$ và $0{,}2175/0{,}8087 = 0{,}2689$.
- Bước 7 ($T = 0{,}5$ rồi top-p $= 0{,}9$): từ $P_{0,5}$, cộng dồn $0{,}8388 \to 0{,}9523$, nên giữ 2 token; chuẩn hoá lại: $0{,}8388/0{,}9523 = 0{,}8808$ và $0{,}1192$.
- Bước 8 (top-k $= 3$ rồi top-p $= 0{,}85$, $T = 1$): top-k chạy trước và loại núi, mưa; top-p tính trên phân phối **đã chuẩn hoá lại sau top-k** (mục 3.3) [W58][W63], tức $[0{,}6285;\ 0{,}2312;\ 0{,}1402]$ ở bước 5. Cộng dồn: $0{,}6285 \to 0{,}8598 \ge 0{,}85$, nên chỉ giữ 2 token; chuẩn hoá lại: $[0{,}7311;\ 0{,}2689;\ 0;\ 0;\ 0]$. Nếu tính nhầm tổng tích luỹ trên phân phối đầy đủ ($0{,}5912 \to 0{,}8087 \to 0{,}9406$), sẽ phải giữ 3 token và ra $[0{,}6285;\ 0{,}2312;\ 0{,}1402;\ 0;\ 0]$, khác với `generate()`.

Kiểm tra bằng NumPy (đã chạy, kết quả chép nguyên văn):

```python
import numpy as np
np.set_printoptions(suppress=True)

def softmax(z):
    e = np.exp(z - np.max(z))          # trừ max để tránh tràn số; exp(-inf) = 0
    return e / e.sum()

def phan_phoi_giai_ma(logits, temperature=1.0, top_k=None, top_p=None):
    """Phân phối sau temperature -> top-k -> top-p, theo quy ước của Transformers [W58][W63]."""
    z = np.asarray(logits, dtype=float) / temperature
    if top_k is not None and top_k > 0:
        nguong = np.sort(z)[::-1][min(top_k, z.size) - 1]
        z = np.where(z < nguong, -np.inf, z)            # loại token ngoài top-k (gán -inf)
    if top_p is not None and top_p < 1.0:
        thu_tu = np.argsort(z)                          # sắp TĂNG dần như TopPLogitsWarper
        tich_luy = np.cumsum(softmax(z[thu_tu]))        # softmax trên logits ĐÃ qua top-k
        loai = tich_luy <= 1 - top_p
        loai[-1] = False                                # luôn giữ ít nhất 1 token
        z[thu_tu[loai]] = -np.inf
    return softmax(z)                                   # chuẩn hoá lại trên các token còn lại

tokens = ["biển", "hải sản", "yến sào", "núi", "mưa"]
logits = [3.0, 2.0, 1.5, 0.5, -1.0]
cau_hinh = {
    "greedy (argmax)":     None,
    "T=0.5":               dict(temperature=0.5),
    "T=1.0":               dict(temperature=1.0),
    "T=2.0":               dict(temperature=2.0),
    "top_k=3":             dict(top_k=3),
    "top_p=0.75":          dict(top_p=0.75),
    "T=0.5, top_p=0.9":    dict(temperature=0.5, top_p=0.9),
    "top_k=3, top_p=0.85": dict(top_k=3, top_p=0.85),
    "top_k=2, top_p=0.7":  dict(top_k=2, top_p=0.7),
}
for ten, kw in cau_hinh.items():
    if kw is None:
        print(f"{ten:19s} -> {tokens[int(np.argmax(logits))]}")
        continue
    q = phan_phoi_giai_ma(logits, **kw)
    print(f"{ten:19s} -> {np.round(q, 4)}")

rng = np.random.default_rng(42)
q = phan_phoi_giai_ma(logits, temperature=1.0, top_p=0.75)
mau = rng.choice(len(tokens), size=1000, p=q)
print("Tần suất 1000 lần lấy mẫu (top_p=0.75):", np.bincount(mau, minlength=5))
```

```text
greedy (argmax)     -> biển
T=0.5               -> [0.8388 0.1135 0.0418 0.0057 0.0003]
T=1.0               -> [0.5912 0.2175 0.1319 0.0485 0.0108]
T=2.0               -> [0.3999 0.2425 0.1889 0.1146 0.0541]
top_k=3             -> [0.6285 0.2312 0.1402 0.     0.    ]
top_p=0.75          -> [0.7311 0.2689 0.     0.     0.    ]
T=0.5, top_p=0.9    -> [0.8808 0.1192 0.     0.     0.    ]
top_k=3, top_p=0.85 -> [0.7311 0.2689 0.     0.     0.    ]
top_k=2, top_p=0.7  -> [1. 0. 0. 0. 0.]
Tần suất 1000 lần lấy mẫu (top_p=0.75): [721 279   0   0   0]
```

**Nhận xét:** Tần suất thực nghiệm (721/1000 và 279/1000) xấp xỉ phân phối lý thuyết 0,7311 và 0,2689; chạy với seed khác sẽ cho con số hơi khác, đó là bản chất của Sampling. Temperature không đổi thứ hạng các token (argmax vẫn là "biển"), chỉ đổi độ chênh lệch; vì vậy Greedy không bị ảnh hưởng bởi temperature, khớp với lưu ý temperature chỉ có tác dụng khi `do_sample=True` [W55]. Hai dòng cuối kiểm tra trường hợp gộp bộ lọc: với `top_k=3, top_p=0.85` hàm giữ 2 token (bước 8); với `top_k=2, top_p=0.7`, sau top-k token đầu đã có $0{,}7311 \ge 0{,}7$ nên chỉ còn 1 token. Hàm cài đúng quy ước của Transformers: top-k gán $-\infty$ trước, top-p sắp tăng dần, lấy softmax trên logits còn lại, loại token có tổng tích luỹ $\le 1 - p$ và luôn giữ ít nhất 1 token [W58][W63]. Hàm `phan_phoi_giai_ma` cũng chính là dạng bài của Phần 3 bài giữa kỳ A2: áp hai cấu hình giải mã cho trước trên bảng logits mẫu bằng NumPy (đề cương mục 7.3).

### Ví dụ 2 — Greedy và Beam Search trên cây xác suất 2 bước (số liệu giả lập) [W54] (CLO3 · Bloom 3)
**Đề:** Một mô hình đồ chơi sinh chuỗi 2 token. Bước 1: $P(A) = 0{,}5$, $P(B) = 0{,}4$, $P(C) = 0{,}1$. Bước 2 (có điều kiện theo token bước 1):

| Bước 1 | $P(x \mid \cdot)$ | $P(y \mid \cdot)$ | $P(z \mid \cdot)$ |
|---|---|---|---|
| A | 0,4 | 0,3 | 0,3 |
| B | 0,9 | 0,05 | 0,05 |
| C | 0,5 | 0,25 | 0,25 |

So sánh chuỗi do Greedy và Beam Search (`num_beams=2`) chọn.

**Lời giải:**
- Bước 1 (Greedy): bước 1 chọn A (0,5); bước 2 chọn x (0,4). Chuỗi "Ax" có $P = 0{,}5 \times 0{,}4 = 0{,}20$, $\log P = -0{,}6931 - 0{,}9163 = -1{,}6094$.
- Bước 2 (Beam, $k = 2$): sau bước 1 giữ 2 tiền tố tốt nhất A ($\log = -0{,}6931$) và B ($\log = -0{,}9163$); C bị loại.
- Bước 3: mở rộng 6 ứng viên và tính tổng log-xác suất: Ax $= -1{,}6094$; Ay $=$ Az $= -0{,}6931 - 1{,}2040 = -1{,}8971$; Bx $= -0{,}9163 - 0{,}1054 = -1{,}0217$; By $=$ Bz $= -0{,}9163 - 2{,}9957 = -3{,}9120$.
- Bước 4: giữ 2 chuỗi có điểm cao nhất: Bx ($P = 0{,}36$) và Ax ($P = 0{,}20$). Beam chọn "Bx" dù token đầu B có xác suất thấp hơn A, đúng ý "nhìn trước" của Beam Search [W54].

Mã kiểm tra (đã chạy, kết quả chép nguyên văn):

```python
import math
P1 = {"A": 0.5, "B": 0.4, "C": 0.1}
P2 = {"A": {"x": 0.4, "y": 0.3, "z": 0.3},
      "B": {"x": 0.9, "y": 0.05, "z": 0.05},
      "C": {"x": 0.5, "y": 0.25, "z": 0.25}}

def beam_search(num_beams):
    beams = sorted(P1.items(), key=lambda t: -t[1])[:num_beams]          # giữ num_beams tiền tố tốt nhất
    beams = [(tt, math.log(p)) for tt, p in beams]
    ung_vien = [(tt + t2, s + math.log(p2)) for tt, s in beams for t2, p2 in P2[tt].items()]
    ung_vien.sort(key=lambda t: -t[1])
    return ung_vien[:num_beams]

for nb in (1, 2):
    for chuoi, logp in beam_search(nb):
        print(f"num_beams={nb}: {chuoi}  log p = {logp:.4f}  p = {math.exp(logp):.2f}")
```

```text
num_beams=1: Ax  log p = -1.6094  p = 0.20
num_beams=2: Bx  log p = -1.0217  p = 0.36
num_beams=2: Ax  log p = -1.6094  p = 0.20
```

**Nhận xét:** Với `num_beams=1`, hàm trên chính là Greedy, khớp với tài liệu: `num_beams` phải > 1, nếu không thì tương đương Greedy [W54]. Beam Search tốn chi phí tính toán gấp khoảng `num_beams` lần so với Greedy vì phải chạy mô hình cho mọi beam (suy luận của giảng viên từ cách thuật toán giữ $k$ chuỗi, không lấy từ nguồn đo đạc). Chuỗi xác suất cao nhất chưa chắc là chuỗi hay nhất về mặt con người đánh giá [W59].

### Ví dụ 3 — Vì sao Top-p linh hoạt hơn Top-k: phân phối nhọn và phân phối phẳng (số liệu giả lập) [W59, mục 3.2] (CLO3 · Bloom 3)
**Đề:** So sánh top-k ($k = 3$) và top-p ($p = 0{,}9$) trên hai phân phối ($T = 1$):
- Nhọn (sau "Thủ đô của Việt Nam là …"): logits $[6;\ 2;\ 1;\ 0{,}5;\ 0]$.
- Phẳng (sau "Cuối tuần này tôi muốn …"): logits $[1{,}0;\ 0{,}9;\ 0{,}8;\ 0{,}7;\ 0{,}6]$.

**Lời giải** (tính bằng hàm `phan_phoi_giai_ma` ở Ví dụ 1):
- Bước 1, phân phối nhọn: $P = [0{,}9694;\ 0{,}0178;\ 0{,}0065;\ 0{,}0040;\ 0{,}0024]$. Top-p $0{,}9$: token đầu đã có $0{,}9694 \ge 0{,}9$, nên chỉ giữ 1 token, sau chuẩn hoá là $[1;\ 0;\ 0;\ 0;\ 0]$. Top-k $3$: giữ cả 2 token kém, chuẩn hoá thành $[0{,}9756;\ 0{,}0179;\ 0{,}0066;\ 0;\ 0]$, xác suất token kém tăng nhẹ.
- Bước 2, phân phối phẳng: $P = [0{,}2419;\ 0{,}2188;\ 0{,}1980;\ 0{,}1792;\ 0{,}1621]$, tổng tích luỹ $[0{,}2419;\ 0{,}4607;\ 0{,}6587;\ 0{,}8379;\ 1]$. Top-p $0{,}9$ cần đủ 5 token (4 token mới đạt 0,8379 < 0,9), nên giữ nguyên phân phối. Top-k $3$ cắt bỏ 2 lựa chọn vẫn hợp lý (17,92% và 16,21%), chuẩn hoá thành $[0{,}3672;\ 0{,}3322;\ 0{,}3006;\ 0;\ 0]$.

**Nhận xét:** Top-k giữ đúng 3 token trong cả hai ngữ cảnh: thừa khi nhọn, thiếu khi phẳng. Top-p giữ 1 token khi nhọn và 5 token khi phẳng. Đây là lập luận Holtzman và cộng sự dùng để đề xuất Nucleus Sampling [W59, mục 3.2].

### Ví dụ 4 — Tác động của `repetition_penalty = 1.2` (số liệu giả lập) [W57][W58][W61] (CLO3 · Bloom 3)
**Đề:** Dùng lại logits ở Ví dụ 1. Giả sử "biển" (logit 3,0) và "mưa" (logit −1,0) đã xuất hiện trong prompt hoặc trong phần đã sinh. Tính logits và phân phối mới với `repetition_penalty = 1.2`, $T = 1$.

**Lời giải:**
- Bước 1: "biển" có logit dương nên chia: $3{,}0 / 1{,}2 = 2{,}5$. "mưa" có logit âm nên nhân: $-1{,}0 \times 1{,}2 = -1{,}2$ [W58]. Ba token còn lại giữ nguyên. Logits mới: $[2{,}5;\ 2{,}0;\ 1{,}5;\ 0{,}5;\ -1{,}2]$.
- Bước 2: $e^{z'} = [12{,}1825;\ 7{,}3891;\ 4{,}4817;\ 1{,}6487;\ 0{,}3012]$, tổng $26{,}0032$, nên $P' = [0{,}4685;\ 0{,}2842;\ 0{,}1724;\ 0{,}0634;\ 0{,}0116]$.
- Bước 3, so với Ví dụ 1 ($P = [0{,}5912;\ 0{,}2175;\ 0{,}1319;\ 0{,}0485;\ 0{,}0108]$): "biển" giảm từ 0,5912 xuống 0,4685, các token chưa xuất hiện đều tăng.

**Nhận xét:** Xác suất của "mưa" *tăng nhẹ* từ 0,0108 lên 0,0116 dù logit của nó bị giảm, vì "biển" mất nhiều xác suất nên mẫu số giảm mạnh. Điều đúng là "mưa" bị bất lợi **tương đối** so với token chưa xuất hiện: tỉ số $P(\text{mưa})/P(\text{núi})$ giảm từ $e^{-1{,}5} = 0{,}2231$ xuống $e^{-1{,}7} = 0{,}1827$. Nếu áp công thức gốc của CTRL (chia mọi logit cho $\theta$), logit của "mưa" thành $-1{,}0/1{,}2 = -0{,}8333$, tức tăng lên, trái mục đích phạt; đó là lý do Transformers nhân logit âm với penalty [W58][W61]. Vì Transformers xét cả token trong prompt [W57], một prompt nhắc nhiều lần "biển Nha Trang" sẽ khiến mô hình né chữ "biển" ngay từ đầu; với tác vụ cần lặp thuật ngữ, nên giữ penalty nhỏ (1,1 như ví dụ của tài liệu [W57]) hoặc không dùng.

## 5. Lỗi thường gặp và hiểu lầm

| Hiểu lầm | Thực tế | Cách nhận biết (nguồn) |
|---|---|---|
| Đặt `temperature=0.8` là đủ để có đầu ra đa dạng | Temperature chỉ có tác dụng khi `do_sample=True` [W55][W63]. Trên mô hình mà `generation_config.json` không bật `do_sample` (dùng mặc định thư viện), lệnh đó vẫn là Greedy [W54]. Ngược lại, có mô hình bật sẵn `do_sample` (Qwen2.5-0.5B-Instruct [W62]), nên cùng lệnh đó lại lấy mẫu, kèm `top_k`, `top_p` của mô hình | In `model.generation_config` trước khi chạy; nếu chạy nhiều lần vẫn ra đúng một văn bản thì đang là Greedy ([W54]; [W55]; [W56]; [W62]) |
| Không truyền tham số nào thì `generate()` dùng mặc định của thư viện; bỏ `repetition_penalty` là "không phạt" | Giá trị trong `generation_config.json` của mô hình được dùng trước; chỉ tham số không đặt ở đâu mới nhận mặc định thư viện. Qwen2.5-0.5B-Instruct đặt sẵn `top_k` 20, `top_p` 0,8, `repetition_penalty` 1,1 | Đặt tường minh `do_sample`, `top_k`, `top_p`, `repetition_penalty=1.0` khi cần đối chứng ([W56]; [W62]) |
| Gộp top-k với top-p thì tổng tích luỹ của top-p tính trên phân phối đầy đủ | Top-p chạy sau top-k và tính trên phân phối đã chuẩn hoá lại sau top-k | Ví dụ 1, bước 8: $k = 3$, $p = 0{,}85$ giữ 2 token, không phải 3 ([W58]; [W63]) |
| `generate()` tự sinh đến hết câu | Mặc định chỉ tối đa 20 token mới nếu `GenerationConfig` không đặt khác | Đầu ra bị cắt giữa câu; đặt `max_new_tokens` ([W54]; [W55]) |
| Đệm phải hay trái đều như nhau | Mô hình decoder-only phải đệm trái khi chạy theo lô | Hàng ngắn trong lô cho đầu ra lặp vô nghĩa như `'33333333333'` ([W55]) |
| `num_beams=1` là Beam Search với 1 beam, khác Greedy | `num_beams=1` tương đương Greedy | Kết quả trùng với `do_sample=False` (Ví dụ 2; [W54]) |
| Beam Search luôn cho văn bản tốt nhất | Chuỗi xác suất cao nhất thường nhạt, chung chung, có thể lặp; Beam hợp tác vụ bám đầu vào | Truyện sinh bằng Beam lặp cụm từ quen thuộc ([W59]; [W60, mục 5.4]; [S01, Module 3.1]) |
| Greedy an toàn cho mọi độ dài | Greedy bắt đầu tự lặp khi sinh chuỗi dài | Đoạn văn dài lặp cùng một câu ([W54]; [S01, Module 3.1]) |
| Top-k với một $k$ cố định là đủ | $k$ cố định thừa khi phân phối nhọn, thiếu khi phân phối phẳng | Ví dụ 3 ([W59, mục 3.2]) |
| `repetition_penalty` chỉ xét token mô hình tự sinh | Với mô hình decoder-only, token trong prompt cũng bị phạt theo mặc định | Mô hình né từ khoá có trong prompt (Ví dụ 4; [W57]) |
| `repetition_penalty` càng lớn càng tốt | Tác giả CTRL gợi ý khoảng 1,2; tài liệu dùng ví dụ 1,1; phạt mạnh làm mô hình né cả thuật ngữ cần thiết | So sánh 1,1 / 1,2 / 1,5 trên cùng prompt ([W61, mục 4.1]; [W57]) |
| Truyền prompt dạng chuỗi trơn cho mô hình chat | Mô hình chat cần chat template với `role` và `content` | Mô hình trả lời lạc hoặc tiếp tục văn bản thay vì trả lời ([W55]) |
| Chỉnh `temperature`, `top_p` qua Gemini API để làm thực nghiệm | Gemini 4 và Gemini 3.6+ không còn áp dụng các tham số này | Có cảnh báo deprecation, đầu ra không đổi ([W47]) |

## 6. Tóm tắt
- `generate()` lặp tự hồi quy: tính logits trên toàn từ điển, chọn token, nối vào chuỗi, dừng khi gặp EOS hoặc đủ `max_new_tokens` [S01, Chương 3, Module 3.1][W55].
- Greedy (mặc định của thư viện) chọn argmax: nhanh, nhất quán, dễ lặp ở chuỗi dài; Beam Search giữ `num_beams` chuỗi, tối ưu xác suất tổng, hợp dịch và tóm tắt [S01, Chương 3, Module 3.1][W54].
- Sampling (`do_sample=True`) rút ngẫu nhiên theo phân phối; Temperature chia logits ($T<1$ nhọn, $T>1$ phẳng); Top-k giữ $k$ token đầu; Top-p giữ tập nhỏ nhất có tổng xác suất $\ge p$, co giãn theo ngữ cảnh [S01, Chương 3, Module 3.1][W59].
- Mặc định khi `generation_config.json` không đặt: `temperature` 1,0, `top_k` 50, `top_p` 1,0; `repetition_penalty` 1,0 là không phạt [W56]. Giá trị trong `generation_config.json` của mô hình được dùng trước mặc định thư viện (Qwen2.5-0.5B-Instruct: `do_sample` true, `top_k` 20, `top_p` 0,8, `repetition_penalty` 1,1), nên luôn in `model.generation_config` và đặt tường minh tham số khi thực nghiệm [W56][W62].
- Thứ tự trong `generate()`: `repetition_penalty` → (chỉ khi `do_sample=True`) temperature → top-k → top-p; top-p tính trên phân phối đã chuẩn hoá lại sau top-k [W58][W63].
- `repetition_penalty` > 1 giảm logit token đã xuất hiện (chia logit dương, nhân logit âm), xét cả prompt [W57][W58][W61].
- Chạy theo lô với mô hình decoder-only: `padding_side="left"`; mô hình chat: dùng chat template [W55].
- Với Gemini 4 và 3.6+, các tham số lấy mẫu không còn áp dụng; thực nghiệm giải mã làm trên mô hình mã nguồn mở hoặc logits mẫu [W47].

## 7. Câu hỏi ôn tập
1. Mô tả bằng lời (hoặc sơ đồ) vòng lặp tự hồi quy của `generate()` và hai điều kiện dừng. *(CLO3 · Bloom 2)* [S01, Chương 3, Module 3.1][W55]
2. So sánh ưu, nhược điểm và bối cảnh áp dụng của Greedy Search, Beam Search và Sampling (kết hợp Top-k/Top-p). *(CLO3 · Bloom 2; cải biên từ câu tự luận 1 Chương 3 của [S01])* [S01, Chương 3, Câu hỏi ôn tập][W54][W59]
3. Cho logits $[2{,}0;\ 1{,}0;\ 0{,}0;\ -1{,}0]$ của 4 token. (a) Tính phân phối với $T = 1$ và $T = 0{,}5$. (b) Phân phối sau top-k $= 2$ ($T = 1$). (c) Tập nhân và phân phối sau top-p $= 0{,}8$ ($T = 1$). (d) Phân phối khi gộp top-k $= 3$ với top-p $= 0{,}9$ ($T = 1$) theo quy ước của `generate()`; so với kết quả nếu tính tổng tích luỹ trên phân phối đầy đủ. Làm tròn 4 chữ số thập phân. *(CLO3 · Bloom 3)* [W58][W59][W63]
4. Với logits ở câu 3, token thứ nhất (logit 2,0) và token thứ tư (logit −1,0) đã xuất hiện. Tính logits và phân phối mới với `repetition_penalty = 1.2`. *(CLO3 · Bloom 3)* [W58]
5. Trong cây xác suất của Ví dụ 2, đổi $P(x \mid B)$ thành 0,6 và $P(y \mid B) = P(z \mid B) = 0{,}2$. Greedy và Beam Search (`num_beams=2`) chọn chuỗi nào? Giải thích. *(CLO3 · Bloom 3)* [W54]
6. Một bạn dùng một mô hình mà `generation_config.json` không đặt tham số giải mã nào (tức dùng mặc định của thư viện), chạy `model.generate(**inputs, temperature=1.5)` năm lần và nhận đúng một văn bản giống nhau, bị cắt giữa câu. (a) Chỉ ra hai nguyên nhân và viết lại lệnh gọi cho đúng. (b) Nếu chạy đúng lệnh ban đầu trên `Qwen/Qwen2.5-0.5B-Instruct`, năm lần chạy còn ra cùng một văn bản không? Những tham số giải mã nào thực sự được áp dụng? *(CLO3 · Bloom 3)* [W54][W55][W56][W62]
7. Một lô gồm 2 prompt độ dài khác nhau chạy trên mô hình decoder-only; prompt ngắn cho đầu ra lặp vô nghĩa. Giải thích nguyên nhân và cách sửa ở bước tạo tokenizer. *(CLO3 · Bloom 3)* [W55]
8. Đề xuất cấu hình `generate()` (chiến lược, các tham số chính) cho ba tác vụ: (a) trích xuất thông tin phản ánh khách hàng ra JSON (Tuần 6); (b) tóm tắt biên bản họp; (c) viết 5 khẩu hiệu quảng bá du lịch Nha Trang. Lý giải từng lựa chọn. *(CLO3 · Bloom 3)* [S01, Chương 3, Module 3.1][W54][W55][W59]
9. Vì sao bài giảng không dùng Gemini API để thực nghiệm temperature và top-p? Nêu hai phương án thay thế. *(CLO3 · Bloom 2)* [W47]

**Đáp án gợi ý (dành cho giảng viên):**
- Câu 3: (a) $T = 1$: $e^{z} = [7{,}3891;\ 2{,}7183;\ 1;\ 0{,}3679]$, tổng $11{,}4752$, $P = [0{,}6439;\ 0{,}2369;\ 0{,}0871;\ 0{,}0321]$. $T = 0{,}5$: $e^{z/T} = [54{,}5982;\ 7{,}3891;\ 1;\ 0{,}1353]$, tổng $63{,}1225$, $P = [0{,}8650;\ 0{,}1171;\ 0{,}0158;\ 0{,}0021]$. (b) $[0{,}7311;\ 0{,}2689;\ 0;\ 0]$. (c) Tổng tích luỹ $0{,}6439 \to 0{,}8808$, tập nhân gồm 2 token đầu, phân phối giống (b): $[0{,}7311;\ 0{,}2689;\ 0;\ 0]$. (d) Top-k $= 3$ loại token thứ tư; chuẩn hoá lại: tổng $e^{z} = 11{,}1073$, $[0{,}6652;\ 0{,}2447;\ 0{,}0900]$; cộng dồn $0{,}6652 \to 0{,}9100 \ge 0{,}9$, nên giữ 2 token: $[0{,}7311;\ 0{,}2689;\ 0;\ 0]$ [W58][W63]. Nếu cộng dồn trên phân phối đầy đủ ($0{,}6439 \to 0{,}8808 \to 0{,}9679$) sẽ giữ 3 token và ra $[0{,}6652;\ 0{,}2447;\ 0{,}0900;\ 0]$: sai so với `generate()`. (Đã kiểm bằng hàm `phan_phoi_giai_ma` ở Ví dụ 1.)
- Câu 4: logits mới $[1{,}6667;\ 1{,}0;\ 0{,}0;\ -1{,}2]$; $P' = [0{,}5684;\ 0{,}2919;\ 0{,}1074;\ 0{,}0323]$. Sinh viên cần nêu logit âm được nhân, không chia [W58].
- Câu 5: Greedy vẫn là Ax ($0{,}20$). Beam giữ A, B; Bx $= 0{,}4 \times 0{,}6 = 0{,}24 > 0{,}20$, nên Beam chọn Bx. ($\log$: Bx $= -0{,}9163 - 0{,}5108 = -1{,}4271 > -1{,}6094$.)
- Câu 6: (a) với cấu hình mặc định của thư viện, thiếu `do_sample=True` nên vẫn là Greedy, temperature không có tác dụng [W55]; thiếu `max_new_tokens` nên dừng ở 20 token mặc định [W54][W55]. Sửa: `model.generate(**inputs, do_sample=True, temperature=1.5, max_new_tokens=200)`; nên đặt tường minh thêm `top_k`, `top_p` nếu muốn kiểm soát đầy đủ (mặc định thư viện `top_k` 50 [W56]). (b) Không: `generation_config.json` của Qwen2.5-0.5B-Instruct đặt `do_sample: true` nên lệnh ban đầu đã lấy mẫu, mỗi lần một khác. Tham số thực dùng: `temperature` 1,5 (tham số truyền vào ghi đè 0,7 của mô hình), `top_k` 20, `top_p` 0,8, `repetition_penalty` 1,1 lấy từ tệp của mô hình [W56][W62]; đầu ra vẫn bị cắt ở 20 token vì tệp không đặt `max_new_tokens`/`max_length` [W62][W54]. Chấm đủ ý khi sinh viên nêu được "phụ thuộc `generation_config` của mô hình" và kể đúng các tham số kế thừa.
- Câu 7: đệm phải khiến hàng ngắn phải sinh tiếp sau token đệm; sửa bằng `AutoTokenizer.from_pretrained(..., padding_side="left")`, gán `pad_token` nếu tokenizer chưa có [W55].
- Câu 8: (a) Greedy, `max_new_tokens` vừa đủ, có kiểm tra JSON như Tuần 6; (b) Beam Search, có thể thêm `length_penalty`; (c) Sampling, temperature khoảng 0,8 trở lên và top-p khoảng 0,9, có thể thêm `repetition_penalty` nhẹ. Chấm theo lý giải gắn với đặc điểm tác vụ, không bắt buộc đúng một con số.

## 8. Tài liệu tham khảo
- [S01] Giáo trình "Làm chủ AI từ cơ bản đến nâng cao", Chương 3, Module 3.1; Câu hỏi ôn tập Chương 3 (trắc nghiệm câu 1–2, tự luận câu 1); Bài thực hành Chương 3, Phần 1 và tiêu chí chấm "Thực nghiệm Decoding". Module 2.2 cho token.
- [W47] Google AI for Developers, "Text generation", Gemini Generate Content API (Legacy), mục "System instructions and other configurations". https://ai.google.dev/gemini-api/docs/generate-content/text-generation (truy cập 2026-12-18).
- [W54] Hugging Face, Transformers documentation, "Generation strategies" (trang hiển thị v5.24.1). https://huggingface.co/docs/transformers/en/generation_strategies (truy cập 2026-12-18).
- [W55] Hugging Face, Transformers documentation, "Text generation" (LLM tutorial; docs main, liên kết API v5.23.0). https://huggingface.co/docs/transformers/llm_tutorial (truy cập 2026-12-18).
- [W56] Hugging Face, Transformers documentation, "Generation" (`GenerationConfig`, v5.27.0). https://huggingface.co/docs/transformers/main_classes/text_generation (truy cập 2026-12-18).
- [W57] Hugging Face, Transformers documentation, "Utilities for Generation" (`RepetitionPenaltyLogitsProcessor`, v5.27.0). https://huggingface.co/docs/transformers/internal/generation_utils (truy cập 2026-12-18).
- [W58] Hugging Face, mã nguồn `transformers` v5.27.0, `src/transformers/generation/logits_process.py`. https://github.com/huggingface/transformers/blob/v5.27.0/src/transformers/generation/logits_process.py (truy cập 2026-12-18).
- [W59] A. Holtzman, J. Buys, L. Du, M. Forbes, Y. Choi, "The Curious Case of Neural Text Degeneration", arXiv:1904.09751, mục 3.1–3.3, Bảng 1. https://ar5iv.labs.arxiv.org/html/1904.09751 (bản HTML; trang abstract https://arxiv.org/abs/1904.09751; truy cập 2026-12-18).
- [W60] A. Fan, M. Lewis, Y. Dauphin, "Hierarchical Neural Story Generation", arXiv:1805.04833, mục 5.4. https://ar5iv.labs.arxiv.org/html/1805.04833 (truy cập 2026-12-18).
- [W61] N. S. Keskar và cộng sự, "CTRL: A Conditional Transformer Language Model for Controllable Generation", arXiv:1909.05858, mục 4.1. https://ar5iv.labs.arxiv.org/html/1909.05858 (truy cập 2026-12-18).
- [W62] Qwen, tệp `generation_config.json` của mô hình `Qwen/Qwen2.5-0.5B-Instruct`, Hugging Face Hub. https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/generation_config.json (truy cập 2026-12-18; công cụ WebFetch trả bản lưu đệm ngày 2026-12-03).
- [W63] Hugging Face, mã nguồn `transformers` v5.27.1, `src/transformers/generation/utils.py`, hàm `GenerationMixin._get_logits_processor`. https://github.com/huggingface/transformers/blob/v5.27.1/src/transformers/generation/utils.py (truy cập 2026-12-18; trang chỉ hiển thị phần đầu tệp, khối hàm được đọc trên tệp cùng phiên bản của gói đã cài).
- Xem Tuần 5 cho softmax và tokenization; Tuần 6 cho prompt, chat và JSON; Tuần 9–10 cho tinh chỉnh và LLM cục bộ (GGUF, LM Studio, đo tokens/s).

## 9. Kế hoạch lên lớp
Chuẩn bị của sinh viên: đọc Module 3.1 của S01 và mục 3.1–3.3 của bài giảng; mang máy có NumPy. Nếu dùng Colab cho phần `generate()`, đăng nhập sẵn tài khoản Google.

Buổi lý thuyết (100 phút). Dạy mục 3.1–3.6 và Ví dụ 1–4; mục 3.7 trình diễn bằng mã (giảng viên chạy trước trên Colab và chiếu kết quả, hoặc chỉ đọc mã nếu không có môi trường).

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–5 | Nối Tuần 6: prompt điều khiển "nói gì", giải mã điều khiển "chọn token ra sao"; nêu lý do không dùng Gemini API (W47) | Dự đoán: cùng một prompt, vì sao chatbot trả lời mỗi lần một khác? | CLO3 |
| 5–20 | Logits, softmax, vòng lặp tự hồi quy, điều kiện dừng (mục 3.1, sơ đồ); Ví dụ 1 bước 1–2 | Tính tay $P$ với $T = 1$ theo cặp, so với bảng | CLO3 |
| 20–35 | Greedy và Beam Search (mục 3.2); Ví dụ 2 | Điền bảng 6 ứng viên của Ví dụ 2, chỉ ra chuỗi Beam chọn | CLO3 |
| 35–55 | Sampling, Temperature, Top-k, Top-p và thứ tự áp dụng (mục 3.3); Ví dụ 1 bước 3, 5–8 (bước 4 tự đọc); Ví dụ 3 bước 1 (bước 2 giao tự đọc, làm lại ở Lab Phần A) | Tính top-p $= 0{,}75$ và trường hợp gộp top-k với top-p (bước 8); giải thích bằng lời vì sao top-k "thừa khi nhọn, thiếu khi phẳng" | CLO3 |
| 55–65 | `repetition_penalty` và `no_repeat_ngram_size` (mục 3.4); Ví dụ 4 | Giải thích vì sao xác suất "mưa" tăng nhẹ dù bị phạt | CLO3 |
| 65–78 | `max_new_tokens`, EOS, đệm trái/phải, mặc định của mô hình (`generation_config.json`), chat template (mục 3.5); đọc mã mục 3.7 | Chỉ ra dòng nào trong mã mục 3.7 xử lý từng vấn đề của mục 3.5 | CLO3 |
| 78–90 | Bảng chọn chiến lược theo tác vụ (mục 3.6); lỗi thường gặp (mục 5) | Làm nhanh câu hỏi 6, thảo luận câu 8 | CLO3 |
| 90–97 | Tóm tắt (mục 6); nhắc phạm vi giữa kỳ tuần 8 (CLO1–3, Phần 3 dùng bảng logits mẫu) | Ghi các dạng bài cần ôn | CLO3 |
| 97–100 | Hỏi đáp | Ghi câu hỏi còn lại | CLO3 |

Buổi thực hành (100 phút), theo đề cương tuần 7: thí nghiệm có đối chứng trên mô hình nhỏ chạy CPU/Colab, so sánh 3 cấu hình, kèm Quiz 3. Đề bài chi tiết thuộc LAB-07 (do `lab-designer` biên soạn). Phần A chạy hoàn toàn ngoại tuyến bằng NumPy; Phần B cần PyTorch và mạng để tải mô hình. Nếu không có môi trường cho Phần B, giảng viên phát notebook chạy sẵn kèm đầu ra đã lưu để sinh viên phân tích (phương án notebook chạy sẵn đã nêu trong đề cương, mục giả định hạ tầng). [Cần bổ sung tài liệu: mô hình nhỏ và môi trường chạy chốt cho lớp (Colab hoặc phòng máy có PyTorch)]

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–10 | Kiểm tra môi trường: NumPy; trên Colab: `transformers`, `torch`, tải trước mô hình nhỏ | Chạy ô kiểm tra môi trường | CLO3 |
| 10–35 | Phần A: phát bảng logits mới (6–8 token) và 4 cấu hình giải mã (nếu có cấu hình gộp top-k với top-p thì đáp án theo quy ước top-p tính sau top-k, mục 3.3) | Dùng hàm `phan_phoi_giai_ma` (Ví dụ 1), lập bảng phân phối, lấy mẫu 1000 lần, so tần suất với lý thuyết; thêm `repetition_penalty` vào hàm (áp dụng trước temperature, đúng thứ tự của `generate()` [W63]) | CLO3 |
| 35–70 | Phần B: hướng dẫn chạy mã mục 3.7 với một prompt chung; nhắc in `model.generation_config` trước, cắt phần prompt khỏi đầu ra, cố định seed bằng `set_seed` khi so sánh | Chạy Greedy, Beam (`num_beams=4`), Sampling (`temperature=0.8`, `top_p=0.9`, `top_k=0` để tắt top-k 20 của mô hình [W62]); thử `repetition_penalty` 1,0 / 1,2, đặt tường minh cả hai giá trị vì mặc định của mô hình là 1,1 [W62]; thử lô 2 prompt với đệm phải rồi đệm trái | CLO3 |
| 70–85 | Hướng dẫn lập bảng so sánh định tính theo tiêu chí chấm của S01 (Bài thực hành Chương 3, tiêu chí 1) | Lập bảng: tính đa dạng, độ lặp, độ bám prompt, độ dài; giải thích tác động từng siêu tham số | CLO3 |
| 85–95 | Quiz 3 (10 phút, 5 câu trắc nghiệm cải biên từ S01 Chương 3, xáo trộn đáp án) | Làm quiz cá nhân | CLO3 |
| 95–100 | Giao về nhà: hoàn thiện bảng so sánh định tính 3 chiến lược; ôn tập giữa kỳ | Ghi yêu cầu nộp bài | CLO3 |

Gợi ý nội dung Quiz 3 (cải biên, không chép nguyên văn S01): (1) chiến lược nào luôn chọn token xác suất cao nhất [S01, Chương 3, trắc nghiệm câu 1]; (2) tăng temperature từ 0,1 lên 1,2 thì phân phối và đầu ra thay đổi ra sao [S01, Chương 3, trắc nghiệm câu 2]; (3) top-p $= 0{,}75$ trên một bảng 4 xác suất cho trước giữ bao nhiêu token [W59]; (4) trên mô hình dùng cấu hình giải mã mặc định của thư viện, đặt `temperature` mà không đặt `do_sample=True` thì có tác dụng không [W55][W63]; (5) hướng đệm đúng cho mô hình decoder-only khi chạy theo lô [W55].

Ghi chú tổng: 100 phút lý thuyết + 100 phút thực hành = 2 giờ + 2 giờ, khớp đề cương tuần 7 (2 LT + 2 TH). Sản phẩm buổi thực hành (bảng so sánh định tính) là minh chứng CLO3 cho phần bài thực hành của A1; Quiz 3 thuộc phần quiz của A1; Phần A (logits mẫu bằng NumPy) là dạng của Phần 3 bài giữa kỳ A2 (đề cương mục 7.3).
