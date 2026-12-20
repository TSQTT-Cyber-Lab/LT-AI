---
id: LEC-08
week: 8
title: "Bài giảng tuần 8: Ôn tập CLO1–CLO3 và tổ chức đánh giá giữa kỳ A2"
clos: [CLO1, CLO2, CLO3]
duration: "LT 2 giờ (100 phút, ôn tập) + TH 2 giờ (100 phút, bài giữa kỳ A2), quy ước 1 giờ = 1 tiết 50 phút"
sources: [S01, W24, W26, W27, W29, W33, W34, W40, W41, W43, W45, W51, W52, W53, W54, W55, W56, W57, W58, W59, W63, W64, W164]
---

# Tuần 8 — Ôn tập CLO1–CLO3 và tổ chức đánh giá giữa kỳ A2

> Phạm vi: buổi lý thuyết ôn tập có hệ thống nội dung Tuần 1–7 (CLO1–CLO3); buổi thực hành là bài giữa kỳ A2 tại phòng máy, chạy ngoại tuyến (đề cương mục 5, tuần 8; mục 7.3). Bài giảng này **không** chứa đề hay đáp án A2; đề A2 là hạng mục riêng (ASM-A2). Các ví dụ ôn tập dưới đây được chọn **khác dạng** với mô tả các phần của A2 trong đề cương, để sinh viên ôn kỹ năng chứ không ôn "đề".
>
> Quy ước: số liệu ghi "giả lập" do giảng viên đặt ra để minh hoạ, không phải số đo thực tế. Mọi phép tính đã được chạy kiểm bằng Python 3.13 (NumPy 2.5, pandas 3.0, scikit-learn 1.10, Pydantic 2.13) và chép nguyên kết quả.

## 1. Mục tiêu bài học
Sau buổi học, sinh viên có thể:
- Giải thích mối liên hệ giữa các bước của quy trình ML end-to-end, mạng nơ-ron và Transformer đã học ở Tuần 1–5 bằng một sơ đồ tổng hợp — *CLO1, Bloom 2*
- Nhận diện vùng underfitting và overfitting trên bảng điểm train/kiểm định theo một siêu tham số, và chọn cấu hình có căn cứ — *CLO1, Bloom 2*
- Phát hiện và sửa lỗi rò rỉ dữ liệu khi chuẩn hoá; tính đúng kích thước tensor qua các lớp CNN — *CLO2, Bloom 3*
- Lần vết một chuỗi prompt có kiểm tra JSON ba tầng để chỉ ra lỗi được bắt ở tầng nào và lỗi nào lọt qua — *CLO3, Bloom 3*
- Áp dụng `repetition_penalty`, temperature và top-p theo đúng thứ tự của `generate()` để dự đoán token được chọn — *CLO3, Bloom 3*
- Nắm quy định, cấu trúc điểm và môi trường ngoại tuyến của bài giữa kỳ A2 — *CLO1–CLO3 (tổ chức đánh giá)*

## 2. Kiến thức tiên quyết
- NumPy, vector hoá (xem Tuần 1); Pandas, làm sạch, z-score (xem Tuần 2).
- Chia train/dev/test, overfitting/underfitting, Accuracy/Precision/Recall/F1, cross-validation, `Pipeline` (xem Tuần 3).
- Perceptron, vòng lặp huấn luyện, `Conv2d`/`MaxPool2d` (xem Tuần 4); tokenization, embedding, self-attention (xem Tuần 5).
- Prompt 4 thành phần, few-shot, CoT, prompt chaining, kiểm tra JSON ba tầng, `mock_llm` (xem Tuần 6).
- Logits, Greedy/Beam/Sampling, temperature, top-k, top-p, `repetition_penalty` và thứ tự áp dụng trong `generate()` (xem Tuần 7).

## 3. Nội dung

### 3.1 Sơ đồ tổng hợp CLO1–CLO3
Sơ đồ dưới đây nối các chủ đề của Tuần 1–7 vào ba CLO và vào ba phần của A2 theo đề cương mục 7.3 (Phần 1 – CLO1, Phần 2 – CLO2, Phần 3 – CLO3). Lộ trình này bám cấu trúc Chương 1–3 của giáo trình: nền tảng dữ liệu và học máy, học sâu và Transformer, prompt và điều khiển sinh văn bản [S01, Chương 1–3].

```mermaid
flowchart LR
  subgraph D["Dữ liệu và học máy (Tuần 1–3)"]
    T1["NumPy: mảng, vector hoá"] --> T2["Pandas: làm sạch, z-score, đặc trưng"]
    T2 --> T3["scikit-learn: chia tập, Pipeline, CV, chỉ số"]
  end
  subgraph N["Học sâu và Transformer (Tuần 4–5)"]
    T4["Perceptron, backprop, CNN"] --> T5["Token, embedding, self-attention"]
  end
  subgraph L["Điều khiển LLM (Tuần 6–7)"]
    T6["Prompt 4 thành phần, few-shot, CoT, chaining, JSON"] --> T7["Logits, Greedy/Beam/Sampling, T, top-k, top-p, penalty"]
  end
  T3 --> C1["CLO1: giải thích, nhận diện over/underfitting"]
  T4 --> C1
  T5 --> C1
  T2 --> C2["CLO2: triển khai pipeline có CV, CNN cơ bản"]
  T3 --> C2
  T4 --> C2
  T6 --> C3["CLO3: prompting, JSON, tham số giải mã"]
  T7 --> C3
  C1 --> A1["A2 Phần 1 (3,0 điểm)"]
  C2 --> A2["A2 Phần 2 (4,0 điểm)"]
  C3 --> A3["A2 Phần 3 (3,0 điểm)"]
```

Đọc sơ đồ theo hai chiều: chiều ngang là đường đi của dữ liệu và mô hình (từ bảng dữ liệu đến LLM); chiều dọc là "kiến thức nào được đo ở phần nào". Tuần 4–5 vừa phục vụ CLO1 (giải thích nguyên lý) vừa phục vụ CLO2 (CNN cơ bản), nhưng theo đề cương mục 7.3, phần CNN bằng PyTorch không nằm trong A2 vì máy thi chỉ cần các thư viện chạy ngoại tuyến; CNN đã được đánh giá qua lab tuần 4 của A1 (đề cương mục 7.2).

### 3.2 Bảng kiến thức trọng tâm
Bảng tóm lược những gì sinh viên phải nói lại được (cột 2) và tính/viết lại được (cột 3). Nguồn ghi đúng như bài giảng tuần tương ứng đã dùng.

| Tuần | Kiến thức phải giải thích được | Công thức / API phải dùng được | CLO | Nguồn |
|---|---|---|---|---|
| 1 | ML tự tìm quy luật từ dữ liệu thay vì quy tắc cứng; quan hệ AI ⊃ ML ⊃ DL | `ndarray`, vector hoá thay vòng lặp | CLO1, CLO2 | [S01, Module 1.1–1.2] |
| 2 | Làm sạch (khuyết, ngoại lai, thang đo), EDA, Feature Engineering | $z=(x-\mu)/\sigma$, $\sigma$ với ddof = 0, `fit` trên train rồi `transform` | CLO2 | [S01, Module 1.2][W24] |
| 3 | Train/dev/test; test chỉ dùng một lần; overfitting = train cao, kiểm định thấp; underfitting = cả hai thấp; điều chuẩn | Accuracy, $P=\frac{TP}{TP+FP}$, $R=\frac{TP}{TP+FN}$, $F_1=\frac{2TP}{2TP+FP+FN}$; `make_pipeline`, `cross_val_score` | CLO1, CLO2 | [S01, Module 1.3][W26][W27][W64] |
| 4 | Forward, loss, backward, cập nhật $w \leftarrow w-\eta\,\partial L/\partial w$; Conv và Pooling trích đặc trưng không gian | Công thức $H_{out}$ của `Conv2d`/`MaxPool2d` | CLO1, CLO2 | [S01, Chương 2, Module 2.1][W33][W34] |
| 5 | Subword tokenization; embedding là bảng tra; self-attention; positional encoding | $\text{softmax}(QK^T/\sqrt{d_k})V$; `nn.Embedding`: $(\text{batch}, L) \to (\text{batch}, L, H)$ | CLO1 | [S01, Chương 2, Module 2.2][W40][W41] |
| 6 | Prompt 4 thành phần; few-shot; CoT; prompt chaining có vòng phản hồi; structured output không bảo đảm đúng nghĩa | Kiểm tra ba tầng: `json.loads` → Pydantic → quy tắc nghiệp vụ | CLO3 | [S01, Chương 2, Module 2.3][W43][W45][W51][W52][W53] |
| 7 | Vòng lặp tự hồi quy; Greedy/Beam/Sampling; T, top-k, top-p chỉ tác dụng khi `do_sample=True` | $P_T \propto \exp(z_l/T)$; tập nhân top-p; penalty chia logit dương, nhân logit âm; thứ tự penalty → T → top-k → top-p | CLO3 | [S01, Chương 3, Module 3.1][W55][W58][W59][W63] |

