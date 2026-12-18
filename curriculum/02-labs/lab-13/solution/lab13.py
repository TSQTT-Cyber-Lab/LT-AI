"""LAB-13 — AI Agent: Function Calling, MCP, vòng lặp agent, đánh giá quỹ đạo, handoff.

LỜI GIẢI THAM KHẢO (không phát cho sinh viên).
Phiên bản đã chạy: Python 3.13.18, mcp 2.3.0, langchain 1.7.0, langchain-core 1.9.5,
langgraph 1.3.4, pydantic 2.13.5. Chạy ngoại tuyến, không cần khoá API.

Cải biên từ bài giảng tuần 13: bộ chuyển đổi MCP -> StructuredTool (Ví dụ 4), so khớp quỹ đạo
(Ví dụ 4, bước 2), chọn ngưỡng handoff theo khoảng (Ví dụ 5).
"""

import re
from collections import Counter
from typing import Any, Callable, Literal

from pydantic import BaseModel, Field
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import StructuredTool
from mcp import MCPError

# Quy tắc tên tool của đặc tả MCP: 1–128 ký tự, chữ ASCII, chữ số, '_', '-', '.' [W121]
TEN_HOP_LE = re.compile(r"^[A-Za-z0-9_.-]{1,128}$")
KIEU_DON = {"string", "integer", "number", "boolean"}     # bài này chỉ xét tham số kiểu đơn
CHE_DO = ("strict", "unordered", "subset", "superset")


# =========================================================================
# Nhiệm vụ 1a — Schema Pydantic và khai báo hàm (Function Calling)
# =========================================================================
class ThamSoDoiTra(BaseModel):
    """Tham số của tool kiểm tra đổi trả (dùng cho khai báo hàm Gemini)."""
    ma_don: str = Field(description="Mã đơn dạng DH + 4 chữ số, ví dụ DH1002")
    ly_do: Literal["loi_san_pham", "giao_sai", "doi_y"] = Field(
        description="Lý do đổi trả: hàng lỗi, giao nhầm hàng hoặc khách đổi ý")


def khai_bao_ham(ten: str, mo_ta: str, lop_tham_so: type[BaseModel]) -> dict:
    """Sinh khai báo hàm (function declaration) dạng tập con OpenAPI từ một lớp Pydantic.

    Kết quả: {"name", "description", "parameters": {"type": "object", "properties", "required"}};
    mỗi thuộc tính chỉ giữ "type", "description" và "enum" (nếu có) [W120].
    """
    if not isinstance(ten, str) or not TEN_HOP_LE.fullmatch(ten):
        raise ValueError(f"Tên tool không hợp lệ: {ten!r}")
    if not isinstance(mo_ta, str) or not mo_ta.strip():
        raise ValueError("Mô tả tool không được rỗng")
    schema = lop_tham_so.model_json_schema()
    props = {}
    for k, p in schema.get("properties", {}).items():
        kieu = p.get("type")
        if kieu not in KIEU_DON:
            raise ValueError(f"Tham số {k}: kiểu {kieu!r} không được hỗ trợ trong bài này")
        if not str(p.get("description", "")).strip():
            raise ValueError(f"Tham số {k} thiếu mô tả")
        q = {"type": kieu, "description": p["description"]}
        if "enum" in p:
            q["enum"] = list(p["enum"])
        props[k] = q
    if not props:
        raise ValueError("Lớp tham số không có trường nào")
    return {"name": ten, "description": mo_ta.strip(),
            "parameters": {"type": "object", "properties": props,
                           "required": list(schema.get("required", []))}}


