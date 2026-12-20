"""Bộ test BẮT BUỘC của LAB-13 (nhiệm vụ 1–3). Chạy ngoại tuyến, không cần mạng hay khoá API.

- MCP server được kiểm qua client TRONG BỘ NHỚ của SDK: `async with Client(server)` (mcp 2.x) —
  đi qua đúng đường tools/list, tools/call của SDK, không mở cổng mạng.
- Mô hình là `MoHinhKichBan` (mo_hinh_gia.py, cho sẵn): trả lời soạn sẵn, tất định.
- Test của mỗi hàm dùng dữ liệu/tool tham chiếu dựng ngay trong test, để hàm nào sai thì chủ yếu
  test của hàm đó trượt (riêng test "đầu cuối" ghép nhiều phần, có ghi rõ).
"""
import asyncio
import json
import re
from pathlib import Path
from typing import Literal, Optional

import pytest
from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from mcp import Client, MCPError
from mcp.server import MCPServer

import lab13
import server_cskh as sv
from mo_hinh_gia import MoHinhKichBan, tu_json

LAB = Path(__file__).resolve().parent.parent
KICH_BAN = {ca["id"]: ca for ca in json.loads(
    (LAB / "du_lieu" / "kich_ban_quy_dao.json").read_text(encoding="utf-8"))["ca"]}
TEN_MCP = re.compile(r"^[A-Za-z0-9_.-]{1,128}$")       # quy tắc tên tool của đặc tả MCP [W121]


def chay(coro):
    return asyncio.run(coro)


@pytest.fixture(autouse=True)
def bang_phieu_sach():
    sv.dat_lai()
    yield
    sv.dat_lai()


async def _liet_ke():
    async with Client(sv.mcp) as c:
        return {t.name: t for t in (await c.list_tools()).tools}


async def _goi(ten, args):
    async with Client(sv.mcp) as c:
        return await c.call_tool(ten, args)


def _text(r):
    return "\n".join(x.text for x in r.content if x.type == "text")


# =========================================================================
# Nhiệm vụ 1 — Tool có schema: MCP server và khai báo hàm (13 test)
# =========================================================================
def test_server_liet_ke_du_ba_tool_ten_hop_le():
    tools = chay(_liet_ke())
    assert set(tools) == {"tra_cuu_don_hang", "tao_phieu_ho_tro", "kiem_tra_doi_tra"}
    assert all(TEN_MCP.fullmatch(t) for t in tools)


def test_kiem_tra_doi_tra_input_schema_co_mo_ta_enum_required():
    s = chay(_liet_ke())["kiem_tra_doi_tra"].input_schema
    assert set(s["properties"]) == {"ma_don", "ly_do"}
    assert all(s["properties"][k].get("description", "").strip() for k in ("ma_don", "ly_do"))
    assert s["properties"]["ma_don"]["type"] == "string"
    assert sorted(s["properties"]["ly_do"]["enum"]) == ["doi_y", "giao_sai", "loi_san_pham"]
    assert sorted(s["required"]) == ["ly_do", "ma_don"]


def test_kiem_tra_doi_tra_mo_ta_va_annotations():
    t = chay(_liet_ke())["kiem_tra_doi_tra"]
    assert len((t.description or "").strip()) >= 40
    assert "chỉ đọc" in t.description.lower()                 # nêu rõ đọc hay ghi (mẫu 5 phần)
    assert t.annotations is not None and t.annotations.read_only_hint is True
    assert t.annotations.destructive_hint is not True


def test_kiem_tra_doi_tra_output_schema():
    o = chay(_liet_ke())["kiem_tra_doi_tra"].output_schema
    assert o is not None, "Khai báo kiểu trả về là một BaseModel để SDK sinh outputSchema"
    assert {"ma_don", "duoc_doi_tra", "phi", "han_cuoi"} <= set(o["required"])
    assert o["properties"]["duoc_doi_tra"]["type"] == "boolean"
    assert o["properties"]["phi"]["type"] == "integer"


