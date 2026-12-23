---
tuan: 7
bai_giang: curriculum/01-lectures/tuan-07.md
lab: curriculum/02-labs/lab-07/README.md
clo: [CLO3]
so_slide: 28
tep_xuat: exports/slides/AI401_Tuan07_Generate-va-chien-luoc-giai-ma.pptx
---

# Đặc tả slide tuần 7 — Điều khiển sinh văn bản: generate() và chiến lược giải mã

Đọc `_QUY-UOC-CHUNG.md` trước. Buổi LT 100 phút + phần mở đầu TH (LAB-07, Quiz 3).

### S01 · K1 · GENERATE() VÀ CHIẾN LƯỢC GIẢI MÃ
- Thông điệp: mở đầu tuần 7.
- Chữ trên slide:
  - Tiêu đề: GENERATE() VÀ CHIẾN LƯỢC GIẢI MÃ
  - Phụ đề: Lập trình AI · Tuần 7 · Khoa Hàng không và Công nghệ ứng dụng
- Hình: không (dùng nền bìa của mẫu)
- Ghi chú người nói: Tuần 6 điều khiển "nói gì" bằng prompt và JSON; tuần này điều khiển "chọn token ra sao" bằng chiến lược giải mã. Đây là phần còn lại của CLO3: Greedy, Beam Search, Sampling, Temperature, Top-k, Top-p, `repetition_penalty`, `max_new_tokens`, EOS, hướng đệm.
- Nguồn: bài giảng, phần ghi chú đầu bài.

### S02 · K5 · MỤC TIÊU BÀI HỌC
- Thông điệp: sau buổi học làm được 5 việc, đều thuộc CLO3.
- Chữ trên slide:
  - Giải thích vòng lặp tự hồi quy của generate() (CLO3)
  - Tính phân phối sau Temperature, Top-k, Top-p (CLO3)
  - So sánh Greedy và Beam Search trên cây nhỏ (CLO3)
  - Tính tác động của repetition_penalty (CLO3)
  - Cấu hình generate() và chọn chiến lược theo tác vụ (CLO3)
- Hình: không
- Ghi chú người nói: Sáu mục tiêu của bài giảng gộp thành 5 dòng: hai mục cấu hình `generate()` và chọn cấu hình theo tác vụ gộp vào dòng cuối. Mục đầu ở mức Bloom 2, các mục còn lại Bloom 3 [S01, Chương 3, Module 3.1][W54][W55][W59].
- Nguồn: bài giảng mục 1.

### S03 · K4 · VÌ SAO MỖI LẦN HỎI MỘT KHÁC?
- Thông điệp: câu hỏi mở đầu.
- Chữ trên slide:
  - Tiêu đề: VÌ SAO MỖI LẦN HỎI MỘT KHÁC?
  - Mô tả: Cùng một prompt, chatbot trả lời mỗi lần một khác
- Hình: ảnh nền có sẵn của mẫu
- Ghi chú người nói: Cho sinh viên dự đoán nguyên nhân, ghi lại; quay lại sau slide S14 (Sampling rút ngẫu nhiên theo phân phối). Nêu luôn lý do tuần này không thực nghiệm qua Gemini API: với Gemini 4 và Gemini 3.6 trở lên, `temperature`, `top_p`, `top_k` không còn tác dụng [W47]; thay vào đó dùng bảng logits mẫu bằng NumPy và `generate()` của Transformers trên mô hình mã nguồn mở nhỏ.
- Nguồn: bài giảng mục 9, buổi LT phút 0–5; phần ghi chú đầu bài; [W47]

### S04 · K3 · LOGITS VÀ VÒNG LẶP TỰ HỒI QUY
- Thông điệp: ngăn phần 1.
- Chữ trên slide:
  - Tiêu đề: LOGITS VÀ VÒNG LẶP TỰ HỒI QUY
  - Phụ đề: Mô hình chọn token kế tiếp như thế nào
- Hình: không
- Ghi chú người nói: Chuyển sang cơ chế bên trong `generate()`.
- Nguồn: bài giảng mục 3.1.

