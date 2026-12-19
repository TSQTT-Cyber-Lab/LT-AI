# Phản biện LAB-09 — lần 2
VERDICT: PASS
Điểm: chính xác 5/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 5/5 · hình thức 4/5

Phạm vi đọc (không sửa sản phẩm): `diff -r /tmp/lab-09.bak curriculum/02-labs/lab-09` (5 tệp đổi: README, `solution/lab09.py`, `solution/dap-an-phieu.md`, `starter/lab09.py`, `tests/test_lab09.py`); lượt 1 và phản hồi của tác giả bên dưới; đề cương dòng 10 (giờ tự học).

## Kết quả chạy độc lập
- `LAB_TARGET=solution python -m pytest tests -q`: **40 passed** (33 bắt buộc + 7 tuỳ chọn).
- `LAB_TARGET=starter python -m pytest tests -q`: **40 failed**; 32 test bắt buộc + 7 tuỳ chọn do `NotImplementedError`, `test_bo_20_mau_cua_sinh_vien_hop_le` do `AssertionError` (khung chỉ có 1 mẫu).
- Đếm tĩnh: `test_lab09.py` 33 (nhiệm vụ 1: 11, nhiệm vụ 2: 11, nhiệm vụ 3: 11), `test_optional_lab09.py` 7. Khớp bảng mục 3 (dòng 27), ba tiêu đề nhiệm vụ, mục 4.1 (dòng 133, 140), mục 5 (dòng 177), mục 6 (dòng 181), rubric A (dòng 185) và câu hỏi 3 mục 8 (dòng 207). Không còn số 32/39/"10 test"/dải 24–31 cũ ở README, đáp án, starter, tests. Dải mới 25–32 / 17–24 / 0–16 giữ đúng tỉ lệ ≈75% / 50% của thang cũ.
- `python scripts/verify.py LAB-09`: **PASS (0 lỗi, 1 cảnh báo)** — 3 đánh dấu `[Cần bổ sung tài liệu…]` hợp lệ như lượt 1.

## Kiểm tra blocking lượt 1 — đã xử lý
- README mục 3 (dòng 72–76) nay có "Quy tắc xét" một nghĩa: nguyên tắc chung + bước 1–4, nêu rõ thiếu/sai kiểu `prompt`/`completion` thì không xét `CUOI_PROMPT`/`COMPLETION`, tin nhắn cuối/duy nhất thiếu `role` thì bỏ qua (2d)/(3c), thứ tự mã không chấm. Docstring `starter/lab09.py` (dòng 111–128) chép đủ bước 1–4, cùng nghĩa với README. `doc_jsonl` có thứ tự ưu tiên `JSON_LOI` → mã `kiem_tra_mau` → `TRUNG`, `TRUNG` chỉ so với bản ghi hợp lệ.
- **Cài đặt độc lập theo đúng chữ README** (viết trong /tmp, không xem lời giải; dán vào bản sao starter): `kiem_tra_mau`, `doc_jsonl` qua cả 8 test liên quan (`-k "kiem_tra_mau or doc_jsonl or bo_20_mau"`: 5 test `kiem_tra_mau` gồm test bảng mới, 2 test `doc_jsonl` gồm test tệp dữ liệu, test bộ 20 mẫu). Đặc tả nay đủ để suy ra đúng tập mã mà test đòi.
- Bảng 13 ví dụ biên: tách tự động từ README, **trùng khớp từng dòng và từng tập mã** với `BANG_QUY_TAC` trong test; lời giải cho đúng tập mã cả 13 dòng; tính tay lại 13 dòng theo bước 1–4: đúng. Không dòng nào trùng (nguyên văn hay sau `json.loads`) với dòng của `du_lieu/chinh_sach_tour.jsonl`, câu hỏi "Hỏi" cũng không trùng câu hỏi nào của tệp, nên bảng không lộ đáp án câu 4(a).
- Đột biến lại cách hiểu (a) (thiếu `completion` → thêm `COMPLETION`): trượt 2 test (`test_kiem_tra_mau_bang_quy_tac_readme`, `test_doc_jsonl_tep_du_lieu`) — lỗi hiện ngay ở test đơn vị như đề xuất.
- `solution/lab09.py` viết lại theo quy tắc (`_KHONG_RO` cho tin nhắn không phải dict/thiếu `role`); đáp án câu 4(a) và kết quả trên tệp dữ liệu không đổi (test tệp dữ liệu vẫn đạt).

