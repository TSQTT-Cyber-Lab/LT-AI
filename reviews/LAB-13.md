# Phản biện LAB-13 — lần 1
VERDICT: PASS
Điểm: chính xác 5/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi đọc (không sửa sản phẩm): `curriculum/02-labs/lab-13/` (README, `requirements.txt`, `du_lieu/` 3 tệp, `starter/` 7 tệp, `solution/` 7 tệp, `tests/` 3 tệp); `curriculum/00-syllabus/clo.json` (CLO5, CLO6, tuần 13); đề cương dòng 71, 81, mục 7.3 (dòng 129); `curriculum/01-lectures/tuan-13.md` (mục 3.6 bảng v1 → v2, `ToolError`; Ví dụ 4 bộ chuyển đổi và `khop`; Ví dụ 5 và đáp án câu 9; mục 9 buổi thực hành); `reviews/LEC-13.md`, `reviews/LAB-07.md`, `reviews/LAB-09.md`; `sources/md/S01-giao-trinh-lap-trinh-ai.md` dòng 322–327, 401.

## Kết quả chạy độc lập
- `python -m pytest tests -q` (solution): **37 passed** (33 bắt buộc + 4 tuỳ chọn).
- `LAB_TARGET=starter python -m pytest tests/test_lab13.py -q`: **33 failed** (10 test server do thiếu tool `kiem_tra_doi_tra`, còn lại do `NotImplementedError`); `test_optional_lab13.py`: 4 failed.
- Đếm tĩnh `test_lab13.py`: 33 = 13 (10 cho 1b + 3 cho 1a) + 12 + 8; `test_optional_lab13.py`: 4. Khớp README dòng 40, tiêu đề 3 nhiệm vụ, mục 4.1 (dòng 111, 117), mục 5 (dòng 138), rubric A (dòng 146). Dải 25–32 / 17–24 / 0–16 giữ tỉ lệ 75% / 50% như LAB-07, LAB-09.
- `solution/chay_kich_ban.py` chạy được; số liệu câu 1, 3, 4 khớp **từng ô** `solution/dap-an-bao-cao.md`. Tự tính tay lại câu 4: $C_e=5$ → $(0{,}90; 0{,}93]$, CP 10; $C_e=2$ → ba khoảng hoà CP 8, chọn $(0{,}51; 0{,}58]$; $N_h \le 4$ → $(0{,}63; 0{,}69]$, CP 14, sai 2/8 = 25%. `thu_server.py` chạy cả hai cách (trong bộ nhớ, stdio); kết quả khớp README mục 3 "Kiểm tay".
- `python scripts/verify.py LAB-13`: **PASS (0 lỗi, 1 cảnh báo)** — 2 đánh dấu `[Cần bổ sung tài liệu…]` hợp lệ (Python phòng máy; cách/hạn nộp).
- `gemini_agent.py` phân tích cú pháp được; README ghi rõ "mã minh hoạ, chưa chạy", không chấm.

## Kiểm API thật của gói đã cài
Phiên bản trên máy phản biện: `mcp` 2.3.0, `langchain` 1.7.0, `langchain-core` 1.9.5, `langgraph` 1.3.4, `pydantic` 2.13.5, `pytest` 9.1.1 — đúng `requirements.txt` (ghim `mcp>=2.3,<3`).
- `from mcp import Client, MCPError`, `from mcp.server import MCPServer`, `mcp.server.mcpserver.exceptions.ToolError`, `mcp.types.ToolAnnotations`: import được. `Client(server)` trong bộ nhớ chạy không cần mạng.
- Thử riêng trong `/tmp`: tool ném `ValueError` → client nhận `isError: True`, nội dung chỉ "Error executing tool a"; tool ném `ToolError` → "Error executing tool b: <thông điệp>". Khớp câu README 1b và bài giảng mục 3.6.
- `langchain.agents.create_agent`, `AgentState`, `langchain.agents.middleware.wrap_model_call`, `ModelCallLimitMiddleware(*, thread_limit, run_limit, exit_behavior='end')`, `langchain.tools.ToolRuntime`, `langgraph.types.Command`: có đúng chữ ký mã lab dùng.
- Bộ test không gọi mạng, không cần khoá API (mô hình `MoHinhKichBan` tất định; MCP qua `Client(sv.mcp)`).

