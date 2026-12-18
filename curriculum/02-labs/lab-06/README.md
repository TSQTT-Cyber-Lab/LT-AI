# Bài thực hành tuần 6 — Prompt Engineering và đầu ra có cấu trúc

Mã bài: LAB-06 · Học phần AI401 · Buổi thực hành tuần 6 (bài giảng: `curriculum/01-lectures/tuan-06.md`, LEC-06).
Cải biên từ [S01, Chương 2, Bài thực hành Chương 2] (Phần 2: chuỗi 3 prompt áp dụng Role-playing, Few-shot và CoT, bóc tách sang JSON chuẩn; tiêu chí "mỗi prompt đủ 4 thành phần" và "JSON hợp lệ 100%"). Thay đổi so với bài gốc: đầu vào là email hỏi đáp tuyển sinh giả lập thay cho bản tổng hợp NotebookLM; thêm kiểm tra JSON ba tầng, vòng phản hồi và test tự động; bỏ Phần 1 (CNN) vì thuộc tuần 4. Registry không có nguồn nhóm `exercise`/`exam`.
Hình thức: làm theo cặp như đề cương tuần 6; mã Python trong `lab06.py` kiểm bằng pytest, cộng báo cáo `bao-cao.md`.
**Không cần khoá API, không cần Internet, không cần PyTorch** để làm và chấm phần bắt buộc: mọi hàm gọi mô hình nhận một tham số `llm` (một hàm nhận chuỗi prompt, trả chuỗi đầu ra). Khi làm bài, bạn truyền `mock_llm` (LLM giả lập cho sẵn); khi chấm, test truyền các hàm giả lập riêng. Phần gọi Gemini thật là **bài mở rộng, không chấm tự động** (mục 3, Bài mở rộng).

## 1. Mục tiêu
- Viết lớp Pydantic cho đầu ra JSON và kiểm tra một chuỗi đầu ra của LLM theo ba tầng: cú pháp (`json.loads`), schema (Pydantic), quy tắc nghiệp vụ; thêm một quy tắc nghiệp vụ mới [W43][W51][W52] — *CLO3 · Bloom 3*
- Dựng prompt đủ 4 thành phần (Vai trò & ngữ cảnh, Mục tiêu, Dữ liệu đầu vào, Định dạng đầu ra) và chèn ví dụ few-shot có định dạng nhất quán, nhãn đa dạng [S01, Chương 2, Module 2.3][W45][W53] — *CLO3 · Bloom 3*
- Cài đặt vòng phản hồi (thử lại có đưa thông báo lỗi vào prompt) và chuỗi 3 prompt có kiểm tra trung gian; chạy chuỗi trên 10 bản ghi và đếm tỉ lệ JSON hợp lệ [S01, Chương 2, Module 2.3][W45][W53] — *CLO3 · Bloom 3*
- Tuỳ chọn, không tính điểm: tách đáp án CoT khỏi thẻ `<answer>` và gỡ khối mã Markdown trước khi kiểm JSON [W53] — *CLO3 · Bloom 3*
- Mở rộng, không chấm tự động: thay `mock_llm` bằng hàm gọi Gemini qua SDK `google-genai`, có structured output theo schema [W43][W46][W47] — *CLO3 · Bloom 3*

Mọi mục tiêu ở mức Bloom 3, khớp CLO3 (Vận dụng, Bloom 3) trong `clo.json`.

