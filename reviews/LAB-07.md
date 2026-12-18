# Phản biện LAB-07 — lần 2
VERDICT: PASS
Điểm: chính xác 5/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 5/5 · hình thức 4/5

Phạm vi đọc (không sửa sản phẩm): `diff -r /tmp/lab-07.bak curriculum/02-labs/lab-07` (README.md, starter/phan_b_generate.py, tests/test_lab07.py; các tệp khác không đổi); `solution/lab07.py`, `tests/conftest.py`, `tests/test_lab07.py` đầy đủ; mã `transformers` 5.27.1 đã cài (`generation/utils.py`, `generation/logits_process.py`, `generation/configuration_utils.py`); `curriculum/01-lectures/tuan-07.md` (dòng 28, 146, 163); lượt 1 và phản hồi tác giả bên dưới.

## Kết quả chạy độc lập
- `python -m pytest tests -q` (solution): **40 passed** (33 bắt buộc + 7 tuỳ chọn).
- `LAB_TARGET=starter python -m pytest tests/test_lab07.py -q`: **33 failed**, cả 33 do `NotImplementedError: TODO ...` (đếm qua `--tb=line`); toàn bộ `tests/`: 40 failed. Starter vẫn 11 `raise NotImplementedError` cho 11 hàm.
- Đếm test tĩnh `test_lab07.py`: 33 = 12 (nhiệm vụ 1) + 12 (nhiệm vụ 2) + 9 (nhiệm vụ 3); `test_optional_lab07.py`: 7.
- `python scripts/verify.py LAB-07`: **PASS (0 lỗi, 1 cảnh báo)**; cảnh báo là 2 chỗ `[Cần bổ sung tài liệu…]` (N7, chỗ giảng viên điền). `.pytest_cache` do lần chạy này tạo trong thư mục lab đã xoá.

## Kiểm blocking 1 (lượt 1) — đã xử lý đúng
**Kỳ vọng của test mới tính lại bằng NumPy (khớp hết):** phạt 2,0 cho token 0 → logits `[1.5, 2.0, 1.5, 0.5, -1.0]`, softmax `[0.2440, 0.4023, 0.2440, 0.0898, 0.0200]`.
- `top_k=1` → `[0, 1, 0, 0, 0]`.
- `top_p=0.3`: sắp tăng dần (ổn định) thứ tự token 4, 3, 0, 2, 1, cộng dồn `0.0200 → 0.1098 → 0.3538 → 0.5977 → 1`, loại `<= 0,7` nên chỉ giữ token 1 → `[0, 1, 0, 0, 0]`.
- `top_k=2`: ngưỡng là logit lớn thứ 2 = 1,5; token 0 và 2 cùng bằng ngưỡng nên giữ 3 token → `[0.2741, 0.4519, 0.2741, 0, 0]`. Lọc trước rồi phạt cho `[0.3775, 0.6225, 0, 0, 0]` (khớp chú thích test); với `top_k=1` hoặc `top_p=0.3` lọc trước rồi phạt cho one-hot ở token 0 (top-p trên phân phối gốc: `0.0108 → 0.0593 → 0.1912 → 0.4088 <= 0,7`, chỉ còn token 0).

**Khớp transformers 5.27.1 đã cài:** `_get_logits_processor` thêm `RepetitionPenaltyLogitsProcessor` (utils.py dòng 1507) trước khối `if generation_config.do_sample:` (dòng 1632), trong đó lần lượt Temperature (1648) → TopH (nếu đặt) → Top-k (1653) → Top-p (1657). `TopKLogitsWarper.__call__` dùng `scores < torch.topk(scores, top_k)[0][..., -1, None]` (logits_process.py dòng 622) nên giữ token đồng hạng, đúng như trường hợp `top_k=2` giữ 3 token. `TopPLogitsWarper.__call__` sắp tăng dần, `cumulative_probs <= (1 - self.top_p)`, giữ `min_tokens_to_keep` phần tử cuối (dòng 557–563). Tên và chú thích test cũ `test_distribution_combines_penalty_and_temperature` nêu đúng rằng phạt và temperature giao hoán.

