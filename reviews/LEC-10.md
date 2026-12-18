# Phản biện LEC-10 — lần 3
VERDICT: PASS
Điểm: chính xác 5/5 · căn chỉnh 5/5 · sư phạm 5/5 · đánh giá 5/5 · hình thức 5/5

Phạm vi lượt 3: `diff /tmp/tuan-10.lec10r3.bak curriculum/01-lectures/tuan-10.md` (4 vùng sửa: dòng 98, 111, 147–149, 289 — dòng 288 cũ dời xuống 289 do khối mã thêm một dòng). Mở lại W96 bằng WebFetch ngày 2026-12-18; đối chiếu ghi chú W87 trong `sources/registry.json` và nội dung W87 đã mở ở lượt 2.

`python scripts/verify.py LEC-10`: PASS, 0 lỗi, 1 cảnh báo (3 đánh dấu `[Cần bổ sung…]`, không đổi, hợp lệ, chờ giảng viên).

## Kiểm tra các ý của lượt 2
- **Blocking 1 (mục 3.3, dòng 98, bigcode/octocoder) — ĐÃ SỬA, đúng W96.** Câu mới: "nếu mỗi head có K/V riêng thì ở 16.000 token KV cache cần khoảng 15 GB ở float16; vì mô hình này thực tế dùng Multi-Query Attention (MQA, một cặp K/V chung cho mọi head), con số giảm xuống dưới 400 MB [W96]". W96 ghi nguyên văn phép tính `2 * 16_000 * config.n_layer * config.n_head * config.n_embd // config.n_head` = 7.864.320.000, "around 15 GB" ở float16 cho độ dài "hypothetical" 16000; "the checkpoint used in this notebook - `bigcode/octocoder` - makes use of MQA"; "reduce the required memory consumption from 15 GB to less than 400 MB at an input sequence length of 16000". Khớp cả ba ý (giả định đủ mọi head, MQA, dưới 400 MB). Câu nối "ví dụ cùng chiều với Ví dụ 2: chia sẻ K/V (MQA, GQA) làm KV cache nhỏ đi nhiều lần" đúng và không còn gán sai GQA/không-GQA cho octocoder.
- **Non-blocking 1 (stats, endpoint /v1) — ĐÃ SỬA.** Chú thích dòng 147 nay viết "khối stats là phần mở rộng của REST API riêng của LM Studio [W87]" — sát nguồn (W87: REST API riêng "in addition to OpenAI-compatible endpoints", có "enhanced stats"). Thông báo lỗi dòng 148–149 nêu rõ `/api/v0/chat/completions` so với "endpoint tương thích OpenAI `/v1/chat/completions`". Dòng 111 thêm chú thích phân biệt REST API v1 riêng của LM Studio với endpoint `/v1/...` tương thích OpenAI — đúng như góp ý, không thêm khẳng định mới ngoài nguồn. Khối mã vẫn ghi "chưa chạy"; chuỗi Python ghép hai dòng hợp lệ cú pháp.
- **Non-blocking 2 (Ví dụ 1, dòng 289) — ĐÃ SỬA.** $4{,}920 - 4{,}8944 = 0{,}0256 \approx 0{,}026$; khớp. Câu "không quá khoảng 0,03 bit" và khoảng 0,007–0,016 vẫn đúng.

Không phát hiện lỗi mới trong các vùng sửa; phần còn lại của bài không đổi so với bản đã kiểm ở lượt 1–2.

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
Không có góp ý mới. Ghi chú registry W96 có thể bổ sung ý "octocoder dùng MQA; 15 GB là phép tính đủ mọi head, thực tế < 400 MB" cho khớp bài (việc của maker/curator, không ảnh hưởng PASS).

## Câu hỏi cho giảng viên (cần con người quyết)
Giữ nguyên bốn câu hỏi của lượt 1 (phòng máy/LM Studio cho tiêu chí 3 của S01; văn bản pháp lý về dữ liệu cá nhân; xác nhận giá Gemini và có tính thinking tokens hay không; vị trí Quiz 4).

