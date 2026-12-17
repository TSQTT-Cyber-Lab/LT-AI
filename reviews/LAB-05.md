# Phản biện LAB-05 — lần 2
VERDICT: REVISE
Điểm: chính xác 4/5 · căn chỉnh 2/5 · sư phạm 3/5 · đánh giá 4/5 · hình thức 3/5

Phạm vi đọc (ngữ cảnh sạch, chỉ sản phẩm + nguồn): `curriculum/02-labs/lab-05/README.md`, `starter/lab05.py`, `solution/lab05.py`, `solution/dap-an-bao-cao.md`, `tests/test_lab05.py`, `tests/test_optional_bpe_encode.py`, `tests/test_optional_attention.py`, `tests/conftest.py`, `curriculum/01-lectures/tuan-05.md` (toàn bộ), `curriculum/00-syllabus/clo.json`, `curriculum/00-syllabus/de-cuong-chi-tiet.md` (dòng 10–126 liên quan tuần 5, A1), `sources/registry.json`, `sources/md/S01-giao-trinh-lap-trinh-ai.md` (Module 2.2), `templates/lab.md`, `reviews/LAB-05.md` (lần 1).

Giới hạn kiểm tra:
- Lệnh Bash bị từ chối trong phiên này, nên KHÔNG chạy được `python scripts/verify.py LAB-05` và KHÔNG chạy được pytest. Các con số "40/40", "50 passed" và "verify PASS" trong nhật ký là lời của maker, chưa được xác nhận.
- Đã kiểm tra tĩnh: tôi tự tính tay các giá trị kỳ vọng của test (ba vòng BPE trên Ví dụ 1, các từ sau gộp, bpe_encode trên "hugs"/"pun"/"xyz", softmax và attention cho Ví dụ 2 cho ra 1,660/2,660/2,340/3,340, cosine của bảng vector nhiệm vụ 4 và đáp án câu 4, đếm token/ký tự câu 1) và đối chiếu với solution và test. Kết quả khớp. Đếm test: 12 + 13 + 6 + 9 = 40 bắt buộc; 5 + 5 = 10 tuỳ chọn.
- Đã mở trang gốc bằng WebFetch trong lượt này: [W40] (công thức Scaled Dot-Product Attention ở mục 3.2.1, lý do chia √d_k, positional encoding dùng sin/cos ở mục 3.5) và [W39] (mục "Tokenization algorithms", ví dụ tập từ ("hug",10)…("hugs",5), BPE gộp ("u","g") rồi ("u","n"), công thức |V| = base + merges, các mục Word-level và Character-level). Đối chiếu [S01, Chương 2, Module 2.2] với `sources/md/S01-giao-trinh-lap-trinh-ai.md` (có mục Module 2.2: Transformer/self-attention, Tokenization, Word Embeddings). [W41] không mở lại trong lượt này; lượt 1 đã mở và khớp. Tổng cộng đã kiểm tra hơn 5 khẳng định trích dẫn, không đúng 5 trích dẫn ngẫu nhiên đầy đủ.

Tình trạng các điểm của lần 1:
- B1 (Bloom 3 vs CLO1 Bloom 2): CHƯA GIẢI QUYẾT. README vẫn gắn "CLO1 · Bloom 3" cho nhiệm vụ 2 (13 test bắt buộc, chiếm phần lớn tiêu chí A). Không có quyết định của giảng viên trong nhật ký.
- B2 (lịch 100 phút không khả thi): ĐÃ CẢI THIỆN một phần. README có bảng mốc thời gian, `bpe_train` và hai vòng trên tập mới được chuyển về nhà. Nhưng lịch này nay lệch với tuan-05 mục 9 (xem B2 mới) và không còn ghi "dự kiến, chưa đo".
- B3 (starter lệch README/tests): ĐÃ GIẢI QUYẾT về nội dung. Đủ 13 stub của starter được mô tả: 10 bắt buộc (nhiệm vụ 1–4) và 3 tuỳ chọn (`bpe_encode`, `softmax`, `scaled_dot_product_attention`). Tiêu đề nhiệm vụ 4/5 khớp. Còn lỗi đếm số hàm, xem B5.
- B4 (nguồn cosine): CHƯA GIẢI QUYẾT. README dòng 59 và tuan-05 dòng 243 vẫn là `[Cần bổ sung]`. `sources/registry.json` không có nguồn cosine. Đã kiểm tra `sources/md/` lần 1 cho từ khoá cosine/embedding và không có kết quả.

