# Bài thực hành tuần 12 — Đánh giá RAG, chat memory và Gemini đa phương thức

Mã bài: LAB-12 · Học phần AI401 · Buổi thực hành tuần 12 (bài giảng: `curriculum/01-lectures/tuan-12.md`)
Cải biên từ: [S01, Bài thực hành Chương 4, tiêu chí 3 "Guardrails & Bộ test Evals"] (bộ Evals đo tỷ lệ đúng và độ trễ; đồ án yêu cầu ≥20 câu, lab này ≥10 câu) và từ Ví dụ 1–6 của bài giảng tuần 12. Khung buổi thực hành theo mục 9 bài giảng tuần 12 ("Lab xây bộ ≥10 câu Evals và đo; peer review kết quả"). Bài nối tiếp LAB-11: dùng lại kho quy định giả lập bản tuần 12 và embedding đồ chơi `NhungTuiAmTiet`. Registry không có nguồn nhóm `exercise`/`exam`.

## 1. Mục tiêu
- Tính các chỉ số truy xuất Hit@k, Recall@k, Precision@k, MRR và độ trễ p50/p95 theo đúng định nghĩa bài giảng [W117][W26][W23] — *(CLO5 · Bloom 3)*
- Cài các evaluator cho câu trả lời: evaluator mã theo từ khoá và câu từ chối, độ trung thực *faithfulness* $F = |V|/|S|$ với một "giám khảo" tất định thay LLM [W113][W115], Cohen's kappa giữa hai người chấm [W26]; chạy bộ câu hỏi vàng trên hai cấu hình RAG [W116][S01, Chương 4, Module 4.3] — *(CLO5 · Bloom 3)*
- Viết bộ ≥10 câu hỏi vàng đủ năm loại, phân tích lỗi theo nhóm, đề xuất và đánh giá một cải tiến bằng chạy lại Evals (báo cáo câu 1–4) [W97][W114][W116] — *(CLO5 · Bloom 4–5)*
- Cài chat memory theo thread bằng `create_agent(..., checkpointer=InMemorySaver())`, ước lượng token lịch sử và cắt lịch sử theo ngân sách [W109] — *(CLO6 · Bloom 3)*
- Mô tả và kiểm tra yêu cầu Gemini đa phương thức (ảnh, PDF, âm thanh) theo giới hạn kích thước và chi phí token của từng loại dữ liệu, không gọi mạng [W110][W111][W112][S01, Chương 4, Module 4.1] — *(CLO6 · Bloom 3)*; chọn cấu hình bộ nhớ và đầu vào đa phương thức cho đồ án (báo cáo câu 5) — *(CLO6 · Bloom 6)*

Về mức Bloom: CLO5 ở mức 5 (Đánh giá) và CLO6 ở mức 6 trong `clo.json`. Phần lập trình chấm tự động ở mức 3; mức 4–5 nằm ở báo cáo câu 2–4 (phân tích lỗi, đánh giá cải tiến, đánh giá evaluator), mức 6 ở câu 5, giống cách bài giảng tuần 12 gắn nhãn mục tiêu.

## 2. Yêu cầu chuẩn bị
- Kiến thức: Tuần 12 (mục 3.2–3.7; Ví dụ 1–6), Tuần 11 (pipeline RAG, ngưỡng từ chối, Hit@k/MRR của LAB-11), Tuần 6 (Pydantic), Tuần 3 (precision/recall, chia train/dev/test).
- Môi trường **phần chấm tự động**: Python có `langchain`, `langchain-core`, `langchain-text-splitters`, `langgraph`, `pydantic`, `numpy`, `scikit-learn`, `pytest`. Không cần mạng, khoá API hay GPU. Bản biên soạn đã chạy với Python 3.13.18, `langchain` 1.7.0, `langchain-core` 1.9.5, `langchain-text-splitters` 1.2.0, `langgraph` 1.3.4 (`langgraph-checkpoint` 4.4.1), pydantic 2.13.5, NumPy 2.5.3, scikit-learn 1.10.0, pytest 9.1.1. Không có gói `ragas`; mọi chỉ số tự cài bằng Python thuần. [Cần bổ sung tài liệu: phiên bản Python và cách cài gói của phòng máy.]
- Môi trường **phần tuỳ chọn Gemini** (`goi_gemini.py`): gói `google-genai`, mạng, khoá API [W46]. Không bắt buộc, không chấm.

### Dữ liệu và mã cho sẵn
| Đường dẫn | Nội dung | Dùng cho |
|---|---|---|
| `du_lieu/kho-tuan12/` | 3 tệp quy định giả lập bản tuần 12 (`bao-mat.md` 407, `cong-tac-phi.md` 457, `nghi-phep.md` 479 ký tự). **Chép nguyên văn** từ `curriculum/02-labs/lab-11/du_lieu/kho-tuan12/` (cùng mã SHA-1), vốn chép từ đầu mục 4 bài giảng tuần 12; ra 9 chunk ở $(200, 40)$ | Nhiệm vụ 2, bộ câu hỏi vàng của bạn, báo cáo |
| `du_lieu/cau_hoi_vang_vd6.json` | 10 câu hỏi vàng của Ví dụ 6 (chép nguyên văn từ `evals_rag.py`): 8 trong phạm vi, 2 ngoài phạm vi | Nhiệm vụ 2, báo cáo |
| `starter/nhung_gia.py` | `NhungTuiAmTiet` của bài giảng tuần 11 (chép nguyên văn từ LAB-11) | Hệ RAG giả lập |
| `starter/he_rag_gia.py` | Hệ RAG giả lập của Ví dụ 6, đóng gói thành `tao_he_thong(nguong, dung_lich_su, k)`; cấu hình A = `(0.25, False)`, B = `(0.27, True)` | Nhiệm vụ 2 |
| `starter/mo_hinh_gia.py` | Mô hình chat giả lập `MoHinhNhoTen` của Ví dụ 1(a) | Nhiệm vụ 3 |
| `starter/cau_hoi_vang_cua_toi.json` | Mẫu rỗng cho bộ câu hỏi vàng **của bạn** | Nhiệm vụ 2 |
| `starter/goi_gemini.py` | Gọi Gemini thật và LLM judge — **mã minh hoạ, chưa chạy** | Câu 6 tuỳ chọn |

