# Phản biện LAB-11 — lần 1
VERDICT: PASS
Điểm: chính xác 5/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi đọc (không sửa sản phẩm): toàn bộ `curriculum/02-labs/lab-11/` (README, `du_lieu/kho/`, `du_lieu/kho-tuan12/`, `du_lieu/cau_hoi_vang.json`, `starter/`, `solution/` gồm `dap-an-bao-cao.md`, `tests/`); `curriculum/00-syllabus/clo.json` (CLO6, tuần 11); đề cương dòng 69 (tuần 11) và mục 7.3 (A1: mỗi lab 10 điểm, test 60%, mã và nhận xét 40%); `curriculum/01-lectures/tuan-11.md` (mục 1, 4, 9; Ví dụ 1–5); `curriculum/01-lectures/tuan-12.md` (dòng 263–277, 455–525); `reviews/LEC-11.md`, `reviews/LAB-05.md`, `reviews/LAB-07.md`; `sources/registry.json`; `sources/md/S01-giao-trinh-lap-trinh-ai.md`. Chưa có review LAB-11 trước đó.

## Kết quả chạy độc lập
Môi trường: Python 3.13.18, `langchain-core` 1.9.5, `langchain-text-splitters` 1.2.0, scikit-learn 1.10.0, NumPy 2.5.3, pytest 9.1.1.

- Lời giải: `python -m pytest tests -q` → **39 passed** (35 bắt buộc + 4 tuỳ chọn).
- Starter: `LAB_TARGET=starter python -m pytest tests/test_lab11.py -q` → **35 failed**; toàn bộ `tests/` → 39 failed. Mọi lỗi đều là `NotImplementedError` (`--tb=line`), không có lỗi import. Starter có 17 `raise NotImplementedError` cho đúng 17 hàm/phương thức README nêu (15 bắt buộc + 2 tuỳ chọn).
- Đếm test: `test_lab11.py` có 35 = 13 (nhiệm vụ 1) + 11 (nhiệm vụ 2) + 11 (nhiệm vụ 3); `test_optional_lab11.py` có 4. Khớp README mục 3.
- `python scripts/verify.py LAB-11`: **PASS (0 lỗi, 1 cảnh báo)**. Cảnh báo là 2 chỗ `[Cần bổ sung tài liệu…]` (phiên bản Python phòng máy; cách nộp, hạn nộp), đều là chỗ giảng viên điền. Không có ✗.
- `starter/nhung_gia.py` giống hệt `solution/nhung_gia.py` và khối mã `nhung_gia.py` ở bài giảng mục 3.5.

## Dữ liệu: tái lập số liệu bài giảng và nguồn gốc tệp kho
**`du_lieu/kho/` tái lập đúng mọi con số của Tuần 11** (chạy lại bằng lời giải và bằng mã độc lập):
- Độ dài 3 tệp `[367, 353, 479]`; 7 chunk ở $(200, 40)$, `start_index` `0, 199, 0, 188, 0, 171, 353`, độ dài `197, 167, 186, 164, 169, 180, 125` (Ví dụ 3).
- Top-3 câu nghỉ phép `0.6565, 0.4583, 0.2917`; câu tiền phòng `0.5133, 0.4073, 0.2729` (Ví dụ 3).
- Ví dụ 4, sáu cấu hình: số chunk 4/7/17/18/25/30, điểm top-1 0,6058/0,7628/0,6957/0,7707/0,6445/0,8391, cờ "12 ngày"/"cộng thêm 1 ngày" đúng từng dòng.
- Ví dụ 4b: câu học phí cao học top-3 `0.2105, 0.2041, 0.1478`; ngưỡng 0,35 giữ 0 và 2 đoạn.
- Ví dụ 5: phần ngữ cảnh `dung_ngu_canh` khớp **từng ký tự** khối kết quả trong bài; prompt dài **808** ký tự.

