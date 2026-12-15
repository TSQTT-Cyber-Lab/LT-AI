<!-- source: S76 | 03-BAI-TAP/_Ban-cu/W02_BT-buoi-2_ban-cu.docx -->
# [S76] W02_BT-buoi-2_ban-cu.docx

**Bài tập về Cấu trúc điều kiện và Vòng lặp**

### Bài tập về Cấu trúc điều kiện

#### Bài 1: Kiểm tra năm nhuận

* **Đề bài:** Viết chương trình yêu cầu người dùng nhập vào một năm và kiểm tra xem năm đó có phải là năm nhuận hay không.
  + Một năm được coi là năm nhuận nếu nó chia hết cho 4 nhưng không chia hết cho 100, hoặc nó chia hết cho 400.
* **Lời giải:**
  Python
  year = int(input("Nhập một năm: "))

  if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
   print(f"Năm {year} là năm nhuận.")
  else:
   print(f"Năm {year} không phải là năm nhuận.")

#### Bài 2: Giải phương trình bậc nhất

* **Đề bài:** Viết chương trình giải phương trình bậc nhất có dạng ax + b = 0.
  + Yêu cầu người dùng nhập hai số a và b.
* **Lời giải:**
  Python
  a = float(input("Nhập hệ số a: "))
  b = float(input("Nhập hệ số b: "))

  if a == 0:
   if b == 0:
   print("Phương trình có vô số nghiệm.")
   else:
   print("Phương trình vô nghiệm.")
  else:
   x = -b / a
   print(f"Phương trình có nghiệm duy nhất x = {x:.2f}")

#### Bài 3: Xếp loại học lực

* **Đề bài:** Viết chương trình xếp loại học lực dựa trên điểm trung bình (dtb) của sinh viên.
  + dtb >= 9.0: Giỏi
  + 8.0 <= dtb < 9.0: Khá
  + 6.5 <= dtb < 8.0: Trung bình khá
  + 5.0 <= dtb < 6.5: Trung bình
  + dtb < 5.0: Yếu
* **Lời giải:**
  Python
  dtb = float(input("Nhập điểm trung bình: "))

  if dtb >= 9.0:
   print("Xếp loại: Giỏi")
  elif dtb >= 8.0:
   print("Xếp loại: Khá")
  elif dtb >= 6.5:
   print("Xếp loại: Trung bình khá")
  elif dtb >= 5.0:
   print("Xếp loại: Trung bình")
  else:
   print("Xếp loại: Yếu")

#### Bài 4: Tìm số lớn nhất trong ba số

* **Đề bài:** Viết chương trình tìm số lớn nhất trong ba số được người dùng nhập vào.
* **Lời giải:**
  Python
  num1 = float(input("Nhập số thứ nhất: "))
  num2 = float(input("Nhập số thứ hai: "))
  num3 = float(input("Nhập số thứ ba: "))

  max\_num = num1

  if num2 > max\_num:
   max\_num = num2
  if num3 > max\_num:
   max\_num = num3

  print(f"Số lớn nhất là: {max\_num}")

#### Bài 5: Bảng giá vé xem phim

* **Đề bài:** Viết chương trình tính giá vé xem phim dựa trên tuổi của khách hàng.
  + Trẻ em (0-12 tuổi): 50,000 VNĐ.
  + Thanh thiếu niên (13-18 tuổi): 70,000 VNĐ.
  + Người lớn (> 18 tuổi): 100,000 VNĐ.
  + Yêu cầu người dùng nhập tuổi và in ra giá vé tương ứng.
* **Lời giải:**
  Python
  age = int(input("Nhập tuổi của bạn: "))

  if age >= 0 and age <= 12:
   ticket\_price = 50000
  elif age > 12 and age <= 18:
   ticket\_price = 70000
  else:
   ticket\_price = 100000

  print(f"Giá vé của bạn là: {ticket\_price} VNĐ")

