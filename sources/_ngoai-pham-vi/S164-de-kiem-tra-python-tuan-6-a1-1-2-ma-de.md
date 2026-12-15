<!-- source: S164 | 05-DE-TAI-DU-AN/A1/De_kiem_tra_Python_tuan_6_A1_1_2_ma_de.md -->
# [S164] De_kiem_tra_Python_tuan_6_A1_1_2_ma_de.md

# BỘ 2 ĐỀ KIỂM TRA PYTHON TUẦN 6 – A1.1

## 1. Đối chiếu đúng đề cương

| Nội dung | Quy định áp dụng |
|---|---|
| Thành phần | A1.1 – bài tập thực hành tại lớp, câu hỏi kiểm tra nhanh và bài kiểm tra Python tuần 6 |
| Tỷ trọng | A1.1 chiếm 10% điểm học phần; bài kiểm tra Python tuần 6 chiếm 40% điểm A1.1 |
| Thời gian | 60 phút trên máy |
| Hình thức | Cá nhân; 4 bài lập trình |
| CLO | CLO1 |
| Phạm vi | Python tuần 1–6: kiểu dữ liệu, nhập/xuất, rẽ nhánh, vòng lặp, hàm, list/tuple/set/dict, ngoại lệ, tệp văn bản và CSV |
| Được phép | Python và tài liệu môn học chính thức đã tải sẵn; không dùng trợ lý AI, không trao đổi bài |
| Không thuộc bài này | NumPy, Pandas, trực quan hóa, học máy, REST API, JSON API, MCP và Git nâng cao |

### Cách quy đổi điểm

Bài kiểm tra chấm thang 10. Gọi điểm bài kiểm tra là `T` và điểm các hoạt động còn lại của A1.1 là `Q` theo thang 10:

```text
A1.1 = 0,40 × T + 0,60 × Q
Điểm học phần từ A1.1 = 0,10 × A1.1
```

Giảng viên có thể dùng hai mã đề luân phiên hoặc trộn ngẫu nhiên theo phòng máy.

---

# MÃ ĐỀ 01 – THEO DÕI CHI TIÊU CÁ NHÂN

## 2. Quy định chung cho sinh viên

- Tạo tệp `bai_lam.py` và thư mục `output/`.
- Mỗi sinh viên nhận một phiếu giấy có `Mã cá nhân` gồm 6 ký tự, ví dụ `K7M2Q9`.
- Sinh viên phải tự nhập mã vào hằng `PERSONAL_CODE`; không được copy mã từ tệp khác.
- Chương trình phải chạy từ đầu đến cuối, không yêu cầu Internet.
- Dữ liệu đầu vào phải được nhập bằng `input()` hoặc đọc từ tệp do chương trình tạo ra.
- Không dùng thư viện ngoài Python chuẩn.

Mã cá nhân được dùng để tạo một giá trị kiểm tra riêng cho từng sinh viên:

```python
PERSONAL_CODE = ""

def code_value(code):
    if len(code) != 6 or not code.isalnum():
        raise ValueError("Mã cá nhân phải gồm đúng 6 ký tự chữ/số")
    return sum((i + 1) * ord(ch.upper()) for i, ch in enumerate(code))
```

## 3. Câu hỏi

### Bài 1 – Hàm và dữ liệu cơ bản (2,0 điểm, khoảng 12 phút)

Viết hàm:

```python
def classify_expense(amount):
    ...
```

Trả về:

- `"invalid"` nếu `amount < 0`;
- `"small"` nếu `0 <= amount < 500000`;
- `"medium"` nếu `500000 <= amount < 2000000`;
- `"large"` nếu `amount >= 2000000`.

Chương trình nhập số tiền từ bàn phím, xử lý trường hợp nhập không phải số bằng `try/except`, rồi in kết quả.

### Bài 2 – Danh sách và từ điển (2,5 điểm, khoảng 15 phút)

Cho danh sách:

```python
records = [
    {"category": "food", "amount": 120000},
    {"category": "book", "amount": 250000},
    {"category": "food", "amount": 180000},
    {"category": "transport", "amount": 70000},
]
```

Viết hàm `summarize(records)` trả về một dictionary có tổng chi theo từng `category`, ví dụ:

```python
{"food": 300000, "book": 250000, "transport": 70000}
```

Không được giả định trước tên category. Hàm phải bỏ qua bản ghi thiếu `category` hoặc `amount`, đồng thời không làm chương trình dừng.

### Bài 3 – Tệp văn bản và ngoại lệ (2,5 điểm, khoảng 15 phút)

Viết hàm:

```python
def read_scores(path):
    ...
```

Đọc tệp văn bản, mỗi dòng có dạng `ho_ten;diem`. Trả về list các dictionary:

```python
[{"name": "An", "score": 8.5}, ...]
```

Yêu cầu:

- dùng `with open(...)`;
- bỏ qua dòng trống;
- bỏ qua dòng không đủ hai trường;
- bỏ qua điểm không chuyển được sang `float` hoặc nằm ngoài `[0, 10]`;
- bắt lỗi không tìm thấy tệp và in thông báo dễ hiểu;
- không dùng `except:` trống.

### Bài 4 – Tích hợp và mã cá nhân (3,0 điểm, khoảng 18 phút)

Viết chương trình quản lý chi tiêu:

1. Nhập tối đa 5 khoản chi, dừng khi người dùng nhập `done`.
2. Mỗi khoản gồm `category` và `amount`.
3. Dùng hàm để tính tổng, khoản lớn nhất và số khoản chi.
4. Dùng `code_value(PERSONAL_CODE)` để tính:

```text
adjusted_total = total + (code_value(PERSONAL_CODE) % 100)
```

5. Ghi kết quả vào `output/result_01.txt` bằng `pathlib.Path` hoặc `open()` với đường dẫn tương đối.
6. In ra mã cá nhân, số khoản, tổng gốc, khoản lớn nhất và `adjusted_total`.

Nếu nhập sai số tiền, chương trình phải báo lỗi và cho nhập lại, không bị crash.

---

## 4. Đáp án tham chiếu Mã đề 01

```python
from pathlib import Path

PERSONAL_CODE = "K7M2Q9"  # thay bằng mã trên phiếu giấy

def code_value(code):
    if len(code) != 6 or not code.isalnum():
        raise ValueError("Mã cá nhân phải gồm đúng 6 ký tự chữ/số")
    return sum((i + 1) * ord(ch.upper()) for i, ch in enumerate(code))

def classify_expense(amount):
    if amount < 0:
        return "invalid"
    if amount < 500_000:
        return "small"
    if amount < 2_000_000:
        return "medium"
    return "large"

def summarize(records):
    result = {}
    for record in records:
        try:
            category = record["category"]
            amount = record["amount"]
            if not isinstance(category, str) or not category:
                continue
            if not isinstance(amount, (int, float)) or amount < 0:
                continue
            result[category] = result.get(category, 0) + amount
        except (KeyError, TypeError):
            continue
    return result

def read_scores(path):
    result = []
    try:
        with open(path, "r", encoding="utf-8") as file:
            for raw in file:
                line = raw.strip()
                if not line:
                    continue
                parts = line.split(";")
                if len(parts) != 2:
                    continue
                try:
                    score = float(parts[1])
                except ValueError:
                    continue
                if 0 <= score <= 10:
                    result.append({"name": parts[0].strip(), "score": score})
    except FileNotFoundError:
        print("Không tìm thấy tệp điểm")
    return result

def collect_expenses():
    items = []
    while len(items) < 5:
        category = input("Category hoặc done: ").strip()
        if category.lower() == "done":
            break
        while True:
            try:
                amount = float(input("Amount: "))
                if amount < 0:
                    raise ValueError
                break
            except ValueError:
                print("Số tiền không hợp lệ")
        items.append({"category": category, "amount": amount})
    return items

items = collect_expenses()
amounts = [item["amount"] for item in items]
total = sum(amounts)
largest = max(amounts, default=0)
adjusted_total = total + code_value(PERSONAL_CODE) % 100

Path("output").mkdir(exist_ok=True)
Path("output/result_01.txt").write_text(
    f"code={PERSONAL_CODE}\n"
    f"count={len(items)}\n"
    f"total={total}\n"
    f"largest={largest}\n"
    f"adjusted_total={adjusted_total}\n",
    encoding="utf-8",
)
print(PERSONAL_CODE, len(items), total, largest, adjusted_total)
```

