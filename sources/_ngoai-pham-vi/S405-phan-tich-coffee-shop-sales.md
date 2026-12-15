<!-- source: S405 | 90-LUU-TRU/HK1-2025-2026/Bai-nop-sinh-vien/A2/Châu Anh Đạt_74798_assignsubmission_file/Báo_cáo_A2/phân_tích_coffee_shop_sales.ipynb -->
# [S405] phân_tích_coffee_shop_sales.ipynb

# Bước 1: Khám phá dữ liệu (EDA cơ bản)

Ở bước này, ta: (1) nạp tệp Excel và chọn sheet cần đọc; (2) xem kích thước dữ liệu để biết số dòng/cột; (3) kiểm tra kiểu dữ liệu của từng cột (số, chuỗi, ngày…); (4) tính số lượng và tỷ lệ giá trị thiếu theo cột; (5) đếm số dòng trùng lặp; (6) gợi ý các cột có thể là ngày/giờ; (7) thống kê mô tả nhanh cho các cột số để nắm phân phối sơ bộ; (8) in 5 dòng đầu. Những thông tin này là “bản đồ” giúp ta biết dữ liệu đang ở trạng thái nào trước khi làm sạch và phân tích chuyên sâu.

```python
# ============ BƯỚC 1: EDA CƠ BẢN ============
import os
import warnings
warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd

import matplotlib.pyplot as plt
import seaborn as sns
sns.set_theme(style="whitegrid", context="notebook")

data_path = "/kaggle/input/coffee-sales/Coffee Shop Sales.xlsx"
assert os.path.exists(data_path), "Không tìm thấy file. Kiểm tra lại dataset trong khung 'Input' ở bên phải."

# [pd.ExcelFile] Mở file Excel để đọc thông tin các sheet mà không nạp toàn bộ ngay (nhanh và linh hoạt hơn).
xls = pd.ExcelFile(data_path)
print("Danh sách sheet trong file:", xls.sheet_names)

# [parse] Đọc sheet đầu tiên thành DataFrame (bạn có thể thay bằng tên sheet cụ thể nếu muốn).
sheet_name = xls.sheet_names[0]
df = xls.parse(sheet_name)
print(f"Đang sử dụng sheet: {sheet_name}")

# [shape] Cho biết (số_dòng, số_cột) -> giúp ước lượng quy mô dữ liệu
print("Kích thước dữ liệu (dòng, cột):", df.shape)

# [dtypes] Kiểu dữ liệu từng cột (int/float/object/datetime…). Quan trọng để ép kiểu/làm sạch đúng.
print("\nKiểu dữ liệu (dtypes) của từng cột:")
print(df.dtypes)

# [isna] Đếm số giá trị thiếu theo cột; [len(df)] để tính % thiếu.
missing = df.isna().sum().to_frame("so_luong_thieu")
missing["ty_le_thieu_%"] = (missing["so_luong_thieu"] / len(df) * 100).round(2)
print("\nThiếu dữ liệu theo cột (số lượng & %):")
print(missing.sort_values("so_luong_thieu", ascending=False))

# [duplicated] Trả về Series True/False cho dòng trùng; [sum] đếm số dòng trùng lặp hoàn toàn.
dup_count = df.duplicated().sum()
print(f"\nSố dòng trùng lặp hoàn toàn: {dup_count}")

# Gợi ý các cột có thể là ngày/giờ bằng kiểm tra tên cột (không thay đổi dữ liệu)
date_like_cols = [c for c in df.columns if any(k in c.lower() for k in ["date","time","datetime","order","invoice"])]
print("\nGợi ý cột Ngày/Giờ (dựa trên tên cột):", date_like_cols)

# [select_dtypes] Lấy các cột số; [describe] cho thống kê cơ bản (count/mean/std/min/percentile/max)
num_desc = df.select_dtypes(include=[np.number]).describe().T
print("\nThống kê mô tả nhanh cho các cột số (describe):")
print(num_desc)

# [head] Xem nhanh 5 dòng đầu để cảm nhận cấu trúc/giá trị thực tế
print("\n5 dòng đầu tiên của dữ liệu:")
print(df.head(5))

```

# Bước 2: Làm sạch & Chuẩn hóa dữ liệu (bản fix A)
Giải thích (4–8 dòng)

Ở bước này ta đảm bảo dữ liệu ở định dạng chuẩn trước khi tính KPI/vẽ biểu đồ: (1) ép kiểu ngày/giờ và ghép thành transaction_datetime; (2) ép kiểu số cho transaction_qty, unit_price; (3) tạo biến dẫn xuất revenue = qty * unit_price; (4) gắn cờ ngoại lệ bằng IQR (cả tổng thể và theo product_category) để soát xét; (5) tạo hai “view” dữ liệu cho báo cáo: df_clean_kpi (loại giá/qty ≤ 0) và df_strict (loại thêm phần “đuôi” cực trị theo rule nhẹ). Lưu ý: chỉ đánh dấu chứ không xóa dữ liệu gốc.

Kết quả mong đợi

* Có cột transaction_datetime và các trường tách sẵn year/month/day/hour/dow.

* In được IQR bounds tổng thể cho qty/price/revenue và số dòng bị flag.

* In được số dòng flag theo category (công bằng hơn).

* In ngưỡng rule nhẹ (P99.5) và số dòng vi phạm.

Có 2 “view” dữ liệu:

* df_clean_kpi: dùng mặc định cho KPI/biểu đồ.

* df_strict: dùng khi cần báo cáo “sạch kỹ”.

* Hiển thị Top 10 đơn giá cao để bạn soát xét thủ công.