### S05 · K5 · TỪ LOGITS ĐẾN XÁC SUẤT
- Thông điệp: softmax biến logits thành phân phối; xác suất chuỗi tính bằng tổng log.
- Chữ trên slide:
  - Logits: điểm thô cho mỗi token trong từ điển
  - Softmax đưa logits về xác suất, tổng bằng 1
  - Xác suất chuỗi: cộng log-xác suất từng bước
- Hình: CONG-THUC — hai công thức ở mục 3.1, chép nguyên văn: `P(x_t = v_l \mid x_{1:t-1}) = \frac{\exp(z_l)}{\sum_{l'=1}^{|V|} \exp(z_{l'})}` và `\log P(x_{1:T}) = \sum_{t=1}^{T} \log P(x_t \mid x_{1:t-1})`
- Ghi chú người nói: Giáo trình mô tả mô hình tính phân phối xác suất trên toàn bộ từ điển và chọn token kế tiếp theo vòng lặp tự hồi quy [S01, Chương 3, Module 3.1]. Giải thích ký hiệu theo đoạn "Trong đó" của bài giảng. Công thức thứ nhất là trường hợp $T = 1$ của công thức temperature [W59, mục 3.3]; dùng tổng log để tránh số quá nhỏ.
- Nguồn: [S01, Chương 3, Module 3.1], [W55], [W59]

### S06 · K5 · VÒNG LẶP CỦA GENERATE()
- Thông điệp: tính logits, xử lý logits, chọn token, nối vào chuỗi, dừng khi gặp EOS hoặc đủ max_new_tokens.
- Chữ trên slide:
  - Bộ xử lý logits sửa phân phối trước khi chọn
  - Greedy: argmax; Sampling: rút ngẫu nhiên
  - Dừng: gặp EOS hoặc đủ max_new_tokens
- Hình: SO-DO — khối mermaid ở mục 3.1: "Prompt đã tokenize" → "Mô hình: logits z trên toàn từ điển" → "Bộ xử lý logits: repetition_penalty, temperature, top-k, top-p" → "Chiến lược chọn" (nút quyết định) → nhánh "greedy: argmax" và "sampling: rút ngẫu nhiên" cùng tới "Token mới" → "EOS hoặc đủ max_new_tokens?" (nút quyết định); nhánh "chưa" → "Nối token vào chuỗi" → quay lại nút Mô hình; nhánh "rồi" → "Giải mã token ra văn bản", chép nhãn nguyên văn
- Ghi chú người nói: Tài liệu Hugging Face: LLM sinh token kế tiếp từ prompt và các token đã sinh, cho tới độ dài định trước hoặc tới khi gặp EOS [W55]. Temperature, Top-k, Top-p và `repetition_penalty` đều là bộ xử lý logits [W57][W58]. Beam Search giữ nhiều chuỗi song song nên không nằm gọn trong sơ đồ này; điều kiện dừng thì giống nhau.
- Nguồn: [S01, Chương 3, Module 3.1], [W55], [W57], [W58]

### S07 · K3 · GREEDY VÀ BEAM SEARCH
- Thông điệp: ngăn phần 2.
- Chữ trên slide:
  - Tiêu đề: GREEDY VÀ BEAM SEARCH
  - Phụ đề: Chọn từng bước hay nhìn trước cả chuỗi
- Hình: không
- Ghi chú người nói: Chuyển sang hai chiến lược không lấy mẫu.
- Nguồn: bài giảng mục 3.2.

### S08 · K5 · GREEDY NHANH, BEAM NHÌN TRƯỚC
- Thông điệp: Greedy chọn argmax từng bước; Beam giữ k chuỗi để tối ưu xác suất cả câu.
- Chữ trên slide:
  - Greedy: luôn chọn token xác suất cao nhất
  - Nhanh, nhất quán, dễ lặp ở chuỗi dài
  - Beam: giữ num_beams chuỗi ứng viên song song
  - num_beams=1 tương đương Greedy
