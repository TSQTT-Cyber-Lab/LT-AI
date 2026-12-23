---
tuan: 9
bai_giang: curriculum/01-lectures/tuan-09.md
lab: curriculum/02-labs/lab-09/README.md
clo: [CLO4]
so_slide: 28
tep_xuat: exports/slides/AI401_Tuan09_Tinh-chinh-LLM-LoRA-QLoRA-DPO.pptx
---

# Đặc tả slide tuần 9 — Tinh chỉnh LLM: LoRA/QLoRA, DPO (demo) và dữ liệu chỉ dẫn

Đọc `_QUY-UOC-CHUNG.md` trước. Buổi LT 100 phút + phần mở đầu TH. Theo kế hoạch lên lớp (mục 9), buổi LT dạy mục 3.1–3.7 và Ví dụ 1–4, 6; Ví dụ 5 (kiểm tra JSONL) chuyển sang buổi TH nên chỉ nhắc ở phần thực hành. Mã `peft`/`trl` ở mục 3.6 là mã minh hoạ chưa chạy, không đưa lên slide.

### S01 · K1 · TINH CHỈNH LLM: LORA, QLORA, DPO
- Thông điệp: mở đầu tuần 9, lần đầu học phần đổi trọng số mô hình.
- Chữ trên slide:
  - Tiêu đề: TINH CHỈNH LLM: LORA, QLORA, DPO
  - Phụ đề: Lập trình AI · Tuần 9 · Khoa Hàng không và Công nghệ ứng dụng
- Hình: không (dùng nền bìa của mẫu)
- Ghi chú người nói: Tuần 5 đã giới thiệu hai giai đoạn pre-training và fine-tuning/alignment [S01, Chương 2, Module 2.2]; tuần 6–7 điều khiển đầu ra mà không đổi trọng số. Tuần này lần đầu đổi trọng số mô hình. Theo đề cương mục 5.1, fine-tuning chỉ ở mức demo: giảng viên chạy notebook có sẵn, sinh viên đọc và điền phiếu phân tích; CLO4 được đánh giá bằng tình huống, không bằng kết quả huấn luyện. Tuần 10 tiếp tục với LLM cục bộ.
- Nguồn: bài giảng, phần ghi chú đầu bài; [S01, Chương 2, Module 2.2].

### S02 · K5 · MỤC TIÊU BÀI HỌC
- Thông điệp: sau buổi học làm được 5 việc, cùng phục vụ CLO4.
- Chữ trên slide:
  - Giải thích khi nào cần DSLM và thang can thiệp (CLO4)
  - Giải thích LoRA và vai trò r, lora_alpha, target_modules (CLO4)
  - Tính số tham số LoRA, bộ nhớ 16-bit và 4-bit (CLO4)
  - Đọc cấu hình SFTTrainer, DPOTrainer; tính loss DPO (CLO4)
  - Thiết kế dữ liệu chỉ dẫn; phân tích prompt, LoRA, fine-tune (CLO4)
- Hình: không
- Ghi chú người nói: Rút gọn 7 mục tiêu của mục 1 thành 5 dòng. Hai mục đầu ở mức Bloom 2, ba mục tính toán và đọc mã ở mức Bloom 3, mục phân tích đánh đổi ở mức Bloom 4. Nhấn rằng tuần này tính trên giấy và đọc notebook chạy sẵn, không yêu cầu GPU.
- Nguồn: bài giảng mục 1.

### S03 · K4 · KHI NÀO PROMPT KHÔNG CÒN ĐỦ?
- Thông điệp: câu hỏi mở đầu, nối từ "không đổi trọng số" sang "đổi trọng số".
- Chữ trên slide:
  - Tiêu đề: KHI NÀO PROMPT KHÔNG CÒN ĐỦ?
  - Mô tả: Tuần 6, 7 chỉ điều khiển đầu ra, chưa đổi trọng số
- Hình: ảnh nền có sẵn của mẫu
- Ghi chú người nói: Nối Tuần 5–7 và trả kết quả chung bài A2. Mỗi sinh viên nêu nhanh một tình huống mà prompt không đủ; giảng viên ghi lên bảng để dùng lại ở slide S05 khi xếp các tình huống vào thang can thiệp.
- Nguồn: bài giảng mục 9, buổi LT phút 0–8.

### S04 · K3 · DSLM VÀ THANG CAN THIỆP
- Thông điệp: ngăn phần 1.
- Chữ trên slide:
  - Tiêu đề: DSLM VÀ THANG CAN THIỆP
  - Phụ đề: Hiệu năng, chi phí, độ phức tạp
- Hình: không
- Ghi chú người nói: Chuyển sang câu hỏi vì sao doanh nghiệp cần mô hình chuyên ngành và chọn mức can thiệp nào.
- Nguồn: bài giảng mục 3.1.

