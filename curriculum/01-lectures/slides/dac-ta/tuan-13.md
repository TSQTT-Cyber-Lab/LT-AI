---
tuan: 13
bai_giang: curriculum/01-lectures/tuan-13.md
lab: curriculum/02-labs/lab-13/README.md
clo: [CLO5, CLO6]
so_slide: 28
tep_xuat: exports/slides/AI401_Tuan13_AI-Agent-Function-Calling-MCP.pptx
---

# Đặc tả slide tuần 13 — AI Agent: Function Calling, MCP, Orchestration và Handoff

Đọc `_QUY-UOC-CHUNG.md` trước. Buổi LT 100 phút (Quiz 5 ở phút 0–10) + phần mở đầu TH. Bài giảng ghi Ví dụ 2–5 đã chạy với `mcp` 2.3.0, `langchain` 1.7.0; đoạn gọi Gemini thật là mã minh hoạ, chưa chạy. Ví dụ 3 dùng ở buổi TH, không có slide riêng.

### S01 · K1 · AI AGENT, FUNCTION CALLING VÀ MCP
- Thông điệp: mở đầu tuần 13.
- Chữ trên slide:
  - Tiêu đề: AI AGENT, FUNCTION CALLING VÀ MCP
  - Phụ đề: Lập trình AI · Tuần 13 · Khoa Hàng không và Công nghệ ứng dụng
- Hình: không (dùng nền bìa của mẫu)
- Ghi chú người nói: Tuần 11 đã dựng agentic RAG bằng `create_agent`, tuần 12 thêm Chat Memory và Evals. Tuần này agent hành động trên hệ thống thật (tra đơn, tạo phiếu) và nối công cụ theo chuẩn chung MCP. Đây là nền của tiêu chí T2 trong rubric A3 (≥2 tool, đề xuất ≥1 tool qua MCP); guardrails học ở tuần 14.
- Nguồn: bài giảng, phần ghi chú đầu bài.

### S02 · K5 · MỤC TIÊU BÀI HỌC
- Thông điệp: sau buổi học làm được 5 việc.
- Chữ trên slide:
  - Phân biệt chatbot với AI Agent, mô tả vòng lặp agent (CLO6)
  - Giải thích bốn bước Function Calling, viết mô tả tool (CLO6)
  - Dựng và mở rộng MCP server bằng SDK Python v2 (CLO6)
  - Trình bày Orchestration, Handoff ở mức khái niệm (CLO6)
  - Đánh giá agent bằng quỹ đạo, đề xuất ngưỡng handoff (CLO5)
- Hình: không
- Ghi chú người nói: Rút gọn từ 6 mục tiêu ở mục 1 bài giảng (gộp mục tiêu viết mô tả tool vào mục 2). Mục cuối ở mức Bloom 5: kết luận phải có căn cứ [S01, Chương 4, Module 4.2][W102][W120][W121][W127].
- Nguồn: bài giảng mục 1.

### S03 · K4 · CHATBOT TRẢ LỜI, AGENT CÒN LÀM GÌ?
- Thông điệp: câu hỏi mở đầu về khác biệt giữa trả lời và hành động.
- Chữ trên slide:
  - Tiêu đề: CHATBOT TRẢ LỜI, AGENT CÒN LÀM GÌ?
  - Mô tả: "Đơn DH1001 của tôi bao giờ tới? Tạo phiếu ưu tiên giúp tôi."
- Hình: ảnh nền có sẵn của mẫu
- Ghi chú người nói: Trước slide này tổ chức Quiz 5 (10 phút, thuộc thành phần quiz của A1). Đọc câu khách hỏi trong Ví dụ 4 và hỏi lớp: chatbot làm được phần nào, phần nào cần gọi hệ thống thật. Quay lại câu hỏi này ở S05.
- Nguồn: bài giảng mục 9, buổi LT phút 0–18; mục 3.9; câu hỏi của Ví dụ 4.

### S04 · K3 · AGENT VÀ FUNCTION CALLING
- Thông điệp: ngăn phần 1.
- Chữ trên slide:
  - Tiêu đề: AGENT VÀ FUNCTION CALLING
  - Phụ đề: Mô hình chọn công cụ, ứng dụng thực thi
