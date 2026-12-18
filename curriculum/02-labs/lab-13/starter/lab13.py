"""LAB-13 — AI Agent: Function Calling, MCP, vòng lặp agent, đánh giá quỹ đạo, handoff.

KHUNG MÃ CỦA SINH VIÊN. Hoàn thiện các chỗ `TODO` (đặc tả đầy đủ trong README.md, mục 3).
Giữ nguyên tên hàm, chữ ký, hằng số. Không cần mạng hay khoá API.
Tự kiểm tra:  LAB_TARGET=starter python -m pytest tests/test_lab13.py -q

Họ tên: ............  Mã SV: ............
Ghi chú cải biên (nếu dùng mã bài giảng tuần 13): ............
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
    # TODO: hai trường bắt buộc, mỗi trường có Field(description=...):
    #   ma_don: str  — mã đơn dạng DH + 4 chữ số
    #   ly_do: Literal["loi_san_pham", "giao_sai", "doi_y"]
    pass


def khai_bao_ham(ten: str, mo_ta: str, lop_tham_so: type[BaseModel]) -> dict:
    """Sinh khai báo hàm dạng tập con OpenAPI từ một lớp Pydantic (xem README, Nhiệm vụ 1a)."""
    # TODO: kiểm tên bằng TEN_HOP_LE, kiểm mô tả khác rỗng; đọc lop_tham_so.model_json_schema();
    #       mỗi thuộc tính chỉ giữ "type", "description", "enum"; giữ nguyên "required".
    raise NotImplementedError


# =========================================================================
# Nhiệm vụ 2 — Bộ chuyển đổi MCP -> LangChain và vòng lặp agent
# =========================================================================
def mcp_sang_langchain(client, t, ten: str | None = None) -> StructuredTool:
    """Bọc tool MCP `t` thành StructuredTool bất đồng bộ (cải biên Ví dụ 4 bài giảng).

    Lỗi thực thi (`is_error`) và lỗi giao thức (`MCPError`) đều trả chuỗi bắt đầu bằng "LỖI: ".
    """
    # TODO
    raise NotImplementedError


async def nap_tool_mcp(client, tien_to: str = "") -> list[StructuredTool]:
    """tools/list rồi chuyển mọi tool thành StructuredTool, tên = tien_to + tên gốc."""
    # TODO
    raise NotImplementedError


async def chay_agent(mo_hinh, tools, cau_hoi: str, *, system_prompt: str | None = None,
                     max_luot_llm: int = 6, can_xac_nhan=frozenset(),
                     xac_nhan: Callable[[str, dict], bool] | None = None) -> dict:
    """Vòng lặp agent tự viết. Trả {"messages", "tra_loi", "quy_dao", "so_luot_llm", "dung"}."""
    # TODO
    raise NotImplementedError


def thong_ke_quy_dao(messages) -> dict:
    """{"quy_dao", "so_loi", "so_luot_llm"} từ danh sách thông điệp."""
    # TODO
    raise NotImplementedError


# =========================================================================
# Nhiệm vụ 3 — Đánh giá quỹ đạo và ngưỡng handoff sang người
# =========================================================================
def khop_quy_dao(thuc_te: list[str], tham_chieu: list[str], che_do: str) -> bool:
    """So quỹ đạo theo tên tool với 4 chế độ strict / unordered / subset / superset [W127]."""
    # TODO
    raise NotImplementedError


def danh_gia_bo_ca(bo_ca: list[dict], chay: Callable[[dict], list[str]]) -> dict:
    """{"ket_qua": {id: bool}, "so_dat", "ty_le_dat"}."""
    # TODO
    raise NotImplementedError


def bang_nguong(c, dung, c_h: float = 1.0, c_e: float = 5.0) -> list[dict]:
    """Mọi khoảng của τ: dòng {"khoang": (a, b), "n_h", "n_e", "cp"} (cải biên Ví dụ 5 bài giảng)."""
    # TODO
    raise NotImplementedError


def chon_nguong(c, dung, c_h: float = 1.0, c_e: float = 5.0, max_chuyen: int | None = None) -> dict:
    """Dòng CP nhỏ nhất (hoà: τ nhỏ hơn), thêm khoá "tau" = trung điểm khoảng."""
    # TODO
    raise NotImplementedError


def quyet_dinh_chuyen_giao(c: float, tau: float) -> str:
    """"nguoi" nếu c < tau, ngược lại "agent"."""
    # TODO
    raise NotImplementedError


# =========================================================================
# Nhiệm vụ 4 (tuỳ chọn) — Handoff giữa hai vai trong một agent (mẫu W126)
# =========================================================================
PROMPT_VAI = {
    "cskh": "Bạn là nhân viên CSKH: tra cứu đơn. Nếu khách muốn đổi trả, gọi chuyen_sang_doi_tra.",
    "doi_tra": "Bạn là chuyên viên đổi trả: kiểm tra điều kiện và phí đổi trả cho khách.",
}


def tao_agent_hai_vai(mo_hinh, tools_cskh, tools_doi_tra, *, max_luot_llm: int = 8):
    """create_agent hai vai: biến trạng thái `tac_tu`, tool `chuyen_sang_doi_tra` trả Command,
    middleware `wrap_model_call` đổi prompt và tool, `ModelCallLimitMiddleware` giới hạn lượt."""
    # TODO (tuỳ chọn)
    raise NotImplementedError