---

# MÃ ĐỀ 02 – QUẢN LÝ ĐIỂM SINH VIÊN

## 5. Câu hỏi

### Bài 1 – Hàm và cấu trúc điều khiển (2,0 điểm, khoảng 12 phút)

Viết hàm:

```python
def grade_label(score):
    ...
```

Trả về:

- `"invalid"` nếu điểm ngoài `[0, 10]`;
- `"fail"` nếu `score < 5`;
- `"pass"` nếu `5 <= score < 8`;
- `"good"` nếu `8 <= score < 9`;
- `"excellent"` nếu `score >= 9`.

Nhập điểm từ bàn phím và xử lý lỗi chuyển kiểu.

### Bài 2 – Tuple, set và dictionary (2,5 điểm, khoảng 15 phút)

Cho danh sách:

```python
students = [
    ("SV01", "An", 8.0),
    ("SV02", "Bình", 6.5),
    ("SV01", "An", 8.0),
    ("SV03", "Chi", 9.0),
]
```

Viết hàm `student_summary(students)` trả về:

```python
{
    "unique_ids": {"SV01", "SV02", "SV03"},
    "scores": {"SV01": 8.0, "SV02": 6.5, "SV03": 9.0},
    "average": 7.8333333333,
}
```

Mỗi mã sinh viên chỉ giữ một bản ghi đầu tiên. Bản ghi sai cấu trúc hoặc điểm ngoài `[0, 10]` phải được bỏ qua.

### Bài 3 – Đọc CSV và xử lý ngoại lệ (2,5 điểm, khoảng 15 phút)

Viết hàm `read_attendance(path)` đọc CSV có header:

```text
student_id,name,days_present,total_days
```

Trả về list dictionary, bổ sung khóa `rate = days_present / total_days`.

Yêu cầu:

- dùng module `csv` của Python;
- dùng `with open(...)`;
- bỏ qua dòng thiếu trường, số không hợp lệ hoặc `total_days <= 0`;
- bắt `FileNotFoundError` và `ValueError` phù hợp;
- không bắt mọi lỗi bằng `except:`.

### Bài 4 – Chương trình tổng hợp và mã cá nhân (3,0 điểm, khoảng 18 phút)

Viết chương trình nhập tối đa 5 sinh viên, mỗi sinh viên gồm mã, tên và điểm. Dừng khi nhập `done`.

Chương trình phải:

1. dùng hàm `grade_label`;
2. tính điểm trung bình và số sinh viên đạt;
3. dùng `code_value(PERSONAL_CODE)` để tính:

```text
check_number = (số_sinh_viên_đạt * 10 + code_value(PERSONAL_CODE)) % 997
```

4. ghi báo cáo vào `output/result_02.txt`;
5. xử lý nhập sai mà không bị dừng đột ngột.

---

## 6. Đáp án tham chiếu Mã đề 02

