<!-- source: S157 | 04-DANH-GIA/Ngan-hang-cau-hoi/CNTT114V1_Ngan-hang-cau-hoi.docx -->
# [S157] CNTT114V1_Ngan-hang-cau-hoi.docx

Table of Contents

# NGÂN HÀNG CÂU HỎI ĐÁNH GIÁ

**Học phần:** CNTT114V1 — Lập trình cho AI và Khoa học dữ liệu
**Phiên bản:** 2026 · **Số câu:** 110 trắc nghiệm + 15 tự luận

## Hướng dẫn sử dụng

Ngân hàng này phục vụ ba mục đích:

1. **Kiểm tra nhanh đầu buổi** (5 câu, 5 phút) — tính vào A1.1. Lấy câu của chương buổi trước.
2. **Ôn tập giữa kỳ và cuối kỳ** — phát cho sinh viên bản không có đáp án.
3. **Ra đề thi** khi hình thức thi là trắc nghiệm khách quan.

Tệp CNTT114V1\_Ngan-hang-cau-hoi\_MOODLE.gift đi kèm nạp thẳng được vào Moodle (*Ngân hàng câu hỏi → Nhập → định dạng GIFT*) và Google Classroom qua công cụ chuyển đổi.

**Quy ước mã câu hỏi:** C<chương>.<số thứ tự> cho trắc nghiệm, TL.<số> cho tự luận.

Đáp án đúng được **đánh dấu đậm và gạch chân** trong tài liệu này. Khi phát cho sinh viên, dùng chức năng Tìm–Thay của Word để bỏ định dạng, hoặc dùng tệp GIFT để sinh đề tự động có xáo trộn phương án.

## Ma trận phân bố

**Theo chương:**

| Chương | Số câu trắc nghiệm |
| --- | --- |
| Chương 1. Môi trường, cú pháp và kiểu dữ liệu (Tuần 1–2) | 15 |
| Chương 2. Cấu trúc điều khiển và hàm (Tuần 3–4) | 15 |
| Chương 3. Cấu trúc dữ liệu, tệp tin và ngoại lệ (Tuần 5–6) | 15 |
| Chương 4. Thư viện NumPy (Tuần 7) | 10 |
| Chương 5. Thư viện Pandas (Tuần 8–9) | 15 |
| Chương 6. Trực quan hóa dữ liệu (Tuần 10) | 10 |
| Chương 7. Học máy với Scikit-learn (Tuần 11–13) | 15 |
| Chương 8. API, JSON, LLM và MCP (Tuần 13–14) | 15 |
| **Tổng** | **110** |

**Theo chuẩn đầu ra:**

| CLO | Trắc nghiệm | Tự luận |
| --- | --- | --- |
| CLO 1 | 45 | 5 |
| CLO 2 | 35 | 4 |
| CLO 3 | 15 | 3 |
| CLO 5 | 15 | 3 |

**CLO 4** (thực hiện dự án end-to-end) không có câu trắc nghiệm vì bản chất của nó là làm được một sản phẩm hoàn chỉnh, không kiểm tra được bằng câu hỏi ngắn. CLO 4 được đánh giá qua A2 và A3.

**Theo mức nhận thức Bloom:**

| Mức | Số câu | Tỉ lệ |
| --- | --- | --- |
| Nhớ | 23 | 21% |
| Hiểu | 35 | 32% |
| Áp dụng | 52 | 47% |

Phân bố hiện tại thiên về mức *Nhớ* và *Hiểu* — phù hợp với vai trò kiểm tra nhanh đầu buổi. Các mức *Phân tích* và *Đánh giá* được phủ chủ yếu qua phần tự luận, bài tập tuần và hai dự án A2, A3.

# PHẦN I — CÂU HỎI TRẮC NGHIỆM

## Chương 1. Môi trường, cú pháp và kiểu dữ liệu (Tuần 1–2)

**C1.01.** *(CLO 1 · Hiểu)* Vì sao mỗi dự án Python nên có một môi trường ảo riêng?

* A. Để Python tự động sửa lỗi cú pháp
* B. Để chương trình chạy nhanh hơn
* C. Để giảm dung lượng ổ cứng
* D. ***Để các phiên bản thư viện của dự án này không xung đột với dự án khác***

**Đáp án: D.** Không có môi trường ảo, việc nâng cấp thư viện cho dự án A có thể làm hỏng dự án B đang dùng phiên bản cũ.

**C1.02.** *(CLO 1 · Nhớ)* Lệnh nào tạo môi trường ảo tên .venv bằng công cụ chuẩn của Python?

* A. conda new .venv
* B. python create venv .venv
* C. pip install venv
* D. ***python -m venv .venv***

**Đáp án: D.** Module venv đi kèm Python từ bản 3.3.

**C1.03.** *(CLO 1 · Áp dụng)* Dấu hiệu nào cho biết môi trường ảo đã được kích hoạt?

* A. Python báo phiên bản mới
* B. ***Dòng lệnh có tiền tố (.venv)***
* C. Không có dấu hiệu nào
* D. Thư mục dự án có tệp README

**Đáp án: B.** Đây là cách kiểm tra nhanh nhất khi sinh viên báo ‘em cài rồi mà báo thiếu thư viện’.

**C1.04.** *(CLO 1 · Áp dụng)* Tệp .gitignore của một dự án Python nên chứa mục nào?

* A. README.md
* B. requirements.txt
* C. .py và .ipynb
* D. ***.venv/ và .env***

**Đáp án: D.** Không đưa môi trường ảo và tệp chứa khóa bí mật lên kho mã nguồn.

**C1.05.** *(CLO 1 · Nhớ)* type(10 / 3) trả về kết quả gì?

* A. ***<class ‘float’>***
* B. Báo lỗi
* C. <class ‘int’>
* D. <class ‘decimal’>

**Đáp án: A.** Trong Python 3, toán tử / luôn trả về số thực. Muốn chia lấy phần nguyên dùng //.

**C1.06.** *(CLO 1 · Áp dụng)* 10 // 3 và 10 % 3 lần lượt cho kết quả gì?

* A. ***3 và 1***
* B. 3 và 0.33
* C. 3.33 và 1
* D. 1 và 3

**Đáp án: A.** // là chia lấy nguyên, % là chia lấy dư.

**C1.07.** *(CLO 1 · Hiểu)* Giá trị mà input() trả về luôn thuộc kiểu nào?

* A. float
* B. int
* C. ***str***
* D. tùy nội dung người dùng nhập

**Đáp án: C.** Đây là nguyên nhân lỗi phổ biến nhất của người mới: input() + 1 báo lỗi vì cộng chuỗi với số.

**C1.08.** *(CLO 1 · Áp dụng)* Đoạn tuoi = input('Tuổi: '); print(tuoi + 1) gây lỗi gì?

* A. SyntaxError vì thiếu dấu ngoặc
* B. ***TypeError vì cộng chuỗi với số nguyên***
* C. ValueError vì tuổi không hợp lệ
* D. Không lỗi, in ra tuổi cộng 1

**Đáp án: B.** Phải ép kiểu: tuoi = int(input(...)).

**C1.09.** *(CLO 1 · Nhớ)* Cách định dạng chuỗi được khuyến nghị trong Python hiện đại là gì?

* A. Phép cộng chuỗi
* B. Hàm str.format() chuỗi dài
* C. ***f-string, ví dụ f”Điểm: {diem:.2f}“***
* D. Toán tử %

**Đáp án: C.** f-string ngắn gọn, nhanh và dễ đọc nhất; có từ Python 3.6.

**C1.10.** *(CLO 1 · Áp dụng)* f"{3.14159:.2f}" cho kết quả gì?

* A. ***3.14***
* B. 3.142
* C. 3.14159
* D. 3.1416

**Đáp án: A.** .2f làm tròn tới 2 chữ số thập phân.

**C1.11.** *(CLO 1 · Hiểu)* Vì sao Python bắt buộc thụt lề đúng thay vì dùng dấu ngoặc nhọn?

* A. Để trình biên dịch chạy nhanh hơn
* B. Để tiết kiệm ký tự
* C. ***Thụt lề chính là cú pháp xác định khối lệnh trong Python***
* D. Đó chỉ là quy ước, không bắt buộc

**Đáp án: C.** Sai thụt lề gây IndentationError chứ không phải chỉ xấu mã.

**C1.12.** *(CLO 1 · Nhớ)* Công cụ nào dùng để định dạng và kiểm tra mã Python tự động?

* A. ***ruff***
* B. numpy
* C. requests
* D. matplotlib

**Đáp án: A.** ruff format và ruff check thay thế được cả black, isort và flake8.

**C1.13.** *(CLO 1 · Áp dụng)* Tên biến nào KHÔNG nên dùng trong Python?

* A. tong\_diem
* B. ds\_sinh\_vien
* C. ***list***
* D. danh\_sach

**Đáp án: C.** list là tên hàm dựng sẵn; gán đè lên nó khiến không dùng được list() sau đó.

