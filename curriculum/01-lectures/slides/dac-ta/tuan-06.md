---
tuan: 6
bai_giang: curriculum/01-lectures/tuan-06.md
lab: curriculum/02-labs/lab-06/README.md
clo: [CLO3]
so_slide: 28
tep_xuat: exports/slides/AI401_Tuan06_Prompt-Engineering-va-JSON.pptx
---

# Đặc tả slide tuần 6 — Prompt Engineering và đầu ra có cấu trúc

Đọc `_QUY-UOC-CHUNG.md` trước. Buổi LT 100 phút + phần mở đầu TH (LAB-06).

### S01 · K1 · PROMPT ENGINEERING VÀ ĐẦU RA JSON
- Thông điệp: mở đầu tuần 6.
- Chữ trên slide:
  - Tiêu đề: PROMPT ENGINEERING VÀ ĐẦU RA JSON
  - Phụ đề: Lập trình AI · Tuần 6 · Khoa Hàng không và Công nghệ ứng dụng
- Hình: không (dùng nền bìa của mẫu)
- Ghi chú người nói: Tuần 5 đã giải thích LLM đọc văn bản qua token, embedding, self-attention và được alignment để tuân theo chỉ dẫn. Tuần này không đổi trọng số mô hình: học cách điều khiển đầu ra bằng prompt, xâu chuỗi prompt, ép đầu ra về JSON và kiểm tra JSON bằng Python. Tuần 7 dạy phần còn lại của CLO3 là tham số giải mã.
- Nguồn: bài giảng, phần ghi chú đầu bài.

### S02 · K5 · MỤC TIÊU BÀI HỌC
- Thông điệp: sau buổi học làm được 5 việc, đều thuộc CLO3.
- Chữ trên slide:
  - Viết prompt đủ 4 thành phần, thêm few-shot (CLO3)
  - Giải thích CoT, ToT, ReAct; viết prompt CoT tách đáp án (CLO3)
  - Thiết kế chuỗi 3 prompt có vòng phản hồi (CLO3)
  - Kiểm tra JSON ba tầng: cú pháp, schema, nghiệp vụ (CLO3)
  - Gọi LLM bằng SDK google-genai (CLO3)
- Hình: không
- Ghi chú người nói: Sáu mục tiêu của bài giảng được gộp thành 5 dòng: mục 4 thành phần và mục zero-shot/few-shot gộp vào dòng đầu. ToT và ReAct chỉ ở mức Bloom 2 (giải thích ý tưởng), các mục còn lại ở mức Bloom 3 [S01, Chương 2, Module 2.3][W45][W48][W49][W50].
- Nguồn: bài giảng mục 1.

### S03 · K4 · VÌ SAO CHATBOT TRẢ LỜI LẠC ĐỀ?
- Thông điệp: câu hỏi mở đầu.
- Chữ trên slide:
  - Tiêu đề: VÌ SAO CHATBOT TRẢ LỜI LẠC ĐỀ?
  - Mô tả: Mô hình đã alignment vẫn cần chỉ dẫn rõ
- Hình: ảnh nền có sẵn của mẫu
- Ghi chú người nói: Mời sinh viên kể một lần nhận câu trả lời "lạc đề" từ chatbot và đoán nguyên nhân. Nêu bài toán phản ánh khách hàng của cửa hàng điện máy (giả lập) sẽ dùng xuyên suốt buổi học; quay lại câu hỏi này sau slide S06.
- Nguồn: bài giảng mục 9, buổi LT phút 0–5.

### S04 · K3 · PROMPT CHUẨN MỰC
- Thông điệp: ngăn phần 1.
- Chữ trên slide:
  - Tiêu đề: PROMPT CHUẨN MỰC
  - Phụ đề: 4 thành phần, zero-shot và few-shot
- Hình: không
- Ghi chú người nói: Chuyển sang cấu trúc của một prompt.
- Nguồn: bài giảng mục 3.1–3.2.

### S05 · K5 · BỐN THÀNH PHẦN CỦA PROMPT
- Thông điệp: prompt chuẩn trả lời được 4 câu hỏi tự kiểm tra.
- Chữ trên slide:
  - Mục tiêu, Ngữ cảnh và Vai trò
  - Dữ liệu đầu vào, Định dạng đầu ra
  - Bắt đầu đơn giản, ràng buộc rõ ràng
  - Ưu tiên câu khẳng định thay vì phủ định
