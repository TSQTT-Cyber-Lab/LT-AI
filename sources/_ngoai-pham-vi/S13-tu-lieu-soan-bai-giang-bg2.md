<!-- source: S13 | 01-BAI-GIANG/Kich-ban-giang-day/Tu-lieu-soan-bai-giang_BG2.docx -->
# [S13] Tu-lieu-soan-bai-giang_BG2.docx

### Bài giảng: Câu lện điều khiển và vòng lặp trong Python

**Thời lượng:** 3 tiết (135 phút)

**Mục tiêu bài học:**

* Hiểu và vận hành được các cấu trúc điều kiện: boolean, if, else, elif.
* Nắm được các biểu thức pass, break, và continue.
* Hiểu và vận hành được các cấu trúc vòng lặp: for, while, for/else, while/else.
* Biết cách sử dụng vòng lặp lồng nhau và so sánh số thực một cách chính xác.

### Tiết 1: Cấu trúc điều kiện (45 phút)

#### 1. Giới thiệu Biểu thức Boolean (10 phút)

* **Khái niệm:** Biểu thức Boolean là biểu thức có giá trị là **True** hoặc **False**. Đây là nền tảng để điều khiển luồng chương trình.
* **Toán tử so sánh:**
  + x == y: True nếu x bằng y.
  + x != y: True nếu x khác y.
  + x < y: True nếu x nhỏ hơn y.
  + x > y: True nếu x lớn hơn y.
  + x <= y: True nếu x nhỏ hơn hoặc bằng y.
  + x >= y: True nếu x lớn hơn hoặc bằng y. 1
* **Ví dụ minh họa:**
  Python
  a = 10
  b = 20
  print(f"a < b: {a < b}") # Output: True
  print(f"a == b: {a == b}") # Output: False

#### 2. Các cấu trúc điều kiện if, if...else, if...elif...else (25 phút)

* **if:** Khối lệnh chỉ được thực thi khi điều kiện là True. 2
  + **Cú pháp:**
    Python
    if condition:
     # block of code to be executed
  + **Ví dụ:**
    Python
    score = 8.5
    if score >= 8.0:
     print("Chúc mừng! Bạn đã đạt loại Giỏi.")
* **if...else:** Khối lệnh if được thực thi khi điều kiện True, ngược lại khối else sẽ được thực thi.
  + **Cú pháp:**
    Python
    if condition:
     # if-block
    else:
     # else-block
  + **Ví dụ:**
    Python
    dtb = float(input("Nhập điểm trung bình: "))
    if dtb >= 5.0:
     print("Bạn đã đậu!")
    else:
     print("Bạn đã rớt!")
* **if...elif...else:** Sử dụng cho các trường hợp có nhiều điều kiện phức tạp. 4
  + **Cú pháp:**
    Python
    if condition1:
     # block 1
    elif condition2:
     # block 2
    else:
     # block n
  + **Ví dụ:**
    Python
    dtb = float(input("Nhập điểm trung bình: "))
    if dtb >= 9:
     print("Bạn xếp loại Giỏi.")
    elif dtb >= 7:
     print("Bạn xếp loại Khá.")
    elif dtb >= 5:
     print("Bạn xếp loại Trung bình.")
    else:
     print("Chia tay hoàng hôn.")

#### 3. Biểu thức pass (10 phút)

* **Khái niệm:** pass là một câu lệnh rỗng, không làm gì cả. Nó dùng để giữ chỗ cho một khối lệnh mà bạn dự định sẽ viết sau. 5
* **Ví dụ:**
  Python
  age = 25
  if age > 18:
   # Giả sử bạn muốn thêm logic vào đây sau
   pass
  else:
   print("Bạn chưa đủ tuổi.")

### Tiết 2: Cấu trúc lặp (45 phút)

#### 1. Vòng lặp while (20 phút)

* **Khái niệm:** Vòng lặp while lặp lại một khối lệnh chừng nào điều kiện còn đúng. 6
  + **Cú pháp:**
    Python
    while condition:
     # block of code
  + **Lưu ý:** Cần có một cơ chế để thay đổi điều kiện, nếu không sẽ dẫn đến vòng lặp vô tận.
* **Ví dụ 1: Tính tổng các số từ 1 đến N.**
  Python
  n = int(input("Nhập N: "))
  s = 0
  i = 1
  while i <= n:
   s += i
   i += 1
  print(f"Tổng các số từ 1 đến {n} là: {s}")
* **Ví dụ 2: Lặp vô tận và thoát với break:**
  Python
  while True:
   s = input("Nhập 'k' để thoát: ")
   if s == 'k':
   break
   print("Chương trình tiếp tục chạy...")
  print("Đã thoát khỏi chương trình.")

#### 2. Vòng lặp for (25 phút)

* **Khái niệm:** Vòng lặp for được dùng để duyệt qua một chuỗi, danh sách, tuple, dictionary, hoặc các đối tượng có thể lặp (iterable) khác. 7
  + **Cú pháp:**
    Python
    for element in iterable:
     # block of code
  + **Hàm range():** Tạo một chuỗi số, thường dùng để lặp qua các chỉ số. 8
    - range(stop): Tạo chuỗi từ 0 đến stop-1.
    - range(start, stop): Tạo chuỗi từ start đến stop-1.
    - range(start, stop, step): Tạo chuỗi với bước nhảy.
