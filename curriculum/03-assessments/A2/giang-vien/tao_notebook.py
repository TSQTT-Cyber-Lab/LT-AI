"""Sinh notebook khung (phát cho sinh viên) và notebook lời giải (giảng viên) cho hai mã đề A2.

    python giang-vien/tao_notebook.py      # chạy từ thư mục A2/

Ghi ra:
  phat-cho-sinh-vien/ma-de-{A,B}/A2_khung.ipynb   — khung có chỗ TODO
  giang-vien/loi-giai/A2_loi_giai_{A,B}.ipynb      — cùng khung, TODO đã điền lời giải tham chiếu
Notebook ở định dạng nbformat 4 viết trực tiếp bằng json (máy biên soạn không cần cài jupyter).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from noi_dung import MA_DE, SEED, chi_so  # noqa: E402

GOC = Path(__file__).resolve().parents[1]


def so(x, n=2):
    """Số thập phân kiểu Việt Nam (dấu phẩy)."""
    return f"{x:.{n}f}".replace(".", ",")


def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text.strip("\n")}


def code(text):
    return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [],
            "source": text.strip("\n")}


# ---------------------------------------------------------------------------------------------
def bang_p1(m):
    dong = ["| Mô hình | Cấu hình | Acc train | P train | R train | F1 train | Acc test | P test | R test | F1 test |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for ma, mo_ta, tr, te, _ in m["mo_hinh_p1"]:
        a, b = chi_so(*tr), chi_so(*te)
        dong.append(f"| {ma} | {mo_ta} | " + " | ".join(so(a[k], 3) for k in ("accuracy", "precision", "recall", "f1"))
                    + " | " + " | ".join(so(b[k], 3) for k in ("accuracy", "precision", "recall", "f1")) + " |")
    return "\n".join(dong)


def cells(ma, loi_giai: bool):
    m = MA_DE[ma]
    dt = m["dac_trung"]
    nhan, cot_ma, csv = m["cot_nhan"], m["cot_ma"], m["csv"]
    the = m["the_du_lieu"]
    c = []
    c.append(md(f"""
# Bài giữa kỳ A2 — Lập trình AI (AI401) — {m['ten'].upper()}

**Họ tên:** ……………………  **MSSV:** ……………  **Máy số:** ……

- Thời gian làm bài **90 phút**. Làm **cá nhân**, trên máy ngoại tuyến; không dùng trợ lý AI, không trao đổi.
- Đổi tên tệp thành `A2_<MSSV>.ipynb` ngay khi bắt đầu. Ghi câu trả lời vào đúng ô có nhãn **C1 … C9**.
- Phần 1 (3,0 điểm, ~20 phút) · Phần 2 (4,0 điểm, ~40 phút) · Phần 3 (3,0 điểm, ~30 phút).
- Không sửa các ô có nhãn **[CHO SẴN]**, không sửa `mock_llm.py` và tệp dữ liệu.
- Trước khi nộp: *Kernel → Restart & Run All*, kiểm tra notebook chạy hết không lỗi, rồi lưu.
"""))
    c.append(code(f"""
# [CHO SẴN] Thư viện và hằng số dùng chung — chạy ô này trước
import json, re, sys
import numpy as np
import pandas as pd
import sklearn
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score
from mock_llm import mock_llm, so_lan_goi, dat_lai_dem

SEED = {SEED}
print("Python", sys.version.split()[0], "| numpy", np.__version__, "| pandas", pd.__version__,
      "| scikit-learn", sklearn.__version__)
"""))
    # ------------------------------------------------------------------ PHẦN 1
    c.append(md(f"""
## Phần 1 — Chẩn đoán overfitting/underfitting (3,0 điểm · CLO1)

{m['boi_canh_p1']} Số liệu trong bảng là **giả lập**. Acc = Accuracy, P = Precision, R = Recall, F1 = F1-score; P, R, F1 tính cho lớp 1.

{bang_p1(m)}

*Ghi chú bảng:* (1) `alpha` là hệ số điều chuẩn (regularization strength) của `LogisticRegression` trong scikit-learn 1.10; `alpha` tương đương `C = 1/alpha` ở các phiên bản/tài liệu dùng `C` [W164], nên `alpha` càng lớn thì điều chuẩn càng mạnh. (2) M0 không dự đoán mẫu nào là lớp 1 nên P = TP/(TP+FP) = 0/0; bảng ghi 0,000 theo quy ước `zero_division=0` của scikit-learn, đây không phải lỗi số liệu.

Trả lời bằng lời trong ô Markdown, dẫn số liệu từ bảng. Không cần viết mã ở phần này (được dùng ô mã để tính nhẩm).