- Hình: BANG — bảng 4 hàng ở mục 3.1 (Thành phần [S01] | Tên tương ứng trong [W45] | Câu hỏi tự kiểm tra), chép nguyên văn, ghi nguồn dưới bảng
- Ghi chú người nói: Đọc định nghĩa của giáo trình: Mục tiêu, Ngữ cảnh & Vai trò, Dữ liệu đầu vào, Định dạng đầu ra [S01, Chương 2, Module 2.3]. Tài liệu Gemini API dùng tên khác nhưng tương ứng, và khuyên đặt persona, ràng buộc hành vi, yêu cầu định dạng vào system instruction [W45]. Thiếu "Định dạng đầu ra" thì mô hình trả lời văn xuôi, mã Python không trích được trường cần thiết.
- Nguồn: [S01, Chương 2, Module 2.3], [W45]

### S06 · K5 · VIẾT LẠI MỘT PROMPT THIẾU
- Thông điệp: Ví dụ 1 — biến một câu nhờ vả mơ hồ thành prompt đủ 4 thành phần.
- Chữ trên slide:
  - Gốc: "Đọc cái này rồi cho tôi biết khách bực chuyện gì"
  - Thiếu vai trò, dữ liệu không có ranh giới
  - "Đừng viết dài" là ràng buộc phủ định
  - Thẻ <phan_anh> tách dữ liệu khỏi chỉ dẫn
- Hình: MA — prompt viết lại ở Ví dụ 1 bước 2, chép nguyên văn 8 dòng (từ `[Vai trò & ngữ cảnh] Bạn là nhân viên...` đến `muc_do (số nguyên 1 đến 3), can_goi_lai (true hoặc false).`)
- Ghi chú người nói: Cho sinh viên làm theo cặp: chỉ ra thành phần thiếu trong prompt gốc, rồi tự viết phần Định dạng đầu ra trước khi chiếu đáp án. Mỗi dòng của prompt mới trả lời một câu hỏi tự kiểm tra ở bảng S05 [S01, Chương 2, Module 2.3][W45]. Quay lại câu hỏi S03: phần lớn câu trả lời "lạc đề" do thiếu ngữ cảnh hoặc định dạng.
- Nguồn: bài giảng Ví dụ 1; [S01, Chương 2, Module 2.3], [W45]

### S07 · K5 · ZERO-SHOT VÀ FEW-SHOT
- Thông điệp: few-shot là vài ví dụ đầu vào – đầu ra; ít, nhất quán, đa dạng.
- Chữ trên slide:
  - Zero-shot: không có ví dụ
  - Few-shot: vài cặp ví dụ đầu vào, đầu ra
  - Định dạng các ví dụ phải nhất quán
  - Quá nhiều ví dụ: mô hình overfit theo ví dụ
  - Ví dụ đa dạng, bọc trong thẻ <example>
- Hình: MA — hai ví dụ few-shot ở Ví dụ 1 bước 3, chép nguyên văn 8 dòng (từ `<example>` đầu đến `</example>` cuối)
- Ghi chú người nói: Định nghĩa của giáo trình và của Gemini API [S01, Chương 2, Module 2.3][W45]. Gemini API khuyên luôn đưa ví dụ few-shot và giữ định dạng nhất quán [W45]; tài liệu Anthropic gợi ý 3–5 ví dụ, đa dạng, bọc trong thẻ [W53]. Hai nhà cung cấp không đưa cùng một con số, nên số ví dụ tối ưu phải thử và đo. Hai ví dụ trên cùng định dạng nhưng khác nhãn; nếu mọi ví dụ đều là `giao_hang`, mô hình có thể overfit theo ví dụ.
- Nguồn: [S01, Chương 2, Module 2.3], [W45], [W53]

### S08 · K3 · CÁC MẪU TƯ DUY
- Thông điệp: ngăn phần 2.
- Chữ trên slide:
  - Tiêu đề: CÁC MẪU TƯ DUY
  - Phụ đề: Chain-of-Thought, Tree of Thoughts, ReAct
- Hình: không
- Ghi chú người nói: Giáo trình xếp ba kỹ thuật này vào nhóm mẫu thiết kế tư duy (Generative AI Design Patterns) [S01, Chương 2, Module 2.3]. ToT và ReAct chỉ dạy ở mức khái niệm.
- Nguồn: bài giảng mục 3.3.

