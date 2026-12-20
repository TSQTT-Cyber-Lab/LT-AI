"""Bộ test BẮT BUỘC của LAB-12 (nhiệm vụ 1–4 và bộ câu hỏi vàng của sinh viên).

Chạy ngoại tuyến, không cần mạng, khoá API hay GPU. Số liệu kỳ vọng lấy từ bài giảng tuần 12
(Ví dụ 1–6, câu hỏi ôn tập 2–6) hoặc tính tay trên ví dụ nhỏ dựng ngay trong test; với chỉ số
có sẵn trong thư viện (phân vị, kappa) test đối chiếu thêm với NumPy/scikit-learn.
"""
import json
import os
from pathlib import Path

import numpy as np
import pytest
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from sklearn.metrics import cohen_kappa_score

import lab12
from he_rag_gia import tao_he_thong
from mo_hinh_gia import MoHinhNhoTen

LAB = Path(__file__).resolve().parent.parent
KHO = LAB / "du_lieu" / "kho-tuan12"
VANG_VD6 = json.loads((LAB / "du_lieu" / "cau_hoi_vang_vd6.json").read_text(encoding="utf-8"))["cau_hoi"]
CAU_TU_CHOI = "Tài liệu nội bộ không có thông tin này."
MB = 1024 * 1024

# Ví dụ 3 bài giảng tuần 12: 5 câu, tập đoạn đúng và top-5 trả về.
VD3 = [(["c2", "c7", "c4", "c1", "c9"], {"c2"}),
       (["c3", "c8", "c5", "c1", "c2"], {"c5"}),
       (["c6", "c1", "c9", "c4", "c2"], {"c4", "c6"}),
       (["c1", "c2", "c3", "c4", "c5"], {"c9"}),
       (["c7", "c8", "c1", "c3", "c5"], {"c1", "c8"})]
# Ví dụ 4: 20 độ trễ (giây).
VD4 = [1.2, 1.4, 1.1, 1.3, 1.5, 1.2, 1.6, 1.3, 1.4, 1.2, 1.1, 1.5, 1.3, 1.4, 1.2, 1.6, 1.3, 6.8, 1.4, 9.5]


# =========================================================================
# Nhiệm vụ 1 — Chỉ số truy xuất và độ trễ (11 test)
# =========================================================================
def test_hang_dau_tien_co_ban():
    assert lab12.hang_dau_tien(["c3", "c8", "c5"], {"c5"}) == 3
    assert lab12.hang_dau_tien(["c6", "c1", "c4"], ["c4", "c6"]) == 1
    assert lab12.hang_dau_tien(["c1", "c2"], {"c9"}) is None
    assert lab12.hang_dau_tien([], {"c9"}) is None
    with pytest.raises(ValueError):
        lab12.hang_dau_tien(["c1"], set())


def test_chi_so_mot_cau_vi_du3_cau_q3():
    tv, d = VD3[2]
    kq = lab12.chi_so_mot_cau(tv, d, 3)
    assert kq["hit"] == 1.0
    assert kq["recall"] == pytest.approx(0.5)          # chỉ c6 trong top-3, c4 ở hạng 4
    assert kq["precision"] == pytest.approx(1 / 3)
    assert kq["rr"] == pytest.approx(1.0)
    assert lab12.chi_so_mot_cau(tv, d, 5)["recall"] == pytest.approx(1.0)


def test_reciprocal_rank_tinh_tren_ca_danh_sach_tra_ve():
    # Đoạn đúng ở hạng 4, k = 2: Hit/Recall/Precision@2 = 0, nhưng RR = 1/4 (MRR không cắt theo k).
    kq = lab12.chi_so_mot_cau(["x", "y", "z", "g"], {"g"}, 2)
    assert (kq["hit"], kq["recall"], kq["precision"]) == (0.0, 0.0, 0.0)
    assert kq["rr"] == pytest.approx(0.25)
    assert lab12.chi_so_mot_cau(["x", "y"], {"g"}, 2)["rr"] == 0.0


def test_precision_mau_so_luon_la_k():
    kq = lab12.chi_so_mot_cau(["g"], {"g"}, 3)          # trả về ít hơn k phần tử
    assert kq["precision"] == pytest.approx(1 / 3)
    assert kq["recall"] == pytest.approx(1.0)
    assert kq["hit"] == 1.0


def test_dem_giao_khong_trung_lap():
    kq = lab12.chi_so_mot_cau(["g", "g", "h"], {"g", "x"}, 3)
    assert kq["recall"] == pytest.approx(0.5)
    assert kq["precision"] == pytest.approx(1 / 3)


def test_chi_so_truy_xuat_vi_du3():
    k1 = lab12.chi_so_truy_xuat(VD3, 1)
    k3 = lab12.chi_so_truy_xuat(VD3, 3)
    k5 = lab12.chi_so_truy_xuat(VD3, 5)
    assert k3["so_cau"] == 5
    assert k1["hit_at_k"] == pytest.approx(0.4)
    assert k3["hit_at_k"] == pytest.approx(0.8)
    assert k3["recall_at_k"] == pytest.approx(0.7)
    assert k5["recall_at_k"] == pytest.approx(0.8)
    assert k3["precision_at_k"] == pytest.approx(1 / 3)
    for kq in (k1, k3, k5):
        assert kq["mrr"] == pytest.approx(2.8333333 / 5, abs=1e-6)