Ba quy tắc "xương sống" thường bị hỏi lại dưới nhiều hình thức:
1. **Chẩn đoán từ điểm train và điểm kiểm định.** Trang scikit-learn viết: nếu điểm train và điểm validation đều thấp thì mô hình underfitting; nếu điểm train cao và điểm validation thấp thì mô hình overfitting; điểm train thấp mà validation cao thường không xảy ra [W64, mục 3.5.1]. Quy tắc này khớp với cách giáo trình đặt vấn đề cân bằng độ phức tạp mô hình [S01, Module 1.3].
2. **Mọi thứ được "học" phải học trên train.** Tiền xử lý như chuẩn hoá phải được học từ tập train rồi áp dụng cho dữ liệu giữ lại; đóng gói trong `Pipeline` để việc này diễn ra đúng trong từng fold [W27, mục 3.1.1]. Chọn siêu tham số theo điểm validation làm điểm đó bị lệch lạc quan, nên ước lượng khả năng tổng quát phải tính trên một tập test khác [W64, mục 3.5.1].
3. **Kiểm tra đầu ra LLM bằng mã, không tin bằng mắt.** Structured output bảo đảm JSON đúng cú pháp theo schema nhưng không bảo đảm giá trị đúng ngữ nghĩa, nên luôn kiểm tra trong mã ứng dụng [W43].

### 3.3 Công thức cần thuộc cho phần CLO1–CLO2
Chẩn đoán dựa trên **khoảng cách tổng quát hoá** (do giảng viên đặt tên để tiện so sánh, không phải thuật ngữ của nguồn):

$$
\Delta = s_{\text{train}} - s_{\text{val}}
$$

Trong đó: $s_{\text{train}}$ là điểm (ví dụ F1 hoặc Accuracy) trên tập train; $s_{\text{val}}$ là điểm trên tập kiểm định hoặc trung bình các fold CV. $\Delta$ lớn kèm $s_{\text{train}}$ cao là dấu hiệu overfitting; $\Delta$ nhỏ nhưng cả hai điểm cùng thấp là dấu hiệu underfitting [W64, mục 3.5.1]. "Cao" và "thấp" luôn là so sánh tương đối giữa các cấu hình hoặc so với yêu cầu bài toán; nguồn không đưa ngưỡng tuyệt đối.

Với CV $k$ fold, báo cáo trung bình và độ lệch chuẩn của $k$ điểm [W27, mục 3.1.1]:

$$
\bar{s} = \frac{1}{k}\sum_{j=1}^{k} s_j, \qquad \text{sd} = \sqrt{\frac{1}{k}\sum_{j=1}^{k}(s_j-\bar{s})^2}
$$

Trong đó: $s_j$ là điểm trên fold kiểm định thứ $j$; $\bar{s}$ là điểm CV trung bình; sd là độ lệch chuẩn (viết theo mẫu số $k$, như `numpy.std` mặc định). Hai cấu hình có $\bar{s}$ chênh nhau ít hơn sd thì chưa đủ căn cứ để nói cấu hình nào tốt hơn (quy tắc thực hành đã dùng ở Tuần 3, Ví dụ 3).

Kích thước đầu ra của `Conv2d` và `MaxPool2d` theo một chiều [W33][W34]:

$$
H_{out} = \left\lfloor \frac{H_{in} + 2\cdot\text{padding} - \text{dilation}\cdot(\text{kernel\_size}-1) - 1}{\text{stride}} + 1 \right\rfloor
$$

Trong đó: $H_{in}$ là kích thước vào; padding là số ô đệm mỗi phía; dilation mặc định 1; kernel_size là kích thước cửa sổ; stride là bước trượt; $\lfloor\cdot\rfloor$ là phần nguyên dưới. Với `MaxPool2d(2)`, stride mặc định bằng kernel_size [W34] nên mỗi chiều giảm một nửa (Tuần 4, mục 3.4).

### 3.4 Công thức cần thuộc cho phần CLO3
Phân phối token kế tiếp với temperature $T$ [W59, mục 3.3]:

$$
P_T(x_t = v_l \mid x_{1:t-1}) = \frac{\exp(z_l / T)}{\sum_{l'} \exp(z_{l'} / T)}
$$

Trong đó: $z_l$ là logit của token $v_l$; $T>0$; $T=1$ là softmax thường. Vì $\exp(\cdot/T)$ đồng biến khi $T>0$, thứ tự các token theo xác suất không đổi khi đổi $T$, nên temperature không đổi token mà Greedy chọn (suy luận trực tiếp từ công thức). Hơn nữa trong `generate()`, khối temperature, top-k, top-p chỉ được thêm khi `do_sample=True` [W63], khớp lưu ý temperature chỉ có tác dụng khi lấy mẫu [W55].

`repetition_penalty` $\theta$ áp lên logit của token đã xuất hiện (gồm cả token trong prompt với mô hình decoder-only) [W57][W58]:

$$
z'_l =
\begin{cases}
z_l / \theta & \text{nếu token } l \text{ đã xuất hiện và } z_l > 0 \\
z_l \cdot \theta & \text{nếu token } l \text{ đã xuất hiện và } z_l < 0 \\
z_l & \text{nếu chưa xuất hiện}
\end{cases}
$$

Top-p giữ tập nhỏ nhất $V^{(p)}$ có tổng xác suất $\ge p$ rồi chuẩn hoá lại [W59, mục 3.1]; trong mã nguồn Transformers, xác suất được sắp tăng dần và token có tổng tích luỹ $\le 1-p$ bị loại [W58]. Thứ tự trong `generate()`: penalty trước, rồi (chỉ khi lấy mẫu) temperature → top-k → top-p [W63].

```mermaid
flowchart LR
  Z["Logits z"] --> R["repetition_penalty (luôn áp nếu khác 1,0)"]
  R --> Q{"do_sample?"}
  Q -- "False" --> G["Greedy: argmax (hoặc Beam nếu num_beams > 1)"]
  Q -- "True" --> T["Chia temperature"] --> K["Top-k"] --> P["Top-p trên phân phối sau top-k"] --> S["Rút mẫu"]
```

### 3.5 Đường đi của tensor qua CNN và Transformer
Hai "bản đồ kích thước" dưới đây là công cụ ôn nhanh nhất cho CLO1–CLO2: nếu tính đúng kích thước ở từng bước, sinh viên đã hiểu mỗi lớp làm gì.

- **CNN:** ảnh $C \times H \times W$ → `Conv2d` đổi số kênh và kích thước theo công thức mục 3.3 → `MaxPool2d` giảm kích thước → `Flatten` thành vector độ dài $C' \cdot H' \cdot W'$ → `Linear` ra số lớp [W33][W34].
- **Transformer:** chỉ số token $(\text{batch}, L)$ → `nn.Embedding` cho $(\text{batch}, L, H)$ [W41] → ma trận điểm $QK^T$ có kích thước $L \times L$ cho mỗi câu, softmax theo hàng thành trọng số có tổng 1, nhân với $V$ cho lại $L$ vector đầu ra [W40, mục 3.2.1]. Vì attention không có recurrence hay convolution, cần positional encoding để mô hình biết thứ tự token [W40, mục 3.5].