## Vấn đề bắt buộc sửa (blocking)

B1. **[README.md §1 mục 2 và §3 "Nhiệm vụ 2"; tuan-05.md mục 9 dòng 236, 247] Mức Bloom của phần được chấm vượt CLO1 và mâu thuẫn với bài giảng.**
   - Bằng chứng: `clo.json` ghi CLO1 `"bloom": "Hiểu", "bloom_level": 2`; `de-cuong-chi-tiet.md` dòng 33 ghi "2 – Hiểu". README ghi nhiệm vụ 2 (`count_pairs`, `merge_pair`, `bpe_train`; 13 test) là "CLO1 · Bloom 3", và rubric A (6,0 điểm) chấm 40 test trong đó có 13 test này. tuan-05 dòng 236 và 247 nói ngược lại: hoạt động tự viết BPE là "Bloom 3 thuộc LAB-05 … không dùng làm chuẩn đánh giá CLO1 tuần này". Như vậy một phần bị chấm điểm lại không phải minh chứng CLO1, và bài giảng cũng nói vậy.
   - Đề xuất sửa: giảng viên chọn (a) hạ nhiệm vụ 2 xuống Bloom 2 (chỉ chấm giải thích và đối chiếu vòng gộp đã cho; đưa cài đặt `count_pairs`/`merge_pair`/`bpe_train` thành phần không chấm hoặc tuỳ chọn), hoặc (b) nâng CLO1 lên Bloom 3 trong `clo.json` và đề cương, đồng thời sửa tuan-05 dòng 236, 247. Dù chọn cách nào, README, tuan-05 và `clo.json` phải cùng một mức. Xem Câu hỏi 1.

B2. **[README.md §4 bảng thời gian và "Phần chuyển về nhà"; tuan-05.md mục 9 bảng buổi thực hành, dòng 240–247] Kế hoạch trên lớp của bài thực hành và của bài giảng không khớp nhau.**
   - Bằng chứng:
     (i) Thời lượng và công cụ: tuan-05 dòng 241 yêu cầu "Colab hoặc máy có PyTorch và thư viện tokenizer"; dòng 244 "chạy đoạn tra cứu có sẵn" của `nn.Embedding`. README dòng 5 và 16 ghi "Không cần PyTorch", "Không dùng notebook", và nộp `lab05.py` + `bao-cao.md`.
     (ii) Nội dung: tuan-05 dòng 242–243 viết sinh viên "chạy đoạn code BPE có sẵn" và "chạy đoạn có sẵn" cho cosine. README bảng 40–55 và 70–85 yêu cầu sinh viên TỰ viết `count_pairs`, `merge_pair`, `cosine_similarity`, `most_similar`; README 55–70 viết `lookup`, `output_shape` bằng Python thuần.
     (iii) Sản phẩm: tuan-05 dòng 245 "nhắc nộp notebook" và "viết 5–8 dòng giải thích số token"; README dòng 105–111 yêu cầu `lab05.py` và `bao-cao.md` gồm 4 câu, 3–6 dòng mỗi câu, và README dòng 5 "Không dùng notebook".
     (iv) Tokenizer: tuan-05 dòng 241 và mục 9 yêu cầu đếm token bằng tokenizer thư viện; README chỉ đếm bằng `tokenize_word`/`tokenize_char` tự viết và đưa tokenizer thật vào "tự làm ngoài lớp", không chấm (README dòng 67).
   - Đề xuất sửa: đồng bộ hai tài liệu. Hoặc sửa README (thêm bước tokenizer thư viện và bước chạy đoạn có sẵn trong lớp, đổi "nộp notebook" thành nộp `.py`/`.md`), hoặc sửa tuan-05 mục 9 (vì LEC-05 đã ở trạng thái `done`, cần mở lại và ghi rõ). Ghi thống nhất một danh sách hoạt động trên lớp, một sản phẩm nộp, và một công cụ. Xem Câu hỏi 2 và 3.

