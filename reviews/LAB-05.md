# Phản biện LAB-05 — lần 4
VERDICT: PASS
Điểm: chính xác 5/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi: `curriculum/02-labs/lab-05/` (README, starter/, solution/, tests/), `curriculum/01-lectures/tuan-05.md` mục 9, `curriculum/00-syllabus/clo.json`, `course-progress.md` mục 2026-12-19 09:27 (quyết định thay giảng viên, phần LAB-05: coi là yêu cầu hợp lệ), lượt 3 và phản hồi tác giả trong tệp này. Không sửa sản phẩm.

## Kết quả chạy (đã chạy trong phiên này)
- `python scripts/verify.py LAB-05`: PASS, 0 lỗi, 1 cảnh báo (3 chỗ `[Cần bổ sung…]`: phiên bản Python/pytest dòng 24, tokenizer thật dòng 77, cách nộp dòng 119; đều là chỗ GV điền).
- Lời giải: 57/57 test đạt (25 bắt buộc + 32 tuỳ chọn).
- `LAB_TARGET=starter`: `tests/test_lab05.py` 25/25 FAIL, đều do `NotImplementedError: TODO`; toàn bộ 57/57 FAIL. Starter có 15 `raise NotImplementedError`, khớp README dòng 35.
- `starter/lab05_san.py` và `solution/lab05_san.py` giống hệt (`cmp`).
- Đột biến tự viết (sao chép cả cây lab vào /tmp, vì `conftest.py` ưu tiên `solution/` trên `sys.path`), chạy với 25 test bắt buộc: (1) `unk_rate` chia cho `len(vocab)` → FAIL `test_unk_rate_partial`; (2) `predict_shape` bỏ kiểm tra kiểu `int` của `embedding_dim` → FAIL `test_predict_shape_rejects_invalid_arguments` (nhận 4.0); (3) `rank_by_cosine` sắp `reverse=True` theo (cosine, tên) → FAIL `test_rank_by_cosine_tie_breaks_alphabetically`. Cả 3 bị bắt.
- Tính lại đáp án bằng lời giải: câu 1 (8/31; 9/34), câu 2 (`summarize_merges` 20/16/15; `why_chosen` từng vòng với cặp thứ hai (p,u)=17, (h,ug)=15, (p,un)=12), câu 3 `(4, 6, 8)` và `"TypeError"`, câu 4 thứ tự C 0,996 > A 0,984 > B 0,012. Khớp `solution/dap-an-bao-cao.md`. Tính tay vòng 2–3 của Ví dụ 1 cũng khớp.

## Tình trạng các ý của lượt 3
- B1 (Bloom): ĐÃ XỬ LÝ. README dòng 14–18, 37, 43, 52, 64, 115–118, 124 và đáp án câu 1–4 đều ghi CLO1 · Bloom 2, khớp `clo.json` (CLO1 bloom_level 2) và LEC-05 mục 9. Phần tự viết (Bloom 3) tách thành nhiệm vụ 5 tuỳ chọn, ghi rõ không làm minh chứng CLO1 (dòng 19, 69, 136), đúng quyết định 19/12. 7 hàm bắt buộc gọi mã có sẵn rồi đọc/so sánh kết quả, đúng mức Hiểu.
- B2 (lịch): ĐÃ XỬ LÝ. Bảng README dòng 83–91 dùng đúng mốc LEC-05 mục 9 (0–10 Quiz 2; 10–25 tokenizer; 25–45 BPE; 45–65 cosine; 65–85 embedding; 85–100 kiểm tra + câu 1 viết 5–8 dòng), tổng 100. Làm ở nhà ghi rõ: dòng 93 và nhãn từng câu báo cáo (câu 2–4 ở nhà).
- B3 (thang A): ĐÃ XỬ LÝ. 25 test bắt buộc (đếm lại: 8/6/5/6 theo nhiệm vụ 1–4, khớp README); dải 25 / 19–24 / 13–18 / 0–12 đúng làm tròn lên 75% (18,75) và 50% (12,5).
- B4/N6: ĐÃ XỬ LÝ theo quyết định (4); placeholder embedding đã bỏ.
- N1–N5, N7: ĐÃ XỬ LÝ (không còn artefact trước khi chạy; README dòng 137 trỏ đúng đáp án; giới hạn nối chuỗi ở dòng 50 và docstring `bpe_trace`; `[[]]` → `(1, 0, H)` có trong test dòng 158; Quiz 2 ở 0–10).

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
N1. **[tuan-05.md mục 9] LEC-05 chưa đồng bộ với LAB-05**: vẫn ghi LAB-05 "dự kiến, chưa biên soạn", "nhắc nộp notebook", môi trường Colab/PyTorch và placeholder nguồn cosine. README dòng 95 đã liệt kê; cần sửa trong FIN-01.
N2. **[tests/test_lab05.py dòng 163–169]** Chưa có ca chiều lô không phải số nguyên (ví dụ `predict_shape((2.0, 3), 4)`), dù README dòng 66 đặc tả `ValueError`. Thêm một dòng `pytest.raises`.
N3. **[README dòng 99–101]** Kỳ vọng ở bước 1 đúng cho `tests/test_lab05.py`; nên nhắc thêm rằng chạy cả `tests/` sẽ thấy 57 FAIL để sinh viên không hoang mang.
N4. 3 placeholder GV điền (xem trên) phải xong trước khi phát đề.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Xác nhận các quyết định biên soạn ở README dòng 7–11 (đã đặt theo uỷ quyền "tự quyết theo logic"); có cộng điểm khuyến khích cho nhiệm vụ 5 không?
2. Phiên bản Python/pytest, tokenizer subword cho phần tự làm, cách nộp và hạn nộp.

