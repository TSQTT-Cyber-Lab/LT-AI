# [Cần bổ sung tài liệu: tên trường, tên khoa — `course.json → institution` đang trống]
## ĐỀ KIỂM TRA GIỮA KỲ (A2) — Học phần Lập trình AI (AI401)

Thời gian làm bài: **90 phút** (cộng 10 phút phát và nộp bài) · Hình thức: bài thực hành cá nhân trên máy tính phòng máy,
**chạy ngoại tuyến** (không mạng, không khoá API, không trợ lý AI) · Tài liệu: [Cần bổ sung tài liệu: giảng viên công bố
được/không được dùng tài liệu giấy, chậm nhất một tuần trước buổi thi] · Thang điểm 10, chiếm 30% điểm học phần.

**Hai mã đề tương đương** (A, B: cùng cấu trúc, cùng CLO, cùng mức Bloom, cùng điểm từng câu; khác bối cảnh và số liệu).
Sinh viên ngồi cạnh nhau nhận mã đề khác nhau. Mỗi mã đề phát kèm thư mục `ma-de-A/` hoặc `ma-de-B/` gồm notebook khung
`A2_khung.ipynb`, tệp dữ liệu CSV (giả lập) và `mock_llm.py`. Nội dung dưới đây là bản in của notebook khung (bản giấy để đọc
đề); câu trả lời được làm và nộp **trong notebook**.

| Phần | Câu | CLO | Bloom | Điểm | Thời gian gợi ý |
|---|---|---|---|---|---|
| 1. Chẩn đoán overfitting/underfitting | C1, C2, C3 | CLO1 | 2 | 1,0 + 1,0 + 1,0 = 3,0 | 15 phút |
| 2. Pipeline ML có cross-validation | C4, C5, C6, C7 | CLO2 | 3 | 1,0 + 0,75 + 1,25 + 1,0 = 4,0 | 40 phút |
| 3. Chuỗi prompt JSON và giải mã | C8, C9 | CLO3 | 3 | 1,75 + 1,25 = 3,0 | 35 phút |

**Hướng dẫn thí sinh:** ghi họ tên, MSSV, số máy ở ô đầu notebook; đổi tên tệp thành `A2_<MSSV>.ipynb`; không sửa ô
[CHO SẴN], `mock_llm.py` và tệp dữ liệu; trước khi nộp chọn *Restart & Run All* và lưu. Bài nộp không chạy được từ đầu
đến cuối thì chỉ chấm các ô đã có kết quả hợp lệ theo `rubric.md` mục 1.


---

# MÃ ĐỀ A (thư mục `ma-de-A/`)

### Phần 1 — Chẩn đoán overfitting/underfitting (3,0 điểm · CLO1)

Một sàn thương mại điện tử xây mô hình phân loại nhị phân dự đoán đơn hàng **có bị hoàn trả** (nhãn 1) hay không (nhãn 0). Tập train có 800 đơn (160 đơn hoàn trả, 20%), tập test giữ riêng có 200 đơn (40 đơn hoàn trả, 20%). Nhóm thử bốn cấu hình. Số liệu trong bảng là **giả lập**. Acc = Accuracy, P = Precision, R = Recall, F1 = F1-score; P, R, F1 tính cho lớp 1.

| Mô hình | Cấu hình | Acc train | P train | R train | F1 train | Acc test | P test | R test | F1 test |
|---|---|---|---|---|---|---|---|---|---|
| M0 | Luôn dự đoán "không hoàn trả" (mốc so sánh) | 0,800 | 0,000 | 0,000 | 0,000 | 0,800 | 0,000 | 0,000 | 0,000 |
| M1 | Logistic Regression, `alpha = 1000` (điều chuẩn rất mạnh) | 0,810 | 0,667 | 0,100 | 0,174 | 0,800 | 0,500 | 0,075 | 0,130 |
| M2 | Decision Tree, không giới hạn độ sâu | 1,000 | 1,000 | 1,000 | 1,000 | 0,825 | 0,564 | 0,550 | 0,557 |
| M3 | Decision Tree, `max_depth = 4` | 0,910 | 0,797 | 0,738 | 0,766 | 0,895 | 0,757 | 0,700 | 0,727 |

*Ghi chú bảng:* (1) `alpha` là hệ số điều chuẩn (regularization strength) của `LogisticRegression` trong scikit-learn 1.10; `alpha` tương đương `C = 1/alpha` ở các phiên bản/tài liệu dùng `C` [W164], nên `alpha` càng lớn thì điều chuẩn càng mạnh. (2) M0 không dự đoán mẫu nào là lớp 1 nên P = TP/(TP+FP) = 0/0; bảng ghi 0,000 theo quy ước `zero_division=0` của scikit-learn, đây không phải lỗi số liệu.