**Nguồn gốc từng tệp:**
- `kho/nghi-phep.md` (479 ký tự): **chép nguyên văn** khối `text` ở bài giảng Tuần 11 (so sánh chuỗi bằng Python: trùng khớp, kể cả dòng trống cuối).
- `kho/cong-tac-phi.md` (353) và `kho/bao-mat.md` (367): **bài giảng Tuần 11 không in nguyên văn**. Bài giảng (dòng 274, 302) chỉ tóm tắt nội dung và hứa LAB-11 cấp đủ hai tệp. Hai tệp này khớp bản tóm tắt (200.000 đồng/ngày; tối đa 1.000.000 đồng/đêm; 10 ngày làm việc; ba mức Công khai/Nội bộ/Mật; tài liệu Mật không gửi qua dịch vụ AI trực tuyến; mật khẩu ≥12 ký tự, đổi sau 90 ngày). Chúng trùng độ dài với dòng "So tai lieu: 3 [367, 353, 479]" và tái lập mọi số liệu trên. `reviews/LEC-11.md` (lượt 1) ghi rằng phản biện LEC-11 đã dùng "bản nháp của maker" có độ dài 353/367. Vậy đây là bản do người biên soạn soạn (bài giảng/lab), không phải văn bản quy định thật. Ràng buộc N3 của LEC-11 đã được đáp ứng.
- `kho-tuan12/nghi-phep.md` giống hệt `kho/nghi-phep.md`, đúng như Tuần 12 dòng 263 nói.
- `kho-tuan12/cong-tac-phi.md` (457) và `kho-tuan12/bao-mat.md` (407): lấy từ khối `text` Tuần 12 dòng 265–275. Bài giảng in mỗi đoạn một dòng nhưng ghi "mỗi đoạn cách nhau một dòng trống". Tôi dựng lại theo quy ước đó, và kết quả trùng từng ký tự với hai tệp của lab. Kho này cho 9 chunk `bao-mat.md#0..2`, `cong-tac-phi.md#3..5`, `nghi-phep.md#6..8` (Tuần 12 dòng 277). Thêm điểm top-1 với `NhungTuiAmTiet`: Q01 0,6680, Q02 0,4370, Q08 0,7165, khớp bảng Tuần 12 dòng 516–523.

## Kiểm API thư viện đã cài
- `InMemoryVectorStore` (`langchain-core` 1.9.5): `_similarity_search_with_score_by_vector` gọi `cosine_similarity` rồi `argsort()[::-1][:k]`. Điểm là cosine, đã sắp giảm dần. Khớp README nhiệm vụ 2 và lời giải.
- `TextSplitter.__init__(..., add_start_index=False, ...)`; `create_documents` dùng `copy.deepcopy` metadata cho từng chunk và tìm `start_index` bằng `text.find(chunk, max(0, offset))`. README nói `split_documents` chép metadata và không sửa đầu vào: đúng.
- `chunk_overlap == chunk_size` (100, 100): thư viện chấp nhận. (100, 150), (0, 0), (100, −5): `ValueError`. Khớp README câu "Thư viện chấp nhận `chunk_overlap == chunk_size`".
- `HashingVectorizer` (1.10.0): mặc định `token_pattern='(?u)\b\w\w+\b'`, `alternate_sign=True`, `norm='l2'`, `lowercase=True`. Với mẫu mặc định, "đủ 5 năm" và "đủ 1 năm" cho **cùng** vector. Với `token_pattern=r"(?u)\b\w+\b"`, văn bản "... !!! ???" cho vector 0. `n_features=0` → `ValueError`. Khớp mô tả của README.