---

## Lịch sử — phản biện lần 2 (giữ nguyên văn, trừ dòng kết luận)

### Phản biện LEC-10 — lần 2
Kết luận lần 2: REVISE
Điểm: chính xác 4/5 · căn chỉnh 5/5 · sư phạm 5/5 · đánh giá 5/5 · hình thức 5/5

Phạm vi lượt 2: `diff /tmp/tuan-10.bak curriculum/01-lectures/tuan-10.md` (10 vùng sửa: dòng 41, 79, 98, 147–148, 167, 182, 288, 404–405, 574, 643, 699); đối chiếu lại `curriculum/00-syllabus/de-cuong-chi-tiet.md` mục 7.3 (dòng 141–142); `sources/registry.json` (W78, W87, W95, W96). Mở trang gốc bằng WebFetch ngày 2026-12-18: W87 (bản lưu đệm 2026-12-17), W78 (bản lưu đệm 2026-12-11), W96. W95 không mở lại (lượt 1 đã xác nhận "including thinking tokens" trên bản lưu đệm cùng ngày).

`python scripts/verify.py LEC-10`: PASS, 0 lỗi, 1 cảnh báo (3 đánh dấu `[Cần bổ sung…]`, không đổi so với lượt 1, đều hợp lệ và chờ giảng viên).

## Kiểm tra các ý của lượt 1
- **Blocking 1 (Ví dụ 1, dòng 288) — ĐÃ SỬA.** Câu mới "lệch không quá khoảng 0,03 bit … lớn nhất ở Q4_K_M (≈ 0,025 bit), các kiểu còn lại lệch 0,007–0,016 bit". Tính lại từ cột "b hiệu dụng" của bảng kết quả (dòng 278–285) trừ bảng W76: F16 0,0105 · Q8_0 0,0102 · Q6_K 0,0067 · Q5_K_M 0,0154 · Q4_K_M 0,0256 · Q2_K 0,0157; theo số chưa làm tròn: 0,0100 · 0,0101 · 0,0070 · 0,0152 · 0,0254 · 0,0155. Khoảng 0,007–0,016 và giá trị lớn nhất ≈ 0,025 khớp bảng.
- **Blocking 2 (đáp án câu 10, dòng 643) — ĐÃ SỬA.** Dẫn "T4 'Đóng gói FastAPI/Docker chạy bằng một lệnh, mã nguồn, UX' (CLO6)" khớp nguyên văn dòng 141 đề cương mục 7.3; không còn T7; nêu rõ phần chạy nhiều backend chỉ là nguồn số liệu cho T5 (dòng 142, CLO4). Đúng.
- **N1 (dòng 41, `quant`) — ĐÃ SỬA, đúng nguồn.** W87: trong `model_info` của `/api/v0/chat/completions` và `/api/v0/completions` khoá là `quant`; `GET /api/v0/models` dùng `quantization` (ở cấp đối tượng mô hình). Khớp.
- **N2 (dòng 98, ví dụ 15 GB) — ĐÃ SỬA NHƯNG TẠO LỖI MỚI** (xem blocking 1 bên dưới).
- **N3 (thinking tokens: dòng 167, 182, 404–405, 574) — ĐÃ SỬA, đúng nguồn.** Khớp ghi chú W95 trong registry ("gồm thinking tokens"). Hướng ảnh hưởng ở dòng 404 ("chi phí API tăng, điểm hoà vốn giảm") đúng: $c_{yc}$ tăng thì $Q^{*}$ = chi phí cố định / $c_{yc}$ giảm. Không đổi số liệu nào đã tính.
- **N4 (dòng 699, giảm tải) — ĐÃ SỬA.** Ba phương án giảm tải ghi rõ là quyết định của giảng viên; hợp lý.
- **N5 (dòng 79, merge) — ĐÃ SỬA, đúng nguồn.** W78 ghi nguyên văn "(Optional) Merge: For split files, you need to merge them first with the command `llama-gguf-split`". Trích "(Optional) Merge" chính xác.
- **N6 (dòng 147–148, kiểm `stats`) — ĐÃ SỬA**, khối mã vẫn ghi "chưa chạy" nên không ảnh hưởng tuyên bố "đã chạy". Có một vấn đề trích dẫn nhỏ (xem non-blocking 1).