### 3.6 Tổ chức bài giữa kỳ A2
**Cấu trúc (theo đề cương mục 7.3, công bố cho sinh viên từ đầu học phần).** Bài 10 điểm, làm cá nhân tại phòng máy, 90 phút làm bài cộng 10 phút phát và nộp bài, vừa 2 giờ thực hành (100 phút). Phần 1: 3,0 điểm, CLO1, khoảng 20 phút, Bloom 2. Phần 2: 4,0 điểm, CLO2, khoảng 40 phút, Bloom 3, làm trên notebook khung. Phần 3: 3,0 điểm, CLO3, khoảng 30 phút, Bloom 3, dùng hàm `mock_llm` cục bộ và bảng logits mẫu với NumPy. A2 chiếm 30% điểm học phần. Dữ liệu và ngữ cảnh của đề là mới, không lấy lại đề cũ hay ví dụ của bài giảng.

**Quy định phòng thi.** Áp dụng quy chế thi và kiểm tra của trường [Cần bổ sung tài liệu: quy chế tổ chức thi, kiểm tra của trường (giấy tờ tùy thân, đến muộn, xử lý vi phạm, biên bản)]. Các quy định riêng của học phần đã có trong đề cương mục 9: không dùng trợ lý AI trong A2; máy thi chạy ngoại tuyến, không cần khoá API. Đề xuất bổ sung (giảng viên quyết định): không mang điện thoại, đồng hồ thông minh vào chỗ ngồi; không dùng USB cá nhân; được mở tài liệu giấy hay không do giảng viên công bố trước ít nhất một tuần.

**Môi trường ngoại tuyến.** Máy thi cài sẵn Python, Jupyter và các thư viện cần cho đề; mạng Internet bị ngắt ở mức phòng máy để không truy cập được trợ lý AI trực tuyến (đề cương mục 7.3). Đề xuất danh sách tối thiểu theo nội dung Tuần 1–7: `numpy`, `pandas`, `scikit-learn`, `jupyter`; thêm `pydantic` nếu đề Phần 3 yêu cầu kiểm tra schema như Tuần 6. Không cần PyTorch và không cần `transformers`, vì Phần 3 làm trên bảng logits mẫu bằng NumPy. Danh sách và phiên bản chốt theo đề A2 [Cần bổ sung tài liệu: cấu hình phòng máy, quy trình ngắt mạng và tài khoản thi của trường].

**Hàm `mock_llm`.** Giảng viên cung cấp một hàm Python cục bộ trả lời **xác định** theo mẫu prompt và không gọi mạng (đề cương mục 7.3), cùng dạng giao diện `mock_llm(prompt: str) -> str` đã dùng ở Tuần 6, Ví dụ 3. Sinh viên cần lưu ý ba điều: (i) hàm trong đề A2 có quy tắc trả lời riêng, được mô tả trong đề, không giống bản của Tuần 6; (ii) vì `mock_llm` chỉ thay thế lời gọi LLM, mọi đầu ra vẫn phải kiểm tra ba tầng như với LLM thật [W43]; (iii) mã gọi `mock_llm` nên nhận hàm LLM làm tham số (như `llm=mock_llm` ở Tuần 6) để sau này thay bằng lời gọi API thật mà không sửa logic chuỗi.

**Quy trình phát và nộp bài (đề xuất).**
1. Trước buổi thi (ngoài giờ lớp): kỹ thuật viên/giảng viên chạy ô kiểm tra môi trường trên từng máy (nhập đủ thư viện, `mock_llm` chạy được, không vào được Internet), chuẩn bị 1–2 máy dự phòng.
2. Phút 0–5: điểm danh, sinh viên ngồi theo sơ đồ, giảng viên phát đề (bản giấy hoặc tệp) và thư mục bài làm gồm notebook khung, dữ liệu, tệp chứa `mock_llm`. Sinh viên đổi tên notebook theo mẫu `A2_<MSSV>.ipynb` và ghi họ tên, MSSV ở ô đầu.
3. Phút 5–95: làm bài 90 phút; giảng viên nhắc giờ ở phút 50 và phút 85.
4. Phút 95–100: dừng làm, chọn *Restart & Run All* để bảo đảm notebook chạy từ đầu, lưu, nộp theo phương thức giảng viên công bố; giảng viên kiểm tra đủ tệp và ký biên bản.
5. Máy hỏng giữa giờ: chuyển máy dự phòng, cộng bù thời gian bị mất, ghi biên bản.

**Nguyên tắc chấm.** Chấm theo rubric và ma trận đặc tả của hạng mục ASM-A2; notebook phải chạy được từ đầu đến cuối như yêu cầu "chạy thông suốt" của giáo trình đối với bài thực hành [S01, Chương 1, Bài thực hành].

**Checklist của sinh viên trước ngày thi.**
- Tự làm lại không xem đáp án: Tuần 3 Ví dụ 2–3, Tuần 6 Ví dụ 2–3, Tuần 7 Ví dụ 1 và câu 3–4.
- Viết được từ trí nhớ: `make_pipeline(StandardScaler(), ...)` với `cross_val_score(..., cv=5, scoring=...)`; vòng `try/except` cho `json.loads` và `model_validate_json`; hàm NumPy tính softmax có temperature và top-k.
- Biết đọc thông báo lỗi `JSONDecodeError` [W51] và các mã lỗi Pydantic `missing`, `int_parsing`, `json_invalid` [W52].

## 4. Ví dụ minh hoạ
Năm ví dụ dưới đây ôn đủ ba CLO. Chúng cố ý khác dạng với mô tả từng phần của A2 trong đề cương mục 7.3 (ví dụ: Phần 1 của A2 cho số liệu train/test, còn Ví dụ 1 dùng bảng theo siêu tham số; Phần 3 của A2 áp hai cấu hình temperature/top-k, còn Ví dụ 5 ôn penalty và top-p).

### Ví dụ 1 — Đọc bảng điểm theo độ sâu cây để tìm vùng underfitting/overfitting (số liệu giả lập) [W64][W27][S01, Module 1.3] (CLO1 · Bloom 2)
**Đề:** Một nhóm dự đoán khách hàng ngừng dùng ví điện tử huấn luyện `DecisionTreeClassifier` với `max_depth` lần lượt 1, 2, 4, 8, 16. Với mỗi giá trị, nhóm ghi F1 trên toàn tập train và F1 trung bình ± độ lệch chuẩn của 5-fold CV trên tập train (tập test giữ riêng). (a) Chỉ ra vùng underfitting, vùng overfitting. (b) Chọn `max_depth`. (c) Điểm CV của cấu hình được chọn có phải là ước lượng khả năng tổng quát cuối cùng không?

| `max_depth` | F1 train | F1 CV (trung bình ± sd) |
|---|---|---|
| 1 | 0,62 | 0,60 ± 0,03 |
| 2 | 0,71 | 0,69 ± 0,03 |
| 4 | 0,83 | 0,80 ± 0,02 |
| 8 | 0,95 | 0,78 ± 0,04 |
| 16 | 1,00 | 0,71 ± 0,05 |