- **C1** (1,0 điểm). Với mỗi mô hình M1, M2, M3, kết luận mô hình đang *overfitting (quá khớp)*, *underfitting (thiếu khớp)* hay *phù hợp*. Mỗi kết luận dẫn ít nhất hai con số từ bảng (ví dụ F1 train, F1 test, chênh lệch F1 train − test).
- **C2** (1,0 điểm). Mô hình underfitting ở C1 có Accuracy test gần bằng M0. (a) Giải thích vì sao Accuracy khoảng 0,80 vẫn không cho thấy mô hình tốt trong bài toán này; dùng tỉ lệ lớp và Recall/F1 để lập luận. (b) Khi chẩn đoán và so sánh các mô hình này, nên dựa vào chỉ số nào, vì sao?
- **C3** (1,0 điểm). Với mô hình underfitting và mô hình overfitting ở C1: nêu nguyên nhân có khả năng nhất **gắn với cấu hình trong bảng**, và một cách khắc phục cụ thể cho mỗi mô hình.
"""))
    if loi_giai:
        c.extend(_p1_loi_giai(m))
    else:
        for q in ("C1", "C2", "C3"):
            c.append(md(f"**Trả lời {q}:** …"))
    # ------------------------------------------------------------------ PHẦN 2
    tu_dien = "\n".join(f"| `{a}` | {b} | {cc} |" for a, b, cc in m["tu_dien"])
    c.append(md(f"""
## Phần 2 — Pipeline ML có cross-validation (4,0 điểm · CLO2)

{m['boi_canh_p2']}

| Cột | Ý nghĩa | Ghi chú / giá trị hợp lệ |
|---|---|---|
{tu_dien}

Quy ước bắt buộc để kết quả so sánh được: `random_state=SEED` ở mọi chỗ có ngẫu nhiên; chia train/test 80/20 có `stratify`; cross-validation chỉ chạy trên tập train.
"""))
    c.append(code(f"""
# [CHO SẴN] Đọc dữ liệu
df = pd.read_csv("{csv}")
print(df.shape)
df.head()
"""))
    q_khl = m["quy_tac_khong_hop_le"]
    mo_ta_khl = "; ".join(
        f"`{k}` ngoài [{lo}, {hi}]" if hi is not None else f"`{k}` < {lo}" for k, (lo, hi) in q_khl.items())
    c.append(md(f"""
**C4** (1,0 điểm) — Làm sạch dữ liệu.
(a) In số giá trị khuyết của từng cột. (b) Đổi các giá trị **không hợp lệ** theo từ điển dữ liệu ({mo_ta_khl}) thành `NaN`; in số ô đã đổi của mỗi cột. (c) Tách `X` (bỏ cột định danh `{cot_ma}` và cột nhãn `{nhan}`), `y = df["{nhan}"]`; chia train/test 80/20, `stratify=y`, `random_state=SEED`; in kích thước và tỉ lệ nhãn 1 của hai tập. (d) Điền giá trị khuyết của các cột số bằng **trung vị (median) tính trên tập train** cho cả train và test; in các trung vị đã dùng.
"""))
    c.append(code(_p2_c4(m) if loi_giai else "# C4 — viết mã của bạn ở đây\n"))
    c.append(md(f"""
**C5** (0,75 điểm) — Tạo đặc trưng. Thêm vào **cả** `X_train` và `X_test` hai đặc trưng:
- `{dt['ten_ty_le']}`: {dt['mo_ta_ty_le']} (không được chia cho 0);
- `{dt['ten_nhi_phan']}`: {dt['mo_ta_nhi_phan']}.

Sau đó bỏ các cột chuỗi ({', '.join('`' + x + '`' for x in dt['bo_cot'])}) để mọi cột còn lại là số. In `X_train.shape` và 5 dòng đầu của hai cột mới. Trong ô Markdown bên dưới, viết **một câu cho mỗi đặc trưng** giải thích vì sao nó có thể liên quan đến nhãn.
"""))
    c.append(code(_p2_c5(m) if loi_giai else "# C5 — viết mã của bạn ở đây\n"))
    c.append(md(_p2_c5_md(m) if loi_giai else "**Trả lời C5 (lý do chọn đặc trưng):** …"))
    c.append(md("""
**C6** (1,25 điểm) — So sánh 2 thuật toán bằng 5-fold cross-validation **chỉ trên tập train**.
- `cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)`
- Mô hình 1: `make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))`
- Mô hình 2: `DecisionTreeClassifier(max_depth=4, random_state=SEED)`

Với mỗi mô hình, in **trung bình ± độ lệch chuẩn** của accuracy, precision, recall, f1 (4 chữ số thập phân). Độ lệch chuẩn tính bằng `.std()` của mảng numpy mà `cross_validate` trả về (tức `np.std`, ddof = 0).
"""))
    c.append(code(_p2_c6() if loi_giai else "# C6 — viết mã của bạn ở đây\n"))
    c.append(md("""
**C7** (1,0 điểm) — Chọn chỉ số, chọn mô hình, đánh giá **một lần** trên test.
(a) Trong ô Markdown: chỉ số chính bạn dùng để chọn mô hình và lý do (dựa vào tỉ lệ lớp và bối cảnh nghiệp vụ ở đầu Phần 2). (b) Chọn mô hình theo quy tắc: mô hình có trung bình chỉ số chính cao hơn được chọn; nếu chênh lệch hai trung bình **nhỏ hơn** độ lệch chuẩn của mô hình tốt hơn thì ghi thêm "chưa đủ căn cứ". (c) Huấn luyện mô hình được chọn trên **toàn bộ** `X_train`, dự đoán `X_test`, in `confusion_matrix` và 4 chỉ số trên test. (d) Một câu kết luận: so sánh điểm test với điểm CV.
"""))
    c.append(code(_p2_c7() if loi_giai else "# C7 — viết mã của bạn ở đây\n"))
    c.append(md(_p2_c7_md(m) if loi_giai else "**Trả lời C7:** …"))
    # ------------------------------------------------------------------ PHẦN 3
    schema = "\n".join(f"| `{k}` | `{t}` | {d} |" for k, t, d in m["schema"])
    rules = "\n".join(f"- {r}" for r in m["quy_tac_nghiep_vu"])
    tin = ",\n".join(f"    {json.dumps(t, ensure_ascii=False)}" for t in m["tin"])
    c.append(md(f"""