- Hình: không
- Ghi chú người nói: Phần này gồm mục 3.1–3.4 và Ví dụ 1.
- Nguồn: bài giảng mục 3.1–3.4.

### S05 · K5 · AI AGENT KHÁC CHATBOT Ở ĐÂU
- Thông điệp: agent là mô hình gọi công cụ trong vòng lặp tới khi xong tác vụ, nên vừa có thể trả lời sai vừa có thể làm sai.
- Chữ trên slide:
  - Agent: mô hình gọi công cụ trong vòng lặp
  - Lặp cho tới khi tác vụ hoàn thành
  - Năng lực: lập kế hoạch, phân rã mục tiêu, gọi tool
- Hình: BANG — bảng 3 hàng ở mục 3.1 (Tiêu chí | Chatbot hỏi–đáp | AI Agent: Đầu ra, Quyết định bước tiếp theo, Rủi ro), chép nguyên văn, bỏ mã trích dẫn và tham chiếu mục trong ô, ghi nguồn dưới bảng
- Ghi chú người nói: Giáo trình phân biệt chatbot hỏi–đáp với AI Agent có năng lực Planning, phân rã mục tiêu và Tool Use [S01, Chương 4, Module 4.2]; LangChain định nghĩa gọn: agent là mô hình gọi công cụ trong vòng lặp tới khi xong [W102]. Kế hoạch "tra đơn → thấy trễ → tạo phiếu" là lập kế hoạch kiểu compositional [W120]. Giáo trình nhắc LAM (Large Action Models) nhưng không định nghĩa; bài giảng ghi cần bổ sung tài liệu, nên chỉ nêu như thuật ngữ, chưa có nguồn. Quay lại câu hỏi S03.
- Nguồn: [S01, Chương 4, Module 4.2], [W102], [W50], [W121]

### S06 · K5 · VÒNG LẶP AGENT VÀ SỐ LƯỢT GỌI
- Thông điệp: mỗi vòng gọi tool thêm một lượt gọi mô hình, và mô tả tool tính vào token ở mọi lượt.
- Chữ trên slide:
  - Còn tool_calls: ứng dụng chạy tool, thêm ToolMessage, gọi lại
  - Hết tool_calls: đó là câu trả lời cuối
  - Thêm tool làm tăng d ở mọi lượt
  - Gọi sai đối số làm K tăng thêm 1
  - Gemini khuyên bật tối đa 10–20 tool
- Hình: CONG-THUC — công thức ở mục 3.2, chép nguyên văn: `N_{\text{LLM}} = K + 1, \qquad T_{\text{vào}} = \sum_{j=1}^{K+1} \left( s + d + h_j \right)`
- Ghi chú người nói: Đây là mô hình đơn giản do bài đặt ra. Giải thích ký hiệu theo đoạn "Trong đó": $s$ là token system prompt, $d$ là token toàn bộ mô tả tool, $h_j$ là lịch sử ở lượt $j$; tài liệu Gemini lưu ý mô tả hàm được tính vào giới hạn token đầu vào [W120]. Cho cả lớp làm câu ôn tập 3 theo cặp (8 tool so với 3 tool).
- Nguồn: [W102], [W120]

### S07 · K5 · BỐN BƯỚC FUNCTION CALLING
- Thông điệp: mô hình chỉ trả lời gọi có cấu trúc kèm `id`; ứng dụng tự thực thi hàm.
- Chữ trên slide:
  - (1) Khai báo hàm: tên, mô tả, tham số
  - (2) Mô hình trả lời gọi: tên, đối số, id
  - (3) Ứng dụng tự thực thi, mô hình không chạy hàm
  - (4) Gửi kết quả kèm đúng id
- Hình: SO-DO — khối mermaid sequenceDiagram ở mục 3.3: bốn bên "Người dùng", "Ứng dụng", "Gemini", "Hàm tra_cuu_don_hang"; ghi chú "(1) Khai báo hàm - tên, mô tả, tham số"; các mũi tên theo đúng thứ tự: "Đơn DH1001 bao giờ tới?", "(2) prompt + khai báo hàm", "function_call - tên, đối số, id", "(3) ứng dụng tự thực thi", "kết quả", "(4) function_response kèm cùng id", "câu trả lời văn bản", "trả lời"; mũi tên trả về vẽ nét đứt như mermaid
- Ghi chú người nói: Function Calling có ba nhóm ứng dụng: thực hiện hành động, bổ sung tri thức, mở rộng năng lực [W120]. Hỏi lớp câu ôn tập 2: kiểm quyền và xác nhận đặt ở bước 3, trước khi thực thi, vì mô hình không thực thi và có thể gọi sai [W120][W121].
- Nguồn: [W120]