# Phản biện LAB-05 — lần 3
Điểm: chính xác 4/5 · căn chỉnh 2/5 · sư phạm 3/5 · đánh giá 3/5 · hình thức 3/5

Phạm vi đọc (chỉ sản phẩm và nguồn; không sửa file): `curriculum/02-labs/lab-05/` (README, starter/lab05.py, solution/lab05.py, solution/dap-an-bao-cao.md, tests/test_lab05.py), `curriculum/01-lectures/tuan-05.md` (mục 9), `curriculum/00-syllabus/clo.json`, `sources/registry.json` (W38–W42, S01), `reviews/LAB-05.md` (lượt 2).

Giới hạn kiểm tra: lệnh Bash bị từ chối quyền trong phiên này, nên KHÔNG chạy được `verify.py` và pytest. Kết quả tham chiếu là đầu phiên: verify PASS, 50 passed, 1 cảnh báo. Số test được đếm tĩnh (tests/test_lab05.py: 40 test, đúng 12/13/6/9 theo nhiệm vụ 1–4). Đếm `[Cần bổ sung]` tĩnh trong lab: 4 chỗ (README dòng 17, 60, 68, 123).

## Kiểm tra độc lập: trích dẫn và số liệu
- [W42] (scikit-learn, cosine_similarity): đã mở trang gốc bằng WebFetch. Khớp đúng công thức K(X, Y) = ⟨X, Y⟩ / (‖X‖·‖Y‖). README dòng 60 đúng.
- [W41], [W40], [W39], [S01]: đã kiểm ở lượt 2, không thay đổi nội dung được trích dẫn trong lượt này.
- Số liệu tính lại tay: cos(q,A) = 0,74/(0,9055·0,8307) ≈ 0,984; cos(q,B) ≈ 0,012; cos(q,C) ≈ 0,996. Khớp dap-an câu 4.
- Ví dụ 1 (LEC-05 mục 4) tính lại: vòng 1 (u,g)=20; vòng 2 (u,n)=16; vòng 3 (h,ug)=15. Khớp dap-an câu 2 và `test_bpe_three_merges_match_lecture`. Ví dụ 2 (attention): hàng 1 ≈ (1,660; 2,660), hàng 2 ≈ (2,340; 3,340). Khớp README dòng 64.
- Câu 1 của báo cáo: "Tôi muốn chuyển khoản liên ngân hàng." = 8 token theo từ; 31 ký tự không tính khoảng trắng (tính gồm dấu "."). "I want to transfer money to another bank." = 9 token; 34 ký tự. Khớp dap-an câu 1.
- Registry không có nhóm `exercise`/`exam` (kiểm bằng đọc tệp): README dòng 4 đúng khi ghi "không có bài cũ để cải biên".