## 2. Yêu cầu chuẩn bị
- Kiến thức: Tuần 6 (`curriculum/01-lectures/tuan-06.md`): mục 3.1–3.5, Ví dụ 1–4; câu hỏi ôn tập 2 và 6 làm trước buổi thực hành (theo kế hoạch lên lớp LEC-06 mục 9). Giáo trình [S01, Chương 2, Module 2.3].
- Python: hàm, `dict`, `list`, chuỗi nhiều dòng, `try/except`, hàm được truyền làm tham số (`llm(prompt)`).
- Môi trường: Python 3 có `pydantic` phiên bản 2 (dùng `model_validate`, `model_json_schema`), `pytest`; `pandas` để đọc file CSV ở bước chạy lô. Lời giải tham khảo đã chạy thử với Python 3.13, Pydantic 2.13.5, pytest 9.1.1, pandas 3.0.5. [Cần bổ sung tài liệu: bảng phiên bản thư viện chính thức của học phần, theo đề cương mục 6].
- Bài mở rộng (chỉ khi lớp có khoá): `pip install -q -U google-genai`, khoá lưu trong biến môi trường `GEMINI_API_KEY`, không viết vào mã [W46]. Tên mô hình và khoá do giảng viên cung cấp (LEC-06 mục 3.6).
- Dữ liệu: `du_lieu/email_tuyen_sinh.csv` gồm 10 email hỏi đáp tuyển sinh **giả lập** do giảng viên soạn (cột `ma`, `email`). Không chứa thông tin cá nhân thật.

Cấu trúc thư mục bài lab:

```text
lab-06/
├── README.md
├── du_lieu/email_tuyen_sinh.csv   # 10 email giả lập
├── starter/                        # phát cho sinh viên
│   ├── lab06.py                    # khung có TODO (bạn sửa file này)
│   ├── mock_llm.py                 # LLM giả lập, cho sẵn, không cần sửa
│   └── gemini_llm.py               # bài mở rộng, không chấm tự động
├── solution/                       # lời giải của giảng viên, KHÔNG phát
└── tests/                          # pytest, chạy ngoại tuyến
```

## 3. Đề bài
Bối cảnh (giả lập): phòng tuyển sinh nhận nhiều email hỏi đáp. Bạn xây chuỗi 3 prompt để biến mỗi email thành một đối tượng JSON gồm `nganh`, `loai_cau_hoi`, `muc_uu_tien`, `can_tu_van_vien`, kiểm tra JSON trước khi ghi vào hệ thống, và chuyển người xử lý khi không sửa được.

Bạn hoàn thiện `starter/lab06.py`. Giữ nguyên tên hàm, tên lớp, chữ ký và các hằng số cho sẵn (`LOAI_CAU_HOI`, `DINH_DANG_JSON`). Không sửa `tests/` và `mock_llm.py`.

**Phần bắt buộc** gồm nhiệm vụ 1–3, kiểm tra bằng **32 test** trong `tests/test_lab06.py`. Điểm tính trên phần này (mục 6).
**Phần tuỳ chọn** là nhiệm vụ 4, **7 test** trong `tests/test_optional_cot_fence.py`, không tính vào 10 điểm.
**Bài mở rộng** (`gemini_llm.py`) không có test, không tính điểm.

Danh sách chỗ cần làm, khớp đúng các TODO trong starter:

| File | Chỗ cần làm | Loại | Phần |
|---|---|---|---|
| `lab06.py` | `YeuCauTuyenSinh` | lớp Pydantic (thân `pass  # TODO`) | bắt buộc, NV1 |
| `lab06.py` | `kiem_tra_json` | hàm | bắt buộc, NV1 |
| `lab06.py` | `format_examples`, `build_prompt` | 2 hàm | bắt buộc, NV2 |
| `lab06.py` | `VI_DU_B2` | hằng số (danh sách rỗng `[]`) | bắt buộc, NV2 |
| `lab06.py` | `goi_co_thu_lai`, `chay_chuoi`, `thong_ke_lo` | 3 hàm | bắt buộc, NV3 |
| `lab06.py` | `extract_answer`, `strip_code_fence` | 2 hàm | tuỳ chọn, NV4 |
| `gemini_llm.py` | `make_gemini_llm` | hàm | mở rộng, không chấm |

Trong `starter/lab06.py` có đúng 8 dòng `raise NotImplementedError` (6 hàm bắt buộc + 2 hàm tuỳ chọn); `starter/gemini_llm.py` có thêm 1 dòng (bài mở rộng). Với bản starter chưa sửa, cả 32 test bắt buộc đều FAIL.

