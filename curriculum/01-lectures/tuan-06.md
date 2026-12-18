---
id: LEC-06
week: 6
title: "Bài giảng tuần 6: Prompt Engineering và đầu ra có cấu trúc"
clos: [CLO3]
duration: "LT 2 giờ (100 phút) + TH 2 giờ (100 phút), quy ước 1 giờ = 1 tiết 50 phút"
sources: [S01, W09, W43, W44, W45, W46, W47, W48, W49, W50, W51, W52, W53]
---

# Tuần 6 — Prompt Engineering và đầu ra có cấu trúc

Ghi chú: tuần 5 đã giải thích LLM đọc văn bản qua token, embedding và self-attention, rồi được pre-training và fine-tuning/alignment để tuân theo chỉ dẫn (xem Tuần 5). Tuần này không đổi trọng số mô hình: sinh viên học cách điều khiển đầu ra của một LLM đã huấn luyện bằng cách viết prompt, xâu chuỗi nhiều prompt, ép đầu ra về JSON và kiểm tra JSON đó bằng Python. Tuần 7 sẽ dạy phần còn lại của CLO3: chiến lược giải mã và các tham số Temperature, Top-k, Top-p (xem Tuần 7).

Quy ước trích dẫn: `[S01, Chương 2, Module 2.3]` trỏ tới giáo trình S01 (bản Markdown không có số trang, nên trích theo chương và module). `[W09]` và `[W43]`–`[W53]` là tài liệu chính thức hoặc bài báo gốc, mở trang gốc qua WebFetch (W09 ngày 2026-12-15; W43–W53 ngày 2026-12-18; xem mục 8). Các phản ánh khách hàng, số liệu và "đầu ra mô hình" trong ví dụ có ghi "giả lập" là dữ liệu do giảng viên soạn, không phải kết quả gọi mô hình thật. Đoạn mã ở Ví dụ 2 và Ví dụ 3 đã được chạy thử ngoại tuyến (Python 3.13, Pydantic 2.13.5) với hàm `mock_llm`; kết quả in ra được chép nguyên văn.

## 1. Mục tiêu bài học
Sau buổi học, sinh viên có thể:
- Nhận diện và viết đủ 4 thành phần của một prompt (Mục tiêu, Ngữ cảnh/Vai trò, Dữ liệu đầu vào, Định dạng đầu ra) cho một tác vụ trích xuất thông tin [S01, Chương 2, Module 2.3][W45] — *CLO3, Bloom 3*
- Phân biệt zero-shot và few-shot, và bổ sung ví dụ few-shot có định dạng nhất quán vào một prompt cho trước [S01, Chương 2, Module 2.3][W45][W53] — *CLO3, Bloom 3*
- Giải thích ý tưởng của Chain-of-Thought (CoT), Tree of Thoughts (ToT) và ReAct, và viết một prompt CoT có phần đáp án tách riêng để mã Python lấy ra được [S01, Chương 2, Module 2.3][W48][W49][W50][W53] — *CLO3, Bloom 2 (ToT, ReAct) và Bloom 3 (CoT)*
- Thiết kế một chuỗi 3 prompt (prompt chaining) có vòng phản hồi (feedback loop) kiểm tra chất lượng đầu ra [S01, Chương 2, Module 2.3][W45][W53] — *CLO3, Bloom 3*
- Kiểm tra đầu ra JSON của LLM bằng Python theo ba tầng: cú pháp (`json.loads`), schema (Pydantic) và quy tắc nghiệp vụ [W43][W51][W52] — *CLO3, Bloom 3*
- Gọi LLM bằng SDK `google-genai`, có `system_instruction` và đầu ra có cấu trúc theo schema [W09][W43][W46][W47] — *CLO3, Bloom 3*

## 2. Kiến thức tiên quyết
- LLM sinh văn bản theo token; giai đoạn fine-tuning/alignment giúp mô hình tuân theo chỉ dẫn (xem Tuần 5, mục 3.4) [S01, Chương 2, Module 2.2].
- Python: `dict`, `list`, chuỗi nhiều dòng, khối `try/except`, biến môi trường (`os.environ`) — thuộc phần Python sinh viên tự học trước khi vào môn (đề cương, mục 5.1).
- Đọc ghi tệp và dữ liệu dạng bảng bằng Pandas (xem Tuần 2) — dùng khi chạy chuỗi prompt trên nhiều bản ghi ở buổi thực hành.
- Pydantic được dùng lại ở Tuần 10 (FastAPI); tuần này chỉ dùng `BaseModel`, `Field` và `ValidationError` ở mức tối thiểu.

## 3. Nội dung

### 3.1 Prompt chuẩn mực gồm 4 thành phần
Giáo trình định nghĩa một prompt chuẩn mực gồm 4 thành phần cốt lõi [S01, Chương 2, Module 2.3]:

> **Mục tiêu (Goal) – Ngữ cảnh & Vai trò (Context/Role) – Dữ liệu đầu vào (Input Data) – Định dạng đầu ra (Structured Output như JSON, Markdown, bảng).** Nguyên tắc thực hành tốt: bắt đầu đơn giản, chỉ định ràng buộc rõ ràng và ưu tiên câu lệnh khẳng định/tích cực thay vì phủ định [S01, Chương 2, Module 2.3].

Tài liệu "Prompt design strategies" của Gemini API dùng tên gọi khác nhưng tương ứng: chỉ dẫn rõ ràng và cụ thể (instructions), dữ liệu đầu vào mà mô hình phải phản hồi (input), các ràng buộc (constraints), định dạng phản hồi (response format), và đặt vai trò (persona), ràng buộc hành vi cốt lõi, yêu cầu định dạng vào **system instruction** [W45]. Tài liệu này cũng khuyên bổ sung ngữ cảnh thay vì giả định mô hình đã có đủ thông tin [W45].

| Thành phần [S01] | Tên tương ứng trong [W45] | Câu hỏi tự kiểm tra |
|---|---|---|
| Mục tiêu (Goal) | Instructions ("State your goal clearly and concisely") | Mô hình phải làm đúng một việc gì? |
| Ngữ cảnh & Vai trò | Context; persona đặt trong system instruction | Mô hình đóng vai ai, phục vụ ai, biết thêm điều gì? |
| Dữ liệu đầu vào | Input | Văn bản nào mô hình phải xử lý, được đánh dấu ranh giới ra sao? |
| Định dạng đầu ra | Response format, constraints | Đầu ra phải có dạng gì để chương trình đọc được? |

Prompt thiếu thành phần thường cho đầu ra khó dùng: thiếu "Định dạng đầu ra" thì mô hình trả lời văn xuôi, mã Python không trích được trường cần thiết (Ví dụ 1).