Không sửa `nhung_gia.py`, `he_rag_gia.py`, `mo_hinh_gia.py` và dữ liệu trong `du_lieu/`. Mọi dữ liệu là giả lập, không phải quy định thật.

## 3. Đề bài
Bạn hoàn thiện `starter/lab12.py` (25 hàm/phương thức có `TODO`, chia 5 nhiệm vụ), viết bộ câu hỏi vàng `starter/cau_hoi_vang_cua_toi.json`, rồi viết báo cáo. Giữ nguyên tên hàm, chữ ký, các hằng số cho sẵn (`CAU_TU_CHOI`, `LOAI_CAU`, nhóm giới hạn ở nhiệm vụ 4) và hai lớp Pydantic (chỉ viết thân validator).

| Phần | Nội dung | Test | Tính điểm |
|---|---|---|---|
| Bắt buộc | Nhiệm vụ 1–4 và bộ câu hỏi vàng (`tests/test_lab12.py`) | 45 (11 + 15 + 10 + 9) | Tiêu chí A (6,0) và B (2,0) |
| Tuỳ chọn | Nhiệm vụ 5 (`tests/test_optional_lab12.py`) | 4 | Không |
| Bắt buộc, không chấm tự động | `bao-cao.md` câu 1–5 | — | Tiêu chí C (2,0) |
| Tuỳ chọn, không chấm | Gọi Gemini thật / LLM judge (`goi_gemini.py`), câu 6 | — | Không |

Quy ước chung: tham số sai ném `ValueError` (lỗi kiểm tra của Pydantic là `ValidationError`, một lớp con của `ValueError`); hàm không sửa đầu vào; mọi tỉ lệ là số thực trong $[0, 1]$.

### Nhiệm vụ 1 (cơ bản) — chỉ số truy xuất và độ trễ *(CLO5 · Bloom 3)* — bắt buộc, 11 test
Ký hiệu như mục 3.5 bài giảng: $G_q$ là tập đoạn đúng, $R_q^{(k)}$ là $k$ phần tử đầu của danh sách trả về, $|Q|$ là số câu. Đoạn được đại diện bằng mã chuỗi (ví dụ `"c2"`).
- `hang_dau_tien(tra_ve, dung)`: hạng (từ 1) của phần tử đầu tiên trong `tra_ve` thuộc `dung`; không có → `None`. `dung` rỗng → `ValueError` (câu ngoài phạm vi không tính chỉ số truy xuất).
- `chi_so_mot_cau(tra_ve, dung, k)` trả `{"hit", "recall", "precision", "rr"}`:
  - `hit` = 1,0 nếu $G_q \cap R_q^{(k)} \ne \varnothing$, ngược lại 0,0; `recall` $= |G_q \cap R_q^{(k)}| / |G_q|$; `precision` $= |G_q \cap R_q^{(k)}| / k$ — mẫu số **luôn là $k$**, kể cả khi `tra_ve` có ít hơn $k$ phần tử [mục 3.5 bài giảng][W26];
  - phép giao tính trên **tập hợp** (phần tử lặp lại trong `tra_ve` chỉ đếm một lần);
  - `rr` $= 1/r_q$ với $r_q$ là hạng của đoạn đúng đầu tiên trên **toàn bộ** `tra_ve` (không cắt theo $k$), bằng 0 nếu không có [W117];
  - `k` không phải số nguyên ≥ 1 → `ValueError`.
- `chi_so_truy_xuat(cac_cau, k)`: `cac_cau` là danh sách cặp `(tra_ve, dung)`; trả `{"so_cau", "hit_at_k", "recall_at_k", "precision_at_k", "mrr"}` là trung bình các giá trị của từng câu. Danh sách rỗng → `ValueError`.
- `phan_vi(gia_tri, q)`: phân vị theo nội suy tuyến tính như `quantile` của pandas (mặc định `interpolation='linear'`) [W23]: sắp xếp tăng dần $x_{(0)} \le \dots \le x_{(n-1)}$, $h = (n-1)q$, $Q = x_{(\lfloor h \rfloor)} + (h - \lfloor h \rfloor)(x_{(\lfloor h \rfloor + 1)} - x_{(\lfloor h \rfloor)})$. Rỗng hoặc $q \notin [0, 1]$ → `ValueError`.
- `tom_tat_do_tre(ms)` trả `{"trung_binh", "p50", "p95"}`; rỗng → `ValueError`.

Kiểm tay (Ví dụ 3, 4 bài giảng): Hit@1 = 0,4; Hit@3 = 0,8; Recall@3 = 0,7; Recall@5 = 0,8; Precision@3 ≈ 0,333; MRR ≈ 0,567; độ trễ Ví dụ 4: trung bình 2,015, p50 = 1,35, p95 = 6,935.

