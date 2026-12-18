# Phản biện LAB-09 — lần 1
VERDICT: REVISE
Điểm: chính xác 5/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 3/5 · hình thức 4/5

Phạm vi đọc (không sửa sản phẩm): `curriculum/02-labs/lab-09/` (README, `du_lieu/` 2 tệp, `starter/` 4 tệp, `solution/` 3 tệp, `tests/` 3 tệp); `curriculum/00-syllabus/clo.json` (CLO4, tuần 9); đề cương dòng 67 (tuần 9), mục 5.1, 7.1–7.3, 9; `curriculum/01-lectures/tuan-09.md` (mục 3.2–3.7, Ví dụ 1–5, câu ôn tập 3, 7, mục 9); `templates/lab.md`; `reviews/LEC-09.md`, `reviews/LAB-05.md`, `reviews/LAB-07.md`; `sources/registry.json` (W65–W73).

## Kết quả chạy độc lập
- `python -m pytest tests -q` (mặc định `solution/`): **39 passed** (32 bắt buộc + 7 tuỳ chọn).
- `LAB_TARGET=starter python -m pytest tests -q`: **39 failed**, toàn bộ do `NotImplementedError` (riêng `test_bo_20_mau_cua_sinh_vien_hop_le` còn hỏng vì khung chỉ có 1 mẫu). Starter import được, có đúng 14 `raise NotImplementedError` (12 bắt buộc + 2 tuỳ chọn), `chuan_hoa_cau_hoi` cài sẵn — khớp README mục 3.
- Đếm test tĩnh: `test_lab09.py` 32 (nhiệm vụ 1: 11, nhiệm vụ 2: 11, nhiệm vụ 3: 10 gồm test bộ 20 mẫu), `test_optional_lab09.py` 7. Khớp bảng README mục 3, tiêu đề từng nhiệm vụ, mục 4.1, mục 5 và rubric.
- `python scripts/verify.py LAB-09`: **PASS (0 lỗi, 1 cảnh báo)**; cảnh báo là 3 đánh dấu `[Cần bổ sung tài liệu…]` hợp lệ (README dòng 18, 19, 139: phiên bản thư viện GPU, đầu ra notebook demo, cách/hạn nộp).
- `starter/mo_rong_qlora_sft.py` phân tích cú pháp được (không chạy được vì máy không có PyTorch; README đã ghi rõ là mã minh hoạ chưa chạy).
- Đã xoá `__pycache__`, `.pytest_cache` do phiên phản biện sinh ra; thư mục lab sạch.