## Kiểm tra góp ý lượt 1
1. Mục 8 "Câu hỏi cho giảng viên" đã có (dòng 203–208), câu trỏ ở mục 6 sửa thành "mục 8". Đạt.
2. Biên `nguong_ngan`: 3 assert mới ở `test_thong_ke_bo_nho`; đột biến `x < nguong_ngan` → `x <= nguong_ngan` (solution dòng 314) nay **bị bắt** (`assert 2 == 1`). README ghi rõ `len < nguong_ngan`. Đạt.
3. "Dòng 3 trùng câu hỏi của dòng 1, dòng 17 trùng câu hỏi của dòng 2": kiểm bằng `chuan_hoa_cau_hoi` — đúng cả hai cặp. Dòng 17: `unicodedata.is_normalized("NFD", …)` = `True`, `"NFC"` = `False` — tác giả đúng, nhận xét "không NFD hoàn toàn" ở lượt 1 của người phản biện là sai; ghi "dạng NFD" ở README dòng 100 và `dap-an-phieu.md` dòng 74 là chính xác. Ví dụ `ẻ` U+1EBB / `e` + U+0309: đúng.
4. `test_bo_20_mau_cua_sinh_vien_hop_le` dùng `_mau_dung_chuan` (trong `tests/`, không import lời giải, chỉ trả đúng/sai nên không lộ mã lỗi), kiểm JSON, định dạng, trùng câu hỏi sau NFC+casefold+gộp khoảng trắng, ≥ 20 mẫu, rồi mới gọi `doc_jsonl` của sinh viên. Quy tắc của `_mau_dung_chuan` khớp quy tắc README (system chỉ ở đầu, cuối prompt là user, completion đúng 1 assistant, content chuỗi khác rỗng). Đột biến `doc_jsonl` lỏng (luôn `loi = []`) + một dòng `role: "bot"` trong bộ 20 mẫu: **bị bắt**. Đạt.
5. Ước lượng thời gian ở nhà (README dòng 142–153): cộng lại 225–330 phút = 3,75–5,5 giờ, khớp "khoảng 3,8–5,5 giờ"; trích "dự kiến 90 giờ tự học" đúng đề cương dòng 10 và có ghi chú còn chờ quy chế. Đạt.
6. Thang A theo dải và trọng số phiếu: chuyển thành câu hỏi 1, 3 mục 8 — hợp lý vì là quyết định của giảng viên.

Không phát hiện lỗi mới do lượt sửa gây ra (không hồi quy ở 32 test cũ, 7 test tuỳ chọn, số liệu đáp án).

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
1. [README dòng 133] "Thấy 33 test FAIL do `NotImplementedError`" — thực tế 32 test do `NotImplementedError`, test bộ 20 mẫu trượt do `AssertionError` (khung 1 mẫu). Nên viết "33 test FAIL (32 do `NotImplementedError`, 1 do bộ 20 mẫu chưa đủ)" để sinh viên không tưởng môi trường lỗi.
2. [README dòng 74] Bước 2 nói "Là list rỗng → `CUOI_PROMPT`" rồi đánh (b)(c)(d), thiếu nhãn (a), trong khi bước 3 có (a)(b)(c) và comment lời giải dùng "2a". Thêm "(a)" trước "Là list rỗng" cho đồng bộ.

## Câu hỏi cho giảng viên (cần con người quyết)
Giữ nguyên 4 câu ở README mục 8 (trọng số phiếu/CLO4 Bloom 4; khối lượng tuần 9 và ước lượng 3,8–5,5 giờ ở nhà; thang A theo dải hay tỉ lệ; 3 điểm `[Cần bổ sung tài liệu]`). Các điểm này không chặn PASS vì sản phẩm đúng khung 60/40 đề cương mục 7.3 đã duyệt.

---

# Phản biện LAB-09 — lần 1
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

## Phản hồi của tác giả
Lượt sửa 2 (maker `lab-designer`, 2026-12-18). Không sửa nội dung phản biện ở trên.

**Blocking 1 — đặc tả `kiem_tra_mau`.** Đã xử lý.
- README mục 3, nhiệm vụ 3: thêm "Quy tắc xét" một nghĩa. Nguyên tắc chung: một kiểm tra chỉ chạy khi giá trị nó đọc có mặt và đúng kiểu; thiếu hoặc sai kiểu thì chỉ ghi `THIEU_KHOA`/`SAI_KIEU` và bỏ qua kiểm tra phụ thuộc. Bước 1 (bản ghi không phải dict → `["SAI_KIEU"]`, dừng), bước 2 (`prompt` thiếu/sai kiểu → không xét `CUOI_PROMPT`; rỗng → `CUOI_PROMPT`; tin nhắn cuối không phải dict hoặc thiếu `role` → bỏ qua `CUOI_PROMPT`), bước 3 (`completion` thiếu/sai kiểu → không xét `COMPLETION`; số tin nhắn khác 1 → `COMPLETION`; tin nhắn duy nhất không phải dict hoặc thiếu `role` → bỏ qua so khớp vai trò), bước 4 (từng tin nhắn; khoá nào có mặt vẫn được xét). Ghi rõ thứ tự mã không được chấm (test so theo tập). Với `doc_jsonl`: thứ tự ưu tiên `JSON_LOI` → mã `kiem_tra_mau` → `TRUNG`; `TRUNG` không trộn với mã khác và chỉ so với bản ghi hợp lệ trước đó.
- Thêm bảng 13 ví dụ biên "bản ghi → tập mã kỳ vọng → lý do" (dữ liệu giả lập, không lấy dòng nào của `du_lieu/chinh_sach_tour.jsonl`, không lộ mã từng dòng của câu 4(a)); gồm đúng hai cách hiểu (a), (b) phản biện nêu.
- Docstring `kiem_tra_mau` trong `starter/lab09.py` chép đủ bước 1–4. README mục 4.2 bước 4 trỏ về quy tắc.
- `solution/lab09.py`: viết lại `kiem_tra_mau`/`_kiem_tra_tin_nhan` theo đúng quy tắc (trước đây tin nhắn thiếu `content` thì không xét `role`, và tin nhắn cuối/duy nhất thiếu `role` vẫn sinh `CUOI_PROMPT`/`COMPLETION`). Kết quả trên tệp dữ liệu, đáp án câu 4(a) và 7 test tuỳ chọn không đổi.
- Test mới `test_kiem_tra_mau_bang_quy_tac_readme`: so khớp đúng tập mã cho cả 13 dòng của bảng, và kiểm `doc_jsonl` (TRUNG chỉ so với bản ghi hợp lệ; `JSON_LOI`). Đột biến trong /tmp: (a) ghi thêm `COMPLETION` khi thiếu `completion`, (b) ghi thêm `CUOI_PROMPT` khi `prompt` sai kiểu — mỗi bản giờ trượt 2 test (test mới + `test_doc_jsonl_tep_du_lieu`), lỗi hiện ngay ở test đơn vị. Lời giải lượt 1 trượt test mới (đúng như dự kiến vì quy tắc đã được làm rõ).