### Bài tập về Vòng lặp

#### Bài 6: Tính tổng các số chẵn

* **Đề bài:** Viết chương trình tính tổng các số chẵn từ 1 đến 100.
* **Lời giải:**
  Python
  total = 0
  for i in range(2, 101, 2):
   total += i
  print(f"Tổng các số chẵn từ 1 đến 100 là: {total}")

#### Bài 7: Vẽ hình tam giác vuông

* **Đề bài:** Viết chương trình vẽ một hình tam giác vuông cân bằng ký tự \* có chiều cao là n.
  + Yêu cầu người dùng nhập chiều cao n.
* **Lời giải:**
  Python
  n = int(input("Nhập chiều cao của tam giác: "))

  for i in range(1, n + 1):
   print("\*" \* i)

#### Bài 8: Kiểm tra số nguyên tố

* **Đề bài:** Viết chương trình kiểm tra xem một số nguyên dương n có phải là số nguyên tố hay không.
  + Số nguyên tố là số lớn hơn 1 và chỉ có hai ước là 1 và chính nó.
* **Lời giải:**
  Python
  n = int(input("Nhập một số nguyên dương: "))

  is\_prime = True
  if n <= 1:
   is\_prime = False
  else:
   for i in range(2, int(n\*\*0.5) + 1):
   if n % i == 0:
   is\_prime = False
   break

  if is\_prime:
   print(f"{n} là số nguyên tố.")
  else:
   print(f"{n} không phải là số nguyên tố.")

#### Bài 9: Sàng lọc sinh viên đủ điều kiện làm đồ án

* **Đề bài:** Cho một danh sách sinh viên dưới dạng dictionary. Viết chương trình duyệt qua danh sách và in ra tên của các sinh viên có điểm trung bình (dtb) trên 8.0.
  + **Gợi ý:** Sử dụng vòng lặp for để duyệt danh sách và câu lệnh if để kiểm tra điều kiện.
* **Lời giải:**
  Python
  students = [
   {"name": "Alice", "dtb": 9.2},
   {"name": "Bob", "dtb": 7.8},
   {"name": "Charlie", "dtb": 8.5},
   {"name": "David", "dtb": 6.0},
   {"name": "Eve", "dtb": 8.9},
  ]

  print("Danh sách sinh viên đủ điều kiện làm đồ án:")
  for student in students:
   if student["dtb"] > 8.0:
   print(f"- {student['name']} (Điểm: {student['dtb']})")

#### Bài 10: Game đoán số

* **Đề bài:** Viết một trò chơi đoán số đơn giản.
  + Máy tính sẽ tạo ra một số ngẫu nhiên từ 1 đến 100.
  + Người chơi có tối đa 7 lần đoán.
  + Sau mỗi lần đoán, chương trình sẽ thông báo số bạn đoán lớn hơn hay nhỏ hơn số bí mật.
* **Lời giải:**
  Python
  import random

  secret\_number = random.randint(1, 100)
  guess\_count = 0
  max\_guesses = 7

  print("Chào mừng bạn đến với trò chơi Đoán Số!")
  print(f"Tôi đã nghĩ ra một số từ 1 đến 100. Bạn có {max\_guesses} lần đoán.")

  while guess\_count < max\_guesses:
   try:
   guess = int(input("Nhập số bạn đoán: "))
   guess\_count += 1

   if guess < secret\_number:
   print("Số bạn đoán nhỏ hơn số bí mật.")
   elif guess > secret\_number:
   print("Số bạn đoán lớn hơn số bí mật.")
   else:
   print(f"Chúc mừng! Bạn đã đoán đúng số bí mật là {secret\_number} trong {guess\_count} lần đoán.")
   break
   except ValueError:
   print("Vui lòng nhập một số nguyên hợp lệ.")
  else:
   print(f"Hết lượt đoán! Số bí mật là {secret\_number}.")