### S05 · K5 · MÔ HÌNH CHUYÊN NGÀNH (DSLM)
- Thông điệp: DSLM xuất phát từ nhu cầu thuật ngữ, quy trình đặc thù, chi phí suy luận và bảo mật; mỗi nấc can thiệp cao hơn thì phức tạp và tốn kém hơn.
- Chữ trên slide:
  - DSLM: hiểu sâu thuật ngữ, quy trình đặc thù
  - Tối ưu chi phí suy luận, bảo mật dữ liệu nội bộ
  - Mỗi nấc trên phức tạp và tốn kém hơn nấc dưới
- Hình: BANG — bảng "thang can thiệp" ở mục 3.1, đủ 4 hàng, giữ 3 cột Nấc | Đổi gì | Tuần, chép nguyên văn; cột "Đặc điểm có nguồn" chuyển vào ghi chú; ghi nguồn dưới bảng
- Ghi chú người nói: Đọc định nghĩa DSLM của giáo trình [S01, Chương 3, Module 3.2]. Đặc điểm từng nấc: RAG trả lời có trích dẫn từ tài liệu nội bộ [S01, Chương 4, Module 4.1]; LoRA/QLoRA giảm hàng trăm lần số tham số cần cập nhật [S01, Chương 3, Module 3.2] và không thêm độ trễ suy luận khi gộp trọng số [W65]; fine-tune toàn phần thì mỗi tác vụ phải lưu một bộ tham số bằng mô hình gốc [W65, mục 2], với GPT-3 175B cần khoảng 1,2 TB VRAM khi huấn luyện [W65, mục 4.2]. Cách hiểu "thang can thiệp" là của giảng viên, dựa trên mục tiêu cân bằng Hiệu năng – Chi phí – Độ phức tạp của giáo trình. Xếp các tình huống sinh viên nêu ở S03 vào bảng.
- Nguồn: [S01, Chương 3, Module 3.2], [S01, Chương 4, Module 4.1], [W65]

### S06 · K5 · FINE-TUNE DẠY CÁCH TRẢ LỜI
- Thông điệp: fine-tune dạy cách trả lời nhiều hơn dạy tri thức mới.
- Chữ trên slide:
  - LIMA: LLaMa 65B, chỉ 1.000 cặp prompt-response chọn lọc
  - Tri thức chủ yếu được học ở pre-training
  - Fine-tune hợp: thuật ngữ, định dạng, giọng văn ổn định
  - Tri thức đổi thường xuyên: cân nhắc RAG (Tuần 11)
- Hình: không
- Ghi chú người nói: Nhóm tác giả LIMA kết luận hầu hết tri thức của LLM được học ở giai đoạn pre-training, chỉ cần ít dữ liệu chỉ dẫn để mô hình sinh đầu ra chất lượng cao [W74]. Hai dòng cuối là suy luận của giảng viên, nói rõ khi giảng. Bảo mật và chi phí chạy lâu dài là lý do chính để doanh nghiệp tự vận hành DSLM [S01, Chương 3, Module 3.2]; phân tích đầy đủ làm ở Tuần 10. Thảo luận cặp: tình huống nào cần fine-tune, tình huống nào cần RAG.
- Nguồn: [W74], [S01, Chương 3, Module 3.2]

### S07 · K3 · LORA: CẬP NHẬT HẠNG THẤP
- Thông điệp: ngăn phần 2.
- Chữ trên slide:
  - Tiêu đề: LORA: CẬP NHẬT HẠNG THẤP
  - Phụ đề: Đóng băng mô hình gốc, học hai ma trận nhỏ
- Hình: không
- Ghi chú người nói: Chuyển sang cơ chế LoRA, ba tham số cấu hình và cách đếm tham số.
- Nguồn: bài giảng mục 3.2–3.3.

### S08 · K5 · CÔNG THỨC LORA
- Thông điệp: LoRA giữ W0 đóng băng, chỉ học B và A, nhánh LoRA được nhân hệ số α/r.
- Chữ trên slide:
  - W0 đóng băng, không nhận gradient
  - Chỉ học hai ma trận nhỏ B và A, hạng r
  - A khởi tạo Gaussian, B khởi tạo bằng 0
  - Lúc đầu BA = 0: giống mô hình gốc
- Hình: CONG-THUC — hai công thức ở mục 3.2, chép nguyên văn, xếp trên dưới: `h = W_0 x + \Delta W x = W_0 x + B A x` và `h = W_0 x + \frac{\alpha}{r} B A x`
- Ghi chú người nói: Giáo trình mô tả LoRA là đóng băng toàn bộ trọng số gốc và chỉ huấn luyện các cặp ma trận phân rã hạng thấp, giảm hàng trăm lần số tham số cần cập nhật [S01, Chương 3, Module 3.2]. Công thức theo bài báo gốc cho một lớp tuyến tính [W65, mục 4.1, Eq. 3]. Tác giả nhận xét chỉnh α gần như tương đương chỉnh learning rate, nên họ đặt α bằng giá trị r thử đầu tiên [W65, mục 4.1]. PEFT dùng hệ số lora_alpha/r làm mặc định; bật use_rslora=True thì hệ số đổi thành lora_alpha/math.sqrt(r) [W68].
- Nguồn: [S01, Chương 3, Module 3.2], [W65, mục 4.1], [W68]