Trả lời bằng lời trong ô Markdown, dẫn số liệu từ bảng. Không cần viết mã ở phần này (được dùng ô mã để tính nhẩm).

- **C1** (1,0 điểm). Với mỗi mô hình M1, M2, M3, kết luận mô hình đang *overfitting (quá khớp)*, *underfitting (thiếu khớp)* hay *phù hợp*. Mỗi kết luận dẫn ít nhất hai con số từ bảng (ví dụ F1 train, F1 test, chênh lệch F1 train − test).
- **C2** (1,0 điểm). Mô hình underfitting ở C1 có Accuracy test gần bằng M0. (a) Giải thích vì sao Accuracy khoảng 0,80 vẫn không cho thấy mô hình tốt trong bài toán này; dùng tỉ lệ lớp và Recall/F1 để lập luận. (b) Khi chẩn đoán và so sánh các mô hình này, nên dựa vào chỉ số nào, vì sao?
- **C3** (1,0 điểm). Với mô hình underfitting và mô hình overfitting ở C1: nêu nguyên nhân có khả năng nhất **gắn với cấu hình trong bảng**, và một cách khắc phục cụ thể cho mỗi mô hình.

**Trả lời C1:** …

**Trả lời C2:** …

**Trả lời C3:** …

### Phần 2 — Pipeline ML có cross-validation (4,0 điểm · CLO2)

Bộ dữ liệu `don_hang.csv` (1200 đơn, **giả lập** do giảng viên sinh bằng mã có seed cố định, không phải dữ liệu thật của doanh nghiệp nào). Mục tiêu: dự đoán `hoan_tra`. Bộ phận chăm sóc khách hàng sẽ gọi xác nhận trước những đơn được dự đoán là 1; bỏ sót đơn sắp hoàn trả gây mất phí vận chuyển hai chiều, còn gọi nhầm một đơn bình thường chỉ tốn một cuộc gọi.

| Cột | Ý nghĩa | Ghi chú / giá trị hợp lệ |
|---|---|---|
| `ma_don` | Mã đơn hàng (định danh, không phải đặc trưng) | Chuỗi `DH` + 4 chữ số |
| `gia_tri_don_k` | Giá trị đơn, nghìn đồng | Hợp lệ: 10 đến 20000; ngoài khoảng là lỗi nhập liệu |
| `so_san_pham` | Số sản phẩm trong đơn | Hợp lệ: số nguyên ≥ 1 |
| `khoang_cach_km` | Khoảng cách giao hàng, km | Có thể khuyết |
| `so_lan_mua_truoc` | Số lần khách đã mua trước đơn này | Số nguyên ≥ 0 |
| `so_don_hoan_truoc` | Số đơn khách đã hoàn trả trước đây | Số nguyên, 0 đến so_lan_mua_truoc |
| `thoi_gian_giao_ngay` | Số ngày từ lúc đặt đến lúc giao | Có thể khuyết |
| `danh_gia_shop` | Điểm đánh giá trung bình của shop (3,0–5,0) | Có thể khuyết |
| `phuong_thuc_tt` | Phương thức thanh toán | `COD`, `the`, `vi_dien_tu` |
| `hoan_tra` | Nhãn: 1 = đơn bị hoàn trả, 0 = không | Không khuyết |

Quy ước bắt buộc để kết quả so sánh được: `random_state=SEED` ở mọi chỗ có ngẫu nhiên; chia train/test 80/20 có `stratify`; cross-validation chỉ chạy trên tập train.

```python
# [CHO SẴN] Đọc dữ liệu
df = pd.read_csv("don_hang.csv")
print(df.shape)
df.head()
```

**C4** (1,0 điểm) — Làm sạch dữ liệu.
(a) In số giá trị khuyết của từng cột. (b) Đổi các giá trị **không hợp lệ** theo từ điển dữ liệu (`gia_tri_don_k` ngoài [10, 20000]; `so_san_pham` < 1) thành `NaN`; in số ô đã đổi của mỗi cột. (c) Tách `X` (bỏ cột định danh `ma_don` và cột nhãn `hoan_tra`), `y = df["hoan_tra"]`; chia train/test 80/20, `stratify=y`, `random_state=SEED`; in kích thước và tỉ lệ nhãn 1 của hai tập. (d) Điền giá trị khuyết của các cột số bằng **trung vị (median) tính trên tập train** cho cả train và test; in các trung vị đã dùng.