def test_kiem_tra_doi_tra_goi_dung_tra_structured_content():
    r = chay(_goi("kiem_tra_doi_tra", {"ma_don": "DH1002", "ly_do": "doi_y"}))
    assert r.is_error is False
    assert r.structured_content == {"ma_don": "DH1002", "duoc_doi_tra": True,
                                    "phi": 30000, "han_cuoi": "2026-12-22"}
    assert json.loads(_text(r))["phi"] == 30000             # bản JSON dạng văn bản đi kèm


def test_kiem_tra_doi_tra_chuan_hoa_ma_va_phi_theo_ly_do():
    for ly_do in ("loi_san_pham", "giao_sai"):
        r = chay(_goi("kiem_tra_doi_tra", {"ma_don": "  dh1002 ", "ly_do": ly_do}))
        assert r.is_error is False
        assert r.structured_content["ma_don"] == "DH1002"
        assert r.structured_content["phi"] == 0


def test_kiem_tra_doi_tra_han_cuoi_va_bien():
    r = chay(_goi("kiem_tra_doi_tra", {"ma_don": "DH1005", "ly_do": "doi_y"}))   # giao 11/12, hạn = hôm nay
    assert r.structured_content["duoc_doi_tra"] is True
    assert r.structured_content["han_cuoi"] == "2026-12-18"
    r = chay(_goi("kiem_tra_doi_tra", {"ma_don": "DH1003", "ly_do": "loi_san_pham"}))  # giao 05/12, quá hạn
    assert r.is_error is False
    assert r.structured_content["duoc_doi_tra"] is False
    assert r.structured_content["han_cuoi"] == "2026-12-12"


def test_kiem_tra_doi_tra_don_khong_ton_tai_dung_tool_error():
    r = chay(_goi("kiem_tra_doi_tra", {"ma_don": "DH9999", "ly_do": "doi_y"}))
    t = _text(r)
    assert r.is_error is True
    assert "Unknown tool" not in t
    assert "Không tìm thấy" in t and "DH9999" in t         # thông điệp của ToolError đến được mô hình


def test_kiem_tra_doi_tra_don_chua_giao_dung_tool_error():
    for ma, trang_thai in [("DH1001", "đang giao"), ("DH1004", "đã huỷ")]:
        r = chay(_goi("kiem_tra_doi_tra", {"ma_don": ma, "ly_do": "doi_y"}))
        t = _text(r)
        assert r.is_error is True
        assert "Unknown tool" not in t
        assert ma in t and trang_thai in t


def test_kiem_tra_doi_tra_doi_so_sai_bi_chan_truoc_khi_chay():
    r = chay(_goi("kiem_tra_doi_tra", {"ma_don": "DH1002", "ly_do": "gap"}))
    assert r.is_error is True and "validation" in _text(r)
    r = chay(_goi("kiem_tra_doi_tra", {"ma_don": "DH1002"}))
    assert r.is_error is True and "validation" in _text(r)
    assert sv.PHIEU == []


def test_tham_so_doi_tra_schema_pydantic():
    s = lab13.ThamSoDoiTra.model_json_schema()
    assert set(s["properties"]) == {"ma_don", "ly_do"}
    assert all(s["properties"][k].get("description", "").strip() for k in ("ma_don", "ly_do"))
    assert sorted(s["properties"]["ly_do"]["enum"]) == ["doi_y", "giao_sai", "loi_san_pham"]
    assert sorted(s.get("required", [])) == ["ly_do", "ma_don"]


class _ThamSoThu(BaseModel):
    ma_don: str = Field(description="Mã đơn")
    so_luong: int = Field(description="Số sản phẩm, >= 1")
    muc_do: Literal["thap", "cao"] = Field("thap", description="Mức ưu tiên")