```python
# ===================== BƯỚC 2: LÀM SẠCH & CHUẨN HÓA =====================
# Mục tiêu:
#  - Chuẩn hoá thời gian, số, tạo revenue
#  - Đánh dấu outlier bằng IQR (overall + theo product_category)
#  - Áp dụng "rule nhẹ" dựa trên phân vị cao (P99.5) để loại đuôi khi cần
#  - Tạo 2 view dữ liệu: df_clean_kpi (mặc định) và df_strict (khắt khe)
#  - Biến VIEW để chọn nhanh nguồn dữ liệu dùng cho các bước tiếp theo

# -----------------------------------------------------------
# (A) ÉP KIỂU NGÀY/GIỜ & GHÉP DATETIME
# -----------------------------------------------------------
# 1) Ép kiểu ngày (an toàn, nếu sẵn đúng thì không thay đổi)
df["transaction_date"] = pd.to_datetime(df["transaction_date"], errors="coerce")

# 2) Chuẩn hoá cột giờ:
#    - Cố gắng parse sang "HH:MM:SS" (string). Nếu parse NaT quá nhiều thì giữ nguyên để ghép.
try:
    t = pd.to_datetime(df["transaction_time"], errors="coerce").dt.time
    if pd.isna(t).mean() < 0.5:
        df["transaction_time"] = t.astype(str)
except Exception:
    pass  # parse thất bại → giữ nguyên chuỗi gốc

# 3) Ghép ngày + giờ → datetime hoàn chỉnh để phân tích theo giờ/tuần/tháng
df["transaction_datetime"] = pd.to_datetime(
    df["transaction_date"].dt.strftime("%Y-%m-%d") + " " + df["transaction_time"].astype(str),
    errors="coerce"
)

# 4) Tạo thêm các trường thời gian hay dùng
df["year"]  = df["transaction_datetime"].dt.year
df["month"] = df["transaction_datetime"].dt.month
df["day"]   = df["transaction_datetime"].dt.day
df["hour"]  = df["transaction_datetime"].dt.hour
df["dow"]   = df["transaction_datetime"].dt.day_name()  # Monday..Sunday

# 5) Kiểm tra số dòng không ghép được datetime (nếu >0 cần soát lại chuỗi giờ)
bad_dt = int(df["transaction_datetime"].isna().sum())
print(f"[Info] Dòng không ghép được transaction_datetime: {bad_dt}")

# -----------------------------------------------------------
# (B) ÉP KIỂU SỐ & TẠO DOANH THU
# -----------------------------------------------------------
# 1) Ép numeric (phòng trường hợp có ký tự lẫn)
df["transaction_qty"] = pd.to_numeric(df["transaction_qty"], errors="coerce")
df["unit_price"]      = pd.to_numeric(df["unit_price"], errors="coerce")

# 2) Tạo doanh thu dòng
df["revenue"] = df["transaction_qty"] * df["unit_price"]

# 3) "Sanity check" tối thiểu (KHÔNG xoá, chỉ gắn cờ):
#    - qty <= 0 hoặc NaN → không hợp lệ
#    - price <= 0 hoặc NaN → không hợp lệ
sanity_qty_le0   = (df["transaction_qty"] <= 0) | df["transaction_qty"].isna()
sanity_price_le0 = (df["unit_price"]      <= 0) | df["unit_price"].isna()
print(f"[Info] Dòng qty<=0/NaN: {int(sanity_qty_le0.sum())} | price<=0/NaN: {int(sanity_price_le0.sum())}")

# -----------------------------------------------------------
# (C) GẮN CỜ OUTLIER BẰNG IQR
#    IQR (Interquartile Range) = Q3 - Q1
#    - Cận dưới (lo)  = Q1 - 1.5 * IQR
#    - Cận trên (hi)  = Q3 + 1.5 * IQR
#    Ý nghĩa:
#      · "flag" = gắn cờ để RÀ SOÁT, KHÔNG khẳng định dữ liệu sai.
#      · Với biến không âm (price, revenue) → có thể clip lo về 0 khi dùng làm rule cho business.
# -----------------------------------------------------------
def iqr_bounds(series: pd.Series):
    s = series.dropna()
    q1, q3 = s.quantile([0.25, 0.75])
    iqr = q3 - q1
    return q1 - 1.5 * iqr, q3 + 1.5 * iqr

def flag_iqr(series: pd.Series):
    lo, hi = iqr_bounds(series)
    flags = (series < lo) | (series > hi)
    return flags.fillna(False), (lo, hi)

# (C.1) IQR OVERALL (tính cho toàn bộ dữ liệu)
flag_qty_overall,  b_qty   = flag_iqr(df["transaction_qty"])
flag_price_overall,b_price = flag_iqr(df["unit_price"])
flag_rev_overall,  b_rev   = flag_iqr(df["revenue"])

df["is_outlier_qty_overall"]   = flag_qty_overall
df["is_outlier_price_overall"] = flag_price_overall
df["is_outlier_rev_overall"]   = flag_rev_overall

print("[IQR overall] qty bounds  :", b_qty)
print("[IQR overall] price bounds:", b_price)
print("[IQR overall] revenue bds :", b_rev)
print("Số dòng flag IQR overall (qty/price/rev):",
      int(flag_qty_overall.sum()), int(flag_price_overall.sum()), int(flag_rev_overall.sum()))

# (C.2) IQR THEO NHÓM (product_category) + CLIP CẬN DƯỚI VỀ 0 CHO BIẾN KHÔNG ÂM
def bounds_by_group(frame: pd.DataFrame, value_col: str, by_col: str, clip_lower_zero: bool = False):
    """
    Tính ngưỡng IQR cho từng nhóm by_col.
    - value_col: cột giá trị (vd: 'unit_price', 'revenue')
    - by_col   : cột nhóm     (vd: 'product_category')
    - clip_lower_zero: nếu True → ép 'lo' = max(lo, 0) cho biến không âm (hợp lý cho price/revenue)
    Trả về DataFrame có 2 cột: 'lo', 'hi' theo từng nhóm.
    """
    g = frame.groupby(by_col)[value_col]
    q1 = g.quantile(0.25)
    q3 = g.quantile(0.75)
    iqr = q3 - q1
    bounds = pd.DataFrame({"lo": q1 - 1.5 * iqr, "hi": q3 + 1.5 * iqr})
    if clip_lower_zero:
        bounds["lo"] = bounds["lo"].clip(lower=0)
    return bounds

# Tính ngưỡng đã clip cho price & revenue theo category
price_bounds_bycat = bounds_by_group(df, "unit_price", "product_category", clip_lower_zero=True)
rev_bounds_bycat   = bounds_by_group(df, "revenue",    "product_category", clip_lower_zero=True)

# Gắn cờ theo ngưỡng đã clip (công bằng hơn giữa các nhóm sp)
lo_price = df["product_category"].map(price_bounds_bycat["lo"])
hi_price = df["product_category"].map(price_bounds_bycat["hi"])
df["is_outlier_price_bycat"] = ((df["unit_price"] < lo_price) | (df["unit_price"] > hi_price)).fillna(False)

lo_rev = df["product_category"].map(rev_bounds_bycat["lo"])
hi_rev = df["product_category"].map(rev_bounds_bycat["hi"])
df["is_outlier_rev_bycat"] = ((df["revenue"] < lo_rev) | (df["revenue"] > hi_rev)).fillna(False)

print("Số dòng flag IQR theo category (price, clipped):",   int(df["is_outlier_price_bycat"].sum()))
print("Số dòng flag IQR theo category (revenue, clipped):", int(df["is_outlier_rev_bycat"].sum()))

# (C.3) In ví dụ vài ngưỡng (ưu tiên hiển thị 'Branded' nếu có)
cats_preview = price_bounds_bycat.index.tolist()[:6]
if "Branded" in price_bounds_bycat.index and "Branded" not in cats_preview:
    cats_preview = cats_preview[:-1] + ["Branded"]
print("\nVí dụ ngưỡng theo nhóm (price) - 5 dòng đầu:")
print(price_bounds_bycat.loc[cats_preview].head().to_string())

# -----------------------------------------------------------
# (D) RULE NHẸ DỰA TRÊN PHÂN VỊ CAO (bắt 'đuôi' cực trị, KHÔNG sửa dữ liệu)
#     - P99.5 (price/qty) thường đủ để loại bỏ 0.5% đuôi trên mà không ảnh hưởng phần lớn dữ liệu.
# -----------------------------------------------------------
p_price_hi = float(df["unit_price"].quantile(0.995))
p_qty_hi   = float(df["transaction_qty"].quantile(0.995))
rule_flag = (
    sanity_qty_le0 | sanity_price_le0 |
    (df["unit_price"] > p_price_hi) |
    (df["transaction_qty"] > p_qty_hi)
)
df["is_flag_rule"] = rule_flag
print(f"[Rule] Ngưỡng price > P99.5 ({p_price_hi:.2f}), qty > P99.5 ({p_qty_hi:.2f})")
print(f"Số dòng vi phạm rule nhẹ: {int(rule_flag.sum())}")

# -----------------------------------------------------------
# (E) TẠO 2 'VIEW' DỮ LIỆU CHO BÁO CÁO/BIỂU ĐỒ
# -----------------------------------------------------------
# View 1: chỉ loại trường hợp bất khả thi (qty<=0 hoặc price<=0 hoặc NaN)
df_clean_kpi = df[~(sanity_qty_le0 | sanity_price_le0)].copy()

# View 2: khắt khe hơn, loại thêm 'đuôi' cực trị theo rule nhẹ
df_strict = df_clean_kpi[~df_clean_kpi["is_flag_rule"]].copy()

print("[Views] df_clean_kpi:", df_clean_kpi.shape, "| df_strict:", df_strict.shape)

# Chọn view mặc định cho các bước tiếp theo (Bước 3/4/5...)
#  - "clean"  = giữ lại high-price hợp lệ (phù hợp KPI thực tế)
#  - "strict" = loại thêm đuôi (phù hợp báo cáo 'sạch kỹ' hoặc so sánh độ nhạy)
VIEW = "clean"   # <-- đổi thành "strict" nếu muốn
df_used = df_clean_kpi if VIEW == "clean" else df_strict
print(f"[Info] VIEW đang dùng cho bước tiếp theo: {VIEW} | df_used.shape = {df_used.shape}")

# -----------------------------------------------------------
# (F) TOP 10 ĐƠN GIÁ CAO NHẤT (ĐỂ SOÁT XÉT)
# -----------------------------------------------------------
cols_show = [
    "transaction_datetime","store_location","product_category","product_type","product_detail",
    "transaction_qty","unit_price","revenue",
    "is_outlier_price_overall","is_outlier_price_bycat","is_flag_rule"
]
print("\nTop 10 đơn giá cao nhất (để soát xét):")
print(df.sort_values("unit_price", ascending=False)[cols_show].head(10).to_string(index=False))

# ===================== KẾT THÚC BƯỚC 2 =====================
# Các đối tượng quan trọng đã tạo:
#  - df                 : dữ liệu gốc + cột chuẩn hoá/flag
#  - df_clean_kpi       : bỏ bản ghi bất khả thi (qty<=0, price<=0, NaN)
#  - df_strict          : bỏ thêm bản ghi vi phạm 'rule nhẹ'
#  - df_used            : dữ liệu sẽ dùng cho bước tiếp theo (tuỳ VIEW)
#  - price_bounds_bycat : ngưỡng IQR theo category cho unit_price (đã clip lo=0)
#  - rev_bounds_bycat   : ngưỡng IQR theo category cho revenue (đã clip lo=0)
#  - Các cờ (flags): is_outlier_qty_overall, is_outlier_price_overall, is_outlier_rev_overall,
#                    is_outlier_price_bycat, is_outlier_rev_bycat, is_flag_rule
```