## Vấn đề bắt buộc sửa (blocking)
1. [Mục 3.3, dòng 98] Câu mới "Tài liệu Hugging Face minh hoạ cho mô hình `bigcode/octocoder` (dùng đủ mọi head, không GQA): ở 16.000 token, KV cache khoảng 15 GB ở float16 [W96]; đây là con số của riêng mô hình đó" **mô tả sai mô hình và sai nguồn**. — Bằng chứng: W96 mục 3.2 tính `2 * 16_000 * n_layer * n_head * n_embd // n_head` = 7.864.320.000 giá trị, "around 15 GB", tức là phép tính **giả định mỗi head có K/V riêng**; nhưng cùng trang, mục 3.2.2 ghi "the checkpoint used in this notebook - `bigcode/octocoder` - makes use of MQA" và "we could therefore reduce the required memory consumption from 15 GB to less than 400 MB at an input sequence length of 16000". Vậy octocoder **dùng MQA** (một cặp K/V chung — dạng chia sẻ còn mạnh hơn GQA), và 15 GB **không phải** KV cache thực của mô hình đó. Câu hiện tại dạy sinh viên một dữ kiện sai, lại đặt cạnh Ví dụ 2 về GQA. — Đề xuất: "Tài liệu Hugging Face minh hoạ với `bigcode/octocoder`: nếu mỗi head có K/V riêng, ở 16.000 token KV cache khoảng 15 GB ở float16; vì mô hình này thực tế dùng MQA (một cặp K/V chung cho mọi head), con số giảm xuống dưới 400 MB [W96]." Có thể nối với Ví dụ 2 (GQA giảm 7 lần) như một ví dụ cùng chiều.

## Góp ý nên sửa (non-blocking)
1. [Mục 3.4, dòng 147, chú thích mã] "endpoint /v1/... không trả khối stats [W87]" — W87 không nói gì về các endpoint `/v1/...`; trang chỉ ghi "LM Studio now has its own REST API, in addition to OpenAI-compatible endpoints" và "The REST API includes enhanced stats such as Token / Second and Time To First Token (TTFT)". Nên viết lại sát nguồn, ví dụ "khối stats là phần mở rộng của REST API v0, không thuộc endpoint tương thích OpenAI [W87]", hoặc bỏ mã trích dẫn khỏi phần "không trả". Lưu ý thêm: W87 khuyên "the v1 API for new projects" — đó là REST API v1 riêng của LM Studio, khác endpoint `/v1/...` tương thích OpenAI; thông báo lỗi ở dòng 148 nên nói rõ "endpoint tương thích OpenAI `/v1/chat/completions`" để sinh viên không nhầm hai thứ cùng tên v1.
2. [Ví dụ 1, dòng 288] Biểu thức "$4{,}920 - 4{,}8944 \approx 0{,}025$" cho kết quả 0,0256 (làm tròn 0,026); con số 0,025 đến từ giá trị chưa làm tròn 4,9198. Không sai về thực chất; có thể viết "$\approx 0{,}026$" hoặc dùng 4,9198 cho khớp.

## Câu hỏi cho giảng viên (cần con người quyết)
Giữ nguyên bốn câu hỏi của lượt 1 (phòng máy/LM Studio cho tiêu chí 3 của S01; văn bản pháp lý về dữ liệu cá nhân; xác nhận giá Gemini và có tính thinking tokens hay không; vị trí Quiz 4).

---

## Lịch sử — phản biện lần 1 (giữ nguyên văn)

### Phản biện LEC-10 — lần 1
Kết luận lần 1: REVISE
Điểm: chính xác 4/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 5/5

