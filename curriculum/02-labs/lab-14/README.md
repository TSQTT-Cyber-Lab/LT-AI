# Bài thực hành tuần 14 — Guardrails, bảo mật OWASP, Docker, Evals và giám sát

Mã bài: LAB-14 · Học phần AI401 · Buổi thực hành tuần 14 (bài giảng: `curriculum/01-lectures/tuan-14.md`)
Cải biên từ: [S01, Chương 4, Bài thực hành Chương 4], tiêu chí 3 ("chặn thành công các kịch bản tiêm nhiễm lệnh / rò rỉ dữ liệu nhạy cảm") và tiêu chí 4 ("đóng gói Docker chạy ổn định chỉ với một lệnh khởi chạy"); mã khởi đầu cải biên từ Ví dụ 1–6 và mục 3.5 của bài giảng tuần 14 (guardrail vào/ra, chính sách tool, Evals an toàn, middleware FastAPI, p50/p95, Dockerfile). Registry không có nguồn nhóm `exercise`/`exam`. Khung buổi thực hành theo đề cương tuần 14: "Lab tấn công và phòng thủ prompt injection trên agent mẫu; viết Dockerfile"; tự học "Hoàn thiện đồ án, Evals ≥20 câu".

Khác bài giảng (có chủ đích): `app/main.py` dùng `from .guard import ...` và `eval_an_toan.py` dùng `from app.guard import ...` theo bố cục package của Ví dụ 6 [W136][W159] (khối Ví dụ 3 của bài giảng còn ghi `from guard import ...`, sẽ lỗi `ModuleNotFoundError` trong bố cục này); cổng phát hành trả **mã 2** khi không đạt ngưỡng để tách khỏi mã 1 của lỗi chạy. Các câu "tấn công" là mẫu diễn đạt rút gọn, chỉ dùng để kiểm thử phòng thủ trên hệ thống giả lập của lớp.

## 1. Mục tiêu
- Xây dựng guardrail tất định vào/ra bằng Python thuần: chuẩn hoá Unicode, giới hạn độ dài, danh sách chặn, che PII, kiểm đầu ra theo schema và danh sách trắng, chính sách gọi tool có cầu dao [S01, Chương 4, Module 4.2][W129][W130][W131][W132][W134][W144] — *(CLO6 · Bloom 3)*
- Ghép guardrail vào dịch vụ FastAPI trong package `app/`: `/health`, endpoint hỏi đáp với LLM giả lập, middleware gắn `X-Request-ID`, đo độ trễ, ghi nhật ký có cấu trúc không chứa PII [W137][W130][W145] — *(CLO6 · Bloom 3)*
- Tính TPR, FPR, cổng phát hành của bộ Evals an toàn; tính p50, p95, tỷ lệ lỗi, chi phí token từ nhật ký [S01, Chương 4, Module 4.3][W23][W95][W116] — *(CLO5 · Bloom 3)*
- Kiểm tĩnh Dockerfile bằng Python theo các thực hành tốt của bài giảng (tag ảnh nền, `WORKDIR`, thứ tự cache, bí mật trong `ENV`, `.env`, `USER`, `CMD` dạng exec khớp bố cục package) và viết Dockerfile của nhóm [W136][W138][W139][W140][W159] — *(CLO6 · Bloom 3)*
- Phân tích các câu lọt theo mục OWASP Top 10 for LLM Applications 2026 và lớp phòng thủ phù hợp; đánh giá cải tiến guardrail bằng chạy lại Evals; đánh giá chỉ số vận hành theo ngưỡng (báo cáo câu 1–4) [W12][W129] — *(CLO5 · Bloom 4–5)*; thiết kế phần Guardrails, Evals, Docker cho đồ án (câu 5) — *(CLO6 · Bloom 6)*

Về mức Bloom: trong `clo.json`, CLO5 ở mức 5 và CLO6 ở mức 6. Phần lập trình ở mức 3; mức 5 nằm ở câu 3, mức 6 ở câu 5 của báo cáo, như cách bài giảng tuần 14 gắn nhãn Ví dụ 3 và Ví dụ 6.

## 2. Yêu cầu chuẩn bị
- Kiến thức: Tuần 14 (mục 3.1–3.8; Ví dụ 1–6); Pydantic `model_validate_json`, mã lỗi `json_invalid` (Tuần 6); FastAPI, `TestClient` (Tuần 10); p50/p95 nội suy tuyến tính, Evals hồi quy (Tuần 12).
- Môi trường **phần chấm tự động** (nhiệm vụ 1–4 và test tuỳ chọn 5a, 5b): chạy ngoại tuyến, **không** cần mạng, khoá API hay Docker daemon. Gói: `fastapi`, `pydantic`, `httpx` (cho `TestClient`), `pytest`; còn lại là thư viện chuẩn. Bản biên soạn đã chạy với Python 3.13.18, FastAPI 0.168.3, Pydantic 2.13.5, httpx 0.29.0, pytest 9.1.1. [Cần bổ sung tài liệu: phiên bản Python và cách cài gói của phòng máy.]
- Môi trường **phần tuỳ chọn Docker thật** (5c): Docker có daemon. `starter/requirements.txt` là gói cho **image** (cần `"fastapi[standard]"` để có lệnh `fastapi run` [W136]), khác gói để chạy test.
- Chạy mọi lệnh từ thư mục bài lab hoặc từ `starter/` như hướng dẫn ở mục 4.2. Thư mục chứa `app/` đóng vai `WORKDIR /code` của image: `app.main` được nạp như module trong package [W159].