*(Ô mã để sinh viên làm bài)*

**C5** (0,75 điểm) — Tạo đặc trưng. Thêm vào **cả** `X_train` và `X_test` hai đặc trưng:
- `ty_le_hoan_truoc`: tỉ lệ đơn đã hoàn trả trên số lần mua trước (không được chia cho 0);
- `la_cod`: 1 nếu `phuong_thuc_tt` là `"COD"`, ngược lại 0.

Sau đó bỏ các cột chuỗi (`phuong_thuc_tt`) để mọi cột còn lại là số. In `X_train.shape` và 5 dòng đầu của hai cột mới. Trong ô Markdown bên dưới, viết **một câu cho mỗi đặc trưng** giải thích vì sao nó có thể liên quan đến nhãn.

*(Ô mã để sinh viên làm bài)*

**Trả lời C5 (lý do chọn đặc trưng):** …

**C6** (1,25 điểm) — So sánh 2 thuật toán bằng 5-fold cross-validation **chỉ trên tập train**.
- `cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)`
- Mô hình 1: `make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))`
- Mô hình 2: `DecisionTreeClassifier(max_depth=4, random_state=SEED)`

Với mỗi mô hình, in **trung bình ± độ lệch chuẩn** của accuracy, precision, recall, f1 (4 chữ số thập phân). Độ lệch chuẩn tính bằng `.std()` của mảng numpy mà `cross_validate` trả về (tức `np.std`, ddof = 0).

*(Ô mã để sinh viên làm bài)*

**C7** (1,0 điểm) — Chọn chỉ số, chọn mô hình, đánh giá **một lần** trên test.
(a) Trong ô Markdown: chỉ số chính bạn dùng để chọn mô hình và lý do (dựa vào tỉ lệ lớp và bối cảnh nghiệp vụ ở đầu Phần 2). (b) Chọn mô hình theo quy tắc: mô hình có trung bình chỉ số chính cao hơn được chọn; nếu chênh lệch hai trung bình **nhỏ hơn** độ lệch chuẩn của mô hình tốt hơn thì ghi thêm "chưa đủ căn cứ". (c) Huấn luyện mô hình được chọn trên **toàn bộ** `X_train`, dự đoán `X_test`, in `confusion_matrix` và 4 chỉ số trên test. (d) Một câu kết luận: so sánh điểm test với điểm CV.

*(Ô mã để sinh viên làm bài)*

**Trả lời C7:** …

### Phần 3 — Chuỗi prompt JSON và tham số giải mã (3,0 điểm · CLO3)

Bộ phận chăm sóc khách hàng muốn biến tin nhắn tự do của khách thành bản ghi JSON để đưa vào hệ thống xử lý yêu cầu đổi/trả. Dùng chuỗi 2 prompt với `mock_llm`: bước 1 **trích ý** từ tin nhắn, bước 2 **xuất JSON** từ ghi chú của bước 1. `mock_llm(prompt) -> str` chạy cục bộ, trả lời xác định; xem đầu tệp `mock_llm.py` để biết các dòng đánh dấu nó nhận.

**Schema JSON của bước 2** (đúng 4 khoá, không thừa, không thiếu):

| Khoá | Kiểu | Ý nghĩa |
|---|---|---|
| `ma_don` | `str` | mã đơn, đúng mẫu `DH` + 4 chữ số |
| `loai_yeu_cau` | `str` | một trong `doi_hang`, `tra_hang`, `huy_don`, `khac` |
| `so_tien` | `int` | số tiền khách đề nghị (đồng), số nguyên ≥ 0; 0 nghĩa là khách không nêu |
| `can_goi_lai` | `bool` | `true` nếu cần nhân viên gọi lại |

**Quy tắc nghiệp vụ** (kiểm tra sau khi JSON đúng schema):
- R1. `ma_don` khớp mẫu `DH` + đúng 4 chữ số.
- R2. `so_tien` ≥ 0.
- R3. Nếu `so_tien` ≥ 1000000 thì `can_goi_lai` phải là `true`.

**Yêu cầu chung:** không tự sửa/gỡ chuỗi trả về của `mock_llm` trước khi kiểm tra (gọi `json.loads` trên đúng chuỗi nhận được); mọi lỗi được đưa vào **vòng phản hồi**: gọi lại bước 2 với dòng `LOI_TRUOC: <thông báo lỗi>`; bước 2 được gọi **tối đa 3 lần** cho mỗi tin nhắn của khách; hết lượt mà vẫn lỗi thì đánh dấu **chuyển người xử lý**.