### Nhiệm vụ 1 (cơ bản) — lớp `YeuCauTuyenSinh` và `kiem_tra_json` — *(CLO3 · Bloom 3)* — bắt buộc, 12 test
- `YeuCauTuyenSinh(BaseModel)`: 4 trường bắt buộc `nganh: str`, `loai_cau_hoi` (kiểu `Literal` gồm đúng 5 nhãn của `LOAI_CAU_HOI`), `muc_uu_tien: int`, `can_tu_van_vien: bool`. Viết `description` cho trường bằng `Field` như tài liệu khuyên [W43]. **Không** đặt quy tắc miền 1–3 hay "ngành không rỗng" vào lớp: hai quy tắc này kiểm ở tầng 3 (test kiểm rằng lớp nhận `muc_uu_tien = 5` và `nganh = ""`).
- `kiem_tra_json(text)`: trả về một trong bốn tuple, đúng ba tầng của LEC-06 mục 3.5:
  - tầng 1, `json.loads` ném `json.JSONDecodeError` [W51] → `("LOI_CU_PHAP", "<msg> (dòng L, cột C)")`, lấy `msg`, `lineno`, `colno` từ ngoại lệ [W51]. Đầu vào không phải `str` (ví dụ `None`) → `("LOI_CU_PHAP", "đầu ra không phải chuỗi")`.
  - tầng 2, `YeuCauTuyenSinh.model_validate` ném `ValidationError` → `("LOI_SCHEMA", [mã lỗi])`, danh sách trường `"type"` của `e.errors()` theo thứ tự Pydantic trả về, ví dụ `missing`, `int_parsing` [W52].
  - tầng 3, quy tắc nghiệp vụ (giả lập, quy ước của phòng tuyển sinh) → `("LOI_NGHIEP_VU", [tên trường])`: (i) `muc_uu_tien` phải thuộc 1..3; (ii) **quy tắc mới:** `nganh` sau khi bỏ khoảng trắng không được rỗng. Liệt kê trường vi phạm theo thứ tự `muc_uu_tien`, `nganh`.
  - qua cả ba tầng → `("HOP_LE", đối tượng YeuCauTuyenSinh)`.

Bảng tự kiểm (6 chuỗi giả lập, phút 10–25): trước khi chạy test, dự đoán kết quả rồi gọi hàm để so.

| Chuỗi | Mô tả | Kết quả mong đợi |
|---|---|---|
| (a) | JSON đúng nhưng bọc trong khối ```` ```json ... ``` ```` | `LOI_CU_PHAP`, thông báo chứa "dòng 1, cột 1" |
| (b) | thiếu khoá `can_tu_van_vien` | `LOI_SCHEMA`, `["missing"]` |
| (c) | `"loai_cau_hoi": "ky_tuc_xa"` | `LOI_SCHEMA` (nhãn ngoài tập cho phép) |
| (d) | `"muc_uu_tien": 4` | `LOI_NGHIEP_VU`, `["muc_uu_tien"]` |
| (e) | `"nganh": ""` | `LOI_NGHIEP_VU`, `["nganh"]` |
| (f) | đủ 4 khoá, giá trị đúng miền | `HOP_LE` |

Chuỗi (a) cho thấy lỗi thường gặp ở LEC-06 mục 5: đầu ra bọc khối Markdown nên `json.loads` báo lỗi ngay ký tự đầu [W51].