B3. **[de-cuong-chi-tiet.md dòng 63; README.md toàn bộ] Lab không thực hiện nội dung mà đề cương đã cam kết cho tuần 5.**
   - Bằng chứng: de-cuong dòng 63 ghi tuần 5 có "lab tokenizer và độ tương đồng embedding bằng Hugging Face". README không dùng tokenizer Hugging Face trong phần chấm (dòng 67 để tokenizer là "[Cần bổ sung]"); độ tương đồng cosine chỉ tính trên vector giả lập (README dòng 50–57, ghi rõ "không phải embedding từ mô hình thật"). Như vậy "độ tương đồng embedding" của đề cương không được thực hành trên embedding thật.
   - Đề xuất sửa: giảng viên quyết định (a) đưa một bước có chấm với tokenizer Hugging Face và một embedding thật (ghi phiên bản thư viện theo de-cuong mục 6, và nguồn), hoặc (b) sửa đề cương dòng 63 cho khớp phạm vi thực tế và ghi lý do. Xem Câu hỏi 2.

B4. **[README.md dòng 59, 37 (nội dung chấm nhiệm vụ 4), tuan-05.md dòng 243] Định nghĩa cosine chưa có nguồn.**
   - Bằng chứng: README dòng 59 ghi `[Cần bổ sung tài liệu: nguồn định nghĩa độ tương đồng cosine …]`. `sources/registry.json` không có nguồn nào về cosine; tìm trong `sources/md/` lần 1 không có kết quả. Công thức trong README dòng 48 là nội dung chấm (9 test, rubric C). Đánh dấu thiếu nguồn là đúng quy tắc (CLAUDE.md §1.1), và công thức là đúng (đã kiểm tra tay), nhưng khẳng định chuyên môn bắt buộc phải truy được nguồn.
   - Đề xuất sửa: giảng viên hoặc maker mở một trang gốc (tài liệu toán hoặc tài liệu scikit-learn về cosine similarity), đăng ký bằng `python scripts/sources.py add`, rồi thay dòng 59. Nếu giảng viên quyết định coi cosine là kiến thức toán nền, phải ghi quyết định đó bằng văn bản trong README. Xem Câu hỏi 4.

B5. **[README.md §3 "Phần bắt buộc" và "Nhiệm vụ 5"; §5 "Sản phẩm nộp"; starter/lab05.py] Số lượng hàm trong đề bài sai so với starter.**
   - Bằng chứng: starter có 13 `raise NotImplementedError`. Dòng 22, 31, 40, 52, 62, 75, 106, 114, 125, 135 (10 stub) thuộc nhiệm vụ 1–4. Dòng 147, 153, 163 (3 stub) thuộc nhiệm vụ 5 (`bpe_encode`, `softmax`, `scaled_dot_product_attention`). README §3 ghi "13 hàm và lớp" cho nhiệm vụ 1–4 (sai: 10 hàm, trong đó `lookup` và `output_shape` là phương thức của lớp `EmbeddingTable`). README §3 ghi "Nhiệm vụ 5 (5 hàm, 10 test)" (sai: 3 hàm). README §5 ghi "hoàn thiện 13 hàm và lớp bắt buộc" (sai).
   - Đề xuất sửa: đếm lại và ghi "10 hàm và phương thức bắt buộc (nhiệm vụ 1–4, gồm lớp `EmbeddingTable` với 2 phương thức)" và "3 hàm tuỳ chọn (nhiệm vụ 5)". Sau đó chạy lại kiểm tra đếm stub trong starter.

## Góp ý nên sửa (non-blocking)

N1. **[curriculum/02-labs/lab-05/.pytest_cache/, tests/__pycache__/, solution/__pycache__/] Artefact trong thư mục sản phẩm** (vẫn còn sau lần 1 — N1 chưa xử lý). Xoá trước khi đóng gói, hoặc thêm `.gitignore`. Cũng cần loại `solution/` và `solution/dap-an-bao-cao.md` khỏi gói phát cho sinh viên; README dòng 102 đã nói bộ test mặc định kiểm tra lời giải.

N2. **[README.md §4] Lịch trình chưa đo, nhưng không còn ghi là dự kiến.** Lần 1 yêu cầu ghi "dự kiến, chưa đo" nếu giữ lịch tự cài. Nay đã bỏ ghi chú đó. Thêm lại một dòng: thời gian là dự kiến, cần thử một lần trên lớp. Cân nhắc đặt nhiệm vụ 4 (cosine) vào phần về nhà nếu thử thấy quá tải (tuan-05 dòng 249 đã cho phép chuyển lab embedding sang tự học).

N3. **[de-cuong-chi-tiet.md A1; README §6] Cơ cấu chấm lab.** De-cuong ghi "chạy đúng test 60%, chất lượng mã và nhận xét 40%". Rubric lab chia 6,0 (test) / 2,0 (mã) / 2,0 (báo cáo). Tổng khớp, nhưng README nên ghi rõ tiêu chí C là phần "nhận xét" của đề cương, để không hiểu là thêm thành phần.