- Hình: BANG — bảng cây xác suất bước 2 ở Ví dụ 2 (Bước 1 | P(x | ·) | P(y | ·) | P(z | ·); 3 hàng A, B, C), chép nguyên văn số liệu, tiêu đề cột viết dạng chữ thường thay cho LaTeX; thêm dòng chú thích dưới bảng "Bước 1: P(A) = 0,5; P(B) = 0,4; P(C) = 0,1 (số liệu giả lập)"
- Ghi chú người nói: Greedy là chiến lược mặc định của thư viện; nếu `GenerationConfig` không đặt khác, `generate()` chỉ sinh tối đa 20 token mới [W54][W55]. Giáo trình đánh giá Beam hiệu quả cho dịch máy và tóm tắt [S01, Chương 3, Module 3.1]. Holtzman và cộng sự chỉ ra giải mã tối đa likelihood cho văn bản nhạt hoặc lặp [W59]; Fan và cộng sự ghi nhận lấy mẫu hiệu quả hơn cho sinh truyện [W60, mục 5.4]. Cho sinh viên điền bảng 6 ứng viên của Ví dụ 2 trước slide sau.
- Nguồn: [S01, Chương 3, Module 3.1], [W54], [W55], [W56], [W59], [W60]

### S09 · K5 · GREEDY CHỌN AX, BEAM CHỌN BX
- Thông điệp: Ví dụ 2 — Beam tìm được chuỗi có xác suất tổng cao hơn dù token đầu kém hơn.
- Chữ trên slide:
  - Greedy: A rồi x, P = 0,5 × 0,4 = 0,20
  - Beam (2): giữ A và B, mở rộng 6 ứng viên
  - Bx: P = 0,4 × 0,9 = 0,36 > 0,20
  - Beam tốn chi phí hơn Greedy
- Hình: MA — kết quả chạy của Ví dụ 2, chép nguyên văn 3 dòng (từ `num_beams=1: Ax  log p = -1.6094  p = 0.20` đến `num_beams=2: Ax  log p = -1.6094  p = 0.20`)
- Ghi chú người nói: Số liệu giả lập. Điểm của mỗi beam là tổng log-xác suất: Ax = −1,6094, Bx = −1,0217 [W54]. Với `num_beams=1`, hàm `beam_search` của bài giảng chính là Greedy [W54]. Ý "Beam tốn chi phí gấp khoảng num_beams lần" là suy luận của giảng viên, không lấy từ nguồn đo đạc. Chuỗi xác suất cao nhất chưa chắc là chuỗi hay nhất theo đánh giá của con người [W59].
- Nguồn: bài giảng Ví dụ 2; [W54], [W59]

### S10 · K3 · SAMPLING VÀ CÁC BỘ LỌC
- Thông điệp: ngăn phần 3.
- Chữ trên slide:
  - Tiêu đề: SAMPLING VÀ CÁC BỘ LỌC
  - Phụ đề: Temperature, Top-k, Top-p
- Hình: không
- Ghi chú người nói: Sampling chọn token theo phân phối đã điều chỉnh, tạo đa dạng cho hội thoại và sáng tác [S01, Chương 3, Module 3.1]; bật bằng `do_sample=True`, `num_beams=1` [W54].
- Nguồn: bài giảng mục 3.3.

### S11 · K5 · TEMPERATURE
- Thông điệp: T < 1 làm phân phối nhọn, T > 1 làm phẳng; chỉ có tác dụng khi do_sample=True.
- Chữ trên slide:
  - T < 1: dồn xác suất về token mạnh
  - T > 1: phẳng hơn, đa dạng, dễ sai lệch
  - Mặc định 1,0; chỉ tác dụng khi do_sample=True
- Hình: CONG-THUC — công thức temperature ở mục 3.3, chép nguyên văn: `P_T(x_t = v_l \mid x_{1:t-1}) = \frac{\exp(z_l / T)}{\sum_{l'} \exp(z_{l'} / T)}`
- Ghi chú người nói: Công thức trong bài báo gốc [W59, mục 3.3]; hạ temperature cải thiện chất lượng nhưng giảm đa dạng. Giáo trình: T lớn cho câu trả lời đa dạng, sáng tạo hơn nhưng dễ sinh thông tin sai lệch hơn [S01, Chương 3, Câu hỏi ôn tập, câu 2]. Trong mã Transformers, temperature là phép chia logits [W58]; mặc định 1,0 nếu `generation_config.json` không đặt [W56]. Hugging Face gợi ý > 0,8 cho tác vụ sáng tạo, < 0,4 cho tác vụ cần "suy nghĩ" [W55].
- Nguồn: [S01, Chương 3, Module 3.1], [W55], [W56], [W58], [W59]

