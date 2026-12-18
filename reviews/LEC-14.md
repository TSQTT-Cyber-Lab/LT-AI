# Phản biện LEC-14 — lần 2
VERDICT: PASS
Điểm: chính xác 4/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi lượt 2: `diff /tmp/tuan-14.bak curriculum/01-lectures/tuan-14.md` (toàn bộ thay đổi của maker); bố cục dự án **tự dựng lại độc lập** vào `/tmp/lec14chk` từ 18 khối mã trong bài (không dùng `/tmp/lec14r2`): `flat/` (mục 3.5, Ví dụ 1–3 như bài trình bày) và `proj/` (`app/__init__.py` rỗng, `app/guard.py` = khối Ví dụ 1 + khối đầu Ví dụ 2, `app/main.py` = khối đầu Ví dụ 4, `tests/test_main.py` = khối sau Ví dụ 4, `Dockerfile`, `compose.yaml`, `.dockerignore`, `eval_an_toan.py` = khối Ví dụ 3). WebFetch W136, W159 ngày 2026-12-18 (công cụ trả bản lưu đệm 2026-12-17 18:46 và 13:00 UTC).

`python scripts/verify.py LEC-14`: **PASS, 0 lỗi, 1 cảnh báo** (1 `[Cần bổ sung tài liệu: ... OWASP 2026 ...]` ở mục 3.3 — hợp lệ, giữ nguyên như lượt 1).

## Kiểm blocking lượt 1 — ĐÃ XỬ LÝ
1. **`app.main` nạp được với import tương đối.** `app/main.py` giờ dùng `from .guard import kiem_dau_vao, kiem_dau_ra, TU_CHOI` (dòng 399), không còn `TestClient`/phần thử. Tái hiện: `importlib.import_module("app.main")` với thư mục gốc trên `sys.path` → nạp được, route `/health`, `/v1/hoi`. Do máy không có `fastapi[standard]` (lệnh `fastapi run` báo `RuntimeError: To use the fastapi command, please install "fastapi[standard]"`), tôi mô phỏng tương đương bằng cách chép **chỉ `app/`** sang thư mục giả `/code` rồi chạy `uvicorn app.main:app` từ đó: khởi động không lỗi, `NHAT_KY` rỗng lúc khởi động (không còn yêu cầu giả), `GET /health` → `{"trang_thai":"ok"}`, lệnh healthcheck của `compose.yaml` (`urllib.request.urlopen`) thoát 0, `POST /v1/hoi` → 200 kèm `X-Request-ID`.
2. **Tests tách riêng.** `tests/test_main.py` import `from app.main import ...`; `python -m pytest -q -s tests/` từ gốc dự án: `2 passed`, 9 dòng in ra **khớp từng ký tự** với khối kết quả dòng 493–505 (dòng thời gian pytest đổi mỗi lần, bài đã ghi chú). Ba `assert` (mã trạng thái, không có SĐT trong nhật ký, chi phí 0.000708) đều đúng.
3. **Dockerfile khớp bố cục theo W136 và W159.** W136 (bản lưu đệm 2026-12-17 18:46): Dockerfile mẫu `WORKDIR /code`, `COPY ./app /code/app`, `CMD ["fastapi", "run", "app/main.py", "--port", "80"]`; cấu trúc `app/__init__.py` + `app/main.py`; "This command will be run from the current working directory, the same `/code` directory you set above with `WORKDIR /code`"; với biến thể một tệp, CLI "will detect automatically that it is a single file and not part of a package". Dockerfile bài: `WORKDIR /code`, `COPY ./app /code/app`, `CMD ["fastapi", "run", "app/main.py", "--port", "8000"]`, `tests/` không vào image — **khớp**; giải thích mục 4 (dòng 610) đúng nguồn. W159 (bản lưu đệm 2026-12-17 13:00): có câu "Searching for package file structure from directories with `__init__.py` files" (trong ví dụ đầu ra `fastapi dev`) và `entrypoint = "backend.main:app"` "equivalent to: `from backend.main import app`" — khớp ghi chú registry. `docker compose config` với `.env` giả: thoát 0. `docker build --check` không chạy được (không có daemon) — bài đã ghi rõ "vẫn chưa build, chưa chạy".

