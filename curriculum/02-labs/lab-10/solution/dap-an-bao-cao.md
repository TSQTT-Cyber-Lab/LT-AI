# Đáp án và hướng dẫn chấm báo cáo LAB-10 (dành cho giảng viên, không phát)

Mọi số dưới đây tính bằng `solution/lab10.py` (Python 3.13.18) trên số liệu của đề; số liệu giả định/giả lập giữ nguyên nhãn như trong đề. Câu 3–4 chấm theo lập luận; số chỉ để đối chiếu.

## Câu 1 (CLO4 · Bloom 3)
(a) $b_{\text{hd}} = 8 \times M / 494.032.768$ với $M$ tính bằng byte (1 MB $= 10^6$ byte, như bài giảng tuần 10 Ví dụ 1):

| Kiểu | MB [W82] | b hiệu dụng (0,5B) | Llama 3.1 8B [W76] |
|---|---|---|---|
| q2_k | 415 | 6,720 | 3,1593 |
| q3_k_m | 432 | 6,995 | — |
| q4_0 | 429 | 6,947 | — |
| q4_k_m | 491 | 7,951 | 4,8944 |
| q5_0 | 490 | 7,935 | — |
| q5_k_m | 522 | 8,453 | 5,7036 |
| q6_k | 650 | 10,526 | 6,5633 |
| q8_0 | 676 | 10,947 | 8,5008 |

(b) Ý cần có: bit hiệu dụng của mô hình 0,5B cao hơn bảng 8B ở mọi kiểu, lệch từ khoảng 2,4 bit (q8_0) tới khoảng 3,9 bit (q6_k), và không theo thứ tự đơn điệu (q4_0 < q3_k_m; q5_0 < q4_k_m). Giả thuyết: bảng embedding $151.936 \times 896 = 136.134.656$ tham số chiếm 27,6% mô hình [W72]; nếu một vài tensor lớn như vậy được lưu ở độ chính xác cao hơn kiểu gốc thì bit hiệu dụng của mô hình nhỏ tăng mạnh (giả thuyết của bài giảng tuần 10, Ví dụ 1, Nhận xét; kiểm chứng bằng trình xem metadata GGUF [W75]). Kết luận thực hành: với mô hình nhỏ, đọc kích thước tệp thật, không ước lượng bằng bit của bảng llama.cpp (ước lượng q4_k_m bằng 4,8944 bit cho 302 MB, thiếu khoảng 38%). Chấp nhận giả thuyết khác nếu có lập luận và nêu cách kiểm chứng; không chấp nhận khẳng định chắc chắn mà không kiểm chứng.

(c) $d_{head} = 896/14 = 64$; mỗi token $2 \times 24 \times 2 \times 64 \times 2 = 12.288$ byte. Ngữ cảnh 4.096: 50.331.648 byte (48 MiB); 8.192: 100.663.296 byte (96 MiB); 32.768: 402.653.184 byte (384 MiB). Lỗi thường gặp: chia `hidden_size` cho số head K/V (ra 448, sai gấp 7 lần).

(d) `chon_cau_hinh(..., 1.0, dem_gb=0.2)`: ở 4.096 và 8.192 cả 8 tệp đều vừa, xếp đầu là q8_0 (0,676 + 0,101 + 0,2 = 0,977 GB ở 8.192); ở 16.384 còn 6 tệp, đầu là q5_k_m (q8_0 và q6_k bị loại); ở 32.768 không tệp nào vừa (q2_k: 0,415 + 0,403 + 0,2 = 1,018 GB). Ý cần có: đánh đổi giữa bit cao hơn (thường ít mất độ chính xác hơn [W76]) và ngữ cảnh dài hơn; q8_0 ở 8.192 chỉ dư khoảng 23 MB nên rủi ro; bộ đệm 0,2 GB là ước lượng chưa có căn cứ nên phải chạy `lms load --estimate-only` với đúng `--context-length` trước khi nạp [W86]. Chấp nhận lựa chọn q8_0 ngữ cảnh 4.096, q4_k_m/q5_k_m ngữ cảnh 8.192–16.384, hoặc lựa chọn khác nếu số liệu và lý do khớp.

## Câu 2 (CLO4 · Bloom 3) — đáp án cho số liệu giả lập
Bỏ lần khởi động (lần 0), 5 lần còn lại:

| Cấu hình | Tệp | TTFT trung vị (s) | Tốc độ sinh trung vị (token/s) | Thông lượng đầu–cuối trung vị (token/s) | RAM/VRAM tăng thêm (GB, giả lập) |
|---|---|---|---|---|---|
| 1 | q4_k_m, `--gpu off` | 0,42 | 43,48 | 39,06 | 0,9 |
| 2 | q8_0, `--gpu off` | 0,48 | 31,75 | 29,15 | 1,2 |