### Nhiệm vụ 2 (vận dụng) — chấm câu trả lời và chạy bộ Evals *(CLO5 · Bloom 3)* — bắt buộc, 15 test
Một **câu hỏi vàng** là một `dict` gồm `id`, `loai` (một trong `LOAI_CAU`: `truc_tiep`, `dien_dat_khac`, `noi_tiep`, `suy_luan`, `ngoai_pham_vi`), `lich_su` (danh sách câu hỏi trước, dùng cho câu nối tiếp), `cau_hoi`, `tu_khoa` (chuỗi phải có trong câu trả lời đúng) và `bang_chung` (chuỗi phải có trong đoạn truy xuất đúng) — lược đồ của Ví dụ 6 [W116]. Mọi hàm dưới đây gặp `loai` ngoài `LOAI_CAU` → `ValueError`.
- `cham_tu_khoa(muc, tra_loi)` — evaluator mã của Ví dụ 6: câu `ngoai_pham_vi` đạt khi và chỉ khi `tra_loi == CAU_TU_CHOI` (so bằng **chính xác**, không cắt khoảng trắng, không chấp nhận thêm trích dẫn); câu khác đạt khi **mọi** chuỗi trong `tu_khoa` xuất hiện trong `tra_loi`, không phân biệt hoa thường (`.lower()` hai phía). Câu trong phạm vi có `tu_khoa` rỗng → `ValueError`.
- `hang_bang_chung(muc, cac_doan)`: `cac_doan` là danh sách nội dung đoạn theo thứ tự truy xuất; trả hạng (từ 1) của đoạn đầu tiên chứa **ít nhất một** chuỗi trong `bang_chung`; không có → `None`; câu `ngoai_pham_vi` → `None`. Câu trong phạm vi có `bang_chung` rỗng → `ValueError`.
- `tach_khang_dinh(tra_loi)` tách câu trả lời thành danh sách khẳng định (*statement*) theo đúng 4 bước:
  1. bỏ mọi dấu trích dẫn cùng khoảng trắng đứng trước nó, khớp biểu thức `\s*\[\s*\d+(?:\s*,\s*\d+)*\s*\]` (ví dụ ` [1]`, ` [1, 2]`);
  2. cắt chuỗi tại mọi vị trí **sau** một trong các dấu `.` `;` `!` `?` mà theo sau là ít nhất một ký tự khoảng trắng (biểu thức `(?<=[.;!?])\s+`), nên dấu chấm trong số như `200.000` hay `2.5` không cắt;
  3. với mỗi phần: bỏ khoảng trắng hai đầu, bỏ các dấu `.` `;` `!` `?` ở cuối, rồi bỏ khoảng trắng hai đầu lần nữa (`p.strip().rstrip(".;!?").strip()`);
  4. bỏ các phần rỗng.
- `giam_khao_gia_lap(khang_dinh, ngu_canh, nguong_tu=0.5)` — "giám khảo" **tất định** đóng vai LLM trong RAGAS (không phải LLM, chỉ để chạy ngoại tuyến): trả `True` (có căn cứ) khi đồng thời
  (a) mọi **con số** trong khẳng định có trong tập con số của ngữ cảnh — con số là chuỗi khớp `\d+(?:[.,]\d+)*`, so theo **cả chuỗi số** (số `1` không khớp với `12`);
  (b) tỉ lệ âm tiết của khẳng định có trong ngữ cảnh ≥ `nguong_tu` — âm tiết là token `\w+` sau khi chuyển chữ thường, tính trên **tập** âm tiết khác nhau của mỗi bên.
  Khẳng định không có âm tiết nào → `False`.
- `do_trung_thuc(tra_loi, cac_doan, giam_khao=giam_khao_gia_lap)`: $F = |V|/|S|$, $S$ = `tach_khang_dinh(tra_loi)`, $V$ = các khẳng định được giám khảo chấm có căn cứ [W113, mục 3]. Ngữ cảnh là `"\n\n".join(cac_doan)`; gọi `giam_khao(khang_dinh, ngu_canh)` **đúng một lần cho mỗi khẳng định, theo thứ tự**. Trả `{"so_khang_dinh", "co_can_cu", "F", "khong_can_cu"}` (`khong_can_cu`: các khẳng định bị chấm không có căn cứ, giữ thứ tự). Không có khẳng định nào → `ValueError`.
- `cohen_kappa_nhi_phan(a, b)`: hai dãy nhãn 0/1 cùng độ dài, khác rỗng; trả `{"p_o", "p_e", "kappa"}` theo công thức mục 3.6 bài giảng: $p_e = p_1^A p_1^B + (1 - p_1^A)(1 - p_1^B)$, $\kappa = (p_o - p_e)/(1 - p_e)$; kết quả trùng `sklearn.metrics.cohen_kappa_score` [W26]. Nhãn khác 0/1, độ dài lệch, rỗng, hoặc $p_e = 1$ (kappa không xác định) → `ValueError`.
- `chay_bo_evals(he_thong, bo_cau_hoi, k=3, dong_ho=time.perf_counter)` — cải biên hàm `chay` của Ví dụ 6. `he_thong(muc)` trả `{"tra_loi": str, "doan": [nội dung đoạn theo thứ tự truy xuất], ...}` (khoá khác bỏ qua). Với **mỗi** câu theo thứ tự: gọi `t0 = dong_ho()`, `kq = he_thong(muc)`, `t1 = dong_ho()` (đúng thứ tự này, ba lời gọi), `ms = (t1 - t0) * 1000`; chỉ xét `kq["doan"][:k]`. Mỗi dòng kết quả: `{"id", "loai", "hang", "dung", "F", "ms"}` với `hang` = `hang_bang_chung` trên $k$ đoạn đầu, `dung` = `cham_tu_khoa`, `F` = `do_trung_thuc(tra_loi, k đoạn đầu)["F"]` nếu câu trong phạm vi **và** `tra_loi != CAU_TU_CHOI`, ngược lại `None`. Bảng tổng hợp:

  | Khoá | Cách tính | Khi nhóm rỗng |
  |---|---|---|
  | `so_cau` | số câu | — |
  | `hit_at_k`, `mrr` | trung bình trên câu **trong phạm vi**: 1/0 theo `hang` có hay không; $1/$`hang` hoặc 0 | `None` |
  | `ty_le_dung` | tỉ lệ `dung` trên mọi câu | — |
  | `dung_trong_pv`, `tu_choi_dung` | tỉ lệ `dung` trên câu trong phạm vi / ngoài phạm vi | `None` |
  | `trung_thuc_tb` | trung bình `F` trên các dòng có `F` khác `None` | `None` |
  | `p50_ms`, `p95_ms` | `phan_vi` của cột `ms` | — |

  `bo_cau_hoi` rỗng hoặc `k < 1` → `ValueError`.