### S09 · K5 · GỘP TRỌNG SỐ: KHÔNG THÊM ĐỘ TRỄ
- Thông điệp: sau huấn luyện gộp nhánh LoRA vào W0, suy luận như mô hình gốc.
- Chữ trên slide:
  - Sau huấn luyện gộp thành một ma trận duy nhất
  - Suy luận như mô hình gốc, không thêm độ trễ
  - PEFT: merge_and_unload() trả mô hình mới, phải gán biến
  - Giới hạn: khó gộp nhiều tác vụ trong một lượt forward
- Hình: SO-DO — khối mermaid ở mục 3.2, nhãn chép nguyên văn: "Đầu vào x (k chiều)" → "W0: d x k, đóng băng"; "Đầu vào x (k chiều)" → "A: r x k, huấn luyện" → "B: d x r, huấn luyện, khởi tạo 0" → "Nhân alpha / r"; "W0: d x k, đóng băng" và "Nhân alpha / r" → nút tròn "+" → "Đầu ra h (d chiều)"; mũi tên đứt từ "+" có nhãn "sau huấn luyện: gộp W = W0 + (alpha/r)BA" tới "Một ma trận duy nhất, suy luận như mô hình gốc"
- Ghi chú người nói: Sau huấn luyện có thể tính và lưu W = W0 + BA rồi suy luận như bình thường [W65, mục 4.1], khác với adapter kiểu chèn lớp [W65]. Hàm merge_and_unload() không sửa tại chỗ [W68]. Số đo trên GPT-3 175B: giảm số tham số huấn luyện 10.000 lần và bộ nhớ GPU 3 lần [W65, tóm tắt]; VRAM khi huấn luyện từ 1,2 TB xuống 350 GB, checkpoint từ 350 GB xuống 35 MB với r = 4 trên query và value [W65, mục 4.2]. Giới hạn đa tác vụ cũng ở [W65, mục 4.2].
- Nguồn: [W65], [W68]

### S10 · K5 · VÍ DỤ 1: LORA TRÊN MA TRẬN 3×3
- Thông điệp: tính tách nhánh hay gộp trọng số đều cho cùng h; lợi ích chỉ rõ khi d, k ≫ r.
- Chữ trên slide:
  - Tách nhánh hay gộp: cùng h = [4; 5; −3]
  - Mỗi lớp cần r(d + k) thay vì d·k tham số
  - Lớp 4096 × 4096, r = 8: ít hơn 256 lần
  - v_proj 896 × 128: chỉ ít hơn 14 lần
- Hình: MA — 11 dòng của mã kiểm tra Ví dụ 1, chép nguyên văn:
  ```python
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
  ```
- Ghi chú người nói: Sinh viên tính tay bước 1–4: W0x = [7; 5; 3], Ax = −1,5, nhánh LoRA (α/r)B(Ax) = [−3; 0; −6], cộng lại được [4; 5; −3]. B ở đây là B sau một số bước huấn luyện; nếu B vẫn bằng 0 như lúc khởi tạo thì h = W0x [W65, mục 4.1]. Ở kích thước 3×3, LoRA có 6 tham số so với 9 nên không tiết kiệm nhiều; lớp càng "gầy" như v_proj thì tiết kiệm càng ít. Tổng cho L khối và tập lớp đích là N = L·Σ r(d_m + k_m) [W65, mục 5.1].
- Nguồn: bài giảng Ví dụ 1; [W65, mục 4.1], [W65, mục 5.1]

### S11 · K5 · BA THAM SỐ CẤU HÌNH LORA
- Thông điệp: đổi r mà giữ nguyên lora_alpha là đổi luôn hệ số co giãn.
- Chữ trên slide:
  - r: hạng, mặc định 8; lớn hơn chỉ có thể tốt hơn
  - lora_alpha: hệ số thực là lora_alpha/r
  - target_modules: q,v → 4 lớp attention → 7 lớp tuyến tính
  - LoRA dùng learning rate cao hơn khoảng 10 lần
- Hình: BANG — bảng (c) của Ví dụ 2, đủ 4 hàng, giữ 4 cột Nguồn | `r` | `lora_alpha` | α/r, bỏ cột α/√r, bỏ mã trích dẫn trong ô và ghi nguồn [W68][W15][W16] dưới bảng
- Ghi chú người nói: PEFT đặt r và lora_alpha mặc định 8 [W68]; TRL liệt kê r thường dùng 8, 16, 32, 64 [W15]; trên GPT-3, r = 1 đã đủ khi gắn vào cả Wq và Wv [W65, mục 7.2]. Bài LoRA thấy gắn Wq, Wv tốt nhất trong ngân sách 18 triệu tham số [W65, mục 7.1], còn bài QLoRA báo cần mọi lớp tuyến tính mới ngang fine-tune toàn phần [W66, mục 4]: hai bối cảnh thí nghiệm khác nhau. Ví dụ mã TRL có α/r = 0,5, ngược với quy tắc "2 lần r" của chính trang đó [W15], nên khi đọc notebook luôn tính lại hệ số thực. Learning rate TRL gợi ý: SFT 2.0e-5 → 2.0e-4, DPO 5.0e-7 → 5.0e-6 [W15], chỉ là điểm khởi đầu.
- Nguồn: [W15], [W16], [W65], [W66], [W68]