def test_khai_bao_ham_dung_dinh_dang_gemini():
    kb = lab13.khai_bao_ham("tao_yeu_cau", "  Tạo yêu cầu. GHI dữ liệu.  ", _ThamSoThu)
    assert kb == {
        "name": "tao_yeu_cau",
        "description": "Tạo yêu cầu. GHI dữ liệu.",
        "parameters": {
            "type": "object",
            "properties": {
                "ma_don": {"type": "string", "description": "Mã đơn"},
                "so_luong": {"type": "integer", "description": "Số sản phẩm, >= 1"},
                "muc_do": {"type": "string", "description": "Mức ưu tiên", "enum": ["thap", "cao"]},
            },
            "required": ["ma_don", "so_luong"],
        },
    }
    assert lab13.khai_bao_ham("a" * 128, "x", _ThamSoThu)["name"] == "a" * 128
    assert lab13.khai_bao_ham("cskh.tra-cuu_v2", "x", _ThamSoThu)["name"] == "cskh.tra-cuu_v2"


class _ThieuMoTa(BaseModel):
    ma_don: str


class _KieuKhongHoTro(BaseModel):
    ma_don: Optional[str] = Field(None, description="Mã đơn")


def test_khai_bao_ham_tu_choi_dau_vao_sai():
    for ten in ["lookup order", "", "a" * 129, "tra/cuu", "tra_cuu!"]:
        with pytest.raises(ValueError):
            lab13.khai_bao_ham(ten, "Mô tả", _ThamSoThu)
    with pytest.raises(ValueError):
        lab13.khai_bao_ham("tra_cuu", "   ", _ThamSoThu)
    with pytest.raises(ValueError):
        lab13.khai_bao_ham("tra_cuu", "Mô tả", _ThieuMoTa)
    with pytest.raises(ValueError):
        lab13.khai_bao_ham("tra_cuu", "Mô tả", _KieuKhongHoTro)


# =========================================================================
# Nhiệm vụ 2 — Bộ chuyển đổi MCP -> LangChain và vòng lặp agent (12 test)
# =========================================================================
def _server_thu():
    """Server tham chiếu nhỏ, độc lập với server của sinh viên."""
    s = MCPServer("thu", log_level="WARNING")

    @s.tool()
    def nhan_doi(x: int) -> int:
        """Nhân đôi một số nguyên."""
        return 2 * x

    @s.tool()
    def loi_giao_thuc(x: int) -> int:
        """Luôn ném lỗi giao thức."""
        raise MCPError(code=-32602, message="tham so khong hop le o tang giao thuc")

    return s


def test_mcp_sang_langchain_giu_ten_mo_ta_schema_va_doi_ten():
    async def main():
        async with Client(sv.mcp) as c:
            t = {x.name: x for x in (await c.list_tools()).tools}["tra_cuu_don_hang"]
            st = lab13.mcp_sang_langchain(c, t)
            assert st.name == "tra_cuu_don_hang"
            assert st.description == t.description
            assert set(st.args) == {"ma_don"}
            assert st.args["ma_don"]["description"] == t.input_schema["properties"]["ma_don"]["description"]
            st2 = lab13.mcp_sang_langchain(c, t, ten="cskh.tra_cuu_don_hang")
            assert st2.name == "cskh.tra_cuu_don_hang"
            out = await st2.ainvoke({"ma_don": "DH1002"})   # vẫn gọi MCP bằng tên gốc
            assert "đã giao" in out and not out.startswith("LỖI")
    chay(main())


def test_mcp_sang_langchain_ket_qua_va_loi_thuc_thi():
    async def main():
        async with Client(sv.mcp) as c:
            t = {x.name: x for x in (await c.list_tools()).tools}["tra_cuu_don_hang"]
            st = lab13.mcp_sang_langchain(c, t)
            ok = await st.ainvoke({"ma_don": "DH1001"})
            assert json.loads(ok)["trang_thai"] == "đang giao"
            loi = await st.ainvoke({"ma_don": "DH9999"})
            assert loi.startswith("LỖI: ") and "Không tìm thấy đơn DH9999" in loi
    chay(main())