```python
# [CHO SẴN] Dữ liệu và hằng số của Phần 3
DU_LIEU = [
    "Mình muốn đổi size áo của đơn DH0417, áo rộng quá. Giá 259k.",
    "GẤP: đơn DH0588 giao nhầm màu, tôi muốn trả hàng và hoàn 1.250.000đ trong hôm nay.",
    "Shop ơi đơn DH0631 tai nghe bị rè một bên, cho em trả lại nhé.",
    "Tôi đặt nhầm, xin huỷ đơn DH0702 giúp tôi, đơn 480 nghìn.",
    "Đơn DH0755 thiếu 1 hộp sữa, tôi đã dùng voucher 50k, muốn được hoàn 185.000đ.",
]
NHAN_HOP_LE = ['doi_hang', 'tra_hang', 'huy_don', 'khac']
KHOA = ['ma_don', 'loai_yeu_cau', 'so_tien', 'can_goi_lai']
MAX_LAN = 3
```

**C8** (1,75 điểm) — Hoàn thiện 4 hàm dưới đây, rồi chạy ô [CHO SẴN] kế tiếp.
- `prompt_trich_y(van_ban)`: prompt bước 1, **đủ 4 thành phần** (vai trò/ngữ cảnh, mục tiêu, dữ liệu đầu vào, định dạng đầu ra), có dòng `NHIEM_VU: TRICH_Y` và đặt tin nhắn của khách trong `<tin_nhan>...</tin_nhan>`.
- `prompt_xuat_json(ghi_chu, loi_truoc="")`: prompt bước 2, có dòng `NHIEM_VU: XUAT_JSON`, mô tả đủ 4 khoá và kiểu, yêu cầu chỉ trả JSON, đặt ghi chú của bước 1 trong `<ghi_chu>...</ghi_chu>`; nếu `loi_truoc` khác rỗng thì thêm dòng `LOI_TRUOC: ...`.
- `kiem_tra(text)`: kiểm tra **ba tầng**, trả về `(hop_le, tang, thong_bao, obj)`; `tang` = 1 (cú pháp JSON), 2 (sai schema: thiếu/thừa khoá, sai kiểu, nhãn ngoài danh sách), 3 (sai quy tắc nghiệp vụ), `None` nếu hợp lệ.
- `chay_chuoi(van_ban, llm=mock_llm, max_lan=MAX_LAN)`: gọi bước 1 **một lần**, rồi bước 2 có vòng phản hồi; trả về `dict` gồm `hop_le`, `so_lan_buoc2`, `tang_loi_lan_1` (`None` nếu lần 1 hợp lệ), `chuyen_nguoi`, `ket_qua` (đối tượng JSON hợp lệ hoặc `None`).

Không bắt buộc dùng Pydantic hay thư viện ngoài: `json`, `isinstance` và `re.fullmatch` là đủ.

Sau khi chạy, trả lời trong ô Markdown: (i) mỗi tin nhắn của khách lỗi ở tầng nào trong lần gọi đầu; (ii) với trường hợp bị chuyển người xử lý, vì sao thử lại không sửa được và vì sao không được ghi bản ghi đó vào hệ thống.

*(Ô mã để sinh viên làm bài)*

```python
# [CHO SẴN] Chạy chuỗi trên toàn bộ dữ liệu và thống kê
dat_lai_dem()
ket_qua = [chay_chuoi(t) for t in DU_LIEU]
bang = pd.DataFrame(ket_qua)[["hop_le", "so_lan_buoc2", "tang_loi_lan_1", "chuyen_nguoi"]]
bang.index = [f"#{i}" for i in range(1, len(DU_LIEU) + 1)]
print(bang)
print("Số bản ghi hợp lệ:", int(bang["hop_le"].sum()), "/", len(DU_LIEU))
print("Tổng số lần gọi mock_llm:", so_lan_goi())
for r in ket_qua:
    print(r["ket_qua"])
```

**Trả lời C8 (i), (ii):** …

**C9** (1,25 điểm) — Áp dụng hai cấu hình giải mã trên bảng logits mẫu. Câu trả lời tự động đang sinh dở: "Đơn hàng của quý khách sẽ được ..." Mô hình cho logits của 8 token ứng viên (ô [CHO SẴN] bên dưới, số liệu giả lập). Hai cấu hình lấy mẫu: **X** (temperature = 0,5, top-k = 3) và **Y** (temperature = 1,5, top-k = 6).