Phạm vi kiểm tra: `curriculum/01-lectures/tuan-10.md` (727 dòng, ~70.800 ký tự); `curriculum/00-syllabus/clo.json` (CLO4, CLO6, tuần 10); `curriculum/00-syllabus/de-cuong-chi-tiet.md` (mục 5 dòng tuần 10–11 và 14, mục 5.1, mục 6 ma trận CLO–đánh giá, mục 7.1 A1/A2, mục 7.3 rubric A3 T1a–T6, điểm xác nhận 1–5); `templates/lecture.md`; bài giảng tuần 6 (mục 3.5, 3.6), tuần 7 (mô hình `Qwen/Qwen2.5-0.5B-Instruct`), tuần 9 (mục 3.4 công thức $M \approx N \cdot b/8$ và 4,127 bit, mục 3.6 `merge_and_unload`, Ví dụ 2 494.032.768 tham số); `sources/registry.json` (S01, W52, W65, W71–W96); `sources/md/S01-giao-trinh-lap-trinh-ai.md` (dòng 238, 243, 279–289, 294, 300, 307, 336–338, 401).

Nguồn mở trang gốc bằng WebFetch ngày 2026-12-18 (18 nguồn): W75, W76, W77, W78, W79, W80, W82, W83, W84, W85, W86, W87, W90, W91, W92, W93, W95, W96. Không mở lại W52, W65, W71–W74 (đã đối chiếu ở phản biện LEC-06, LEC-09), W81, W88, W89, W94.

Môi trường chạy lại: Python 3.13.18, FastAPI 0.168.3, Pydantic 2.13.5, httpx 0.29.0, Starlette 1.7.0 (khớp ghi chú đầu bài). Trích nguyên văn 9 khối `python` từ bài, chạy lại 8 khối đánh dấu "đã chạy" (Ví dụ 1, 2, 4; `dich_vu_llm.py` + `thu_dich_vu.py`; `lmstudio_backend.py` + `thu_backend.py` gồm cả tình huống ConnectError thật và MockTransport; mã kiểm đáp án câu 2–5): **cả 8 khớp từng ký tự** với phần "kết quả chép nguyên văn". Khối đo tốc độ ở mục 3.4 ghi rõ "chưa chạy" (cần LM Studio) — chấp nhận. Chạy thêm câu 7 trên `dich_vu_llm.py`: (a) 422 `temperature`/`less_than_equal`; (b) 422 `cau_hoi`/`missing`; (c) 200 (chuỗi "100" được chuyển thành int); (d) 503; (e) 405 `Method Not Allowed` — khớp đáp án.

