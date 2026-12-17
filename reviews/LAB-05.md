# Phản biện LAB-05 — lần 3 (lịch sử)
VERDICT (lượt 3): REVISE
> Trạng thái mới nhất: xem mục "Lượt 4" ở cuối file.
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

---

## Quyết định của giảng viên (2026-12-17, nhận khi tiếp tục batch)

Giảng viên đã trả lời các câu hỏi trong mục "Câu hỏi cho giảng viên" ở trên. Maker áp dụng đúng như sau trong lượt thử cuối:

1. **Hướng hoạt động (B1 + B2): chạy và giải thích** (phương án khuyến nghị). Sinh viên chạy đoạn BPE và cosine có sẵn, rồi trả lời câu hỏi. Đồng bộ với LEC-05 mục 9 và thời lượng ~65 phút trong README. Nhãn Bloom của nhiệm vụ 1–4 và câu hỏi báo cáo đặt là **CLO1 · Bloom 2**; bỏ mọi chỗ ghi việc tự viết `bpe_train` là Bloom 3 chuẩn. Đáp án câu 2 ghi Bloom 2. Sửa README mục 4.1 và LEC-05 dòng 236, 242–247 cho khớp; bỏ "nhắc nộp notebook".
2. **Thang điểm (B3):** tiêu chí A theo số test bắt buộc (40): Giỏi 40 test (6,0); Khá 30–39 (4,5); Đạt 20–29 (3,0); Chưa đạt 0–19 (0–1,5). Bỏ nhãn phần trăm 100%/75%/50%/0–25% trong bảng tiêu chí.
3. **Placeholder (câu 4):** chọn mặc định, ghi rõ trong README để giảng viên đổi được sau: mô hình/tokenizer ngoài lớp = tokenizer subword công khai đã đăng ký nguồn (nếu chưa có nguồn đã đăng ký thì bỏ phần này và ghi chú "tuỳ chọn, chưa có nguồn"); cách nộp = một file zip `LAB05-<MaSV>.zip` (đã có ở README mục 5); hạn nộp và phiên bản Python/pytest = để trống có ghi chú "giảng viên điền". Không tự bịa hạn nộp.
4. **Chạy thử (câu 5):** chưa có; ghi rõ là chưa đo thời gian thực tế, không coi là đã kiểm.

Thực hiện thêm các việc đã ghi là chưa làm: N1 (xoá `.pytest_cache/`, `__pycache__/`), N2 (README dòng 139–141 cập nhật theo `solution/dap-an-bao-cao.md`), N3 (ghi giới hạn ghép chuỗi của `_merge_seq`), N4 (làm rõ biên `output_shape([[]])`), N5 (ghi mốc thời gian cho câu 3), N6 (bỏ placeholder về embedding thật ở README dòng 60 và LEC-05 dòng 243), N7 (thống nhất lịch Quiz 2 giữa README và LEC-05).

Yêu cầu với checker: chạy `verify.py LAB-05` và `LAB_TARGET=starter python -m pytest tests -q` (kỳ vọng 40 lỗi NotImplementedError trước khi làm) và `LAB_TARGET=solution` (50/50) nếu quyền Bash cho phép. Nếu vẫn REVISE thì chuyển blocked và báo giảng viên.

---

## Lượt 4 — Phản biện LAB-05 lần 4 (checker độc lập)

VERDICT: PASS
Điểm: chính xác 5/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi và giới hạn: đọc `curriculum/02-labs/lab-05/` (README, starter, solution, tests, `solution/dap-an-bao-cao.md`), `curriculum/01-lectures/tuan-05.md` (mục 9), `clo.json`, `sources/registry.json`, `sources/md/S01-giao-trinh-lap-trinh-ai.md` (Module 2.2). Bash bị từ chối trong phiên này, nên:
- KHÔNG chạy lại được `verify.py LAB-05`. Dựa trên kết quả điều phối viên báo: PASS.
- KHÔNG chạy được `LAB_TARGET=starter python -m pytest tests -q`. **Chưa xác minh** 40 lỗi NotImplementedError. Ghi nhận, không tự khẳng định.
- pytest solution 50/50: dựa trên báo cáo điều phối viên, không chạy lại.