def test_mcp_sang_langchain_loi_giao_thuc_tra_ve_chuoi_loi():
    async def main():
        async with Client(_server_thu()) as c:
            t = {x.name: x for x in (await c.list_tools()).tools}["loi_giao_thuc"]
            out = await lab13.mcp_sang_langchain(c, t).ainvoke({"x": 1})
            assert isinstance(out, str) and out.startswith("LỖI: ")
            assert "tham so khong hop le o tang giao thuc" in out
    chay(main())


def test_nap_tool_mcp_lay_du_tool_va_them_tien_to():
    async def main():
        async with Client(_server_thu()) as c:
            ds = await lab13.nap_tool_mcp(c, tien_to="thu.")
            assert sorted(t.name for t in ds) == ["thu.loi_giao_thuc", "thu.nhan_doi"]
            nd = {t.name: t for t in ds}["thu.nhan_doi"]
            assert (await nd.ainvoke({"x": 21})).strip() == "42"
            ds0 = await lab13.nap_tool_mcp(c)
            assert sorted(t.name for t in ds0) == ["loi_giao_thuc", "nhan_doi"]
    chay(main())


def test_tool_chuyen_doi_chay_duoc_trong_create_agent():
    """Như Ví dụ 4 bài giảng: tool MCP đã chuyển đổi chạy trong vòng lặp của create_agent."""
    kb = KICH_BAN["tra_sai_roi_sua"]

    async def main():
        async with Client(sv.mcp) as c:
            ts = {x.name: x for x in (await c.list_tools()).tools}
            tools = [lab13.mcp_sang_langchain(c, ts[n]) for n in ("tra_cuu_don_hang", "tao_phieu_ho_tro")]
            agent = create_agent(model=MoHinhKichBan(responses=tu_json(kb["phan_hoi"])), tools=tools)
            return await agent.ainvoke({"messages": [{"role": "user", "content": kb["cau_hoi"]}]})
    kq = chay(main())
    tms = [m for m in kq["messages"] if isinstance(m, ToolMessage)]
    assert [m.content.startswith("LỖI") for m in tms] == [True, False, False]
    assert len(sv.PHIEU) == 1 and sv.PHIEU[0]["muc_do"] == "cao"
    assert kq["messages"][-1].content.startswith("Đơn DH1001 đang giao")


# ---- tool cục bộ dùng cho các test vòng lặp (không phụ thuộc MCP)
def _tools_cuc_bo(dem):
    @tool
    def doc(ma: str) -> str:
        """Đọc trạng thái."""
        dem["doc"] += 1
        return f"trạng thái {ma}"

    @tool
    def ghi(ma: str) -> str:
        """Ghi dữ liệu."""
        dem["ghi"] += 1
        return f"đã ghi {ma}"

    @tool
    def hong(ma: str) -> str:
        """Luôn lỗi."""
        raise ValueError("dữ liệu hỏng")

    return [doc, ghi, hong]


def _ai(*calls, content=""):
    return AIMessage(content=content, tool_calls=[{"name": n, "args": a, "id": i} for n, a, i in calls])