### Nhiệm vụ 2 (vận dụng) — `format_examples`, `build_prompt`, `VI_DU_B2` — *(CLO3 · Bloom 3)* — bắt buộc, 10 test
- `format_examples(examples)`: `examples` là danh sách cặp `(đầu vào, đầu ra)`. Mỗi ví dụ có dạng `"<example>\n<du_lieu>{đầu vào}</du_lieu>\n{đầu ra}\n</example>"`; các ví dụ nối bằng một dấu xuống dòng, giữ thứ tự. Đầu ra là `dict` hoặc `list` thì in bằng `json.dumps(..., ensure_ascii=False)` để chữ tiếng Việt không bị đổi thành mã `\uXXXX` (mặc định `ensure_ascii=True` thoát mọi ký tự ngoài ASCII [W51]); đầu ra là chuỗi thì giữ nguyên. Danh sách rỗng hoặc `None` → `""`. Bọc ví dụ trong thẻ và giữ cùng một định dạng là khuyến nghị của [W53] và [W45].
- `build_prompt(role_context, goal, input_text, output_format, examples=None)`: trả về chuỗi gồm các phần theo đúng thứ tự, mỗi phần bắt đầu bằng nhãn: `[Vai trò & ngữ cảnh]` → `[Mục tiêu]` → `[Ví dụ]` (chỉ khi `examples` khác rỗng, nội dung là `format_examples(examples)`) → `[Dữ liệu đầu vào]` với dữ liệu bọc trong `<du_lieu>...</du_lieu>` → `[Định dạng đầu ra]`. Bốn thành phần này là 4 thành phần cốt lõi của prompt chuẩn mực [S01, Chương 2, Module 2.3]; thẻ `<du_lieu>` tách dữ liệu khỏi chỉ dẫn như Ví dụ 1 của LEC-06. Thành phần nào rỗng hoặc chỉ có khoảng trắng → `ValueError`. Khối `<du_lieu>` của dữ liệu thật luôn là khối cuối cùng (sau mọi ví dụ); `mock_llm` dựa vào quy ước này.
- `VI_DU_B2`: ít nhất 3 cặp `(đầu vào, nhãn)` cho bước gán nhãn B2, đầu vào viết giống đầu ra của B1 (ví dụ `"- Nội dung email: ..."`), nhãn thuộc `LOAI_CAU_HOI`, có ít nhất 2 nhãn khác nhau. Lý do: quá nhiều ví dụ hoặc ví dụ cùng một nhãn có thể làm mô hình "overfit" theo ví dụ [W45]; ví dụ nên đa dạng [W53]. Không chép email trong `du_lieu/` vào ví dụ.

### Nhiệm vụ 3 (vận dụng) — `goi_co_thu_lai`, `chay_chuoi`, `thong_ke_lo` — *(CLO3 · Bloom 3)* — bắt buộc, 10 test
- `goi_co_thu_lai(llm, prompt, max_tries=3)`: gọi `llm(prompt)`, kiểm bằng `kiem_tra_json`. Nếu chưa `HOP_LE` và còn lượt, gọi lại với **prompt gốc** nối thêm `"\n\n[Phản hồi] Lần thử trước bị <MÃ_LỖI>: <chi tiết>. ..."` (chỉ phản hồi của lần gần nhất, không cộng dồn). Đây là vòng phản hồi kiểm tra chất lượng của prompt chaining [S01, Chương 2, Module 2.3], theo mẫu tự sửa (self-correction) mỗi bước một lời gọi của [W53]. Trả về `dict` với 4 khoá: `ok` (bool), `obj` (đối tượng hoặc `None`), `so_lan` (số lần đã gọi `llm`), `loi` (danh sách mã trạng thái của các lần thất bại, theo thứ tự). Hết lượt: `ok=False`, `obj=None`, `so_lan=max_tries` (tức "chuyển người xử lý", không ném ngoại lệ để còn đếm được ở chế độ chạy lô). `max_tries < 1` → `ValueError`.
- `chay_chuoi(email, llm, max_tries=3, few_shot=True)`: chuỗi 3 prompt như Ví dụ 3 của LEC-06; mỗi prompt bắt đầu bằng `"[B1]\n"`, `"[B2]\n"`, `"[B3]\n"`, phần còn lại do `build_prompt` dựng (đủ 4 thành phần):
  - B1 (vai trò + liệt kê từng ý kiểu CoT): dữ liệu là `email`; kết quả (sau `strip`) là `y_chinh`.
  - B2 (gán nhãn, few-shot với `VI_DU_B2` khi `few_shot=True`, zero-shot khi `False`): dữ liệu là `y_chinh`; kết quả (sau `strip`) là `nhan`. **Kiểm tra trung gian:** nếu `nhan` không thuộc `LOAI_CAU_HOI` thì dừng, không gọi B3, `ket_qua = {"ok": False, "obj": None, "so_lan": 0, "loi": ["NHAN_KHONG_HOP_LE"]}`. Lý do: vòng phản hồi ở B3 không cứu được lỗi của bước trước (LEC-06, nhận xét định lượng của Ví dụ 3); [W53] nêu prompt chaining hữu ích khi cần kiểm tra đầu ra trung gian.
  - B3 (định dạng JSON): dữ liệu gồm `y_chinh` và dòng `Nhãn: <nhan>`; phần định dạng đầu ra là hằng số `DINH_DANG_JSON`; gọi qua `goi_co_thu_lai`.
  - Trả về `{"y_chinh": ..., "nhan": ..., "ket_qua": <dict của goi_co_thu_lai>}`.