## Tính lại độc lập (NumPy/Python) — khớp hết
- Cấu hình: WebFetch [W72] (bản lưu đệm 2026-11-29): `hidden_size` 896, `intermediate_size` 4864, `num_hidden_layers` 24, `num_attention_heads` 14, `num_key_value_heads` 2, `vocab_size` 151936, `tie_word_embeddings` true, `torch_dtype` bfloat16, **không có** `head_dim` — khớp `du_lieu/config_qwen2.5-0.5b-instruct.json` từng giá trị. [W73] (bản lưu đệm 2026-12-17): 0,49B, non-embedding 0,36B, 24 lớp, "14 for Q and 2 for KV", "Attention QKV bias and tied word embeddings".
- `head_dim` = 64, `k_proj`/`v_proj` có $d_{out}$ = 2 × 64 = 128. Tổng 494.032.768; không tính embedding 357.898.112.
- LoRA (r; q,v / 4 attention / 7 lớp): r=8 → 540.672 / 1.081.344 / 4.399.104; r=16 → 1.081.344 / 2.162.688 / 8.798.208; r=32 → 2.162.688 / 4.325.376 / 17.596.416; % lần lượt 0,1094/0,2189/0,8904, 0,2189/0,4378/1,7809, 0,4378/0,8755/3,5618 — khớp test, bảng câu 1 `dap-an-phieu.md`, Ví dụ 2 và câu ôn tập 3. Nếu tính k/v như q (lỗi GQA) thì r=8, q,v cho 688.128 — test bắt được.
- Bộ nhớ: DQ = 4 + 8/64 + 32/16384 = 4,12695 bit; BF16 0,9881; 4-bit 0,2470; +hs 0,2779; +DQ 0,2549 GB; giữ embedding 16-bit: +DQ 0,4569, +hs 0,4736 GB; 7B: 14,0 / 3,5 / 3,6111 GB; tiết kiệm DQ với 65B 3,0310 GB — khớp test, đáp án câu 2 và Ví dụ 3.
- DPO (β=0,1): loss 0,6931 / 0,5544 / 0,7981; β=0,5: 0,2014 / 1,3133; câu ôn tập 7: loss 0,5981, margin 0,2. Lô 4 mẫu câu 3 phiếu: β=0,1 → loss 0,5732, chosen 0,1, rejected −0,175, margin 0,275, accuracy 0,75, loss từng mẫu 0,5981/0,5981/0,6931/0,4032; β=0,5 → 0,3374, 0,5, −0,875, 1,375, 0,75 — khớp `dap-an-phieu.md`. Ví dụ 1: $h = [4; 5; -3]$.
- `du_lieu/chinh_sach_tour.jsonl`: chạy lời giải cho 12 hợp lệ, 11 dòng lỗi đúng như README dòng 76 và đáp án câu 4(a): 3 TRUNG, 4 THIEU_KHOA, 7 JSON_LOI, 8 CUOI_PROMPT, 9 COMPLETION, 10 NOI_DUNG_RONG, 11 VAI_TRO+COMPLETION, 12 VAI_TRO, 13 SAI_KIEU, 17 TRUNG, 20 SAI_KIEU. Đọc từng dòng: lỗi cài sẵn đúng mô tả; dòng 17 không ở dạng NFC (có ký tự tổ hợp), chỉ bắt được sau chuẩn hoá; dòng 22 hợp lệ nhưng cụt ("Có."). `thong_ke`: 12 / 3 / 1,4167 / 85,5 / 3 / 150 / 1; `chia_train_val(seed=42)`: 11/1 — khớp đáp án. `solution/bo_20_mau.jsonl`: 20 mẫu, không lỗi, 5 nhóm, 6 mẫu từ chối, thống kê khớp đáp án câu 4(b).

## Thử đột biến lời giải (22 bản, trong /tmp, đã xoá)
Bắt được 21/22 (kiểm `test_lab09.py`): quên α/r ở `lora_forward`; nhân α không chia r ở `gop_lora`; k/v như q; dùng `-log|m|` thay log-sigmoid; loss = −m; log-sigmoid không ổn định số (`-log(1/(1+e^{-m}))`, bắt ở test ổn định số); rewards quên β; accuracies dùng `>=`; DQ thiếu số hạng 32/(64·256); luôn cộng `lm_head`; bias k/v tính bằng `hidden_size`; số dòng bỏ dòng trống; trùng không chuẩn hoá; trùng theo tin nhắn đầu; `int` thay `round` ở `n_val`; không bỏ mã trùng; không bắt `system` giữa prompt; chấp nhận `r` thực; không nhân L. **Lọt 1**: `so_completion_ngan` dùng `<=` thay `<` (xem N2). Bộ test phân biệt tốt các lỗi công thức chính — đã khắc phục loại lỗi của LAB-07 (test không phân biệt bản sai).

Thêm 2 bản "hiểu README theo cách khác nhưng hợp lý" (xem blocking 1): cả hai **trượt** `test_doc_jsonl_tep_du_lieu`.

## Kiểm tra trích dẫn (WebFetch 2026-12-18, 5 nguồn; số còn lại đã được LEC-09 đối chiếu)
- [W72], [W73]: như trên, khớp.
- [W68]: "'all-linear' … all linear/Conv1D modules are chosen (… the output layer excluded)"; `r` = 8, `lora_alpha` = 8; `use_rslora` → `lora_alpha/math.sqrt(r)`. Khớp README nhiệm vụ 1 (bản lưu đệm 2026-12-07).
- [W70]: `beta` mặc định 0.1; định nghĩa 4 chỉ số `rewards/*` (accuracies: tỉ lệ chosen *cao hơn* rejected — đúng với quy ước "đồng hạng không tính"); `loss_type` mặc định `["sigmoid"]`; dạng hội thoại prompt/chosen/rejected. Khớp README nhiệm vụ 2, 4 (bản lưu đệm 2026-12-16).
- [W66, mục 3] và [W65, mục 4.1]: công thức bit/tham số và $h = W_0x + \frac{\alpha}{r}BAx$, $B=0$ khi khởi tạo — khớp bài giảng và phản biện LEC-09.