N4. **[README.md §2 dòng 17] Phiên bản Python và pytest vẫn là placeholder.** Đề cương dòng 103 cũng ghi chưa chốt phiên bản thư viện. Chấp nhận được nếu giảng viên quyết trong buổi chuẩn bị (xem Câu hỏi 2).

N5. **[starter/lab05.py dòng 150–163 (docstring của `softmax`, `scaled_dot_product_attention`)] Nhất quán tên tuỳ chọn.** Các hàm này nằm trong "nhiệm vụ 5 tuỳ chọn" của README nhưng docstring không nhắc. Thêm một dòng "tuỳ chọn, xem README mục 3 nhiệm vụ 5" để sinh viên không nhầm với phần bắt buộc.

N6. **[solution/lab05.py dòng 70–76, 98] Ghép chuỗi token có thể đụng độ** (N3 lần 1, chưa xử lý). Ví dụ `"a"+"bc"` và `"ab"+"c"` cùng thành `"abc"`. Thêm một câu giới hạn trong README (mục 3 nhiệm vụ 2) hoặc dùng tuple. Không phải lỗi với bộ test hiện tại.

N7. **[README.md nhiệm vụ 3, `most_similar`] Hành vi khi vector không có trong bảng** (N4 lần 1). Solution để `cosine_similarity` ném `ValueError` lan ra ngoài. Ghi rõ trong README.

N8. **Đã xử lý (ghi nhận):** Gợi ý quá lộ đáp án (N2 lần 1) đã được gỡ khỏi starter. Chú thích `_nfc` và `_WORD_RE` đã được bỏ khỏi starter. Nguồn [W39] cho lập luận tiếng Việt đã được ghi là suy luận (tuan-05 dòng 162).

## Câu hỏi cho giảng viên (cần con người quyết)

1. **Mức Bloom (B1).** Chọn (a) hạ nhiệm vụ 2 xuống Bloom 2 và rút cài đặt BPE khỏi phần chấm, hay (b) nâng CLO1 lên Bloom 3 trong `clo.json` và đề cương, sửa tuan-05 dòng 236 và 247? Lựa chọn này quyết định bài có đo khả năng cài BPE hay chỉ đo giải thích.
2. **Tokenizer và embedding thật (B3).** Dùng tokenizer và mô hình Hugging Face nào, phiên bản nào, cho bước đếm token và cho embedding của cosine? Hay sửa đề cương dòng 63 cho khớp phạm vi bài (vector giả lập)?
3. **Định dạng nộp và hoạt động trên lớp (B2).** Bài nộp là `.py` + `bao-cao.md` (như README) hay notebook (như tuan-05 dòng 245)? Trên lớp, sinh viên tự viết `count_pairs`/`merge_pair`/`cosine`/`most_similar` (README) hay chạy đoạn có sẵn (tuan-05)? Ai sửa tuan-05 mục 9 (LEC-05 đã `done`)?
4. **Nguồn cosine (B4).** Chọn nguồn nào để đăng ký, hay chấp nhận cosine là kiến thức toán nền và ghi quyết định đó trong README?
5. **Lịch trình (N2).** Có thử một buổi trên lớp để đo thời gian trước khi phát đề không? Có cho phép chuyển nhiệm vụ 4 sang tự học?
6. **Cách nộp và hạn nộp (README dòng 111).** Vẫn là placeholder.
7. **Môi trường kiểm thử.** Giảng viên có máy hoặc Colab để chạy `LAB_TARGET=starter pytest` và `pytest` trên solution không? Kết quả "40/40" và "50 passed" của maker chưa được ai xác nhận.

## Điều kiện để PASS ở lượt sau
- B1–B5 được sửa theo đề xuất, hoặc giảng viên chốt phương án khác bằng văn bản (ghi trong nhật ký `syllabus-backlog.json`).
- `LAB_TARGET=starter python -m pytest curriculum/02-labs/lab-05/tests/test_lab05.py -q` chạy được và cho đúng 40 test FAIL trước khi làm (ghi kết quả); `python -m pytest tests -q` ở bản solution đạt 50/50.
- `python scripts/verify.py LAB-05` không có ✗, và đếm lại `[Cần bổ sung]` trong thư mục lab sau khi sửa B4 và B5.
- Tiêu chí: mọi tiêu chí ≥4. Hiện căn chỉnh (2) và hình thức (3) chưa đạt.