- **Bộ câu hỏi vàng của bạn** — `cau_hoi_vang_cua_toi.json` (khoá `"cau_hoi"`), trên `du_lieu/kho-tuan12/`, theo lược đồ trên. Test kiểm bằng quy tắc riêng (không dùng hàm của bạn): ≥10 câu; `id` khác rỗng, không trùng; có **đủ 5 loại**, ≥2 câu `ngoai_pham_vi`; câu `noi_tiep` có `lich_su` khác rỗng; câu ngoài phạm vi có `tu_khoa` và `bang_chung` đều là `[]`; câu trong phạm vi có `tu_khoa` và `bang_chung` khác rỗng, mỗi chuỗi bằng chứng xuất hiện **nguyên văn** trong một tệp của kho; không câu nào trùng (bỏ khoảng trắng hai đầu, chữ thường) với câu của Ví dụ 6. Nên chọn bằng chứng ngắn (một cụm trong một câu) để nằm gọn trong một chunk; gán nhãn bằng chuỗi bằng chứng thay vì mã chunk giúp nhãn vẫn đúng khi đổi `chunk_size` (mục 3.4 bài giảng). Bộ này là dữ liệu giả lập do bạn viết, không đưa thông tin cá nhân.

Kiểm tay (Ví dụ 6): `chay_bo_evals(tao_he_thong(0.25, False), cau_hoi_vang_vd6)` cho Hit@3 = 0,875; MRR ≈ 0,583; tỷ lệ đúng 0,3; cấu hình B `(0.27, True)` cho MRR ≈ 0,646, tỷ lệ đúng 0,5, từ chối đúng 1,0.

### Nhiệm vụ 3 (vận dụng) — chat memory *(CLO6 · Bloom 3)* — bắt buộc, 10 test
- `token_dau_vao(s, u, a, n, giu_luot=None)` trả danh sách $[T_1, \dots, T_n]$ với $T_i = s + (u + a)\cdot m_i + u$, trong đó $m_i = i - 1$ khi gửi lại toàn bộ lịch sử (`giu_luot=None`, công thức mục 3.2 bài giảng) và $m_i = \min(i - 1, \text{giu\_luot})$ khi chỉ giữ `giu_luot` lượt gần nhất (Ví dụ 2b); `giu_luot=0` nghĩa là không giữ lượt nào. Tham số phải là số nguyên ≥ 0, $n \ge 1$; sai → `ValueError`.
- `cat_lich_su(tin_nhan, ngan_sach, dem_token=None)` — chiến lược **cắt** [W109], tương đương `trim_messages(..., strategy="last", include_system=True, start_on="human")` của Ví dụ 1(c). `dem_token(tin_nhan) -> int` đếm token của **một** tin nhắn; `None` nghĩa là mỗi tin nhắn tính 1 (như `token_counter=len` của Ví dụ 1c). Quy tắc:
  1. nếu tin nhắn đầu là `SystemMessage` thì luôn giữ nó; số token của nó lớn hơn `ngan_sach` → `ValueError`;
  2. trong phần còn lại, lấy **hậu tố dài nhất** (các tin nhắn liền nhau ở cuối) có tổng token ≤ `ngan_sach` trừ token của system message (nếu có);
  3. bỏ các tin nhắn ở đầu hậu tố cho đến khi tin đầu là `HumanMessage` (lịch sử phải bắt đầu bằng tin người dùng [W109]); nếu không còn tin nào thì hậu tố rỗng.
  `ngan_sach` không phải số nguyên ≥ 0 → `ValueError`; danh sách rỗng → `[]`. Được dùng thẳng `trim_messages` của `langchain-core` (đã kiểm hành vi khớp quy tắc trên với bản 1.9.5) hoặc tự viết.
- `tao_tro_ly(model, co_bo_nho=True, system_prompt=None)`: `create_agent(model=..., tools=[], system_prompt=..., checkpointer=InMemorySaver() nếu co_bo_nho, ngược lại None)` [W109] (Ví dụ 1a, 1b).
- `hoi(tro_ly, noi_dung, thread_id)`: gọi `invoke` với tin nhắn người dùng và cấu hình `{"configurable": {"thread_id": thread_id}}`, trả nội dung tin nhắn cuối. Cùng `thread_id` dùng chung lịch sử, khác `thread_id` thì tách biệt [W109].
- `lich_su_thread(tro_ly, thread_id)`: danh sách tin nhắn đã lưu của thread (đọc từ trạng thái agent qua checkpointer, ví dụ `get_state(cau_hinh).values`); thread chưa có → `[]`.
- `hoi`, `lich_su_thread`: `thread_id` rỗng hoặc chỉ có khoảng trắng → `ValueError`.