## Nhất quán với bài giảng tuần 9
Đếm tham số LoRA theo r và `target_modules` (mục 3.2, Ví dụ 2), bộ nhớ 16-bit/4-bit/DQ (mục 3.4, Ví dụ 3), loss DPO với β và tên chỉ số TRL (mục 3.5, Ví dụ 4), định dạng prompt-completion hội thoại, `completion_only_loss`/`assistant_only_loss` (mục 3.5, 3.7), dữ liệu Ví dụ 5 — đều khớp. Khác biệt duy nhất (chia tập bằng `np.random.default_rng` thay `random.shuffle`) là hợp lệ và không ảnh hưởng số liệu được chấm.

## Vấn đề bắt buộc sửa (blocking)
1. [README dòng 63–71, 122; `tests/test_lab09.py` dòng 299–306] **Đặc tả `kiem_tra_mau` không đủ để suy ra đúng tập mã mà test đòi.** Test so khớp *đúng bằng* tập mã cho từng dòng của tệp dữ liệu, nhưng README không nói rằng khi một trường thiếu hoặc sai kiểu thì bỏ qua các kiểm tra phụ thuộc vào trường đó. Hai cách hiểu hợp lý theo đúng chữ trong bảng mã đều trượt test: (a) dòng 4 thiếu `completion` → ngoài `THIEU_KHOA` còn ghi `COMPLETION` ("`completion` không gồm đúng 1 tin nhắn `assistant`"); (b) dòng 20 `prompt` là chuỗi → ngoài `SAI_KIEU` còn ghi `CUOI_PROMPT` ("tin nhắn cuối của `prompt` không phải `user`"). Đã thử bằng đột biến: mỗi bản trượt đúng 1 test (`test_doc_jsonl_tep_du_lieu`). Với thang A (32/32 → 6,0; 24–31 → 4,5), một test trượt vì đặc tả mơ hồ làm mất 1,5 điểm; mục "Kiểm tay" (dòng 76) chỉ cho số lượng 12/11, không cho mã từng dòng nên sinh viên không tự đối chiếu được. Đề xuất: thêm một dòng quy tắc vào README (ví dụ: "Thiếu khoá hoặc sai kiểu ở `prompt`/`completion` thì chỉ ghi `THIEU_KHOA`/`SAI_KIEU` cho trường đó, không xét `CUOI_PROMPT`/`COMPLETION` của trường đó"), bổ sung 2 assert trực tiếp cho hai trường hợp này vào `test_kiem_tra_mau_thieu_khoa_va_sai_kieu` để lỗi hiện ở test đơn vị chứ không chỉ ở test tệp dữ liệu, và nên đưa bảng mã từng dòng (hoặc ít nhất dòng 4, 11, 20) vào mục "Kiểm tay". Cách khác: nới test tệp dữ liệu thành "chứa mã chính" thay vì so bằng — nhưng khi đó phải cập nhật đáp án câu 4(a).