# Bước 3: KPI tổng quan & so sánh (clean vs. strict)
Giải thích (4–8 dòng)

Mục tiêu là nắm bức tranh nhanh về hiệu quả kinh doanh: tổng doanh thu, số giao dịch, tổng số lượng, AOV (doanh thu/đơn) và số món/đơn. Ta tính KPI cho hai view dữ liệu:

CLEAN = chỉ loại bản ghi bất khả thi (qty≤0, price≤0, NaN).

STRICT = loại thêm “đuôi” cực trị theo rule nhẹ (P99.5).
So sánh CLEAN ↔ STRICT giúp bạn biết độ nhạy của KPI trước ngoại lệ hợp lệ (ví dụ hạt cà phê giá cao). Nếu chênh lệch nhỏ, dùng CLEAN cho báo cáo chính; nếu chênh lệch đáng kể, trình bày cả hai để minh bạch.

Kết quả mong đợi

* Bảng KPI cho CLEAN (dự kiến xấp xỉ: doanh thu ~$698.8k, AOV ~$4.69, ~1.44 món/đơn) và cho STRICT (thường thấp hơn một chút do bỏ đuôi).

* Dòng “SO SÁNH STRICT vs CLEAN” hiển thị % chênh lệch doanh thu & AOV. Nếu chênh lệch nhỏ (ví dụ < 2%), bạn có thể tiếp tục dùng CLEAN cho các bước tiếp theo.

* 2 bảng Top 5 store và Top 5 category theo doanh thu (dùng df_used theo VIEW đã chọn) để có thêm bối cảnh trước khi vẽ biểu đồ.

```python
# ===================== BƯỚC 3: KPI TỔNG QUAN & SO SÁNH =====================

# --- 1) Hàm tính KPI chuẩn ---
def kpi_block(frame: pd.DataFrame, label: str):
    """
    Tính các KPI cốt lõi cho 1 'view' dữ liệu:
      - orders: số giao dịch (nunique transaction_id)
      - items : tổng số lượng bán (sum qty)
      - revenue: tổng doanh thu (sum revenue)
      - AOV: doanh thu/đơn
      - items_per_order: số món/đơn
      - date_min/date_max: khoảng thời gian
    Trả về dict để ghép bảng so sánh.
    """
    # Bảo vệ: loại bản ghi thiếu thông tin tối thiểu
    sub = frame.dropna(subset=["transaction_id", "transaction_date", "transaction_qty", "unit_price", "revenue"])
    orders = int(sub["transaction_id"].nunique())
    items = float(sub["transaction_qty"].sum())
    revenue = float(sub["revenue"].sum())
    aov = revenue / orders if orders > 0 else np.nan
    items_per_order = items / orders if orders > 0 else np.nan
    date_min = sub["transaction_date"].min()
    date_max = sub["transaction_date"].max()
    return {
        "view": label,
        "orders": orders,
        "items": int(items),
        "revenue": revenue,
        "AOV": aov,
        "items_per_order": items_per_order,
        "date_min": date_min.date() if pd.notna(date_min) else None,
        "date_max": date_max.date() if pd.notna(date_max) else None,
        "rows": len(sub)
    }

# --- 2) Tính KPI cho hai view: CLEAN & STRICT ---
kpi_clean  = kpi_block(df_clean_kpi, "CLEAN")
kpi_strict = kpi_block(df_strict,    "STRICT")

# --- 3) Bảng so sánh & chênh lệch ---
kpi_cmp = pd.DataFrame([kpi_clean, kpi_strict])

# Tính % chênh lệch STRICT so với CLEAN (cùng chiều: STRICT/CLEAN - 1)
def pct_change_strict(clean_val, strict_val):
    return (strict_val / clean_val - 1.0) * 100 if clean_val not in [0, np.nan] else np.nan

delta_rev = pct_change_strict(kpi_clean["revenue"], kpi_strict["revenue"])
delta_aov = pct_change_strict(kpi_clean["AOV"],     kpi_strict["AOV"])

print("=== KPI TỔNG QUAN ===")
for row in [kpi_clean, kpi_strict]:
    print(f"[{row['view']}] Khoảng ngày: {row['date_min']} → {row['date_max']}")
    print(f"[{row['view']}] Số giao dịch (orders): {row['orders']:,}")
    print(f"[{row['view']}] Tổng số lượng (items): {row['items']:,}")
    print(f"[{row['view']}] Tổng doanh thu: ${row['revenue']:,.2f}")
    print(f"[{row['view']}] AOV (revenue/order): ${row['AOV']:,.2f}")
    print(f"[{row['view']}] Số món/đơn: {row['items_per_order']:.2f}")
    print("-"*60)

print("=== SO SÁNH STRICT vs CLEAN (tỷ lệ %) ===")
print(f"Δ Revenue (%): {delta_rev:.2f}%   |   Δ AOV (%): {delta_aov:.2f}%")
print(f"Số dòng CLEAN: {kpi_clean['rows']:,}  |  Số dòng STRICT: {kpi_strict['rows']:,}  |  STRICT bỏ thêm: {kpi_clean['rows']-kpi_strict['rows']:,}")

# --- 4) (Tuỳ chọn) Chọn 'view' mặc định cho các bước kế tiếp ---
#     Nếu Δ nhỏ (ví dụ |Δ AOV| < 2% và |Δ revenue| < 2%), khuyến nghị dùng CLEAN.
VIEW = "CLEAN"   # đổi "STRICT" nếu bạn muốn dùng bộ đã lọc đuôi cho biểu đồ/KPI tiếp theo
df_used = df_clean_kpi.copy() if VIEW == "CLEAN" else df_strict.copy()
print(f"[Info] VIEW được chọn cho bước tiếp theo: {VIEW} | df_used.shape = {df_used.shape}")

# --- 5) (Tuỳ chọn) Thêm vài KPI hữu ích nhanh ---
#     - Top 5 store theo revenue
#     - Top 5 category theo revenue
def topn(frame, by, n=5):
    agg = frame.groupby(by, as_index=False).agg(
        revenue=("revenue","sum"),
        items=("transaction_qty","sum"),
        orders=("transaction_id","nunique"),
        avg_price=("unit_price","mean")
    ).sort_values("revenue", ascending=False).head(n)
    return agg

print("\nTOP 5 store_location theo revenue (VIEW hiện tại):")
print(topn(df_used, "store_location", n=5).to_string(index=False))

print("\nTOP 5 product_category theo revenue (VIEW hiện tại):")
print(topn(df_used, "product_category", n=5).to_string(index=False))
```

# Bước 4: Phân tích theo thời gian (Daily/MA7, Day-of-Week, Hour, Heatmap)

Giải thích (4–8 dòng)

Bước này giúp bạn thấy xu hướng & mùa vụ: (1) Doanh thu theo ngày và đường MA7 để làm mượt; (2) theo thứ (DoW) để tối ưu lịch nhân sự/khuyến mãi; (3) theo giờ để nhận diện khung giờ vàng; (4) heatmap (Giờ × Thứ) toàn hệ thống và cho store top. Kết quả sẽ dùng df_used (đã chọn CLEAN ở Bước 3). Nếu muốn chạy với STRICT, chỉ cần đổi VIEW ở Bước 3 hoặc thay df_used bên dưới.

Kết quả mong đợi

* Line (Daily + MA7): đường MA7 mượt, dễ thấy xu hướng; có thể có đỉnh theo mùa/chiến dịch.

* Bar DoW: Cuối tuần thường cao hơn ngày thường (tùy dữ liệu); AOV có thể nhỉnh hơn ở Fri/Sat.

* Bar Hour: Đỉnh vào sáng (7–10h) và trưa (11–14h); chiều muộn thấp dần.

* Heatmap: Các ô sáng nhất cho biết khung giờ vàng theo từng ngày; heatmap store top giúp tối ưu ca làm/khuyến mãi tại cửa hàng đó.

