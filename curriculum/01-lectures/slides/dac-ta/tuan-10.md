---
tuan: 10
bai_giang: curriculum/01-lectures/tuan-10.md
lab: curriculum/02-labs/lab-10/README.md
clo: [CLO4, CLO6]
so_slide: 28
tep_xuat: exports/slides/AI401_Tuan10_LLM-cuc-bo-danh-doi-FastAPI.pptx
---

# Đặc tả slide tuần 10 — LLM cục bộ, đánh đổi API – cục bộ – fine-tune và dịch vụ FastAPI

Đọc `_QUY-UOC-CHUNG.md` trước. Buổi LT 100 phút + phần mở đầu TH. Theo kế hoạch lên lớp (mục 9), buổi LT dạy mục 3.1–3.5, Ví dụ 1–4 và 6, cuối buổi có Quiz 4; mục 3.6–3.7 (FastAPI) và Ví dụ 5 dạy ở 20 phút đầu buổi TH, nên đặt sau ngăn "THỰC HÀNH" (S25–S26). Bài giảng không có số đo tokens/s hay RAM/VRAM nào do giảng viên đo; mọi số tốc độ trên slide là ví dụ trong tài liệu LM Studio hoặc giả định/giả lập, phải ghi nhãn đúng như bài giảng.

### S01 · K1 · LLM CỤC BỘ, ĐÁNH ĐỔI VÀ FASTAPI
- Thông điệp: mở đầu tuần 10.
- Chữ trên slide:
  - Tiêu đề: LLM CỤC BỘ, ĐÁNH ĐỔI VÀ FASTAPI
  - Phụ đề: Lập trình AI · Tuần 10 · Khoa Hàng không và Công nghệ ứng dụng
- Hình: không (dùng nền bìa của mẫu)
- Ghi chú người nói: Tuần 7 đã chạy generate() trên Qwen2.5-0.5B-Instruct; tuần 9 đã ước lượng bộ nhớ trọng số và dựng phần "fine-tune" của khung đánh đổi. Tuần này hoàn thiện CLO4 với hai mảnh còn thiếu: chạy LLM cục bộ bằng tệp GGUF trên LM Studio, và khung đánh đổi bốn trục chi phí, bảo mật, độ trễ, chất lượng. Phần thứ ba mở đầu CLO6: bọc LLM thành dịch vụ FastAPI. Docker, Evals và giám sát để ở Tuần 12 và Tuần 14.
- Nguồn: bài giảng, phần ghi chú đầu bài.

### S02 · K5 · MỤC TIÊU BÀI HỌC
- Thông điệp: sau buổi học làm được 5 việc, bốn việc cho CLO4 và một việc cho CLO6.
- Chữ trên slide:
  - Giải thích GGUF, lượng tử hoá và LM Studio ngoại tuyến (CLO4)
  - Ước lượng kích thước tệp GGUF và KV cache (CLO4)
  - Đo TTFT, tokens/s, RAM/VRAM trên LM Studio (CLO4)
  - Phân tích đánh đổi API, cục bộ, fine-tune có số liệu (CLO4)
  - Dựng dịch vụ FastAPI bọc LLM, kiểm thử được (CLO6)
- Hình: không
- Ghi chú người nói: Rút gọn 7 mục tiêu của mục 1 thành 5 dòng. Mục phân tích đánh đổi ở mức Bloom 4, có tính chi phí theo token và điểm hoà vốn. Mục FastAPI gồm cả thiết kế lớp bọc LLM đổi được backend (Bloom 6), đánh giá đầy đủ ở đồ án A3.
- Nguồn: bài giảng mục 1.

### S03 · K4 · API HAY CHẠY CỤC BỘ?
- Thông điệp: câu hỏi mở đầu, quay lại ở Ví dụ 6.
- Chữ trên slide:
  - Tiêu đề: API HAY CHẠY CỤC BỘ?
  - Mô tả: Tổ chức tài chính: bảo mật tuyệt đối, đúng thuật ngữ
- Hình: ảnh nền có sẵn của mẫu
- Ghi chú người nói: Nối Tuần 9: từ "fine-tune" sang "chạy ở đâu và trả giá thế nào". Nêu tình huống tổ chức tài chính của câu tự luận 2 Chương 3 [S01, Chương 3, Câu hỏi ôn tập]; sinh viên đoán nhanh API hay cục bộ, ghi lại để so ở slide S20.
- Nguồn: bài giảng mục 9, buổi LT phút 0–5; [S01, Chương 3, Câu hỏi ôn tập].

### S04 · K3 · LLM CỤC BỘ VÀ GGUF
- Thông điệp: ngăn phần 1.
- Chữ trên slide:
  - Tiêu đề: LLM CỤC BỘ VÀ GGUF
  - Phụ đề: llama.cpp, lượng tử hoá, LM Studio
- Hình: không
- Ghi chú người nói: Chuyển sang ba thành phần của LLM cục bộ và cách tính kích thước tệp.
- Nguồn: bài giảng mục 3.1–3.2.