Ý cần có:
- Lần khởi động của cả hai cấu hình có TTFT rất lớn (2,85 s; 3,40 s), phải bỏ.
- Cấu hình 1, lần 4 bất thường (TTFT 1,30 s, tốc độ 37,04 token/s). Trung bình TTFT của 5 lần là 0,594 s, trung vị 0,42 s không bị kéo theo. Nếu không bỏ lần khởi động: trung vị TTFT 0,43 s, tốc độ 43,24 token/s (cấu hình 1).
- Lần 3 của cấu hình 1 và lần 4 của cấu hình 2 dừng sớm (187 và 176 token): tốc độ tính theo từng lần nên vẫn so được; nếu chỉ chia 200 cho thời gian thì sai.
- So sánh (trên số giả lập): tệp q8_0 lớn hơn (676 so với 491 MB [W82]) và chậm hơn khoảng 27%; kết luận phải ghi "trên số liệu giả lập".
- Bài đo thật: chấm theo đúng quy trình (ghi cấu hình máy, `--context-length`, `--gpu`, bỏ lần khởi động, trung vị, định nghĩa chỉ số), không chấm theo giá trị.

## Câu 3 (CLO4 · Bloom 4)
Token/tháng: vào $800 \times 2.000 \times 30 = 48$ triệu; ra $800 \times 400 \times 30 = 9{,}6$ triệu. Máy cục bộ: $45.000.000/36 + 0{,}3 \times 12 \times 30 \times 3.000 = 1.250.000 + 324.000 = 1.574.000$ VND ≈ 60,54 USD/tháng; với vận hành 1.000.000 VND: 2.574.000 VND ≈ 99,00 USD.

| Mô hình [W95] | USD/tháng | USD/1.000 yêu cầu | Hoà vốn, chưa tính vận hành (yêu cầu/tháng; /ngày) | Hoà vốn, có vận hành |
|---|---|---|---|---|
| Gemini 2.5 Flash-Lite | 8,64 | 0,360 | 168.162; 5.605 | 275.000; 9.167 |
| Gemini 3.1 Flash-Lite | 26,40 | 1,100 | 55.035; 1.834 | 90.000; 3.000 |
| Gemini 3.5 Flash | 158,40 | 6,600 | 9.172; 306 | 15.000; 500 |

(c) Ở 43,48 token/s (trung vị giả lập cấu hình 1): $800 \times 400 / 43{,}48 / 3600 \approx 2{,}04$ giờ sinh/ngày; mỗi câu trả lời 400 token mất ít nhất khoảng 9,2 s chưa tính TTFT. Lưu ý: tốc độ này là của mô hình 0,5B trên số liệu giả lập; mô hình đủ chất lượng cho tư vấn tuyển sinh có thể lớn hơn và chậm hơn, phải đo.

(d) Ý cần có: ở tải 800 yêu cầu/ngày, hai mô hình Flash-Lite rẻ hơn máy cục bộ, còn Gemini 3.5 Flash đắt hơn (hoà vốn ở 306 yêu cầu/ngày); kết luận phụ thuộc mô hình API được chọn và có tính chi phí vận hành hay không (điểm hoà vốn với Flash-Lite 3.1 tăng từ 1.834 lên 3.000 yêu cầu/ngày). Giá ra gồm thinking tokens [W95]: nếu bật suy nghĩ thì $T_{ra}$ tăng, chi phí API tăng, điểm hoà vốn giảm. Tải tập trung theo mùa: chi phí API biến đổi theo token hợp với tải theo mùa, còn máy cục bộ là chi phí cố định cả năm và có nguy cơ xếp hàng ở cao điểm (giờ sinh/ngày chỉ là trung bình). Dữ liệu tuyển sinh công khai nên ràng buộc bảo mật mềm, nhưng tránh gói miễn phí nếu câu hỏi chứa thông tin cá nhân thí sinh [W95] (cùng hướng với câu ôn tập 9 của bài giảng). Giá phải kiểm lại. Chấm theo lập luận; trừ điểm nếu kết luận "cục bộ luôn rẻ hơn" hoặc "API luôn rẻ hơn" không kèm điều kiện.