### S09 · K5 · CHAIN-OF-THOUGHT (COT)
- Thông điệp: CoT yêu cầu trình bày bước suy luận trung gian trước khi chốt kết quả.
- Chữ trên slide:
  - Phân rã, trình bày từng bước trước khi chốt
  - Cải thiện bài toán số học, thường thức, ký hiệu
  - Tách đáp án cuối vào thẻ <answer>
  - Mô hình có thinking: thử trước khi chọn CoT
- Hình: không
- Ghi chú người nói: Bài báo gốc của Wei và cộng sự: sinh chuỗi bước suy luận trung gian cải thiện rõ khả năng giải bài toán phức tạp, ở các mô hình đủ lớn khi prompt có vài ví dụ kèm lời giải từng bước [W48]. Anthropic gợi ý đặt đáp án cuối trong thẻ `<answer>` để chương trình trích ra [W53]. Lưu ý cập nhật: Gemini 2.5 và 3 tự sinh nội dung thinking [W45]; với mô hình có thinking, yêu cầu ngắn kiểu "suy nghĩ kỹ" thường tốt hơn kế hoạch từng bước viết tay [W53].
- Nguồn: [S01, Chương 2, Module 2.3], [W45], [W48], [W53]

### S10 · K5 · TREE OF THOUGHTS (TOT)
- Thông điệp: ToT xét nhiều nhánh suy luận, tự đánh giá, có thể quay lui.
- Chữ trên slide:
  - Đánh giá nhiều nhánh giải pháp trước khi chốt
  - Tổng quát hoá CoT: nhìn trước, quay lui
  - Game of 24: CoT 4%, ToT 74% với GPT-4
- Hình: BIEU-DO — biểu đồ cột 2 cột "CoT" = 4 và "ToT" = 74, trục tung "% số bài giải được (Game of 24, GPT-4)", số liệu lấy từ mục 3.3; ghi nguồn [W49] dưới biểu đồ
- Ghi chú người nói: Định nghĩa của giáo trình [S01, Chương 2, Module 2.3]. Bài báo gốc mô tả ToT là sự tổng quát hoá CoT: mô hình xét nhiều hướng suy luận làm bước trung gian, tự đánh giá lựa chọn, có thể nhìn trước hoặc quay lui [W49]. Hai con số 4% và 74% là kết quả báo cáo trong bài báo, chỉ cho bài toán Game of 24. Tuần này chỉ dạy ToT ở mức khái niệm.
- Nguồn: [S01, Chương 2, Module 2.3], [W49]

### S11 · K5 · REACT: SUY NGHĨ, HÀNH ĐỘNG, QUAN SÁT
- Thông điệp: ReAct xen kẽ suy nghĩ với hành động gọi công cụ bên ngoài.
- Chữ trên slide:
  - Kết hợp lập luận với truy xuất bên ngoài
  - search[entity], lookup[string], finish[answer]
  - Cài đặt bằng Function Calling, MCP: Tuần 13
- Hình: SO-DO — khối mermaid ở mục 3.3: "Thought: suy nghĩ" → "Action: gọi công cụ, ví dụ search" → "Observation: kết quả trả về" → quay lại "Thought: suy nghĩ"; "Thought: suy nghĩ" → "finish: đáp án cuối", chép nhãn nguyên văn
- Ghi chú người nói: Trong bài báo gốc, mô hình sinh xen kẽ các bước thought-action-observation [W50, mục 3.2]. Với bài toán hỏi đáp, `search[entity]` trả 5 câu đầu của trang Wikipedia hoặc gợi ý 5 thực thể gần đúng, `lookup[string]` trả câu tiếp theo chứa chuỗi như Ctrl+F, `finish[answer]` kết thúc với đáp án [W50, mục 3.1]. ReAct là cách tổ chức prompt trên mô hình có sẵn, không phải một mô hình mới. Cho sinh viên giải thích bằng lời vòng ReAct trên sơ đồ.
- Nguồn: [S01, Chương 2, Module 2.3], [W50]

### S12 · K5 · COT CÓ ĐÁP ÁN TÁCH RIÊNG
- Thông điệp: Ví dụ 4 — phần suy luận cho người kiểm tra, thẻ <answer> cho mã đọc.
- Chữ trên slide:
  - 3 thùng × 24 chai, bán 15, nhập 2 lốc × 12
  - Prompt: giải từng bước, đáp án trong <answer>
  - Tự tính lại: 72 − 15 + 24 = 81
  - Không tìm thấy thẻ: đưa vào vòng phản hồi
