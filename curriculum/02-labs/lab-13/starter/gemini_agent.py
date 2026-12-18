"""gemini_agent.py — TUỲ CHỌN, KHÔNG CHẤM. MÃ MINH HOẠ, CHƯA CHẠY trong phiên biên soạn
(máy biên soạn không có mạng và khoá API).

Function Calling bốn bước với Gemini [W120], phần thực thi gọi tool qua MCP server của bạn:
(1) khai báo hàm từ `ThamSoDoiTra` bằng `khai_bao_ham`; (2) gọi mô hình; (3) ỨNG DỤNG gọi tool MCP;
(4) gửi kết quả kèm đúng `id`. Cú pháp `google-genai` theo bài giảng tuần 13, mục 3.3 [W120].
Cần: `pip install google-genai`, biến môi trường chứa khoá (Tuần 6), MODEL do giảng viên chốt.
Lưu ý: câu hỏi và kết quả tool được gửi tới dịch vụ bên ngoài; chỉ dùng dữ liệu giả lập.
"""
import asyncio
import os

from google import genai
from google.genai import types
from mcp import Client

import lab13
from server_cskh import mcp as server

MODEL = os.environ.get("GEMINI_MODEL", "")        # [Cần chốt bởi giảng viên, xem Tuần 6]


async def main(cau_hoi: str = "Tôi muốn trả đơn DH1002 vì đổi ý, có mất phí không?"):
    client = genai.Client()                         # đọc khoá từ biến môi trường
    kb = lab13.khai_bao_ham("kiem_tra_doi_tra",
                            "Kiểm tra một đơn đã giao còn được đổi trả không và phí đổi trả. Chỉ đọc.",
                            lab13.ThamSoDoiTra)
    config = types.GenerateContentConfig(tools=[types.Tool(function_declarations=[kb])], temperature=0)
    contents = [types.Content(role="user", parts=[types.Part(text=cau_hoi)])]
    async with Client(server) as mcp_client:
        for _ in range(4):                          # giới hạn số lượt gọi mô hình
            r = client.models.generate_content(model=MODEL, contents=contents, config=config)
            calls = [p.function_call for p in r.candidates[0].content.parts if p.function_call]
            if not calls:
                print(r.text)
                return
            contents.append(r.candidates[0].content)              # giữ lượt của mô hình
            parts = []
            for fc in calls:                                       # bước 3: ỨNG DỤNG thực thi
                kq = await mcp_client.call_tool(fc.name, dict(fc.args))
                text = "\n".join(c.text for c in kq.content if c.type == "text")
                parts.append(types.Part.from_function_response(
                    name=fc.name, response={"result": text, "is_error": kq.is_error}, id=fc.id))
            contents.append(types.Content(role="user", parts=parts))   # bước 4: kết quả kèm id
        print("Dừng: hết số lượt cho phép.")


if __name__ == "__main__":
    asyncio.run(main())