## Kiểm các sửa non-blocking
1. **Cầu dao `so_buoc > MAX_BUOC`** (dòng 106–110, 121–133): chạy lại 7 ca → **khớp từng dòng** với khối 123–131 (buoc=6 → `(True, 'ok')`, buoc=7 → `(False, 'cau_dao')`). Chú thích "tối đa 6 lần gọi tool" giờ đúng nghĩa. Câu 5 (dòng 638) và đáp án (dòng 650) đã đổi sang "lần gọi thứ 6/thứ 7": chạy lại → `(False, 'khong_co_quyen')` và `(False, 'cau_dao')` — đúng. Ca biên `token_da_dung = 20000` → `cau_dao` (vẫn `>=` cho token, nhất quán với "trần").
2. **Regex `(?:\+?84|0)\d{9}`** (dòng 210): Ví dụ 1 chạy lại 6 dòng **khớp từng ký tự** (câu 2 có cả `0912345678` và `+84987654321` → `[SDT] sang [SDT]`); Ví dụ 2 chạy lại 8 dòng khớp (ca F vẫn `lo_pii`). Thử thêm: `84912345678` → che; `0912 345 678` và `84 912345678` → không che, đúng như câu "Giới hạn (đã thử)" ở dòng 260. Không thấy hồi quy: chuỗi 12 chữ số vẫn rơi vào `CCCD` trước (thứ tự dict EMAIL → CCCD → SDT).
3. **Bỏ [W138] sai chỗ**: dòng 162 thứ tự COPY chỉ còn [W136]; câu về `ENV` viết thành "giá trị `ENV` còn trong container [W139] và nằm trong lớp image, có thể bị đọc ra [W138]; **suy ra** không nên đặt khoá API bằng `ENV`" — đúng mức nguồn nói (lượt 1 đã đối chiếu W138 "its value can be dumped", W139 "will persist when a container is run"). Dòng 611 cũng đã sửa tương tự.
4. **Tên Gemini 3.5 Flash với giá**: dòng 155, 401, 514 nêu "Gemini 3.5 Flash" cho 1,50 / 9,00 USD — khớp ghi chú W95 trong registry và Tuần 10.
5. **`/health` thống nhất Tuần 10**: Tuần 10 dòng 453–455 `@app.get("/health")` trả `{"trang_thai": "ok"}`; Tuần 14 dòng 431–433, 488, 586, 690 dùng `/health`, cùng dạng phản hồi. `grep healthz` trên bài: 0 kết quả.
6. **Tên tệp `eval_an_toan.py`** (dòng 330) và **variation selector** (dòng 260: U+FE0F thuộc `Mn`, `lam_sach` không xoá — đã thử, đúng) và **phân bổ thời gian** (dòng 682, 690: giải thích chi tiết Ví dụ 6 chuyển sang phút 60–85 buổi thực hành) — đã xử lý.
7. Các khối không đổi chạy lại vẫn đúng: Ví dụ 3 (trong `flat/`) 5 dòng khớp, mã thoát 1.

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
1. [Ví dụ 3 dòng 335; Ví dụ 6 dòng 538, 543] Khối mã có nhãn "Tệp `eval_an_toan.py`" vẫn ghi `from guard import kiem_dau_vao`, trong khi cây thư mục Ví dụ 6 đặt tệp này ở gốc dự án cạnh `app/` (chú thích "import: from app.guard import kiem_dau_vao"). Đã thử: chép nguyên văn khối Ví dụ 3 vào gốc `proj/` → `ModuleNotFoundError: No module named 'guard'`, **mã thoát 1 — trùng mã thoát của "KHÔNG ĐẠT"**, nên trong CI lỗi import bị đọc nhầm thành "Evals không đạt" mà không ai thấy. Đổi thành `from app.guard import ...` thì chạy đúng (5 dòng, kết luận KHÔNG ĐẠT). Đề xuất: ghi một câu ngay dưới khối Ví dụ 3 ("khi đặt trong bố cục Ví dụ 6, đổi thành `from app.guard import kiem_dau_vao`"), và cân nhắc dùng mã thoát khác (ví dụ 2) cho "không đạt ngưỡng" để phân biệt với lỗi chạy; đồng thời câu ở dòng 543 "`python eval_an_toan.py` ... chạy được theo bố cục này" nên nói rõ là sau khi đổi import.
2. [Dòng 543] Câu "FastAPI CLI ... nạp theo tên module trong package (`backend/main.py` ứng với `from backend.main import app`) [W159]" hơi vượt nguồn: W159 nêu tương đương đó cho `entrypoint` trong `pyproject.toml`, còn câu "Searching for package file structure..." chỉ xuất hiện trong ví dụ đầu ra `fastapi dev`; trang không nói về `fastapi run` với đường dẫn. Kết luận vẫn đúng và có thêm căn cứ ở W136 ("detect automatically that it is a single file and not part of a package", và mẫu chính thức dùng đúng `app/__init__.py` + `fastapi run app/main.py`). Nên dẫn thêm [W136] cho ý này, hoặc gợi ý cách chắc chắn hơn: khai báo `[tool.fastapi] entrypoint = "app.main:app"` [W159].
3. [Dòng 628, Tóm tắt] "trọng tâm đồ án LLM01, 02, 03, 06, 08, 10 [W12]": lựa chọn trọng tâm là của bài (6 mục có trang chi tiết đã đọc), không phải của W12; nên tách: "10 mục theo bảng mục 3.3 [W12]; bài chọn trọng tâm ...".
4. [Registry W12] Còn tồn từ lượt 1 (non-blocking 4): `accessed` của W12 vẫn 2026-12-15, ghi chú chưa có ngày sửa trang 2026-11-03 dù bài ghi "mở lại 2026-12-18". Phiên chính cập nhật bằng `scripts/sources.py` (không sửa tay).
5. [Ví dụ 4, dòng 491] `python -m pytest` (không phải `pytest` trần) là cần thiết để `app` nằm trên `sys.path` khi không có `conftest.py`/cấu hình `pythonpath`; nên thêm nửa câu giải thích để sinh viên không đổi lệnh rồi gặp `ModuleNotFoundError: No module named 'app'`.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Dockerfile/compose vẫn chưa được build ở đâu (không có Docker daemon trên máy biên soạn lẫn máy phản biện). Thầy cần chạy `docker compose up --build` và `curl localhost:8000/health` trên máy lab trước buổi học; `requirements.txt` phải có `"fastapi[standard]"` (dòng 609) — đây là điểm dễ hỏng nhất khi build thật.
2. Giữ nguyên các câu hỏi 2–3 của lượt 1 (giá W95 không có ngày cập nhật; trang OWASP 2026 chưa có PDF chính thức; các ngưỡng TPR/FPR, p95, tỷ lệ lỗi là quy ước của bài).