## Câu 4 (CLO4 · Bloom 4)
Không có đáp án số duy nhất. Hướng dẫn chấm:
- (a) Ràng buộc cứng: (A) gửi dữ liệu cá nhân ra máy chủ ngoài nên bị loại **nếu** prompt chứa họ tên, số điện thoại; điều khoản gói trả phí không thay đổi việc dữ liệu rời hệ thống (bài giảng, Ví dụ 6, bước 1). Chấp nhận thiết kế giữ (A) cho phần câu hỏi chỉ dùng thông tin tour công khai, còn phần có dữ liệu khách chạy cục bộ (hoặc ẩn danh hoá trước khi gửi), nếu sinh viên nêu rủi ro còn lại. Bài nào tính điểm có trọng số cho (A) mà không xét ràng buộc cứng trước: tối đa mức Đạt cho câu này.
- (b) Trọng số phải giải thích bằng yêu cầu nghiệp vụ; mỗi điểm 1–5 phải có căn cứ (số liệu câu 1–3, bảng giá, điều khoản dữ liệu [W95], ngoại tuyến [W84], mất độ chính xác khi lượng tử hoá [W76]). Hàm phải được gọi với `loai` đúng.
- (c) Độ nhạy: nếu (C) hơn (B) $\Delta_{cl}$ điểm chất lượng và kém $\Delta_{cp}$ điểm chi phí, các trục khác bằng nhau, thì $S_C - S_B = w_{cl}\Delta_{cl} - w_{cp}\Delta_{cp}$; (C) xếp trên khi $w_{cl}/w_{cp} > \Delta_{cp}/\Delta_{cl}$. Ví dụ đối chiếu: trọng số bảo mật 0,35, chất lượng 0,30, chi phí 0,15, độ trễ 0,20; (B) = 5/3/4/3, (C) = 5/4/2/3 cho $S_B = S_C = 3{,}85$ (ngang nhau đúng vì $0{,}30 = 2 \times 0{,}15$); giảm trọng số chất lượng xuống 0,25 (chuyển 0,05 sang chi phí) thì (B) 3,90 > (C) 3,75. Chấp nhận phân tích độ nhạy bằng thử vài bộ trọng số nếu có kết luận về ngưỡng.
- (d) Kết luận có điều kiện, ví dụ: chọn (B) làm đường cơ sở, đo chất lượng giọng văn/thuật ngữ trên một tập câu hỏi kiểm tra, chỉ chuyển sang (C) khi (B) không đạt; thông tin tour thay đổi theo mùa đưa vào prompt hoặc RAG (Tuần 11), không fine-tune vào trọng số [S01, Chương 3, Module 3.2] (cùng khung với Ví dụ 6). Không yêu cầu trích điều luật.

## Câu 5 (CLO6 · Bloom 3)
(a) Đã chạy với `LLMGiaLap` của lời giải:

| Thân yêu cầu | Mã | `type` |
|---|---|---|
| `{"cau_hoi": "Học phí ngành TTNT?"}` | 200 | — |
| `{}` | 422 | `missing` (`loc` = `["body", "cau_hoi"]`) |
| `{"cau_hoi": "ok", "max_tokens": "100"}` | 200 | — (chuỗi "100" được chuyển thành số [W89]) |
| `{"cau_hoi": "ok", "temperature": 3}` | 422 | `less_than_equal` |
| `{"cau_hoi": "Máy chủ sập?"}` | 503 | `detail` = "Máy chủ LLM không phản hồi" |

(b) `httpx.Client.post` là lời gọi chặn không dùng `await`; FastAPI chạy hàm `def` trong threadpool rồi await, nên máy chủ vẫn phục vụ yêu cầu khác; viết `async def` mà gọi hàm chặn sẽ chặn vòng sự kiện [W93]. Bộ test không cần LM Studio vì `TestClient` gửi yêu cầu vào ứng dụng mà không bật máy chủ [W92], LLM được thay bằng đối tượng giả truyền vào `tao_ung_dung`, và lời gọi HTTP của `LMStudioClient` đi qua `httpx.MockTransport` [W160].

(c) Ý cần có: một lớp mới (ví dụ `GeminiClient`) có cùng phương thức `goi(cau_hoi, max_tokens, temperature) -> {"text", "completion_tokens", "model"}`, đổi lỗi của SDK thành `LLMKhongSanSang`; chọn backend qua biến môi trường (`chon_backend`); khoá API đọc từ biến môi trường, không viết vào mã; `/chat`, `YeuCauHoi`, `TraLoi` và mã 422/503 giữ nguyên, nên một bộ câu hỏi (bộ Evals Tuần 12) chạy được qua cả ba backend [S01, Chương 4, Module 4.3][W83]. Chấm theo thiết kế, không yêu cầu mã chạy được.