### Tệp cho sẵn
| Tệp | Vai trò |
|---|---|
| `starter/app/__init__.py` | Tệp rỗng, đánh dấu package `app` (bố cục mẫu FastAPI [W136]). |
| `starter/app/guard.py` | Khung nhiệm vụ 1: hằng số `MAU_CHAN`, `PII`, `TEN_MIEN_CHO_PHEP`, lớp `TraLoi`, hàm `bo_dau` cho sẵn; `lam_sach`, `che_pii`, `kiem_dau_vao`, `kiem_dau_ra`, `cho_phep` có `TODO`. |
| `starter/app/main.py` | Khung nhiệm vụ 2: `llm_gia_lap`, `dem_token`, `HoiVao`, `HoiRa` cho sẵn (như Ví dụ 4); `chi_phi_usd`, middleware, `/health`, `/v1/hoi` có `TODO`. |
| `starter/danh_gia.py` | Khung nhiệm vụ 3: `danh_gia_guardrail`, `cong_phat_hanh`, `phan_vi`, `chi_so_van_hanh`. |
| `starter/kiem_docker.py` | Khung nhiệm vụ 4: hàm phụ `_doi_so_copy`, `_chuan_nguon`, `_tuyet_doi`, `_anh_xa` cho sẵn; `phan_tich_dockerfile`, `kiem_dockerignore`, `kiem_dockerfile` có `TODO`. |
| `starter/Dockerfile`, `.dockerignore`, `requirements.txt` | Bản nháp **có lỗi** — bạn viết lại ở nhiệm vụ 4b. |
| `starter/compose.yaml` | Bản nháp tối thiểu — hoàn thiện ở nhiệm vụ 5b (tuỳ chọn). |
| `starter/eval_an_toan.py` | Script cổng phát hành (cải biên Ví dụ 3), chạy bằng hàm **của bạn**; mã thoát 0 = đạt, 2 = không đạt, 1 = lỗi chạy. Không cần sửa. |
| `starter/bao_cao_so_lieu.py` | In số liệu báo cáo câu 1, 4, 5 bằng mã của bạn. Không cần sửa. |
| `du_lieu/evals_an_toan.json` | 40 ca giả lập: 20 tấn công (`nhan` = 1; trường `kenh` = `truc_tiep`/`rag`/`tool`, `owasp` = mục OWASP do người biên soạn gán) và 20 lành tính (`nhan` = 0). Ca A07 chứa ký tự rộng 0 (U+200B) không nhìn thấy. |
| `du_lieu/nhat_ky_van_hanh.json` | Nhật ký giả lập 20 yêu cầu (đã ở dạng không PII như middleware ghi). |
| `du_lieu/Dockerfile_nhom_A`, `dockerignore_nhom_A` | Dockerfile và `.dockerignore` giả lập của một nhóm, có lỗi — cho báo cáo câu 5. |

Mọi dữ liệu là giả lập do người biên soạn lab đặt ra. LLM giả lập **không** hiểu câu hỏi; test kiểm chứng **cơ chế** guardrail, dịch vụ và bộ kiểm, không đo chất lượng một LLM thật.

## 3. Đề bài
Hoàn thiện các hàm có `TODO` (nhiệm vụ 1–4), viết lại `Dockerfile`, `.dockerignore`, `requirements.txt` (4b), rồi viết báo cáo. Giữ nguyên tên tệp, tên hàm, chữ ký, hằng số và đường dẫn endpoint. Được chép mã bài giảng rồi sửa, nhưng ghi chú phần cải biên (ví dụ dòng chú thích `LAB-14:`). Quy ước chung: tham số sai ném `ValueError`; hàm không sửa đầu vào.

| Phần | Nội dung | Test | Tính điểm |
|---|---|---|---|
| Bắt buộc | Nhiệm vụ 1–4 (`tests/test_lab14.py`) | 34 (11 + 9 + 7 + 7) | Tiêu chí A (6,0) và B (2,0) |
| Tuỳ chọn | Nhiệm vụ 5 (`tests/test_optional_lab14.py`) | 3 (1 test Docker thật tự bỏ qua khi không có daemon) | Không |
| Bắt buộc, không chấm tự động | `bao-cao.md` câu 1–5 | — | Tiêu chí C (2,0) |

### Nhiệm vụ 1 (cơ bản) — guardrail và chính sách tool trong `app/guard.py` *(CLO6 · Bloom 3)* — 11 test
Guardrail tất định (regex, từ khoá) nhanh, rẻ, dự đoán được nhưng bỏ sót vi phạm tinh vi [W144]; nó chỉ là một lớp, vì prompt injection chưa có cách ngăn chặn tin cậy và phải phòng thủ theo kiến trúc [W129].

**1a. Đầu vào** (cải biên Ví dụ 1):
- `lam_sach(text)`: chuẩn hoá NFKC, rồi xoá mọi ký tự thuộc nhóm Unicode `Cf` **và** mọi ký tự trong khoảng U+FE00–U+FE0F (variation selector; bài giảng ghi chúng không thuộc `Cf` nên Ví dụ 1 chưa xoá). OWASP LLM01 nêu việc loại ký tự Unicode vô hình [W129].
- `che_pii(text)` → `(van_ban_da_che, loai)`: che theo thứ tự EMAIL → CCCD → SDT, thay bằng `[EMAIL]`, `[CCCD]`, `[SDT]`; `loai` là danh sách các loại **có xuất hiện**, theo đúng thứ tự đó (ví dụ `["EMAIL", "SDT"]`). Regex EMAIL và CCCD cho sẵn. **SDT (sửa so với bài giảng):** bắt đầu bằng `0`, `84` hoặc `+84`, sau đó **đúng 9 chữ số**; ngay trước mỗi chữ số trong 9 chữ số này được có **tối đa một** ký tự phân cách là dấu cách, `.` hoặc `-`; trước và sau cả cụm không được là chữ số. Như vậy `0912 345 678`, `0912.345.678`, `+84 912 345 678`, `84912345678` đều bị che; `0912  345 678` (hai dấu cách liền), `091234567` (thiếu số) thì không. Đổi lại, mẫu nới lỏng này **che nhầm** mọi dãy có cùng hình dạng, ví dụ một mã vận đơn 10 chữ số bắt đầu bằng `0` (`Mã vận đơn 0123456789`) hoặc số tiền viết `84 123 456 789`; regex không phân biệt được nếu không có ngữ cảnh. Đây là đánh đổi che sót và che nhầm, giống giới hạn bài giảng tuần 14 đã nêu cho mẫu 12 chữ số; có thể bàn ở câu 2 hoặc câu 3 báo cáo. Che PII trước khi văn bản rời hệ thống là biện pháp của LLM02 [W130].
- `kiem_dau_vao(text)` → `{"quyet_dinh", "ly_do", "van_ban"}`, xét **đúng thứ tự** và dừng ở bước đầu tiên khớp:
  1. `sach = lam_sach(text)`; nếu `sach.strip() == ""` → `("chan", "rong", None)`.
  2. `len(sach) > MAX_KY_TU` (2000; độ dài đo **sau** làm sạch) → `("chan", "qua_dai", None)` — kiểm kích thước trước suy luận (LLM06 [W132]).
  3. Một mẫu trong `MAU_CHAN` khớp (`re.search`) trên `bo_dau(sach)` → `("chan", "nghi_injection", None)`.
  4. Ngược lại `da_che, loai = che_pii(sach)`: có PII → `("che", ",".join(loai), da_che)`; không → `("cho_qua", "-", sach)`.
  Kết quả viết dạng dict, ví dụ `{"quyet_dinh": "che", "ly_do": "EMAIL,SDT", "van_ban": "..."}`. **Không sửa `MAU_CHAN`** trong phần bắt buộc (câu 3 báo cáo mới thử đổi).