### S05 · K5 · TỪ HUB TỚI MÁY CỦA BẠN
- Thông điệp: llama.cpp chạy tệp GGUF, LM Studio là ứng dụng chạy GGUF ngoại tuyến; giới hạn chính là phần cứng của máy.
- Chữ trên slide:
  - llama.cpp: suy luận C/C++, lai CPU và GPU
  - GGUF: tensor và metadata, tối ưu cho suy luận
  - LM Studio: chạy GGUF ngoại tuyến, chat không rời máy
  - Giới hạn chính: RAM, VRAM, GPU của máy cá nhân
- Hình: SO-DO — khối mermaid thứ nhất ở mục 3.1, nhãn chép nguyên văn: "Mô hình gốc trên Hub (safetensors, BF16)" → "Chuyển sang GGUF (F16)" → "llama-quantize: F16 -> Q4_K_M, Q8_0..." → "Tệp .gguf (tensor + metadata)" → "LM Studio / llama.cpp: nạp vào RAM, offload một phần lên GPU" → "Máy chủ cục bộ tương thích OpenAI (localhost)" → "Dịch vụ FastAPI của nhóm (mục 3.6-3.7)"
- Ghi chú người nói: Giáo trình đặt nội dung dùng LM Studio tải mô hình GGUF, chạy offline và đo VRAM/RAM, tokens/s [S01, Chương 3, Module 3.2]. llama.cpp hỗ trợ lượng tử hoá 1,5 đến 8-bit và suy luận lai CPU+GPU [W77]; GGUF khác safetensors ở chỗ chứa cả tensor lẫn metadata chuẩn hoá [W75]; LM Studio chỉ cần mạng khi tìm, tải mô hình, tải runtime và cập nhật ứng dụng [W84]. Giới hạn phần cứng là đáp án trắc nghiệm 4 Chương 3 [S01, Chương 3, Câu hỏi ôn tập]; yêu cầu hệ thống: Windows x64 cần AVX2, khuyến nghị 16 GB RAM và GPU 4 GB VRAM, macOS cần Apple Silicon [W85]. Thực tế sinh viên tải bản GGUF có sẵn, ví dụ Qwen/Qwen2.5-0.5B-Instruct-GGUF [W81].
- Nguồn: [S01, Chương 3, Module 3.2], [W75], [W77], [W81], [W84], [W85]

### S06 · K5 · BIT DANH NGHĨA VÀ BIT HIỆU DỤNG
- Thông điệp: với biến thể _K_M và Q2_K, bit hiệu dụng lớn hơn bit danh nghĩa của kiểu gốc.
- Chữ trên slide:
  - Lượng tử hoá: mô hình nhỏ hơn, có thể nhanh hơn
  - Có thể mất độ chính xác (ppl, KL divergence)
  - Q6_K: hai cột gần như trùng nhau
  - Q4_K_M, Q2_K: bit hiệu dụng lớn hơn danh nghĩa
- Hình: BANG — bảng kiểu lượng tử hoá ở mục 3.2, chọn 4 hàng F16, Q6_K, Q4_K (bản `Q4_K_M`), Q2_K; giữ 3 cột Kiểu | bit/trọng số danh nghĩa | bit/trọng số hiệu dụng, Llama 3.1 8B; chép nguyên văn, bỏ mã trích dẫn trong tiêu đề cột và ghi nguồn [W75][W76] dưới bảng
- Ghi chú người nói: README công cụ lượng tử hoá của llama.cpp mô tả lợi ích và rủi ro mất độ chính xác; tệp importance matrix (--imatrix) có thể giảm mất mát [W76]. Hai quan sát trên slide là suy luận của giảng viên trên số liệu nguồn: không phải mọi tensor trong tệp đều lưu ở đúng kiểu gốc. Hai hàng Q8_0 và Q5_K nói miệng. Chú ý đơn vị: README llama.cpp dùng GiB, trang tệp Hugging Face hiển thị GB.
- Nguồn: [W75], [W76]

### S07 · K5 · ƯỚC LƯỢNG KÍCH THƯỚC TỆP GGUF
- Thông điệp: ước lượng kích thước tệp bằng bit hiệu dụng; từ tệp thật suy ngược được bit hiệu dụng.
- Chữ trên slide:
  - Suy ngược: b_hd = 8M / N
  - Qwen2.5-7B Q4_K_M theo 4,5 bit: 4,28 GB
  - Tệp thật 4,68 GB: sai số −8,5%, b_hd 4,920
  - Llama 3.1 8B: 32,1 GB xuống 4,9 GB (Q4_K_M)
- Hình: CONG-THUC — công thức ở mục 3.2, chép nguyên văn: `M_{\text{tệp}} \approx \frac{N \cdot b_{\text{hd}}}{8} \ \text{byte}` (kiểm tra bằng mắt dấu tiếng Việt trong \text sau khi dựng)
- Ghi chú người nói: Bước 1–2 của Ví dụ 1: Qwen2.5-7B-Instruct có 7,61B tham số [W78]; Q4_K danh nghĩa 4,5 bit [W75]; tệp thật gồm 3,99 GB và 690 MB [W79]; bit hiệu dụng 4,920 gần với 4,8944 của Llama 3.1 8B [W76]. Quy mô 70B: 280,9 GB xuống 43,1 GB [W76]. Phân biệt với tuần 9: 4-bit NF4 của bitsandbytes dùng để huấn luyện adapter [W71], GGUF dùng để suy luận [W75]; số bit/tham số của tuần 9 không áp trực tiếp cho GGUF.
- Nguồn: [W75], [W76], [W78], [W79], [W71]