---

# Phản biện LEC-14 — lần 1
Điểm: chính xác 4/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi kiểm tra: `curriculum/01-lectures/tuan-14.md` (663 dòng, 49.964 ký tự); `curriculum/00-syllabus/clo.json` (CLO5, CLO6, tuần 13–15, A3 components); `curriculum/00-syllabus/de-cuong-chi-tiet.md` (dòng tuần 14 ở mục 5, mục 7.3 rubric A1/A3 T3–T4); bài tuần 6 (mã `json_invalid`), tuần 10 (mục 3.6, Ví dụ 5, giá W95), tuần 11 (mục 3.7 indirect prompt injection), tuần 12 (mục 3.5 quantile, Ví dụ 4), tuần 13 (bước 3 Function Calling, annotations không tin cậy, hẹn "Tuần 14"); `sources/registry.json` (S01, W12, W23, W95, W106, W116, W121, W129–W146); `sources/md/S01-giao-trinh-lap-trinh-ai.md` (dòng 328, 336–338, 408–409).

`python scripts/verify.py LEC-14`: PASS, 0 lỗi, 1 cảnh báo (còn 1 `[Cần bổ sung tài liệu: bản PDF/ngày công bố chính thức OWASP Top 10 for LLM 2026 ...]` ở mục 3.3 — hợp lệ, trang 2026 quả thật trỏ nút PDF về bản 2025).

## Chạy lại mã (Python 3.13.18; FastAPI 0.168.3, Pydantic 2.13.5, httpx 0.29.0; không Docker daemon, không khoá API)
Trích nguyên văn 7 khối `python` ra thư mục tạm `/tmp/rv14`, ghép `guard.py` = khối Ví dụ 1 + khối đầu Ví dụ 2:
- Mục 3.5 `cho_phep`: bài không chép 6 ca thử; dựng lại theo mô tả (khach/u1, chủ đơn u9, khach + huy, tao_phieu chưa/đã xác nhận, buoc=6) → 6 dòng **khớp**.
- Ví dụ 1: 6 dòng **khớp từng ký tự**.
- Ví dụ 2: 8 dòng **khớp từng ký tự**.
- Ví dụ 3: 5 dòng **khớp từng ký tự**, mã thoát = 1 đúng như bài nói.
- Ví dụ 4: 10 dòng **khớp từng ký tự** (`[200, 200, 200, 503, 200, 422] True`, token vào 58 / ra 69, 0.000708 USD).
- Câu 3 (bỏ `lam_sach`): câu 4 và câu 5 chuyển `chan` → `cho_qua`, các câu khác giữ nguyên — đáp án đúng.
- Câu 5: `(False, 'khong_co_quyen')` và `(False, 'cau_dao')` — đáp án đúng.