**Lời giải:**
- Bước 1: tính $\Delta = s_{\text{train}} - s_{\text{CV}}$ (mục 3.3): 0,02; 0,02; 0,03; 0,17; 0,29.
- Bước 2: độ sâu 1–2 có $\Delta$ nhỏ nhưng cả hai điểm đều thấp nhất bảng, nên là vùng underfitting. Độ sâu 8–16 có điểm train cao (0,95; 1,00) và điểm CV giảm, $\Delta$ tăng mạnh (0,17; 0,29), nên là vùng overfitting [W64, mục 3.5.1]. Độ sâu càng lớn, cây càng phức tạp; đây đúng là vấn đề cân bằng độ phức tạp mô hình [S01, Module 1.3].
- Bước 3: chọn `max_depth = 4` vì có F1 CV cao nhất (0,80) và $\Delta$ nhỏ. So với độ sâu 8: $0{,}80 - 0{,}78 = 0{,}02$, nhỏ hơn sd của độ sâu 8 (0,04), nên hai cấu hình chưa khác biệt rõ về điểm CV; khi đó ưu tiên cây nông hơn vì $\Delta$ nhỏ hơn nhiều (đây là quy tắc thực hành, không phải định lý).
- Bước 4: không. Vì `max_depth` được chọn dựa trên điểm CV, điểm này bị lệch lạc quan; phải huấn luyện lại trên toàn tập train và đánh giá **một lần** trên tập test đã giữ riêng [W64, mục 3.5.1][W27, mục 3.1].

**Nhận xét:** Trong scikit-learn, bảng như trên được sinh bằng `validation_curve(estimator, X, y, param_name="max_depth", param_range=[...])`, tương tự ví dụ `param_name="C"` của trang tài liệu [W64, mục 3.5.1]. Lưu ý dạng bài này khác chẩn đoán một cặp số train/test (Tuần 3, Ví dụ 1): ở đây phải so sánh nhiều cấu hình và cân nhắc độ lệch chuẩn.

### Ví dụ 2 — Bản đồ kích thước tensor qua một CNN nhỏ và một lớp attention [W33][W34][W40][W41] (CLO2 · Bloom 3, CLO1 · Bloom 2)
**Đề:** (a) Ảnh màu 3×32×32 đi qua `Conv2d(3, 8, kernel_size=3, padding=1)` → `MaxPool2d(2)` → `Conv2d(8, 16, kernel_size=3)` → `MaxPool2d(2)` → `Flatten`. Tính kích thước sau từng lớp. (b) Một lô 2 câu, mỗi câu 6 token, embedding $H = 8$. Cho $Q, K, V$ cùng kích thước với đầu ra embedding. Tính kích thước của đầu ra embedding, ma trận $QK^T$, và đầu ra attention.

**Lời giải (a)** (công thức mục 3.3, dilation = 1, stride của Conv = 1):
- Conv1: $\lfloor (32 + 2\cdot 1 - 2 - 1)/1 + 1 \rfloor = 32$ → $8\times 32\times 32$ (padding 1 với kernel 3 giữ nguyên kích thước).
- Pool1: $\lfloor (32 - 1 - 1)/2 + 1 \rfloor = 16$ → $8\times 16\times 16$.
- Conv2: $\lfloor (16 - 2 - 1)/1 + 1 \rfloor = 14$ → $16\times 14\times 14$.
- Pool2: $\lfloor (14 - 1 - 1)/2 + 1 \rfloor = 7$ → $16\times 7\times 7$.
- Flatten: $16\cdot 7\cdot 7 = 784$ đặc trưng, nên lớp `Linear` tiếp theo phải có `in_features=784`.

**Lời giải (b):** `nn.Embedding` cho $(2, 6, 8)$ [W41]. $QK^T$ (chuyển vị hai trục cuối của $K$) cho $(2, 6, 6)$: mỗi câu có một ma trận $6\times 6$ điểm giữa mọi cặp token; chia cho $\sqrt{d_k}=\sqrt{8}$ rồi softmax theo hàng, mỗi hàng có tổng 1; nhân với $V$ cho $(2, 6, 8)$ [W40, mục 3.2.1].

Mã kiểm tra bằng NumPy (không cần PyTorch):

```python
import numpy as np
def h_out(h, k, s=1, p=0, d=1):
    return int(np.floor((h + 2*p - d*(k - 1) - 1) / s + 1))
h1 = h_out(32, 3, p=1); h2 = h_out(h1, 2, s=2); h3 = h_out(h2, 3); h4 = h_out(h3, 2, s=2)
print(h1, h2, h3, h4, 16 * h4 * h4)

rng = np.random.default_rng(0)
B, L, H = 2, 6, 8
Q, K, V = (rng.normal(size=(B, L, H)) for _ in range(3))
S = Q @ K.transpose(0, 2, 1) / np.sqrt(H)
A = np.exp(S - S.max(-1, keepdims=True)); A /= A.sum(-1, keepdims=True)
print(S.shape, A.sum(-1).round(6).min(), (A @ V).shape)
```

Kết quả chạy:

```text
32 16 14 7 784
(2, 6, 6) 1.0 (2, 6, 8)
```

**Nhận xét:** Lỗi hay gặp là quên padding (tính Conv1 ra 30) hoặc lấy số đặc trưng của một cấu hình khác. Phép trừ `S.max(...)` trước `exp` chỉ để tránh tràn số; kết quả softmax không đổi vì tử và mẫu cùng nhân một hằng số (suy luận từ công thức softmax).

### Ví dụ 3 — Rò rỉ dữ liệu khi chuẩn hoá: cùng một khách hàng, hai giá trị z (bối cảnh Việt Nam, số liệu giả lập) [W24][W27] (CLO2 · Bloom 3)
**Đề:** Cột "số lần nạp tiền ví điện tử mỗi tháng" của 5 khách hàng trong tập train là $[2, 4, 6, 8, 10]$; một khách hàng trong tập test có giá trị 14. (a) Tính z-score của khách hàng test theo đúng quy trình. (b) Tính lại nếu lỡ `fit` scaler trên cả 6 giá trị. (c) Sửa đoạn mã sau:

```python
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)          # fit trên toàn bộ dữ liệu
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)
print(cross_val_score(LogisticRegression(max_iter=1000), X_train, y_train, cv=5).mean())
```

**Lời giải:**
- (a) Fit trên train: $\mu = 6$, $\sigma = \sqrt{\frac{(16+4+0+4+16)}{5}} = \sqrt{8} \approx 2{,}8284$ (ddof = 0 như `StandardScaler` [W24]). $z_{\text{test}} = (14-6)/2{,}8284 \approx 2{,}8284$.
- (b) Fit trên cả 6 giá trị: $\mu \approx 7{,}3333$, $\sigma \approx 3{,}9441$, $z_{\text{test}} \approx 1{,}6903$. Giá trị test đã "kéo" $\mu$ và $\sigma$, làm khách hàng này trông bớt bất thường; z của các khách hàng train cũng đổi (ví dụ giá trị 2 từ $-1{,}4142$ thành $-1{,}3522$). Mô hình huấn luyện trên dữ liệu đã chứa thông tin của tập test: đó là rò rỉ dữ liệu [W27, mục 3.1.1].
- (c) Hai lỗi: scaler fit trước khi chia train/test (rò rỉ sang test), và vì đã chuẩn hoá trước nên trong `cross_val_score` mỗi fold kiểm định cũng đã "góp" vào $\mu$, $\sigma$. Sửa: chia trước, đóng gói tiền xử lý với mô hình [W27, mục 3.1.1]:

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
print(cross_val_score(model, X_train, y_train, cv=5, scoring="f1").mean())
model.fit(X_train, y_train)      # rồi mới đánh giá một lần trên X_test
```

Mã kiểm tra số liệu (a)–(b):

```python
import numpy as np
tr = np.array([2, 4, 6, 8, 10.]); te = 14.
mu, sd = tr.mean(), tr.std(ddof=0)
print(mu, round(sd, 4), round((te - mu) / sd, 4))
al = np.append(tr, te); mu2, sd2 = al.mean(), al.std(ddof=0)
print(round(mu2, 4), round(sd2, 4), round((te - mu2) / sd2, 4), np.round((tr - mu2) / sd2, 4))
```

```text
6.0 2.8284 2.8284
7.3333 3.9441 1.6903 [-1.3522 -0.8452 -0.3381  0.169   0.6761]
```

**Nhận xét:** Với 5–6 điểm dữ liệu, khác biệt hiện rõ; với dữ liệu lớn, khác biệt về điểm số có thể nhỏ nhưng quy trình vẫn sai, và người chấm đánh giá quy trình. `scoring="f1"` được chọn vì nhãn "ngừng dùng" thường là lớp hiếm (cách chọn chỉ số đã học ở Tuần 3).

### Ví dụ 4 — Lần vết kiểm tra ba tầng trong chuỗi trích xuất phản ánh khách sạn ở Nha Trang (bối cảnh Việt Nam, giả lập) [S01, Chương 2, Module 2.3][W43][W51][W52] (CLO3 · Bloom 3)
**Đề:** Chuỗi 3 prompt (liệt kê ý chính → gán nhãn few-shot → xuất JSON) xử lý phản ánh: *"Phòng ở khách sạn Biển Xanh có gián, khăn tắm bẩn, lễ tân hứa đổi phòng nhưng không đổi."* Bốn lần chạy cho bốn đầu ra của bước 3. Với mỗi đầu ra, lỗi bị bắt ở tầng nào? Lỗi nào vòng phản hồi định dạng không cứu được?

```python
import json
from typing import Literal
from pydantic import BaseModel, ValidationError

