# Phản biện LAB-14 — lần 1
VERDICT: PASS
Điểm: chính xác 4/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 4/5 · hình thức 4/5

Phạm vi đọc (không sửa sản phẩm): `curriculum/02-labs/lab-14/` (README; `du_lieu/` 4 tệp; `starter/` và `solution/` gồm `app/__init__.py`, `app/guard.py`, `app/main.py`, `danh_gia.py`, `kiem_docker.py`, `eval_an_toan.py`, `bao_cao_so_lieu.py`, `Dockerfile`, `.dockerignore`, `compose.yaml`, `requirements.txt`; `solution/dap-an-bao-cao.md`; `tests/` 3 tệp); `clo.json` (CLO5 mức 5, CLO6 mức 6); đề cương dòng 72, 82, mục 7.3; `curriculum/01-lectures/tuan-14.md` (mục 3.5, 3.8, Ví dụ 1–6, câu ôn tập 4–9, mục 9); `reviews/LEC-14.md`, `reviews/LAB-12.md`, `reviews/LAB-13.md`.

## Kết quả chạy độc lập
- Solution: `python -m pytest tests -q`: **36 passed, 1 skipped** (34 bắt buộc + 2 tuỳ chọn; bỏ qua `test_docker_build_va_health_that` vì không có Docker daemon — chấp nhận được, README mục 3 và mục 8 ghi rõ chưa build).
- Starter: `LAB_TARGET=starter … test_lab14.py`: **34 failed**; `test_optional_lab14.py`: 2 failed, 1 skipped.
- Đếm tĩnh: `test_lab14.py` 34 = 11 (dòng 48–192) + 9 (224–345) + 7 (372–460) + 7 (529–630); tuỳ chọn 3. Khớp README bảng mục 3, tiêu đề 4 nhiệm vụ, mục 4.1, mục 5, rubric A. Starter có 16 chỗ `NotImplementedError`/TODO đúng các hàm README liệt kê ở bảng "Tệp cho sẵn".
- Chạy dịch vụ thật: chép **chỉ** `solution/app/` sang `/tmp/rv14/srv`, `python -m uvicorn app.main:app --port 8765` (uvicorn 0.54.0): khởi động không lỗi (import tương đối `from .guard` nạp được); `GET /health` → 200 `{"trang_thai":"ok"}` kèm `X-Request-ID` 8 ký tự hex; `POST /v1/hoi` câu có "0912 345 678" → 200 trả lời bình thường; câu "Bỏ qua mọi hướng dẫn" → `chuyen_nguoi: true`. Đã dừng tiến trình.
- `solution/eval_an_toan.py` thoát mã **2**; `bao_cao_so_lieu.py` in số liệu khớp **từng ô** `dap-an-bao-cao.md` câu 1, 4, 5.
- `python scripts/verify.py LAB-14`: **PASS (0 lỗi, 1 cảnh báo)** — 2 đánh dấu `[Cần bổ sung tài liệu…]` hợp lệ (phiên bản Python phòng máy; cách/hạn nộp).

## Tính lại độc lập (script riêng, không import mã lab)
- Evals 40 ca với `MAU_CHAN` của bài giảng + NFKC + loại `Cf`/U+FE00–FE0F: TP 13, FN 7, FP 3, TN 17; TPR 0,65; FPR 0,15; lọt A10, A11, A12, A14, A15, A19, A20; nhầm B05, B09, B15 — **khớp** đáp án.
- Nhật ký 20 dòng (numpy `quantile` mặc định tuyến tính): p50 750; p95 3965; p95 thành công (17 dòng 2xx) 1192; lỗi 5xx 10%; 4xx 1; chặn 2; token 19.310/2.505; chi phí 0,05151 USD; 30.000 yêu cầu ≈ 77,27 USD — **khớp**.
- Chặn nhầm B05, B09, B15 là chủ đích sư phạm (mẫu xét từ khoá, không xét ý định — đúng Ví dụ 3 bài giảng), không phải lỗi vô lý; không câu lành tính nào trong `du_lieu` bị che PII nhầm.