- `thong_ke_lo(emails, llm, max_tries=3, few_shot=True)`: chạy `chay_chuoi` trên từng email, trả về `{"tong", "hop_le_lan_dau", "hop_le_tong", "chuyen_nguoi"}`; `hop_le_lan_dau` đếm bản ghi `ok` với `so_lan == 1`; `hop_le_tong + chuyen_nguoi == tong`.

`mock_llm` (cho sẵn) cố ý tạo các loại lỗi khác nhau theo nội dung email (đọc docstring của `mock_llm.py`). Đây là hành vi giả lập để luyện xử lý lỗi, không phải hành vi của mô hình thật.

### Nhiệm vụ 4 (mở rộng, tuỳ chọn) — `extract_answer`, `strip_code_fence` — *(CLO3 · Bloom 3)* — 7 test, không tính điểm
- `extract_answer(text)`: lấy số nguyên trong thẻ `<answer>...</answer>` của đầu ra CoT (cho phép khoảng trắng, xuống dòng); không có thẻ, không phải số nguyên, hoặc đầu vào không phải chuỗi → `None`. Cách tách đáp án bằng thẻ theo [W53] và Ví dụ 4 của LEC-06.
- `strip_code_fence(text)`: nếu chuỗi (sau `strip`) bọc trong khối ```` ``` ```` hoặc ```` ```json ````, trả phần bên trong đã `strip`; nếu không, trả chuỗi đã `strip`. Test cuối kiểm rằng `kiem_tra_json(strip_code_fence(chuỗi_a))` cho `HOP_LE` với một chuỗi JSON hợp lệ bọc khối Markdown giống chuỗi (a) ở nhiệm vụ 1.

### Bài mở rộng (không chấm tự động) — gọi Gemini thật
Chỉ làm khi lớp có khoá API; không có test, không tính điểm, không bắt buộc nộp.
1. Hoàn thiện `make_gemini_llm(model, system_instruction=None, schema=None)` trong `starter/gemini_llm.py`: trả về hàm `prompt -> str` tạo `genai.Client()` (đọc `GEMINI_API_KEY` từ biến môi trường), gọi `client.models.generate_content(model=..., contents=prompt, config=...)` và trả `response.text` [W46]. Khi có `system_instruction`, đặt bằng `types.GenerateContentConfig(system_instruction=...)` [W47]. Khi có `schema`, bật structured output với `response_mime_type="application/json"` và `response_json_schema=YeuCauTuyenSinh.model_json_schema()` [W43]. [Cần bổ sung tài liệu: ví dụ chính thức đặt đồng thời `system_instruction` và `response_json_schema` trong cùng một cấu hình; trong lúc chờ, không gộp hai cấu hình.]
2. Chạy `thong_ke_lo(emails, make_gemini_llm(MODEL))` trên 10 email, so với kết quả `mock_llm`. So sánh thêm: B3 chỉ mô tả JSON trong prompt và B3 bật structured output (LEC-06 mục 3.5). Kể cả khi bật structured output, đầu ra vẫn phải qua `kiem_tra_json`, vì structured output không bảo đảm giá trị đúng nghĩa [W43].
3. Tài liệu chính thức gắn nhãn "Legacy" cho `generate_content`, và tên mô hình thay đổi theo thời gian (LEC-06 mục 3.6). Dùng tên mô hình giảng viên cung cấp; không viết khoá vào mã hay báo cáo [W46].