### S08 · K5 · MÃ MINH HOẠ: ỨNG DỤNG THỰC THI
- Thông điệp: nhận ra bước 3 và bước 4 trong mã gọi Gemini; nắm bốn chế độ gọi hàm.
- Chữ trên slide:
  - Bước 3: tra_cuu_cuc_bo(**fc.args) do ứng dụng chạy
  - Bước 4: from_function_response kèm id=fc.id
  - Chế độ: AUTO, ANY, NONE, VALIDATED
  - Mã minh hoạ, chưa chạy
- Hình: MA — 8 dòng cuối của khối mã Python ở mục 3.3, chép nguyên văn từ dòng `fc = r.candidates[0].content.parts[0].function_call` đến `print(r.text)`, giữ chú thích `# bước 2`, `# bước 3`, `# bước 4`
- Ghi chú người nói: Cú pháp theo tài liệu Gemini [W120]; máy biên soạn không có khoá API nên đoạn này chưa chạy. Chế độ: AUTO mặc định, ANY buộc gọi hàm, NONE cấm gọi, VALIDATED ràng buộc theo schema, ít lời gọi sai dạng hơn AUTO [W120]. Gọi hàm tự động chỉ có ở SDK Python và không tách mô tả từng đối số từ docstring [W120]. Function Calling là cơ chế của từng nhà cung cấp; MCP chuẩn hoá ở tầng khác.
- Nguồn: [W120], [W102]

### S09 · K5 · VÍ DỤ 1: VIẾT LẠI MÔ TẢ TOOL KÉM
- Thông điệp: mô tả tool là một dạng prompt; viết theo mẫu năm phần.
- Chữ trên slide:
  - Tên: lookup order có dấu cách → tra_cuu_don_hang
  - Mô tả: nói làm gì, khi nào dùng, chỉ đọc
  - Tham số: ma_don dạng DH + 4 chữ số, có required
  - Mẫu năm phần: làm gì, khi nào, đọc/ghi, định dạng, tiên quyết
- Hình: MA — khối JSON "Đề" của Ví dụ 1, chép nguyên văn 2 dòng (`{"name": "lookup order", "description": "get order",` … `}}`)
- Ghi chú người nói: Mô hình chọn tool và điền đối số chỉ dựa trên tên, mô tả, schema [W120]. Đặc tả MCP thêm quy tắc tên 1–128 ký tự ASCII, chữ số, `_`, `-`, `.` [W121]. Mô tả dài tăng $d$ ở mọi lượt, nhưng vài chục token rẻ hơn một lời gọi sai làm thêm một lượt LLM (Ví dụ 4). Annotations như `readOnlyHint` phải bị client coi là không tin cậy nếu server không tin cậy [W121]. Hoạt động: sinh viên sửa một mô tả tool kém do giảng viên phát.
- Nguồn: [W120], [W121]; bài giảng Ví dụ 1

### S10 · K3 · MODEL CONTEXT PROTOCOL
- Thông điệp: ngăn phần 2.
- Chữ trên slide:
  - Tiêu đề: MODEL CONTEXT PROTOCOL
  - Phụ đề: Một chuẩn chung để cung cấp tool
- Hình: không
- Ghi chú người nói: Phần này gồm mục 3.5–3.6 và Ví dụ 2.
- Nguồn: bài giảng mục 3.5–3.6.

### S11 · K5 · MCP: HOST, CLIENT, SERVER
- Thông điệp: MCP là giao thức mở; host chứa client, server cung cấp tool; giao tiếp bằng JSON-RPC 2.0.
- Chữ trên slide:
  - Host: ứng dụng LLM, ví dụ trợ lý của đồ án
  - Client: bộ kết nối nằm trong host
  - Server: Resources, Prompts, Tools
  - Khám phá tools/list, gọi tools/call
  - Transport: stdio hoặc Streamable HTTP