## Căn chỉnh với đề cương, CLO, bài giảng
- Đề cương tuần 13 "Lab dựng MCP server nhỏ và gọi từ agent", giảm tải "server mẫu chạy sẵn, sinh viên chỉ thêm 1 tool", Orchestration/Handoff ở mức khái niệm: lab đúng cả ba (1b thêm đúng 1 tool; handoff hai vai là nhiệm vụ 4 **tuỳ chọn**, không tính điểm). Ngưỡng handoff sang người (nhiệm vụ 3) tái lập Ví dụ 5 đã dạy, không phải cài đặt orchestration.
- Rubric khớp đề cương mục 7.3 (test 60% = 6,0; mã và nhận xét 40% = B 2,0 + C 2,0).
- Nhãn Bloom: lập trình mức 3, báo cáo câu 4 mức 5 (CLO5), câu 5 mức 6 (CLO6), có giải thích — cách gắn giống LAB-11, LAB-12.
- Mã starter khớp bài giảng: server mẫu = Ví dụ 2–3; bộ chuyển đổi cải biên Ví dụ 4 (thêm `ten`, bắt `MCPError` — đúng lời khuyên "mã client nên xử lý cả hai dạng" ở mục 3.6); `khop_quy_dao` trùng logic `khop` Ví dụ 4; `bang_nguong`/`chon_nguong` tái lập Ví dụ 5 (test dùng đúng dữ liệu và kết quả Ví dụ 5, câu ôn tập 9). Bảng v1 → v2 ở README mục 2 khớp bảng mục 3.6.
- S01: dòng 327 (Handoff khi confidence thấp) và dòng 401 (đồ án ý 2, ý 3) khớp câu "Cải biên từ" và các chỗ trích `[S01, Chương 4, Module 4.2]`.

## Kiểm trích dẫn (WebFetch)
| Mã | Bản đọc | Kết luận |
|---|---|---|
| W121 | trang gốc | Đúng: tên tool 1–128 ký tự, A-Z a-z 0-9 `_` `-` `.`; annotations "untrusted unless they come from trusted servers"; human in the loop có thể từ chối, nhắc xác nhận; 2 loại lỗi, "Unknown tool" là lỗi giao thức; structured content SHOULD kèm JSON dạng TextContent; client gộp nhiều server SHOULD thêm tiền tố. |
| W122 | trang gốc | Đúng: stdio là luồng chuẩn của "client-launched subprocess". |
| W123 | bản lưu đệm 2026-12-10 | Đúng: "Python 3.11+", `mcp dev server.py`, `from mcp.server import MCPServer`. |
| W124 | bản lưu đệm 2026-11-25 | Đúng: đường `mcp.server.fastmcp` "gone rather than deprecated"; `MCPError`; `Client` nhận URL / `StdioServerParameters` / đối tượng server; "only a ToolError's message reaches the model". |
| W125 | trang gốc | Đúng: "a single agent with the right … tools and prompt can often achieve similar results". |
| W126 | bản lưu đệm 2026-10-25 | Đúng: mẫu `wrap_model_call` + `request.override(system_prompt=…, tools=…)`, `Command(update=…)`, ToolMessage khớp `tool_call_id` "required whenever your handoff tool updates messages", "single agent with middleware for most handoffs". |
| W127 | bản lưu đệm 2026-10-26 | Đúng: định nghĩa 4 chế độ; agentevals so cả đối số, tuỳ chỉnh được; evals bắt hồi quy khi đổi prompt/tool/mô hình. |
| W163 | trang gốc (đọc 100.000/105.465 ký tự) | Đúng: "prevent infinite loops or excessive costs", `run_limit`, `exit_behavior` mặc định `end`, đường import. |
| W120 | không đọc lại được | URL registry chuyển hướng 302 sang host khác (aistudio.google.com); không theo chuyển hướng. Các ý W120 trong lab (tập con OpenAPI, mô tả tham số, gọi song song, gửi kết quả kèm `id`) trùng các ý LEC-13 đã đối chiếu và PASS. Xem góp ý 7. |