### S12 · K5 · VÍ DỤ 2: ĐẾM THAM SỐ QWEN2.5-0.5B
- Thông điệp: mọi cấu hình LoRA thử trên Qwen2.5-0.5B-Instruct đều dưới 2% mô hình gốc.
- Chữ trên slide:
  - Tăng r gấp đôi: số tham số gấp đôi
  - q,v (r = 16) bằng 4 lớp attention (r = 8)
  - Dưới 2% mô hình: giảm khoảng 56 đến 914 lần
- Hình: MA — khối kết quả của Ví dụ 2, 7 dòng, chép nguyên văn:
  ```text
  Tổng tham số gốc: 494,032,768  (không tính embedding: 357,898,112)
  r= 8 | q,v             |    540,672 tham số | 0.1094% mô hình gốc
  r= 8 | attention (4)   |  1,081,344 tham số | 0.2189% mô hình gốc
  r= 8 | all-linear (7)  |  4,399,104 tham số | 0.8904% mô hình gốc
  r=16 | q,v             |  1,081,344 tham số | 0.2189% mô hình gốc
  r=16 | attention (4)   |  2,162,688 tham số | 0.4378% mô hình gốc
  r=16 | all-linear (7)  |  8,798,208 tham số | 1.7809% mô hình gốc
  ```
- Ghi chú người nói: Tệp config.json ghi hidden_size 896, intermediate_size 4864, 24 lớp, 14 head Q, 2 head KV [W72]; head_dim 64, nên k_proj và v_proj ra 128 chiều theo GQA [W73]. Cho sinh viên tính tay bước 2: q_proj 14.336 + v_proj 8.192 = 22.528 mỗi khối, nhân 24 được 540.672. Tổng 494.032.768 ≈ 0,49B khớp model card [W73], nên các kích thước lớp đáng tin. Nhận xét (2): cùng ngân sách có thể "dồn hạng" hoặc "rải lớp", đúng câu hỏi mục 7.1 bài LoRA khảo sát [W65, mục 7.1]; con số 10.000 lần của bài LoRA là trên GPT-3 175B với r rất nhỏ [W65].
- Nguồn: bài giảng Ví dụ 2; [W72], [W73], [W15], [W65]

### S13 · K3 · QLORA: LƯỢNG TỬ HOÁ 4-BIT
- Thông điệp: ngăn phần 3.
- Chữ trên slide:
  - Tiêu đề: QLORA: LƯỢNG TỬ HOÁ 4-BIT
  - Phụ đề: Lưu 4-bit, tính BF16, chỉ học adapter
- Hình: không
- Ghi chú người nói: Chuyển sang cách giảm tiếp bộ nhớ của mô hình gốc khi fine-tune.
- Nguồn: bài giảng mục 3.4.

### S14 · K5 · QLORA: BA KỸ THUẬT
- Thông điệp: QLoRA lưu trọng số 4-bit, tính ở BF16, chỉ nhánh LoRA nhận gradient.
- Chữ trên slide:
  - NF4: kiểu 4-bit cho trọng số phân phối chuẩn
  - Double Quantization: lượng tử hoá cả hằng số
  - Paged Optimizers: quản lý đợt tăng vọt bộ nhớ
  - Mô hình 65B fine-tune trên một GPU 48 GB
- Hình: BANG — bảng `BitsAndBytesConfig` ở mục 3.4, đủ 4 hàng, giữ 2 cột Tham số | Giá trị cho QLoRA, chép nguyên văn; cột ý nghĩa chuyển vào ghi chú; ghi nguồn [W15][W71] dưới bảng
- Ghi chú người nói: Giáo trình: QLoRA kết hợp lượng tử hoá 4-bit với LoRA, fine-tune mô hình hàng tỷ tham số trên GPU tiêu chuẩn [S01, Chương 3, Module 3.2]; bài gốc báo cáo bộ nhớ cho mô hình 65B giảm từ hơn 780 GB xuống dưới 48 GB mà vẫn giữ hiệu năng 16-bit [W66, tóm tắt; mục 1]. Kiểu lưu trữ 4-bit, kiểu tính toán BF16 [W66, mục 3]; huấn luyện 4-bit và 8-bit chỉ hỗ trợ tham số bổ sung, không fine-tune toàn phần được [W71]. Ý nghĩa các tham số: nf4 nên dùng khi huấn luyện 4-bit, compute dtype mặc định float32 đổi sang BF16, double quant tiết kiệm thêm khoảng 0,4 bit/tham số [W15][W71]. Phần cứng bitsandbytes: GPU NVIDIA (NF4/FP4 cần Pascal trở lên), Intel XPU, Intel Gaudi, CPU [W71]; lớp không có GPU cố định nên notebook demo chạy sẵn.
- Nguồn: [S01, Chương 3, Module 3.2], [W66], [W15], [W71]