- Hình: MA — thông điệp JSON `tools/call` ở mục 3.5, chép nguyên văn 2 dòng (`{"jsonrpc": "2.0", "id": 2, "method": "tools/call",` và dòng `"params"`)
- Ghi chú người nói: Định nghĩa MCP và ba vai trò theo đặc tả 2026-07-28 [W10]. Một MCP server tra cứu đơn hàng dùng được cho mọi host hỗ trợ MCP (nhận xét của bài). stdio: client khởi chạy server làm tiến trình con; Streamable HTTP: mỗi thông điệp là một HTTP POST; ngữ nghĩa giống nhau trên mọi transport [W122]. Bản 2026-07-28 không trạng thái, bỏ bắt tay `initialize` [W10][W122][W11]; đọc tài liệu trên mạng phải xem viết cho bản nào.
- Nguồn: [W10], [W11], [W121], [W122]

### S12 · K5 · LUỒNG THÔNG ĐIỆP MCP
- Thông điệp: tool ghi dữ liệu phải qua bước hỏi xác nhận người dùng.
- Chữ trên slide:
  - Khám phá trước, gọi sau
  - Tool ghi dữ liệu: host hỏi xác nhận
  - Kết quả về mô hình dạng ToolMessage
  - Host phải có đồng ý rõ ràng trước khi gọi tool
- Hình: SO-DO — khối mermaid sequenceDiagram thứ hai ở mục 3.5: bốn bên "Người dùng", "Host - agent có MCP client", "LLM", "MCP server cskh-demo"; ghi chú "Khám phá - qua stdio hoặc Streamable HTTP"; mũi tên theo thứ tự: "tools/list", "danh sách tool", "Đơn DH1001 bao giờ tới?", "câu hỏi + mô tả tool", "tool call tra_cuu_don_hang với ma_don"; khung opt "tool ghi dữ liệu" gồm "hỏi xác nhận", "đồng ý hoặc từ chối"; tiếp theo "tools/call với name, arguments", "content, structuredContent hoặc isError true", "kết quả tool dạng ToolMessage", "câu trả lời cuối", "trả lời"
- Ghi chú người nói: Tool trong MCP do mô hình điều khiển, nhưng nên luôn có con người trong vòng lặp với khả năng từ chối lời gọi tool [W121]. Tool đại diện cho việc thực thi mã tuỳ ý; server phải kiểm đầu vào, kiểm soát truy cập; client nên hỏi xác nhận, đặt timeout, ghi log [W10][W121]. Ví dụ 2 chạy phần host–server, Ví dụ 4 chạy cả vòng trừ bước xác nhận.
- Nguồn: [W10], [W121]

### S13 · K5 · SDK PYTHON V2 THAY CHO V1
- Thông điệp: mã MCP v1 trên mạng không chạy với SDK v2.
- Chữ trên slide:
  - Cài: pip install "mcp[cli]", cần Python ≥ 3.11
  - Server tối thiểu: MCPServer và @mcp.tool()
  - Kiểm thử tương tác: mcp dev server.py
- Hình: BANG — bảng 4 hàng ở mục 3.6 (v1 (mã cũ trên mạng) | v2), chép nguyên văn, bỏ mã trích dẫn trong tiêu đề cột, ghi nguồn dưới bảng
- Ghi chú người nói: Theo README và "What's new in v2" của SDK [W123][W124]. Quan sát trên `mcp` 2.3.0: SDK sinh `inputSchema` từ gợi ý kiểu và `Field(description=...)`, sinh `outputSchema` khi kiểu trả về cụ thể; muốn thông điệp lỗi đến được mô hình phải ném `ToolError`, còn `ValueError` chỉ cho mô hình câu chung "Error executing tool ..." [W124]. Câu ôn tập 6 dùng bảng này.
- Nguồn: [W123], [W124]

### S14 · K5 · VÍ DỤ 2: MCP SERVER MẪU
- Thông điệp: một tool MCP gồm schema có mô tả, kiểu trả về cụ thể, annotations và lỗi bằng `ToolError`.
- Chữ trên slide:
  - Field(description=...) sinh inputSchema
  - Kiểu trả về DonHang sinh outputSchema
  - read_only_hint=True: tool chỉ đọc
  - strip().upper(): server tự chuẩn hoá, không tin mô hình