## Đối chiếu lời giải và test (tĩnh)
- Starter có đúng 13 `raise NotImplementedError`, khớp 13 hàm/phương thức của README (10 bắt buộc + 3 tuỳ chọn). Starter không gợi ý lộ đáp án (N2 của lượt 1 đã xử lý).
- Lời giải đúng đặc tả: tie-break `min(counts, key=(-freq, pair))`; `merge_pair` gộp trái→phải; `lookup` sao chép và từ chối không phải int; `most_similar` duyệt theo tên đã sắp xếp; softmax trừ max.
- Test không lộ đáp án, không trùng nội dung đáp án báo cáo. Chưa xác nhận bằng thực thi (xem giới hạn).
- Biên chưa được bắt: `output_shape([[]])` trả `(1, 0, H)` (xem N4).

## Tình trạng các ý của lượt 2
- B1 (Bloom): CHƯA XỬ LÝ. README vẫn ghi "CLO1 · Bloom 2" cho nhiệm vụ 1–4 (dòng 8–12, 28, 34, 42, 48) và câu 2 báo cáo (dòng 119). Đáp án câu 2 vẫn ghi "Bloom 3" (dap-an dòng 13). Chờ quyết định GV.
- B2 (lịch và thời lượng): CHƯA XỬ LÝ về phía LEC-05. README mục 4.1 đã nêu khác biệt và "chưa đo". LEC-05 dòng 242–245 chưa đồng bộ, vẫn bảo chạy đoạn có sẵn và dòng 245 vẫn ghi "nhắc nộp notebook".
- B3 (thang điểm): CHƯA XỬ LÝ. README dòng 132 vẫn ghi "Khá (75%)" cho 32–39 test và "Đạt (50%)" cho 24–31 test.
- B4 (nguồn cosine): PHẦN LỚN ĐÃ XỬ LÝ. Công thức cosine đã có [W42] và đã đăng ký trong registry; đã kiểm trang gốc. Còn lại là placeholder về "cách lấy embedding từ mô hình" (README dòng 60) và LEC-05 dòng 243. Chuyển thành non-blocking (N6 bên dưới), vì lab nói rõ không dùng embedding thật.
- N1 (artefact): CHƯA. Vẫn có `.pytest_cache/` ở gốc lab, `solution/__pycache__/`, `tests/__pycache__/`.
- N2 (ghi chú đáp án): CHƯA. README dòng 141 vẫn ghi "đáp án tham chiếu chưa có file riêng", trong khi `solution/dap-an-bao-cao.md` đã có.
- N3 (ghép chuỗi đụng độ): CHƯA. `_merge_seq` nối `a+b`; không có test hay ghi chú.

## Vấn đề bắt buộc sửa (blocking)

1. **[README.md dòng 8–12, 28, 34, 42, 48, 119; solution/dap-an-bao-cao.md dòng 13] Mức Bloom mâu thuẫn trong ba tài liệu.** Bằng chứng: `clo.json` CLO1 = Bloom 2. README gắn Bloom 2 cho nhiệm vụ 1–4 (viết 10 hàm có kiểm thử, chiếm 8,0 điểm). Đáp án câu 2 ghi Bloom 3, README câu 2 ghi Bloom 2. LEC-05 dòng 236 và 247 khẳng định việc tự viết BPE là Bloom 3 và không dùng làm chuẩn CLO1. README dòng 139 chỉ ghi chú, không đổi nhãn. Đề xuất sửa: chờ GV chọn (câu hỏi 1); sau đó đồng bộ nhãn trong README, dap-an câu 2 và LEC-05 dòng 236, 247.

2. **[README.md dòng 74–99; tuan-05.md dòng 242–245] Lịch thực hành không khớp LEC-05 và thời lượng chưa đo.** Bằng chứng: LEC-05 dòng 242–243 yêu cầu chạy đoạn BPE và cosine có sẵn; README dòng 81–84 bắt sinh viên tự viết `count_pairs`, `merge_pair`, `lookup`, `output_shape`, `cosine_similarity`, `most_similar` trong khoảng 65 phút. README dòng 73 tự nhận "chưa đo". Câu 3 báo cáo (dòng 121) không có mốc thời gian (N5). Đề xuất sửa: GV quyết (câu hỏi 3); ghi quyết định vào README mục 4.1 và LEC-05 mục 9; sửa "nhắc nộp notebook" ở LEC-05 dòng 245 cho khớp README dòng 5 ("không dùng notebook").