(a) Viết `phan_phoi(logits, temperature, top_k)`: chia logits cho temperature, giữ `top_k` logit lớn nhất (các logit còn lại thành `-np.inf`), rồi softmax. In bảng xác suất (4 chữ số) của 8 token cho X và Y.
(b) Với mỗi cấu hình, tạo **mới** `rng = np.random.default_rng(SEED)` rồi rút `rng.choice(len(TU_VUNG), size=1000, p=p)`; in số token khác nhau đã xuất hiện và tần suất (trên 1000) của token xuất hiện nhiều nhất.
(c) Nếu giải mã Greedy (chọn logit lớn nhất), token được chọn là gì? Temperature có làm đổi token này không, vì sao?
(d) Trong ô Markdown: mô tả khác biệt đầu ra giữa X và Y bằng số liệu ở (a)–(b), và chọn cấu hình phù hợp cho tình huống trên, giải thích một câu.

```python
# [CHO SẴN] Bảng logits mẫu (giả lập)
TU_VUNG = ['giao', 'hoàn_tiền', 'xử_lý', 'kiểm_tra', 'đổi', 'huỷ', 'gửi_lại', '<eos>']
LOGITS = np.array([2.8, 2.2, 1.9, 1.2, 0.6, 0.1, -0.4, -1.3])
CAU_HINH = {'X': {'temperature': 0.5, 'top_k': 3}, 'Y': {'temperature': 1.5, 'top_k': 6}}
```

*(Ô mã để sinh viên làm bài)*

**Trả lời C9 (c), (d):** …


---

# MÃ ĐỀ B (thư mục `ma-de-B/`)

### Phần 1 — Chẩn đoán overfitting/underfitting (3,0 điểm · CLO1)

Một công ty cấp nước xây mô hình phân loại nhị phân dự đoán máy bơm **gặp sự cố trong 30 ngày tới** (nhãn 1) hay không (nhãn 0). Tập train có 1000 máy (200 máy gặp sự cố, 20%), tập test giữ riêng có 250 máy (50 máy gặp sự cố, 20%). Nhóm thử bốn cấu hình. Số liệu trong bảng là **giả lập**. Acc = Accuracy, P = Precision, R = Recall, F1 = F1-score; P, R, F1 tính cho lớp 1.

| Mô hình | Cấu hình | Acc train | P train | R train | F1 train | Acc test | P test | R test | F1 test |
|---|---|---|---|---|---|---|---|---|---|
| M0 | Luôn dự đoán "không sự cố" (mốc so sánh) | 0,800 | 0,000 | 0,000 | 0,000 | 0,800 | 0,000 | 0,000 | 0,000 |
| M1 | Decision Tree, không giới hạn độ sâu, `min_samples_leaf = 1` | 0,997 | 0,995 | 0,990 | 0,992 | 0,824 | 0,562 | 0,540 | 0,551 |
| M2 | Logistic Regression, `alpha = 2000` (điều chuẩn rất mạnh) | 0,808 | 0,643 | 0,090 | 0,158 | 0,804 | 0,571 | 0,080 | 0,140 |
| M3 | Decision Tree, `max_depth = 5` | 0,912 | 0,792 | 0,760 | 0,776 | 0,896 | 0,750 | 0,720 | 0,735 |

*Ghi chú bảng:* (1) `alpha` là hệ số điều chuẩn (regularization strength) của `LogisticRegression` trong scikit-learn 1.10; `alpha` tương đương `C = 1/alpha` ở các phiên bản/tài liệu dùng `C` [W164], nên `alpha` càng lớn thì điều chuẩn càng mạnh. (2) M0 không dự đoán mẫu nào là lớp 1 nên P = TP/(TP+FP) = 0/0; bảng ghi 0,000 theo quy ước `zero_division=0` của scikit-learn, đây không phải lỗi số liệu.

Trả lời bằng lời trong ô Markdown, dẫn số liệu từ bảng. Không cần viết mã ở phần này (được dùng ô mã để tính nhẩm).

- **C1** (1,0 điểm). Với mỗi mô hình M1, M2, M3, kết luận mô hình đang *overfitting (quá khớp)*, *underfitting (thiếu khớp)* hay *phù hợp*. Mỗi kết luận dẫn ít nhất hai con số từ bảng (ví dụ F1 train, F1 test, chênh lệch F1 train − test).
- **C2** (1,0 điểm). Mô hình underfitting ở C1 có Accuracy test gần bằng M0. (a) Giải thích vì sao Accuracy khoảng 0,80 vẫn không cho thấy mô hình tốt trong bài toán này; dùng tỉ lệ lớp và Recall/F1 để lập luận. (b) Khi chẩn đoán và so sánh các mô hình này, nên dựa vào chỉ số nào, vì sao?
- **C3** (1,0 điểm). Với mô hình underfitting và mô hình overfitting ở C1: nêu nguyên nhân có khả năng nhất **gắn với cấu hình trong bảng**, và một cách khắc phục cụ thể cho mỗi mô hình.