# =========================================================================
# Nhiệm vụ 2 — Bộ chuyển đổi MCP -> LangChain và vòng lặp agent
# =========================================================================
def mcp_sang_langchain(client, t, ten: str | None = None) -> StructuredTool:
    """Bọc một tool MCP `t` (từ `client.list_tools()`) thành StructuredTool bất đồng bộ.

    Giữ description và inputSchema; `ten` cho phép đổi tên phía LangChain (ví dụ thêm tiền tố
    server), nhưng khi gọi MCP vẫn dùng tên gốc `t.name`. Lỗi thực thi (`is_error`) và lỗi giao
    thức (`MCPError`) đều được trả thành chuỗi bắt đầu bằng "LỖI: " để mô hình đọc được [W121].
    """
    ten_goc = t.name

    async def goi(**kwargs):
        try:
            r = await client.call_tool(ten_goc, kwargs)
        except MCPError as e:                    # lỗi giao thức JSON-RPC
            return f"LỖI: {e}"
        text = "\n".join(c.text for c in r.content if getattr(c, "type", None) == "text")
        return ("LỖI: " if r.is_error else "") + text

    return StructuredTool.from_function(coroutine=goi, name=ten or ten_goc,
                                        description=t.description or "", args_schema=t.input_schema)


async def nap_tool_mcp(client, tien_to: str = "") -> list[StructuredTool]:
    """Liệt kê mọi tool của server (tools/list) và chuyển thành StructuredTool, tên = tien_to + tên gốc."""
    ds = (await client.list_tools()).tools
    return [mcp_sang_langchain(client, t, ten=f"{tien_to}{t.name}") for t in ds]


async def chay_agent(mo_hinh, tools, cau_hoi: str, *, system_prompt: str | None = None,
                     max_luot_llm: int = 6, can_xac_nhan=frozenset(),
                     xac_nhan: Callable[[str, dict], bool] | None = None) -> dict:
    """Vòng lặp agent tự viết: gọi mô hình -> chạy tool_calls -> thêm ToolMessage -> lặp lại [W102][W120].

    Dừng khi mô hình trả lời không có tool_calls ("xong") hoặc đã gọi mô hình `max_luot_llm` lần
    ("het_luot"). Tool trong `can_xac_nhan` chỉ chạy khi `xac_nhan(ten, args)` trả True; không có
    hàm xác nhận thì từ chối (mặc định an toàn) [W121].
    """
    if not isinstance(max_luot_llm, int) or max_luot_llm < 1:
        raise ValueError("max_luot_llm phải là số nguyên >= 1")
    bang = {}
    for t in tools:
        if t.name in bang:
            raise ValueError(f"Trùng tên tool: {t.name}")
        bang[t.name] = t
    mh = mo_hinh.bind_tools(list(tools))
    messages = ([SystemMessage(content=system_prompt)] if system_prompt else []) + [HumanMessage(content=cau_hoi)]
    quy_dao: list[str] = []
    for luot in range(1, max_luot_llm + 1):
        ai = await mh.ainvoke(messages)
        messages.append(ai)
        if not ai.tool_calls:
            return {"messages": messages, "tra_loi": ai.content, "quy_dao": quy_dao,
                    "so_luot_llm": luot, "dung": "xong"}
        for tc in ai.tool_calls:                 # ứng dụng thực thi, giữ đúng thứ tự và id
            ten, args = tc["name"], dict(tc.get("args") or {})
            quy_dao.append(ten)
            if ten not in bang:
                noi_dung = f"LỖI: không có tool {ten}"
            elif ten in can_xac_nhan and not (xac_nhan is not None and xac_nhan(ten, dict(args))):
                noi_dung = f"TỪ CHỐI: người dùng không xác nhận lời gọi {ten}"
            else:
                try:
                    noi_dung = str(await bang[ten].ainvoke(args))
                except Exception as e:           # tool cục bộ ném lỗi: báo cho mô hình, không dừng chương trình
                    noi_dung = f"LỖI: {type(e).__name__}: {e}"
            trang_thai = "error" if noi_dung.startswith(("LỖI", "TỪ CHỐI")) else "success"
            messages.append(ToolMessage(content=noi_dung, tool_call_id=tc["id"], name=ten, status=trang_thai))
    return {"messages": messages, "tra_loi": None, "quy_dao": quy_dao,
            "so_luot_llm": max_luot_llm, "dung": "het_luot"}