Tính lại độc lập bằng Python:
- GGUF Qwen2.5-7B (N = 7,61e9, kích thước tệp W79): bit hiệu dụng F16 16,0105 · Q8_0 8,5109 · Q6_K 6,5703 · Q5_K_M 5,7188 · Q4_K_M 4,9198 · Q2_K 3,1748; ước lượng theo bit danh nghĩa 15,22/6,24/5,23/4,28/2,50 GB; sai số −0,1/−0,1/−3,8/−8,5/−17,3%. Đúng. Chênh lệch so với bảng Llama 3.1 8B (W76): 0,010 · 0,010 · 0,007 · 0,015 · **0,025** · 0,016 (xem B1).
- Qwen2.5-0.5B q4_k_m: 494.032.768 × 4,8944 / 8 = 302,2 MB, thiếu 38,4% so với 491 MB; bit hiệu dụng 7,95; embedding 136.134.656 = 27,6%. Đúng.
- KV cache Qwen2.5-7B (W80: 28 lớp, 28 head Q, 4 head KV, hidden 3584): 57.344 byte/token; 0,23 / 0,47 / 1,88 GB ở 4.096 / 8.192 / 32.768; không GQA 1,64 / 3,29 / 13,15 GB; tiết kiệm 1,65 GB khi giảm ngữ cảnh. 0,5B: 12.288 byte/token, 384 MiB ở 32.768, 48 MiB ở 4.096. Đúng.
- Tốc độ LM Studio (W87): 9/0,156 = 57,69 (khớp trường `tokens_per_second`); 53/0,954 = 55,56 và 53/1,065 = 49,77 ≠ 51,437 (bài nêu đúng là không khớp). Ví dụ 3: 48,78/51,28/50,00/45,45/52,63, trung vị 50,00; TTFT trung vị 0,50, trung bình 0,588. Câu 4: 50,0 và 44,44. Đúng.
- Chi phí (Ví dụ 4): 66 + 13,2 triệu token/tháng; A1 36,30 USD, A2 217,80 USD; cục bộ 1.930.667 VND ≈ 74,26 USD; hoà vốn 90.008 và 15.001 yêu cầu/tháng (4.091 và 682/ngày); 4,17 giờ sinh/ngày; tỉ trọng token vào 45%; A1/B = 0,49, A2/B = 2,93 ("rẻ hơn khoảng một nửa", "đắt gần gấp ba" đúng). Ví dụ 6: 39,6 + 3,3 triệu token, 89,10 USD; KV 0,37 GB ở 6.500 token; 5,15 GB ở 8.192; 12,5 s; điểm có trọng số 3,10 / 3,95 / 4,10. Câu 5: 90,75 và 544,50 USD, 10,42 giờ. Câu 2: 10,66 và 7,95 GB. Đúng.
- Giá Gemini [W95]: trang giá mở ngày 2026-12-18 (công cụ trả bản lưu đệm, `retrieved_at` không rõ; trang không ghi ngày cập nhật) vẫn ghi Standard/paid: Gemini 3.5 Flash 1,50 USD vào, 9,00 USD ra mỗi 1M token (giá ra **gồm thinking tokens**); Gemini 3.1 Flash-Lite 0,25 (văn bản/ảnh/video) và 1,50; free tier "Used to improve our products" = Yes, paid = No. Số liệu trong bài vẫn khớp; cảnh báo "giảng viên kiểm lại giá" vẫn cần giữ (xem N3).

`python scripts/verify.py LEC-10`: PASS, 0 lỗi, 1 cảnh báo (3 đánh dấu `[Cần bổ sung…]`: cấu hình phòng máy/LM Studio cho tiêu chí 3 của S01; văn bản pháp lý Việt Nam về dữ liệu cá nhân; bộ số đo tham chiếu của giảng viên — cả ba hợp lệ, cần giảng viên).