**Trả lời C1:** …

**Trả lời C2:** …

**Trả lời C3:** …

### Phần 2 — Pipeline ML có cross-validation (4,0 điểm · CLO2)

Bộ dữ liệu `may_bom.csv` (1200 máy, **giả lập** do giảng viên sinh bằng mã có seed cố định, không phải dữ liệu thật của trạm cấp nước nào). Mục tiêu: dự đoán `hong_30_ngay`. Tổ bảo trì sẽ kiểm tra trước những máy được dự đoán là 1; bỏ sót một máy sắp hỏng làm gián đoạn cấp nước, còn kiểm tra nhầm một máy bình thường chỉ tốn một lượt bảo trì.

| Cột | Ý nghĩa | Ghi chú / giá trị hợp lệ |
|---|---|---|
| `ma_may` | Mã máy bơm (định danh, không phải đặc trưng) | Chuỗi `MB` + 4 chữ số |
| `tuoi_may_thang` | Tuổi máy, tháng | Có thể khuyết |
| `gio_chay_tb_ngay` | Số giờ chạy trung bình mỗi ngày | Hợp lệ: 0 đến 24; ngoài khoảng là lỗi ghi |
| `nhiet_do_tb_c` | Nhiệt độ vỏ động cơ trung bình, °C | Hợp lệ: 0 đến 150; cảm biến lỗi ghi `-999`; có thể khuyết |
| `do_rung_mm_s` | Độ rung trung bình, mm/s | Có thể khuyết |
| `so_lan_bao_tri_12t` | Số lần bảo trì trong 12 tháng qua | Số nguyên ≥ 0 |
| `so_su_co_12t` | Số sự cố trong 12 tháng qua | Số nguyên ≥ 0 |
| `nguon_dien` | Nguồn điện chính | `luoi`, `may_phat`, `nang_luong_mt` |
| `khu_vuc` | Khu vực đặt trạm | `Bac`, `Trung`, `Nam` |
| `hong_30_ngay` | Nhãn: 1 = gặp sự cố trong 30 ngày tới, 0 = không | Không khuyết |

Quy ước bắt buộc để kết quả so sánh được: `random_state=SEED` ở mọi chỗ có ngẫu nhiên; chia train/test 80/20 có `stratify`; cross-validation chỉ chạy trên tập train.

```python
# [CHO SẴN] Đọc dữ liệu
df = pd.read_csv("may_bom.csv")
print(df.shape)
df.head()
```

**C4** (1,0 điểm) — Làm sạch dữ liệu.
(a) In số giá trị khuyết của từng cột. (b) Đổi các giá trị **không hợp lệ** theo từ điển dữ liệu (`gio_chay_tb_ngay` ngoài [0, 24]; `nhiet_do_tb_c` ngoài [0, 150]) thành `NaN`; in số ô đã đổi của mỗi cột. (c) Tách `X` (bỏ cột định danh `ma_may` và cột nhãn `hong_30_ngay`), `y = df["hong_30_ngay"]`; chia train/test 80/20, `stratify=y`, `random_state=SEED`; in kích thước và tỉ lệ nhãn 1 của hai tập. (d) Điền giá trị khuyết của các cột số bằng **trung vị (median) tính trên tập train** cho cả train và test; in các trung vị đã dùng.

*(Ô mã để sinh viên làm bài)*

**C5** (0,75 điểm) — Tạo đặc trưng. Thêm vào **cả** `X_train` và `X_test` hai đặc trưng:
- `su_co_moi_bao_tri`: số sự cố trên số lần bảo trì trong 12 tháng (không được chia cho 0);
- `la_may_phat`: 1 nếu `nguon_dien` là `"may_phat"`, ngược lại 0.

Sau đó bỏ các cột chuỗi (`nguon_dien`, `khu_vuc`) để mọi cột còn lại là số. In `X_train.shape` và 5 dòng đầu của hai cột mới. Trong ô Markdown bên dưới, viết **một câu cho mỗi đặc trưng** giải thích vì sao nó có thể liên quan đến nhãn.

*(Ô mã để sinh viên làm bài)*

**Trả lời C5 (lý do chọn đặc trưng):** …

**C6** (1,25 điểm) — So sánh 2 thuật toán bằng 5-fold cross-validation **chỉ trên tập train**.
- `cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)`
- Mô hình 1: `make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))`
- Mô hình 2: `DecisionTreeClassifier(max_depth=4, random_state=SEED)`