def thong_ke_quy_dao(messages) -> dict:
    """{"quy_dao": tên tool theo thứ tự gọi, "so_loi": số ToolMessage bắt đầu bằng "LỖI",
    "so_luot_llm": số AIMessage} — theo `lay_quy_dao` của bài giảng, Ví dụ 4."""
    quy_dao = [c["name"] for m in messages if isinstance(m, AIMessage) for c in (m.tool_calls or [])]
    so_loi = sum(1 for m in messages if isinstance(m, ToolMessage) and str(m.content).startswith("LỖI"))
    so_luot = sum(1 for m in messages if isinstance(m, AIMessage))
    return {"quy_dao": quy_dao, "so_loi": so_loi, "so_luot_llm": so_luot}


# =========================================================================
# Nhiệm vụ 3 — Đánh giá quỹ đạo và ngưỡng handoff sang người
# =========================================================================
def khop_quy_dao(thuc_te: list[str], tham_chieu: list[str], che_do: str) -> bool:
    """So quỹ đạo theo tên tool với 4 chế độ của trajectory match [W127]."""
    if che_do == "strict":
        return list(thuc_te) == list(tham_chieu)
    if che_do == "unordered":
        return Counter(thuc_te) == Counter(tham_chieu)
    if che_do == "subset":
        return set(thuc_te) <= set(tham_chieu)
    if che_do == "superset":
        return Counter(tham_chieu) <= Counter(thuc_te)
    raise ValueError(f"Chế độ không hợp lệ: {che_do!r}; chọn một trong {CHE_DO}")


def danh_gia_bo_ca(bo_ca: list[dict], chay: Callable[[dict], list[str]]) -> dict:
    """Chạy `chay(ca)` cho từng ca, so quỹ đạo với `ca["tham_chieu"]` theo `ca["che_do"]`.

    Trả {"ket_qua": {id: bool}, "so_dat": int, "ty_le_dat": float}.
    """
    if not bo_ca:
        raise ValueError("Bộ ca kiểm thử rỗng")
    ket_qua = {}
    for ca in bo_ca:
        if ca["id"] in ket_qua:
            raise ValueError(f"Trùng id ca: {ca['id']}")
        ket_qua[ca["id"]] = khop_quy_dao(chay(ca), ca["tham_chieu"], ca["che_do"])
    so_dat = sum(ket_qua.values())
    return {"ket_qua": ket_qua, "so_dat": so_dat, "ty_le_dat": so_dat / len(bo_ca)}


def _kiem_du_lieu(c, dung, c_h, c_e):
    if len(c) == 0 or len(c) != len(dung):
        raise ValueError("c và dung phải khác rỗng và cùng độ dài")
    if any(not (0.0 <= x <= 1.0) for x in c):
        raise ValueError("Mọi c phải thuộc [0, 1]")
    if any(d not in (0, 1) for d in dung):
        raise ValueError("dung chỉ nhận 0 hoặc 1")
    if c_h < 0 or c_e < 0:
        raise ValueError("Chi phí không được âm")


def bang_nguong(c, dung, c_h: float = 1.0, c_e: float = 5.0) -> list[dict]:
    """Mọi khoảng của τ giữa hai giá trị c liên tiếp (bài giảng, Ví dụ 5).

    Chuyển cho người khi c < τ. Mỗi dòng: {"khoang": (a, b), "n_h", "n_e", "cp"}; mọi τ trong
    (a; b] (khoảng đầu: [0; b]) cho cùng N_h, N_e. CP(τ) = C_h·N_h + C_e·N_e.
    """
    _kiem_du_lieu(c, dung, c_h, c_e)
    moc = sorted(set(float(x) for x in c) | {1.0})
    kq, a = [], 0.0
    for b in moc:
        n_h = sum(1 for x in c if x < b)
        n_e = sum(1 for x, d in zip(c, dung) if x >= b and d == 0)
        kq.append({"khoang": (a, b), "n_h": n_h, "n_e": n_e, "cp": c_h * n_h + c_e * n_e})
        a = b
    return kq


