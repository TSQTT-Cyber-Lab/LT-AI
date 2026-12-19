# Phản biện LAB-10 — lần 2
VERDICT: PASS
Điểm: chính xác 5/5 · căn chỉnh 5/5 · sư phạm 5/5 · đánh giá 5/5 · hình thức 5/5

Phạm vi đọc (không sửa sản phẩm): `diff -r /tmp/lab-10.bak curriculum/02-labs/lab-10` (README dòng 71, 78, 90; `du_lieu/config_qwen2.5-0.5b-instruct.json`; `solution/dap-an-bao-cao.md` câu 3(d); `starter/chay_lmstudio.py`; `tests/test_lab10.py` docstring, `LAN_DO_KHAC_TOKEN`, `test_trung_vi_khong_bo_lan_dau_va_rong`, `test_doc_phan_hoi_sai_cau_truc`, `test_client_loi_ket_noi_va_ma_loi_http`, `test_chat_503_khong_lo_chi_tiet`); lời giải `trung_vi_lan_do`, `doc_phan_hoi`, `LMStudioClient.goi`, `/chat`; lượt 1 và phản hồi tác giả bên dưới. Ngoài các chỗ trong diff, sản phẩm không đổi so với lượt 1 nên các kiểm tra số liệu và trích dẫn của lượt 1 vẫn giữ nguyên.

## Kết quả chạy độc lập
- `python -m pytest tests -q` (solution): **45 passed** (37 bắt buộc + 8 tuỳ chọn).
- `LAB_TARGET=starter python -m pytest tests/test_lab10.py -q`: **37 failed**, cả 37 dòng lỗi đều là `NotImplementedError` (`--tb=line`); `tests/test_optional_lab10.py` trên starter: 8 failed.
- Đếm bằng `ast`: 36 hàm test, một hàm tham số hoá 2 `base_url` → 37 test thu thập (`--collect-only`). Theo khối: nhiệm vụ 1 = 12, nhiệm vụ 2 = 10, nhiệm vụ 3 = 7 hàm / 8 test, nhiệm vụ 4 = 7; tuỳ chọn 8. Khớp README mục 3 (dòng 43, 49), nhiệm vụ 2 "10 test", mục 4 (dòng 105, 111, 143) và thang A "37/37 · 28–36 · 19–27 · 0–18" (dòng 151). Các assert mới gộp vào test có sẵn nên số test và mốc thang không đổi.
- `python -m py_compile starter/chay_lmstudio.py`: biên dịch được; `chi_so_toc_do` có trong starter `lab10.py` với đúng chữ ký `dau_cuoi_s=None`.
- `python scripts/verify.py LAB-10`: **PASS (0 lỗi, 1 cảnh báo)**; cảnh báo vẫn là 3 chỗ `[Cần bổ sung…]` dành cho giảng viên.

## Kiểm tra blocking lượt 1
Tính lại kỳ vọng theo định nghĩa README nhiệm vụ 2 ("tính tốc độ **từng lần** rồi lấy trung vị"), không dùng mã lời giải: `LAN_DO_KHAC_TOKEN` cho 120/4,0 = 30; 180/3,0 = 60; 200/5,0 = 40 → trung vị **40,0**; TTFT 0,6; 0,4; 0,5 → trung vị 0,5; `so_lan` 3. Với `[KHOI_DONG] + LAN_DO_KHAC_TOKEN` và `bo_lan_dau=True`, bỏ lần khởi động → vẫn 40,0. Các cách sai: tỉ số các trung vị 180/4,0 = 45,0; chia cố định 200/4,0 = 50,0; trung bình (30 + 60 + 40)/3 = 43,33. Kỳ vọng trong test đúng.

