"""Công cụ hỗ trợ chấm C8 (KHÔNG phát cho sinh viên).

    python giang-vien/kiem_tra_an.py <bai_nop.ipynb> <A|B>        # chạy từ thư mục A2/

Việc làm:
 1. Chạy các ô mã của bài nộp trong thư mục mã đề tương ứng (ô lỗi được bỏ qua, như chay_notebook.py --cho-phep-loi).
 2. Gọi `kiem_tra` của sinh viên trên 10 chuỗi đầu ra soạn sẵn (mỗi tầng lỗi ít nhất 2 chuỗi) và so tầng trả về.
 3. Gọi `chay_chuoi` của sinh viên trên 3 dữ liệu ẨN (không có trong đề, ở noi_dung.py → tin_an) và so với kết quả
    của lời giải tham chiếu. Mục đích: phát hiện mã "viết cứng" theo 5 dữ liệu của đề.
Kết quả chỉ để giảng viên tham khảo khi cho điểm theo rubric.md (mục C8); không tự quy ra điểm.
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from noi_dung import MA_DE  # noqa: E402

CA_KIEM_TRA = {
    "A": [
        ('```json\n{"ma_don": "DH0001", "loai_yeu_cau": "doi_hang", "so_tien": 1000, "can_goi_lai": false}\n```', 1),
        ('{"ma_don": "DH0001", "loai_yeu_cau": "doi_hang", "so_tien": 1000, "can_goi_lai": false', 1),
        ('{"ma_don": "DH0001", "loai_yeu_cau": "doi_hang", "so_tien": 1000}', 2),
        ('{"ma_don": "DH0001", "loai_yeu_cau": "doi_hang", "so_tien": "1000", "can_goi_lai": false}', 2),
        ('{"ma_don": "DH0001", "loai_yeu_cau": "doi", "so_tien": 1000, "can_goi_lai": false}', 2),
        ('{"ma_don": "DH0001", "loai_yeu_cau": "khac", "so_tien": 0, "can_goi_lai": true, "ghi_chu": "x"}', 2),
        ('{"ma_don": "DH12", "loai_yeu_cau": "tra_hang", "so_tien": 1000, "can_goi_lai": false}', 3),
        ('{"ma_don": "DH0002", "loai_yeu_cau": "tra_hang", "so_tien": -5, "can_goi_lai": false}', 3),
        ('{"ma_don": "DH0003", "loai_yeu_cau": "tra_hang", "so_tien": 2000000, "can_goi_lai": false}', 3),
        ('{"ma_don": "DH0004", "loai_yeu_cau": "huy_don", "so_tien": 2000000, "can_goi_lai": true}', None),
    ],
    "B": [
        ('```json\n{"ma_may": "MB0001", "loai_su_co": "ro_ri", "muc_do": 1, "can_dung_may": false}\n```', 1),
        ('{"ma_may": "MB0001", "loai_su_co": "ro_ri", "muc_do": 1, "can_dung_may": false', 1),
        ('{"ma_may": "MB0001", "loai_su_co": "ro_ri", "muc_do": 1}', 2),
        ('{"ma_may": "MB0001", "loai_su_co": "ro_ri", "muc_do": "1", "can_dung_may": false}', 2),
        ('{"ma_may": "MB0001", "loai_su_co": "chay_no", "muc_do": 1, "can_dung_may": false}', 2),
        ('{"ma_may": "MB0001", "loai_su_co": "khac", "muc_do": 1, "can_dung_may": false, "ghi_chu": "x"}', 2),
        ('{"ma_may": "M001", "loai_su_co": "ro_ri", "muc_do": 1, "can_dung_may": false}', 3),
        ('{"ma_may": "MB0002", "loai_su_co": "ro_ri", "muc_do": 5, "can_dung_may": true}', 3),
        ('{"ma_may": "MB0003", "loai_su_co": "qua_nhiet", "muc_do": 3, "can_dung_may": false}', 3),
        ('{"ma_may": "MB0004", "loai_su_co": "mat_dien", "muc_do": 2, "can_dung_may": true}', None),
    ],
}
# Kết quả của lời giải tham chiếu trên dữ liệu ẩn: (hop_le, so_lan_buoc2, tang_loi_lan_1, chuyen_nguoi)
KY_VONG_AN = {
    "A": [(True, 2, 1, False), (False, 3, 3, True), (True, 2, 2, False)],
    "B": [(True, 2, 1, False), (False, 3, 3, True), (True, 2, 2, False)],
}


def chay_bai(nb_path: Path, cwd: Path) -> dict:
    nb = json.loads(nb_path.read_text(encoding="utf-8"))
    os.chdir(cwd)
    sys.path.insert(0, str(cwd))
    ns: dict = {"__name__": "__main__"}
    for i, cell in enumerate(nb["cells"]):
        if cell["cell_type"] != "code":
            continue
        src = cell["source"] if isinstance(cell["source"], str) else "".join(cell["source"])
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                exec(compile(src, f"<ô {i}>", "exec"), ns)
        except Exception as e:  # noqa: BLE001
            print(f"(ô {i} lỗi khi chạy bài nộp: {type(e).__name__}: {e})")
    return ns


def main() -> int:
    if len(sys.argv) != 3 or sys.argv[2] not in ("A", "B"):
        print(__doc__)
        return 2
    nb_path, ma = Path(sys.argv[1]).resolve(), sys.argv[2]
    ns = chay_bai(nb_path, GOC / "phat-cho-sinh-vien" / f"ma-de-{ma}")
    ok_kt = 0
    print("== kiem_tra trên 10 chuỗi soạn sẵn (tầng mong đợi -> tầng của bài nộp)")
    for text, tang in CA_KIEM_TRA[ma]:
        try:
            kq = ns["kiem_tra"](text)
            t = kq[1]
        except Exception as e:  # noqa: BLE001
            t = f"lỗi {type(e).__name__}"
        dung = t == tang
        ok_kt += dung
        print(f"  {'ĐÚNG' if dung else 'SAI '}  mong đợi {tang}, nhận {t}  | {text[:60]!r}")
    print(f"  => {ok_kt}/10")
    ok_an = 0
    print("== chay_chuoi trên 3 dữ liệu ẩn (hop_le, so_lan_buoc2, tang_loi_lan_1, chuyen_nguoi)")
    for van_ban, ky_vong in zip(MA_DE[ma]["tin_an"], KY_VONG_AN[ma]):
        try:
            r = ns["chay_chuoi"](van_ban)
            nhan = (bool(r["hop_le"]), int(r["so_lan_buoc2"]),
                    None if r["tang_loi_lan_1"] is None else int(r["tang_loi_lan_1"]), bool(r["chuyen_nguoi"]))
        except Exception as e:  # noqa: BLE001
            nhan = f"lỗi {type(e).__name__}: {e}"
        dung = nhan == ky_vong
        ok_an += dung
        print(f"  {'ĐÚNG' if dung else 'SAI '}  mong đợi {ky_vong}, nhận {nhan}  | {van_ban}")
    print(f"  => {ok_an}/3")
    return 0


if __name__ == "__main__":
    sys.exit(main())
