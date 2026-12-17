# Phản biện LAB-05 — lần 2
VERDICT: REVISE
Điểm: chính xác 4/5 · căn chỉnh 2/5 · sư phạm 3/5 · đánh giá 3/5 · hình thức 3/5

Phạm vi đọc (chỉ sản phẩm và nguồn; không sửa file lab): `curriculum/02-labs/lab-05/` (README, starter/lab05.py, solution/lab05.py, solution/dap-an-bao-cao.md, tests/*.py), `curriculum/01-lectures/tuan-05.md` (mục 1, 4, 7, 9), `curriculum/00-syllabus/clo.json`, `sources/registry.json`, `sources/md/S01-giao-trinh-lap-trinh-ai.md` (Module 2.2), `reviews/LAB-05.md` (lượt 1).

Giới hạn kiểm tra: lệnh Bash bị từ chối quyền trong phiên này, nên KHÔNG chạy lại được pytest. Kết quả tự động dùng để tham chiếu là đầu phiên: `verify.py LAB-05` = PASS, 50 passed, 1 cảnh báo (4 đánh dấu `[Cần bổ sung]`). Số test và đúng/sai của lời giải được kiểm tra bằng suy luận tĩnh (đếm test, dò từng test, tính tay Ví dụ 1 và Ví dụ 2).

## Kiểm tra độc lập: trích dẫn và số liệu
- [W41] (PyTorch `nn.Embedding`): đã mở trang gốc. Khớp: "lookup table"; đầu ra shape (*, H); đầu vào IntTensor hoặc LongTensor. README §1 và câu 3 của báo cáo đúng.
- [W40] (Attention Is All You Need, mục 3.2.1): đã mở trang gốc. Khớp: công thức softmax(QK^T/√d_k)V; lý do chia cho √d_k. Khớp với Nhiệm vụ 5B.
- [W39] (HF tokenizer_summary): đã mở trang gốc. Khớp đúng bảng tập từ, bước gộp (u,g) với tần suất 20, gộp (u,n) ở vòng 2, các mục "Word-level tokenization" và "Character-level tokenization", và vocab {b,g,h,n,p,s,u,ug,un}. Ví dụ 1 của LEC-05 và tests dùng đúng số liệu này.
- [S01, Chương 2, Module 2.2] (`sources/md/S01-...`): có Self-Attention, Tokenization, Word Embeddings. Khớp.
- Đã kiểm tra 5 trích dẫn (W39 ×4 điểm, W40, W41, S01). Chưa mở [W38] (chỉ dùng ở LEC-05 câu 2).
- Số liệu tính lại: bảng nhiệm vụ 1 (count 12, 13, 6, 9 test) khớp tổng 40. Ví dụ 1 vòng 1–3 khớp `test_bpe_three_merges_match_lecture`. Ví dụ 2 cho 1,6604 / 2,6604 / 2,3396 / 3,3396, khớp README và test (dung sai 1e-3). Cosine q với A, B, C = 0,984 / 0,012 / 0,996, khớp dap-an câu 4.

## Đối chiếu lời giải và test (tĩnh)
- Lời giải (`solution/lab05.py`) đúng với đặc tả. Chọn cặp: `min(counts, key=(-freq, pair))` đúng tie-break từ điển. `merge_pair` gộp trái→phải không chồng lấn. `lookup` sao chép hàng và từ chối `bool`/float. `most_similar` duyệt theo tên đã sắp xếp nên hòa lấy tên đứng trước. `scaled_dot_product_attention` đúng công thức.
- Starter có đúng 13 `raise NotImplementedError`, khớp 13 hàm/phương thức của README (10 bắt buộc + 3 tuỳ chọn). Starter không còn hàm thừa và không còn `_WORD_RE` gợi ý sẵn.
- Test không lộ đáp án. Không chạy được pytest nên chưa xác nhận bằng thực thi; đây là điểm cần chạy lại khi có quyền.

## Tình trạng các ý của lượt 1
- B1 (Bloom): CHƯA XỬ LÝ. README vẫn gắn "CLO1 · Bloom 2" cho Nhiệm vụ 1–4, là các nhiệm vụ viết mã. Chỉ Nhiệm vụ 2 được thêm ghi chú (dòng 137). LEC-05 dòng 236 và 247 vẫn nói việc tự viết BPE là Bloom 3 và không dùng để đánh giá CLO1. Đến nay vẫn chưa có quyết định.
- B2 (thời lượng, lệch LEC-05 mục 9): MỘT PHẦN. README mục 4.1 đã nêu rõ ba điểm khác và ghi "chưa đo". LEC-05 dòng 242–245 chưa được đồng bộ, vẫn nói chạy đoạn có sẵn.
- B3 (starter lệch README): ĐÃ XỬ LÝ. 13 stub khớp 13 hàm trong README.
- B4 (nguồn cosine): CHƯA XỬ LÝ. Placeholder vẫn ở README dòng 60; LEC-05 dòng 249 ghi rõ "phần này phải có nguồn trước khi chốt LAB-05".
- N1 (artefact pytest/pycache): CHƯA. Còn `solution/__pycache__/`, `tests/__pycache__/`, `.pytest_cache/`.
- N2 (gợi ý lộ đáp án): ĐÃ XỬ LÝ (không còn `_WORD_RE`/`_nfc` trong starter).
- N3 (ghép chuỗi token đụng độ): CHƯA. `_merge_seq` nối chuỗi `a+b`; không có test hay ghi chú giới hạn.
- N7 (W39 không khảo sát tiếng Việt): ĐÃ XỬ LÝ. LEC-05 dòng 162 ghi đây là suy luận.

## Vấn đề bắt buộc sửa (blocking)

1. **[README.md dòng 7–11, 28, 34, 42, 48; dap-an-bao-cao.md câu 2] Mức Bloom không khớp: nhãn Bloom 2 cho công việc Bloom 3.** Bằng chứng: CLO1 trong `clo.json` là Bloom 2 (Hiểu). Nhiệm vụ 1–4 yêu cầu viết 10 hàm có kiểm thử, tức là vận dụng (Bloom 3), và chiếm 6,0 điểm rubric A cùng 2,0 điểm rubric B. LEC-05 dòng 236 và 247 khẳng định việc tự cài BPE là Bloom 3 và "không dùng làm chuẩn đánh giá CLO1". Đáp án `dap-an-bao-cao.md` ghi câu 2 là Bloom 3 còn README ghi Bloom 2. Đề xuất sửa: giảng viên chọn một trong hai hướng (xem câu hỏi 1). (a) Gắn lại nhãn đúng cho các nhiệm vụ viết mã là Bloom 3 và ghi rõ CLO1 đo bằng mục 5 câu 1–4 cùng câu hỏi 1–8 của LEC-05; hoặc (b) hạ hoạt động xuống "đọc và chạy đoạn có sẵn" như LEC-05 mục 9. Dù chọn cách nào, README, dap-an và LEC-05 phải cùng một mức, và README mục 1 phải nói đúng việc sinh viên làm.

2. **[README.md dòng 61–72 và 92–98; tuan-05.md dòng 242–245] Lịch thực hành trong lab và trong LEC-05 không khớp, và thời lượng chưa đo.** Bằng chứng: LEC-05 dòng 242–243 bảo chạy đoạn BPE và cosine có sẵn; README bắt sinh viên tự viết `count_pairs`, `merge_pair`, `cosine_similarity`, `most_similar`, `lookup`, `output_shape` trong 100 phút, và tự thừa nhận "chưa đo". Khung 20 phút cho nhiệm vụ 1 (12 test, có TypeError, NFD) là chặt. LEC-05 dòng 245 còn ghi "nhắc nộp notebook" trong khi README dòng 5 ghi "không dùng notebook". Bảng thời gian không có mốc nào cho câu 3 của báo cáo (shape), nên câu này không được phân bổ cho buổi học hay buổi nhà. Đề xuất sửa: ghi quyết định của giảng viên (câu hỏi 3) vào cả README mục 4.1 và LEC-05 mục 9; nếu giữ tự viết, thêm mốc thời gian cho từng nhiệm vụ và phân bổ câu 3; sửa "notebook" trong LEC-05 dòng 245.

3. **[README.md dòng 130–131; bảng tiêu chí A] Thang điểm tiêu chí A không nhất quán với số test.** Bằng chứng: 40 test bắt buộc, nhưng "Khá (75%)" ứng với 32–39 test (80%–97,5%), "Đạt (50%)" ứng với 24–31 test (60%–77,5%), "Chưa đạt (0–25%)" ứng với 0–23 test (0%–57,5%). Với 30 hoặc 31 test, một cách đọc cho 4,5 điểm (Khá 75%) và cách khác cho 3,0 điểm (Đạt, dải 24–31). Đề xuất sửa: ghi lại các mốc theo số test, ví dụ Giỏi 40; Khá 30–39; Đạt 20–29; Chưa đạt 0–19 (điểm tương ứng 6,0 / 4,5 / 3,0 / 0–1,5), và không dùng cụm "75%" để mô tả dải test.

4. **[README.md dòng 49 và 60; tuan-05.md dòng 243 và 249] Định nghĩa cosine và cách lấy embedding chưa có nguồn, trong khi nội dung này được chấm.** Bằng chứng: `sources/registry.json` không có nguồn cosine. Nhiệm vụ 4 (9 test) và câu 4 của báo cáo dựa vào công thức này. LEC-05 dòng 249 yêu cầu có nguồn trước khi chốt LAB-05. Đề xuất sửa: giảng viên hoặc maker mở một nguồn về cosine similarity (ví dụ tài liệu của scikit-learn hoặc tài liệu toán), đăng ký bằng `python scripts/sources.py add`, rồi thay cả hai placeholder (README dòng 60, LEC-05 dòng 243). Nếu giảng viên quyết định coi cosine là kiến thức toán nền, phải ghi quyết định đó vào README bằng văn bản.

## Góp ý nên sửa (non-blocking)

N1. **[curriculum/02-labs/lab-05/solution/__pycache__/, tests/__pycache__/, .pytest_cache/] Artefact trong thư mục sản phẩm.** Xoá trước khi đóng gói, hoặc thêm `.gitignore`. Đã nêu từ lượt 1 và lab khác cũng có lỗi này.

N2. **[README.md dòng 139; solution/dap-an-bao-cao.md] Ghi chú đáp án không đúng.** README ghi "đáp án tham chiếu chưa có file riêng", nhưng `solution/dap-an-bao-cao.md` đã có. Đáp án tính đúng (đã kiểm tra: 8/9 token, 31/34 ký tự, 1,660/2,660; cosine 0,984/0,012/0,996). Sửa README cho khớp; sửa nhãn câu 2 của đáp án cho khớp với mức Bloom sau khi quyết định B1.

N3. **[solution/lab05.py dòng 70–76, 98 (`_merge_seq`, `bpe_train`)] Ghép chuỗi token có thể đụng độ.** Ví dụ `("a","bc")` và `("ab","c")` cùng thành `"abc"`. Test không bắt trường hợp này. Thêm một câu giới hạn vào README mục 3 (nhiệm vụ 2) hoặc dùng tuple để biểu diễn token.

N4. **[solution/lab05.py `output_shape`] Trường hợp biên `[[]]`.** Hàm trả về `(1, 0, H)`. Đặc tả chỉ nói "lô rỗng" ném ValueError. Nên làm rõ trong docstring và README, hoặc thêm một test.

N5. **[README.md bảng mục 4, dòng 83] Câu 3 của báo cáo không có chỗ trong lịch.** Xem B2; ghi rõ câu này làm ở lớp hay ở nhà.

N6. **[README.md dòng 77 và LEC-05 dòng 220–226] Quiz 2.** README xếp Quiz 2 vào 0–10 phút của buổi thực hành, trong khi LEC-05 mục 9 không có mục này. Chỉ cần thống nhất giữa hai tài liệu.

## Câu hỏi cho giảng viên (cần con người quyết)

1. **Mức Bloom (B1).** Chọn (a) giữ việc tự viết mã và nâng nhãn lên Bloom 3, đồng thời giữ CLO1 ở Bloom 2 và dùng câu hỏi lý thuyết làm chuẩn đánh giá; hay (b) hạ hoạt động xuống chạy-và-giải-thích như LEC-05 mục 9?
2. **Mô hình và tokenizer (README dòng 68).** Dùng mô hình và tokenizer nào cho phần tự làm ngoài lớp? Quyết định này không ảnh hưởng điểm, nhưng cần để phần này chạy được.
3. **Tự viết hay chạy code có sẵn (B2).** Sinh viên tự viết `count_pairs`, `merge_pair`, `cosine_similarity`, `most_similar`, `lookup`, `output_shape` trong 100 phút, hay chạy code có sẵn? Nếu tự viết, chấp nhận 100 phút với các mốc hiện tại, hay chuyển thêm việc về nhà?
4. **Nguồn cosine (B4).** Giảng viên chọn nguồn nào để đăng ký, hay coi cosine là kiến thức toán nền và ghi quyết định đó vào README?
5. **Thang điểm tiêu chí A (B3).** Đồng ý với các mốc đề xuất (40 / 30–39 / 20–29 / 0–19), hay giảng viên muốn mốc khác?
6. **Cách nộp và hạn nộp (README dòng 122).** Vẫn là placeholder; cần giảng viên xác nhận.
7. **Chạy thử trước khi phát đề.** Giảng viên có máy hoặc Colab để chạy `LAB_TARGET=starter pytest` và đo thời gian thực tế không? Lượt sau cần kết quả pytest được ghi lại; lượt này không chạy được pytest do quyền bị từ chối.

## Điều kiện để PASS ở lượt sau
- B1–B4 được sửa theo đề xuất, hoặc giảng viên chốt phương án khác bằng văn bản (ghi trong README và LEC-05 để hai tài liệu khớp nhau).
- `LAB_TARGET=starter python -m pytest tests/test_lab05.py -q` chạy được và kết quả (mong đợi 40 lỗi `NotImplementedError` trước khi làm) được ghi lại; `LAB_TARGET=solution python -m pytest tests -q` đạt 50/50.
- `python scripts/verify.py LAB-05` không có ✗.
- Đếm lại `[Cần bổ sung]` trong thư mục lab sau khi sửa B4 (hiện 4 chỗ, khớp cảnh báo của verify).