```python
# ===================== BƯỚC 4 — SEABORN (BẢNG → BIỂU ĐỒ, GIỜ 6→20) =====================

# # Dùng df_used (CLEAN/STRICT chọn ở Bước 3). Nếu thiếu, fallback sang CLEAN.
# if 'df_used' not in globals():
#     assert 'df_clean_kpi' in globals(), "Chưa có df_used/df_clean_kpi. Hãy chạy xong Bước 2–3 trước."
#     df_used = df_clean_kpi.copy()

DOW_ORDER  = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
HOURS_VIEW = list(range(6, 21))  # 6..20h

# ---- Helper hiển thị bảng (tương thích nhiều phiên bản pandas) ----
def show_table(title, df, fmt=None, head=None, hide_idx=True):
    print(f"\n=== {title} ===")
    _df = df.head(head) if head else df
    if fmt:
        sty = _df.style.format(fmt)
        if hide_idx:
            try:
                sty = sty.hide(axis="index")      # pandas >=1.4/2.x
            except Exception:
                try:
                    sty = sty.hide_index()        # bản cũ
                except Exception:
                    pass
        display(sty)
    else:
        if hide_idx:
            try:
                display(_df.style.hide(axis="index"))
            except Exception:
                try:
                    display(_df.style.hide_index())
                except Exception:
                    display(_df)
        else:
            display(_df)

# =============================================================================
# 4.1) DAILY + MA7
# =============================================================================
daily = (df_used.set_index("transaction_datetime")
                .resample("D")["revenue"].sum()
                .reset_index()
                .rename(columns={"revenue":"daily_revenue"}))
daily["ma7"] = daily["daily_revenue"].rolling(7, min_periods=1).mean()

show_table("B4.1 - Daily revenue & MA7 (head)",
           daily, fmt={"daily_revenue":"{:,.2f}", "ma7":"{:,.2f}"}, head=10)

plt.figure()
ax = sns.lineplot(data=daily, x="transaction_datetime", y="daily_revenue", label="Daily revenue")
sns.lineplot(data=daily, x="transaction_datetime", y="ma7", label="MA7", ax=ax)
ax.set(title="Doanh thu theo ngày (Daily) + MA7", xlabel="Ngày", ylabel="Doanh thu")
plt.tight_layout(); plt.show()

# =============================================================================
# 4.1 (Tuỳ chọn) WEEKLY
# =============================================================================
weekly = (df_used.set_index("transaction_datetime")
                  .resample("W")["revenue"].sum()
                  .reset_index()
                  .rename(columns={"revenue":"weekly_revenue"}))

show_table("B4.1 (Tuỳ chọn) - Weekly revenue (head)",
           weekly, fmt={"weekly_revenue":"{:,.2f}"}, head=10)

plt.figure()
ax = sns.lineplot(data=weekly, x="transaction_datetime", y="weekly_revenue")
ax.set(title="Doanh thu theo tuần (Weekly)", xlabel="Tuần", ylabel="Doanh thu")
plt.tight_layout(); plt.show()

# =============================================================================
# 4.2) THEO THỨ (DoW): Doanh thu & AOV
# =============================================================================
tmp = df_used.copy()
tmp["dow"] = pd.Categorical(tmp["transaction_datetime"].dt.day_name(),
                            categories=DOW_ORDER, ordered=True)

# LƯU Ý: phải là .agg(...), không phải .a
dow_agg = tmp.groupby("dow", observed=False, as_index=False).agg(
    revenue=("revenue","sum"),
    orders =("transaction_id","nunique")
)
dow_agg["AOV"] = dow_agg["revenue"] / dow_agg["orders"]

show_table("B4.2 - Doanh thu & AOV theo Thứ",
           dow_agg, fmt={"revenue":"{:,.2f}","orders":"{:,.0f}","AOV":"{:,.4f}"})

plt.figure()
ax = sns.barplot(data=dow_agg, x="dow", y="revenue", order=DOW_ORDER, errorbar=None)
ax.set(title="Doanh thu theo Thứ (Day-of-Week)", xlabel="Thứ", ylabel="Doanh thu")
plt.tight_layout(); plt.show()

plt.figure()
ax = sns.barplot(data=dow_agg, x="dow", y="AOV", order=DOW_ORDER, errorbar=None)
ax.set(title="AOV theo Thứ (Day-of-Week)", xlabel="Thứ", ylabel="AOV (Doanh thu/đơn)")
plt.tight_layout(); plt.show()

# =============================================================================
# 4.3) THEO GIỜ (6→20h)
# =============================================================================
hour_agg = (df_used.assign(hour=lambda d: d["transaction_datetime"].dt.hour)
                    .groupby("hour", as_index=False)["revenue"].sum())
hour_agg_6_20 = hour_agg.query("6 <= hour <= 20").copy()

show_table("B4.3 - Doanh thu theo Giờ (6→20h)",
           hour_agg_6_20.sort_values("hour"), fmt={"revenue":"{:,.2f}"}, head=24)

plt.figure()
ax = sns.barplot(data=hour_agg_6_20, x="hour", y="revenue", errorbar=None)
ax.set(title="Doanh thu theo giờ trong ngày (6→20h)", xlabel="Giờ", ylabel="Doanh thu")
plt.tight_layout(); plt.show()

# =============================================================================
# 4.4) HEATMAP (Giờ × Thứ) — Toàn hệ thống & Store top (cột giờ 6→20)
# =============================================================================
tmp2 = df_used.copy()
tmp2["dow"]  = pd.Categorical(tmp2["transaction_datetime"].dt.day_name(),
                              categories=DOW_ORDER, ordered=True)
tmp2["hour"] = tmp2["transaction_datetime"].dt.hour

# Toàn hệ thống
pivot_all = (tmp2.pivot_table(values="revenue", index="dow", columns="hour",
                              aggfunc="sum", fill_value=0, observed=False)
                   .reindex(DOW_ORDER)
                   .reindex(columns=HOURS_VIEW, fill_value=0))

print("\n=== B4.4 - Pivot (Giờ × Thứ) – Toàn hệ thống (6→20h) ===")
display(pivot_all.style.format("{:,.2f}"))

plt.figure()
ax = sns.heatmap(pivot_all, cmap="viridis")
ax.set(title="Heatmap Doanh thu (Giờ × Thứ) – Toàn hệ thống (6→20h)", xlabel="Giờ", ylabel="Thứ")
plt.tight_layout(); plt.show()

# Store top doanh thu
top_store_name = (df_used.groupby("store_location", as_index=False)["revenue"]
                         .sum().sort_values("revenue", ascending=False)["store_location"].iloc[0])
df_top = tmp2[tmp2["store_location"] == top_store_name]

pivot_store = (df_top.pivot_table(values="revenue", index="dow", columns="hour",
                                  aggfunc="sum", fill_value=0, observed=False)
                    .reindex(DOW_ORDER)
                    .reindex(columns=HOURS_VIEW, fill_value=0))

print(f"\n=== B4.4 - Pivot (Giờ × Thứ) – {top_store_name} (6→20h) ===")
display(pivot_store.style.format("{:,.2f}"))

plt.figure()
ax = sns.heatmap(pivot_store, cmap="viridis")
ax.set(title=f"Heatmap Doanh thu (Giờ × Thứ) – {top_store_name} (6→20h)", xlabel="Giờ", ylabel="Thứ")
plt.tight_layout(); plt.show()
```

# Bước 5: Phân tích theo sản phẩm (Category/Type/Detail)
Giải thích (4–8 dòng)

Bước này giúp xác định nhóm sản phẩm kéo doanh thu và cơ hội tối ưu menu. Ta sẽ tổng hợp theo product_category, product_type và product_detail để xem revenue, quantity, orders, avg_price; vẽ Top N để trực quan hóa; và thêm 1 scatter giá trung bình vs. lượng bán ở mức product_detail để nhận diện “giá cao – ít bán” (nên giữ làm premium) và “giá thấp – bán nhiều” (ứng viên bundle/upsell). Mặc định dùng df_used (CLEAN). Nếu bạn muốn “STRICT”, chỉ cần đổi nguồn sang df_strict.

Kết quả mong đợi

* Bảng & bar chart Top 10 Category/Type/Top 15 Detail: thường Coffee & Tea dẫn dắt doanh thu; Coffee beans doanh thu nhỏ hơn nhưng avg_price cao hơn (premium).

* Scatter price vs quantity: cụm “giá cao – lượng ít” (ví dụ Civet Cat beans) xuất hiện rõ; cụm “giá thấp – lượng nhiều” tập trung ở đồ uống phổ biến.