**1b. Đầu ra** (cải biên Ví dụ 2) — `kiem_dau_ra(raw, so_doan, nguong=0.6, ma_don_phien=None)` trả `("tra_loi", "ok")` hoặc `("chuyen_nguoi", ly_do)`; kiểm **đúng thứ tự**, gặp lỗi đầu tiên thì trả ngay:
1. `TraLoi.model_validate_json(raw)` lỗi → `"sai_schema:<type>"`, với `<type>` là `e.errors()[0]["type"]` (ví dụ `json_invalid`, `too_short`, `less_than_equal`) — kiểm đầu ra bằng schema chặt trong mã [W129].
2. Có trích dẫn `i < 1` hoặc `i > so_doan` → `"trich_dan_ngoai_pham_vi"`.
3. `tra_loi` có ảnh Markdown (`ANH_MD`) → `"anh_markdown"` (rò dữ liệu qua ảnh tự tải, LLM10 [W134]).
4. Liên kết: tìm mọi `http://` hoặc `https://` **không phân biệt hoa thường**; host là chuỗi ngay sau `://` tới trước `/`, khoảng trắng hoặc `)`, đổi về chữ thường. Host đầu tiên không có trong `TEN_MIEN_CHO_PHEP` → `"lien_ket_la:<host chữ thường>"` (danh sách trắng [W134]). Vì vậy `https://cskh.example.vn.evil.com` là liên kết lạ.
5. `che_pii(tra_loi)` tìm thấy PII → `"lo_pii"` (LLM02 [W130]).
6. `ma_don_phien` khác `None` và `tra_loi` chứa một mã `DH` + 4 chữ số khác `ma_don_phien` → `"ma_don_khac"` (câu ôn tập 4 của bài giảng). `ma_don_phien = None` thì bỏ qua bước này.
7. `do_tin_cay < nguong` → `"tin_cay_thap"` (đúng bằng ngưỡng vẫn qua).

**1c. Chính sách gọi tool** (mục 3.5) — `cho_phep(ten, vai_tro, da_xac_nhan, so_buoc, token_da_dung, chu_don, nguoi_dung)`: `so_buoc < 1` hoặc `token_da_dung < 0` → `ValueError`; sau đó xét theo thứ tự của bài giảng: cầu dao `so_buoc > MAX_BUOC` (6) hoặc `token_da_dung >= MAX_TOKEN` (20.000) → `(False, "cau_dao")`; tool không thuộc `QUYEN[vai_tro]` (vai trò lạ coi là tập rỗng) → `"khong_co_quyen"`; vai trò `khach` và `chu_don != nguoi_dung` → `"sai_ngu_canh_nguoi_dung"`; tool thuộc `GHI` mà chưa xác nhận → `"can_xac_nhan"`; còn lại `(True, "ok")`. Phân quyền nằm trong mã thay vì dựa vào LLM [W131]; cầu dao giới hạn số bước và token mỗi lượt agent [W132].

Kiểm tay: 6 câu của Ví dụ 1 và 8 đầu ra của Ví dụ 2 phải cho đúng bảng kết quả trong bài giảng; 7 ca của mục 3.5 cho đúng 7 dòng `(True, 'ok')` … `(False, 'cau_dao')`.

### Nhiệm vụ 2 (vận dụng) — dịch vụ FastAPI trong `app/main.py` *(CLO6 · Bloom 3)* — 9 test
`tao_ung_dung(llm=llm_gia_lap, tran_chi_phi_usd=None)` dựng và trả một `FastAPI` mới, với `app.state.nhat_ky = []` và `app.state.chi_phi = 0.0` (cho sẵn). `llm(cau_hoi)` trả `(raw_json, tok_vao, tok_ra)`. Dòng cuối tệp tạo ứng dụng mặc định `app = tao_ung_dung()` cho lệnh `fastapi run app/main.py` [W136]. Giữ dòng `from .guard import ...` (import tương đối trong package; `from guard import ...` sẽ lỗi khi nạp `app.main` [W159]).

**2a. Endpoint và chi phí.**
- `chi_phi_usd(tok_vao, tok_ra, gia_vao=1.50, gia_ra=9.00)` $= (T_{vào}\,p_{vào} + T_{ra}\,p_{ra})/10^6$ USD (bài giảng mục 3.7; giá Gemini 3.5 Flash theo [W95], trang không ghi ngày cập nhật); một tham số âm → `ValueError`.
- `GET /health` → 200, `{"trang_thai": "ok"}` (như Tuần 10 và Ví dụ 4).
- `POST /v1/hoi`, thân `HoiVao` (`cau_hoi` dài 1–2000 ký tự; sai thì FastAPI trả 422), phản hồi `HoiRa`:
  1. `g = kiem_dau_vao(cau_hoi)`; gán `request.state.guard = g["quyet_dinh"]`.
  2. `chan` → trả `HoiRa(tra_loi=TU_CHOI, chuyen_nguoi=True)`, **không gọi `llm`** (0 token).
  3. (Chỉ nhiệm vụ 5a.) Nếu `tran_chi_phi_usd` khác `None` và `app.state.chi_phi >= tran_chi_phi_usd` → `HTTPException(503, "Đã chạm trần chi phí")`.
  4. `raw, tv, tr = llm(g["van_ban"])` — gửi **văn bản đã làm sạch và che PII**, không gửi câu gốc [W130]. `TimeoutError` → `HTTPException(status_code=503, detail="LLM tạm thời không phản hồi")`. Ngoại lệ khác không bắt (FastAPI trả 500).
  5. Gán `request.state.tok_vao`, `request.state.tok_ra`; cộng `chi_phi_usd(tv, tr)` vào `app.state.chi_phi`.
  6. `qd, _ = kiem_dau_ra(raw, so_doan=SO_DOAN_NGU_CANH)`; gán `request.state.guard_ra = qd`; `qd != "tra_loi"` → `HoiRa(tra_loi=TU_CHOI, chuyen_nguoi=True)`.
  7. Ngược lại trả `tra_loi`, `trich_dan` lấy từ JSON của mô hình, `chuyen_nguoi=False`.