def chon_nguong(c, dung, c_h: float = 1.0, c_e: float = 5.0, max_chuyen: int | None = None) -> dict:
    """Dòng có CP nhỏ nhất trong `bang_nguong`, chỉ xét dòng có N_h <= max_chuyen (nếu có).
    Hoà thì chọn khoảng có τ nhỏ hơn (chuyển ít hơn). Thêm khoá "tau" = trung điểm khoảng."""
    if max_chuyen is not None and max_chuyen < 0:
        raise ValueError("max_chuyen không được âm")
    hop_le = [r for r in bang_nguong(c, dung, c_h, c_e) if max_chuyen is None or r["n_h"] <= max_chuyen]
    tot = min(hop_le, key=lambda r: (r["cp"], r["khoang"][1]))   # luôn có dòng đầu với N_h = 0
    a, b = tot["khoang"]
    return tot | {"tau": (a + b) / 2}


def quyet_dinh_chuyen_giao(c: float, tau: float) -> str:
    """"nguoi" nếu c < tau (chuyển cho nhân viên), ngược lại "agent" [S01, Chương 4, Module 4.2]."""
    if not (0.0 <= c <= 1.0) or not (0.0 <= tau <= 1.0):
        raise ValueError("c và tau phải thuộc [0, 1]")
    return "nguoi" if c < tau else "agent"


# =========================================================================
# Nhiệm vụ 4 (tuỳ chọn) — Handoff giữa hai vai trong một agent (mẫu W126)
# =========================================================================
PROMPT_VAI = {
    "cskh": "Bạn là nhân viên CSKH: tra cứu đơn. Nếu khách muốn đổi trả, gọi chuyen_sang_doi_tra.",
    "doi_tra": "Bạn là chuyên viên đổi trả: kiểm tra điều kiện và phí đổi trả cho khách.",
}


def tao_agent_hai_vai(mo_hinh, tools_cskh, tools_doi_tra, *, max_luot_llm: int = 8):
    """Một agent hai vai: biến trạng thái `tac_tu` ("cskh" -> "doi_tra") đổi system prompt và tập tool.

    - Tool chuyển giao `chuyen_sang_doi_tra` trả `Command` cập nhật `tac_tu` và kèm ToolMessage
      khớp `tool_call_id` [W126].
    - Middleware `wrap_model_call` đọc `tac_tu` rồi `request.override(system_prompt=..., tools=...)` [W126].
    - `ModelCallLimitMiddleware(run_limit=max_luot_llm)` giới hạn số lượt gọi mô hình [W163].
    """
    from typing_extensions import NotRequired
    from langchain.agents import AgentState, create_agent
    from langchain.agents.middleware import ModelCallLimitMiddleware, wrap_model_call
    from langchain.tools import ToolRuntime, tool
    from langgraph.types import Command

    class TrangThai(AgentState):
        tac_tu: NotRequired[str]

    @tool
    def chuyen_sang_doi_tra(runtime: ToolRuntime) -> Command:
        """Chuyển hội thoại sang chuyên viên đổi trả khi khách muốn đổi hoặc trả hàng."""
        return Command(update={"tac_tu": "doi_tra",
                               "messages": [ToolMessage(content="Đã chuyển sang chuyên viên đổi trả.",
                                                        tool_call_id=runtime.tool_call_id)]})

    cau_hinh = {"cskh": list(tools_cskh) + [chuyen_sang_doi_tra], "doi_tra": list(tools_doi_tra)}

    @wrap_model_call
    def chon_vai(request, handler):
        vai = request.state.get("tac_tu", "cskh")
        return handler(request.override(system_prompt=PROMPT_VAI[vai], tools=cau_hinh[vai]))

    tat_ca = {t.name: t for ds in cau_hinh.values() for t in ds}
    return create_agent(model=mo_hinh, tools=list(tat_ca.values()), state_schema=TrangThai,
                        middleware=[chon_vai, ModelCallLimitMiddleware(run_limit=max_luot_llm,
                                                                       exit_behavior="end")])