**Đột biến tự viết trong `/tmp` (đã xoá), chạy `tests/test_lab07.py`:**
| Đột biến | Kết quả |
|---|---|
| Phạt sau cả top-k và top-p | 32/33, trượt đúng `test_distribution_penalty_is_applied_before_top_k_and_top_p` |
| Phạt sau top-k, trước top-p | 32/33, trượt cùng test trên |
| Đảo top-p trước top-k | 32/33, trượt `test_distribution_top_p_is_computed_after_top_k_renormalisation` |
| Top-k giữ đúng k token (bỏ đồng hạng) | 31/33, trượt `test_top_k_keeps_ties_at_threshold` và test thứ tự mới |

## Kiểm các góp ý N1, N2, N4, N6
- **N1 — đã sửa đúng.** 8 đột biến tự viết, mỗi bản trượt đúng 1 test: softmax không ném lỗi khi mọi phần tử `-inf`; `top_k_filter` nhận `k < 0`; `top_p_filter` bỏ qua `min_tokens_to_keep`; `top_p_filter` sửa tại chỗ mảng NumPy; ranh giới `< 1 - p` thay cho `<= 1 - p`; `generate_greedy` chỉ truyền `[ids[-1]]`; `generate_greedy` nhận prompt rỗng; `beam_search` nhận `num_steps=0`. Từng assert gộp thêm đều đúng: `[0, 0]` với p 0,5 cho cộng dồn đúng 0,5 = 1 − p nên giữ 1 token (phép tính chính xác trong số thực dấu phẩy động); `[10, 0, −5]` với p 0,01 và `min_tokens_to_keep=2` giữ `[True, True, False]`; ghi lại lời gọi `ghi_lai` cho 7 lần gọi bằng `[[1] + out[:i] for i in range(7)]`, dùng `list(ids)` nên không phụ thuộc kiểu (list/tuple/mảng) sinh viên truyền vào. Các assert mới đứng sau assert cũ trong cùng hàm, không che kết quả cũ.
- **N2 — đã sửa đúng.** README Phần B bước 1 và chú thích bước B2 của `starter/phan_b_generate.py` khớp mã (`top_k=0` chỉ ở cấu hình Sampling) và khớp utils.py dòng 1632.
- **N4 — đã sửa đúng** trong README mục 2 (Tuần 4 mục 3.1; Tuần 5 mục 3.3).
- **N6 — đã sửa đúng:** câu về mô hình gợi ý chỉ còn [W54].

## Số đếm và thang điểm
33 test (12/12/9) khớp ở: docstring và 3 tiêu đề khối trong `tests/test_lab07.py`; README dòng 25 (bảng), 31, 39, 46 (tiêu đề nhiệm vụ), 87, 94, 116, 120, 124. Thang A `33/33 · 25–32 · 17–24 · 0–16` giữ đúng tỉ lệ 75% (24,75 → 25) và 50% (16,5 → 17) như lượt 1. Không còn chỗ nào ghi 32 hay 11 test.

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
N8. **[curriculum/01-lectures/tuan-07.md — ngoài phạm vi lab, cần hạng mục sửa LEC-07]** README nay đúng hơn bài giảng ở ba chỗ, nên hai tài liệu lệch nhau: dòng 28 vẫn ghi "xem Tuần 4 và Tuần 5, mục 3.2" (N4); dòng 163 vẫn ghi "mọi cấu hình dưới đây đều đặt tường minh `do_sample`, `top_k` và `repetition_penalty`" (N2) và trích [W54][W55] cho mô hình Qwen (N6). Nên mở một lượt sửa LEC-07 cùng lúc với N3 (mục 9).

