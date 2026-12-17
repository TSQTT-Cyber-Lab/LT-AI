---
id: LEC-06
week: 6
title: "Bài giảng tuần 6: Prompt Engineering và đầu ra có cấu trúc"
clos: [CLO3]
duration: "LT 2 giờ (100 phút) + TH 2 giờ (100 phút), quy ước 1 giờ = 1 tiết 50 phút"
sources: [S01, W09]
---

# Tuần 6 — Prompt Engineering và đầu ra có cấu trúc

Ghi chú: tuần 5 đã giải thích cách mô hình đọc văn bản (token, embedding, self-attention) (xem Tuần 5). Tuần này dùng kiến thức đó để viết câu lệnh (prompt) điều khiển mô hình: cấu trúc một prompt, các mẫu thiết kế (few-shot, CoT, ToT, ReAct), chuỗi prompt (prompt chaining) và cách lấy đầu ra JSON rồi kiểm tra bằng Python. Các tham số giải mã (temperature, top-k, top-p, beam search) và hàm `generate()` thuộc tuần 7; tuần này chỉ dùng `temperature` như một tham số cấu hình khi gọi API.

Quy ước trích dẫn: `[S01, Chương 2, Module 2.3]` trỏ tới giáo trình S01. Bản Markdown của S01 không có số trang, nên trích theo chương và module. `[W09]` là trang di trú chính thức của Google GenAI SDK, mở ngày 2026-12-17 (xem mục 8). Các ví dụ có ghi "giả lập" dùng dữ liệu do giảng viên tạo, không phải dữ liệu thật.

## 1. Mục tiêu bài học
Sau buổi học, sinh viên có thể:
- Viết một prompt đủ 4 thành phần Goal, Context/Role, Input, Output format cho một tác vụ cho trước, và giải thích vai trò từng thành phần [S01, Chương 2, Module 2.3] — *CLO3, Bloom 3*
- Phân biệt few-shot với zero-shot và áp dụng Chain-of-Thought (CoT) để yêu cầu mô hình trình bày các bước suy luận trung gian [S01, Chương 2, Module 2.3] — *CLO3, Bloom 3*
- Thiết kế chuỗi prompt (prompt chaining) gồm nhiều bước, trong đó đầu ra bước trước là đầu vào bước sau, và nêu điểm đặt vòng phản hồi (feedback loop) kiểm tra chất lượng [S01, Chương 2, Module 2.3] — *CLO3, Bloom 3*
- Viết hàm Python kiểm tra một chuỗi đầu ra có phải JSON hợp lệ và đúng kiểu dữ liệu hay không, rồi xác định được lỗi ở đâu [S01, Chương 2, Bài thực hành] — *CLO3, Bloom 3*
- Gọi một LLM bằng SDK `google-genai` từ mã Python, truyền prompt và cấu hình, đọc văn bản trả về [W09] — *CLO3, Bloom 3*
- Nhận diện ToT và ReAct ở mức khái niệm, nêu được mỗi kỹ thuật khác CoT ở đâu [S01, Chương 2, Module 2.3] — *CLO3, Bloom 2*

## 2. Kiến thức tiên quyết
- Token, embedding và cơ chế self-attention cho biết mô hình xử lý văn bản đầu vào như thế nào (xem Tuần 5, mục 3.1–3.3) [S01, Chương 2, Module 2.2].
- Hàm Softmax và cách mô hình sinh xác suất cho token tiếp theo (xem Tuần 4, mục 3.1) [S01, Chương 2, Module 2.1].
- Python cơ bản: cấu trúc dữ liệu (dict, list), hàm, xử lý ngoại lệ bằng `try/except` [S01, Chương 1, Module 1.2].

## 3. Nội dung

### 3.1 Cấu trúc một prompt chuẩn mực
Một prompt chuẩn gồm 4 thành phần cốt lõi: Mục tiêu (Goal), Ngữ cảnh và vai trò (Context/Role), Dữ liệu đầu vào (Input Data), Định dạng đầu ra (Output format, ví dụ JSON, Markdown hoặc bảng) [S01, Chương 2, Module 2.3].