**C1.14.** *(CLO 1 · Hiểu)* Biểu thức 0.1 + 0.2 == 0.3 cho kết quả gì và vì sao?

* A. Báo lỗi vì không so sánh được số thực
* B. Tùy phiên bản Python
* C. True, đây là phép toán chính xác
* D. ***False, do cách máy tính biểu diễn số thực dấu phẩy động***

**Đáp án: D.** Nên so sánh số thực bằng sai số cho phép, ví dụ abs(a-b) < 1e-9.

**C1.15.** *(CLO 1 · Nhớ)* Lệnh Git nào đưa các thay đổi đã commit lên kho từ xa trên GitHub?

* A. git status
* B. git add
* C. git commit
* D. ***git push***

**Đáp án: D.** Trình tự thông thường: git add → git commit → git push.

## Chương 2. Cấu trúc điều khiển và hàm (Tuần 3–4)

**C2.01.** *(CLO 1 · Áp dụng)* for i in range(5) duyệt qua các giá trị nào?

* A. 1, 2, 3, 4
* B. 0, 1, 2, 3, 4, 5
* C. ***0, 1, 2, 3, 4***
* D. 1, 2, 3, 4, 5

**Đáp án: C.** range(n) bắt đầu từ 0 và dừng trước n.

**C2.02.** *(CLO 1 · Áp dụng)* range(2, 10, 3) sinh ra dãy nào?

* A. 2, 3, 4, …, 9
* B. ***2, 5, 8***
* C. 3, 6, 9
* D. 2, 5, 8, 11

**Đáp án: B.** Ba tham số lần lượt là điểm bắt đầu, điểm dừng (không lấy) và bước nhảy.

**C2.03.** *(CLO 1 · Hiểu)* Lệnh break trong vòng lặp có tác dụng gì?

* A. Bỏ qua lần lặp hiện tại và sang lần tiếp theo
* B. Quay lại đầu vòng lặp
* C. Dừng toàn bộ chương trình
* D. ***Thoát khỏi vòng lặp ngay lập tức***

**Đáp án: D.** Lệnh bỏ qua lần lặp hiện tại là continue.

**C2.04.** *(CLO 1 · Áp dụng)* Đoạn mã sau in ra gì?

x = 10
if x > 5:
 print('A')
elif x == 10:
 print('B')

* A. ***A***
* B. A rồi B
* C. Không in gì
* D. B

**Đáp án: A.** Khi một nhánh đã đúng, các nhánh elif sau không được xét nữa.

**C2.05.** *(CLO 1 · Hiểu)* Một hàm không có lệnh return sẽ trả về giá trị gì?

* A. Chuỗi rỗng
* B. Báo lỗi
* C. ***None***
* D. 0

**Đáp án: C.** Đây là lý do sinh viên hay thấy None khi in kết quả của hàm chỉ có print() bên trong.

**C2.06.** *(CLO 1 · Áp dụng)* Khác biệt cốt lõi giữa print() và return trong một hàm là gì?

* A. Hai lệnh hoàn toàn tương đương
* B. return chỉ dùng được với số
* C. print() nhanh hơn return
* D. ***return trả giá trị ra cho nơi gọi dùng tiếp, print() chỉ hiển thị ra màn hình***

**Đáp án: D.** Hàm dùng print() thay return không thể ghép nối vào bước xử lý tiếp theo — đây là hiểu nhầm cốt lõi của người mới.

**C2.07.** *(CLO 1 · Nhớ)* Docstring của một hàm được đặt ở đâu?

* A. Cuối hàm
* B. ***Ngay dòng đầu tiên trong thân hàm, đặt trong ba dấu nháy***
* C. Trong tệp riêng
* D. Phía trên dòng def

**Đáp án: B.** Docstring truy cập được bằng help(ten\_ham) và ten\_ham.\_\_doc\_\_.

**C2.08.** *(CLO 1 · Hiểu)* Gợi ý kiểu như def f(x: int) -> str: có tác dụng gì?

* A. Bắt buộc kiểu, sai kiểu sẽ báo lỗi khi chạy
* B. Chỉ dùng được trong lớp (class)
* C. Làm chương trình chạy nhanh hơn
* D. ***Là chú thích cho người đọc và IDE; Python không ép buộc kiểu khi chạy***

**Đáp án: D.** Muốn kiểm tra kiểu thật sự cần công cụ ngoài như mypy hoặc pyright.

**C2.09.** *(CLO 1 · Áp dụng)* [x\*\*2 for x in range(5) if x % 2 == 0] cho kết quả gì?

* A. ***[0, 4, 16]***
* B. [0, 1, 4, 9, 16]
* C. [0, 2, 4]
* D. [4, 16]

**Đáp án: A.** Lọc số chẵn 0, 2, 4 rồi bình phương.

**C2.10.** *(CLO 1 · Hiểu)* Khối if \_\_name\_\_ == "\_\_main\_\_": dùng để làm gì?

* A. Đánh dấu điểm bắt đầu bắt buộc của chương trình
* B. Khai báo hàm chính
* C. ***Chỉ chạy đoạn mã đó khi tệp được chạy trực tiếp, không chạy khi được import***
* D. Tăng tốc độ chạy

**Đáp án: C.** Nhờ đó một tệp vừa dùng làm module vừa chạy độc lập được.

**C2.11.** *(CLO 1 · Hiểu)* Câu lệnh assert tinh\_tong(2, 3) == 5 có tác dụng gì?

* A. Ghi kết quả ra tệp
* B. Sửa lỗi tự động
* C. ***Dừng chương trình và báo lỗi nếu điều kiện sai — dùng để tự kiểm chứng hàm***
* D. In ra kết quả của hàm

**Đáp án: C.** Đây là bước kiểm thử đơn giản nhất, nên viết ngay sau khi viết xong một hàm.

**C2.12.** *(CLO 1 · Áp dụng)* Vì sao def them(x, ds=[]) là cách viết nguy hiểm?

* A. Python không cho phép tham số mặc định là danh sách
* B. Hàm sẽ chạy chậm
* C. ***Danh sách mặc định được tạo một lần và dùng chung cho mọi lần gọi hàm***
* D. Không nguy hiểm gì

**Đáp án: C.** Cách an toàn: def them(x, ds=None) rồi gán ds = [] if ds is None else ds.

**C2.13.** *(CLO 1 · Hiểu)* Khi đọc thông báo lỗi (traceback) của Python, nên đọc theo thứ tự nào?

* A. ***Đọc dòng cuối trước để biết loại lỗi, rồi đọc ngược lên để tìm vị trí***
* B. Không cần đọc, cứ chạy lại
* C. Đọc từ trên xuống theo thứ tự
* D. Chỉ cần đọc dòng đầu

**Đáp án: A.** Dòng cuối cho biết loại lỗi và thông điệp; các dòng trên cho biết chuỗi lời gọi dẫn tới lỗi.

**C2.14.** *(CLO 1 · Nhớ)* Lỗi NameError thường xảy ra khi nào?

* A. Mở tệp không tồn tại
* B. ***Dùng một biến hoặc hàm chưa được định nghĩa***
* C. Sai thụt lề
* D. Chia cho 0

**Đáp án: B.** Thường do gõ sai tên biến hoặc quên gán giá trị trước khi dùng.

**C2.15.** *(CLO 1 · Áp dụng)* Đoạn mã sau in ra gì?

def f(a):
 a = a + 1
x = 5
f(x)
print(x)

* A. None
* B. Báo lỗi
* C. 6
* D. ***5***

**Đáp án: D.** Số nguyên là bất biến; gán lại a bên trong hàm không ảnh hưởng biến x bên ngoài.

## Chương 3. Cấu trúc dữ liệu, tệp tin và ngoại lệ (Tuần 5–6)

**C3.01.** *(CLO 1 · Nhớ)* Cấu trúc dữ liệu nào KHÔNG cho phép sửa đổi sau khi tạo?

* A. dict
* B. ***tuple***
* C. list
* D. set

**Đáp án: B.** Tuple bất biến, nhờ đó dùng được làm khóa của dict.

**C3.02.** *(CLO 1 · Áp dụng)* Cần lưu danh bạ 10.000 người và tra số điện thoại theo tên. Cấu trúc nào phù hợp nhất?

* A. chuỗi
* B. list
* C. ***dict***
* D. tuple

**Đáp án: C.** Dict tra cứu theo khóa gần như tức thì; list phải duyệt tuần tự.

**C3.03.** *(CLO 1 · Áp dụng)* Cách nào loại bỏ phần tử trùng lặp trong danh sách ngắn gọn nhất?

* A. sorted(ds)
* B. ds.unique()
* C. ds.remove\_duplicates()
* D. ***list(set(ds))***

**Đáp án: D.** Lưu ý set không giữ thứ tự ban đầu; nếu cần giữ thứ tự phải xử lý thêm.

**C3.04.** *(CLO 1 · Hiểu)* Sau đoạn a = [1,2,3] rồi b = a rồi b.append(4), giá trị của a là gì?

