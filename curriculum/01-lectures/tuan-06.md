---
id: LEC-06
week: 6
title: "Bài giảng tuần 6: Prompt Engineering và đầu ra có cấu trúc"
clos: [CLO3]
duration: "LT 2 tiết (100 phút) + TH 2 tiết (100 phút); 1 tiết = 50 phút (GV xác nhận 2026-12-17)"
sources: [S01, W09, W43, W44]
---

# Tuần 6 — Prompt Engineering và đầu ra có cấu trúc

Ghi chú: tuần 5 đã giải thích cách mô hình đọc văn bản (token, embedding, self-attention) (xem Tuần 5). Tuần này dùng kiến thức đó để viết câu lệnh (prompt) điều khiển mô hình: cấu trúc một prompt, các mẫu thiết kế (few-shot, CoT, ToT, ReAct), chuỗi prompt (prompt chaining) và cách lấy đầu ra JSON rồi kiểm tra bằng Python. Các tham số giải mã (temperature, top-k, top-p, beam search) và hàm `generate()` thuộc tuần 7; tuần này chỉ dùng `temperature` như một tham số cấu hình khi gọi API. CLO3 được đánh giá đủ sau tuần 6–7, vì phần tham số giải mã nằm ở tuần 7. Theo quyết định giảng viên (2026-12-18), tuần này không yêu cầu sinh viên gọi LLM thật; nhánh gọi Gemini trong mục 3.5 và Ví dụ 5 chỉ là demo của giảng viên.

Quy ước trích dẫn: `[S01, Chương 2, Module 2.3]` trỏ tới giáo trình S01. Bản Markdown của S01 không có số trang, nên trích theo chương và module. Chi tiết về SDK `google-genai` trích từ trang di trú chính thức [W43] (đã mở ngày 2026-12-17); mục 3.5 nêu rõ phần nào đã đối chiếu và phần nào còn cần kiểm chứng. Các ví dụ có ghi "giả lập" dùng dữ liệu do giảng viên tạo, không phải dữ liệu thật.

## 1. Mục tiêu bài học
Sau buổi học, sinh viên có thể:
- Viết một prompt đủ 4 thành phần Goal, Context/Role, Input, Output format cho một tác vụ cho trước, và giải thích vai trò từng thành phần [S01, Chương 2, Module 2.3] — *CLO3, Bloom 3*
- Giải thích khác biệt giữa few-shot và zero-shot, rồi áp dụng Chain-of-Thought (CoT) để yêu cầu mô hình trình bày các bước suy luận trung gian [S01, Chương 2, Module 2.3] — *CLO3, Bloom 3*
- Chạy chuỗi prompt cố định gồm ba bước (prompt chaining), trong đó đầu ra bước trước là đầu vào bước sau; đọc thông báo lỗi, xác định được bước gây lỗi và bước nhận thông báo đó, và nêu điểm đặt vòng phản hồi (feedback loop) kiểm tra chất lượng [S01, Chương 2, Module 2.3] — *CLO3, Bloom 2*
- Sử dụng và giải thích hàm Python kiểm tra một chuỗi đầu ra có phải JSON hợp lệ và đúng kiểu dữ liệu hay không; dự đoán được lỗi xảy ra ở đâu với đầu vào mới [S01, Chương 2, Bài thực hành] — *CLO3, Bloom 3*
- Gọi hàm `mock_llm(prompt)` với một prompt đã khai báo trong `MAU`, kiểm tra đầu ra bằng hàm kiểm tra JSON ở trên; nêu (không bắt buộc chạy) cách SDK `google-genai` gọi mô hình thật ở mức minh họa của giảng viên [W43] — *CLO3, Bloom 2*
- Nhận diện ToT và ReAct ở mức khái niệm, nêu được mỗi kỹ thuật khác CoT ở đâu [S01, Chương 2, Module 2.3] — *CLO3, Bloom 2*

## 2. Kiến thức tiên quyết
- Token, embedding và cơ chế self-attention cho biết mô hình xử lý văn bản đầu vào như thế nào (xem Tuần 5, mục 3.1–3.3) [S01, Chương 2, Module 2.2].
- Hàm Softmax, được giáo trình giới thiệu như một hàm kích hoạt [S01, Chương 2, Module 2.1]; Softmax trong mô hình ngôn ngữ được dùng ở Tuần 7 (logits).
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
**Few-shot prompting** cung cấp một vài cặp ví dụ đầu vào – đầu ra mẫu để định hướng chuẩn xác phong cách và logic phản hồi của mô hình [S01, Chương 2, Module 2.3]. Prompt không có ví dụ nào được gọi là zero-shot prompting [S01, Chương 2, Câu hỏi ôn tập]. Giáo trình không đưa số lượng ví dụ tối ưu; sinh viên thử nghiệm và ghi kết quả.

**Chain-of-Thought (CoT)** yêu cầu mô hình phân rã và trình bày từng bước suy luận trung gian trước khi chốt kết quả [S01, Chương 2, Module 2.3]. Trong bài thực hành của chương 2, đề chấm điểm ghi rằng áp dụng đúng Few-shot và CoT giúp cải thiện rõ rệt chất lượng lập luận [S01, Chương 2, Bài thực hành, tiêu chí 2].

