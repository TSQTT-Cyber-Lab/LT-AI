---
id: LEC-13
week: 13
title: "Bài giảng tuần 13: AI Agent: Function Calling, MCP, Orchestration và Handoff"
clos: [CLO5, CLO6]
duration: "LT 2 giờ (100 phút) + TH 2 giờ (100 phút), quy ước 1 giờ = 1 tiết 50 phút"
sources: [S01, W07, W10, W11, W50, W102, W116, W120, W121, W122, W123, W124, W125, W126, W127, W128]
---

# Tuần 13 — AI Agent: Function Calling, MCP, Orchestration và Handoff

Ghi chú: Tuần 11 dựng agentic RAG bằng `create_agent`; Tuần 12 thêm Chat Memory và Evals (xem Tuần 11, Ví dụ 6; Tuần 12). Tuần này: làm sao để agent **hành động** trên hệ thống thật (tra đơn, tạo phiếu), mô tả công cụ cho mô hình dùng đúng, và nối công cụ theo một chuẩn chung (MCP). Đây là phần nền của tiêu chí T2 "Agent: lập kế hoạch, tool use, MCP, handoff" trong rubric đồ án A3 (≥2 tool, đề xuất ≥1 tool qua MCP). Guardrails và prompt injection qua công cụ học ở Tuần 14.

Quy ước: `[S01, Chương 4, Module 4.2]` trỏ tới giáo trình S01 (bản Markdown không số trang); `[W120]`–`[W128]` mở trang gốc ngày 2026-12-18. Máy biên soạn: Python 3.13.18, `langchain` 1.7.0, `langchain-core` 1.9.5, `langgraph` 1.3.4, `pydantic` 2.13.5, `mcp` 2.3.0 (SDK chính thức, cài từ PyPI 2026-12-18), **không có** khoá API. Ví dụ 2–5 **đã chạy**, kết quả chép nguyên văn (lược dòng log); đoạn gọi Gemini thật ghi **"mã minh hoạ, chưa chạy"**. Dữ liệu đơn hàng, phiếu hỗ trợ và hội thoại là giả lập.

## 1. Mục tiêu bài học
Sau buổi học, sinh viên có thể:
- Phân biệt chatbot với AI Agent theo ba năng lực: lập kế hoạch, phân rã mục tiêu, gọi công cụ; mô tả vòng lặp agent [S01, Chương 4, Module 4.2][W102][W50] — *CLO6, Bloom 2*
- Giải thích bốn bước của Function Calling và vai trò của ứng dụng trong bước thực thi; viết lời gọi Gemini có khai báo hàm [W120] — *CLO6, Bloom 3*
- Viết mô tả tool (tên, mô tả, schema tham số, annotations) theo khuyến nghị của Gemini API và đặc tả MCP [W120][W121] — *CLO6, Bloom 3*
- Giải thích kiến trúc MCP (host, client, server; tools/list, tools/call; stdio, Streamable HTTP) và dựng, mở rộng một MCP server bằng SDK Python v2 [W10][W121][W122][W123][W124] — *CLO6, Bloom 3*
- Trình bày ở mức khái niệm các mẫu Orchestration đa tác tử và Handoff (sang tác tử khác hoặc sang người khi độ tin cậy thấp) [S01, Chương 4, Module 4.2][W125][W126] — *CLO6, Bloom 2*
- Đánh giá một agent bằng quỹ đạo tool call (strict, unordered, subset, superset) và các chỉ số bước, lỗi, chi phí; đề xuất ngưỡng handoff có căn cứ [W127][W116] — *CLO5, Bloom 5*

## 2. Kiến thức tiên quyết
- ReAct: xen kẽ suy nghĩ – hành động – quan sát (xem Tuần 6, mục 3.3) [W50].
- Đầu ra JSON theo schema Pydantic, kiểm tra bằng `model_validate_json` (xem Tuần 6, mục 3.5).
- `create_agent(model, tools, system_prompt)`, `@tool`, mô hình giả lập `FakeMessagesListChatModel` (xem Tuần 11, mục 3.8 và Ví dụ 6) [W07][W102].
- Bộ Evals: tập ví dụ, evaluator, độ trễ p50/p95, kiểm thử hồi quy (xem Tuần 12, mục 3.4–3.5) [W116].
- `async`/`await` trong Python (xem Tuần 10, FastAPI). SDK MCP v2 cần Python ≥ 3.11 [W123].

## 3. Nội dung

### 3.1 Từ chatbot đến AI Agent và LAM
Giáo trình phân biệt "chatbot hỏi-đáp đơn thuần với AI Agent — hệ thống có năng lực tự lập kế hoạch (Planning), phân rã mục tiêu phức tạp thành các bước nhỏ và chủ động gọi công cụ bên ngoài (Tool Use / Function Calling) để thực thi hành động thực tế" [S01, Chương 4, Module 4.2]. Tài liệu LangChain định nghĩa gọn hơn:

> Định nghĩa: Agent là "một mô hình gọi công cụ trong vòng lặp cho tới khi tác vụ hoàn thành" [W102].

| Tiêu chí | Chatbot hỏi–đáp | AI Agent |
|---|---|---|
| Đầu ra | Văn bản trả lời | Văn bản **và** hành động (gọi API, ghi cơ sở dữ liệu) [S01, Chương 4, Module 4.2] |
| Quyết định bước tiếp theo | Lập trình viên viết cố định | Mô hình chọn công cụ, đối số theo kết quả quan sát [W102][W50] |
| Rủi ro | Trả lời sai | Trả lời sai **và** làm sai (tạo phiếu nhầm, gửi email nhầm) — cần người duyệt (mục 3.5, 3.7) [W121] |

Giáo trình gọi Module 4.2 là "AI Agents & LAM (Large Action Models)" nhưng không định nghĩa LAM [S01, Chương 4, Module 4.2]. [Cần bổ sung tài liệu: định nghĩa và ví dụ chuẩn về Large Action Model từ nguồn học thuật hoặc tài liệu chính thức]. Bài dùng định nghĩa agent của [W102]; LAM chỉ ở mức thuật ngữ.

**Planning và Tool Use.** ReAct xen kẽ suy nghĩ, hành động, quan sát [W50, mục 3.2]; với Function Calling, "hành động" là lời gọi hàm có cấu trúc, "quan sát" là kết quả hàm gửi lại mô hình [W120]. Lập kế hoạch có thể **ngầm** (mỗi vòng chọn bước kế tiếp) hoặc *compositional*: nối các lời gọi, lấy kết quả lời gọi trước làm đầu vào lời gọi sau, ví dụ lấy nhiệt độ rồi đặt máy điều hoà [W120]. Kế hoạch "tra đơn → thấy trễ → tạo phiếu" của đồ án [S01, Chương 4, Bài thực hành Chương 4] là compositional.

### 3.2 Vòng lặp agent, số lượt gọi và chi phí
Vòng lặp của `create_agent`: LLM đọc system prompt, mô tả tool và lịch sử; nếu trả về `tool_calls` thì ứng dụng chạy tool (cục bộ hoặc qua MCP), thêm `ToolMessage` rồi gọi LLM lại; khi không còn `tool_calls` thì đó là câu trả lời cuối [W102] (sơ đồ ở Tuần 11, mục 3.8).

Gọi $K$ là số vòng mà mô hình yêu cầu công cụ (mỗi vòng có thể chứa nhiều lời gọi song song [W120]). Mô hình đơn giản do bài đặt ra:

$$
N_{\text{LLM}} = K + 1, \qquad T_{\text{vào}} = \sum_{j=1}^{K+1} \left( s + d + h_j \right)
$$

Trong đó: $N_{\text{LLM}}$ là số lượt gọi mô hình; $T_{\text{vào}}$ là tổng token đầu vào; $s$ là token của system prompt; $d$ là token của **toàn bộ mô tả tool** — tài liệu Gemini lưu ý "mô tả hàm và tham số được tính vào giới hạn token đầu vào" [W120]; $h_j$ là token lịch sử ở lượt $j$ (câu hỏi, lời gọi và kết quả trước đó), tăng theo $j$. Hệ quả: (1) mỗi tool thêm vào làm tăng $d$ ở **mọi** lượt; (2) một lời gọi sai đối số làm tăng $K$ thêm 1 (Ví dụ 4: $K = 3$ thay vì 2). Gemini khuyên giữ tập tool đang bật "tối đa 10–20" [W120].

### 3.3 Function Calling với Gemini API
Function Calling nối mô hình với công cụ và API bên ngoài: mô hình quyết định khi nào gọi hàm nào, với tham số nào. Ba nhóm ứng dụng: **thực hiện hành động** (đặt lịch, gửi email), **bổ sung tri thức** (truy vấn cơ sở dữ liệu, API), **mở rộng năng lực** (tính toán, vẽ biểu đồ) [W120]. Bốn bước [W120]:

1. **Khai báo hàm** (*function declaration*) trong ứng dụng: tên, mô tả, tham số.
2. **Gọi mô hình** với prompt và các khai báo; nếu cần, mô hình trả về lời gọi có cấu trúc gồm tên, đối số và một `id` duy nhất.
3. **Ứng dụng tự thực thi hàm** — mô hình **không** tự chạy hàm.
4. **Gửi kết quả** kèm đúng `id` để mô hình viết câu trả lời cuối.