> **Nguyên tắc thực hành tốt:** bắt đầu đơn giản, chỉ định ràng buộc rõ ràng, và ưu tiên câu lệnh khẳng định thay vì phủ định [S01, Chương 2, Module 2.3].

Sơ đồ dưới đây thể hiện cách 4 thành phần ghép lại thành một prompt và cách đầu ra được kiểm tra:

```mermaid
flowchart LR
  G["Goal: mục tiêu"] --> P["Prompt hoàn chỉnh"]
  C["Context/Role: vai trò, bối cảnh"] --> P
  I["Input: dữ liệu đầu vào"] --> P
  O["Output format: JSON / bảng"] --> P
  P --> L["LLM"] --> R["Đầu ra"]
  R --> V{"Kiểm tra bằng Python"}
  V -- "Đạt" --> OK["Dùng kết quả"]
  V -- "Không đạt" --> F["Feedback: ghi lỗi, sửa prompt"] --> P
```

### 3.2 Few-shot và Chain-of-Thought (CoT)
**Few-shot prompting** cung cấp một vài cặp ví dụ đầu vào – đầu ra mẫu để định hướng chuẩn xác phong cách và logic phản hồi của mô hình [S01, Chương 2, Module 2.3]. Prompt không có ví dụ nào được gọi là zero-shot. Giáo trình không đưa số lượng ví dụ tối ưu; sinh viên thử nghiệm và ghi kết quả.

**Chain-of-Thought (CoT)** yêu cầu mô hình phân rã và trình bày từng bước suy luận trung gian trước khi chốt kết quả [S01, Chương 2, Module 2.3]. Trong bài thực hành của chương 2, đề chấm điểm ghi rằng áp dụng đúng Few-shot và CoT giúp cải thiện rõ rệt chất lượng lập luận [S01, Chương 2, Bài thực hành, tiêu chí 2].

### 3.3 Tree of Thoughts (ToT) và ReAct: khái niệm
- **Tree of Thoughts (ToT):** mô hình đánh giá nhiều nhánh giải pháp trước khi chốt kết quả, khác CoT ở chỗ CoT đi theo một chuỗi suy luận duy nhất [S01, Chương 2, Module 2.3]. Chi tiết thuật toán tìm kiếm trên cây suy nghĩ chưa có trong nguồn đã đăng ký: [Cần bổ sung tài liệu: bài báo hoặc tài liệu gốc về Tree of Thoughts].
- **ReAct (Reason + Act):** kết hợp lập luận logic với hành động truy xuất thông tin bên ngoài [S01, Chương 2, Module 2.3]. Ở tuần này chỉ nêu khái niệm; cơ chế gọi công cụ (Function Calling) được dạy ở tuần 13 (xem Tuần 13).

### 3.4 Prompt Chaining và feedback loop
**Prompt chaining** kết nối đầu ra của prompt bước trước làm đầu vào cho prompt bước sau, kèm vòng lặp phản hồi kiểm tra chất lượng (feedback loop) [S01, Chương 2, Module 2.3]. Mỗi bước nên có một việc duy nhất; bước cuối thường là kiểm tra đầu ra bằng code, không phải bằng mắt.

Khi đầu ra là JSON, kiểm tra bằng Python gồm 3 bước: (1) `json.loads` xem chuỗi có parse được không; (2) kiểm tra gốc là object và có đủ khóa; (3) kiểm tra kiểu dữ liệu của từng khóa. Đề chấm điểm yêu cầu JSON hợp lệ 100%, parse được bằng code Python không lỗi cú pháp [S01, Chương 2, Bài thực hành, tiêu chí 3].