3. **[README.md dòng 130–132; bảng tiêu chí A] Thang điểm tiêu chí A không khớp số test.** Bằng chứng: 40 test bắt buộc. "Khá (75%)" tương ứng 32–39 test (80%–97,5%); "Đạt (50%)" tương ứng 24–31 test (60%–77,5%). Nhãn phần trăm không đúng với dải số test. Đề xuất sửa: ghi mốc theo số test, ví dụ Giỏi 40 (6,0); Khá 30–39 (4,5); Đạt 20–29 (3,0); Chưa đạt 0–19 (0–1,5), bỏ cụm "75%" khi mô tả dải test. Cần GV đồng ý mốc (câu hỏi 5).

## Góp ý nên sửa (non-blocking)

N1. **[curriculum/02-labs/lab-05/.pytest_cache/, solution/__pycache__/, tests/__pycache__/] Artefact trong thư mục sản phẩm.** Xoá trước khi đóng gói hoặc thêm `.gitignore`. Đã nêu từ lượt 1.

N2. **[README.md dòng 139–141] Ghi chú đáp án stale.** Nói "chưa có file riêng" nhưng `solution/dap-an-bao-cao.md` đã có. Sửa README cho khớp; sau khi quyết B1, sửa nhãn Bloom câu 2 trong đáp án.

N3. **[solution/lab05.py `_merge_seq`, `bpe_train`] Ghép chuỗi có thể đụng độ.** `("a","bc")` và `("ab","c")` cùng thành `"abc"`. Không có test hay ghi chú giới hạn. Thêm câu giới hạn vào README mục 3 nhiệm vụ 2, hoặc biểu diễn token bằng tuple.

N4. **[solution/lab05.py `output_shape`] Biên `[[]]`.** Trả `(1, 0, H)`; đặc tả chỉ nói "lô rỗng". Làm rõ trong docstring/README hoặc thêm một test.

N5. **[README.md bảng mục 4] Câu 3 báo cáo không có mốc thời gian.** Ghi rõ làm ở lớp hay ở nhà.

N6. **[README.md dòng 60; tuan-05.md dòng 243] Placeholder về lấy embedding từ mô hình.** Lab nói không dùng embedding thật, nên có thể bỏ cụm này khỏi README dòng 60; LEC-05 dòng 243 cần bỏ placeholder hoặc đăng ký nguồn trước khi chốt (dòng 249 yêu cầu). Các placeholder còn lại trong lab (dòng 17 phiên bản Python/pytest, dòng 68 mô hình tokenizer, dòng 123 cách nộp) là chỗ GV cần điền, không chặn PASS nếu GV đã chấp nhận.

N7. **[README.md dòng 77; tuan-05.md dòng 234] Quiz 2.** README xếp Quiz 2 vào 0–10 phút, LEC-05 đặt ở 10 phút đầu nhưng giờ bảng lại khác (LEC-05 dòng 240 ghi 0–10). Thống nhất giữa hai tài liệu.

## Câu hỏi cho giảng viên (cần con người quyết)

1. **Mức Bloom (B1).** (a) Giữ tự viết mã và nâng nhãn nhiệm vụ 1–4 lên Bloom 3, giữ CLO1 Bloom 2 với câu hỏi lý thuyết làm chuẩn; hay (b) hạ hoạt động xuống chạy-và-giải-thích như LEC-05 mục 9?
2. **Tự viết hay chạy code có sẵn (B2).** Chấp nhận 100 phút với mốc hiện tại, hay chuyển thêm việc về nhà?
3. **Thang điểm (B3).** Đồng ý mốc 40 / 30–39 / 20–29 / 0–19?
4. **Mô hình và tokenizer ngoài lớp (README dòng 68), cách nộp và hạn nộp (dòng 123).** Vẫn là placeholder.
5. **Chạy thử trước khi phát đề.** GV có máy hoặc Colab để chạy `LAB_TARGET=starter python -m pytest tests -q` và đo thời gian thực tế không?

## Điều kiện để PASS ở lượt sau
- B1, B2, B3 được sửa, hoặc GV chốt phương án bằng văn bản và README, dap-an, LEC-05 khớp nhau.
- Chạy lại được `verify.py LAB-05` (không có ✗) và pytest: `LAB_TARGET=starter` kỳ vọng 40 lỗi `NotImplementedError` trước khi làm; `LAB_TARGET=solution` đạt 50/50. Lượt này không chạy được do quyền Bash bị từ chối.
- Xử lý N1 và N2 trước khi đóng gói.

## Phản hồi của tác giả (lượt thử mới)
Căn cứ: quyết định của người biên soạn theo uỷ quyền của giảng viên ("tự quyết theo logic", `course-progress.md` mục ngày 2026-12-19 09:27, phần LAB-05). README ghi rõ các quyết định này ở đầu tệp; giảng viên có thể đảo.