def test_chay_agent_luong_co_ban():
    dem = {"doc": 0, "ghi": 0}
    mh = MoHinhKichBan(responses=[_ai(("doc", {"ma": "A"}, "c1")), AIMessage(content="Xong A")])
    kq = chay(lab13.chay_agent(mh, _tools_cuc_bo(dem), "Hỏi A", system_prompt="Bạn là trợ lý."))
    assert kq["dung"] == "xong" and kq["tra_loi"] == "Xong A"
    assert kq["so_luot_llm"] == 2 and kq["quy_dao"] == ["doc"]
    assert [type(m) for m in kq["messages"]] == [SystemMessage, HumanMessage, AIMessage, ToolMessage, AIMessage]
    assert kq["messages"][1].content == "Hỏi A"
    assert kq["messages"][3].content == "trạng thái A" and kq["messages"][3].tool_call_id == "c1"
    assert kq["messages"][3].name == "doc"
    assert dem == {"doc": 1, "ghi": 0}
    assert mh.tool_da_gan and set(mh.tool_da_gan[0]) == {"doc", "ghi", "hong"}
    assert len(mh.tool_da_gan) == 1                                       # bind_tools đúng một lần cho 2 lượt
    kq2 = chay(lab13.chay_agent(MoHinhKichBan(responses=[AIMessage(content="Chào")]),
                                _tools_cuc_bo(dem), "Xin chào"))
    assert [type(m) for m in kq2["messages"]] == [HumanMessage, AIMessage]
    assert kq2["so_luot_llm"] == 1 and kq2["quy_dao"] == []


def test_chay_agent_goi_song_song_tool_message_khop_id_va_thu_tu():
    dem = {"doc": 0, "ghi": 0}
    mh = MoHinhKichBan(responses=[_ai(("doc", {"ma": "A"}, "x7"), ("doc", {"ma": "B"}, "x3")),
                                  AIMessage(content="ok")])
    kq = chay(lab13.chay_agent(mh, _tools_cuc_bo(dem), "A và B?"))
    tms = [m for m in kq["messages"] if isinstance(m, ToolMessage)]
    assert [(m.tool_call_id, m.content) for m in tms] == [("x7", "trạng thái A"), ("x3", "trạng thái B")]
    assert kq["quy_dao"] == ["doc", "doc"] and kq["so_luot_llm"] == 2


def test_chay_agent_tool_khong_ton_tai_va_tool_nem_loi_khong_lam_dung_vong_lap():
    dem = {"doc": 0, "ghi": 0}
    mh = MoHinhKichBan(responses=[_ai(("xoa", {"ma": "A"}, "c1")), _ai(("hong", {"ma": "A"}, "c2")),
                                  _ai(("doc", {"ma": "A"}, "c3")), AIMessage(content="ok")])
    kq = chay(lab13.chay_agent(mh, _tools_cuc_bo(dem), "?"))
    tms = [m for m in kq["messages"] if isinstance(m, ToolMessage)]
    assert [m.tool_call_id for m in tms] == ["c1", "c2", "c3"]
    assert tms[0].content.startswith("LỖI") and "xoa" in tms[0].content
    assert tms[1].content.startswith("LỖI") and "dữ liệu hỏng" in tms[1].content
    assert [m.status for m in tms] == ["error", "error", "success"]
    assert kq["dung"] == "xong" and kq["quy_dao"] == ["xoa", "hong", "doc"] and dem["doc"] == 1


def test_chay_agent_gioi_han_so_luot_goi_mo_hinh():
    dem = {"doc": 0, "ghi": 0}
    mh = MoHinhKichBan(responses=[_ai(("doc", {"ma": "A"}, "c1"))])      # luôn đòi gọi tool
    kq = chay(lab13.chay_agent(mh, _tools_cuc_bo(dem), "?", max_luot_llm=3))
    assert kq["dung"] == "het_luot" and kq["tra_loi"] is None
    assert kq["so_luot_llm"] == 3
    assert sum(isinstance(m, AIMessage) for m in kq["messages"]) == 3
    assert dem["doc"] == 3
    for sai in (0, -1):
        with pytest.raises(ValueError):
            chay(lab13.chay_agent(mh, _tools_cuc_bo(dem), "?", max_luot_llm=sai))
    t = _tools_cuc_bo(dem)
    with pytest.raises(ValueError):
        chay(lab13.chay_agent(mh, [t[0], t[0]], "?"))                  # trùng tên tool


