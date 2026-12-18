# Phản biện LAB-06 — lần 1
VERDICT: PASS
Điểm: chính xác 4/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi đọc (chỉ đọc, không sửa sản phẩm): `curriculum/02-labs/lab-06/` (README.md, du_lieu/email_tuyen_sinh.csv, starter/{lab06,mock_llm,gemini_llm}.py, solution/{lab06,mock_llm,gemini_llm}.py, solution/dap-an-bao-cao.md, tests/{conftest,test_lab06,test_optional_cot_fence}.py), `curriculum/00-syllabus/clo.json` (tuần 6, CLO3, A1), `curriculum/00-syllabus/de-cuong-chi-tiet.md` (dòng 64, 121, 129, 181), `curriculum/01-lectures/tuan-06.md` (mục 3.1–3.5, Ví dụ 2–3, mục 5, mục 9), `sources/registry.json` (S01, W21, W43–W47, W51–W53), `sources/md/S01-giao-trinh-lap-trinh-ai.md` (dòng 147–154, 208–219), `reviews/LAB-05.md` (các lỗi lab đã gặp).

## Kiểm tra tự động (đã tự chạy trong phiên này)
- `python -m pytest tests` với mặc định `LAB_TARGET=solution`: **39 passed** (32 bắt buộc + 7 tuỳ chọn).
- `LAB_TARGET=starter python -m pytest tests/test_lab06.py`: **32 failed / 32**. Lỗi đúng loại mong đợi: `NotImplementedError` ở 6 hàm, `AttributeError`/`DID NOT RAISE` ở 5 test của lớp rỗng, `assert 0 >= 3` ở `VI_DU_B2`. Test tuỳ chọn trên starter: 7 failed / 7.
- `python scripts/verify.py LAB-06`: PASS, 0 lỗi, 1 cảnh báo (3 đánh dấu `[Cần bổ sung…]`, xem N6).
- Không test nào gọi mạng hay cần khoá API: hai file test chỉ import `csv`, `json`, `pathlib`, `pytest`, `pydantic`, `lab06`, `mock_llm`; không file test nào import `gemini_llm`.
- Cơ chế `LAB_TARGET` (conftest dòng 11–13) đúng mô tả README dòng 136 và 185.

## Kiểm tra độc lập: đếm stub, đếm test, số liệu
- `grep -c "raise NotImplementedError"`: starter/lab06.py = 8, starter/gemini_llm.py = 1, solution/lab06.py = 0. Khớp README dòng 59 (8 = 6 bắt buộc + 2 tuỳ chọn; +1 bài mở rộng). Bảng chỗ cần làm (README dòng 49–57) khớp đúng các TODO trong starter (1 lớp, 1 hằng số, 8 hàm). Lỗi đếm stub của LAB-05 không lặp lại.
- Số test: `test_lab06.py` 32 (NV1 = 12, NV2 = 10, NV3 = 10, đếm theo `def test_`), `test_optional_cot_fence.py` 7. Khớp README dòng 43–44, 61, 82, 87, 98 và bảng mục 4.1.
- Thang điểm tiêu chí A (README dòng 171–177): 6,0 = 60% của 10 điểm, B + C = 4,0 = 40%, khớp đề cương mục 7.3 dòng 129. Mốc 32 / 24–31 / 16–23 / 0–15 tương ứng đúng 100% / 75% / 50% của 32 test; phần trăm ở cột mức được ghi rõ là phần điểm, không phải tỉ lệ test. Lỗi B3 của LAB-05 không lặp lại.
- Chạy lại lời giải trên từng email với `mock_llm`: E01, E02, E06, E07 đạt lần 1; E03, E08 `[LOI_CU_PHAP]` rồi đạt; E04, E09 `[LOI_SCHEMA]` rồi đạt; E05, E10 `[LOI_NGHIEP_VU] × 3`. `thong_ke_lo`: 10/4/8/2 (max_tries=3), 10/4/4/6 (max_tries=1), 10/0/0/10 (few_shot=False). Khớp đúng `solution/dap-an-bao-cao.md` mục 2 và test dòng 311–314. `kiem_tra_json('[1,2]')` cho `model_type`, nhãn `ky_tuc_xa` cho `literal_error`, khớp đáp án mục 1.
- Dữ liệu CSV, mock, test, README đều ở dạng Unicode NFC, nên so khớp chuỗi tiếng Việt ("gấp", "học bổng", "ký túc xá") không phụ thuộc cách gõ.
- Thử 5 bản lời giải cố ý sai (chạy trong thư mục tạm, không đụng sản phẩm): cộng dồn phản hồi → 1 test bắt; đưa `ge=1, le=3` vào schema → 4 test bắt; bỏ kiểm tra trung gian ở B2 → 2 test bắt; đặt khối dữ liệu trước mục `[Ví dụ]` → 1 test bắt; bỏ `strip()` cho `y_chinh` → **không test nào bắt** (xem N3). Test kiểm hành vi, không kiểm chi tiết cài đặt; không có test rỗng.