* A. ***[1, 2, 3, 4]***
* B. [1, 2, 3]
* C. [4]
* D. Báo lỗi

**Đáp án: A.** b = a chỉ tạo thêm một tên trỏ tới cùng danh sách. Muốn sao chép dùng a.copy() hoặc a[:].

**C3.05.** *(CLO 1 · Áp dụng)* d.get('x', 0) khác d['x'] ở điểm nào?

* A. get chỉ dùng cho khóa là số
* B. Hai cách hoàn toàn giống nhau
* C. ***get trả về giá trị mặc định 0 nếu khóa không tồn tại, còn d['x'] báo KeyError***
* D. d['x'] nhanh hơn nên luôn nên dùng

**Đáp án: C.** get giúp tránh phải bọc try/except KeyError cho trường hợp thông thường.

**C3.06.** *(CLO 1 · Áp dụng)* Kết quả của {1,2,3} & {2,3,4} là gì?

* A. {1, 2, 3, 4}
* B. {1, 4}
* C. ***{2, 3}***
* D. {1}

**Đáp án: C.** Toán tử & là phép giao của hai tập hợp.

**C3.07.** *(CLO 1 · Áp dụng)* 'Hello World'.split() trả về gì?

* A. (‘Hello’, ‘World’)
* B. [‘H’,‘e’,‘l’,‘l’,‘o’,…]
* C. ***[‘Hello’, ‘World’]***
* D. ‘Hello World’

**Đáp án: C.** Không truyền tham số thì split() tách theo khoảng trắng.

**C3.08.** *(CLO 1 · Nhớ)* Vì sao nên dùng câu lệnh with khi mở tệp?

* A. Bắt buộc theo cú pháp Python
* B. ***Tệp được đóng tự động kể cả khi xảy ra lỗi giữa chừng***
* C. Cho phép mở nhiều tệp cùng lúc
* D. Đọc tệp nhanh hơn

**Đáp án: B.** Không dùng with mà quên close() có thể làm mất dữ liệu chưa được ghi xuống đĩa.

**C3.09.** *(CLO 1 · Áp dụng)* Đọc tệp CSV tiếng Việt bị lỗi ký tự. Nguyên nhân thường gặp nhất là gì?

* A. ***Chưa chỉ định encoding=‘utf-8’ khi mở tệp***
* B. Đường dẫn sai
* C. Tệp quá lớn
* D. Thiếu thư viện pandas

**Đáp án: A.** Nếu utf-8 vẫn lỗi thì thử utf-8-sig (tệp có BOM do Excel tạo) hoặc latin-1.

**C3.10.** *(CLO 1 · Hiểu)* Vì sao except: trần (không nêu loại ngoại lệ) là cách viết xấu?

* A. ***Nó nuốt mọi lỗi kể cả lỗi lập trình, khiến không phát hiện được sai sót thật***
* B. Nó chỉ bắt được lỗi cú pháp
* C. Nó làm chương trình chạy chậm
* D. Python không cho phép cú pháp đó

**Đáp án: A.** Nên bắt đúng loại: except ValueError, except FileNotFoundError…

**C3.11.** *(CLO 1 · Áp dụng)* Khối finally trong try/except/finally chạy khi nào?

* A. Chỉ chạy khi không có lỗi
* B. Chỉ chạy khi có lỗi
* C. ***Luôn chạy, dù có lỗi hay không***
* D. Chỉ chạy khi có lệnh return

**Đáp án: C.** Thường dùng để dọn dẹp tài nguyên như đóng kết nối.

**C3.12.** *(CLO 1 · Hiểu)* Vì sao nên dùng pathlib.Path thay vì nối chuỗi để tạo đường dẫn tệp?

* A. Path đọc tệp nhanh hơn
* B. ***Path tự xử lý khác biệt dấu phân cách giữa Windows và Linux***
* C. Path nén tệp tự động
* D. Nối chuỗi không hoạt động trong Python 3

**Đáp án: B.** Path('data') / 'file.csv' chạy đúng trên mọi hệ điều hành.

**C3.13.** *(CLO 1 · Áp dụng)* Ngoại lệ nào phù hợp để bắt khi người dùng nhập chữ vào chỗ cần số?

* A. ***ValueError***
* B. FileNotFoundError
* C. TypeError
* D. KeyError

**Đáp án: A.** int('abc') ném ValueError.

**C3.14.** *(CLO 1 · Hiểu)* Lệnh raise ValueError('Thiếu cột mssv') dùng khi nào?

* A. Khi muốn dừng vòng lặp
* B. Khi muốn in cảnh báo
* C. Khi muốn bỏ qua lỗi
* D. ***Khi muốn chủ động báo lỗi vì dữ liệu đầu vào không hợp lệ***

**Đáp án: D.** Báo lỗi sớm và rõ ràng tốt hơn để chương trình chạy tiếp với dữ liệu sai.

**C3.15.** *(CLO 1 · Áp dụng)* len({'a':1, 'b':2, 'a':3}) cho kết quả gì?

* A. 1
* B. Báo lỗi
* C. 3
* D. ***2***

**Đáp án: D.** Khóa trùng bị ghi đè; dict chỉ còn khóa ‘a’ (giá trị 3) và ‘b’.

## Chương 4. Thư viện NumPy (Tuần 7)

**C4.01.** *(CLO 2 · Hiểu)* Lợi thế chính của mảng NumPy so với danh sách Python là gì?

* A. Không giới hạn kích thước
* B. Tự động sắp xếp phần tử
* C. ***Phép toán vector hóa chạy ở tầng C nên nhanh hơn nhiều lần***
* D. Lưu được nhiều kiểu dữ liệu khác nhau trong cùng mảng

**Đáp án: C.** Đổi lại, mảng NumPy yêu cầu mọi phần tử cùng kiểu.

**C4.02.** *(CLO 2 · Nhớ)* Thuộc tính shape của mảng NumPy cho biết gì?

* A. ***Kích thước theo từng chiều của mảng***
* B. Tên của mảng
* C. Số byte mảng chiếm
* D. Kiểu dữ liệu của phần tử

**Đáp án: A.** Ví dụ (3, 4) nghĩa là 3 hàng 4 cột.

**C4.03.** *(CLO 2 · Áp dụng)* Với ma trận 3×4, arr.mean(axis=0) trả về mảng có bao nhiêu phần tử?

* A. 3
* B. ***4***
* C. 1
* D. 12

**Đáp án: B.** axis=0 thu gọn chiều hàng, kết quả là trung bình theo từng cột.

**C4.04.** *(CLO 2 · Hiểu)* Mẹo nào giúp nhớ đúng ý nghĩa tham số axis?

* A. ***axis là chiều bị thu gọn sau phép tính***
* B. axis là chiều được giữ lại
* C. axis chỉ dùng cho mảng 1 chiều
* D. axis luôn bằng 0 với ma trận

**Đáp án: A.** Ma trận 3×4 với axis=0 cho kết quả 4 phần tử; chiều có kích thước 3 đã biến mất.

**C4.05.** *(CLO 2 · Áp dụng)* b = a[1:4] rồi b[0] = 99. Mảng a có bị thay đổi không?

* A. Báo lỗi
* B. Không, b là bản sao độc lập
* C. ***Có, vì cắt lát NumPy trả về khung nhìn chứ không phải bản sao***
* D. Chỉ thay đổi nếu a là mảng 2 chiều

**Đáp án: C.** Muốn bản sao độc lập phải dùng a[1:4].copy(). Đây là khác biệt quan trọng so với cắt lát danh sách Python.

**C4.06.** *(CLO 2 · Nhớ)* Hàm nào tạo mảng gồm 5 số cách đều nhau từ 0 đến 1?

* A. np.random.rand(5)
* B. ***np.linspace(0, 1, 5)***
* C. np.arange(0, 1, 5)
* D. np.zeros(5)

**Đáp án: B.** linspace chỉ định số phần tử; arange chỉ định bước nhảy.

**C4.07.** *(CLO 2 · Hiểu)* Broadcasting trong NumPy là gì?

* A. Cơ chế gửi dữ liệu qua mạng
* B. Thuật toán sắp xếp mảng
* C. Cách in mảng ra màn hình
* D. ***Cơ chế tự động mở rộng mảng nhỏ để thực hiện phép toán với mảng lớn hơn***

**Đáp án: D.** Ví dụ cộng một vector 1×4 vào ma trận 3×4 sẽ cộng vào từng hàng.

**C4.08.** *(CLO 2 · Áp dụng)* arr[arr > 5] trả về gì?

* A. Số lượng phần tử lớn hơn 5
* B. Báo lỗi cú pháp
* C. ***Mảng chứa các phần tử lớn hơn 5***
* D. Mảng boolean True/False

**Đáp án: C.** Đây là chỉ số boolean — cách lọc mảng không cần vòng lặp.

**C4.09.** *(CLO 2 · Hiểu)* reshape(2, 6) và chuyển vị .T khác nhau ở điểm gì?