### 3.3 Tree of Thoughts (ToT) và ReAct: khái niệm
- **Tree of Thoughts (ToT):** giáo trình mô tả ToT là kỹ thuật yêu cầu mô hình đánh giá nhiều nhánh giải pháp trước khi chốt kết quả [S01, Chương 2, Module 2.3]. Giáo trình không so sánh trực tiếp ToT với CoT; cách phân biệt "CoT theo một chuỗi, ToT xét nhiều nhánh" trong bài này là cách hiểu khái niệm của người biên soạn. Chi tiết thuật toán tìm kiếm trên cây suy nghĩ chưa có trong nguồn đã đăng ký nên không được trình bày như kiến thức đã kiểm chứng: [Cần bổ sung tài liệu: bài báo hoặc tài liệu gốc về Tree of Thoughts]. Mục này chỉ nêu khái niệm, không kiểm tra chi tiết thuật toán (quyết định giảng viên, 2026-12-17; lý do: học phần chưa đăng ký nguồn gốc về ToT, không suy diễn thuật toán từ tên gọi).
- **ReAct (Reason + Act):** kết hợp lập luận logic với hành động truy xuất thông tin bên ngoài [S01, Chương 2, Module 2.3]. Ở tuần này chỉ nêu khái niệm; cơ chế gọi công cụ (Function Calling) được dạy ở tuần 13 (xem Tuần 13, chưa biên soạn).

### 3.4 Prompt Chaining và feedback loop
**Prompt chaining** kết nối đầu ra của prompt bước trước làm đầu vào cho prompt bước sau, kèm vòng lặp phản hồi kiểm tra chất lượng (feedback loop) [S01, Chương 2, Module 2.3]. Mỗi bước nên có một việc duy nhất; bước cuối thường là kiểm tra đầu ra bằng code, không phải bằng mắt.

Khi đầu ra là JSON, kiểm tra bằng Python gồm 3 bước: (1) `json.loads` xem chuỗi có parse được không; (2) kiểm tra gốc là object và có đủ khóa; (3) kiểm tra kiểu dữ liệu của từng khóa theo một schema cho trước. Đề chấm điểm yêu cầu JSON hợp lệ 100%, parse được bằng code Python không lỗi cú pháp [S01, Chương 2, Bài thực hành, tiêu chí 3].

### 3.5 Gọi LLM bằng SDK google-genai, và hàm mock_llm

**Quyết định về API của học phần.** Tuần này chỉ dạy một API là `generate_content`, theo trang di trú chính thức [W43]. Trang bắt đầu nhanh [W44] (mở 2026-12-17) hiện giới thiệu Interactions API (`client.interactions.create`, `output_text`); bài này không dạy hai API song song, nên sinh viên không cần học Interactions API ở tuần này.

**Cài đặt và gọi API (demo của giảng viên).** Trang di trú khuyến nghị mạnh chuyển từ thư viện cũ sang `google-genai` [W09; W43]. Các bước theo trang này:
- Cài đặt: `pip install -U -q "google-genai"` [W43].
- Khởi tạo: `from google import genai` rồi `client = genai.Client()`. SDK đọc khóa từ biến môi trường `GEMINI_API_KEY`; khóa được đặt ở shell bằng `export GEMINI_API_KEY="..."`, không ghi trong mã nguồn [W43].
- Gọi mô hình: `client.models.generate_content(model=..., contents=..., config=...)`; cấu hình đặt bằng `types.GenerateContentConfig(temperature=..., response_mime_type="application/json")` [W43].
- Đọc kết quả: `response.text` [W43].
- Tên mô hình: trang W43 không ghi tên mô hình cố định để dùng. Bài đọc tên từ biến môi trường `GEMINI_MODEL` và chưa có giá trị khuyến nghị đã xác nhận: [Cần bổ sung: tên mô hình hiện hành do giảng viên xác nhận, kèm ngày kiểm tra].

Chưa kiểm chứng đầy đủ:
- Dòng `from google.genai import types` chỉ nằm trong nhánh demo của giảng viên (Ví dụ 5, không chạy trong bài tập). W43 mô tả `types.GenerateContentConfig` nhưng không trích dòng import này; giảng viên kiểm tra dòng import khi chạy demo.

**Hàm `mock_llm` (dùng cho bài tập và buổi thực hành).** Đây là bản cài đặt cục bộ, không gọi mạng và không cần khóa API. Đây là công cụ duy nhất sinh viên dùng trong tuần này. Tệp: `curriculum/01-lectures/code/tuan-06/mock_llm.py`; sinh viên nhận tệp này. Giao diện (đặc tả công khai, giữ ổn định):
- Tên và chữ ký: `mock_llm(prompt: str) -> str`.
- Đầu vào `prompt`: chuỗi prompt đã ghép đầy đủ (gồm chỉ dẫn và dữ liệu đầu vào).
- Đầu ra: chuỗi văn bản, tương đương trường `text` của một LLM. Với các prompt mẫu, đầu ra là chuỗi JSON; riêng `PROMPT_BUOC_1` cố ý trả JSON bọc trong khối markdown.
- Cấu trúc: dict `MAU` ánh xạ từng prompt mẫu sang đầu ra đã khai báo.
- Tính xác định: cùng một prompt luôn cho cùng một đầu ra.
- Prompt không khớp từng ký tự với mẫu: hàm không ném lỗi mà trả chuỗi bắt đầu bằng `[mock_llm]`, không phải JSON. Vì vậy hàm kiểm tra JSON báo lỗi cú pháp; sinh viên in chuỗi này ra để đọc thông báo đầy đủ.
- Các mẫu được hỗ trợ (khai báo trong `MAU`, mô tả chi tiết trong docstring của tệp):
  - `PROMPT_GIAO_DICH`: JSON đúng, dùng cho Ví dụ 5 và thử đầu vào đúng.
  - `PROMPT_GIAO_DICH_SAI` (số tiền là chuỗi, lỗi kiểu) và `PROMPT_GIAO_DICH_THIEU_KHOA` (thiếu khóa `noi_dung`, lỗi cấu trúc): dùng để thử hàm kiểm tra.
  - Chuỗi 3 bước cố định, mỗi bước có một lỗi có chủ đích: `PROMPT_BUOC_1` (trích xuất; JSON bọc khối markdown, lỗi cú pháp), `PROMPT_BUOC_2` (nhận thông báo lỗi của bước 1; `so_tien_vnd` là chuỗi, lỗi kiểu), `PROMPT_BUOC_3` (nhận thông báo lỗi của bước 2; JSON đúng).