N9. **[tests/test_lab07.py `test_distribution_penalty_is_applied_before_top_k_and_top_p`]** Trường hợp `top_k=2` phụ thuộc quy ước giữ đồng hạng của `top_k_filter`, nên một lỗi đồng hạng bị trừ 2 test (xem bảng đột biến). Chấp nhận được vì đó là hành vi của Transformers và README nêu rõ; giảng viên có thể lưu ý khi chấm tiêu chí A.

N10. **[README nhiệm vụ 1, `top_p_filter`]** Lời giải ném `ValueError` khi `min_tokens_to_keep < 1` nhưng README không nêu và không có test. Nên thêm nửa câu vào README hoặc bỏ yêu cầu khỏi docstring lời giải.

N3, N5, N7 của lượt 1 vẫn chờ giảng viên quyết (lịch thực hành và LEC-07 mục 9; chạy thật Phần B và notebook dự phòng; hai placeholder). Không chặn PASS.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Môi trường Phần B và việc chạy trước script, lưu notebook dự phòng (N5).
2. Lịch 100 phút và cập nhật LEC-07 mục 9, kèm các chỗ ở N8 (N3).
3. Cách nộp và hạn nộp (N7).

---

# Phản biện LAB-07 — lần 1
Kết luận lượt 1: REVISE (dòng kết luận cũ đã bỏ để file chỉ còn một kết luận, ở lượt 2).
Điểm: chính xác 5/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 3/5 · hình thức 4/5

Phạm vi đọc (không sửa sản phẩm): `curriculum/02-labs/lab-07/` (README, starter/lab07.py, starter/phan_b_generate.py, starter/bao-cao.md, solution/lab07.py, solution/dap-an-bao-cao.md, tests/conftest.py, tests/test_lab07.py, tests/test_optional_lab07.py, tests/toy_models.py); `curriculum/00-syllabus/clo.json` (CLO3, tuần 7); đề cương dòng 65 (tuần 7) và mục 7.3 (rubric lab); `curriculum/01-lectures/tuan-07.md`; `reviews/LAB-05.md`; `sources/registry.json` (S01, W17, W47, W54–W63); `sources/md/S01-giao-trinh-lap-trinh-ai.md`; mã `transformers` 5.27.1 đã cài (`generation/logits_process.py`, `generation/utils.py`).

## Kết quả chạy độc lập
- `python -m pytest tests -q` (mặc định `solution/`): **39 passed** (32 bắt buộc + 7 tuỳ chọn).
- `LAB_TARGET=starter python -m pytest tests -q`: **39 failed**; riêng `tests/test_lab07.py`: 32 failed, toàn bộ do `NotImplementedError`. Starter có 11 `raise NotImplementedError`, khớp 11 hàm (9 bắt buộc + 2 tuỳ chọn).
- Đếm test tĩnh: `test_lab07.py` 32 (nhiệm vụ 1: 12, nhiệm vụ 2: 11, nhiệm vụ 3: 9), `test_optional_lab07.py` 7. Khớp bảng README mục 3, mục 4.1 và rubric.
- `python scripts/verify.py LAB-07`: **PASS (0 lỗi, 1 cảnh báo)**; cảnh báo là 2 chỗ `[Cần bổ sung tài liệu…]` (README dòng 17 và mục 5).
- Thử đột biến (10 bản sửa lỗi cố ý của lời giải, chạy trong thư mục tạm rồi đã xoá) để kiểm test có bắt đúng yêu cầu README không: **cả 10 bản đều đạt 32/32** (chi tiết ở blocking 1 và N1).