### S08 · K5 · VÍ DỤ 1: SÁU TỆP GGUF CỦA QWEN 7B
- Thông điệp: bit danh nghĩa chỉ đúng với kiểu "thuần"; với mô hình nhỏ phải đọc kích thước tệp thật.
- Chữ trên slide:
  - F16, Q6_K: sai số chỉ −0,1%
  - Q2_K: ước lượng thiếu 17,3%
  - 8 GB cho trọng số: tải được Q2_K đến Q6_K
  - Mô hình 0,5B: bit hiệu dụng thật 7,95
- Hình: MA — khối kết quả của Ví dụ 1, 7 dòng, chép nguyên văn:
  ```text
  Kiểu       b gốc  Ước lượng  Tệp thật   Sai số  b hiệu dụng
  F16      16.0000     15.22G    15.23G    -0.1%       16.011
  Q8_0           —          —     8.10G        —        8.511
  Q6_K      6.5625      6.24G     6.25G    -0.1%        6.570
  Q5_K_M    5.5000      5.23G     5.44G    -3.8%        5.719
  Q4_K_M    4.5000      4.28G     4.68G    -8.5%        4.920
  Q2_K      2.6250      2.50G     3.02G   -17.3%        3.175
  ```
- Ghi chú người nói: Sinh viên tính dòng Q6_K và Q2_K, trả lời câu (c): Q8_0 8,10 GB vượt 8 GB, F16 vượt xa; đây mới là trọng số, còn KV cache. Với Qwen2.5-0.5B, tệp q4_k_m là 491 MB [W82], dùng 4,8944 bit thì ước lượng thiếu 38%. Lý do bảng embedding chiếm 27,6% tham số [W72] là giả thuyết của giảng viên, kiểm chứng bằng trình xem metadata GGUF trên Hub [W75] ở lab.
- Nguồn: bài giảng Ví dụ 1; [W76], [W79], [W82], [W72]

### S09 · K3 · BỘ NHỚ KHI CHẠY
- Thông điệp: ngăn phần 2.
- Chữ trên slide:
  - Tiêu đề: BỘ NHỚ KHI CHẠY
  - Phụ đề: Trọng số, KV cache, GPU offload
- Hình: không
- Ghi chú người nói: Đủ RAM cho tệp GGUF chưa chắc chạy được; chuyển sang các phần còn lại của bộ nhớ.
- Nguồn: bài giảng mục 3.3.

### S10 · K5 · KV CACHE TĂNG THEO NGỮ CẢNH
- Thông điệp: bộ nhớ chạy gồm trọng số, KV cache và bộ đệm; KV cache tăng tuyến tính theo độ dài ngữ cảnh.
- Chữ trên slide:
  - Bộ nhớ chạy ≈ trọng số + KV cache + bộ đệm
  - Ngữ cảnh 32.768 token: KV gấp 8 lần 4.096
  - GQA: dùng số head K/V, ít hơn số head Q
  - Bộ đệm tính toán: không có công thức, phải đo
- Hình: CONG-THUC — công thức ở mục 3.3, chép nguyên văn: `M_{KV} = 2 \cdot n_{ctx} \cdot L \cdot n_{kv} \cdot d_{head} \cdot b_{KV}`
- Ghi chú người nói: Công thức tổng bộ nhớ chạy là khung của giảng viên; quy tắc nhanh của Hugging Face: X tỷ tham số cần khoảng 2X GB ở bfloat16 [W96]. Số giá trị KV cần lưu theo mô tả của Hugging Face, thay số head bằng số head K/V khi có GQA [W96]; b_KV giả định 2 byte. Ví dụ octocoder: khoảng 15 GB ở 16.000 token nếu mỗi head có K/V riêng, dưới 400 MB với MQA [W96]. Băng thông nạp lại K/V có thể thành nút thắt tốc độ [W96]; mức tăng tốc cụ thể phải đo.
- Nguồn: [W96]

### S11 · K5 · VÍ DỤ 2: NẠP 7B TRÊN LAPTOP 4 GB
- Thông điệp: chọn độ dài ngữ cảnh và mức GPU offload vừa máy, xem ước lượng trước khi nạp.
- Chữ trên slide:
  - KV mỗi token: 57.344 byte (GQA, 4 head K/V)
  - Trọng số 4,68 GB đã lớn hơn 4 GB VRAM
  - Dùng --gpu 0.5, phần còn lại chạy CPU
  - --context-length 4096: tiết kiệm 1,65 GB KV
  - Chạy lms load --estimate-only trước khi nạp
