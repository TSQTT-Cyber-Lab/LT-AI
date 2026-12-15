<!-- source: S30 | 01-BAI-GIANG/Slides/W03_Cau-lenh-dieu-khien-va-vong-lap.pptx -->
# [S30] W03_Cau-lenh-dieu-khien-va-vong-lap.pptx

<!-- Slide number: 1 -->

# Python Lập Trình AI: Câu Lệnh Điều Khiển & Vòng Lặp

### Notes:

<!-- Slide number: 2 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:04-d0shoa475iks832je3c0.png](Image1.jpg)

# Nội dung
Câu lệnh điều khiển & vòng lặp trong AI

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Ứng dụng câu lệnh điều khiển & vòng lặp

Vòng lặp

Câu lệnh điều khiển

2

### Notes:

<!-- Slide number: 3 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
CÂU LỆNH ĐIỀU KHIỂN
3

### Notes:

<!-- Slide number: 4 -->

Biểu thức Boolean

Khái niệm
Biểu thức Boolean là nền tảng của lập trình AI. Giá trị True/False giúp điều khiển luồng chương trình. Ví dụ: `x > y` trả về True nếu x lớn hơn y.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Toán tử so sánh

Các toán tử so sánh như `==`, `!=`, `<`, `>`, `<=`, `>=` giúp kiểm tra điều kiện. Ví dụ: `a == b` trả về False nếu a không bằng b.
02

Ví dụ minh họa
Ví dụ: `a = 10; b = 20; print(a < b)` trả về True. Biểu thức Boolean là cơ sở để sử dụng lệnh if, else trong AI.

03

4

### Notes:

<!-- Slide number: 5 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:47-d0shoks75iks832je3lg.png](Image1.jpg)
Câu lệnh if
Câu lệnh if chỉ thực thi khối lệnh khi điều kiện là True. Ví dụ: `if score >= 8.0: print("Giỏi")` giúp phân loại dữ liệu trong AI.

Câu lệnh if...Else

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
if...else giúp thực thi lệnh khác khi điều kiện không đúng. Ví dụ: `if dtb >= 5.0: print("Đậu") else: print("Rớt")` phân loại kết quả.
Câu lệnh if, if...Else, if...Elif...Else
Câu lệnh if...Elif...Else
if...elif...else dùng cho nhiều điều kiện. Ví dụ: `if dtb >= 9: print("Giỏi") elif dtb >= 7: print("Khá") else: print("Trung bình")` giúp phân tích dữ liệu phức tạp.
5

### Notes:

<!-- Slide number: 6 -->

Biểu thức pass

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:37-d0shoic75iks832je3jg.jpeg](Image1.jpg)
Ví dụ
Khái niệm

Ví dụ: `if age > 18: pass else: print("Chưa đủ tuổi")` giúp bạn tạm thời bỏ qua logic trong AI.
pass là lệnh rỗng, dùng để giữ chỗ. Ví dụ: `if age > 18: pass` giúp bạn đặt logic sau.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
6

### Notes:

<!-- Slide number: 7 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
02

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
VÒNG LẶP
7

### Notes:

<!-- Slide number: 8 -->

Vòng lặp while

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:31-d0shogs75iks832je3ig.png](Image3.jpg)
Khái niệm

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:28-d0shog475iks832je3h0.png](Image1.jpg)
while lặp lại khi điều kiện đúng. Ví dụ: `while i <= n: s += i; i += 1` tính tổng từ 1 đến N.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:28-d0shog475iks832je3h0.png](Image2.jpg)
Ví dụ minh họa
Ví dụ: `while True: s = input("Nhập 'k' để thoát"); if s == 'k': break` giúp thoát vòng lặp vô tận.
8

### Notes:

<!-- Slide number: 9 -->

Vòng lặp for

02

01

03
Hàm range()

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
range(stop), range(start, stop), range(start, stop, step) tạo chuỗi số. Ví dụ: `for i in range(1, 10, 2): print(i)` in số lẻ.
Ví dụ minh họa
Khái niệm
Ví dụ: `numbers = [1, 5, 2, 8, 3]; total = 0; for num in numbers: total += num` tính tổng danh sách.
for duyệt qua iterable. Ví dụ: `for i in range(10): print(i)` in các số từ 0 đến 9.
9

