"""server_cskh.py — MCP server CSKH của LAB-13 (SDK `mcp` 2.x, dữ liệu giả lập).

Phần CHO SẴN (giữ nguyên): `tra_cuu_don_hang` (bài giảng tuần 13, Ví dụ 2) và `tao_phieu_ho_tro`
(Ví dụ 3), đổi nguồn dữ liệu sang `du_lieu/cskh.json`.
Phần CỦA SINH VIÊN (Nhiệm vụ 1b): thêm tool `kiem_tra_doi_tra` ở cuối tệp (TODO).

Chạy qua stdio (từ thư mục chứa tệp này):  python server_cskh.py
Kiểm thử trong bộ nhớ:                      async with Client(mcp) as c: ...
"""
import json
from datetime import date, timedelta
from pathlib import Path
from typing import Annotated, Literal

from pydantic import BaseModel, Field
from mcp.server import MCPServer                          # v2; `mcp.server.fastmcp` đã bị gỡ [W124]
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations

DU_LIEU = Path(__file__).resolve().parent.parent / "du_lieu" / "cskh.json"
_CSKH = json.loads(DU_LIEU.read_text(encoding="utf-8"))
DON_HANG: dict[str, dict] = _CSKH["don_hang"]            # "cơ sở dữ liệu" giả lập, chỉ đọc
CHINH_SACH: dict = _CSKH["chinh_sach_doi_tra"]
HOM_NAY = date.fromisoformat(CHINH_SACH["ngay_hom_nay"])  # ngày cố định để kết quả tái lập được
PHIEU: list[dict] = []                                    # bảng phiếu hỗ trợ giả lập (trong RAM)

mcp = MCPServer("cskh-lab13", log_level="WARNING")


def dat_lai() -> None:
    """Xoá bảng phiếu (dùng giữa các lần chạy thử/kiểm thử)."""
    PHIEU.clear()


# ---------------------------------------------------------------- CHO SẴN (Ví dụ 2)
class DonHang(BaseModel):
    ma_don: str
    trang_thai: str
    du_kien: str = Field(description="Ngày giao dự kiến (đơn đã giao: ngày đã giao), YYYY-MM-DD")
    tong_tien: int = Field(description="Tổng tiền, đơn vị đồng")


@mcp.tool(annotations=ToolAnnotations(read_only_hint=True))
def tra_cuu_don_hang(
    ma_don: Annotated[str, Field(description="Mã đơn dạng DH + 4 chữ số, ví dụ DH1001")],
) -> DonHang:
    """Tra cứu trạng thái một đơn hàng. Chỉ đọc, không thay đổi dữ liệu.
    Dùng khi khách hỏi đơn đang ở đâu, bao giờ giao, tổng tiền bao nhiêu."""
    ma = ma_don.strip().upper()
    if ma not in DON_HANG:
        raise ToolError(f"Không tìm thấy đơn {ma}. Hãy hỏi lại khách mã đơn (dạng DH + 4 chữ số).")
    return DonHang(ma_don=ma, **DON_HANG[ma])


# ---------------------------------------------------------------- CHO SẴN (Ví dụ 3)
class Phieu(BaseModel):
    ma_phieu: str
    ma_don: str
    muc_do: str
    ngay_tao: str


@mcp.tool(annotations=ToolAnnotations(read_only_hint=False, destructive_hint=False,
                                      idempotent_hint=False, open_world_hint=False))
def tao_phieu_ho_tro(
    ma_don: Annotated[str, Field(description="Mã đơn dạng DH + 4 chữ số")],
    noi_dung: Annotated[str, Field(description="Mô tả vấn đề của khách, 10–500 ký tự",
                                   min_length=10, max_length=500)],
    muc_do: Annotated[Literal["thap", "trung_binh", "cao"],
                      Field(description="Mức ưu tiên; 'cao' khi giao trễ hoặc khách khiếu nại")] = "trung_binh",
) -> Phieu:
    """Tạo phiếu hỗ trợ cho bộ phận chăm sóc khách hàng (GHI dữ liệu, mỗi lần gọi tạo một phiếu mới).
    Chỉ gọi sau khi đã tra cứu đơn và khách xác nhận muốn tạo phiếu."""
    ma = ma_don.strip().upper()
    if ma not in DON_HANG:
        raise ToolError(f"Không tìm thấy đơn {ma}; không tạo phiếu.")
    p = Phieu(ma_phieu=f"PH{len(PHIEU) + 1:04d}", ma_don=ma, muc_do=muc_do, ngay_tao=HOM_NAY.isoformat())
    PHIEU.append(p.model_dump() | {"noi_dung": noi_dung})
    return p


# ---------------------------------------------------------------- NHIỆM VỤ 1b (TODO của bạn)
# Thêm MỘT tool chỉ đọc `kiem_tra_doi_tra(ma_don, ly_do)` theo mẫu của hai tool ở trên
# (đặc tả đầy đủ: README, Nhiệm vụ 1b). Gợi ý khung — bỏ dấu # và hoàn thiện:
#
# class KetQuaDoiTra(BaseModel):
#     ma_don: str
#     duoc_doi_tra: bool = Field(description="...")
#     phi: int = Field(description="...")
#     han_cuoi: str = Field(description="...")
#
# @mcp.tool(annotations=ToolAnnotations(...))           # TODO: annotations cho tool CHỈ ĐỌC
# def kiem_tra_doi_tra(
#     ma_don: Annotated[str, Field(description="...")],
#     ly_do: Annotated[Literal[...], Field(description="...")],    # TODO: 3 giá trị cố định -> enum
# ) -> KetQuaDoiTra:
#     """TODO: mô tả theo mẫu 5 phần (làm gì; khi nào dùng; 'Chỉ đọc'; định dạng; điều kiện)."""
#     ...   # TODO: chuẩn hoá mã; ToolError khi không có đơn / đơn chưa giao;
#           #       han_cuoi = ngày giao + CHINH_SACH["so_ngay"]; duoc_doi_tra = HOM_NAY <= han_cuoi;
#           #       phi = CHINH_SACH["phi"][ly_do]


if __name__ == "__main__":
    mcp.run()          # mặc định: transport stdio
