# Đáp án và hướng dẫn chấm báo cáo LAB-07 (dành cho giảng viên, không phát cho sinh viên)

Số liệu câu 1–3 tính bằng `solution/lab07.py` (Python 3.13, NumPy 2.5.3), làm tròn 4 chữ số. Câu 4–5 không có đáp án số duy nhất; chấm theo hướng dẫn. Mọi câu thuộc CLO3, Bloom 3.

## Câu 1
Logits `[2.5, 2.2, 1.4, 0.8, -0.3, -1.5]` (bún cá, nem nướng, bánh căn, yến sào, phở, pizza).

| Cấu hình | bún cá | nem nướng | bánh căn | yến sào | phở | pizza |
|---|---|---|---|---|---|---|
| $T = 1$ | 0,4282 | 0,3172 | 0,1425 | 0,0782 | 0,0260 | 0,0078 |
| (a) $T = 0{,}7$ | 0,5079 | 0,3309 | 0,1055 | 0,0448 | 0,0093 | 0,0017 |
| (b) top-k = 3 | 0,4822 | 0,3572 | 0,1605 | 0 | 0 | 0 |
| (c) top-p = 0,7 | 0,5744 | 0,4256 | 0 | 0 | 0 | 0 |
| (d) top-k = 4, top-p = 0,9 | 0,4822 | 0,3572 | 0,1605 | 0 | 0 | 0 |
| (e) penalty 1,3, $T = 1$ | 0,2971 | 0,3919 | 0,1761 | 0,0966 | 0,0322 | 0,0062 |

- (a): $z/T = [3{,}5714;\ 3{,}1429;\ 2;\ 1{,}1429;\ -0{,}4286;\ -2{,}1429]$; phân phối nhọn hơn $T = 1$, thứ hạng không đổi.
- (c): tổng tích luỹ $0{,}4282 \to 0{,}7454 \ge 0{,}7$, giữ 2 token.
- (e): logits sau phạt $[1{,}9231;\ 2{,}2;\ 1{,}4;\ 0{,}8;\ -0{,}3;\ -1{,}95]$ (bún cá chia 1,3; pizza nhân 1,3). Greedy trước khi phạt chọn "bún cá" (id 0), sau khi phạt chọn "nem nướng" (id 1). Xác suất của "pizza" giảm từ 0,0078 xuống 0,0062.
- Lấy mẫu (d), 1000 lần, `seed=2026`: lời giải tham khảo (dùng `rng.choice(size=n, p=q)`) cho `[441, 384, 175, 0, 0, 0]`, gần $[0{,}4822;\ 0{,}3572;\ 0{,}1605]$. Cách rút khác (ví dụ tự cài CDF ngược bằng `rng.random`) cho con số khác một chút; chấm đúng nếu ba token đầu có tần suất gần lý thuyết (lệch cỡ vài phần trăm) và ba token cuối bằng 0.

## Câu 2
- Đúng quy ước `generate()`: top-k = 4 giữ 4 token, chuẩn hoá lại thành $[0{,}4432;\ 0{,}3283;\ 0{,}1475;\ 0{,}0810]$, cộng dồn $0{,}4432 \to 0{,}7715 \to 0{,}9190 \ge 0{,}9$, nên top-p giữ 3 token: $[0{,}4822;\ 0{,}3572;\ 0{,}1605;\ 0;\ 0;\ 0]$.
- Tính nhầm trên phân phối đầy đủ: cộng dồn $0{,}4282 \to 0{,}7454 \to 0{,}8879 < 0{,}9 \to 0{,}9661$, giữ 4 token (đúng bằng tập top-k), phân phối $[0{,}4432;\ 0{,}3283;\ 0{,}1475;\ 0{,}0810;\ 0;\ 0]$.
- Giải thích cần có: bộ xử lý top-p nhận logits đầu ra của top-k (token bị loại đã là $-\infty$) và lấy softmax trên chính logits đó rồi mới cộng dồn [W58][W63]. Chấm đủ ý khi nêu đúng số token của hai cách (3 và 4) và nêu thứ tự top-k trước top-p.

## Câu 3
- penalty 1,0: "đẹp và biển đẹp và biển đẹp và biển đẹp" (10 token, không gặp EOS).
- penalty 1,2: "đẹp và xanh . <eos>" (dừng sau 5 token).
- Bước 3 (token cuối là "và"): logit "biển" 2,4; vì "biển" có trong prompt nên bị chia 1,2 thành 2,0 < 2,2 của "xanh", Greedy chọn "xanh".
- Nếu chỉ phạt token mới sinh: ở bước 3 "biển" chưa được sinh nên giữ 2,4 > 2,2, Greedy vẫn chọn "biển"; chuỗi thành "đẹp và biển đẹp và xanh . <eos>" (vòng lặp kéo dài thêm một lượt). Với mô hình decoder-only, Transformers xét cả prompt theo mặc định [W57].
- Rủi ro: penalty cao làm mô hình né cả thuật ngữ, tên riêng cần lặp (ví dụ "Nha Trang" có trong prompt); tác giả CTRL gợi ý khoảng 1,2 [W61], tài liệu dùng ví dụ 1,1 [W57].

## Câu 4 (Phần B) — hướng dẫn chấm
- (a) Với `Qwen/Qwen2.5-0.5B-Instruct`, kỳ vọng thấy `do_sample=True`, `temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.1` [W62]. Nếu lớp dùng mô hình khác, chấm theo đầu ra in thực tế.
- (b) Các nhận xét hợp lý (chưa được kiểm chứng bằng chạy thật trong phiên biên soạn; chấm theo đầu ra sinh viên có):
  - Greedy và Beam cho cùng văn bản ở 2 seed (không lấy mẫu); Sampling đổi theo seed.
  - Greedy có thể lặp khi chuỗi dài [W54]; penalty 1,2 thường giảm lặp nhưng có thể né từ khoá của prompt (câu 3).
  - Beam chọn chuỗi xác suất tổng cao, có thể nhạt, chung chung [W59].
  - Độ dài: phụ thuộc EOS hoặc `max_new_tokens=80` [W55].
  - Sinh viên phải giải thích được vì sao cấu hình Sampling đặt `top_k=0` (tắt top-k 20 của mô hình) [W62][W63].
- (c) Kỳ vọng: đệm phải làm hàng ngắn sinh tiếp sau token đệm, đầu ra kém hoặc lặp; đệm trái cho đầu ra hợp lý [W55]. Kết quả cụ thể với Qwen chưa được chạy; chấm theo giải thích nguyên nhân.

## Câu 5 — hướng dẫn chấm
Gợi ý (không bắt buộc đúng một con số; chấm theo lý giải gắn với đặc điểm tác vụ):
- (a) FAQ theo mẫu: Greedy (`do_sample=False`), `max_new_tokens` vừa đủ; đặt tường minh `repetition_penalty` nếu mô hình có mặc định khác 1,0 [W54][W62].
- (b) Dịch: Beam Search (`num_beams` > 1), tác vụ bám đầu vào [S01, Chương 3, Module 3.1][W54].
- (c) 3 lời chào khác nhau: Sampling (`do_sample=True`), temperature khoảng 0,8 trở lên, top-p khoảng 0,9; có thể chạy nhiều lần hoặc nhiều seed [W55][W59].
- Trừ điểm nếu đặt `temperature` mà không bật `do_sample=True` trên mô hình dùng mặc định thư viện (temperature không có tác dụng [W55]).