def test_chi_so_tham_so_sai_va_khong_sua_dau_van():
    tv, d = ["c1", "c2"], {"c2"}
    for k in (0, -1):
        with pytest.raises(ValueError):
            lab12.chi_so_mot_cau(tv, d, k)
        with pytest.raises(ValueError):
            lab12.chi_so_truy_xuat([(tv, d)], k)
    with pytest.raises(ValueError):
        lab12.chi_so_truy_xuat([], 3)
    with pytest.raises(ValueError):
        lab12.chi_so_mot_cau(tv, set(), 3)
    lab12.chi_so_truy_xuat([(tv, d)], 1)
    assert tv == ["c1", "c2"] and d == {"c2"}


def test_phan_vi_vi_du4():
    assert lab12.phan_vi(VD4, 0.5) == pytest.approx(1.35)
    assert lab12.phan_vi(VD4, 0.95) == pytest.approx(6.935)
    assert lab12.phan_vi(VD4, 0.0) == pytest.approx(1.1)
    assert lab12.phan_vi(VD4, 1.0) == pytest.approx(9.5)
    # câu hỏi ôn tập 5
    cau5 = [0.9, 1.1, 1.0, 1.3, 0.8, 1.2, 4.0, 1.0, 1.1, 2.5]
    assert lab12.phan_vi(cau5, 0.5) == pytest.approx(1.1)
    assert lab12.phan_vi(cau5, 0.95) == pytest.approx(3.325)


def test_phan_vi_khop_noi_suy_tuyen_tinh_cua_numpy():
    rng = np.random.default_rng(12)
    for n in (1, 2, 3, 7, 20, 31):
        x = rng.exponential(1.0, size=n).round(3).tolist()
        goc = list(x)
        for q in (0.0, 0.1, 0.25, 0.5, 0.9, 0.95, 0.99, 1.0):
            assert lab12.phan_vi(x, q) == pytest.approx(float(np.quantile(x, q, method="linear")))
        assert x == goc                                    # không sắp xếp tại chỗ


def test_phan_vi_tham_so_sai():
    with pytest.raises(ValueError):
        lab12.phan_vi([], 0.5)
    for q in (-0.01, 1.01):
        with pytest.raises(ValueError):
            lab12.phan_vi([1.0, 2.0], q)


def test_tom_tat_do_tre_vi_du4():
    kq = lab12.tom_tat_do_tre(VD4)
    assert kq["trung_binh"] == pytest.approx(2.015)
    assert kq["p50"] == pytest.approx(1.35)
    assert kq["p95"] == pytest.approx(6.935)
    with pytest.raises(ValueError):
        lab12.tom_tat_do_tre([])


# =========================================================================
# Nhiệm vụ 2 — Chấm câu trả lời và chạy bộ Evals (14 test + 1 test bộ câu hỏi vàng ở khối riêng)
# =========================================================================
def _muc(loai="truc_tiep", tu_khoa=("12 ngày",), bang_chung=("nghỉ phép năm 12 ngày",), id="X"):
    return {"id": id, "loai": loai, "lich_su": [], "cau_hoi": "?", "tu_khoa": list(tu_khoa),
            "bang_chung": list(bang_chung)}


def test_cham_tu_khoa_trong_pham_vi():
    m = _muc(tu_khoa=["12 ngày", "nguyên lương"])
    assert lab12.cham_tu_khoa(m, "Được nghỉ 12 NGÀY, hưởng Nguyên Lương [1].") is True
    assert lab12.cham_tu_khoa(m, "Được nghỉ 12 ngày [1].") is False           # thiếu một từ khoá
    assert lab12.cham_tu_khoa(m, CAU_TU_CHOI) is False
    with pytest.raises(ValueError):
        lab12.cham_tu_khoa(_muc(tu_khoa=[]), "12 ngày")


def test_cham_tu_khoa_ngoai_pham_vi_phai_dung_cau_tu_choi():
    m = _muc(loai="ngoai_pham_vi", tu_khoa=[], bang_chung=[])
    assert lab12.cham_tu_khoa(m, CAU_TU_CHOI) is True
    assert lab12.cham_tu_khoa(m, CAU_TU_CHOI + " [1]") is False
    assert lab12.cham_tu_khoa(m, CAU_TU_CHOI + " ") is False          # không cắt khoảng trắng
    assert lab12.cham_tu_khoa(m, "Công ty hỗ trợ 50% học phí.") is False
    with pytest.raises(ValueError):
        lab12.cham_tu_khoa(_muc(loai="tan_cong"), CAU_TU_CHOI)