- **B1 (Bloom) — đã sửa.** Giữ CLO1 · Bloom 2 như `clo.json`. Phần bắt buộc đổi sang khung LEC-05 mục 9: chạy và giải thích mã có sẵn `lab05_san.py` (mới, giống hệt trong `starter/` và `solution/`: `tokenize_word`, `tokenize_char`, `bpe_trace`, `in_bang_bpe`, `cosine`, `EmbeddingTable`). Sinh viên viết 7 hàm nhỏ đọc/diễn giải kết quả: `token_counts`, `unk_rate`, `summarize_merges`, `why_chosen` (so cặp được gộp với cặp đứng thứ hai), `rank_by_cosine`, `predict_shape` (quy tắc $(*, H)$), `lookup_error_kind`. Các hàm tự viết `count_pairs`, `merge_pair`, `bpe_train`, `bpe_encode`, `cosine_similarity`, `most_similar`, `softmax`, `scaled_dot_product_attention` thành nhiệm vụ 5 tuỳ chọn (Bloom 3, không tính điểm). Mọi nhãn Bloom trong README và đáp án câu 1–4 đều là Bloom 2; đáp án câu 2 đổi từ Bloom 3 sang Bloom 2 và thêm kết quả `why_chosen` từng vòng.
- **B2 (lịch 100 phút) — đã sửa.** Bảng mục 4 dùng đúng mốc LEC-05 mục 9 (0–10 Quiz 2; 10–25 tokenizer; 25–45 BPE; 45–65 cosine; 65–85 embedding; 85–100 kiểm tra và báo cáo câu 1). Mỗi khối chỉ chạy mã có sẵn và 1–2 hàm vài dòng. Báo cáo câu 2–4 và nhiệm vụ 5 ghi rõ làm ở nhà (đồng thời xử lý N5). LEC-05 không sửa trong lượt này (ngoài phạm vi); README liệt kê các khác biệt còn lại (dòng 241 Colab/PyTorch, 245 "nhắc nộp notebook", 236/247 gắn tự viết BPE với LAB-05, 243 placeholder cosine) để sửa trong FIN-01.
- **B3 (thang A) — đã sửa.** 25 test bắt buộc; dải theo cách chia của lab 6–14 (làm tròn lên 75% và 50%): Giỏi 25/25 (6,0); Khá 19–24 (4,5); Đạt 13–18 (3,0); Chưa đạt 0–12 (0–1,5). Bỏ nhãn "Khá (75%)/Đạt (50%)" trong tiêu đề cột.
- **B4/N6 (cosine) —** cosine coi là kiến thức toán nền; S01 không có mục riêng (đã tìm trong `sources/md/S01-...md`); [W42] giữ làm đối chiếu công thức. Bỏ placeholder "cách lấy embedding từ mô hình".
- **N1** đã xoá `.pytest_cache/` và các `__pycache__/`. **N2** README trỏ đúng `solution/dap-an-bao-cao.md`. **N3** ghi giới hạn nối chuỗi `a + b` trong docstring `bpe_trace` và README nhiệm vụ 2. **N4** docstring `output_shape` và README nêu `[[]]` → `(1, 0, H)`; test `predict_shape` đối chiếu cả trường hợp này. **N7** Quiz 2 ở 0–10 phút, khớp LEC-05 dòng 240.
- Placeholder còn lại (3): phiên bản Python/pytest, tokenizer thật ngoài lớp, cách nộp và hạn nộp — chờ giảng viên.

Kiểm chứng (đã chạy): `python scripts/verify.py LAB-05` PASS, không có ✗ (1 cảnh báo về 3 placeholder). Lời giải 57/57 (25 bắt buộc + 32 tuỳ chọn). `LAB_TARGET=starter`: 25/25 test bắt buộc FAIL (`NotImplementedError`). Đột biến tự viết trong /tmp, chạy với test bắt buộc: (1) `why_chosen` chọn cặp thứ hai bằng `max` theo (tần suất, cặp) → 1 test FAIL (hòa theo từ điển); (2) `token_counts` đếm ký tự bằng `len(text)` → 3 FAIL; (3) `rank_by_cosine` bỏ khoá phụ theo tên → 1 FAIL; (4) `predict_shape` đặt H lên đầu → 3 FAIL. Đã dọn thư mục đột biến.