* A. ***reshape sắp xếp lại phần tử theo hình dạng mới; .T hoán đổi vai trò hàng và cột***
* B. reshape chỉ dùng cho mảng 1 chiều
* C. Hai thao tác cho kết quả giống hệt nhau
* D. .T làm thay đổi giá trị các phần tử

**Đáp án: A.** Với ma trận 3×4, .T cho 4×3 với phần tử ở vị trí khác hẳn so với reshape(4,3).

**C4.10.** *(CLO 2 · Áp dụng)* Chuẩn hóa Z-score một mảng được tính bằng công thức nào?

* A. arr / arr.max()
* B. (arr - arr.min()) / (arr.max() - arr.min())
* C. arr \* arr.std()
* D. ***(arr - arr.mean()) / arr.std()***

**Đáp án: D.** Phương án thứ ba là chuẩn hóa Min-Max, cũng phổ biến nhưng khác mục đích.

## Chương 5. Thư viện Pandas (Tuần 8–9)

**C5.01.** *(CLO 2 · Nhớ)* Khác biệt giữa Series và DataFrame trong Pandas là gì?

* A. Series nhanh hơn DataFrame
* B. Series lưu chữ, DataFrame lưu số
* C. ***Series là một cột có nhãn; DataFrame là bảng gồm nhiều Series***
* D. Không có khác biệt

**Đáp án: C.** Mỗi cột của DataFrame chính là một Series.

**C5.02.** *(CLO 2 · Hiểu)* Khác biệt cốt lõi giữa loc và iloc là gì?

* A. ***loc truy cập theo nhãn, iloc truy cập theo vị trí số***
* B. loc chỉ dùng cho hàng, iloc chỉ dùng cho cột
* C. loc nhanh hơn iloc
* D. Hai cách hoàn toàn tương đương

**Đáp án: A.** Đây là chỗ nhầm nhiều nhất khi học Pandas.

**C5.03.** *(CLO 2 · Áp dụng)* Vì sao df[df.tuoi > 30 & df.diem < 5] báo lỗi?

* A. Vì thiếu dấu ngoặc vuông
* B. ***Toán tử & có độ ưu tiên cao hơn phép so sánh, cần thêm ngoặc đơn quanh mỗi điều kiện***
* C. Vì phải dùng and thay vì &
* D. Vì Pandas không hỗ trợ nhiều điều kiện

**Đáp án: B.** Cách đúng: df[(df.tuoi > 30) & (df.diem < 5)].

**C5.04.** *(CLO 2 · Áp dụng)* Khi lọc DataFrame theo nhiều điều kiện, dùng toán tử nào?

* A. AND và OR
* B. && và ||
* C. ***& và |***
* D. and và or

**Đáp án: C.** and/or của Python không hoạt động trên Series vì chúng trả về một giá trị boolean duy nhất.

**C5.05.** *(CLO 2 · Nhớ)* Lệnh nào cho biết số giá trị thiếu ở từng cột?

* A. df.describe()
* B. df.info()
* C. df.shape
* D. ***df.isna().sum()***

**Đáp án: D.** df.info() cũng cho biết số giá trị không thiếu nhưng isna().sum() trực tiếp hơn.

**C5.06.** *(CLO 2 · Áp dụng)* Cột Age có 20% giá trị thiếu. Cách xử lý nào **rủi ro nhất** cho phân tích sau đó?

* A. ***Xóa toàn bộ dòng có giá trị thiếu mà không kiểm tra mất bao nhiêu dữ liệu***
* B. Tạo thêm cột đánh dấu giá trị thiếu rồi điền trung vị
* C. Điền bằng trung vị
* D. Điền bằng trung vị theo nhóm

**Đáp án: A.** Xóa 20% dữ liệu có thể làm mất cả một phân khúc nếu việc thiếu không ngẫu nhiên.

**C5.07.** *(CLO 2 · Hiểu)* Mô hình hoạt động của groupby gồm ba bước nào?

* A. Nhóm – xóa – tạo mới
* B. ***Chia nhóm – áp dụng hàm – gộp kết quả***
* C. Đọc – ghi – đóng
* D. Sắp xếp – lọc – in

**Đáp án: B.** Tiếng Anh gọi là split-apply-combine.

**C5.08.** *(CLO 2 · Áp dụng)* df.groupby('gioi\_tinh')['diem'].mean() cho kết quả gì?

* A. ***Điểm trung bình theo từng giới tính***
* B. Tổng điểm của toàn bộ dữ liệu
* C. Số dòng của mỗi giới tính
* D. Danh sách các giới tính

**Đáp án: A.** Muốn đếm số dòng dùng .count() hoặc .size().

**C5.09.** *(CLO 2 · Áp dụng)* merge với how='left' giữ lại điều gì?

* A. Toàn bộ dòng của cả hai bảng
* B. ***Toàn bộ dòng của bảng bên trái, kể cả khi không khớp bên phải***
* C. Chỉ các dòng của bảng bên phải
* D. Chỉ các dòng khớp ở cả hai bảng

**Đáp án: B.** Kiểu giữ dòng khớp ở cả hai bảng là inner.

**C5.10.** *(CLO 2 · Hiểu)* concat khác merge ở điểm nào?

* A. merge chỉ dùng cho Series
* B. ***concat nối bảng theo hàng hoặc cột; merge ghép theo khóa chung***
* C. concat nhanh hơn
* D. Hai hàm hoàn toàn tương đương

**Đáp án: B.** concat giống chồng bảng lên nhau; merge giống JOIN trong SQL.

**C5.11.** *(CLO 2 · Áp dụng)* Tham số index=False trong df.to\_csv() có tác dụng gì?

* A. ***Không ghi cột chỉ mục vào tệp kết quả***
* B. Bỏ qua dòng đầu tiên
* C. Không ghi tên cột
* D. Nén tệp kết quả

**Đáp án: A.** Không có nó, tệp CSV sẽ có thêm một cột số thứ tự không mong muốn.

**C5.12.** *(CLO 2 · Hiểu)* Vì sao nên hạn chế dùng df.apply() với hàm lambda trên dữ liệu lớn?

* A. apply làm mất dữ liệu
* B. apply chỉ dùng được với 1 cột
* C. apply không hoạt động với dữ liệu số
* D. ***apply chạy vòng lặp Python nên chậm hơn nhiều so với thao tác vector hóa***

**Đáp án: D.** Nhiều phép tính có sẵn dạng vector hóa nhanh hơn hàng chục lần.

**C5.13.** *(CLO 2 · Nhớ)* Hàm nào tạo bảng tổng hợp hai chiều trong Pandas?

* A. groupby
* B. merge
* C. ***pivot\_table***
* D. describe

**Đáp án: C.** Tương tự PivotTable trong Excel.

**C5.14.** *(CLO 2 · Áp dụng)* Sau khi đọc dữ liệu bằng read\_csv, bước đầu tiên nên làm là gì?

* A. Vẽ biểu đồ ngay
* B. Ghi ra tệp mới
* C. ***Khảo sát bằng shape, head, info, describe và isna().sum()***
* D. Huấn luyện mô hình ngay

**Đáp án: C.** Không khảo sát trước thì mọi phân tích sau đó đều dựa trên giả định chưa kiểm chứng.

**C5.15.** *(CLO 2 · Áp dụng)* df['col'].value\_counts() cho kết quả gì?

* A. Số giá trị thiếu
* B. Tổng các giá trị trong cột
* C. Giá trị trung bình của cột
* D. ***Số lần xuất hiện của mỗi giá trị trong cột***

**Đáp án: D.** Rất hữu ích để kiểm tra phân bố của biến hạng mục và phát hiện giá trị lạ.

## Chương 6. Trực quan hóa dữ liệu (Tuần 10)

**C6.01.** *(CLO 2 · Áp dụng)* Muốn thể hiện phân phối của một biến số liên tục, nên dùng biểu đồ nào?

* A. Biểu đồ tròn
* B. ***Histogram***
* C. Biểu đồ đường
* D. Biểu đồ radar

**Đáp án: B.** Biểu đồ hộp cũng phù hợp và cho thấy thêm ngoại lai.

**C6.02.** *(CLO 2 · Áp dụng)* Muốn thể hiện quan hệ giữa hai biến số liên tục, nên dùng biểu đồ nào?

* A. Biểu đồ cột
* B. Histogram
* C. Biểu đồ tròn
* D. ***Biểu đồ phân tán***

**Đáp án: D.** Biểu đồ phân tán cho thấy dạng quan hệ, mức phân tán và các điểm bất thường.

**C6.03.** *(CLO 2 · Hiểu)* Vì sao không nên cắt cụt trục y của biểu đồ cột?

* A. Vì matplotlib không hỗ trợ
* B. ***Mắt người so sánh chiều dài cột, cắt trục làm phóng đại sai lệch khác biệt***
* C. Vì biểu đồ sẽ khó vẽ hơn
* D. Vì làm mất dữ liệu