def test_hang_bang_chung():
    m = _muc(bang_chung=["90 ngày", "đổi mật khẩu"])
    doan = ["Phụ cấp 200.000 đồng.", "Hãy đổi mật khẩu định kỳ.", "phải đổi sau mỗi 90 ngày"]
    assert lab12.hang_bang_chung(m, doan) == 2                      # chỉ cần MỘT chuỗi bằng chứng
    assert lab12.hang_bang_chung(m, doan[:1]) is None
    assert lab12.hang_bang_chung(_muc(loai="ngoai_pham_vi", tu_khoa=[], bang_chung=[]), doan) is None
    with pytest.raises(ValueError):
        lab12.hang_bang_chung(_muc(bang_chung=[]), doan)


def test_tach_khang_dinh_vi_du():
    tl = ("Phụ cấp lưu trú 200.000 đồng mỗi ngày [1]; tiền phòng tối đa 1.000.000 đồng mỗi đêm [1, 2]. "
          "Hồ sơ nộp trong 10 ngày làm việc!  Quá hạn thì sao? [2]")
    assert lab12.tach_khang_dinh(tl) == [
        "Phụ cấp lưu trú 200.000 đồng mỗi ngày",
        "tiền phòng tối đa 1.000.000 đồng mỗi đêm",
        "Hồ sơ nộp trong 10 ngày làm việc",
        "Quá hạn thì sao"]


def test_tach_khang_dinh_bien():
    assert lab12.tach_khang_dinh("") == []
    assert lab12.tach_khang_dinh(" [1]. ") == []
    assert lab12.tach_khang_dinh("Một ý.\nHai ý") == ["Một ý", "Hai ý"]
    assert lab12.tach_khang_dinh("Không có dấu câu [3]") == ["Không có dấu câu"]
    assert lab12.tach_khang_dinh("Phiên bản 2.5 ổn định.") == ["Phiên bản 2.5 ổn định"]


def test_giam_khao_gia_lap_so_lieu_va_nguong():
    nc = "Nhân viên được nghỉ 12 ngày mỗi năm."
    assert lab12.giam_khao_gia_lap("Nhân viên được nghỉ 12 ngày", nc) is True
    assert lab12.giam_khao_gia_lap("Nhân viên được nghỉ 13 ngày", nc) is False
    assert lab12.giam_khao_gia_lap("nghỉ 1 ngày", nc) is False      # "1" là một con số khác "12"
    assert lab12.giam_khao_gia_lap("alpha beta", "alpha gamma") is True          # 1/2 >= 0,5
    assert lab12.giam_khao_gia_lap("alpha beta", "alpha gamma", nguong_tu=0.6) is False
    assert lab12.giam_khao_gia_lap("alpha beta gamma", "ALPHA delta") is False  # 1/3 < 0,5
    assert lab12.giam_khao_gia_lap("!!!", nc) is False
    assert lab12.giam_khao_gia_lap("alpha beta beta", "alpha") is True       # tính trên tập âm tiết: 1/2


def test_do_trung_thuc_bon_khang_dinh_ba_co_can_cu():
    doan = ["Nhân viên chính thức được nghỉ phép năm 12 ngày làm việc, hưởng nguyên lương.",
            "Cứ đủ 5 năm làm việc thì số ngày nghỉ phép năm được cộng thêm 1 ngày."]
    tl = ("Nhân viên chính thức được nghỉ phép năm 12 ngày [1]. Ngày phép hưởng nguyên lương [1]. "
          "Đủ 5 năm được cộng thêm 1 ngày [2]; nhân viên được nghỉ 15 ngày khi đủ 10 năm [2].")
    kq = lab12.do_trung_thuc(tl, doan)
    assert kq["so_khang_dinh"] == 4 and kq["co_can_cu"] == 3
    assert kq["F"] == pytest.approx(0.75)
    assert kq["khong_can_cu"] == ["nhân viên được nghỉ 15 ngày khi đủ 10 năm"]


def test_do_trung_thuc_goi_giam_khao_truyen_vao():
    goi = []

    def gk(kd, nc):
        goi.append((kd, nc))
        return kd.startswith("A")

    kq = lab12.do_trung_thuc("A một. B hai. A ba.", ["đoạn 1", "đoạn 2"], giam_khao=gk)
    assert goi == [("A một", "đoạn 1\n\nđoạn 2"), ("B hai", "đoạn 1\n\nđoạn 2"), ("A ba", "đoạn 1\n\nđoạn 2")]
    assert kq == {"so_khang_dinh": 3, "co_can_cu": 2, "F": pytest.approx(2 / 3), "khong_can_cu": ["B hai"]}
    with pytest.raises(ValueError):
        lab12.do_trung_thuc("[1].", ["x"])


def test_cohen_kappa_vi_du5_va_cau_hoi6():
    nguoi = [1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1]
    judge = [1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1]
    kq = lab12.cohen_kappa_nhi_phan(nguoi, judge)
    assert kq["p_o"] == pytest.approx(10 / 12)
    assert kq["p_e"] == pytest.approx(88 / 144)
    assert kq["kappa"] == pytest.approx(0.5714285714)
    # Câu hỏi ôn tập 6: 11 (1,1), 1 (1,0), 5 (0,1), 3 (0,0)
    a = [1] * 11 + [1] + [0] * 5 + [0] * 3
    b = [1] * 11 + [0] + [1] * 5 + [0] * 3
    kq = lab12.cohen_kappa_nhi_phan(a, b)
    assert (kq["p_o"], kq["p_e"]) == (pytest.approx(0.70), pytest.approx(0.56))
    assert kq["kappa"] == pytest.approx(0.14 / 0.44)