* **Ví dụ 1: In các số từ 0 đến 9.**
  Python
  for i in range(10):
   print(i, end=' ')
  # Output: 0 1 2 3 4 5 6 7 8 9
* **Ví dụ 2: Duyệt danh sách và tính tổng.**
  Python
  numbers = [1, 5, 2, 8, 3]
  total = 0
  for num in numbers:
   total += num
  print(f"Tổng các phần tử trong danh sách là: {total}")

### Tiết 3: Ứng dụng và bài tập thực hành (45 phút)

#### 1. Cấu trúc lặp nâng cao (15 phút)

* **break và continue trong vòng lặp:**
  + break: Thoát hoàn toàn khỏi vòng lặp gần nhất. 9
  + continue: Bỏ qua lần lặp hiện tại và chuyển sang lần lặp kế tiếp. 10
  + **Ví dụ:**
    Python
    for i in range(1, 10):
     if i % 2 == 0:
     continue # Bỏ qua số chẵn
     if i == 7:
     break # Dừng khi gặp số 7
     print(i, end=' ')
    # Output: 1 3 5
* **Vòng lặp lồng nhau:** 11
  + **Ví dụ: Vẽ một tam giác vuông bằng ký tự \***
    Python
    n = int(input("Nhập chiều cao tam giác: "))
    for i in range(n):
     for j in range(i + 1):
     print("\*", end=" ")
     print() # Xuống dòng sau mỗi hàng
* **for/else và while/else:** Khối else sẽ chạy khi vòng lặp kết thúc một cách tự nhiên (không bị break). 12121212
  + **Ví dụ for/else:**
    Python
    is\_prime = True
    for i in range(2, 10):
     if 10 % i == 0:
     is\_prime = False
     break
    else:
     print("10 là số nguyên tố")

    if not is\_prime:
     print("10 không phải là số nguyên tố")

    \*Giải thích: Vòng lặp for trên không chạy hết vì nó tìm thấy 10 chia hết cho 2, nên break được gọi, do đó khối else không được thực thi.

#### 2. Bài tập thực hành có tính ứng dụng (30 phút)

* **Bài tập 1: Phân loại email spam (Sử dụng điều kiện và vòng lặp)**
  + **Đề bài:** Viết chương trình duyệt qua một danh sách email và in ra các email bị coi là "spam". Một email được coi là spam nếu nó chứa từ khóa "sale" hoặc "free offer".
  + **Gợi ý:** Sử dụng vòng lặp for để duyệt danh sách, dùng câu lệnh if và toán tử in để kiểm tra từ khóa.
  + **Đầu vào:** emails = ["meeting reminder", "new project plan", "exclusive sale!", "free offer for you", "important notice"]
  + **Đầu ra mong muốn:**
    Email bị gắn cờ SPAM: exclusive sale!
    Email bị gắn cờ SPAM: free offer for you
  + **Lời giải tham khảo:**
    Python
    emails = ["meeting reminder", "new project plan", "exclusive sale!", "free offer for you", "important notice"]

    print("Bắt đầu quét email...")
    for email in emails:
     if "sale" in email or "free offer" in email:
     print(f"Email bị gắn cờ SPAM: {email}")

    print("Kết thúc quá trình quét.")
* **Bài tập 2: Tính toán lợi nhuận (Sử dụng điều kiện và vòng lặp)**
  + **Đề bài:** Một công ty bán 3 loại sản phẩm với giá và chi phí khác nhau. Hãy viết chương trình tính tổng lợi nhuận.
    - Sản phẩm A: Giá bán = 100, Chi phí = 50.
    - Sản phẩm B: Giá bán = 150, Chi phí = 70.
    - Sản phẩm C: Giá bán = 200, Chi phí = 90.
  + **Gợi ý:** Sử dụng một danh sách các dictionary, mỗi dictionary đại diện cho một sản phẩm. Dùng vòng lặp for để duyệt qua danh sách, tính lợi nhuận cho từng sản phẩm và cộng dồn.
  + **Đầu vào:** sales = [{"product": "A", "quantity": 10}, {"product": "B", "quantity": 5}, {"product": "C", "quantity": 8}]
  + **Đầu ra mong muốn:**
    Lợi nhuận từ sản phẩm A: 500
    Lợi nhuận từ sản phẩm B: 400
    Lợi nhuận từ sản phẩm C: 880
    Tổng lợi nhuận: 1780
  + **Lời giải tham khảo:**
    Python
    products = {
     "A": {"price": 100, "cost": 50},
     "B": {"price": 150, "cost": 70},
     "C": {"price": 200, "cost": 90}
    }

    sales = [
     {"product": "A", "quantity": 10},
     {"product": "B", "quantity": 5},
     {"product": "C", "quantity": 8}
    ]

    total\_profit = 0
    for sale in sales:
     product\_id = sale["product"]
     quantity = sale["quantity"]

     product\_info = products[product\_id]
     unit\_profit = product\_info["price"] - product\_info["cost"]

     profit = unit\_profit \* quantity
     total\_profit += profit

     print(f"Lợi nhuận từ sản phẩm {product\_id}: {profit}")

    print(f"Tổng lợi nhuận: {total\_profit}")