Đối chiếu trích dẫn (14 trích dẫn, ưu tiên W75–W96):
1. [W75] (dòng 40, 60–69): "a binary format that is optimized for quick loading and saving of models", do @ggerganov phát triển, chứa tensor + metadata chuẩn hoá (khác safetensors); bpw Q6_K 6,5625, Q5_K 5,5, Q4_K 4,5, Q2_K 2,625; Q8_0 không ghi bpw, khối 32 trọng số. Khớp (cột "không ghi" của Q8_0 đúng).
2. [W76] (dòng 55, 58, 62–69, 79, 84): bảng Llama 3.1 8B F16 16,0005 · Q8_0 8,5008 · Q6_K 6,5633 · Q5_K_M 5,7036 · Q4_K_M 4,8944 · Q2_K 3,1593 (GiB); 8B 32,1 → 4,9 GB, 70B 280,9 → 43,1 GB; giảm độ chính xác trọng số, đo bằng ppl/KL divergence, giảm mất mát bằng imatrix; "fully loaded into memory", cần đủ RAM. Khớp. Lệnh mẫu trong README là `llama-quantize gemma-4-E2B-it-bf16.gguf gemma-4-E2B-it-Q4_K_M.gguf Q4_K_M`; bài viết dạng tổng quát `<tệp-bf16>` — chấp nhận.
3. [W77] (dòng 39, 102): mục tiêu suy luận "with minimal setup", lượng tử hoá 1,5/2/3/4/5/6/8-bit, "CPU+GPU hybrid inference to partially accelerate models larger than the total VRAM capacity". Khớp.
4. [W78] (dòng 79, 102, 250, 330): 7,61B tham số, 28 lớp, 28/4 head, ngữ cảnh 32.768; `llama-gguf-split --merge` (model card ghi bước gộp là tuỳ chọn, bài ghi "phải ghép … trước khi dùng" — xem N5); lệnh `llama-cli … -ngl 80`. Khớp.
5. [W79] (dòng 250): danh sách tệp và kích thước khớp từng số (fp16 4 phần, q8_0 3 phần gồm 176 MB, q4_k_m 3,99 GB + 690 MB, q2_k 3,02 GB…).
6. [W80] (dòng 295): hidden 3584, 28 lớp, 28 head, 4 head KV, max_position_embeddings 32768. Khớp.
7. [W82] (dòng 292, 332, 692): q4_k_m 491 MB tại commit df5bf01. Khớp.
8. [W83] (dòng 110, 244): `GET /v1/models`, `POST /v1/chat/completions`, `/v1/embeddings`, `/v1/completions`, `/v1/responses`; `base_url="http://localhost:1234/v1"`, đổi "base URL" để dùng lại client OpenAI. Khớp (trang có thể liệt kê thêm endpoint; bài liệt kê tập con, không sai).
9. [W84] (dòng 41, 166): chạy ngoại tuyến khi đã có mô hình; "Nothing you enter into LM Studio when chatting with LLMs leaves your device"; tìm/tải mô hình, runtime, cập nhật cần mạng. Khớp.
10. [W85] (dòng 43, 295): Windows x64 cần AVX2, ≥16 GB RAM, ≥4 GB VRAM khuyến nghị; macOS Apple Silicon, 16 GB+. Khớp.
11. [W86] (dòng 100, 102, 109, 127): `--gpu` 0–1/off/max; `--context-length`; `--identifier`; `--ttl`; `--estimate-only` in ước lượng bộ nhớ rồi thoát, tính ngữ cảnh, flash attention, mô hình thị giác, phản ánh `--context-length`/`--gpu`. Khớp.
12. [W87] (dòng 41, 111, 123, 337): ví dụ completions 9 token / 0,156 s / TTFT 0,299 / 57,69; chat 53 token / TTFT 0,111 / 0,954 s / 51,437; `usage`, `stats`, `runtime` llama.cpp; khuyến nghị v1 cho dự án mới. Khớp, trừ tên khoá ở N1.
13. [W90], [W91], [W92], [W93] (dòng 211–219, 603–607, 638): response model kiểm tra, JSON Schema, tuần tự hoá, "limit and filter … particularly important for security", dữ liệu trả về sai → lỗi máy chủ; `raise` không `return`, dừng xử lý ngay, `detail` là giá trị bất kỳ chuyển được sang JSON, `RequestValidationError` có trình xử lý mặc định, ví dụ ghi đè trả 422 với `loc/msg/type`; `TestClient` cần httpx, hàm test là `def`, tên `test_`; `def` khi thư viện không hỗ trợ `await`, "If you just don't know, use normal `def`", hàm `def` "run in an external threadpool that is then awaited". Khớp.
14. [W96] (dòng 90, 92, 98, 104, 334): 2X GB ở bf16/fp16, 4X GB ở fp32; đầu vào < 1024 token bộ nhớ chủ yếu do trọng số; số giá trị KV = 2 × độ dài × số head × head_dim × số lớp; GQA dùng `n < n_head` cặp K/V giữ "almost all of the memory and speed gains"; băng thông nạp lại KV là nút thắt. Khớp; ví dụ 15 GB xem N2.
15. [S01] (dòng 36, 43, 161, 207, 344): Module 3.2 Local LLM (LM Studio, GGUF, VRAM/RAM, tokens/s) khớp dòng 243; tiêu chí 3 "Đánh giá Local LLM" 2,5 điểm khớp dòng 307; trắc nghiệm câu 4 đáp án C (RAM/VRAM/GPU) khớp dòng 279–289; tự luận câu 2 tổ chức tài chính khớp dòng 294; Module 4.3 FastAPI/Flask, Docker, giám sát độ trễ/lỗi/chi phí token, streaming khớp dòng 336–338; đồ án "Đóng gói backend bằng FastAPI và Docker" khớp dòng 401.