- Hình: MA — 10 dòng của hàm tool trong `server_cskh.py` (Ví dụ 2), chép nguyên văn từ `@mcp.tool(annotations=ToolAnnotations(read_only_hint=True))` đến `return DonHang(ma_don=ma, **DON_HANG[ma])`
- Ghi chú người nói: Đây cũng là mã khởi đầu của lab. Dữ liệu đơn hàng là giả lập. Phần (b) của chương trình thử gọi cùng server qua stdio mà không đổi mã tool [W122]; `args=["server_cskh.py"]` là đường dẫn tương đối nên phải chạy từ thư mục chứa server.
- Nguồn: [W121], [W122], [W123], [W124]; bài giảng Ví dụ 2

### S15 · K5 · VÍ DỤ 2: HAI LOẠI LỖI
- Thông điệp: lỗi thực thi (`isError`) quay về mô hình để tự sửa; lỗi giao thức thì mô hình khó tự sửa.
- Chữ trên slide:
  - Lỗi thực thi: isError true, mô hình tự sửa
  - Lỗi giao thức: JSON-RPC error, ví dụ -32602
  - Mã sai, thiếu đối số: lỗi thực thi
  - Tool không tồn tại: SDK 2.3.0 trả isError
  - Client nên xử lý cả hai dạng
- Hình: MA — 4 dòng kết quả của Ví dụ 2, chép nguyên văn: dòng `{'ma_don': 'dh1001'} -> isError: False | ...`, dòng `{'ma_don': 'DH9999'} -> isError: True | ...`, dòng `{} -> isError: True | ...`, dòng `tool không tồn tại -> isError: True | Unknown tool: xoa_don_hang`; dòng dài để tự xuống dòng trong hộp, không sửa chữ
- Ghi chú người nói: Đặc tả xếp tool không tồn tại vào lỗi giao thức [W121], còn SDK 2.3.0 trả kết quả `isError: True` (quan sát của bài, mục 3.6). Cho lớp làm câu ôn tập 5: phân loại ba kết quả `isError: True`. `dh1001` vẫn tra được nhờ chuẩn hoá phía server.
- Nguồn: [W121], [W124]; bài giảng Ví dụ 2

### S16 · K3 · ĐÁNH GIÁ AGENT VÀ HANDOFF
- Thông điệp: ngăn phần 3.
- Chữ trên slide:
  - Tiêu đề: ĐÁNH GIÁ AGENT VÀ HANDOFF
  - Phụ đề: Nhìn cả đường đi, không chỉ câu trả lời
- Hình: không
- Ghi chú người nói: Phần này gồm Ví dụ 4, mục 3.7 (hỏi đáp 15 phút, sinh viên đã đọc trước), Ví dụ 5 và mục 3.8.
- Nguồn: bài giảng mục 3.7–3.8.

### S17 · K5 · VÍ DỤ 4: QUỸ ĐẠO CỦA AGENT
- Thông điệp: agent trả lời đúng nhưng thừa một lời gọi; quỹ đạo cho thấy điều câu trả lời che đi.
- Chữ trên slide:
  - Lần đầu gọi sai mã DH101, lỗi quay về mô hình
  - K = 3, N_LLM = 4; tối thiểu K = 2
  - strict, unordered trượt vì thừa một lời gọi
  - Kịch bản soạn sẵn: kiểm cơ chế, không đo mô hình
- Hình: MA — 6 dòng cuối của kết quả Ví dụ 4, chép nguyên văn từ dòng `Quỹ đạo: ['tra_cuu_don_hang', 'tra_cuu_don_hang', 'tao_phieu_ho_tro'] | tool lỗi: 1 | lượt gọi LLM: 4` đến `Hiệu suất bước = 2/3 = 0.667`
- Ghi chú người nói: Hai tool MCP được bọc thành `StructuredTool` bằng bộ chuyển đổi khoảng 10 dòng rồi đưa vào `create_agent`; mô hình giả lập phát tool call định sẵn [W102]. MCP chỉ là nguồn cung tool, vòng lặp agent không đổi; LangChain còn có `langchain.mcp` (beta) [W128]. Nếu khách chỉ hỏi trạng thái mà agent tự tạo phiếu thì `superset` vẫn đạt nhưng vi phạm nguyên tắc xác nhận, cần evaluator riêng cho hành động ghi [W120][W121]. Cho lớp làm câu ôn tập 7.
- Nguồn: [W102], [W121], [W127], [W128]; bài giảng Ví dụ 4