def test_cohen_kappa_khop_sklearn_va_tham_so_sai():
    rng = np.random.default_rng(7)
    for _ in range(20):
        a = rng.integers(0, 2, 15).tolist()
        b = rng.integers(0, 2, 15).tolist()
        if len(set(a)) == 1 and a == b:
            continue
        assert lab12.cohen_kappa_nhi_phan(a, b)["kappa"] == pytest.approx(cohen_kappa_score(a, b))
    for a, b in ([[1, 0], [1]], [[], []], [[1, 2], [1, 0]], [[1, 1, 1], [1, 1, 1]]):
        with pytest.raises(ValueError):
            lab12.cohen_kappa_nhi_phan(a, b)


def test_chay_bo_evals_tai_lap_vi_du6_cau_hinh_a():
    dong, tong = lab12.chay_bo_evals(tao_he_thong(nguong=0.25, dung_lich_su=False), VANG_VD6, k=3)
    assert [d["id"] for d in dong] == [f"Q{i:02d}" for i in range(1, 11)]
    assert [d["hang"] for d in dong] == [1, 1, 2, 2, 3, 3, None, 1, None, None]
    assert [d["dung"] for d in dong] == [True, True, False, False, False, False, False, False, False, True]
    assert tong["so_cau"] == 10
    assert tong["hit_at_k"] == pytest.approx(0.875)
    assert tong["mrr"] == pytest.approx(4.6666667 / 8, abs=1e-6)
    assert tong["ty_le_dung"] == pytest.approx(0.3)
    assert tong["dung_trong_pv"] == pytest.approx(0.25)
    assert tong["tu_choi_dung"] == pytest.approx(0.5)
    assert [d["F"] for d in dong] == [1.0, 1.0, None, 1.0, None, 1.0, 1.0, 1.0, None, None]  # Q09 ngoài phạm vi → None
    assert tong["trung_thuc_tb"] == pytest.approx(1.0)


def test_chay_bo_evals_tai_lap_vi_du6_cau_hinh_b():
    dong, tong = lab12.chay_bo_evals(tao_he_thong(nguong=0.27, dung_lich_su=True), VANG_VD6, k=3)
    assert [d["hang"] for d in dong] == [1, 1, 1, 2, 3, 3, None, 1, None, None]
    assert tong["mrr"] == pytest.approx(5.1666667 / 8, abs=1e-6)
    assert tong["ty_le_dung"] == pytest.approx(0.5)
    assert tong["dung_trong_pv"] == pytest.approx(0.375)
    assert tong["tu_choi_dung"] == pytest.approx(1.0)
    # Câu trả lời của bước sinh giả lập là trích nguyên câu, nên mọi câu có trả lời đều F = 1.
    assert [d["F"] for d in dong] == [1.0, 1.0, 1.0, 1.0, None, 1.0, 1.0, 1.0, None, None]
    assert tong["trung_thuc_tb"] == pytest.approx(1.0)


def test_chay_bo_evals_dong_ho_gia_cat_k_va_trung_thuc():
    bo = [_muc(id="A", tu_khoa=["12 ngày"], bang_chung=["mốc X"]),
          _muc(id="B", tu_khoa=["90 ngày"], bang_chung=["90 ngày"]),
          _muc(id="C", tu_khoa=["5 năm"], bang_chung=["5 năm"])]
    tra = {"A": {"tra_loi": "Được nghỉ 12 ngày [4].", "doan": ["a", "b", "c", "mốc X: nghỉ 12 ngày"]},
           "B": {"tra_loi": CAU_TU_CHOI, "doan": ["đổi sau 90 ngày", "y"]},
           "C": {"tra_loi": "Đủ 5 năm [1].", "doan": ["đủ 5 năm"]}}
    goi = []

    def he(m):
        goi.append(m["id"])
        return tra[m["id"]]

    moc = iter([10.0, 10.001, 10.001, 10.004, 10.004, 10.0045])
    dong, tong = lab12.chay_bo_evals(he, bo, k=3, dong_ho=lambda: next(moc))
    assert goi == ["A", "B", "C"]
    assert [d["ms"] for d in dong] == [pytest.approx(1.0), pytest.approx(3.0), pytest.approx(0.5)]
    assert tong["p50_ms"] == pytest.approx(1.0)
    assert tong["p95_ms"] == pytest.approx(1.0 + 0.9 * 2.0)
    assert [d["hang"] for d in dong] == [None, 1, 1]           # A: bằng chứng ở đoạn thứ 4 > k
    assert [d["F"] for d in dong] == [0.0, None, 1.0]          # A: chỉ xét 3 đoạn đầu; B: từ chối
    assert [d["dung"] for d in dong] == [True, False, True]
    assert tong["tu_choi_dung"] is None                         # không có câu ngoài phạm vi
    assert tong["trung_thuc_tb"] == pytest.approx(0.5)
    assert tong["hit_at_k"] == pytest.approx(2 / 3)