## Tính lại độc lập bằng NumPy (khớp hết)
- Ví dụ 1: $T=1$ `[0.5912, 0.2175, 0.1319, 0.0485, 0.0108]`; $T=0{,}5$ `[0.8388, 0.1135, 0.0418, 0.0057, 0.0003]`; $T=2$ `[0.3999, 0.2425, 0.1889, 0.1146, 0.0541]`; top-k 3 `[0.6285, 0.2312, 0.1402]`.
- Top-k 3 rồi top-p 0,85: cộng dồn sau chuẩn hoá lại `0.6285 → 0.8598` (giữ 2), trên phân phối đầy đủ `0.5912 → 0.8087 → 0.9406` (giữ 3). Câu ôn tập 3d: `0.6652 → 0.9100` (giữ 2). $T=0{,}5$ rồi top-p 0,9: `[0.8808, 0.1192]`.
- Ví dụ 4 (phạt 1,2 token 0 và 4): `[0.4685, 0.2842, 0.1724, 0.0634, 0.0116]`; câu ôn tập 4: `[0.5684, 0.2919, 0.1074, 0.0323]`.
- Ví dụ 3: phân phối nhọn cộng dồn 0,9694 (top-p 0,9 giữ 1), phẳng 0,8379 ở token thứ 4 (giữ 5).
- Cây 2 bước: Bx 0,36 (log −1,0217), Ax 0,20 (log −1,6094); biến thể câu 5: Bx 0,24. Cây 3 bước: beam 2 chọn (1,0,1) 0,252; beam 3 tìm (0,1,0) 0,2736; beam 1 cho (0,0,0) theo quy tắc đồng điểm (0,156 = 0,156).
- Mô hình bigram: không phạt `đẹp và biển đẹp và biển …`; phạt 1,2 `đẹp và xanh . <eos>`; nếu chỉ phạt token mới thì bước 3 vẫn chọn "biển" (2,4 > 2,2) và chuỗi thành `đẹp và biển đẹp và xanh . <eos>`.
- Đáp án câu 1–3 (`dap-an-bao-cao.md`): mọi số (6 dòng phân phối, $z/T$, logits sau phạt, cộng dồn câu 2, tần suất `[441, 384, 175, 0, 0, 0]` với `seed=2026`) khớp.

## Đối chiếu với transformers 5.27.1 đã cài
- `TemperatureLogitsWarper`: `scores / temperature` — khớp `softmax(z/T)`.
- `RepetitionPenaltyLogitsProcessor`: `torch.where(score < 0, score * penalty, score / penalty)`, phạt mỗi token một lần, xét cả prompt (bản 5.27.1 chỉ bỏ qua token đệm trái qua `prompt_ignore_length=padding_lengths`, không bỏ qua prompt) — khớp README và lời giải.
- `TopPLogitsWarper`: sắp tăng dần, `cumulative_probs <= 1 - top_p`, giữ `min_tokens_to_keep` phần tử cuối — lời giải làm đúng 4 thao tác này.
- `TopKLogitsWarper`: `scores < topk(...)[-1]` (giữ đồng hạng) — khớp.
- `_get_logits_processor` (utils.py dòng 1501–1657): RepetitionPenalty thêm trước; chỉ khi `do_sample` mới thêm Temperature (nếu ≠ 1,0) → Top-k (nếu ≠ None và ≠ 0) → Top-p (nếu < 1,0) — khớp README và bài giảng mục 3.3. Beam search chuẩn vẫn nằm trong lõi (`GenerationMode.BEAM_SEARCH: "_beam_search"`), nên `num_beams=4` của Phần B hợp lệ ở v5.