## Kiểm tra trích dẫn (WebFetch; ghi rõ bản lưu đệm)
- [W51] docs.python.org json (bản lưu đệm 2026-12-17): `ensure_ascii` mặc định `True`, thoát mọi ký tự ngoài ASCII; `JSONDecodeError` là lớp con của `ValueError`, có `msg`, `doc`, `pos`, `lineno`, `colno`; `loads` ném `JSONDecodeError` khi dữ liệu không phải JSON hợp lệ. Khớp README dòng 64, 80, 83.
- [W52] Pydantic Validation Errors (bản lưu đệm 2026-12-17): có `missing`, `int_parsing`, `literal_error`, `model_type`, `json_invalid`. Khớp README dòng 65 (xem N7 về đáp án).
- [W53] Claude Prompting best practices (trang mở trực tiếp; URL trong registry chuyển hướng sang `.../claude-prompting-best-practices`): 3–5 ví dụ, liên quan, đa dạng, bọc trong `<example>`; chaining hữu ích khi cần kiểm tra đầu ra trung gian; self-correction mỗi bước một lời gọi API; CoT thủ công đặt đáp án trong `<answer>`. Khớp README dòng 83, 85, 88, 91, 99 (xem N5 về URL).
- [W45] Gemini Prompt design strategies (bản lưu đệm 2026-11-03): "always include few-shot examples", quá nhiều ví dụ có thể overfit, định dạng ví dụ phải giống nhau, JSON Schema phức tạp nên dùng structured output. Khớp README dòng 83, 85.
- [W43] Gemini Structured outputs (bản lưu đệm 2026-10-30): `response_mime_type="application/json"` + `response_json_schema=Model.model_json_schema()`; "does not guarantee the values are semantically correct", luôn validate trong mã; dùng `description` cho từng thuộc tính; trang gắn nhãn Legacy. Khớp README dòng 62, 104–105.
- [W44] Gemini Structured output (Interactions, bản lưu đệm 2026-11-03): `minLength`/`maxLength` không được ép khi sinh, `minItems`/`maxItems` được ép. Khớp căn cứ câu 2 báo cáo và đáp án.
- [W46] Gemini Getting started (bản lưu đệm 2026-11-02): `pip install -q -U google-genai`, `export GEMINI_API_KEY`, `genai.Client()` không truyền khoá, `client.models.generate_content(model, contents)`, nhãn Legacy. Trang không nói nguyên văn `genai.Client()` đọc biến môi trường (xem N5).
- [W47] Gemini Text generation (bản lưu đệm 2026-11-01): `types.GenerateContentConfig(system_instruction=...)`; không có ví dụ gộp `system_instruction` với `response_json_schema`. Khớp placeholder README dòng 104.
- [W21] pandas IO tools (bản lưu đệm 2026-12-17): `read_csv()` là hàm chính đọc file văn bản thành DataFrame. Khớp README dòng 146.
- [S01] `sources/md/S01-giao-trinh-lap-trinh-ai.md` dòng 149 (4 thành phần), 154 (prompt chaining + feedback loop), 212 (Phần 2: chuỗi 3 prompt, Role-playing, Few-shot, CoT, JSON chuẩn), 218–219 (mỗi prompt đủ 4 thành phần; JSON hợp lệ 100%). Khớp README dòng 4, 10–11, 84, 88. Ghi chú "Registry không có nguồn nhóm `exercise`/`exam`" (README dòng 4) đúng: registry chỉ có `type` local/web.

## Nhất quán với đề cương, clo.json, LEC-06
- clo.json tuần 6: CLO3, chủ đề 4 thành phần, few-shot/CoT, chaining + feedback loop, JSON kiểm bằng Python, `google-genai`. Mọi mục tiêu và nhiệm vụ gắn CLO3 · Bloom 3, khớp CLO3 (Vận dụng, Bloom 3).
- Đề cương dòng 64: làm theo cặp, chuỗi 3 prompt trích xuất JSON, về nhà "JSON parse được 100%". README dòng 5, 89–93, 126 và câu 1 báo cáo xử lý đúng nghĩa của yêu cầu này khi có email chuyển người.
- LEC-06: lớp `PhanAnh`/hàm `kiem_tra` (Ví dụ 2) là khung cho NV1; chuỗi B1–B3 và vòng phản hồi (Ví dụ 3); lỗi khối Markdown ở dòng 1, cột 1 (mục 5); giả định độc lập (mục 3.4 dòng 104) được đáp án dùng cho E05. README dòng 128 ghi rõ khác biệt về thời gian so với LEC-06 mục 9.

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)

N1. **[README dòng 109, 184; tests/test_lab06.py dòng 311–314] Số liệu báo cáo câu 1 và câu 3 đã lộ.** Test công bố 10/4/8/2 và 10/0/0/10; README dòng 184 nói "đúng 2 email bị chuyển người"; docstring `mock_llm.py` nêu lý do từng loại lỗi. Ý "bảng số khớp lần chạy" ở tiêu chí C gần như không phân loại được. Đề xuất: giữ test (cần cho tính đúng), nhưng chuyển trọng số tiêu chí C sang giải thích tầng bắt lỗi và giới hạn vòng phản hồi, hoặc bỏ con số "2" ở dòng 184.