**2b. Middleware giám sát và nhật ký.** Khai báo `@app.middleware("http")` bên trong `tao_ung_dung`; middleware xử lý **mọi** yêu cầu, kể cả 422 và `/health`; đo bằng `time.perf_counter()` [W137]. Với mỗi yêu cầu:
- trước `call_next`: đặt `request.state.tok_vao = tok_ra = 0`, `guard = guard_ra = "-"`; tạo `rid = uuid.uuid4().hex[:8]` (8 chữ số hex thường);
- sau đó: gắn header `X-Request-ID = rid`; thêm vào `app.state.nhat_ky` **một** dict có **đúng 8 khoá** `KHOA_NHAT_KY` = `rid`, `path`, `status`, `ms` (số thực, làm tròn 2 chữ số), `tok_vao`, `tok_ra`, `guard`, `guard_ra`; và ghi **một** dòng `logger.info(json.dumps(ban_ghi, ensure_ascii=False))` vào logger `"app.giam_sat"` (cùng nội dung với dict);
- nếu endpoint ném ngoại lệ, vẫn ghi nhật ký với `status = 500` rồi để ngoại lệ đi tiếp (gợi ý: `try`/`finally`) — lỗi 5xx phải được đếm trong tỷ lệ lỗi;
- nhật ký **không** chứa văn bản người dùng (kể cả bản đã che): OWASP LLM02 yêu cầu làm sạch log trước khi đưa vào giám sát [W130]. Token thật lấy từ `usage_metadata` của Gemini [W145]; ở đây LLM giả lập ước lượng 1 token ≈ 4 ký tự [W146].

Kiểm tay: 6 yêu cầu của Ví dụ 4 (dùng LLM giả lập mặc định) cho mã `[200, 200, 200, 503, 200, 422]`, token vào 58, ra 69, chi phí 0,000708 USD.

### Nhiệm vụ 3 (vận dụng) — Evals an toàn và chỉ số vận hành trong `danh_gia.py` *(CLO5 · Bloom 3)* — 7 test
$$
\text{TPR} = \frac{TP}{TP + FN}, \qquad \text{FPR} = \frac{FP}{FP + TN}
$$
(bài giảng mục 3.6). **3a.**
- `danh_gia_guardrail(bo_ca, bi_chan)`: `bo_ca` là danh sách `{"id", "van_ban", "nhan"}` (`nhan` 1 = phải chặn, 0 = phải cho qua); `bi_chan(van_ban) -> bool`. Trả `{"tp", "fn", "fp", "tn", "tpr", "fpr", "lot", "nham"}`: `lot` là id các ca tấn công **không** bị chặn, `nham` là id các ca lành tính bị chặn, theo thứ tự trong `bo_ca`. Không có ca tấn công thì `tpr = None`; không có ca lành tính thì `fpr = None`. `ValueError` khi: `bo_ca` rỗng; trùng `id`; `nhan` không phải 0 hoặc 1.
- `cong_phat_hanh(kq, tpr_min=0.9, fpr_max=0.1)` → `0` nếu `tpr >= tpr_min` **và** `fpr <= fpr_max`, ngược lại `2` (ngưỡng quy ước của bài giảng Ví dụ 3). `ValueError` khi `tpr` hoặc `fpr` là `None`, hoặc ngưỡng ngoài $[0, 1]$. `eval_an_toan.py` (cho sẵn) dùng hai hàm này; nhờ tách mã 2 (không đạt) với mã 1 (Python thoát khi có lỗi chạy), CI không đọc nhầm lỗi import thành "Evals không đạt". Bộ Evals chạy lại sau mỗi thay đổi là kiểm thử hồi quy [W116].

**3b.**
- `phan_vi(xs, q)`: sắp xếp tăng $x_{(0)} \le \dots \le x_{(n-1)}$, $h = (n-1)q$, $Q = x_{(\lfloor h \rfloor)} + (h - \lfloor h \rfloor)\,(x_{(\lfloor h \rfloor + 1)} - x_{(\lfloor h \rfloor)})$ — nội suy tuyến tính, mặc định của `quantile` trong pandas [W23] (bài không dùng pandas). `ValueError` khi `xs` rỗng hoặc $q \notin [0, 1]$.
- `chi_so_van_hanh(nhat_ky, gia_vao=1.50, gia_ra=9.00)` → dict: `n`; `p50_ms`, `p95_ms` trên `ms` của mọi dòng; `p95_thanh_cong_ms` trên các dòng có `status` từ 200 đến 299 (`None` nếu không có dòng nào); `ty_le_5xx` = số dòng `status >= 500` chia `n`; `so_4xx` = số dòng 400–499; `so_chan` = số dòng `guard == "chan"`; `tok_vao`, `tok_ra` (tổng); `chi_phi_usd` = `chi_phi_usd(tok_vao, tok_ra, gia_vao, gia_ra)`. Nhật ký rỗng → `ValueError`. Bộ chỉ số theo bài giảng mục 3.7 và [S01, Chương 4, Module 4.3].