Đột biến tự viết lại trong `/tmp` (sao chép `solution/`, `LAB_TARGET` trỏ ra ngoài repo, đã xoá):
| Đột biến | Kết quả | Test bắt |
|---|---|---|
| M1: bỏ `r.raise_for_status()` | 44/45 | `test_client_loi_ket_noi_va_ma_loi_http` |
| M2: tỉ số các trung vị (trung vị token / trung vị thời gian sinh) | 44/45 | `test_trung_vi_khong_bo_lan_dau_va_rong` |
| M5: chia cố định 200 cho trung vị thời gian sinh | 44/45 | `test_trung_vi_khong_bo_lan_dau_va_rong` |
| M6: trung bình các tốc độ từng lần | 43/45 | hai test trung vị |
| M3: `d.get("model", "khong-ro")` | 44/45 | `test_doc_phan_hoi_sai_cau_truc` |
| M4: `/chat` bắt `except Exception` | 44/45 | `test_chat_503_khong_lo_chi_tiet` |
| M7 (mới): chỉ `raise_for_status()` khi mã ≥ 500 (bỏ qua 4xx) | 44/45 | `test_client_loi_ket_noi_va_ma_loi_http` (nhánh 404) |
| M8 (mới): luôn bỏ lần đầu, bỏ qua `bo_lan_dau` | 44/45 | `test_trung_vi_khong_bo_lan_dau_va_rong` |

Cả hai blocking lượt 1 đã xử lý: test mã lỗi HTTP nay dùng thân JSON hợp lệ `PHAN_HOI_OK` với mã 503 và 404 (giữ trường hợp cũ), và README nhiệm vụ 3 ghi thêm "kể cả khi thân phản hồi là JSON hợp lệ"; test trung vị nay có bộ số token khác nhau phân biệt được cả ba cách tính sai, không dùng `so_do_gia_lap.json` nên không lộ đáp án câu 2.

## Kiểm tra góp ý non-blocking lượt 1
1. Thiếu `model`: đã thêm vào danh sách `hong`; M3 bị bắt. Đạt.
2. `/chat` chỉ bắt `LLMKhongSanSang`: test thêm LLM giả ném `RuntimeError`, kỳ vọng 500 với `TestClient(..., raise_server_exceptions=False)`; lời giải không bắt `RuntimeError` nên FastAPI trả 500. README nhiệm vụ 4 (dòng 78) nói rõ hành vi test đòi: "Chỉ bắt `LLMKhongSanSang`, không bắt `Exception`: ngoại lệ khác là lỗi lập trình, để FastAPI trả 500 thay vì che thành 503." Không ràng buộc thêm cách cài đặt (sinh viên tự trả 500 cũng đạt). Đạt.
3. Câu về số liệu báo cáo (README dòng 90, docstring test dòng 3–5): nay nêu đúng hai số trùng (b hiệu dụng q4_k_m ở câu 1(a), test dòng 43; KV 0,5B ở 4.096 ở câu 1(c)). Đối chiếu test: các test `chon_cau_hinh` dùng `TEP_7B` và ngân sách 8,0/2,0/4,0 GB, không trùng câu 1(d) (0,5B, 1,0 GB, bộ đệm 0,2). Khẳng định mới đúng. Đạt.
4. `starter/chay_lmstudio.py`: lưu `"dau_cuoi_s": dau_cuoi` vào mỗi lần đo và in trung vị `thong_luong_dau_cuoi` (bỏ lần khởi động, `cac_lan[1:]`) qua `chi_so_toc_do(..., dau_cuoi_s=...)`; thêm `import statistics`. Khớp định nghĩa README nhiệm vụ 2 và yêu cầu câu 2. Đạt.
5. Đáp án câu 3(d): "hai mô hình Flash-Lite rẻ hơn máy cục bộ, còn Gemini 3.5 Flash đắt hơn (hoà vốn ở 306 yêu cầu/ngày)". Đối chiếu số lượt 1: ở 800 yêu cầu/ngày, 2.5 Flash-Lite 8,64 USD và 3.1 Flash-Lite 26,40 USD < 60,54 USD; 3.5 Flash 158,40 USD > 60,54 USD. Hết mâu thuẫn. Đạt.
6. `config_qwen2.5-0.5b-instruct.json` bỏ `architectures`, thống nhất với tệp 7B; các khoá còn lại không đổi, không test nào dùng khoá này, 45/45 vẫn đạt. Đạt.

Không phát hiện lỗi mới do các sửa đổi gây ra.

## Vấn đề bắt buộc sửa (blocking)
Không có.