N2. **[README dòng 177] Mức Chưa đạt của tiêu chí A (0–15 test → 0–1,5 điểm) chưa có quy tắc chọn điểm.** Đề xuất: ví dụ 8–15 test = 1,5; 1–7 test = 0,5–1,0; 0 test = 0.

N3. **[tests/test_lab06.py] Chưa có test cho `strip()` của `y_chinh`.** README dòng 90 yêu cầu "kết quả (sau strip)"; bản lời giải bỏ `strip()` vẫn đạt 32/32. Đề xuất: trong `_chain_llm` cho B1 trả chuỗi có khoảng trắng/xuống dòng hai đầu và kiểm `out["y_chinh"]` đã strip.

N4. **[solution/lab06.py dòng 36–39; README dòng 62] `description` chỉ có ở 2/4 trường.** README yêu cầu viết `description` bằng `Field` "như tài liệu khuyên [W43]", và [W43] khuyên mô tả từng thuộc tính. Đề xuất: thêm `description` cho `loai_cau_hoi` và `can_tu_van_vien` trong lời giải để làm mẫu.

N5. **[sources/registry.json W53, W46; README dòng 104] Chi tiết nguồn.** URL của W53 trong registry chuyển hướng sang `https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices`; nên cập nhật URL (qua `scripts/sources.py`, không sửa tay). README dòng 104 ghi `genai.Client()` "đọc `GEMINI_API_KEY` từ biến môi trường" [W46]; trang chỉ cho thấy điều này qua ví dụ (đặt biến rồi gọi `Client()` không đối số), không nói nguyên văn. Nên viết "đặt khoá trong `GEMINI_API_KEY` rồi gọi `genai.Client()` như ví dụ của [W46]".

N6. **[README dòng 20, 104, 167] Ba placeholder `[Cần bổ sung tài liệu]`** (bảng phiên bản thư viện, ví dụ gộp cấu hình Gemini, kênh/hạn nộp và cách tính điểm theo cặp). Đều là chỗ giảng viên cần điền hoặc nguồn chưa có; không chặn PASS.

N7. **[solution/dap-an-bao-cao.md dòng 16] Ghi chú nguồn mã lỗi đã cũ.** Đáp án nói `literal_error` và `model_type` "ghi theo kết quả chạy thực tế"; trang [W52] hiện liệt kê cả hai, có thể trích thẳng [W52].

N8. **[solution/gemini_llm.py dòng 27–32] `system_instruction` bị bỏ qua im lặng khi có `schema`.** Nên ném `ValueError` hoặc ghi rõ trong docstring starter rằng không được truyền đồng thời, cho khớp README dòng 104. Lời giải này chưa chạy thử trên mô hình thật (đáp án mục 4 đã ghi).

N9. **[README dòng 178; S01 dòng 212, 218] CoT chưa được chấm rõ ở phần bắt buộc.** S01 yêu cầu chuỗi áp dụng Role-playing, Few-shot và CoT; CoT chỉ có ở B1 ("liệt kê từng ý") và NV4 tuỳ chọn. Đề xuất: thêm vào mức Giỏi của tiêu chí B "prompt B1 yêu cầu liệt kê/suy luận từng bước".

N10. **[curriculum/01-lectures/tuan-06.md dòng 409] LEC-06 còn ghi LAB-06 "dự kiến, chưa biên soạn".** Cập nhật ở lượt sửa LEC-06 tiếp theo (không thuộc sản phẩm LAB-06).

N11. **Artefact.** `verify.py` và lần chạy pytest tạo `__pycache__/` (starter, solution, tests) và `.pytest_cache/`; người phản biện đã xoá sau khi kiểm. Nên thêm `.gitignore` trong thư mục lab trước khi đóng gói.

## Câu hỏi cho giảng viên (cần con người quyết)
1. **Gọi LLM thật.** Đề cương dòng 64 và clo.json tuần 6 ghi "gọi LLM bằng `google-genai`"; lab để phần này là bài mở rộng không chấm vì khoá API chưa xác nhận (đề cương dòng 181). Thầy chấp nhận để CLO3 phần "gọi LLM bằng mã Python" được minh chứng bằng `mock_llm` ở tuần 6, hay muốn bắt buộc khi lớp có khoá?
2. **Làm theo cặp.** Điểm lab chấm chung cho cặp hay cá nhân; kênh và hạn nộp (README dòng 167)?
3. **Phiên bản thư viện chính thức** của học phần (Python, Pydantic, pandas, pytest) để điền README dòng 20.
4. **Thời lượng 100 phút** chưa đo trên lớp thật (README dòng 116). Thầy có muốn chạy thử starter → 32/32 trước khi phát đề để chỉnh mốc thời gian không?
5. **Bài mở rộng Gemini:** tên mô hình cho lớp, và có cần chạy thử `solution/gemini_llm.py` trước khi phát không?