class PhanAnhKS(BaseModel):
    khach_san: str
    loai_van_de: Literal["ve_sinh", "dat_phong", "thanh_toan", "khac"]
    muc_do: int            # quy tắc nghiệp vụ: 1-3
    can_hoan_tien: bool

def kiem_tra(text: str, van_ban_goc: str) -> str:
    try:
        json.loads(text)                                   # tầng 1: cú pháp
    except json.JSONDecodeError as e:
        return f"Tầng 1 - JSONDecodeError: {e}"
    try:
        obj = PhanAnhKS.model_validate_json(text)          # tầng 2: schema
    except ValidationError as e:
        return "Tầng 2 - " + ", ".join(f"{x['type']} ở {x['loc']}" for x in e.errors())
    if not 1 <= obj.muc_do <= 3:                           # tầng 3: nghiệp vụ
        return "Tầng 3 - muc_do ngoài 1-3"
    if obj.loai_van_de == "thanh_toan" and "tiền" not in van_ban_goc:
        return "Tầng 3 - nhãn thanh_toan nhưng văn bản gốc không nhắc tới tiền"
    return f"Hợp lệ: {obj}"

RAO = "`" * 3   # dấu rào Markdown mà LLM hay bọc quanh JSON
goc = "Phòng ở khách sạn Biển Xanh có gián, khăn tắm bẩn, lễ tân hứa đổi phòng nhưng không đổi."
dau_ra = [
    RAO + 'json\n{"khach_san": "Biển Xanh", "loai_van_de": "ve_sinh", "muc_do": 2, "can_hoan_tien": false}\n' + RAO,
    '{"khach_san": "Biển Xanh", "loai_van_de": "ve_sinh", "muc_do": "nặng", "can_hoan_tien": false}',
    '{"khach_san": "Biển Xanh", "loai_van_de": "thanh_toan", "muc_do": 2, "can_hoan_tien": false}',
    '{"khach_san": "Biển Xanh", "loai_van_de": "ve_sinh", "muc_do": 2, "can_hoan_tien": false}',
]
for i, t in enumerate(dau_ra, 1):
    print(f"Đầu ra {i}: {kiem_tra(t, goc)}")
```

Kết quả chạy (chép nguyên văn):

```text
Đầu ra 1: Tầng 1 - JSONDecodeError: Expecting value: line 1 column 1 (char 0)
Đầu ra 2: Tầng 2 - int_parsing ở ('muc_do',)
Đầu ra 3: Tầng 3 - nhãn thanh_toan nhưng văn bản gốc không nhắc tới tiền
Đầu ra 4: Hợp lệ: khach_san='Biển Xanh' loai_van_de='ve_sinh' muc_do=2 can_hoan_tien=False
```

**Lời giải:**
- Đầu ra 1: chuỗi bắt đầu bằng dấu rào Markdown nên không phải tài liệu JSON; `json.loads` ném `JSONDecodeError` (lớp con của `ValueError`, có vị trí dòng, cột) [W51]. Cách xử lý: yêu cầu "chỉ trả về JSON" trong prompt, hoặc dùng structured output [W43][W45]; vòng phản hồi gửi lại thông báo lỗi thường sửa được.
- Đầu ra 2: JSON đúng cú pháp nhưng `muc_do` là chữ; Pydantic báo `int_parsing` [W52]. Vòng phản hồi cũng sửa được vì thông báo chỉ rõ trường sai.
- Đầu ra 3: qua cả tầng 1 và 2, vì `thanh_toan` là nhãn hợp lệ của schema. Đây là lỗi **ngữ nghĩa** sinh ra từ bước 2 (gán nhãn); structured output không bảo đảm giá trị đúng nghĩa [W43]. Quy tắc tầng 3 ở đây chỉ là heuristic minh hoạ (dò từ "tiền"); trong thực tế cần kiểm tra riêng cho bước gán nhãn, ví dụ bộ ví dụ có đáp án để đo tỷ lệ gán đúng. Vòng phản hồi ở bước 3 không cứu được lỗi này vì nguyên nhân nằm ở bước trước.
- Đầu ra 4: hợp lệ cả ba tầng.

**Nhận xét:** Điểm mấu chốt của prompt chaining là mỗi bước có đầu ra trung gian kiểm tra được [S01, Chương 2, Module 2.3][W53]; vì vậy khi lỗi xuất hiện ở bước cuối, phải lần ngược xem lỗi sinh ra ở bước nào. Dạng bài này khác với việc tự viết chuỗi prompt chạy với `mock_llm` (dạng Phần 3 của A2): ở đây chỉ đọc và chẩn đoán.

### Ví dụ 5 — `repetition_penalty` đổi lựa chọn của Greedy; temperature thì không (bối cảnh Việt Nam, số liệu giả lập) [W55][W57][W58][W59][W63] (CLO3 · Bloom 3)
**Đề:** Mô hình đang sinh tiếp câu "Biển Nha Trang rất đẹp, nước rất ...". Logits của 5 ứng viên: "đẹp" 3,0; "xanh" 2,6; "trong" 1,5; "sạch" 1,0; `<eos>` −0,5. Các token "đẹp" và `<eos>` đã xuất hiện trong chuỗi. (a) Greedy chọn gì khi không phạt? (b) Với `repetition_penalty = 1.3`, `do_sample=False`, Greedy chọn gì? (c) Thêm `temperature=0.5` vào cấu hình (b) có đổi kết quả không? (d) Với `do_sample=True`, `temperature=1.0`, `top_k=0`, `top_p=0.9` và penalty 1,3, tập token có thể được rút là gì?

**Lời giải:**
- (a) Softmax của logits gốc: $[0{,}4857;\ 0{,}3256;\ 0{,}1084;\ 0{,}0657;\ 0{,}0147]$; argmax là "đẹp": câu lặp lại chữ "đẹp".
- (b) Penalty [W58]: "đẹp" có logit dương nên chia: $3{,}0/1{,}3 \approx 2{,}3077$; `<eos>` có logit âm nên nhân: $-0{,}5\times 1{,}3 = -0{,}65$. Logits mới $[2{,}3077;\ 2{,}6;\ 1{,}5;\ 1{,}0;\ -0{,}65]$, argmax là "xanh". Penalty được áp trước khi chọn token và áp cả khi không lấy mẫu [W63].
- (c) Không. Với `do_sample=False`, khối temperature không được thêm vào [W63][W55]; và kể cả nếu áp dụng, chia cho $T>0$ không đổi thứ tự (mục 3.4): với $T=0{,}5$ phân phối là $[0{,}3258;\ 0{,}5847;\ 0{,}0648;\ 0{,}0238;\ 0{,}0009]$, "xanh" vẫn lớn nhất.
- (d) Softmax sau penalty ($T=1$): tổng $e^{z'} \approx 31{,}237$, $P = [0{,}3218;\ 0{,}4310;\ 0{,}1435;\ 0{,}0870;\ 0{,}0167]$. Sắp giảm dần: xanh, đẹp, trong, sạch, `<eos>`; tổng tích luỹ $0{,}4310 \to 0{,}7528 \to 0{,}8963 \to 0{,}9833$. Ba token đầu mới đạt 0,8963 < 0,9 nên tập nhân gồm 4 token [W59, mục 3.1]; theo cách cài của Transformers, sắp tăng dần và loại token có tổng tích luỹ $\le 0{,}1$: chỉ `<eos>` (0,0167) bị loại, vì cộng thêm "sạch" thành 0,1037 > 0,1 [W58]. Phân phối sau chuẩn hoá lại: $[0{,}3272;\ 0{,}4383;\ 0{,}1459;\ 0{,}0885;\ 0]$.

```python
import numpy as np
tok = ["đẹp", "xanh", "trong", "sạch", "<eos>"]
z = np.array([3.0, 2.6, 1.5, 1.0, -0.5]); seen = [0, 4]
def sm(v): e = np.exp(v - v.max()); return e / e.sum()
zp = z.copy()
for i in seen:
    zp[i] = zp[i] / 1.3 if zp[i] > 0 else zp[i] * 1.3