## Góp ý nên sửa (non-blocking)
1. [README mục 6, tiêu chí B (dòng 152)] Tiêu chí B đã có "thông điệp 503 không lộ chi tiết"; có thể thêm "chỉ bắt `LLMKhongSanSang`" để rubric chất lượng mã nhắc lại đúng điểm test đã kiểm. Không bắt buộc vì README nhiệm vụ 4 đã nói rõ.
2. [starter/chay_lmstudio.py `do_toc_do`] Với `so_lan=1` thì `cac_lan[1:]` rỗng và `statistics.median` ném lỗi; mặc định 6 nên không ảnh hưởng. Mã minh hoạ, chưa chạy với LM Studio thật (README đã ghi rõ).

## Câu hỏi cho giảng viên (cần con người quyết)
Giữ nguyên 4 câu hỏi của lượt 1 (phòng máy và LM Studio; văn bản pháp lý về dữ liệu cá nhân cho câu 4; cách nộp và hạn nộp; kiểm lại giá Gemini [W95] trước buổi học, nếu đổi thì cập nhật đồng bộ đáp án câu 3, test `chi_phi_api` và bài giảng).

---

# Phản biện LAB-10 — lần 1
Điểm: chính xác 5/5 · căn chỉnh 5/5 · sư phạm 4/5 · đánh giá 3/5 · hình thức 4/5

Phạm vi đọc (không sửa sản phẩm): `curriculum/02-labs/lab-10/` (README, `du_lieu/` 3 tệp, `starter/` 4 tệp, `solution/` 3 tệp, `tests/` 3 tệp); `curriculum/00-syllabus/clo.json`; đề cương (dòng 68 tuần 10, mục 7.2, 7.3); `curriculum/01-lectures/tuan-10.md` (mục 3.2–3.7, Ví dụ 1–6, mục 7, 9); `reviews/LEC-10.md`, `reviews/LAB-05.md`, `reviews/LAB-07.md`; `sources/registry.json` (S01, W52, W72–W96, W160).

## Kết quả chạy độc lập
- Môi trường: Python 3.13.18, FastAPI 0.168.3, Pydantic 2.13.5, httpx 0.29.0, Starlette 1.7.0, pytest 9.1.1 (khớp README mục 2).
- `python -m pytest tests -q` (solution): **45 passed** (37 bắt buộc + 8 tuỳ chọn).
- `LAB_TARGET=starter python -m pytest tests/test_lab10.py -q`: **37 failed**, cả 37 đều do `NotImplementedError` (kiểm bằng `-rf`/`-x`; starter dựng được ứng dụng FastAPI với các lớp Pydantic rỗng, lỗi chỉ phát sinh ở thân hàm). `tests/test_optional_lab10.py` trên starter: 8 failed.
- Đếm test tĩnh: 37 = 12 (nhiệm vụ 1) + 10 (nhiệm vụ 2) + 8 (nhiệm vụ 3: 6 hàm, một hàm tham số hoá 2 base_url) + 7 (nhiệm vụ 4); tuỳ chọn 8. Khớp bảng README mục 3 và rubric A.
- `python scripts/verify.py LAB-10`: **PASS (0 lỗi, 1 cảnh báo)**; cảnh báo là 3 chỗ `[Cần bổ sung tài liệu…]` (phòng máy/LM Studio, văn bản pháp lý dữ liệu cá nhân, cách nộp/hạn nộp) — đều là chỗ giảng viên điền, hợp lệ.
- API thật: `TestClient` của FastAPI, `Field(min_length, max_length, ge, le)`, kiểu trả về `-> TraLoi` làm mô hình phản hồi, `raise HTTPException(503, detail=...)`, `httpx.MockTransport(handler)` (chữ ký `handler: SyncHandler | AsyncHandler`) và `httpx.Client(transport=...)` đều đúng với gói đã cài; `Response.json()` ném `json.JSONDecodeError` (lớp con của `ValueError`) nên nhánh `except ValueError` của lời giải đúng. Test dùng `MockTransport` đúng cách nguồn mô tả (handler nhận `request`, trả `httpx.Response`; ném `httpx.ConnectError`/`ReadTimeout` từ handler để giả lỗi mạng).

