"""chay_kich_ban.py — chạy 6 ca trong du_lieu/kich_ban_quy_dao.json bằng các hàm CỦA BẠN
(server_cskh.py + lab13.py) và in số liệu cho báo cáo câu 1–4. CHO SẴN, không chấm.

Chạy từ thư mục chứa tệp này:  python chay_kich_ban.py
"""
import asyncio
import json
from pathlib import Path

from mcp import Client

import lab13
import server_cskh as sv
from mo_hinh_gia import MoHinhKichBan, tu_json

DL = Path(__file__).resolve().parent.parent / "du_lieu"
BO_CA = json.loads((DL / "kich_ban_quy_dao.json").read_text(encoding="utf-8"))["ca"]
EVALS = json.loads((DL / "evals_handoff.json").read_text(encoding="utf-8"))


async def chay_ca(ca, **kw):
    sv.dat_lai()
    async with Client(sv.mcp) as c:
        tools = await lab13.nap_tool_mcp(c)
        kq = await lab13.chay_agent(MoHinhKichBan(responses=tu_json(ca["phan_hoi"])), tools,
                                    ca["cau_hoi"], **kw)
    return kq, len(sv.PHIEU)


async def main():
    print("Câu 1 — quỹ đạo của 6 ca (S = strict, U = unordered, Sub = subset, Sup = superset)")
    for ca in BO_CA:
        kq, so_phieu = await chay_ca(ca)
        tk = lab13.thong_ke_quy_dao(kq["messages"])
        khop = {m: lab13.khop_quy_dao(tk["quy_dao"], ca["tham_chieu"], m) for m in lab13.CHE_DO}
        print(f"{ca['id']:22} quỹ đạo={tk['quy_dao']} lỗi={tk['so_loi']} N_LLM={tk['so_luot_llm']} "
              f"phiếu={so_phieu} | S={khop['strict']} U={khop['unordered']} Sub={khop['subset']} "
              f"Sup={khop['superset']} | chế độ của ca ({ca['che_do']}) -> {khop[ca['che_do']]}")
    print("\nCâu 3 — ca tu_y_tao_phieu khi tao_phieu_ho_tro cần xác nhận và người dùng từ chối")
    ca = next(x for x in BO_CA if x["id"] == "tu_y_tao_phieu")
    kq, so_phieu = await chay_ca(ca, can_xac_nhan={"tao_phieu_ho_tro"}, xac_nhan=lambda ten, args: False)
    for m in kq["messages"]:
        print(f"  {type(m).__name__:12}", str(m.content)[:90].replace("\n", " "))
    print("  số phiếu:", so_phieu)
    print("\nCâu 4 — bảng ngưỡng trên du_lieu/evals_handoff.json (C_h = 1)")
    b5 = lab13.bang_nguong(EVALS["c"], EVALS["dung"], 1, 5)
    b2 = lab13.bang_nguong(EVALS["c"], EVALS["dung"], 1, 2)
    for r5, r2 in zip(b5, b2):
        print(f"  τ trong ({r5['khoang'][0]:.2f}; {r5['khoang'][1]:.2f}]  N_h={r5['n_h']:2} N_e={r5['n_e']} "
              f"CP(C_e=5)={r5['cp']:g}  CP(C_e=2)={r2['cp']:g}")
    for c_e, mc in [(5, None), (2, None), (5, 4)]:
        print(f"  chon_nguong(C_e={c_e}, max_chuyen={mc}) ->", lab13.chon_nguong(EVALS["c"], EVALS["dung"], 1, c_e, mc))


if __name__ == "__main__":
    asyncio.run(main())