## Phần 3 — Chuỗi prompt JSON và tham số giải mã (3,0 điểm · CLO3)

{m['boi_canh_p3']} `mock_llm(prompt) -> str` chạy cục bộ, trả lời xác định; xem đầu tệp `mock_llm.py` để biết các dòng đánh dấu nó nhận.

**Schema JSON của bước 2** (đúng 4 khoá, không thừa, không thiếu):

| Khoá | Kiểu | Ý nghĩa |
|---|---|---|
{schema}

**Quy tắc nghiệp vụ** (kiểm tra sau khi JSON đúng schema):
{rules}

**Yêu cầu chung:** không tự sửa/gỡ chuỗi trả về của `mock_llm` trước khi kiểm tra (gọi `json.loads` trên đúng chuỗi nhận được); mọi lỗi được đưa vào **vòng phản hồi**: gọi lại bước 2 với dòng `LOI_TRUOC: <thông báo lỗi>`; bước 2 được gọi **tối đa 3 lần** cho mỗi {m['ten_tin']}; hết lượt mà vẫn lỗi thì đánh dấu **chuyển người xử lý**.
"""))
    c.append(code(f"""
# [CHO SẴN] Dữ liệu và hằng số của Phần 3
DU_LIEU = [
{tin},
]
NHAN_HOP_LE = {m['nhan_hop_le']!r}
KHOA = {[k for k, _, _ in m['schema']]!r}
MAX_LAN = 3
"""))
    c.append(md(f"""
**C8** (1,75 điểm) — Hoàn thiện 4 hàm dưới đây, rồi chạy ô [CHO SẴN] kế tiếp.
- `prompt_trich_y(van_ban)`: prompt bước 1, **đủ 4 thành phần** (vai trò/ngữ cảnh, mục tiêu, dữ liệu đầu vào, định dạng đầu ra), có dòng `NHIEM_VU: TRICH_Y` và đặt {m['ten_tin']} trong `<{the}>...</{the}>`.
- `prompt_xuat_json(ghi_chu, loi_truoc="")`: prompt bước 2, có dòng `NHIEM_VU: XUAT_JSON`, mô tả đủ 4 khoá và kiểu, yêu cầu chỉ trả JSON, đặt ghi chú của bước 1 trong `<ghi_chu>...</ghi_chu>`; nếu `loi_truoc` khác rỗng thì thêm dòng `LOI_TRUOC: ...`.
- `kiem_tra(text)`: kiểm tra **ba tầng**, trả về `(hop_le, tang, thong_bao, obj)`; `tang` = 1 (cú pháp JSON), 2 (sai schema: thiếu/thừa khoá, sai kiểu, nhãn ngoài danh sách), 3 (sai quy tắc nghiệp vụ), `None` nếu hợp lệ.
- `chay_chuoi(van_ban, llm=mock_llm, max_lan=MAX_LAN)`: gọi bước 1 **một lần**, rồi bước 2 có vòng phản hồi; trả về `dict` gồm `hop_le`, `so_lan_buoc2`, `tang_loi_lan_1` (`None` nếu lần 1 hợp lệ), `chuyen_nguoi`, `ket_qua` (đối tượng JSON hợp lệ hoặc `None`).

Không bắt buộc dùng Pydantic hay thư viện ngoài: `json`, `isinstance` và `re.fullmatch` là đủ.

Sau khi chạy, trả lời trong ô Markdown: (i) mỗi {m['ten_tin']} lỗi ở tầng nào trong lần gọi đầu; (ii) với trường hợp bị chuyển người xử lý, vì sao thử lại không sửa được và vì sao không được ghi bản ghi đó vào hệ thống.
"""))
    c.append(code(_p3_c8(m) if loi_giai else _p3_c8_khung(m)))
    c.append(code("""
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
"""))
    c.append(md(_p3_c8_md(m) if loi_giai else "**Trả lời C8 (i), (ii):** …"))
    tv = m["tu_vung"]
    ch = m["cau_hinh"]
    c.append(md(f"""
**C9** (1,25 điểm) — Áp dụng hai cấu hình giải mã trên bảng logits mẫu. {m['ngu_canh_giai_ma']} Mô hình cho logits của 8 token ứng viên (ô [CHO SẴN] bên dưới, số liệu giả lập). Hai cấu hình lấy mẫu: **X** (temperature = {so(ch['X']['temperature'], 1)}, top-k = {ch['X']['top_k']}) và **Y** (temperature = {so(ch['Y']['temperature'], 1)}, top-k = {ch['Y']['top_k']}).