## Kiểm tra độc lập: số liệu
Tính lại bằng Python thuần, không dùng mã của lời giải:
- Bit hiệu dụng 0,5B (N = 494.032.768): q2_k 6,720 · q3_k_m 6,995 · q4_0 6,947 · q4_k_m 7,951 · q5_0 7,935 · q5_k_m 8,453 · q6_k 10,526 · q8_0 10,947; embedding 151.936 × 896 = 136.134.656 (27,6%). Khớp đáp án câu 1(a)(b).
- KV 0,5B: 12.288 byte/token; 4.096 → 50.331.648; 8.192 → 100.663.296; 32.768 → 402.653.184. KV 7B: 57.344 byte/token; 4.096 → 234.881.024; 32.768 → 1.879.048.192. `chon_cau_hinh` 1,0 GB, bộ đệm 0,2: 4.096 và 8.192 đủ 8 tệp (q8_0 đầu, 0,977 GB), 16.384 còn 6 tệp (q5_k_m đầu), 32.768 rỗng (q2_k 1,018 GB). Khớp đáp án câu 1(c)(d) và test.
- Số liệu giả lập (bỏ lần 0): cấu hình 1 TTFT 0,42 s, tốc độ 43,48, đầu–cuối 39,06 token/s, trung bình TTFT 0,594; không bỏ lần đầu: 0,43 s / 43,24; cấu hình 2: 0,48 / 31,75 / 29,15. `dau_cuoi_s` luôn ≥ TTFT + `generation_time` (dư 0,05–0,20 s) nên dữ liệu nhất quán. Khớp đáp án câu 2.
- Câu 3: cục bộ 1.574.000 VND ≈ 60,54 USD (99,00 USD có vận hành); 2.5 Flash-Lite 8,64 USD, 0,360/1.000, hoà vốn 168.162 (5.605/ngày) và 275.000 (9.167); 3.1 Flash-Lite 26,40, 1,100, 55.035 (1.834) và 90.000 (3.000); 3.5 Flash 158,40, 6,600, 9.172 (306) và 15.000 (500); 2,04 giờ sinh/ngày, 9,2 s/câu. Khớp.
- Câu 4(c): bộ trọng số 0,35/0,30/0,15/0,20 cho S_B = S_C = 3,85; đổi chất lượng 0,25, chi phí 0,20 cho 3,90 > 3,75. Khớp. Ví dụ 6 (test): 4,10 > 3,95 > 3,10. Khớp bài giảng.

## Kiểm tra độc lập: trích dẫn (WebFetch 2026-12-18; công cụ trả bản lưu đệm, ghi ngày lưu)
1. [W72] `config.json` Qwen2.5-0.5B-Instruct (bản lưu 2026-11-29): hidden_size 896, intermediate_size 4864, num_attention_heads 14, num_hidden_layers 24, num_key_value_heads 2, tie_word_embeddings true, torch_dtype bfloat16, vocab_size 151936, architectures `Qwen2ForCausalLM`. **Khớp đủ mọi trường** của `du_lieu/config_qwen2.5-0.5b-instruct.json`.
2. [W80] `config.json` Qwen2.5-7B-Instruct (bản lưu 2026-12-13): 3584 / 18944 / 28 / 28 / 4 / false / bfloat16 / 152064. **Khớp** `du_lieu/config_qwen2.5-7b-instruct.json`.
3. [W82] Danh sách tệp tại commit df5bf01 (bản lưu 2026-12-16): 415 / 432 / 429 / 491 / 490 / 522 / 650 / 676 MB. Khớp README câu 1(a).
4. [W95] Trang giá Gemini API (bản lưu **không rõ ngày**, trang không ghi ngày cập nhật): Standard trả phí, USD/1M token — 3.5 Flash 1,50/9,00; 3.1 Flash-Lite 0,25/1,50; 2.5 Flash-Lite 0,10/0,40; dòng giá ra ghi "including thinking tokens"; gói miễn phí "Used to improve our products: Yes", trả phí "No". Khớp README câu 3 và đáp án; nhãn "bản lưu đệm không rõ ngày, kiểm lại giá" là đúng mực.
5. [W87] REST API v0 (bản lưu 2026-12-17): `/api/v0/completions` 9 token, 0,156 s, TTFT 0,299, 57,69 tok/s; `/api/v0/chat/completions` 53 token, TTFT 0,111, 0,954 s, 51,437 tok/s; trang khuyên dùng v1 cho dự án mới. Khớp test `chi_so_toc_do` (57,69) và test tuỳ chọn khớp/không khớp.
6. [W160] HTTPX Transports (bản lưu 2026-12-17 12:22 UTC): "During testing it can often be useful to be able to mock out a transport"; `httpx.MockTransport(handler)`, `def handler(request): return httpx.Response(...)`, `httpx.Client(transport=transport)`. Khớp README mục 4.2 bước 2 và cách test dùng.
7. [W96] Transformers v4.36.1: số giá trị KV = 2 × độ dài chuỗi × số head × head_dim × số lớp; mục GQA dùng `n < n_head` cặp chiếu K/V. README "với GQA dùng số head K/V thay cho số head attention [W96]" là suy luận đúng từ hai câu này.

