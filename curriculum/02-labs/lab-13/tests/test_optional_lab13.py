"""Bộ test TUỲ CHỌN của LAB-13 (nhiệm vụ 4: handoff giữa hai vai) — không tính điểm tiêu chí A.

Mẫu handoff theo trạng thái của LangChain [W126]: tool chuyển giao trả `Command` cập nhật biến trạng
thái và kèm ToolMessage khớp `tool_call_id`; middleware đổi system prompt và tập tool theo biến đó.
"""
from langchain_core.messages import AIMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool

import lab13
from mo_hinh_gia import MoHinhKichBan


class MoHinhGhiPrompt(MoHinhKichBan):
    """Ghi thêm system prompt mà mô hình nhận được ở mỗi lượt (chỉ dùng trong test)."""
    prompt_da_nhan: list = []

    def _generate(self, messages, *args, **kwargs):
        he = [m.content for m in messages if isinstance(m, SystemMessage)]
        self.prompt_da_nhan.append(he[0] if he else None)
        return super()._generate(messages, *args, **kwargs)


@tool
def tra_cuu_don_hang(ma_don: str) -> str:
    """Tra cứu đơn (bản cục bộ cho test)."""
    return f"{ma_don}: đã giao"


@tool
def kiem_tra_doi_tra(ma_don: str, ly_do: str) -> str:
    """Kiểm tra đổi trả (bản cục bộ cho test)."""
    return f"{ma_don}: phí 30000"


def _ai(name, args, i, content=""):
    return AIMessage(content=content, tool_calls=[{"name": name, "args": args, "id": i}])


KICH_BAN = [_ai("tra_cuu_don_hang", {"ma_don": "DH1002"}, "c1"),
            _ai("chuyen_sang_doi_tra", {}, "c2"),
            _ai("kiem_tra_doi_tra", {"ma_don": "DH1002", "ly_do": "doi_y"}, "c3"),
            AIMessage(content="Đơn DH1002 đổi trả mất phí 30.000 đồng.")]


def _chay(kich_ban, **kw):
    mh = MoHinhGhiPrompt(responses=kich_ban, prompt_da_nhan=[])
    agent = lab13.tao_agent_hai_vai(mh, [tra_cuu_don_hang], [kiem_tra_doi_tra], **kw)
    kq = agent.invoke({"messages": [{"role": "user", "content": "Tôi muốn trả đơn DH1002"}]})
    return mh, kq


def test_handoff_doi_tap_tool_sau_khi_chuyen_giao():
    mh, kq = _chay(KICH_BAN)
    assert mh.tool_da_gan == [["tra_cuu_don_hang", "chuyen_sang_doi_tra"],
                              ["tra_cuu_don_hang", "chuyen_sang_doi_tra"],
                              ["kiem_tra_doi_tra"], ["kiem_tra_doi_tra"]]
    assert kq["tac_tu"] == "doi_tra"
    assert kq["messages"][-1].content.startswith("Đơn DH1002")


def test_handoff_doi_system_prompt_theo_vai():
    mh, _ = _chay(KICH_BAN)
    assert mh.prompt_da_nhan == [lab13.PROMPT_VAI["cskh"]] * 2 + [lab13.PROMPT_VAI["doi_tra"]] * 2


def test_handoff_tool_message_khop_tool_call_id():
    _, kq = _chay(KICH_BAN)
    tms = [m for m in kq["messages"] if isinstance(m, ToolMessage)]
    assert [m.tool_call_id for m in tms] == ["c1", "c2", "c3"]
    assert "chuyển" in tms[1].content.lower()


def test_khong_chuyen_giao_thi_giu_vai_cskh_va_gioi_han_luot():
    mh, kq = _chay([_ai("tra_cuu_don_hang", {"ma_don": "DH1002"}, "c1"), AIMessage(content="ok")])
    assert kq.get("tac_tu", "cskh") == "cskh"
    assert all(ds == ["tra_cuu_don_hang", "chuyen_sang_doi_tra"] for ds in mh.tool_da_gan)
    mh, kq = _chay([_ai("tra_cuu_don_hang", {"ma_don": "DH1002"}, "c1")], max_luot_llm=3)  # lặp vô hạn
    assert len(mh.tool_da_gan) == 3                                    # mô hình chỉ được gọi 3 lần
