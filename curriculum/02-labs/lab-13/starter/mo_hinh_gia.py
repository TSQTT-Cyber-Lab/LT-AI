"""mo_hinh_gia.py — mô hình chat GIẢ LẬP, tất định, cho LAB-13 (CHO SẴN, không sửa).

`MoHinhKichBan` trả lần lượt các AIMessage soạn sẵn (kể cả `tool_calls`), giống mẹo kiểm thử ở bài
giảng tuần 13, Ví dụ 4: kế thừa `FakeMessagesListChatModel` của `langchain-core` và cho `bind_tools`
trả chính nó. Khác bài giảng: `bind_tools` GHI LẠI tên các tool được gắn ở mỗi lượt (thuộc tính
`tool_da_gan`) để kiểm tra agent đã đưa đúng tập tool cho mô hình chưa. Mô hình KHÔNG đọc câu hỏi,
nên đây là kiểm chứng CƠ CHẾ của vòng lặp agent, không phải chất lượng của một LLM.
Hết danh sách thì quay lại phần tử đầu (hành vi của `FakeMessagesListChatModel`).
"""
from langchain_core.language_models.fake_chat_models import FakeMessagesListChatModel
from langchain_core.messages import AIMessage
from pydantic import Field


class MoHinhKichBan(FakeMessagesListChatModel):
    tool_da_gan: list[list[str]] = Field(default_factory=list)

    def bind_tools(self, tools, **kwargs):
        ten = []
        for t in tools:
            ten.append(t["name"] if isinstance(t, dict) else getattr(t, "name", str(t)))
        self.tool_da_gan.append(ten)
        return self


def tu_json(phan_hoi: list[dict], tien_to_id: str = "c") -> list[AIMessage]:
    """Đổi danh sách lượt trả lời dạng JSON (như `du_lieu/kich_ban_quy_dao.json`) thành AIMessage.

    Mỗi phần tử là {"tool_calls": [{"name", "args"}, ...]} hoặc {"content": "..."}.
    Mỗi tool call được gán `id` duy nhất: c1, c2, ... theo thứ tự xuất hiện.
    """
    kq, dem = [], 0
    for lp in phan_hoi:
        calls = []
        for tc in lp.get("tool_calls", []):
            dem += 1
            calls.append({"name": tc["name"], "args": dict(tc["args"]), "id": f"{tien_to_id}{dem}"})
        kq.append(AIMessage(content=lp.get("content", ""), tool_calls=calls))
    return kq