## Thử đột biến lời giải (4 bản mới, khác 9 bản maker đã thử; chạy trong `/tmp`, `LAB_TARGET` trỏ ra ngoài repo, đã xoá)
| Đột biến | Đặc tả README bị vi phạm | Kết quả |
|---|---|---|
| M1: bỏ `r.raise_for_status()` trong `LMStudioClient.goi` | "mã 4xx/5xx … đều đổi thành `LLMKhongSanSang`"; mục 4.2 bước 2 | **45/45 đạt** |
| M2: `trung_vi_lan_do` lấy trung vị `completion_tokens` chia trung vị `generation_time` (tỉ số các trung vị) | "tính tốc độ **từng lần** rồi lấy trung vị"; mục 4.2 bước 4 | **45/45 đạt** |
| M3: `doc_phan_hoi` dùng `d.get("model", "khong-ro")` | "thiếu `model` … ném `ValueError`" | **45/45 đạt** |
| M4: `/chat` bắt `except Exception` thay cho `LLMKhongSanSang` | "Khi `llm.goi` ném `LLMKhongSanSang`, raise 503" | 45/45 đạt |

## Vấn đề bắt buộc sửa (blocking)
1. **[tests/test_lab10.py `test_client_loi_ket_noi_va_ma_loi_http`; README nhiệm vụ 3, mục 4.2 bước 2] Test mang tên "mã lỗi HTTP" không kiểm mã lỗi HTTP.** Bằng chứng: trường hợp duy nhất có mã lỗi là `GhiYeuCau(phan_hoi={"error": "model not loaded"}, ma=500)`; thân này thiếu `choices` nên `doc_phan_hoi` đã ném lỗi và client đổi thành `LLMKhongSanSang` dù không xét mã trạng thái. Đột biến M1 (bỏ `raise_for_status()`) đạt 45/45 và nhận đủ 6,0 điểm tiêu chí A, trong khi README đặc tả rõ 4xx/5xx phải thành `LLMKhongSanSang` và hướng dẫn bước 2 yêu cầu `raise_for_status()`. Trường hợp thực tế: proxy hoặc máy chủ trả 4xx/5xx với thân JSON hợp lệ (ví dụ thân lưu đệm) sẽ được dịch vụ trả 200. — Đề xuất: thêm vào test này (không tăng số test) một assert `_client(GhiYeuCau(phan_hoi=PHAN_HOI_OK, ma=503)).goi(...)` phải ném `LLMKhongSanSang` (và có thể `ma=404`), giữ trường hợp cũ.
2. **[tests/test_lab10.py `test_trung_vi_bo_lan_khoi_dong`, `test_trung_vi_khong_bo_lan_dau_va_rong`; README nhiệm vụ 2, mục 4.2 bước 4; đáp án câu 2] Điểm trọng tâm "tính tốc độ từng lần rồi mới lấy trung vị" không được test phân biệt.** Bằng chứng: mọi lần đo trong `LAN_DO_VD3` và `KHOI_DONG` đều có `completion_tokens` = 200, nên tỉ số các trung vị (200 / 4,0 = 50,0), hay cách "chia 200 cho thời gian" mà đáp án câu 2 nêu là sai, cho cùng 50,0 với trung vị các tốc độ. Đột biến M2 đạt 45/45. Đây là cùng loại lỗi đã là blocking ở LAB-07 lần 1 (test không phân biệt được hành vi mà README nhấn mạnh). — Đề xuất: thêm một assert với số token khác nhau, ví dụ ba lần `(completion_tokens, generation_time)` = (120; 4,0), (180; 3,0), (200; 5,0), `bo_lan_dau=False`: tốc độ từng lần 30, 60, 40 → trung vị **40,0**; tỉ số các trung vị cho 180/4,0 = 45,0; chia cố định 200 cho 50,0; trung bình cho 43,33 — cả ba cách sai đều trượt. Không dùng số liệu của `so_do_gia_lap.json` để khỏi lộ đáp án câu 2.

