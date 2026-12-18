# Đáp án và hướng dẫn chấm phiếu phân tích LAB-09 (dành cho giảng viên, không phát cho sinh viên)

Số liệu câu 1–4 tính bằng `solution/lab09.py` (Python 3.13, NumPy 2.5.3), làm tròn 4 chữ số. Câu 1–4 thuộc CLO4, Bloom 3; câu 5 thuộc CLO4, Bloom 4 (cùng nhãn với README mục 1 và mục 3). Câu 5 không có đáp án duy nhất; chấm theo chất lượng lập luận.

## Câu 1 — Số tham số LoRA
(a) Qwen2.5-0.5B-Instruct, tổng 494.032.768 tham số:

| `r` | `q,v` | % | 4 lớp attention | % | 7 lớp | % |
|---|---|---|---|---|---|---|
| 8 | 540.672 | 0,1094 | 1.081.344 | 0,2189 | 4.399.104 | 0,8904 |
| 16 | 1.081.344 | 0,2189 | 2.162.688 | 0,4378 | 8.798.208 | 1,7809 |
| 32 | 2.162.688 | 0,4378 | 4.325.376 | 0,8755 | 17.596.416 | 3,5618 |

Hàng `r=8`, `r=16` khớp Ví dụ 2; ô `r=32`, 4 lớp khớp đáp án câu ôn tập 3 của bài giảng. Đủ ý khi sinh viên nhận ra số tham số tỉ lệ thuận với `r` và các ô trùng nhau theo đường chéo (cùng ngân sách: "dồn hạng" hay "rải lớp", bài giảng Ví dụ 2 nhận xét (2)).

(b)
| `r` | `lora_alpha` | `lora_alpha/r` | `lora_alpha/sqrt(r)` |
|---|---|---|---|
| 8 | 16 | 2 | 5,6569 |
| 32 | 16 | 0,5 | 2,8284 |
| 16 | 32 | 2 | 8 |

(c) Đổi `r` từ 8 lên 32 mà giữ `lora_alpha=16` thì hệ số co giãn giảm từ 2 xuống 0,5 (4 lần; với rsLoRA từ 5,6569 xuống 2,8284, 2 lần) [W68]. Hai lần chạy khác nhau cả hạng lẫn độ lớn cập nhật của nhánh LoRA, nên không tách được tác động riêng của `r`; muốn so sánh phải giữ cố định $\alpha/r$ (ví dụ `lora_alpha=64` khi `r=32`). Bài báo LoRA nhận xét chỉnh $\alpha$ gần như tương đương chỉnh learning rate [W65, mục 4.1]. Thêm ý tốt: một lần chạy, một tập kiểm tra là chưa đủ để kết luận.

(d) Chấm khi có đầu ra notebook. Với cấu hình demo `r=16`, 7 lớp, số tham số có `requires_grad` kỳ vọng là 8.798.208 nếu không có `modules_to_save` và không có bias huấn luyện; nếu khác, sinh viên nêu được nguyên nhân hợp lý (lớp được huấn luyện thêm, cấu hình `bias`, cấu hình notebook khác cấu hình trong phiếu).

## Câu 2 — Bộ nhớ trọng số
(a)
| Chế độ | Toàn bộ theo chế độ (GB) | Giữ embedding 16-bit (GB) |
|---|---|---|
| `bf16` | 0,9881 | — |
| `fp16` | 0,9881 | — |
| `4bit` | 0,2470 | — |
| `4bit+hs` | 0,2779 | 0,4736 |
| `4bit+dq` | 0,2549 | 0,4569 |

Ô `4bit+dq` giữ embedding khớp Ví dụ 3 bước 4. Ý cần có: với mô hình nhỏ, embedding chiếm khoảng 28% tham số nên việc lớp nào thật sự được lượng tử hoá làm kết quả gần gấp đôi.

(b) $7 \times 10^9$ tham số: `bf16` 14,0 GB; `4bit` 3,5 GB; `4bit+dq` 3,6111 GB. Nhận xét chấp nhận được: ở BF16, riêng trọng số đã chiếm gần hết 16 GB, chưa tính bộ nhớ huấn luyện; ở 4-bit trọng số còn khoảng 3,6 GB, còn chỗ cho adapter, trạng thái optimizer của adapter và activation, nhưng con số thật phải đo [W71]. Không chấm đúng câu khẳng định chắc chắn "vừa" hay "không vừa" khi không nêu điều kiện.

(c) Chấm khi có đầu ra notebook: so `get_memory_footprint()` với ước lượng 0,2549 GB và 0,4569 GB; giải thích chênh lệch theo ý (d).

(d) Hai trong các lý do: một số lớp có thể không được lượng tử hoá (embedding, lớp chuẩn hoá) (Ví dụ 3 bước 4); hằng số lượng tử hoá tốn thêm 0,5 hoặc khoảng 0,127 bit/tham số [W66, mục 3]; khi huấn luyện còn adapter, trạng thái optimizer, activation; ước lượng chỉ là trên giấy, phải đo bằng `get_memory_footprint()` [W71].