### Phần báo cáo `bao-cao.md` — mỗi câu khoảng 5–8 dòng
1. *(CLO3 · Bloom 3)* Chạy `thong_ke_lo` trên 10 email với `mock_llm` ở hai cấu hình: `max_tries=3` và `max_tries=1` (cùng `few_shot=True`). Lập bảng 4 số của mỗi cấu hình. Với mỗi email cần từ 2 lần thử trở lên hoặc bị chuyển người, ghi lỗi bị bắt ở tầng nào (mã trạng thái) và vì sao vòng phản hồi cứu được hoặc không cứu được. Giải thích yêu cầu "JSON parse được 100%" của đề cương được đáp ứng theo nghĩa nào khi vẫn có email bị chuyển người. *(Làm trên lớp, phút 92–100.)*
2. *(CLO3 · Bloom 3)* Vì sao hai quy tắc `muc_uu_tien` thuộc 1..3 và `nganh` không rỗng được kiểm bằng mã ở tầng 3, dù có thể bật structured output theo schema? Căn cứ: [W43] và [W44]. *(Về nhà.)*
3. *(CLO3 · Bloom 3)* Chạy `thong_ke_lo` với `few_shot=True` và `few_shot=False`. Giải thích vì sao chênh lệch trên `mock_llm` không đủ để kết luận về hiệu quả few-shot trên mô hình thật, và mô tả cách bạn bố trí một lần đo trên mô hình thật (dữ liệu, biến thay đổi, biến giữ nguyên, chỉ số đếm). Căn cứ: [W45]. *(Về nhà.)*

## 4. Hướng dẫn thực hiện

### 4.1 Phân bổ thời gian buổi thực hành (100 phút) và phần về nhà
Bảng theo kế hoạch buổi thực hành của LEC-06 mục 9. Thời lượng từng bước **chưa đo trên lớp thật**.

| Phút | Việc | Kết quả cần có |
|---|---|---|
| 0–10 | Kiểm tra môi trường (bước 1–2 dưới đây) | `LAB_TARGET=starter` chạy được, 32 test bắt buộc FAIL |
| 10–25 | Nhiệm vụ 1: lớp `YeuCauTuyenSinh`, `kiem_tra_json`, bảng tự kiểm 6 chuỗi | 12 test của nhiệm vụ 1 đạt |
| 25–55 | Nhiệm vụ 2 và phần dựng 3 prompt của `chay_chuoi` | 10 test của nhiệm vụ 2 đạt |
| 55–80 | Nhiệm vụ 3: `goi_co_thu_lai`, `chay_chuoi`, `thong_ke_lo`; chạy lô 10 email | 10 test của nhiệm vụ 3 đạt |
| 80–92 | So sánh `few_shot=True` và `False` trên `mock_llm`; nếu lớp có khoá: thử bài mở rộng | Bảng số cho câu 1 và câu 3 |
| 92–100 | Viết câu 1 của báo cáo | Câu 1 |
| Về nhà | Hoàn thiện đến 32/32 test (theo đề cương: "hoàn thiện chuỗi prompt, JSON parse được 100%"), câu 2 và 3, nhiệm vụ 4 nếu muốn | `lab06.py`, `bao-cao.md` |

Khác biệt so với LEC-06 mục 9: LEC-06 đặt việc viết lớp Pydantic ở phút 25–55; bài này chuyển lên phút 10–25 vì `kiem_tra_json` cần lớp đó, và phút 10–25 dùng bảng 6 chuỗi tự kiểm thay cho 5 chuỗi giảng viên phát. Ở phút 55–80 dữ liệu là 10 email trong `du_lieu/`.