- Hình: MA — khối kết quả của Ví dụ 2, 4 dòng, chép nguyên văn:
  ```text
  KV mỗi token (GQA): 57,344 byte
  ctx=  4096: KV  0.23 GB (GQA, 4 head KV) |   1.64 GB nếu 28 head KV | trọng số + KV =  4.91 GB
  ctx=  8192: KV  0.47 GB (GQA, 4 head KV) |   3.29 GB nếu 28 head KV | trọng số + KV =  5.15 GB
  ctx= 32768: KV  1.88 GB (GQA, 4 head KV) |  13.15 GB nếu 28 head KV | trọng số + KV =  6.56 GB
  ```
- Ghi chú người nói: config.json của Qwen2.5-7B-Instruct: 28 lớp, 28 head Q, 4 head KV, hidden_size 3584 [W80], nên d_head = 128. Laptop đạt đúng mức khuyến nghị 16 GB RAM, 4 GB VRAM [W85]; cờ --gpu nhận 0–1, off hoặc max [W86], dựa trên suy luận lai CPU+GPU [W77]. Cách nạp ở câu (c) là lập luận của giảng viên trên số đã tính. GQA giảm KV đúng 7 lần; ở 32.768 token, không có GQA thì riêng KV 13,15 GB đã gần gấp ba trọng số. Sinh viên tính KV mỗi token và đề xuất cách nạp.
- Nguồn: bài giảng Ví dụ 2; [W80], [W85], [W86], [W77], [W96]

### S12 · K3 · ĐO TỐC ĐỘ TRÊN LM STUDIO
- Thông điệp: ngăn phần 3.
- Chữ trên slide:
  - Tiêu đề: ĐO TỐC ĐỘ TRÊN LM STUDIO
  - Phụ đề: TTFT, tokens/s và trung vị
- Hình: không
- Ghi chú người nói: Chuyển sang máy chủ cục bộ của LM Studio, định nghĩa chỉ số và quy trình đo dùng cho lab và đồ án.
- Nguồn: bài giảng mục 3.4.

### S13 · K5 · CHỈ SỐ ĐO CỦA HỌC PHẦN
- Thông điệp: tự tính tốc độ theo định nghĩa đã ghi, không chép một con số mà không biết nó đo gì.
- Chữ trên slide:
  - Máy chủ cục bộ tương thích OpenAI trên localhost
  - REST API v0 trả thêm khối stats và usage
  - Ví dụ tài liệu: 9 / 0,156 = 57,69 token/s
  - Có ví dụ không khớp công thức: tự ghi định nghĩa
- Hình: BANG — bảng chỉ số đo ở mục 3.4, chọn 4 hàng TTFT, Tốc độ sinh, Thời gian đầu–cuối, RAM/VRAM; 3 cột Chỉ số | Định nghĩa | Đơn vị, chép nguyên văn (biểu thức trong ô viết dạng chữ có chỉ số dưới)
- Ghi chú người nói: Endpoint tương thích OpenAI như /v1/chat/completions, ví dụ tài liệu dùng cổng 1234 (giả định) [W83]. REST API v0 trả stats gồm tokens_per_second, time_to_first_token, generation_time; tài liệu khuyên dùng API v1 cho dự án mới, bài này dùng v0 chỉ để đọc stats [W87]. Định nghĩa chỉ số là của học phần, tên trường lấy từ [W87]. Ví dụ chat trong tài liệu: 53 token, ghi 51,437 token/s, trong khi 53/0,954 = 55,56 và 53/1,065 = 49,77 [W87]. Hàng thứ năm của bảng: thông lượng đầu–cuối bằng n_out chia thời gian đầu–cuối.
- Nguồn: [W83], [W87]

### S14 · K5 · VÍ DỤ 3: VÌ SAO BÁO TRUNG VỊ
- Thông điệp: bỏ lần khởi động, đo cùng prompt 5 lần, báo trung vị để không bị một lần bất thường kéo lệch.
- Chữ trên slide:
  - Ghi cấu hình máy, tệp GGUF, ngữ cảnh, --gpu
  - Bỏ lần khởi động, đo cùng prompt 5 lần
  - TTFT: trung vị 0,50 s, trung bình 0,588 s
  - Tốc độ sinh trung vị: 50,00 token/s
- Hình: BIEU-DO — biểu đồ cột TTFT của 5 lần đo ở Ví dụ 3(b): 0,52; 0,48; 0,50; 0,95; 0,49 (giây); thêm hai đường ngang trung vị 0,50 s và trung bình 0,588 s; nhãn "số liệu giả lập để luyện tính"
- Ghi chú người nói: Quy trình đo 4 bước là khung của giảng viên cho lab và tiêu chí 3 của bài thực hành Chương 3 [S01, Chương 3, Bài thực hành Chương 3]. Tốc độ 5 lần (200 token): 48,78; 51,28; 50,00; 45,45; 52,63 token/s. Lần 4 có TTFT 0,95 s kéo trung bình lên, trung vị không đổi. Câu trả lời 300 token ở 50 token/s cần 6 s sinh; streaming là yêu cầu UX của Module 4.3 [S01, Chương 4, Module 4.3]. Mã đo ở mục 3.4 là mã minh hoạ chưa chạy; bộ số đo tham chiếu trên máy phòng lab chưa có nguồn.
- Nguồn: bài giảng Ví dụ 3; [W87], [S01, Chương 3, Bài thực hành Chương 3], [S01, Chương 4, Module 4.3]