Kiểm tay: Ví dụ 2 cho $T_{20} = 4150$, tổng 45.000; giữ 3 lượt tổng 17.800. Ví dụ 1(a) với `MoHinhNhoTen`: lượt 2 của `sv-01` "đã thấy 3 tin nhắn", `sv-02` "đã thấy 1 tin nhắn". `InMemorySaver` giữ dữ liệu trong RAM, mất khi tắt tiến trình; production dùng checkpointer lưu bền [W109].

### Nhiệm vụ 4 (vận dụng) — yêu cầu Gemini đa phương thức, không gọi mạng *(CLO6 · Bloom 3)* — bắt buộc, 9 test
Các hằng số cho sẵn trong `lab12.py` lấy từ bảng mục 3.3 bài giảng:

| Hằng | Giá trị | Nguồn |
|---|---|---|
| `MIME_ANH` | `image/png`, `image/jpeg`, `image/webp`, `image/heic`, `image/heif` | [W110] |
| `MIME_PDF` | `application/pdf` | [W111] |
| `MIME_AM_THANH` | 13 loại: `audio/wav`, `audio/mp3`, `audio/aiff`, `audio/aac`, `audio/ogg`, `audio/flac`, `audio/mpeg`, `audio/m4a`, `audio/l16`, `audio/opus`, `audio/alaw`, `audio/mulaw`, `audio/webm` | [W112] |
| `GIOI_HAN_INLINE_BYTE` | 20 MB: tổng yêu cầu (prompt văn bản, system instruction, dữ liệu nhúng) khi nhúng ảnh/âm thanh | [W110][W112] |
| `GIOI_HAN_PDF_BYTE`, `GIOI_HAN_PDF_TRANG` | 50 MB, 1000 trang; áp dụng cho cả nhúng trực tiếp lẫn Files API | [W111] |
| `SO_ANH_TOI_DA` | 3.600 tệp ảnh mỗi yêu cầu | [W110] |
| `AM_THANH_TOI_DA_GIAY` | 9,5 giờ = 34.200 giây mỗi prompt | [W112] |
| `TOKEN_MOI_O_ANH`, `NGUONG_ANH_NHO` | 258 token; ảnh có cả hai chiều ≤ 384 px | [W110] |
| `TOKEN_MOI_TRANG_PDF`, `TOKEN_MOI_GIAY_AM_THANH` | 258 token/trang; 32 token/giây | [W111][W112] |

Quy ước của bài (không có trong nguồn, cần theo đúng để test khớp):
- `MB = 1024 × 1024` byte. Trang Gemini ghi "20MB"/"50MB" mà không định nghĩa MB. [Cần bổ sung tài liệu: định nghĩa MB (10^6 hay 2^20 byte) trong giới hạn của Gemini API.]
- Byte của dữ liệu nhúng PDF **không** tính vào giới hạn 20 MB, vì [W111] nêu giới hạn riêng 50 MB cho PDF ở cả hai cách gửi và không nêu 20 MB (bài giảng mục 3.3 tách hai trường hợp). [Cần bổ sung tài liệu: Gemini có tính PDF nhúng vào tổng 20 MB của yêu cầu hay không.]
- Giới hạn kích thước của Files API cho ảnh/âm thanh không kiểm, vì bài giảng không nêu. [Cần bổ sung tài liệu: giới hạn kích thước tệp của Files API.]

Yêu cầu:
- `loai_tep(mime_type)` → `"anh"`, `"pdf"` hoặc `"am_thanh"`; so sau khi bỏ khoảng trắng hai đầu và chuyển chữ thường; MIME khác → `ValueError`.
- Lớp `TepDinhKem` (cho sẵn các trường `ten`, `mime_type`, `so_byte`, `cach_gui` ∈ {`"inline"`, `"files_api"`}, `rong`, `cao`, `so_trang`, `thoi_luong_giay`): viết thân validator `_kiem_truong_theo_loai` — MIME phải hỗ trợ (dùng `loai_tep`); ảnh cần `rong` và `cao`; PDF cần `so_trang`; âm thanh cần `thoi_luong_giay`; thiếu → `ValueError`. Trường không thuộc loại tệp được bỏ qua. Lớp `YeuCauGemini` (`model`, `prompt`, `system_instruction`, `tep`) cho sẵn hoàn chỉnh. Pydantic theo Tuần 6 [W43].
- `uoc_luong_token_anh(rong, cao)`: 258 nếu **cả hai** chiều ≤ 384; ngược lại đơn vị cắt $c = \lfloor \min(\text{rong}, \text{cao})/1{,}5 \rfloor$, số ô $= \lceil \text{rong}/c \rceil \times \lceil \text{cao}/c \rceil$ (làm tròn lên, khớp ví dụ 960×540 → 3 × 2 ô của trang), token = 258 × số ô [W110]. Tính bằng số nguyên: $\lfloor m/1{,}5 \rfloor = \lfloor 2m/3 \rfloor$. Quy ước của bài: nếu $c = 0$ thì lấy $c = 1$. Kích thước không phải số nguyên ≥ 1 → `ValueError`.
- `uoc_luong_token(tep)`: ảnh theo hàm trên; PDF 258 × `so_trang` [W111]; âm thanh 32 × $\lceil$`thoi_luong_giay`$\rceil$ (làm tròn lên số giây là quy ước của bài) [W112].
- `kiem_tra_gioi_han(yc)` trả danh sách mã lỗi, mỗi mã tối đa một lần, **theo thứ tự của hằng `MA_LOI`**, rỗng nếu hợp lệ. Mọi so sánh là "vượt" (lớn hơn hẳn); bằng giới hạn là hợp lệ:
  - `VUOT_20MB_INLINE`: số byte UTF-8 của `prompt` + số byte UTF-8 của `system_instruction` + tổng `so_byte` các tệp **ảnh và âm thanh** có `cach_gui == "inline"` vượt `GIOI_HAN_INLINE_BYTE`;
  - `PDF_VUOT_50MB`: có tệp PDF (bất kể cách gửi) có `so_byte` vượt 50 MB; `PDF_VUOT_1000_TRANG`: có tệp PDF có `so_trang` vượt 1000;
  - `VUOT_3600_ANH`: số tệp ảnh (bất kể cách gửi) vượt 3600;
  - `AM_THANH_VUOT_9_5_GIO`: **tổng** `thoi_luong_giay` các tệp âm thanh (bất kể cách gửi) vượt 34.200.