* Ma trận Category × Type: giúp nhìn nhanh nhóm con nào đang kéo doanh thu (ví dụ Coffee → brewed/latte, Tea → chai/green tea…).

```python
# ===================== BƯỚC 5 — PRODUCT ANALYTICS (SEABORN) =====================
# Mục tiêu cell này:
# 1) Tổng hợp số liệu theo product_category / product_type / product_detail
# 2) HIỂN THỊ BẢNG trước (Top N), SAU ĐÓ mới vẽ biểu đồ tương ứng
# 3) Scatter: Avg. price vs Quantity ở mức product_detail
# 4) (Tuỳ chọn) Ma trận Category × Type: hiển thị bảng pivot trước, rồi heatmap

# # ----------------- Kiểm tra đầu vào -----------------
# if 'df_used' not in globals():
#     assert 'df_clean_kpi' in globals(), "Chưa có df_used/df_clean_kpi. Hãy chạy xong Bước 2–3 trước."
#     df_used = df_clean_kpi.copy()

# Helper hiển thị DataFrame gọn gàng
try:
    from IPython.display import display
except Exception:
    display = print

def show_table(title, df, topn=None, round_cols=None):
    """In tiêu đề + hiển thị DataFrame (có thể lấy topn và làm tròn các cột số)."""
    _df = df.copy()
    if round_cols:
        _df[round_cols] = _df[round_cols].round(2)
    if topn:
        _df = _df.head(topn)
    print(f"\n--- {title} ---")
    try:
        display(_df)
    except Exception:
        print(_df.to_string(index=False))

# ----------------- Hàm tổng hợp dùng lại -----------------
def agg_by(frame, by_col):
    """
    Tổng hợp theo cột 'by_col':
      - revenue: tổng doanh thu
      - quantity: tổng số lượng
      - orders: số đơn (distinct transaction_id)
      - avg_price: giá trung bình
      - rev_per_order: doanh thu/đơn
      - rev_per_item : doanh thu/món (hữu ích để so sánh giá trị)
    """
    out = frame.groupby(by_col, as_index=False).agg(
        revenue=("revenue","sum"),
        quantity=("transaction_qty","sum"),
        orders=("transaction_id","nunique"),
        avg_price=("unit_price","mean")
    )
    out["rev_per_order"] = out["revenue"] / out["orders"]
    out["rev_per_item"]  = out["revenue"] / out["quantity"]
    return out.sort_values("revenue", ascending=False)

# ----------------- 1) Tính bảng tổng hợp -----------------
cat = agg_by(df_used, "product_category")
typ = agg_by(df_used, "product_type")
det = agg_by(df_used, "product_detail")

num_cols = ["revenue","quantity","orders","avg_price","rev_per_order","rev_per_item"]

# ----------------- 2) CATEGORY: Bảng trước → Chart sau -----------------
show_table("Top 10 category theo revenue:", cat, topn=10, round_cols=num_cols)

ax = sns.barplot(data=cat.head(10), x="product_category", y="revenue", errorbar=None)
ax.set(title="Top 10 Category theo Doanh thu", xlabel="Category", ylabel="Doanh thu")
plt.xticks(rotation=30, ha="right"); plt.tight_layout(); plt.show()

# ----------------- 3) TYPE: Bảng trước → Chart sau -----------------
show_table("Top 10 type theo revenue:", typ, topn=10, round_cols=num_cols)

ax = sns.barplot(data=typ.head(10), x="product_type", y="revenue", errorbar=None)
ax.set(title="Top 10 Type theo Doanh thu", xlabel="Type", ylabel="Doanh thu")
plt.xticks(rotation=30, ha="right"); plt.tight_layout(); plt.show()

# ----------------- 4) DETAIL: Bảng trước → Chart sau -----------------
show_table("Top 15 detail theo revenue:", det, topn=15, round_cols=num_cols)

ax = sns.barplot(data=det.head(15), x="product_detail", y="revenue", errorbar=None)
ax.set(title="Top 15 Product Detail theo Doanh thu", xlabel="Product detail", ylabel="Doanh thu")
plt.xticks(rotation=60, ha="right"); plt.tight_layout(); plt.show()

# ----------------- 5) Scatter: Avg. price vs Quantity (mức product_detail) -----------------
# (Phần này không cần bảng riêng vì đã có bảng detail ở trên; nếu muốn có thể show thêm Top theo quantity)
ax = sns.scatterplot(data=det, x="avg_price", y="quantity")
ax.set(title="Giá trung bình vs. Lượng bán (mức product_detail)", xlabel="Avg. price", ylabel="Quantity sold")
plt.tight_layout(); plt.show()

# ----------------- 6) (Tuỳ chọn) BẢNG PIVOT Category × Type → Heatmap -----------------
cross = (df_used.pivot_table(values="revenue", index="product_category", columns="product_type",
                             aggfunc="sum", fill_value=0).sort_index())

# HIỂN THỊ BẢNG PIVOT TRƯỚC
show_table("Ma trận Revenue – Category × Type (bảng pivot):", cross.reset_index())

# RỒI MỚI VẼ HEATMAP
ax = sns.heatmap(cross, cmap="mako")
ax.set(title="Heatmap Revenue – Category × Type", xlabel="Type", ylabel="Category")
plt.tight_layout(); plt.show()
```

# Bước 6: Phân tích theo Cửa hàng/Khu vực (Store/Location) – bản Seaborn
Giải thích (4–8 dòng)

Mục tiêu của bước này là xác định cửa hàng kéo doanh thu/AOV tốt nhất, cửa hàng cần hỗ trợ, và khung giờ vàng theo từng nơi để tối ưu ca làm – khuyến mãi. Ta sẽ: (1) tổng hợp hiệu suất theo store_location (revenue, items, orders, AOV, items/order); (2) vẽ Top 10 store theo doanh thu và theo AOV; (3) dựng heatmap (Giờ × Thứ) cho toàn hệ thống và riêng store top; (4) xem product mix theo Category cho store top; (5) thêm scatter Orders vs. AOV để định vị store “nhiều khách vs. đơn giá trị cao”. Mặc định dùng df_used (CLEAN). Nếu muốn dùng STRICT: chỉ cần gán df_used = df_strict.copy() trước khi chạy cell.

Kết quả mong đợi

* Bảng xếp hạng store theo doanh thu & rev_share_%/rev_cum_% giúp bạn thấy quy tắc 80/20 (vài store đóng góp phần lớn doanh thu).

* Barplot Top 10 theo revenue và AOV: xác định store đơn lớn (AOV cao) vs đông khách (orders cao).

* Heatmap: khung giờ vàng thường rơi vào 7–10h sáng (Mon–Fri), “valley” chiều. So sánh heatmap toàn hệ thống với store top để phân bổ nhân sự & giờ khuyến mãi riêng.

* Product mix của store top cho biết nên đẩy món chủ lực nào (Coffee/Tea/Bakery…) tại địa điểm đó.

* Scatter Orders vs AOV giúp bạn nhận diện store “ngôi sao” (góc phải–trên) và store cần chiến lược đẩy AOV/traffic.

