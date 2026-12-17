# Đáp án tham chiếu — bao-cao.md LAB-05 (dành cho giảng viên chấm)

Không phát cho sinh viên. Các số dưới đây tính bằng tay và bằng lời giải tham khảo `solution/lab05.py`. Sinh viên có thể lệch ở chữ số thập phân; chấp nhận sai số làm tròn.

## Câu 1 — Đếm token (Bloom 2)
| Câu | `tokenize_word` | `tokenize_char` |
|---|---|---|
| "Tôi muốn chuyển khoản liên ngân hàng." | 8 token: Tôi, muốn, chuyển, khoản, liên, ngân, hàng, . | 31 ký tự (không tính khoảng trắng, dạng NFC) |
| "I want to transfer money to another bank." | 9 token: I, want, to, transfer, money, to, another, bank, . | 34 ký tự (không tính khoảng trắng) |

Điểm cần có: giải thích số token theo từ ít hơn số ký tự; nêu một ưu điểm (chuỗi ngắn, giữ nghĩa từ) và một nhược điểm (từ mới, từ ghép tiếng Việt dễ thành `<unk>` khi từ vựng cố định) [W39]. Không chấp nhận số liệu chép từ bài giảng mà không nói rõ là của LEC-05.

## Câu 2 — Vòng BPE trên Ví dụ 1 (Bloom 2)
- Vòng 1: cặp `("u","g")`, tần suất 20 (10 + 5 + 5), lớn nhất. Đối chiếu: `("p","u")` 17, `("u","n")` 16, `("h","u")` 15.
- Vòng 2: cặp `("u","n")`, tần suất 16 (12 + 4). Đối chiếu: `("h","ug")` 15, `("p","u")` 12.
- Vòng 3: cặp `("h","ug")`, tần suất 15 (10 + 5). Đối chiếu: `("p","un")` 12, `("p","ug")` 5, `("ug","s")` 5, `("b","un")` 4.
- Kết quả `bpe_train(LECTURE_WORDS, 3)`: `[("u","g"), ("u","n"), ("h","ug")]`; từ vựng 10 token (7 ký tự nền + 3 token mới), đúng công thức |V| = |V0| + M.

## Câu 3 — Shape và lỗi kiểu (Bloom 2)
- Lô 4 × 6 chỉ số, `embedding_dim = 8`: shape `(4, 6, 8)`, theo quy tắc $(*, H)$ [W41].
- Tensor số thực không phải chỉ số hợp lệ vì bảng tra cứu cần chỉ số nguyên để chọn hàng. `EmbeddingTable.lookup` ném `TypeError` với `1.0`. Với `nn.Embedding` của PyTorch, lỗi là kiểu dữ liệu không đúng cho `LongTensor` [W41].

## Câu 4 — Cosine với vector giả lập (Bloom 2)
Truy vấn q = [0.9, 0.1, 0.0].
- cos(q, A) ≈ 0.984 (A = "Tôi muốn chuyển khoản")
- cos(q, B) ≈ 0.012 (B = "Thời tiết hôm nay đẹp")
- cos(q, C) ≈ 0.996 (C = "Chuyển tiền liên ngân hàng")

Kết luận đúng: C gần q nhất, sau đó A; B gần như trực giao với q. Sinh viên phải nêu rõ vector là giả lập, không phải embedding thật.

## Gợi ý chấm
- Số liệu sai do nhầm dạng NFC/NFD hoặc không bỏ khoảng trắng: trừ tiêu chí C ở mức "Khá", không trừ mức "Đạt" nếu giải thích đúng.
- Câu 2 thiếu bước đối chiếu với Ví dụ 1 hoặc không nêu tần suất: tối đa mức "Khá".