### 3.2 Zero-shot và few-shot
Giáo trình mô tả few-shot prompting là cung cấp một vài cặp ví dụ đầu vào – đầu ra mẫu để định hướng phong cách và logic phản hồi của AI [S01, Chương 2, Module 2.3]. Tài liệu Gemini API định nghĩa: prompt có vài ví dụ gọi là *few-shot*, prompt không có ví dụ gọi là *zero-shot* [W45]. Ba khuyến nghị thực hành từ tài liệu chính thức:

- Nên luôn đưa ví dụ few-shot vào prompt; prompt không có ví dụ thường kém hiệu quả hơn [W45].
- Định dạng giữa các ví dụ phải nhất quán; nếu đưa quá nhiều ví dụ, mô hình có thể "overfit" đầu ra theo các ví dụ [W45].
- Ví dụ nên liên quan tới tác vụ thật, đa dạng (bao các trường hợp biên) và có cấu trúc rõ (bọc trong thẻ như `<example>`); tài liệu của Anthropic gợi ý 3–5 ví dụ [W53].

Hai nhà cung cấp không đưa cùng một con số; điểm chung là ít ví dụ, nhất quán, đa dạng. Số ví dụ tối ưu cho bài toán cụ thể phải được thử và đo (xem buổi thực hành).

### 3.3 Các mẫu tư duy: CoT, ToT, ReAct
Giáo trình xếp ba kỹ thuật dưới đây vào nhóm "mẫu thiết kế tư duy" (Generative AI Design Patterns) [S01, Chương 2, Module 2.3].

**Chain-of-Thought (CoT).** Yêu cầu mô hình phân rã và trình bày từng bước suy luận trung gian trước khi chốt kết quả [S01, Chương 2, Module 2.3]. Bài báo gốc của Wei và cộng sự cho thấy việc sinh chuỗi bước suy luận trung gian cải thiện rõ khả năng giải bài toán phức tạp (số học, thường thức, ký hiệu); khả năng này xuất hiện ở các mô hình đủ lớn khi prompt có vài ví dụ mẫu kèm lời giải từng bước [W48]. Trong ứng dụng, phần suy luận và phần đáp án cần được tách: tài liệu Anthropic gợi ý yêu cầu mô hình suy nghĩ trước khi trả lời và đặt đáp án cuối trong thẻ `<answer>` để chương trình trích ra [W53] (Ví dụ 4).

Lưu ý cập nhật: tài liệu Gemini API cho biết các mô hình Gemini 2.5 và 3 tự sinh nội dung "thinking" bên trong để cải thiện suy luận [W45]; tài liệu Anthropic nói với mô hình có chế độ thinking, yêu cầu ngắn kiểu "suy nghĩ kỹ" thường cho suy luận tốt hơn một kế hoạch từng bước viết tay [W53]. Vì vậy CoT viết tay vẫn cần biết, nhưng không phải lúc nào cũng là lựa chọn tốt nhất; phải thử trên mô hình đang dùng.

**Tree of Thoughts (ToT).** Đánh giá nhiều nhánh giải pháp trước khi chốt kết quả [S01, Chương 2, Module 2.3]. Bài báo gốc mô tả ToT là sự tổng quát hoá CoT: mô hình xét nhiều hướng suy luận ("thought") làm bước trung gian, tự đánh giá lựa chọn, và có thể nhìn trước hoặc quay lui; trên bài toán Game of 24, GPT-4 với CoT giải được 4% số bài, còn ToT đạt 74% [W49]. Tuần này chỉ dạy ToT ở mức khái niệm.

**ReAct (Reason + Act).** Kết hợp lập luận logic với hành động truy xuất thông tin bên ngoài [S01, Chương 2, Module 2.3]. Trong bài báo gốc, mô hình sinh xen kẽ các bước suy nghĩ – hành động – quan sát (thought-action-observation) [W50, mục 3.2]; với bài toán hỏi đáp, không gian hành động gồm `search[entity]` (trả về 5 câu đầu của trang Wikipedia hoặc gợi ý 5 thực thể gần đúng), `lookup[string]` (trả câu tiếp theo chứa chuỗi, như Ctrl+F) và `finish[answer]` (kết thúc với đáp án) [W50, mục 3.1]. Tuần này chỉ dạy ReAct ở mức khái niệm; cài đặt hành động bằng Function Calling và MCP thuộc Tuần 13 (xem Tuần 13).

```mermaid
flowchart LR
  T["Thought: suy nghĩ"] --> A["Action: gọi công cụ, ví dụ search"]
  A --> O["Observation: kết quả trả về"]
  O --> T
  T --> F["finish: đáp án cuối"]
```

### 3.4 Prompt chaining và vòng phản hồi
Giáo trình định nghĩa xâu chuỗi tác vụ (Prompt Chaining) là kết nối đầu ra của prompt bước trước làm đầu vào cho prompt bước sau, kèm vòng lặp phản hồi kiểm tra chất lượng (feedback loop) [S01, Chương 2, Module 2.3]. Tài liệu Gemini API khuyên tách prompt nhiều chỉ dẫn thành mỗi prompt một chỉ dẫn, xâu chuỗi tuần tự (đầu ra prompt trước là đầu vào prompt sau), hoặc tổng hợp (aggregate) kết quả của các tác vụ chạy song song trên các phần dữ liệu khác nhau [W45]. Tài liệu Anthropic nêu prompt chaining tường minh vẫn hữu ích khi cần kiểm tra đầu ra trung gian hoặc áp một cấu trúc pipeline cố định; mẫu phổ biến nhất là **self-correction**: tạo bản nháp → mô hình rà soát theo tiêu chí → mô hình sửa theo kết quả rà soát, mỗi bước là một lời gọi API riêng để ghi log, đánh giá hoặc rẽ nhánh [W53].

```mermaid
flowchart LR
  I["Phản ánh khách hàng"] --> P1["Prompt 1: vai trò + CoT, liệt kê ý chính"]
  P1 --> P2["Prompt 2: few-shot, gán nhãn vấn đề"]
  P2 --> P3["Prompt 3: xuất JSON theo schema"]
  P3 --> V{"Python kiểm tra JSON"}
  V -- "hợp lệ" --> OK["Ghi vào hệ thống"]
  V -- "lỗi, còn lượt" --> FB["Đưa thông báo lỗi vào prompt 3"]
  FB --> P3
  V -- "hết lượt" --> H["Chuyển người xử lý"]
```

Mô hình đơn giản hoá (do giảng viên đưa ra để định lượng, không phải kết quả đo và không có trong nguồn đã đăng ký): nếu bước $i$ của chuỗi cho kết quả dùng được với xác suất $p_i$ và các bước độc lập, xác suất cả chuỗi $n$ bước thành công là

$$
P_{\text{chuỗi}} = \prod_{i=1}^{n} p_i
$$

Nếu bước $j$ được phép thử lại tối đa $k$ lần nhờ vòng phản hồi, và các lần thử độc lập, xác suất bước đó thành công trở thành

$$
p_j^{(k)} = 1 - (1 - p_j)^{k}
$$