### S15 · K5 · ƯỚC LƯỢNG BỘ NHỚ TRỌNG SỐ
- Thông điệp: bộ nhớ trọng số ≈ N·b/8; Ví dụ 3 cho thấy ước lượng khớp các con số của nguồn nhưng vẫn phải đo.
- Chữ trên slide:
  - b: 16 (BF16), 4,5 (có hằng số), 4,127 (DQ)
  - Qwen2.5-0.5B: BF16 0,9881 GB; 4-bit + DQ 0,2549 GB
  - 31B ở BF16: 62 GB, khớp "khoảng 60 GB" của Gemma
  - 65B ở 4-bit: 32,5 GB, vừa một GPU 48 GB
  - Đây là ước lượng trên giấy, số thật phải đo
- Hình: CONG-THUC — công thức ở mục 3.4, chép nguyên văn: `M \approx \frac{N \cdot b}{8} \text{ byte}`
- Ghi chú người nói: Mỗi khối 64 trọng số cần một hằng số 32-bit, thêm 0,5 bit/tham số; DQ giảm còn 0,127 bit/tham số, tiết kiệm khoảng 3 GB với mô hình 65B [W66, mục 1; mục 3]. Ví dụ 3 bước 4: nếu embedding giữ 16-bit thì Qwen 0,5B cần 0,4569 GB, gần gấp đôi, vì embedding chiếm khoảng 28% tham số. Ý "phần còn lại của GPU 48 GB dành cho adapter và optimizer" là suy luận của giảng viên; QLoRA báo cáo tổng nhu cầu dưới 48 GB [W66, mục 1]; Gemma 31B "khoảng 60 GB" theo [W16]. Bộ nhớ thật đo bằng get_memory_footprint() [W71]. Sinh viên tính bộ nhớ của mô hình 7B: 14,0 GB ở BF16 và 3,5 GB ở 4-bit.
- Nguồn: bài giảng Ví dụ 3; [W66, mục 1; mục 3], [W71], [W16]

### S16 · K3 · SFT, DPO VÀ DỮ LIỆU CHỈ DẪN
- Thông điệp: ngăn phần 4.
- Chữ trên slide:
  - Tiêu đề: SFT, DPO VÀ DỮ LIỆU CHỈ DẪN
  - Phụ đề: Học từ câu mẫu, rồi học từ sở thích
- Hình: không
- Ghi chú người nói: Chuyển sang hai bước tinh chỉnh trong notebook demo và cách chuẩn bị dữ liệu cho từng bước.
- Nguồn: bài giảng mục 3.5–3.7.

### S17 · K5 · HAI BƯỚC: SFT RỒI DPO
- Thông điệp: SFT học từ cặp prompt-completion, DPO học từ cặp chosen/rejected, mô hình tham chiếu của DPO là mô hình sau SFT.
- Chữ trên slide:
  - SFT: bắt chước câu trả lời mẫu (SFTTrainer)
  - Prompt-completion hội thoại: loss chỉ tính trên completion
  - DPO: cùng prompt, một câu chosen, một câu rejected
  - Dữ liệu DPO cần prompt, chosen, rejected
- Hình: SO-DO — khối mermaid ở mục 3.5, nhãn chép nguyên văn: "Mô hình đã pre-train / instruct" → "SFT: học từ cặp prompt - completion (SFTTrainer)"; "Instruction Dataset" → SFT; SFT → "DPO: học từ cặp chosen / rejected (DPOTrainer)"; "Preference Dataset" → DPO; mũi tên đứt SFT → DPO có nhãn "pi_ref = pi_SFT"; DPO → "Adapter LoRA; gộp vào mô hình nếu cần"
- Ghi chú người nói: SFTTrainer nhận dữ liệu language modeling hoặc prompt-completion, định dạng chuẩn hoặc hội thoại, tự áp chat template với dữ liệu hội thoại [W69]. completion_only_loss mặc định None: với prompt-completion, loss chỉ tính trên completion; với language modeling, loss tính trên cả chuỗi; dữ liệu messages phải bật assistant_only_loss=True [W69]. Notebook demo (mục 3.6, mã minh hoạ chưa chạy): SFT với QLoRA r=16, lora_alpha=32, 7 lớp; DPO tiếp tục trên adapter SFT, không truyền peft_config; nạp lại mô hình ở BF16 rồi mới merge_and_unload() [W15][W16][W68][W70].
- Nguồn: [W69], [W70], [W15], [W16], [W68]

