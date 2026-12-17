"""Lời giải tham khảo — LAB-02 (Tuần 2): Pandas, trực quan hoá và Data Pipeline.

Quy ước chung:
- Mọi hàm KHÔNG thay đổi DataFrame/Series đầu vào; kết quả là đối tượng mới.
- Giá trị thiếu (NaN) được pandas bỏ qua khi tính thống kê mô tả như mean, std [W20].
- Cơ sở: đọc/ghi CSV [W21]; chọn cột/dòng và thống kê [W19]; phân vị bằng quantile [W23];
  z-score với ddof=0 [W24]; tiền xử lý học từ tập train và áp dụng cho tập giữ lại [W27];
  quy trình làm sạch, EDA, tạo đặc trưng [S01, Module 1.2].
"""
from __future__ import annotations

import pandas as pd


# ---------------- Nhiệm vụ 1 (cơ bản) ----------------

def load_grades(path, sep=None) -> pd.DataFrame:
    """Đọc file CSV thành DataFrame.

    sep=None: để pandas tự dò dấu phân cách (cần engine="python") [W21].
    Khi sep được truyền vào (ví dụ ";"), pandas dùng đúng ký tự đó.
    """
    return pd.read_csv(path, sep=sep, engine="python")


def summarize_missing(df: pd.DataFrame) -> pd.Series:
    """Đếm số giá trị thiếu của từng cột.

    isna() coi NaN và None đều là thiếu [W20]. Mọi cột đều xuất hiện trong kết quả,
    kể cả cột không thiếu (đếm bằng 0).
    """
    return df.isna().sum()


def fill_missing_mean(df: pd.DataFrame, columns) -> pd.DataFrame:
    """Điền giá trị thiếu của các cột được liệt kê bằng trung bình cột (bỏ qua NaN) [W20].

    Cột không có giá trị đã biết nào thì không có trung bình, nên ném ValueError.
    Các cột không nằm trong `columns` giữ nguyên.
    """
    out = df.copy()
    for col in columns:
        mean = out[col].mean()  # mean() bỏ qua NaN; kết quả NaN nghĩa là cột không có giá trị đã biết
        if pd.isna(mean):
            raise ValueError(f"Cột {col!r} không có giá trị đã biết để tính trung bình")
        out[col] = out[col].fillna(mean)
    return out


# ---------------- Nhiệm vụ 2 (vận dụng) ----------------

def iqr_outlier_mask(series: pd.Series, k: float = 1.5) -> pd.Series:
    """Đánh dấu ngoại lai theo khoảng tứ phân vị IQR.

    Q1, Q3 là phân vị 25% và 75% (nội suy tuyến tính, quantile bỏ qua NaN) [W23].
    Giá trị x là ngoại lai khi x < Q1 - k*IQR hoặc x > Q3 + k*IQR.
    So sánh với NaN luôn cho False, nên NaN không bị đánh dấu.
    Trả về Series kiểu bool cùng chỉ số với đầu vào.
    """
    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)
    iqr = q3 - q1
    low = q1 - k * iqr
    high = q3 + k * iqr
    return ((series < low) | (series > high)).astype(bool)


def standardize_train_test(train: pd.Series, test: pd.Series):
    """Chuẩn hoá z-score: mu và sigma chỉ lấy từ tập train, rồi áp dụng cho cả hai tập [W24].

    sigma dùng ddof=0 để khớp với StandardScaler [W24]. Dùng thống kê của test sẽ gây rò rỉ dữ liệu [W27].
    Nếu sigma bằng 0 hoặc không xác định (train hằng số hoặc rỗng) thì ném ValueError.
    """
    mu = train.mean()
    sigma = train.std(ddof=0)
    if pd.isna(sigma) or sigma == 0:
        raise ValueError("Độ lệch chuẩn của tập train bằng 0 hoặc không xác định, không chuẩn hoá được")
    return (train - mu) / sigma, (test - mu) / sigma


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    """Tạo hai đặc trưng từ các cột điểm G1, G2, G3 (trả về bản sao, có thêm cột).

    - tien_bo = G2 - G1: chênh lệch điểm giữa hai cột điểm đầu; có thể âm.
    - diem_tb = (G1 + G2 + G3) / 3: điểm trung bình của ba cột.
    Mỗi đặc trưng có ý nghĩa nghiệp vụ được giải thích trong README [Cần bổ sung tài liệu: ý nghĩa cột G1–G3 theo mô tả biến của W25].
    """
    out = df.copy()
    out["tien_bo"] = out["G2"] - out["G1"]
    out["diem_tb"] = (out["G1"] + out["G2"] + out["G3"]) / 3
    return out


# ---------------- Nhiệm vụ 3 (mở rộng, TUỲ CHỌN) ----------------

def clean_and_featurize(df: pd.DataFrame):
    """Ghép các bước thành một pipeline: điền khuyết -> tạo đặc trưng -> đếm ngoại lai.

    Trả về (bảng_ra, báo_cáo). Pipeline không bỏ dòng nào, nên số dòng ra bằng số dòng vào.
    Báo cáo là dict với các khoá:
      - so_dong_vao, so_dong_ra: số dòng trước và sau pipeline;
      - thieu_truoc, thieu_sau: tổng số ô thiếu của toàn bảng trước và sau khi xử lý;
      - ngoai_lai_absences: số giá trị ngoại lai IQR của cột absences trên bảng đã xử lý.
    """
    thieu_truoc = int(df.isna().sum().sum())
    out = fill_missing_mean(df, ["G1", "G2", "G3"])  # điền trước, để tính đặc trưng trên dữ liệu đầy đủ
    out = add_features(out)
    report = {
        "so_dong_vao": len(df),
        "so_dong_ra": len(out),
        "thieu_truoc": thieu_truoc,
        "thieu_sau": int(out.isna().sum().sum()),
        "ngoai_lai_absences": int(iqr_outlier_mask(out["absences"]).sum()),
    }
    return out, report