**Đáp án: B.** Với biểu đồ đường thì cắt trục có thể chấp nhận được vì mắt so sánh độ dốc.

**C6.04.** *(CLO 2 · Hiểu)* Trong Matplotlib, Figure và Axes khác nhau thế nào?

* A. Hai khái niệm giống nhau
* B. ***Figure là toàn bộ khung hình; Axes là một vùng vẽ (một biểu đồ con) bên trong***
* C. Axes chứa Figure
* D. Figure là trục tọa độ, Axes là tiêu đề

**Đáp án: B.** Một Figure có thể chứa nhiều Axes thông qua subplot.

**C6.05.** *(CLO 2 · Nhớ)* Hàm nào của Seaborn vẽ ma trận tương quan dạng bản đồ nhiệt?

* A. boxplot
* B. countplot
* C. pairplot
* D. ***heatmap***

**Đáp án: D.** Thường dùng kèm df.corr().

**C6.06.** *(CLO 2 · Áp dụng)* Tiêu đề biểu đồ nào tốt hơn theo nguyên tắc kể chuyện bằng dữ liệu?

* A. ***‘Tỉ lệ sống sót hạng 1 cao gấp 2,5 lần hạng 3’***
* B. ‘Dữ liệu Titanic’
* C. ‘Tỉ lệ sống sót theo hạng vé’
* D. ‘Biểu đồ 2’

**Đáp án: A.** Đặt kết luận vào tiêu đề thay vì để người đọc tự suy diễn.

**C6.07.** *(CLO 2 · Hiểu)* Vì sao nên tránh mã hóa thông tin chỉ bằng cặp màu đỏ – xanh lá?

* A. Vì làm biểu đồ chậm hiển thị
* B. Vì matplotlib không hỗ trợ
* C. Vì hai màu này khó in
* D. ***Khoảng 8% nam giới bị rối loạn nhận biết màu và không phân biệt được cặp màu này***

**Đáp án: D.** Nên bổ sung kênh mã hóa thứ hai: hình dạng, mẫu tô hoặc nhãn trực tiếp.

**C6.08.** *(CLO 2 · Nhớ)* Tham số nào của savefig quyết định độ phân giải hình ảnh?

* A. ***dpi***
* B. quality
* C. resolution
* D. size

**Đáp án: A.** Với báo cáo in nên đặt dpi=150 trở lên.

**C6.09.** *(CLO 2 · Áp dụng)* Biểu đồ tròn nên tránh dùng khi nào?

* A. ***Khi có nhiều hơn 4–5 hạng mục***
* B. Khi cần thể hiện tỉ lệ
* C. Khi tổng các phần bằng 100%
* D. Khi chỉ có 2 hạng mục

**Đáp án: A.** Mắt người so sánh góc rất kém; với nhiều lát nên dùng cột ngang xếp hạng.

**C6.10.** *(CLO 2 · Hiểu)* Nguyên tắc ‘tỉ lệ data-ink’ của Tufte khuyến nghị điều gì?

* A. Đưa nhiều biến vào một biểu đồ
* B. ***Bỏ mọi yếu tố đồ họa không mang thông tin***
* C. Dùng càng nhiều màu càng tốt
* D. Luôn thêm hiệu ứng 3D

**Đáp án: B.** Lưới đậm, nền màu, viền và hiệu ứng 3D đều làm giảm tỉ lệ này.

## Chương 7. Học máy với Scikit-learn (Tuần 11–13)

**C7.01.** *(CLO 3 · Hiểu)* Ba phương thức tạo nên API nhất quán của scikit-learn là gì?

* A. ***fit, predict, transform***
* B. open, read, close
* C. load, run, save
* D. train, test, evaluate

**Đáp án: A.** Nhờ API thống nhất, học một mô hình là dùng được hàng trăm mô hình khác.

**C7.02.** *(CLO 3 · Hiểu)* Vì sao phải chia dữ liệu thành tập huấn luyện và tập kiểm thử?

* A. Để giảm thời gian huấn luyện
* B. ***Để đánh giá mô hình trên dữ liệu nó chưa từng thấy***
* C. Vì scikit-learn bắt buộc
* D. Để tiết kiệm bộ nhớ

**Đáp án: B.** Đánh giá trên chính dữ liệu huấn luyện cho kết quả lạc quan giả tạo.

**C7.03.** *(CLO 3 · Áp dụng)* Thứ tự đúng khi chuẩn hóa dữ liệu là gì?

* A. Không cần chuẩn hóa
* B. Chia rồi fit scaler riêng cho từng tập
* C. Chuẩn hóa toàn bộ dữ liệu rồi mới chia
* D. ***Chia train/test trước, fit scaler trên train, transform lên test***

**Đáp án: D.** Chuẩn hóa trên toàn bộ dữ liệu gây rò rỉ dữ liệu: thông tin của tập kiểm thử lọt vào quá trình huấn luyện.

**C7.04.** *(CLO 3 · Hiểu)* Hiện tượng quá khớp (overfitting) biểu hiện thế nào?

* A. Mô hình kém trên cả hai tập
* B. Dữ liệu bị thiếu quá nhiều
* C. Mô hình chạy chậm
* D. ***Mô hình đạt kết quả rất tốt trên tập train nhưng kém hẳn trên tập test***

**Đáp án: D.** Kém trên cả hai tập là dưới khớp (underfitting).

**C7.05.** *(CLO 3 · Nhớ)* Chỉ số nào có cùng đơn vị đo với biến mục tiêu, dễ giải thích cho người không chuyên?

* A. MSE
* B. ***MAE***
* C. R²
* D. Accuracy

**Đáp án: B.** MSE có đơn vị bình phương nên khó diễn giải trực tiếp.

**C7.06.** *(CLO 3 · Hiểu)* R² = 0,78 nghĩa là gì?

* A. Mô hình dự đoán đúng 78% số trường hợp
* B. ***Mô hình giải thích được 78% biến thiên của biến mục tiêu***
* C. 78% dữ liệu được dùng huấn luyện
* D. Sai số trung bình là 22%

**Đáp án: B.** R² đo tỉ lệ phương sai được giải thích, không phải tỉ lệ dự đoán đúng.

**C7.07.** *(CLO 3 · Áp dụng)* Trong ma trận nhầm lẫn, Recall được tính bằng công thức nào?

* A. (TP + TN) / tổng
* B. ***TP / (TP + FN)***
* C. TN / (TN + FP)
* D. TP / (TP + FP)

**Đáp án: B.** Recall nhìn theo hàng thực tế dương: trong số ca thực sự dương, mô hình bắt được bao nhiêu.

**C7.08.** *(CLO 3 · Áp dụng)* Bệnh hiếm có tỉ lệ 1%. Mô hình luôn dự đoán ‘không bệnh’ đạt Accuracy 99%. Vấn đề ở đâu?

* A. Precision quá cao
* B. Mô hình bị dưới khớp
* C. Không có vấn đề gì
* D. ***Recall trên lớp bệnh bằng 0, mô hình hoàn toàn vô dụng***

**Đáp án: D.** Đây là bẫy Accuracy trên dữ liệu mất cân bằng — lỗi phổ biến nhất của người mới học máy.

**C7.09.** *(CLO 3 · Áp dụng)* Với bài toán sàng lọc ung thư giai đoạn sớm, nên ưu tiên chỉ số nào?

* A. ***Recall — chấp nhận báo động giả để không bỏ sót ca bệnh***
* B. Không cần chỉ số nào
* C. Accuracy — cân bằng cả hai
* D. Precision — tránh làm bệnh nhân lo lắng

**Đáp án: A.** Bỏ sót ca bệnh nguy hiểm hơn nhiều so với báo động giả vốn có thể loại bằng xét nghiệm bổ sung.

**C7.10.** *(CLO 3 · Nhớ)* Thuật toán nào thuộc nhóm học không giám sát?

* A. LinearRegression
* B. LogisticRegression
* C. DecisionTreeClassifier
* D. ***KMeans***

**Đáp án: D.** KMeans phân cụm mà không cần nhãn cho trước.

**C7.11.** *(CLO 3 · Áp dụng)* Vì sao bắt buộc chuẩn hóa dữ liệu trước khi chạy K-Means?

* A. ***Thuật toán dùng khoảng cách Euclid nên cột có đơn vị lớn sẽ áp đảo các cột khác***
* B. Để tăng tốc độ hội tụ
* C. Vì thuật toán không chạy được với số âm
* D. Vì scikit-learn yêu cầu

**Đáp án: A.** Cột thu nhập tính bằng triệu sẽ lấn át hoàn toàn cột điểm chi tiêu tính theo thang 100.

**C7.12.** *(CLO 3 · Hiểu)* Phương pháp Elbow dùng để làm gì?

* A. Đo độ chính xác của mô hình phân loại
* B. Chuẩn hóa dữ liệu
* C. ***Gợi ý số cụm k hợp lý cho K-Means***
* D. Loại bỏ ngoại lai