(a) Viết `phan_phoi(logits, temperature, top_k)`: chia logits cho temperature, giữ `top_k` logit lớn nhất (các logit còn lại thành `-np.inf`), rồi softmax. In bảng xác suất (4 chữ số) của 8 token cho X và Y.
(b) Với mỗi cấu hình, tạo **mới** `rng = np.random.default_rng(SEED)` rồi rút `rng.choice(len(TU_VUNG), size=1000, p=p)`; in số token khác nhau đã xuất hiện và tần suất (trên 1000) của token xuất hiện nhiều nhất.
(c) Nếu giải mã Greedy (chọn logit lớn nhất), token được chọn là gì? Temperature có làm đổi token này không, vì sao?
(d) Trong ô Markdown: mô tả khác biệt đầu ra giữa X và Y bằng số liệu ở (a)–(b), và chọn cấu hình phù hợp cho tình huống trên, giải thích một câu.
"""))
    c.append(code(f"""
# [CHO SẴN] Bảng logits mẫu (giả lập)
TU_VUNG = {tv!r}
LOGITS = np.array({m['logits']!r})
CAU_HINH = {ch!r}
"""))
    c.append(code(_p3_c9() if loi_giai else "# C9 — viết mã của bạn ở đây\n"))
    c.append(md(_p3_c9_md(m) if loi_giai else "**Trả lời C9 (c), (d):** …"))
    return c


# --------------------------------------------------------------------- lời giải tham chiếu
def _p1_loi_giai(m):
    rows = {ma: (chi_so(*tr), chi_so(*te), cd) for ma, _, tr, te, cd in m["mo_hinh_p1"]}
    under = next(k for k, v in rows.items() if v[2] == "underfitting")
    over = next(k for k, v in rows.items() if v[2] == "overfitting")
    ok = next(k for k, v in rows.items() if v[2] == "phu_hop")
    tu, te_u = rows[under][0], rows[under][1]
    to, te_o = rows[over][0], rows[over][1]
    tk, te_k = rows[ok][0], rows[ok][1]
    return [
        md(f"""
**Trả lời C1 (lời giải tham chiếu):**
- {under}: **underfitting** — F1 train {so(tu['f1'], 3)}, F1 test {so(te_u['f1'], 3)}: cả hai rất thấp, chênh lệch chỉ {so(tu['f1'] - te_u['f1'], 3)}; Recall train {so(tu['recall'], 3)} cho thấy mô hình bỏ sót phần lớn lớp 1 ngay trên dữ liệu đã học.
- {over}: **overfitting** — F1 train {so(to['f1'], 3)} (gần như thuộc lòng tập train), F1 test {so(te_o['f1'], 3)}, chênh lệch {so(to['f1'] - te_o['f1'], 3)}, lớn nhất bảng.
- {ok}: **phù hợp** — F1 train {so(tk['f1'], 3)}, F1 test {so(te_k['f1'], 3)}, chênh lệch {so(tk['f1'] - te_k['f1'], 3)} nhỏ và F1 test cao nhất bảng.
"""),
        md(f"""
**Trả lời C2:** (a) Lớp 0 chiếm 80% nên mô hình M0 luôn đoán 0 đã có Accuracy {so(rows['M0'][1]['accuracy'], 3)} mà không phát hiện được đơn/máy nào thuộc lớp 1 (Recall = 0). {under} có Accuracy test {so(te_u['accuracy'], 3)} nhưng Recall test chỉ {so(te_u['recall'], 3)} và F1 test {so(te_u['f1'], 3)}: nó gần như cũng đoán 0 cho mọi mẫu, nên Accuracy cao chủ yếu nhờ lớp đa số. (b) Dùng **F1 (kèm Recall) của lớp 1**, vì dữ liệu lệch lớp và mục tiêu là phát hiện lớp 1; Accuracy bị lớp 0 chi phối nên che mất việc bỏ sót lớp 1.
"""),
        md(f"""
**Trả lời C3:** {under}: hệ số điều chuẩn `alpha` quá lớn (mặc định là 1,0) nên trọng số bị ép về gần 0, mô hình quá đơn giản so với dữ liệu → giảm `alpha` (giảm điều chuẩn), chọn giá trị bằng cross-validation; có thể bổ sung đặc trưng có thông tin. {over}: cây không giới hạn độ sâu đủ phức tạp để ghi nhớ từng mẫu train (kể cả nhiễu) → giới hạn độ phức tạp, ví dụ đặt `max_depth` nhỏ (như {ok}) hoặc tăng `min_samples_leaf`; chọn giá trị bằng cross-validation trên tập train, không chọn bằng tập test.
"""),
    ]


def _p2_c4(m):
    q = m["quy_tac_khong_hop_le"]
    dong_khl = []
    for k, (lo, hi) in q.items():
        cond = f'(df["{k}"] < {lo})' + (f' | (df["{k}"] > {hi})' if hi is not None else "")
        dong_khl.append(f'sai = {cond}\nprint("{k}: đổi", int(sai.sum()), "ô thành NaN")\ndf.loc[sai, "{k}"] = np.nan')
    return f"""