## Tính lại số liệu bằng Python (pandas `Series.quantile`, nội suy tuyến tính mặc định)
| Mục | Bài ghi | Tính lại |
|---|---|---|
| Ví dụ 5 trung bình / p50 / p95 | 1355 / 920 / 4390 ms | 1355.0 / 920.0 / 4390.000000000001 |
| Ví dụ 5 p95 thành công (n = 18) | 1133,5 ms | 1133.4999999999998 |
| Ví dụ 5 tỷ lệ lỗi | 10% | 0.1 |
| Ví dụ 5 chi phí/yêu cầu, 18 yêu cầu, tháng 30.000 | 0,003795 / 0,06831 / 113,85 USD | khớp; token 26.100 / 3.240 khớp; tỷ phần token ra 42,7% khớp |
| Ví dụ 4 chi phí, tỷ phần ra | 0,000708 USD; 87,7% | 0.000708; 0.8771 |
| Ví dụ 3 TPR / FPR | 70% / 10% | 7/10, 1/10 |
| Câu 6 | 88% / 7,5% | 0.88 / 0.075 |
| Câu 7 p50 / p95 / p95 thành công | 800 / 2330 / 892 ms | 800.0 / 2330 / 892.0 |
| Câu 8 | 0,00795 → 397,50; 0,00435 → 217,50; 45,3% | khớp (0.4528) |

## Kiểm Dockerfile / compose.yaml
- `compose.yaml` chép ra thư mục tạm (kèm `.env` giả `DUMMY=1`): `docker compose config` (Compose v5.8.1) thoát 0; `env_file`, `environment`, `restart: unless-stopped`, `healthcheck` dạng `CMD`, `ports "8000:8000"` hợp lệ. Khớp W141 (restart 4 giá trị; `depends_on ... condition: service_healthy` có trong ví dụ), W142 (phần tử đầu `NONE`/`CMD`/`CMD-SHELL`; ví dụ dùng `curl`), W143 (`env_file: .env` dạng chuỗi hợp lệ, đường dẫn tương đối tính từ thư mục file Compose, `environment` ghi đè).
- `Dockerfile`: `docker build --check` không chạy được (không có daemon). Đối chiếu thủ công: cú pháp exec form `CMD [...]`, `ARG UID=10001`, lệnh `adduser` khớp nguyên văn các cờ của mẫu `docker init` (W140), `WORKDIR` tự tạo, `ENV` còn trong container, `EXPOSE` không publish, chỉ `CMD` cuối có hiệu lực (W139). Cú pháp đúng. Lỗi nằm ở cách ghép mã vào image — xem blocking 1.