## Góp ý nên sửa (non-blocking)
1. [tests/test_lab10.py `test_doc_phan_hoi_sai_cau_truc`] Danh sách `hong` không có trường hợp thiếu `model` dù README liệt kê; M3 đạt 45/45. Thêm `{k: v for k, v in PHAN_HOI_OK.items() if k != "model"}` vào danh sách (không tăng số test).
2. [tests/test_lab10.py, nhiệm vụ 4] Bắt `except Exception` trong `/chat` (M4) vẫn đạt; cách này che lỗi lập trình (ví dụ `KeyError` khi LLM trả thiếu khoá) thành 503. Có thể thêm một LLM giả trả dict thiếu `"text"` và kỳ vọng mã 500 (`TestClient(app, raise_server_exceptions=False)`), hoặc ghi rõ ở rubric B rằng chỉ bắt `LLMKhongSanSang`.
3. [README mục 3 dòng "Số liệu của báo cáo khác số liệu trong test"; docstring `tests/test_lab10.py` dòng 3–4] Khẳng định này không đúng: `test_bit_hieu_dung_suy_nguoc` dùng `bit_hieu_dung(0.491, 494_032_768)` = 7,9509 (dòng q4_k_m của câu 1(a)) và `test_kv_cache_tu_config_05b_head_dim_tu_so_head_q` cho KV 0,5B ở 4.096 = 50.331.648 (một ô của câu 1(c)). Hai số này đã có trong bài giảng (Ví dụ 1 Nhận xét, Ví dụ 2 câu c), và ô 32.768 của câu 1(c) chính là đáp án câu ôn tập 3, nên đây không phải lộ đáp án mới; nhưng nên sửa câu khẳng định (ví dụ "phần lớn số liệu báo cáo khác test; hai số trùng ví dụ bài giảng") hoặc đổi câu 1(c) sang ngữ cảnh khác (ví dụ 16.384) để câu hỏi có giá trị luyện tập.
4. [starter/chay_lmstudio.py, hàm `do_toc_do`] Biến `dau_cuoi` được đo nhưng không đưa vào `cac_lan` dưới khoá `dau_cuoi_s`, và `trung_vi_lan_do` không trả thông lượng đầu–cuối; sinh viên đo thật phải tự tính trung vị thông lượng đầu–cuối mà câu 2 yêu cầu. Nên lưu `"dau_cuoi_s": dau_cuoi` vào mỗi lần và in thêm trung vị `chi_so_toc_do(...)["thong_luong_dau_cuoi"]`.
5. [solution/dap-an-bao-cao.md câu 3(d)] Câu "cả ba mô hình API đều rẻ hơn máy cục bộ trừ Gemini 3.5 Flash" tự mâu thuẫn; nên viết "hai mô hình Flash-Lite rẻ hơn máy cục bộ, Gemini 3.5 Flash đắt hơn (hoà vốn ở 306 yêu cầu/ngày)".
6. [du_lieu/config_qwen2.5-0.5b-instruct.json] Có khoá `architectures`, tệp 7B thì không; không ảnh hưởng test, nhưng nên thống nhất hai tệp rút gọn (cùng bỏ hoặc cùng giữ).