### S18 · K5 · HÀM MẤT MÁT DPO
- Thông điệp: DPO giải bài toán của RLHF bằng một hàm mất mát phân loại, không cần reward model hay lấy mẫu khi fine-tune.
- Chữ trên slide:
  - Phần thưởng ngầm: β · log(πθ / πref)
  - Loss nhỏ khi phần thưởng chosen lớn hơn rejected
  - TRL: beta mặc định 0,1; β cao thì lệch ít
  - ref_model=None: dùng mô hình trước khi DPO bắt đầu
- Hình: CONG-THUC — công thức L_DPO ở mục 3.5, chép nguyên văn: `\mathcal{L}_{\mathrm{DPO}}(\pi_\theta; \pi_{\mathrm{ref}}) = -\,\mathbb{E}_{(x, y_w, y_l) \sim \mathcal{D}}\left[\log \sigma\!\left(\beta \log \frac{\pi_\theta(y_w \mid x)}{\pi_{\mathrm{ref}}(y_w \mid x)} - \beta \log \frac{\pi_\theta(y_l \mid x)}{\pi_{\mathrm{ref}}(y_l \mid x)}\right)\right]`
- Ghi chú người nói: RLHF tối đa hoá phần thưởng của một reward model có ràng buộc KL với mô hình tham chiếu [W67, mục 3, Eq. 3]; nhóm tác giả DPO nhận xét RLHF phức tạp và thường không ổn định [W67, tóm tắt]. Giải thích ký hiệu theo đoạn "Trong đó": πref được khởi tạo bằng mô hình sau SFT [W67, mục 4, Eq. 7; mục 5.1]. TRL ghi log rewards/chosen, rewards/rejected, rewards/accuracies, rewards/margins; loss_type mặc định sigmoid ứng với công thức này [W70].
- Nguồn: [W67], [W70]

### S19 · K5 · VÍ DỤ 4: TÍNH LOSS DPO
- Thông điệp: loss DPO bắt đầu ở ln 2 ≈ 0,693; nếu đứng yên ở đó là mô hình chưa học được gì.
- Chữ trên slide:
  - Ban đầu πθ = πref: loss = ln 2 ≈ 0,6931
  - Đúng hướng (β = 0,1): margin +0,30, loss 0,5544
  - Sai hướng (β = 0,1): margin −0,20, loss 0,7981
  - β lớn khuếch đại margin, không có nghĩa tốt hơn
- Hình: MA — khối kết quả của Ví dụ 4, 6 dòng, chép nguyên văn; dưới hộp ghi "số liệu giả lập":
  ```text
  beta=0.1 (1) ban đầu, pi = pi_ref r_w=+0.00 r_l=+0.00 margin=+0.00 loss=0.6931
  beta=0.1 (2) đúng hướng           r_w=+0.20 r_l=-0.10 margin=+0.30 loss=0.5544
  beta=0.1 (3) sai hướng            r_w=-0.10 r_l=+0.10 margin=-0.20 loss=0.7981
  beta=0.5 (1) ban đầu, pi = pi_ref r_w=+0.00 r_l=+0.00 margin=+0.00 loss=0.6931
  beta=0.5 (2) đúng hướng           r_w=+1.00 r_l=-0.50 margin=+1.50 loss=0.2014
  beta=0.5 (3) sai hướng            r_w=-0.50 r_l=+0.50 margin=-1.00 loss=1.3133
  ```
- Ghi chú người nói: Đề bài: log πref(y_w) = −14, log πref(y_l) = −15 (số liệu giả lập). Giảng trường hợp (1)–(2), sinh viên tự tính trường hợp (3). Ở trường hợp (2), rewards/chosen dương, rewards/rejected âm, rewards/accuracies của mẫu bằng 1 [W70]. Về mục tiêu tối ưu, β là mức phạt độ lệch khỏi mô hình tham chiếu, β cao thì mô hình lệch ít [W67, mục 3][W70].
- Nguồn: bài giảng Ví dụ 4; [W67, mục 4, Eq. 7], [W70]

### S20 · K5 · THIẾT KẾ INSTRUCTION DATASET
- Thông điệp: với dữ liệu chỉ dẫn, chất lượng và tính nhất quán quan trọng hơn số lượng.
- Chữ trên slide:
  - LIMA: 1.000 mẫu chọn lọc kỹ
  - OASST1 9 nghìn mẫu tốt hơn FLAN v2 450 nghìn
  - Không dùng dữ liệu cá nhân thật
  - Giữ lại khoảng 10% làm tập kiểm tra
- Hình: BANG — bảng quy trình ở mục 3.7, chọn 4 hàng "1. Phạm vi", "2. Định dạng", "4. Nhất quán", "6. Kiểm tra máy", giữ 2 cột Bước | Việc cần làm, chép nguyên văn
- Ghi chú người nói: Giáo trình đặt thiết kế Instruction Dataset chất lượng cao là bước chuẩn bị dữ liệu; bài thực hành Chương 3 dùng 100–200 mẫu [S01, Chương 3, Module 3.2; Bài thực hành Chương 3]. Bằng chứng chất lượng hơn số lượng: LIMA [W74] và nhóm QLoRA so OASST1 với FLAN v2 [W66, mục 1]; Gemma dùng 1.000 prompt và chia 90/10 [W16]. Quy trình 8 bước là khung của giảng viên; bốn bước còn lại (độ phủ, an toàn dữ liệu, chia tập, dữ liệu ưu tiên cho DPO) nói miệng. Ví dụ 5 kiểm tra JSONL làm ở buổi thực hành.
- Nguồn: [S01, Chương 3, Module 3.2], [W66], [W69], [W74], [W16]