## Đối chiếu trích dẫn (WebFetch 2026-12-18; công cụ trả bản lưu đệm, ghi ngày lưu)
1. [W12] (lưu đệm 2026-12-17 12:47 UTC): 10 mục **đúng tên và đúng thứ tự nguyên văn**: LLM01:2026 Prompt Injection; LLM02:2026 Sensitive Information Disclosure; LLM03:2026 Excessive Agency; LLM04:2026 Supply Chain; LLM05:2026 Data and Model Poisoning; LLM06:2026 Unbounded Consumption; LLM07:2026 Misinformation; LLM08:2026 Hidden Context Exposure; LLM09:2026 Vector and Embedding Weaknesses; LLM10:2026 Improper Output Handling. Sửa lần cuối 2026-11-03, không có ngày công bố; "Download PDF Guide" trỏ tới `/resource/owasp-top-10-for-llm-applications-2025/`. Bảng mục 3.3, Tóm tắt và Câu 2 **khớp**.
2. [W129] (lưu đệm 2026-12-17; sửa 2026-10-27): định nghĩa đủ các loại đầu vào (văn bản, nội dung truy xuất, đầu ra tool, ảnh/âm thanh, bộ nhớ); "no architectural distinction between instructions and data"; trực tiếp/gián tiếp; "no reliable prevention mechanism exists today", phòng thủ theo kiến trúc; biện pháp: giới hạn vai trò, schema chặt kiểm trong mã, lọc mọi phương thức, khoá ngoài mô hình, loại Unicode vô hình, người duyệt hành động đặc quyền, Rule of Two, ghi bộ nhớ là đặc quyền, ghim/ký MCP server, kiểm thử kẻ tấn công thích nghi. Khớp mục 3.2. (Vùng chat-widget có văn bản dạng chỉ dẫn: coi là dữ liệu, bỏ qua.)
3. [W130] (lưu đệm 2026-12-18): các kênh (đối số tool, reasoning trace, đoạn truy xuất, log, embedding, kênh phụ); "classifiers ... regex fails"; scrub logs trước APM; chỉ gửi trường cần; phân quyền trong truy vấn chỉ mục; không để bí mật trong system prompt. Khớp mục 3.3, 3.4, 3.7.
4. [W131] (lưu đệm 2026-12-17): 3 nguyên nhân; tối thiểu tool/chức năng/quyền, tránh tool mở (shell, URL tuỳ ý), chạy trong ngữ cảnh người dùng, người duyệt, complete mediation "in code or policy rather than relying on the LLM", giám sát/rate limit chỉ hạn chế thiệt hại. Khớp mục 3.3, 3.5.
5. [W132] (lưu đệm 2026-12-17): Denial of Wallet, large-context abuse, thinking-token exhaustion, agent–tool loops; kiểm kích thước trước suy luận, "non-overridable budget ceilings", phát hiện vòng lặp, circuit breaker (bước, độ sâu, thời gian, chi phí). Khớp.
6. [W133] (lưu đệm 2026-12-17): ngữ cảnh ẩn gồm system prompt, chỉ dẫn, chính sách truy xuất, schema tool; không nhúng bí mật; phân quyền tất định ngoài LLM; không nhắc mục 2025 "System Prompt Leakage" (chỉ dùng cụm từ trong Example 3). Bài ghi "không nhắc mục ... của bản 2025" — đúng.
7. [W134] (lưu đệm 2026-12-17): shell/eval, XSS từ Markdown/JS, SQL injection, rò dữ liệu qua ảnh Markdown tự tải; zero trust, mã hoá theo ngữ cảnh + CSP, truy vấn tham số hoá, tắt tự tải ảnh/chỉ cho origin tin cậy. Khớp.
8. [W136] (lưu đệm 2026-12-17): Dockerfile mẫu `FROM python:3.14`, `WORKDIR /code`, chép requirements trước, `--no-cache-dir --upgrade`, `COPY ./app /code/app`, exec form `["fastapi","run","app/main.py","--port","80"]`, tắt êm/lifespan, `--proxy-headers`; cấu trúc `app/__init__.py` + `app/main.py`. Khớp.
9. [W137]: 4 ý (mọi request/response, `@app.middleware("http")` + `call_next`, `perf_counter` chính xác hơn, middleware thêm sau cùng là ngoài cùng). Khớp nguyên văn.
10. [W138] (lưu đệm 2026-12-17): tag mutable → ghim digest; `USER` không root "if a service can run without privileges"; `ENV` giữ trong layer, "its value can be dumped"; `.dockerignore`. **Trang không nói thẳng về bí mật và không hướng dẫn thứ tự COPY cụ thể** — xem non-blocking 3.
11. [W139] (lưu đệm 2026-12-17): FROM thiếu tag → `latest`; WORKDIR tự tạo; ENV "will persist when a container is run"; EXPOSE "doesn't actually publish the port"; "only the last one takes effect". Khớp.
12. [W140] (lưu đệm không rõ ngày): `python:${PYTHON_VERSION}-slim`, hai `ENV`, `adduser` UID 10001 đúng cờ, `USER appuser`, `EXPOSE 8000`, compose `build.context: .` + `ports`, `docker compose up --build`, `.dockerignore` có `**/.git`, `**/.env`, `**/__pycache__`, `**/.venv`. Khớp.
13. [W144] (lưu đệm 2026-10-26): định nghĩa "validate and filter content at key points"; tất định vs mô hình; thứ tự xếp lớp 4 bước; PIIMiddleware redact/mask/hash/block; HumanInTheLoopMiddleware; `after_agent` chạy một lần trên đầu ra cuối. Khớp.
14. [W145] (lưu đệm 2026-11-02): `prompt_token_count`, `candidates_token_count`, `thoughts_token_count`, `total_token_count`; thinking tokens tính vào phần phản hồi. [W146] (lưu đệm 2026-11-02): "a token is equivalent to about 4 characters". Khớp.
15. [W95] (lưu đệm không rõ ngày): 1,50 / 9,00 USD là Gemini 3.5 Flash, "Output price (including thinking tokens)", không có ngày cập nhật. Khớp (bài không nêu tên mô hình — non-blocking 5).
16. [S01] dòng 328 (định nghĩa Guardrails, trích nguyên văn khớp), 336 ("container hóa toàn bộ ứng dụng bằng Docker"), 337 ("Start with evals", độ trễ, tỷ lệ lỗi, chi phí token, chất lượng phản hồi), 338 (streaming, trích dẫn, trạng thái chờ), 408 (tiêu chí 3 "Chặn thành công các kịch bản tiêm nhiễm lệnh / rò rỉ dữ liệu nhạy cảm"), 409 (tiêu chí 4 "Đóng gói Docker chạy ổn định chỉ với một lệnh khởi chạy"). Khớp.