# C4 (a) giá trị khuyết theo cột
print(df.isna().sum())
# C4 (b) giá trị không hợp lệ -> NaN
{chr(10).join(dong_khl)}
# C4 (c) tách X, y và chia train/test
X = df.drop(columns=["{m['cot_ma']}", "{m['cot_nhan']}"])
y = df["{m['cot_nhan']}"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=SEED)
print(X_train.shape, X_test.shape, round(y_train.mean(), 4), round(y_test.mean(), 4))
# C4 (d) điền trung vị TÍNH TRÊN TRAIN cho cả hai tập
cot_so = X_train.select_dtypes("number").columns
trung_vi = X_train[cot_so].median()
X_train[cot_so] = X_train[cot_so].fillna(trung_vi)
X_test[cot_so] = X_test[cot_so].fillna(trung_vi)
print(trung_vi[X[cot_so].isna().any()].round(2))
print("Còn khuyết:", int(X_train[cot_so].isna().sum().sum()), int(X_test[cot_so].isna().sum().sum()))
"""


def _p2_c5(m):
    dt = m["dac_trung"]
    return f"""
for D in (X_train, X_test):
    D["{dt['ten_ty_le']}"] = D["{dt['tu']}"] / (D["{dt['mau']}"] + 1)   # +1 tránh chia cho 0
    D["{dt['ten_nhi_phan']}"] = (D["{dt['cot_pl']}"] == "{dt['gia_tri_pl']}").astype(int)
X_train = X_train.drop(columns={dt['bo_cot']!r})
X_test = X_test.drop(columns={dt['bo_cot']!r})
print(X_train.shape, X_test.shape)
print(X_train[["{dt['ten_ty_le']}", "{dt['ten_nhi_phan']}"]].head())
"""


def _p2_c5_md(m):
    if m["cot_nhan"] == "hoan_tra":
        return ("**Trả lời C5:** `ty_le_hoan_truoc` đo thói quen hoàn trả của khách; khách từng hoàn nhiều đơn so với số lần "
                "mua có khả năng hoàn đơn tiếp theo cao hơn, và tỉ lệ so sánh được giữa khách mua nhiều và mua ít (số đơn "
                "hoàn tuyệt đối thì không). `la_cod`: khách trả tiền khi nhận hàng chưa mất tiền nên dễ từ chối nhận/hoàn "
                "trả hơn khách đã thanh toán trước; mô hình cần cột số thay cho cột chuỗi.")
    return ("**Trả lời C5:** `su_co_moi_bao_tri` đo mức máy hay hỏng so với mức được bảo trì; máy nhiều sự cố dù được bảo "
            "trì nhiều có tình trạng xấu hơn, và tỉ lệ so sánh được giữa các máy có số lần bảo trì khác nhau. `la_may_phat`: "
            "máy chạy bằng máy phát chịu điện áp kém ổn định hơn điện lưới, có thể tăng rủi ro sự cố; mô hình cần cột số "
            "thay cho cột chuỗi.")


def _p2_c6():
    return """
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
mo_hinh = {
    "LogReg": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
    "Tree_d4": DecisionTreeClassifier(max_depth=4, random_state=SEED),
}
cv_kq = {}
for ten, mh in mo_hinh.items():
    r = cross_validate(mh, X_train, y_train, cv=cv, scoring=["accuracy", "precision", "recall", "f1"])
    cv_kq[ten] = {k: (r[f"test_{k}"].mean(), r[f"test_{k}"].std()) for k in ["accuracy", "precision", "recall", "f1"]}
    print(ten, "  ".join(f"{k}={v[0]:.4f}±{v[1]:.4f}" for k, v in cv_kq[ten].items()))
"""


def _p2_c7():
    return """
CHI_SO = "f1"
xep = sorted(cv_kq, key=lambda t: cv_kq[t][CHI_SO][0], reverse=True)
tot, nhi = xep[0], xep[1]
chenh = cv_kq[tot][CHI_SO][0] - cv_kq[nhi][CHI_SO][0]
du_can_cu = chenh >= cv_kq[tot][CHI_SO][1]
print(f"Chọn {tot}; chênh lệch F1 = {chenh:.4f}, sd của {tot} = {cv_kq[tot][CHI_SO][1]:.4f}",
      "" if du_can_cu else "-> chưa đủ căn cứ")
mh = mo_hinh[tot].fit(X_train, y_train)
du_doan = mh.predict(X_test)
print(confusion_matrix(y_test, du_doan))
print(f"Test: accuracy={accuracy_score(y_test, du_doan):.4f} precision={precision_score(y_test, du_doan):.4f} "
      f"recall={recall_score(y_test, du_doan):.4f} f1={f1_score(y_test, du_doan):.4f}")
