"""thu_server.py — chạy thử MCP server theo hai cách (cải biên Ví dụ 2, bài giảng tuần 13). CHO SẴN.

Chạy từ thư mục chứa tệp này:  python thu_server.py
(a) trong bộ nhớ: Client(đối tượng server) — cách dùng để kiểm thử [W124];
(b) stdio: client khởi chạy server_cskh.py làm tiến trình con [W122].
"""
import asyncio
import json
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters
from server_cskh import mcp as server


async def main():
    async with Client(server) as c:                                   # (a) trong bộ nhớ
        print("Phiên bản giao thức:", c.protocol_version)
        for t in (await c.list_tools()).tools:
            print(f"- {t.name} | readOnlyHint={t.annotations.read_only_hint if t.annotations else None}")
            print("  inputSchema:", json.dumps(t.input_schema.get("properties", {}), ensure_ascii=False))
        for ten, args in [("tra_cuu_don_hang", {"ma_don": "dh1002"}),
                          ("kiem_tra_doi_tra", {"ma_don": "DH1002", "ly_do": "doi_y"}),
                          ("kiem_tra_doi_tra", {"ma_don": "DH1001", "ly_do": "doi_y"})]:
            r = await c.call_tool(ten, args)
            print(ten, args, "-> isError:", r.is_error, "|",
                  r.structured_content or r.content[0].text.splitlines()[0])
    duong_dan = str(Path(__file__).resolve().with_name("server_cskh.py"))   # đường dẫn tuyệt đối
    async with Client(StdioServerParameters(command=sys.executable, args=[duong_dan])) as c:   # (b) stdio
        r = await c.call_tool("tra_cuu_don_hang", {"ma_don": "DH1001"})
        print("stdio:", c.server_info.name, "->", r.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