```python
import csv
from pathlib import Path

PERSONAL_CODE = "K7M2Q9"  # thay bằng mã trên phiếu giấy

def code_value(code):
    if len(code) != 6 or not code.isalnum():
        raise ValueError("Mã cá nhân phải gồm đúng 6 ký tự chữ/số")
    return sum((i + 1) * ord(ch.upper()) for i, ch in enumerate(code))

def grade_label(score):
    if not 0 <= score <= 10:
        return "invalid"
    if score < 5:
        return "fail"
    if score < 8:
        return "pass"
    if score < 9:
        return "good"
    return "excellent"

def student_summary(students):
    unique_ids = set()
    scores = {}
    for item in students:
        try:
            student_id, _name, score = item
            if student_id in unique_ids:
                continue
            score = float(score)
            if not 0 <= score <= 10:
                continue
            unique_ids.add(student_id)
            scores[student_id] = score
        except (ValueError, TypeError):
            continue
    average = sum(scores.values()) / len(scores) if scores else 0
    return {"unique_ids": unique_ids, "scores": scores, "average": average}

def read_attendance(path):
    result = []
    try:
        with open(path, "r", newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                try:
                    days = int(row["days_present"])
                    total = int(row["total_days"])
                    if total <= 0 or days < 0 or days > total:
                        continue
                    result.append({
                        "student_id": row["student_id"],
                        "name": row["name"],
                        "days_present": days,
                        "total_days": total,
                        "rate": days / total,
                    })
                except (KeyError, TypeError, ValueError):
                    continue
    except FileNotFoundError:
        print("Không tìm thấy tệp điểm danh")
    return result

records = []
while len(records) < 5:
    student_id = input("Student ID hoặc done: ").strip()
    if student_id.lower() == "done":
        break
    name = input("Name: ").strip()
    while True:
        try:
            score = float(input("Score: "))
            if not 0 <= score <= 10:
                raise ValueError
            break
        except ValueError:
            print("Điểm phải nằm trong khoảng 0 đến 10")
    records.append((student_id, name, score))

summary = student_summary(records)
passed = sum(grade_label(score) != "fail" for score in summary["scores"].values())
check_number = (passed * 10 + code_value(PERSONAL_CODE)) % 997

Path("output").mkdir(exist_ok=True)
Path("output/result_02.txt").write_text(
    f"code={PERSONAL_CODE}\n"
    f"count={len(summary['scores'])}\n"
    f"average={summary['average']}\n"
    f"passed={passed}\n"
    f"check_number={check_number}\n",
    encoding="utf-8",
)
print(PERSONAL_CODE, summary["average"], passed, check_number)
```

---

## 7. Rubric chấm chung

| Tiêu chí | Bài 1 | Bài 2 | Bài 3 | Bài 4 | Tổng |
|---|---:|---:|---:|---:|---:|
| Đúng chức năng và kết quả | 1.2 | 1.5 | 1.5 | 1.8 | 6.0 |
| Hàm, cấu trúc dữ liệu và cấu trúc điều khiển phù hợp | 0.4 | 0.5 | 0.4 | 0.4 | 1.7 |
| Xử lý dữ liệu sai/ngoại lệ | 0.3 | 0.3 | 0.4 | 0.4 | 1.4 |
| Nhập mã cá nhân, tệp đầu ra, khả năng chạy | 0.1 | 0.2 | 0.2 | 0.4 | 0.9 |
| **Tổng** | **2.0** | **2.5** | **2.5** | **3.0** | **10.0** |

### Quy tắc chấm quan trọng

- Chấm theo hành vi chương trình và cấu trúc mã; không bắt buộc giống đáp án tham chiếu từng dòng.
- Nếu không nhập mã cá nhân nhưng phần còn lại đúng: trừ tối đa 0,4 điểm ở Bài 4.
- Nếu chương trình không chạy do lỗi cú pháp: chấm phần có thể kiểm tra tĩnh, tối đa 50% điểm câu đó.
- Nếu chỉ có output cố định, không có xử lý tổng quát: không cho điểm phần chức năng tương ứng.
- Không yêu cầu sinh viên dùng AI, API, Pandas, NumPy, Git hoặc Internet trong bài này.

## 8. Cơ chế hạn chế phụ thuộc Internet/AI

1. Phát đề và mã cá nhân trên giấy tại thời điểm bắt đầu.
2. Dùng hai mã đề tương đương, đảo vị trí hoặc thay dữ liệu kiểm thử.
3. Mã cá nhân tạo `adjusted_total`/`check_number` riêng, nên output mẫu trên Internet không dùng trực tiếp được.
4. Dữ liệu kiểm thử ẩn được giảng viên chạy sau khi nộp.
5. Yêu cầu nộp cả mã nguồn và tệp kết quả; không chấm output tĩnh đơn thuần.
6. Có thể kiểm tra nhanh 1–2 phút: sinh viên giải thích một hàm hoặc sửa một input lỗi. Đây là bước xác thực hỗ trợ chấm, không phải một phần thi vấn đáp riêng.

Không thể bảo đảm tuyệt đối việc sinh viên không sử dụng công cụ bên ngoài; các biện pháp trên tạo kiểm soát phù hợp với bài kiểm tra cá nhân 60 phút và quy định liêm chính học thuật trong đề cương.