### 3.5 Gọi LLM bằng SDK google-genai
Trang di trú chính thức của Google khuyến nghị chuyển từ gói cũ `google-generativeai` sang `google-genai` [W09]. Các bước cơ bản được trang này nêu trực tiếp:
- Cài đặt: `pip install -U -q "google-genai"` [W09].
- Khởi tạo: `from google import genai` rồi `client = genai.Client()`. SDK tự đọc khóa API từ biến môi trường `GEMINI_API_KEY` nếu không truyền khóa trực tiếp [W09].
- Gọi mô hình: `client.models.generate_content(model=..., contents=..., config=...)`. Cấu hình có thể đặt bằng `types.GenerateContentConfig(...)` với các tham số như `temperature` và `response_mime_type='application/json'` [W09].
- Đọc kết quả: `response.text` [W09].

Tên mô hình trong tài liệu là ví dụ và có thể đã cũ; giảng viên kiểm tra tên mô hình hiện hành trước khi dùng. Khóa API không đưa vào mã nguồn hay kho công khai; nếu lớp chưa có khóa, dùng `mock_llm` cục bộ (xem mục 9) [Đề cương, mục 9].

## 4. Ví dụ minh hoạ

### Ví dụ 1 — Biến một prompt mơ hồ thành prompt 4 thành phần (CLO3 · Bloom 3)
**Đề:** Một nhân viên muốn tóm tắt báo cáo doanh thu quý để trình ban giám đốc. Prompt ban đầu là: "Tóm tắt báo cáo này."

**Lời giải:**
- Bước 1, xác định Goal: tóm tắt để ra quyết định; đầu ra phải nêu được các con số chính. Viết: "Tóm tắt để trình ban giám đốc, nêu điểm chính và số liệu chính."
- Bước 2, thêm Context/Role: "Bạn là trợ lý phân tích tài chính. Chỉ dùng thông tin trong đoạn văn được cung cấp." Câu thứ hai là ràng buộc khẳng định, theo nguyên tắc của giáo trình [S01, Chương 2, Module 2.3].
- Bước 3, thêm Input: "Đoạn văn: [INPUT]" với biến INPUT được thay bằng văn bản thật khi chạy.
- Bước 4, quy định Output format: "Trả về JSON với hai khóa: `y_chinh` (danh sách chuỗi) và `so_lieu` (danh sách chuỗi)."

Prompt hoàn chỉnh có 4 thành phần, và đầu ra có cấu trúc để code kiểm tra được ở Ví dụ 3.

**Nhận xét:** Prompt ban đầu không nói đối tượng đọc, không ràng buộc nguồn và không định dạng đầu ra, nên mỗi lần chạy có thể cho một kiểu trả lời khác. Mỗi thành phần bổ sung một ràng buộc cụ thể, và Output format là thành phần làm cho đầu ra kiểm tra được bằng code.

### Ví dụ 2 — Few-shot và CoT trên bài toán đếm (CLO3 · Bloom 3)
**Đề:** Thiết kế prompt để mô hình trả lời bài toán: "Một cửa hàng có 3 hộp bút, mỗi hộp 12 cây. Cửa hàng bán 15 cây. Còn lại bao nhiêu cây?"

**Lời giải:**
- Bước 1, đặt ví dụ few-shot để chỉ định cách trình bày. Ví dụ mẫu 1: "Có 2 túi, mỗi túi 5 quả, ăn 3 quả. Bước 1: tổng = 2 × 5 = 10. Bước 2: còn lại = 10 − 3 = 7. Đáp số: 7." Ví dụ mẫu 2 có cùng cấu trúc với số khác.
- Bước 2, thêm chỉ dẫn CoT: "Trình bày từng bước tính, rồi ghi đáp số ở dòng cuối cùng."
- Bước 3, thêm bài toán cần giải theo đúng khuôn mẫu đã cho.
- Bước 4, tính đáp số chuẩn để đối chiếu: tổng = 3 × 12 = 36; còn lại = 36 − 15 = 21.

**Kết quả mong đợi:** mô hình trình bày hai bước (3 × 12 = 36, 36 − 15 = 21) và kết luận 21 cây. Nếu mô hình chỉ ghi "21" thì prompt chưa đủ ràng buộc CoT.