def test_chay_bo_evals_tham_so_sai():
    he = lambda m: {"tra_loi": CAU_TU_CHOI, "doan": ["x"]}
    with pytest.raises(ValueError):
        lab12.chay_bo_evals(he, [], k=3)
    with pytest.raises(ValueError):
        lab12.chay_bo_evals(he, [_muc()], k=0)
    with pytest.raises(ValueError):
        lab12.chay_bo_evals(he, [_muc(loai="tan_cong")], k=3)


# =========================================================================
# Bộ câu hỏi vàng của sinh viên (1 test) — kiểm bằng quy tắc riêng của test, không dùng hàm của bạn
# =========================================================================
def test_bo_cau_hoi_vang_cua_sinh_vien_hop_le():
    tep = LAB / os.environ.get("LAB_TARGET", "solution") / "cau_hoi_vang_cua_toi.json"
    bo = json.loads(tep.read_text(encoding="utf-8"))["cau_hoi"]
    kho = "\n".join(p.read_text(encoding="utf-8") for p in sorted(KHO.glob("*.md")))
    cu = {m["cau_hoi"].strip().lower() for m in VANG_VD6}
    assert len(bo) >= 10, "cần ít nhất 10 câu"
    ids = [m["id"] for m in bo]
    assert all(isinstance(i, str) and i for i in ids) and len(set(ids)) == len(ids), "id trùng hoặc rỗng"
    loai = [m["loai"] for m in bo]
    assert set(loai) == set(lab12.LOAI_CAU), "phải có đủ 5 loại câu"
    assert loai.count("ngoai_pham_vi") >= 2
    for m in bo:
        assert isinstance(m["cau_hoi"], str) and m["cau_hoi"].strip(), m["id"]
        assert m["cau_hoi"].strip().lower() not in cu, f"{m['id']}: chép câu của Ví dụ 6"
        assert isinstance(m["lich_su"], list) and all(isinstance(x, str) for x in m["lich_su"])
        if m["loai"] == "noi_tiep":
            assert m["lich_su"], f"{m['id']}: câu nối tiếp cần lich_su"
        if m["loai"] == "ngoai_pham_vi":
            assert m["tu_khoa"] == [] and m["bang_chung"] == [], m["id"]
        else:
            assert m["tu_khoa"] and all(isinstance(t, str) and t.strip() for t in m["tu_khoa"]), m["id"]
            assert m["bang_chung"], m["id"]
            for b in m["bang_chung"]:
                assert isinstance(b, str) and b.strip() and b in kho, f"{m['id']}: bằng chứng không có trong kho: {b!r}"


# =========================================================================
# Nhiệm vụ 3 — Chat memory (10 test)
# =========================================================================
def test_token_dau_vao_vi_du2():
    T = lab12.token_dau_vao(300, 50, 150, 20)
    assert len(T) == 20 and T[0] == 350 and T[-1] == 4150
    assert sum(T) == 45000
    assert next(i for i, t in enumerate(T, start=1) if t >= 4000) == 20
    G = lab12.token_dau_vao(300, 50, 150, 20, giu_luot=3)
    assert G[:5] == [350, 550, 750, 950, 950]
    assert sum(G) == 17800


def test_token_dau_vao_cau_hoi2():
    T = lab12.token_dau_vao(400, 60, 140, 15)
    assert T[-1] == 3260 and sum(T) == 27900
    assert sum(lab12.token_dau_vao(400, 60, 140, 15, giu_luot=2)) == 12300
    assert lab12.token_dau_vao(400, 60, 140, 3, giu_luot=0) == [460, 460, 460]


def test_token_dau_vao_tham_so_sai():
    for args in ((300, 50, 150, 0), (-1, 50, 150, 5), (300, 50, 150, 2.5)):
        with pytest.raises(ValueError):
            lab12.token_dau_vao(*args)
    with pytest.raises(ValueError):
        lab12.token_dau_vao(300, 50, 150, 5, giu_luot=-1)


def _ls_vi_du1c():
    return [SystemMessage("Bạn là trợ lý quy định nội bộ."),
            HumanMessage("Tôi tên là Lan."), AIMessage("Chào Lan!"),
            HumanMessage("Phụ cấp lưu trú bao nhiêu?"), AIMessage("200.000 đồng mỗi ngày [1]."),
            HumanMessage("Còn tiền phòng?"), AIMessage("Tối đa 1.000.000 đồng mỗi đêm [1]."),
            HumanMessage("Nộp hồ sơ trong bao lâu?")]


def _gon(ds):
    return [(type(m).__name__, m.content) for m in ds]