Trong đó: $n$ là số bước của chuỗi; $p_i \in [0, 1]$ là xác suất bước $i$ thành công; $k$ là số lần thử tối đa ở bước $j$; $(1-p_j)^k$ là xác suất cả $k$ lần đều thất bại. Giả định độc lập thường không đúng hoàn toàn (cùng một đầu vào khó có thể làm mô hình sai lặp lại), nên công thức chỉ cho cận trên lạc quan. Bài học rút ra: chuỗi càng dài thì càng cần kiểm tra tự động ở các điểm trung gian.

### 3.5 Đầu ra JSON có cấu trúc và kiểm tra bằng Python
Giáo trình yêu cầu đầu ra JSON hợp lệ 100%, tức parse được bằng code Python không lỗi cú pháp, và nội dung trích xuất trung thực với tài liệu gốc [S01, Chương 2, Bài thực hành Chương 2]. Có hai cách ép LLM trả JSON:

1. **Mô tả JSON ngay trong prompt.** Phù hợp với JSON đơn giản; với JSON Schema phức tạp, tài liệu Gemini API khuyên dùng tính năng structured output [W45].
2. **Structured output (đầu ra có cấu trúc theo schema).** Đặt `response_mime_type` là `application/json` và truyền schema; mô hình sinh chuỗi JSON đúng cú pháp khớp schema [W43]. Schema có thể sinh từ lớp Pydantic bằng `model_json_schema()` và đọc lại bằng `model_validate_json()` [W43].

Giới hạn cần nhớ: structured output bảo đảm JSON đúng cú pháp nhưng **không bảo đảm giá trị đúng về ngữ nghĩa**, vì vậy luôn phải kiểm tra đầu ra trong mã ứng dụng trước khi dùng [W43]. Tính năng chỉ hỗ trợ một tập con của JSON Schema; một số từ khoá như `minLength`, `maxLength` không được ép trong quá trình sinh và bị máy chủ bỏ qua, trong khi `minItems`, `maxItems` được ép [W44]. Tài liệu khuyên viết `description` rõ cho từng trường, dùng kiểu cụ thể (`integer`, `enum`) và xử lý trường hợp đầu ra khớp schema nhưng sai quy tắc nghiệp vụ [W43].

Từ đó, mã Python kiểm tra đầu ra LLM theo ba tầng:

| Tầng | Công cụ | Lỗi bắt được |
|---|---|---|
| 1. Cú pháp JSON | `json.loads` | `json.JSONDecodeError`, lớp con của `ValueError`, có các thuộc tính `msg`, `pos`, `lineno`, `colno` [W51] |
| 2. Đúng schema | Pydantic `BaseModel` (`model_validate`, `model_validate_json`) | `ValidationError`, ví dụ mã `missing` (thiếu trường bắt buộc), `int_parsing` (không đổi được sang số nguyên), `json_invalid` (chuỗi không phải JSON hợp lệ) [W52] |
| 3. Quy tắc nghiệp vụ | Lệnh `if` do lập trình viên viết | Giá trị hợp kiểu nhưng sai nghĩa, ví dụ mức độ ngoài 1–3 [W43] |

### 3.6 Gọi LLM bằng SDK `google-genai`
Trang di trú chính thức khuyến nghị chuyển từ thư viện cũ `google-generativeai` sang SDK `google-genai`; ví dụ "After" của trang dùng `google-genai` [W09]. Theo trang "Getting started" của Gemini API [W46]:

- Cài đặt: `pip install -q -U google-genai`.
- Khoá API lưu trong biến môi trường `GEMINI_API_KEY`, không viết thẳng vào mã; mã tạo `genai.Client()` không truyền khoá.
- Gọi một lượt: `client.models.generate_content(model=..., contents=...)`, đọc kết quả ở `response.text`.
- Hội thoại nhiều lượt: `client.chats.create(model=...)` rồi `chat.send_message(...)`; trình hỗ trợ chat tự lưu các lượt trước. Chat Memory được dạy ở Tuần 12.

Vai trò (persona) đặt bằng `system_instruction` trong `types.GenerateContentConfig` [W47]:

```python
from google import genai
from google.genai import types

client = genai.Client()                      # đọc GEMINI_API_KEY từ biến môi trường [W46]
response = client.models.generate_content(
    model=MODEL,                             # tên mô hình do giảng viên chốt, xem ghi chú dưới
    config=types.GenerateContentConfig(
        system_instruction="Bạn là nhân viên chăm sóc khách hàng của cửa hàng điện máy."),
    contents="Tóm tắt phản ánh sau trong 2 câu: ...",
)
print(response.text)
```

Đầu ra có cấu trúc với schema Pydantic (theo mẫu Recipe Extractor của [W43], đổi sang bài toán phản ánh khách hàng):

```python
response = client.models.generate_content(
    model=MODEL,
    contents=prompt,
    config={
        "response_mime_type": "application/json",
        "response_json_schema": PhanAnh.model_json_schema(),   # PhanAnh định nghĩa ở Ví dụ 2
    },
)
phan_anh = PhanAnh.model_validate_json(response.text)          # vẫn phải kiểm tra [W43]
```

Ghi chú phiên bản (quan trọng cho giảng viên):
- Các ví dụ trong tài liệu chính thức dùng mô hình `gemini-3.8-flash` [W46][W47]. Bài giảng dùng biến `MODEL` để không gắn cứng phiên bản: [Cần bổ sung tài liệu: tên mô hình Gemini và khoá API chốt cho lớp, cấu hình phòng máy].
- Ba trang W43, W46, W47 đều mang nhãn "Gemini Generate Content API (Legacy)"; tài liệu chính thức đã có trang structured output cho API mới `client.interactions.create(..., response_format=...)` [W44]. Đề cương ghi dùng `google-genai`; mã trên vẫn dùng `generate_content` theo đề cương, việc có chuyển sang Interactions API hay không do giảng viên quyết định.
- Trang Text generation ghi rằng `temperature`, `top_p`, `top_k` không còn tác dụng với Gemini 4 và Gemini 3.6+ (trả cảnh báo deprecation, sẽ trả lỗi 400 ở bản phát hành sau); với các mô hình Gemini 3 trước đó nên giữ mặc định [W47]. Điều này ảnh hưởng trực tiếp tới Tuần 7: thực nghiệm tham số giải mã nên làm trên mô hình mã nguồn mở với `generate()` hoặc trên logits mẫu, không làm qua Gemini API (xem Tuần 7).