## Kiểm tra trích dẫn (WebFetch 2026-12-18)
- [W47] khớp ("Gemini 4 and Gemini 3.6+ models ignore custom values for temperature, top_p, and top_k"). *Bản lưu đệm, retrieved 2026-11-01.*
- [W54] khớp: Greedy chọn token khả dĩ nhất; `num_beams` > 1 nếu không tương đương Greedy; Beam chọn chuỗi xác suất tổng cao nhất; có `Qwen/Qwen2.5-0.5B-Instruct` trong ví dụ. *Bản lưu đệm 2026-12-18 03:59 UTC, trang hiện chỉ v5.27.0 (bài giảng ghi v5.24.1).*
- [W55] khớp: đệm trái cho decoder-only, ví dụ lô `["1, 2, 3", "A, B, C, D, E"]`, decoder-only trả cả prompt, mặc định 20 token và Greedy, temperature cần `do_sample=True`, có mục chat template. Qwen2.5-0.5B-Instruct chỉ xuất hiện ở lệnh CLI. *Bản lưu đệm 2026-11-20.*
- [W56] khớp: `max_new_tokens` không tính prompt, thứ tự ưu tiên `generation_config.json`, `repetition_penalty` 1,0 là không phạt, `length_penalty`/`early_stopping`, `top_k` mặc định 50. *Bản lưu đệm 2026-12-15.*
- [W57] khớp: "applied at most once per token … include the prompt by default", gợi ý 1,2, ví dụ 1,1. *Bản lưu đệm 2026-12-14, v5.27.0.*
- [W58] khớp 4 thân hàm và có `set_seed(0) # for reproducibility` trong docstring Temperature (trang GitHub v5.27.0, không báo bản lưu đệm).
- [W59] khớp: mục 3.1 tập nhỏ nhất có tổng ≥ p; mục 3.3 "Sampling with Temperature". *Bản lưu đệm 2026-12-16.*
- [W61] khớp: mục 4.1 chia điểm token đã sinh cho θ; "greedy sampling and θ≈1.2". *Bản lưu đệm 2026-12-04.*
- [W62] khớp: `do_sample: true, temperature 0.7, top_p 0.8, top_k 20, repetition_penalty 1.1`, không có `min_p`/`max_new_tokens`. *Bản lưu đệm 2026-12-03 (registry đã ghi).*
- [W63] đối chiếu trên tệp `utils.py` của gói 5.27.1 đã cài (như registry ghi), khớp.
- [W17] khớp: Colab là dịch vụ notebook lưu trữ sẵn, miễn phí truy cập tài nguyên tính toán gồm GPU. *Bản lưu đệm 2026-12-17.*
- [S01] khớp: Module 3.1 (Greedy, Beam, Temperature/Top-k/Top-p, repetition_penalty, max_new_tokens, EOS, đệm), Bài thực hành Chương 3 Phần 1 (3 cấu hình, temperature 0,8, top_p 0,9, repetition_penalty) và tiêu chí 1 "Thực nghiệm Decoding".

## Căn chỉnh và rút kinh nghiệm từ LAB-05
- CLO3 (Bloom 3) trong `clo.json` và tuần 7 (`clos: ["CLO3"]`); mọi nhiệm vụ, câu báo cáo, `dap-an` đều ghi CLO3 · Bloom 3 — không lặp lỗi Bloom của LAB-05.
- Rubric: A 6,0 (test, 60%) + B 2,0 + C 2,0 (40%) khớp đề cương mục 7.3. Dải điểm A ghi theo số test (32 / 24–31 / 16–23 / 0–15) và README nói rõ phần trăm là tỉ lệ điểm — không lặp lỗi thang điểm của LAB-05.
- Khác biệt lịch với bài giảng mục 9 được nêu ở README mục 4.1 và ghi "chưa đo trên lớp" (xem N3). Không có artefact cache trong thư mục lab trước khi phản biện; artefact do lần chạy của phản biện đã được xoá.

## Vấn đề bắt buộc sửa (blocking)