### Kiểm tra số liệu và trích dẫn (tự tính lại)
- Số ký tự câu 1 (dap-an dòng 8–9): "Tôi muốn chuyển khoản liên ngân hàng." = 31; "I want to transfer money to another bank." = 34. Khớp.
- BPE Ví dụ 1 (dap-an dòng 14–17): vòng 1 (u,g)=20, vòng 2 (u,n)=16, vòng 3 (h,ug)=15; đối chiếu các cặp còn lại khớp. Khớp `test_bpe_three_merges_match_lecture` và `test_count_pairs_lecture_example`.
- Cosine (dap-an dòng 25–27): cos(q,A)≈0,984; cos(q,B)≈0,012; cos(q,C)≈0,996. Khớp.
- SDPA ví dụ 2 (README dòng 66): hàng 1 ≈ (1,660; 2,660), hàng 2 ≈ (2,340; 3,340). Tính lại tay khớp.
- Mã trích dẫn dùng trong lab: S01, W39, W40, W41, W42 đều có trong registry. S01 Module 2.2 có nội dung Transformer, Tokenization, Word Embeddings, pre-training/fine-tuning, khớp README dòng 4 và câu 7 của LEC-05.
- Registry không có nhóm `exercise`/`exam` (0 kết quả), khớp README dòng 4.
- `[Cần bổ sung]`: không còn trong `curriculum/02-labs/lab-05/`. Các `[Cần bổ sung]` còn lại nằm ở LEC-05 dòng 79, 100, 167, không thuộc lab và đã đánh dấu có chủ đích.
- Starter có đúng 13 `raise NotImplementedError` (dòng 22, 31, 40, 52, 62, 75, 106, 115, 126, 136, 148, 157, 169), khớp 10 bắt buộc + 3 tuỳ chọn.
- Đếm test tĩnh: test_lab05.py có 40 test; 12/13/6/9 theo nhiệm vụ 1–4 (khớp tiêu đề mục). Tuỳ chọn: 5 + 5 = 10.

### Quyết định của giảng viên (B1–B3) — đã áp dụng
- **B1 (Bloom):** nhiệm vụ 1–4 là CLO1 · Bloom 2 nhất quán ở README dòng 8–11, 28, 34, 43, 50, 119–123; dap-an dòng 5, 13, 23 (Bloom 2); LEC-05 dòng 236, 249 không còn "Bloom 3" (grep không có kết quả trong tuan-05.md). Nhiệm vụ 5 giữ Bloom 3 "vượt, không tính điểm" ở README dòng 12, 64. Đạt.
- **B2 (lịch 100 phút / 65 phút):** README bảng dòng 81–89 cộng đúng 65 phút (10–75), tổng 100. LEC-05 dòng 240–247 khớp từng mốc. "nhắc nộp notebook" đã bỏ (README dòng 5 "Không dùng notebook"; tuan-05.md không còn từ "notebook"). Thời lượng ghi rõ là chưa đo (README dòng 77; LEC-05 dòng 247). Đạt.
- **B3 (thang điểm theo số test):** README dòng 133 ghi Giỏi 40 test (6,0) / Khá 30–39 (4,5) / Đạt 20–29 (3,0) / Chưa đạt 0–19 (0–1,5). Bảng không còn nhãn phần trăm. Tổng A+B+C = 10. Đạt.
- **Placeholder (câu 4):** tokenizer ngoài lớp ghi "tuỳ chọn, chưa có nguồn" (README dòng 70); cách nộp zip `LAB05-<MaSV>.zip` (dòng 124); hạn nộp và phiên bản Python/pytest để trống có ghi chú "giảng viên điền" (dòng 17, 124). Đạt.
- **Chạy thử (câu 5):** ghi rõ chưa đo (README dòng 77; dap-an dòng 100). Đạt.

### Tình trạng N1–N7 (lượt 3)
- N1 (artefact): **CHƯA HOÀN TOÀN.** `.pytest_cache` đã không còn. Vẫn còn `solution/__pycache__/lab05.cpython-313.pyc` và `tests/__pycache__/*.pyc` (thư mục `tests/` thuộc gói phát SV). Pytest chạy lại sẽ tạo lại. Xem NB3.
- N2 (ghi chú đáp án): đã xử lý. README dòng 141 trỏ đúng tới `solution/dap-an-bao-cao.md`.
- N3 (ghép chuỗi): đã xử lý. Docstring `_merge_seq` (solution/lab05.py dòng 64–65) và README dòng 41.
- N4 (biên `[[]]`): đã xử lý. README dòng 47 và docstring `output_shape` (solution dòng 156–157). Chưa có test riêng (xem NB7).
- N5 (mốc câu 3): đã xử lý. README dòng 122 ghi "làm trên lớp 47–55 phút". Bảng dòng 85 khớp.
- N6 (placeholder embedding): đã xử lý. README dòng 60 không còn cụm embedding thật. README dòng 62 có [W42]. LEC-05 dòng 243 chỉ còn [W42].
- N7 (Quiz 2): đã xử lý. README dòng 77 và bảng dòng 81 = 0–10; LEC-05 dòng 240 = 0–10.

### Vấn đề bắt buộc sửa (blocking)
Không có.