### 3.7 Tự học tuỳ chọn: nghiên cứu có căn cứ với NotebookLM
**Không dạy trên lớp; hoạt động tuỳ chọn theo đề cương.** Giáo trình gợi ý khai thác NotebookLM như trợ lý nghiên cứu bám sát nguồn tài liệu gốc (grounded sources) để tóm tắt, tạo sơ đồ tư duy, Audio Overview và câu hỏi ôn tập, đồng thời giữ kỷ luật đối chiếu chéo để tránh phụ thuộc thụ động [S01, Chương 2, Module 2.3]. Bài thực hành Chương 2 của giáo trình dùng bản tổng hợp từ NotebookLM làm đầu vào cho chuỗi prompt trích xuất JSON [S01, Chương 2, Bài thực hành Chương 2]; trong học phần này, đầu vào của chuỗi prompt là phản ánh khách hàng giả lập để không phụ thuộc tài khoản NotebookLM.

## 4. Ví dụ minh hoạ

### Ví dụ 1 — Viết lại một prompt cho đủ 4 thành phần, rồi thêm few-shot [S01, Chương 2, Module 2.3][W45] (CLO3 · Bloom 3)
**Đề:** Cửa hàng điện máy (giả lập) nhận nhiều phản ánh của khách. Một nhân viên viết prompt: *"Đọc cái này rồi cho tôi biết khách bực chuyện gì, đừng viết dài."* Hãy (a) chỉ ra thành phần còn thiếu; (b) viết lại prompt cho đủ 4 thành phần, đầu ra là JSON; (c) thêm ví dụ few-shot.

**Lời giải:**
- Bước 1, đối chiếu bảng ở mục 3.1. Mục tiêu mơ hồ ("bực chuyện gì"); không có vai trò và ngữ cảnh; dữ liệu đầu vào "cái này" không được đánh dấu ranh giới; định dạng đầu ra chỉ có ràng buộc phủ định "đừng viết dài", trái với nguyên tắc ưu tiên câu khẳng định [S01, Chương 2, Module 2.3].
- Bước 2, viết lại theo 4 thành phần:

```text
[Vai trò & ngữ cảnh] Bạn là nhân viên chăm sóc khách hàng của một cửa hàng điện máy tại Việt Nam.
Phản ánh của khách được dùng để chuyển đúng bộ phận xử lý.
[Mục tiêu] Xác định sản phẩm, loại vấn đề và mức độ nghiêm trọng của phản ánh.
[Dữ liệu đầu vào] Phản ánh nằm giữa hai thẻ <phan_anh> và </phan_anh>.
<phan_anh>Tôi đặt tủ lạnh, hẹn giao thứ Hai mà thứ Bảy mới tới. Đề nghị gọi lại cho tôi.</phan_anh>
[Định dạng đầu ra] Chỉ trả về một đối tượng JSON với các khoá:
san_pham (chuỗi), loai_van_de (một trong: giao_hang, bao_hanh, thanh_toan, khac),
muc_do (số nguyên 1 đến 3), can_goi_lai (true hoặc false).
```

- Bước 3, thêm 2 ví dụ few-shot có cùng định dạng, khác loại vấn đề để đa dạng [W45][W53]:

```text
<example>
<phan_anh>Máy giặt mua được 2 tuần đã không vắt được, gọi bảo hành mãi không ai nghe.</phan_anh>
{"san_pham": "máy giặt", "loai_van_de": "bao_hanh", "muc_do": 3, "can_goi_lai": true}
</example>
<example>
<phan_anh>Thanh toán thẻ bị trừ tiền hai lần cho một chiếc quạt.</phan_anh>
{"san_pham": "quạt", "loai_van_de": "thanh_toan", "muc_do": 2, "can_goi_lai": false}
</example>
```

**Nhận xét:** Prompt mới dài hơn nhưng mỗi dòng trả lời một câu hỏi tự kiểm tra ở mục 3.1. Thẻ `<phan_anh>` giúp tách dữ liệu khỏi chỉ dẫn. Hai ví dụ cùng định dạng nhưng khác nhãn; nếu mọi ví dụ đều là `giao_hang`, mô hình có thể bị "overfit" theo ví dụ [W45]. Giá trị `muc_do` trong ví dụ là quy ước của cửa hàng giả lập, cần được thống nhất với bộ phận nghiệp vụ.

### Ví dụ 2 — Kiểm tra JSON ba tầng trên 4 đầu ra giả lập [W43][W51][W52] (CLO3 · Bloom 3)
**Đề:** Một LLM trả về 4 chuỗi (giả lập) A, B, C, D cho prompt ở Ví dụ 1. Viết hàm Python phân loại mỗi chuỗi: hợp lệ, lỗi cú pháp, lỗi schema hay lỗi nghiệp vụ.

**Lời giải:**

```python
import json
from typing import Literal
from pydantic import BaseModel, Field, ValidationError

class PhanAnh(BaseModel):
    san_pham: str = Field(description="Tên sản phẩm khách nhắc tới")
    loai_van_de: Literal["giao_hang", "bao_hanh", "thanh_toan", "khac"]
    muc_do: int = Field(description="1 = nhẹ, 2 = trung bình, 3 = nghiêm trọng")
    can_goi_lai: bool

def kiem_tra(text: str):
    try:
        data = json.loads(text)                      # tầng 1: cú pháp JSON [W51]
    except json.JSONDecodeError as e:
        return "LOI_CU_PHAP", f"{e.msg} (dòng {e.lineno}, cột {e.colno})"
    try:
        obj = PhanAnh.model_validate(data)           # tầng 2: đúng schema [W52]
    except ValidationError as e:
        return "LOI_SCHEMA", [err["type"] for err in e.errors()]
    if not 1 <= obj.muc_do <= 3:                     # tầng 3: quy tắc nghiệp vụ [W43]
        return "LOI_NGHIEP_VU", f"muc_do={obj.muc_do} ngoài 1..3"
    return "HOP_LE", obj

dau_ra = {
    "A": '{"san_pham": "Tủ lạnh", "loai_van_de": "giao_hang", "muc_do": 2, "can_goi_lai": true}',
    "B": '```json\n{"san_pham": "Tủ lạnh", "loai_van_de": "giao_hang"}\n```',
    "C": '{"san_pham": "Tủ lạnh", "loai_van_de": "van_chuyen", "muc_do": "cao", "can_goi_lai": true}',
    "D": '{"san_pham": "Tủ lạnh", "loai_van_de": "giao_hang", "muc_do": 5, "can_goi_lai": false}',
}
for k, v in dau_ra.items():
    print(k, kiem_tra(v))
```

Kết quả chạy (chép nguyên văn):

```text
A ('HOP_LE', PhanAnh(san_pham='Tủ lạnh', loai_van_de='giao_hang', muc_do=2, can_goi_lai=True))
B ('LOI_CU_PHAP', 'Expecting value (dòng 1, cột 1)')
C ('LOI_SCHEMA', ['literal_error', 'int_parsing'])
D ('LOI_NGHIEP_VU', 'muc_do=5 ngoài 1..3')
```