- Hình: MA — 3 dòng mã ở Ví dụ 4 bước 4, chép nguyên văn (`import re`, `m = re.search(...)`, `dap_an = int(m.group(1)) if m else None ...`)
- Ghi chú người nói: Số liệu giả lập. Prompt zero-shot chỉ hỏi "Còn bao nhiêu chai?" có thể trả một con số không kèm lời giải, khó kiểm tra. Prompt CoT theo gợi ý của [W53], có thể thêm một ví dụ mẫu kèm lời giải từng bước như bài báo CoT [W48]. Đầu ra minh hoạ trong bài giảng là giả lập, không phải kết quả gọi mô hình thật. Cho sinh viên tự tính lại trước khi chiếu dòng thứ ba.
- Nguồn: bài giảng Ví dụ 4; [W48], [W53]

### S13 · K3 · PROMPT CHAINING
- Thông điệp: ngăn phần 3.
- Chữ trên slide:
  - Tiêu đề: PROMPT CHAINING
  - Phụ đề: Nối nhiều prompt, kèm vòng phản hồi
- Hình: không
- Ghi chú người nói: Chuyển sang xâu chuỗi tác vụ.
- Nguồn: bài giảng mục 3.4.

### S14 · K5 · CHUỖI PROMPT CÓ VÒNG PHẢN HỒI
- Thông điệp: đầu ra bước trước là đầu vào bước sau; Python kiểm tra trước khi ghi.
- Chữ trên slide:
  - Đầu ra prompt trước làm đầu vào prompt sau
  - Mỗi bước một lời gọi: ghi log, kiểm tra, rẽ nhánh
  - Self-correction: nháp, rà soát, sửa
  - Hết lượt thử: chuyển người xử lý
- Hình: SO-DO — khối mermaid thứ hai ở mục 3.4: "Phản ánh khách hàng" → "Prompt 1: vai trò + CoT, liệt kê ý chính" → "Prompt 2: few-shot, gán nhãn vấn đề" → "Prompt 3: xuất JSON theo schema" → "Python kiểm tra JSON" (nút quyết định); nhánh "hợp lệ" → "Ghi vào hệ thống"; nhánh "lỗi, còn lượt" → "Đưa thông báo lỗi vào prompt 3" → quay lại Prompt 3; nhánh "hết lượt" → "Chuyển người xử lý", chép nhãn nguyên văn
- Ghi chú người nói: Giáo trình định nghĩa prompt chaining kèm vòng lặp phản hồi kiểm tra chất lượng [S01, Chương 2, Module 2.3]. Gemini API khuyên tách prompt nhiều chỉ dẫn thành mỗi prompt một chỉ dẫn, xâu chuỗi tuần tự hoặc tổng hợp kết quả song song [W45]. Anthropic nêu chaining tường minh hữu ích khi cần kiểm tra đầu ra trung gian; mẫu phổ biến nhất là self-correction [W53].
- Nguồn: [S01, Chương 2, Module 2.3], [W45], [W53]

### S15 · K5 · XÁC SUẤT CẢ CHUỖI THÀNH CÔNG
- Thông điệp: chuỗi càng dài càng cần kiểm tra tự động ở các điểm trung gian.
- Chữ trên slide:
  - Mô hình đơn giản hoá, giả định các bước độc lập
  - Thử lại k lần nâng xác suất của một bước
  - Chỉ là cận trên lạc quan
- Hình: CONG-THUC — hai công thức ở mục 3.4, chép nguyên văn: `P_{\text{chuỗi}} = \prod_{i=1}^{n} p_i` và `p_j^{(k)} = 1 - (1 - p_j)^{k}`
- Ghi chú người nói: Đây là mô hình do giảng viên đưa ra để định lượng, không phải kết quả đo và không có trong nguồn đã đăng ký, nên nói rõ với sinh viên. Giải thích ký hiệu theo đoạn "Trong đó": $n$ số bước, $p_i$ xác suất bước $i$ thành công, $k$ số lần thử tối đa. Giả định độc lập thường không đúng hoàn toàn, vì cùng một đầu vào khó có thể làm mô hình sai lặp lại. Cho sinh viên tính nhanh câu hỏi ôn tập 7 phần thứ nhất ($0{,}9^4 = 0{,}6561$).
- Nguồn: bài giảng mục 3.4 (mô hình đơn giản hoá của giảng viên).