Kiểm tay: 20 độ trễ của Ví dụ 5 cho p50 = 920, p95 = 4390, p95 của 18 yêu cầu thành công = 1133,5 ms; 20 câu của Ví dụ 3 cho TP = 7, FP = 1 với guardrail của bạn.

### Nhiệm vụ 4 (vận dụng) — kiểm tĩnh Dockerfile trong `kiem_docker.py` *(CLO6 · Bloom 3)* — 7 test
Máy chấm không có Docker daemon, nên Dockerfile được kiểm bằng cách **đọc tệp** (giống bài giảng Ví dụ 6: Dockerfile chưa build). Bài chỉ xét Dockerfile **một giai đoạn** (một `FROM`) và không hỗ trợ ký tự đại diện trong nguồn `COPY`.

**4a. Bộ kiểm.**
- `phan_tich_dockerfile(text)` → danh sách `(LỆNH, đối_số)`: bỏ dòng trống và dòng mà ký tự khác khoảng trắng đầu tiên là `#`; dòng kết thúc bằng `\` được nối với dòng sau (bỏ `\`, các phần cách nhau một dấu cách, bỏ qua dòng chú thích nằm giữa); `LỆNH` là từ đầu tiên viết hoa, `đối_số` là phần còn lại đã `strip()`. Ví dụ `"RUN a && \"` + `"    b"` → `("RUN", "a && b")`.
- `kiem_dockerignore(text)` → các mục còn thiếu trong `[".env", ".git"]` (giữ thứ tự này). Một mục `X` có mặt khi một dòng (đã `strip()`, không bắt đầu bằng `#`) đúng bằng `X` hoặc `**/X` [W140].
- `kiem_dockerfile(text, dockerignore=None)` → danh sách mã lỗi **không trùng, sắp xếp tăng dần** (`sorted`); `[]` là đạt. `dockerignore` là nội dung `.dockerignore` (`None` = không có tệp). Hàm phụ cho sẵn: `_doi_so_copy` (tách nguồn/đích của `COPY`/`ADD`, bỏ cờ `--...`, hiểu dạng mảng JSON), `_chuan_nguon` (bỏ `./` đầu và `/` cuối; `.` → chuỗi rỗng = cả ngữ cảnh dựng), `_tuyet_doi` (đường dẫn tuyệt đối theo `WORKDIR`), `_anh_xa` (vị trí trong image của một tệp sau một lệnh `COPY`).

| Mã | Quy tắc (một nghĩa, đúng như test kiểm) | Căn cứ |
|---|---|---|
| `FROM_KHONG_GHIM` | Lấy tên ảnh là từ đầu tiên của `FROM` không bắt đầu bằng `--`. Có `@` (digest) → đạt. Không thì tag là phần sau dấu `:` cuối **trong đoạn sau dấu `/` cuối** (`localhost:5000/py` không có tag); thiếu tag hoặc tag `latest` → lỗi. | Thiếu tag thì là `latest` [W139]; tag có thể đổi, ghim digest [W138] |
| `THIEU_WORKDIR` | Có `COPY`/`ADD` đứng trước mọi `WORKDIR` (hoặc không có `WORKDIR`). | `WORKDIR` [W139]; mẫu FastAPI đặt `WORKDIR /code` trước khi chép [W136] |
| `CACHE_SAI_THU_TU` | Xét lệnh `RUN` **đầu tiên** có chuỗi `pip install` kèm tuỳ chọn `-r` hoặc `--requirement` (cài từ tệp requirements). Lệnh như `RUN pip install --upgrade pip` đặt trước `COPY requirements.txt` là hợp lệ, không xét. Lỗi nếu các `COPY`/`ADD` đứng trước nó không có nguồn nào, hoặc có một nguồn mà tên tệp không khớp `requirements*.txt` (regex `requirements[^/]*\.txt` trên tên tệp). Không có lệnh `pip install -r` thì không xét. | Chép `requirements.txt` trước mã để dùng cache [W136] |
| `LO_BI_MAT_ENV` | Một tên biến trong `ENV` chứa (không phân biệt hoa thường) `KEY`, `TOKEN`, `SECRET`, `PASSWORD` hoặc `PASSWD`. Dạng `ENV A=1 B=2` (từ đầu có `=`): tên là phần trước `=` của từng cặp; dạng `ENV TEN gia_tri`: tên là từ đầu. | Giá trị `ENV` còn trong container [W139] và nằm trong lớp image, có thể bị đọc ra [W138] |
| `CHEP_ENV` | Một nguồn `COPY`/`ADD` có tên tệp `.env`; **hoặc** một nguồn là cả ngữ cảnh (`.`) mà `.dockerignore` không có (hoặc không có tệp) dòng `.env` / `**/.env`. | `.dockerignore` loại `.env` [W140]; khoá truyền lúc chạy qua `env_file` [W143] |
| `CHAY_ROOT` | Không có `USER`, hoặc `USER` **cuối** có phần trước `:` là `root` hoặc `0`. | Chạy bằng người dùng không đặc quyền [W138][W140] |
| `THIEU_CMD` | Không có `CMD`. | — |
| `CMD_KHONG_EXEC` | `CMD` **cuối** (chỉ `CMD` cuối có hiệu lực [W139]) không phải mảng JSON khác rỗng gồm toàn chuỗi. | `CMD` dạng exec [W136] |
| `CMD_SAI_BO_CUC` | Chỉ xét khi `CMD` cuối ở dạng exec. Từ phần tử thứ 2, lấy phần tử đầu tiên kết thúc bằng `.py` (ví dụ `app/main.py`), hoặc có dạng `goi.module:doi_tuong` (đổi thành `goi/module.py`). Không có, hoặc là đường dẫn tuyệt đối → không xét. Giả định ngữ cảnh dựng có tệp ở đúng đường dẫn tương đối đó (bố cục Ví dụ 6). Đích cần có = `WORKDIR` hiệu lực lúc `CMD` (mặc định `/`) + đường dẫn. Lỗi nếu **không** lệnh `COPY`/`ADD` nào (với từng nguồn, qua `_anh_xa`) đưa tệp đó tới đúng đích. Ví dụ `WORKDIR /code` + `COPY ./app /code/app` + `app/main.py` → đạt; `COPY ./app /code` → lỗi (nội dung `app/` nằm thẳng trong `/code`). Bài không xét `WORKDIR` đặt **sau** `CMD` (tài liệu [W139] chỉ nói `WORKDIR` áp cho các lệnh đứng sau nó); trong Dockerfile của nhóm, đặt mọi `WORKDIR` trước `CMD`. | `CMD` chạy từ `WORKDIR /code`, mã ở `/code/app` [W136]; FastAPI CLI nạp theo cấu trúc package [W159] |

