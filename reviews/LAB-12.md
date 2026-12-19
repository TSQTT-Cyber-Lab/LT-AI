# Phản biện LAB-12 — lần 1
VERDICT: PASS
Điểm: chính xác 5/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi đọc (không sửa sản phẩm): toàn bộ `curriculum/02-labs/lab-12/` (README, `du_lieu/` gồm `kho-tuan12/` và `cau_hoi_vang_vd6.json`, `starter/` 7 tệp, `solution/` 7 tệp gồm `dap-an-bao-cao.md`, `tests/` 3 tệp); `curriculum/00-syllabus/clo.json` (CLO5 mức 5, CLO6 mức 6); đề cương dòng 70 (tuần 12) và mục 7.3 (A1: mỗi lab 10 điểm, test 60%, mã và nhận xét 40%); `curriculum/01-lectures/tuan-12.md` (mục 3.3, Ví dụ 1–6, câu ôn tập 2–6, mục 9); `reviews/LEC-12.md`, `reviews/LAB-07.md`, `reviews/LAB-09.md`, `reviews/LAB-11.md`; `sources/registry.json` (W23, W26, W46, W97, W109–W117). Chưa có review LAB-12 trước đó.

## Kết quả chạy độc lập
Môi trường đã cài: Python 3.13.18, `langchain` 1.7.0, `langchain-core` 1.9.5, `langchain-text-splitters` 1.2.0, `langgraph` 1.3.4, `langgraph-checkpoint` 4.4.1, pydantic 2.13.5, NumPy 2.5.3, scikit-learn 1.10.0, pytest 9.1.1. Khớp đúng bảng phiên bản ở README mục 2.

- Lời giải: `python -m pytest tests -q` → **49 passed** (45 bắt buộc + 4 tuỳ chọn).
- Starter: `LAB_TARGET=starter python -m pytest tests/test_lab12.py -q` → **45 failed**. Riêng `test_bo_cau_hoi_vang_cua_sinh_vien_hop_le` trượt vì `AssertionError` (mẫu rỗng), các test khác trượt vì `NotImplementedError`. Không có lỗi import. Tuỳ chọn: 4 failed. README mục 4.1 chỉ ghi "Thấy 45 test FAIL", không gán hết cho `NotImplementedError`, nên không lặp lại góp ý 1 của LAB-09.
- Đếm tĩnh: starter có 25 `raise NotImplementedError` (nhiệm vụ 1: 5, nhiệm vụ 2: 7, nhiệm vụ 3: 5, nhiệm vụ 4: 6 gồm validator, nhiệm vụ 5: 2). Khớp "25 hàm/phương thức có TODO". `test_lab12.py` có 45 = 11 + (14 + 1 bộ câu hỏi vàng) + 10 + 9; `test_optional_lab12.py` có 4. Khớp bảng mục 3, tiêu đề từng nhiệm vụ, mục 4.1, mục 5 và rubric A.
- `diff -r du_lieu/kho-tuan12 ../lab-11/du_lieu/kho-tuan12`: **giống hệt**. `nhung_gia.py` giống hệt bản của LAB-11. Bốn tệp cho sẵn (`nhung_gia.py`, `he_rag_gia.py`, `mo_hinh_gia.py`, `goi_gemini.py`) trùng từng byte giữa `starter/` và `solution/`. `cau_hoi_vang_vd6.json` khớp danh sách `VANG` trong `evals_rag.py` (bài giảng dòng 454–466).
- `python scripts/verify.py LAB-12`: **PASS (0 lỗi, 1 cảnh báo)**. Cảnh báo là 5 chỗ `[Cần bổ sung tài liệu…]` hợp lệ: phiên bản Python phòng máy, định nghĩa MB, PDF nhúng có tính vào 20 MB hay không, giới hạn Files API, cách và hạn nộp.

## Tính lại độc lập (NumPy/scikit-learn, script riêng trong /tmp, không gọi hàm của lời giải) — khớp hết
- Ví dụ 3 (ma trận 0/1 bằng NumPy): Hit@1 0,4; Hit@3 0,8; Recall@3 0,7; Recall@5 0,8; Precision@3 0,3333; MRR 0,5667.
- Ví dụ 4: trung bình 2,015; `np.quantile` p50 1,35, p95 6,935. Câu ôn tập 5: p50 1,1, p95 3,325.
- Kappa (`cohen_kappa_score`): Ví dụ 5 cho 0,5714; câu ôn tập 6 cho 0,3182 = 0,14/0,44. Đáp án câu 4(c): $p_o$ 0,9167, $p_e$ 0,5278, $\kappa$ 0,8235.
- Faithfulness, ví dụ 4 khẳng định của test: con số "15" và "10" không có trong ngữ cảnh, nên chỉ khẳng định thứ 4 bị loại; F = 0,75. Ba khẳng định còn lại có tỉ lệ âm tiết 1,0.
- Ví dụ 6 bằng vòng lặp riêng trên `tao_he_thong`: A cho Hit@3 0,875, MRR 0,5833, tỷ lệ đúng 0,3; B cho MRR 0,6458, tỷ lệ đúng 0,5. Khớp bài giảng và README.
- `dap-an-bao-cao.md`: chạy lại cả 4 cấu hình (A, B, chỉ ghép lịch sử, chỉ đổi ngưỡng) trên Ví dụ 6 và bộ mẫu M01–M12. Bảng câu 1, điểm top-1 câu 2 (M06 0,1890 … M12 0,3639), bảng câu 3 (hồi quy M05 ở ngưỡng 0,27) và số liệu câu 5 đều khớp: 3.950 / 42.900 / 1.100 / 20.100 token; `token_tep` 53.256; `kiem_tra_gioi_han` = []. Ví dụ câu 4(b) có `cham_tu_khoa` trả True, như đáp án ghi.