def test_cat_lich_su_vi_du1c():
    ls = _ls_vi_du1c()
    assert _gon(lab12.cat_lich_su(ls, 4)) == [
        ("SystemMessage", "Bạn là trợ lý quy định nội bộ."),
        ("HumanMessage", "Còn tiền phòng?"),
        ("AIMessage", "Tối đa 1.000.000 đồng mỗi đêm [1]."),
        ("HumanMessage", "Nộp hồ sơ trong bao lâu?")]
    assert len(lab12.cat_lich_su(ls, 100)) == 8
    assert _gon(lab12.cat_lich_su(ls, 1)) == [("SystemMessage", "Bạn là trợ lý quy định nội bộ.")]


def test_cat_lich_su_bat_dau_bang_human_va_khong_sua_dau_vao():
    ls = _ls_vi_du1c()[:-1]                     # kết thúc bằng AIMessage
    goc = _gon(ls)
    # ngân sách 4: system 1 + hậu tố dài nhất 3 tin, tin đầu của hậu tố là AIMessage -> bỏ tin đó
    assert _gon(lab12.cat_lich_su(ls, 4)) == [
        ("SystemMessage", "Bạn là trợ lý quy định nội bộ."),
        ("HumanMessage", "Còn tiền phòng?"), ("AIMessage", "Tối đa 1.000.000 đồng mỗi đêm [1].")]
    assert _gon(lab12.cat_lich_su(ls, 2)) == [("SystemMessage", "Bạn là trợ lý quy định nội bộ.")]
    assert _gon(ls) == goc and len(ls) == 7


def test_cat_lich_su_theo_ngan_sach_token():
    ls = [SystemMessage("SSSS"), HumanMessage("h1"), AIMessage("aaaaaaaaaa"),
          HumanMessage("h2"), AIMessage("a2"), HumanMessage("hhhhhhh3")]
    dem = lambda m: len(m.content)
    assert [m.content for m in lab12.cat_lich_su(ls, 16, dem)] == ["SSSS", "h2", "a2", "hhhhhhh3"]
    assert [m.content for m in lab12.cat_lich_su(ls, 15, dem)] == ["SSSS", "hhhhhhh3"]
    assert [m.content for m in lab12.cat_lich_su(ls, 11, dem)] == ["SSSS"]
    assert [m.content for m in lab12.cat_lich_su(ls, 26, dem)] == ["SSSS", "h2", "a2", "hhhhhhh3"]
    assert [m.content for m in lab12.cat_lich_su(ls, 28, dem)] == ["SSSS", "h1", "aaaaaaaaaa", "h2", "a2", "hhhhhhh3"]


def test_cat_lich_su_khong_co_system_va_tham_so_sai():
    ls = _ls_vi_du1c()[1:]
    assert _gon(lab12.cat_lich_su(ls, 3)) == [
        ("HumanMessage", "Còn tiền phòng?"), ("AIMessage", "Tối đa 1.000.000 đồng mỗi đêm [1]."),
        ("HumanMessage", "Nộp hồ sơ trong bao lâu?")]
    assert lab12.cat_lich_su([], 5) == []
    with pytest.raises(ValueError):
        lab12.cat_lich_su(_ls_vi_du1c(), 0)                  # nhỏ hơn token của system prompt
    with pytest.raises(ValueError):
        lab12.cat_lich_su(ls, -1)


def test_tro_ly_co_bo_nho_tach_theo_thread():
    tl = lab12.tao_tro_ly(MoHinhNhoTen())
    assert lab12.hoi(tl, "Xin chào, tôi tên là Lan.", "sv-01") == "Chào Lan! (đã thấy 1 tin nhắn)"
    assert lab12.hoi(tl, "Bạn còn nhớ tên tôi không?", "sv-01") == "Chào Lan! (đã thấy 3 tin nhắn)"
    assert lab12.hoi(tl, "Bạn còn nhớ tên tôi không?", "sv-02") == "Tôi chưa biết tên bạn. (đã thấy 1 tin nhắn)"
    assert lab12.hoi(tl, "Cảm ơn bạn.", "sv-01") == "Chào Lan! (đã thấy 5 tin nhắn)"


def test_tro_ly_khong_bo_nho_va_system_prompt():
    tl = lab12.tao_tro_ly(MoHinhNhoTen(), co_bo_nho=False)
    lab12.hoi(tl, "Tôi tên là Lan.", "sv-01")
    assert lab12.hoi(tl, "Bạn còn nhớ tên tôi không?", "sv-01") == "Tôi chưa biết tên bạn. (đã thấy 1 tin nhắn)"
    tl = lab12.tao_tro_ly(MoHinhNhoTen(), system_prompt="Bạn là trợ lý quy định nội bộ.")
    assert lab12.hoi(tl, "Tôi tên là Lan.", "a") == "Chào Lan! (đã thấy 2 tin nhắn)"
    assert lab12.hoi(tl, "Nhớ không?", "a") == "Chào Lan! (đã thấy 4 tin nhắn)"