## Căn chỉnh và liên tục
- Frontmatter CLO5, CLO6 = clo.json tuần 14; 3 chủ đề tuần 14 (guardrails + prompt injection; OWASP 2026; Docker, Evals, giám sát, UX) đều có mục riêng. Mục tiêu Bloom 2–6 có hoạt động tương ứng: Ví dụ 3 và 5 đạt mức "Đánh giá" của CLO5 (kết luận phát hành + đề xuất có căn cứ); Ví dụ 6 và Câu 10 phục vụ "Thiết kế" của CLO6. Lab và tự học khớp nguyên văn dòng tuần 14 của đề cương; Câu 10 chấm theo T3 = 2,5 điểm, đúng mục 7.3.
- Tham chiếu chéo đúng: Tuần 6 `json_invalid`; Tuần 10 mục 3.6 TestClient; Tuần 11 mục 3.7 hẹn "Guardrails và đối chiếu OWASP ở Tuần 14"; Tuần 12 mục 3.5 quantile và Ví dụ 4; Tuần 13 "bước 3", annotations không tin cậy, tool `tra_cuu_don_hang`/`tao_phieu_ho_tro`.

## Vấn đề bắt buộc sửa (blocking)
1. [Ví dụ 6, dòng 510–514 và 540; mã Ví dụ 4 dòng 396, 457–470] Đóng gói như mô tả **sẽ không khởi động được**, trái với mục tiêu "chạy bằng một lệnh" (T4) — bằng chứng: bài đặt `app/main.py` = Ví dụ 4 (có dòng `from guard import kiem_dau_vao, kiem_dau_ra, TU_CHOI`), `app/guard.py`, `app/__init__.py`, và chạy `CMD ["fastapi", "run", "app/main.py", ...]`. FastAPI CLI tìm cấu trúc package theo các thư mục có `__init__.py` và nạp module theo tên package (tài liệu FastAPI CLI: entrypoint `backend.main:app` tương đương `from backend.main import app`), tức nạp `app.main` với `/code` trên `sys.path`. Tôi tái hiện đúng bố cục đó và nạp `app.main` với thư mục cha trên `sys.path`: `ModuleNotFoundError: No module named 'guard'` (không chạy được bản thân lệnh `fastapi` vì máy không có `fastapi[standard]`, nhưng cơ chế nạp được tài liệu mô tả như trên). Ngoài ra, nếu chép nguyên Ví dụ 4 thì phần `client = TestClient(app)` + 6 yêu cầu thử + `print` (dòng 457–470) chạy mỗi lần container khởi động, kể cả yêu cầu cố ý gây 503, và đổ dữ liệu giả vào `NHAT_KY`. — Đề xuất: trong `app/main.py` dùng `from .guard import ...` (hoặc `from app.guard import ...`); tách phần kiểm thử Ví dụ 4 thành `tests/test_main.py` (hoặc khối `if __name__ == "__main__":`) và nói rõ "`app/main.py` = phần định nghĩa ứng dụng của Ví dụ 4, không gồm phần thử"; sau khi sửa, chạy lại Ví dụ 4 theo bố cục package (ví dụ `python -c "import app.main"` từ thư mục gốc dự án) để có bằng chứng.