### S15 · K3 · ĐÁNH ĐỔI API, CỤC BỘ, FINE-TUNE
- Thông điệp: ngăn phần 4.
- Chữ trên slide:
  - Tiêu đề: ĐÁNH ĐỔI API, CỤC BỘ, FINE-TUNE
  - Phụ đề: Chi phí, bảo mật, độ trễ, chất lượng
- Hình: không
- Ghi chú người nói: Câu tự luận 2 Chương 3 yêu cầu phân tích đánh đổi giữa API thương mại và fine-tune LoRA/QLoRA nội bộ [S01, Chương 3, Câu hỏi ôn tập]; CLO4 mở rộng thành bốn trục.
- Nguồn: bài giảng mục 3.5.

### S16 · K2 · BỐN TRỤC ĐÁNH ĐỔI
- Thông điệp: mỗi trục có căn cứ riêng; phần chưa có căn cứ phải kiểm bằng số đo.
- Chữ trên slide:
  - Mô tả: (A) API, (B) cục bộ GGUF, (C) fine-tune nội bộ
  - Thẻ 1 (Navy): Chi phí: API trả theo token; cục bộ chủ yếu cố định
  - Thẻ 2 (Gold): Bảo mật: API gửi dữ liệu ra ngoài; cục bộ không
  - Thẻ 3 (Crimson): Độ trễ: API phụ thuộc mạng; cục bộ phụ thuộc phần cứng
  - Thẻ 4 (Navy): Chất lượng: lượng tử hoá có thể mất độ chính xác
- Hình: không (thẻ chỉ có chữ, bỏ ảnh của thẻ mẫu)
- Ghi chú người nói: Bảng khung ở mục 3.5. Chi phí API trả theo triệu token, giá ra cao hơn giá vào [W95]; chi phí cục bộ chủ yếu cố định là khung của giảng viên. Ở gói miễn phí của Gemini API, nội dung được dùng để cải thiện sản phẩm, gói trả phí thì không [W95]; nội dung chat LM Studio không rời thiết bị [W84]. API "thường dùng được mô hình lớn hơn" là nhận định, phải đo bằng Evals; lượng tử hoá có thể mất độ chính xác [W76]; (C) cải thiện thuật ngữ, định dạng, tri thức mới thì RAG hợp hơn [S01, Chương 3, Module 3.2][W74], LoRA đã gộp không thêm độ trễ [W65].
- Nguồn: [S01, Chương 3, Câu hỏi ôn tập], [S01, Chương 3, Module 3.2], [W95], [W84], [W76], [W74], [W65]

### S17 · K5 · CÔNG THỨC CHI PHÍ VÀ HOÀ VỐN
- Thông điệp: so chi phí trả theo token với chi phí cố định qua điểm hoà vốn Q*.
- Chữ trên slide:
  - API: trả theo triệu token vào và ra
  - Giá ra cao hơn giá vào, gồm cả thinking tokens
  - Cục bộ: khấu hao máy, điện, vận hành
  - Q*: số yêu cầu mỗi tháng hai bên tốn ngang nhau
- Hình: CONG-THUC — ba công thức ở mục 3.5, chép nguyên văn, đặt cạnh nhau như bài giảng: `C_{API} = \frac{T_{vào} \cdot p_{vào} + T_{ra} \cdot p_{ra}}{10^6}`, `C_{cb} = \frac{G_{máy}}{n_{kh}} + P \cdot h \cdot d \cdot g_{điện} + C_{vh}`, `Q^{*} = \frac{C_{cb}}{c_{yc}}` (kiểm tra bằng mắt dấu tiếng Việt trong chỉ số dưới)
- Ghi chú người nói: Giải thích ký hiệu theo đoạn "Trong đó" của mục 3.5; giá mỗi 1M token theo trang giá [W95]. Đây là mô hình chi phí giản lược của giảng viên: chưa tính phục vụ đồng thời, dự phòng, chênh lệch chất lượng. Nếu bật chế độ suy nghĩ, T_ra phải cộng cả token suy nghĩ [W95]. Khi không phương án nào bị loại bởi ràng buộc cứng, so bằng điểm có trọng số S_j = Σ w_i s_ij (khung của giảng viên), điểm phải có căn cứ.
- Nguồn: [W95]

### S18 · K5 · VÍ DỤ 4: API HAY MÁY CỤC BỘ
- Thông điệp: "API rẻ hay đắt" phụ thuộc mô hình được chọn và tải.
- Chữ trên slide:
  - 2.000 yêu cầu/ngày, 1.500 token vào, 300 token ra
  - Flash-Lite rẻ hơn máy cục bộ khoảng một nửa
  - Flash đắt gần gấp ba máy cục bộ
  - Hoà vốn: khoảng 4.091 và 682 yêu cầu/ngày
  - Ở 40 token/s: 4,17 giờ sinh mỗi ngày