- Bước 1, chuỗi A qua cả ba tầng.
- Bước 2, chuỗi B bắt đầu bằng ba dấu backtick (khối mã Markdown) nên ký tự đầu không phải giá trị JSON; `json.loads` báo lỗi ở dòng 1, cột 1 [W51].
- Bước 3, chuỗi C là JSON đúng cú pháp nhưng `"van_chuyen"` không thuộc tập nhãn cho phép (mã `literal_error`, ghi theo kết quả chạy) và `"cao"` không đổi được sang số nguyên (mã `int_parsing` [W52]).
- Bước 4, chuỗi D đúng schema nhưng `muc_do = 5` vi phạm quy tắc 1–3; đây đúng là loại lỗi "khớp schema nhưng sai nghĩa" mà [W43] yêu cầu tự kiểm tra.

**Nhận xét:** Nếu dùng `PhanAnh.model_validate_json(text)` thay cho hai tầng đầu, chuỗi B sẽ báo `ValidationError` mã `json_invalid` [W52]; tách riêng `json.loads` giúp thông báo lỗi rõ hơn khi đưa vào vòng phản hồi (Ví dụ 3). Ràng buộc 1–3 được kiểm bằng mã ở tầng 3 vì [W44] cho biết một số ràng buộc của JSON Schema không được ép khi sinh; không được giả định schema tự chặn mọi giá trị sai.

### Ví dụ 3 — Chuỗi 3 prompt trích xuất JSON có vòng phản hồi, chạy với `mock_llm` (bối cảnh Việt Nam, giả lập) [S01, Chương 2, Module 2.3][W45][W53] (CLO3 · Bloom 3)
**Đề:** Theo đề bài thực hành Chương 2 của giáo trình (chuỗi 3 prompt áp dụng Role-playing, Few-shot và CoT, bóc tách sang JSON chuẩn) [S01, Chương 2, Bài thực hành Chương 2], xây dựng chuỗi cho phản ánh: *"Tôi đặt tủ lạnh, hẹn giao thứ Hai mà thứ Bảy mới tới. Đề nghị gọi lại cho tôi."* Dùng hàm `mock_llm` (trả lời xác định theo mẫu prompt, không gọi mạng, giống cách A2 dùng `mock_llm` cục bộ theo đề cương mục 7.3) để chạy được trên máy không có khoá API.

**Lời giải:** (dùng lại lớp `PhanAnh` của Ví dụ 2)

```python
_lan_goi_buoc3 = 0
def mock_llm(prompt: str) -> str:
    """Giả lập LLM: trả lời cố định theo tiền tố [B1]/[B2]/[B3], không gọi mạng."""
    global _lan_goi_buoc3
    if prompt.startswith("[B1]"):
        return ("- Sản phẩm: tủ lạnh\n- Sự việc: giao trễ 5 ngày so với hẹn\n"
                "- Mong muốn: được gọi lại xin lỗi và hoàn phí giao hàng")
    if prompt.startswith("[B2]"):
        return "giao_hang"
    if prompt.startswith("[B3]"):
        _lan_goi_buoc3 += 1
        if _lan_goi_buoc3 == 1:   # lần đầu cố ý thiếu trường để minh hoạ vòng phản hồi
            return '{"san_pham": "tủ lạnh", "loai_van_de": "giao_hang", "muc_do": 2}'
        return '{"san_pham": "tủ lạnh", "loai_van_de": "giao_hang", "muc_do": 2, "can_goi_lai": true}'
    return ""

def chay_chuoi(phan_anh: str, llm=mock_llm, so_lan_thu=3):
    y_chinh = llm(f"[B1] Bạn là nhân viên chăm sóc khách hàng. Đọc phản ánh và liệt kê "
                  f"từng ý: sản phẩm, sự việc, mong muốn.\nPhản ánh: {phan_anh}")
    loai = llm(f"[B2] Phân loại vấn đề vào một nhãn: giao_hang, bao_hanh, thanh_toan, khac.\n"
               f"Ví dụ: 'Máy giặt hỏng sau 2 tuần' -> bao_hanh\n"
               f"Ví dụ: 'Bị trừ tiền hai lần' -> thanh_toan\n"
               f"Ý chính: {y_chinh}\nNhãn:").strip()
    loi_truoc = ""
    for lan in range(1, so_lan_thu + 1):
        text = llm(f"[B3] Trả về DUY NHẤT một đối tượng JSON có các khoá san_pham, loai_van_de, "
                   f"muc_do (1-3), can_goi_lai (true/false).\nÝ chính: {y_chinh}\n"
                   f"Nhãn: {loai}\n{loi_truoc}")
        try:
            obj = PhanAnh.model_validate_json(text)
            return lan, obj
        except ValidationError as e:
            loi_truoc = f"Lần trước JSON sai: {e.errors()[0]['type']} ở {e.errors()[0]['loc']}. Hãy sửa."
            print(f"Lần {lan}: {loi_truoc}")
    raise RuntimeError("Hết lượt thử, chuyển người xử lý")

print(chay_chuoi("Tôi đặt tủ lạnh, hẹn giao thứ Hai mà thứ Bảy mới tới. Đề nghị gọi lại cho tôi."))
```

Kết quả chạy (chép nguyên văn):

```text
Lần 1: Lần trước JSON sai: missing ở ('can_goi_lai',). Hãy sửa.
(2, PhanAnh(san_pham='tủ lạnh', loai_van_de='giao_hang', muc_do=2, can_goi_lai=True))
```

- Bước 1 (prompt B1, vai trò + liệt kê từng ý theo kiểu CoT): biến phản ánh tự do thành 3 ý có cấu trúc.
- Bước 2 (prompt B2, few-shot với 2 ví dụ khác nhãn): gán nhãn `giao_hang`.
- Bước 3 (prompt B3, định dạng JSON): lần 1 thiếu khoá `can_goi_lai`, Pydantic báo mã `missing` [W52]; thông báo lỗi được nối vào prompt B3 (vòng phản hồi [S01, Chương 2, Module 2.3]); lần 2 hợp lệ.
- Bước 4, nếu hết 3 lượt vẫn sai, chuỗi dừng và chuyển người xử lý, không ghi dữ liệu sai vào hệ thống.

Để chạy với mô hình thật, thay `llm=mock_llm` bằng một hàm gọi `client.models.generate_content(...)` và trả về `response.text` (mục 3.6); ở bước 3 có thể bật structured output với `PhanAnh.model_json_schema()` [W43]. Mỗi bước là một lời gọi riêng nên ghi log và kiểm tra được đầu ra trung gian, đúng lý do [W53] nêu để dùng chaining tường minh.

**Nhận xét định lượng (mô hình đơn giản hoá ở mục 3.4, số liệu giả lập):** giả sử $p_1 = 0{,}98$, $p_2 = 0{,}95$, $p_3 = 0{,}90$. Không có vòng phản hồi: $P = 0{,}98 \times 0{,}95 \times 0{,}90 = 0{,}8379$. Cho bước 3 thử tối đa $k = 3$ lần: $p_3^{(3)} = 1 - 0{,}1^3 = 0{,}999$, nên $P = 0{,}98 \times 0{,}95 \times 0{,}999 \approx 0{,}9301$. Vòng phản hồi chỉ cứu được lỗi định dạng ở bước 3; lỗi ở bước 1–2 (ví dụ gán sai nhãn) vẫn lọt qua nếu không có kiểm tra riêng.