### S16 · K3 · ĐẦU RA JSON VÀ KIỂM TRA
- Thông điệp: ngăn phần 4.
- Chữ trên slide:
  - Tiêu đề: ĐẦU RA JSON VÀ KIỂM TRA
  - Phụ đề: Structured output, ba tầng kiểm tra, google-genai
- Hình: không
- Ghi chú người nói: Giáo trình yêu cầu đầu ra JSON hợp lệ 100%, parse được bằng Python không lỗi cú pháp, và nội dung trung thực với tài liệu gốc [S01, Chương 2, Bài thực hành Chương 2].
- Nguồn: bài giảng mục 3.5–3.6.

### S17 · K5 · HAI CÁCH ÉP LLM TRẢ JSON
- Thông điệp: structured output bảo đảm cú pháp, không bảo đảm ngữ nghĩa.
- Chữ trên slide:
  - Cách 1: mô tả JSON ngay trong prompt
  - Cách 2: structured output theo schema
  - Schema sinh từ lớp Pydantic: model_json_schema()
  - Vẫn phải kiểm tra giá trị trong mã ứng dụng
- Hình: MA — đoạn mã structured output ở mục 3.6, chép nguyên văn 9 dòng (từ `response = client.models.generate_content(` đến `phan_anh = PhanAnh.model_validate_json(response.text) ...`)
- Ghi chú người nói: Mô tả JSON trong prompt phù hợp với JSON đơn giản; với schema phức tạp, Gemini API khuyên dùng structured output [W45]. Đặt `response_mime_type` là `application/json` và truyền schema; đọc lại bằng `model_validate_json()` [W43]. Tính năng chỉ hỗ trợ tập con JSON Schema: `minLength`, `maxLength` bị máy chủ bỏ qua, còn `minItems`, `maxItems` được ép [W44].
- Nguồn: [W43], [W44], [W45]

### S18 · K5 · KIỂM TRA JSON BA TẦNG
- Thông điệp: cú pháp, schema, quy tắc nghiệp vụ; mỗi tầng bắt một loại lỗi.
- Chữ trên slide:
  - Tầng 1: json.loads
  - Tầng 2: Pydantic BaseModel
  - Tầng 3: lệnh if do lập trình viên viết
- Hình: BANG — bảng 3 hàng ở mục 3.5 (Tầng | Công cụ | Lỗi bắt được), chép nguyên văn, bỏ mã trích dẫn trong ô và ghi nguồn dưới bảng
- Ghi chú người nói: `json.JSONDecodeError` là lớp con của `ValueError`, có các thuộc tính `msg`, `pos`, `lineno`, `colno` [W51]. Pydantic báo `ValidationError` với mã như `missing`, `int_parsing`, `json_invalid` [W52]. Tầng 3 bắt giá trị hợp kiểu nhưng sai nghĩa, loại lỗi mà [W43] yêu cầu tự kiểm tra.
- Nguồn: [W43], [W51], [W52]

### S19 · K5 · BỐN ĐẦU RA GIẢ LẬP A, B, C, D
- Thông điệp: Ví dụ 2 — mỗi chuỗi rơi vào đúng một nhánh của hàm kiem_tra.
- Chữ trên slide:
  - B: bọc khối Markdown, lỗi ở dòng 1, cột 1
  - C: nhãn ngoài tập, "cao" không phải số nguyên
  - D: đúng schema nhưng muc_do = 5 ngoài 1..3
- Hình: MA — kết quả chạy của Ví dụ 2, chép nguyên văn 4 dòng (từ `A ('HOP_LE', ...` đến `D ('LOI_NGHIEP_VU', 'muc_do=5 ngoài 1..3')`)
- Ghi chú người nói: Cho sinh viên dự đoán nhánh của chuỗi A–D trước khi chiếu kết quả; demo hàm `kiem_tra` trên máy giảng viên. Đầu ra là giả lập. Mã `literal_error` ghi theo kết quả chạy, mã `int_parsing` theo [W52]. Tách riêng `json.loads` giúp thông báo lỗi rõ hơn khi đưa vào vòng phản hồi; nếu dùng `model_validate_json` thì chuỗi B báo mã `json_invalid` [W52].
- Nguồn: bài giảng Ví dụ 2; [W43], [W51], [W52]