1. **[tests/test_lab07.py `test_distribution_penalty_is_applied_before_temperature`; README mục 3 nhiệm vụ 2, mục 4.2 bước 3, rubric B] Thứ tự áp dụng — nội dung trọng tâm của bài — không được test kiểm tra thật; test mang tên "phạt trước temperature" không phân biệt được gì.** Bằng chứng: (a) phạt (chia logit dương / nhân logit âm cho θ) và temperature (chia cho T > 0, giữ dấu) giao hoán chính xác: $(z/\theta)/T = (z/T)/\theta$ và $(z\theta)/T = (z/T)\theta$, nên test này cho cùng kết quả với mọi thứ tự; đột biến đặt phạt sau temperature đạt 32/32. (b) Thứ tự **có** ảnh hưởng là phạt trước top-k/top-p (phạt đổi thứ hạng nên đổi tập token được giữ), nhưng không test nào gộp `repetition_penalty` với `top_k`/`top_p`; đột biến đặt phạt **sau** top-k/top-p cũng đạt 32/32 và nhận đủ 6,0 điểm tiêu chí A. Đề xuất sửa: thay hoặc bổ sung một test gộp phạt với bộ lọc, ví dụ `decoding_distribution(LOGITS_VD1, top_k=1, repetition_penalty=2.0, prev_ids=[0])` phải ra one-hot ở token 1 (phạt trước: logit 3,0 → 1,5 < 2,0), còn phạt sau top-k sẽ ra one-hot ở token 0; tương tự một trường hợp với `top_p`. Đổi tên/chú thích test cũ (nó chỉ kiểm phạt và temperature cùng được áp). Nên thêm một câu vào README (nhiệm vụ 2) hoặc báo cáo: phạt và temperature giao hoán, thứ tự chỉ quan trọng so với top-k/top-p — đây là điểm sư phạm tốt và tránh để sinh viên hiểu sai rằng test kiểm được thứ tự phạt/temperature. Giữ tổng 32 test bắt buộc thì cập nhật lại các con số liên quan nếu thêm test.

## Góp ý nên sửa (non-blocking)

N1. **[tests/test_lab07.py] Nhiều hành vi README yêu cầu chưa được test** (đột biến tương ứng đều đạt 32/32): `softmax` khi mọi phần tử `-inf` phải ném `ValueError`; `top_k_filter` với `k < 0`; `top_p_filter` với `min_tokens_to_keep > 1`; `top_p_filter` không sửa đầu vào mảng NumPy (chỉ `top_k_filter` và phạt được kiểm); `generate_greedy` với prompt rỗng; `generate_greedy` phải gọi `next_logits_fn` với **toàn bộ** chuỗi (mô hình bigram chỉ đọc token cuối nên truyền `[ids[-1]]` vẫn đạt); `beam_search` với `num_steps < 1`; ranh giới `<= 1 - p` so với `< 1 - p` của top-p. Rubric B có kiểm `ValueError` bằng đọc mã, nhưng nên gộp vài kiểm tra biên vào các test hiện có (không cần tăng số test) hoặc ghi rõ trong README rằng các yêu cầu này chấm ở tiêu chí B.

N2. **[README mục 3 Phần B, bước 1; tương tự tuan-07 mục 3.7] Câu "script đặt tường minh `do_sample`, `top_k` và `repetition_penalty` cho mọi cấu hình" chưa đúng chữ:** `starter/phan_b_generate.py` chỉ đặt `top_k=0` ở cấu hình Sampling; Greedy và Beam không cần vì `do_sample=False` thì khối Temperature/Top-k/Top-p không được thêm (utils.py dòng 1632). Sửa thành "đặt tường minh `do_sample` và `repetition_penalty` cho mọi cấu hình, và `top_k=0` cho Sampling".

N3. **[README mục 4.1; tuan-07 mục 9, buổi thực hành] Lịch thực hành chưa đồng bộ hai chiều.** README đã nêu khác biệt, nhưng bài giảng mục 9 vẫn mô tả Phần A là dùng `phan_phoi_giai_ma` và lấy mẫu 1000 lần, và dòng 95–100 chỉ giao về nhà "bảng so sánh định tính", không có nhiệm vụ 3 và câu 2, 3, 5. Khối lượng 25 phút (10–35) cho 6 hàm có test cộng câu 1 báo cáo là dày và chưa đo. Khi chốt lịch, cập nhật LEC-07 mục 9 cho khớp README (bài học từ B2 của LAB-05).