### S12 · K5 · TOP-K VÀ TOP-P
- Thông điệp: Top-k giữ k token đầu; Top-p giữ tập nhỏ nhất có tổng xác suất ≥ p.
- Chữ trên slide:
  - Top-k: giữ k token đứng đầu, chuẩn hoá lại
  - Top-p: tập nhỏ nhất có tổng xác suất ≥ p
  - Mặc định top_k = 50, top_p = 1,0
  - Bài báo gốc dùng p = 0,95
- Hình: CONG-THUC — điều kiện tập nhân ở mục 3.3, chép nguyên văn: `\sum_{x \in V^{(p)}} P(x \mid x_{1:t-1}) \ge p`
- Ghi chú người nói: Định nghĩa của giáo trình [S01, Chương 3, Module 3.1] và của bài báo gốc [W59, mục 3.1]; phân phối được chuẩn hoá lại trên tập nhân (công thức thứ hai ở mục 3.3, nói miệng). Fan và cộng sự dùng top-k với $k = 10$ [W60, mục 5.4]. Bài báo báo cáo cấu hình $p = 0{,}95$ [W59, Bảng 1] và nêu $p$ thường trong $[0{,}9; 1)$ [W59, Hình 9]. Mặc định theo [W56].
- Nguồn: [S01, Chương 3, Module 3.1], [W56], [W59], [W60]

### S13 · K5 · THỨ TỰ ÁP DỤNG TRONG GENERATE()
- Thông điệp: penalty trước; chỉ khi do_sample=True mới thêm temperature, top-k, top-p.
- Chữ trên slide:
  - repetition_penalty luôn áp trước
  - Chỉ khi do_sample=True: temperature, top-k, top-p
  - Top-p tính trên phân phối đã chuẩn hoá sau top-k
  - top_k=0: bỏ hẳn bước top-k
- Hình: SO-DO — chuỗi 5 bước theo câu cuối của đoạn "Thứ tự áp dụng trong generate()" ở mục 3.3, chép nhãn nguyên văn: "chia temperature" → "lọc top-k (gán $-\infty$)" → "softmax trên phần còn lại, lọc top-p" → "softmax lần cuối" → "rút mẫu"
- Ghi chú người nói: Trong mã nguồn Transformers v5.27.1, hàm `_get_logits_processor` thêm `RepetitionPenaltyLogitsProcessor` trước, sau đó chỉ khi `do_sample=True` mới thêm Temperature → Top-k → Top-p [W63]. Top-k gán $-\infty$ cho token có logit nhỏ hơn logit thứ $k$ [W63]; Top-p lấy softmax trên logits đầu vào của nó rồi mới cộng dồn [W58]. Hệ quả: Greedy không chịu tác động của temperature, top-k, top-p.
- Nguồn: [W55], [W58], [W63]

### S14 · K5 · MỘT BƯỚC GIẢI MÃ TRÊN LOGITS MẪU
- Thông điệp: Ví dụ 1 — cùng 5 logits, mỗi cấu hình cho một phân phối khác.
- Chữ trên slide:
  - biển 3,0; hải sản 2,0; yến sào 1,5; núi 0,5; mưa −1,0
  - Greedy luôn chọn "biển"
  - T = 0,5: "biển" tăng từ 0,5912 lên 0,8388
  - Top-p 0,75 giữ 2 token
- Hình: MA — kết quả chạy của Ví dụ 1, chép nguyên văn 9 dòng (từ `greedy (argmax)     -> biển` đến `top_k=2, top_p=0.7  -> [1. 0. 0. 0. 0.]`), bỏ dòng tần suất lấy mẫu
- Ghi chú người nói: Logits là số giảng viên đặt (giả lập), prompt "Du khách đến Nha Trang thường nhắc tới …". Cho sinh viên tính tay $P$ với $T = 1$ theo cặp, so với dòng `T=1.0` [S01, Chương 3, Module 3.1][W59]. Temperature không đổi thứ hạng nên argmax vẫn là "biển". Lấy mẫu 1000 lần với top-p 0,75 cho tần suất 721 và 279, xấp xỉ 0,7311 và 0,2689.
- Nguồn: bài giảng Ví dụ 1; [S01, Chương 3, Module 3.1], [W59]