### S20 · K5 · CHUỖI 3 PROMPT CHẠY VỚI MOCK_LLM
- Thông điệp: Ví dụ 3 — vòng phản hồi sửa được lỗi định dạng ở bước 3.
- Chữ trên slide:
  - B1 vai trò + CoT, B2 few-shot, B3 JSON
  - Lần 1 thiếu can_goi_lai, lần 2 hợp lệ
  - Không phản hồi: P = 0,8379; thử 3 lần: P ≈ 0,9301
  - Lỗi gán nhãn ở bước 1–2 vẫn lọt qua
- Hình: MA — vòng lặp thử lại trong hàm `chay_chuoi` ở Ví dụ 3, chép nguyên văn 12 dòng (từ `    loi_truoc = ""` đến `    raise RuntimeError("Hết lượt thử, chuyển người xử lý")`)
- Ghi chú người nói: `mock_llm` trả lời xác định theo tiền tố [B1]/[B2]/[B3], không gọi mạng, giống cách A2 dùng `mock_llm` cục bộ. Lần 1, Pydantic báo mã `missing` [W52]; thông báo lỗi được nối vào prompt B3, đúng vòng phản hồi [S01, Chương 2, Module 2.3]. Các xác suất $p_1 = 0{,}98$, $p_2 = 0{,}95$, $p_3 = 0{,}90$ là số liệu giả lập áp vào mô hình đơn giản hoá ở S15. Cho sinh viên chỉ ra prompt nào dùng vai trò, few-shot, CoT.
- Nguồn: bài giảng Ví dụ 3; [S01, Chương 2, Bài thực hành Chương 2], [W45], [W53]

### S21 · K5 · GỌI GEMINI BẰNG GOOGLE-GENAI
- Thông điệp: dùng SDK google-genai, khoá API trong biến môi trường, vai trò đặt bằng system_instruction.
- Chữ trên slide:
  - Cài: pip install -q -U google-genai
  - Khoá trong GEMINI_API_KEY, không viết vào mã
  - Một lượt: client.models.generate_content
  - Nhiều lượt: client.chats.create, chat.send_message
- Hình: MA — đoạn mã system_instruction ở mục 3.6, chép nguyên văn 11 dòng (từ `from google import genai` đến `print(response.text)`)
- Ghi chú người nói: Trang di trú khuyến nghị chuyển từ `google-generativeai` sang `google-genai` [W09]; các bước cài và gọi theo trang Getting started [W46]; `system_instruction` đặt trong `types.GenerateContentConfig` [W47]. Biến `MODEL` dùng để không gắn cứng phiên bản; tên mô hình và khoá API chốt cho lớp chưa có nguồn. Ba trang W43, W46, W47 mang nhãn "Legacy"; có chuyển sang Interactions API hay không do giảng viên quyết định [W44]. Theo [W47], temperature, top_p, top_k không còn tác dụng với Gemini 4 và 3.6+, nên Tuần 7 thực nghiệm trên mô hình mã nguồn mở.
- Nguồn: [W09], [W43], [W44], [W46], [W47]

### S22 · K5 · NHỮNG HIỂU LẦM THƯỜNG GẶP
- Thông điệp: bốn hiểu lầm hay gặp nhất về prompt và JSON.
- Chữ trên slide:
  - Prompt ngắn chưa chắc tốt
  - Structured output vẫn phải kiểm tra
  - Không viết khoá API vào notebook
- Hình: BANG — 4 hàng của bảng mục 5 (Hiểu lầm | Thực tế), chép nguyên văn, bỏ cột "Cách nhận biết": "Prompt càng ngắn càng tốt"; "Càng nhiều ví dụ few-shot càng tốt"; "Đã bật structured output thì không cần kiểm tra"; "Viết khoá API thẳng vào notebook cho tiện"
- Ghi chú người nói: Năm hàng còn lại nói miệng: ràng buộc phủ định, mọi ràng buộc JSON Schema đều được ép, `json.loads` lỗi thì mô hình "hỏng", CoT luôn cải thiện kết quả, ReAct là một mô hình mới. Nguồn từng hàng theo cột "Cách nhận biết" của bảng.
- Nguồn: [S01, Chương 2, Module 2.3], [W43], [W44], [W45], [W46], [W48], [W50], [W51], [W53]

### S23 · K5 · TÓM TẮT
- Thông điệp: 5 ý cần nhớ.
- Chữ trên slide:
  - Prompt đủ 4 thành phần, câu khẳng định
  - Few-shot: ít, nhất quán, đa dạng
  - CoT, ToT, ReAct; tách đáp án bằng thẻ
  - Chaining kèm vòng phản hồi kiểm tra
  - JSON kiểm tra ba tầng; khoá trong biến môi trường