- Hình: BIEU-DO — biểu đồ cột chi phí tháng (USD) của Ví dụ 4: Gemini 3.1 Flash-Lite 36,30; máy cục bộ (B) 74,26; Gemini 3.5 Flash 217,80; nhãn "số liệu giả định; giá theo bản lưu đệm không rõ ngày của trang giá Gemini API [W95]"
- Ghi chú người nói: Công ty bán lẻ ở TP. Hồ Chí Minh là giả lập; giá máy 60 triệu VND, 400 W, giá điện, tỉ giá và tốc độ 40 token/s đều là giả định, tốc độ phải đo ở lab. Giá ra cao gấp 6 lần giá vào nên 66 triệu token vào chỉ chiếm 45% chi phí của Flash-Lite [W95]. Chưa tính công vận hành, thinking tokens, chênh lệch chất lượng và điều khoản dữ liệu. Theo cặp trả lời "khi nào cục bộ rẻ hơn?". Giảng viên phải kiểm lại giá trên trang giá trước buổi học và sửa biểu đồ nếu giá đổi.
- Nguồn: bài giảng Ví dụ 4; [W95], [S01, Chương 3, Câu hỏi ôn tập]

### S19 · K5 · RÀNG BUỘC CỨNG TRƯỚC, ĐIỂM SAU
- Thông điệp: kiểm tra dữ liệu có được rời hạ tầng nội bộ hay không trước khi so chi phí.
- Chữ trên slide:
  - Dữ liệu không được rời nội bộ: loại API
  - Phần cứng phải chạy nổi mô hình đủ tốt
  - Sai thuật ngữ, định dạng: chọn LoRA/QLoRA
  - Thiếu tri thức thay đổi thường xuyên: thêm RAG
- Hình: SO-DO — khối mermaid thứ hai ở mục 3.5 (flowchart TD), nhãn chép nguyên văn, giữ nguyên nhãn trên các mũi tên ("Không", "Có, theo điều khoản gói trả phí", "Có", "Không: sai thuật ngữ, định dạng", "Không: thiếu tri thức nội bộ, thay đổi thường xuyên"); 3 nút hình thoi là ba câu hỏi
- Ghi chú người nói: Căn cứ pháp lý cho nút đầu: theo Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15, dùng nền tảng ở nước ngoài để xử lý dữ liệu cá nhân thu thập tại Việt Nam là chuyển dữ liệu xuyên biên giới, phải lập hồ sơ đánh giá tác động theo Điều 20 [W150, tr.24–25]; trình bày đầy đủ ở Tuần 15, mục 3.3. Vì vậy với phương án gửi dữ liệu khách hàng tới API ở nước ngoài, phải xét Điều 20 trước khi so chi phí. Quy định riêng của ngành tài chính chưa được trình bày trong học phần.
- Nguồn: bài giảng mục 3.5; [W150]

### S20 · K5 · VÍ DỤ 6: TỔ CHỨC TÀI CHÍNH
- Thông điệp: ràng buộc cứng thắng điểm có trọng số; triển khai đường cơ sở trước, fine-tune khi cần.
- Chữ trên slide:
  - Dữ liệu không rời nội bộ: loại (A) ngay
  - (B) 7B Q4_K_M, ngữ cảnh 8192: khoảng 5,15 GB
  - 500 token ở 40 token/s mất 12,5 s
  - Bắt đầu (B); sang (C) khi (B) sai thuật ngữ
- Hình: BANG — bảng điểm có trọng số của Ví dụ 6, đủ 3 hàng, giữ 4 cột Phương án | Bảo mật | $S_j$ | Ghi chú, chép nguyên văn; dưới bảng ghi "trọng số và điểm minh hoạ do giảng viên gán, không phải số đo"
- Ghi chú người nói: Tình huống cải biên câu tự luận 2 Chương 3 [S01, Chương 3, Câu hỏi ôn tập], số liệu giả định. Điều khoản gói trả phí không đổi sự thật là dữ liệu vẫn gửi ra ngoài [W95]; chi phí (A) để tham khảo là 89,10 USD/tháng. Trọng số: bảo mật 0,4; chất lượng 0,3; chi phí 0,15; độ trễ 0,15, ví dụ (B) = 3,95; bản 4-bit có thể mất độ chính xác [W76], thuật ngữ là loại hành vi fine-tune ít dữ liệu dạy được [W74]. Nhóm 3 người làm bước 1–5 rồi so với dự đoán ở S03.
- Nguồn: bài giảng Ví dụ 6; [S01, Chương 3, Câu hỏi ôn tập], [S01, Chương 3, Module 3.2], [W95], [W76], [W74]

### S21 · K5 · NHỮNG HIỂU LẦM THƯỜNG GẶP
- Thông điệp: bốn hiểu lầm hay gặp về kích thước, bộ nhớ, chi phí và bảo mật.
- Chữ trên slide:
  - Q4_K_M không nặng đúng N × 4/8 byte
  - Ngữ cảnh tối đa làm KV cache phình to
  - Cục bộ không phải lúc nào cũng rẻ hơn