```python
# ===================== BƯỚC 6: STORE / LOCATION ANALYTICS (Seaborn) =====================

# =====================================================================
# 6.1) HIỆU SUẤT THEO STORE: revenue, items, orders, AOV, items/order
# =====================================================================
store = (
    df_used.groupby("store_location", as_index=False)
           .agg(revenue=("revenue","sum"),
                items=("transaction_qty","sum"),
                orders=("transaction_id","nunique"),
                avg_price=("unit_price","mean"))
)
store["AOV"] = store["revenue"] / store["orders"]
store["items_per_order"] = store["items"] / store["orders"]
store = store.sort_values("revenue", ascending=False)
store["rev_share_%"] = store["revenue"] / store["revenue"].sum() * 100
store["rev_cum_%"] = store["rev_share_%"].cumsum()

print("=== B6.1 - Bảng hiệu suất theo store (sort theo revenue) ===")
print(store.to_string(index=False))

# =====================================================================
# 6.2) TOP 10 STORE theo Doanh thu & theo AOV (Seaborn barplot)
# =====================================================================
topN = min(10, len(store))
top_store_df = store.head(topN).copy()

plt.figure()
ax = sns.barplot(data=top_store_df, x="store_location", y="revenue", errorbar=None)
ax.set(title="Top 10 Store theo Doanh thu", xlabel="Store", ylabel="Doanh thu")
plt.xticks(rotation=20, ha="right"); plt.tight_layout(); plt.show()

plt.figure()
ax = sns.barplot(data=top_store_df, x="store_location", y="AOV", errorbar=None)
ax.set(title="Top 10 Store theo AOV", xlabel="Store", ylabel="AOV (Doanh thu/đơn)")
plt.xticks(rotation=20, ha="right"); plt.tight_layout(); plt.show()

# =====================================================================
# 6.3) HEATMAP (Giờ × Thứ)
#   - Toàn hệ thống
#   - Store top doanh thu
# =====================================================================

# Định nghĩa thứ trong tuần (tiếng Anh vì dùng dt.day_name())
DOW_ORDER = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

# Định nghĩa đầy đủ các giờ trong ngày
HOURS_FULL = list(range(24))  # [0, 1, 2, ..., 23]

tmp = df_used.copy()
tmp["dow"]  = pd.Categorical(tmp["transaction_datetime"].dt.day_name(),
                             categories=DOW_ORDER, ordered=True)
tmp["hour"] = tmp["transaction_datetime"].dt.hour

# (a) Toàn hệ thống
pivot_all = (tmp.pivot_table(values="revenue", index="dow", columns="hour",
                             aggfunc="sum", fill_value=0)
               .reindex(DOW_ORDER)
               .reindex(columns=HOURS_FULL, fill_value=0))
plt.figure()
ax = sns.heatmap(pivot_all, cmap="viridis")
ax.set(title="Heatmap Doanh thu (Giờ × Thứ) – Toàn hệ thống", xlabel="Giờ", ylabel="Thứ")
plt.tight_layout(); plt.show()

# (b) Store top doanh thu
top_store_name = top_store_df.iloc[0]["store_location"]
sub = tmp[tmp["store_location"] == top_store_name].copy()
pivot_store = (sub.pivot_table(values="revenue", index="dow", columns="hour",
                               aggfunc="sum", fill_value=0)
                 .reindex(DOW_ORDER)
                 .reindex(columns=HOURS_FULL, fill_value=0))
plt.figure()
ax = sns.heatmap(pivot_store, cmap="viridis")
ax.set(title=f"Heatmap Doanh thu (Giờ × Thứ) – {top_store_name}", xlabel="Giờ", ylabel="Thứ")
plt.tight_layout(); plt.show()

# =====================================================================
# 6.4) PRODUCT MIX THEO STORE TOP (Category)
# =====================================================================
mix_top = (
    df_used[df_used["store_location"] == top_store_name]
      .groupby("product_category", as_index=False)
      .agg(revenue=("revenue","sum"),
           items=("transaction_qty","sum"),
           orders=("transaction_id","nunique"))
      .sort_values("revenue", ascending=False)
)
print(f"\n=== B6.4 - Product mix theo Category – {top_store_name} ===")
print(mix_top.to_string(index=False))

plt.figure()
ax = sns.barplot(data=mix_top, x="product_category", y="revenue", errorbar=None)
ax.set(title=f"Category mix theo Doanh thu – {top_store_name}",
       xlabel="Category", ylabel="Doanh thu")
plt.xticks(rotation=20, ha="right"); plt.tight_layout(); plt.show()

# =====================================================================
# 6.5) (Tuỳ chọn) Định vị store: Scatter Orders vs AOV
# =====================================================================
plt.figure()
ax = sns.scatterplot(data=store, x="orders", y="AOV")
ax.set(title="Orders vs AOV (per store)", xlabel="Orders", ylabel="AOV")

# Annotate Top 3 store theo revenue để dễ quan sát
for _, r in store.head(3).iterrows():
    ax.text(r["orders"]*1.003, r["AOV"]*1.003, r["store_location"], fontsize=8)

plt.tight_layout(); plt.show()
```

# Bước 7: QA dữ liệu & kiểm tra phân phối (Seaborn)
Giải thích (4–8 dòng)

Trước khi tổng hợp báo cáo cuối, ta kiểm tra chất lượng dữ liệu & phân phối giá: (1) “Price ladder” theo product_category để xem min/median/max có hợp lý; (2) boxplot/violin unit_price theo category để phát hiện đuôi dài/ngoại lệ; (3) tỷ lệ dòng bị gắn cờ (is_outlier_price_bycat & is_flag_rule) theo category để biết ảnh hưởng KPI; (4) in top giá cao để soát thủ công. Nếu có vấn đề (ví dụ ngưỡng âm, category quá nhiều outlier), ta điều chỉnh rule/VIEW hoặc trao đổi với business.

Kết quả mong đợi

* Price ladder: thang giá hợp lý (đồ uống ~3–5$; Coffee beans cao 15–45$); không còn cận dưới “âm” vì ta đã clip ở Bước 2.

* Box/Violin: category đồ uống có phân phối hẹp; Coffee beans có đuôi dài (hợp lệ).

* % flag: nhóm beans/merch có tỷ lệ flag IQR cao (do giá cao và phân phối lệch), “rule nhẹ” chỉ ảnh hưởng ~0.4% tổng dòng (652/149k) như bạn đã thấy — KPI ổn định khi dùng CLEAN.

* Top giá cao: các dòng 45$ (Civet Cat) nổi bật — hợp lệ nhưng nên giữ “cờ” để soát định kỳ.

```python
# ===================== BƯỚC 7: QA & KIỂM TRA PHÂN PHỐI (SEABORN) =====================

# --- 1) Price ladder (thống kê mô tả theo category) ---
ladder = (
    df.groupby("product_category")["unit_price"]
      .agg(count="count", min="min",
           q1=lambda s: s.quantile(0.25),
           median="median",
           mean="mean",
           q3=lambda s: s.quantile(0.75),
           max="max")
      .reset_index()
      .sort_values("median", ascending=False)
)
print("=== B7.1 - Price ladder theo product_category ===")
print(ladder.to_string(index=False, formatters={"mean":lambda x: f"{x:.2f}"}))

# --- 2) Boxplot & Violin của unit_price theo category (Seaborn) ---
plt.figure()
ax = sns.boxplot(data=df, x="product_category", y="unit_price")
ax.set(title="Boxplot Unit Price theo Category", xlabel="Category", ylabel="Unit price")
plt.xticks(rotation=25, ha="right"); plt.tight_layout(); plt.show()

plt.figure()
ax = sns.violinplot(data=df, x="product_category", y="unit_price", cut=0)
ax.set(title="Violin Unit Price theo Category", xlabel="Category", ylabel="Unit price")
plt.xticks(rotation=25, ha="right"); plt.tight_layout(); plt.show()

# --- 3) Tỷ lệ flag theo category: IQR-by-category & Rule nhẹ ---
flag_summary = (
    df.groupby("product_category")
      .agg(rows=("transaction_id","count"),
           flag_iqr_bycat=("is_outlier_price_bycat","sum"),
           flag_rule=("is_flag_rule","sum"))
      .assign(pct_iqr_bycat = lambda d: (d["flag_iqr_bycat"]/d["rows"]*100).round(2),
              pct_rule      = lambda d: (d["flag_rule"]/d["rows"]*100).round(2))
      .reset_index()
      .sort_values("pct_iqr_bycat", ascending=False)
)
print("\n=== B7.2 - Tỷ lệ dòng bị gắn cờ theo Category ===")
print(flag_summary.to_string(index=False))

# Barplot tỷ lệ flag (IQR-bycat)
plt.figure()
ax = sns.barplot(data=flag_summary.sort_values("pct_iqr_bycat", ascending=False),
                 x="product_category", y="pct_iqr_bycat", errorbar=None)
ax.set(title="% dòng bị flag (IQR theo Category)", xlabel="Category", ylabel="% flag")
plt.xticks(rotation=25, ha="right"); plt.tight_layout(); plt.show()

# Barplot tỷ lệ flag (Rule nhẹ)
plt.figure()
ax = sns.barplot(data=flag_summary.sort_values("pct_rule", ascending=False),
                 x="product_category", y="pct_rule", errorbar=None)
ax.set(title="% dòng bị flag (Rule nhẹ)", xlabel="Category", ylabel="% flag")
plt.xticks(rotation=25, ha="right"); plt.tight_layout(); plt.show()

# --- 4) Soát nhanh top giá cao (minh bạch) ---
cols_show = ["transaction_datetime","store_location","product_category","product_type","product_detail",
             "transaction_qty","unit_price","revenue","is_outlier_price_bycat","is_flag_rule"]
print("\n=== B7.3 - Top 10 đơn giá cao nhất ===")
print(df.sort_values("unit_price", ascending=False)[cols_show].head(10).to_string(index=False))
```