N4. **[README mục 2] Tham chiếu sai mục:** "Softmax (Tuần 5, mục 3.2)" — Tuần 5 mục 3.2 là "Thuật toán BPE và embedding"; softmax nằm ở Tuần 4 mục 3.1 (hàm kích hoạt) và Tuần 5 mục 3.3 (attention). Lỗi này kế thừa từ tuan-07 mục 2 dòng 28, nên sửa cả hai.

N5. **[starter/phan_b_generate.py; solution/dap-an-bao-cao.md câu 4] Phần B chưa chạy thật** (README và đáp án đã ghi rõ). Hướng dẫn chấm câu 4b–4c là kỳ vọng, chưa kiểm. Nên có một lần chạy trên Colab trước khi phát đề và lưu đầu ra làm notebook dự phòng như phương án của mục 9 bài giảng.

N6. **[README mục 2, dòng 17] [W55] được trích cùng [W54] cho "mô hình nhỏ dùng trong ví dụ của tài liệu Hugging Face":** trên [W55], `Qwen/Qwen2.5-0.5B-Instruct` chỉ xuất hiện trong lệnh CLI `transformers chat`, ví dụ mã chính dùng Mistral-7B và Zephyr. Không sai, nhưng có thể chỉ giữ [W54] (có `from_pretrained("Qwen/Qwen2.5-0.5B-Instruct")`).

N7. **Hai placeholder** (mô hình/môi trường Phần B; cách nộp và hạn nộp) là chỗ giảng viên điền, không chặn PASS nếu giảng viên chấp nhận.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Môi trường Phần B: Colab hay phòng máy có PyTorch, và giữ `Qwen/Qwen2.5-0.5B-Instruct`? Giảng viên có chạy trước script và lưu notebook dự phòng không (N5)?
2. Lịch 100 phút: chấp nhận 25 phút cho 6 hàm nhiệm vụ 1–2 trên lớp, phần còn lại (sample_tokens, nhiệm vụ 3, câu 2, 3, 5) làm ở nhà? Đồng ý cập nhật LEC-07 mục 9 theo README (N3)?
3. Các kiểm tra tham số sai (`ValueError`) và yêu cầu "không sửa đầu vào" chấm bằng test (tiêu chí A) hay bằng đọc mã (tiêu chí B) (N1)?
4. Cách nộp (file riêng hay nén `LAB07-<MaSV>.zip`) và hạn nộp.

## Điều kiện để PASS ở lượt sau
- Xử lý blocking 1: có test làm đột biến "phạt sau top-k/top-p" thất bại; test cũ được đổi tên/chú thích; README cập nhật số test nếu thay đổi.
- `verify.py LAB-07` không có ✗; `solution/` đạt 100% test; `LAB_TARGET=starter` mọi test bắt buộc FAIL.

## Phản hồi của tác giả
(lượt sửa 2, 2026-12-18, `lab-designer`)