### Ví dụ 4 — Prompt CoT có đáp án tách riêng (số liệu giả lập) [W48][W53] (CLO3 · Bloom 3)
**Đề:** Kho của cửa hàng có 3 thùng nước, mỗi thùng 24 chai. Sáng bán 15 chai, chiều nhập thêm 2 lốc, mỗi lốc 12 chai. Viết prompt CoT để mô hình giải, và viết mã Python lấy đáp án số.

**Lời giải:**
- Bước 1, prompt zero-shot chỉ hỏi "Còn bao nhiêu chai?" thì mô hình có thể trả một con số không kèm lời giải, khó kiểm tra.
- Bước 2, prompt CoT theo gợi ý của [W53]: *"Hãy giải từng bước, mỗi bước một dòng. Sau đó ghi đáp án cuối cùng là một số nguyên trong thẻ <answer></answer>."* Có thể thêm một ví dụ mẫu có lời giải từng bước, đúng cách bài báo CoT dùng vài ví dụ kèm suy luận [W48].
- Bước 3, một đầu ra minh hoạ (giả lập, không phải kết quả gọi mô hình): *"Bước 1: 3 × 24 = 72 chai. Bước 2: 72 − 15 = 57 chai. Bước 3: 2 × 12 = 24 chai, 57 + 24 = 81 chai. <answer>81</answer>"*. Tự tính lại: $3 \times 24 - 15 + 2 \times 12 = 72 - 15 + 24 = 81$.
- Bước 4, mã lấy đáp án:

```python
import re
m = re.search(r"<answer>\s*(.*?)\s*</answer>", dau_ra_mo_hinh, re.S)
dap_an = int(m.group(1)) if m else None   # None -> đưa vào vòng phản hồi hoặc chuyển người xử lý
```

**Nhận xét:** Phần suy luận giúp người kiểm tra thấy mô hình sai ở bước nào; phần `<answer>` giúp mã đọc được kết quả. Nếu đầu ra cuối của pipeline phải là JSON, có thể chạy CoT ở một prompt riêng rồi chuyển đáp án sang prompt xuất JSON (như bước 1 và bước 3 của Ví dụ 3); đây là cách ghép do bài giảng đề xuất từ [W53] và câu tự luận 2 Chương 2 của [S01], không phải quy định của nguồn. Với mô hình có chế độ thinking, cần so sánh CoT viết tay với cách chỉ yêu cầu ngắn gọn trước khi chọn [W53][W45].

## 5. Lỗi thường gặp và hiểu lầm

| Hiểu lầm | Thực tế | Cách nhận biết (nguồn) |
|---|---|---|
| Prompt càng ngắn càng tốt | Prompt chuẩn cần đủ Mục tiêu, Ngữ cảnh/Vai trò, Dữ liệu, Định dạng; thiếu ngữ cảnh thì mô hình phải tự đoán | Đầu ra lạc đề hoặc không đúng định dạng ([S01], Module 2.3; [W45]) |
| Viết ràng buộc phủ định ("đừng...") là đủ rõ | Giáo trình khuyên ưu tiên câu khẳng định/tích cực | Thay "đừng viết dài" bằng "trả lời tối đa 2 câu" rồi so sánh đầu ra ([S01], Module 2.3) |
| Càng nhiều ví dụ few-shot càng tốt | Quá nhiều ví dụ làm mô hình overfit theo ví dụ; định dạng ví dụ phải nhất quán | Mọi đầu ra lặp lại nhãn của ví dụ đầu tiên ([W45]; [W53] gợi ý 3–5 ví dụ) |
| Đã bật structured output thì không cần kiểm tra | Chỉ bảo đảm JSON đúng cú pháp khớp schema, không bảo đảm giá trị đúng nghĩa | Giá trị ngoài miền nghiệp vụ vẫn lọt qua (Ví dụ 2, chuỗi D; [W43]) |
| Mọi ràng buộc trong JSON Schema đều được ép khi sinh | Chỉ hỗ trợ tập con; `minLength`, `maxLength` bị bỏ qua | Chuỗi dài hơn `maxLength` vẫn xuất hiện ([W44]) |
| `json.loads` lỗi thì mô hình "hỏng" | Lỗi thường do đầu ra bọc trong khối Markdown hoặc có chữ thừa; bắt `JSONDecodeError` rồi phản hồi | Thông báo lỗi ở dòng 1, cột 1 (Ví dụ 2, chuỗi B; [W51]) |
| CoT luôn cải thiện kết quả | Bài báo gốc ghi nhận lợi ích ở mô hình đủ lớn; mô hình có thinking có thể làm tốt hơn với yêu cầu ngắn | So sánh có và không có CoT trên cùng bộ câu hỏi ([W48]; [W53]) |
| ReAct là một mô hình mới | ReAct là cách tổ chức prompt xen kẽ suy nghĩ, hành động, quan sát trên mô hình có sẵn | Đối chiếu nhãn Thought/Action/Observation ([W50], mục 3.2) |
| Viết khoá API thẳng vào notebook cho tiện | Tài liệu chính thức hướng dẫn lưu khoá trong biến môi trường `GEMINI_API_KEY` | Notebook nộp bài chứa chuỗi khoá ([W46]) |

## 6. Tóm tắt
- Prompt chuẩn gồm 4 thành phần: Mục tiêu, Ngữ cảnh/Vai trò, Dữ liệu đầu vào, Định dạng đầu ra; ưu tiên câu khẳng định và ràng buộc rõ [S01, Chương 2, Module 2.3][W45].
- Few-shot: vài ví dụ đầu vào – đầu ra, định dạng nhất quán, đa dạng, không quá nhiều [S01, Chương 2, Module 2.3][W45][W53].
- CoT yêu cầu các bước suy luận trung gian [W48]; ToT xét nhiều nhánh và có thể quay lui [W49]; ReAct xen kẽ suy nghĩ – hành động – quan sát với công cụ bên ngoài [W50]. Tách đáp án bằng thẻ để mã đọc được [W53].
- Prompt chaining nối đầu ra bước trước vào bước sau, kèm vòng phản hồi kiểm tra chất lượng [S01, Chương 2, Module 2.3][W45][W53].
- Structured output bảo đảm JSON đúng cú pháp theo schema nhưng không bảo đảm đúng nghĩa; kiểm tra ba tầng: `json.loads`, Pydantic, quy tắc nghiệp vụ [W43][W44][W51][W52].
- SDK `google-genai`: `genai.Client()`, `client.models.generate_content`, `system_instruction`, khoá trong `GEMINI_API_KEY` [W09][W46][W47].