## Câu 3 — Đọc log DPO
(a)
| $\beta$ | loss | rewards/chosen | rewards/rejected | rewards/margins | rewards/accuracies |
|---|---|---|---|---|---|
| 0,1 | 0,5732 | 0,1000 | −0,1750 | 0,2750 | 0,75 |
| 0,5 | 0,3374 | 0,5000 | −0,8750 | 1,3750 | 0,75 |

Loss từng mẫu với $\beta = 0{,}1$: mẫu 1: 0,5981; mẫu 2: 0,5981; mẫu 3: 0,6931; mẫu 4: 0,4032 (trung bình 0,5732). Với $\beta = 0{,}5$: 0,3133; 0,3133; 0,6931; 0,0298.

(b) Phần thưởng ngầm đo **thay đổi so với mô hình tham chiếu**, không đo xác suất tuyệt đối [W67, mục 4]: $\hat r_w = 0{,}1 \times (-30 + 31) = +0{,}1$, $\hat r_l = 0{,}1 \times (-28 + 27) = -0{,}1$, nên $\hat r_w > \hat r_l$ và mẫu được tính là đúng trong `rewards/accuracies` [W70]. Giống câu ôn tập 7 của bài giảng.

(c) Mẫu 3: $\pi_\theta$ trùng $\pi_{\mathrm{ref}}$ trên cả hai câu, margin 0, loss $\ln 2 \approx 0{,}6931$, không được tính đúng (đồng hạng). Loss DPO bằng 0,693 ở đầu là bình thường khi DPO bắt đầu từ chính mô hình tham chiếu; nếu log **đứng yên** ở 0,693 qua nhiều bước (margins ≈ 0) thì mô hình chưa học được gì: kiểm tra learning rate, dữ liệu (chosen/rejected có khác nhau thật không), cấu hình adapter [W70] (bài giảng, Ví dụ 4 nhận xét và mục 5).

(d) $\beta$ không phải tham số "càng giảm loss càng tốt": cùng thay đổi log-xác suất, $\beta$ lớn khuếch đại margin nên loss nhỏ hơn về mặt số; về mục tiêu tối ưu, $\beta$ điều khiển mức lệch khỏi mô hình tham chiếu, $\beta$ cao thì mô hình lệch ít [W67, mục 3][W70]. So sánh loss giữa hai giá trị $\beta$ khác nhau là so hai hàm mục tiêu khác nhau; phải đánh giá bằng chất lượng câu trả lời trên tập kiểm tra.

## Câu 4 — Dữ liệu chỉ dẫn
(a) `doc_jsonl` cho 12 bản ghi hợp lệ, 11 dòng lỗi:

| Dòng | Mã lỗi | Cách sửa |
|---|---|---|
| 3 | TRUNG | Trùng câu hỏi dòng 1 (khác hoa thường, khoảng trắng); bỏ dòng, đáp án cụt có thể dùng làm `rejected` cho DPO |
| 4 | THIEU_KHOA | Thêm `completion` với câu trả lời dẫn mã chính sách |
| 7 | JSON_LOI | Thiếu dấu `}` đóng bản ghi |
| 8 | CUOI_PROMPT | Tin nhắn cuối của `prompt` là `assistant`; bỏ hoặc thêm câu hỏi `user` sau nó |
| 9 | COMPLETION | `completion` có 2 tin nhắn; gộp thành 1 tin nhắn `assistant` |
| 10 | NOI_DUNG_RONG | Câu trả lời chỉ có khoảng trắng; viết câu trả lời |
| 11 | VAI_TRO, COMPLETION | `role` là `bot`; đổi thành `assistant` |
| 12 | VAI_TRO | Tin nhắn `system` nằm giữa `prompt`; đưa lên đầu |
| 13 | SAI_KIEU | Dòng là một list, không phải object có `prompt`/`completion` |
| 17 | TRUNG | Trùng câu hỏi dòng 2; dòng 17 lưu ở dạng NFD (dấu tách thành ký tự tổ hợp), dòng 2 ở dạng dựng sẵn NFC; chỉ phát hiện được sau chuẩn hoá NFC |
| 20 | SAI_KIEU | `prompt` là chuỗi; định dạng hội thoại cần danh sách tin nhắn [W69] |

Dòng 22 ("Có đón khách tại khách sạn không?" → "Có.") hợp lệ về cú pháp nhưng **cụt**: không dẫn mã chính sách, khác định dạng các mẫu còn lại; `thong_ke` phát hiện qua `so_completion_ngan = 1` (và `ky_tu_completion_min = 3`). Thống kê 12 mẫu hợp lệ: `so_mau` 12, `so_co_system` 3, `so_luot_prompt_tb` 1,4167, `ky_tu_completion_tb` 85,5, min 3, max 150, `so_completion_ngan` 1; `chia_train_val(seed=42)`: 11 train, 1 val. Ý cần có: kiểm tra máy bắt lỗi cú pháp và cấu trúc, không bắt lỗi chất lượng; chất lượng quan trọng hơn số lượng [W74][W66, mục 1].