```mermaid
sequenceDiagram
    actor ND as Người dùng
    participant UD as Ứng dụng
    participant M as Gemini
    participant F as Hàm tra_cuu_don_hang
    Note over UD: (1) Khai báo hàm - tên, mô tả, tham số
    ND->>UD: Đơn DH1001 bao giờ tới?
    UD->>M: (2) prompt + khai báo hàm
    M-->>UD: function_call - tên, đối số, id
    UD->>F: (3) ứng dụng tự thực thi
    F-->>UD: kết quả
    UD->>M: (4) function_response kèm cùng id
    M-->>UD: câu trả lời văn bản
    UD-->>ND: trả lời
```

Khai báo dùng một tập con của OpenAPI schema: `type` (`object`, `string`, `integer`, `number`, `boolean`, `array`), `properties` có `description` và `enum`, danh sách `required` [W120]. Mã minh hoạ, **chưa chạy** (cú pháp theo [W120]; `MODEL` chốt ở Tuần 6; `tra_cuu_cuc_bo` là hàm của ứng dụng):

```python
from google import genai
from google.genai import types

client = genai.Client()                         # đọc khoá từ biến môi trường (Tuần 6)
khai_bao = {
    "name": "tra_cuu_don_hang",
    "description": "Tra cứu trạng thái một đơn hàng theo mã đơn. Chỉ đọc. Dùng khi khách hỏi "
                   "đơn đang ở đâu, bao giờ giao, tổng tiền bao nhiêu.",
    "parameters": {"type": "object",
                   "properties": {"ma_don": {"type": "string",
                                             "description": "Mã đơn dạng DH + 4 chữ số, ví dụ DH1001"}},
                   "required": ["ma_don"]},
}
config = types.GenerateContentConfig(tools=[types.Tool(function_declarations=[khai_bao])],
                                     temperature=0)          # nhiệt độ thấp cho lời gọi ổn định [W120]
contents = [types.Content(role="user", parts=[types.Part(text="Đơn DH1001 bao giờ tới?")])]
r = client.models.generate_content(model=MODEL, contents=contents, config=config)

fc = r.candidates[0].content.parts[0].function_call            # bước 2: lời gọi có cấu trúc
if fc:
    ket_qua = tra_cuu_cuc_bo(**fc.args)                         # bước 3: ỨNG DỤNG thực thi
    contents.append(r.candidates[0].content)                    # giữ lượt của mô hình trong lịch sử
    contents.append(types.Content(role="user", parts=[types.Part.from_function_response(
        name=fc.name, response={"result": ket_qua}, id=fc.id)]))   # bước 4: trả kết quả kèm id
    r = client.models.generate_content(model=MODEL, contents=contents, config=config)
print(r.text)
```

Những điểm cần nhớ [W120]:
- **Gọi hàm tự động** (chỉ SDK Python): truyền thẳng hàm Python có gợi ý kiểu và docstring; SDK tự sinh khai báo, chạy hàm, trả văn bản cuối; mô tả từng đối số **không** được tách từ docstring.
- **Chế độ** (`tool_config` → `function_calling_config`): `AUTO` (mặc định, mô hình tự chọn), `ANY` (buộc gọi hàm, lọc bằng `allowed_function_names`), `NONE` (cấm gọi), `VALIDATED` (ràng buộc theo schema, ít lời gọi sai dạng hơn `AUTO`; mặc định khi bật kèm built-in tools hoặc structured outputs).
- **Song song**: nhiều hàm độc lập trong một lượt, ghép kết quả bằng `id`; **compositional**: chuỗi lời gọi tuần tự (mục 3.1).
- **MCP**: SDK Python và JavaScript hỗ trợ MCP ở mức **thử nghiệm**, chỉ cho tools.

Function Calling là cơ chế của **từng nhà cung cấp mô hình**. LangChain che bớt khác biệt bằng `create_agent` và `@tool` [W102]; MCP chuẩn hoá ở tầng khác: cách **công cụ được cung cấp** cho mọi ứng dụng (mục 3.5).

### 3.4 Mô tả tool: viết cho mô hình đọc
Mô hình chọn công cụ và điền đối số **chỉ dựa trên** tên, mô tả và schema nó đọc được, nên mô tả tool là một dạng prompt. Khuyến nghị của Gemini API [W120]: **tên** có ý nghĩa, không dấu cách, không ký tự đặc biệt; **mô tả** rõ, chi tiết, có ví dụ khi cần; **tham số** nêu định dạng, ràng buộc, dùng `enum` cho tập giá trị cố định, liệt kê tham số bắt buộc trong `required`; **lỗi** trả thông báo có ích; **an toàn**: không lộ dữ liệu nhạy cảm qua lời gọi hàm, xác nhận với người dùng trước lời gọi có hệ quả lớn (đặt hàng); **số lượng**: tập đang bật tối đa 10–20.

Đặc tả MCP bổ sung [W121]: tên tool **nên** dài 1–128 ký tự, phân biệt hoa thường, chỉ gồm chữ ASCII, chữ số, `_`, `-`, `.`, duy nhất trong một server; client gộp tool nhiều server nên thêm tiền tố định danh server. Một tool MCP có `name`, `title` (tên hiển thị), `description`, `inputSchema` (JSON Schema, mặc định bản 2020-12), `outputSchema` (tuỳ chọn) và `annotations` mô tả hành vi. **Annotations phải được client coi là không tin cậy**, trừ khi đến từ server tin cậy [W121] — server độc hại có thể ghi `readOnlyHint` cho tool xoá dữ liệu.

Mẫu mô tả cho đồ án (quy ước của bài): **(1) làm gì** — một câu; **(2) khi nào dùng** — ví dụ câu hỏi; **(3) đọc hay ghi**, có cần xác nhận không; **(4) định dạng** từng tham số; **(5) điều kiện tiên quyết** (ví dụ "chỉ gọi sau khi đã tra cứu đơn"). Ví dụ 1 áp dụng mẫu này.

### 3.5 Model Context Protocol (MCP)
> Định nghĩa: MCP là "một giao thức mở cho phép tích hợp liền mạch giữa ứng dụng LLM và các nguồn dữ liệu, công cụ bên ngoài", cung cấp cách chuẩn hoá để kết nối LLM với ngữ cảnh chúng cần [W10].

MCP lấy cảm hứng từ Language Server Protocol, chuẩn hoá cách tích hợp ngữ cảnh và công cụ vào ứng dụng AI [W10]. Hệ quả (nhận xét của bài): **một** MCP server tra cứu đơn hàng dùng được cho mọi host hỗ trợ MCP.

**Ba vai trò**, giao tiếp bằng JSON-RPC 2.0 [W10]: **host** — ứng dụng LLM khởi tạo kết nối (trợ lý của đồ án); **client** — bộ kết nối nằm trong host; **server** — dịch vụ cung cấp ngữ cảnh và năng lực.

**Ba tính năng phía server** [W10]: **Resources** (ngữ cảnh, dữ liệu cho người dùng hoặc mô hình), **Prompts** (mẫu thông điệp, quy trình cho người dùng), **Tools** (hàm để mô hình thực thi). Phía client có **Elicitation**: server yêu cầu thêm thông tin từ người dùng [W10]. Tool trong MCP là **do mô hình điều khiển** (*model-controlled*); nhưng vì an toàn, "nên luôn có con người trong vòng lặp với khả năng từ chối lời gọi tool": ứng dụng nên hiển thị tool đang mở cho mô hình, báo khi tool được gọi và hỏi xác nhận [W121].

**Thông điệp chính** [W121]. Server hỗ trợ tool phải khai báo capability `tools` (kèm `listChanged` nếu sẽ báo khi danh sách đổi). Client khám phá bằng `tools/list` (có phân trang) và gọi bằng `tools/call`:

```json
{"jsonrpc": "2.0", "id": 2, "method": "tools/call",
 "params": {"name": "get_weather", "arguments": {"location": "New York"}}}
```

Luồng thông điệp theo đặc tả: khám phá (`tools/list`), mô hình chọn tool, gọi (`tools/call`), đưa kết quả cho mô hình [W121]; sơ đồ thêm người dùng, host [W10] và bước xác nhận [W121]. Ví dụ 2 chạy phần host – server; Ví dụ 4 chạy cả vòng, trừ bước xác nhận.

```mermaid
sequenceDiagram
    actor ND as Người dùng
    participant H as Host - agent có MCP client
    participant M as LLM
    participant S as MCP server cskh-demo
    Note over H,S: Khám phá - qua stdio hoặc Streamable HTTP
    H->>S: tools/list
    S-->>H: danh sách tool
    ND->>H: Đơn DH1001 bao giờ tới?
    H->>M: câu hỏi + mô tả tool
    M-->>H: tool call tra_cuu_don_hang với ma_don
    opt tool ghi dữ liệu
        H->>ND: hỏi xác nhận
        ND-->>H: đồng ý hoặc từ chối
    end
    H->>S: tools/call với name, arguments
    S-->>H: content, structuredContent hoặc isError true
    H->>M: kết quả tool dạng ToolMessage
    M-->>H: câu trả lời cuối
    H-->>ND: trả lời
```

Kết quả gồm `content` (danh sách khối `text`, `image`, `audio`, `resource_link`, `resource`) và có thể có `structuredContent` khớp `outputSchema`; tool trả nội dung cấu trúc nên kèm bản JSON dạng văn bản để tương thích ngược [W121].

**Hai loại lỗi** [W121]:
- **Lỗi giao thức** (JSON-RPC error, ví dụ mã `-32602`): tool không tồn tại, yêu cầu sai dạng, lỗi server — mô hình khó tự sửa; client **có thể** chuyển cho mô hình.
- **Lỗi thực thi tool** (`isError: true` trong kết quả): API lỗi, đầu vào sai (ngày sai định dạng, giá trị ngoài miền), lỗi nghiệp vụ — kèm phản hồi để mô hình tự sửa và thử lại; client **nên** chuyển cho mô hình.

**Transport** [W122]: **stdio** — client khởi chạy server như tiến trình con, thông điệp JSON-RPC phân tách bằng dòng mới qua luồng chuẩn; **Streamable HTTP** — mỗi thông điệp là một HTTP POST tới một endpoint MCP, phản hồi là JSON hoặc luồng SSE theo yêu cầu. Ngữ nghĩa giao thức giống nhau trên mọi transport.

**Bản đặc tả 2026-07-28.** Giao thức nền gồm "yêu cầu không trạng thái, tự chứa" và "thoả thuận capability theo từng yêu cầu" [W10]; mỗi yêu cầu mang phiên bản giao thức và capability của client trong `_meta`; các bản trước bắt tay `initialize`, hai bên phát hiện phiên bản và lùi về cách cũ khi cần [W122]. Không có phiên ở mức giao thức nên server cần lưu trạng thái (giỏ hàng, giao dịch) phải trả một **handle** tường minh và nhận lại nó làm đối số ở lời gọi sau [W121]. Bài blog AAIF (viết khi còn là release candidate) nêu: bỏ `initialize`, thêm `server/discover`, giữ tính năng đã deprecate ≥12 tháng, đề xuất deprecate Roots, Sampling, Logging, Dynamic Client Registration, HTTP+SSE (sớm nhất gỡ 28/7/2027) [W11]. Đọc tài liệu trên mạng phải xem nó viết cho bản nào.

**An toàn** [W10][W121]. Tool đại diện cho việc **thực thi mã tuỳ ý** và phải được đối xử thận trọng; host phải có đồng ý rõ ràng của người dùng trước khi gọi tool [W10]. Server **phải** kiểm tra đầu vào, kiểm soát truy cập, giới hạn tần suất, làm sạch đầu ra; client **nên** hỏi xác nhận thao tác nhạy cảm, hiển thị đầu vào, kiểm tra kết quả trước khi đưa cho LLM, đặt timeout, ghi log [W121]. Kịch bản tấn công qua tool: Tuần 14.

### 3.6 Dựng MCP server bằng SDK Python v2
SDK Python chính thức: `pip install "mcp[cli]"`; server tối thiểu dùng `MCPServer` và `@mcp.tool()`; kiểm thử tương tác bằng `mcp dev server.py` (mở MCP Inspector), chạy qua HTTP bằng `mcp run server.py --transport streamable-http` [W123]. Bản v2 có các thay đổi lớn so với v1 [W124]:

| v1 (mã cũ trên mạng) | v2 [W124] |
|---|---|
| `from mcp.server.fastmcp import FastMCP` | `from mcp.server import MCPServer`; đường cũ **bị gỡ** |
| `ClientSession` + `stdio_client`; `create_connected_server_and_client_session()` | Lối dùng chính là lớp `Client` (`ClientSession` vẫn còn cho dùng cấp thấp): URL (Streamable HTTP), `StdioServerParameters` (stdio) hoặc **đối tượng server** (trong bộ nhớ, để kiểm thử) |
| `McpError` | `MCPError` |
| Bắt tay `initialize` | Bản 2026-07-28 không trạng thái; vẫn phục vụ client đời 2025 |

Quan sát trên máy biên soạn (`mcp` 2.3.0, Ví dụ 2–3): (1) SDK sinh `inputSchema` từ gợi ý kiểu và `Field(description=...)` của Pydantic, sinh `outputSchema` khi kiểu trả về được khai báo cụ thể (`BaseModel`, `str`, `dict[str, int]`…), riêng `dict` trơn thì không; (2) toàn bộ docstring thành `description`; (3) muốn thông điệp lỗi đến được mô hình phải ném `ToolError` (`mcp.server.mcpserver.exceptions`) — ngoại lệ khác như `ValueError` bị coi là sự cố, mô hình chỉ nhận câu chung "Error executing tool ..." [W124]; lỗi kiểm đối số của Pydantic vẫn đến được mô hình (Ví dụ 2, 3), còn `MCPError` ném trong tool thành lỗi giao thức [W124]; (4) gọi tool không tồn tại trả về kết quả `isError: True` với "Unknown tool: ...", trong khi đặc tả xếp trường hợp này vào lỗi giao thức [W121] — mã client nên xử lý cả hai dạng.

**Nối MCP với agent LangChain.** LangChain có namespace `langchain.mcp` (cần `langchain[mcp]>=1.4.0`, đang beta) với `MCPAdapter(...)`, `await adapter.list_tools()` rồi đưa thẳng vào `create_agent`; trước 1.4.0 dùng gói `langchain-mcp-adapters` [W128]. Máy biên soạn chưa cài phần phụ thuộc này (thiếu gói `fastmcp`), nên Ví dụ 4 tự viết bộ chuyển đổi khoảng 10 dòng: mỗi tool MCP thành một `StructuredTool` giữ nguyên `name`, `description`, `inputSchema` — thấy rõ MCP chỉ là **nguồn cung tool**, vòng lặp agent không đổi.

### 3.7 Orchestration đa tác tử và Handoff (khái niệm, đọc trước)
Phần này **chỉ ở mức khái niệm**: đọc trước, trên lớp hỏi đáp 15 phút; không có lab, không thuộc Quiz 5 ở mức cài đặt.

**Orchestration (điều phối đa tác tử)** là "tổ chức mạng lưới nhiều Agent chuyên môn hóa (nghiên cứu, phân tích, kiểm duyệt) phối hợp giải quyết quy trình nghiệp vụ liên phòng ban" [S01, Chương 4, Module 4.2]. LangChain nêu ba lý do dùng nhiều tác tử: **quản lý ngữ cảnh** (tri thức chuyên biệt không làm tràn cửa sổ ngữ cảnh), **phát triển phân tán**, **song song hoá** — và lưu ý "một agent với công cụ và prompt phù hợp thường đạt kết quả tương tự" [W125]. Năm mẫu [W125]:

- **Subagents**: agent chính điều phối các agent con như công cụ, kết quả quay về agent chính.
- **Handoffs**: hành vi đổi theo trạng thái; tool chuyển tác tử hoặc đổi prompt/tool của tác tử đang chạy.
- **Skills**: prompt và tri thức chuyên biệt nạp khi cần. **Router**: một bước phân loại rồi chuyển tới agent chuyên biệt. **Custom workflow**: luồng LangGraph tự thiết kế.

Trong ví dụ một bước của [W125], subagents cần 4 lượt gọi mô hình, ba mẫu còn lại 3 lượt; với yêu cầu lặp lại, mẫu có trạng thái (Handoffs, Skills) tiết kiệm 40–50% lượt gọi. Trọng tâm thiết kế là **context engineering**: mỗi tác tử thấy thông tin gì [W125].

**Handoff (chuyển giao)** là "cơ chế chuyển tiếp mượt mà giữa các Agent chuyên biệt hoặc chuyển giao sang nhân viên hỗ trợ trực tiếp khi độ tin cậy (confidence) xuống thấp" [S01, Chương 4, Module 4.2]. Trong LangChain, mẫu handoffs hoạt động theo trạng thái: một tool cập nhật biến trạng thái (ví dụ `current_step`) bằng `Command`, middleware đọc biến này để đổi system prompt và tập tool; hợp với **ràng buộc tuần tự**, như chăm sóc khách hàng (CSKH) phải thu mã bảo hành trước khi hoàn tiền [W126]. Lưu ý kỹ thuật: khi tool chuyển giao cập nhật danh sách thông điệp, nó phải kèm `ToolMessage` khớp `tool_call_id`, nếu không lịch sử hội thoại bị hỏng [W126].

**Handoff sang người theo ngưỡng tin cậy.** Gọi $c \in [0, 1]$ là điểm tin cậy của câu trả lời, $\tau$ là ngưỡng: chuyển cho nhân viên khi $c < \tau$. Nguồn của $c$ do nhóm chọn (điểm truy xuất top-1 ở Tuần 11, điểm LLM judge ở Tuần 12) và phải kiểm trên bộ Evals trước khi tin. Chọn $\tau$ bằng mô hình chi phí đơn giản do bài đặt ra:

$$
\text{CP}(\tau) = C_h \cdot N_h(\tau) + C_e \cdot N_e(\tau)
$$

Trong đó: $N_h(\tau)$ là số hội thoại chuyển cho người (có $c < \tau$); $N_e(\tau)$ là số hội thoại agent tự trả lời ($c \ge \tau$) nhưng **sai**; $C_h$ là chi phí một lần chuyển (thời gian nhân viên); $C_e$ là chi phí một câu trả lời sai đến tay khách. Tăng $\tau$ thì $N_h$ tăng, $N_e$ giảm (Ví dụ 5). Yêu cầu 3 của đề bài đồ án S01 là "thiết lập cơ chế chuyển giao sang nhân viên hỗ trợ khi độ tin cậy thấp" [S01, Chương 4, Bài thực hành Chương 4].

### 3.8 Đánh giá agent
Đánh giá RAG ở Tuần 12 chỉ nhìn câu trả lời; với agent còn phải nhìn **đường đi**: eval cho agent xem xét **quỹ đạo thực thi** (*trajectory*) — chuỗi thông điệp và lời gọi tool — so với tham chiếu hoặc tiêu chí, giúp bắt lỗi hồi quy khi đổi prompt, tool hay mô hình [W127]. Hai cách [W127]:
- **Trajectory match** (xác định, nhanh, không tốn phí) với bốn chế độ: `strict` — cùng lời gọi tool, cùng thứ tự; `unordered` — cùng lời gọi, thứ tự tuỳ ý; `subset` — agent chỉ gọi tool có trong tham chiếu (không thêm); `superset` — agent gọi ít nhất các tool tham chiếu (được thêm). Gói `agentevals`, hàm `create_trajectory_match_evaluator`.
- **LLM-as-judge cho quỹ đạo** (`create_trajectory_llm_as_judge`): không bắt buộc quỹ đạo tham chiếu; hạn chế của LLM judge như Tuần 12, mục 3.6.

Bộ chỉ số đề xuất cho đồ án (tổng hợp của bài; evaluator, kiểm thử hồi quy theo [W116]): **kết quả** — tỷ lệ hoàn thành, xét cả câu trả lời lẫn **trạng thái hệ thống** (phiếu có tạo đúng không); **chọn tool** — tỷ lệ khớp quỹ đạo [W127]; **đối số** — tỷ lệ lời gọi bị `isError` do đầu vào sai [W121]; **hiệu suất** — $N_{\text{LLM}}$ so với tối thiểu (mục 3.2); **an toàn** — tỷ lệ hành động ghi có xác nhận, handoff đúng; **vận hành** — độ trễ p50/p95, chi phí token (Tuần 12).

Chọn chế độ khớp theo nghiệp vụ: quy trình bắt buộc "tra cứu trước, tạo phiếu sau" cần `strict`; chỉ cần "không gọi tool ngoài danh sách" thì `subset` là kiểm tra an toàn tối thiểu.

### 3.9 Mốc đánh giá trong tuần
- **Quiz 5** (10 phút, đầu buổi lý thuyết), thuộc thành phần quiz của A1; nội dung và đề do hạng mục đánh giá riêng biên soạn.
- **Mốc đồ án 2**: nộp **video demo RAG + Agent dài 3 phút** ngoài giờ, không báo cáo trên lớp; tự học: tích hợp ≥2 tool vào đồ án (đề cương tuần 13).
- **Lab tuần 13**: dựng MCP server nhỏ và gọi từ agent; để giảm tải, dùng server mẫu (Ví dụ 2), sinh viên chỉ thêm **1 tool**; đề và bộ kiểm thử thuộc hạng mục lab riêng.

## 4. Ví dụ minh hoạ
Bối cảnh chung: CSKH của một sàn thương mại điện tử ở Việt Nam (dữ liệu giả lập), đúng đề đồ án "tra cứu trạng thái đơn hàng từ cơ sở dữ liệu giả lập và tạo phiếu hỗ trợ" [S01, Chương 4, Bài thực hành Chương 4]. Mã Ví dụ 2–4 đặt chung một thư mục.

### Ví dụ 1 — Viết lại một mô tả tool kém [W120][W121] (CLO6 · Bloom 3)
**Đề:** Một nhóm khai báo tool:

```json
{"name": "lookup order", "description": "get order",
 "parameters": {"type": "object", "properties": {"id": {"type": "string"}}}}
```

Chỉ ra các vi phạm khuyến nghị và viết lại theo mẫu năm phần (mục 3.4).

**Lời giải.**
- Bước 1 — tên: `lookup order` có dấu cách, vi phạm [W120] và quy tắc ký tự của MCP [W121] → `tra_cuu_don_hang`.
- Bước 2 — mô tả: "get order" không nói khi nào dùng, đọc hay ghi → thêm ba ý: làm gì, khi nào dùng, chỉ đọc [W120].
- Bước 3 — tham số: `id` không nói định dạng, không có `required` → đổi tên `ma_don`, mô tả "DH + 4 chữ số, ví dụ DH1001", thêm `"required": ["ma_don"]` [W120].
- Bước 4 — chi phí: mô tả dài tăng $d$ ở mọi lượt (mục 3.2), nhưng vài chục token rẻ hơn một lời gọi sai làm thêm một lượt LLM (Ví dụ 4).

Kết quả là khai báo ở mục 3.3. Bản MCP của cùng tool (Ví dụ 2) có thêm `outputSchema` và `annotations.readOnlyHint = true`.

**Nhận xét:** Mô tả tốt giúp chọn đúng tool và điền đúng đối số — loại lỗi gây vòng thừa trong Ví dụ 4.

### Ví dụ 2 — MCP server mẫu và hai cách gọi: trong bộ nhớ và stdio [W121][W122][W123][W124] (CLO6 · Bloom 3)
**Đề:** Dựng server `cskh-demo` có tool `tra_cuu_don_hang`; liệt kê tool, gọi với mã đúng, mã sai, thiếu đối số, tên tool sai; gọi qua stdio.

**Lời giải** (đã chạy). Server mẫu — cũng là mã khởi đầu của lab:

```python
"""server_cskh.py — MCP server mẫu của Tuần 13: tra cứu đơn hàng (dữ liệu giả lập)."""
from typing import Annotated
from pydantic import BaseModel, Field
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations

mcp = MCPServer("cskh-demo", log_level="WARNING")

DON_HANG = {  # "cơ sở dữ liệu" giả lập
    "DH1001": {"trang_thai": "đang giao", "du_kien": "2026-12-20", "tong_tien": 450_000},
    "DH1002": {"trang_thai": "đã giao", "du_kien": "2026-12-15", "tong_tien": 1_200_000},
}

class DonHang(BaseModel):
    ma_don: str
    trang_thai: str
    du_kien: str = Field(description="Ngày giao dự kiến, YYYY-MM-DD")
    tong_tien: int = Field(description="Tổng tiền, đơn vị đồng")

@mcp.tool(annotations=ToolAnnotations(read_only_hint=True))
def tra_cuu_don_hang(
    ma_don: Annotated[str, Field(description="Mã đơn dạng DH + 4 chữ số, ví dụ DH1001")],
) -> DonHang:
    """Tra cứu trạng thái một đơn hàng. Chỉ đọc, không thay đổi dữ liệu.
    Dùng khi khách hỏi đơn đang ở đâu, bao giờ giao, tổng tiền bao nhiêu."""
    ma = ma_don.strip().upper()
    if ma not in DON_HANG:
        raise ToolError(f"Không tìm thấy đơn {ma}. Hãy hỏi lại khách mã đơn (dạng DH + 4 chữ số).")
    return DonHang(ma_don=ma, **DON_HANG[ma])

if __name__ == "__main__":
    mcp.run()          # mặc định: transport stdio
```

Chương trình thử:

```python
"""thu_server.py — gọi server mẫu theo hai cách: trong bộ nhớ và qua stdio."""
import asyncio, json, sys
from mcp import Client, StdioServerParameters
from server_cskh import mcp as server

async def main():
    async with Client(server) as c:                       # (a) trong bộ nhớ: dùng để kiểm thử
        print("Phiên bản giao thức:", c.protocol_version)
        t = (await c.list_tools()).tools[0]
        print("name:", t.name, "| readOnlyHint:", t.annotations.read_only_hint)
        print("inputSchema:", json.dumps(t.input_schema["properties"], ensure_ascii=False))
        print("outputSchema.required:", t.output_schema["required"])
        for args in [{"ma_don": "dh1001"}, {"ma_don": "DH9999"}, {}]:
            r = await c.call_tool("tra_cuu_don_hang", args)
            print(args, "-> isError:", r.is_error, "|", r.structured_content or r.content[0].text.splitlines()[0])
        r = await c.call_tool("xoa_don_hang", {"ma_don": "DH1002"})
        print("tool không tồn tại -> isError:", r.is_error, "|", r.content[0].text)
    params = StdioServerParameters(command=sys.executable, args=["server_cskh.py"])
    async with Client(params) as c:                       # (b) stdio: client khởi chạy server làm tiến trình con
        r = await c.call_tool("tra_cuu_don_hang", {"ma_don": "DH1002"})
        print("stdio:", c.server_info.name, "->", r.structured_content)

asyncio.run(main())
```

```text
Phiên bản giao thức: 2026-07-28
name: tra_cuu_don_hang | readOnlyHint: True
inputSchema: {"ma_don": {"description": "Mã đơn dạng DH + 4 chữ số, ví dụ DH1001", "title": "Ma Don", "type": "string"}}
outputSchema.required: ['ma_don', 'trang_thai', 'du_kien', 'tong_tien']
{'ma_don': 'dh1001'} -> isError: False | {'ma_don': 'DH1001', 'trang_thai': 'đang giao', 'du_kien': '2026-12-20', 'tong_tien': 450000}
{'ma_don': 'DH9999'} -> isError: True | Error executing tool tra_cuu_don_hang: Không tìm thấy đơn DH9999. Hãy hỏi lại khách mã đơn (dạng DH + 4 chữ số).
{} -> isError: True | Error executing tool tra_cuu_don_hang: 1 validation error for tra_cuu_don_hangArguments
tool không tồn tại -> isError: True | Unknown tool: xoa_don_hang
stdio: cskh-demo -> {'ma_don': 'DH1002', 'trang_thai': 'đã giao', 'du_kien': '2026-12-15', 'tong_tien': 1200000}
```

**Đọc kết quả:** Client v2 dùng bản 2026-07-28 [W124]; `inputSchema` lấy mô tả từ `Field(description=...)`, `outputSchema` sinh từ `DonHang` nên có `structuredContent` [W121]. `dh1001` vẫn tra được nhờ `strip().upper()` — server tự chuẩn hoá, không tin mô hình [W121]. Mã sai, thiếu đối số là **lỗi thực thi** có thông điệp để mô hình tự sửa; tool không tồn tại trả `isError` dù đặc tả xếp vào lỗi giao thức (mục 3.6). Phần (b) đổi sang stdio mà không đổi mã tool [W122]; `args=["server_cskh.py"]` là đường dẫn tương đối, phải chạy từ thư mục chứa server.

### Ví dụ 3 — Mở rộng server thêm 1 tool ghi dữ liệu [W120][W121] (CLO6 · Bloom 3)
**Đề:** Thêm tool `tao_phieu_ho_tro(ma_don, noi_dung, muc_do)`; `muc_do` chỉ nhận `thap`, `trung_binh`, `cao`; `noi_dung` 10–500 ký tự; khai báo annotations cho tool **ghi**; kiểm một lời gọi đúng, một lời gọi sai.

**Lời giải** (đã chạy). Bước 1 — ràng buộc: tập cố định → `Literal` (sinh `enum` [W120]); độ dài → `min_length`/`max_length`. Bước 2 — annotations: ghi nên `read_only_hint=False`; không xoá/ghi đè nên `destructive_hint=False`; mỗi lần gọi tạo phiếu mới nên `idempotent_hint=False`; không chạm hệ thống ngoài nên `open_world_hint=False` (tên trường theo `ToolAnnotations` của SDK; [W121] không định nghĩa từng trường, giải nghĩa là của bài). Bước 3 — mô tả nêu điều kiện tiên quyết và xác nhận (mục 3.4).

```python
"""server_cskh_mo_rong.py — mở rộng server mẫu thêm 1 tool: tao_phieu_ho_tro (ghi dữ liệu)."""
from datetime import date
from typing import Annotated, Literal
from pydantic import BaseModel, Field
from mcp.types import ToolAnnotations
from mcp.server.mcpserver.exceptions import ToolError
from server_cskh import mcp, DON_HANG

PHIEU: list[dict] = []          # bảng phiếu hỗ trợ giả lập (trong RAM)

class Phieu(BaseModel):
    ma_phieu: str
    ma_don: str
    muc_do: str
    ngay_tao: str

@mcp.tool(annotations=ToolAnnotations(read_only_hint=False, destructive_hint=False,
                                      idempotent_hint=False, open_world_hint=False))
def tao_phieu_ho_tro(
    ma_don: Annotated[str, Field(description="Mã đơn dạng DH + 4 chữ số")],
    noi_dung: Annotated[str, Field(description="Mô tả vấn đề của khách, 10–500 ký tự",
                                   min_length=10, max_length=500)],
    muc_do: Annotated[Literal["thap", "trung_binh", "cao"],
                      Field(description="Mức ưu tiên; 'cao' khi giao trễ hoặc khách khiếu nại")] = "trung_binh",
) -> Phieu:
    """Tạo phiếu hỗ trợ cho bộ phận chăm sóc khách hàng (GHI dữ liệu, mỗi lần gọi tạo một phiếu mới).
    Chỉ gọi sau khi đã tra cứu đơn và khách xác nhận muốn tạo phiếu."""
    ma = ma_don.strip().upper()
    if ma not in DON_HANG:
        raise ToolError(f"Không tìm thấy đơn {ma}; không tạo phiếu.")
    p = Phieu(ma_phieu=f"PH{len(PHIEU) + 1:04d}", ma_don=ma, muc_do=muc_do,
              ngay_tao=date(2026, 12, 18).isoformat())     # ngày cố định để kết quả tái lập được
    PHIEU.append(p.model_dump() | {"noi_dung": noi_dung})
    return p
```

Thử bằng `Client(server)` như Ví dụ 2 (liệt kê annotations, in schema của `muc_do`, gọi một lần đúng, một lần sai `noi_dung="trễ", muc_do="gấp"`, đếm phiếu):

```text
tra_cuu_don_hang | annotations: {'read_only_hint': True}
tao_phieu_ho_tro | annotations: {'read_only_hint': False, 'destructive_hint': False, 'idempotent_hint': False, 'open_world_hint': False}
{"default": "trung_binh", "description": "Mức ưu tiên; 'cao' khi giao trễ hoặc khách khiếu nại", "enum": ["thap", "trung_binh", "cao"], "title": "Muc Do", "type": "string"}
False {'ma_phieu': 'PH0001', 'ma_don': 'DH1001', 'muc_do': 'cao', 'ngay_tao': '2026-12-18'}
True Error executing tool tao_phieu_ho_tro: 2 validation errors for tao_phieu_ho_troArguments
Số phiếu: 1
```

**Nhận xét:** Lời gọi sai bị chặn **trước** khi chạy thân hàm (2 lỗi: `noi_dung` quá ngắn, `muc_do` ngoài tập), bảng vẫn 1 phiếu. Host có thể dựa vào `read_only_hint=False` để hỏi xác nhận, nhưng không tin annotations của server lạ [W121].

### Ví dụ 4 — Agent LangChain v1 gọi tool MCP và đánh giá quỹ đạo [W102][W121][W127] (CLO5, CLO6 · Bloom 4)
**Đề:** Nối hai tool MCP vào `create_agent`; mô hình giả lập phát tool call định sẵn, lần đầu điền sai mã đơn (`DH101`). In quỹ đạo và so với tham chiếu `[tra_cuu_don_hang, tao_phieu_ho_tro]` theo bốn chế độ khớp.

**Lời giải** (đã chạy). Bước 1 — bộ chuyển đổi MCP → LangChain và agent:

```python
"""agent_mcp.py — agent LangChain v1 gọi tool của MCP server qua bộ chuyển đổi tự viết."""
import asyncio
from langchain.agents import create_agent
from langchain_core.tools import StructuredTool
from langchain_core.language_models.fake_chat_models import FakeMessagesListChatModel
from langchain_core.messages import AIMessage
from mcp import Client
from server_cskh_mo_rong import mcp as server   # server mẫu + tool mở rộng

def mcp_sang_langchain(client, t):
    """Bọc một tool MCP thành tool LangChain: giữ nguyên name, description, inputSchema."""
    async def goi(**kwargs):
        r = await client.call_tool(t.name, kwargs)
        text = "\n".join(c.text for c in r.content if c.type == "text")
        return ("LỖI: " if r.is_error else "") + text   # lỗi thực thi vẫn trả cho mô hình
    return StructuredTool.from_function(coroutine=goi, name=t.name,
                                        description=t.description, args_schema=t.input_schema)

class MoHinhGiaLap(FakeMessagesListChatModel):
    def bind_tools(self, tools, **kwargs):          # mẹo kiểm thử: bỏ qua việc gắn tool
        return self

KICH_BAN = [   # "quyết định" soạn sẵn của LLM, gồm một lần gọi sai mã đơn
    AIMessage(content="", tool_calls=[{"name": "tra_cuu_don_hang", "args": {"ma_don": "DH101"}, "id": "c1"}]),
    AIMessage(content="", tool_calls=[{"name": "tra_cuu_don_hang", "args": {"ma_don": "DH1001"}, "id": "c2"}]),
    AIMessage(content="", tool_calls=[{"name": "tao_phieu_ho_tro", "args": {"ma_don": "DH1001",
              "noi_dung": "Khách hỏi đơn DH1001 đang giao, muốn được ưu tiên", "muc_do": "cao"}, "id": "c3"}]),
    AIMessage(content="Đơn DH1001 đang giao, dự kiến 20/12/2026. Em đã tạo phiếu PH0001 mức ưu tiên cao."),
]

async def main():
    async with Client(server) as client:
        tools = [mcp_sang_langchain(client, t) for t in (await client.list_tools()).tools]
        agent = create_agent(model=MoHinhGiaLap(responses=KICH_BAN), tools=tools,
                             system_prompt="Bạn là trợ lý CSKH. Tra cứu đơn trước khi trả lời.")
        kq = await agent.ainvoke({"messages": [{"role": "user",
              "content": "Đơn DH1001 của tôi bao giờ tới? Tạo phiếu ưu tiên giúp tôi."}]})
    for m in kq["messages"]:
        if getattr(m, "tool_calls", None):
            print(f"{type(m).__name__:12} -> gọi", [(c["name"], c["args"]) for c in m.tool_calls])
        else:
            print(f"{type(m).__name__:12} ->", m.content.replace("\n", " ")[:95])
    return kq

if __name__ == "__main__":
    asyncio.run(main())
```

Bước 2 — đánh giá quỹ đạo. Bản tự cài, so theo **tên** tool (gói `agentevals` [W127] so cả đối số, cho phép tuỳ chỉnh cách so):

```python
"""danh_gia_quy_dao.py — so quỹ đạo tool call với tham chiếu theo 4 chế độ."""
import asyncio
from collections import Counter
from agent_mcp import main as chay_agent

def lay_quy_dao(messages):
    goi = [c["name"] for m in messages for c in (getattr(m, "tool_calls", None) or [])]
    loi = sum(1 for m in messages if type(m).__name__ == "ToolMessage" and m.content.startswith("LỖI"))
    luot_llm = sum(1 for m in messages if type(m).__name__ == "AIMessage")
    return goi, loi, luot_llm

def khop(thuc_te, tham_chieu, che_do):
    if che_do == "strict":    return thuc_te == tham_chieu                    # cùng tool, cùng thứ tự
    if che_do == "unordered": return Counter(thuc_te) == Counter(tham_chieu)  # cùng tool, khác thứ tự được
    if che_do == "subset":    return set(thuc_te) <= set(tham_chieu)          # không gọi tool ngoài tham chiếu
    if che_do == "superset":  return Counter(tham_chieu) <= Counter(thuc_te)  # gọi ít nhất các tool tham chiếu

kq = asyncio.run(chay_agent())
goi, loi, luot = lay_quy_dao(kq["messages"])
tham_chieu = ["tra_cuu_don_hang", "tao_phieu_ho_tro"]
print("\nQuỹ đạo:", goi, "| tool lỗi:", loi, "| lượt gọi LLM:", luot)
for cd in ["strict", "unordered", "subset", "superset"]:
    print(f"{cd:9} -> {khop(goi, tham_chieu, cd)}")
print(f"Hiệu suất bước = {len(tham_chieu)}/{len(goi)} = {len(tham_chieu)/len(goi):.3f}")
```

```text
HumanMessage -> Đơn DH1001 của tôi bao giờ tới? Tạo phiếu ưu tiên giúp tôi.
AIMessage    -> gọi [('tra_cuu_don_hang', {'ma_don': 'DH101'})]
ToolMessage  -> LỖI: Error executing tool tra_cuu_don_hang: Không tìm thấy đơn DH101. Hãy hỏi lại khách mã đơn 
AIMessage    -> gọi [('tra_cuu_don_hang', {'ma_don': 'DH1001'})]
ToolMessage  -> {   "ma_don": "DH1001",   "trang_thai": "đang giao",   "du_kien": "2026-12-20",   "tong_tien": 
AIMessage    -> gọi [('tao_phieu_ho_tro', {'ma_don': 'DH1001', 'noi_dung': 'Khách hỏi đơn DH1001 đang giao, muốn được ưu tiên', 'muc_do': 'cao'})]
ToolMessage  -> {   "ma_phieu": "PH0001",   "ma_don": "DH1001",   "muc_do": "cao",   "ngay_tao": "2026-12-18" }
AIMessage    -> Đơn DH1001 đang giao, dự kiến 20/12/2026. Em đã tạo phiếu PH0001 mức ưu tiên cao.

Quỹ đạo: ['tra_cuu_don_hang', 'tra_cuu_don_hang', 'tao_phieu_ho_tro'] | tool lỗi: 1 | lượt gọi LLM: 4
strict    -> False
unordered -> False
subset    -> True
superset  -> True
Hiệu suất bước = 2/3 = 0.667
```

**Đọc kết quả:**
- Lỗi thực thi quay lại mô hình dưới dạng `ToolMessage` nên vòng sau "tự sửa" — đúng mục đích của `isError` [W121]. Sửa sai ở đây soạn sẵn: ví dụ kiểm chứng **cơ chế**, không phải chất lượng mô hình.
- $K = 3$, $N_{\text{LLM}} = 4$; quỹ đạo tối thiểu chỉ cần $K = 2$ (mục 3.2). `strict`, `unordered` trượt vì thừa một lời gọi; `subset`, `superset` đạt. Nếu CSKH cấm lời gọi thừa thì quỹ đạo **không đạt**.
- Nếu khách chỉ hỏi trạng thái mà agent tự tạo phiếu thì `superset` vẫn đạt nhưng vi phạm nguyên tắc xác nhận [W120][W121] — cần evaluator riêng cho hành động ghi.

### Ví dụ 5 — Chọn ngưỡng handoff sang nhân viên (dữ liệu giả lập) [S01, Chương 4, Module 4.2] (CLO5 · Bloom 5)
**Đề:** Nhóm chạy agent CSKH trên 10 hội thoại trong bộ Evals; mỗi hội thoại có điểm tin cậy $c$ và nhãn đúng/sai do người chấm:

| Hội thoại | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| $c$ | 0,95 | 0,91 | 0,88 | 0,82 | 0,77 | 0,70 | 0,62 | 0,55 | 0,48 | 0,30 |
| Đúng? | Đ | Đ | Đ | S | Đ | Đ | S | S | Đ | S |

Chuyển cho người khi $c < \tau$. Với $C_h = 1$ và $C_e = 5$ (câu trả lời sai đến tay khách tốn gấp 5 lần một lần chuyển), tìm $\tau \in [0; 1]$ cho $\text{CP}(\tau)$ nhỏ nhất, làm lại với $C_e = 2$, đánh giá độ tin cậy của lựa chọn.

**Lời giải.**
- Bước 1 — rút gọn: $N_h$, $N_e$ chỉ đổi khi $\tau$ vượt qua một giá trị $c$ trong dữ liệu; mọi $\tau$ trong cùng khoảng giữa hai giá trị liên tiếp cho cùng kết quả, nên xét đủ 11 khoảng. Chỉ thử vài ngưỡng "tròn" (0,5; 0,6; 0,8) sẽ bỏ sót khoảng $(0{,}62; 0{,}70]$.
- Bước 2 — mẫu tính với $\tau = 0{,}66$ (thuộc $(0{,}62; 0{,}70]$): chuyển 7–10 → $N_h = 4$; tự trả lời 1–6, chỉ sai hội thoại 4 → $N_e = 1$; $\text{CP} = 4 + 1 \times 5 = 9$. Hội thoại 9 (đúng) bị chuyển thừa.
- Bước 3 — toàn bộ các khoảng:

| Khoảng của $\tau$ | $N_h$ | $N_e$ | Tỷ lệ sai khi tự trả lời | $\text{CP}$ ($C_e = 5$) | $\text{CP}$ ($C_e = 2$) |
|---|---|---|---|---|---|
| $[0; 0{,}30]$ | 0 | 4 | 40,0% | 20 | 8 |
| $(0{,}30; 0{,}48]$ | 1 | 3 | 33,3% | 16 | 7 |
| $(0{,}48; 0{,}55]$ | 2 | 3 | 37,5% | 17 | 8 |
| $(0{,}55; 0{,}62]$ | 3 | 2 | 28,6% | 13 | 7 |
| $(0{,}62; 0{,}70]$ | 4 | 1 | 16,7% | 9 | **6** |
| $(0{,}70; 0{,}77]$ | 5 | 1 | 20,0% | 10 | 7 |
| $(0{,}77; 0{,}82]$ | 6 | 1 | 25,0% | 11 | 8 |
| $(0{,}82; 0{,}88]$ | 7 | 0 | 0% | **7** | 7 |
| $(0{,}88; 0{,}91]$ | 8 | 0 | 0% | 8 | 8 |
| $(0{,}91; 0{,}95]$ | 9 | 0 | 0% | 9 | 9 |
| $(0{,}95; 1]$ | 10 | 0 | — | 10 | 10 |

Kiểm bằng Python (đã chạy):

```python
"""nguong_handoff.py — tau tối ưu: chỉ cần xét các khoảng giữa hai giá trị c liên tiếp."""
c    = [0.95, 0.91, 0.88, 0.82, 0.77, 0.70, 0.62, 0.55, 0.48, 0.30]
dung = [1, 1, 1, 0, 1, 1, 0, 0, 1, 0]           # 1 = đúng, 0 = sai
moc  = [0.0] + sorted(c) + [1.0]

def cac_khoang():               # mọi tau trong (a; tau] cho cùng N_h, N_e
    for a, tau in zip(moc, moc[1:]):
        n_h = sum(x < tau for x in c)
        n_e = sum(x >= tau and d == 0 for x, d in zip(c, dung))
        yield (a, tau), n_h, n_e

def tot_nhat(c_e, max_chuyen=10, c_h=1):
    return min((c_h * n_h + c_e * n_e, k, n_h, n_e) for k, n_h, n_e in cac_khoang() if n_h <= max_chuyen)

for c_e, gioi_han in [(5, 10), (2, 10)]:
    cp, (a, b), n_h, n_e = tot_nhat(c_e, gioi_han)
    print(f"C_e={c_e}, chuyển tối đa {gioi_han}: tau trong ({a:.2f}; {b:.2f}] -> N_h={n_h}, N_e={n_e}, CP={cp}")
```

```text
C_e=5, chuyển tối đa 10: tau trong (0.82; 0.88] -> N_h=7, N_e=0, CP=7
C_e=2, chuyển tối đa 10: tau trong (0.62; 0.70] -> N_h=4, N_e=1, CP=6
```

- Bước 4 — chọn: với $C_e = 5$, tối ưu là $\tau \in (0{,}82; 0{,}88]$ ($\text{CP} = 7$) nhưng chuyển 70% cho người — agent gần như chỉ là bộ lọc. Với $C_e = 2$, tối ưu chuyển sang $\tau \in (0{,}62; 0{,}70]$ ($\text{CP} = 6$, chuyển 40%). Ngưỡng tối ưu phụ thuộc mạnh vào $C_e/C_h$ — quyết định kinh doanh, không phải kỹ thuật. Nên đặt $\tau$ giữa khoảng (ví dụ 0,66), không sát mép 0,70 nơi hội thoại 6 nằm: dao động nhỏ của $c$ là đổi quyết định.
- Bước 5 — độ tin cậy: (1) 10 hội thoại quá ít, mỗi hội thoại là 10 điểm phần trăm (Tuần 12, mục 3.4); (2) ngưỡng chọn trên chính dữ liệu đánh giá → lạc quan, phải kiểm trên hội thoại mới; (3) $c$ chưa tách bạch đúng/sai (hội thoại 4 sai nhưng $c = 0{,}82$, hội thoại 9 đúng nhưng $c = 0{,}48$) — cải thiện nguồn của $c$ có lợi hơn chỉnh $\tau$.

**Nhận xét:** Ví dụ "đánh giá và đề xuất có căn cứ" của CLO5: kết luận đi kèm giả định chi phí, cỡ mẫu, cách kiểm chứng và cách tìm tối ưu không bỏ sót ngưỡng. Cơ chế handoff được giáo trình yêu cầu [S01, Chương 4, Module 4.2]; mô hình chi phí là của bài.

## 5. Lỗi thường gặp và hiểu lầm

| Hiểu lầm | Thực tế | Cách nhận biết (nguồn) |
|---|---|---|
| Với Function Calling, mô hình tự chạy hàm | Mô hình chỉ trả tên + đối số + `id`; ứng dụng thực thi rồi gửi kết quả lại | Không có bước 3 thì không có kết quả nào ([W120]) |
| Trả kết quả hàm mà không kèm `id` | Phải trả đúng `id`; với lời gọi song song, API ghép kết quả bằng `id`. Ví dụ chính thức còn thêm lượt của mô hình vào `contents` trước | Đối chiếu mã với mục 3.3 ([W120]) |
| Càng nhiều tool càng mạnh | Mô tả tool tính vào token đầu vào ở mọi lượt; khuyến nghị tối đa 10–20 tool đang bật | $d$ tăng, chọn nhầm tool ([W120]; mục 3.2) |
| MCP thay thế Function Calling | MCP chuẩn hoá cách **cung cấp** tool cho ứng dụng; mô hình vẫn gọi tool qua cơ chế gọi hàm của nhà cung cấp | Ví dụ 4: tool MCP được bọc thành tool LangChain ([W10][W121]) |
| Mã `from mcp.server.fastmcp import FastMCP` trên mạng chạy được với SDK mới | v2 gỡ hẳn đường import này; dùng `from mcp.server import MCPServer` | `ModuleNotFoundError` khi import ([W124]) |
| Ném `ValueError` trong tool là mô hình biết lỗi gì | SDK 2.3.0 giấu nội dung ngoại lệ thường; phải dùng `ToolError` | Mô hình chỉ thấy "Error executing tool ..." (mục 3.6) |
| `readOnlyHint` của server bảo đảm tool an toàn | Annotations là gợi ý, không tin cậy nếu server không tin cậy | ([W121]; Ví dụ 3) |
| Agent trả lời đúng là đủ | Phải xem quỹ đạo: lời gọi thừa, gọi sai, hành động ghi chưa xác nhận | Trajectory match ([W127]; Ví dụ 4) |

## 6. Tóm tắt
- Agent gọi công cụ trong vòng lặp tới khi xong tác vụ [W102], khác chatbot ở lập kế hoạch, phân rã mục tiêu, hành động [S01, Chương 4, Module 4.2]; $N_{\text{LLM}} = K + 1$, mô tả tool tính vào token mọi lượt [W120].
- Function Calling: khai báo → lời gọi có `id` → **ứng dụng** thực thi → gửi kết quả kèm `id`; chế độ `AUTO`/`ANY`/`NONE`/`VALIDATED` [W120].
- Mô tả tool là prompt: tên không dấu cách, nói khi nào dùng, tham số có định dạng/`enum`/`required`, lỗi có ích, xác nhận trước hành động hệ quả; annotations không tin cậy [W120][W121].
- MCP: host – client – server qua JSON-RPC 2.0; `tools/list`, `tools/call`; lỗi giao thức và `isError`; stdio, Streamable HTTP; bản 2026-07-28 không trạng thái [W10][W11][W121][W122].
- SDK Python v2: `MCPServer`, `@mcp.tool()`, `ToolError`, `Client`; `FastMCP` đã bị gỡ [W123][W124]; LangChain dùng `langchain.mcp` hoặc bộ chuyển đổi tự viết [W128].
- Orchestration chỉ khi một agent không đủ [W125]; handoff theo trạng thái [W126] hoặc sang người khi $c < \tau$ [S01, Chương 4, Module 4.2], chọn $\tau$ bằng cách xét mọi khoảng giữa các giá trị $c$.
- Đánh giá agent bằng quỹ đạo (strict/unordered/subset/superset) [W127] và chỉ số kết quả, đối số, số bước, an toàn, độ trễ [W116].

## 7. Câu hỏi ôn tập
1. Theo giáo trình, AI Agent khác chatbot ở những năng lực nào? Đối chiếu với định nghĩa agent của LangChain. *(CLO6 · Bloom 2)* [S01, Chương 4, Module 4.2][W102]
2. Mô tả bốn bước Function Calling. Ở bước nào ứng dụng phải kiểm quyền và xác nhận với người dùng? Vì sao không giao cho mô hình? *(CLO6 · Bloom 2)* [W120]
3. Một agent có system prompt 300 token, 8 tool với tổng mô tả 1.200 token. Một yêu cầu cần $K = 2$ vòng gọi tool, lịch sử ở ba lượt lần lượt 50, 250, 450 token. Tính $N_{\text{LLM}}$ và $T_{\text{vào}}$; tính lại khi chỉ bật 3 tool liên quan (tổng mô tả 400 token). *(CLO6 · Bloom 3)* [W120]
4. Viết khai báo MCP (`name`, `description`, `inputSchema`) cho tool `huy_don_hang(ma_don, ly_do)`, trong đó `ly_do` thuộc tập cố định; chọn annotations phù hợp và giải thích từng giá trị. *(CLO6 · Bloom 3)* [W120][W121]
5. Trong Ví dụ 2, phân loại ba kết quả `isError: True` theo hai loại lỗi của đặc tả MCP. Trường hợp nào SDK 2.3.0 xử lý khác đặc tả? Mã client nên viết thế nào để chịu được cả hai cách? *(CLO6 · Bloom 3)* [W121]
6. Một bạn chép mã server từ blog năm 2025 (`FastMCP`, `ClientSession`) và gặp lỗi import với `mcp` 2.3.0. Liệt kê các chỗ phải sửa theo bảng v1 → v2. *(CLO6 · Bloom 3)* [W124]
7. Agent của nhóm có quỹ đạo `[tra_cuu_don_hang, tao_phieu_ho_tro, tra_cuu_don_hang]`, tham chiếu `[tra_cuu_don_hang, tao_phieu_ho_tro]`. Kết quả bốn chế độ khớp là gì? Chế độ nào phù hợp với quy định "phải tra cứu trước khi tạo phiếu"? *(CLO5 · Bloom 4)* [W127]
8. So sánh mẫu Subagents và Handoffs theo số lượt gọi mô hình, khả năng kiểm soát tập trung và phù hợp với quy trình CSKH nhiều bước. Khi nào nên giữ một agent duy nhất? *(CLO6 · Bloom 4)* [W125][W126]
9. Dùng bảng Ví dụ 5, giả sử doanh nghiệp đặt thêm ràng buộc "không chuyển quá 40% hội thoại cho người". Chọn $\tau$ với $C_e = 5$ và đánh giá rủi ro của lựa chọn; đề xuất cách thu thêm bằng chứng trước khi triển khai. *(CLO5 · Bloom 5)* [S01, Chương 4, Module 4.2][W116]
10. Thiết kế phần Agent của đồ án: ≥2 tool (≥1 qua MCP) mô tả theo mẫu năm phần, tool nào cần xác nhận, handoff (nguồn của $c$, cách chọn $\tau$), ≥5 ca kiểm thử quỹ đạo kèm chế độ khớp. *(CLO6 · Bloom 6)* [S01, Chương 4, Bài thực hành Chương 4][W121][W127]