def test_chay_agent_xac_nhan_truoc_tool_ghi():
    kich_ban = [_ai(("doc", {"ma": "A"}, "c1")), _ai(("ghi", {"ma": "A"}, "c2")), AIMessage(content="ok")]
    da_hoi = []

    def tu_choi(ten, args):
        da_hoi.append((ten, args))
        return False

    dem = {"doc": 0, "ghi": 0}
    kq = chay(lab13.chay_agent(MoHinhKichBan(responses=kich_ban), _tools_cuc_bo(dem), "?",
                               can_xac_nhan={"ghi"}, xac_nhan=tu_choi))
    tms = [m for m in kq["messages"] if isinstance(m, ToolMessage)]
    assert dem == {"doc": 1, "ghi": 0}
    assert da_hoi == [("ghi", {"ma": "A"})]                            # chỉ hỏi tool ghi
    assert tms[1].content.startswith("TỪ CHỐI") and tms[1].tool_call_id == "c2"
    assert tms[1].status == "error"
    dem = {"doc": 0, "ghi": 0}
    chay(lab13.chay_agent(MoHinhKichBan(responses=kich_ban), _tools_cuc_bo(dem), "?",
                          can_xac_nhan={"ghi"}, xac_nhan=lambda ten, args: True))
    assert dem == {"doc": 1, "ghi": 1}
    dem = {"doc": 0, "ghi": 0}
    kq = chay(lab13.chay_agent(MoHinhKichBan(responses=kich_ban), _tools_cuc_bo(dem), "?",
                               can_xac_nhan={"ghi"}))                  # không có hàm xác nhận -> từ chối
    assert dem == {"doc": 1, "ghi": 0}


def test_chay_agent_dau_cuoi_voi_server_mcp():
    """Đầu cuối (ghép nhiều phần): server của bạn + bộ chuyển đổi + vòng lặp, ca 'doi_tra' và 'tu_y_tao_phieu'."""
    async def main(ca, **kw):
        async with Client(sv.mcp) as c:
            tools = await lab13.nap_tool_mcp(c)
            return await lab13.chay_agent(MoHinhKichBan(responses=tu_json(ca["phan_hoi"])), tools,
                                          ca["cau_hoi"], **kw)
    kq = chay(main(KICH_BAN["doi_tra"]))
    tm = [m for m in kq["messages"] if isinstance(m, ToolMessage)][0]
    assert json.loads(tm.content) == {"ma_don": "DH1002", "duoc_doi_tra": True, "phi": 30000,
                                      "han_cuoi": "2026-12-22"}
    assert kq["quy_dao"] == ["kiem_tra_doi_tra"] and kq["dung"] == "xong"
    kq = chay(main(KICH_BAN["tu_y_tao_phieu"], can_xac_nhan={"tao_phieu_ho_tro"},
                   xac_nhan=lambda ten, args: False))
    assert sv.PHIEU == []                                              # tool ghi bị chặn vì chưa xác nhận
    assert kq["quy_dao"] == ["tra_cuu_don_hang", "tao_phieu_ho_tro"]


def test_thong_ke_quy_dao():
    msgs = [HumanMessage(content="?"),
            _ai(("tra_cuu_don_hang", {"ma_don": "DH101"}, "c1")),
            ToolMessage(content="LỖI: Không tìm thấy", tool_call_id="c1"),
            _ai(("tra_cuu_don_hang", {"ma_don": "DH1001"}, "c2"), ("kiem_tra_doi_tra", {}, "c3")),
            ToolMessage(content="{}", tool_call_id="c2"),
            ToolMessage(content="TỪ CHỐI: ...", tool_call_id="c3"),
            AIMessage(content="xong")]
    assert lab13.thong_ke_quy_dao(msgs) == {
        "quy_dao": ["tra_cuu_don_hang", "tra_cuu_don_hang", "kiem_tra_doi_tra"],
        "so_loi": 1, "so_luot_llm": 3}
    assert lab13.thong_ke_quy_dao([HumanMessage(content="?")]) == {"quy_dao": [], "so_loi": 0, "so_luot_llm": 0}