## Câu hỏi cho giảng viên (cần con người quyết)
1. Phòng máy có cài được LM Studio không; nếu không, dùng `so_do_gia_lap.json` hay bộ số đo do giảng viên đo trước cho câu 2 (README mục 2)?
2. Văn bản pháp lý Việt Nam về bảo vệ dữ liệu cá nhân dùng cho câu 4 (đang để `[Cần bổ sung]`, giống bài giảng mục 3.5).
3. Cách nộp (tệp riêng hay `LAB10-<MaSV>.zip`) và hạn nộp.
4. Giá Gemini [W95] lấy từ bản lưu đệm không rõ ngày: cần kiểm lại trước buổi học; nếu giá đổi thì đáp án câu 3 và test `chi_phi_api` (Ví dụ 4) cần cập nhật đồng bộ với bài giảng.

## Phản hồi của tác giả
(Lượt sửa 2, 2026-12-19. Số test bắt buộc giữ nguyên 37 (12/10/8/7), tuỳ chọn 8; các assert mới gộp vào test có sẵn, nên bảng mục 3, rubric A và mốc thang không đổi.)

Blocking
1. `test_client_loi_ket_noi_va_ma_loi_http`: thêm vòng lặp mã 503 và 404 kèm thân hợp lệ `PHAN_HOI_OK`, đều phải ném `LLMKhongSanSang`; giữ trường hợp cũ. README nhiệm vụ 3 ghi thêm "kể cả khi thân phản hồi là JSON hợp lệ". Đột biến M1 (bỏ `raise_for_status()`) nay trượt 1 test.
2. `test_trung_vi_khong_bo_lan_dau_va_rong`: thêm bộ `LAN_DO_KHAC_TOKEN` = (120; 4,0), (180; 3,0), (200; 5,0), tốc độ từng lần 30, 60, 40, trung vị 40,0 (theo định nghĩa README nhiệm vụ 2); kiểm cả `bo_lan_dau=False` và có lần khởi động đứng đầu. Không dùng số liệu của `so_do_gia_lap.json`. Đột biến M2 (tỉ số các trung vị, 45,0), chia cố định 200 (50,0) và trung bình (43,33) đều trượt.

Non-blocking
1. `test_doc_phan_hoi_sai_cau_truc`: thêm trường hợp thiếu `model`; M3 (`d.get("model", ...)`) nay trượt. Payload thiếu `model` đã bị `test_tao_payload_cau_truc` bắt (so sánh nguyên dict).
2. `test_chat_503_khong_lo_chi_tiet`: thêm LLM giả ném `RuntimeError`, kỳ vọng 500 (`TestClient(..., raise_server_exceptions=False)`); README nhiệm vụ 4 ghi rõ chỉ bắt `LLMKhongSanSang`, không bắt `Exception`. M4 nay trượt.
3. README mục "Báo cáo" và docstring `tests/test_lab10.py`: sửa câu khẳng định thành "phần lớn số liệu khác test; hai số trùng vì đã có trong bài giảng" (b hiệu dụng q4_k_m ở câu 1(a), KV cache 4.096 ở câu 1(c)).
4. `starter/chay_lmstudio.py`: lưu `"dau_cuoi_s"` vào mỗi lần đo và in trung vị thông lượng đầu–cuối (bỏ lần khởi động) bằng `chi_so_toc_do(..., dau_cuoi_s=...)`. Tệp vẫn là mã minh hoạ, chưa chạy với LM Studio thật.
5. `solution/dap-an-bao-cao.md` câu 3(d): viết lại thành "hai mô hình Flash-Lite rẻ hơn máy cục bộ, còn Gemini 3.5 Flash đắt hơn (hoà vốn ở 306 yêu cầu/ngày)".
6. `du_lieu/config_qwen2.5-0.5b-instruct.json`: bỏ khoá `architectures` cho thống nhất với tệp 7B (không test nào dùng khoá này).

Kiểm tra lại: solution 45/45 đạt; starter 37/37 test bắt buộc FAIL, tất cả do `NotImplementedError`; 6 đột biến (M1, M2, chia 200, trung bình, M3, M4) chạy trong `/tmp` đều bị bắt; `python scripts/verify.py LAB-10` PASS (0 lỗi, 1 cảnh báo là 3 chỗ `[Cần bổ sung…]` dành cho giảng viên). Các câu hỏi cho giảng viên vẫn để ngỏ.
