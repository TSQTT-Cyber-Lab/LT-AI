"""Tính khoảng chấp nhận cho Phần 2 (C4–C7): chạy lại pipeline với các lựa chọn hợp lệ khác nhau của sinh viên,
và vài lựa chọn SAI để giảng viên nhận ra khi chấm.

    python giang-vien/bien_the.py          # chạy từ thư mục A2/

Mọi biến thể dùng cùng quy ước của đề: chia 80/20 stratify, random_state=2026, StratifiedKFold(5, shuffle, 2026),
LogisticRegression(max_iter=1000) trong Pipeline có StandardScaler, DecisionTreeClassifier(max_depth=4, random_state=2026).
"""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

sys.path.insert(0, str(Path(__file__).resolve().parent))
from noi_dung import MA_DE, SEED  # noqa: E402

GOC = Path(__file__).resolve().parents[1]
warnings.filterwarnings("ignore")


def chay(ma, khong_hop_le=True, dien="median_train", fe="cong1", one_hot=False, imputer_pipe=False,
         cay_co_scaler=False, co_fe=True):
    m = MA_DE[ma]
    dt = m["dac_trung"]
    df = pd.read_csv(GOC / "phat-cho-sinh-vien" / f"ma-de-{ma}" / m["csv"])
    if khong_hop_le:
        for k, (lo, hi) in m["quy_tac_khong_hop_le"].items():
            sai = (df[k] < lo) | ((df[k] > hi) if hi is not None else False)
            df.loc[sai, k] = np.nan
    X = df.drop(columns=[m["cot_ma"], m["cot_nhan"]])
    y = df[m["cot_nhan"]]
    cot_so = X.select_dtypes("number").columns
    if dien == "median_truoc_khi_chia":                 # SAI: rò rỉ thống kê của test
        X[cot_so] = X[cot_so].fillna(X[cot_so].median())
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, stratify=y, random_state=SEED)
    Xtr, Xte = Xtr.copy(), Xte.copy()
    if dien == "median_train" and not imputer_pipe:
        tv = Xtr[cot_so].median()
        Xtr[cot_so] = Xtr[cot_so].fillna(tv)
        Xte[cot_so] = Xte[cot_so].fillna(tv)
    for D in (Xtr, Xte):
        if co_fe:
            if fe == "cong1":
                D[dt["ten_ty_le"]] = D[dt["tu"]] / (D[dt["mau"]] + 1)
            else:                                        # chia an toàn: mẫu = 0 thì tỉ lệ = 0
                D[dt["ten_ty_le"]] = np.where(D[dt["mau"]] > 0, D[dt["tu"]] / D[dt["mau"]].replace(0, 1), 0.0)
            D[dt["ten_nhi_phan"]] = (D[dt["cot_pl"]] == dt["gia_tri_pl"]).astype(int)
    if one_hot:
        Xtr = pd.get_dummies(Xtr, columns=dt["bo_cot"], dtype=int)
        Xte = pd.get_dummies(Xte, columns=dt["bo_cot"], dtype=int).reindex(columns=Xtr.columns, fill_value=0)
    else:
        Xtr, Xte = Xtr.drop(columns=dt["bo_cot"]), Xte.drop(columns=dt["bo_cot"])
    buoc_dau = [SimpleImputer(strategy="median")] if imputer_pipe else []
    mh = {
        "LogReg": make_pipeline(*buoc_dau, StandardScaler(), LogisticRegression(max_iter=1000)),
        "Tree_d4": (make_pipeline(*buoc_dau, *( [StandardScaler()] if cay_co_scaler else []),
                                  DecisionTreeClassifier(max_depth=4, random_state=SEED))),
    }
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
    kq = {}
    for ten, est in mh.items():
        r = cross_validate(est, Xtr, ytr, cv=cv, scoring=["accuracy", "f1"])
        f1_test = f1_score(yte, est.fit(Xtr, ytr).predict(Xte))
        kq[ten] = (r["test_accuracy"].mean(), r["test_f1"].mean(), r["test_f1"].std(), f1_test)
    return kq


BIEN_THE = [
    ("V0 tham chiếu (lời giải)", {}, True),
    ("V1 tỉ lệ chia an toàn (mẫu 0 -> 0)", {"fe": "an_toan"}, True),
    ("V2 SimpleImputer(median) trong Pipeline", {"imputer_pipe": True}, True),
    ("V3 get_dummies đủ các nhãn của cột phân loại", {"one_hot": True}, True),
    ("V4 cây cũng đặt trong Pipeline có StandardScaler", {"cay_co_scaler": True}, True),
    ("S1 SAI: điền trung vị trước khi chia (rò rỉ)", {"dien": "median_truoc_khi_chia"}, False),
    ("S2 SAI: không đổi giá trị không hợp lệ thành NaN", {"khong_hop_le": False}, False),
    ("S3 THIẾU: không tạo 2 đặc trưng mới", {"co_fe": False}, False),
]


def main():
    for ma in ("A", "B"):
        print(f"===== Mã đề {ma}  (acc_CV, F1_CV ± sd, F1_test)")
        lo = {"LogReg": [9, -9], "Tree_d4": [9, -9]}
        lo_test = {"LogReg": [9, -9], "Tree_d4": [9, -9]}
        for ten, kw, hop_le in BIEN_THE:
            kq = chay(ma, **kw)
            print(f"{ten:52s} " + " | ".join(
                f"{k}: {a:.4f}, {f:.4f}±{s:.4f}, {t:.4f}" for k, (a, f, s, t) in kq.items()))
            if hop_le:
                for k, (a, f, s, t) in kq.items():
                    lo[k] = [min(lo[k][0], f), max(lo[k][1], f)]
                    lo_test[k] = [min(lo_test[k][0], t), max(lo_test[k][1], t)]
        for k in lo:
            print(f"  Khoảng F1_CV hợp lệ {k}: [{lo[k][0]:.4f}; {lo[k][1]:.4f}]  "
                  f"F1_test: [{lo_test[k][0]:.4f}; {lo_test[k][1]:.4f}]")


if __name__ == "__main__":
    main()