"""


def _p2_c7_md(m):
    if m["cot_nhan"] == "hoan_tra":
        viec, ty_le = "gọi xác nhận", "23%"
        ket = ("F1 test 0,6200 gần F1 CV 0,5951 (lệch 0,025, nhỏ hơn sd 0,037), nên ước lượng CV đáng tin; tập test chỉ "
               "dùng một lần để báo cáo, không dùng để chỉnh mô hình.")
    else:
        viec, ty_le = "kiểm tra trước", "24%"
        ket = ("F1 test 0,6804 cao hơn F1 CV 0,5792 khoảng 0,10 (hơn 2 sd): tập test chỉ có 240 máy (57 máy lớp 1) nên "
               "điểm test dao động mạnh; báo cáo F1 CV làm ước lượng chính, không chỉnh mô hình theo tập test.")
    return (f"**Trả lời C7:** (a) Chỉ số chính là **F1 của lớp 1** (theo dõi kèm Recall): lớp 1 chỉ chiếm khoảng {ty_le} nên "
            f"Accuracy bị lớp 0 chi phối; bỏ sót lớp 1 tốn kém hơn một lần {viec} nhầm, nên cần chú ý Recall, nhưng vẫn cần "
            f"Precision để không {viec} tràn lan, F1 cân bằng hai yếu tố. (b) Logistic Regression có F1 CV cao hơn cây độ "
            f"sâu 4, chênh lệch lớn hơn độ lệch chuẩn của nó, nên được chọn (đủ căn cứ). (c) Xem ô trên. (d) {ket}")


def _p3_c8_khung(m):
    the = m["the_du_lieu"]
    return f'''
def prompt_trich_y(van_ban: str) -> str:
    # TODO: prompt bước 1 đủ 4 thành phần, có "NHIEM_VU: TRICH_Y", dữ liệu trong <{the}>...</{the}>
    raise NotImplementedError


def prompt_xuat_json(ghi_chu: str, loi_truoc: str = "") -> str:
    # TODO: prompt bước 2, có "NHIEM_VU: XUAT_JSON", <ghi_chu>...</ghi_chu>, thêm "LOI_TRUOC: ..." khi thử lại
    raise NotImplementedError


def kiem_tra(text: str):
    """Trả về (hop_le, tang, thong_bao, obj)."""
    # TODO: tầng 1 json.loads; tầng 2 schema (KHOA, kiểu, NHAN_HOP_LE); tầng 3 quy tắc nghiệp vụ R1–R3
    raise NotImplementedError


def chay_chuoi(van_ban: str, llm=mock_llm, max_lan: int = MAX_LAN) -> dict:
    ghi_chu = llm(prompt_trich_y(van_ban))          # bước 1: gọi đúng một lần
    # TODO: bước 2 tối đa max_lan lần, có vòng phản hồi; trả về dict theo yêu cầu C8
    raise NotImplementedError
'''


def _p3_c8(m):
    the = m["the_du_lieu"]
    k = [x[0] for x in m["schema"]]
    kieu = {"str": "str", "int": "int", "bool": "bool"}
    kieu_dict = "{" + ", ".join(f'"{a}": {kieu[t]}' for a, t, _ in m["schema"]) + "}"
    if m["cot_nhan"] == "hoan_tra":
        vai_tro = "Bạn là nhân viên chăm sóc khách hàng của một sàn thương mại điện tử."
        muc_tieu = ("Đọc tin nhắn của khách và trích các ý: mã đơn, loại yêu cầu (đổi hàng, trả hàng, huỷ đơn, khác), "
                    "số tiền khách đề nghị, có khẩn hay không, ghi chú khác (ví dụ voucher).")
        dinh_dang = "ma_don: ...\\nyeu_cau: ...\\nso_tien: ...\\nkhan: co/khong\\nghi_chu_khac: ..."
        luat = f'''    if not re.fullmatch(r"DH\\d{{4}}", obj["ma_don"]):
        return False, 3, "R1: ma_don phải là DH + 4 chữ số", obj
    if obj["so_tien"] < 0:
        return False, 3, "R2: so_tien phải >= 0", obj
    if obj["so_tien"] >= 1_000_000 and not obj["can_goi_lai"]:
        return False, 3, "R3: so_tien >= 1000000 thì can_goi_lai phải là true", obj'''
    else:
        vai_tro = "Bạn là kỹ thuật viên điều phối bảo trì của công ty cấp nước."
        muc_tieu = ("Đọc phiếu báo sự cố và trích các ý: mã máy, loại sự cố (rò rỉ, quá nhiệt, rung bất thường, "
                    "mất điện, khác), mức độ 1-3, có khẩn hay không, ghi chú khác.")
        dinh_dang = "ma_may: ...\\nsu_co: ...\\nmuc_do: ...\\nkhan: co/khong\\nghi_chu_khac: ..."
        luat = f'''    if not re.fullmatch(r"MB\\d{{4}}", obj["ma_may"]):
        return False, 3, "R1: ma_may phải là MB + 4 chữ số", obj
    if obj["muc_do"] not in (1, 2, 3):
        return False, 3, "R2: muc_do phải thuộc {{1, 2, 3}}", obj
    if obj["muc_do"] == 3 and not obj["can_dung_may"]:
        return False, 3, "R3: muc_do = 3 thì can_dung_may phải là true", obj'''
    mo_ta_khoa = "; ".join(f"{a} ({t}): {d}" for a, t, d in m["schema"]).replace("`", "")
    return f'''
KIEU = {kieu_dict}


def prompt_trich_y(van_ban: str) -> str:
    return (
        "NHIEM_VU: TRICH_Y\\n"
        "Vai trò: {vai_tro}\\n"
        "Mục tiêu: {muc_tieu}\\n"
        "Dữ liệu đầu vào:\\n<{the}>" + van_ban + "</{the}>\\n"
        "Định dạng đầu ra: đúng 5 dòng dạng 'khoá: giá trị', không giải thích thêm:\\n{dinh_dang}"
    )


def prompt_xuat_json(ghi_chu: str, loi_truoc: str = "") -> str:
    p = (
        "NHIEM_VU: XUAT_JSON\\n"
        "Vai trò: bạn chuyển ghi chú đã trích thành bản ghi cho hệ thống.\\n"
        "Mục tiêu: tạo đúng một đối tượng JSON từ ghi chú dưới đây.\\n"
        "Dữ liệu đầu vào:\\n<ghi_chu>" + ghi_chu + "</ghi_chu>\\n"
        "Định dạng đầu ra: CHỈ trả về JSON, không có khối mã Markdown, có đúng 4 khoá: {mo_ta_khoa}."
    )
    if loi_truoc:
        p += "\\nLOI_TRUOC: " + loi_truoc + " Hãy sửa và trả lại JSON đúng yêu cầu."
    return p


def kiem_tra(text: str):
    # Tầng 1: cú pháp JSON
    try:
        obj = json.loads(text)
    except json.JSONDecodeError as e:
        return False, 1, f"JSON sai cú pháp: {{e.msg}} (dòng {{e.lineno}}, cột {{e.colno}})", None
    # Tầng 2: schema
    if not isinstance(obj, dict):
        return False, 2, "Đầu ra phải là một đối tượng JSON", None
    thieu = [k for k in KHOA if k not in obj]
    thua = [k for k in obj if k not in KHOA]
    if thieu or thua:
        return False, 2, f"Sai khoá: thiếu {{thieu}}, thừa {{thua}}", obj
    for k, t in KIEU.items():
        sai_kieu = not isinstance(obj[k], t) or (t is int and isinstance(obj[k], bool))
        if sai_kieu:
            return False, 2, f"Khoá {{k}} phải có kiểu {{t.__name__}}, nhận {{obj[k]!r}}", obj
    if obj["{k[1]}"] not in NHAN_HOP_LE:
        return False, 2, f"{k[1]} phải thuộc {{NHAN_HOP_LE}}", obj
    # Tầng 3: quy tắc nghiệp vụ
{luat}
    return True, None, "hợp lệ", obj


def chay_chuoi(van_ban: str, llm=mock_llm, max_lan: int = MAX_LAN) -> dict:
    ghi_chu = llm(prompt_trich_y(van_ban))          # bước 1: gọi đúng một lần
    loi_truoc, tang_lan_1 = "", None
    for lan in range(1, max_lan + 1):
        hop_le, tang, thong_bao, obj = kiem_tra(llm(prompt_xuat_json(ghi_chu, loi_truoc)))
        if lan == 1:
            tang_lan_1 = tang
        if hop_le:
            return {{"hop_le": True, "so_lan_buoc2": lan, "tang_loi_lan_1": tang_lan_1,
                    "chuyen_nguoi": False, "ket_qua": obj}}
        loi_truoc = f"Tầng {{tang}}: {{thong_bao}}."
    return {{"hop_le": False, "so_lan_buoc2": max_lan, "tang_loi_lan_1": tang_lan_1,
            "chuyen_nguoi": True, "ket_qua": None}}
'''


def _p3_c8_md(m):
    if m["cot_nhan"] == "hoan_tra":
        return ("**Trả lời C8 (lời giải tham chiếu):** (i) #1 hợp lệ ngay lần 1; #2 tầng 1 (JSON bọc trong khối mã "
                "Markdown nên `json.loads` báo lỗi ở dòng 1 cột 1); #3 tầng 2 (`so_tien` là chuỗi \"không rõ\", không "
                "phải số nguyên); #4 tầng 2 (thiếu khoá `can_goi_lai`); #5 tầng 3 (`so_tien` âm, vi phạm R2). Ba lỗi đầu "
                "được sửa ở lần gọi thứ 2 nhờ thông báo lỗi. (ii) #5: JSON đúng cú pháp và đúng schema nhưng giá trị sai "
                "nghĩa (mô hình lấy voucher trừ số tiền nên ra số âm); lỗi nằm ở cách mô hình suy luận từ ghi chú, nên cả "
                "3 lần đều lặp lại. Ghi vào hệ thống sẽ tạo bản ghi hoàn tiền sai; structured output/kiểm tra kiểu không "
                "bảo đảm đúng ngữ nghĩa, nên phải chuyển người xử lý.")
    return ("**Trả lời C8 (lời giải tham chiếu):** (i) #1 hợp lệ ngay lần 1; #2 tầng 1 (JSON bọc trong khối mã Markdown "
            "nên `json.loads` báo lỗi ở dòng 1 cột 1); #3 tầng 2 (`muc_do` là chuỗi \"chưa rõ\", không phải số nguyên); "
            "#4 tầng 2 (thiếu khoá `can_dung_may`); #5 tầng 3 (`muc_do` = 0, vi phạm R2). Ba lỗi đầu được sửa ở lần gọi "
            "thứ 2 nhờ thông báo lỗi. (ii) #5: JSON đúng cú pháp và đúng schema nhưng giá trị sai nghĩa (mô hình hạ mức "
            "độ về 0 vì ghi chú \"đã tự khắc phục\"); lỗi nằm ở cách mô hình suy luận từ ghi chú, nên cả 3 lần đều lặp "
            "lại. Ghi vào hệ thống sẽ tạo phiếu điều phối sai mức độ cho một sự cố mức nặng; kiểm tra kiểu không bảo đảm "
            "đúng ngữ nghĩa, nên phải chuyển người xử lý.")


def _p3_c9():
    return """