### S15 · K5 · GỘP TOP-K VỚI TOP-P
- Thông điệp: Ví dụ 1 bước 8 — top-k 3 rồi top-p 0,85 giữ 2 token, không phải 3.
- Chữ trên slide:
  - Top-k = 3 loại "núi", "mưa"
  - Chuẩn hoá lại: 0,6285; 0,2312; 0,1402
  - Cộng dồn 0,8598 ≥ 0,85: chỉ giữ 2 token
  - Tính trên phân phối đầy đủ sẽ sai
- Hình: MA — thân hàm `phan_phoi_giai_ma` ở Ví dụ 1, chép nguyên văn 11 dòng (từ `    z = np.asarray(logits, dtype=float) / temperature` đến `    return softmax(z)`), bỏ dòng `def` và docstring
- Ghi chú người nói: Top-p tính trên phân phối đã chuẩn hoá lại sau top-k [W58][W63]. Nếu cộng dồn nhầm trên phân phối đầy đủ ($0{,}5912 \to 0{,}8087 \to 0{,}9406$) sẽ giữ 3 token, khác với `generate()`. Hàm sắp tăng dần như `TopPLogitsWarper`, loại token có tổng tích luỹ $\le 1 - p$, luôn giữ ít nhất 1 token. Hàm này cũng là dạng bài của Phần 3 giữa kỳ A2.
- Nguồn: bài giảng Ví dụ 1 bước 8; [W58], [W63]

### S16 · K5 · TOP-P CO GIÃN THEO NGỮ CẢNH
- Thông điệp: Ví dụ 3 — top-k thừa khi phân phối nhọn, thiếu khi phân phối phẳng.
- Chữ trên slide:
  - Nhọn: top-p 0,9 giữ 1 token, top-k giữ 3
  - Phẳng: top-p 0,9 giữ cả 5, top-k cắt còn 3
  - Top-p co giãn theo ngữ cảnh
- Hình: BIEU-DO — biểu đồ cột nhóm, 5 vị trí token theo thứ tự logits, hai chuỗi: "Nhọn" = 0,9694; 0,0178; 0,0065; 0,0040; 0,0024 và "Phẳng" = 0,2419; 0,2188; 0,1980; 0,1792; 0,1621 (phân phối $T = 1$ ở Ví dụ 3 bước 1–2); ghi "số liệu giả lập" dưới biểu đồ
- Ghi chú người nói: Phân phối nhọn sau "Thủ đô của Việt Nam là …", phân phối phẳng sau "Cuối tuần này tôi muốn …". Với phân phối phẳng, top-k 3 cắt bỏ 2 lựa chọn vẫn hợp lý (17,92% và 16,21%). Đây là lập luận Holtzman và cộng sự dùng để đề xuất Nucleus Sampling [W59, mục 3.2]. Giảng bước 1, giao bước 2 tự đọc và làm lại ở Lab Phần A.
- Nguồn: bài giảng Ví dụ 3; [W59]

### S17 · K3 · CHỐNG LẶP VÀ ĐIỀU KIỆN DỪNG
- Thông điệp: ngăn phần 4.
- Chữ trên slide:
  - Tiêu đề: CHỐNG LẶP VÀ ĐIỀU KIỆN DỪNG
  - Phụ đề: repetition_penalty, max_new_tokens, EOS, hướng đệm
- Hình: không
- Ghi chú người nói: Giáo trình yêu cầu khắc phục lặp văn bản bằng `repetition_penalty`, kiểm soát độ dài bằng `max_new_tokens` và EOS, xử lý đúng hướng đệm khi suy luận theo lô [S01, Chương 3, Module 3.1].
- Nguồn: bài giảng mục 3.4–3.5.