- `xay_yeu_cau(yc)`: nếu `kiem_tra_gioi_han` khác rỗng → `ValueError` (thông điệp chứa các mã lỗi). Ngược lại trả bản mô tả yêu cầu (không phải định dạng truyền thật của API):

  ```python
  {"model": yc.model,
   "system_instruction": yc.system_instruction,
   "contents": [{"loai": "tep", "ten": ..., "mime_type": <đã chuyển chữ thường>, "cach_gui": ...},  # mỗi tệp, giữ thứ tự
                {"loai": "van_ban", "text": yc.prompt}],                                         # prompt văn bản ĐẶT SAU CÙNG
   "token_tep": <tổng uoc_luong_token của các tệp>}
  ```

  Đặt prompt văn bản sau phần ảnh theo khuyến nghị của [W110]. `token_tep` chỉ là ước lượng phần tệp (trang Gemini ghi công thức ô ảnh là xấp xỉ), không gồm token của prompt.

**Về bảo mật:** gửi ảnh hoá đơn, PDF quy chế hay ghi âm họp là gửi dữ liệu tới máy chủ Google; chính `bao-mat.md` trong kho mẫu cấm gửi tài liệu mức Mật qua dịch vụ AI trực tuyến (bài giảng mục 3.3).

### Nhiệm vụ 5 (mở rộng, tuỳ chọn) — so sánh cấu hình và tự chuyển sang Files API — 4 test, không tính điểm
- `so_sanh_hai_cau_hinh(dong_a, dong_b)`: hai bảng từng câu (đầu ra thứ nhất của `chay_bo_evals`) có cùng tập `id`, không trùng (sai → `ValueError`). Trả `{"hoi_quy": [...], "cai_thien": [...]}`: `id` từ đạt ở A thành không đạt ở B, và ngược lại, theo thứ tự của `dong_a` — kiểm thử hồi quy [W116].
- `chuyen_sang_files_api(yc)`: trả **bản sao** của `yc` trong đó các tệp ảnh/âm thanh inline được chuyển lần lượt sang `"files_api"` theo `so_byte` giảm dần (bằng nhau thì theo `ten` tăng dần), dừng ngay khi phần inline không còn vượt 20 MB; nếu chuyển hết vẫn vượt (prompt và system instruction đã quá lớn) → `ValueError`. Files API cũng hiệu quả hơn khi dùng lại cùng một tệp nhiều lần [W110][W112].

### Báo cáo (`bao-cao.md`, mẫu trong `starter/bao-cao.md`) — mỗi câu tối đa khoảng 8 dòng hoặc một bảng
1. *(CLO5 · Bloom 3)* Chạy `chay_bo_evals` với cấu hình A và B trên **hai** bộ câu hỏi: Ví dụ 6 và bộ của bạn. Lập bảng tổng hợp đủ các khoá của `chay_bo_evals`, ghi rõ số câu (mẫu số) của mỗi tỉ lệ. Nêu phân bố loại câu trong bộ của bạn và lý do chọn mỗi câu nối tiếp, diễn đạt khác.
2. *(CLO5 · Bloom 4)* Với mỗi câu **sai** của cấu hình A trên bộ của bạn, xếp vào một nhóm lỗi theo cây quyết định mục 3.7 bài giảng (ngưỡng/từ chối, truy xuất, xếp hạng, sinh) và chỉ ra cột nào trong bảng từng câu (`loai`, `hang`, `dung`, điểm top-1 nếu cần) cho biết điều đó.
3. *(CLO5 · Bloom 5)* Chọn **một** thay đổi gắn với một nhóm lỗi ở câu 2 (ví dụ chỉ ghép lịch sử, hoặc chỉ đổi ngưỡng, hoặc đổi `k`), chạy lại cả hai bộ, liệt kê câu cải thiện và câu hồi quy. Đánh giá kết luận của bạn: cỡ mẫu (mỗi câu bao nhiêu điểm phần trăm), ngưỡng có được chọn sau khi xem điểm của chính bộ đó không, cần kiểm thêm trên dữ liệu nào [W116].
4. *(CLO5 · Bloom 4)* So hai evaluator: (a) tìm trong bảng từng câu (của bạn hoặc của Ví dụ 6) các câu có `F` = 1 nhưng `dung` = False và giải thích vì sao độ trung thực cao không có nghĩa là trả lời đúng (gợi ý: bước sinh giả lập trích nguyên câu); (b) tự viết một câu trả lời sai ý cho một câu trong phạm vi mà `cham_tu_khoa` vẫn chấm đạt, chạy hàm để xác nhận. Tự chấm tay độc lập ≥10 câu trả lời của cấu hình A (đạt/không đạt), tính kappa với `cham_tu_khoa` bằng `cohen_kappa_nhi_phan` và nhận xét theo mốc của [W26]. Nêu hai hạn chế của `giam_khao_gia_lap` so với LLM judge, và hai thiên lệch của LLM judge cần phòng khi thay nó vào [W114].
5. *(CLO6 · Bloom 6)* Cho đồ án của nhóm: (a) ước lượng $s, u, a, n$ cho một phiên điển hình, dùng `token_dau_vao` tính tổng token khi gửi toàn bộ và khi giữ $m$ lượt (tự chọn $m$), chọn chiến lược cắt/xoá/tóm tắt và nêu thông tin nào không được để mất khi cắt [W109]; (b) mô tả một yêu cầu đa phương thức cụ thể (loại tệp, kích thước, số trang/thời lượng), chạy `kiem_tra_gioi_han` và `xay_yeu_cau`, chọn nhúng trực tiếp hay Files API và lý giải; (c) dữ liệu nào của đồ án không được gửi tới Gemini.
6. *(Tuỳ chọn, không chấm)* Nếu có khoá API: chạy `goi_gemini.py`, thay `cham_tu_khoa` bằng `judge_gemini` trên cùng ≥10 câu và tính kappa với nhãn tay của câu 4.