### S18 · K2 · BỐN CHẾ ĐỘ KHỚP QUỸ ĐẠO
- Thông điệp: chọn chế độ khớp theo quy định nghiệp vụ.
- Chữ trên slide:
  - Mô tả: So quỹ đạo tool call với tham chiếu [tra_cuu_don_hang, tao_phieu_ho_tro]
  - Thẻ 1 (Navy): strict: cùng lời gọi, cùng thứ tự
  - Thẻ 2 (Gold): unordered: cùng lời gọi, thứ tự tuỳ ý
  - Thẻ 3 (Crimson): subset: không gọi tool ngoài tham chiếu
  - Thẻ 4 (Navy): superset: gọi ít nhất các tool tham chiếu
- Hình: không (thẻ chỉ có chữ, bỏ ảnh của thẻ mẫu)
- Ghi chú người nói: Trajectory match là cách xác định, nhanh, không tốn phí; gói `agentevals` có `create_trajectory_match_evaluator` và so cả đối số; còn cách LLM-as-judge cho quỹ đạo không bắt buộc tham chiếu [W127]. Quy trình bắt buộc "tra cứu trước, tạo phiếu sau" cần `strict`; chỉ cần "không gọi tool ngoài danh sách" thì `subset` là kiểm tra an toàn tối thiểu.
- Nguồn: [W127]

### S19 · K5 · ORCHESTRATION VÀ HANDOFF
- Thông điệp: chỉ dùng nhiều tác tử khi một agent không đủ; handoff chuyển sang tác tử khác hoặc sang người.
- Chữ trên slide:
  - Năm mẫu: Subagents, Handoffs, Skills, Router, Custom workflow
  - Một agent với tool, prompt phù hợp thường đủ
  - Handoff: sang agent chuyên biệt hoặc sang nhân viên
  - Chuyển sang người khi độ tin cậy xuống thấp
  - Mức khái niệm, không có lab bắt buộc
- Hình: không
- Ghi chú người nói: Định nghĩa Orchestration và Handoff theo giáo trình [S01, Chương 4, Module 4.2]. Ba lý do dùng nhiều tác tử: quản lý ngữ cảnh, phát triển phân tán, song song hoá; trong ví dụ một bước subagents cần 4 lượt gọi mô hình, ba mẫu còn lại 3 lượt [W125]. Mẫu handoffs đổi system prompt và tập tool theo biến trạng thái; tool chuyển giao phải kèm `ToolMessage` khớp `tool_call_id` [W126]. Thảo luận câu ôn tập 8 (phút 66–81).
- Nguồn: [S01, Chương 4, Module 4.2], [W125], [W126]

### S20 · K5 · NGƯỠNG HANDOFF SANG NGƯỜI
- Thông điệp: chọn ngưỡng τ bằng chi phí chuyển người và chi phí trả lời sai.
- Chữ trên slide:
  - Chuyển cho nhân viên khi c < τ
  - Tăng τ: chuyển nhiều hơn, sai đến khách ít hơn
  - Nguồn của c phải được kiểm trên bộ Evals
- Hình: CONG-THUC — công thức ở mục 3.7, chép nguyên văn: `\text{CP}(\tau) = C_h \cdot N_h(\tau) + C_e \cdot N_e(\tau)`
- Ghi chú người nói: Mô hình chi phí do bài đặt ra. $N_h$ là số hội thoại chuyển cho người, $N_e$ là số hội thoại agent tự trả lời nhưng sai, $C_h$, $C_e$ là chi phí tương ứng. Nguồn của $c$ do nhóm chọn (điểm truy xuất ở tuần 11, điểm LLM judge ở tuần 12). Yêu cầu 3 của đề đồ án S01 là chuyển giao sang nhân viên khi độ tin cậy thấp [S01, Chương 4, Bài thực hành Chương 4].
- Nguồn: [S01, Chương 4, Module 4.2], [S01, Chương 4, Bài thực hành Chương 4]