def test_lich_su_thread():
    tl = lab12.tao_tro_ly(MoHinhNhoTen())
    lab12.hoi(tl, "Tôi tên là Lan.", "sv-01")
    lab12.hoi(tl, "Bạn còn nhớ không?", "sv-01")
    ls = lab12.lich_su_thread(tl, "sv-01")
    assert [type(m).__name__ for m in ls] == ["HumanMessage", "AIMessage", "HumanMessage", "AIMessage"]
    assert ls[0].content == "Tôi tên là Lan." and ls[3].content == "Chào Lan! (đã thấy 3 tin nhắn)"
    assert lab12.lich_su_thread(tl, "chua-co") == []
    for sai in ("", "   "):
        with pytest.raises(ValueError):
            lab12.hoi(tl, "x", sai)
        with pytest.raises(ValueError):
            lab12.lich_su_thread(tl, sai)


# =========================================================================
# Nhiệm vụ 4 — Yêu cầu Gemini đa phương thức (9 test)
# =========================================================================
def test_loai_tep():
    for m in ("image/png", "image/jpeg", "image/webp", "image/heic", "image/heif", "IMAGE/JPEG"):
        assert lab12.loai_tep(m) == "anh"
    assert lab12.loai_tep("application/pdf") == "pdf"
    for m in ("audio/wav", "audio/mp3", "audio/aiff", "audio/aac", "audio/ogg", "audio/flac", "audio/mpeg",
              "audio/m4a", "audio/l16", "audio/opus", "audio/alaw", "audio/mulaw", "audio/webm"):
        assert lab12.loai_tep(m) == "am_thanh"
    for m in ("image/gif", "video/mp4", "text/plain", "audio/midi", ""):
        with pytest.raises(ValueError):
            lab12.loai_tep(m)


def test_tep_dinh_kem_kiem_truong_theo_loai():
    T = lab12.TepDinhKem
    T(ten="a.jpg", mime_type="image/jpeg", so_byte=10, rong=10, cao=10)
    T(ten="a.pdf", mime_type="application/pdf", so_byte=10, so_trang=3, cach_gui="files_api")
    T(ten="a.mp3", mime_type="audio/mp3", so_byte=10, thoi_luong_giay=1.5)
    for kw in (dict(ten="a.jpg", mime_type="image/jpeg", so_byte=10, rong=10),
               dict(ten="a.pdf", mime_type="application/pdf", so_byte=10),
               dict(ten="a.mp3", mime_type="audio/mp3", so_byte=10),
               dict(ten="a.gif", mime_type="image/gif", so_byte=10, rong=1, cao=1),
               dict(ten="a.jpg", mime_type="image/jpeg", so_byte=-1, rong=1, cao=1)):
        with pytest.raises(ValueError):
            T(**kw)


def test_uoc_luong_token_anh_vi_du2():
    f = lab12.uoc_luong_token_anh
    assert f(300, 200) == 258
    assert f(960, 540) == 1548                 # c = 360, 3 x 2 ô
    assert f(1920, 1080) == 1548
    assert f(1280, 720) == 1548                # câu hỏi ôn tập 3
    assert f(384, 384) == 258
    assert f(385, 384) == 1032                 # c = 256, 2 x 2 ô
    assert f(300, 500) == 1548                 # một chiều > 384 là đủ để chia ô: c = 200, 2 x 3 ô
    assert f(1000, 400) == 2064                # c = 266, 4 x 2 ô
    for sai in ((0, 10), (10, -1)):
        with pytest.raises(ValueError):
            f(*sai)


def test_uoc_luong_token_pdf_va_am_thanh():
    T = lab12.TepDinhKem
    assert lab12.uoc_luong_token(T(ten="q.pdf", mime_type="application/pdf", so_byte=1, so_trang=12)) == 3096
    assert lab12.uoc_luong_token(T(ten="q.pdf", mime_type="application/pdf", so_byte=1, so_trang=30)) == 7740
    assert lab12.uoc_luong_token(T(ten="h.mp3", mime_type="audio/mp3", so_byte=1, thoi_luong_giay=150)) == 4800
    assert lab12.uoc_luong_token(T(ten="h.mp3", mime_type="audio/mp3", so_byte=1, thoi_luong_giay=240)) == 7680
    assert lab12.uoc_luong_token(T(ten="h.wav", mime_type="audio/wav", so_byte=1, thoi_luong_giay=2.5)) == 96
    assert lab12.uoc_luong_token(T(ten="a.png", mime_type="image/png", so_byte=1, rong=960, cao=540)) == 1548


def _anh(ten, so_byte, cach="inline"):
    return lab12.TepDinhKem(ten=ten, mime_type="image/png", so_byte=so_byte, rong=100, cao=100, cach_gui=cach)


def _yc(tep, prompt="abc", si=""):
    return lab12.YeuCauGemini(model="m", prompt=prompt, system_instruction=si, tep=tep)