## 4. Hướng dẫn thực hiện

### 4.1 Phân bổ thời gian
Buổi thực hành 100 phút. Lịch dưới đây là dự kiến, **chưa đo trên lớp**. Khác biệt so với mục 9 bài giảng: bài giảng cho nhóm chạy Evals trên pipeline RAG của nhóm; bài này chấm tự động trên kho mẫu và hệ RAG giả lập, phần pipeline của nhóm dời sang đồ án (mở rộng lên ≥20 câu).

| Thời gian (phút) | Hoạt động | Mốc cần đạt |
|---|---|---|
| 0–10 | Chạy `LAB_TARGET=starter python -m pytest tests/test_lab12.py -q`; đọc lại Ví dụ 6 | Thấy 45 test FAIL |
| 10–30 | Nhiệm vụ 1 | 11 test nhiệm vụ 1 đạt |
| 30–60 | Nhiệm vụ 2: `cham_tu_khoa`, `hang_bang_chung`, `tach_khang_dinh`, `giam_khao_gia_lap`, `do_trung_thuc`, `chay_bo_evals` | Tái lập số liệu Ví dụ 6 (cấu hình A, B) |
| 60–80 | Viết `cau_hoi_vang_cua_toi.json` (≥10 câu), chạy A/B | Test bộ câu hỏi vàng đạt; có bảng câu 1 |
| 80–95 | Peer review chéo theo phiếu mục 9 bài giảng tuần 12: nhóm bạn đọc bảng kết quả, chấm độc lập 5 câu trả lời | Có phiếu peer review |
| 95–100 | Giảng viên nhận xét chung | — |

Nếu đến phút 60 chưa xong `chay_bo_evals`, dùng tạm hàm `chay` của `evals_rag.py` (Ví dụ 6 bài giảng) để có bảng cho peer review. **Phần làm ở nhà** (trước hạn nộp): `cohen_kappa_nhi_phan`, nhiệm vụ 3, 4, đủ 45/45 test bắt buộc, báo cáo câu 1–5; nhiệm vụ 5 và câu 6 nếu muốn.

Ước lượng thời gian làm ở nhà (ước lượng của người biên soạn, **chưa đo** trên sinh viên; không tính nhiệm vụ 5 và câu 6):

| Việc | Ước lượng |
|---|---|
| Hoàn thiện nhiệm vụ 1–2 nếu chưa xong trên lớp | 30–60 phút |
| `cohen_kappa_nhi_phan` | 15–20 phút |
| Nhiệm vụ 3 (chat memory, 10 test) | 60–90 phút |
| Nhiệm vụ 4 (yêu cầu đa phương thức, 9 test) | 60–90 phút |
| Chấm tay ≥10 câu trả lời của cấu hình A (câu 4) | 20–30 phút |
| Báo cáo câu 1–5 | 60–90 phút |
| **Tổng** | **khoảng 4–6,5 giờ** |

Đề cương dự kiến 90 giờ tự học cho 15 tuần, khoảng 6 giờ mỗi tuần (bảng Thông tin chung của đề cương), đã gồm cả đồ án. Khối lượng trên chiếm phần lớn ngân sách một tuần; giảng viên cân nhắc khi đặt hạn nộp.