## Tính lại độc lập Hit@k/MRR trên `cau_hoi_vang.json`
Tôi viết script riêng trong thư mục tạm, không dùng `lab11`: `similarity_search`, tự cài nhãn "đúng nguồn và chứa đủ `can_chua`", tự cài `NhungHashing`. Kết quả:
- `kho/` $(200, 40)$: Hit@1 = Hit@3 = 6/6, MRR = 1,0 với cả hai embedding.
- $(100, 0)$, $k = 3$: hạng `{Q1:1, Q2:None, Q3:1, Q4:1, Q5:3, Q6:1}`, Hit@3 = 5/6, MRR = 0,7222. Khớp test và README.
- Toàn bộ bảng câu 1 trong `dap-an-bao-cao.md` khớp: số chunk, LT/thực, Hit@1, MRR@1, MRR@3, số câu bị chặn ở 0,35/0,30, kể cả MRR@3 ở (100, 20) là 0,75 với TúiÂmTiết và 0,7222 với Hashing. Số chunk lý thuyết `so_chunk_ly_thuyet(479, ·)` = 3/2/1/5/6/12.
- Bảng câu 3 khớp: điểm top-1 8 câu cho hai embedding, khoảng ngưỡng (0,3198; 0,4261] và (0,2843; 0,3906]. Ở (100, 0): Q8 0,4444/0,3889; (500, 0) Hashing Q8 0,3204.
- Câu 2 khớp: "12 ngày" bắt đầu ở ký tự 62, "cộng thêm 1 ngày" kết thúc ở 168, nhịp 106 > 100. Ở (300, 60), `nghi-phep.md` cho 3 chunk 169/180/125. Q5 ở (100, 0) có chunk hạng 1 điểm 0,5626, chunk chứa đáp án hạng 3 điểm 0,3581.
- Câu 6 khớp: `kho-tuan12` cho 9 chunk, Hit = 6/6; ở (100, 0) có 21 chunk, Hit = 5/6, MRR = 0,8333.
- Điểm trong chú thích test tuỳ chọn (Q7 0,2105 … Q2 0,7628) cũng khớp.

## Thử đột biến (4 bản mới, khác 11 bản maker đã thử)
Mỗi bản là một bản sao lời giải trong thư mục tạm, chạy `LAB_TARGET=<thư mục tạm>` trên 35 test bắt buộc:
| # | Đột biến | Kết quả |
|---|---|---|
| M1 | `chunk_id` đánh số lại từ 0 trong từng tệp | Bị bắt (1 test trượt: `test_chia_doan_mac_dinh_tai_lap_vi_du_3`) |
| M2 | `nguon` của `tra_loi_rag` theo thứ tự xuất hiện trong câu trả lời, không theo số đoạn | **Sống (35/35)** |
| M3 | Regex trích dẫn chỉ bắt 1 chữ số (`\[(\d)\]`) | **Sống (35/35)** |
| M4 | `nap_tai_lieu` gọi `.strip()` trên nội dung | Bị bắt (2 test trượt) |

M2 và M3 chỉ là khe hở ở chi tiết đặc tả, không phải ở kiến thức trọng tâm. Ghi ở N1, không chặn.

## Kiểm trích dẫn (WebFetch 2026-12-18)
- [W161] trang HashingVectorizer, scikit-learn 1.10.0 (bản trực tiếp, không có dấu lưu đệm). Trang có "This estimator is stateless and does not need to be fitted"; mặc định `r"(?u)\b\w\w+\b"`, chọn "tokens of 2 or more alphanumeric characters"; `norm` mặc định 'l2'; `alternate_sign` mặc định True; "Small numbers of features are likely to cause hash collisions". Khớp README và registry.
- [W162] Lucidworks, Evaluation metrics (bản trực tiếp, không có ngày cập nhật). Trang có "Hit@k … binary indicator … any relevant document present in the top k"; "MRR@k = 1 / rank of first relevant doc (if rank ≤ k, else 0)". Khớp README nhiệm vụ 3.
- [W117] slide TREC-9 QA (bản lưu đệm 2026-11-20). Trang có "reciprocal of the rank at which the first correct response returned (0 if no correct response returned)". Khớp.
- [W98] LangChain knowledge-base (bản lưu đệm 2026-10-28). Trang có `Document` gồm `page_content`, `metadata`, `id`; `add_start_index=True` giữ `start_index`; `InMemoryVectorStore(embeddings)`; "Score meaning varies by provider", ví dụ trên trang là khoảng cách. README viết "cửa hàng khác có thể trả khoảng cách [W98]": đúng.
- [W99] Recursive text splitter (bản lưu đệm 2026-10-28). Trang có `chunk_size` "The maximum size of a chunk", `chunk_overlap` "Target overlap between chunks"; separators mặc định `["\n\n", "\n", " ", ""]`. Khớp.
- [S01] dòng 401 (đồ án Chương 4, ý 1 "Kiến trúc RAG tri thức nội bộ": nạp tài liệu quy định, Vector Store, trích dẫn nguồn) và dòng 406 (tiêu chí 1 "Kiến trúc RAG & Độ chính xác", 3,0 điểm, "từ chối bịa đặt khi câu hỏi nằm ngoài phạm vi"). Khớp dòng "Cải biên từ" của README.
- W07, W104, W106, W108, W118, W119 đã được đối chiếu ở `reviews/LEC-11.md`, cùng ngày. Cách README dùng không vượt nội dung đã kiểm.