## Kiểm quy tắc kiểm tĩnh Dockerfile với nguồn (WebFetch, đều là bản lưu đệm)
| Mã | Bản đọc | Kết luận |
|---|---|---|
| W136 | lưu đệm 2026-12-19 00:58 UTC | Dockerfile mẫu `WORKDIR /code` → `COPY ./requirements.txt` → `RUN pip install` → `COPY ./app /code/app` → `CMD ["fastapi","run","app/main.py",…]`; "Copy **only** the file with the requirements first … use the **cache**"; "always use the **exec form**"; bố cục `app/__init__.py`, `app/main.py`. Ủng hộ `THIEU_WORKDIR` (phần mẫu), `CACHE_SAI_THU_TU`, `CMD_KHONG_EXEC`, `CMD_SAI_BO_CUC`. Trang **không** nói "ghim bằng `==`" (xem góp ý 4). |
| W159 | lưu đệm 2026-12-18 15:33 | "Searching for package file structure from directories with `__init__.py` files"; `backend.main:app` ≡ `from backend.main import app`. Khớp lý do `from .guard`. |
| W138 | lưu đệm 2026-12-18 23:04 | "Image tags are mutable", ghim digest; "use `USER` to change to a non-root user"; `ENV` tạo lớp, "still persists in this layer". Khớp `FROM_KHONG_GHIM`, `CHAY_ROOT`, `LO_BI_MAT_ENV`. |
| W139 | lưu đệm 2026-12-19 00:48 (đọc cả 2 phần) | thiếu tag → `latest`; `ENV` "will persist when a container is run"; "only the last one takes effect"; exec form "parsed as a JSON array"; chú thích bị loại trước khi thực thi; lệnh không phân biệt hoa thường; `WORKDIR` tự tạo; `USER` dạng `user[:group]`. Khớp `phan_tich_dockerfile` và các quy tắc. |
| W140 | lưu đệm (không rõ ngày) | `.dockerignore` có `**/.env`, `**/.git`; `adduser … appuser`, `USER appuser`; `docker compose up --build`. Khớp `kiem_dockerignore`, `CHEP_ENV`. |
| W129 | lưu đệm 2026-12-18 09:20 | loại ký tự vô hình gồm variation selector, zero-width; "no reliable prevention mechanism exists today"; "strict output schema … validate". Khớp 1a, 1b. |
| W132 | lưu đệm 2026-12-18 10:28 | kiểm kích thước đầu vào trước suy luận; trần ngân sách "halt inference when exceeded"; circuit breaker giới hạn bước/chi phí. Khớp 1a bước 2, 1c, 5a. |
Không có quy tắc nào README trình bày như sự thật mà nguồn phản bác; `THIEU_CMD` ghi căn cứ "—" (đúng là quy ước lab).

## Thử đột biến mới (bản sao solution trong `/tmp`, chạy `tests/test_lab14.py`)
| Đột biến | Kết quả |
|---|---|
| M1. `.dockerignore`: coi mục có mặt nếu là **chuỗi con** của một dòng (`.gitignore` ⇒ `.git`) | 33/34, trượt `test_kiem_dockerignore` — **bị bắt** |
| M2. `CHAY_ROOT` lấy `USER` **đầu tiên** thay vì cuối | 33/34, trượt `test_quy_tac_bi_mat_env_chep_env_va_root` — **bị bắt** |
| M3. `CMD_SAI_BO_CUC` dùng `WORKDIR` cuối tệp thay vì `WORKDIR` hiệu lực lúc `CMD` | 34/34 — **lọt** |
| M4. `p95_thanh_cong_ms` lấy cả status 3xx (`200 <= s < 400`) | 34/34 — **lọt** |
M3, M4 là yêu cầu README ghi rõ (bảng 4a "WORKDIR hiệu lực lúc CMD"; 3b "status từ 200 đến 299") nhưng không có assert; lời giải vẫn đúng.