## 7. Câu hỏi ôn tập
1. Nêu 4 thành phần của một prompt chuẩn theo giáo trình và chỉ ra tên tương ứng trong tài liệu Gemini API. *(CLO3 · Bloom 2)* [S01, Chương 2, Module 2.3][W45]
2. Cho prompt: *"Tóm tắt bài báo này, đừng dùng thuật ngữ khó."* Viết lại cho đủ 4 thành phần, chuyển ràng buộc phủ định thành khẳng định, đầu ra là JSON có khoá `tieu_de` và `tom_tat` (tối đa 3 câu). *(CLO3 · Bloom 3)* [S01, Chương 2, Module 2.3]
3. Phân biệt zero-shot và few-shot. Nêu hai rủi ro khi chọn ví dụ few-shot không tốt. *(CLO3 · Bloom 2)* [W45][W53]
4. Giải thích sự khác nhau giữa CoT và ToT, và nêu một loại bài toán mà ToT được bài báo gốc thử nghiệm. *(CLO3 · Bloom 2)* [W48][W49]
5. Trong một quỹ đạo ReAct cho câu hỏi "Thủ đô của nước có dân số đông nhất Đông Nam Á là gì?", hãy viết 2 vòng Thought – Action – Observation dùng các hành động `search[...]`, `lookup[...]`, `finish[...]` (nội dung Observation tự giả định). *(CLO3 · Bloom 3)* [W50]
6. Cho các chuỗi đầu ra: (a) `{"san_pham": "quạt", "loai_van_de": "khac", "muc_do": 1, "can_goi_lai": false}`; (b) `{"san_pham": "quạt", "loai_van_de": "khac", "muc_do": 1}`; (c) `Đây là JSON: {"san_pham": "quạt"}`. Với hàm `kiem_tra` ở Ví dụ 2, mỗi chuỗi rơi vào nhánh nào và vì sao? *(CLO3 · Bloom 3)* [W51][W52]
7. Một chuỗi 4 bước có $p_1 = p_2 = p_3 = p_4 = 0{,}9$ (giả định độc lập). Tính xác suất cả chuỗi thành công. Nếu chỉ bước 4 được thử lại tối đa 2 lần, xác suất mới là bao nhiêu? Làm tròn 4 chữ số thập phân. *(CLO3 · Bloom 3)* [công thức mục 3.4, mô hình đơn giản hoá]
8. Viết đoạn mã dùng `google-genai` gọi mô hình với `system_instruction` là vai trò "trợ lý tuyển sinh" và nhận đầu ra JSON theo một lớp Pydantic `ThongTinTuyenSinh` có 2 trường `nganh` (chuỗi) và `to_hop` (danh sách chuỗi). Không viết khoá API trong mã. *(CLO3 · Bloom 3)* [W43][W46][W47]
9. Giải thích vì sao kết hợp đầu ra có cấu trúc (JSON) với CoT lại quan trọng khi đưa LLM vào quy trình tự động hoá dữ liệu của doanh nghiệp, và mô tả một cách tổ chức chuỗi prompt để có cả hai. *(CLO3 · Bloom 3; cải biên từ câu tự luận 2 Chương 2 của [S01])* [S01, Chương 2, Câu hỏi ôn tập][W53]

**Đáp án gợi ý (dành cho giảng viên):**
- Câu 6: (a) `HOP_LE`. (b) qua tầng 1, rơi vào `LOI_SCHEMA` với mã `missing` cho `can_goi_lai` [W52]. (c) `LOI_CU_PHAP` vì chuỗi bắt đầu bằng chữ "Đây", không phải giá trị JSON; `json.loads` báo lỗi ở dòng 1, cột 1 [W51].
- Câu 7: $0{,}9^4 = 0{,}6561$. Bước 4 thử tối đa 2 lần: $p_4^{(2)} = 1 - 0{,}1^2 = 0{,}99$; $P = 0{,}9^3 \times 0{,}99 = 0{,}729 \times 0{,}99 = 0{,}72171 \approx 0{,}7217$. Sinh viên cần nêu giả định độc lập.
- Câu 5: chấm theo cấu trúc (đúng thứ tự Thought → Action → Observation, dùng đúng cú pháp hành động, kết thúc bằng `finish[...]`) [W50]; không chấm tính đúng của dữ kiện địa lý vì Observation là giả định.
- Câu 8: đủ các ý `from google import genai`, `types.GenerateContentConfig(system_instruction=...)` hoặc cấu hình tương đương, `response_mime_type="application/json"`, schema từ `ThongTinTuyenSinh.model_json_schema()`, đọc lại bằng `model_validate_json`, khoá lấy từ biến môi trường [W43][W46][W47]. Mã mẫu ở mục 3.6 dùng cấu hình dạng `dict` cho structured output và `types.GenerateContentConfig` cho system instruction; [W43] và [W47] không có ví dụ gộp cả hai trong một lệnh, nên giảng viên chấm theo ý, không bắt buộc một cú pháp. [Cần bổ sung tài liệu: ví dụ chính thức đặt đồng thời system_instruction và response_json_schema trong cùng GenerateContentConfig]
- Câu 9: ý chính: CoT giúp suy luận và truy vết lỗi, JSON giúp hệ thống đọc tự động; tách thành bước CoT có `<answer>` và bước xuất JSON có kiểm tra (Ví dụ 3, Ví dụ 4) [W53].

## 8. Tài liệu tham khảo
- [S01] Giáo trình "Làm chủ AI từ cơ bản đến nâng cao", Chương 2, Module 2.3; Câu hỏi ôn tập và Bài thực hành Chương 2.
- [W09] Google AI for Developers, "Migrate to the Google GenAI SDK". https://ai.google.dev/gemini-api/docs/migrate (truy cập 2026-12-15; URL hiện chuyển sang aistudio.google.com/docs/migrate).
- [W43] Google AI for Developers, "Structured outputs", Gemini Generate Content API (Legacy). https://ai.google.dev/gemini-api/docs/generate-content/structured-output?hl=en (truy cập 2026-12-18).
- [W44] Google AI for Developers, "Structured outputs" (Interactions API, bản .md.txt). https://ai.google.dev/gemini-api/docs/structured-output.md.txt (truy cập 2026-12-18).
- [W45] Google AI for Developers, "Prompt design strategies" (bản .md.txt). https://ai.google.dev/gemini-api/docs/prompting-strategies.md.txt (truy cập 2026-12-18).
- [W46] Google AI for Developers, "Getting started", Gemini Generate Content API (Legacy). https://ai.google.dev/gemini-api/docs/generate-content/get-started (truy cập 2026-12-18).
- [W47] Google AI for Developers, "Text generation", mục "System instructions and other configurations". https://ai.google.dev/gemini-api/docs/generate-content/text-generation (truy cập 2026-12-18).
- [W48] Wei và cộng sự, "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models" (arXiv:2201.11903). https://arxiv.org/abs/2201.11903 (truy cập 2026-12-18).
- [W49] Yao và cộng sự, "Tree of Thoughts: Deliberate Problem Solving with Large Language Models" (arXiv:2305.10601). https://arxiv.org/abs/2305.10601 (truy cập 2026-12-18).
- [W50] Yao và cộng sự, "ReAct: Synergizing Reasoning and Acting in Language Models" (arXiv:2210.03629), toàn văn HTML, mục 3.1–3.2. https://arxiv.org/html/2210.03629 (truy cập 2026-12-18).
- [W51] Python 3 documentation, "json — JSON encoder and decoder". https://docs.python.org/3/library/json.html (truy cập 2026-12-18).
- [W52] Pydantic Docs, "Validation Errors". https://pydantic.dev/docs/validation/latest/errors/validation_errors (truy cập 2026-12-18).
- [W53] Claude Platform Docs, "Prompting best practices" (mục Use examples effectively, Chain complex prompts). https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/chain-prompts (truy cập 2026-12-18).
- Xem Tuần 5 cho token và alignment; Tuần 7 cho Temperature, Top-k, Top-p; Tuần 10 cho Pydantic trong FastAPI; Tuần 12 cho Chat Memory; Tuần 13 cho Function Calling và MCP.