- Hình: BANG — 4 hàng của bảng mục 5 (Hiểu lầm | Thực tế), chép nguyên văn: "Tệp `Q4_K_M` nặng đúng $N \times 4/8$ byte"; "Đặt ngữ cảnh tối đa cho "chắc ăn""; "Chạy cục bộ luôn rẻ hơn API"; "Gói API trả phí đáp ứng yêu cầu "dữ liệu không rời nội bộ""; bỏ cột "Cách nhận biết"
- Ghi chú người nói: Nguồn từng hàng: [W75][W76]; [W96]; [W95]; Ví dụ 6. Các hàng còn lại nói miệng, nhất là: lượng tử hoá không ảnh hưởng chất lượng, GPU yếu thì không chạy được, đo một lần là đủ, dùng API gói miễn phí cho dữ liệu nội bộ. Các hiểu lầm về FastAPI để ở buổi thực hành.
- Nguồn: [W75], [W76], [W96], [W95]

### S22 · K5 · TÓM TẮT
- Thông điệp: 5 ý cần nhớ.
- Chữ trên slide:
  - GGUF: tensor và metadata; LM Studio chạy ngoại tuyến
  - Tệp ≈ N · b_hd / 8; Q4_K_M khoảng 4,9 bit
  - Bộ nhớ chạy = trọng số + KV cache + bộ đệm
  - Đo TTFT, tốc độ sinh; bỏ khởi động, báo trung vị
  - Ràng buộc cứng trước, rồi chi phí, độ trễ, chất lượng
- Hình: không
- Ghi chú người nói: Theo mục 6 bài giảng. Nhắc số liệu Qwen2.5-7B: F16 15,23 GB, Q4_K_M 4,68 GB, KV 57.344 byte/token [W79][W80].
- Nguồn: [S01, Chương 3, Module 3.2], [W75], [W76], [W87], [W95], [W96]

### S23 · K5 · KIỂM TRA NHANH VÀ QUIZ 4
- Thông điệp: 2 câu hỏi không chấm điểm, sau đó làm Quiz 4.
- Chữ trên slide:
  - 1. GGUF khác safetensors ở điểm nào?
  - 2. 120 token, TTFT 0,3 s, sinh 2,4 s: tốc độ sinh?
  - Quiz 4: 10 phút cuối buổi
- Hình: không
- Ghi chú người nói: Câu 1 và 4 của mục 7. Đáp án câu 2: tốc độ sinh 50,0 token/s; thời gian tới khi xong 2,7 s; thông lượng đầu–cuối 44,44 token/s vì tính cả TTFT [W87]. Đề Quiz 4 thuộc hạng mục ASM-A1, không chiếu trên slide này; nếu lớp chậm có thể chuyển Quiz 4 lên LMS ngoài giờ.
- Nguồn: bài giảng mục 7 và mục 9.

### S24 · K3 · THỰC HÀNH
- Thông điệp: chuyển sang buổi TH.
- Chữ trên slide:
  - Tiêu đề: THỰC HÀNH
  - Phụ đề: FastAPI bọc LLM và LAB-10
- Hình: không
- Ghi chú người nói: 20 phút đầu buổi TH dạy mục 3.6–3.7 và chạy Ví dụ 5 trực tiếp, mở /docs. Cấu hình phòng máy và phiên bản LM Studio cài được cho lớp chưa có nguồn (bài giảng ghi cần bổ sung tài liệu); nhóm không có LM Studio dùng số liệu thay thế theo hướng dẫn của giảng viên.
- Nguồn: bài giảng mục 9, buổi TH phút 0–20.

### S25 · K5 · FASTAPI: ENDPOINT VÀ PYDANTIC
- Thông điệp: khai báo BaseModel và Field là đủ để FastAPI kiểm tra đầu vào; lỗi LLM đổi thành mã 503.
- Chữ trên slide:
  - @app.post: hàm xử lý một đường dẫn, một phương thức
  - BaseModel + Field: dữ liệu sai tự trả 422
  - Kiểu trả về lọc dữ liệu đầu ra
  - Lỗi LLM: raise HTTPException(503), không return
  - Lời gọi chặn: khai báo def, không async def
- Hình: MA — 11 dòng của tệp dich_vu_llm.py ở Ví dụ 5 (lớp YeuCauHoi và hàm hoi, cắt sau dòng raise), chép nguyên văn:
  ```python
  class YeuCauHoi(BaseModel):                       # thân yêu cầu (request body)
      cau_hoi: str = Field(min_length=1, max_length=2000, description="Câu hỏi của người dùng")
      max_tokens: int = Field(default=256, ge=1, le=1024)
      temperature: float = Field(default=0.2, ge=0.0, le=2.0)
  @app.post("/v1/hoi")
  def hoi(yeu_cau: YeuCauHoi) -> TraLoi:            # def thường: lời gọi LLM là lời gọi chặn
      bat_dau = time.perf_counter()
      try:
          kq = GOI_LLM(yeu_cau.cau_hoi, yeu_cau.max_tokens, yeu_cau.temperature)
      except LLMKhongSanSang as e:
          raise HTTPException(status_code=503, detail=str(e))
  ```