def phan_phoi(logits, temperature, top_k):
    z = np.asarray(logits, dtype=float) / temperature
    nguong = np.sort(z)[::-1][top_k - 1]
    z = np.where(z >= nguong, z, -np.inf)
    e = np.exp(z - z.max())
    return e / e.sum()

P = {ten: phan_phoi(LOGITS, **ch) for ten, ch in CAU_HINH.items()}
print(pd.DataFrame(P, index=TU_VUNG).round(4))
for ten, p in P.items():
    rng = np.random.default_rng(SEED)
    mau = rng.choice(len(TU_VUNG), size=1000, p=p)
    dem = np.bincount(mau, minlength=len(TU_VUNG))
    print(ten, "| số token khác nhau:", int((dem > 0).sum()),
          "| nhiều nhất:", TU_VUNG[dem.argmax()], int(dem.max()), "/1000",
          "| p(top-1) =", round(float(p.max()), 4))
print("Greedy:", TU_VUNG[int(np.argmax(LOGITS))])
"""


def _p3_c9_md(m):
    return ("**Trả lời C9 (c), (d) (lời giải tham chiếu):** (c) Greedy chọn token có logit lớn nhất, "
            f"`{m['tu_vung'][0]}`, ở cả hai cấu hình. Chia cho temperature > 0 giữ nguyên thứ tự các logit (và softmax "
            "đồng biến), top-k luôn giữ token lớn nhất, nên token Greedy không đổi; temperature và top-k chỉ có tác dụng "
            "khi lấy mẫu. (d) X tập trung xác suất vào token đầu và chỉ cho 3 token khả dĩ, nên đầu ra ổn định, ít bất "
            "ngờ; Y làm phân phối phẳng hơn và mở rộng tới 6 token, nên đầu ra đa dạng hơn nhưng dễ chọn token kém phù "
            "hợp. Văn bản gửi tự động cần nhất quán và chính xác nên chọn X (số liệu: xem bảng ở ô trên).")


# ---------------------------------------------------------------------------------------------
def ghi(path: Path, cs):
    nb = {"cells": cs, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                                    "language_info": {"name": "python"}},
          "nbformat": 4, "nbformat_minor": 5}
    for i, cell in enumerate(nb["cells"]):
        cell["id"] = f"a2-{i:02d}"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("Ghi", path.relative_to(GOC))


DAU_DE = """# [Cần bổ sung tài liệu: tên trường, tên khoa — `course.json → institution` đang trống]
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
| 1. Chẩn đoán overfitting/underfitting | C1, C2, C3 | CLO1 | 2 | 1,0 + 1,0 + 1,0 = 3,0 | 20 phút |
| 2. Pipeline ML có cross-validation | C4, C5, C6, C7 | CLO2 | 3 | 1,0 + 0,75 + 1,25 + 1,0 = 4,0 | 40 phút |
| 3. Chuỗi prompt JSON và giải mã | C8, C9 | CLO3 | 3 | 1,75 + 1,25 = 3,0 | 30 phút |