- Sinh viên dùng đúng các chuỗi này, không sửa nội dung prompt. Muốn thêm mẫu, giảng viên sửa `MAU` trong tệp.

**Giới hạn của `mock_llm`:** tệp chỉ phục vụ các chuỗi khai báo trong `MAU`. Tệp không nhận prompt tự viết: mọi prompt không khớp từng ký tự với một khóa trong `MAU` đều trả chuỗi `[mock_llm]`. Vì vậy tuần này sinh viên không thiết kế prompt mới để chạy với `mock_llm`; prompt tự viết chỉ viết trên giấy (Câu 3, Câu 5 mục 7). Tệp `mock_llm` của đề thi A2 (tuần 8) là tệp riêng, không phải tệp này.

Khóa API không đưa vào mã nguồn hay kho công khai [Đề cương học phần, mục 9]. Ví dụ 5 gọi `mock_llm` trực tiếp. Nhánh gọi Gemini trong Ví dụ 5 là demo của giảng viên, không phải bài tập của sinh viên.

## 4. Ví dụ minh họa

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

**Đáp số chuẩn (để người soạn đối chiếu, không đưa vào đề):** tổng = 3 × 12 = 36; còn lại = 36 − 15 = 21.

**Kết quả mong đợi:** mô hình trình bày hai bước (3 × 12 = 36, 36 − 15 = 21) và kết luận 21 cây. Nếu mô hình chỉ ghi "21" thì prompt chưa đủ ràng buộc CoT.

**Nhận xét:** Few-shot định hướng định dạng và cách lập luận, còn CoT làm các bước trung gian hiện ra để sinh viên kiểm tra. Hai kỹ thuật thường dùng cùng nhau, như trong đề chấm điểm chương 2 [S01, Chương 2, Bài thực hành, tiêu chí 2].

### Ví dụ 3 — Kiểm tra đầu ra JSON bằng Python (CLO3 · Bloom 3)
**Đề:** Hàm `kiem_tra_json(chuoi, schema)` nhận một chuỗi và một schema (dict ánh xạ tên khóa sang kiểu bắt buộc). Nếu hợp lệ, hàm trả về dict. Dự đoán kết quả với ba đầu vào sau, khi gọi với `SCHEMA_SAN_PHAM`.

```python
import json

SCHEMA_SAN_PHAM = {"ten_san_pham": str, "gia_vnd": int, "con_hang": bool}

def kiem_tra_json(chuoi: str, schema: dict) -> dict:
    try:
        du_lieu = json.loads(chuoi)
    except json.JSONDecodeError as e:
        raise ValueError(f"Không phải JSON hợp lệ: {e}") from e
    if not isinstance(du_lieu, dict):
        raise ValueError("Gốc JSON phải là object")
    for khoa, kieu in schema.items():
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
- Đầu vào A: `{"ten_san_pham": "Bút bi", "gia_vnd": 5000, "con_hang": true}`. Parse được, là dict, đủ 3 khóa, đúng kiểu. Kết quả: trả về dict `{'ten_san_pham': 'Bút bi', 'gia_vnd': 5000, 'con_hang': True}`.
- Đầu vào B: `{"ten_san_pham": "Vở", "gia_vnd": "5000", "con_hang": true}`. Giá là chuỗi "5000" chứ không phải số nguyên. Kết quả: `ValueError: Sai kiểu tại gia_vnd`.
- Đầu vào C: mô hình bọc object JSON trong khối markdown (có dòng mở đầu gồm tên ngôn ngữ json và dòng đóng bằng ba dấu backtick). `json.loads` không parse được vì ký tự backtick đứng ở đầu chuỗi. Kết quả: `ValueError: Không phải JSON hợp lệ: Expecting value: line 1 column 1 (char 0)`.

**Nhận xét:** Hàm phân biệt được ba loại lỗi: lỗi cú pháp, lỗi cấu trúc và lỗi kiểu. Khi đầu ra không đạt, thông báo lỗi trở thành feedback để đưa vào prompt ở bước sau, đúng với vòng phản hồi của prompt chaining [S01, Chương 2, Module 2.3]. Ví dụ C cho thấy vì sao cần xử lý phần văn bản bao quanh JSON; trong tuần này chỉ nêu khái niệm, cách xử lý không thuộc phạm vi bài.

### Ví dụ 4 — Phân tích chuỗi trích xuất giao dịch, bối cảnh Việt Nam giả lập (CLO3 · Bloom 3)
**Bối cảnh:** Một phòng vận hành của ngân hàng muốn tự động đưa thông báo giao dịch (dữ liệu giả lập, không có thông tin thật) vào hệ thống kế toán. Thông báo mẫu: "Thông báo: Quý khách nhận được 1.250.000 VND lúc 09:30, nội dung: thanh toán học phí."

**Chuỗi 2 bước đã cho (không yêu cầu sinh viên thiết kế prompt mới):**
- Bước 1 (trích xuất): prompt `PROMPT_GIAO_DICH` yêu cầu JSON với các khóa `so_tien_vnd` (số nguyên), `thoi_gian`, `noi_dung`.
- Bước 2 (kiểm tra): hàm `kiem_tra_json` (Ví dụ 3) với schema `SCHEMA_GIAO_DICH` (định nghĩa ở Ví dụ 5). Nếu lỗi, ghi thông báo lỗi và đưa thông báo đó vào prompt bước sau (feedback loop).

**Phân tích:**
- Trường hợp đạt: đầu ra `{"so_tien_vnd": 1250000, "thoi_gian": "09:30", "noi_dung": "thanh toán học phí"}` (đầu ra của `PROMPT_GIAO_DICH`) đi qua kiểm tra.
- Trường hợp lỗi (đầu ra của `PROMPT_GIAO_DICH_SAI`, số tiền là chuỗi `"1250000"`): bị chặn ở bước 2 với `ValueError: Sai kiểu tại so_tien_vnd`, vì giá trị là chuỗi chứ không phải số nguyên. Thông báo này là feedback để sửa ở bước sau.

**Nhận xét:** Ràng buộc kiểu trong prompt và kiểm tra bằng code là hai lớp bảo vệ khác nhau. Prompt cố gắng làm đúng ngay từ đầu; code bắt lỗi khi mô hình vẫn sai. Tình huống này cũng là nền cho kiến trúc an toàn ở tuần 14 (Guardrails, xem Tuần 14, chưa biên soạn). Lưu ý: nội dung giao dịch thật không được đưa vào prompt gửi dịch vụ bên ngoài [Đề cương học phần, mục 9].

### Ví dụ 5 — Gọi LLM giả lập và kiểm tra đầu ra bằng kiem_tra_json (CLO3 · Bloom 3)
**Đề:** Từ Ví dụ 4, lấy đầu ra của mô hình cho thông báo giao dịch rồi kiểm tra bằng `kiem_tra_json` với schema giao dịch. Bài tập dùng `mock_llm` từ tệp `curriculum/01-lectures/code/tuan-06/mock_llm.py` (không cần khóa API). Dự đoán trước kết quả khi chạy.

Đặt tệp `mock_llm.py` cùng thư mục với đoạn mã dưới đây, rồi chạy `python` trên tệp chứa đoạn mã.

```python
import json