**Non-blocking.**
1. Mục "Câu hỏi cho giảng viên": đã thêm mục 8 cuối README (trọng số phiếu, khối lượng, thang dải hay tỉ lệ, 3 điểm thiếu tài liệu); câu trỏ ở mục 6 sửa thành "mục 8".
2. Biên `nguong_ngan`: thêm 3 assert vào `test_thong_ke_bo_nho` (ngưỡng 10 với câu dài đúng 10; câu 20 ký tự với ngưỡng mặc định → 0; câu 19 ký tự → 1). README ghi rõ `len < nguong_ngan`, đúng bằng ngưỡng không tính. Đột biến `<` → `<=` trong /tmp: bị bắt (`test_thong_ke_bo_nho` trượt).
3. `test_bo_20_mau_cua_sinh_vien_hop_le`: kiểm trước bằng hàm độc lập `_mau_dung_chuan` trong `tests/` (chỉ trả đúng/sai, không gán mã nên không lộ lời giải `kiem_tra_mau`), cộng kiểm trùng câu hỏi sau chuẩn hoá và ≥ 20 mẫu; sau đó mới kiểm `doc_jsonl` của sinh viên. Đột biến `doc_jsonl` lỏng (luôn trả `loi = []`) với một dòng `role: "bot"` trong bộ 20 mẫu: bị bắt. README mục 3 và ghi chú mục 6 nêu cách chấm này.
4. Thang A: giữ theo dải, chuyển thành câu hỏi 3 ở mục 8. Trọng số phiếu: câu hỏi 1 ở mục 8. Giữ A 6,0 / B 2,0 / C 2,0.
5. Câu "dòng 3 và 17 trùng": viết lại "dòng 3 trùng câu hỏi của dòng 1, dòng 17 trùng câu hỏi của dòng 2"; giải thích NFC (dựng sẵn) và NFD (dấu tách thành ký tự tổ hợp) kèm ví dụ `ẻ`. Đã kiểm `unicodedata.is_normalized("NFD", ...)` trên câu hỏi dòng 17: `True` (chữ `đ` U+0111 không có dạng tách), nên dòng 17 là NFD hoàn toàn; README và `solution/dap-an-phieu.md` ghi "dạng NFD".
6. Ước lượng thời gian làm ở nhà: thêm bảng ở README mục 4.1 (khoảng 3,8–5,5 giờ, chưa đo), đối chiếu ngân sách tự học dự kiến của đề cương (90 giờ/15 tuần).

**Số đếm sau sửa:** `test_lab09.py` 33 test bắt buộc (nhiệm vụ 1: 11, nhiệm vụ 2: 11, nhiệm vụ 3: 11), `test_optional_lab09.py` 7. Đã cập nhật bảng mục 3, tiêu đề nhiệm vụ 3, mục 4.1, mục 5, mục 6 và mốc thang A (33/33 → 6,0; 25–32 → 4,5; 17–24 → 3,0; 0–16 → 0–1,5).
**Kết quả:** `LAB_TARGET=solution`: 40 passed; `LAB_TARGET=starter`: 33/33 test bắt buộc FAIL (32 do `NotImplementedError`, test bộ 20 mẫu do khung chỉ có 1 mẫu), 7/7 tuỳ chọn FAIL; `python scripts/verify.py LAB-09`: PASS (0 lỗi, 1 cảnh báo về 3 đánh dấu `[Cần bổ sung tài liệu]` hợp lệ).
