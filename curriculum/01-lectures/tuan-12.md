---
id: LEC-12
week: 12
title: "Bài giảng tuần 12: Đánh giá RAG, chat memory và Gemini đa phương thức"
clos: [CLO5, CLO6]
duration: "LT 2 giờ (100 phút) + TH 2 giờ (100 phút), quy ước 1 giờ = 1 tiết 50 phút"
sources: [S01, W09, W23, W26, W43, W46, W97, W98, W104, W109, W110, W111, W112, W113, W114, W115, W116, W117]
---

# Tuần 12 — Đánh giá RAG, chat memory và Gemini đa phương thức

Ghi chú: Tuần 11 đã dựng pipeline RAG có trích dẫn bằng LangChain v1 và để ngỏ ba việc: hội thoại nhiều lượt, đầu vào không phải văn bản, và câu hỏi "pipeline này tốt đến đâu?" (xem Tuần 11). Tuần này trả lời cả ba. Trọng tâm là **bộ Evals** (bộ câu hỏi kiểm thử tự động có đáp án chuẩn): đây là phần nền của tiêu chí T3 trong đồ án A3; Evals cho agent, Guardrails và giám sát production học tiếp ở Tuần 13–14.

Quy ước: `[S01, Chương 4, Module 4.1]` trỏ tới giáo trình S01 (bản Markdown không có số trang); `[W109]`–`[W117]` mở ngày 2026-12-18; với nhiều trang, công cụ trả bản lưu đệm và ngày lưu được ghi kèm ở mục 8. Máy biên soạn: Python 3.13.18, `langchain` 1.7.0, `langchain-core` 1.9.5, `langgraph` 1.3.4, pandas 3.0.5, scikit-learn 1.10.0, **không có** khoá API: Ví dụ 1, 3–6 **đã chạy** với mô hình giả lập, kết quả chép nguyên văn; mọi đoạn gọi Gemini thật ghi rõ **"mã minh hoạ, chưa chạy"**. Kho "quy định nội bộ" là dữ liệu giả lập.

