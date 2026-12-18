"""mo_hinh_gia.py — mô hình chat giả lập "đọc lịch sử" của Ví dụ 1, bài giảng tuần 12 (CHO SẴN).

Chép từ Ví dụ 1(a) bài giảng tuần 12: tìm "tôi tên là X" trong MỌI tin nhắn người dùng mà mô
hình nhận được và báo số tin nhắn đã thấy. Dùng để kiểm cơ chế lưu/nạp lịch sử theo thread,
không kiểm chất lượng hội thoại. Chạy ngoại tuyến.
"""
import re

from langchain_core.language_models.fake_chat_models import FakeMessagesListChatModel
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.outputs import ChatGeneration, ChatResult


class MoHinhNhoTen(FakeMessagesListChatModel):
    """Giả lập: tìm 'tôi tên là X' trong MỌI tin nhắn người dùng nhận được; báo số tin nhắn đã thấy."""
    responses: list = []

    def bind_tools(self, tools, **kwargs):
        return self

    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        ten = None
        for m in messages:
            if isinstance(m, HumanMessage):
                g = re.search(r"tôi tên là (\w+)", m.content, re.I)
                ten = g.group(1) if g else ten
        noi_dung = f"Chào {ten}!" if ten else "Tôi chưa biết tên bạn."
        return ChatResult(generations=[ChatGeneration(
            message=AIMessage(content=f"{noi_dung} (đã thấy {len(messages)} tin nhắn)"))])