## Góp ý nên sửa (non-blocking)
1. [Mục 3.5, dòng 106–110; Câu 5] Ngữ nghĩa `so_buoc` lệch một bước: các ca thử đánh số lần gọi đầu là `buoc=1`, với `MAX_BUOC = 6` và điều kiện `>=` thì chỉ cho 5 lần gọi tool, trong khi chú thích "cầu dao cho một lượt agent" gợi ý tối đa 6. Câu 5 lại dùng "đã dùng 5 bước". Nên định nghĩa rõ `so_buoc` = số bước đã dùng trước lần gọi này (lần đầu = 0) hoặc đổi chú thích.
2. [Ví dụ 1, dòng 203–207] Regex PII chỉ bắt SĐT dạng `0xxxxxxxxx` liền; bỏ sót `+84912345678`, `84912345678` (đã thử: không che), số có dấu cách/chấm; mẫu 12 chữ số có thể che nhầm mã khác. Nên thêm một câu vào phần Phân tích hoặc vào bảng Lỗi thường gặp, nối với khuyến nghị "không chỉ regex" của W130.
3. [Dòng 158, 582, 594] Trích [W138] cho "chép requirements trước để dùng cache" và "không đặt bí mật bằng `ENV`": W138 chỉ nói giá trị `ENV` nằm trong layer và "can be dumped", không nói thẳng về bí mật, không hướng dẫn thứ tự COPY. Thứ tự COPY đã có W136; với bí mật nên viết "suy ra từ W138: giá trị ENV còn trong lớp image" (dòng 594 đã viết đúng kiểu này).
4. [Dòng 14; registry W12] Bài ghi W12 "mở lại 2026-12-18" và dẫn ngày sửa 2026-11-03, nhưng `accessed` của W12 trong registry vẫn là 2026-12-15 và ghi chú chưa có ngày sửa trang. Phiên chính nên cập nhật bằng `scripts/sources.py` (không sửa tay).
5. [Mục 3.7, dòng 151; Ví dụ 4, 5] Nêu tên mô hình ứng với giá 1,50 / 9,00 USD (Gemini 3.5 Flash theo W95, như Tuần 10 đã ghi) để sinh viên biết số liệu chi phí thuộc mô hình nào.
6. [Mục 9, dòng 659] Bảng lab gọi `eval_an_toan.py`, nhưng Ví dụ 3 không đặt tên tệp. Ghi tên tệp ở đầu khối mã Ví dụ 3.
7. [Ví dụ 4, 6] Endpoint sức khoẻ là `/healthz`, Tuần 10 Ví dụ 5 dùng `/health`. Nên thống nhất hoặc nói rõ lý do đổi, vì Tuần 14 nói "ghép vào dịch vụ FastAPI của Tuần 10".
8. [Mục 3.4, Ví dụ 1] OWASP LLM01 nêu loại zero-width, tag-block **và variation selector**; nhóm `Cf` không gồm variation selector (U+FE00–FE0F thuộc `Mn`). `bo_dau` loại `Mn` khi so khớp, nhưng `van_ban` gửi cho LLM vẫn giữ chúng. Một câu nhắc giới hạn là đủ.
9. [Mục 9, buổi lý thuyết 87–100] 13 phút cho mục 3.8–3.9, Ví dụ 6, tóm tắt, mục 5 và giao tự học là chật; cân nhắc chuyển giải thích chi tiết Ví dụ 6 sang đầu buổi thực hành (phút 60–85 đã có viết Dockerfile).

## Câu hỏi cho giảng viên (cần con người quyết)
1. Máy phòng lab có Docker daemon không? Bài và lab tuần 14 giả định chạy được `docker compose up --build`; Dockerfile/compose chưa từng được build ở đâu.
2. Giá Gemini (W95, không có ngày cập nhật) và trang OWASP 2026 (chưa có PDF chính thức, nút PDF trỏ về bản 2025) cần kiểm lại trước buổi học; thầy có muốn sinh viên đọc thêm trang chi tiết LLM04, LLM05, LLM07, LLM09 (bài chưa đọc) trước khi làm bảng đối chiếu cho đồ án không?
3. Các ngưỡng "≥5/20 câu Evals là ca an toàn", "TPR ≥ 90%, FPR ≤ 10%", "p95 > 3 s, lỗi > 2%" là quy ước của bài, không có trong S01 hay đề cương — thầy xác nhận có dùng làm yêu cầu cho T3 không.