(b) Chấm theo yêu cầu nội dung ở README mục 3, nhiệm vụ 3: đề tài rõ trong 1 câu; ≥ 3 nhóm tình huống có số mẫu từng nhóm; ≥ 2 mẫu từ chối; số liệu `thong_ke` khớp tệp nộp (giảng viên chạy lại được); với 20 mẫu và `ti_le_val=0.1`, train 18, val 2. Bộ tham khảo `solution/bo_20_mau.jsonl` (trợ lý quy chế học vụ của trường giả lập): 5 nhóm (hỏi thông tin 8, so sánh 3, yêu cầu định dạng 3, ngoài phạm vi 3, yêu cầu lộ thông tin cá nhân 3), 6 mẫu từ chối, `so_co_system` 5, `ky_tu_completion_tb` 132,1, min 56, max 212, không có câu trả lời ngắn dưới 20 ký tự. Trừ điểm nếu có dữ liệu cá nhân thật (đề cương mục 9).

(c) Mẫu đúng có 3 khoá `prompt`, `chosen`, `rejected` ở dạng hội thoại [W70]; `rejected` là lỗi thật hay gặp (sai chính sách, sai định dạng, không dẫn mã, lộ dữ liệu), không phải câu vô nghĩa. Dữ liệu SFT chỉ có một câu trả lời mẫu cho mỗi prompt, còn DPO cần cặp câu được ưa thích / không được ưa thích cho cùng prompt; trainer báo thiếu cột nếu đưa thẳng dữ liệu SFT [W70] (bài giảng, mục 5). Sinh viên làm nhiệm vụ 4 có thể dán kết quả `kiem_tra_mau_uu_tien` bằng `[]`.

## Câu 5 — Phân tích đánh đổi (Bloom 4)
Không có đáp án duy nhất. Bảng dưới là các ý có căn cứ mà một bài tốt nên dùng:

| Tiêu chí | (A) prompt few-shot 0,5B | (B) QLoRA 0,5B, `r=16`, 7 lớp | (C) fine-tune toàn phần 0,5B | (D) QLoRA ~7B |
|---|---|---|---|---|
| Chi phí và tài nguyên | Không huấn luyện; trọng số BF16 0,9881 GB | 8.798.208 tham số huấn luyện (1,78%); trọng số 4-bit+DQ 0,2549 GB; adapter khoảng 17,6 MB ở BF16 | Cập nhật 494 triệu tham số; mỗi phiên bản là một bản sao kích thước bằng mô hình gốc [W65, mục 2]; phải lưu trạng thái optimizer cho mọi tham số [W65, mục 4.2]; không làm được trên mô hình nạp 4-bit [W71] | Trọng số 4-bit+DQ khoảng 3,61 GB; gộp adapter cần nạp lại mô hình ở BF16/FP16 [W16], trọng số BF16 khoảng 14 GB trên GPU 16 GB |
| Bảo mật | Chạy nội bộ, dữ liệu không ra ngoài | Như A | Như A | Như A |
| Độ trễ | Prompt few-shot dài làm tăng số token đầu vào (suy luận của người làm, cần đo) | Gộp adapter thì không thêm độ trễ so với mô hình gốc [W65, mục 4.1] | Như mô hình gốc | Mô hình lớn hơn: cần đo ở Tuần 10, không khẳng định số |
| Chất lượng | Có thể không giữ ổn định mẫu và mã QC-xx | Dạy được định dạng, giọng văn, từ chối từ ít mẫu chất lượng [W74]; phụ thuộc chất lượng dữ liệu [W66, mục 1] | Không tương xứng với 20–150 mẫu | Có thể tốt hơn B, phải kiểm trên tập kiểm tra |

Ý bắt buộc để đạt mức Giỏi ở câu này:
1. **Tách bản chất yêu cầu:** nội dung quy chế sửa mỗi năm là tri thức thay đổi, không nên nạp bằng fine-tune ít dữ liệu vì tri thức chủ yếu đến từ pre-training [W74]; phần này hợp với RAG (Tuần 11). Định dạng cố định, dẫn mã QC-xx, từ chối thông tin cá nhân là hành vi ổn định, hợp với prompt hoặc LoRA [S01, Chương 3, Module 3.2].
2. **Kết luận có điều kiện:** ví dụ bắt đầu bằng A làm đường cơ sở, đo trên tập val; nếu A không giữ được mẫu và mã điều khoản thì chuyển B với bộ ~150 mẫu; chỉ cân nhắc D khi B chưa đạt và bộ nhớ đo được cho phép; C không tương xứng với dữ liệu và hạ tầng.
3. **Dùng số liệu tự tính** từ câu 1–2, và tách rõ chỗ suy luận với chỗ phải đo (độ trễ, bộ nhớ khi huấn luyện).

Mức Khá: đủ bảng và kết luận nhưng thiếu ý 1 hoặc số liệu chỉ có ở một phương án. Mức Đạt: kết luận một phương án không điều kiện, không số liệu. Chấp nhận kết luận khác bảng trên nếu lập luận nhất quán với ràng buộc của tình huống. Câu này là bản luyện tập cho tiêu chí T5 của đồ án A3 (đề cương mục 7.3).