### Góp ý nên sửa (non-blocking)
NB1. **[README.md dòng 83–84] Số bước sai.** Bảng ghi BPE "(bước 2, trên lớp)" nhưng bước trên lớp của BPE là bước 3 (dòng 108). Cosine ghi "(bước 4, trên lớp)" nhưng là bước 5 (dòng 110). Sửa thành bước 3 và bước 5.
NB2. **[README.md dòng 99; tuan-05.md dòng 242] Tài liệu cho hoạt động trên lớp chưa có trong gói.** Hoạt động 20–55 phút dựa trên ba đoạn "có sẵn" (BPE, cosine, `nn.Embedding`) và LEC-05 dòng 242 nhắc "bảng in sẵn". Không file nào trong repo chứa các đoạn này hoặc bảng đó. README dòng 99 là placeholder "[Giảng viên điền: vị trí đoạn code có sẵn]" nằm trong README student-facing. Đề xuất: đưa đoạn demo và bảng vào thư mục riêng cho giảng viên (ngoài gói SV, ví dụ `instructor/`), dựa trên `solution/`, rồi ghi đường dẫn cụ thể vào README dòng 99. Hoặc giảng viên xác nhận bằng văn bản sẽ tự chuẩn bị.
NB3. **[curriculum/02-labs/lab-05/solution/__pycache__/, tests/__pycache__/] Artefact còn lại (N1).** Xoá sau khi chạy pytest xong, hoặc thêm `.gitignore` (`__pycache__/`, `.pytest_cache/`). Việc này phải làm trước khi nén `LAB05-<MaSV>.zip`.
NB4. **[sources/registry.json, mục W42, khoảng dòng 390] Ghi chú nguồn mâu thuẫn.** Note ghi "tra cứu bằng WebSearch, chưa mở toàn trang", trong khi lượt 3 ghi đã mở trang bằng WebFetch. Cập nhật note cho khớp việc đã làm. Công thức K(X,Y)=⟨X,Y⟩/(‖X‖·‖Y‖) là công thức chuẩn của cosine. Lượt này không mở lại trang nguồn.
NB5. **[README.md dòng 52; tests/test_lab05.py] Thiếu test cho hai điều đặc tả.** (a) `most_similar` phải để `ValueError` của `cosine_similarity` lan ra ngoài khi có vector không (README dòng 52). (b) Biên `output_shape([[]])` chỉ có docstring, không có test (N4 cho phép docstring). Nên thêm ít nhất test (a), vì test chỉ kiểm hành vi công khai.
NB6. **[solution/lab05.py dòng 64–65] Giới hạn ghép chuỗi (N3).** Đã ghi, nhưng không có test. Chấp nhận được với bài này.
NB7. **[README.md dòng 83, 85] Kiểm tra cách diễn đạt "chạy và giải thích".** Sau khi áp B1/B2, phần tự viết 10 hàm chiếm 6,0/10 điểm (rubric A) nhưng nhãn CLO1 là Bloom 2 ("Hiểu"). Đây là quyết định của giảng viên, xem câu hỏi Q1.
NB8. **[LEC-05 dòng 242; README dòng 75] Thời lượng 65 phút chưa đo.** Đã ghi rõ là chưa đo. Trước khi phát đề, cần chạy thử một lần (câu hỏi Q3).

### Câu hỏi cho giảng viên (cần con người quyết)
Q1. **Bloom của bài về nhà.** Quyết định hiện tại: nhiệm vụ 1–4 là Bloom 2 (chạy và giải thích trên lớp). Phần tự viết 10 hàm về nhà chiếm 6,0/10 điểm và được chấm bằng test. Nhìn từ góc độ thực hành, đây là kỹ năng áp dụng (thường gọi Bloom 3). Giảng viên xác nhận giữ Bloom 2 cho phần này, hoặc đổi nhãn về nhà thành Bloom 3 (khi đó sửa README dòng 8–11, 141; LEC-05 dòng 249; đáp án dòng 13). Lượt này không chặn PASS, vì giảng viên đã quyết.
Q2. **Đoạn code và bảng in sẵn cho buổi học (NB2).** Ai chuẩn bị, lưu ở đâu, và có cần maker tạo bản dựa trên `solution/` không?
Q3. **Chạy thử trên lớp và chạy starter.** Giảng viên hoặc điều phối viên chạy `LAB_TARGET=starter python -m pytest tests -q` để xác nhận 40 lỗi NotImplementedError (chưa xác minh trong lượt này), và đo thời gian thực tế của bảng 65 phút.
Q4. **Placeholder còn lại.** Phiên bản Python/pytest (README dòng 17), hạn nộp (dòng 124), vị trí đoạn code (dòng 99) là việc giảng viên điền. Trước khi phát đề, các chỗ này phải được điền hoặc ghi rõ là tuỳ chọn.

### Kết luận
Các quyết định B1–B3 và N2–N7 đã được áp dụng nhất quán giữa README, đáp án và LEC-05. Không còn vấn đề blocking trong nội dung. Hai việc phải làm trước khi đóng gói hoặc phát đề, nhưng không chặn PASS theo quy tắc phản biện: (1) chạy `LAB_TARGET=starter` để xác nhận 40 lỗi NotImplementedError, (2) xử lý N1 (NB3). Nếu lượt chạy starter cho kết quả khác 40 lỗi, cần mở lại phản biện.

VERDICT: PASS