## Đối chiếu giới hạn Gemini (WebFetch 2026-12-19; công cụ trả **bản lưu đệm**)
- [W110] (lưu đệm 2026-11-01, cập nhật 2026-10-09): 20MB cho "text prompts, system instructions, and inline bytes"; 3.600 tệp ảnh mỗi yêu cầu; 5 MIME png/jpeg/webp/heic/heif; 258 token nếu cả hai chiều ≤ 384; ô 768×768; đơn vị cắt "floor(min(width, height) / 1.5)"; 960×540 có c = 360 và 3 × 2 ô; prompt văn bản đặt sau ảnh.
- [W111] (lưu đệm 2026-11-01, cập nhật 2026-10-09): "up to 50MB or 1000 pages", "applies to both inline data and Files API uploads"; 258 token mỗi trang; trang **không** nêu 20 MB.
- [W112] (lưu đệm 2026-11-02, cập nhật 2026-10-19): đủ 13 MIME như hằng `MIME_AM_THANH`; tối đa 9,5 giờ mỗi prompt; 32 token mỗi giây; "maximum request size is 20 MB, which includes text prompts, system instructions, and files provided inline".
- Mọi hằng số trong README mục 3 nhiệm vụ 4 và trong `lab12.py` khớp bài giảng mục 3.3, Ví dụ 2(c) và ba trang nguồn.
- **Ba quy ước tự đặt đều được ghi là giả định, không trình bày như sự thật.** README có mục riêng "Quy ước của bài (không có trong nguồn, cần theo đúng để test khớp)": (1) MB = 1024², kèm `[Cần bổ sung…]`; (2) PDF nhúng không tính vào 20 MB, kèm lý do và `[Cần bổ sung…]`; (3) làm tròn lên số giây âm thanh được ghi "là quy ước của bài". Quy ước c = 0 → 1 cũng được ghi rõ. Mã nguồn chú thích `MB` là "quy ước của bài (xem README)".

## API langgraph/langchain đã cài
- `create_agent(model, tools=None, *, system_prompt, …, checkpointer, …)` có tham số `checkpointer`. `InMemorySaver` nằm ở `langgraph.checkpoint.memory`. `trim_messages(..., strategy, start_on, include_system, token_counter)` khớp cách dùng. `get_state(config).values` trả `{}` cho thread mới, nên `lich_su_thread` ra `[]`. Hướng dẫn import ở README bước 5 đúng.

## Thử đột biến (3 bản mới, mỗi bản là bản sao lời giải trong thư mục tạm, chạy 45 test bắt buộc với `LAB_TARGET=<thư mục tạm>`)
| # | Đột biến | Kết quả |
|---|---|---|
| M1 | `cham_tu_khoa` câu ngoài phạm vi so `tra_loi.strip() == CAU_TU_CHOI`, trái README ("không cắt khoảng trắng") | **Sống (45/45)** |
| M2 | `chay_bo_evals` tính `F` cho mọi câu có trả lời khác câu từ chối, kể cả câu `ngoai_pham_vi` | **Sống (45/45)** |
| M3 | `giam_khao_gia_lap` tính tỉ lệ trên danh sách âm tiết (có lặp) thay vì trên tập | **Sống (45/45)** |

Cả ba là khe hở ở chi tiết đặc tả, không ở kiến thức trọng tâm, nên không chặn (cùng cách xử lý với LAB-11). M2 đáng sửa nhất: nó làm đổi `trung_thuc_tb` mà sinh viên ghi vào bảng câu 1. Xem N1.