## Thử đột biến mới (bản sao solution trong `/tmp`, chạy `tests/test_lab13.py`)
| Đột biến | Kết quả |
|---|---|
| C. `bang_nguong` đếm $N_e$ với `x > b` thay vì `x >= b` | 30/33, trượt 3 test ngưỡng — **bị bắt** |
| E. Không có hàm `xac_nhan` thì cho chạy tool ghi (bỏ mặc định an toàn) | 32/33, trượt `test_chay_agent_xac_nhan_truoc_tool_ghi` — **bị bắt** |
| A. `ToolMessage` "TỪ CHỐI" mang `status="success"` | 33/33 — **lọt** |
| B. Gọi `bind_tools` lại ở mỗi lượt (README: "một lần") | 33/33 — **lọt** |
| D. `ToolMessage` thiếu `name` | 33/33 — **lọt** |
A, B, D đều là yêu cầu README ghi rõ ở Nhiệm vụ 2 nhưng không có assert (xem góp ý 1). Không ảnh hưởng tính đúng của lời giải; tiêu chí B (đọc mã) vẫn có thể bắt.

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
1. **[tests/test_lab13.py, nhóm `chay_agent`]** Ba yêu cầu README không được kiểm (đột biến A, B, D lọt). Đề xuất thêm vào test có sẵn (không tăng số test): trong `test_chay_agent_xac_nhan_truoc_tool_ghi` assert `tms[1].status == "error"`; trong `test_chay_agent_luong_co_ban` assert `len(mh.tool_da_gan) == 1` sau 2 lượt và `kq["messages"][3].name == "doc"`.
2. **[README Nhiệm vụ 2, bước 4]** Test `test_chay_agent_gioi_han_so_luot_goi_mo_hinh` đòi `dem["doc"] == 3` với `max_luot_llm=3`, tức **vẫn thực thi** các `tool_calls` của lượt cuối rồi mới dừng `het_luot`. Thứ tự bước 2 → 3 → 4 ngụ ý điều này nhưng chưa nói thẳng; sinh viên đọc "hết lượt thì dừng" có thể bỏ thực thi lượt cuối và trượt test. Nên thêm một câu, kèm lưu ý: tool ghi ở lượt cuối vẫn chạy mà mô hình không còn lượt để báo lại (cách `ModelCallLimitMiddleware` cũng chặn trước lượt gọi mô hình kế tiếp).
3. **[tests/test_lab13.py `test_chon_nguong_hoa_trung_gia_tri_bien_va_dau_vao_sai`]** Mảng `c`, `d` của test trùng nguyên `du_lieu/evals_handoff.json`, và assert cùng chú thích "3 khoảng hoà CP = 8" cho sẵn đáp án câu 4(b) với $C_e = 2$. Số liệu vẫn do mã sinh viên tính và phần mức 5 (lập luận) không lộ, nhưng nên đổi sang một bộ dữ liệu hoà khác để test không trùng dữ liệu báo cáo (cách LAB-09 đã làm).
4. **[README dòng 36]** "10 hàm/lớp có `TODO`" — starter có 11 mục cho nhiệm vụ 1–3 (lớp `ThamSoDoiTra` + 10 hàm, đếm `grep` trên `starter/lab13.py`). Sửa thành 11 (1 lớp, 10 hàm).
5. **[README mục 4.1]** Phần ở nhà khá lớn (`danh_gia_bo_ca`, `bang_nguong`, `chon_nguong`, `quyet_dinh_chuyen_giao`, các nhánh lỗi `chay_agent`, báo cáo 5 câu) nhưng không có ước lượng giờ như LAB-09 (dòng 142–153). Nên thêm ước lượng và đối chiếu giờ tự học của đề cương. Lịch 100 phút trên lớp hợp lý so với mục 9 bài giảng (giữ thứ tự thêm tool → nối agent → quỹ đạo), dù 30 phút cho `mcp_sang_langchain` + `nap_tool_mcp` + `chay_agent` là chặt.
6. **[README mục 2 / bài giảng mục 9]** Bài giảng mục 9 cho buổi thực hành "nối server vào `create_agent`", còn lab yêu cầu vòng lặp tự viết `chay_agent` (có một test dùng `create_agent`). README đã ghi chênh lệch này; nên cập nhật mục 9 bài giảng ở lượt sửa LEC-13 kế tiếp cho đồng bộ.
7. **[sources/registry.json W120]** URL W120 nay chuyển hướng 302 sang aistudio.google.com. Nên kiểm lại và cập nhật URL/ngày truy cập bằng `python scripts/sources.py` (không thuộc phạm vi sửa lab).

## Câu hỏi cho giảng viên (cần con người quyết)
1. Phiên bản Python của phòng máy (SDK `mcp` 2.x cần ≥ 3.11) và cách cài gói cho lớp (README dòng 16).
2. Cách nộp và hạn nộp LAB-13 (README mục 5).
3. Khối lượng ở nhà của tuần 13 (tuần đã nặng theo đề cương dòng 81, cùng Quiz 5 và mốc đồ án 2): giữ đủ 33 test bắt buộc hay chuyển một phần nhiệm vụ 3 (ví dụ `chon_nguong` với `max_chuyen`) sang tuỳ chọn?