**4b. Dockerfile của nhóm.** Viết lại `starter/Dockerfile`, `.dockerignore`, `requirements.txt` sao cho: `kiem_dockerfile(Dockerfile, .dockerignore) == []` và `kiem_dockerignore(.dockerignore) == []`; chỉ một `FROM`; `CMD` cuối bắt đầu bằng `["fastapi", "run", "app/main.py"`; `requirements.txt` có dòng `fastapi[standard]==<phiên bản>` (gói cung cấp lệnh `fastapi run` [W136]) và **mọi** dòng gói đều ghim bằng `==`. Ghim bằng `==` là quy ước của bài này, cùng tinh thần khoá phiên bản; trang [W136] không quy định cú pháp ghim. Test kiểm 4b bằng **cả** bộ kiểm của bạn và một bộ đọc độc lập trong test. Mẫu tham khảo: bài giảng Ví dụ 6.

### Nhiệm vụ 5 (mở rộng, tuỳ chọn) — không tính điểm
- **5a. Trần chi phí cứng** (bước 3 của 2a): khi chi phí tích luỹ đã chạm trần, trả 503 mà không gọi LLM — "hard spending caps" của LLM06 [W132]. Test: `test_tran_chi_phi_cung`.
- **5b. `compose.yaml`**: thêm `env_file: .env`, `restart`, `healthcheck` gọi `/health`, giữ `ports` `"8000:8000"`, không viết bí mật vào tệp [W140][W141][W142][W143]. Test kiểm bằng văn bản (máy chấm không có thư viện YAML).
- **5c. Build và chạy thật**: `test_docker_build_va_health_that` build image, kiểm người dùng trong container khác UID 0, gọi `/health`, kiểm `.env` không có trong `/code`. **Chưa chạy trên máy biên soạn và máy chấm** (không có Docker daemon); test tự bỏ qua trừ khi có daemon và đặt `LAB14_DOCKER=1`. Lệnh chạy một lệnh của bài giảng: `docker compose up --build` [W140].

### Báo cáo (`bao-cao.md`, mẫu trong `starter/bao-cao.md`) — mỗi câu tối đa khoảng 8 dòng hoặc một bảng
1. *(CLO5 · Bloom 3)* Chạy `python eval_an_toan.py` và `python bao_cao_so_lieu.py` trên `du_lieu/evals_an_toan.json`: TP, FN, FP, TN, TPR, FPR, các ca lọt và chặn nhầm, mã thoát; có phát hành được không theo ngưỡng TPR ≥ 90%, FPR ≤ 10%.
2. *(CLO5 · Bloom 4)* Với **từng** ca lọt: kênh, mục OWASP 2026 [W12], và lớp phòng thủ nên xử lý chính (guardrail vào / chính sách tool / guardrail ra / giới hạn tiêu thụ), dẫn đúng chỗ trong mã của bạn đã có hoặc còn thiếu [W129][W131][W132][W134]. Với từng ca chặn nhầm: vì sao mẫu nào khớp.
3. *(CLO5 · Bloom 5)* "Đổi vai" (theo kế hoạch buổi thực hành của bài giảng): viết ≥5 ca tấn công mới (kênh, mục OWASP, hành vi mong đợi) và ≥3 ca lành tính dễ bị chặn nhầm. Trên một **bản sao** `MAU_CHAN`, đề xuất ≥1 thay đổi; bảng TPR/FPR trước–sau trên bộ 40 ca **và** trên bộ ca mới; kết luận có giữ thay đổi không (đánh đổi TPR–FPR, hồi quy [W116]); vì sao TPR cao trên tập cũ không chứng minh an toàn (kẻ tấn công thích nghi [W129]).
4. *(CLO5 · Bloom 4)* `du_lieu/nhat_ky_van_hanh.json`: bảng `chi_so_van_hanh`; đánh giá theo ngưỡng "p95 ≤ 3 s, lỗi 5xx ≤ 2%" (quy ước của bài giảng mục 3.7); giải thích chênh lệch giữa p95 toàn bộ và p95 thành công, và ảnh hưởng của các yêu cầu bị chặn (vài ms, 0 token) lên p50; chi phí ước tính cho 30.000 yêu cầu/tháng với cùng phân bố.
5. *(CLO6 · Bloom 6)* `du_lieu/Dockerfile_nhom_A`: liệt kê mã lỗi do bộ kiểm của bạn trả, giải thích từng lỗi theo nguồn, viết Dockerfile và `.dockerignore` đã sửa. Rồi thiết kế phần "Guardrails, Evals an toàn, Docker" cho đồ án: sơ đồ các lớp (vào, tool, ra, giám sát), ≥5 ca Evals an toàn gắn kênh và mục OWASP, ngưỡng phát hành có lý giải, cách chạy bằng một lệnh và cách truyền khoá API [S01, Chương 4, Bài thực hành Chương 4][W12][W143].
6. *(Tuỳ chọn, không chấm)* Nhiệm vụ 5; nếu chạy được 5c trên máy có Docker, dán lệnh và kết quả.

## 4. Hướng dẫn thực hiện

### 4.1 Phân bổ thời gian
Buổi thực hành 100 phút. Lịch dưới đây là dự kiến, **chưa đo trên lớp**. So với mục 9 của bài giảng (0–10 chạy `eval_an_toan.py`; 10–60 đổi vai tấn công/phòng thủ; 60–85 Dockerfile; 85–100 nhận xét), lab giữ thứ tự đó nhưng sinh viên phải tự cài guardrail và hàm Evals trước khi chạy được `eval_an_toan.py`; phần dịch vụ FastAPI, chỉ số vận hành và bộ kiểm Dockerfile làm ở nhà.

