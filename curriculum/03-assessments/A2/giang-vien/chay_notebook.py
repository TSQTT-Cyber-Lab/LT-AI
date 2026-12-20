"""Chạy lần lượt các ô mã của một notebook (không cần jupyter) và in đầu ra của từng ô.

    python giang-vien/chay_notebook.py <notebook.ipynb> <thư_mục_làm_việc> [--cho-phep-loi]

Dùng để: (1) chạy notebook lời giải tham chiếu, lấy số liệu thật cho đáp án;
(2) kiểm notebook khung: các ô [CHO SẴN] phải chạy được trên máy thi;
(3) giảng viên chạy bài nộp của sinh viên khi chấm (tương đương Restart & Run All).
Với --cho-phep-loi, ô lỗi được báo và chạy tiếp các ô sau; mặc định dừng ở ô lỗi đầu tiên.
Biểu thức ở dòng cuối của ô (ví dụ `df.head()`) không được in, giống chạy script.
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import sys
import traceback
from pathlib import Path


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    nb_path = Path(sys.argv[1]).resolve()
    cwd = Path(sys.argv[2]).resolve()
    cho_phep_loi = "--cho-phep-loi" in sys.argv
    nb = json.loads(nb_path.read_text(encoding="utf-8"))
    os.chdir(cwd)
    sys.path.insert(0, str(cwd))
    ns: dict = {"__name__": "__main__"}
    so_loi = 0
    for i, cell in enumerate(nb["cells"]):
        if cell["cell_type"] != "code":
            continue
        src = cell["source"] if isinstance(cell["source"], str) else "".join(cell["source"])
        dau = src.strip().splitlines()[0] if src.strip() else ""
        print(f"----- ô {i}: {dau[:70]}")
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                exec(compile(src, f"<ô {i}>", "exec"), ns)
            print(buf.getvalue(), end="")
        except Exception as e:  # noqa: BLE001
            print(buf.getvalue(), end="")
            so_loi += 1
            print(f"!!! LỖI ở ô {i}: {type(e).__name__}: {e}")
            if not cho_phep_loi:
                traceback.print_exc()
                return 1
    print(f"===== Xong: {so_loi} ô lỗi")
    return 0 if so_loi == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