### Notes:

<!-- Slide number: 10 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
03

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
ỨNG DỤNG CÂU LỆNH ĐIỀU KHIỂN & VÒNG LẶP
10

### Notes:

<!-- Slide number: 11 -->

Câu lệnh break, continue, vòng lặp lồng nhau

break và continue
break thoát vòng lặp, continue bỏ qua lần lặp. Ví dụ: `for i in range(1, 10): if i % 2 == 0: continue; if i == 7: break; print(i)` in số lẻ đến 7.

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)

Vòng lặp lồng nhau
for/else và while/else
Ví dụ: `for i in range(n): for j in range(i + 1): print("*", end=" "); print()` vẽ tam giác vuông.
for/else chạy khi vòng lặp kết thúc tự nhiên. Ví dụ: `for i in range(2, 10): if 10 % i == 0: break; else: print("10 là số nguyên tố")` kiểm tra số nguyên tố.
11

### Notes:

<!-- Slide number: 12 -->

Bài tập thực hành
Tính toán lợi nhuận

Đề bài: Tính tổng lợi nhuận từ danh sách sản phẩm. Ví dụ: `products = {"A": {"price": 100, "cost": 50}, "B": {"price": 150, "cost": 70}}; sales = [{"product": "A", "quantity": 10}, {"product": "B", "quantity": 5}]; total_profit = 0; for sale in sales: product_id = sale["product"]; quantity = sale["quantity"]; unit_profit = products[product_id]["price"] - products[product_id]["cost"]; profit = unit_profit * quantity; total_profit += profit; print(profit)`.

Phân loại email spam

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Đề bài: Duyệt danh sách email, in email spam chứa "sale" hoặc "free offer". Ví dụ: `emails = ["exclusive sale!", "free offer for you"]; for email in emails: if "sale" in email or "free offer" in email: print(email)`.

### Notes:

<!-- Slide number: 13 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:11-d0shobs75iks832je3cg.png](Image1.jpg)
04

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
CÂU LỆNH ĐIỀU KHIỂN & VÒNG LẶP TRONG AI
13

### Notes:

<!-- Slide number: 14 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:37-d0shoic75iks832je3kg.jpeg](Image1.jpg)

Ứng dụng trong AI

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Phân tích dữ liệu
if, else, vòng lặp giúp phân tích dữ liệu trong AI. Ví dụ: phân loại hình ảnh, lọc dữ liệu nhiễu.

Huấn luyện mô hình
Vòng lặp while, for giúp lặp lại quá trình huấn luyện mô hình. Ví dụ: lặp qua các epoch để tối ưu mô hình.

14

### Notes:

<!-- Slide number: 15 -->

Bài tập minh hoạ

Kiểm tra số nguyên tố

Đề bài: Viết hàm kiểm tra số nguyên tố. Ví dụ: `def is_prime(n): if n <= 1: return False; for i in range(2, int(n**0.5) + 1): if n % i == 0: return False; return True`.

01

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
Lọc sinh viên điểm cao
Đề bài: Lọc sinh viên có điểm trung bình > 8.0. Ví dụ: `students = [{"name": "A", "score": 8.5}, {"name": "B", "score": 7.5}]; for student in students: if student["score"] > 8.0: print(student["name"])`.

02

Game đoán số
Đề bài: Viết chương trình game đoán số. Ví dụ: `import random; number = random.randint(1, 100); guess = None; while guess != number: guess = int(input("Guess a number: ")); if guess > number: print("Too high") elif guess < number: print("Too low") else: print("Correct!")`.

03

15

### Notes:

<!-- Slide number: 16 -->

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:55-d0shoms75iks832je3m0.png](Image1.jpg)

![https://test-kimi-img.moonshot.cn/pub/slides/slides_tmpl/image/25-05-30-10:47:19-d0shods75iks832je3e0.png](Image0.jpg)
THANKS

### Notes: