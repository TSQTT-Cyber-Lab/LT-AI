# Bài thực hành tuần 13 — AI Agent: Function Calling, MCP, vòng lặp agent, đánh giá quỹ đạo và handoff

Mã bài: LAB-13 · Học phần AI401 · Buổi thực hành tuần 13 (bài giảng: `curriculum/01-lectures/tuan-13.md`)
Cải biên từ: [S01, Chương 4, Bài thực hành Chương 4], ý 2 "Nâng cấp AI Agent & Tool Use" (tra cứu đơn hàng từ cơ sở dữ liệu giả lập, tạo phiếu hỗ trợ, gọi ≥2 công cụ) và ý 3 "chuyển giao sang nhân viên hỗ trợ khi độ tin cậy thấp". Bài này chỉ làm phần Agent của đồ án đó. Mã khởi đầu cải biên từ Ví dụ 2–5 của bài giảng tuần 13 (server mẫu, bộ chuyển đổi MCP → LangChain, so khớp quỹ đạo, chọn ngưỡng handoff). Registry không có nguồn nhóm `exercise`/`exam`. Khung buổi thực hành theo đề cương tuần 13: "Lab dựng MCP server nhỏ và gọi từ agent", server mẫu chạy sẵn, sinh viên thêm 1 tool.

## 1. Mục tiêu
- Thêm một tool **chỉ đọc** vào MCP server mẫu bằng SDK Python `mcp` 2.x: tham số có mô tả và `enum`, kiểu trả về sinh `outputSchema`, annotations, lỗi nghiệp vụ báo bằng `ToolError`; sinh khai báo hàm kiểu Gemini từ một lớp Pydantic [W120][W121][W123][W124] — *(CLO6 · Bloom 3)*
- Bọc tool MCP thành tool LangChain và tự viết vòng lặp agent: gọi mô hình, ứng dụng thực thi `tool_calls`, trả `ToolMessage` đúng `tool_call_id`, giới hạn số lượt, hỏi xác nhận trước tool ghi [W102][W120][W121] — *(CLO6 · Bloom 3)*
- Đánh giá agent bằng so khớp quỹ đạo (strict, unordered, subset, superset) và chọn ngưỡng chuyển giao sang nhân viên theo chi phí [W127][S01, Chương 4, Module 4.2] — *(CLO5 · Bloom 3)*
- Phân tích lỗi quỹ đạo, đánh giá và đề xuất ngưỡng handoff có căn cứ (báo cáo câu 2–4) — *(CLO5 · Bloom 4 và Bloom 5)*; thiết kế phần Agent cho đồ án (câu 5) — *(CLO6 · Bloom 6)*

Về mức Bloom: trong `clo.json`, CLO5 ở mức 5 và CLO6 ở mức 6. Phần lập trình của lab ở mức 3; mức 5 nằm ở câu 4 (đánh giá và đề xuất ngưỡng), mức 6 ở câu 5 (thiết kế), giống cách các bài giảng tuần 11–13 gắn nhãn.

## 2. Yêu cầu chuẩn bị
- Kiến thức: Tuần 13 (mục 3.2–3.8; Ví dụ 1–5). `@tool`, `create_agent`, mô hình giả lập `FakeMessagesListChatModel` (Tuần 11, mục 3.8 và Ví dụ 6). Pydantic `Field`, `Literal` (Tuần 6, mục 3.5). `async`/`await` (Tuần 10).
- Môi trường **phần chấm tự động** (nhiệm vụ 1–3, và 4 tuỳ chọn): chạy ngoại tuyến, **không** cần mạng, khoá API hay GPU. Cài theo `requirements.txt` của bài. SDK `mcp` 2.x cần Python ≥ 3.11 [W123]. Bản biên soạn đã chạy với Python 3.13.18, `mcp` 2.3.0, `langchain` 1.7.0, `langchain-core` 1.9.5, `langgraph` 1.3.4, `pydantic` 2.13.5, pytest 9.1.1. [Cần bổ sung tài liệu: phiên bản Python của phòng máy (≥3.11?) và cách cài gói cho lớp.]
- **Ghim phiên bản `mcp>=2.3,<3`.** API của SDK v1 và v2 khác nhau: v2 gỡ hẳn `from mcp.server.fastmcp import FastMCP` (dùng `from mcp.server import MCPServer`), đổi `McpError` thành `MCPError`, lối dùng chính phía client là lớp `Client` nhận URL, `StdioServerParameters` hoặc **đối tượng server** (trong bộ nhớ, để kiểm thử) [W124]. Mã MCP trên blog cũ thường là v1 và không chạy với bài này.
- Môi trường **phần tuỳ chọn Gemini** (`gemini_agent.py`): gói `google-genai`, mạng và khoá API trong biến môi trường. Không bắt buộc, không chấm.

### Tệp cho sẵn
| Tệp | Vai trò |
|---|---|
| `starter/server_cskh.py` | MCP server mẫu `cskh-lab13`: `tra_cuu_don_hang` (Ví dụ 2), `tao_phieu_ho_tro` (Ví dụ 3), đọc dữ liệu từ `du_lieu/cskh.json`; hàm `dat_lai()` xoá bảng phiếu. **Bạn thêm 1 tool ở cuối tệp.** |
| `starter/lab13.py` | Khung các hàm nhiệm vụ 1a, 2, 3, 4 (có `TODO`). |
| `starter/mo_hinh_gia.py` | `MoHinhKichBan`: mô hình chat giả lập tất định, trả lần lượt các `AIMessage` soạn sẵn (kể cả `tool_calls`); `bind_tools` ghi lại tên tool được gắn ở mỗi lượt. `tu_json(...)` đổi kịch bản JSON thành `AIMessage` (id `c1`, `c2`, ...). Không sửa. |
| `starter/thu_server.py` | Chạy thử server theo hai cách: trong bộ nhớ và stdio (cải biên Ví dụ 2). |
| `starter/chay_kich_ban.py` | Chạy 6 ca kiểm thử quỹ đạo bằng mã **của bạn** và in số liệu cho báo cáo câu 1, 3, 4. |
| `starter/gemini_agent.py` | Tuỳ chọn: Function Calling với Gemini thật, thực thi qua MCP. **Mã minh hoạ, chưa chạy.** |
| `du_lieu/cskh.json` | 5 đơn hàng giả lập (DH1001, DH1002 giống bài giảng) và chính sách đổi trả giả lập (hôm nay = 2026-12-18; hạn 7 ngày kể từ ngày giao; phí theo lý do). Với đơn "đã giao", `du_kien` là ngày đã giao. |
| `du_lieu/kich_ban_quy_dao.json` | 6 ca: câu hỏi, các lượt trả lời soạn sẵn của mô hình, quỹ đạo tham chiếu, chế độ khớp. |
| `du_lieu/evals_handoff.json` | 12 hội thoại giả lập: điểm tin cậy $c$ và nhãn đúng/sai (khác dữ liệu Ví dụ 5). |

Mọi dữ liệu là giả lập, do người biên soạn lab đặt ra; mô hình giả lập **không đọc câu hỏi**, nên các test kiểm chứng **cơ chế** của server và vòng lặp agent, không đo chất lượng của một LLM thật (bài giảng, Ví dụ 4).

## 3. Đề bài
Bạn hoàn thiện tool mới trong `starter/server_cskh.py` và 11 mục có `TODO` trong `starter/lab13.py` (nhiệm vụ 1–3: lớp `ThamSoDoiTra` và 10 hàm), rồi viết báo cáo. Giữ nguyên tên, chữ ký, hằng số và hai tool cho sẵn. Được cải biên mã bài giảng nhưng phải ghi chú phần cải biên.

| Phần | Nội dung | Test | Tính điểm |
|---|---|---|---|
| Bắt buộc | Nhiệm vụ 1–3 (`tests/test_lab13.py`) | 33 (13 + 12 + 8) | Tiêu chí A (6,0) và B (2,0) |
| Tuỳ chọn | Nhiệm vụ 4 — handoff hai vai (`tests/test_optional_lab13.py`) | 4 | Không |
| Bắt buộc, không chấm tự động | `bao-cao.md` câu 1–5 | — | Tiêu chí C (2,0) |
| Tuỳ chọn, không chấm | `gemini_agent.py`, câu 6 | — | Không |

Quy ước: tham số sai ném `ValueError`; hàm không sửa đầu vào.

### Nhiệm vụ 1 (cơ bản) — tool có schema *(CLO6 · Bloom 3)* — bắt buộc, 13 test
**1b. Thêm tool `kiem_tra_doi_tra` vào server** (10 test; nên làm trước 1a). Theo mẫu của `tra_cuu_don_hang`:
- Tham số: `ma_don` (chuỗi, có `Field(description=...)` nêu định dạng "DH + 4 chữ số") và `ly_do` kiểu `Literal["loi_san_pham", "giao_sai", "doi_y"]` có mô tả — `Literal` sinh `enum` trong `inputSchema` [W120]; cả hai bắt buộc. Pydantic kiểm đối số **trước** khi chạy thân hàm, nên `ly_do` ngoài tập trả `isError` kèm lỗi validation (bài giảng, Ví dụ 3).
- Kiểu trả về là lớp `KetQuaDoiTra(BaseModel)` gồm `ma_don: str`, `duoc_doi_tra: bool`, `phi: int` (đồng), `han_cuoi: str` (YYYY-MM-DD). Khai báo kiểu trả về cụ thể thì SDK sinh `outputSchema` và kết quả có `structuredContent` (quan sát trên `mcp` 2.3.0, bài giảng mục 3.6); tool trả nội dung cấu trúc nên kèm bản JSON dạng văn bản [W121] (SDK tự làm).
- Mô tả (docstring) theo mẫu 5 phần của bài giảng mục 3.4, dài ≥ 40 ký tự và **có cụm "Chỉ đọc"**; annotations `read_only_hint=True`, không đặt `destructive_hint=True`. Tên tool hợp quy tắc MCP: 1–128 ký tự, chỉ chữ ASCII, chữ số, `_`, `-`, `.` [W121].
- Nghiệp vụ (chính sách giả lập trong `du_lieu/cskh.json`): chuẩn hoá mã bằng `strip().upper()` — server tự chuẩn hoá, không tin mô hình; mã không có → `ToolError` có "Không tìm thấy" và mã đơn; đơn không ở trạng thái "đã giao" → `ToolError` nêu mã đơn và trạng thái hiện tại; `han_cuoi` = ngày giao + `so_ngay`; `duoc_doi_tra` = hôm nay ≤ `han_cuoi` (ngày cuối vẫn được đổi); `phi` = `phi[ly_do]`.
- Vì sao `ToolError`: với SDK 2.x, chỉ thông điệp của `ToolError` đến được mô hình; ngoại lệ khác như `ValueError` bị coi là sự cố và mô hình chỉ nhận câu chung "Error executing tool ..." [W124]. Lỗi nghiệp vụ là **lỗi thực thi** (`isError: true`) để mô hình tự sửa [W121].

Kiểm tay (`python thu_server.py`): `DH1002`, `doi_y` → `{'ma_don': 'DH1002', 'duoc_doi_tra': True, 'phi': 30000, 'han_cuoi': '2026-12-22'}`; `DH1005` hạn cuối đúng hôm nay `2026-12-18` (được đổi); `DH1003` quá hạn; `DH1001` đang giao → `isError: True`.

**1a. Khai báo hàm từ Pydantic** (3 test), trong `lab13.py`:
- `ThamSoDoiTra(BaseModel)`: hai trường `ma_don`, `ly_do` như trên, đều có `description`, đều bắt buộc.
- `khai_bao_ham(ten, mo_ta, lop_tham_so)` trả khai báo hàm dạng tập con OpenAPI mà Gemini dùng: `{"name", "description", "parameters": {"type": "object", "properties", "required"}}` [W120]. Mỗi thuộc tính **chỉ giữ** `type`, `description` và `enum` (nếu có) — bỏ `title`, `default`, ...; `required` lấy nguyên từ `model_json_schema()`; `description` của tool được `strip()`. `ValueError` khi: tên không khớp `TEN_HOP_LE`; mô tả rỗng; một tham số thiếu mô tả (khuyến nghị nêu định dạng từng tham số [W120]); kiểu không thuộc `KIEU_DON` (bài này chỉ xét tham số kiểu đơn, ví dụ `Optional[str]` sinh `anyOf` nên bị từ chối).

### Nhiệm vụ 2 (vận dụng) — bộ chuyển đổi MCP → LangChain và vòng lặp agent *(CLO6 · Bloom 3)* — bắt buộc, 12 test
- `mcp_sang_langchain(client, t, ten=None)`: bọc tool MCP `t` (một phần tử của `(await client.list_tools()).tools`) thành `StructuredTool` bất đồng bộ, giữ `description` và `inputSchema` (cải biên Ví dụ 4). `ten` đổi tên phía LangChain (thêm tiền tố server, vì client gộp tool nhiều server nên thêm tiền tố [W121]) nhưng **khi gọi MCP vẫn dùng tên gốc**. Kết quả: nối các khối `text`; nếu `is_error` thì thêm tiền tố `"LỖI: "`. Lỗi giao thức (`MCPError` ném ở client) cũng trả chuỗi `"LỖI: <thông điệp>"`, không làm vỡ vòng lặp — mã client nên chịu được cả hai dạng lỗi (bài giảng mục 3.6) [W121].
- `nap_tool_mcp(client, tien_to="")`: `tools/list` rồi chuyển mọi tool, tên = `tien_to` + tên gốc.
- `chay_agent(mo_hinh, tools, cau_hoi, *, system_prompt=None, max_luot_llm=6, can_xac_nhan=frozenset(), xac_nhan=None)` — vòng lặp agent tự viết (không dùng `create_agent`), theo bốn bước Function Calling: mô hình chỉ trả tên, đối số, `id`; **ứng dụng** thực thi rồi gửi kết quả kèm đúng `id` [W120]; lặp tới khi mô hình không còn `tool_calls` [W102]:
  1. Gắn tool bằng `mo_hinh.bind_tools(tools)` **một lần**; thông điệp đầu: `SystemMessage` (nếu có `system_prompt`) rồi `HumanMessage(cau_hoi)`.
  2. Mỗi lượt gọi `await mh.ainvoke(messages)`, thêm `AIMessage`. Không có `tool_calls` → dừng, `dung = "xong"`, `tra_loi` = nội dung.
  3. Với **từng** lời gọi (giữ thứ tự, kể cả nhiều lời gọi song song trong một lượt [W120]) thêm một `ToolMessage(content, tool_call_id=<id của lời gọi>, name, status)`:
     tool không có → `"LỖI: không có tool <tên>"`; tool trong `can_xac_nhan` → chỉ chạy khi `xac_nhan(ten, args)` trả `True`, nếu không thì `"TỪ CHỐI: ..."` (không có hàm `xac_nhan` cũng từ chối — mặc định an toàn); tool ném ngoại lệ → `"LỖI: <loại>: <thông điệp>"`; còn lại là `str(await tool.ainvoke(args))`. `status = "error"` khi nội dung bắt đầu bằng `"LỖI"` hoặc `"TỪ CHỐI"`, ngược lại `"success"`. Đặc tả MCP khuyến nghị con người có thể từ chối lời gọi tool và host hỏi xác nhận thao tác nhạy cảm [W121].
  4. Gọi mô hình tối đa `max_luot_llm` lần; hết lượt mà vẫn còn `tool_calls` → `dung = "het_luot"`, `tra_loi = None`. `max_luot_llm < 1` hoặc trùng tên tool → `ValueError`.
  Trả `{"messages", "tra_loi", "quy_dao", "so_luot_llm", "dung"}`; `quy_dao` là tên tool theo thứ tự được yêu cầu (kể cả tool không có).
  Giới hạn lượt là để tránh vòng lặp vô hạn và chi phí: mỗi vòng gọi tool cộng thêm một lượt gọi mô hình, $N_{\text{LLM}} = K + 1$ (bài giảng mục 3.2); với `create_agent`, LangChain có `ModelCallLimitMiddleware` với cùng mục đích [W163].
- `thong_ke_quy_dao(messages)` → `{"quy_dao", "so_loi", "so_luot_llm"}`: tên tool từ `tool_calls` của mọi `AIMessage`, số `ToolMessage` có nội dung bắt đầu bằng `"LỖI"` (không tính `"TỪ CHỐI"`), số `AIMessage` (như `lay_quy_dao` của Ví dụ 4).

Kiểm tay: ca `tra_sai_roi_sua` (Ví dụ 4) cho quỹ đạo `[tra_cuu_don_hang, tra_cuu_don_hang, tao_phieu_ho_tro]`, 1 lỗi, $N_{\text{LLM}} = 4$, tạo 1 phiếu. Một test ghép server + bộ chuyển đổi + vòng lặp (`test_chay_agent_dau_cuoi_voi_server_mcp`); một test đưa tool đã chuyển đổi vào `create_agent` như Ví dụ 4.

### Nhiệm vụ 3 (vận dụng) — đánh giá quỹ đạo và ngưỡng handoff *(CLO5 · Bloom 3)* — bắt buộc, 8 test
- `khop_quy_dao(thuc_te, tham_chieu, che_do)` so theo **tên** tool [W127]: `strict` — cùng lời gọi, cùng thứ tự; `unordered` — cùng lời gọi (đếm cả số lần), thứ tự tuỳ ý; `subset` — không gọi tool ngoài tham chiếu; `superset` — gọi ít nhất các lời gọi tham chiếu (đếm số lần). Chế độ khác → `ValueError`. (Gói `agentevals` so cả đối số [W127]; bài này chỉ so tên.)
- `danh_gia_bo_ca(bo_ca, chay)`: với mỗi ca (`id`, `tham_chieu`, `che_do`, ...) gọi `chay(ca)` lấy quỹ đạo, so theo chế độ của ca; trả `{"ket_qua": {id: bool}, "so_dat", "ty_le_dat"}`. Rỗng hoặc trùng `id` → `ValueError`. Bộ ca chạy lại được sau mỗi lần đổi prompt, tool hay mô hình là một dạng kiểm thử hồi quy [W116][W127].
- `bang_nguong(c, dung, c_h=1, c_e=5)`: handoff sang người khi $c < \tau$ (cơ chế chuyển giao khi độ tin cậy thấp [S01, Chương 4, Module 4.2]), $\text{CP}(\tau) = C_h N_h(\tau) + C_e N_e(\tau)$ (bài giảng mục 3.7). Mốc = các giá trị $c$ **khác nhau** cùng 1,0, sắp tăng; mỗi dòng `{"khoang": (a, b), "n_h", "n_e", "cp"}` ứng với mọi $\tau \in (a; b]$ (dòng đầu: $[0; b]$, $a = 0$); tính tại $\tau = b$. Kiểm: rỗng, khác độ dài, $c \notin [0, 1]$, `dung` ngoài {0, 1}, chi phí âm → `ValueError`.
- `chon_nguong(c, dung, c_h=1, c_e=5, max_chuyen=None)`: dòng có CP nhỏ nhất trong các dòng có $N_h \le$ `max_chuyen`; **hoà thì chọn khoảng có $\tau$ nhỏ hơn** (chuyển ít hơn); thêm khoá `"tau"` = trung điểm khoảng (không đặt sát mép, bài giảng Ví dụ 5, bước 4).
- `quyet_dinh_chuyen_giao(c, tau)`: `"nguoi"` nếu $c < \tau$, ngược lại `"agent"`; ngoài $[0, 1]$ → `ValueError`.

Kiểm tay (dữ liệu Ví dụ 5): $C_e = 5$ → khoảng $(0{,}82; 0{,}88]$, CP = 7; $C_e = 2$ → $(0{,}62; 0{,}70]$, CP = 6; thêm $N_h \le 4$ với $C_e = 5$ → $(0{,}62; 0{,}70]$, CP = 9.

### Nhiệm vụ 4 (mở rộng, tuỳ chọn) — handoff giữa hai vai trong một agent *(CLO6 · Bloom 3)* — 4 test, không tính điểm
Đề cương và bài giảng xếp Orchestration/Handoff ở **mức khái niệm** (bài giảng mục 3.7), nên phần cài đặt này là tuỳ chọn. `tao_agent_hai_vai(mo_hinh, tools_cskh, tools_doi_tra, *, max_luot_llm=8)` dựng **một** `create_agent` theo mẫu handoffs của LangChain [W126]:
- trạng thái thêm khoá `tac_tu` (kế thừa `AgentState`, khai báo `NotRequired[str]`), mặc định `"cskh"`;
- tool `chuyen_sang_doi_tra(runtime: ToolRuntime) -> Command` cập nhật `tac_tu = "doi_tra"` và **kèm `ToolMessage` có `tool_call_id=runtime.tool_call_id`** — bắt buộc khi tool chuyển giao cập nhật danh sách thông điệp [W126];
- middleware `@wrap_model_call` đọc `tac_tu`, gọi `request.override(system_prompt=PROMPT_VAI[vai], tools=...)`: vai `cskh` thấy `tools_cskh` + tool chuyển giao, vai `doi_tra` chỉ thấy `tools_doi_tra` [W126];
- `ModelCallLimitMiddleware(run_limit=max_luot_llm, exit_behavior="end")` giới hạn số lượt gọi mô hình [W163].
LangChain khuyên dùng một agent với middleware cho phần lớn trường hợp handoff vì đơn giản hơn handoff giữa các subgraph [W126]; cũng lưu ý một agent với tool và prompt phù hợp thường đủ [W125].

### Phần tuỳ chọn — Gemini thật
`gemini_agent.py` chạy bốn bước Function Calling với khai báo sinh từ `khai_bao_ham` và thực thi qua MCP server (cú pháp theo mục 3.3 bài giảng [W120]). **Mã minh hoạ, chưa chạy** (máy biên soạn không có mạng và khoá API), không có test. Câu hỏi và kết quả tool được gửi ra dịch vụ bên ngoài; chỉ dùng dữ liệu giả lập.

### Báo cáo (`bao-cao.md`, mẫu trong `starter/bao-cao.md`) — mỗi câu tối đa khoảng 8 dòng hoặc một bảng
1. *(CLO5 · Bloom 3)* Bảng 6 ca: quỹ đạo, số lỗi, $N_{\text{LLM}}$, số phiếu tạo, kết quả bốn chế độ khớp, kết quả theo chế độ của ca; tỷ lệ đạt (`danh_gia_bo_ca`).
2. *(CLO5 · Bloom 4)* Ca `tra_sai_roi_sua`: $K$, $N_{\text{LLM}}$ so với tối thiểu; lỗi quay về mô hình dưới dạng gì [W121]; chế độ khớp nào hợp quy định "tra cứu trước, tạo phiếu sau, không gọi thừa"; sửa mô tả tham số để giảm loại lỗi này [W120].
3. *(CLO5 · Bloom 4)* Ca `tu_y_tao_phieu`: vì sao `superset` đạt mà `subset` trượt; chạy lại khi `tao_phieu_ho_tro` cần xác nhận và người dùng từ chối; câu trả lời cuối của mô hình giả lập còn đúng không, cần evaluator gì thêm (bài giảng mục 3.8); vì sao không chỉ dựa vào annotations của server lạ [W121].
4. *(CLO5 · Bloom 5)* Trên `du_lieu/evals_handoff.json`: bảng ngưỡng với $C_e = 5$ và $C_e = 2$; khoảng tối ưu, nhận xét khi nhiều khoảng hoà; chọn $\tau$ khi chỉ được chuyển tối đa 1/3 số hội thoại ($N_h \le 4$, $C_e = 5$); đánh giá độ tin cậy của kết luận và cách thu thêm bằng chứng [W116].
5. *(CLO6 · Bloom 6)* Thiết kế phần Agent của đồ án: ≥2 tool (≥1 qua MCP), mô tả 5 phần, tool cần xác nhận, giới hạn lượt, handoff (nguồn của $c$, cách chọn $\tau$), ≥3 ca kiểm thử quỹ đạo kèm chế độ khớp [S01, Chương 4, Bài thực hành Chương 4][W121][W127].
6. *(Tuỳ chọn, không chấm)* Nhiệm vụ 4, hoặc chạy `gemini_agent.py` và so quỹ đạo thật với kịch bản soạn sẵn.

## 4. Hướng dẫn thực hiện

### 4.1 Phân bổ thời gian
Buổi thực hành 100 phút. Lịch dưới đây là dự kiến, **chưa đo trên lớp**. So với mục 9 của bài giảng (thêm 1 tool → nối agent → ≥3 ca quỹ đạo), bài này giữ thứ tự đó, nhưng vòng lặp agent tự viết và bộ test chấm tự động khiến phần làm ở nhà nhiều hơn.

| Thời gian (phút) | Hoạt động | Mốc cần đạt |
|---|---|---|
| 0–10 | Cài môi trường; `python thu_server.py`; chạy `LAB_TARGET=starter python -m pytest tests/test_lab13.py -q` | Thấy server chạy; 33 test FAIL |
| 10–45 | Nhiệm vụ 1b (tool `kiem_tra_doi_tra`), rồi 1a | 10 test của 1b đạt |
| 45–75 | Nhiệm vụ 2: `mcp_sang_langchain`, `nap_tool_mcp`, `chay_agent` | Test luồng cơ bản và đầu cuối đạt |
| 75–92 | `khop_quy_dao`; chạy `python chay_kich_ban.py` | Có bảng câu 1 |
| 92–100 | Giảng viên nhận xét 2–3 nhóm; chốt tool đưa vào đồ án | — |

**Phần làm ở nhà** (trước hạn nộp): đủ 33/33 test bắt buộc (`danh_gia_bo_ca`, `bang_nguong`, `chon_nguong`, `quyet_dinh_chuyen_giao`, các nhánh lỗi của `chay_agent`), báo cáo câu 1–5; nhiệm vụ 4 và câu 6 nếu muốn.

Ước lượng thời gian làm ở nhà (ước lượng của người biên soạn, **chưa đo** trên sinh viên; không tính nhiệm vụ 4 và câu 6):

| Việc | Ước lượng |
|---|---|
| Hoàn thiện nhiệm vụ 1–2 nếu chưa xong trên lớp, gồm các nhánh lỗi của `chay_agent` | 45–90 phút |
| `danh_gia_bo_ca` | 20–30 phút |
| `bang_nguong`, `chon_nguong`, `quyet_dinh_chuyen_giao` (tính tay Ví dụ 5 trước) | 45–60 phút |
| Báo cáo câu 1–5 | 60–90 phút |
| **Tổng** | **khoảng 3–4,5 giờ** |

Đề cương dự kiến 90 giờ tự học cho 15 tuần, khoảng 6 giờ mỗi tuần (bảng Thông tin chung của đề cương), đã gồm cả đồ án.

### 4.2 Các bước
1. **Chạy server mẫu.** Trong `starter/`: `python thu_server.py`. Phần (a) dùng `Client(server)` trong bộ nhớ, phần (b) dùng stdio — client khởi chạy server làm tiến trình con [W122]. Có MCP Inspector thì thử `mcp dev server_cskh.py` [W123].
2. **Nhiệm vụ 1b.** Bỏ dấu `#` ở khung gợi ý cuối `server_cskh.py` và hoàn thiện. Kiểm bằng `thu_server.py` (tool mới phải hiện trong danh sách, `readOnlyHint=True`). Lỗi hay gặp: dùng `ValueError` thay `ToolError`; kiểu trả về `dict` trơn nên không có `outputSchema`; so ngày bằng `<` làm mất ngày cuối.
3. **Nhiệm vụ 1a.** In `ThamSoDoiTra.model_json_schema()` để xem `title`, `enum`, `required` trước khi viết `khai_bao_ham`.
4. **Nhiệm vụ 2.** `StructuredTool` tạo bằng `coroutine=` chỉ gọi được bằng `await tool.ainvoke(...)`. Trong `chay_agent`, mỗi `ToolMessage` phải mang `id` của **chính** lời gọi tương ứng, không phải lời gọi đầu tiên.
5. **Kiểm tra bản của bạn** sau mỗi nhiệm vụ, từ thư mục bài lab:
   - Linux/macOS/Git Bash/Colab: `LAB_TARGET=starter python -m pytest tests/test_lab13.py -q`
   - PowerShell: `$env:LAB_TARGET="starter"; python -m pytest tests/test_lab13.py -q`
   - Một nhóm test: thêm `-k kiem_tra_doi_tra`, `-k chay_agent`, `-k nguong`, ...

   Không chạy thiếu `LAB_TARGET=starter`, vì khi đó bộ test kiểm tra lời giải tham khảo.
6. **Nhiệm vụ 4 (tuỳ chọn):** `LAB_TARGET=starter python -m pytest tests/test_optional_lab13.py -q`.
7. **Báo cáo.** `python chay_kich_ban.py` trong `starter/` in số liệu câu 1, 3, 4; dán đầu ra vào phụ lục.

## 5. Sản phẩm nộp
- `server_cskh.py` (có tool `kiem_tra_doi_tra`) và `lab13.py` (nhiệm vụ 1a, 2, 3; nhiệm vụ 4 tuỳ chọn), giữ nguyên tên và chữ ký.
- `bao-cao.md`: câu 1–5 (câu 6 tuỳ chọn), phụ lục là đầu ra `chay_kich_ban.py`.
- Không nộp `tests/`, `du_lieu/`, khoá API hay tệp `.env`.
- Cách nộp và hạn nộp: [Cần bổ sung tài liệu: giảng viên xác nhận cách nộp (tệp riêng hay nén `LAB13-<MaSV>.zip`) và hạn nộp].
- Tự kiểm tra trước khi nộp: `LAB_TARGET=starter python -m pytest tests/test_lab13.py -q` (mục tiêu 33/33).

## 6. Tiêu chí chấm (Rubric — tổng 10 điểm)

Theo đề cương mục 7.3, mỗi lab chấm 10 điểm: test tự động 60%, chất lượng mã và nhận xét 40%. Thang chỉ tính phần bắt buộc; nhiệm vụ 4 và câu 6 không tính điểm. Tiêu chí A chấm theo **số test đạt trên 33 test bắt buộc**; phần trăm ở tiêu đề cột là tỉ lệ điểm của tiêu chí, không phải tỉ lệ test.

| Tiêu chí | Giỏi (100% điểm) | Khá (75% điểm) | Đạt (50% điểm) | Chưa đạt (0–25% điểm) | Điểm |
|---|---|---|---|---|---|
| **A. Tính đúng đắn** (33 test bắt buộc; 6,0 điểm) | 33/33 test đạt | 25–32 test đạt | 17–24 test đạt | 0–16 test đạt | 6,0 / 4,5 / 3,0 / 0–1,5 |
| **B. Chất lượng mã** (2,0 điểm) | Import đúng SDK v2 (`MCPServer`, `Client`, `ToolError`, `MCPError`); mô tả tool theo mẫu 5 phần; lỗi nghiệp vụ bằng `ToolError`; vòng lặp không để ngoại lệ của tool làm dừng chương trình; tool ghi đi qua xác nhận; không có khoá API trong mã; chú thích rõ, ghi phần cải biên | Đúng nhưng mô tả tool sơ sài hoặc thiếu ghi nguồn cải biên | Chạy được nhưng chép lặp, khó đọc, hoặc sửa đầu vào ở một hàm | Lỗi khi import hoặc không chạy được | 2,0 / 1,5 / 1,0 / 0–0,5 |
| **C. Báo cáo** (2,0 điểm) | Đủ 5 câu; câu 1 có số liệu do mã tính; câu 2–3 giải thích bằng quỹ đạo và thông điệp cụ thể; câu 4 chọn $\tau$ có lý giải bằng bảng ngưỡng và nêu giới hạn của dữ liệu; câu 5 thiết kế đủ các thành phần | Đủ 5 câu nhưng một câu thiếu căn cứ số liệu | Làm được 3–4 câu, hoặc chỉ dán số liệu không phân tích | Thiếu từ 3 câu trở lên hoặc không nộp | 2,0 / 1,5 / 1,0 / 0–0,5 |

Ghi chú:
- Tổng điểm = A + B + C, làm tròn đến 0,5.
- Tiêu chí B kiểm thêm bằng đọc mã các yêu cầu mà test không thấy được (chất lượng mô tả tool ngoài cụm "Chỉ đọc", chú thích, không lộ khoá API).
- Đáp án và hướng dẫn chấm báo cáo cho giảng viên: `solution/dap-an-bao-cao.md`. Thư mục `solution/` là lời giải tham khảo, không phát cho sinh viên.

## 7. Tài liệu tham khảo
- [S01] Giáo trình "Làm chủ AI từ cơ bản đến nâng cao", Chương 4: Module 4.2 (AI Agent, Tool Use, Handoff khi độ tin cậy thấp); Bài thực hành Chương 4 (ý 2, ý 3).
- [W102] LangChain Docs, "Agents". [W116] LangSmith Docs, "Evaluation concepts".
- [W120] Gemini API, "Function calling". [W121] MCP Specification 2026-07-28, "Server Features — Tools". [W122] MCP Specification 2026-07-28, "Transports".
- [W123] MCP Python SDK, README. [W124] MCP Python SDK, "What's new in v2".
- [W125] LangChain Docs, "Multi-agent". [W126] LangChain Docs, "Handoffs". [W127] LangChain Docs, "Agent Evals".
- [W163] LangChain Docs, "Built-in middleware" (`ModelCallLimitMiddleware`).
- Bài giảng tuần 13 (`curriculum/01-lectures/tuan-13.md`), Ví dụ 2–5.