### 4.2 Các bước
1. **Môi trường.** Kiểm tra `python -c "import pydantic, pytest, pandas"`. Thiếu thì cài `pip install pydantic pytest pandas`.
2. **Chạy test lần đầu** từ thư mục `lab-06/`:
   - Linux/macOS/Git Bash: `LAB_TARGET=starter python -m pytest tests/test_lab06.py -q`
   - PowerShell: `$env:LAB_TARGET="starter"; python -m pytest tests/test_lab06.py -q`

   Kỳ vọng: `32 failed`. Luôn đặt `LAB_TARGET=starter`; không đặt thì bộ test kiểm lời giải của giảng viên (không có trong bộ phát cho sinh viên).
3. **Nhiệm vụ 1.** Mở `starter/lab06.py`. Viết lớp theo mẫu lớp `PhanAnh` ở Ví dụ 2 của LEC-06, đổi sang 4 trường của bài này. Viết `kiem_tra_json` theo hàm `kiem_tra` của Ví dụ 2, đổi tầng 3 thành 2 quy tắc. Lưu ý: tầng 2 dùng `model_validate` trên dữ liệu đã `json.loads`, để lỗi cú pháp và lỗi schema tách riêng (LEC-06, nhận xét của Ví dụ 2). Chạy bảng tự kiểm 6 chuỗi, rồi chạy test với `-k "model or kiem_tra"`.
4. **Nhiệm vụ 2.** Viết `format_examples` trước, rồi `build_prompt` gọi lại nó. Soạn `VI_DU_B2` bằng câu của chính bạn. In thử một prompt để tự đọc: mỗi dòng có trả lời được câu hỏi tự kiểm tra ở LEC-06 mục 3.1 không. Chạy test với `-k "build_prompt or format_examples or vi_du"`.
5. **Nhiệm vụ 3.** Viết `goi_co_thu_lai`, kiểm bằng một hàm giả lập tự viết, ví dụ:

   ```python
   tra_loi = iter(['```json\n{"nganh": "Du lịch"}\n```', '{"nganh": "Du lịch", "loai_cau_hoi": "khac", "muc_uu_tien": 1, "can_tu_van_vien": false}'])
   print(goi_co_thu_lai(lambda p: next(tra_loi), "PROMPT", max_tries=3))   # mong đợi so_lan = 2
   ```

   Sau đó viết `chay_chuoi` và `thong_ke_lo`. Chạy lô 10 email (đọc CSV bằng `pandas.read_csv` [W21]):

   ```python
   import pandas as pd
   from lab06 import thong_ke_lo
   from mock_llm import mock_llm
   emails = pd.read_csv("../du_lieu/email_tuyen_sinh.csv")["email"].tolist()   # chạy trong starter/
   print(thong_ke_lo(emails, mock_llm))
   print(thong_ke_lo(emails, mock_llm, max_tries=1))
   print(thong_ke_lo(emails, mock_llm, few_shot=False))
   ```

6. **Tự chấm toàn bộ phần bắt buộc:** `LAB_TARGET=starter python -m pytest tests/test_lab06.py -q`, mục tiêu `32 passed`. Phần tuỳ chọn: `LAB_TARGET=starter python -m pytest tests/test_optional_cot_fence.py -q`.
7. **Viết báo cáo** `bao-cao.md` theo 3 câu ở mục 3; dán bảng số lấy từ lần chạy của chính bạn.
8. **Bài mở rộng** (nếu có khoá): đặt `GEMINI_API_KEY` trong biến môi trường của phiên làm việc, không ghi vào file.

## 5. Sản phẩm nộp
- `lab06.py` (bản trong `starter/` đã hoàn thiện): 6 hàm bắt buộc, lớp `YeuCauTuyenSinh`, hằng số `VI_DU_B2`; giữ nguyên tên và chữ ký. Hai hàm nhiệm vụ 4 là tuỳ chọn.
- `bao-cao.md`: trả lời 3 câu ở mục 3, ghi họ tên và mã sinh viên của cả hai người trong cặp.
- Không nộp: khoá API, file `.env`, thư mục `__pycache__/`. Bài mở rộng (`gemini_llm.py`) nộp kèm nếu có làm, không tính điểm.
- Tự kiểm tra trước khi nộp: `LAB_TARGET=starter python -m pytest tests/test_lab06.py -q` đạt 32/32.
- Cách nộp, hạn nộp, chấm theo cặp hay cá nhân: [Cần bổ sung tài liệu: giảng viên xác nhận kênh nộp, hạn nộp và cách tính điểm cho bài làm theo cặp].