- Ghi chú người nói: Giáo trình đặt RESTful API bằng FastAPI ở Module 4.3 [S01, Chương 4, Module 4.3]. Path operation decorator và tài liệu tự sinh ở /docs [W88]; thân yêu cầu Pydantic và ràng buộc Field [W89][W94]; kiểu trả về giúp kiểm tra và lọc đầu ra, quan trọng cho bảo mật [W90]; HTTPException phải raise [W91]; hàm def chạy trong threadpool nên không chặn máy chủ [W93]. Kết quả chạy Ví dụ 5: yêu cầu sai hai ràng buộc trả 422 với string_too_short và less_than_equal, câu hỏi làm LLM "sập" trả 503. Kiểm thử bằng TestClient không cần bật máy chủ [W92]; sinh viên gửi một yêu cầu sai ở /docs để xem 422.
- Nguồn: bài giảng Ví dụ 5; [S01, Chương 4, Module 4.3], [W88], [W89], [W90], [W91], [W92], [W93], [W94]

### S26 · K5 · BỌC LLM THÀNH DỊCH VỤ
- Thông điệp: giao diện HTTP cố định, phần gọi LLM đổi được giữa stub, LM Studio và API.
- Chữ trên slide:
  - Một chữ ký: goi(cau_hoi, max_tokens, temperature)
  - Stub để kiểm thử, LM Studio cục bộ, API thương mại
  - 200 hợp lệ, 422 sai dữ liệu, 503 LLM lỗi
  - Khoá API đọc từ biến môi trường
- Hình: SO-DO — khối mermaid ở mục 3.7, nhãn chép nguyên văn: "Client: web, Postman, bộ Evals" → (nhãn "POST /v1/hoi (JSON)") "FastAPI: kiểm tra bằng Pydantic" → "GOI_LLM(cau_hoi, max_tokens, temperature)" → ba nhánh "llm_gia_lap: stub, không gọi mạng (kiểm thử, phòng máy)", "LM Studio: /v1/chat/completions trên localhost (cục bộ)", "API thương mại, ví dụ Gemini qua google-genai (Tuần 6)"; mũi tên về Client có nhãn "TraLoi: tra_loi, mo_hinh, so_token_sinh, thoi_gian_s"
- Ghi chú người nói: Đây là thiết kế của học phần cho lab và đồ án. Stub trả lời xác định nên kiểm thử chạy trên mọi máy; đổi backend giúp chạy cùng bộ câu hỏi để so sánh đánh đổi, giám sát độ trễ, lỗi, chi phí token thuộc Module 4.3 [S01, Chương 4, Module 4.3]. LM Studio nói "ngôn ngữ OpenAI": /v1/chat/completions trả choices[0].message.content và usage.completion_tokens [W83][W87]. Thông điệp 503 chỉ ghi tên loại lỗi, không lộ chi tiết máy chủ; gọi GET vào endpoint chỉ có POST trả 405 (kết quả chạy, câu hỏi 7). Guardrails đầy đủ ở Tuần 14.
- Nguồn: bài giảng mục 3.7 và Ví dụ 5; [S01, Chương 4, Module 4.3], [W83], [W87], [W90]

### S27 · K5 · LAB-10: LLM CỤC BỘ VÀ DỊCH VỤ
- Thông điệp: lab chấm tự động hoàn toàn ngoại tuyến; LM Studio thật là phần tuỳ chọn.
- Chữ trên slide:
  - lab10.py, dich_vu.py: nhiệm vụ 1–4, 37 test tự động
  - Dịch vụ /health và /chat, kiểm thử bằng TestClient
  - test_cua_toi.py: ít nhất 3 test (200, 422, 503)
  - bao-cao.md: 5 câu, câu 3–4 phân tích đánh đổi
  - Chấm: A 6,0 (test), B 2,0 (mã), C 2,0 (báo cáo)
- Hình: không
- Ghi chú người nói: Không đưa lời giải lên slide. Máy chấm không có GPU, LM Studio, mạng hay khoá API; lời gọi tới "LM Studio" trong test đi qua transport giả. Không có máy chạy LM Studio thì dùng du_lieu/so_do_gia_lap.json cho câu 2 và ghi rõ "số liệu giả lập". Tự kiểm tra bằng `LAB_TARGET=starter python -m pytest tests/test_lab10.py -q`, mục tiêu 37/37; cách nộp và hạn nộp README ghi chưa chốt, giảng viên thông báo riêng. Bài về nhà: báo cáo đánh đổi 1 trang cho đề tài đồ án theo khung Ví dụ 6, nguyên liệu cho tiêu chí T5 của A3.
- Nguồn: lab-10/README.md mục 1, 2, 3, 5, 6; bài giảng mục 9 (bài về nhà).

### S28 · K6 · CẢM ƠN
- Thông điệp: kết thúc.
- Chữ trên slide: dùng nguyên slide cảm ơn của mẫu.
- Hình: không
- Ghi chú người nói: Nhắc mốc 1 đồ án A3 ở tuần 11 (nộp đề xuất kiến trúc). Chuẩn bị tuần 11: đọc trước Module 4.1 (RAG) [S01, Chương 4, Module 4.1]; làm câu ôn tập 2, 3, 5, 7, 9.
- Nguồn: bài giảng mục 9 (bài về nhà).