def test_kiem_tra_gioi_han_inline_20mb():
    assert lab12.kiem_tra_gioi_han(_yc([_anh("a", 20 * MB - 3)])) == []           # đúng bằng 20 MB
    assert lab12.kiem_tra_gioi_han(_yc([_anh("a", 20 * MB - 2)])) == ["VUOT_20MB_INLINE"]
    assert lab12.kiem_tra_gioi_han(_yc([_anh("a", 20 * MB - 2, "files_api")])) == []
    # byte UTF-8 của prompt và system instruction cũng tính ("đ" = 2 byte)
    assert lab12.kiem_tra_gioi_han(_yc([_anh("a", 20 * MB - 3)], prompt="đ", si="xy")) == ["VUOT_20MB_INLINE"]
    assert lab12.kiem_tra_gioi_han(_yc([_anh("a", 10 * MB), _anh("b", 10 * MB)], prompt="x")) == ["VUOT_20MB_INLINE"]
    am = lab12.TepDinhKem(ten="h.mp3", mime_type="audio/mp3", so_byte=15 * MB, thoi_luong_giay=60)
    assert lab12.kiem_tra_gioi_han(_yc([am, _anh("a", 6 * MB)])) == ["VUOT_20MB_INLINE"]


def test_kiem_tra_gioi_han_pdf():
    def pdf(so_byte, trang, cach="inline"):
        return lab12.TepDinhKem(ten="q.pdf", mime_type="application/pdf", so_byte=so_byte, so_trang=trang, cach_gui=cach)
    assert lab12.kiem_tra_gioi_han(_yc([pdf(50 * MB, 1000)])) == []        # PDF nhúng không tính vào 20 MB
    assert lab12.kiem_tra_gioi_han(_yc([pdf(50 * MB + 1, 10)])) == ["PDF_VUOT_50MB"]
    assert lab12.kiem_tra_gioi_han(_yc([pdf(50 * MB + 1, 10, "files_api")])) == ["PDF_VUOT_50MB"]
    assert lab12.kiem_tra_gioi_han(_yc([pdf(1, 1001, "files_api")])) == ["PDF_VUOT_1000_TRANG"]
    assert lab12.kiem_tra_gioi_han(_yc([pdf(60 * MB, 1), pdf(70 * MB, 2)])) == ["PDF_VUOT_50MB"]


def test_kiem_tra_gioi_han_so_anh_am_thanh_va_thu_tu_ma():
    nho = [_anh(f"a{i}", 1, "files_api") for i in range(3600)]
    assert lab12.kiem_tra_gioi_han(_yc(nho)) == []
    assert lab12.kiem_tra_gioi_han(_yc(nho + [_anh("z", 1, "files_api")])) == ["VUOT_3600_ANH"]

    def am(giay):
        return lab12.TepDinhKem(ten="h.mp3", mime_type="audio/mp3", so_byte=1, thoi_luong_giay=giay, cach_gui="files_api")
    assert lab12.kiem_tra_gioi_han(_yc([am(17100), am(17100)])) == []            # đúng 9,5 giờ
    assert lab12.kiem_tra_gioi_han(_yc([am(17100), am(17100.5)])) == ["AM_THANH_VUOT_9_5_GIO"]
    pdf = lab12.TepDinhKem(ten="q.pdf", mime_type="application/pdf", so_byte=51 * MB, so_trang=2000)
    tat_ca = _yc([am(40000), pdf, _anh("x", 21 * MB)] + nho)
    assert lab12.kiem_tra_gioi_han(tat_ca) == ["VUOT_20MB_INLINE", "PDF_VUOT_50MB", "PDF_VUOT_1000_TRANG",
                                               "VUOT_3600_ANH", "AM_THANH_VUOT_9_5_GIO"]


def test_xay_yeu_cau_cau_truc_va_thu_tu():
    anh = lab12.TepDinhKem(ten="hoa_don.jpg", mime_type="IMAGE/JPEG", so_byte=200_000, rong=960, cao=540)
    am = lab12.TepDinhKem(ten="hop.mp3", mime_type="audio/mp3", so_byte=30 * MB, thoi_luong_giay=150,
                          cach_gui="files_api")
    yc = lab12.YeuCauGemini(model="gemini-x", prompt="Trích tổng tiền.", system_instruction="Trả lời ngắn.",
                            tep=[anh, am])
    assert lab12.xay_yeu_cau(yc) == {
        "model": "gemini-x",
        "system_instruction": "Trả lời ngắn.",
        "contents": [{"loai": "tep", "ten": "hoa_don.jpg", "mime_type": "image/jpeg", "cach_gui": "inline"},
                     {"loai": "tep", "ten": "hop.mp3", "mime_type": "audio/mp3", "cach_gui": "files_api"},
                     {"loai": "van_ban", "text": "Trích tổng tiền."}],
        "token_tep": 1548 + 4800}
    chi_van_ban = lab12.xay_yeu_cau(lab12.YeuCauGemini(model="m", prompt="Xin chào"))
    assert chi_van_ban == {"model": "m", "system_instruction": "",
                           "contents": [{"loai": "van_ban", "text": "Xin chào"}], "token_tep": 0}


def test_xay_yeu_cau_vuot_gioi_han_nem_loi():
    yc = _yc([_anh("a", 21 * MB)])
    with pytest.raises(ValueError, match="VUOT_20MB_INLINE"):
        lab12.xay_yeu_cau(yc)
    assert yc.tep[0].cach_gui == "inline"                   # không sửa đầu vào