from mock_llm import mock_llm  # tệp curriculum/01-lectures/code/tuan-06/mock_llm.py, cùng thư mục

SCHEMA_GIAO_DICH = {"so_tien_vnd": int, "thoi_gian": str, "noi_dung": str}

PROMPT = (
    "Bạn là trợ lý kế toán. Chỉ dùng thông tin trong thông báo dưới đây.\n"
    "Trả về JSON với các khóa: so_tien_vnd (số nguyên), thoi_gian, noi_dung.\n"
    "Thông báo: Quý khách nhận được 1.250.000 VND lúc 09:30, nội dung: thanh toán học phí."
)

def kiem_tra_json(chuoi: str, schema: dict) -> dict:
    try:
        du_lieu = json.loads(chuoi)
    except json.JSONDecodeError as e:
        raise ValueError(f"Không phải JSON hợp lệ: {e}") from e
    if not isinstance(du_lieu, dict):
        raise ValueError("Gốc JSON phải là object")
    for khoa, kieu in schema.items():
        if khoa not in du_lieu:
            raise ValueError(f"Thiếu khóa: {khoa}")
        gia_tri = du_lieu[khoa]
        # bool là lớp con của int trong Python, nên loại riêng trước khi kiểm tra int
        if kieu is int and isinstance(gia_tri, bool):
            raise ValueError(f"Sai kiểu tại {khoa}")
        if not isinstance(gia_tri, kieu):
            raise ValueError(f"Sai kiểu tại {khoa}")
    return du_lieu

du_lieu = kiem_tra_json(mock_llm(PROMPT), SCHEMA_GIAO_DICH)
print(du_lieu)
```

**Nhánh demo của giảng viên (KHÔNG phải bài tập, không chạy trong buổi thực hành):** chỉ dùng khi giảng viên có `GEMINI_API_KEY` và `GEMINI_MODEL`. Đoạn này nối tiếp đoạn trên trong cùng tệp demo; sinh viên không cần cài SDK để làm bài.

```python
import os

from google import genai
from google.genai import types  # nhánh demo: GV kiểm tra dòng import khi chạy demo (xem mục 3.5)

def goi_gemini_demo(prompt: str) -> str:
    if not os.environ.get("GEMINI_API_KEY"):
        raise RuntimeError("Thiếu GEMINI_API_KEY: nhánh này chỉ dành cho demo của giảng viên")
    ten_mo_hinh = os.environ.get("GEMINI_MODEL")  # [Cần bổ sung: tên mô hình]
    if not ten_mo_hinh:
        raise RuntimeError("Thiếu GEMINI_MODEL: đặt tên mô hình trước khi chạy demo")
    client = genai.Client()  # đọc GEMINI_API_KEY từ môi trường [W43]
    phan_hoi = client.models.generate_content(
        model=ten_mo_hinh,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.0,
            response_mime_type="application/json",
        ),
    )
    return phan_hoi.text