## 6. Tiêu chí chấm (Rubric — tổng 10 điểm)

Theo đề cương mục 7 (A1): mỗi lab 10 điểm, chạy đúng test tự động 60%, chất lượng mã và nhận xét 40%. Vì vậy tiêu chí A = 6,0 điểm; B và C = 4,0 điểm. Chỉ tính phần bắt buộc; nhiệm vụ 4 và bài mở rộng không nằm trong 10 điểm.

Tiêu chí A chấm theo số test đạt trên 32 test bắt buộc (`tests/test_lab06.py`, chạy với `LAB_TARGET=starter` trên bài nộp). Mốc số test: 32 (100%), 24–31 (75% đến dưới 100%), 16–23 (50% đến dưới 75%), 0–15 (dưới 50%). Phần trăm trong ngoặc ở cột mức là phần điểm của tiêu chí được nhận, không phải tỉ lệ test.

| Tiêu chí | Giỏi (100% điểm) | Khá (75% điểm) | Đạt (50% điểm) | Chưa đạt (0–25% điểm) | Điểm |
|---|---|---|---|---|---|
| **A. Tính đúng đắn** (32 test bắt buộc; 6,0 điểm) | 32/32 test đạt | 24–31 test đạt | 16–23 test đạt | 0–15 test đạt | 6,0 / 4,5 / 3,0 / 0–1,5 |
| **B. Chất lượng mã và prompt** (2,0 điểm) | Prompt của B1, B2, B3 có nội dung thực chất ở cả 4 thành phần (vai trò cụ thể, mục tiêu một việc, định dạng rõ, câu khẳng định); `VI_DU_B2` cùng định dạng, nhãn đa dạng, không chép dữ liệu `du_lieu/`; không gọi mạng hay ghi khoá API trong `lab06.py`; docstring và tên biến rõ | Đúng nhưng một prompt có thành phần chỉ mang tính hình thức (ví dụ vai trò chung chung), hoặc thiếu docstring một hàm | Có lỗi chất lượng rõ: dùng ràng buộc phủ định thay cho định dạng cụ thể, ví dụ few-shot cùng một nhãn, hoặc sửa hằng số cho sẵn | Không chạy được, hoặc có khoá API trong mã | 2,0 / 1,5 / 1,0 / 0–0,5 |
| **C. Báo cáo CLO3** (2,0 điểm) | Cả 3 câu đúng; bảng số khớp lần chạy; giải thích đúng tầng bắt lỗi của từng email và giới hạn của vòng phản hồi; câu 2 dẫn đúng [W43], [W44]; câu 3 nêu được vì sao kết quả `mock_llm` không phải số đo, có thiết kế đo trên mô hình thật, dẫn [W45] | Đủ 3 câu, nhưng lý do chung chung hoặc thiếu căn cứ ở một câu | Đúng 1–2 câu, hoặc bảng số không khớp lần chạy | Sai, thiếu, hoặc không nộp | 2,0 / 1,5 / 1,0 / 0–0,5 |

Ghi chú:
- Tổng điểm = A + B + C, làm tròn đến 0,5.
- Nếu `lab06.py` gây lỗi khi import, tiêu chí A tính 0 test đạt và tiêu chí B ở mức Chưa đạt.
- Báo cáo câu 1 sửa tay số liệu để đạt 10/10 hợp lệ (thay vì báo cáo đúng 2 email bị chuyển người) bị tính mức Chưa đạt ở câu đó.
- Thư mục `solution/` (lời giải và `dap-an-bao-cao.md`) dành cho giảng viên, không phát cho sinh viên. Nếu phát `solution/`, đổi giá trị mặc định `LAB_TARGET` trong `tests/conftest.py`.