**Nhận xét:** Few-shot định hướng định dạng và cách lập luận, còn CoT làm các bước trung gian hiện ra để sinh viên kiểm tra. Hai kỹ thuật thường dùng cùng nhau, như trong đề chấm điểm chương 2 [S01, Chương 2, Bài thực hành, tiêu chí 2].

### Ví dụ 3 — Kiểm tra đầu ra JSON bằng Python (CLO3 · Bloom 3)
**Đề:** Hàm `kiem_tra_json` nhận một chuỗi và phải trả về dict nếu hợp lệ. Dự đoán kết quả với ba đầu vào sau.

```python
import json

KHOA_BAT_BUOC = {"ten_san_pham": str, "gia_vnd": int, "con_hang": bool}

def kiem_tra_json(chuoi: str) -> dict:
    try:
        du_lieu = json.loads(chuoi)
    except json.JSONDecodeError as e:
        raise ValueError(f"Không phải JSON hợp lệ: {e}") from e
    if not isinstance(du_lieu, dict):
        raise ValueError("Gốc JSON phải là object")
    for khoa, kieu in KHOA_BAT_BUOC.items():
        if khoa not in du_lieu:
            raise ValueError(f"Thiếu khóa: {khoa}")
        gia_tri = du_lieu[khoa]
        # bool là lớp con của int trong Python, nên loại riêng trước khi kiểm tra int
        if kieu is int and isinstance(gia_tri, bool):
            raise ValueError(f"Sai kiểu tại {khoa}")
        if not isinstance(gia_tri, kieu):
            raise ValueError(f"Sai kiểu tại {khoa}")
    return du_lieu
```

**Lời giải (dự đoán rồi kiểm tra):**
- Đầu vào A: `{"ten_san_pham": "Bút bi", "gia_vnd": 5000, "con_hang": true}`. Parse được, là dict, đủ 3 khóa, đúng kiểu. Kết quả: trả về dict.
- Đầu vào B: `{"ten_san_pham": "Vở", "gia_vnd": "5000", "con_hang": true}`. Giá là chuỗi "5000" chứ không phải số nguyên. Kết quả: `ValueError: Sai kiểu tại gia_vnd`.
- Đầu vào C: "```json" theo sau bởi object và "```". `json.loads` không parse được vì ký tự ``` đứng ở đầu chuỗi. Kết quả: `ValueError: Không phải JSON hợp lệ: Expecting value: line 1 column 1 (char 0)`.

**Nhận xét:** Hàm phân biệt được ba loại lỗi: lỗi cú pháp, lỗi cấu trúc và lỗi kiểu. Khi đầu ra không đạt, thông báo lỗi trở thành feedback để đưa vào prompt ở bước sau, đúng với vòng phản hồi của prompt chaining [S01, Chương 2, Module 2.3]. Ví dụ C cho thấy vì sao cần xử lý phần văn bản bao quanh JSON; cách xử lý tối ưu là một nhiệm vụ của bài thực hành.

### Ví dụ 4 — Trích xuất thông tin giao dịch, bối cảnh Việt Nam giả lập (CLO3 · Bloom 3)
**Bối cảnh:** Một phòng vận hành của ngân hàng muốn tự động đưa thông báo giao dịch (dữ liệu giả lập, không có thông tin thật) vào hệ thống kế toán. Thông báo mẫu: "Thông báo: Quý khách nhận được 1.250.000 VND từ [Người gửi giả lập] lúc 09:30, nội dung: thanh toán học phí."

**Thiết kế chuỗi 2 bước:**
- Bước 1 (trích xuất): prompt 4 thành phần, Output format là JSON với các khóa `so_tien_vnd` (số nguyên), `thoi_gian`, `noi_dung`. Chỉ định: "Số tiền ghi bằng số nguyên, không có dấu chấm phân cách, không có chữ VND."
- Bước 2 (kiểm tra): hàm `kiem_tra_json` ở Ví dụ 3, mở rộng với khóa `so_tien_vnd`. Nếu lỗi, ghi thông báo lỗi và gửi lại bước 1 kèm lỗi đó (feedback loop).

**Phân tích:**
- Trường hợp đạt: đầu ra `{"so_tien_vnd": 1250000, "thoi_gian": "09:30", "noi_dung": "thanh toán học phí"}` đi qua kiểm tra.
- Trường hợp lỗi: đầu ra `"so_tien_vnd": "1.250.000"` bị chặn ở bước 2, vì giá trị là chuỗi chứ không phải số nguyên. Feedback gửi lại: "Khóa so_tien_vnd phải là số nguyên."

**Nhận xét:** Ràng buộc kiểu trong prompt và kiểm tra bằng code là hai lớp bảo vệ khác nhau. Prompt cố gắng làm đúng ngay từ đầu; code bắt lỗi khi mô hình vẫn sai. Tình huống này cũng là nền cho kiến trúc an toàn ở tuần 14 (Guardrails, xem Tuần 14). Lưu ý: nội dung giao dịch thật không được đưa vào prompt gửi dịch vụ bên ngoài [Đề cương, mục 9].

### Ví dụ 5 — Gọi LLM bằng google-genai và đọc JSON (CLO3 · Bloom 3)
**Đề:** Từ Ví dụ 4, viết mã gọi mô hình và kiểm tra đầu ra. Đoạn mã dưới đây chưa được chạy thử trong phiên soạn bài; sinh viên chạy khi đã có khóa API hoặc thay bằng `mock_llm`.

```python
import os
from google import genai
from google.genai import types  # đối chiếu dòng import này với trang [W09] trước khi chạy