**Đáp án gợi ý (dành cho giảng viên):**
- Câu 1: lập kế hoạch, phân rã mục tiêu, chủ động gọi công cụ [S01, Chương 4, Module 4.2]; [W102] nhấn mạnh vòng lặp gọi công cụ tới khi xong.
- Câu 2: bốn bước như sơ đồ mục 3.3 [W120]. Kiểm quyền, xác nhận ở bước 3, trước khi thực thi: mô hình không thực thi hàm và có thể gọi sai [W120][W121].
- Câu 3: $N_{\text{LLM}} = 3$; 8 tool: $1500 \times 3 + 750 = 5250$ token; 3 tool: $700 \times 3 + 750 = 2850$, giảm $\approx 45{,}7\%$.
- Câu 4: mô tả ghi rõ "GHI, không hoàn tác, chỉ gọi sau khi khách xác nhận"; `ly_do` dùng `enum`; cả hai trong `required`; `readOnlyHint=false`, `destructiveHint=true`, `idempotentHint=true` (huỷ lần hai không đổi gì; chấp nhận false nếu có lập luận), `openWorldHint=false`. Chấm theo lập luận.
- Câu 5: `DH9999` (nghiệp vụ) và thiếu đối số (đầu vào) là lỗi thực thi; tool không tồn tại: đặc tả là lỗi giao thức [W121], SDK 2.3.0 trả `isError`. Client vừa bắt `MCPError` vừa kiểm `is_error`.
- Câu 6: `MCPServer` thay `FastMCP`; `Client(...)` thay `stdio_client` và hàm tạo phiên kiểm thử (`ClientSession` vẫn dùng được ở cấp thấp); `MCPError` thay `McpError`; kiểm thử bằng `Client(server)` [W124].
- Câu 7: `strict` False, `unordered` False, `subset` True, `superset` True. Quy định thứ tự cần `strict` hoặc kiểm tra thứ tự riêng; quỹ đạo đúng thứ tự nhưng thừa một lời gọi.
- Câu 8: subagents 4 lượt, handoffs 3 lượt [W125]; subagents kiểm soát tập trung, handoffs hợp quy trình tuần tự có trạng thái [W126]; giữ một agent khi tool và prompt đủ [W125]. Chấm theo lập luận.
- Câu 9: chuyển ≤ 40% ↔ $N_h \le 4$ ↔ $\tau \le 0{,}70$; xét mọi khoảng, nhỏ nhất tại $\tau \in (0{,}62; 0{,}70]$: $N_h = 4$, $N_e = 1$, $\text{CP} = 9$, sai 16,7% khi tự trả lời (kiểm bằng `tot_nhat(5, 4)` của Ví dụ 5 → `(9, (0.62, 0.7), 4, 1)`). Chọn $\tau = 0{,}6$ ($\text{CP} = 13$) là sai do chỉ thử ngưỡng tròn; nên đặt $\tau \approx 0{,}66$ (giữa khoảng). Rủi ro: mẫu nhỏ, chọn ngưỡng trên chính dữ liệu, $c$ tách kém (hội thoại 4 sai vẫn lọt); cần ≥50 hội thoại mới, cải thiện nguồn $c$, triển khai thử có theo dõi khiếu nại.
- Câu 10: chấm theo tiêu chí T2 "Agent: lập kế hoạch, tool use, MCP, handoff" của rubric A3 (đề cương mục 7.3).
- (Câu 3, 7, 9 đã kiểm bằng Python; Câu 9 xét mọi $\tau$ qua các khoảng giữa hai giá trị $c$.)

## 8. Tài liệu tham khảo
- [S01] Giáo trình "Làm chủ AI từ cơ bản đến nâng cao", Chương 4: Module 4.2 (Từ Chatbot đến AI Agent & LAM; Planning, Tool Use / Function Calling; Orchestration; Handoff khi độ tin cậy thấp; Guardrails); Bài thực hành Chương 4 (đề bài đồ án: mục 2 Agent gọi ≥2 tool, mục 3 Guardrails & Handoff; rubric tiêu chí 2 "AI Agent & Tool Use").
- [W07] LangChain, "LangChain v1 migration guide". https://docs.langchain.com/oss/python/migrate/langchain-v1 (truy cập 2026-12-15; xem Tuần 11).
- [W10] Model Context Protocol, "Specification" (bản 2026-07-28). https://modelcontextprotocol.io/specification/2026-07-28 (truy cập 2026-12-15; mở lại bản `.md` ngày 2026-12-18, bản lưu đệm 2026-10-28).
- [W11] Agentic AI Foundation (AAIF), "MCP 2026-07-28: what's changing and how to migrate". https://aaif.io/blog/mcp-2026-07-28-whats-changing-and-how-to-migrate (truy cập 2026-12-15; mở lại 2026-12-18).
- [W50] S. Yao và cộng sự, "ReAct: Synergizing Reasoning and Acting in Language Models", arXiv:2210.03629, mục 3.2. https://arxiv.org/html/2210.03629 (xem Tuần 6).
- [W102] LangChain Docs (Python), "Agents". https://docs.langchain.com/oss/python/langchain/agents.md (xem Tuần 11).
- [W116] LangSmith Docs, "Evaluation concepts". https://docs.langchain.com/langsmith/evaluation-concepts (xem Tuần 12).
- [W120] Google AI for Developers, "Function calling with the Gemini API" (Generate Content API, Legacy). https://ai.google.dev/gemini-api/docs/generate-content/function-calling.md.txt (truy cập 2026-12-18; công cụ trả bản lưu đệm 2026-11-02).
- [W121] Model Context Protocol, Specification 2026-07-28, "Server Features — Tools". https://modelcontextprotocol.io/specification/2026-07-28/server/tools.md (truy cập 2026-12-18).
- [W122] Model Context Protocol, Specification 2026-07-28, "Transports — Overview". https://modelcontextprotocol.io/specification/2026-07-28/basic/transports.md (truy cập 2026-12-18).
- [W123] modelcontextprotocol/python-sdk, README. https://github.com/modelcontextprotocol/python-sdk/blob/main/README.md (truy cập 2026-12-18; công cụ trả bản lưu đệm 2026-12-10).
- [W124] modelcontextprotocol/python-sdk, "What's new in v2". https://github.com/modelcontextprotocol/python-sdk/blob/main/docs/whats-new.md (truy cập 2026-12-18; công cụ trả bản lưu đệm 2026-11-25).
- [W125] LangChain Docs (Python), "Multi-agent". https://docs.langchain.com/oss/python/langchain/multi-agent (truy cập 2026-12-18; công cụ trả bản lưu đệm 2026-10-27).
- [W126] LangChain Docs (Python), "Handoffs". https://docs.langchain.com/oss/python/langchain/multi-agent/handoffs (truy cập 2026-12-18).
- [W127] LangChain Docs (Python), "Agent Evals". https://docs.langchain.com/oss/python/langchain/test/evals (truy cập 2026-12-18; công cụ trả bản lưu đệm 2026-10-26).
- [W128] LangChain Docs (Python), "Model Context Protocol" (`langchain.mcp`). https://docs.langchain.com/oss/python/langchain/mcp (truy cập 2026-12-18).
- Xem Tuần 6 (ReAct, Pydantic, `google-genai`), 10 (`async`), 11 (`create_agent`), 12 (Evals, LLM judge), 14 (Guardrails, prompt injection qua tool).

## 9. Kế hoạch lên lớp
Chuẩn bị: sinh viên đọc Module 4.2 của S01 và **đọc trước mục 3.7**; cài `pip install "mcp[cli]"` (Python ≥ 3.11 [W123]). Giảng viên chạy lại Ví dụ 2–5 trên máy lab (kiểm lại mục 3.6 nếu `mcp` khác 2.3.0), chuẩn bị Quiz 5 và kênh nộp video mốc đồ án 2.

Buổi lý thuyết (100 phút). Dạy mục 3.1–3.6, 3.8, Ví dụ 1, 2, 4, 5; mục 3.7 hỏi đáp 15 phút; Ví dụ 3 dùng ở buổi thực hành.

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–10 | Tổ chức Quiz 5 | Làm Quiz 5 (10 phút) | CLO5, CLO6 |
| 10–18 | Mục 3.1–3.2: chatbot vs agent, vòng lặp, $N_{\text{LLM}} = K + 1$ | Tính câu hỏi 3 theo cặp | CLO6 |
| 18–30 | Mục 3.3: sơ đồ tuần tự bốn bước Function Calling, chế độ gọi | Chỉ ra bước 3 trong mã minh hoạ; trả lời câu hỏi 2 | CLO6 |
| 30–38 | Mục 3.4, Ví dụ 1 | Sửa một mô tả tool kém do GV phát | CLO6 |
| 38–56 | Mục 3.5–3.6: sơ đồ tuần tự MCP, hai loại lỗi, transport, bảng v1 → v2; chạy Ví dụ 2 | Phân loại lỗi (câu hỏi 5) | CLO6 |
| 56–66 | Ví dụ 4: agent + quỹ đạo | Làm câu hỏi 7 | CLO5, CLO6 |
| 66–81 | Hỏi đáp mục 3.7 (đã đọc trước) | Thảo luận câu hỏi 8 | CLO6 |
| 81–91 | Ví dụ 5: vì sao phải xét mọi khoảng của $\tau$ | Làm câu hỏi 9 theo nhóm | CLO5 |
| 91–97 | Mục 3.8: bộ chỉ số đánh giá agent | Liệt kê 3 ca kiểm thử quỹ đạo cho đề tài | CLO5 |
| 97–100 | Tóm tắt, mục 5; nhắc mốc đồ án 2 (video 3 phút, nộp ngoài giờ) và lab | Ghi yêu cầu | CLO6 |

Buổi thực hành (100 phút), theo đề cương tuần 13: "Lab dựng MCP server nhỏ và gọi từ agent"; tự học: "Tích hợp ≥2 tool vào đồ án". Đề chi tiết, mã khởi đầu và bộ kiểm thử thuộc hạng mục lab tuần 13.

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–15 | Phát thư mục mẫu (`server_cskh.py`, `thu_server.py`) | Chạy Ví dụ 2, đối chiếu kết quả; thử `mcp dev server_cskh.py` nếu có Inspector | CLO6 |
| 15–50 | Giới thiệu Ví dụ 3 (mẫu tool ghi); duyệt mô tả tool của từng nhóm | Thêm **1 tool** cho server mẫu (khác `tao_phieu_ho_tro`), có schema, `ToolError`, annotations; kiểm bằng `Client(server)` | CLO6 |
| 50–70 | Gợi ý bộ chuyển đổi Ví dụ 4 | Nối server vào `create_agent` (mô hình giả lập hoặc Gemini); in quỹ đạo | CLO6 |
| 70–90 | Nhắc bốn chế độ khớp | Viết, chạy ≥3 ca kiểm thử quỹ đạo | CLO5 |
| 90–100 | Nhận xét 2–3 nhóm | Chốt tool sẽ đưa vào đồ án | CLO5, CLO6 |