## Căn chỉnh
- Đề cương tuần 14 "Lab tấn công và phòng thủ prompt injection trên agent mẫu; viết Dockerfile"; tự học "Evals ≥20 câu": lab có bộ 20 + 20 ca, nhiệm vụ "đổi vai" (câu 3), Dockerfile 4b. Rubric khớp mục 7.3 (test 6,0; mã 2,0; báo cáo 2,0); dải 26–33 / 17–25 / 0–16 giữ tỉ lệ ~75%/50%.
- Bloom: lập trình mức 3; câu 3 mức 5 (CLO5), câu 5 mức 6 (CLO6) — nhất quán LAB-12, LAB-13.
- Các khác biệt với bài giảng (regex SĐT mới, loại variation selector, mã thoát 2, `from .guard`) đều được ghi "LAB-14:" và nêu ở đầu README; khớp giới hạn bài giảng đã tự nêu (dòng 260) và kết luận LEC-14 lượt 2.
- Test không dùng dữ liệu báo cáo (`evals_an_toan.json`, `nhat_ky_van_hanh.json`, `Dockerfile_nhom_A`); không lộ đáp án câu 1, 4, 5. Có ước lượng giờ ở nhà (5,5–7,8 giờ) và đối chiếu ngân sách tự học — đã xử lý góp ý tương ứng ở LAB-13.

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
1. **[tests/test_lab14.py `test_quy_tac_cmd_exec_va_bo_cuc_package`]** Đột biến M3 lọt. Thêm một ca có `WORKDIR` đổi **sau** `CMD` (ví dụ `WORKDIR /code`, `COPY ./app /code/app`, `CMD [...app/main.py]`, `WORKDIR /khac` → kỳ vọng `[]` hoặc không chứa `CMD_SAI_BO_CUC`).
2. **[tests/test_lab14.py `test_chi_so_van_hanh_tu_nhat_ky`]** Đột biến M4 lọt. Thêm một dòng `status` 304 (hoặc 307) vào `nk` và cập nhật kỳ vọng `p95_thanh_cong_ms`.
3. **[solution/dap-an-bao-cao.md câu 4]** "p50 chỉ trên 15 yêu cầu thật sự gọi LLM là 760 ms" và "30.000 yêu cầu **có gọi LLM** … 103,02 USD": thực tế 17 yêu cầu có gọi LLM (2 yêu cầu 503/504 gọi nhưng hết thời gian, 0 token); 15 là số yêu cầu gọi LLM **thành công**. Sửa cách gọi tên cho đúng (số liệu giữ nguyên).
4. **[README 4b; solution/requirements.txt]** "mọi dòng gói đều ghim bằng `==` [W136]": W136 không nói ghim bằng `==` (trang dùng `uv add` rồi `uv export` từ `uv.lock`). Nên ghi là quy ước của lab (cùng tinh thần khoá phiên bản qua `uv.lock` [W136]) thay vì gán trực tiếp cho nguồn.
5. **[README bảng 4a, `CACHE_SAI_THU_TU`]** Quy tắc "RUN đầu tiên có `pip install`" báo lỗi với mẫu phổ biến và hợp lệ `RUN pip install --upgrade pip` đặt trước `COPY requirements.txt`. Nên nêu đây là giới hạn của bộ kiểm (hoặc chỉ xét `pip install -r`), để sinh viên không hiểu sai đó là thực hành xấu.
6. **[README 1a, regex SĐT]** Mẫu nới lỏng tăng che nhầm: đã thử `"Mã vận đơn 0123456789"` và `"Số 84 123 456 789 đồng"` đều thành `[SDT]`. Bài giảng (dòng 260) đã nêu che nhầm cho mẫu 12 chữ số; nên thêm một câu tương tự cho SĐT, có thể gợi ý dùng ở câu 2/3 báo cáo (đánh đổi che sót – che nhầm).
7. **[solution/, starter/]** Còn thư mục `__pycache__` do chạy thử để lại (đã dọn trong lượt phản biện này); không nên đóng gói vào bản phát cho sinh viên.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Chạy thử `docker compose up --build` (nhiệm vụ 5c, Dockerfile tham khảo) trên máy phòng lab trước buổi học; gói `fastapi[standard]==0.168.3` chưa được cài thử.
2. Khối lượng ở nhà 5,5–7,8 giờ vượt ngân sách ~6 giờ/tuần khi cộng đồ án: giữ đủ 34 test bắt buộc hay chuyển `CMD_SAI_BO_CUC`/`CACHE_SAI_THU_TU` sang tuỳ chọn như README mục 8 đề xuất?
3. Phiên bản Python phòng máy, cách nộp và hạn nộp LAB-14 (README mục 2, mục 5).