client = genai.Client()  # đọc GEMINI_API_KEY từ biến môi trường [W09]

PROMPT = (
    "Bạn là trợ lý kế toán. Chỉ dùng thông tin trong thông báo dưới đây.\n"
    "Trả về JSON với các khóa: so_tien_vnd (số nguyên), thoi_gian, noi_dung.\n"
    "Thông báo: Quý khách nhận được 1.250.000 VND lúc 09:30, nội dung: thanh toán học phí."
)

phan_hoi = client.models.generate_content(
    model=os.environ.get("GEMINI_MODEL", "<tên model hiện hành>"),
    contents=PROMPT,
    config=types.GenerateContentConfig(
        temperature=0.0,
        response_mime_type="application/json",
    ),
)
du_lieu = kiem_tra_json(phan_hoi.text)  # hàm ở Ví dụ 3, mở rộng thêm khóa so_tien_vnd
print(du_lieu)
```

**Lời giải (đọc từng bước):**
1. `genai.Client()` tạo kết nối; khóa lấy từ môi trường, không ghi trong mã [W09].
2. `generate_content` nhận `model`, `contents` và `config` [W09].
3. `response_mime_type="application/json"` yêu cầu mô hình trả về JSON [W09]. Cần kiểm tra vẫn còn cần thiết, vì tài liệu không bảo đảm mọi phản hồi đều đúng cú pháp.
4. `phan_hoi.text` là chuỗi; đưa vào `kiem_tra_json` để kiểm tra trước khi dùng.

**Nhận xét:** Cấu hình JSON giảm khả năng lỗi cú pháp nhưng không thay thế bước kiểm tra bằng code. Phần cấu hình tham số giải mã sâu hơn được dạy ở tuần 7 (xem Tuần 7).

## 5. Lỗi thường gặp và hiểu lầm

| Hiểu lầm | Thực tế | Cách nhận biết (nguồn) |
|---|---|---|
| Prompt càng dài càng tốt | Prompt nên bắt đầu đơn giản và có ràng buộc rõ; mỗi thành phần phải có lý do | Thử bỏ từng thành phần và xem đầu ra đổi thế nào ([S01, Chương 2, Module 2.3]) |
| Viết ràng buộc bằng phủ định là đủ | Giáo trình ưu tiên câu khẳng định; "đừng bịa" ít rõ ràng hơn "chỉ dùng thông tin trong đoạn văn" | So sánh hai phiên bản prompt trên cùng dữ liệu ([S01, Chương 2, Module 2.3]) |
| Few-shot luôn cho kết quả tốt hơn zero-shot | Few-shot định hướng định dạng và logic, nhưng chất lượng phụ thuộc vào chất lượng ví dụ | Đối chiếu đầu ra có và không có ví dụ ([S01, Chương 2, Module 2.3]) |
| CoT là bật "suy nghĩ" của mô hình, không cần kiểm tra | CoT làm bước trung gian hiện ra để kiểm tra, không đảm bảo đáp số đúng | Đối chiếu từng bước với đáp số tính tay (Ví dụ 2) |
| JSON mô hình trả về luôn parse được | Đầu ra cần `json.loads` và kiểm tra khóa, kiểu trước khi dùng | Chạy Ví dụ 3 với đầu vào lỗi (Ví dụ 3, đầu vào B và C) ([S01, Chương 2, Bài thực hành]) |
| ToT và CoT giống nhau | CoT theo một chuỗi suy luận; ToT xét nhiều nhánh giải pháp | Đối chiếu mô tả trong [S01, Chương 2, Module 2.3]; chi tiết ToT cần nguồn bổ sung (mục 3.3) |
| Dùng gói `google-generativeai` là đủ | Trang di trú khuyến nghị chuyển sang `google-genai` | Kiểm tra tên gói khi cài đặt ([W09]) |

[Cần bổ sung tài liệu: lỗi phổ biến khi LLM trả JSON kèm văn bản thừa hoặc khối markdown bao quanh; lấy từ NotebookLM (chủ đề prompt-engineering) hoặc nguồn khác trước khi đưa vào mục này.]

## 6. Tóm tắt
- Prompt chuẩn có 4 thành phần: Goal, Context/Role, Input, Output format; nguyên tắc là ràng buộc rõ và ưu tiên khẳng định [S01, Chương 2, Module 2.3].
- Few-shot cho ví dụ mẫu để định hướng định dạng và logic; CoT yêu cầu trình bày các bước trung gian [S01, Chương 2, Module 2.3].
- ToT đánh giá nhiều nhánh; ReAct kết hợp lập luận với hành động truy xuất thông tin [S01, Chương 2, Module 2.3].
- Prompt chaining nối đầu ra bước trước với đầu vào bước sau, có vòng phản hồi kiểm tra chất lượng [S01, Chương 2, Module 2.3].
- Đầu ra JSON được kiểm tra bằng `json.loads`, kiểm tra khóa và kiểu dữ liệu bằng Python [S01, Chương 2, Bài thực hành].
- Gọi LLM bằng `google-genai`: `genai.Client()`, `generate_content`, `response.text` [W09].

## 7. Câu hỏi ôn tập
1. Nêu 4 thành phần của một prompt chuẩn và vai trò của từng thành phần. *(CLO3 · Bloom 2)* [S01, Chương 2, Module 2.3]
2. Phân biệt zero-shot và few-shot prompting. Nêu một tình huống mà few-shot hữu ích hơn. *(CLO3 · Bloom 2)* [S01, Chương 2, Module 2.3]
3. Viết lại prompt "Phân loại các phản hồi khách hàng này" thành prompt đủ 4 thành phần, với đầu ra là JSON có khóa `nhan` (tích cực, tiêu cực hoặc trung lập). Nêu ràng buộc khẳng định bạn đã dùng. *(CLO3 · Bloom 3)* [S01, Chương 2, Module 2.3]
4. Với bài toán "Một lớp có 4 tổ, mỗi tổ 9 học sinh, 5 học sinh nghỉ. Còn bao nhiêu học sinh?", viết prompt dùng CoT. Đáp số là bao nhiêu và bước nào cần kiểm tra kỹ nhất? *(CLO3 · Bloom 3)* [S01, Chương 2, Module 2.3]
5. Thiết kế chuỗi 3 prompt để trích xuất thông tin từ một đoạn báo cáo sang JSON. Với mỗi bước, nêu đầu vào, đầu ra và điểm đặt vòng phản hồi. *(CLO3 · Bloom 3)* [S01, Chương 2, Module 2.3]
6. Dự đoán kết quả của hàm `kiem_tra_json` (Ví dụ 3) với đầu vào `{"ten_san_pham": "Sổ", "gia_vnd": 12000}` (thiếu khóa `con_hang`). Viết thông báo lỗi và giải thích vì sao lỗi này thuộc loại cấu trúc chứ không phải cú pháp. *(CLO3 · Bloom 3)* [S01, Chương 2, Bài thực hành]
7. Hai nhóm sinh viên cùng thiết kế prompt trích xuất JSON. Nhóm A có kiểm tra bằng code và nhóm B chỉ đọc bằng mắt. Phân tích ba rủi ro của nhóm B khi đưa hệ thống vào thực tế và đề xuất cách giảm từng rủi ro. *(CLO3 · Bloom 4)* [S01, Chương 2, Module 2.3]
8. Vì sao khóa API không được ghi trực tiếp trong mã nguồn khi nộp bài? Nêu cách Ví dụ 5 xử lý vấn đề này. *(CLO3 · Bloom 2)* [W09][Đề cương, mục 9]

**Đáp án gợi ý (dành cho giảng viên):**
- Câu 4: tổng 4 × 9 = 36; còn lại 36 − 5 = 31. Bước cần kiểm tra kỹ nhất là bước nhân, vì đây là bước dễ bỏ qua khi chỉ ghi đáp số.
- Câu 6: thiếu khóa `con_hang` là lỗi cấu trúc: JSON vẫn đúng cú pháp, nhưng thiếu khóa bắt buộc. Thông báo: "Thiếu khóa: con_hang".
- Câu 7: rủi ro gồm đầu ra sai kiểu gây lỗi hệ thống, dữ liệu không đúng nguồn không bị phát hiện, và không có vòng sửa lỗi. Biện pháp: kiểm tra bằng code, so đối chiếu nguồn, và feedback loop.

## 8. Tài liệu tham khảo
- [S01] Giáo trình "Làm chủ AI từ cơ bản đến nâng cao", Chương 2, Module 2.3 (Prompt Engineering); Chương 1, Module 1.2; Chương 2, Bài thực hành và tiêu chí chấm điểm.
- [W09] "Migrate to the Google GenAI SDK", trang di trú của Google Gemini API. Đường dẫn trong registry là https://ai.google.dev/gemini-api/docs/migrate; khi mở ngày 2026-12-17, trang chuyển hướng sang https://aistudio.google.com/docs/migrate (truy cập 2026-12-17).
- Xem Tuần 4 cho Softmax; Tuần 5 cho token và self-attention; Tuần 7 cho tham số giải mã và `generate()`; Tuần 13 cho Function Calling và ReAct; Tuần 14 cho Guardrails và prompt injection.

## 9. Kế hoạch lên lớp

Chuẩn bị của sinh viên (lớp học đảo ngược, theo đề cương tuần 6): đọc Module 2.3 của S01 và mục 3.1–3.2 của bài giảng này trước buổi học.

Buổi lý thuyết (100 phút). Trên lớp dạy mục 3.1–3.4 và Ví dụ 1–3. Ví dụ 4 thảo luận 5 phút. Ví dụ 5 demo trên máy giảng viên nếu có khóa API; nếu không, dùng `mock_llm` cục bộ. Mục 3.3 (ToT, ReAct) chỉ nêu khái niệm.

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–8 | Câu hỏi mở đầu: cùng một câu hỏi, hai prompt khác nhau cho hai kết quả khác nhau; vì sao? (nối với Tuần 5) | Trả lời miệng 2–3 ý | CLO3 |
| 8–25 | Prompt 4 thành phần (mục 3.1); Ví dụ 1: biến prompt mơ hồ thành prompt chuẩn | Viết lại prompt của Ví dụ 1 theo 4 thành phần trên bảng | CLO3 |
| 25–45 | Few-shot và CoT (mục 3.2); Ví dụ 2 đọc từng bước trên bảng | Đối chiếu hai bước tính với đáp số 21; nêu vì sao few-shot cần ví dụ mẫu | CLO3 |
| 45–60 | ToT và ReAct ở mức khái niệm (mục 3.3) | Ghi sự khác nhau giữa CoT và ToT | CLO3 |
| 60–80 | Prompt chaining và feedback loop (mục 3.4); Ví dụ 3: dự đoán ba kết quả của hàm kiểm tra JSON | Dự đoán kết quả A, B, C trước khi chạy; so với kết quả | CLO3 |
| 80–90 | Ví dụ 4 (bối cảnh ngân hàng giả lập) thảo luận 5 phút; giới thiệu cài đặt `google-genai` (mục 3.5) | Thảo luận nhóm 2 phút: lớp kiểm tra nào bắt lỗi nào | CLO3 |
| 90–100 | Tóm tắt mục 6; giao bài thực hành và câu hỏi 3, 6 làm trước buổi thực hành | Ghi câu hỏi cần hỏi khi làm lab | CLO3 |

**Tự học (ngoài 100 phút trên lớp):** đọc Module 2.3 của S01 để nắm các mẫu thiết kế; thử viết lại một prompt cá nhân theo 4 thành phần.

**Buổi thực hành (100 phút):** theo đề cương, sinh viên làm theo cặp thiết kế chuỗi 3 prompt trích xuất JSON, bài thực hành dự kiến LAB-06 (chưa biên soạn; đề bài do `lab-designer` biên soạn). Hoạt động thực hành ở mức Bloom 3 thuộc LAB-06 và là phần đánh giá chính của CLO3 tuần này.

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–10 | Hướng dẫn môi trường (Python, `google-genai` hoặc `mock_llm`); không đưa khóa API vào mã nguồn | Cài đặt và chạy đoạn kiểm tra mẫu | CLO3 |
| 10–40 | Hướng dẫn thiết kế chuỗi 3 prompt: đầu vào, đầu ra JSON, điểm kiểm tra | Thiết kế chuỗi 3 prompt theo cặp | CLO3 |
| 40–70 | Hướng dẫn hàm kiểm tra JSON và vòng phản hồi | Viết hàm kiểm tra; thử với đầu vào đúng và sai | CLO3 |
| 70–90 | Hỗ trợ gỡ lỗi; nhắc ghi kết quả từng bước vào notebook | Hoàn thiện chuỗi và ghi kết quả | CLO3 |
| 90–100 | Nhận xét lỗi thường gặp; nhắc nộp notebook | Viết 5–8 dòng giải thích vì sao prompt cuối tốt hơn prompt đầu | CLO3 |

Ghi chú: 100 phút lý thuyết + 100 phút thực hành = 2 giờ + 2 giờ, khớp đề cương tuần 6 (2 LT + 2 TH) [Đề cương, mục 5]. Đề cương ghi khóa API cho lab tuần 6 chưa có tài liệu xác nhận; A2 không phụ thuộc khóa API nhờ `mock_llm` cục bộ [Đề cương, mục 10, điểm cần xác nhận]. Nội dung NotebookLM cho chủ đề này chưa được lấy (xem mục 10).

## 10. Việc còn lại trước khi chốt bài
- Lấy N.. từ NotebookLM cho chủ đề `prompt-engineering` (Giai đoạn 2 trong `prompts/notebooklm-manual.md`) để bổ sung lỗi thường gặp và ví dụ có số trang. Hiện MCP NotebookLM chưa xác thực.
- Bổ sung nguồn cho ToT (mục 3.3) và cho lỗi JSON (mục 5).
- Chạy thử Ví dụ 5 khi có khóa API hoặc `mock_llm`; đối chiếu dòng import `types` với [W09].