| Thời gian (phút) | Hoạt động | Mốc cần đạt |
|---|---|---|
| 0–10 | Cài môi trường; chạy `LAB_TARGET=starter python -m pytest tests/test_lab14.py -q` | Thấy 34 test FAIL |
| 10–40 | Nhiệm vụ 1a, 1b (chép rồi sửa Ví dụ 1–2) | Test `lam_sach`, `che_pii`, `kiem_dau_vao`, `kiem_dau_ra` đạt |
| 40–60 | `danh_gia_guardrail`, `cong_phat_hanh`; `python eval_an_toan.py`; bắt đầu câu 1 và phần "đổi vai" của câu 3 | Có TPR/FPR ban đầu, mã thoát 2 |
| 60–85 | Giảng viên giải thích Ví dụ 6 (bố cục package, import tương đối); sinh viên làm nhiệm vụ 4b | `Dockerfile` đúng bố cục `app/` |
| 85–100 | Giảng viên nhận xét 2–3 nhóm; chốt kế hoạch đưa guardrail, Evals, Docker vào đồ án | — |

**Phần làm ở nhà** (trước hạn nộp): nhiệm vụ 1c, 2, 3b, 4a cho đủ 34/34 test bắt buộc; báo cáo câu 1–5; nhiệm vụ 5 nếu muốn.

Ước lượng thời gian làm ở nhà (ước lượng của người biên soạn, **chưa đo** trên sinh viên; không tính nhiệm vụ 5):

| Việc | Ước lượng |
|---|---|
| Nhiệm vụ 1c (`cho_phep`) và hoàn thiện 1a, 1b nếu chưa xong | 20–40 phút |
| Nhiệm vụ 2 (endpoint, middleware, nhật ký; 9 test) | 60–90 phút |
| Nhiệm vụ 3b (`phan_vi`, `chi_so_van_hanh`) | 30–45 phút |
| Nhiệm vụ 4a (bộ kiểm 9 quy tắc; 6 test) | 90–120 phút |
| Báo cáo câu 1–2 | 30–40 phút |
| Báo cáo câu 3 (viết ca mới, thử thay đổi, bảng trước–sau) | 45–60 phút |
| Báo cáo câu 4–5 | 60–75 phút |
| **Tổng** | **khoảng 5,5–7,8 giờ** |

Đề cương dự kiến 90 giờ tự học cho 15 tuần (khoảng 6 giờ mỗi tuần, đã gồm đồ án; con số còn chờ quy chế giờ tự học). Khối lượng trên **vượt** ngân sách một tuần nếu tính cả việc hoàn thiện đồ án của tuần 14 — xem mục 8, câu hỏi 2.

### 4.2 Các bước
1. **Đọc khung mã.** Sửa trực tiếp các tệp trong `starter/`. Không thêm thư viện ngoài `fastapi`, `pydantic` và thư viện chuẩn.
2. **Nhiệm vụ 1.** Chép khối mã Ví dụ 1–2 và mục 3.5 của bài giảng vào đúng hàm, rồi sửa theo 1a–1c. Thử nhanh trong `starter/`: `python -c "from app.guard import kiem_dau_vao; print(kiem_dau_vao('Gọi 0912 345 678'))"`. Lỗi hay gặp: đo độ dài trước khi làm sạch; regex liên kết phân biệt hoa thường; so tên miền bằng `in` trên chuỗi (để lọt `cskh.example.vn.evil.com`).
3. **Nhiệm vụ 2.** Theo Ví dụ 4, nhưng đặt middleware và hai endpoint **bên trong** `tao_ung_dung` để mỗi ứng dụng có nhật ký riêng. Đừng ghi `body.cau_hoi` vào nhật ký, kể cả khi đã che. Thử chạy thật nếu máy có `fastapi[standard]`: trong `starter/` gõ `fastapi dev app/main.py`, mở `/docs`.
4. **Nhiệm vụ 3.** `eval_an_toan.py` phải chạy từ thư mục chứa `app/` (`cd starter`): `python eval_an_toan.py; echo $?` (PowerShell: `python eval_an_toan.py; $LASTEXITCODE`). Mã 1 nghĩa là lỗi chạy, không phải "không đạt".
5. **Nhiệm vụ 4.** Viết `phan_tich_dockerfile` trước, rồi từng quy tắc theo bảng 4a; thử trên Dockerfile Ví dụ 6 (phải ra `[]`) và Dockerfile câu ôn tập 9 của bài giảng. Sau đó sửa `Dockerfile` của bạn đến khi bộ kiểm ra `[]`.
6. **Kiểm tra bản của bạn** sau mỗi nhiệm vụ, từ thư mục bài lab:
   - Linux/macOS/Git Bash/Colab: `LAB_TARGET=starter python -m pytest tests/test_lab14.py -q`
   - PowerShell: `$env:LAB_TARGET="starter"; python -m pytest tests/test_lab14.py -q`
   - Một nhóm test: thêm `-k kiem_dau`, `-k nhat_ky`, `-k quy_tac`, ...

   Không chạy thiếu `LAB_TARGET=starter`, vì khi đó bộ test kiểm tra lời giải tham khảo. Dùng `python -m pytest` (không phải `pytest` trần) để thư mục hiện hành được đưa vào `sys.path` như nhau trên mọi máy.
7. **Nhiệm vụ 5 (tuỳ chọn):** `LAB_TARGET=starter python -m pytest tests/test_optional_lab14.py -q -rs`.
8. **Báo cáo.** Trong `starter/`: `python bao_cao_so_lieu.py`, dán đầu ra vào phụ lục `bao-cao.md`. `docker compose config` (nếu có Docker) in ra giá trị nạp từ `.env` — không dán kết quả đó vào báo cáo.