## 9. Kế hoạch lên lớp
Chuẩn bị của sinh viên: đọc Module 2.3 của S01 và mục 3.1–3.2 của bài giảng này; cài sẵn `pydantic` (và `google-genai` nếu lớp có khoá API).

Buổi lý thuyết (100 phút). Trên lớp dạy mục 3.1–3.6 và Ví dụ 1–4. ToT và ReAct chỉ dạy ở mức khái niệm (mục 3.3); mục 3.7 (NotebookLM) là tự học tuỳ chọn.

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–5 | Nối Tuần 5: mô hình đã alignment vẫn cần chỉ dẫn rõ; nêu bài toán phản ánh khách hàng sẽ dùng xuyên suốt | Nêu một lần nhận câu trả lời "lạc đề" từ chatbot và đoán nguyên nhân | CLO3 |
| 5–20 | 4 thành phần prompt (mục 3.1); Ví dụ 1 bước 1–2 | Theo cặp: chỉ ra thành phần thiếu trong prompt gốc, viết lại phần Định dạng đầu ra | CLO3 |
| 20–30 | Zero-shot và few-shot (mục 3.2); Ví dụ 1 bước 3 | Đề xuất ví dụ thứ ba có nhãn khác, kiểm tra định dạng nhất quán | CLO3 |
| 30–48 | CoT (Ví dụ 4, tách `<answer>`); ToT và ReAct ở mức khái niệm, sơ đồ Thought – Action – Observation | Tự tính lại Ví dụ 4; giải thích bằng lời vòng ReAct trên sơ đồ | CLO3 |
| 48–62 | Prompt chaining và vòng phản hồi (mục 3.4), sơ đồ chuỗi, công thức $\prod p_i$ và $1-(1-p)^k$ | Tính nhanh câu hỏi 7 phần thứ nhất | CLO3 |
| 62–85 | Đầu ra JSON và structured output (mục 3.5); demo Ví dụ 2 trên máy giảng viên; giới thiệu `google-genai` và ghi chú phiên bản (mục 3.6) | Dự đoán nhánh của chuỗi A–D trước khi chạy, so với kết quả | CLO3 |
| 85–93 | Ví dụ 3: đọc luồng chuỗi 3 prompt và vòng phản hồi, chạy với `mock_llm` | Chỉ ra prompt nào dùng vai trò, few-shot, CoT | CLO3 |
| 93–97 | Tóm tắt mục 6; giao câu hỏi 2 và 6 làm trước buổi thực hành | Ghi câu hỏi cần hỏi khi làm lab | CLO3 |
| 97–100 | Hỏi đáp | Ghi câu hỏi còn lại | CLO3 |

Buổi thực hành (100 phút), theo đề cương tuần 6: thực hành theo cặp, thiết kế chuỗi 3 prompt trích xuất JSON. Đề bài chi tiết thuộc LAB-06 (dự kiến, chưa biên soạn; do `lab-designer` biên soạn). Lớp không có khoá API vẫn làm được toàn bộ bằng `mock_llm`; có khoá thì chạy thêm với mô hình thật. [Cần bổ sung tài liệu: khoá API Gemini cho lớp và cấu hình phòng máy, đề cương mục 10, điểm cần xác nhận số 4]

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–10 | Kiểm tra môi trường: `pydantic`, (tuỳ chọn) `google-genai` và biến `GEMINI_API_KEY`; nhắc không viết khoá vào notebook | Chạy ô kiểm tra môi trường | CLO3 |
| 10–25 | Phát 5 chuỗi đầu ra giả lập mới (gồm JSON bọc Markdown, thiếu trường, sai nhãn, sai miền) | Chạy hàm `kiem_tra` (Ví dụ 2), giải thích từng nhánh; thêm một quy tắc nghiệp vụ mới | CLO3 |
| 25–55 | Giao bài toán mới (ví dụ: email hỏi đáp tuyển sinh giả lập); yêu cầu mỗi prompt đủ 4 thành phần, có vai trò, few-shot và CoT | Theo cặp: viết 3 prompt và lớp Pydantic cho đầu ra, dựa trên khung Ví dụ 3 | CLO3 |
| 55–80 | Hướng dẫn chạy chuỗi trên 10 bản ghi (đọc bằng Pandas) với `mock_llm` của giảng viên hoặc mô hình thật | Chạy chuỗi, đếm số bản ghi parse hợp lệ ở lần thử đầu và sau vòng phản hồi | CLO3 |
| 80–92 | Nếu có khoá API: so sánh mô tả JSON trong prompt với structured output theo schema; nếu không: so sánh prompt có và không có few-shot trên `mock_llm` | Ghi bảng so sánh tỷ lệ JSON hợp lệ | CLO3 |
| 92–100 | Nhận xét lỗi thường gặp (mục 5); giao về nhà theo đề cương: hoàn thiện chuỗi prompt, JSON parse được 100% | Ghi 5–8 dòng giải thích lỗi gặp phải và cách vòng phản hồi xử lý | CLO3 |

Ghi chú tổng: 100 phút lý thuyết + 100 phút thực hành = 2 giờ + 2 giờ, khớp đề cương tuần 6 (2 LT + 2 TH). Tuần 6 không có quiz (đề cương xếp quiz ở tuần 3, 5, 7, 10, 13). Sản phẩm buổi thực hành là minh chứng CLO3 cho phần bài thực hành của A1; dạng chuỗi prompt JSON với `mock_llm` cũng là dạng của Phần 3 bài giữa kỳ A2 (đề cương mục 7.3).