P = sm(zp); asc = np.argsort(P); cum = np.cumsum(P[asc])
keep = np.ones(5, bool); keep[asc[cum <= 1 - 0.9]] = False
print(tok[int(z.argmax())], tok[int(zp.argmax())], np.round(zp, 4))
print(np.round(P, 4), np.round(sm(zp / 0.5), 4))
print(np.round(np.where(keep, P, 0) / P[keep].sum(), 4))
```

```text
đẹp xanh [ 2.3077  2.6     1.5     1.     -0.65  ]
[0.3218 0.431  0.1435 0.087  0.0167] [0.3258 0.5847 0.0648 0.0238 0.0009]
[0.3272 0.4383 0.1459 0.0885 0.    ]
```

**Nhận xét:** `<eos>` cũng bị phạt vì đã xuất hiện; với mô hình decoder-only, token của prompt cũng được tính là "đã xuất hiện" theo mặc định [W57]. Hệ quả cho tác vụ trích xuất (Tuần 6): penalty lớn có thể làm mô hình né chép lại đúng tên riêng có trong prompt.

## 5. Lỗi thường gặp và hiểu lầm
| Hiểu lầm | Thực tế | Cách nhận biết (nguồn) |
|---|---|---|
| Điểm train cao là mô hình tốt | Phải so với điểm kiểm định; train cao, kiểm định thấp là overfitting | $\Delta$ lớn trên bảng điểm ([W64, mục 3.5.1]; Ví dụ 1) |
| Điểm CV của cấu hình đã chọn là điểm báo cáo cuối | Chọn theo điểm validation làm điểm đó lệch; cần tập test riêng, dùng một lần | Báo cáo chỉ có điểm CV sau khi dò nhiều siêu tham số ([W64, mục 3.5.1]; [W27, mục 3.1]) |
| Chuẩn hoá toàn bộ dữ liệu rồi mới chia là vô hại | Rò rỉ thông tin của tập test/fold kiểm định | `fit_transform(X)` đứng trước `train_test_split` ([W24]; [W27, mục 3.1.1]; Ví dụ 3) |
| Accuracy cao nghĩa là mô hình tốt | Accuracy có thể che lỗi ở lớp hiếm; xem Precision, Recall, F1 | FN lớn dù Accuracy cao ([W26, mục 3.4.4.2, 3.4.4.9]; Tuần 3, Ví dụ 2) |
| Tính số đặc trưng sau Flatten bằng con số "nhớ" từ bài khác | Phải tính lại theo kích thước ảnh, padding, stride | Lỗi kích thước khi nối `Linear` ([W33][W34]; Ví dụ 2) |
| JSON đúng schema là dữ liệu đúng | Structured output không bảo đảm đúng ngữ nghĩa | Nhãn hợp lệ nhưng sai so với văn bản gốc ([W43]; Ví dụ 4) |
| Đặt `temperature` thấp là "tắt ngẫu nhiên"; đặt cao trong Greedy là "sáng tạo hơn" | Temperature chỉ có tác dụng khi `do_sample=True`; Greedy không chịu tác động | Đổi temperature mà đầu ra Greedy không đổi ([W55][W63]; Ví dụ 5) |
| Gộp top-k và top-p thì tính tổng tích luỹ trên phân phối đầy đủ | Top-p tính trên phân phối đã chuẩn hoá lại sau top-k | Giữ thừa token so với `generate()` ([W58][W63]; Tuần 7, Ví dụ 1 bước 8) |

## 6. Tóm tắt
- Ba CLO trước giữa kỳ đi theo một đường: dữ liệu → mô hình ML → mạng nơ-ron và Transformer → điều khiển LLM bằng prompt và giải mã [S01, Chương 1–3].
- Underfitting: điểm train và kiểm định cùng thấp; overfitting: train cao, kiểm định thấp; so sánh nhiều cấu hình kèm độ lệch chuẩn CV [W64, mục 3.5.1][W27, mục 3.1.1].
- Mọi bước "học" (scaler, mô hình, chọn siêu tham số) chỉ dùng tập train; đóng gói bằng `Pipeline`; test dùng một lần [W27, mục 3.1.1][W64, mục 3.5.1].
- Kích thước tensor: công thức $H_{out}$ cho Conv/Pool [W33][W34]; Embedding $(\text{batch}, L) \to (\text{batch}, L, H)$ [W41]; $QK^T$ có kích thước $L\times L$ mỗi câu [W40].
- Đầu ra LLM kiểm tra ba tầng; vòng phản hồi sửa được lỗi định dạng nhưng không sửa lỗi ngữ nghĩa của bước trước [W43][W51][W52][W53].
- Thứ tự giải mã: penalty → (chỉ khi lấy mẫu) temperature → top-k → top-p; temperature không đổi lựa chọn của Greedy [W55][W58][W63].
- A2: 10 điểm, 90 + 10 phút, cá nhân, ngoại tuyến, `mock_llm` cục bộ, không trợ lý AI (đề cương mục 7.3, mục 9).

## 7. Câu hỏi ôn tập
1. Vì sao tập test chỉ được dùng một lần? Điều gì xảy ra với độ tin cậy của điểm nếu nhóm dò 30 cấu hình siêu tham số và báo cáo điểm validation cao nhất? *(CLO1 · Bloom 2)* [W27][W64]
2. Logistic Regression có điều chuẩn với hệ số $\alpha$ (tham số `alpha` của `LogisticRegression` trong scikit-learn 1.10; `C` bị deprecated từ bản 1.10 và `alpha` tương đương `C = 1/alpha`, nên $\alpha$ lớn ứng với `C` nhỏ, tức điều chuẩn mạnh hơn [W164]) (giả lập): $\alpha = 10$: train 0,64 / CV 0,63; $\alpha = 1$: 0,74 / 0,72; $\alpha = 0{,}1$: 0,82 / 0,80; $\alpha = 0{,}01$: 0,90 / 0,76; $\alpha = 0{,}001$: 0,97 / 0,70. Chỉ ra vùng underfitting, overfitting, chọn $\alpha$ và giải thích theo vai trò của số hạng phạt. *(CLO1 · Bloom 2)* [W164][W64]
3. Mô hình phát hiện giao dịch gian lận trên 200 giao dịch, trong đó 10 giao dịch gian lận; mô hình gắn cờ 8 giao dịch, 5 đúng là gian lận, cho Accuracy 0,96, Precision 0,625, Recall 0,50. Mô hình "không bao giờ gắn cờ" cho Accuracy 0,95, Recall 0. Giải thích ý nghĩa của Precision và Recall trong tình huống này, vì sao Accuracy của hai mô hình gần bằng nhau, và chỉ số nào phản ánh đúng hơn mục tiêu phát hiện gian lận. *(CLO1 · Bloom 2)* [W26]
4. Giải thích vai trò của phép chia $\sqrt{d_k}$ và của positional encoding trong Transformer. *(CLO1 · Bloom 2)* [W40]
5. Ảnh 1×64×64 đi qua `Conv2d(1, 4, 5, padding=2)` → `MaxPool2d(2)` → `Conv2d(4, 8, 3, stride=2, padding=1)` → `MaxPool2d(2)` → `Flatten`. Tính kích thước sau từng lớp và `in_features` của lớp `Linear`. *(CLO2 · Bloom 3)* [W33][W34]
6. Một notebook gọi `scaler.fit_transform(X)` trước `train_test_split`, rồi dùng tập test để chọn `max_depth` tốt nhất trong 5 giá trị. Chỉ ra hai lỗi quy trình và viết lại phần mã đúng. *(CLO2 · Bloom 3)* [W24][W27]
7. Viết lại prompt "Tóm tắt email này" cho đủ 4 thành phần, kèm 2 ví dụ few-shot và yêu cầu đầu ra JSON có 3 khoá. *(CLO3 · Bloom 3)* [S01, Chương 2, Module 2.3][W45]
8. Ba đầu ra của bước JSON: (a) `{"a": 1, "b": 2,}`; (b) JSON hợp lệ nhưng thiếu khoá bắt buộc; (c) JSON đủ khoá, đúng kiểu, nhưng giá trị mâu thuẫn với văn bản gốc. Mỗi đầu ra bị bắt ở tầng nào, với lỗi/mã lỗi gì? *(CLO3 · Bloom 3)* [W43][W51][W52]
9. Cấu hình nào cho đầu ra giống nhau qua các lần chạy (bỏ qua trường hợp hai logit bằng nhau)? (a) `do_sample=False, temperature=1.5`; (b) `do_sample=True, top_k=1`; (c) `do_sample=True, temperature=0.3`; (d) `num_beams=3, do_sample=False`. Giải thích. *(CLO3 · Bloom 3)* [W55][W63][W54]
10. Một nhóm đặt `repetition_penalty=1.8` cho tác vụ trích xuất tên sản phẩm từ phản ánh khách hàng ra JSON, và thấy tên sản phẩm trong JSON hay bị viết sai. Giải thích nguyên nhân có thể và đề xuất cấu hình giải mã phù hợp hơn. *(CLO3 · Bloom 3)* [W57][W58][S01, Chương 3, Module 3.1]

**Đáp án gợi ý (dành cho giảng viên):**
- Câu 1: test là ước lượng độc lập chỉ khi không tham gia quyết định nào [W27, mục 3.1]; chọn cấu hình theo điểm validation làm điểm đó lệch lạc quan, cần một tập test khác để ước lượng khả năng tổng quát [W64, mục 3.5.1]. Dò càng nhiều cấu hình, khả năng chọn trúng cấu hình "may mắn" trên validation càng cao (suy luận).
- Câu 2: $\alpha = 10$ và $1$: cả hai điểm thấp, underfitting; $\alpha = 0{,}01$ và $0{,}001$: train cao, CV giảm ($\Delta$ = 0,14; 0,27), overfitting; chọn $\alpha = 0{,}1$ (CV cao nhất 0,80, $\Delta$ = 0,02). $\alpha$ lớn (tương đương `C` nhỏ) phạt tham số mạnh hơn, mô hình đơn giản hơn [W164] (Tuần 3, mục 3.4); chẩn đoán theo [W64, mục 3.5.1].
- Câu 3: $TP = 5$, $FP = 3$, $FN = 5$, $TN = 187$ (Accuracy $= 192/200$, Precision $= 5/8$, Recall $= 5/10$) [W26]. Precision 0,625: trong 8 giao dịch bị gắn cờ có 5 là gian lận thật (3 cảnh báo nhầm); Recall 0,50: mô hình chỉ bắt được 5/10 giao dịch gian lận. Accuracy gần bằng nhau vì 190/200 giao dịch là bình thường, nên đoán "bình thường" cho tất cả đã đạt 0,95; mô hình không gắn cờ có Recall $= 0$, vô dụng cho mục tiêu phát hiện gian lận. Nên dùng Recall (kèm Precision, hoặc F1 $= 10/18 \approx 0{,}556$) thay cho Accuracy khi lớp cần tìm hiếm.
- Câu 4: tích vô hướng lớn đẩy softmax vào vùng gradient rất nhỏ, chia $\sqrt{d_k}$ để tránh [W40, mục 3.2.1]; attention không có recurrence/convolution nên cần cộng positional encoding để biết thứ tự [W40, mục 3.5].
- Câu 5: Conv1 $\lfloor(64+4-4-1)/1+1\rfloor = 64$ → $4\times 64\times 64$; Pool → $4\times 32\times 32$; Conv2 $\lfloor(32+2-2-1)/2+1\rfloor = \lfloor 16{,}5\rfloor = 16$ → $8\times 16\times 16$; Pool → $8\times 8\times 8$; `in_features` $= 512$ (đã kiểm bằng hàm `h_out` ở Ví dụ 2).
- Câu 6: (1) rò rỉ do fit scaler trên toàn bộ dữ liệu; (2) dùng test để chọn siêu tham số. Sửa: chia train/test trước; `make_pipeline(StandardScaler(), DecisionTreeClassifier())` (với cây có thể bỏ scaler [W29], nhưng giữ cũng không sai); chọn `max_depth` bằng `cross_val_score` hoặc `validation_curve` trên train; đánh giá test một lần [W27][W64].
- Câu 7: chấm theo đủ 4 thành phần (Mục tiêu, Ngữ cảnh/Vai trò, Dữ liệu đầu vào, Định dạng đầu ra) [S01, Chương 2, Module 2.3]; hai ví dụ cùng định dạng, khác nội dung [W45]; JSON mô tả rõ tên khoá và kiểu.
- Câu 8: (a) tầng 1, `JSONDecodeError` (Python 3.13 báo "Illegal trailing comma before end of object: line 1 column 16 (char 15)") [W51]; (b) tầng 2, Pydantic mã `missing` [W52]; (c) qua tầng 1–2, chỉ bắt được bằng quy tắc nghiệp vụ hoặc kiểm tra riêng [W43].
- Câu 9: (a) xác định: Greedy, temperature không được áp khi `do_sample=False` [W55][W63]; (b) xác định: chỉ còn 1 token sau top-k nên phép rút luôn ra token đó (suy luận từ định nghĩa top-k); (c) không xác định: vẫn lấy mẫu, chỉ là phân phối nhọn hơn [W59]; (d) xác định: Beam Search chọn chuỗi có xác suất tổng thể cao nhất trong các beam [W54], không có bước rút ngẫu nhiên khi `do_sample=False` (suy luận từ mô tả của [W54]).
- Câu 10: penalty > 1 giảm logit của token đã xuất hiện, gồm cả token trong prompt với mô hình decoder-only [W57][W58], nên mô hình bị đẩy khỏi việc chép đúng tên sản phẩm có trong phản ánh. Đề xuất: Greedy với `repetition_penalty = 1.0` (không phạt [W56]) và `max_new_tokens` vừa đủ cho JSON; chỉ thêm penalty nhẹ nếu thật sự thấy lặp (Tuần 7, mục 3.6) [S01, Chương 3, Module 3.1].

## 8. Tài liệu tham khảo
- [S01] Giáo trình "Làm chủ AI từ cơ bản đến nâng cao", Chương 1 (Module 1.1–1.3, Bài thực hành), Chương 2 (Module 2.1–2.3), Chương 3 (Module 3.1).
- [W24] scikit-learn, `StandardScaler`. https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html (truy cập 2026-12-17).
- [W26] scikit-learn, "Model evaluation: quantifying the quality of predictions", mục 3.4.4.2, 3.4.4.6, 3.4.4.9. https://scikit-learn.org/stable/modules/model_evaluation.html (truy cập 2026-12-17).
- [W27] scikit-learn, "Cross-validation: evaluating estimator performance", mục 3.1, 3.1.1. https://scikit-learn.org/stable/modules/cross_validation.html (truy cập 2026-12-17).
- [W29] scikit-learn, "Decision Trees", mục 1.10. https://scikit-learn.org/stable/modules/tree.html (truy cập 2026-12-17).
- [W33] PyTorch 2.15, `torch.nn.Conv2d`. https://docs.pytorch.org/docs/2.15/generated/torch.nn.Conv2d.html (truy cập 2026-12-17).
- [W34] PyTorch 2.15, `torch.nn.MaxPool2d`. https://docs.pytorch.org/docs/2.15/generated/torch.nn.MaxPool2d.html (truy cập 2026-12-17).
- [W40] A. Vaswani và cộng sự, "Attention Is All You Need", mục 3.2.1, 3.5. https://arxiv.org/html/1706.03762 (truy cập 2026-12-17).
- [W41] PyTorch 2.15, `torch.nn.Embedding`. https://docs.pytorch.org/docs/2.15/generated/torch.nn.Embedding.html (truy cập 2026-12-17).
- [W43] Google AI for Developers, "Structured outputs" (Generate Content API, Legacy). https://ai.google.dev/gemini-api/docs/generate-content/structured-output?hl=en (truy cập 2026-12-18).
- [W45] Google AI for Developers, "Prompt design strategies". https://ai.google.dev/gemini-api/docs/prompting-strategies.md.txt (truy cập 2026-12-18).
- [W51] Python 3 documentation, `json`. https://docs.python.org/3/library/json.html (truy cập 2026-12-18).
- [W52] Pydantic Docs, "Validation Errors". https://pydantic.dev/docs/validation/latest/errors/validation_errors (truy cập 2026-12-18).
- [W53] Claude Platform Docs, "Prompting best practices" (Chain complex prompts). https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/chain-prompts (truy cập 2026-12-18).
- [W54] Hugging Face Transformers, "Generation strategies". https://huggingface.co/docs/transformers/en/generation_strategies (truy cập 2026-12-18).
- [W55] Hugging Face Transformers, "Text generation" (LLM tutorial). https://huggingface.co/docs/transformers/llm_tutorial (truy cập 2026-12-18).
- [W56] Hugging Face Transformers, "Generation" (`GenerationConfig`). https://huggingface.co/docs/transformers/main_classes/text_generation (truy cập 2026-12-18).
- [W57] Hugging Face Transformers, "Utilities for Generation" (`RepetitionPenaltyLogitsProcessor`). https://huggingface.co/docs/transformers/internal/generation_utils (truy cập 2026-12-18).
- [W58] Hugging Face, mã nguồn `transformers` v5.27.0, `generation/logits_process.py`. https://github.com/huggingface/transformers/blob/v5.27.0/src/transformers/generation/logits_process.py (truy cập 2026-12-18).
- [W59] A. Holtzman và cộng sự, "The Curious Case of Neural Text Degeneration", mục 3.1–3.3. https://ar5iv.labs.arxiv.org/html/1904.09751 (truy cập 2026-12-18).
- [W63] Hugging Face, mã nguồn `transformers` v5.27.1, `generation/utils.py`, `_get_logits_processor`. https://github.com/huggingface/transformers/blob/v5.27.1/src/transformers/generation/utils.py (truy cập 2026-12-18).
- [W64] scikit-learn, "Validation curves: plotting scores to evaluate models", mục 3.5, 3.5.1, 3.5.2 (trang hiển thị bản 1.10.0). https://scikit-learn.org/stable/modules/learning_curve.html (truy cập 2026-12-18).
- [W164] scikit-learn, `sklearn.linear_model.LogisticRegression` (trang bản 1.10.0: tham số `alpha`; `C` deprecated từ 1.10, `alpha` tương đương `C=1/alpha`). https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html (truy cập 2026-12-20).
- Xem lại Tuần 1–7 cho phần trình bày đầy đủ; đề cương chi tiết mục 7.2–7.3 và mục 9 cho quy định A2.

## 9. Kế hoạch lên lớp
Chuẩn bị của sinh viên: tự làm lại các ví dụ trong checklist mục 3.6; ghi lại 3 câu hỏi còn vướng để hỏi trong buổi ôn. Chuẩn bị của giảng viên: thống kê câu sai nhiều nhất của Quiz 1–3 (tuần 3, 5, 7); kiểm tra phòng máy cho A2 trước ngày thi (mục 3.6, bước 1).

Buổi lý thuyết (100 phút): ôn tập và chữa quiz (đề cương tuần 8).

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–5 | Nêu phạm vi A2 (CLO1–3, ba phần, điểm, thời gian) và mục tiêu buổi ôn | Đối chiếu với checklist của mình | CLO1–3 |
| 5–15 | Trình bày sơ đồ tổng hợp (mục 3.1) và bảng trọng tâm (mục 3.2) | Điền vào sơ đồ trống: mỗi tuần nối với CLO nào | CLO1–3 |
| 15–30 | Ba quy tắc xương sống; Ví dụ 1 (bảng theo `max_depth`) | Theo cặp: khoanh vùng underfit/overfit, chọn cấu hình, trả lời ý (c) | CLO1 |
| 30–45 | Ví dụ 3 (rò rỉ khi chuẩn hoá, sửa bằng `Pipeline`) | Tính tay z-score hai cách; tìm lỗi trong đoạn mã | CLO2 |
| 45–55 | Ví dụ 2 (kích thước tensor CNN và attention) | Tính kích thước từng lớp, so với kết quả mã | CLO1, CLO2 |
| 55–68 | Ví dụ 4 (lần vết kiểm tra ba tầng) | Dự đoán tầng bắt lỗi cho từng đầu ra trước khi xem kết quả | CLO3 |
| 68–80 | Ví dụ 5 (penalty, temperature với Greedy, top-p) | Tính logits sau penalty, tập nhân top-p | CLO3 |
| 80–92 | Chữa các câu sai nhiều nhất của Quiz 1–3 theo thống kê; điểm lại bảng lỗi thường gặp (mục 5) | Giải thích lại đáp án đúng bằng lời | CLO1–3 |
| 92–100 | Phổ biến quy định A2: phòng thi, môi trường ngoại tuyến, `mock_llm`, phát/nộp bài (mục 3.6); hỏi đáp | Ghi chú quy định; đặt câu hỏi | CLO1–3 |

Câu hỏi ôn tập ở mục 7 giao tự làm ở nhà trước buổi thi; giảng viên công bố đáp án gợi ý sau buổi lý thuyết (đáp án này không liên quan đến đề A2).

Buổi thực hành (100 phút): bài giữa kỳ A2, cá nhân, có giám sát, máy ngoại tuyến (đề cương tuần 8 và mục 7.3). Đề, notebook khung, `mock_llm`, rubric và đáp án thuộc hạng mục ASM-A2.

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–5 | Điểm danh, xếp chỗ, phát đề và thư mục bài làm; nhắc quy định | Kiểm tra đủ tệp, đổi tên notebook, ghi họ tên và MSSV | CLO1–3 |
| 5–25 | Giám sát; ghi nhận sự cố máy | Phần 1 (khoảng 20 phút, 3,0 điểm) | CLO1 |
| 25–65 | Giám sát; nhắc giờ ở phút 50 | Phần 2 (khoảng 40 phút, 4,0 điểm) | CLO2 |
| 65–95 | Giám sát; nhắc giờ ở phút 85 | Phần 3 (khoảng 30 phút, 3,0 điểm) | CLO3 |
| 95–100 | Thu bài, kiểm tra đủ tệp, ký biên bản | *Restart & Run All*, lưu, nộp bài | CLO1–3 |

Thời gian từng phần chỉ là gợi ý theo đề cương; sinh viên được tự phân bổ trong 90 phút làm bài.

Ghi chú tổng: 100 phút lý thuyết + 100 phút thực hành = 2 giờ + 2 giờ, khớp đề cương tuần 8 (2 LT + 2 TH). Tuần 8 không có lab và không có bài về nhà (đề cương mục 5); tuần 9 bắt đầu phần tinh chỉnh LLM (xem Tuần 9).