Với mỗi mô hình, in **trung bình ± độ lệch chuẩn** của accuracy, precision, recall, f1 (4 chữ số thập phân). Độ lệch chuẩn tính bằng `.std()` của mảng numpy mà `cross_validate` trả về (tức `np.std`, ddof = 0).

*(Ô mã để sinh viên làm bài)*

**C7** (1,0 điểm) — Chọn chỉ số, chọn mô hình, đánh giá **một lần** trên test.
(a) Trong ô Markdown: chỉ số chính bạn dùng để chọn mô hình và lý do (dựa vào tỉ lệ lớp và bối cảnh nghiệp vụ ở đầu Phần 2). (b) Chọn mô hình theo quy tắc: mô hình có trung bình chỉ số chính cao hơn được chọn; nếu chênh lệch hai trung bình **nhỏ hơn** độ lệch chuẩn của mô hình tốt hơn thì ghi thêm "chưa đủ căn cứ". (c) Huấn luyện mô hình được chọn trên **toàn bộ** `X_train`, dự đoán `X_test`, in `confusion_matrix` và 4 chỉ số trên test. (d) Một câu kết luận: so sánh điểm test với điểm CV.

*(Ô mã để sinh viên làm bài)*

**Trả lời C7:** …

### Phần 3 — Chuỗi prompt JSON và tham số giải mã (3,0 điểm · CLO3)

Tổ vận hành muốn biến phiếu báo sự cố viết tự do thành bản ghi JSON để đưa vào hệ thống điều phối bảo trì. Dùng chuỗi 2 prompt với `mock_llm`: bước 1 **trích ý** từ phiếu, bước 2 **xuất JSON** từ ghi chú của bước 1. `mock_llm(prompt) -> str` chạy cục bộ, trả lời xác định; xem đầu tệp `mock_llm.py` để biết các dòng đánh dấu nó nhận.

**Schema JSON của bước 2** (đúng 4 khoá, không thừa, không thiếu):

| Khoá | Kiểu | Ý nghĩa |
|---|---|---|
| `ma_may` | `str` | mã máy, đúng mẫu `MB` + 4 chữ số |
| `loai_su_co` | `str` | một trong `ro_ri`, `qua_nhiet`, `rung_bat_thuong`, `mat_dien`, `khac` |
| `muc_do` | `int` | mức độ, số nguyên 1, 2 hoặc 3 |
| `can_dung_may` | `bool` | `true` nếu phải dừng máy ngay |

**Quy tắc nghiệp vụ** (kiểm tra sau khi JSON đúng schema):
- R1. `ma_may` khớp mẫu `MB` + đúng 4 chữ số.
- R2. `muc_do` thuộc {1, 2, 3}.
- R3. Nếu `muc_do` = 3 thì `can_dung_may` phải là `true`.

**Yêu cầu chung:** không tự sửa/gỡ chuỗi trả về của `mock_llm` trước khi kiểm tra (gọi `json.loads` trên đúng chuỗi nhận được); mọi lỗi được đưa vào **vòng phản hồi**: gọi lại bước 2 với dòng `LOI_TRUOC: <thông báo lỗi>`; bước 2 được gọi **tối đa 3 lần** cho mỗi phiếu báo sự cố; hết lượt mà vẫn lỗi thì đánh dấu **chuyển người xử lý**.

```python
# [CHO SẴN] Dữ liệu và hằng số của Phần 3
DU_LIEU = [
    "Máy MB0213 rò rỉ nước ở mặt bích, mức nhẹ.",
    "KHẨN: MB0347 quá nhiệt, vỏ động cơ nóng bất thường, mức nghiêm trọng.",
    "MB0452 rung bất thường khi khởi động buổi sáng.",
    "Trạm 5 mất điện lưới, máy MB0518 ngừng chạy, mức vừa.",
    "MB0634 rò rỉ dầu mức nặng, tổ vận hành báo đã tự khắc phục tạm thời.",
]
NHAN_HOP_LE = ['ro_ri', 'qua_nhiet', 'rung_bat_thuong', 'mat_dien', 'khac']
KHOA = ['ma_may', 'loai_su_co', 'muc_do', 'can_dung_may']
MAX_LAN = 3
```