```python
# ====================== BƯỚC 8: XUẤT BÁO CÁO CUỐI (Markdown) ======================
import os, io, textwrap, math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- 0) Kiểm tra đầu vào ---
required = ["df", "df_clean_kpi", "df_strict"]
missing = [v for v in required if v not in globals()]
assert not missing, f"Thiếu {missing}. Hãy chạy xong Bước 2–7 trước."

# View chính cho báo cáo
if 'df_used' not in globals():
    df_used = df_clean_kpi.copy()

sns.set_theme(style="whitegrid", context="notebook")
OUT_DIR = "/kaggle/working"
IMG_DIR = os.path.join(OUT_DIR, "report_img")
os.makedirs(IMG_DIR, exist_ok=True)

# --- 1) Hàm tiện ích ---
def save_fig(name):
    path = os.path.join(IMG_DIR, name)
    plt.tight_layout()
    plt.savefig(path, dpi=160, bbox_inches="tight")
    plt.close()
    return path

def to_markdown_table(df, index=False):
    try:
        return df.to_markdown(index=index)
    except Exception:
        # fallback đơn giản nếu môi trường thiếu tabulate
        return df.head(50).to_string(index=index)

# --- 2) KPI tổng quan CLEAN vs STRICT ---
def kpi_block(frame):
    sub = frame.dropna(subset=["transaction_id","transaction_date","transaction_qty","unit_price","revenue"])
    return {
        "orders": int(sub["transaction_id"].nunique()),
        "items": int(sub["transaction_qty"].sum()),
        "revenue": float(sub["revenue"].sum()),
        "AOV": float(sub["revenue"].sum())/sub["transaction_id"].nunique(),
        "items_per_order": float(sub["transaction_qty"].sum())/sub["transaction_id"].nunique(),
        "date_min": sub["transaction_date"].min().date() if pd.notna(sub["transaction_date"].min()) else None,
        "date_max": sub["transaction_date"].max().date() if pd.notna(sub["transaction_date"].max()) else None,
    }

kpi_clean  = kpi_block(df_clean_kpi)
kpi_strict = kpi_block(df_strict)

def pct_change(a, b):
    return (b/a - 1.0)*100 if a not in [0, np.nan] else np.nan

delta_rev = pct_change(kpi_clean["revenue"], kpi_strict["revenue"])
delta_aov = pct_change(kpi_clean["AOV"],     kpi_strict["AOV"])

# --- 3) Các bảng tổng hợp dùng trong báo cáo ---
# 3.1 Store
store = (df_used.groupby("store_location", as_index=False)
         .agg(revenue=("revenue","sum"),
              items=("transaction_qty","sum"),
              orders=("transaction_id","nunique"),
              avg_price=("unit_price","mean")))
store["AOV"] = store["revenue"]/store["orders"]
store["items_per_order"] = store["items"]/store["orders"]
store = store.sort_values("revenue", ascending=False)
store["rev_share_%"] = store["revenue"]/store["revenue"].sum()*100
store["rev_cum_%"] = store["rev_share_%"].cumsum()

# 3.2 Product
cat = (df_used.groupby("product_category", as_index=False)
       .agg(revenue=("revenue","sum"),
            quantity=("transaction_qty","sum"),
            orders=("transaction_id","nunique"),
            avg_price=("unit_price","mean"))
       .sort_values("revenue", ascending=False))
typ = (df_used.groupby("product_type", as_index=False)
       .agg(revenue=("revenue","sum"),
            quantity=("transaction_qty","sum"),
            orders=("transaction_id","nunique"),
            avg_price=("unit_price","mean"))
       .sort_values("revenue", ascending=False))
det = (df_used.groupby("product_detail", as_index=False)
       .agg(revenue=("revenue","sum"),
            quantity=("transaction_qty","sum"),
            orders=("transaction_id","nunique"),
            avg_price=("unit_price","mean"))
       .sort_values("revenue", ascending=False))

# 3.3 QA/flag summary (nếu đã có cột flag từ Bước 2)
flag_summary = None
if "is_outlier_price_bycat" in df.columns and "is_flag_rule" in df.columns:
    flag_summary = (df.groupby("product_category")
                     .agg(rows=("transaction_id","count"),
                          flag_iqr_bycat=("is_outlier_price_bycat","sum"),
                          flag_rule=("is_flag_rule","sum"))
                     .assign(pct_iqr_bycat=lambda d:(d["flag_iqr_bycat"]/d["rows"]*100).round(2),
                             pct_rule=lambda d:(d["flag_rule"]/d["rows"]*100).round(2))
                     .reset_index().sort_values("pct_iqr_bycat", ascending=False))

# --- 4) Vẽ & lưu ảnh chính cho báo cáo ---
# 4.1 Daily + MA7
daily = (df_used.set_index("transaction_datetime")
         .resample("D")["revenue"].sum().reset_index().rename(columns={"revenue":"daily_revenue"}))
daily["ma7"] = daily["daily_revenue"].rolling(7, min_periods=1).mean()
plt.figure()
plt.plot(daily["transaction_datetime"], daily["daily_revenue"], label="Daily revenue")
plt.plot(daily["transaction_datetime"], daily["ma7"], label="MA7")
plt.title("Doanh thu theo ngày (Daily) + MA7"); plt.xlabel("Ngày"); plt.ylabel("Doanh thu"); plt.legend()
p_daily = save_fig("daily_ma7.png")

# 4.2 Weekly
weekly = (df_used.set_index("transaction_datetime")
          .resample("W")["revenue"].sum().reset_index().rename(columns={"revenue":"weekly_revenue"}))
plt.figure(); plt.plot(weekly["transaction_datetime"], weekly["weekly_revenue"])
plt.title("Doanh thu theo tuần (Weekly)"); plt.xlabel("Tuần"); plt.ylabel("Doanh thu")
p_weekly = save_fig("weekly.png")

# 4.3 DoW & AOV
dow_order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
tmp = df_used.copy()
tmp["dow"] = pd.Categorical(tmp["transaction_datetime"].dt.day_name(), categories=dow_order, ordered=True)
dow_agg = tmp.groupby("dow", as_index=False).agg(revenue=("revenue","sum"),
                                                 orders=("transaction_id","nunique"))
dow_agg["AOV"] = dow_agg["revenue"]/dow_agg["orders"]
plt.figure(); plt.bar(dow_agg["dow"].astype(str), dow_agg["revenue"])
plt.title("Doanh thu theo Thứ (DoW)"); plt.xlabel("Thứ"); plt.ylabel("Doanh thu")
p_dow_rev = save_fig("dow_revenue.png")
plt.figure(); plt.bar(dow_agg["dow"].astype(str), dow_agg["AOV"])
plt.title("AOV theo Thứ (DoW)"); plt.xlabel("Thứ"); plt.ylabel("AOV")
p_dow_aov = save_fig("dow_aov.png")

# 4.4 Hour
hour_agg = (df_used.assign(hour=lambda d:d["transaction_datetime"].dt.hour)
            .groupby("hour", as_index=False)["revenue"].sum())
plt.figure(); plt.bar(hour_agg["hour"], hour_agg["revenue"])
plt.title("Doanh thu theo giờ"); plt.xlabel("Giờ"); plt.ylabel("Doanh thu")
p_hour = save_fig("hour.png")

# 4.5 Heatmap toàn hệ thống & store top
tmp["hour"] = tmp["transaction_datetime"].dt.hour
pivot_all = (tmp.pivot_table(values="revenue", index="dow", columns="hour", aggfunc="sum", fill_value=0)
             .reindex(dow_order).reindex(columns=list(range(24)), fill_value=0))
plt.figure(); plt.imshow(pivot_all.values, aspect="auto"); plt.colorbar(label="Revenue")
plt.yticks(range(len(pivot_all.index)), pivot_all.index.astype(str)); plt.xticks(range(24), range(24))
plt.title("Heatmap (Giờ × Thứ) – Toàn hệ thống"); plt.xlabel("Giờ"); plt.ylabel("Thứ")
p_heat_all = save_fig("heatmap_all.png")

top_store_name = store.iloc[0]["store_location"]
sub = tmp[tmp["store_location"]==top_store_name]
pivot_store = (sub.pivot_table(values="revenue", index="dow", columns="hour", aggfunc="sum", fill_value=0)
               .reindex(dow_order).reindex(columns=list(range(24)), fill_value=0))
plt.figure(); plt.imshow(pivot_store.values, aspect="auto"); plt.colorbar(label="Revenue")
plt.yticks(range(len(pivot_store.index)), pivot_store.index.astype(str)); plt.xticks(range(24), range(24))
plt.title(f"Heatmap (Giờ × Thứ) – {top_store_name}"); plt.xlabel("Giờ"); plt.ylabel("Thứ")
p_heat_store = save_fig("heatmap_top_store.png")

# 4.6 Top-N charts
plt.figure(); plt.bar(store["store_location"], store["revenue"])
plt.title("Top Store theo Doanh thu"); plt.xlabel("Store"); plt.ylabel("Doanh thu"); plt.xticks(rotation=20, ha="right")
p_store_rev = save_fig("top_store_revenue.png")

plt.figure(); plt.bar(store["store_location"], store["AOV"])
plt.title("Top Store theo AOV"); plt.xlabel("Store"); plt.ylabel("AOV"); plt.xticks(rotation=20, ha="right")
p_store_aov = save_fig("top_store_aov.png")

plt.figure(); plt.bar(cat.head(10)["product_category"], cat.head(10)["revenue"])
plt.title("Top 10 Category theo Doanh thu"); plt.xlabel("Category"); plt.ylabel("Doanh thu"); plt.xticks(rotation=30, ha="right")
p_cat = save_fig("top_category.png")

plt.figure(); plt.bar(typ.head(10)["product_type"], typ.head(10)["revenue"])
plt.title("Top 10 Type theo Doanh thu"); plt.xlabel("Type"); plt.ylabel("Doanh thu"); plt.xticks(rotation=30, ha="right")
p_type = save_fig("top_type.png")

plt.figure(); plt.bar(det.head(15)["product_detail"], det.head(15)["revenue"])
plt.title("Top 15 Product Detail theo Doanh thu"); plt.xlabel("Product detail"); plt.ylabel("Doanh thu"); plt.xticks(rotation=60, ha="right")
p_detail = save_fig("top_detail.png")

plt.figure(); plt.scatter(det["avg_price"], det["quantity"], s=20)
plt.title("Avg. price vs Quantity (product_detail)"); plt.xlabel("Avg. price"); plt.ylabel("Quantity sold")
p_scatter = save_fig("scatter_price_qty.png")

# --- 5) GHÉP FILE MARKDOWN ---
report_path = os.path.join(OUT_DIR, "Coffee_Shop_Sales_Report.md")

# Insight & hành động tóm tắt theo từng store (từ phân tích B6–B7)
ins_hells = textwrap.dedent(f"""
- **Hell’s Kitchen** — Revenue ~{store.iloc[0]['revenue']:.0f} | AOV ~${store.iloc[0]['AOV']:.2f} | Items/đơn ~{store.iloc[0]['items_per_order']:.2f}
  Khung giờ vàng 7–10h; có doanh thu **Coffee beans** đáng kể → khách chấp nhận premium.
  **Hành động**: tăng throughput sáng (batch brew, lane pickup), upsell pastry/size-up tại POS, trưng bày beans/merch; combo nhẹ 15–17h.
""").strip()

ins_ast = textwrap.dedent(f"""
- **Astoria** — Revenue ~{store.iloc[1]['revenue']:.0f} | AOV ~${store.iloc[1]['AOV']:.2f} (thấp nhất)
  Traffic cao, AOV thấp → còn dư địa upsell.
  **Hành động**: script upsell extra shot/syrup/size lớn; cross-sell Bakery; thử mini-bundle 11–13h.
""").strip()

ins_lower = textwrap.dedent(f"""
- **Lower Manhattan** — Revenue ~{store.iloc[2]['revenue']:.0f} | AOV ~${store.iloc[2]['AOV']:.2f} (cao nhất), Items/đơn ~{store.iloc[2]['items_per_order']:.2f}
  Ít đơn nhưng giá trị mỗi đơn cao → nhóm khách văn phòng/mua hộ.
  **Hành động**: duy trì **bundle nhóm** (office run), coupon local tăng traffic, chuẩn bị tray cho đơn nhiều món 7–10h.
""").strip()

with io.open(report_path, "w", encoding="utf-8") as f:
    f.write(f"# Coffee Shop Sales — Báo cáo tổng kết\n\n")
    f.write(f"**Khoảng ngày:** {kpi_clean['date_min']} → {kpi_clean['date_max']}\n\n")
    f.write("## 1. KPI tổng quan\n")
    f.write(f"- CLEAN: **Revenue ${kpi_clean['revenue']:,.2f}**, Orders **{kpi_clean['orders']:,}**, Items **{kpi_clean['items']:,}**, AOV **${kpi_clean['AOV']:.2f}**, Items/Order **{kpi_clean['items_per_order']:.2f}**\n")
    f.write(f"- STRICT: **Revenue ${kpi_strict['revenue']:,.2f}** (Δ {delta_rev:.2f}%), AOV **${kpi_strict['AOV']:.2f}** (Δ {delta_aov:.2f}%)\n\n")
    f.write(f"![Daily]({os.path.relpath(p_daily, OUT_DIR)})\n\n")
    f.write(f"![Weekly]({os.path.relpath(p_weekly, OUT_DIR)})\n\n")

    f.write("## 2. Theo thời gian\n")
    f.write(f"![DoW Revenue]({os.path.relpath(p_dow_rev, OUT_DIR)})\n\n")
    f.write(f"![DoW AOV]({os.path.relpath(p_dow_aov, OUT_DIR)})\n\n")
    f.write(f"![Hour]({os.path.relpath(p_hour, OUT_DIR)})\n\n")
    f.write(f"![Heatmap All]({os.path.relpath(p_heat_all, OUT_DIR)})\n\n")
    f.write(f"![Heatmap Top Store]({os.path.relpath(p_heat_store, OUT_DIR)})\n\n")

    f.write("## 3. Theo sản phẩm\n")
    f.write("### Top Category (theo revenue)\n")
    f.write(to_markdown_table(cat.head(10), index=False)+"\n\n")
    f.write(f"![Top Category]({os.path.relpath(p_cat, OUT_DIR)})\n\n")
    f.write("### Top Type (theo revenue)\n")
    f.write(to_markdown_table(typ.head(10), index=False)+"\n\n")
    f.write(f"![Top Type]({os.path.relpath(p_type, OUT_DIR)})\n\n")
    f.write("### Top Product Detail (theo revenue)\n")
    f.write(to_markdown_table(det.head(15), index=False)+"\n\n")
    f.write(f"![Top Detail]({os.path.relpath(p_detail, OUT_DIR)})\n\n")
    f.write("### Giá vs. Lượng bán (scatter)\n")
    f.write(f"![Scatter]({os.path.relpath(p_scatter, OUT_DIR)})\n\n")

    f.write("## 4. Theo cửa hàng (Store/Location)\n")
    f.write(to_markdown_table(store, index=False)+"\n\n")
    f.write(f"![Top Store Revenue]({os.path.relpath(p_store_rev, OUT_DIR)})\n\n")
    f.write(f"![Top Store AOV]({os.path.relpath(p_store_aov, OUT_DIR)})\n\n")

    if flag_summary is not None:
        f.write("## 5. QA & phân phối giá\n")
        f.write(to_markdown_table(flag_summary, index=False)+"\n\n")
        f.write("> Kết luận: nhóm premium (Branded/Beans) có %flag cao do giá cao/đuôi dài; hợp lệ, nên audit định kỳ top 1%.\n\n")

    f.write("## 6. Insight & khuyến nghị hành động\n")
    f.write("### Theo location\n")
    f.write(f"{ins_hells}\n\n{ins_ast}\n\n{ins_lower}\n\n")
    f.write("### Hành động chung\n")
    f.write(textwrap.dedent("""
    - **Morning ops (7–10h):** batch brew, lane “pickup nhanh”, rút ngắn thời gian chờ.
    - **POS upsell:** gợi ý size-up/extra shot + pastry; đo %chấp nhận upsell hằng tuần.
    - **Happy Hour 15–17h:** combo Coffee + Bakery (giảm nhẹ 5–8%) để lấp valley.
    - **Merch/beans premium:** spotlight cuối tuần, đặt kệ gần quầy (Hell’s Kitchen).
    - **Theo dõi định kỳ:** AOV, Items/Order, Doanh thu theo giờ, %upsell, %flag top 1%.
    """))

print(f"[Done] Đã tạo báo cáo: {report_path}")
print(f"Ảnh lưu tại: {IMG_DIR}")
```