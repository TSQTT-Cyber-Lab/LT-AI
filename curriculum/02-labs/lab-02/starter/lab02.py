"""Khung bài thực hành LAB-02 (Tuần 2): Pandas, trực quan hoá và Data Pipeline.

Sinh viên hoàn thiện các hàm có TODO (giữ nguyên tên và chữ ký hàm).
Chạy kiểm tra bản của bạn từ thư mục bài lab:
    LAB_TARGET=starter python -m pytest tests -q            (Linux/macOS/Git Bash)
    $env:LAB_TARGET="starter"; python -m pytest tests -q    (PowerShell)
Yêu cầu: không sửa DataFrame/Series đầu vào; kết quả là đối tượng mới.
Đề bài và tiêu chí chấm nằm trong README.md của bài lab.
"""
from __future__ import annotations

import pandas as pd


# ---------------- Nhiệm vụ 1 (cơ bản) ----------------

def load_grades(path, sep=None) -> pd.DataFrame:
    """TODO: đọc file CSV thành DataFrame.
    Gợi ý: tham số sep của read_csv và cách pandas dò dấu phân cách (xem [W21]).
    """
    raise NotImplementedError("TODO: load_grades")


def summarize_missing(df: pd.DataFrame) -> pd.Series:
    """TODO: trả về số giá trị thiếu của từng cột (Series có chỉ số là tên cột).
    Gợi ý: hàm kiểm tra giá trị thiếu là isna [W20]; cách cộng mặt nạ theo cột [Cần bổ sung tài liệu: trang chính thức pandas cho `isna().sum()`].
    """
    raise NotImplementedError("TODO: summarize_missing")


def fill_missing_mean(df: pd.DataFrame, columns) -> pd.DataFrame:
    """TODO: điền giá trị thiếu của các cột trong `columns` bằng trung bình cột; ném ValueError nếu cột không có giá trị đã biết.
    Gợi ý: trung bình của pandas bỏ qua giá trị thiếu [W20]; hàm điền giá trị thiếu là fillna [W20].
    """
    raise NotImplementedError("TODO: fill_missing_mean")


# ---------------- Nhiệm vụ 2 (vận dụng) ----------------

def iqr_outlier_mask(series: pd.Series, k: float = 1.5) -> pd.Series:
    """TODO: trả về Series bool đánh dấu giá trị ngoại lai theo khoảng IQR (k là hệ số nhân của IQR).
    Gợi ý: phân vị 0,25 và 0,75 bằng quantile [W23]; so sánh từng phần tử với hai ngưỡng.
    """
    raise NotImplementedError("TODO: iqr_outlier_mask")


def standardize_train_test(train: pd.Series, test: pd.Series):
    """TODO: chuẩn hoá z-score; mu và sigma chỉ lấy từ `train`; trả về (train_z, test_z); ném ValueError nếu sigma bằng 0.
    Gợi ý: đọc phần fit/transform và ddof của StandardScaler [W24]; quy trình chia dữ liệu [W27].
    """
    raise NotImplementedError("TODO: standardize_train_test")


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    """TODO: trả về bản sao của df có thêm hai cột: tien_bo (G2 - G1) và diem_tb (trung bình của G1, G2, G3).
    Gợi ý: thao tác cột theo tên như với dict; phép toán giữa hai cột là phép toán theo từng dòng [Cần bổ sung tài liệu: trang chính thức pandas về phép trừ và cộng theo phần tử giữa hai cột Series].
    """
    raise NotImplementedError("TODO: add_features")


# ---------------- Nhiệm vụ 3 (mở rộng, TUỲ CHỌN) ----------------

def clean_and_featurize(df: pd.DataFrame):
    """TODO (tuỳ chọn): điền khuyết G1–G3, tạo đặc trưng, đếm ngoại lai absences; trả về (bảng_ra, báo_cáo).
    Báo cáo là dict với các khoá: so_dong_vao, so_dong_ra, thieu_truoc, thieu_sau, ngoai_lai_absences (xem README).
    Gợi ý: tái sử dụng các hàm ở nhiệm vụ 1–2.
    """
    raise NotImplementedError("TODO: clean_and_featurize")