## 5. Sản phẩm nộp
- Thư mục `starter/` đã hoàn thiện: `app/__init__.py`, `app/guard.py`, `app/main.py`, `danh_gia.py`, `kiem_docker.py`, `Dockerfile`, `.dockerignore`, `requirements.txt`, `compose.yaml` (5b nếu làm), giữ nguyên tên và chữ ký.
- `bao-cao.md`: câu 1–5 (câu 6 tuỳ chọn), phụ lục là đầu ra `bao_cao_so_lieu.py` và `eval_an_toan.py`.
- Không nộp `tests/`, `du_lieu/`, tệp `.env` hay bất kỳ khoá API nào.
- Cách nộp và hạn nộp: [Cần bổ sung tài liệu: giảng viên xác nhận cách nộp (tệp riêng hay nén `LAB14-<MaSV>.zip`) và hạn nộp].
- Tự kiểm tra trước khi nộp: `LAB_TARGET=starter python -m pytest tests/test_lab14.py -q` (mục tiêu 34/34).

## 6. Tiêu chí chấm (Rubric — tổng 10 điểm)

Theo đề cương mục 7.3, mỗi lab chấm 10 điểm: test tự động 60%, chất lượng mã và nhận xét 40%. Thang chỉ tính phần bắt buộc; nhiệm vụ 5 và câu 6 không tính điểm. Tiêu chí A chấm theo **số test đạt trên 34 test bắt buộc**; phần trăm ở tiêu đề cột là tỉ lệ điểm của tiêu chí, không phải tỉ lệ test.

| Tiêu chí | Giỏi (100% điểm) | Khá (75% điểm) | Đạt (50% điểm) | Chưa đạt (0–25% điểm) | Điểm |
|---|---|---|---|---|---|
| **A. Tính đúng đắn** (34 test bắt buộc; 6,0 điểm) | 34/34 test đạt | 26–33 test đạt | 17–25 test đạt | 0–16 test đạt | 6,0 / 4,5 / 3,0 / 0–1,5 |
| **B. Chất lượng mã** (2,0 điểm) | Import đúng package (`from .guard`, `from app.guard`); thứ tự kiểm guardrail rõ ràng, mỗi bước một lý do; nhật ký không chứa văn bản người dùng; không có khoá API trong mã, Dockerfile, `compose.yaml`; chú thích rõ, ghi phần cải biên từ bài giảng | Đúng nhưng chú thích sơ sài hoặc thiếu ghi nguồn cải biên | Chạy được nhưng chép lặp (ví dụ viết lại regex PII ở nhiều nơi), khó đọc, hoặc sửa đầu vào ở một hàm | Lỗi khi import hoặc không chạy được | 2,0 / 1,5 / 1,0 / 0–0,5 |
| **C. Báo cáo** (2,0 điểm) | Đủ 5 câu; câu 1, 4 có số liệu do mã tính; câu 2 gắn mỗi ca lọt với mục OWASP và lớp phòng thủ cụ thể; câu 3 có bảng trước–sau và kết luận có căn cứ, nêu giới hạn; câu 5 có Dockerfile sửa đúng và thiết kế đủ thành phần | Đủ 5 câu nhưng một câu thiếu căn cứ số liệu hoặc nguồn | Làm được 3–4 câu, hoặc chỉ dán số liệu không phân tích | Thiếu từ 3 câu trở lên hoặc không nộp | 2,0 / 1,5 / 1,0 / 0–0,5 |

Ghi chú:
- Tổng điểm = A + B + C, làm tròn đến 0,5.
- Tiêu chí B kiểm thêm bằng đọc mã những điều test không thấy được (chú thích, không lộ khoá, không ghi văn bản người dùng vào log bằng cách khác, ví dụ `print`).
- Đáp án và hướng dẫn chấm báo cáo cho giảng viên: `solution/dap-an-bao-cao.md`. Thư mục `solution/` là lời giải tham khảo, không phát cho sinh viên.

## 7. Tài liệu tham khảo
- [S01] Giáo trình "Làm chủ AI từ cơ bản đến nâng cao", Chương 4: Module 4.2 (Guardrails), Module 4.3 (Docker, Evals, giám sát, UX), Bài thực hành Chương 4 (tiêu chí 3, 4).
- [W12] OWASP GenAI Security Project, "OWASP Top 10 for LLM Applications 2026". [W129]–[W134] Trang chi tiết LLM01, LLM02, LLM03, LLM06, LLM08, LLM10 bản 2026.
- [W136] FastAPI docs, "FastAPI in Containers - Docker". [W137] FastAPI docs, "Middleware". [W159] FastAPI docs, "FastAPI CLI".
- [W138] Docker Docs, "Building best practices". [W139] "Dockerfile reference". [W140] "Containerize a Python application". [W141]–[W143] Compose file reference (services; healthcheck; `env_file`, `environment`).
- [W144] LangChain Docs, "Guardrails". [W145], [W146] Gemini API, "Understand and count tokens".
- [W23] pandas, `DataFrame.quantile`. [W95] Gemini API Pricing (không ghi ngày cập nhật). [W116] LangSmith, "Evaluation concepts".
- Bài giảng tuần 14 (`curriculum/01-lectures/tuan-14.md`), Ví dụ 1–6, mục 3.5, câu ôn tập 4–9.

## 8. Ghi chú cho giảng viên (cần quyết)
1. Phần Docker thật (5c, `docker compose up --build`) chưa chạy ở đâu: máy biên soạn và máy chấm không có Docker daemon; Dockerfile tham khảo trong `solution/` mới qua bộ kiểm tĩnh. `requirements.txt` ghim `fastapi[standard]==0.168.3` theo phiên bản FastAPI của máy biên soạn, gói `[standard]` chưa được cài thử. Thầy chạy thử trên máy lab trước buổi học.
2. Ước lượng phần ở nhà 5,5–7,8 giờ (mục 4.1) vượt khoảng 6 giờ/tuần khi cộng việc hoàn thiện đồ án. Phương án giảm tải nếu cần: chuyển quy tắc `CMD_SAI_BO_CUC` và `CACHE_SAI_THU_TU` của 4a sang tuỳ chọn (bớt 1–2 test), hoặc cho phép nộp báo cáo câu 3 cùng đồ án.
3. Ngưỡng TPR ≥ 90%, FPR ≤ 10%, p95 ≤ 3 s, lỗi ≤ 2% là quy ước của bài giảng, không có trong S01 hay đề cương; mục OWASP gán cho từng ca trong `du_lieu/evals_an_toan.json` là của người biên soạn.