**Đáp án: C.** Vẽ inertia theo k và tìm điểm gãy. Đây chỉ là gợi ý, quyết định cuối cùng cần có ý nghĩa nghiệp vụ.

**C7.13.** *(CLO 3 · Áp dụng)* Sau khi phân cụm xong, bước quan trọng tiếp theo là gì?

* A. Tăng số cụm lên
* B. ***Đặt tên và mô tả từng cụm theo ý nghĩa nghiệp vụ***
* C. Xuất kết quả ra CSV
* D. Chạy lại với thuật toán khác

**Đáp án: B.** Cụm không diễn giải được thì không dùng được, dù chỉ số thống kê đẹp đến đâu.

**C7.14.** *(CLO 3 · Áp dụng)* Biến hạng mục như Sex với giá trị ‘male’/‘female’ cần xử lý thế nào trước khi đưa vào mô hình?

* A. Giữ nguyên, scikit-learn tự hiểu
* B. Chuyển thành chữ hoa
* C. ***Mã hóa thành số, ví dụ bằng get\_dummies hoặc OneHotEncoder***
* D. Xóa cột đó đi

**Đáp án: C.** Hầu hết mô hình scikit-learn chỉ nhận đầu vào là số.

**C7.15.** *(CLO 3 · Hiểu)* Tham số random\_state trong train\_test\_split dùng để làm gì?

* A. ***Cố định cách chia ngẫu nhiên để kết quả tái lập được ở các lần chạy sau***
* B. Tăng độ chính xác của mô hình
* C. Chọn thuật toán chia dữ liệu
* D. Đặt tỉ lệ chia train/test

**Đáp án: A.** Không đặt random\_state thì mỗi lần chạy cho kết quả khác nhau, không so sánh được.

## Chương 8. API, JSON, LLM và MCP (Tuần 13–14)

**C8.01.** *(CLO 5 · Nhớ)* Mã trạng thái HTTP 200 có nghĩa là gì?

* A. Chưa xác thực
* B. ***Yêu cầu thành công***
* C. Lỗi máy chủ
* D. Không tìm thấy tài nguyên

**Đáp án: B.** 404 là không tìm thấy, 401 là chưa xác thực, 500 là lỗi máy chủ.

**C8.02.** *(CLO 5 · Nhớ)* Mã trạng thái 429 báo hiệu điều gì?

* A. Không tìm thấy tài nguyên
* B. Sai khóa API
* C. Máy chủ đang bảo trì
* D. ***Gửi quá nhiều yêu cầu, vượt giới hạn tốc độ***

**Đáp án: D.** Cách xử lý đúng: chờ rồi thử lại với độ trễ tăng dần.

**C8.03.** *(CLO 5 · Áp dụng)* Phương thức nào của thư viện requests dùng để lấy dữ liệu từ API?

* A. ***requests.get()***
* B. requests.fetch()
* C. requests.read()
* D. requests.open()

**Đáp án: A.** requests.post() dùng khi gửi dữ liệu lên.

**C8.04.** *(CLO 5 · Áp dụng)* Dữ liệu JSON {"ten": "An", "diem": [8, 9]} khi đọc vào Python trở thành cấu trúc nào?

* A. chuỗi văn bản
* B. ***dict chứa một str và một list***
* C. list chứa hai dict
* D. tuple

**Đáp án: B.** Đối tượng JSON ánh xạ sang dict, mảng JSON ánh xạ sang list.

**C8.05.** *(CLO 5 · Hiểu)* Phương thức response.raise\_for\_status() có tác dụng gì?

* A. In mã trạng thái ra màn hình
* B. Chuyển phản hồi sang JSON
* C. Thử lại yêu cầu
* D. ***Ném ngoại lệ nếu mã trạng thái báo lỗi, giúp phát hiện sự cố sớm***

**Đáp án: D.** Không có nó, chương trình có thể xử lý tiếp trên một phản hồi lỗi mà không biết.

**C8.06.** *(CLO 5 · Áp dụng)* Khóa API nên được lưu ở đâu trong dự án?

* A. Ghi thẳng trong mã nguồn
* B. Trong phần chú thích của mã
* C. ***Trong tệp .env đã thêm vào .gitignore, đọc bằng biến môi trường***
* D. Trong tệp README

**Đáp án: C.** Khóa ghi trong mã và đẩy lên GitHub bị các công cụ quét tự động phát hiện trong vài phút.

**C8.07.** *(CLO 5 · Nhớ)* Thư viện nào giúp đọc biến từ tệp .env?

* A. requests
* B. pathlib
* C. json
* D. ***python-dotenv***

**Đáp án: D.** Sau khi load\_dotenv(), dùng os.getenv('API\_KEY') để lấy giá trị.

**C8.08.** *(CLO 5 · Áp dụng)* Tham số timeout khi gọi API dùng để làm gì?

* A. ***Giới hạn thời gian chờ phản hồi, tránh chương trình treo vô hạn***
* B. Giới hạn số lần gọi API
* C. Nén dữ liệu truyền
* D. Đặt thời gian sống của khóa API

**Đáp án: A.** Không có timeout, một máy chủ không phản hồi có thể làm chương trình đứng mãi.

**C8.09.** *(CLO 5 · Hiểu)* Rủi ro lớn nhất khi hỏi mô hình ngôn ngữ lớn về số liệu trong dữ liệu của bạn là gì?

* A. Mô hình trả lời quá chậm
* B. Mô hình không hiểu tiếng Việt
* C. Mô hình làm hỏng tệp dữ liệu
* D. ***Mô hình có thể bịa ra con số nghe rất hợp lý mà không có căn cứ***

**Đáp án: D.** Mọi con số do mô hình đưa ra phải được kiểm chứng lại bằng một phép tính độc lập.

**C8.10.** *(CLO 5 · Áp dụng)* Vì sao không nên đặt lệnh gọi mô hình ngôn ngữ lớn ở khâu tính toán số liệu của một chương trình báo cáo tự động?

* A. Vì kết quả luôn sai
* B. Vì Python không hỗ trợ
* C. Vì gọi API tốn băng thông
* D. ***Kết quả không tái lập được: cùng đầu vào có thể cho đầu ra khác nhau***

**Đáp án: D.** Báo cáo tài chính hay vận hành cần kết quả xác định và kiểm chứng được.

**C8.11.** *(CLO 5 · Áp dụng)* Gửi tệp chứa họ tên và số điện thoại khách hàng lên một dịch vụ LLM đặt ở nước ngoài. Đánh giá nào đúng?

* A. Không có vấn đề gì vì dịch vụ cam kết bảo mật
* B. ***Đây là hành vi chuyển dữ liệu cá nhân, chịu điều chỉnh của Luật 91/2025/QH15***
* C. Chỉ cần đổi tên thành A, B, C là an toàn tuyệt đối
* D. Hoàn toàn bình thường nếu chỉ dùng để học tập

**Đáp án: B.** Mục đích học tập không miễn trừ nghĩa vụ pháp lý. Nên dùng dữ liệu tổng hợp hoặc đã ẩn danh đúng cách.

**C8.12.** *(CLO 5 · Hiểu)* Model Context Protocol (MCP) giải quyết vấn đề gì?

* A. Tăng tốc độ suy luận của mô hình
* B. Nén kích thước mô hình ngôn ngữ
* C. ***Chuẩn hóa cách kết nối ứng dụng AI với công cụ và nguồn dữ liệu, giảm bài toán M×N thành M+N***
* D. Thay thế hoàn toàn REST API

**Đáp án: C.** Trước MCP, mỗi ứng dụng AI phải viết tích hợp riêng cho từng công cụ.

**C8.13.** *(CLO 5 · Nhớ)* Kiến trúc MCP gồm ba vai trò nào?

* A. Frontend – Backend – Database
* B. Model – View – Controller
* C. Producer – Broker – Consumer
* D. ***Host – Client – Server***

**Đáp án: D.** Host là ứng dụng AI, client là cầu nối, server cung cấp công cụ và dữ liệu.

**C8.14.** *(CLO 5 · Nhớ)* Ba nhóm thành phần mà một MCP server có thể cung cấp là gì?

* A. Inputs, Outputs và Logs
* B. Models, Views và Controllers
* C. Keys, Values và Indexes
* D. ***Tools, Resources và Prompts***

**Đáp án: D.** Tools là hành động thực thi được, Resources là dữ liệu đọc được, Prompts là mẫu câu lệnh.

**C8.15.** *(CLO 5 · Áp dụng)* Cách xử lý đúng khi API trả về mã 429 là gì?

* A. Gọi lại ngay lập tức nhiều lần
* B. ***Chờ một khoảng rồi thử lại với độ trễ tăng dần, giới hạn số lần thử***
* C. Bỏ qua và tiếp tục chương trình
* D. Đổi khóa API khác

**Đáp án: B.** Gọi lại ngay lập tức làm tình hình tệ hơn và có thể bị khóa truy cập.

# PHẦN II — CÂU HỎI TỰ LUẬN