### S21 · K5 · VÍ DỤ 5: CHỌN NGƯỠNG HANDOFF
- Thông điệp: phải xét mọi khoảng giữa hai giá trị c liên tiếp; ngưỡng tối ưu phụ thuộc tỉ lệ C_e/C_h.
- Chữ trên slide:
  - 10 hội thoại giả lập, chuyển khi c < τ
  - C_e = 5: tối ưu (0,82; 0,88], chuyển 70%
  - C_e = 2: tối ưu (0,62; 0,70], chuyển 40%
  - Đặt τ giữa khoảng, ví dụ 0,66
- Hình: BANG — 5 hàng của bảng Bước 3 Ví dụ 5 (các khoảng $(0{,}55; 0{,}62]$, $(0{,}62; 0{,}70]$, $(0{,}70; 0{,}77]$, $(0{,}82; 0{,}88]$, $(0{,}88; 0{,}91]$), 4 cột: Khoảng của τ | N_h | CP (C_e = 5) | CP (C_e = 2); chép nguyên văn số, viết công thức LaTeX trong ô thành chữ thường (ví dụ "(0,62; 0,70]"), giữ in đậm ở hai ô tối ưu (6 và 7); ghi "dữ liệu giả lập" dưới bảng
- Ghi chú người nói: Chỉ thử vài ngưỡng tròn (0,5; 0,6; 0,8) sẽ bỏ sót khoảng $(0{,}62; 0{,}70]$. Ngưỡng tối ưu là quyết định kinh doanh, không phải kỹ thuật. Giới hạn: 10 hội thoại quá ít; ngưỡng chọn trên chính dữ liệu đánh giá nên lạc quan; $c$ chưa tách bạch đúng/sai (hội thoại 4 sai nhưng $c = 0{,}82$). Cho nhóm làm câu ôn tập 9 (ràng buộc chuyển tối đa 40%). Mô hình chi phí là của bài; cơ chế handoff do giáo trình yêu cầu [S01, Chương 4, Module 4.2].
- Nguồn: bài giảng Ví dụ 5; [S01, Chương 4, Module 4.2]

### S22 · K5 · BỘ CHỈ SỐ ĐÁNH GIÁ AGENT
- Thông điệp: đánh giá agent theo kết quả, tool, đối số, số bước, an toàn và vận hành.
- Chữ trên slide:
  - Kết quả: câu trả lời và trạng thái hệ thống
  - Chọn tool: tỷ lệ khớp quỹ đạo; đối số: tỷ lệ isError
  - Hiệu suất: N_LLM so với tối thiểu
  - An toàn: hành động ghi có xác nhận, handoff đúng
  - Vận hành: độ trễ p50/p95, chi phí token
- Hình: không
- Ghi chú người nói: Bộ chỉ số là tổng hợp của bài; evaluator và kiểm thử hồi quy theo [W116], khớp quỹ đạo theo [W127], lỗi đối số theo [W121]. Eval cho agent xem quỹ đạo thực thi để bắt lỗi hồi quy khi đổi prompt, tool hay mô hình [W127]. Hoạt động: mỗi nhóm liệt kê 3 ca kiểm thử quỹ đạo cho đề tài.
- Nguồn: [W116], [W121], [W127]

### S23 · K5 · NHỮNG HIỂU LẦM THƯỜNG GẶP
- Thông điệp: ba hiểu lầm hay gặp về Function Calling, MCP và annotations.
- Chữ trên slide:
  - Mô hình không tự chạy hàm
  - MCP không thay Function Calling
  - readOnlyHint chỉ là gợi ý
- Hình: BANG — 3 hàng của bảng mục 5 (hàng 1 "Với Function Calling, mô hình tự chạy hàm", hàng 4 "MCP thay thế Function Calling", hàng 7 "`readOnlyHint` của server bảo đảm tool an toàn"), 2 cột Hiểu lầm | Thực tế, chép nguyên văn, bỏ cột "Cách nhận biết"
- Ghi chú người nói: Các hàng còn lại nói miệng: trả kết quả thiếu `id`; càng nhiều tool càng mạnh; chép mã `FastMCP` từ blog cũ; ném `ValueError` thay `ToolError`; chỉ nhìn câu trả lời mà không nhìn quỹ đạo [W120][W124][W127].
- Nguồn: [W10], [W120], [W121]