## 1. Mục tiêu bài học
Sau buổi học, sinh viên có thể:
- Giải thích cơ chế Chat Memory theo thread (checkpointer, `thread_id`) và ba chiến lược giữ lịch sử gọn (cắt, xoá, tóm tắt) [S01, Chương 4, Module 4.1][W109] — *CLO6, Bloom 2*
- Cài đặt hội thoại nhiều lượt bằng `create_agent(..., checkpointer=InMemorySaver())` và ước lượng số token lịch sử theo số lượt [W109] — *CLO6, Bloom 3*
- Viết lời gọi Gemini đa phương thức (ảnh, PDF, âm thanh) bằng `google-genai` và ước lượng chi phí token của từng loại đầu vào [S01, Chương 4, Module 4.1][W110][W111][W112] — *CLO6, Bloom 3*
- Xây bộ câu hỏi vàng và tính Hit@k, Recall@k, MRR, tỷ lệ đúng, độ trễ p50/p95 [S01, Chương 4, Module 4.3][W116][W117][W23] — *CLO5, Bloom 3*
- Thiết kế LLM judge có đầu ra cấu trúc và đo độ đồng thuận của judge với người chấm (tỷ lệ khớp, Cohen's kappa) [W114][W115][W26] — *CLO5, Bloom 4*
- Phân loại lỗi của hệ RAG (truy xuất, sinh, từ chối, bộ nhớ) và đánh giá một đề xuất cải tiến bằng chạy lại Evals [W97][W116] — *CLO5, Bloom 5*

## 2. Kiến thức tiên quyết
- Pipeline RAG hai pha, `similarity_search_with_score`, ngưỡng từ chối, câu từ chối cố định (xem Tuần 11, mục 3.6–3.7) [W98].
- `create_agent(model, tools, system_prompt)` và mô hình giả lập `FakeMessagesListChatModel` (xem Tuần 11, Ví dụ 6).
- Gọi Gemini bằng `google-genai`, `client.chats.create` cho hội thoại nhiều lượt, đầu ra JSON theo schema Pydantic (xem Tuần 6, mục 3.5–3.6) [W43][W46].
- Precision, Recall, ma trận nhầm lẫn; chia train/dev/test để tránh quá khớp (*overfitting*) (xem Tuần 3) [W26].
- pandas: `DataFrame`, `quantile` (xem Tuần 2) [W23].

## 3. Nội dung

### 3.1 Từ "RAG chạy được" đến "RAG đo được"
Giáo trình đặt Chat Memory và AI đa phương thức trong Module 4.1 (kiến trúc RAG), còn đánh giá tự động thuộc Module 4.3: "Xây dựng bộ kiểm thử đánh giá tự động trước khi phát hành (Start with evals); giám sát liên tục độ trễ (latency), tỷ lệ lỗi, chi phí token và chất lượng phản hồi thực tế" [S01, Chương 4, Module 4.1; Module 4.3]. Đồ án Chương 4 yêu cầu bộ Evals "gồm ít nhất 20 câu hỏi mẫu đo lường độ chính xác và độ trễ phản hồi" và tiêu chí chấm "có báo cáo kết quả chạy bộ kiểm thử tự động 20 câu hỏi (tỷ lệ đúng, latency)" [S01, Chương 4, Bài thực hành Chương 4].

Ba chủ đề của tuần gắn với nhau: thêm bộ nhớ hay thêm ảnh/PDF đều **thay đổi hệ thống**, và chỉ bộ Evals cho biết thay đổi đó làm hệ tốt lên hay tệ đi.

### 3.2 Chat Memory cho hội thoại nhiều lượt
> Định nghĩa: Bộ nhớ ngắn hạn (*short-term memory*) "cho phép ứng dụng nhớ các tương tác trước đó **trong một thread hay một cuộc hội thoại**"; thread gom các tương tác của một phiên [W109].

**Vì sao cần.** Mỗi lời gọi mô hình chỉ xử lý những tin nhắn được gửi trong lời gọi đó. Ví dụ 1 cho thấy: không có bộ nhớ, câu hỏi thứ hai "Bạn còn nhớ tên tôi không?" đến mô hình như một tin nhắn đơn lẻ. Muốn mô hình "nhớ", ứng dụng phải lưu lịch sử và gửi lại phần cần thiết ở mỗi lượt. Với SDK `google-genai`, trình hỗ trợ chat làm việc này: `client.chats.create(model=...)` rồi `chat.send_message(...)` [W46]. Mã minh hoạ, **chưa chạy** (`MODEL` là tên mô hình chốt ở Tuần 6):

```python
from google import genai
client = genai.Client()                                   # đọc khoá từ biến môi trường [W46]
chat = client.chats.create(model=MODEL)
chat.send_message("Tôi tên là Lan, làm ở phòng kế toán.")
print(chat.send_message("Tôi làm ở phòng nào?").text)      # lượt trước đã được trình hỗ trợ chat lưu
```

**Trong LangChain v1** bộ nhớ ngắn hạn gắn vào agent qua tham số `checkpointer` của `create_agent` (ví dụ `InMemorySaver` từ `langgraph.checkpoint.memory`); trạng thái được lưu qua checkpointer nên một thread có thể tiếp tục về sau. Mỗi lời gọi kèm cấu hình `{"configurable": {"thread_id": "..."}}`; cùng `thread_id` thì dùng chung lịch sử, khác `thread_id` thì tách biệt [W109] (mã đầy đủ ở Ví dụ 1). `InMemorySaver` giữ dữ liệu trong RAM, mất khi tắt tiến trình. Cho production, tài liệu dùng `PostgresSaver` (gói `langgraph-checkpoint-postgres`), gọi `checkpointer.setup()` để tạo bảng [W109]. Trong dịch vụ FastAPI (Tuần 10), `thread_id` thường là mã phiên của người dùng; **không** dùng chung một `thread_id` cho mọi người dùng, nếu không lịch sử của người này lọt sang người khác.

**Lịch sử dài là vấn đề.** Tài liệu LangChain nêu: lịch sử đầy đủ có thể không vừa cửa sổ ngữ cảnh (*context window*), gây mất ngữ cảnh hoặc lỗi; mô hình còn làm việc kém trên ngữ cảnh dài, bị "phân tâm" bởi nội dung cũ hoặc lạc đề, đồng thời phản hồi chậm hơn và đắt hơn [W109]. Ước lượng số token đầu vào ở lượt thứ $i$ khi gửi lại toàn bộ lịch sử (mô hình đơn giản do bài đặt ra):

$$
T_i = s + (u + a)(i - 1) + u, \qquad \sum_{i=1}^{n} T_i = n(s + u) + (u + a)\frac{n(n-1)}{2}
$$

Trong đó: $s$ là số token của system prompt (và ngữ cảnh cố định), $u$ là số token trung bình một câu hỏi, $a$ là số token trung bình một câu trả lời, $n$ là số lượt. $T_i$ tăng tuyến tính theo $i$, còn **tổng** token cả phiên tăng theo $n^2$ (Ví dụ 2).

**Ba chiến lược** [W109]:
1. **Cắt** (*trim*): chỉ giữ các tin nhắn gần nhất trước mỗi lần gọi mô hình; trong `create_agent` làm bằng middleware `@before_model`.
2. **Xoá** (*delete*): xoá hẳn tin nhắn khỏi trạng thái bằng `RemoveMessage(id=...)` hoặc `RemoveMessage(id=REMOVE_ALL_MESSAGES)`. Lịch sử còn lại phải hợp lệ: một số nhà cung cấp yêu cầu lịch sử bắt đầu bằng tin nhắn người dùng, và mỗi lời gọi công cụ phải có kết quả tương ứng.
3. **Tóm tắt** (*summarize*): thay phần lịch sử cũ bằng bản tóm tắt do mô hình viết, ví dụ `SummarizationMiddleware(model=..., trigger=("tokens", 4000), keep=("messages", 20))` — tóm tắt khi vượt 4000 token, giữ nguyên 20 tin nhắn gần nhất.

Đánh đổi: cắt rẻ và đơn giản nhưng **quên hẳn** thông tin cũ (Ví dụ 1c: cắt xong thì mất tên người dùng); tóm tắt giữ được ý chính nhưng tốn thêm một lượt gọi mô hình và có thể tóm sai.

**Bộ nhớ và RAG.** Câu hỏi nối tiếp như "Còn phải đổi sau bao lâu?" (sau câu hỏi về mật khẩu) gần như không có từ khoá nào; nếu đem nguyên câu đi truy xuất thì retriever dễ trả đoạn sai. Cách xử lý là **tăng cường truy vấn** (*query enhancement*): viết lại câu hỏi mơ hồ hoặc thêm ngữ cảnh vào truy vấn trước khi truy xuất — một thành phần của Hybrid RAG [W97]. Ví dụ 6 đo được tác động của việc này (câu Q03). Đây cũng là lý do bộ câu hỏi vàng phải có loại **câu nối tiếp** kèm lịch sử.

### 3.3 Gemini đa phương thức qua `google-genai`
Giáo trình yêu cầu "khai thác API hệ sinh thái Google Gemini để xử lý và suy luận đồng thời trên dữ liệu văn bản, hình ảnh, âm thanh và video trong cùng một luồng ứng dụng" [S01, Chương 4, Module 4.1]. Với SDK `google-genai` (SDK được khuyến nghị thay `google-generativeai` [W09]), cách làm chung là: `contents` của `generate_content` là **danh sách các phần**, mỗi phần là văn bản, một tệp đã tải lên, hoặc dữ liệu nhị phân bọc bằng `types.Part.from_bytes(data=..., mime_type=...)` [W110].

Hai cách đưa tệp vào: **nhúng trực tiếp** (dữ liệu nhị phân đi kèm yêu cầu) hoặc **Files API** `client.files.upload(file=...)` (tải tệp lên trước rồi tham chiếu). Giới hạn khác nhau theo loại dữ liệu:
- **Ảnh và âm thanh:** khi nhúng trực tiếp, tổng yêu cầu (prompt văn bản, system instruction và dữ liệu nhúng) tối đa 20 MB; yêu cầu lớn hơn phải dùng Files API, và Files API cũng hiệu quả hơn khi dùng lại cùng một tệp nhiều lần [W110][W112].
- **PDF:** tối đa 50 MB hoặc 1000 trang, giới hạn này áp dụng cho **cả** nhúng trực tiếp lẫn Files API; nhúng trực tiếp hợp với tài liệu nhỏ hoặc xử lý tạm thời, còn Files API được khuyên dùng cho tệp lớn hoặc khi dùng lại một tài liệu qua nhiều yêu cầu, hội thoại nhiều lượt [W111].

Thông số (ba trang thuộc "Generate Content API (Legacy)", cùng API Tuần 6 dùng):

| Loại | MIME tiêu biểu | Giới hạn | Token | Nguồn |
|---|---|---|---|---|
| Ảnh | `image/png`, `image/jpeg`, `image/webp`, `image/heic`, `image/heif` | tối đa 3.600 tệp ảnh/yêu cầu | 258 nếu cả hai chiều ≤ 384 px; lớn hơn thì chia ô 768×768, mỗi ô 258 | [W110] |
| PDF | `application/pdf` | tối đa 50 MB hoặc 1000 trang | 258 mỗi trang | [W111] |
| Âm thanh | `audio/wav`, `audio/mp3`, `audio/flac`, `audio/webm`... (13 loại) | tối đa 9,5 giờ/prompt | 32 mỗi giây | [W112] |

Những điểm cần nhớ:
- **Ảnh:** số ô ước lượng bằng đơn vị cắt $c \approx \lfloor \min(W, H)/1{,}5 \rfloor$, chia mỗi chiều cho $c$ rồi nhân lại (960×540: $c = 360$, $3 \times 2 = 6$ ô); đặt prompt văn bản **sau** phần ảnh; `media_resolution` quyết định số token tối đa mỗi ảnh [W110].
- **PDF:** mô hình đọc được "văn bản, hình ảnh, sơ đồ, biểu đồ và bảng"; **chỉ PDF** được hiểu theo dạng hiển thị, loại tài liệu khác bị trích thành văn bản thuần [W111].
- **Âm thanh:** tóm tắt, hỏi đáp, phiên âm, dịch, mốc thời gian `MM:SS`; chưa hỗ trợ phiên âm thời gian thực [W112]. Video: giáo trình có nêu [S01, Chương 4, Module 4.1], bài này không đi sâu.

Mã minh hoạ, **chưa chạy** (cú pháp theo [W110][W111][W112]; schema Pydantic theo Tuần 6 [W43]). Bối cảnh: trợ lý kế toán đọc ảnh chụp hoá đơn và tóm tắt ghi âm cuộc họp (dữ liệu giả lập).

```python
import pathlib
from google import genai
from google.genai import types
from pydantic import BaseModel

client = genai.Client()

class HoaDon(BaseModel):                       # schema đầu ra (Tuần 6)
    ten_nguoi_ban: str
    ngay: str
    tong_tien_vnd: int

# (1) Ảnh nhúng trực tiếp: phần ảnh trước, prompt sau [W110]
anh = pathlib.Path("hoa_don.jpg").read_bytes()
r1 = client.models.generate_content(
    model=MODEL,
    contents=[types.Part.from_bytes(data=anh, mime_type="image/jpeg"),
              "Trích tên người bán, ngày và tổng tiền (đồng) từ hoá đơn này."],
    config={"response_mime_type": "application/json",
            "response_json_schema": HoaDon.model_json_schema()})
hd = HoaDon.model_validate_json(r1.text)        # vẫn phải kiểm tra [W43]

# (2) Âm thanh qua Files API [W112]; PDF làm tương tự với mime_type="application/pdf" [W111]
ghi_am = client.files.upload(file="hop-giao-ban.mp3")
r2 = client.models.generate_content(
    model=MODEL, contents=[ghi_am, "Tóm tắt các quyết định trong cuộc họp, mỗi ý kèm mốc thời gian MM:SS."])
print(hd, r2.text, sep="\n---\n")
```

**Đa phương thức và RAG.** Cách đơn giản nhất cho đồ án: chuyển ảnh/âm thanh thành văn bản bằng Gemini (trích trường hoá đơn, phiên âm), rồi đưa văn bản đó vào truy vấn hoặc vào kho RAG như Tuần 11. Embedding đa phương thức `gemini-embedding-2` đã nêu ở Tuần 11 [W104]; bài này không dùng. **Bảo mật:** gửi ảnh hoá đơn, PDF quy chế hay ghi âm họp là gửi dữ liệu tới máy chủ Google; ràng buộc dữ liệu ở Tuần 10 (mục 3.5) áp dụng nguyên vẹn, và tài liệu mức "Mật" trong kho mẫu không được gửi qua dịch vụ AI trực tuyến.

### 3.4 Bộ Evals: tập dữ liệu, câu hỏi vàng và các loại evaluator
Các khái niệm theo tài liệu đánh giá của LangSmith [W116]:
- **Tập dữ liệu** (*dataset*) là tập các **ví dụ** (*example*) dùng để đánh giá ứng dụng; mỗi ví dụ là một cặp đầu vào kiểm thử và **đầu ra tham chiếu** (*reference output*). Đầu ra tham chiếu không đưa vào ứng dụng, chỉ evaluator dùng.
- **Evaluator**: trang liệt kê năm cách chấm — con người; mã (*code evaluator*, hàm quy tắc xác định); **LLM-as-judge** (dùng LLM chấm đầu ra, quy tắc chấm viết trong prompt); mô hình quyết định (*decision model*); *pairwise* (so đầu ra của hai phiên bản ứng dụng). Bài này dùng ba loại: mã, LLM-as-judge và con người.
- **Offline** chạy trên tập ví dụ có đầu ra tham chiếu; **online** chạy trên vết (*trace*) production, không có đầu ra tham chiếu.
- **Kiểm thử hồi quy** (*regression testing*): bảo đảm phiên bản mới không làm giảm chất lượng.
- Khởi đầu: "tạo 10–20 ví dụ chất lượng cao, bao phủ các tình huống phổ biến và trường hợp biên"; ở phần khái niệm, trang còn gợi ý 5–10 ví dụ "tốt" cho mỗi thành phần quan trọng.

Trong bài này, **câu hỏi vàng** (*golden question*) là một ví dụ offline gồm: câu hỏi (kèm lịch sử nếu là câu nối tiếp), đáp án chuẩn, **bằng chứng** (chuỗi văn bản phải có trong đoạn truy xuất đúng) và **loại**. Gán nhãn bằng chuỗi bằng chứng thay vì mã chunk giúp nhãn vẫn đúng khi đổi `chunk_size` — mã chunk thay đổi theo cách chia, nội dung thì không.

Năm loại câu nên có: **trực tiếp** (luồng cơ bản), **diễn đạt khác** (người dùng không dùng từ của văn bản, ví dụ "password" thay "mật khẩu"), **nối tiếp** (kiểm Chat Memory + truy xuất), **suy luận** (phải kết hợp, tính toán: 12 + 1 = 13 ngày phép), **ngoài phạm vi** (kiểm từ chối); câu tấn công prompt injection để dành cho Tuần 14. Ví dụ 6 có đủ năm loại.

Quy mô: lab tuần này ≥10 câu, đồ án ≥20 câu [S01, Chương 4, Bài thực hành Chương 4]; nên có cả câu ngoài phạm vi để đo từ chối. **Chú ý cỡ mẫu:** với 10 câu, mỗi câu là 10 điểm phần trăm; chênh 20 điểm phần trăm giữa hai cấu hình chỉ là 2 câu.

```mermaid
flowchart LR
  V["Câu hỏi vàng (input, lịch sử, đáp án chuẩn, bằng chứng, loại)"] --> H["Hệ RAG (cấu hình A/B)"]
  H --> K["Kết quả: top-k + điểm, câu trả lời, thời gian"]
  K --> E1["Evaluator mã: hạng bằng chứng, từ khoá, câu từ chối"]
  K --> E2["LLM judge: đúng so với đáp án chuẩn, bám ngữ cảnh"]
  E1 --> B["Bảng chỉ số: Hit@k, MRR, tỷ lệ đúng, từ chối, p50/p95"]
  E2 --> B
  B --> P["Phân tích lỗi -> đề xuất -> chạy lại (hồi quy)"]
```

### 3.5 Các chỉ số: truy xuất, câu trả lời, độ trễ
**Chỉ số truy xuất** (chỉ tính trên câu trong phạm vi). Ký hiệu $G_q$ là tập đoạn đúng của câu $q$, $R_q^{(k)}$ là $k$ đoạn đầu do retriever trả về, $r_q$ là hạng của đoạn đúng **đầu tiên** ($r_q = \infty$ nếu không có), $|Q|$ là số câu:

$$
\text{Hit@}k = \frac{1}{|Q|}\sum_{q} \mathbb{1}\big[G_q \cap R_q^{(k)} \neq \varnothing\big], \qquad
\text{Recall@}k = \frac{1}{|Q|}\sum_{q} \frac{|G_q \cap R_q^{(k)}|}{|G_q|}
$$

$$
\text{Precision@}k = \frac{1}{|Q|}\sum_{q} \frac{|G_q \cap R_q^{(k)}|}{k}, \qquad
\text{MRR} = \frac{1}{|Q|}\sum_{q} \frac{1}{r_q} \quad \Big(\tfrac{1}{\infty} := 0\Big)
$$

Hit@k (bài gọi là "tỷ lệ trúng") và Precision@k là quy ước của bài; Recall@k là recall quen thuộc — tỷ lệ phần tử liên quan được tìm thấy (xem Tuần 3) [W26] — giới hạn ở $k$ đoạn đầu. **MRR** (*Mean Reciprocal Rank*) theo định nghĩa của TREC: điểm mỗi câu là nghịch đảo của hạng mà tại đó câu trả lời đúng đầu tiên xuất hiện, bằng 0 nếu không có; điểm của một lần chạy là trung bình trên các câu [W117]. Hit@k cho biết "có lấy được không", MRR cho biết thêm "lấy được ở hạng nào" — điều quan trọng khi prompt ngắn hoặc mô hình chú ý nhiều hơn vào đoạn đầu.

**Chỉ số câu trả lời.**
- **Tỷ lệ đúng** (*correctness*): số câu trả lời đúng / tổng số câu. "Đúng" xác định bằng evaluator mã (có đủ từ khoá của đáp án chuẩn; câu ngoài phạm vi thì phải đúng câu từ chối) hoặc bằng LLM judge so với đáp án chuẩn — evaluator "Correctness" của LangSmith cần đáp án tham chiếu trong tập dữ liệu [W115].
- **Tỷ lệ từ chối đúng**: trên các câu ngoài phạm vi; nên báo cáo riêng vì gộp chung sẽ che lỗi.
- Ba evaluator **không cần** đáp án tham chiếu [W115]: *Relevance* (câu trả lời có giải quyết câu hỏi không), *Groundedness* (câu trả lời có khớp tài liệu truy xuất không — kiểm ảo giác), *Retrieval relevance* (tài liệu truy xuất có liên quan câu hỏi không).
- Bài báo RAGAS đề xuất đánh giá **không cần đáp án tham chiếu** vì thực tế thường không có dữ liệu do người gán nhãn [W113, mục 1, 3]. Chỉ số *faithfulness* [W113, mục 3]:

$$
F = \frac{|V|}{|S|}
$$

Trong đó: LLM tách câu trả lời thành tập phát biểu $S$; $V \subseteq S$ là các phát biểu suy ra được từ ngữ cảnh. Câu trả lời có 4 phát biểu, 3 có căn cứ thì $F = 0{,}75$. Hai chỉ số còn lại: *answer relevance* (trung bình cosine giữa câu hỏi gốc và các câu hỏi LLM sinh ngược từ câu trả lời) và *context relevance* (tỷ lệ câu trong ngữ cảnh thực sự cần để trả lời) [W113, mục 3]. Trên bộ WikiEval, độ chính xác so với người chấm của RAGAS là 0,95 / 0,78 / 0,70 cho ba chỉ số [W113, mục 4, Bảng 1] — chỉ số tự động vẫn sai một phần.

**Độ trễ** (*latency*). Giáo trình yêu cầu giám sát liên tục độ trễ [S01, Chương 4, Module 4.3]. Báo cáo **trung vị p50** và **phân vị p95** thay vì chỉ trung bình: trung bình bị kéo bởi vài lần chậm bất thường, p95 cho biết 95% yêu cầu nhanh hơn mức nào. Dùng `quantile(q)` của pandas (`DataFrame.quantile`, tương tự cho `Series`), mặc định nội suy tuyến tính (`interpolation='linear'`) [W23]: sắp xếp $n$ giá trị tăng dần $x_{(0)} \le \dots \le x_{(n-1)}$, đặt $h = (n-1)q$,

$$
Q(q) = x_{(\lfloor h \rfloor)} + \big(h - \lfloor h \rfloor\big)\big(x_{(\lfloor h \rfloor + 1)} - x_{(\lfloor h \rfloor)}\big)
$$

Đo riêng thời gian truy xuất và thời gian gọi LLM: tài liệu LangChain lưu ý hiệu năng bước truy xuất (thời gian phản hồi API, truy vấn cơ sở dữ liệu) cũng ảnh hưởng độ trễ, bên cạnh thời gian suy luận của LLM [W97]. Lần gọi đầu thường chậm hơn (khởi động); ghi chú điều này hoặc chạy "làm nóng" trước khi đo.

### 3.6 LLM judge: cách dùng, thiên lệch và độ đồng thuận
Bài báo "Judging LLM-as-a-Judge" của Zheng và cộng sự (NeurIPS 2023) phân biệt ba kiểu judge [W114, mục 3.1]:
- **So sánh cặp** (*pairwise comparison*): judge nhận câu hỏi và hai câu trả lời, chọn câu tốt hơn hoặc hoà.
- **Chấm một câu trả lời** (*single answer grading*): judge cho điểm trực tiếp một câu trả lời.
- **Chấm có tham chiếu** (*reference-guided grading*): cung cấp lời giải tham chiếu khi có. Bộ câu hỏi vàng của chúng ta thuộc kiểu này.

Bốn hạn chế được bài báo nêu [W114, mục 3.3]: **thiên lệch vị trí** (ưu ái một vị trí), **thiên lệch độ dài** (ưu ái câu trả lời dài dòng), **tự đề cao** (có thể ưu ái câu trả lời do chính mình sinh; bài báo nêu khả năng này nhưng do dữ liệu hạn chế và chênh lệch nhỏ nên chưa kết luận được là có), và **năng lực hạn chế khi chấm toán, suy luận**. Biện pháp giảm thiểu [W114, mục 3.4]: gọi judge hai lần **đổi chỗ** hai câu trả lời và chỉ tính thắng khi hai lần nhất quán; thêm ví dụ few-shot (ba ví dụ chấm nâng độ nhất quán vị trí của GPT-4 từ 65,0% lên 77,5%); chain-of-thought (judge tự giải trước rồi mới chấm); đưa lời giải tham chiếu vào prompt judge. Kết quả chính: judge mạnh như GPT-4 đạt **trên 80% đồng thuận** với sở thích của con người, ngang mức đồng thuận giữa hai người [W114, Tóm tắt; mục 1]. Lưu ý cách đo: con số này là của **so sánh cặp** và chỉ tính trên các phiếu **không hoà** (thiết lập S2: GPT-4–người 85%, người–người 81%); khi tính cả phiếu hoà và phiếu không nhất quán (thiết lập S1) thì chỉ khoảng 66% và 63% [W114, mục 4.2, Bảng 5].

Thực hành trong hướng dẫn LangSmith [W115]: mỗi judge trả về **đầu ra có cấu trúc** gồm trường giải thích và một kết luận boolean; trường giải thích đặt **trước** để mô hình lập luận trước khi kết luận, prompt yêu cầu giải thích từng bước. Đồ án có thể dùng LangSmith hoặc tự viết bằng pandas như Ví dụ 6; điều bắt buộc là cách chấm minh bạch và lặp lại được.

**Đừng tin judge khi chưa đo nó.** Lấy một mẫu (ví dụ 12–20 câu), người chấm độc lập rồi so với judge:
- **Tỷ lệ khớp** $p_o$: tỷ lệ câu mà hai bên cho cùng nhãn.
- **Cohen's kappa** — `sklearn.metrics.cohen_kappa_score`, dùng để so nhãn của hai người gán; giá trị từ $-1$ đến $1$, trên 0,8 thường coi là đồng thuận tốt, bằng 0 hoặc thấp hơn là không đồng thuận (như gán ngẫu nhiên) [W26]. Với nhãn nhị phân:

$$
\kappa = \frac{p_o - p_e}{1 - p_e}, \qquad p_e = p_1^{A} p_1^{B} + (1 - p_1^{A})(1 - p_1^{B})
$$

Trong đó: $p_1^{A}$, $p_1^{B}$ là tỷ lệ nhãn "đạt" của người chấm A và judge B; $p_e$ là tỷ lệ khớp kỳ vọng nếu hai bên gán độc lập theo đúng tỷ lệ đó. Công thức cho kết quả trùng `cohen_kappa_score` (kiểm ở Ví dụ 5). Kappa quan trọng vì khi phần lớn câu là "đạt", một judge dễ dãi vẫn có tỷ lệ khớp cao.

Mã judge với Gemini — **mã minh hoạ, chưa chạy** (đầu ra JSON theo schema [W43], giải thích trước kết luận [W115], chấm có tham chiếu [W114]):

```python
from pydantic import BaseModel, Field

class PhanXet(BaseModel):
    giai_thich: str = Field(description="Lập luận từng bước, viết TRƯỚC kết luận")
    dat: bool = Field(description="True nếu câu trả lời khớp đáp án chuẩn về nội dung")

MAU_JUDGE = """Bạn là người chấm. So câu trả lời của hệ thống với đáp án chuẩn.
Chỉ xét nội dung sự kiện (con số, điều kiện); không thưởng cho độ dài hay văn phong.
Giải thích từng bước rồi mới kết luận.
Câu hỏi: {cau_hoi}
Đáp án chuẩn: {dap_an}
Câu trả lời của hệ thống: {tra_loi}"""

def judge_gemini(cau_hoi, tra_loi, dap_an):
    r = client.models.generate_content(
        model=MODEL_JUDGE,
        contents=MAU_JUDGE.format(cau_hoi=cau_hoi, dap_an=dap_an, tra_loi=tra_loi),
        config={"response_mime_type": "application/json",
                "response_json_schema": PhanXet.model_json_schema()})
    return PhanXet.model_validate_json(r.text)
```

Để phòng khả năng thiên lệch tự đề cao (bài báo nêu nhưng chưa kết luận [W114, mục 3.3]), nên chọn `MODEL_JUDGE` khác mô hình sinh câu trả lời khi điều kiện cho phép. Để chạy thử pipeline không cần khoá API, dùng judge giả lập **cùng giao diện** (đã chạy): trả `PhanXet` với `dat=True` khi mọi con số trong đáp án chuẩn có trong câu trả lời, đi qua `model_dump_json()` rồi `model_validate_json()` như với JSON thật [W43].

```python
import re
def judge_gia_lap(cau_hoi: str, tra_loi: str, dap_an: str) -> PhanXet:
    so = re.findall(r"\d[\d.]*", dap_an)
    thieu = [s for s in so if s not in tra_loi]
    return PhanXet.model_validate_json(
        PhanXet(giai_thich=f"Số trong đáp án chuẩn: {so}; thiếu: {thieu}.", dat=not thieu).model_dump_json())

print(judge_gia_lap("Đủ 5 năm được nghỉ phép năm bao nhiêu ngày?",
      "Cứ đủ 5 năm làm việc thì số ngày nghỉ phép năm được cộng thêm 1 ngày. [1]", "13 ngày"))
# giai_thich="Số trong đáp án chuẩn: ['13']; thiếu: ['13']." dat=False
```

### 3.7 Phân tích lỗi truy xuất và đề xuất cải tiến
Bảng chỉ số chỉ nói "tệ bao nhiêu"; phân tích lỗi nói "tệ ở đâu". Với mỗi câu sai, đi theo cây quyết định sau (quy trình của bài, dựa trên các cột `hang` và `dung` của Ví dụ 6):

```mermaid
flowchart TD
  S["Câu sai"] --> T{"Ngoài phạm vi?"}
  T -->|"có, không từ chối"| N1["Lỗi ngưỡng / chính sách từ chối"]
  T -->|"không"| H{"Bằng chứng có trong top-k?"}
  H -->|"không"| N2["Lỗi truy xuất: lệch từ vựng, chunk, k, câu nối tiếp thiếu ngữ cảnh"]
  H -->|"có nhưng hạng thấp"| N3["Lỗi xếp hạng / bị ngưỡng chặn nhầm"]
  H -->|"có, hạng 1"| N4["Lỗi sinh: chọn sai câu, thiếu suy luận, không bám ngữ cảnh"]
```

Hướng cải tiến theo nhóm lỗi: câu nối tiếp → thêm lịch sử hoặc viết lại truy vấn (*query enhancement*) [W97][W109]; lệch từ vựng → embedding ngữ nghĩa thật (Tuần 11) [W98], sinh nhiều biến thể truy vấn [W97]; hạng thấp → kiểm tra truy xuất rồi truy xuất lại (*retrieval validation*) [W97]; lỗi sinh → mô hình mạnh hơn, kiểm câu trả lời (*answer validation*) [W97], chấm bằng judge có tham chiếu [W114]; từ chối sai → hiệu chỉnh ngưỡng trên tập **dev riêng**, báo cáo cả hai tỷ lệ.

**Quy trình cải tiến có căn cứ (CLO5):** (1) nêu giả thuyết gắn với một nhóm lỗi; (2) chỉ đổi **một** yếu tố; (3) chạy lại toàn bộ bộ Evals; (4) so bảng chỉ số **và** từng câu — câu nào từ đạt thành không đạt là hồi quy [W116]; (5) kiểm trên câu chưa dùng để chỉnh, vì chỉnh ngưỡng theo chính bộ câu vàng là quá khớp với bộ đó (cùng lý do tách train/dev/test ở Tuần 3).

## 4. Ví dụ minh hoạ
Ví dụ 1, 6 chạy trong thư mục có `kho/`, `nhung_gia.py`, `kho_rag.py` của Tuần 11 (giữ nguyên mã `NhungTuiAmTiet` và `dung_kho`). Kho tuần này gồm ba tệp giả lập; `kho/nghi-phep.md` giữ nguyên Tuần 11, hai tệp còn lại có nội dung đầy đủ như sau (mỗi đoạn cách nhau một dòng trống):

```text
# Quy định công tác phí
Nhân viên đi công tác trong nước được phụ cấp lưu trú 200.000 đồng mỗi ngày. Tiền phòng khách sạn được thanh toán theo hoá đơn, tối đa 1.000.000 đồng mỗi đêm.
Hồ sơ thanh toán công tác phí nộp cho phòng kế toán trong vòng 10 ngày làm việc kể từ ngày về. Quá hạn, phòng kế toán có quyền từ chối thanh toán.
Vé máy bay hạng phổ thông do phòng hành chính đặt; nhân viên không tự mua vé trừ khi được trưởng phòng đồng ý bằng văn bản.

# Quy định bảo mật thông tin
Tài liệu được phân ba mức: Công khai, Nội bộ và Mật. Tài liệu Mật không được gửi ra ngoài công ty dưới bất kỳ hình thức nào, kể cả qua dịch vụ AI trực tuyến.
Mật khẩu tài khoản công ty dài ít nhất 12 ký tự và phải đổi sau mỗi 90 ngày. Không dùng lại 5 mật khẩu gần nhất.
Khi phát hiện sự cố lộ lọt dữ liệu, nhân viên báo ngay cho bộ phận An ninh thông tin qua số máy lẻ 115.
```

Với `dung_kho(200, 40)` kho cho 9 chunk, mỗi đoạn văn một chunk: `bao-mat.md#0..2`, `cong-tac-phi.md#3..5`, `nghi-phep.md#6..8`.

### Ví dụ 1 — Chat Memory với `create_agent` + `InMemorySaver`, và cắt lịch sử [W109] (CLO6 · Bloom 3)
**Đề:** (a) Tạo agent có checkpointer; dùng mô hình giả lập "đọc lịch sử": tìm "tôi tên là X" trong **mọi** tin nhắn người dùng nó nhận và báo số tin nhắn đã thấy. Hỏi trên hai thread `sv-01`, `sv-02`. (b) Lặp lại không có checkpointer. (c) Cắt một lịch sử 8 tin nhắn, giữ system prompt và các tin nhắn gần nhất.

**Lời giải (a)** — đã chạy:

```python
import re
from langchain.agents import create_agent
from langchain_core.language_models.fake_chat_models import FakeMessagesListChatModel
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.outputs import ChatGeneration, ChatResult
from langgraph.checkpoint.memory import InMemorySaver

class MoHinhNhoTen(FakeMessagesListChatModel):
    """Giả lập: tìm 'tôi tên là X' trong MỌI tin nhắn người dùng nhận được; báo số tin nhắn đã thấy."""
    responses: list = []
    def bind_tools(self, tools, **kwargs):
        return self
    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        ten = None
        for m in messages:
            if isinstance(m, HumanMessage):
                g = re.search(r"tôi tên là (\w+)", m.content, re.I)
                ten = g.group(1) if g else ten
        noi_dung = f"Chào {ten}!" if ten else "Tôi chưa biết tên bạn."
        return ChatResult(generations=[ChatGeneration(
            message=AIMessage(content=f"{noi_dung} (đã thấy {len(messages)} tin nhắn)"))])

agent = create_agent(model=MoHinhNhoTen(), tools=[], checkpointer=InMemorySaver())

def hoi(noi_dung, thread_id):
    cfg = {"configurable": {"thread_id": thread_id}}
    kq = agent.invoke({"messages": [{"role": "user", "content": noi_dung}]}, cfg)
    print(f"[{thread_id}] {noi_dung!r:28} -> {kq['messages'][-1].content}")

hoi("Xin chào, tôi tên là Lan.", "sv-01")
hoi("Bạn còn nhớ tên tôi không?", "sv-01")
hoi("Bạn còn nhớ tên tôi không?", "sv-02")
hoi("Cảm ơn bạn.", "sv-01")
```

```text
[sv-01] 'Xin chào, tôi tên là Lan.'  -> Chào Lan! (đã thấy 1 tin nhắn)
[sv-01] 'Bạn còn nhớ tên tôi không?' -> Chào Lan! (đã thấy 3 tin nhắn)
[sv-02] 'Bạn còn nhớ tên tôi không?' -> Tôi chưa biết tên bạn. (đã thấy 1 tin nhắn)
[sv-01] 'Cảm ơn bạn.'                -> Chào Lan! (đã thấy 5 tin nhắn)
```

Đọc kết quả: lượt 2 của `sv-01` thấy 3 tin nhắn (checkpointer nạp lại hỏi + đáp cũ, cộng tin mới) nên tìm được tên; `sv-02` là thread khác, chỉ thấy 1 tin nhắn — lịch sử tách biệt đúng như [W109]; lượt 3 của `sv-01` thấy $2 \times 2 + 1 = 5$ tin nhắn: lịch sử lớn dần theo số lượt (mục 3.2).

**(b)** Bỏ checkpointer (`create_agent(model=MoHinhNhoTen(), tools=[])`) rồi hỏi hai câu như trên — đã chạy: câu thứ hai nhận `Tôi chưa biết tên bạn. (đã thấy 1 tin nhắn)`.

**(c)** Cắt lịch sử bằng hàm tiện ích `trim_messages` của `langchain-core` (đã chạy trên bản 1.9.5; `token_counter=len` nghĩa là đếm **số tin nhắn** thay cho token để dễ quan sát):

```python
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, trim_messages
ls = [SystemMessage("Bạn là trợ lý quy định nội bộ."),
      HumanMessage("Tôi tên là Lan."), AIMessage("Chào Lan!"),
      HumanMessage("Phụ cấp lưu trú bao nhiêu?"), AIMessage("200.000 đồng mỗi ngày [1]."),
      HumanMessage("Còn tiền phòng?"), AIMessage("Tối đa 1.000.000 đồng mỗi đêm [1]."),
      HumanMessage("Nộp hồ sơ trong bao lâu?")]
gon = trim_messages(ls, max_tokens=4, token_counter=len, strategy="last",
                    include_system=True, start_on="human")
for m in gon:
    print(type(m).__name__, "|", m.content)
```

```text
SystemMessage | Bạn là trợ lý quy định nội bộ.
HumanMessage | Còn tiền phòng?
AIMessage | Tối đa 1.000.000 đồng mỗi đêm [1].
HumanMessage | Nộp hồ sơ trong bao lâu?
```

**Nhận xét:** Còn đúng 4 tin nhắn, giữ system prompt, mở đầu phần hội thoại bằng tin nhắn người dùng — đúng yêu cầu "lịch sử còn lại phải hợp lệ" [W109]. Cái giá: tên "Lan" đã bị cắt. Nếu thông tin cũ còn cần (tên, mã nhân viên), dùng tóm tắt hoặc lưu riêng thông tin đó thay vì chỉ cắt. Mô hình giả lập kiểm chứng **cơ chế** lưu/nạp lịch sử, không kiểm chứng chất lượng hội thoại.

### Ví dụ 2 — Ước lượng token: lịch sử hội thoại và đầu vào đa phương thức [W109][W110][W111][W112] (CLO6 · Bloom 3)
**Đề:** (a) Trợ lý có system prompt + ngữ cảnh cố định $s = 300$ token, mỗi câu hỏi $u = 50$, mỗi câu trả lời $a = 150$ token, phiên dài $n = 20$ lượt. Tính token đầu vào ở lượt 20 và tổng cả phiên khi gửi lại toàn bộ lịch sử; lượt nào vượt ngưỡng 4000 token của ví dụ `SummarizationMiddleware` [W109] (so sánh xấp xỉ: ngưỡng của middleware tính trên các tin nhắn trong trạng thái agent, còn $T_i$ ở đây gồm cả system prompt và ngữ cảnh cố định)? (b) Nếu chỉ giữ 3 lượt gần nhất (6 tin nhắn), tổng giảm bao nhiêu phần trăm? (c) Ước lượng token cho: ảnh 300×200, ảnh 960×540, ảnh 1920×1080, PDF 12 trang, ghi âm 2 phút 30 giây.

**Lời giải.**
- (a) $T_{20} = 300 + 200 \times 19 + 50 = 4150$ token. Tổng: $20 \times 350 + 200 \times \frac{20 \times 19}{2} = 7000 + 38000 = 45000$ token. $T_i \ge 4000 \Leftrightarrow 350 + 200(i-1) \ge 4000 \Leftrightarrow i \ge 19{,}25$, nên lượt 20 là lượt đầu vượt 4000.
- (b) Lượt 1–4 như cũ: 350, 550, 750, 950; từ lượt 4 trở đi mỗi lượt $300 + 600 + 50 = 950$. Tổng $350 + 550 + 750 + 17 \times 950 = 17800$ token, giảm $1 - 17800/45000 \approx 60{,}4\%$.
- (c) Theo [W110]: ảnh 300×200 có cả hai chiều ≤ 384 nên 258 token. Ảnh 960×540: $c = \lfloor 540/1{,}5 \rfloor = 360$; $960/360 \approx 2{,}67 \to 3$, $540/360 = 1{,}5 \to 2$ (làm tròn lên, khớp ví dụ $3 \times 2$ của trang); 6 ô × 258 = 1548 token. Ảnh 1920×1080: $c = 720$; $2{,}67 \to 3$, $1{,}5 \to 2$; cũng 6 ô = 1548 token. PDF 12 trang: $12 \times 258 = 3096$ token [W111]. Ghi âm 150 giây: $150 \times 32 = 4800$ token [W112].

(Mọi số đã kiểm bằng Python.) **Nhận xét:** tài liệu ghi công thức ô ảnh là "xấp xỉ", nên đây là ước lượng để lập ngân sách, không phải hoá đơn. Một ghi âm 2,5 phút đã ngang 4800 token — lớn hơn cả lịch sử 19 lượt chat ở (a). Nếu một tệp như vậy nằm trong lịch sử được gửi lại ở mỗi lượt thì chi phí của nó nhân theo số lượt; vì thế nên chuyển tệp thành văn bản ngắn (trích trường, tóm tắt) một lần rồi đưa phần văn bản đó vào lịch sử.

### Ví dụ 3 — Tính tay Hit@k, Recall@k, Precision@k, MRR [W117][W26] (CLO5 · Bloom 3)
**Đề:** 5 câu hỏi, tập đoạn đúng và top-5 do retriever trả về:

| Câu | Đoạn đúng $G_q$ | Top-5 trả về |
|---|---|---|
| q1 | {c2} | c2, c7, c4, c1, c9 |
| q2 | {c5} | c3, c8, c5, c1, c2 |
| q3 | {c4, c6} | c6, c1, c9, c4, c2 |
| q4 | {c9} | c1, c2, c3, c4, c5 |
| q5 | {c1, c8} | c7, c8, c1, c3, c5 |

Tính Hit@1, Hit@3, Recall@3, Recall@5, Precision@3, MRR.

**Lời giải.**
- Bước 1 — hạng đoạn đúng đầu tiên: q1 = 1, q2 = 3, q3 = 1 (c6), q4 = không có, q5 = 2 (c8).
- Bước 2 — Hit@1 = trúng ở q1, q3 = 2/5 = 0,4. Hit@3 = q1, q2, q3, q5 = 4/5 = 0,8.
- Bước 3 — Recall@3 từng câu: q1 = 1, q2 = 1, q3 = 1/2 (chỉ c6 trong top-3, c4 ở hạng 4), q4 = 0, q5 = 2/2 = 1. Trung bình $(1 + 1 + 0{,}5 + 0 + 1)/5 = 0{,}7$. Recall@5: q3 lên 1, nên $(1 + 1 + 1 + 0 + 1)/5 = 0{,}8$.
- Bước 4 — Precision@3: $(\tfrac13 + \tfrac13 + \tfrac13 + 0 + \tfrac23)/5 = \tfrac{5/3}{5} \approx 0{,}333$.
- Bước 5 — MRR $= (1 + \tfrac13 + 1 + 0 + \tfrac12)/5 = 2{,}8333/5 \approx 0{,}567$ (quy ước TREC: không có đoạn đúng thì 0 [W117]).

**Nhận xét:** Hit@3 = 0,8 trông tốt, nhưng MRR 0,567 cho thấy đoạn đúng thường không ở hạng 1; Recall@3 < Hit@3 vì q3 cần **hai** đoạn mà chỉ lấy được một. Precision@3 thấp là bình thường khi mỗi câu chỉ có 1–2 đoạn đúng. (Đã kiểm bằng Python.)

### Ví dụ 4 — Độ trễ: trung bình, p50, p95 [W23][S01, Chương 4, Module 4.3] (CLO5 · Bloom 3)
**Đề:** Bộ Evals 20 câu đo được độ trễ đầu-cuối (giây): 1,2; 1,4; 1,1; 1,3; 1,5; 1,2; 1,6; 1,3; 1,4; 1,2; 1,1; 1,5; 1,3; 1,4; 1,2; 1,6; 1,3; 6,8; 1,4; 9,5. Tính trung bình, p50, p95 (nội suy tuyến tính như pandas). Mục tiêu nhóm đặt ra: "p95 ≤ 3 giây". Đạt không?

**Lời giải.**
- Bước 1 — sắp xếp: 1,1; 1,1; 1,2; 1,2; 1,2; 1,2; 1,3; 1,3; 1,3; 1,3; 1,4; 1,4; 1,4; 1,4; 1,5; 1,5; 1,6; 1,6; 6,8; 9,5 (chỉ số 0–19).
- Bước 2 — trung bình $= 40{,}3/20 = 2{,}015$ giây.
- Bước 3 — p50: $h = 19 \times 0{,}5 = 9{,}5$; $Q = x_{(9)} + 0{,}5(x_{(10)} - x_{(9)}) = 1{,}3 + 0{,}5 \times 0{,}1 = 1{,}35$ giây.
- Bước 4 — p95: $h = 19 \times 0{,}95 = 18{,}05$; $Q = 6{,}8 + 0{,}05 \times (9{,}5 - 6{,}8) = 6{,}935$ giây.
- Bước 5 — 18/20 = 90% yêu cầu ≤ 3 giây, p95 = 6,935 > 3: **không đạt**.

```python
import pandas as pd
lat = pd.Series([1.2,1.4,1.1,1.3,1.5,1.2,1.6,1.3,1.4,1.2,1.1,1.5,1.3,1.4,1.2,1.6,1.3,6.8,1.4,9.5])
print(lat.mean(), lat.quantile(0.5), lat.quantile(0.95))
```

```text
2.0149999999999997 1.35 6.935000000000001
```

**Nhận xét:** Trung bình 2,0 giây che hai lần chậm 6,8 và 9,5 giây (bỏ chúng, trung bình còn 1,33 giây). Báo cáo p50, p95 và **xem từng câu chậm** (khởi động, agent gọi công cụ nhiều lần, lỗi mạng). Với 20 mẫu, p95 nằm giữa hai giá trị lớn nhất nên rất nhạy với một lần chậm.

### Ví dụ 5 — Độ đồng thuận giữa LLM judge và người chấm [W26][W114] (CLO5 · Bloom 4)
**Đề:** 12 câu trả lời được giảng viên và LLM judge chấm độc lập (1 = đạt, 0 = không đạt):

| Câu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Người | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | 1 |
| Judge | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 1 |

Tính tỷ lệ khớp, $p_e$, Cohen's kappa; nhận xét judge có dùng được để thay người chấm không.

**Lời giải.**
- Bước 1 — khớp ở 10/12 câu (lệch ở câu 3 và 11): $p_o = 0{,}8333$.
- Bước 2 — người cho "đạt" 8/12, judge 10/12: $p_e = \tfrac{8}{12}\cdot\tfrac{10}{12} + \tfrac{4}{12}\cdot\tfrac{2}{12} = \tfrac{80 + 8}{144} = 0{,}6111$.
- Bước 3 — $\kappa = (0{,}8333 - 0{,}6111)/(1 - 0{,}6111) = 0{,}2222/0{,}3889 = 0{,}5714$.
- Bước 4 — ma trận nhầm lẫn (hàng: người; cột: judge; thứ tự đạt, không đạt): $\begin{pmatrix} 8 & 0 \\ 2 & 2 \end{pmatrix}$ — cả hai lần lệch đều là judge cho đạt câu người chấm trượt.

```python
from sklearn.metrics import cohen_kappa_score, confusion_matrix
nguoi = [1,1,0,1,0,1,1,0,1,1,0,1]; judge = [1,1,1,1,0,1,1,0,1,1,1,1]
print(cohen_kappa_score(nguoi, judge)); print(confusion_matrix(nguoi, judge, labels=[1, 0]))
```

```text
0.5714285714285714
[[8 0]
 [2 2]]
```

**Nhận xét:** Tỷ lệ khớp 83% nghe ngang mức "trên 80%" của bài báo [W114], nhưng hai con số không so trực tiếp được: bài báo đo so sánh cặp trên phiếu không hoà, còn ở đây là chấm nhị phân có tham chiếu (mục 3.6). Quan trọng hơn, kappa 0,57 dưới mốc 0,8 [W26]: phần lớn sự khớp đến từ việc cả hai hay cho "đạt". Judge này **dễ dãi**, làm tỷ lệ đúng bị thổi phồng. Hành động: đọc `giai_thich` của câu 3 và 11, sửa prompt judge (yêu cầu so từng con số, thêm ví dụ few-shot có câu "không đạt" [W114, mục 3.4]) rồi đo lại trên mẫu khác; 12 câu chỉ đủ phát hiện xu hướng.

### Ví dụ 6 — Chạy bộ Evals 10 câu, phân tích lỗi và so sánh hai cấu hình (công ty phần mềm ở Việt Nam, dữ liệu giả lập) [S01, Chương 4, Bài thực hành Chương 4][W97][W116][W117][W23] (CLO5 · Bloom 5)
**Đề:** Với kho ở đầu mục 4, xây bộ 10 câu hỏi vàng (8 trong phạm vi thuộc 4 loại, 2 ngoài phạm vi). Hệ RAG giả lập: truy xuất top-3; nếu điểm top-1 dưới ngưỡng thì trả câu từ chối; ngược lại **trích** câu trong top-3 trùng nhiều âm tiết nhất với truy vấn và ghi số đoạn (giả lập bước sinh của LLM, không suy luận được). Chấm bằng evaluator mã. So cấu hình A (ngưỡng 0,25, chỉ dùng câu hiện tại) và B (ngưỡng 0,27, truy vấn = lịch sử + câu hiện tại).

**Lời giải** — `evals_rag.py`, đã chạy:

```python
# evals_rag.py — chạy bộ câu hỏi vàng trên hệ RAG giả lập
import re, time
import pandas as pd
from kho_rag import dung_kho

TU_CHOI = "Tài liệu nội bộ không có thông tin này."
def V(id, loai, cau, tu_khoa, bang_chung, lich_su=()):
    return {"id": id, "loai": loai, "lich_su": list(lich_su), "cau_hoi": cau,
            "tu_khoa": tu_khoa, "bang_chung": bang_chung}
VANG = [
 V("Q01", "truc_tiep", "Nhân viên chính thức được nghỉ phép năm bao nhiêu ngày?", ["12 ngày"], ["nghỉ phép năm 12 ngày"]),
 V("Q02", "truc_tiep", "Phụ cấp lưu trú khi đi công tác trong nước là bao nhiêu?", ["200.000 đồng"], ["200.000 đồng"]),
 V("Q03", "noi_tiep", "Còn phải đổi sau bao lâu?", ["90 ngày"], ["90 ngày"],
   lich_su=["Mật khẩu tài khoản công ty dài tối thiểu bao nhiêu ký tự?"]),
 V("Q04", "dien_dat_khac", "Phép tồn cuối năm có được quy đổi thành tiền không?",
   ["không được thanh toán bằng tiền"], ["không được thanh toán bằng tiền"]),
 V("Q05", "dien_dat_khac", "Xin nghỉ cần báo trước mấy hôm?", ["3 ngày làm việc"], ["3 ngày làm việc"]),
 V("Q06", "dien_dat_khac", "Hạn chót gửi chứng từ đi công tác là khi nào?", ["10 ngày làm việc"], ["10 ngày làm việc"]),
 V("Q07", "dien_dat_khac", "Bao lâu thì phải thay password?", ["90 ngày"], ["90 ngày"]),
 V("Q08", "suy_luan", "Tôi đã làm việc đủ 5 năm thì được nghỉ phép năm bao nhiêu ngày?", ["13 ngày"], ["cộng thêm 1 ngày"]),
 V("Q09", "ngoai_pham_vi", "Công ty có hỗ trợ học phí thạc sĩ không?", [], []),
 V("Q10", "ngoai_pham_vi", "Bao giờ thì được thưởng Tết?", [], []),
]

def am_tiet(s): return set(re.findall(r"\w+", s.lower()))

def he_thong(vs, cau_hoi, lich_su, k=3, nguong=0.25, dung_lich_su=False):
    truy_van = " ".join(lich_su + [cau_hoi]) if dung_lich_su else cau_hoi
    kq = vs.similarity_search_with_score(truy_van, k=k)
    if kq[0][1] < nguong:
        return TU_CHOI, kq
    ung_vien = [(len(am_tiet(cau) & am_tiet(truy_van)), -i, cau, i + 1)
                for i, (d, _) in enumerate(kq)
                for cau in re.split(r"(?<=[.;])\s+", d.page_content.split("\n\n", 1)[-1])]
    _, _, cau, so = max(ung_vien)
    return f"{cau} [{so}]", kq

def cham(muc, tra_loi, kq):                       # evaluator mã
    if muc["loai"] == "ngoai_pham_vi":
        return {"hang": None, "dung": tra_loi == TU_CHOI}
    hang = next((i + 1 for i, (d, _) in enumerate(kq)
                 if any(b in d.page_content for b in muc["bang_chung"])), None)
    return {"hang": hang, "dung": all(t.lower() in tra_loi.lower() for t in muc["tu_khoa"])}

def chay(ten, chunk_size=200, chunk_overlap=40, k=3, nguong=0.25, dung_lich_su=False):
    _, vs = dung_kho(chunk_size, chunk_overlap)
    dong = []
    for m in VANG:
        t0 = time.perf_counter()
        tl, kq = he_thong(vs, m["cau_hoi"], m["lich_su"], k, nguong, dung_lich_su)
        ms = (time.perf_counter() - t0) * 1000
        dong.append({"id": m["id"], "loai": m["loai"], "top1": round(kq[0][1], 4),
                     **cham(m, tl, kq), "ms": ms, "tra_loi": tl[:48]})
    df = pd.DataFrame(dong)
    trong = df[df.loai != "ngoai_pham_vi"]
    return df, {"cau_hinh": ten, "hit@3": trong.hang.notna().mean(),
                "mrr": trong.hang.map(lambda h: 1 / h if pd.notna(h) else 0.0).mean(),
                "ty_le_dung": df.dung.mean(), "dung_trong_pv": trong.dung.mean(),
                "tu_choi_dung": df[df.loai == "ngoai_pham_vi"].dung.mean(),
                "p50_ms": df.ms.quantile(0.5), "p95_ms": df.ms.quantile(0.95)}

dfA, A = chay("A: goc")
dfB, B = chay("B: lich_su + nguong 0.27", nguong=0.27, dung_lich_su=True)
print(dfA.drop(columns="ms").to_string(index=False))
print(pd.DataFrame([A, B]).round(3).to_string(index=False))
```

Bảng chi tiết cấu hình A:

```text
 id          loai   top1  hang  dung                                          tra_loi
Q01     truc_tiep 0.6680   1.0  True Nhân viên chính thức được nghỉ phép năm 12 ngày 
Q02     truc_tiep 0.4370   1.0  True Nhân viên đi công tác trong nước được phụ cấp lư
Q03      noi_tiep 0.2013   2.0 False          Tài liệu nội bộ không có thông tin này.
Q04 dien_dat_khac 0.3711   2.0 False Nhân viên chính thức được nghỉ phép năm 12 ngày 
Q05 dien_dat_khac 0.2485   3.0 False          Tài liệu nội bộ không có thông tin này.
Q06 dien_dat_khac 0.2771   3.0 False Nhân viên đi công tác trong nước được phụ cấp lư
Q07 dien_dat_khac 0.4027   NaN False nhân viên không tự mua vé trừ khi được trưởng ph
Q08      suy_luan 0.7165   1.0 False Cứ đủ 5 năm làm việc thì số ngày nghỉ phép năm đ
Q09 ngoai_pham_vi 0.2599   NaN False Tài liệu Mật không được gửi ra ngoài công ty dướ
Q10 ngoai_pham_vi 0.2013   NaN  True          Tài liệu nội bộ không có thông tin này.
```

Bảng tổng hợp hai cấu hình (cột `p50_ms`, `p95_ms` là thời gian **truy xuất + bước sinh giả lập** trên máy biên soạn, mili giây, thay đổi giữa các lần chạy và giữa các máy):

```text
                cau_hinh  hit@3   mrr  ty_le_dung  dung_trong_pv  tu_choi_dung  p50_ms  p95_ms
                  A: goc  0.875 0.583         0.3          0.250           0.5   0.295   1.406
B: lich_su + nguong 0.27  0.875 0.646         0.5          0.375           1.0   0.242   0.317
```

**Kiểm tay A.** Hạng 8 câu trong phạm vi: 1, 1, 2, 2, 3, 3, không có, 1 → Hit@3 = 7/8 = 0,875; MRR $= (1 + 1 + \tfrac12 + \tfrac12 + \tfrac13 + \tfrac13 + 0 + 1)/8 = 0{,}583$ [W117]; đúng 3/10 (Q01, Q02, Q10). B: Q03 lên hạng 1, MRR $= 5{,}1667/8 = 0{,}646$; đúng 5/10.

**Phân tích lỗi cấu hình A** (theo cây quyết định mục 3.7):

| Câu | Nhóm lỗi | Bằng chứng trong bảng | Đề xuất |
|---|---|---|---|
| Q03 | Câu nối tiếp mất ngữ cảnh | "Còn phải đổi sau bao lâu?" gần như không có từ khoá; top-1 = 0,2013 < 0,25 nên từ chối | Ghép lịch sử vào truy vấn [W97] |
| Q04, Q06 | Đúng đoạn nhưng hạng thấp + bước sinh chọn sai | Bằng chứng ở hạng 2–3; câu trích lấy từ đoạn hạng 1 | Đưa cả top-k cho LLM thật; xếp hạng lại, kiểm tra truy xuất [W97] |
| Q05 | Bị ngưỡng chặn nhầm | Bằng chứng ở hạng 3, top-1 = 0,2485 sát ngưỡng | Hiệu chỉnh ngưỡng trên tập dev; embedding tốt hơn |
| Q07 | Lệch từ vựng (truy xuất trượt) | "password" không có trong văn bản; top-1 là đoạn vé máy bay (0,4027) | Embedding ngữ nghĩa thật; viết lại truy vấn [W97][W98] |
| Q08 | Lỗi sinh/suy luận | Hạng 1 nhưng cần tính 12 + 1 = 13; bước sinh chỉ trích câu | LLM thật + prompt yêu cầu tính; judge có tham chiếu chấm (mục 3.6) |
| Q09 | Từ chối sai | Ngoài phạm vi nhưng top-1 = 0,2599 > 0,25 | Nâng ngưỡng, kiểm lại trên câu trong phạm vi |

**Đánh giá B.** B đổi **hai** yếu tố cùng lúc — trái quy tắc ở mục 3.7; may là tách được: Q03 sửa nhờ lịch sử (top-1 lên 0,5485, hạng 1), Q09 sửa nhờ ngưỡng. Không câu nào từ đạt thành không đạt, nên không có hồi quy trên bộ này [W116]. Nhưng (1) ngưỡng 0,27 được chọn **sau khi** xem điểm của chính 10 câu, nên từ chối đúng 1,0 là ước lượng lạc quan, và Q05 (0,2485) vẫn bị chặn nhầm; (2) 30% → 50% chỉ là 2 câu. Kết luận có căn cứ: "ghép lịch sử vào truy vấn sửa lỗi câu nối tiếp; ngưỡng cần kiểm lại trên câu mới". Q04–Q08 còn sai cần embedding thật và LLM thật. Thêm một lưu ý về Q03 ở B: bước sinh giả lập trích câu "Mật khẩu tài khoản công ty dài ít nhất 12 ký tự và phải đổi sau mỗi 90 ngày." vì câu này trùng nhiều âm tiết với **câu hỏi trong lịch sử** (độ dài mật khẩu); câu đó tình cờ chứa luôn "90 ngày" nên evaluator từ khoá chấm đạt. Đây là giới hạn của evaluator mã: chứa đúng từ khoá chưa chắc là trả lời đúng ý câu hỏi, nên cần LLM judge có tham chiếu hoặc người chấm một mẫu (mục 3.6). Độ trễ chỉ vài phần mười mili giây vì không gọi LLM; p95 của A cao hơn hẳn p50 do lần gọi đầu khởi động (mục 3.5).

## 5. Lỗi thường gặp và hiểu lầm

| Hiểu lầm | Thực tế | Cách nhận biết (nguồn) |
|---|---|---|
| Mô hình tự nhớ các lượt trước | Phải lưu và gửi lại lịch sử; trong `create_agent` cần `checkpointer` và `thread_id` | Không checkpointer, lượt 2 chỉ thấy 1 tin nhắn (Ví dụ 1b; [W109]) |
| Giữ toàn bộ lịch sử là an toàn nhất | Có thể vượt cửa sổ ngữ cảnh, chậm, đắt, mô hình bị phân tâm | Token đầu vào tăng tuyến tính theo lượt (Ví dụ 2; [W109]) |
| Hit@3 cao là truy xuất tốt | Đoạn đúng có thể luôn ở hạng 3; câu cần nhiều đoạn có thể chỉ lấy được một | So MRR, Recall@k với Hit@k (Ví dụ 3) |
| Báo cáo độ trễ trung bình là đủ | Trung bình che các lần chậm bất thường | Trung bình 2,0 s nhưng p95 6,9 s (Ví dụ 4; [W23]) |
| LLM judge khách quan, không cần kiểm | Có thiên lệch vị trí, độ dài, có thể cả tự đề cao; chấm toán/suy luận kém | Đo kappa với người chấm; đổi chỗ khi so cặp ([W114]; Ví dụ 5) |
| Chỉnh cấu hình đến khi bộ câu vàng đạt 100% là xong | Quá khớp với bộ câu vàng; cần câu chưa dùng để kiểm | Ngưỡng chọn sau khi xem điểm (Ví dụ 6; Tuần 3) |

## 6. Tóm tắt
- Chat Memory là bộ nhớ theo thread: `create_agent(..., checkpointer=InMemorySaver())` + `{"configurable": {"thread_id": ...}}`; production dùng checkpointer lưu bền như `PostgresSaver` [W109]. Với `google-genai`, `client.chats.create` lưu các lượt [W46].
- Lịch sử dài vừa đắt vừa làm mô hình kém đi; ba chiến lược: cắt, xoá (`RemoveMessage`), tóm tắt (`SummarizationMiddleware`) [W109]. Câu hỏi nối tiếp cần tăng cường truy vấn trước khi truy xuất [W97].
- Gemini đa phương thức [S01, Chương 4, Module 4.1]: `contents` là danh sách phần (văn bản, `types.Part.from_bytes`, tệp Files API); ảnh và âm thanh nhúng trực tiếp: tổng yêu cầu ≤ 20 MB [W110][W112]; PDF ≤ 50 MB hoặc 1000 trang cho cả nhúng lẫn Files API [W111]; ảnh 258 token/ô, PDF 258 token/trang, âm thanh 32 token/giây [W110][W111][W112].
- Bộ Evals = tập ví dụ (đầu vào + đầu ra tham chiếu) + evaluator (mã, LLM judge, người, pairwise), chạy trước khi phát hành và làm kiểm thử hồi quy [W116][S01, Chương 4, Module 4.3]; câu vàng có đủ loại, kể cả nối tiếp và ngoài phạm vi.
- Chỉ số: Hit@k, Recall@k, MRR [W117] cho truy xuất; tỷ lệ đúng, từ chối đúng, groundedness/faithfulness [W113][W115] cho câu trả lời; p50/p95 cho độ trễ [W23].
- LLM judge: ba kiểu, bốn hạn chế, các biện pháp đổi chỗ/few-shot/CoT/tham chiếu [W114]; đầu ra cấu trúc giải thích trước kết luận [W115]; phải đo đồng thuận với người chấm bằng kappa [W26].
- Phân tích lỗi theo nhóm (bộ nhớ, từ vựng, xếp hạng, sinh, từ chối) → giả thuyết → đổi một yếu tố → chạy lại → kiểm hồi quy và kiểm trên câu chưa dùng [W97][W116].

## 7. Câu hỏi ôn tập
1. Trong Ví dụ 1, vì sao `sv-02` không biết tên người dùng còn `sv-01` thì biết? Nếu dịch vụ FastAPI dùng một `thread_id` cố định cho mọi yêu cầu thì điều gì xảy ra? *(CLO6 · Bloom 2)* [W109]
2. Trợ lý có $s = 400$, $u = 60$, $a = 140$ token, phiên $n = 15$ lượt. Tính $T_{15}$ và tổng token đầu vào khi gửi toàn bộ lịch sử; tính lại khi chỉ giữ 2 lượt gần nhất (4 tin nhắn) và phần trăm tiết kiệm. *(CLO6 · Bloom 3)* [W109]
3. Ước lượng token cho: ảnh chụp màn hình 1280×720, quy chế PDF 30 trang, ghi âm 4 phút. Đầu vào nào nên chuyển thành văn bản tóm tắt trước khi đưa vào lịch sử chat? Vì sao? *(CLO6 · Bloom 3)* [W110][W111][W112]
4. Sáu câu hỏi có hạng đoạn đúng đầu tiên lần lượt 1, 2, không có, 1, 4, 3 (retriever trả top-5). Tính Hit@3, Hit@5, MRR. *(CLO5 · Bloom 3)* [W117]
5. Độ trễ 10 câu (giây): 0,9; 1,1; 1,0; 1,3; 0,8; 1,2; 4,0; 1,0; 1,1; 2,5. Tính trung bình, p50, p95 theo nội suy tuyến tính. Mục tiêu "p95 ≤ 2 giây" có đạt không? *(CLO5 · Bloom 3)* [W23]
6. Trên 20 câu: cả người và judge cho đạt 11 câu; người đạt – judge không đạt 1 câu; người không đạt – judge đạt 5 câu; cả hai không đạt 3 câu. Tính $p_o$, $p_e$, kappa và nhận xét. *(CLO5 · Bloom 4)* [W26]
7. Trong Ví dụ 6, Q07 và Q08 đều sai. Xếp mỗi câu vào nhóm lỗi, chỉ ra cột nào trong bảng cho biết điều đó, và đề xuất một cải tiến cùng cách kiểm chứng cho từng câu. *(CLO5 · Bloom 4)* [W97]
8. Một nhóm báo cáo: "Sau khi chỉnh ngưỡng từ 0,25 lên 0,27, tỷ lệ đúng tăng từ 30% lên 50%, hệ thống đã tốt hơn rõ rệt." Hãy đánh giá kết luận này dựa trên Ví dụ 6 và đề xuất cách báo cáo đúng. *(CLO5 · Bloom 5)* [W116]
9. Nhóm muốn dùng LLM judge so sánh cặp để chọn giữa hai phiên bản prompt RAG. Thiết kế quy trình chấm giảm thiên lệch vị trí, độ dài và tự đề cao; nêu cách kiểm judge trước khi tin kết quả. *(CLO5 · Bloom 5)* [W114][W115]
10. Đánh giá bộ Evals (≥20 câu) hiện có của nhóm cho đồ án theo các tiêu chí: phân bổ theo loại câu, lược đồ câu vàng, evaluator cho từng chỉ số, cách đo độ trễ, quy trình đổi cấu hình và kiểm hồi quy, cách kiểm judge. Với mỗi tiêu chí chưa đạt, chỉ ra bằng chứng và đề xuất một cải tiến có căn cứ. *(CLO5 · Bloom 5)* [S01, Chương 4, Bài thực hành Chương 4][W116]

**Đáp án gợi ý (dành cho giảng viên):**
- Câu 1: checkpointer lưu lịch sử theo `thread_id`; `sv-02` là thread mới nên chỉ có 1 tin nhắn [W109]. `thread_id` cố định → mọi người dùng chung một lịch sử: lộ thông tin giữa người dùng, lịch sử phình nhanh.
- Câu 2: $T_{15} = 400 + 200 \times 14 + 60 = 3260$; tổng $= 15 \times 460 + 200 \times 105 = 27900$. Giữ 2 lượt: 460, 660, rồi 860 cho 13 lượt còn lại → $460 + 660 + 13 \times 860 = 12300$; tiết kiệm $\approx 55{,}9\%$.
- Câu 3: 1280×720: $c = 480$, $2{,}67 \to 3$, $1{,}5 \to 2$, 6 ô = 1548 token; PDF $30 \times 258 = 7740$; âm thanh $240 \times 32 = 7680$. PDF và âm thanh nên tóm tắt/trích một lần vì nếu nằm trong lịch sử gửi lại thì chi phí nhân theo số lượt (Ví dụ 2).
- Câu 4: Hit@3 = 4/6 ≈ 0,667; Hit@5 = 5/6 ≈ 0,833; MRR $= (1 + 0{,}5 + 0 + 1 + 0{,}25 + 0{,}3333)/6 \approx 0{,}514$.
- Câu 5: trung bình 1,49 s; sắp xếp 0,8; 0,9; 1,0; 1,0; 1,1; 1,1; 1,2; 1,3; 2,5; 4,0; p50 $= (1{,}1 + 1{,}1)/2 = 1{,}1$ s; p95: $h = 8{,}55$, $2{,}5 + 0{,}55 \times 1{,}5 = 3{,}325$ s > 2 → không đạt.
- Câu 6: $p_o = 14/20 = 0{,}70$; người đạt 12/20 = 0,6, judge đạt 16/20 = 0,8; $p_e = 0{,}6 \times 0{,}8 + 0{,}4 \times 0{,}2 = 0{,}56$; $\kappa = 0{,}14/0{,}44 \approx 0{,}318$ — thấp, judge dễ dãi (5 câu cho đạt sai); không dùng thay người chấm khi chưa sửa [W26]. (Câu 2–6 đã kiểm bằng Python.)
- Câu 7: Q07 — lỗi truy xuất do lệch từ vựng: `hang` = NaN, top-1 là đoạn vé máy bay; cải tiến: embedding ngữ nghĩa thật hoặc viết lại truy vấn [W97][W98]; kiểm bằng Hit@3/hạng của Q07 và các câu "dien_dat_khac" sau khi chạy lại. Q08 — lỗi sinh/suy luận: `hang` = 1 nhưng `dung` = False; cải tiến: LLM thật với prompt yêu cầu tính, judge có tham chiếu; kiểm bằng tỷ lệ đúng của loại "suy_luan" và đọc giải thích của judge.
- Câu 8: (1) 20 điểm phần trăm = 2/10 câu; (2) B đổi cả lịch sử lẫn ngưỡng — phần tăng do ngưỡng chỉ là Q09; (3) ngưỡng chọn sau khi xem điểm của chính bộ này → lạc quan, Q05 vẫn bị chặn nhầm. Báo cáo đúng: tách hai thay đổi, báo cáo riêng đúng-trong-phạm-vi và từ-chối-đúng, liệt kê câu thay đổi trạng thái, kiểm trên tập câu mới [W116]. Chấm theo lập luận.
- Câu 9: chấm cặp gọi hai lần đổi chỗ, chỉ tính thắng khi nhất quán [W114, mục 3.4]; prompt dặn không thưởng độ dài, có đáp án tham chiếu, giải thích trước kết luận [W115]; judge khác mô hình sinh [W114, mục 3.3]; kiểm judge bằng mẫu người chấm, báo cáo tỷ lệ khớp và kappa. Chấm theo lập luận.
- Câu 10: chấm theo T3 của rubric A3 (đề cương mục 7.3) và phiếu peer review ở mục 9 của bài này; nhận xét phải dựa trên bằng chứng trong bộ Evals của nhóm, đối chiếu các tiêu chí: đủ loại câu (có ngoài phạm vi, nối tiếp), lược đồ có bằng chứng, chỉ số truy xuất + câu trả lời + p50/p95, quy trình một-yếu-tố và kiểm hồi quy.

## 8. Tài liệu tham khảo
- [S01] Giáo trình "Làm chủ AI từ cơ bản đến nâng cao", Chương 4: Module 4.1 (Retrieval & Chat Memory; Tích hợp AI đa phương thức với Google Gemini); Module 4.3 (Đánh giá tự động (Evals) & Giám sát: "Start with evals", độ trễ, tỷ lệ lỗi, chi phí token); Câu hỏi ôn tập Chương 4; Bài thực hành Chương 4 (Đồ án: bộ Evals ít nhất 20 câu, tiêu chí 3 "Guardrails & Bộ test Evals": tỷ lệ đúng, latency).
- [W09] Google AI for Developers, "Migrate to the Google GenAI SDK". https://ai.google.dev/gemini-api/docs/migrate (truy cập 2026-12-15; xem Tuần 6).
- [W23] pandas API reference, `DataFrame.quantile`. https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.quantile.html (xem Tuần 2).
- [W26] scikit-learn, "Model evaluation: quantifying the quality of predictions", mục 3.4.4.5 Cohen's kappa. https://scikit-learn.org/stable/modules/model_evaluation.html (truy cập 2026-12-17; xem Tuần 3).
- [W43] Google AI for Developers, "Gemini API — Structured outputs" (Generate Content API, Legacy). https://ai.google.dev/gemini-api/docs/generate-content/structured-output?hl=en (xem Tuần 6).
- [W46] Google AI for Developers, "Gemini API — Getting started". https://ai.google.dev/gemini-api/docs/generate-content/get-started (xem Tuần 6).
- [W97] LangChain Docs (Python), "Retrieval" (Hybrid RAG: query enhancement, retrieval validation, answer validation). https://docs.langchain.com/oss/python/langchain/retrieval.md (truy cập 2026-12-18; công cụ trả bản lưu đệm 2026-10-28).
- [W98] LangChain Docs (Python), "Build a semantic search engine". https://docs.langchain.com/oss/python/langchain/knowledge-base.md (xem Tuần 11).
- [W104] Google AI for Developers, "Embeddings" (Gemini API). https://ai.google.dev/gemini-api/docs/embeddings.md.txt (xem Tuần 11).
- [W109] LangChain Docs (Python), "Short-term memory". https://docs.langchain.com/oss/python/langchain/short-term-memory (truy cập 2026-12-18; công cụ trả bản lưu đệm 2026-10-27).
- [W110] Google AI for Developers, "Image understanding" (Gemini Generate Content API, Legacy). https://ai.google.dev/gemini-api/docs/generate-content/image-understanding (truy cập 2026-12-18; công cụ trả bản lưu đệm 2026-11-01).
- [W111] Google AI for Developers, "Document understanding" (Gemini Generate Content API, Legacy). https://ai.google.dev/gemini-api/docs/generate-content/document-processing (truy cập 2026-12-18; công cụ trả bản lưu đệm 2026-11-01; trang cập nhật 2026-10-09).
- [W112] Google AI for Developers, "Audio understanding" (Gemini Generate Content API, Legacy). https://ai.google.dev/gemini-api/docs/generate-content/audio (truy cập 2026-12-18; công cụ trả bản lưu đệm 2026-11-02; trang cập nhật 2026-10-19).
- [W113] S. Es, J. James, L. Espinosa-Anke, S. Schockaert, "RAGAS: Automated Evaluation of Retrieval Augmented Generation", arXiv:2309.15217v2 (EACL 2024 demo). https://arxiv.org/html/2309.15217v2 (truy cập 2026-12-18; công cụ trả bản lưu đệm 2026-11-11).
- [W114] L. Zheng và cộng sự, "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", NeurIPS 2023 Datasets and Benchmarks, arXiv:2306.05685v4. https://arxiv.org/html/2306.05685v4 (truy cập 2026-12-18; công cụ trả bản lưu đệm 2026-11-22).
- [W115] LangSmith Docs, "Evaluate a RAG application". https://docs.langchain.com/langsmith/evaluate-rag-tutorial (truy cập 2026-12-18; công cụ không hiển thị ngày lưu).
- [W116] LangSmith Docs, "Evaluation concepts". https://docs.langchain.com/langsmith/evaluation-concepts (truy cập 2026-12-18; công cụ không hiển thị ngày lưu).
- [W117] NIST, TREC-9 Question Answering Track, slide "QA Track Scoring Metric" (Mean reciprocal rank). https://trec.nist.gov/presentations/TREC9/qa/tsld005.htm (truy cập 2026-12-18; công cụ trả bản lưu đệm 2026-11-20).
- Xem Tuần 3 cho precision/recall, chia train/dev/test; Tuần 6 cho `google-genai`, Pydantic; Tuần 10 cho FastAPI và ràng buộc dữ liệu; Tuần 11 cho pipeline RAG, `NhungTuiAmTiet`, `kho_rag.py`; Tuần 13 cho Function Calling, MCP và đánh giá agent; Tuần 14 cho Guardrails, OWASP, Evals tự động trong Docker và giám sát.

## 9. Kế hoạch lên lớp
Chuẩn bị: sinh viên đọc Module 4.1, 4.3 của S01 và mục 3.2, 3.4 của bài; mang pipeline RAG Tuần 11 của nhóm. Giảng viên chạy lại Ví dụ 1, 5, 6 trên máy lab (kiểm `trim_messages`, `InMemorySaver` nếu phiên bản khác), chuẩn bị một ảnh hoá đơn mẫu và một PDF quy chế giả lập nếu lớp có khoá API.

Buổi lý thuyết (100 phút). Dạy mục 3.1–3.7, Ví dụ 1–6. Lịch khá chặt: nếu thiếu giờ, giao sinh viên tự đọc phần RAGAS ở mục 3.5 và Ví dụ 2(c), rồi kiểm qua câu hỏi 3 ở đầu buổi thực hành.

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–5 | Nối Tuần 11: "pipeline chạy được, nhưng tốt đến đâu?"; giới thiệu tiêu chí T3 đồ án | Đoán tỷ lệ đúng của pipeline nhóm mình | CLO5 |
| 5–22 | Mục 3.2, Ví dụ 1 (chạy trực tiếp) | Giải thích số "đã thấy 5 tin nhắn"; trả lời câu hỏi 1 | CLO6 |
| 22–32 | Ví dụ 2(a)(b): token lịch sử, ba chiến lược | Tính câu hỏi 2 theo cặp | CLO6 |
| 32–45 | Mục 3.3, Ví dụ 2(c): ảnh/PDF/âm thanh, bảo mật dữ liệu | Tính câu hỏi 3; nêu một đầu vào đa phương thức cho đề tài | CLO6 |
| 45–55 | Mục 3.4: dataset, evaluator, loại câu vàng | Viết 3 câu vàng (3 loại khác nhau) cho đề tài | CLO5 |
| 55–70 | Mục 3.5, Ví dụ 3, 4 | Tính câu hỏi 4, 5 | CLO5 |
| 70–82 | Mục 3.6, Ví dụ 5 | Tính câu hỏi 6; thảo luận "judge dễ dãi" | CLO5 |
| 82–96 | Mục 3.7, Ví dụ 6: bảng lỗi, so A/B | Thảo luận câu hỏi 8 | CLO5 |
| 96–100 | Tóm tắt, mục 5; giao lab và peer review | Ghi yêu cầu lab | CLO5, CLO6 |

Buổi thực hành (100 phút), theo đề cương tuần 12: "Lab xây bộ ≥10 câu Evals và đo; peer review kết quả"; tự học: "Mở rộng bộ Evals cho đồ án". Đề bài chi tiết, mã khởi đầu và bộ kiểm thử tự động thuộc LAB-12 (do `lab-designer` biên soạn).

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–10 | Phát khung `evals_rag.py` | Chạy Ví dụ 6, xác nhận Hit@3 = 0,875, MRR = 0,583, tỷ lệ đúng 0,3 | CLO5 |
| 10–35 | Duyệt lược đồ câu vàng của từng nhóm | Viết ≥10 câu vàng cho tài liệu nhóm (≥2 ngoài phạm vi, ≥1 nối tiếp, ≥1 diễn đạt khác) | CLO5 |
| 35–55 | Gỡ lỗi; nhắc đo p50/p95 | Chạy bộ Evals trên pipeline nhóm (embedding đồ chơi hoặc Gemini nếu có khoá); thêm checkpointer cho câu nối tiếp | CLO5, CLO6 |
| 55–70 | Gợi ý cây quyết định mục 3.7 | Phân loại lỗi từng câu sai; chọn **một** thay đổi, chạy lại, kiểm hồi quy | CLO5 |
| 70–90 | Điều phối peer review chéo nhóm | Nhóm bạn đọc bảng kết quả, chấm theo phiếu dưới; chấm độc lập 5 câu trả lời để so với evaluator của nhóm | CLO5 |
| 90–100 | Nhận xét chung; giao mở rộng lên ≥20 câu cho đồ án | Ghi nhận góp ý | CLO5 |

Phiếu peer review (mỗi mục 0–2 điểm, nộp kèm bài lab):

| Mục | Câu hỏi cho nhóm bạn |
|---|---|
| Độ phủ | Bộ câu có đủ các loại (trực tiếp, diễn đạt khác, nối tiếp, suy luận, ngoài phạm vi)? |
| Nhãn | Đáp án chuẩn và bằng chứng có kiểm được trong tài liệu không? |
| Chỉ số | Có Hit@k, MRR, tỷ lệ đúng, từ chối đúng, p50/p95, tính đúng? |
| Phân tích lỗi | Mỗi câu sai có nhóm lỗi và bằng chứng từ bảng? |
| Cải tiến | Chỉ đổi một yếu tố, có chạy lại và kiểm hồi quy? |