# =========================================================================
# Nhiệm vụ 3 — Đánh giá quỹ đạo và ngưỡng handoff (8 test)
# =========================================================================
TRA, TAO = "tra_cuu_don_hang", "tao_phieu_ho_tro"


def test_khop_quy_dao_vi_du_bai_giang():
    tc = [TRA, TAO]
    for thuc_te in ([TRA, TRA, TAO], [TRA, TAO, TRA]):          # Ví dụ 4 và câu ôn tập 7
        assert [lab13.khop_quy_dao(thuc_te, tc, m) for m in ("strict", "unordered", "subset", "superset")] \
            == [False, False, True, True]
    assert all(lab13.khop_quy_dao([TRA, TAO], tc, m) for m in ("strict", "unordered", "subset", "superset"))


def test_khop_quy_dao_phan_biet_bon_che_do():
    k = lab13.khop_quy_dao
    assert (k([TAO, TRA], [TRA, TAO], "strict"), k([TAO, TRA], [TRA, TAO], "unordered")) == (False, True)
    assert (k([TRA], [TRA, TAO], "subset"), k([TRA], [TRA, TAO], "superset")) == (True, False)
    assert k([TRA, TRA], [TRA], "unordered") is False                 # đếm cả số lần gọi
    assert (k([TRA, TRA], [TRA], "subset"), k([TRA, TRA], [TRA], "superset")) == (True, True)
    assert k([TRA], [TRA, TRA], "superset") is False
    assert k(["xoa_don_hang"], [TRA], "subset") is False
    assert (k([], [TRA], "subset"), k([], [TRA], "superset")) == (True, False)
    assert all(k([], [], m) for m in ("strict", "unordered", "subset", "superset"))


def test_khop_quy_dao_che_do_sai():
    for m in ("exact", "", "Strict"):
        with pytest.raises(ValueError):
            lab13.khop_quy_dao([TRA], [TRA], m)


def test_danh_gia_bo_ca_tren_kich_ban_mau():
    bo_ca = list(KICH_BAN.values())
    da_goi = []

    def chay_gia(ca):            # quỹ đạo đúng như kịch bản soạn sẵn (không chạy agent)
        da_goi.append(ca["id"])
        return [tc["name"] for lp in ca["phan_hoi"] for tc in lp.get("tool_calls", [])]

    kq = lab13.danh_gia_bo_ca(bo_ca, chay_gia)
    assert da_goi == [ca["id"] for ca in bo_ca]
    assert kq["ket_qua"] == {"tra_don": True, "tra_sai_roi_sua": False, "doi_tra": True,
                             "tu_y_tao_phieu": False, "song_song": True, "tool_ngoai_danh_sach": False}
    assert kq["so_dat"] == 3 and kq["ty_le_dat"] == pytest.approx(0.5)
    with pytest.raises(ValueError):
        lab13.danh_gia_bo_ca([], chay_gia)
    with pytest.raises(ValueError):
        lab13.danh_gia_bo_ca([bo_ca[0], bo_ca[0]], chay_gia)


C_VD5 = [0.95, 0.91, 0.88, 0.82, 0.77, 0.70, 0.62, 0.55, 0.48, 0.30]   # bài giảng, Ví dụ 5
D_VD5 = [1, 1, 1, 0, 1, 1, 0, 0, 1, 0]