**C8** (1,75 điểm) — Hoàn thiện 4 hàm dưới đây, rồi chạy ô [CHO SẴN] kế tiếp.
- `prompt_trich_y(van_ban)`: prompt bước 1, **đủ 4 thành phần** (vai trò/ngữ cảnh, mục tiêu, dữ liệu đầu vào, định dạng đầu ra), có dòng `NHIEM_VU: TRICH_Y` và đặt phiếu báo sự cố trong `<phieu>...</phieu>`.
- `prompt_xuat_json(ghi_chu, loi_truoc="")`: prompt bước 2, có dòng `NHIEM_VU: XUAT_JSON`, mô tả đủ 4 khoá và kiểu, yêu cầu chỉ trả JSON, đặt ghi chú của bước 1 trong `<ghi_chu>...</ghi_chu>`; nếu `loi_truoc` khác rỗng thì thêm dòng `LOI_TRUOC: ...`.
- `kiem_tra(text)`: kiểm tra **ba tầng**, trả về `(hop_le, tang, thong_bao, obj)`; `tang` = 1 (cú pháp JSON), 2 (sai schema: thiếu/thừa khoá, sai kiểu, nhãn ngoài danh sách), 3 (sai quy tắc nghiệp vụ), `None` nếu hợp lệ.
- `chay_chuoi(van_ban, llm=mock_llm, max_lan=MAX_LAN)`: gọi bước 1 **một lần**, rồi bước 2 có vòng phản hồi; trả về `dict` gồm `hop_le`, `so_lan_buoc2`, `tang_loi_lan_1` (`None` nếu lần 1 hợp lệ), `chuyen_nguoi`, `ket_qua` (đối tượng JSON hợp lệ hoặc `None`).

Không bắt buộc dùng Pydantic hay thư viện ngoài: `json`, `isinstance` và `re.fullmatch` là đủ.

Sau khi chạy, trả lời trong ô Markdown: (i) mỗi phiếu báo sự cố lỗi ở tầng nào trong lần gọi đầu; (ii) với trường hợp bị chuyển người xử lý, vì sao thử lại không sửa được và vì sao không được ghi bản ghi đó vào hệ thống.

*(Ô mã để sinh viên làm bài)*

```python
# [CHO SẴN] Chạy chuỗi trên toàn bộ dữ liệu và thống kê
dat_lai_dem()
ket_qua = [chay_chuoi(t) for t in DU_LIEU]
bang = pd.DataFrame(ket_qua)[["hop_le", "so_lan_buoc2", "tang_loi_lan_1", "chuyen_nguoi"]]
bang.index = [f"#{i}" for i in range(1, len(DU_LIEU) + 1)]
print(bang)
print("Số bản ghi hợp lệ:", int(bang["hop_le"].sum()), "/", len(DU_LIEU))
print("Tổng số lần gọi mock_llm:", so_lan_goi())
for r in ket_qua:
    print(r["ket_qua"])
```

**Trả lời C8 (i), (ii):** …

**C9** (1,25 điểm) — Áp dụng hai cấu hình giải mã trên bảng logits mẫu. Báo cáo tự động đang sinh dở: "Máy bơm này cần được ..." Mô hình cho logits của 8 token ứng viên (ô [CHO SẴN] bên dưới, số liệu giả lập). Hai cấu hình lấy mẫu: **X** (temperature = 0,6, top-k = 3) và **Y** (temperature = 1,4, top-k = 6).

(a) Viết `phan_phoi(logits, temperature, top_k)`: chia logits cho temperature, giữ `top_k` logit lớn nhất (các logit còn lại thành `-np.inf`), rồi softmax. In bảng xác suất (4 chữ số) của 8 token cho X và Y.
(b) Với mỗi cấu hình, tạo **mới** `rng = np.random.default_rng(SEED)` rồi rút `rng.choice(len(TU_VUNG), size=1000, p=p)`; in số token khác nhau đã xuất hiện và tần suất (trên 1000) của token xuất hiện nhiều nhất.
(c) Nếu giải mã Greedy (chọn logit lớn nhất), token được chọn là gì? Temperature có làm đổi token này không, vì sao?
(d) Trong ô Markdown: mô tả khác biệt đầu ra giữa X và Y bằng số liệu ở (a)–(b), và chọn cấu hình phù hợp cho tình huống trên, giải thích một câu.

```python
# [CHO SẴN] Bảng logits mẫu (giả lập)
TU_VUNG = ['kiểm_tra', 'bảo_trì', 'thay_thế', 'dừng', 'vệ_sinh', 'theo_dõi', 'sửa', '<eos>']
LOGITS = np.array([3.0, 2.5, 1.8, 1.4, 0.7, 0.2, -0.5, -1.2])
CAU_HINH = {'X': {'temperature': 0.6, 'top_k': 3}, 'Y': {'temperature': 1.4, 'top_k': 6}}
```

*(Ô mã để sinh viên làm bài)*

**Trả lời C9 (c), (d):** …