Dùng cho kiểm tra viết, phần vấn đáp của A3, hoặc bài tập nâng cao. Thời gian gợi ý: 15–20 phút mỗi câu.

## Chương 1. Môi trường, cú pháp và kiểu dữ liệu (Tuần 1–2)

**TL.01.** *(CLO 1 · Hiểu)*

Giải thích môi trường ảo trong Python là gì, vì sao mỗi dự án nên có một môi trường ảo riêng, và nêu các lệnh để tạo, kích hoạt, cài gói trong môi trường ảo.

**Gợi ý đáp án và tiêu chí chấm:** Cần nêu: môi trường ảo là một bản Python độc lập kèm thư mục thư viện riêng cho từng dự án. Lý do: dự án A cần pandas 1.5, dự án B cần pandas 2.2 — cài chung sẽ xung đột; ngoài ra tránh làm hỏng Python hệ thống. Lệnh: python -m venv .venv; kích hoạt .venv\Scripts\activate (Windows) hoặc source .venv/bin/activate (Linux/macOS); cài gói pip install ...; ghi lại pip freeze > requirements.txt. Bài tốt nêu thêm việc đưa .venv/ vào .gitignore.

## Chương 2. Cấu trúc điều khiển và hàm (Tuần 3–4)

**TL.02.** *(CLO 1 · Áp dụng)*

Cho đoạn mã sau, chỉ ra ba lỗi và viết lại bản đúng:

def tinh\_trung\_binh(ds):
 tong = 0
 for i in range(len(ds)):
 tong = tong + ds[i]
 print(tong / len(ds))

kq = tinh\_trung\_binh([1,2,3])
print(kq \* 2)

**Gợi ý đáp án và tiêu chí chấm:** Ba lỗi: (1) hàm dùng print thay return nên kq bằng None, dòng kq \* 2 báo TypeError — đây là lỗi cốt lõi; (2) không xử lý danh sách rỗng, gây ZeroDivisionError; (3) duyệt theo chỉ số không cần thiết, nên duyệt trực tiếp hoặc dùng sum(ds). Bản đúng: kiểm tra if not ds: raise ValueError(...), return sum(ds) / len(ds). Bài tốt bổ sung docstring và gợi ý kiểu.

**TL.03.** *(CLO 1 · Áp dụng)*

Giải thích khác biệt giữa print() và return trong một hàm. Cho một ví dụ cụ thể mà dùng print() thay return khiến chương trình không hoạt động được.

**Gợi ý đáp án và tiêu chí chấm:** return gửi giá trị về nơi gọi để dùng tiếp; print() chỉ hiển thị ra màn hình và hàm vẫn trả None. Ví dụ: hàm tinh\_bmi dùng print thì không thể viết if tinh\_bmi(60,1.7) > 25: vì đang so sánh None với số. Bài tốt nêu thêm: có thể vừa return vừa print khi cần, nhưng return là bắt buộc nếu kết quả còn dùng tiếp.

## Chương 3. Cấu trúc dữ liệu, tệp tin và ngoại lệ (Tuần 5–6)

**TL.04.** *(CLO 1 · Phân tích)*

So sánh list, tuple, set và dict theo bốn tiêu chí: có giữ thứ tự không, có sửa được không, có cho phép phần tử trùng không, và bài toán đặc trưng. Sau đó chọn cấu trúc phù hợp cho ba tình huống: lưu tọa độ (x, y) của một điểm; lưu danh bạ tra theo tên; lưu tập mã sinh viên đã điểm danh.

**Gợi ý đáp án và tiêu chí chấm:** Bảng so sánh: list (có thứ tự, sửa được, cho trùng); tuple (có thứ tự, bất biến, cho trùng); set (không thứ tự, sửa được, không trùng); dict (giữ thứ tự chèn từ Python 3.7, sửa được, khóa không trùng). Ba tình huống: tọa độ → tuple (bất biến, đúng ngữ nghĩa, dùng được làm khóa); danh bạ → dict (tra theo khóa nhanh); mã sinh viên đã điểm danh → set (tự khử trùng, kiểm tra tồn tại nhanh). Bài tốt giải thích thêm về chi phí tìm kiếm giữa list và set/dict.

**TL.05.** *(CLO 1 · Áp dụng)*

Viết một hàm đọc tệp CSV chứa danh sách sinh viên (cột mssv, ho\_ten, diem) và trả về danh sách sinh viên đạt (điểm ≥ 5). Hàm phải xử lý đủ ba tình huống lỗi. Nêu rõ ba tình huống đó và cách xử lý từng tình huống.

**Gợi ý đáp án và tiêu chí chấm:** Ba tình huống lỗi cần có: (1) tệp không tồn tại → bắt FileNotFoundError, báo thông điệp rõ ràng; (2) tệp thiếu cột bắt buộc → chủ động raise ValueError nêu tên cột thiếu; (3) một dòng có điểm không phải số → bắt ValueError cho riêng dòng đó, bỏ qua và ghi cảnh báo thay vì làm sập cả chương trình. Bài tốt dùng with open(..., encoding='utf-8') và pathlib.Path, không dùng except: trần.

## Chương 4. Thư viện NumPy (Tuần 7)

**TL.06.** *(CLO 2 · Phân tích)*

Giải thích vì sao NumPy nhanh hơn danh sách Python khi tính toán trên dữ liệu số lớn. Mô tả một thí nghiệm cụ thể để chứng minh và cho biết em kỳ vọng kết quả ra sao.

**Gợi ý đáp án và tiêu chí chấm:** Lý do: mảng NumPy lưu các phần tử cùng kiểu trong một khối bộ nhớ liên tục, phép toán được thực hiện ở tầng C trên toàn mảng (vector hóa) thay vì lặp từng phần tử qua trình thông dịch Python; ngoài ra tận dụng được lệnh SIMD của CPU. Thí nghiệm: cộng hai dãy 10 triệu phần tử, đo bằng time.perf\_counter(), chạy bản list và bản NumPy, so sánh. Kỳ vọng NumPy nhanh hơn khoảng vài chục lần. Bài tốt nêu điều kiện đo công bằng: chạy nhiều lần lấy trung vị, loại lần chạy đầu.

## Chương 5. Thư viện Pandas (Tuần 8–9)

**TL.07.** *(CLO 2 · Đánh giá)*

Cột Age trong bộ dữ liệu có 20% giá trị thiếu. Trình bày ba chiến lược xử lý, phân tích ưu nhược điểm của từng chiến lược, và nêu cách em quyết định chọn chiến lược nào.

**Gợi ý đáp án và tiêu chí chấm:** Ba chiến lược: (1) xóa dòng — đơn giản nhưng mất 20% dữ liệu và có thể mất cả một phân khúc nếu việc thiếu không ngẫu nhiên; (2) điền trung bình/trung vị toàn cục — giữ số dòng nhưng làm hẹp phân phối và giảm phương sai giả tạo; (3) điền theo nhóm (ví dụ trung vị theo hạng vé và giới tính) — hợp lý hơn nhưng phức tạp hơn và vẫn là ước lượng. Cách quyết định: kiểm tra việc thiếu có ngẫu nhiên không (so sánh đặc điểm nhóm thiếu và nhóm đủ); vẽ phân phối trước/sau của từng cách; chọn cách ít làm méo phân phối nhất và giải thích được. Bài tốt nêu thêm: tạo cột đánh dấu giá trị thiếu vì bản thân việc thiếu có thể mang thông tin.

**TL.08.** *(CLO 2 · Áp dụng)*

Mô tả quy trình khảo sát một bộ dữ liệu mới vừa đọc vào Pandas. Nêu các lệnh cần chạy và với mỗi lệnh cho biết em tìm kiếm điều gì.

**Gợi ý đáp án và tiêu chí chấm:** Quy trình tối thiểu: shape (quy mô dữ liệu có đủ để phân tích không); head()/tail() (dữ liệu trông thế nào, có dòng tiêu đề lạc không); info() (kiểu dữ liệu có đúng không — cột ngày có bị đọc thành chuỗi không, cột số có bị đọc thành object không); describe() (giá trị min/max có vô lý không, ví dụ tuổi âm hay 999); isna().sum() (cột nào thiếu bao nhiêu); value\_counts() trên các cột hạng mục (có giá trị viết sai chính tả hay trùng nghĩa không); duplicated().sum() (có dòng trùng không). Bài tốt nhấn mạnh: đây là bước bắt buộc trước mọi phân tích.

## Chương 6. Trực quan hóa dữ liệu (Tuần 10)

**TL.09.** *(CLO 2 · Đánh giá)*

Cho một biểu đồ cột thể hiện tỉ lệ hài lòng của ba sản phẩm là 96%, 97% và 98%, với trục y bắt đầu từ 95. Phân tích vấn đề và đề xuất cách trình bày đúng.