## Căn chỉnh CLO và Bloom
- `clo.json`: tuần 11 chỉ có CLO6 (Sáng tạo, mức 6). README gắn CLO6 cho mọi phần. Phần lập trình gắn Bloom 3. Báo cáo câu 2–4 gắn Bloom 4, câu 5 gắn Bloom 6. README mục 1 giải thích rõ cách gắn mức, cùng cách LEC-11 mục 1 làm (Bloom 2, 3, 6 cùng thuộc CLO6). Không có mâu thuẫn nhãn giữa README, `starter/bao-cao.md` và `dap-an-bao-cao.md`, nên không lặp lại lỗi B1 của LAB-05.
- Đề cương dòng 69 ("Lab RAG có trích dẫn, thử chunk size/overlap") được bám sát: nhiệm vụ 1–3 và bảng câu 1.
- Rubric khớp đề cương 7.3: A 6,0 điểm (test, 60%), B + C 4,0 điểm. Dải tiêu chí A ghi bằng số test (35 / 27–34 / 18–26 / 0–17), kèm câu giải thích rằng phần trăm ở tiêu đề là tỉ lệ điểm. Không lặp lại lỗi B3 của LAB-05.

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
1. **[tests/test_lab11.py `test_tra_loi_rag_nguon_theo_doan_duoc_trich`, `test_kiem_trich_dan_vi_du_5_va_bien`] Hai đột biến sống (M2, M3).**
   - M2: câu trả lời giả lập "[1]; [3] và [2]" cho cùng `nguon` theo thứ tự số và theo thứ tự xuất hiện, nên test không phân biệt được.
   - M3: không có trích dẫn hai chữ số.
   - Đề xuất: thêm một ca `"... [3] ... [1]"` với $k = 3$; với kho Ví dụ 3, kỳ vọng `nguon == ["cong-tac-phi.md", "nghi-phep.md"]`, còn thứ tự xuất hiện sẽ cho ngược lại. Thêm `f("Ý [1] và [12].", 2)["hop_le"] is False` vào test `kiem_trich_dan`. Giữ 35 test bằng cách gộp vào test sẵn có.