## Căn chỉnh, sư phạm, đánh giá
- `clo.json`: tuần 12 có CLO5 (mức 5) và CLO6 (mức 6). Phần lập trình gắn Bloom 3. Báo cáo câu 2 và 4 gắn Bloom 4, câu 3 gắn Bloom 5, câu 5 gắn Bloom 6. Nhãn khớp giữa README, `starter/bao-cao.md` và `dap-an-bao-cao.md`. Bám đúng đề cương dòng 70 ("Lab xây bộ ≥10 câu Evals và đo; peer review kết quả") qua bộ ≥10 câu vàng và phiếu peer review ở phút 80–95.
- Rubric khớp đề cương 7.3: A 6,0 (test), B 2,0 và C 2,0. Dải A tính theo số test: 45 / 34–44 / 23–33 / 0–22 (≈75% = 33,75 → 34; 50% = 22,5 → 23). Có câu giải thích phần trăm là tỉ lệ điểm.
- Test không lộ đáp án báo cáo. Số Ví dụ 6 mà test và README nêu chính là số bài giảng đã công bố. Bộ câu hỏi vàng mẫu chỉ có trong `solution/`. Test bộ câu hỏi vàng kiểm bằng quy tắc riêng, không gọi hàm của sinh viên.
- Khối lượng: trên lớp có Nhiệm vụ 1 và 2, bộ câu hỏi vàng và peer review, kèm phương án dự phòng ở phút 60. Ở nhà còn kappa, nhiệm vụ 3 và 4 (11 hàm, gồm agent và Pydantic) và 5 câu báo cáo có chấm tay ≥10 câu. Tổng 23 hàm bắt buộc (LAB-11: 15). Khả thi nhưng nặng, và README chưa ước lượng giờ làm ở nhà (N2).

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
1. **[tests/test_lab12.py] Bịt ba đột biến sống mà không thêm test (giữ 45):**
   - M2: trong `test_chay_bo_evals_tai_lap_vi_du6_cau_hinh_a`, thêm `assert [d["F"] for d in dong] == [1.0, 1.0, None, 1.0, None, 1.0, 1.0, 1.0, None, None]` (Q09 là câu ngoài phạm vi trả lời sai, phải ra `None`) và `assert tong["trung_thuc_tb"] == pytest.approx(1.0)`.
   - M1: trong `test_cham_tu_khoa_ngoai_pham_vi_phai_dung_cau_tu_choi`, thêm `assert lab12.cham_tu_khoa(m, CAU_TU_CHOI + " ") is False`.
   - M3: trong `test_giam_khao_gia_lap_so_lieu_va_nguong`, thêm `assert lab12.giam_khao_gia_lap("alpha beta beta", "alpha") is True` (tính trên tập: 1/2 ≥ 0,5; tính trên danh sách: 1/3).
2. **[README mục 4.1] Thêm ước lượng thời gian phần làm ở nhà** (như LAB-09), ví dụ theo từng mục: kappa, nhiệm vụ 3, nhiệm vụ 4, chấm tay ≥10 câu, 5 câu báo cáo. Đối chiếu với "dự kiến 90 giờ tự học" của đề cương dòng 10 (khoảng 6 giờ mỗi tuần, đã gồm đồ án). 30 phút cho 6 hàm của nhiệm vụ 2 (có regex 4 bước và `chay_bo_evals`) là chặt. Phương án dự phòng ở phút 60 đã có, nên chỉ cần ghi rõ.
3. **[README nhiệm vụ 4, quy ước 2] Nêu thêm câu chữ của [W112].** Trang âm thanh tính 20 MB trên "files provided inline" (không giới hạn loại tệp), nên câu này nghiêng nhẹ về phía PDF nhúng cũng bị tính. Lập luận hiện chỉ dựa vào việc [W111] không nói đến 20 MB. Quy ước vẫn hợp lệ vì đã ghi là giả định và có `[Cần bổ sung…]`, nhưng nên nêu cả hai phía.
4. **[README nhiệm vụ 3, `lich_su_thread`] Chưa nêu hành vi khi trợ lý không có bộ nhớ.** Với `co_bo_nho=False`, lời giải ném `ValueError: No checkpointer set` (đã chạy thử), README không nói, cũng không có test. Thêm nửa câu, hoặc ghi "chỉ dùng với trợ lý có bộ nhớ".
5. **[README báo cáo câu 2] "điểm top-1 nếu cần" không có trong bảng của `chay_bo_evals`.** Nên chỉ chỗ lấy: `he_thong(muc)["diem"][0]` (khoá `diem` của `he_rag_gia.py`).
6. **[tests/test_lab12.py dòng 147] Tiêu đề khối "Nhiệm vụ 2 … (14 test)"** trong khi README tính 15 (gồm test bộ câu hỏi vàng ở khối riêng). Ghi "(14 test + 1 test bộ câu hỏi vàng bên dưới)" cho khỏi lệch khi đếm.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Khối lượng: giữ đủ 23 hàm bắt buộc, hay chuyển một phần nhiệm vụ 4 (ví dụ `xay_yeu_cau`) sang tuỳ chọn?
2. Với các quy ước giới hạn Gemini (MB = 1024², PDF nhúng không tính vào 20 MB), thầy có muốn kiểm bằng một lần gọi API thật trước khi phát bài không?
3. Còn các chỗ `[Cần bổ sung…]`: phiên bản Python và cách cài gói ở phòng máy; cách nộp và hạn nộp. Tiêu chí A chấm theo bậc hay theo tỉ lệ số test (câu hỏi chung đã nêu ở LAB-11)?

Ghi chú dọn dẹp: đã xoá `__pycache__` (solution/starter/tests) và `.pytest_cache` trong thư mục lab, cùng thư mục tạm `/tmp/lab12chk` (script độc lập và 3 bản đột biến).