## Góp ý nên sửa (non-blocking)
1. [README dòng 144] Câu "cần giảng viên xác nhận, mục 'Câu hỏi cho giảng viên'" trỏ tới một mục không có trong README. Thêm mục ngắn cuối README hoặc bỏ cụm trỏ.
2. [`tests/test_lab09.py` dòng 324–334] Biên của `so_completion_ngan` ("ngắn hơn `nguong_ngan`", README dòng 72) không được kiểm: không mẫu nào có độ dài đúng bằng ngưỡng, đột biến `<=` lọt. Thêm một mẫu dài đúng 20 ký tự.
3. [`tests/test_lab09.py` dòng 367–372] `test_bo_20_mau_cua_sinh_vien_hop_le` kiểm bộ 20 mẫu bằng chính `doc_jsonl` của sinh viên; một `doc_jsonl` lỏng (luôn trả `loi = []`) vẫn qua test này nếu tệp có ≥ 20 dòng JSON. Nên kiểm thêm bằng lời giải tham khảo khi chấm (giảng viên chạy `doc_jsonl` của `solution/` trên tệp nộp), hoặc ghi rõ trong mục 6 rằng tiêu chí C kiểm lại.
4. [README dòng 148] Thang A theo dải (32/32 → 6,0; 24–31 → 4,5) khiến một test trượt mất 25% điểm tiêu chí. Cân nhắc chấm tỉ lệ $6{,}0 \times \text{số test đạt}/32$ (làm tròn 0,25) cho phân biệt tốt hơn; giữ nguyên nếu đây là quy ước chung của các lab trước.
5. [README dòng 76] "dòng 3 và dòng 17 là câu hỏi trùng" dễ đọc thành hai dòng trùng nhau; nên viết "dòng 3 trùng dòng 1, dòng 17 trùng dòng 2". Đồng thời "dạng Unicode tổ hợp" nên ghi "không ở dạng NFC (có ký tự dấu tổ hợp)", vì dòng 17 không phải NFD hoàn toàn.
6. [README mục 4.1] Khối lượng (12 hàm + 20 mẫu + 5 câu phiếu) lớn so với 2 giờ TH và mô tả tuần 9 của đề cương ("đọc, điền phiếu, chạy lại tuỳ chọn"); README đã chuyển nhiệm vụ 2 và phần lớn phiếu về nhà và ghi "chưa đo trên lớp" — nên ghi thêm ước lượng thời gian làm ở nhà để giảng viên cân nhắc.

## Đánh giá câu trả lời của maker về cách chấm 60/40
Hợp với chữ của đề cương mục 7.3 ("chạy đúng test tự động 60%, chất lượng mã và nhận xét 40%"): A = 6,0 (32 test), B = 2,0 (chất lượng mã), C = 2,0 (phiếu và nội dung bộ 20 mẫu — phần "nhận xét"). Phù hợp mục 5.1 ở chỗ phiếu phân tích và bộ 20 mẫu đều được chấm (bộ 20 mẫu qua 1 test máy + tiêu chí C; số liệu phiếu câu 1–4 do các hàm có test tính ra), và CLO4 được đánh giá bằng tình huống (câu 5), không bằng kết quả huấn luyện. Điểm lệch cần con người quyết: đề cương 5.1 và 7.2 coi phiếu phân tích đánh đổi là minh chứng CLO4 chính của lab tuần 9, nhưng ở đây phiếu (gồm câu 5 — minh chứng Bloom 4 duy nhất) chỉ nằm trong 2,0/10 điểm cùng với bộ 20 mẫu; 60% điểm rơi vào phép tính Bloom 3. Không coi là blocking vì đúng khung 60/40 đã duyệt, nhưng xem câu hỏi 1.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Chấp nhận phân bổ 60% test (phép tính Bloom 3) / 40% mã + phiếu cho lab tuần 9, hay muốn tăng trọng số phiếu (đặc biệt câu 5, minh chứng CLO4 Bloom 4) cho khớp tinh thần đề cương mục 5.1, 7.2 (ví dụ tách C thành phiếu 1,5 + bộ 20 mẫu 0,5, hoặc giảm A)?
2. Khối lượng 12 hàm có test có vượt mức "chỉ demo" của tuần 9 không, hay giữ và coi nhiệm vụ 2 là bài về nhà như README đề xuất?
3. Ba điểm `[Cần bổ sung tài liệu]`: phiên bản `transformers`/`trl`/`peft`/`bitsandbytes` + GPU của lớp; đầu ra notebook demo đã lưu (cho câu 1d, 2c); cách nộp và hạn nộp.
4. Thang A chấm theo dải hay tỉ lệ số test (non-blocking 4)?