2. **[tests/test_lab11.py dòng 27 và dòng 233] Chú thích "hàm nào sai thì chỉ test của hàm đó trượt" chưa đúng hết.** `test_truy_xuat_diem_la_cosine_giam_dan_va_dung_k` dùng `lab11.NhungHashing` và `lab11.cosine` của sinh viên: `NhungHashing` sai thì cả test của `truy_xuat` cũng trượt. Có thể dùng `NhungTuiAmTiet` và một cosine NumPy tham chiếu trong test này, hoặc sửa chú thích.
3. **[README dòng 27] Ghi rõ nguồn gốc hai tệp `kho/cong-tac-phi.md`, `kho/bao-mat.md`.** README đã nói bài giảng không in chúng, nhưng chưa nói ai soạn. Đề xuất thêm: "do người biên soạn soạn theo bản tóm tắt ở bài giảng Tuần 11 (dòng 302), độ dài khớp Ví dụ 3; dữ liệu giả lập". Tương tự với dòng 24: "bài giảng tuần 12 in nguyên văn" nên thêm "(thêm dòng trống giữa các đoạn theo quy ước Tuần 12 dòng 263)".
4. **[solution/dap-an-bao-cao.md dòng 41] "câu trong phạm vi thấp nhất là Q4 0,5205" chỉ đúng với `NhungTuiAmTiet`.** Với `NhungHashing`, câu thấp nhất là Q5 0,5150. Khoảng ngưỡng ghi ngay sau đó đã đúng. Sửa câu chữ cho khớp.
5. **[README dòng 16] Yêu cầu Python.** scikit-learn 1.10.0 khai báo `Requires-Python >=3.12` (metadata gói đã cài), cao hơn mốc ≥3.11 của `langchain-core`/`langchain-text-splitters`. Phòng máy Python 3.11 vẫn làm được với bản scikit-learn cũ hơn, vì `HashingVectorizer` và các tham số dùng ở đây đã có từ lâu. Nên ghi một câu để giảng viên khỏi bất ngờ khi cài, và đưa vào ý `[Cần bổ sung…]` sẵn có.
6. **[README mục 6, tiêu chí A] Bậc thang dốc.** 34/35 test đạt chỉ được 4,5/6,0, tức mất 1,5 điểm vì một test. Có thể cân nhắc tính tỉ lệ (6,0 × số test/35, làm tròn 0,5), nhưng cần giảng viên quyết vì liên quan cách chấm chung các lab (câu hỏi 2).
7. **[README mục 4.1; tuan-11.md mục 9, dòng 746–754] Lịch thực hành khác lịch ở bài giảng.** README tự nêu khác biệt (bài giảng cho nhóm dùng tài liệu riêng ngay; lab chấm trên kho mẫu) và ghi "chưa đo trên lớp". Bài giảng giao đề chi tiết cho LAB-11 nên không mâu thuẫn. Dù vậy, nên đồng bộ mục 9 của LEC-11 theo README sau khi giảng viên chốt (câu hỏi 3), tránh tình huống như B2 của LAB-05.
8. **[README nhiệm vụ 3, câu 4] Phần Hit@k/MRR và kịch bản prompt injection chạm nội dung CLO5 (Evals, OWASP) của Tuần 12/14.** Gắn CLO6 · Bloom 3 vẫn đúng với `clo.json` tuần 11. Có thể thêm một câu chỉ ra đây là bước chuẩn bị cho bộ Evals Tuần 12, để sinh viên thấy mạch nối.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Phòng máy có Python ≥3.11 (≥3.12 nếu muốn đúng scikit-learn 1.10.0) không? Cách nộp và hạn nộp LAB-11 là gì? Đây là 2 chỗ `[Cần bổ sung…]` còn lại.
2. Tiêu chí A theo bậc (35 / 27–34 / 18–26 / 0–17) hay theo tỉ lệ số test? Nên thống nhất cho mọi lab.
3. Có chấp nhận lịch 100 phút của README (nhiệm vụ 1–3 trên lớp, báo cáo ở nhà, tài liệu nhóm chuyển sang câu 6 tuỳ chọn) và cập nhật LEC-11 mục 9 theo đó không?
4. (Giữ từ LEC-11) Lớp dùng Gemini embedding thật hay chỉ embedding ngoại tuyến? LAB-11 chọn ngoại tuyến cho phần chấm, Gemini là tuỳ chọn không chấm, kèm cảnh báo về việc gửi dữ liệu ra ngoài.

Ghi chú dọn dẹp: `__pycache__` (solution/starter/tests) và `.pytest_cache` sinh ra trong lượt phản biện này đã được xoá; thư mục tạm của script độc lập và các bản đột biến cũng đã xoá.
