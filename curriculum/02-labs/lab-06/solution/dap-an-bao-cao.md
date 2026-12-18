# Đáp án tham chiếu LAB-06 — dành cho giảng viên (không phát cho sinh viên)

Mọi số liệu dưới đây là kết quả chạy `solution/lab06.py` với `mock_llm` cho sẵn và `du_lieu/email_tuyen_sinh.csv` (Python 3.13, Pydantic 2.13.5, pytest 9.1.1; chạy ngày 2026-12-18). `mock_llm` là LLM giả lập do giảng viên thiết kế; các con số không phải số đo trên mô hình thật.

## 1. Bảng tự kiểm nhiệm vụ 1 (6 chuỗi ở README mục 3)

| Chuỗi | Kết quả `kiem_tra_json` |
|---|---|
| (a) JSON bọc trong khối ```` ```json ```` | `("LOI_CU_PHAP", "Expecting value (dòng 1, cột 1)")` |
| (b) thiếu khoá `can_tu_van_vien` | `("LOI_SCHEMA", ["missing"])` |
| (c) `loai_cau_hoi = "ky_tuc_xa"` | `("LOI_SCHEMA", ["literal_error"])` |
| (d) `muc_uu_tien = 4` | `("LOI_NGHIEP_VU", ["muc_uu_tien"])` |
| (e) `nganh = ""` (quy tắc mới) | `("LOI_NGHIEP_VU", ["nganh"])` |
| (f) đủ 4 khoá, đúng miền | `("HOP_LE", YeuCauTuyenSinh(...))` |

Mã `missing` và `int_parsing` có trong tài liệu [W52]; mã `literal_error` và `model_type` (khi JSON là mảng) ghi theo kết quả chạy thực tế với Pydantic 2.13.5.

## 2. Kết quả chuỗi trên 10 email (few_shot=True, max_tries=3)

| Mã | Nhãn B2 | ok | so_lan | loi | Ghi chú |
|---|---|---|---|---|---|
| E01 | hoc_phi | True | 1 | [] | |
| E02 | diem_chuan | True | 1 | [] | |
| E03 | ho_so | True | 2 | [LOI_CU_PHAP] | có chữ "gấp": lần đầu JSON bọc Markdown |
| E04 | hoc_bong | True | 2 | [LOI_SCHEMA] | lần đầu thiếu `can_tu_van_vien` |
| E05 | khac | False | 3 | [LOI_NGHIEP_VU] × 3 | "ký túc xá": mock luôn trả `muc_uu_tien = 5` |
| E06 | hoc_phi | True | 1 | [] | |
| E07 | ho_so | True | 1 | [] | |
| E08 | diem_chuan | True | 2 | [LOI_CU_PHAP] | có chữ "gấp" |
| E09 | hoc_bong | True | 2 | [LOI_SCHEMA] | |
| E10 | khac | False | 3 | [LOI_NGHIEP_VU] × 3 | email không nêu ngành, `nganh = ""` |

`thong_ke_lo`:

| Cấu hình | tong | hop_le_lan_dau | hop_le_tong | chuyen_nguoi |
|---|---|---|---|---|
| few_shot=True, max_tries=3 | 10 | 4 | 8 | 2 |
| few_shot=True, max_tries=1 | 10 | 4 | 4 | 6 |
| few_shot=False, max_tries=3 | 10 | 0 | 0 | 10 |

Với few_shot=False, `mock_llm` trả tên tiếng Việt ("học phí") ở B2, kiểm tra trung gian chặn cả 10 email với mã `NHAN_KHONG_HOP_LE`, B3 không được gọi.

## 3. Gợi ý chấm 3 câu báo cáo

**Câu 1 (CLO3 · Bloom 3).** Đủ bảng 2 cấu hình đầu (10/4/8/2 và 10/4/4/6). Ý cần có:
- E03, E08 bị bắt ở tầng 1 (`LOI_CU_PHAP`, đầu ra bọc khối mã Markdown) [W51]; phản hồi nêu lỗi, lần 2 đúng.
- E04, E09 bị bắt ở tầng 2 (`LOI_SCHEMA`, mã `missing`) [W52]; lần 2 đúng.
- E05, E10 bị bắt ở tầng 3 cả 3 lần; vòng phản hồi không cứu được. E10 là trường hợp thông tin không có trong email (không nêu ngành): thử lại không thể tạo ra thông tin, chuyển người là đúng. E05: mô hình (giả lập) lặp cùng một lỗi; đây là ví dụ giả định "các lần thử độc lập" của bài giảng tuần 6 mục 3.4 không đúng.
- Ý về yêu cầu "JSON parse được 100%" của đề cương: mọi bản ghi được ghi vào hệ thống (8/10) đều qua đủ 3 tầng; 2 bản ghi còn lại không ghi mà chuyển người. Không chấp nhận câu trả lời sửa tay đầu ra để đạt 10/10.

**Câu 2 (CLO3 · Bloom 3).** Ý cần có: structured output bảo đảm JSON đúng cú pháp khớp schema nhưng không bảo đảm giá trị đúng nghĩa, nên ứng dụng phải tự kiểm [W43]; một số từ khoá JSON Schema như `minLength`, `maxLength` không được ép khi sinh [W44], nên quy tắc "ngành không rỗng" (tương đương `minLength: 1`) không thể giao cho schema; quy tắc miền 1–3 là quy ước của trường (giả lập), cần kiểm bằng mã để có thông báo lỗi rõ cho vòng phản hồi. Chấp nhận thêm ý: nếu đặt `Field(ge=1, le=3)` thì lỗi chuyển sang tầng 2 (Pydantic vẫn chặn trong mã ứng dụng), nhưng không được cho rằng bật structured output là đủ.

**Câu 3 (CLO3 · Bloom 3).** Ý cần có: chênh lệch 8/10 và 0/10 do `mock_llm` được thiết kế như vậy (đọc docstring của `mock_llm.py`), không phải số đo của mô hình nào; không dùng để kết luận về hiệu quả few-shot. Cách đo trên mô hình thật (bài mở rộng): cùng 10 email, cùng mô hình và cấu hình, hai prompt B2 chỉ khác phần `[Ví dụ]`, đếm số nhãn hợp lệ và `hop_le_tong`, chạy lặp vài lần nếu đầu ra không xác định. Liên hệ [W45]: ví dụ few-shot giúp mô hình theo đúng định dạng nhãn; ví dụ phải cùng định dạng, đa dạng nhãn, không quá nhiều. Chấp nhận nêu [W53] (3–5 ví dụ, bọc trong thẻ `<example>`).

## 4. Bài mở rộng (không chấm tự động)

`solution/gemini_llm.py` là lời giải tham khảo, chưa chạy thử trên mô hình thật trong lần biên soạn này (môi trường biên soạn không có `google-genai` và khoá API). Giảng viên chạy thử trước khi phát nếu lớp có khoá.