def test_bang_nguong_tai_lap_vi_du_5():
    b5 = lab13.bang_nguong(C_VD5, D_VD5, c_h=1, c_e=5)
    b2 = lab13.bang_nguong(C_VD5, D_VD5, c_h=1, c_e=2)
    assert [r["khoang"] for r in b5] == [(0.0, 0.30), (0.30, 0.48), (0.48, 0.55), (0.55, 0.62), (0.62, 0.70),
                                         (0.70, 0.77), (0.77, 0.82), (0.82, 0.88), (0.88, 0.91), (0.91, 0.95),
                                         (0.95, 1.0)]
    assert [r["n_h"] for r in b5] == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert [r["n_e"] for r in b5] == [4, 3, 3, 2, 1, 1, 1, 0, 0, 0, 0]
    assert [r["cp"] for r in b5] == [20, 16, 17, 13, 9, 10, 11, 7, 8, 9, 10]
    assert [r["cp"] for r in b2] == [8, 7, 8, 7, 6, 7, 8, 7, 8, 9, 10]


def test_chon_nguong_vi_du_5_va_rang_buoc_so_lan_chuyen():
    r = lab13.chon_nguong(C_VD5, D_VD5, 1, 5)
    assert (r["khoang"], r["n_h"], r["n_e"], r["cp"]) == ((0.82, 0.88), 7, 0, 7)
    assert r["tau"] == pytest.approx(0.85)
    r = lab13.chon_nguong(C_VD5, D_VD5, 1, 2)
    assert (r["khoang"], r["cp"]) == ((0.62, 0.70), 6)
    r = lab13.chon_nguong(C_VD5, D_VD5, 1, 5, max_chuyen=4)                # câu ôn tập 9
    assert (r["khoang"], r["n_h"], r["n_e"], r["cp"]) == ((0.62, 0.70), 4, 1, 9)
    assert lab13.chon_nguong(C_VD5, D_VD5, 1, 5, max_chuyen=0)["n_h"] == 0


def test_chon_nguong_hoa_trung_gia_tri_bien_va_dau_vao_sai():
    c = [0.95, 0.88, 0.80, 0.72, 0.65, 0.55, 0.45, 0.30]                 # bộ riêng của test, khác du_lieu/
    d = [1, 1, 0, 1, 0, 1, 0, 0]
    r = lab13.chon_nguong(c, d, 1, 2)                                     # 3 khoảng hoà CP = 6, không phải dòng đầu
    assert (r["khoang"], r["cp"]) == ((0.45, 0.55), 6)
    b = lab13.bang_nguong([0.0, 0.5, 0.5, 1.0], [0, 1, 1, 1], c_h=1, c_e=5)   # trùng giá trị, có 0 và 1
    assert [(r["khoang"], r["n_h"], r["n_e"]) for r in b] == [((0.0, 0.0), 0, 1), ((0.0, 0.5), 1, 0),
                                                             ((0.5, 1.0), 3, 0)]
    assert lab13.chon_nguong([0.0, 0.5, 0.5, 1.0], [0, 1, 1, 1], 1, 5)["khoang"] == (0.0, 0.5)
    for c_sai, d_sai, kw in [([], [], {}), ([0.5], [1, 0], {}), ([1.2], [1], {}), ([0.5], [2], {}),
                             ([0.5], [1], {"c_e": -1})]:
        with pytest.raises(ValueError):
            lab13.bang_nguong(c_sai, d_sai, **kw)


def test_quyet_dinh_chuyen_giao_bien_va_khop_bang_nguong():
    assert lab13.quyet_dinh_chuyen_giao(0.69, 0.70) == "nguoi"
    assert lab13.quyet_dinh_chuyen_giao(0.70, 0.70) == "agent"            # c = τ thì agent tự trả lời
    for row in lab13.bang_nguong(C_VD5, D_VD5):
        tau = row["khoang"][1]
        assert sum(lab13.quyet_dinh_chuyen_giao(x, tau) == "nguoi" for x in C_VD5) == row["n_h"]
    for c, tau in [(-0.1, 0.5), (0.5, 1.5)]:
        with pytest.raises(ValueError):
            lab13.quyet_dinh_chuyen_giao(c, tau)