### S24 · K5 · TÓM TẮT
- Thông điệp: 5 ý cần nhớ.
- Chữ trên slide:
  - Agent gọi công cụ trong vòng lặp; N_LLM = K + 1
  - Function Calling: ứng dụng thực thi, trả kết quả kèm id
  - Mô tả tool là prompt; annotations không tin cậy
  - MCP: host, client, server; tools/list, tools/call; SDK v2
  - Đánh giá bằng quỹ đạo; handoff khi c < τ
- Hình: không
- Ghi chú người nói: Theo mục 6 bài giảng. Nhắc mốc đồ án 2: nộp video demo RAG + Agent dài 3 phút ngoài giờ, không báo cáo trên lớp; tự học tích hợp ≥2 tool vào đồ án.
- Nguồn: [S01, Chương 4, Module 4.2], [W102], [W120], [W121], [W124], [W127]

### S25 · K5 · KIỂM TRA NHANH
- Thông điệp: 3 câu hỏi không chấm điểm.
- Chữ trên slide:
  - 1. Kiểm quyền, xác nhận đặt ở bước nào của Function Calling?
  - 2. Phân loại ba kết quả isError: True của Ví dụ 2
  - 3. Quỹ đạo [tra, tạo phiếu, tra]: kết quả bốn chế độ?
- Hình: không
- Ghi chú người nói: Câu 2, 5, 7 ở mục 7 bài giảng; đáp án gợi ý trong bài giảng dành cho giảng viên, không chiếu.
- Nguồn: bài giảng mục 7.

### S26 · K3 · THỰC HÀNH
- Thông điệp: chuyển sang buổi TH.
- Chữ trên slide:
  - Tiêu đề: THỰC HÀNH
  - Phụ đề: LAB-13 · MCP server nhỏ và gọi từ agent
- Hình: không
- Ghi chú người nói: Buổi TH 100 phút theo đề cương tuần 13: server mẫu chạy sẵn, sinh viên thêm 1 tool. Ví dụ 3 (tool ghi `tao_phieu_ho_tro`) dùng làm mẫu ở buổi này.
- Nguồn: bài giảng mục 3.9 và mục 9; lab-13/README.md.

### S27 · K5 · LAB-13: MCP SERVER VÀ VÒNG LẶP AGENT
- Thông điệp: lab gồm thêm tool, tự viết vòng lặp agent, đánh giá quỹ đạo và ngưỡng handoff.
- Chữ trên slide:
  - Thêm tool chỉ đọc kiem_tra_doi_tra vào server mẫu
  - Tự viết vòng lặp agent, hỏi xác nhận trước tool ghi
  - So khớp quỹ đạo, chọn ngưỡng handoff theo chi phí
  - 33 test bắt buộc, báo cáo bao-cao.md câu 1–5
  - Nộp server_cskh.py, lab13.py, bao-cao.md
- Hình: không
- Ghi chú người nói: Ghim `mcp>=2.3,<3`; phần chấm tự động chạy ngoại tuyến, không cần khoá API. Tự kiểm bằng `LAB_TARGET=starter python -m pytest tests/test_lab13.py -q`. Không đưa lời giải lên slide. Cách nộp và hạn nộp: README ghi cần giảng viên xác nhận, chưa có nguồn. Phiên bản Python của phòng máy cũng chưa được xác nhận.
- Nguồn: lab-13/README.md mục 1, 2, 3, 5

### S28 · K6 · CẢM ƠN
- Thông điệp: kết thúc.
- Chữ trên slide: dùng nguyên slide cảm ơn của mẫu.
- Hình: không
- Ghi chú người nói: Nhắc chuẩn bị tuần 14 (Guardrails, OWASP, Docker): đọc Module 4.2–4.3 của S01 và trang tổng OWASP 2026; nộp video mốc đồ án 2.
- Nguồn: không.
