# Đáp án tham chiếu — bao-cao.md LAB-05 (dành cho giảng viên chấm)

Không phát cho sinh viên. Các số dưới đây tính bằng tay và bằng lời giải tham khảo `solution/lab05.py` (gọi mã có sẵn `lab05_san.py`). Cả 4 câu ở mức CLO1 · Bloom 2 (giải thích, so sánh kết quả chạy mã có sẵn), khớp `clo.json` và LEC-05 mục 9. Sinh viên có thể lệch ở chữ số thập phân; chấp nhận sai số làm tròn.

## Câu 1 — Đếm token (Bloom 2)
| Câu | `token_counts(...)["word"]` (`tokenize_word`) | `token_counts(...)["char"]` (`tokenize_char`) |
|---|---|---|
| "Tôi muốn chuyển khoản liên ngân hàng." | 8 token: Tôi, muốn, chuyển, khoản, liên, ngân, hàng, . | 31 ký tự (không tính khoảng trắng, dạng NFC) |
| "I want to transfer money to another bank." | 9 token: I, want, to, transfer, money, to, another, bank, . | 34 ký tự (không tính khoảng trắng) |

Điểm cần có: giải thích số token theo từ ít hơn số ký tự; nêu một ưu điểm (chuỗi ngắn, giữ nghĩa từ) và một nhược điểm (từ mới, từ ghép tiếng Việt dễ thành `<unk>` khi từ vựng cố định) [W39]. Không chấp nhận số liệu chép từ bài giảng mà không nói rõ là của LEC-05.

## Câu 2 — Vòng BPE trên Ví dụ 1 (Bloom 2)
Sinh viên chạy `bpe_trace(Ví dụ 1, 3)` có sẵn (hoặc `python lab05_san.py`), đọc kết quả bằng `summarize_merges` và `why_chosen`, rồi giải thích. Không yêu cầu tự viết BPE (việc đó thuộc nhiệm vụ 5A tuỳ chọn, Bloom 3).
- Vòng 1: cặp `("u","g")`, tần suất 20 (10 + 5 + 5), lớn nhất. Đối chiếu: `("p","u")` 17, `("u","n")` 16, `("h","u")` 15.
- Vòng 2: cặp `("u","n")`, tần suất 16 (12 + 4). Đối chiếu: `("h","ug")` 15, `("p","u")` 12.
- Vòng 3: cặp `("h","ug")`, tần suất 15 (10 + 5). Đối chiếu: `("p","un")` 12, `("p","ug")` 5, `("ug","s")` 5, `("b","un")` 4.
- `summarize_merges(...)` = `[(("u","g"), 20), (("u","n"), 16), (("h","ug"), 15)]`.
- `why_chosen` từng vòng: `(("u","g"), 20, ("p","u"), 17)`, `(("u","n"), 16, ("h","ug"), 15)`, `(("h","ug"), 15, ("p","un"), 12)`. Lý do cần nêu: cặp được gộp có tần suất lớn nhất, lớn hơn cặp đứng thứ hai.
- Sau 3 vòng có 3 token mới (ug, un, hug) thêm vào 7 ký tự nền, tổng 10 token, đúng |V| = |V0| + M.

## Câu 3 — Shape và lỗi kiểu (Bloom 2)
- Lô 4 × 6 chỉ số, `embedding_dim = 8`: shape `(4, 6, 8)` (`predict_shape((4, 6), 8)`; trùng `EmbeddingTable(10, 8).output_shape` với lô 4 × 6), theo quy tắc $(*, H)$ [W41].
- Tensor số thực không phải chỉ số hợp lệ vì bảng tra cứu cần chỉ số nguyên để chọn hàng. `EmbeddingTable.lookup` có sẵn ném `TypeError` với `1.0`; `lookup_error_kind(table, [[1.0]])` trả về `"TypeError"`. Với `nn.Embedding` của PyTorch, lỗi là kiểu dữ liệu không đúng cho `LongTensor` [W41].

## Câu 4 — Cosine với vector giả lập (Bloom 2)
Truy vấn q = [0.9, 0.1, 0.0]. `rank_by_cosine(q, {A, B, C})` cho thứ tự C, A, B.
- cos(q, A) ≈ 0.984 (A = "Tôi muốn chuyển khoản")
- cos(q, B) ≈ 0.012 (B = "Thời tiết hôm nay đẹp")
- cos(q, C) ≈ 0.996 (C = "Chuyển tiền liên ngân hàng")

Kết luận đúng: C gần q nhất, sau đó A; B gần như trực giao với q. Sinh viên phải nêu rõ vector là giả lập, không phải embedding thật.

## Gợi ý chấm
- Số liệu sai do nhầm dạng NFC/NFD hoặc không bỏ khoảng trắng: trừ tiêu chí C ở mức "Khá", không trừ mức "Đạt" nếu giải thích đúng.
- Câu 2 thiếu bước đối chiếu với Ví dụ 1 hoặc không nêu tần suất: tối đa mức "Khá".