# Demo của giảng viên (không chạy trong bài tập; cần kiem_tra_json và SCHEMA_GIAO_DICH từ đoạn trên):
# du_lieu = kiem_tra_json(goi_gemini_demo(PROMPT), SCHEMA_GIAO_DICH)
```

**Lời giải (đọc từng bước):**
1. `mock_llm(PROMPT)` tra `PROMPT` trong dict `MAU` của tệp `mock_llm.py` và trả về chuỗi `{"so_tien_vnd": 1250000, "thoi_gian": "09:30", "noi_dung": "thanh toán học phí"}`. Nếu sinh viên sửa dù chỉ một ký tự của `PROMPT`, hàm trả chuỗi bắt đầu bằng `[mock_llm] Không có mẫu cho prompt này...` (không ném lỗi); chuỗi đó không phải JSON nên bước 2 sẽ báo lỗi cú pháp. Đây là hành vi có chủ đích, để sinh viên thấy vì sao prompt phải khớp đúng từng ký tự.
2. `kiem_tra_json` đọc chuỗi bằng `json.loads`, xác nhận gốc là object, đủ ba khóa trong `SCHEMA_GIAO_DICH`, và `so_tien_vnd` là số nguyên (không phải `bool`). Không có lỗi.
3. Kết quả in ra: `{'so_tien_vnd': 1250000, 'thoi_gian': '09:30', 'noi_dung': 'thanh toán học phí'}`.
4. Nhánh demo của giảng viên (không chạy trong bài tập): `goi_gemini_demo` đọc khóa từ môi trường, lấy tên mô hình từ `GEMINI_MODEL`, rồi gọi `generate_content` [W43]; `response.text` là chuỗi đưa vào `kiem_tra_json`. Nếu mô hình trả `"so_tien_vnd": "1250000"` (chuỗi), hàm ném `ValueError: Sai kiểu tại so_tien_vnd`, và thông báo này thành feedback.

**Nhận xét:** `response_mime_type="application/json"` giảm lỗi cú pháp nhưng không thay thế bước kiểm tra bằng code; tài liệu không bảo đảm mọi phản hồi đều đúng cấu trúc. Phần cấu hình tham số giải mã sâu hơn được dạy ở tuần 7 (xem Tuần 7).

## 5. Lỗi thường gặp và hiểu lầm

| Hiểu lầm | Thực tế | Cách nhận biết (nguồn) |
|---|---|---|
| Prompt càng dài càng tốt | Prompt nên bắt đầu đơn giản và có ràng buộc rõ; mỗi thành phần phải có lý do | Thử bỏ từng thành phần và xem đầu ra đổi thế nào ([S01, Chương 2, Module 2.3]) |
| Viết ràng buộc bằng phủ định là đủ | Giáo trình ưu tiên câu khẳng định; "đừng bịa" ít rõ ràng hơn "chỉ dùng thông tin trong đoạn văn" | So sánh hai phiên bản prompt trên cùng dữ liệu ([S01, Chương 2, Module 2.3]) |
| Few-shot luôn cho kết quả tốt hơn zero-shot | Few-shot định hướng định dạng và logic ([S01, Chương 2, Module 2.3]); so sánh hiệu quả với zero-shot là việc sinh viên tự thử và ghi lại (mục 3.2) | Đối chiếu đầu ra có và không có ví dụ trên cùng một bài toán |
| CoT là bật "suy nghĩ" của mô hình, không cần kiểm tra | CoT làm bước trung gian hiện ra để kiểm tra, không đảm bảo đáp số đúng | Đối chiếu từng bước với đáp số tính tay (Ví dụ 2) |
| JSON mô hình trả về luôn parse được | Đầu ra cần `json.loads` và kiểm tra khóa, kiểu trước khi dùng | Chạy Ví dụ 3 với đầu vào lỗi (Ví dụ 3, đầu vào B và C) ([S01, Chương 2, Bài thực hành]) |
| ToT và CoT giống nhau | Giáo trình mô tả CoT trình bày bước trung gian, ToT đánh giá nhiều nhánh; cách phân biệt chi tiết cần nguồn bổ sung | [S01, Chương 2, Module 2.3]; chi tiết ToT ở mục 3.3 (chỉ nêu khái niệm) |
| Dùng gói `google-generativeai` là đủ | Trang di trú khuyến nghị mạnh chuyển sang `google-genai` | [W09; W43] |

[Cần bổ sung tài liệu: lỗi phổ biến khi LLM trả JSON kèm văn bản thừa hoặc khối markdown bao quanh. Chưa đưa vào bảng vì học phần chưa có nguồn xác minh cho lỗi này. Theo quyết định giảng viên (2026-12-17), mục này chỉ nêu khái niệm qua Ví dụ 3 (đầu vào C); sẽ bổ sung từ NotebookLM hoặc nguồn khác khi có.]

## 6. Tóm tắt
- Prompt chuẩn có 4 thành phần: Goal, Context/Role, Input, Output format; nguyên tắc là ràng buộc rõ và ưu tiên khẳng định [S01, Chương 2, Module 2.3].
- Few-shot cho ví dụ mẫu để định hướng định dạng và logic; CoT yêu cầu trình bày các bước trung gian [S01, Chương 2, Module 2.3].
- ToT đánh giá nhiều nhánh; ReAct kết hợp lập luận với hành động truy xuất thông tin [S01, Chương 2, Module 2.3].
- Prompt chaining nối đầu ra bước trước với đầu vào bước sau, có vòng phản hồi kiểm tra chất lượng [S01, Chương 2, Module 2.3].
- Đầu ra JSON được kiểm tra bằng `json.loads`, kiểm tra khóa và kiểu dữ liệu theo schema bằng Python [S01, Chương 2, Bài thực hành].
- Bài tập dùng `mock_llm(prompt) -> str` từ tệp học phần, không cần khóa API. Gọi Gemini bằng `google-genai` (`genai.Client()`, `generate_content`, `response.text`) chỉ là demo của giảng viên [W43].

## 7. Câu hỏi ôn tập
1. Nêu 4 thành phần của một prompt chuẩn và vai trò của từng thành phần. *(CLO3 · Bloom 2)* [S01, Chương 2, Module 2.3]
2. Phân biệt zero-shot và few-shot prompting. Nêu một tình huống mà few-shot hữu ích hơn. *(CLO3 · Bloom 2)* [S01, Chương 2, Module 2.3]
3. Viết lại prompt "Phân loại các phản hồi khách hàng này" thành prompt đủ 4 thành phần, với đầu ra là JSON có khóa `nhan` (tích cực, tiêu cực hoặc trung lập). Nêu ràng buộc khẳng định bạn đã dùng. *(CLO3 · Bloom 3)* [S01, Chương 2, Module 2.3]
4. Với bài toán "Một lớp có 4 tổ, mỗi tổ 9 học sinh, 5 học sinh nghỉ. Còn bao nhiêu học sinh?", viết prompt dùng CoT. Đáp số là bao nhiêu, và mỗi bước tính là phép tính nào? *(CLO3 · Bloom 3)* [S01, Chương 2, Module 2.3]
5. Trên giấy, viết prompt bước 1 đủ 4 thành phần (Goal, Context/Role, Input, Output format là JSON với ba khóa `so_tien_vnd` (số nguyên), `thoi_gian`, `noi_dung`) để trích xuất thông báo sau: "Quý khách nhận được 500.000 VND lúc 14:05, nội dung: trả tiền điện." Sau đó nêu: nếu đầu ra là JSON bọc trong khối markdown, `json.loads` báo thông báo lỗi nào; thông báo đó đi vào prompt bước 2 ở đâu; và điểm đặt vòng phản hồi nằm ở bước nào. *(CLO3 · Bloom 3)* [S01, Chương 2, Module 2.3]
6. Dự đoán kết quả của hàm `kiem_tra_json` (Ví dụ 3) khi gọi với `SCHEMA_SAN_PHAM` và đầu vào `{"ten_san_pham": "Sổ", "gia_vnd": 12000}` (thiếu khóa `con_hang`). Viết thông báo lỗi và giải thích vì sao lỗi này thuộc loại cấu trúc chứ không phải cú pháp. *(CLO3 · Bloom 3)* [S01, Chương 2, Bài thực hành]
7. Hai nhóm sinh viên cùng thiết kế prompt trích xuất JSON. Nhóm A có kiểm tra bằng code và nhóm B chỉ đọc bằng mắt. Phân tích ba rủi ro của nhóm B khi đưa hệ thống vào thực tế và đề xuất cách giảm từng rủi ro. *(CLO3 · Bloom 4)* [S01, Chương 2, Module 2.3]
8. Vì sao khóa API không được ghi trực tiếp trong mã nguồn khi nộp bài? Nêu cách Ví dụ 5 xử lý vấn đề này. *(CLO3 · Bloom 2)* [W43] (Đề cương học phần, mục 9)
9. Đọc hằng số `PROMPT_BUOC_1` trong `mock_llm.py` (không chạy mã). Dự đoán: đầu ra của `mock_llm(PROMPT_BUOC_1)` có dạng gì; khi đưa đầu ra đó vào `kiem_tra_json`, thông báo lỗi nào xuất hiện; và bước nào của chuỗi gây lỗi đầu tiên? *(CLO3 · Bloom 2)* [S01, Chương 2, Bài thực hành, tiêu chí 3]

**Đáp án gợi ý (dành cho giảng viên):**
- Câu 1: Goal là mục tiêu cần đạt; Context/Role là vai trò và bối cảnh cho mô hình; Input là dữ liệu đầu vào; Output format là định dạng đầu ra (JSON, Markdown hoặc bảng) để code kiểm tra được.
- Câu 2: Zero-shot không kèm ví dụ mẫu; few-shot kèm một vài cặp đầu vào – đầu ra. Few-shot hữu ích khi định dạng khó mô tả bằng lời, ví dụ nhãn phân loại theo quy ước riêng của doanh nghiệp.
- Câu 3: Mẫu đạt yêu cầu: Goal "phân loại cảm xúc từng phản hồi"; Context "bạn là nhân viên chăm sóc khách hàng"; Input "[PHẢN HỒI]"; Output JSON `{"nhan": ...}`. Ràng buộc khẳng định: "Chỉ chọn một trong ba nhãn: tích cực, tiêu cực, trung lập."
- Câu 4: tổng 4 × 9 = 36; còn lại 36 − 5 = 31. Hai bước tính: 4 × 9 = 36 (tổng số học sinh), rồi 36 − 5 = 31 (số học sinh còn lại).
- Câu 5: Mẫu đạt yêu cầu: Goal "trích xuất giao dịch để đưa vào kế toán"; Context "bạn là trợ lý kế toán, chỉ dùng thông tin trong thông báo"; Input "[THÔNG BÁO]"; Output "JSON với khóa so_tien_vnd (số nguyên), thoi_gian, noi_dung; không bọc khối markdown". Nếu JSON bọc markdown, `json.loads` báo `Expecting value: line 1 column 1 (char 0)` vì dấu backtick đứng đầu chuỗi. Thông báo này (qua `kiem_tra_json`) đi vào prompt bước 2 như phần thông báo lỗi; điểm đặt vòng phản hồi nằm giữa kiểm tra bằng code và prompt bước 2. Bước gây lỗi là bước 1.
- Câu 6: Kết quả: `ValueError: Thiếu khóa: con_hang`. Lỗi là cấu trúc vì JSON vẫn đúng cú pháp nhưng thiếu khóa bắt buộc.
- Câu 7: Rủi ro gồm đầu ra sai kiểu gây lỗi hệ thống, dữ liệu không đúng nguồn không bị phát hiện, và không có vòng sửa lỗi. Biện pháp: kiểm tra bằng code, đối chiếu nguồn, và feedback loop.
- Câu 8: Khóa API là thông tin bảo mật; nếu nằm trong mã nộp sẽ lộ khi chia sẻ bài. Bài tập không cần khóa (Ví dụ 5 gọi `mock_llm`); nhánh Gemini chỉ là demo của giảng viên, đọc khóa từ biến môi trường `GEMINI_API_KEY`.
- Câu 9: `PROMPT_BUOC_1` khớp mẫu nên `mock_llm` trả `JSON_BOC_MARKDOWN`, tức JSON bọc trong khối ```json ... ```. `kiem_tra_json` báo `ValueError: Không phải JSON hợp lệ: Expecting value: line 1 column 1 (char 0)`, vì ký tự backtick đứng đầu chuỗi. Bước 1 là bước gây lỗi đầu tiên; thông báo lỗi này đi vào prompt bước 2 (`PROMPT_BUOC_2`).

## 8. Tài liệu tham khảo
- [S01] Giáo trình "Làm chủ AI từ cơ bản đến nâng cao", Chương 2, Module 2.3 (Prompt Engineering); Chương 1, Module 1.2; Chương 2, Bài thực hành và tiêu chí chấm điểm.
- [W43] "Migrate to the Google GenAI SDK", trang di trú của Google Gemini API (aistudio.google.com/docs/migrate), mở ngày 2026-12-17. Đây là trang đã đối chiếu các lệnh `genai.Client()`, `generate_content`, `types.GenerateContentConfig`, `response_mime_type`, `response.text`, `GEMINI_API_KEY`.
- [W09] Cùng chủ đề, đăng ký ban đầu (đường dẫn ai.google.dev/gemini-api/docs/migrate, chuyển hướng sang trang của [W43]); chỉ dùng để trỏ đến trang di trú, các chi tiết SDK trích từ [W43].
- [W44] "Gemini API - Get started" (aistudio.google.com/docs/get-started), mở ngày 2026-12-17; dùng để ghi chú về Interactions API (không dạy trong tuần này).
- Tệp mã học phần `curriculum/01-lectures/code/tuan-06/mock_llm.py`: bản cài đặt cục bộ của `mock_llm` với chuỗi 3 bước và đầu ra lỗi có chủ đích, theo quyết định giảng viên ngày 2026-12-18 (giữ chuỗi cố định).
- Xem Tuần 4 cho Softmax; Tuần 5 cho token và self-attention; Tuần 7 cho tham số giải mã và `generate()`; Tuần 13 (chưa biên soạn) cho Function Calling và ReAct; Tuần 14 (chưa biên soạn) cho Guardrails và prompt injection.

## 9. Kế hoạch lên lớp

Chuẩn bị của sinh viên (đề cương tuần 6): chạy chuỗi 3 bước cố định (`PROMPT_BUOC_1`–`PROMPT_BUOC_3`), đọc thông báo lỗi của bước gây lỗi và ghi bước nào gây lỗi (bài tập về nhà cho buổi thực hành) [Đề cương học phần, mục 5]. Tuần 6 không có lớp học đảo ngược; đề cương chỉ áp dụng lớp đảo ngược cho tuần 4–5 (CLO1) [Đề cương học phần, mục 6]. Đọc Module 2.3 của S01 là gợi ý tự học, không tính vào kế hoạch lên lớp.

**Buổi lý thuyết (100 phút).** Dạy mục 3.1–3.4 và Ví dụ 1–4. Mục 3.5 và Ví dụ 5 được giới thiệu cuối buổi và thực hiện ở buổi thực hành. Mục 3.3 (ToT, ReAct) chỉ nêu khái niệm. Giảng viên đã cân nhắc và giữ thời lượng này (quyết định ngày 2026-12-17): Ví dụ 3 (dự đoán ba kết quả) chỉ có 20 phút cùng prompt chaining, nên sinh viên dự đoán trước khi chạy.

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–8 | Câu hỏi mở đầu: cùng một câu hỏi, hai prompt khác nhau cho hai kết quả khác nhau; vì sao? (nối với Tuần 5) | Trả lời miệng 2–3 ý | CLO3 |
| 8–25 | Prompt 4 thành phần (mục 3.1); Ví dụ 1: biến prompt mơ hồ thành prompt chuẩn | Viết lại prompt của Ví dụ 1 theo 4 thành phần trên bảng | CLO3 |
| 25–45 | Few-shot và CoT (mục 3.2); Ví dụ 2 đọc từng bước trên bảng | Đối chiếu hai bước tính với đáp số 21; nêu vì sao few-shot cần ví dụ mẫu | CLO3 |
| 45–58 | ToT và ReAct ở mức khái niệm (mục 3.3) | Ghi sự khác nhau giữa CoT và ToT theo cách hiểu của mình | CLO3 |
| 58–78 | Prompt chaining và feedback loop (mục 3.4); Ví dụ 3: dự đoán ba kết quả của hàm kiểm tra JSON | Dự đoán kết quả A, B, C trước khi chạy; so với kết quả | CLO3 |
| 78–90 | Ví dụ 4 (bối cảnh ngân hàng giả lập) thảo luận 5 phút; nhóm 2 phút: lớp kiểm tra nào bắt lỗi nào | Thảo luận nhóm 2 phút; nêu một lỗi mà code bắt được và prompt không ngăn được | CLO3 |
| 90–100 | Tóm tắt mục 6; giới thiệu mục 3.5 và Ví dụ 5 (thực hiện ở buổi TH); giao tệp `mock_llm.py`, bài thực hành, và câu hỏi 3, 5, 6, 9 làm trước buổi TH | Ghi câu hỏi cần hỏi khi làm thực hành | CLO3 |

**Buổi thực hành (100 phút).** Theo đề cương, sinh viên làm theo cặp. Sinh viên chạy chuỗi 3 bước cố định của `mock_llm` (`PROMPT_BUOC_1` đến `PROMPT_BUOC_3`), kiểm tra từng đầu ra bằng hàm kiểm tra JSON (Ví dụ 3, Ví dụ 5), đọc thông báo lỗi rồi đọc thông báo lỗi và xác định bước gây lỗi; prompt của bước kế tiếp đã viết sẵn và đã kèm thông báo lỗi của bước trước, sau đó thử đầu vào đúng và sai (`PROMPT_GIAO_DICH`, `PROMPT_GIAO_DICH_SAI`, `PROMPT_GIAO_DICH_THIEU_KHOA`). Không cần khóa API. Đây là hoạt động chạy, phân tích và xác định bước gây lỗi theo thông báo, không phải thiết kế prompt mới: `mock_llm` chỉ trả lời các prompt khai báo trong `MAU`. Mỗi bước của chuỗi có một lỗi có chủ đích: bước 1 bọc JSON trong markdown (lỗi cú pháp), bước 2 có số tiền dạng chuỗi (lỗi kiểu), bước 3 đúng. Sinh viên quan sát vòng phản hồi qua đầu ra từng bước: thông báo lỗi của bước trước đi vào prompt của bước sau. LAB-06 không phải điều kiện học trước (quyết định giảng viên, 2026-12-18): buổi này chỉ dùng các hằng số đã khai báo trong `MAU` và đề bài nằm trong mục này, không cần đề bài của LAB-06. Tuần này không yêu cầu sinh viên gọi LLM thật và không cần khóa API; nhánh Gemini chỉ là demo của giảng viên. Thao tác thực hành (chạy chuỗi, đọc thông báo lỗi, xác định bước gây lỗi) đo CLO3 ở Bloom 2 và được Câu 9 đo ở dạng dự đoán trên giấy. Bloom 3 của CLO3 tuần này được đo bằng Câu 3, Câu 5 (viết prompt trên giấy) và Câu 6 (dự đoán kết quả kiểm tra), không bằng thao tác chạy chuỗi. A2 Phần 3 (tuần 8, Bloom 3) có một hoạt động bổ sung là viết thêm hàm kiểm tra cho đầu ra lỗi của đề; hoạt động này thuộc đề thi và không được luyện trong buổi tuần 6 (xem Tuần 8). [Cần giảng viên quyết: A2 Phần 3 (viết hàm kiểm tra bổ sung, Bloom 3) được luyện trong buổi TH tuần 6 (phải thêm mẫu lỗi vào `MAU`) hay bỏ khỏi A2 (đề cương dòng 131, `clo.json` dòng 64)?]

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–10 | Hướng dẫn môi trường Python; sinh viên đã nhận `mock_llm.py` từ buổi lý thuyết, đặt cùng thư mục với mã Ví dụ 5; không đưa khóa API vào mã nguồn; nhánh Gemini chỉ để giảng viên demo | Chạy Ví dụ 5 và so kết quả với mục 4; in thử một prompt không khớp để đọc thông báo `[mock_llm]` | CLO3 |
| 10–40 | Hướng dẫn chạy chuỗi 3 bước cố định (`PROMPT_BUOC_1`–`3`): đầu vào, đầu ra từng bước, điểm kiểm tra | Chạy bước 1 theo cặp; kiểm tra đầu ra bằng hàm kiểm tra JSON và ghi lỗi (bọc markdown) | CLO3 |
| 40–70 | Hướng dẫn vòng phản hồi: chuyển sang `PROMPT_BUOC_2` (đã kèm thông báo lỗi của bước 1) và `PROMPT_BUOC_3` (đã kèm thông báo lỗi của bước 2); hướng dẫn thử đầu vào đúng và sai | Chạy bước 2 và 3, kiểm tra JSON bằng hàm kiểm tra (không có vòng lặp sửa); thử `PROMPT_GIAO_DICH`, `PROMPT_GIAO_DICH_SAI`, `PROMPT_GIAO_DICH_THIEU_KHOA` và ghi loại lỗi báo về | CLO3 |
| 70–90 | Hỗ trợ gỡ lỗi; nhắc ghi kết quả từng bước vào notebook | Hoàn tất chuỗi 3 bước và ghi kết quả từng bước | CLO3 |
| 90–100 | Nhận xét lỗi thường gặp; nhắc nộp notebook | Viết 5–8 dòng: vì sao bước 3 cho JSON đúng, và thông báo lỗi nào ở bước 2 đã đi vào prompt bước 3 | CLO3 |

Ghi chú: 100 phút lý thuyết + 100 phút thực hành = 2 tiết + 2 tiết, khớp đề cương tuần 6 (2 LT + 2 TH) [Đề cương học phần, mục 5]. Quyết định giảng viên (2026-12-18): giữ chuỗi 3 bước cố định của `mock_llm` (khai báo sẵn trong `MAU`, có đầu ra lỗi có chủ đích); hoạt động thực hành là chạy, phân tích và sửa lỗi theo thông báo, không phải thiết kế prompt mới; nhánh gọi API là demo của giảng viên, không phải bài tập. Khóa API cho lớp chưa có tài liệu xác nhận [Đề cương học phần, mục 10, điểm 4]. Môi trường đã kiểm tra nhánh API: [Cần bổ sung: ghi máy và phiên bản SDK khi giảng viên chạy demo].
Hoạt động "nghiên cứu có căn cứ (NotebookLM)" ghi tùy chọn ở đề cương tuần 6 chưa được đưa vào buổi học này: [Cần giảng viên quyết: tổ chức hoạt động này hoặc bỏ khỏi đề cương].