### S18 · K5 · REPETITION_PENALTY
- Thông điệp: token đã xuất hiện bị giảm logit: chia nếu dương, nhân nếu âm.
- Chữ trên slide:
  - 1,0: không phạt; > 1,0: phạt token đã xuất hiện
  - Mỗi token bị phạt tối đa một lần
  - Mô hình decoder-only: xét cả token của prompt
- Hình: CONG-THUC — công thức phân nhánh ở mục 3.4, chép nguyên văn: `z'_l = \begin{cases} z_l / \theta & \text{nếu token } l \text{ đã xuất hiện và } z_l > 0 \\ z_l \cdot \theta & \text{nếu token } l \text{ đã xuất hiện và } z_l < 0 \\ z_l & \text{nếu token } l \text{ chưa xuất hiện} \end{cases}`
- Ghi chú người nói: Kỹ thuật bắt nguồn từ penalized sampling của CTRL; tác giả thấy $\theta \approx 1{,}2$ cân bằng tốt [W61, mục 4.1]. Công thức gốc chia logit cho $\theta$ ở mọi trường hợp, làm logit âm tăng lên, nên Transformers nhân với $\theta$ khi logit âm [W58]. Giá trị từ 0 đến 1,0 là thưởng cho việc lặp [W56][W57]. `no_repeat_ngram_size` chặn cứng n-gram, dễ làm hỏng văn bản cần lặp tên riêng [W56].
- Nguồn: [S01, Chương 3, Module 3.1], [W56], [W57], [W58], [W61]

### S19 · K5 · PHẠT 1,2 TRÊN LOGITS MẪU
- Thông điệp: Ví dụ 4 — "biển" giảm mạnh, "mưa" vẫn tăng nhẹ vì mẫu số giảm.
- Chữ trên slide:
  - "biển" 3,0 chia 1,2 = 2,5
  - "mưa" −1,0 nhân 1,2 = −1,2
  - "biển": 0,5912 xuống 0,4685
  - "mưa" bất lợi tương đối so với "núi"
- Hình: BIEU-DO — biểu đồ cột nhóm cho 5 token biển, hải sản, yến sào, núi, mưa; hai chuỗi: "Không phạt" = 0,5912; 0,2175; 0,1319; 0,0485; 0,0108 và "Phạt 1,2" = 0,4685; 0,2842; 0,1724; 0,0634; 0,0116 (Ví dụ 4 bước 2–3); ghi "số liệu giả lập" dưới biểu đồ
- Ghi chú người nói: Giả sử "biển" và "mưa" đã xuất hiện trong prompt hoặc phần đã sinh. Hỏi lớp: vì sao xác suất "mưa" tăng từ 0,0108 lên 0,0116 dù bị phạt? Vì "biển" mất nhiều xác suất nên mẫu số giảm; tỉ số P(mưa)/P(núi) giảm từ 0,2231 xuống 0,1827 [W58]. Vì Transformers xét cả prompt [W57], prompt nhắc nhiều "biển Nha Trang" sẽ khiến mô hình né chữ "biển"; tác vụ cần lặp thuật ngữ nên giữ penalty nhỏ.
- Nguồn: bài giảng Ví dụ 4; [W57], [W58], [W61]

### S20 · K5 · MAX_NEW_TOKENS, EOS VÀ ĐỆM TRÁI
- Thông điệp: luôn đặt max_new_tokens; mô hình decoder-only chạy theo lô phải đệm trái.
- Chữ trên slide:
  - max_new_tokens: không tính token của prompt
  - Không đặt: tối đa 20 token mặc định
  - EOS có thể là danh sách nhiều token
  - Decoder-only theo lô: padding_side="left"