- Hình: không
- Ghi chú người nói: Theo mục 6 bài giảng. Nhấn câu: structured output bảo đảm JSON đúng cú pháp theo schema nhưng không bảo đảm đúng nghĩa [W43].
- Nguồn: [S01, Chương 2, Module 2.3], [W43], [W45], [W46], [W53]

### S24 · K5 · KIỂM TRA NHANH
- Thông điệp: 3 câu hỏi không chấm điểm.
- Chữ trên slide:
  - 1. Nêu 4 thành phần của một prompt chuẩn
  - 2. Phân biệt zero-shot và few-shot
  - 3. Chuỗi 4 bước, mỗi bước p = 0,9: P cả chuỗi?
- Hình: không
- Ghi chú người nói: Câu 1, 3 và phần đầu câu 7 của mục 7. Giao câu 2 và câu 6 làm trước buổi thực hành theo kế hoạch lên lớp.
- Nguồn: bài giảng mục 7, mục 9.

### S25 · K3 · THỰC HÀNH
- Thông điệp: chuyển sang buổi TH.
- Chữ trên slide:
  - Tiêu đề: THỰC HÀNH
  - Phụ đề: LAB-06 Chuỗi 3 prompt trích xuất JSON
- Hình: không
- Ghi chú người nói: Buổi TH 100 phút, làm theo cặp. Không cần khoá API, không cần Internet: mọi hàm gọi mô hình nhận tham số `llm`, khi làm bài truyền `mock_llm`.
- Nguồn: bài giảng mục 9; lab-06/README.md.

### S26 · K5 · LAB-06: BỐI CẢNH VÀ NHIỆM VỤ
- Thông điệp: biến email tuyển sinh giả lập thành JSON đã kiểm tra.
- Chữ trên slide:
  - 10 email hỏi đáp tuyển sinh giả lập
  - NV1: lớp YeuCauTuyenSinh và kiem_tra_json
  - NV2: build_prompt, format_examples, VI_DU_B2
  - NV3: thử lại, chạy chuỗi, thống kê lô
  - NV4 tuỳ chọn; gọi Gemini thật không chấm
- Hình: không
- Ghi chú người nói: Phần bắt buộc là nhiệm vụ 1–3, kiểm bằng 32 test; nhiệm vụ 4 có 7 test, không tính điểm; bài mở rộng gọi Gemini thật không có test. Giữ nguyên tên hàm, chữ ký, hằng số cho sẵn; không sửa `tests/` và `mock_llm.py`. `mock_llm` cố ý tạo các loại lỗi khác nhau để luyện xử lý lỗi, không phải hành vi của mô hình thật. Không đưa lời giải lên slide.
- Nguồn: lab-06/README.md mục 1, 3.

### S27 · K5 · LAB-06: TỰ CHẤM VÀ NỘP BÀI
- Thông điệp: chạy test với LAB_TARGET=starter, nộp mã và báo cáo.
- Chữ trên slide:
  - Mục tiêu 32/32 test bắt buộc
  - Nộp lab06.py và bao-cao.md (3 câu)
  - Không nộp khoá API, .env, __pycache__/
  - Chấm: test 6,0; mã và prompt 2,0; báo cáo 2,0
- Hình: MA — lệnh chạy test cho Linux/macOS/Git Bash ở mục 4.2 bước 2, chép nguyên văn 1 dòng: `LAB_TARGET=starter python -m pytest tests/test_lab06.py -q`
- Ghi chú người nói: Luôn đặt `LAB_TARGET=starter`; không đặt thì bộ test kiểm lời giải của giảng viên. Với bản starter chưa sửa, cả 32 test đều FAIL. Báo cáo ghi họ tên, mã sinh viên của cả hai người trong cặp. Kênh nộp, hạn nộp và cách tính điểm theo cặp chưa có nguồn, giảng viên công bố riêng.
- Nguồn: lab-06/README.md mục 4.2, 5, 6.

### S28 · K6 · CẢM ƠN
- Thông điệp: kết thúc.
- Chữ trên slide: dùng nguyên slide cảm ơn của mẫu.
- Hình: không
- Ghi chú người nói: Nhắc chuẩn bị tuần 7 (generate() và chiến lược giải mã): đọc Module 3.1 của S01.
- Nguồn: không.
