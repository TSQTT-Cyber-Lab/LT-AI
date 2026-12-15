"""Quản lý danh mục nguồn (registry) — mọi trích dẫn [Sxx]/[Wxx]/[Nxx] phải có ở đây.

    python scripts/sources.py add --type web --title "..." --url "https://..." [--note "..."]
    python scripts/sources.py add --type notebooklm --title "Trích xuất tuần 3" --file sources/notebooklm/N03-tuan-03.md
    python scripts/sources.py list [--type web]
    python scripts/sources.py check FILE.md [FILE2.md ...]

Quy ước mã: S = tài liệu trong thư mục tham khảo, W = nguồn web (Perplexity),
N = câu trả lời đã lưu từ Gemini NotebookLM.
"""
from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

from _lib import REGISTRY_FILE, ROOT, citations, next_source_id, registry, save_json

PREFIX = {"web": "W", "notebooklm": "N"}


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add")
    a.add_argument("--type", choices=PREFIX, required=True)
    a.add_argument("--title", required=True)
    a.add_argument("--url")
    a.add_argument("--file", help="File Markdown đã lưu nội dung (bắt buộc với notebooklm)")
    a.add_argument("--note", default="")
    l = sub.add_parser("list")
    l.add_argument("--type")
    c = sub.add_parser("check")
    c.add_argument("files", nargs="+")
    args = ap.parse_args()

    reg = registry()
    if args.cmd == "add":
        if args.type == "web" and not args.url:
            raise SystemExit("Nguồn web phải có --url")
        if args.type == "notebooklm" and not args.file:
            raise SystemExit("Nguồn notebooklm phải có --file (nội dung trả lời đã lưu)")
        if args.url and any(s.get("url") == args.url for s in reg):
            sid = next(s["id"] for s in reg if s.get("url") == args.url)
            print(sid)
            return
        sid = next_source_id(reg, PREFIX[args.type])
        reg.append({"id": sid, "type": args.type, "title": args.title, "url": args.url,
                    "md": args.file, "accessed": date.today().isoformat(), "note": args.note})
        save_json(REGISTRY_FILE, reg)
        print(sid)
    elif args.cmd == "list":
        for s in reg:
            if not args.type or s.get("type") == args.type:
                print(f"{s['id']}\t{s.get('type')}\t{s.get('title')}\t{s.get('url') or s.get('md') or ''}")
    else:
        known = {s["id"] for s in reg}
        bad = 0
        for f in args.files:
            text = (ROOT / f).read_text(encoding="utf-8") if not Path(f).is_absolute() else Path(f).read_text(encoding="utf-8")
            cites = citations(text)
            missing = sorted(set(cites) - known)
            print(f"{f}: {len(cites)} trích dẫn, {len(missing)} không có trong registry {missing or ''}")
            bad += len(missing)
        raise SystemExit(1 if bad else 0)


if __name__ == "__main__":
    main()