Tính liên tục: các tham chiếu ngược tới Tuần 6 (Pydantic `BaseModel`/`Field`/`ValidationError`, mã `missing`, `client.models.generate_content`), Tuần 7 (`Qwen/Qwen2.5-0.5B-Instruct`), Tuần 9 (công thức $M \approx N b/8$, 4,5 và 4,127 bit, `merge_and_unload`, 494.032.768 tham số, khung Hiệu năng – Chi phí – Độ phức tạp) đều có trong các bài tương ứng. Tham chiếu tới A2 `mock_llm`, mốc đồ án 1 Tuần 11, Quiz 4 tuần 10, Docker/Guardrails Tuần 14, Evals Tuần 12 khớp đề cương. Phân định QLoRA (huấn luyện) và GGUF (suy luận) ở mục 3.2 nối mạch tốt với Tuần 9.

Căn chỉnh: tuần 10 gắn CLO4 (Bloom 4) và CLO6 (Bloom 6) đúng clo.json; ba chủ đề đề cương tuần 10 đều được phủ; hoạt động "phân tích tình huống tổ chức tài chính (cải biên từ S01)" = Ví dụ 6, "lab chạy LLM cục bộ và bọc thành endpoint" = buổi TH, bài về nhà "báo cáo đánh đổi 1 trang" khớp. CLO4 mức 4 có Ví dụ 4, 6, câu 5, 9; CLO6 có mục tiêu Bloom 3 (FastAPI) và Bloom 6 (câu 10, thiết kế lớp bọc) — hợp lý cho tuần mở đầu CLO6.

## Vấn đề bắt buộc sửa (blocking)
1. [Mục 4, Ví dụ 1, dòng 286] Câu "Bit hiệu dụng của Qwen2.5-7B lệch dưới 0,02 bit ở mọi kiểu" sai với chính số liệu của bài — Q4_K_M: 4,920 (bảng kết quả dòng 282) − 4,8944 [W76] = 0,0256 > 0,02 (tính lại chính xác: 4,9198 − 4,8944 = 0,0254); các kiểu khác lệch 0,007–0,016. — Đề xuất: sửa thành "lệch không quá khoảng 0,03 bit ở mọi kiểu (lớn nhất ở Q4_K_M, 0,025 bit)" hoặc nêu từng chênh lệch.
2. [Mục 7, đáp án câu 10, dòng 640] "chấm theo rubric T5/T7 của đồ án (đề cương, mục 7.3)" — rubric A3 ở mục 7.3 đề cương chỉ có T1a, T1b, T2, T3, T4, T5, T6; **không có T7**. Câu 10 là thiết kế giao diện dịch vụ FastAPI và cơ chế chọn backend, ứng với T4 "Đóng gói FastAPI/Docker chạy bằng một lệnh, mã nguồn, UX" (CLO6), không phải T5 (báo cáo đánh đổi, CLO4). Đáp án trỏ tới tiêu chí không tồn tại làm lệch căn cứ chấm. — Đề xuất: đổi thành "rubric T4 (phần FastAPI) của đồ án (đề cương, mục 7.3)", bỏ T7; nếu muốn nối với T5 thì nói rõ chỉ phần "chạy một bộ câu hỏi qua nhiều backend để lấy số liệu cho báo cáo đánh đổi".

