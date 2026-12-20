"""Kiểm tra một máy thi A2 TRƯỚC giờ thi (kỹ thuật viên/giảng viên chạy, không phát cho sinh viên).

    python kiem_tra_may.py <thư_mục_bài_thi_trên_máy> [--bo-qua-mang]

<thư_mục_bài_thi_trên_máy> là thư mục đã chép `ma-de-A` hoặc `ma-de-B` (gồm A2_khung.ipynb, tệp CSV, mock_llm.py).
Kiểm: (1) nhập được numpy, pandas, scikit-learn và in phiên bản; (2) tệp đủ và đúng mã băm SHA-256;
(3) mock_llm chạy, trả lời xác định; (4) máy KHÔNG ra được Internet (thử mở kết nối TCP 3 giây tới 2 địa chỉ
công cộng; kết nối được nghĩa là CHƯA ngắt mạng). Dùng --bo-qua-mang khi thử trên máy biên soạn.
Thoát mã 0 khi mọi mục đạt.
"""
from __future__ import annotations

import hashlib
import importlib
import socket
import sys
from pathlib import Path

BAM = {  # SHA-256 của tệp dữ liệu do giang-vien/sinh_du_lieu.py sinh ra (seed cố định)
    "don_hang.csv": "02621e3d4d4f609d0ad2253d5aa7d1de9dba3e8b351d9f9f8932b3393b219764",
    "may_bom.csv": "3308180bbe5d3cc58eda1693b6aa513b82f74d208423f901fb682ab6118aa799",
}


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    d = Path(sys.argv[1]).resolve()
    loi = []
    for ten in ("numpy", "pandas", "sklearn"):
        try:
            m = importlib.import_module(ten)
            print(f"[OK] {ten} {m.__version__}")
        except Exception as e:  # noqa: BLE001
            loi.append(f"không nhập được {ten}: {e}")
    csv = [p for p in d.glob("*.csv")]
    for f in ("A2_khung.ipynb", "mock_llm.py"):
        if not (d / f).exists():
            loi.append(f"thiếu {f}")
    if len(csv) != 1 or csv[0].name not in BAM:
        loi.append(f"thư mục phải có đúng một tệp dữ liệu {sorted(BAM)}; thấy {[p.name for p in csv]}")
    else:
        h = hashlib.sha256(csv[0].read_bytes()).hexdigest()
        if h == BAM[csv[0].name]:
            print(f"[OK] {csv[0].name} đúng mã băm")
        else:
            loi.append(f"{csv[0].name} sai mã băm ({h[:12]}...)")
    sys.path.insert(0, str(d))
    try:
        ml = importlib.import_module("mock_llm")
        p = "NHIEM_VU: XUAT_JSON\n<ghi_chu>khan: khong</ghi_chu>"
        if ml.mock_llm(p) == ml.mock_llm(p):
            print("[OK] mock_llm chạy và trả lời xác định")
        else:
            loi.append("mock_llm trả lời không xác định")
    except Exception as e:  # noqa: BLE001
        loi.append(f"mock_llm lỗi: {e}")
    if "--bo-qua-mang" not in sys.argv:
        for host in (("1.1.1.1", 443), ("8.8.8.8", 53)):
            try:
                socket.create_connection(host, timeout=3).close()
                loi.append(f"máy VẪN kết nối được {host[0]}:{host[1]} — chưa ngắt mạng")
            except OSError:
                print(f"[OK] không kết nối được {host[0]}:{host[1]}")
    for x in loi:
        print("[LỖI]", x)
    print("=> ĐẠT" if not loi else f"=> CHƯA ĐẠT ({len(loi)} lỗi)")
    return 0 if not loi else 1


if __name__ == "__main__":
    sys.exit(main())