- Hình: BANG — bảng minh hoạ hướng đệm ở mục 3.5 (Cách đệm | Hàng 1: "1, 2, 3" | Hàng 2: "A, B, C, D, E" | Hệ quả; 2 hàng Phải, Trái), chép nguyên văn, ghi "chỉ số token giả lập" dưới bảng
- Ghi chú người nói: `max_length` tính cả prompt, chỉ còn để tương thích ngược [W56]; tài liệu khuyên luôn đặt `max_new_tokens` [W55]. Qwen2.5-0.5B-Instruct đặt `eos_token_id: [151645, 151643]` [W62]. LLM không được huấn luyện để sinh tiếp từ token đệm; ví dụ của tài liệu với Mistral-7B: đệm phải cho `'1, 2, 33333333333'`, đệm trái cho `'1, 2, 3, 4, 5, 6,'` [W55]. Tokenizer chưa có token đệm thì gán `tokenizer.pad_token = tokenizer.eos_token` [W55].
- Nguồn: [S01, Chương 3, Module 3.1], [W55], [W56], [W62]

### S21 · K5 · MẶC ĐỊNH CỦA MÔ HÌNH ĐƯỢC ƯU TIÊN
- Thông điệp: generation_config.json của mô hình ghi đè mặc định thư viện; in ra và đặt tường minh trước khi thực nghiệm.
- Chữ trên slide:
  - Qwen2.5-0.5B-Instruct bật sẵn do_sample
  - Sẵn top_k 20, top_p 0,8, penalty 1,1
  - In model.generation_config trước khi chạy
  - Sampling: đặt top_k=0 để tắt top-k 20
- Hình: MA — đoạn mã mục 3.7, chép nguyên văn 11 dòng (từ `cau_hinh = {` đến dòng `    print(f"--- {ten} (repetition_penalty={PHAT}) ---\n{tok.decode(moi, skip_special_tokens=True)}")`)
- Ghi chú người nói: Tham số truyền thẳng vào `generate()` ghi đè `generation_config.json`; tham số không đặt ở đâu mới nhận mặc định thư viện [W56][W62]. Với Qwen2.5-0.5B-Instruct, bỏ `repetition_penalty` không có nghĩa là "không phạt". Mô hình chat cần chat template (`apply_chat_template`) [W55]. Đây là mã minh hoạ, chưa chạy trong phiên biên soạn (máy biên soạn không có PyTorch); mô hình nhỏ và môi trường chạy chốt cho lớp chưa có nguồn. Cố định seed bằng `set_seed(0)` để so sánh lặp lại được [W58].
- Nguồn: [S01, Chương 3, Bài thực hành Chương 3], [W54], [W55], [W56], [W58], [W62], [W63]

### S22 · K5 · CHỌN CHIẾN LƯỢC THEO TÁC VỤ
- Thông điệp: gợi ý khởi đầu, phải kiểm chứng trên mô hình và tác vụ của mình.
- Chữ trên slide:
  - Trích xuất, JSON: Greedy
  - Dịch, tóm tắt: Beam Search
  - Sáng tác: Sampling, T khoảng 0,8, top_p khoảng 0,9
- Hình: BANG — bảng 4 hàng ở mục 3.6 (Tác vụ | Gợi ý khởi đầu | Căn cứ), chép nguyên văn, bỏ mã trích dẫn trong cột "Căn cứ" và ghi nguồn dưới bảng
- Ghi chú người nói: Bảng tổng hợp từ các nguồn đã dẫn; "gợi ý" là điểm khởi đầu để thử nghiệm, không phải giá trị tối ưu. Cho sinh viên thảo luận câu hỏi ôn tập 8 (trích xuất JSON, tóm tắt biên bản, khẩu hiệu du lịch Nha Trang).
- Nguồn: [S01, Chương 3, Module 3.1], [W54], [W55], [W56], [W57], [W59], [W61]

### S23 · K5 · NHỮNG HIỂU LẦM THƯỜNG GẶP
- Thông điệp: bốn hiểu lầm về giải mã và độ dài.
- Chữ trên slide:
  - Luôn đặt max_new_tokens
  - Decoder-only theo lô: đệm trái
  - Beam không phải lúc nào cũng tốt nhất