**Blocking 1 — đã xử lý.**
- Thêm test `test_distribution_penalty_is_applied_before_top_k_and_top_p` (nhiệm vụ 2): `top_k=1, repetition_penalty=2.0, prev_ids=[0]` phải ra one-hot ở token 1; `top_p=0.3` cùng phạt phải ra one-hot ở token 1; `top_k=2` cùng phạt phải giữ 3 token do đồng hạng ở ngưỡng 1,5, ra `[0.2741, 0.4519, 0.2741, 0, 0]`. Kỳ vọng tính lại bằng NumPy: logits sau phạt `[1.5, 2.0, 1.5, 0.5, -1.0]`, softmax `[0.2440, 0.4023, 0.2440, 0.0898, 0.0200]`; top-p 0,3 cộng dồn tăng dần `0.0200 → 0.1098 → 0.3538 → 0.5977 → 1` nên chỉ giữ token 1. Đối chiếu thứ tự trong transformers 5.27.1 đã cài (`generation/utils.py`: `RepetitionPenaltyLogitsProcessor` dòng 1507, rồi trong khối `if generation_config.do_sample:` dòng 1632 mới thêm Temperature dòng 1648, Top-k dòng 1653, Top-p dòng 1657).
- Test cũ đổi tên thành `test_distribution_combines_penalty_and_temperature`, có chú thích rằng phạt và temperature giao hoán nên test này không kiểm thứ tự.
- Thử đột biến trong `/tmp` (đã xoá): bản "phạt sau top-k/top-p" thất bại đúng test mới (32/33). Bản "phạt sau temperature" vẫn đạt 33/33, đúng như kỳ vọng vì hai phép giao hoán.
- README nhiệm vụ 2 thêm một câu: phạt và temperature giao hoán, thứ tự quan trọng là phạt trước top-k/top-p; mục "Kiểm tay" thêm ví dụ `top_k=1, repetition_penalty=2.0`.
- Số test bắt buộc tăng từ 32 lên **33** (nhiệm vụ 1: 12, nhiệm vụ 2: **12**, nhiệm vụ 3: 9). Đã cập nhật bảng mục 3, tiêu đề nhiệm vụ 2, mục 4.1 (mốc 0–10 và phần làm ở nhà), mục 5, rubric A: 33/33 · 25–32 · 17–24 · 0–16 (giữ tỉ lệ 75% và 50% làm tròn lên), docstring và chú thích trong `tests/test_lab07.py`.

**Góp ý không bắt buộc.**
- N1 — đã xử lý, gộp vào các test có sẵn (không tăng số test): `softmax` với mọi phần tử `-inf` ném `ValueError`; `top_k_filter` với `k < 0`; `top_p_filter` với `min_tokens_to_keep=2`, không sửa đầu vào mảng NumPy, và ranh giới `<= 1 - p` (`[0, 0]`, `p = 0,5` giữ đúng 1 token); `generate_greedy` với prompt rỗng và ghi lại chuỗi mỗi bước để kiểm mô hình nhận **toàn bộ** chuỗi; `beam_search` với `num_steps=0`. Tên test đổi theo nội dung mới. Mỗi đột biến tương ứng (8 bản) nay đều làm đúng 1 test thất bại.
- N2 — đã sửa README Phần B bước 1: đặt tường minh `do_sample` và `repetition_penalty` cho mọi cấu hình, và `temperature`, `top_p`, `top_k=0` cho Sampling; Greedy và Beam không cần `top_k` vì `do_sample=False` thì các bước temperature, top-k, top-p không được thêm [W63]. Chú thích bước B2 trong `starter/phan_b_generate.py` sửa cho khớp. Câu tương tự trong `tuan-07.md` mục 3.7 nằm ngoài phạm vi lab, chưa sửa.
- N4 — đã sửa README mục 2: "Softmax (Tuần 4, mục 3.1: hàm kích hoạt; Tuần 5, mục 3.3: softmax trong attention)". Lỗi gốc ở `tuan-07.md` mục 2 dòng 28 nằm ngoài phạm vi lab, chưa sửa.
- N6 — đã bỏ [W55] khỏi câu về mô hình gợi ý, chỉ giữ [W54].
- N3 (lịch thực hành, đồng bộ LEC-07 mục 9), N5 (chạy thật Phần B, notebook dự phòng), N7 (hai placeholder) — để lại cho giảng viên quyết, như các câu hỏi 1, 2, 4 ở trên. Câu hỏi 3: các kiểm tra `ValueError` và "không sửa đầu vào" nay đã có test (tiêu chí A), rubric B vẫn giữ mô tả đọc mã.

**Kết quả chạy sau khi sửa.** `python -m pytest tests -q` (solution): 40 passed (33 bắt buộc + 7 tuỳ chọn). `LAB_TARGET=starter`: 40 failed, riêng `test_lab07.py` 33 failed, toàn bộ do `NotImplementedError`. `python scripts/verify.py LAB-07`: PASS (0 lỗi, 1 cảnh báo: 2 chỗ `[Cần bổ sung tài liệu…]` của N7).