### 4.2 Các bước
1. **Lấy khung mã.** Làm việc trong `starter/`. Không thêm thư viện ngoài danh sách ở mục 2.
2. **Nhiệm vụ 1.** Viết `hang_dau_tien` trước rồi dùng lại. Tự tính tay Ví dụ 3 trước khi chạy test.
3. **Nhiệm vụ 2.** Thử `tach_khang_dinh` trên vài câu trả lời có số tiền (`200.000 đồng`) để chắc không cắt nhầm. Trong `chay_bo_evals`, lỗi hay gặp: tính Hit@k/MRR cả trên câu ngoài phạm vi; quên cắt `doan` theo `k`; tính `F` cho câu từ chối; quên nhân 1000 khi đổi giây sang mili giây. Hệ RAG giả lập: `from he_rag_gia import tao_he_thong`.
4. **Bộ câu hỏi vàng.** Đọc kỹ ba tệp trong `du_lieu/kho-tuan12/`; với mỗi câu trong phạm vi, chép **nguyên văn** một cụm ngắn làm bằng chứng. Câu ngoài phạm vi phải thật sự không có trong kho.
5. **Nhiệm vụ 3.** Import `create_agent` từ `langchain.agents`, `InMemorySaver` từ `langgraph.checkpoint.memory` [W109]; tin nhắn từ `langchain_core.messages`. Mô hình giả lập: `from mo_hinh_gia import MoHinhNhoTen`.
6. **Nhiệm vụ 4.** Viết `loai_tep` trước vì validator dùng nó. Chú ý byte UTF-8 (`len(s.encode("utf-8"))`) khác số ký tự với tiếng Việt có dấu.
7. **Kiểm tra bản của bạn** sau mỗi nhiệm vụ, từ thư mục bài lab:
   - Linux/macOS/Git Bash/Colab: `LAB_TARGET=starter python -m pytest tests/test_lab12.py -q`
   - PowerShell: `$env:LAB_TARGET="starter"; python -m pytest tests/test_lab12.py -q`
   - Một nhóm test: thêm `-k chi_so`, `-k chay_bo_evals`, `-k cat_lich_su`, `-k gioi_han`, ...

   Không chạy thiếu `LAB_TARGET=starter`, vì khi đó bộ test kiểm tra lời giải tham khảo.
8. **Nhiệm vụ 5 (tuỳ chọn):** `LAB_TARGET=starter python -m pytest tests/test_optional_lab12.py -q`.
9. **Báo cáo.** Mọi số liệu câu 1–5 phải do hàm của bạn tính ra; dán đoạn mã đã dùng vào phụ lục.

## 5. Sản phẩm nộp
- `lab12.py`: các hàm nhiệm vụ 1–4 đã hoàn thiện (nhiệm vụ 5 tuỳ chọn), giữ nguyên tên và chữ ký.
- `cau_hoi_vang_cua_toi.json`: bộ ≥10 câu hỏi vàng của bạn.
- `bao-cao.md`: câu 1–5 (câu 6 tuỳ chọn), phụ lục là mã đã dùng; kèm phiếu peer review nhận từ nhóm bạn (mục 9 bài giảng tuần 12).
- Không nộp `tests/`, `du_lieu/`, khoá API hay tệp `.env`.
- Cách nộp và hạn nộp: [Cần bổ sung tài liệu: giảng viên xác nhận cách nộp (tệp riêng hay nén `LAB12-<MaSV>.zip`) và hạn nộp].
- Tự kiểm tra trước khi nộp: `LAB_TARGET=starter python -m pytest tests/test_lab12.py -q` (mục tiêu 45/45).

## 6. Tiêu chí chấm (Rubric — tổng 10 điểm)

Theo đề cương mục 7.3, mỗi lab chấm 10 điểm: test tự động 60%, chất lượng mã và nhận xét 40%. Thang chỉ tính phần bắt buộc; nhiệm vụ 5 và câu 6 không tính điểm. Tiêu chí A chấm theo **số test đạt trên 45 test bắt buộc**; phần trăm ở tiêu đề cột là tỉ lệ điểm của tiêu chí, không phải tỉ lệ test.

| Tiêu chí | Giỏi (100% điểm) | Khá (75% điểm) | Đạt (50% điểm) | Chưa đạt (0–25% điểm) | Điểm |
|---|---|---|---|---|---|
| **A. Tính đúng đắn** (45 test bắt buộc; 6,0 điểm) | 45/45 test đạt | 34–44 test đạt | 23–33 test đạt | 0–22 test đạt | 6,0 / 4,5 / 3,0 / 0–1,5 |
| **B. Chất lượng mã** (2,0 điểm) | Import đúng gói (LangChain v1, LangGraph, Pydantic); dùng lại hàm (ví dụ `phan_vi` trong `chay_bo_evals`, `loai_tep` trong validator); không sửa đầu vào; kiểm tham số bằng `ValueError`; không có khoá API trong mã; chú thích rõ, ghi phần cải biên từ bài giảng | Đúng nhưng thiếu chú thích hoặc thiếu ghi nguồn cải biên | Chạy được nhưng chép lặp, khó đọc, hoặc sửa đầu vào ở một hàm | Lỗi khi import hoặc không chạy được | 2,0 / 1,5 / 1,0 / 0–0,5 |
| **C. Báo cáo** (2,0 điểm) | Đủ 5 câu; bảng câu 1 đủ hai bộ, hai cấu hình, có mẫu số; câu 2–3 phân loại lỗi và đánh giá cải tiến bằng số liệu từng câu, có nhận xét cỡ mẫu và hồi quy; câu 4 có kappa tính từ nhãn tay và nhận xét giới hạn evaluator; câu 5 có số token và lựa chọn có lý giải, nêu dữ liệu không được gửi ra ngoài | Đủ 5 câu nhưng một câu thiếu căn cứ số liệu | Làm được 3–4 câu, hoặc chỉ dán số liệu không phân tích | Thiếu từ 3 câu trở lên hoặc không nộp | 2,0 / 1,5 / 1,0 / 0–0,5 |

Ghi chú:
- Tổng điểm = A + B + C, làm tròn đến 0,5.
- Phiếu peer review (mục 9 bài giảng tuần 12) nộp kèm để giảng viên tham khảo khi chấm C; không cộng điểm riêng.
- Đáp án và hướng dẫn chấm báo cáo cho giảng viên: `solution/dap-an-bao-cao.md`. Thư mục `solution/` là lời giải tham khảo, không phát cho sinh viên.