### S21 · K2 · VÍ DỤ 6: CHUỖI PHÒNG KHÁM
- Thông điệp: kết luận phải có điều kiện và gắn với ràng buộc của tình huống.
- Chữ trên slide:
  - Mô tả: 300 mẫu ẩn danh, GPU 24 GB, dữ liệu nội bộ
  - Thẻ 1 (Navy): A. Prompt few-shot nội bộ: làm đường cơ sở
  - Thẻ 2 (Gold): B. QLoRA 7B: trọng số 4-bit khoảng 3,5 GB
  - Thẻ 3 (Crimson): C. Fine-tune toàn phần: khó khả thi trên 24 GB
- Hình: không (thẻ chỉ có chữ, bỏ ảnh của thẻ mẫu)
- Ghi chú người nói: Tình huống giả lập: trợ lý soạn tóm tắt ra viện theo mẫu, hồ sơ không được gửi ra ngoài, đúng động cơ bảo mật của DSLM [S01, Chương 3, Module 3.2]. Yêu cầu là định dạng và thuật ngữ ổn định, loại việc dữ liệu chỉ dẫn ít mà tốt có thể dạy [W74]; fine-tune toàn phần phải lưu trạng thái optimizer cho mọi tham số [W65, mục 4.2]; adapter khoảng 17,6 MB là phép tính của giảng viên. Kết luận: bắt đầu bằng A, A không giữ được mẫu và thuật ngữ thì chọn B, C không tương xứng; rủi ro của B là chất lượng phụ thuộc dữ liệu [W66, mục 1]. Nhóm 3 người làm khung phân tích và nêu kết luận có điều kiện.
- Nguồn: bài giảng Ví dụ 6; [S01, Chương 3, Module 3.2], [W65], [W66], [W74]

### S22 · K5 · GIỚI THIỆU ĐỒ ÁN A3
- Thông điệp: đồ án A3 được giao từ tuần này; tiêu chí T5 nối trực tiếp với nội dung tuần 9–10.
- Chữ trên slide:
  - Trợ lý AI doanh nghiệp: RAG, Agent, Guardrails, FastAPI/Docker, Evals
  - Đề xuất nhóm 2–3 người, chấm cá nhân qua vấn đáp
  - Mốc: tuần 11 đề xuất, tuần 13 video, tuần 15 bảo vệ
  - T5: báo cáo đánh đổi API, cục bộ, fine-tune (CLO4)
- Hình: không
- Ghi chú người nói: Theo đề cương mục 5, 6, 7.1 và 7.3; đề chi tiết, rubric và hướng dẫn nộp thuộc hạng mục ASM-A3. Đề tài gồm RAG có trích dẫn, Agent với ít nhất 2 tool (đề xuất ít nhất 1 tool qua MCP server), Guardrails và handoff, bộ Evals ít nhất 20 câu, dựa trên đồ án Chương 4 [S01, Chương 4, Bài thực hành Chương 4] và bổ sung báo cáo đối chiếu OWASP. Hình thức nhóm là đề xuất, giảng viên quyết định (đề cương mục 10, điểm xác nhận 2). T5 chiếm 1,5 điểm, tức 7,5% tổng điểm học phần; bộ 20 mẫu chỉ dẫn và phân tích kiểu Ví dụ 6 là nguyên liệu.
- Nguồn: bài giảng mục 9 (phần giới thiệu đồ án A3); [S01, Chương 4, Bài thực hành Chương 4]

### S23 · K5 · NHỮNG HIỂU LẦM THƯỜNG GẶP
- Thông điệp: bốn hiểu lầm hay gặp khi đọc cấu hình và log tinh chỉnh.
- Chữ trên slide:
  - LoRA không làm suy luận nhanh hơn
  - r lớn không chắc tốt hơn
  - Nạp 4-bit thì chỉ huấn luyện được adapter
- Hình: BANG — 4 hàng của bảng mục 5 (Hiểu lầm | Thực tế), chép nguyên văn: "LoRA làm mô hình suy luận nhanh hơn"; "`r` càng lớn càng tốt"; "Mô hình nạp 4-bit thì fine-tune toàn phần được, chỉ tốn ít bộ nhớ hơn"; "Loss DPO bằng 0,693 ở đầu là lỗi"; bỏ cột "Cách nhận biết"
- Ghi chú người nói: Nguồn từng hàng: [W65, mục 4.1]; [W15], [W65, mục 7.2]; [W71]; [W70]. Các hàng còn lại nói miệng, nhất là: đổi r không ảnh hưởng lora_alpha, merge_and_unload() sửa tại chỗ, learning rate lấy như fine-tune toàn phần, dữ liệu SFT dùng thẳng cho DPO, càng nhiều dữ liệu càng tốt.
- Nguồn: [W65], [W15], [W71], [W70]