## Góp ý nên sửa (non-blocking)
1. [Mục 3.1, dòng 41] Bài viết `model_info` có "`quantization` là `Q4_K_M`" [W87]. Trong các ví dụ phản hồi `/api/v0/chat/completions` và `/api/v0/completions` của W87, khoá trong `model_info` là **`quant`** (`"quant": "Q4_K_M"`); khoá `quantization` chỉ xuất hiện ở phản hồi `GET /api/v0/models`. Vì để trong định dạng mã, sinh viên sẽ hiểu là tên trường. Nên sửa thành `quant`.
2. [Mục 3.3, dòng 98] Ví dụ "16.000 token … khoảng 15 GB ở float16" của W96 tính cho mô hình `bigcode/octocoder` (dùng đủ mọi head). Nên ghi tên mô hình để sinh viên không hiểu đây là con số chung cho mọi LLM, nhất là khi ngay sau đó Ví dụ 2 cho Qwen2.5-7B chỉ 1,88 GB ở 32.768 token.
3. [Ví dụ 4, Ví dụ 6, bảng 3.5] Trang giá W95 ghi giá ra "including thinking tokens". Với Gemini 3.5 Flash/3.1 Flash-Lite, nếu bật suy nghĩ thì số token ra bị tính phí có thể lớn hơn 300 (hoặc 500) token hiển thị, làm chi phí API và điểm hoà vốn thay đổi. Nên thêm một dòng giả định ("giả định không tính thinking tokens hoặc đặt mức suy nghĩ thấp nhất; nếu có, cộng vào $T_{ra}$") và nhắc trong mục "Phần chưa tính". Cảnh báo giảng viên kiểm lại giá vẫn cần giữ vì trang giá không ghi ngày cập nhật (bản lưu đệm ngày 2026-12-18 vẫn trùng số trong bài).
4. [Mục 9, buổi lý thuyết] 85 phút cho mục 3.1–3.5 cộng Ví dụ 1, 2, 3, 4, 6 (bài dài ~70.800 ký tự) là rất dày, chưa kể Quiz 4. Nên ghi phương án giảm tải (ví dụ chuyển Ví dụ 3 sang đầu buổi TH cùng phiếu đo, hoặc giao phần GQA/so sánh 28 head KV ở Ví dụ 2 thành tự đọc), tương tự cách đề cương mục 5.1 làm với tuần 13–14.
5. [Mục 3.2, dòng 79] "phải ghép bằng `llama-gguf-split --merge` trước khi dùng với llama.cpp" [W78] — model card Qwen ghi bước gộp là tuỳ chọn (llama.cpp có thể nạp trực tiếp tệp `-00001-of-0000n`). Nên đổi "phải" thành "có thể" hoặc diễn đạt theo đúng model card.
6. [Mục 3.4, khối mã đo] Nên kiểm tra `d.get("stats")` trước khi đọc và báo lỗi rõ khi gọi nhầm endpoint `/v1/...` (không có `stats`), vì W87 khuyên v1 cho dự án mới và sinh viên dễ nhầm hai họ endpoint.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Phòng máy có cài được LM Studio không, cấu hình RAM/GPU/VRAM ra sao? Nếu không, thầy chốt phương án nào cho tiêu chí 3 "Đánh giá Local LLM" của S01: máy cá nhân của sinh viên hay bộ số đo tham chiếu do thầy đo trước (đánh dấu `[Cần bổ sung…]` dòng 158 và 694; liên quan điểm xác nhận 4 của đề cương).
2. Thầy cung cấp văn bản pháp lý Việt Nam về bảo vệ dữ liệu cá nhân và chuyển dữ liệu ra nước ngoài (đánh dấu dòng 204) để nêu điều khoản cụ thể cho tình huống tổ chức tài chính, hay để phần này sang Tuần 15 (khung pháp lý)?
3. Trước buổi học, thầy xác nhận lại giá Gemini trên trang giá chính thức và quyết định có tính thinking tokens vào Ví dụ 4, 6 hay không.
4. Quiz 4 giới hạn 10 phút trong buổi lý thuyết có giữ nguyên không, hay chuyển sang LMS ngoài giờ để giảm tải buổi lý thuyết?