**Hướng dẫn thí sinh:** ghi họ tên, MSSV, số máy ở ô đầu notebook; đổi tên tệp thành `A2_<MSSV>.ipynb`; không sửa ô
[CHO SẴN], `mock_llm.py` và tệp dữ liệu; trước khi nộp chọn *Restart & Run All* và lưu. Bài nộp không chạy được từ đầu
đến cuối thì chỉ chấm các ô đã có kết quả hợp lệ theo `rubric.md` mục 1.
"""


def xuat_de_bai():
    out = [DAU_DE]
    for ma in ("A", "B"):
        out.append(f"\n---\n\n# {MA_DE[ma]['ten'].upper()} (thư mục `ma-de-{ma}/`)\n")
        for cell in cells(ma, loi_giai=False)[1:]:
            src = cell["source"]
            if cell["cell_type"] == "markdown":
                out.append(src.replace("\n## ", "\n### ").replace("## Phần", "### Phần") + "\n")
            elif src.startswith("# [CHO SẴN]") and "Thư viện" not in src:
                out.append("```python\n" + src + "\n```\n")
            elif not src.startswith("# [CHO SẴN]"):
                out.append("*(Ô mã để sinh viên làm bài)*\n")
    (GOC / "de-bai.md").write_text("\n".join(out), encoding="utf-8")
    print("Ghi de-bai.md")


def main():
    for ma in ("A", "B"):
        ghi(GOC / "phat-cho-sinh-vien" / f"ma-de-{ma}" / "A2_khung.ipynb", cells(ma, loi_giai=False))
        ghi(GOC / "giang-vien" / "loi-giai" / f"A2_loi_giai_{ma}.ipynb", cells(ma, loi_giai=True))
    xuat_de_bai()


if __name__ == "__main__":
    main()