- Hình: BANG — 4 hàng của bảng mục 5 (Hiểu lầm | Thực tế), chép nguyên văn, bỏ cột "Cách nhận biết": "`generate()` tự sinh đến hết câu"; "Đệm phải hay trái đều như nhau"; "`num_beams=1` là Beam Search với 1 beam, khác Greedy"; "Beam Search luôn cho văn bản tốt nhất"
- Ghi chú người nói: Các hàng còn lại nói miệng, nhấn hai hàng đầu bảng: đặt `temperature=0.8` không đủ nếu thiếu `do_sample=True`, và mặc định của mô hình được dùng trước mặc định thư viện [W54][W55][W56][W62]. Cho sinh viên làm nhanh câu hỏi ôn tập 6.
- Nguồn: [S01, Chương 3, Module 3.1], [W54], [W55], [W59], [W60]

### S24 · K5 · TÓM TẮT
- Thông điệp: 5 ý cần nhớ.
- Chữ trên slide:
  - generate(): logits, chọn token, nối, dừng
  - Greedy nhất quán; Beam tối ưu cả chuỗi
  - T chia logits; top-k cố định; top-p co giãn
  - Thứ tự: penalty, T, top-k, top-p
  - In generation_config, đặt tham số tường minh
- Hình: không
- Ghi chú người nói: Theo mục 6 bài giảng. Nhắc: với Gemini 4 và 3.6+, các tham số lấy mẫu không còn áp dụng, thực nghiệm làm trên mô hình mã nguồn mở hoặc logits mẫu [W47].
- Nguồn: [S01, Chương 3, Module 3.1], [W47], [W54], [W56], [W58], [W59], [W62], [W63]

### S25 · K5 · KIỂM TRA NHANH
- Thông điệp: 3 câu hỏi không chấm điểm.
- Chữ trên slide:
  - 1. Hai điều kiện dừng của generate()?
  - 2. Logits [2; 1; 0; −1]: top-p 0,8 giữ mấy token?
  - 3. Đặt temperature mà không có do_sample=True?
- Hình: không
- Ghi chú người nói: Câu 1, câu 3c của mục 7 và ý (a) câu 6. Nhắc phạm vi giữa kỳ tuần 8: CLO1–3, Phần 3 dùng bảng logits mẫu.
- Nguồn: bài giảng mục 7, mục 9.

### S26 · K3 · THỰC HÀNH
- Thông điệp: chuyển sang buổi TH.
- Chữ trên slide:
  - Tiêu đề: THỰC HÀNH
  - Phụ đề: LAB-07 Chiến lược giải mã và Quiz 3
- Hình: không
- Ghi chú người nói: Buổi TH 100 phút. Phần A chạy ngoại tuyến bằng NumPy; Phần B cần PyTorch và mạng để tải mô hình. Quiz 3 ở phút 85–95, 10 phút, 5 câu trắc nghiệm cải biên từ S01 Chương 3.
- Nguồn: bài giảng mục 9; lab-07/README.md.

### S27 · K5 · LAB-07: PHẦN A, PHẦN B, BÁO CÁO
- Thông điệp: cài các bước giải mã bằng NumPy, chạy generate() thật, viết báo cáo.
- Chữ trên slide:
  - Phần A: 11 hàm trong lab07.py, 33 test bắt buộc
  - NV1 lọc, NV2 phạt và lấy mẫu, NV3 Greedy, Beam
  - Phần B: generate() 3 cấu hình × 2 mức penalty
  - Nộp lab07.py và bao-cao.md (5 câu)
  - Tự chấm: LAB_TARGET=starter, mục tiêu 33/33
- Hình: không
- Ghi chú người nói: Nhiệm vụ 4 (đệm lô, lấy mẫu tự hồi quy) tuỳ chọn, 7 test, không tính điểm. Không có môi trường PyTorch thì giảng viên phát đầu ra đã lưu để phân tích. Chấm: test 6,0; chất lượng mã 2,0; báo cáo và Phần B 2,0. Cách nộp và hạn nộp chưa có nguồn, giảng viên công bố riêng. Không đưa lời giải lên slide.
- Nguồn: lab-07/README.md mục 3, 5, 6.

### S28 · K6 · CẢM ƠN
- Thông điệp: kết thúc.
- Chữ trên slide: dùng nguyên slide cảm ơn của mẫu.
- Hình: không
- Ghi chú người nói: Nhắc tuần 8: ôn tập CLO1–CLO3 và bài giữa kỳ A2 tại phòng máy.
- Nguồn: không.
