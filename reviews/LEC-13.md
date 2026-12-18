# Phản biện LEC-13 — lần 2
VERDICT: PASS
Điểm: chính xác 5/5 · căn chỉnh 5/5 · sư phạm 5/5 · đánh giá 5/5 · hình thức 4/5

Phạm vi lượt 2: `diff /tmp/tuan-13.bak curriculum/01-lectures/tuan-13.md` (bài nay 653 dòng); đọc lại toàn bộ mục 3.3, 3.5–3.7, Ví dụ 2–5, mục 7 (câu hỏi + đáp án), mục 8, mục 9; đối chiếu S01 dòng 398–410. Chạy lại mã bằng Python 3.13, `mcp` 2.3.0, `langchain` 1.7.0 (không khoá API).

`python scripts/verify.py LEC-13`: PASS, 0 lỗi, 1 cảnh báo (vẫn 1 `[Cần bổ sung tài liệu: ... Large Action Model ...]` ở mục 3.1, chờ giảng viên quyết, xem câu hỏi 2 của lượt 1).

## Kiểm từng vấn đề blocking của lượt 1
1. **Ví dụ 5 và đáp án Câu 9 (τ liên tục): ĐÃ SỬA ĐÚNG.**
   - Tính độc lập (quét τ trên [0; 1] bước 0,0005, và theo từng khoảng giữa hai giá trị $c$): $C_e = 5$ → CP nhỏ nhất 7 với τ ∈ (0,82; 0,88]; $C_e = 2$ → CP nhỏ nhất 6 với τ ∈ (0,62; 0,70]; thêm ràng buộc $N_h \le 4$ với $C_e = 5$ → CP 9 với τ ∈ (0,62; 0,70], $N_e = 1$. Bảng 11 khoảng ở Bước 3 khớp **từng ô** ($N_h$, $N_e$, tỷ lệ sai 40,0/33,3/37,5/28,6/16,7/20,0/25,0/0/0/0/—, CP với $C_e = 5$ và $C_e = 2$).
   - Trích nguyên văn khối `nguong_handoff.py` ra thư mục tạm và chạy: 2 dòng in ra **khớp từng ký tự** khối `text` trong bài. Gọi `tot_nhat(5, 4)` → `(9, (0.62, 0.7), 4, 1)`, đúng như đáp án Câu 9 ghi. Ngữ nghĩa khoảng nửa mở $(a; b]$ đúng với luật "chuyển khi $c < \tau$" (tại τ = b, hội thoại có $c = b$ không bị chuyển).
   - Bước 1 nêu đúng nguyên tắc điểm gãy; Bước 4 kết luận đúng hai trường hợp và gợi ý đặt τ giữa khoảng (0,66); đáp án Câu 9 sửa đúng và giải thích vì sao τ = 0,6 sai. Dòng "(Câu 3, 7, 9 đã kiểm bằng Python…)" đã cập nhật.
2. **Sơ đồ Mermaid: ĐÃ SỬA ĐÚNG.** Hai `sequenceDiagram` (mục 3.3 dòng 68–83; mục 3.5 dòng 149–171).
   - Cú pháp (kiểm bằng mắt, không có trình dựng Mermaid trên máy và không được cài): dòng đầu `sequenceDiagram`; khai báo `actor`/`participant ... as ...` hợp lệ, bí danh chỉ có chữ, số, dấu gạch nối, gạch dưới; mọi thông điệp dạng `X->>Y: ...` hoặc `X-->>Y: ...` với X, Y đã khai báo; `Note over UD:` và `Note over H,S:` hợp lệ; khối `opt tool ghi dữ liệu` … `end` đóng đúng; quét bằng grep không có `;`, `#`, tab hay ký tự lạ ngoài chữ có dấu trong cả hai khối; không có từ khoá `end` lọt vào văn bản thông điệp. verify.py báo khối code/mermaid cân bằng.
   - Nội dung so nguồn: sơ đồ 1 đúng bốn bước của [W120] (khai báo → mô hình trả `function_call` kèm `id` → ứng dụng tự thực thi → `function_response` cùng `id` → văn bản), khớp mã minh hoạ mục 3.3. Sơ đồ 2 đúng luồng khám phá `tools/list` → chọn tool → `tools/call` → kết quả → đưa cho LLM của [W121], vai trò host chứa client và server của [W10], bước xác nhận cho tool ghi đặt trong `opt` (SHOULD của [W121]); kết quả `content`/`structuredContent`/`isError` đúng [W121]. Khớp mã: Ví dụ 2 gọi `list_tools` rồi `call_tool` (phần host – server); Ví dụ 4 gọi `list_tools` trước khi nhận câu hỏi, kết quả quay lại dưới dạng `ToolMessage`, không có bước xác nhận — đúng như câu dẫn trước sơ đồ.
   - Mục 9 hàng 18–30 và 38–56 nay trỏ đúng tới hai sơ đồ.

## Kiểm 10 góp ý non-blocking của lượt 1
1. `outputSchema`: ĐÃ SỬA. Chạy thử: `-> str` và `-> dict[str, int]` sinh schema, `-> dict` trơn trả `None` — đúng câu mới.
2. `ToolError`/`MCPError`: ĐÃ SỬA, thêm [W124]. Chạy thử: tool ném `MCPError` → client nhận ngoại lệ `MCPError` (lỗi giao thức), đúng.
3. `ClientSession` vẫn còn: ĐÃ SỬA ở bảng v1 → v2 và đáp án Câu 6.
4. Ví dụ 3: SỬA MỘT PHẦN. Đã ghi rõ tên trường annotations theo `ToolAnnotations` của SDK và [W121] không định nghĩa từng trường. Vẫn chưa chép script thử và chưa nêu `noi_dung` của lời gọi đúng. Tự viết script theo mô tả (`noi_dung` 10–500 ký tự hợp lệ, `muc_do="cao"`) → 6 dòng kết quả khớp bài; `required` = `['ma_don', 'noi_dung']`. Xem non-blocking 1 dưới.
5. Kế hoạch lên lớp: ĐÃ SỬA. Dòng đầu ghi Ví dụ 1, 2, 4, 5; Ví dụ 3 chuyển sang buổi thực hành (hàng 15–50); mục 3.7 có đủ 15 phút (66–81) như đề cương; Ví dụ 5 có 10 phút riêng; hàng MCP nới lên 18 phút; tổng 100 phút.
6. Tên tiêu chí: ĐÃ SỬA. Dòng 12 dùng "T2 'Agent: lập kế hoạch, tool use, MCP, handoff'"; mục 3.7 ghi "Yêu cầu 3 của đề bài đồ án S01"; mục 8 ghi "rubric tiêu chí 2 'AI Agent & Tool Use'" — khớp S01 dòng 407 (tiêu chí 2).
7. `ToolMessage` có điều kiện: ĐÃ SỬA ("khi tool chuyển giao cập nhật danh sách thông điệp").
8. Câu 5: ĐÃ SỬA ("ba kết quả `isError: True`").
9. Đường dẫn tương đối stdio: ĐÃ SỬA (ghi chú cuối "Đọc kết quả" Ví dụ 2).
10. `VALIDATED` mặc định khi kèm built-in tools/structured outputs: ĐÃ SỬA, đúng [W120].

Chạy lại toàn bộ mã sau khi sửa (trích nguyên văn 6 tệp từ bài): Ví dụ 2 `thu_server.py` 9 dòng khớp từng ký tự (cả nhánh stdio); Ví dụ 4 `danh_gia_quy_dao.py` 15 dòng khớp từng ký tự; Ví dụ 5 khớp như trên. Các câu rút gọn văn trong diff (mục 3.1–3.7) không làm đổi nghĩa hay mất trích dẫn; đã đối chiếu từng cặp dòng trong diff.

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
1. [Ví dụ 3] Vẫn nên chép script thử ngắn (khoảng 10 dòng) và nêu `noi_dung` của lời gọi đúng để tái lập được — nhất là khi Ví dụ 3 nay là mẫu chính của buổi thực hành (mục 9, hàng 15–50). Dòng 14 ghi "Ví dụ 2–5 đã chạy" nhưng chỉ Ví dụ 3 không có mã thử để sinh viên chạy lại.
2. [Sơ đồ mục 3.3] Participant `F as Hàm tra_cuu_don_hang` trong khi mã minh hoạ thực thi `tra_cuu_cuc_bo(**fc.args)` (tên khai báo là `tra_cuu_don_hang`). Có thể ghi "Hàm cục bộ (tra_cuu_cuc_bo)" để sinh viên thấy tên khai báo cho mô hình và hàm thật của ứng dụng là hai thứ khác nhau.
3. [Ví dụ 5, mã] Vòng `for c_e, gioi_han in [(5, 10), (2, 10)]` không dùng tới ràng buộc; có thể thêm `(5, 4)` để in luôn đáp án Câu 9 — hoặc giữ nguyên nếu muốn không lộ đáp án trong bài (khi đó giữ như hiện tại là hợp lý).

## Câu hỏi cho giảng viên (cần con người quyết)
Ba câu hỏi của lượt 1 (MCP bắt buộc hay đề xuất trong A3; xử lý thuật ngữ LAM; chốt phiên bản `mcp` cho máy lab) vẫn còn nguyên, chưa có quyết định.

---

# Phản biện LEC-13 — lần 1
Điểm: chính xác 3/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 3/5 · hình thức 3/5

Phạm vi kiểm tra: `curriculum/01-lectures/tuan-13.md` (579 dòng, 52.857 ký tự); `curriculum/00-syllabus/clo.json` (CLO5, CLO6, tuần 13, A1 quiz tuần 13, A3 component "Agent, tool use, MCP, handoff"); `curriculum/00-syllabus/de-cuong-chi-tiet.md` (dòng tuần 13 mục 5, mục 5.1 giảm tải, mục 7.3 rubric A3 T2, mục 10 dòng 179); bài tuần 11 (mục 3.8, Ví dụ 4b, Ví dụ 6) và tuần 12 (mục 3.4–3.6) để kiểm tham chiếu chéo; tuần 6 (mục 3.3, 3.5), tuần 10 (mục 3.6); `sources/registry.json` (S01, W07, W10, W11, W50, W102, W116, W120–W128); `sources/md/S01-giao-trinh-lap-trinh-ai.md` (dòng 322–328, 397–408); `templates/lecture.md`.

`python scripts/verify.py LEC-13`: PASS, 0 lỗi, 1 cảnh báo (còn 1 `[Cần bổ sung tài liệu: ... Large Action Model ...]` ở mục 3.1 — hợp lệ, xem câu hỏi cho giảng viên).

## Chạy lại mã (Python 3.13.18; `mcp` 2.3.0, `langchain` 1.7.0, `langchain-core` 1.9.5, `langgraph` 1.3.4, `pydantic` 2.13.5; không khoá API, không PyTorch)
Trích nguyên văn 5 tệp `server_cskh.py`, `thu_server.py`, `server_cskh_mo_rong.py`, `agent_mcp.py`, `danh_gia_quy_dao.py` ra thư mục tạm, chạy từ chính thư mục đó:
- Ví dụ 2 (`thu_server.py`, cả nhánh trong bộ nhớ lẫn stdio): **khớp từng ký tự** 9 dòng kết quả trong bài.
- Ví dụ 3: bài không chép mã thử, chỉ mô tả; tự viết script thử theo mô tả → 6 dòng kết quả **khớp** (annotations, schema `muc_do` có `enum`/`default`, lời gọi đúng tạo `PH0001`, lời gọi sai `2 validation errors`, "Số phiếu: 1"). `required` = `['ma_don', 'noi_dung']`.
- Ví dụ 4 (`danh_gia_quy_dao.py`): **khớp từng ký tự** 15 dòng (quỹ đạo, `tool lỗi: 1`, `lượt gọi LLM: 4`, strict/unordered False, subset/superset True, 0.667).

## Kiểm hai khẳng định về SDK MCP 2.3.0 so với đặc tả (mục 3.6 (3), (4); Ví dụ 2; Câu 5)
- **ToolError**: script thử 3 tool ném `ValueError`, `ToolError`, `RuntimeError` → mô hình nhận lần lượt `Error executing tool a` (nội dung ngoại lệ bị giấu, traceback chỉ ở log server), `Error executing tool b: thong diep cho mo hinh`, `Error executing tool c`; cả ba `isError: True`. Mã nguồn SDK `mcp/server/mcpserver/tools/base.py` dòng 205–213: `ToolError` → giữ thông điệp; `Exception` khác → `UnexpectedToolError(f"Error executing tool {self.name}")` ("the exception's own text stays on the server"); `MCPError` → ném lại thành lỗi JSON-RPC. W124 (lưu đệm 2026-11-25) xác nhận: "only a `ToolError`'s message reaches the model … any other exception now reads `Error executing tool <name>`". **Khẳng định đúng.**
- **Tool không tồn tại**: `call_tool("khong_co", ...)` → `isError: True`, `Unknown tool: khong_co`, không có ngoại lệ phía client. Mã nguồn `tools/tool_manager.py` dòng 84–85 ném `ToolError(f"Unknown tool: {name}")`, được `server.py` dòng 445–458 đổi thành `CallToolResult(is_error=True)`. Đặc tả W121 (mở trang gốc 2026-12-18, không có ghi chú lưu đệm) mục Error Handling xếp "Unknown tool" vào **Protocol Errors**, ví dụ JSON-RPC `-32602`. **Khẳng định "SDK khác đặc tả" đúng.** W124 chỉ nói về `-32602` cho lớp `Server` cấp thấp, không mô tả trường hợp này với `MCPServer`; bài đã ghi đúng là "quan sát trên máy biên soạn".

## Đối chiếu trích dẫn (WebFetch 2026-12-18; ghi rõ khi công cụ trả bản lưu đệm)
1. [S01] dòng 324 (chatbot vs agent: Planning, phân rã, Tool Use), 326 (Orchestration), 327 (Handoff khi confidence thấp), 401 (đồ án: ≥2 tool, tra cứu đơn hàng, tạo phiếu; mục 3 "thiết lập cơ chế chuyển giao sang nhân viên hỗ trợ khi độ tin cậy thấp"). Trích nguyên văn khớp; S01 quả thật không định nghĩa LAM. Sai nhãn nhỏ ở dòng 175 (non-blocking 6).
2. [W10] (lưu đệm 2026-10-26): định nghĩa "open protocol that enables seamless integration…", cảm hứng LSP, host/client/server, JSON-RPC 2.0, "Stateless, self-contained requests", "Per-request capability negotiation", Resources/Prompts/Tools, client có Elicitation, "Tools represent arbitrary code execution…", "Hosts must obtain explicit user consent before invoking any tool". Khớp.
3. [W11] (lưu đệm 2026-12-17; bài đăng 21/7/2026): "covers the 2026-07-28 release candidate", bỏ `initialize`, `server/discover`, giữ ≥12 tháng, đề xuất deprecate Roots, Sampling, Logging, DCR, HTTP+SSE, "on or after July 28, 2027". Khớp.
4. [W120] (lưu đệm 2026-11-02): 3 nhóm ứng dụng; 4 bước; `id` trong `functionResponse`; `from_function_response(..., id=...)`; AUTO/ANY/NONE/VALIDATED ("reduces malformed function calls (compared to AUTO mode)"); AFC chỉ SDK Python, "doesn't parse argument descriptions"; compositional thời tiết → điều hoà; MCP thử nghiệm, chỉ tools, Python và JS; "maximum of 10-20"; nhiệt độ thấp; xác nhận trước lời gọi hệ quả lớn; "Function descriptions and parameters count towards your input token limit". Khớp.
5. [W121] (trang gốc): model-controlled, human in the loop SHOULD, capability `tools`/`listChanged`, ví dụ `tools/call` `get_weather` khớp từng trường, quy tắc tên 1–128 ký tự/ASCII/`_-.`/tiền tố server, `inputSchema` mặc định 2020-12, "clients MUST consider tool annotations to be untrusted…", 5 loại content, structuredContent kèm TextContent, hai loại lỗi và MAY/SHOULD, handle cho stateful tools, danh sách bảo mật server MUST/client SHOULD. Khớp.
6. [W122] (trang gốc): stdio xuống dòng qua tiến trình con; Streamable HTTP POST một endpoint, JSON hoặc SSE; "Protocol semantics are identical on every transport"; `_meta` mang phiên bản và capability; bản trước dùng `initialize`, phát hiện và lùi. Khớp.
7. [W123] (lưu đệm 2026-12-10): `pip install "mcp[cli]"`, Python 3.11+, `from mcp.server import MCPServer`, `@mcp.tool()`, `mcp dev server.py`, `mcp run server.py --transport streamable-http`. Khớp.
8. [W124] (lưu đệm 2026-11-25): `mcp.server.fastmcp` bị gỡ ("gone rather than deprecated"), `Client` nhận URL/`StdioServerParameters`/server trong bộ nhớ thay `create_connected_server_and_client_session()`, `McpError` → `MCPError`, phục vụ cả hai bản giao thức. Khớp. Ghi chú: trang nói `ClientSession` **vẫn còn** cho dùng cấp thấp — bảng v1→v2 ghi "Một lớp `Client`" thay `ClientSession` + `stdio_client`, đọc dễ hiểu là đã bị gỡ (non-blocking 3).
9. [W125] (lưu đệm 2026-10-27): 3 lý do, "a single agent … can often achieve similar results", 5 mẫu, one-shot 4/3/3/3, "save 40-50% of calls on repeat requests", context engineering. Khớp.
10. [W126] (trang gốc): `current_step` qua `Command`, middleware đổi prompt/tool, "enforce sequential constraints", "collecting a warranty ID before processing a refund", ToolMessage khớp `tool_call_id`. Khớp (sắc thái ở non-blocking 7).
11. [W127] (lưu đệm 2026-10-26): định nghĩa eval theo trajectory; "fast, deterministic, cost-free"; 4 chế độ; `agentevals`, `create_trajectory_match_evaluator`, `create_trajectory_llm_as_judge`; so cả đối số mặc định, tuỳ chỉnh bằng `tool_args_match_mode`; LLM judge không bắt buộc tham chiếu. Khớp.
12. [W128] (trang gốc): `langchain[mcp]>=1.4.0`, beta, `MCPAdapter`, `list_tools()`, đưa vào `create_agent`, extra kéo theo FastMCP (khớp lỗi thiếu `fastmcp` bài ghi), `langchain-mcp-adapters` cho bản cũ. Khớp.

Tính lại độc lập: Câu 3 ($N_{\text{LLM}} = 3$; 5250; 2850; giảm 45,7%) đúng. Câu 7 (F/F/T/T) đúng. Bảng Ví dụ 5 đúng với **6 giá trị τ đã liệt kê**, nhưng kết luận và đáp án Câu 9 sai khi xét mọi τ (blocking 1).

## Vấn đề bắt buộc sửa (blocking)
1. [Mục 7, đáp án Câu 9; Ví dụ 5 Bước 3] Đáp án Câu 9 sai và kết luận Ví dụ 5 với $C_e = 2$ sai vì chỉ xét lưới τ rời rạc. — Bằng chứng (tính lại bằng Python trên bảng Ví dụ 5): với τ bất kỳ trong $(0{,}62;\,0{,}70]$ (ví dụ 0,65 hoặc 0,7): chuyển hội thoại 7–10 → $N_h = 4$ (đúng 40%, thoả "không quá 40%"); agent tự trả lời 1–6, chỉ sai hội thoại 4 → $N_e = 1$; $\text{CP} = 4 + 1\times5 = 9 < 13$. Đáp án ghi "chuyển ≤ 40% → τ ≤ 0,6; nhỏ nhất tại τ = 0,6 (CP = 13)" là sai (τ = 0,7 vẫn chuyển đúng 40%). Tương tự, với $C_e = 2$: τ ∈ (0,62; 0,70] cho CP = 6, nhỏ hơn 7, nên câu "τ = 0,6 và 0,85 hoà (7)" chỉ đúng trong lưới đã cho, trong khi Bước 3 kết luận về "ngưỡng tối ưu". Đây là ví dụ/câu hỏi Bloom 5 chính của CLO5, sinh viên sẽ học sai cách chọn ngưỡng. — Đề xuất: (a) thêm τ = 0,7 vào bảng (N_h 4; tự trả lời 6; N_e 1; tỷ lệ sai 16,7%; CP 9 / 6) và sửa Bước 3 (với $C_e = 2$ tối ưu là τ ∈ (0,62; 0,70], CP 6); (b) nêu nguyên tắc: CP chỉ đổi khi τ vượt qua một giá trị $c$, nên phải xét mọi điểm gãy (mỗi khoảng giữa hai $c$ liên tiếp); (c) sửa đáp án Câu 9 thành τ ∈ (0,62; 0,70], CP = 9, N_e = 1, tỷ lệ sai khi tự trả lời 16,7%, giữ phần đánh giá rủi ro; (d) sửa dòng "(Câu 3, 7, 9 đã kiểm bằng Python.)".
2. [Toàn bài; mục 9 hàng 20–35] Bài không có sơ đồ Mermaid nào, trong khi template `templates/lecture.md` và CLAUDE.md §4 yêu cầu "sơ đồ Mermaid" trong phần nội dung (mọi bài tuần 1–12 đều có 1–3 sơ đồ). Kế hoạch lên lớp hàng 20–35 ghi "Mục 3.3: bốn bước Function Calling, **sơ đồ tuần tự**" nhưng mục 3.3 không có sơ đồ nào — giảng viên không có học liệu để dạy hoạt động này. — Đề xuất: thêm ít nhất (a) sơ đồ tuần tự 4 bước Function Calling (Người dùng → Ứng dụng → Gemini → Ứng dụng thực thi → Gemini, kèm `id`) ở mục 3.3 [W120]; (b) sơ đồ host–client–server với `tools/list`, `tools/call` ở mục 3.5 [W10][W121] (W121 có sẵn sơ đồ luồng thông điệp để đối chiếu).

## Góp ý nên sửa (non-blocking)
1. [Mục 3.6, quan sát (1)] "sinh `outputSchema` khi kiểu trả về là một `BaseModel` (kiểu `dict` trơn không sinh)" đúng nhưng dễ hiểu là chỉ `BaseModel` mới sinh. Chạy thử `mcp` 2.3.0: `-> str` sinh `{"properties": {"result": ...}}` và trả `structuredContent {'result': 'a'}`; `-> dict[str, int]` cũng sinh schema; chỉ `dict` trơn là không. Nên viết "kiểu trả về có kiểu cụ thể (BaseModel, str, dict[str, int]…) đều sinh; `dict` trơn không sinh".
2. [Mục 3.6, quan sát (3)] Nên thêm [W124] làm căn cứ cho hành vi `ToolError` (trang ghi đúng điều này), và nói rõ thêm: lỗi Pydantic khi kiểm đối số cũng đến được mô hình (như Ví dụ 2, 3 cho thấy), còn `MCPError` ném trong tool trở thành lỗi giao thức (W124). Điều này cũng là cách gợi ý để server tự trả lỗi giao thức đúng đặc tả khi cần.
3. [Mục 3.6, bảng v1 → v2] W124 nói `ClientSession` vẫn còn ở cấp thấp; nên ghi "`Client` là lối dùng chính; `ClientSession` vẫn còn cho dùng cấp thấp" để sinh viên không tưởng nó đã bị gỡ như `FastMCP`. Đáp án Câu 6 cũng nên chỉnh tương ứng.
4. [Ví dụ 3] Bài ghi "đã chạy" nhưng không chép mã thử (chỉ mô tả). Nên chép script thử ngắn (khoảng 10 dòng) để tái lập được, nhất là khi đây là "dạng việc của lab"; cũng nên ghi rõ `noi_dung` dùng cho lời gọi đúng. Nhãn annotations ở Bước 2 (`destructive_hint`, `idempotent_hint`, `open_world_hint`) không được định nghĩa trên trang W121; nên dẫn trang schema của đặc tả hoặc ghi là diễn giải của bài.
5. [Mục 9, buổi lý thuyết] Dòng đầu ghi "Dạy mục 3.1–3.6, 3.8, Ví dụ 1–5" nhưng Ví dụ 3 không có trong hàng nào của bảng. Hàng 45–62 (17 phút) phải gánh kiến trúc MCP, hai loại lỗi, transport, bản 2026-07-28, bảng v1→v2 và chạy Ví dụ 2 — rất chật; hàng 72–87 gộp hỏi đáp mục 3.7 (đề cương quy định 15 phút) với Ví dụ 5 trong 15 phút, tức Ví dụ 5 gần như không có thời gian. Nên ghi rõ Ví dụ 3 chuyển sang buổi thực hành và cân lại hai hàng này.
6. [Dòng 175; dòng 12] "Tiêu chí 3 của đồ án yêu cầu 'cơ chế chuyển giao…'" — trong S01, câu này ở **mục 3 của đề bài** (dòng 401); **tiêu chí 3 của rubric** S01 (dòng 408) là "Guardrails & Bộ test Evals", không nhắc handoff. Dòng 12 gọi "tiêu chí 'AI Agent & Tool Use' trong đồ án A3" — rubric A3 của đề cương gọi là T2 "Agent: lập kế hoạch, tool use, MCP, handoff". Nên dùng tên T2 của đề cương và sửa "tiêu chí 3" thành "yêu cầu 3 của đề bài đồ án S01".
7. [Mục 3.7, dòng 167] W126 nói `ToolMessage` khớp `tool_call_id` là bắt buộc "whenever your handoff tool updates messages"; bài viết như điều kiện chung cho mọi tool chuyển giao. Nên thêm vế điều kiện.
8. [Câu 5] "phân loại bốn kết quả `isError`" — Ví dụ 2 in 4 dòng `isError` nhưng chỉ 3 dòng là `True`; đáp án chỉ phân loại 3. Nên viết "ba kết quả `isError: True`".
9. [Ví dụ 2] `StdioServerParameters(args=["server_cskh.py"])` dùng đường dẫn tương đối nên phải chạy từ đúng thư mục chứa tệp; nên ghi chú một dòng (hoặc dùng `Path(__file__).with_name(...)`) để tránh lỗi ở phòng lab.
10. [Mục 3.3, chế độ `VALIDATED`] Có thể thêm ý W120: đây là chế độ mặc định khi kết hợp built-in tools hoặc structured outputs.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Đề cương không thống nhất về MCP trong A3: mục 7.3 ghi "đề xuất: ≥1 tool đi qua MCP server", mục 10 (dòng 179) ghi "yêu cầu ≥1 tool qua MCP". Bài giảng theo "đề xuất". Thầy chọn bắt buộc hay khuyến khích? (ảnh hưởng rubric T2 và Câu 10).
2. Thuật ngữ LAM: giữ `[Cần bổ sung tài liệu: ... Large Action Model ...]` (verify cảnh báo), hay giao `source-curator` tìm nguồn để định nghĩa ngắn, hay bỏ thuật ngữ khỏi mục tiêu?
3. Máy lab đã cài `mcp` 2.3.0 chưa (SDK v2 cần Python ≥ 3.11)? Nếu lab dùng bản khác, hành vi lỗi ở mục 3.6 và đầu ra Ví dụ 2 có thể khác; bài đã dặn kiểm lại, nhưng cần chốt phiên bản cho lab tuần 13.