**Gợi ý đáp án và tiêu chí chấm:** Vấn đề: trục cắt cụt làm chênh lệch 1 điểm phần trăm trông như gấp ba lần. Với biểu đồ cột, mắt so sánh theo chiều dài cột nên gốc 0 là bắt buộc. Đề xuất: (a) biểu đồ cột gốc 0 kèm ghi số trực tiếp trên cột; hoặc (b) nếu chênh lệch nhỏ này thực sự quan trọng, dùng biểu đồ chấm có ghi rõ thang đo và khoảng tin cậy. Tiêu đề phải nêu rõ chênh lệch có ý nghĩa thống kê hay không. Bài tốt nêu thêm: cỡ mẫu bao nhiêu — với 50 người trả lời thì chênh 1% là nhiễu.

## Chương 7. Học máy với Scikit-learn (Tuần 11–13)

**TL.10.** *(CLO 3 · Phân tích)*

Mô hình phân loại đạt Accuracy 99,2% trên tập kiểm thử, trong đó tỉ lệ lớp dương chỉ 0,5%. Đánh giá mô hình này và đề xuất cách đánh giá đúng.

**Gợi ý đáp án và tiêu chí chấm:** Phải chỉ ra: mô hình luôn dự đoán lớp âm đã đạt 99,5%, cao hơn mô hình đang xét — nghĩa là mô hình có thể tệ hơn cả việc không làm gì. Cần: ma trận nhầm lẫn; Precision, Recall, F1 trên lớp thiểu số; đường Precision–Recall thay vì ROC (ROC lạc quan quá mức khi dữ liệu cực kỳ mất cân bằng). Nên xác định ưu tiên Precision hay Recall dựa trên chi phí của hai loại sai lầm. Bài tốt đề xuất thêm class\_weight='balanced' hoặc lấy mẫu lại, và nhấn mạnh phải so với mô hình cơ sở.

**TL.11.** *(CLO 3 · Áp dụng)*

Trình bày quy trình đầy đủ để xây dựng một mô hình phân loại từ dữ liệu thô, nêu rõ thứ tự các bước và giải thích vì sao thứ tự đó quan trọng.

**Gợi ý đáp án và tiêu chí chấm:** Thứ tự: khảo sát dữ liệu → làm sạch (giá trị thiếu, ngoại lai) → mã hóa biến hạng mục → **chia train/test** → fit scaler trên train, transform lên test → huấn luyện mô hình trên train → dự đoán trên test → tính chỉ số phù hợp → diễn giải. Điểm mấu chốt: việc chia dữ liệu phải diễn ra **trước** mọi phép biến đổi học từ dữ liệu (chuẩn hóa, điền giá trị thiếu bằng thống kê, chọn đặc trưng), nếu không sẽ rò rỉ thông tin của tập kiểm thử vào quá trình huấn luyện và kết quả đánh giá bị lạc quan giả tạo. Bài tốt nêu thêm việc dùng Pipeline của scikit-learn để tránh sai thứ tự.

**TL.12.** *(CLO 3 · Áp dụng)*

Trình bày quy trình phân cụm khách hàng bằng K-Means, từ dữ liệu thô đến khuyến nghị hành động. Nêu hai quyết định kỹ thuật quan trọng nhất và lý do.

**Gợi ý đáp án và tiêu chí chấm:** Quy trình: chọn đặc trưng → khảo sát phân phối → chuẩn hóa → chạy K-Means với nhiều giá trị k → Elbow và Silhouette → chọn k → trực quan hóa cụm → đặt tên và mô tả chân dung từng cụm → đề xuất hành động. Hai quyết định quan trọng nhất: (1) chuẩn hóa dữ liệu — bỏ qua thì cột có đơn vị lớn nhất sẽ chi phối toàn bộ kết quả phân cụm; (2) chọn k — phải cân giữa chỉ số thống kê và số nhóm mà bộ phận kinh doanh thực sự triển khai được. Bài tốt nêu thêm: cụm không đặt tên được là cụm không dùng được.

## Chương 8. API, JSON, LLM và MCP (Tuần 13–14)

**TL.13.** *(CLO 5 · Áp dụng)*

Viết mô tả chi tiết một hàm Python gọi REST API có xử lý lỗi đầy đủ. Nêu các loại lỗi cần xử lý và cách xử lý từng loại.

**Gợi ý đáp án và tiêu chí chấm:** Các lỗi cần xử lý: (1) timeout — đặt tham số timeout=10, bắt requests.exceptions.Timeout; (2) lỗi mạng — bắt requests.exceptions.ConnectionError; (3) mã trạng thái lỗi — gọi raise\_for\_status() và bắt HTTPError, phân biệt 401 (sai khóa), 404 (sai đường dẫn), 429 (vượt giới hạn tốc độ, cần chờ và thử lại với độ trễ tăng dần), 5xx (lỗi máy chủ, có thể thử lại); (4) phản hồi không phải JSON hợp lệ — bắt json.JSONDecodeError. Bài tốt nêu thêm: giới hạn số lần thử lại, ghi log, và khóa API đọc từ biến môi trường chứ không viết trong mã.

**TL.14.** *(CLO 5 · Đánh giá)*

Một nhóm sinh viên xây dựng chương trình phân tích 5.000 bình luận khách hàng bằng cách gọi API mô hình ngôn ngữ lớn cho từng bình luận. Đánh giá thiết kế này về ba mặt: chi phí, độ tin cậy và pháp lý.

**Gợi ý đáp án và tiêu chí chấm:** Chi phí: 5.000 lệnh gọi riêng lẻ rất tốn kém và chậm; nên gộp nhiều bình luận vào một lệnh gọi, hoặc cân nhắc mô hình phân loại truyền thống (TF-IDF + Logistic Regression) vốn rẻ hơn nhiều bậc cho tác vụ này. Độ tin cậy: kết quả không tái lập được; mô hình có thể trả về nhãn ngoài tập cho phép; cần ràng buộc đầu ra JSON có cấu trúc, kiểm chứng trên một mẫu được gán nhãn thủ công và báo cáo độ chính xác. Pháp lý: bình luận khách hàng có thể chứa dữ liệu cá nhân; gửi lên dịch vụ nước ngoài thuộc phạm vi Luật 91/2025/QH15, cần ẩn danh trước khi gửi hoặc dùng mô hình chạy nội bộ. Bài tốt đề xuất phương án kết hợp: mô hình truyền thống xử lý phần lớn, LLM chỉ xử lý các trường hợp mô hình không chắc chắn.

**TL.15.** *(CLO 5 · Hiểu)*

Giải thích Model Context Protocol giải quyết vấn đề gì, kiến trúc gồm những thành phần nào, và cho một ví dụ cụ thể về việc dùng MCP trong đồ án khoa học dữ liệu.

**Gợi ý đáp án và tiêu chí chấm:** Vấn đề: trước MCP, muốn cho M ứng dụng AI truy cập N nguồn dữ liệu/công cụ thì phải viết M×N tích hợp riêng. MCP chuẩn hóa giao diện nên chỉ cần M+N. Kiến trúc: host (ứng dụng AI), client (cầu nối trong host), server (cung cấp năng lực). Ba nhóm thành phần của server: Tools (hành động thực thi được, ví dụ truy vấn cơ sở dữ liệu), Resources (dữ liệu đọc được, ví dụ nội dung tệp), Prompts (mẫu câu lệnh dựng sẵn). Ví dụ trong đồ án: xây MCP server có tool truy\_van\_doanh\_thu(thang, khu\_vuc) đọc từ DataFrame của đồ án, nhờ đó trợ lý AI trả lời câu hỏi bằng **số liệu thật truy vấn được** thay vì bịa. Bài tốt nêu rõ giá trị: đây chính là cách chống lại việc mô hình bịa số.

## Phụ lục — Mẫu đề kiểm tra nhanh đầu buổi

| Buổi | Lấy câu từ chương | Mã câu gợi ý |
| --- | --- | --- |
| 2 | Chương 1 | C1.01, C1.02, C1.03, C1.04, C1.15 |
| 3 | Chương 1 | C1.05, C1.07, C1.08, C1.09, C1.11 |
| 4 | Chương 2 | C2.01, C2.02, C2.03, C2.04, C2.13 |
| 5 | Chương 2 | C2.05, C2.06, C2.07, C2.09, C2.10 |
| 6 | Chương 3 | C3.01, C3.02, C3.03, C3.04, C3.05 |
| 7 | Chương 3 | C3.08, C3.09, C3.10, C3.12, C3.13 |
| 8 | Chương 4 | C4.01, C4.02, C4.03, C4.05, C4.08 |
| 9 | Chương 5 | C5.01, C5.02, C5.03, C5.05, C5.11 |
| 10 | Chương 5 | C5.06, C5.07, C5.08, C5.09, C5.14 |
| 11 | Chương 6 | C6.01, C6.02, C6.03, C6.06, C6.09 |
| 12 | Chương 7 | C7.01, C7.02, C7.03, C7.04, C7.06 |
| 13 | Chương 7 | C7.07, C7.08, C7.09, C7.11, C7.15 |
| 14 | Chương 8 | C8.01, C8.02, C8.05, C8.06, C8.09 |