### S24 · K5 · TÓM TẮT
- Thông điệp: 5 ý cần nhớ.
- Chữ trên slide:
  - DSLM: chọn nấc theo hiệu năng, chi phí, độ phức tạp
  - LoRA: học B, A; mỗi lớp r(d + k) tham số
  - QLoRA: lưu NF4 4-bit, tính BF16, DQ 0,127 bit
  - SFT học câu mẫu; DPO học chosen/rejected, beta 0,1
  - Dữ liệu chỉ dẫn: chất lượng hơn số lượng
- Hình: không
- Ghi chú người nói: Theo mục 6 bài giảng. Nhắc con số trên Qwen2.5-0.5B: từ 540.672 (r=8, q,v) đến 8.798.208 tham số (r=16, 7 lớp), dưới 2% mô hình [W72][W73].
- Nguồn: [S01, Chương 3, Module 3.2], [W65], [W66], [W67], [W68], [W69], [W70]

### S25 · K5 · KIỂM TRA NHANH
- Thông điệp: 3 câu hỏi không chấm điểm.
- Chữ trên slide:
  - 1. Ba lý do doanh nghiệp cân nhắc DSLM?
  - 2. Vì sao B = 0 lúc đầu giữ nguyên đầu ra?
  - 3. r từ 8 lên 32, alpha giữ 16: hệ số?
- Hình: không
- Ghi chú người nói: Câu 1, 2, 4 của mục 7. Đáp án câu 3: mặc định 16/8 = 2 thành 16/32 = 0,5; với rsLoRA 5,6569 thành 2,8284; hai lần chạy khác cả hạng lẫn độ lớn cập nhật nên không kết luận được tác động riêng của r [W68]. Câu 3, 5, 7, 9 của mục 7 làm ở nhà.
- Nguồn: bài giảng mục 7.

### S26 · K3 · THỰC HÀNH
- Thông điệp: chuyển sang buổi TH.
- Chữ trên slide:
  - Tiêu đề: THỰC HÀNH
  - Phụ đề: LAB-09: phiếu phân tích và bộ 20 mẫu chỉ dẫn
- Hình: không
- Ghi chú người nói: Buổi TH 100 phút: phát notebook đã chạy và phiếu phân tích, chiếu đầu ra (số tham số, bộ nhớ, log loss SFT, rewards/* của DPO); Ví dụ 5 kiểm tra JSONL làm ở phút 35–50. Môi trường GPU, bảng phiên bản thư viện và bộ dữ liệu demo cho notebook chưa có nguồn (bài giảng ghi cần bổ sung tài liệu); nếu chưa có đầu ra notebook thì bỏ ý 1(d), 2(c) của phiếu.
- Nguồn: bài giảng mục 9; lab-09/README.md mục 2.

### S27 · K5 · LAB-09: TÍNH TOÁN VÀ DỮ LIỆU CHỈ DẪN
- Thông điệp: lab có phần mã chấm tự động, bộ 20 mẫu và phiếu phân tích; không cần GPU.
- Chữ trên slide:
  - lab09.py: 12 hàm bắt buộc, 33 test tự động
  - bo_20_mau.jsonl: ít nhất 20 mẫu, 3 nhóm, 2 mẫu từ chối
  - phieu-phan-tich.md: 5 câu, câu 5 phân tích đánh đổi
  - Chấm: A 6,0 (test), B 2,0 (mã), C 2,0 (phiếu)
  - Chỉ cần CPU, Python, NumPy, pytest
- Hình: không
- Ghi chú người nói: Không đưa lời giải lên slide. Tự kiểm tra trước khi nộp bằng `LAB_TARGET=starter python -m pytest tests/test_lab09.py -q`, mục tiêu 33/33. Nhiệm vụ 4 và phần mở rộng chạy SFT với QLoRA (cần GPU) là tuỳ chọn, không tính điểm. Cách nộp và hạn nộp README ghi chưa chốt, giảng viên thông báo riêng. Nhắc Quiz 4 ở tuần 10.
- Nguồn: lab-09/README.md mục 1, 3, 5, 6.

### S28 · K6 · CẢM ƠN
- Thông điệp: kết thúc.
- Chữ trên slide: dùng nguyên slide cảm ơn của mẫu.
- Hình: không
- Ghi chú người nói: Bài về nhà: hoàn thiện bộ 20 mẫu và phiếu phân tích, chọn đề tài và đăng ký nhóm đồ án, làm câu ôn tập 3, 5, 7, 9. Chuẩn bị tuần 10: đọc trước Module 3.2 phần LLM cục bộ (GGUF, LM Studio) [S01, Chương 3, Module 3.2].
- Nguồn: bài giảng mục 9 (bài về nhà).
