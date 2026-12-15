"""Quản lý syllabus-backlog.json — tệp trạng thái duy nhất của quy trình.

    python scripts/backlog.py show
    python scripts/backlog.py next                 # in ID hạng mục kế tiếp đủ điều kiện (rỗng nếu hết)
    python scripts/backlog.py get ID               # in JSON của một hạng mục
    python scripts/backlog.py set ID STATUS [--note "..."] [--url URL]
    python scripts/backlog.py expand               # sinh LEC/LAB/ASM/SLD/FIN từ clo.json (sau khi duyệt đề cương)

Trạng thái: todo → in_progress → review → done
            review → needs_revision → in_progress ...
            SYL-01: review → needs_approval (chờ giảng viên duyệt) → done
            blocked: thất bại quá số lần cho phép hoặc thiếu dữ liệu
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime

from _lib import BACKLOG_FILE, CLO_FILE, course, load_json, save_json

STATUSES = ["todo", "in_progress", "review", "needs_revision", "needs_approval", "done", "blocked"]
ELIGIBLE = {"todo", "in_progress", "needs_revision"}
MAX_ATTEMPTS = 3


def load() -> list[dict]:
    return load_json(BACKLOG_FILE, [])


def find(items, iid):
    for it in items:
        if it["id"] == iid:
            return it
    raise SystemExit(f"Không có hạng mục {iid}")


def next_item(items):
    done = {i["id"] for i in items if i["status"] == "done"}
    for it in items:
        if it["status"] in ELIGIBLE and set(it.get("depends_on", [])) <= done and it.get("attempts", 0) < MAX_ATTEMPTS:
            return it
    return None


def item(iid, category, title, output, depends, week=None, clos=None):
    return {"id": iid, "category": category, "title": title, "week": week, "clos": clos or [],
            "depends_on": depends, "output": output, "status": "todo", "verified": False,
            "attempts": 0, "artifact_url": None, "notes": ""}


def initial_items() -> list[dict]:
    return [
        item("SRC-01", "source", "Kiểm kê, chuyển đổi và phân tích tài liệu tham khảo", "sources/source-analysis.md", []),
        item("RES-01", "research", "Nghiên cứu bổ sung: NotebookLM (trích xuất) + Perplexity (cập nhật, đối sánh)",
             "sources/research/research-brief.md", ["SRC-01"]),
        item("SYL-01", "syllabus", "Đề cương chi tiết học phần, CLO, kế hoạch tuần, phương án đánh giá A1/A2/A3",
             "curriculum/00-syllabus/de-cuong-chi-tiet.md", ["RES-01"]),
    ]


def expand(items):
    clo = load_json(CLO_FILE)
    if not clo:
        raise SystemExit(f"Chưa có {CLO_FILE}; hãy hoàn thành SYL-01 trước.")
    c = course()
    existing = {i["id"] for i in items}
    new = []
    lec_ids = []
    for w in clo["weeks"]:
        n = int(w["week"])
        lid = f"LEC-{n:02d}"
        lec_ids.append(lid)
        new.append(item(lid, "lecture", f"Bài giảng tuần {n}: {w['title']}",
                        f"curriculum/01-lectures/tuan-{n:02d}.md", ["SYL-01"], n, w.get("clos")))
        if w.get("lab"):
            new.append(item(f"LAB-{n:02d}", "lab", f"Bài thực hành tuần {n}: {w['title']}",
                            f"curriculum/02-labs/lab-{n:02d}/", [lid], n, w.get("clos")))
        if c.get("canva", {}).get("enabled") and c["canva"].get("slides_per_lecture", True):
            new.append(item(f"SLD-{n:02d}", "slides", f"Slide Canva tuần {n}: {w['title']}",
                            f"curriculum/01-lectures/slides/tuan-{n:02d}.md", [lid], n, w.get("clos")))
    for comp, spec in clo["assessments"].items():
        weeks = spec.get("weeks") or []
        deps = [f"LEC-{int(x):02d}" for x in weeks] if weeks else lec_ids
        new.append(item(f"ASM-{comp}", "assessment", f"Bài đánh giá {comp}: {c['assessments'][comp]['name']}",
                        f"curriculum/03-assessments/{comp}/", deps, None, spec.get("clos")))
    asm_ids = [f"ASM-{k}" for k in clo["assessments"]]
    new.append(item("FIN-01", "final", "Rà soát tổng thể, ma trận đồng bộ CLO, xuất DOCX/PDF theo chuẩn trường",
                    "exports/", lec_ids + asm_ids))
    added = [n for n in new if n["id"] not in existing]
    items.extend(added)
    return added


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("show")
    sub.add_parser("next")
    sub.add_parser("init")
    sub.add_parser("expand")
    g = sub.add_parser("get")
    g.add_argument("id")
    s = sub.add_parser("set")
    s.add_argument("id")
    s.add_argument("status", choices=STATUSES)
    s.add_argument("--note")
    s.add_argument("--url")
    args = ap.parse_args()

    items = load()
    if args.cmd == "init":
        if items:
            raise SystemExit("Backlog đã tồn tại.")
        save_json(BACKLOG_FILE, initial_items())
        print("Đã tạo backlog khởi đầu.")
    elif args.cmd == "show":
        for st in STATUSES:
            group = [i for i in items if i["status"] == st]
            if group:
                print(f"\n[{st}] ({len(group)})")
                for i in group:
                    mark = "✓" if i.get("verified") else " "
                    print(f"  {mark} {i['id']:<8} {i['title']}  (lần thử: {i.get('attempts', 0)})")
        nxt = next_item(items)
        print(f"\nKế tiếp: {nxt['id'] if nxt else '(không có — kiểm tra needs_approval/blocked)'}")
    elif args.cmd == "next":
        nxt = next_item(items)
        print(nxt["id"] if nxt else "")
    elif args.cmd == "get":
        print(json.dumps(find(items, args.id), ensure_ascii=False, indent=2))
    elif args.cmd == "expand":
        added = expand(items)
        save_json(BACKLOG_FILE, items)
        print(f"Đã thêm {len(added)} hạng mục: {', '.join(a['id'] for a in added)}")
    elif args.cmd == "set":
        it = find(items, args.id)
        if args.status == "in_progress" and it["status"] != "in_progress":
            it["attempts"] = it.get("attempts", 0) + 1
        if args.status == "done" and it["id"] == "SYL-01" and it["status"] != "needs_approval":
            raise SystemExit("SYL-01 phải qua needs_approval (giảng viên duyệt bằng `python course.py approve`).")
        it["status"] = args.status
        it["verified"] = args.status in {"done", "needs_approval"}
        if args.note:
            it["notes"] = (it.get("notes", "") + f"\n[{datetime.now():%Y-%m-%d %H:%M}] {args.note}").strip()
        if args.url:
            it["artifact_url"] = args.url
        save_json(BACKLOG_FILE, items)
        print(f"{it['id']} → {it['status']}")


if __name__ == "__main__":
    main()
