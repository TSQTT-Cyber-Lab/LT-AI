"""Kiểm kê & chuyển đổi thư mục tài liệu tham khảo sang Markdown.

    python scripts/ingest.py            # dùng refs_dir trong course.json
    python scripts/ingest.py --refs D:/path/to/refs

Kết quả:
    sources/registry.json   danh mục nguồn, mỗi nguồn có mã Sxx dùng để trích dẫn
    sources/md/Sxx-*.md     bản Markdown của từng tài liệu
    sources/inventory.md    bảng tổng hợp cho người & agent đọc
"""
from __future__ import annotations

import argparse
import hashlib
import shutil
from datetime import date
from pathlib import Path

from _lib import ROOT, REGISTRY_FILE, course, load_json, next_source_id, save_json, slugify

CATEGORY_KEYWORDS = [
    ("syllabus", ["de-cuong", "de cuong", "decuong", "đề cương", "syllabus", "outline"]),
    ("lecture", ["bai-giang", "bai giang", "bài giảng", "slide", "lecture"]),
    ("exercise", ["bai-tap", "bai tap", "bài tập", "exercise", "lab", "thuc-hanh", "thực hành"]),
    ("exam", ["de-thi", "đề thi", "kiem-tra", "kiểm tra", "exam", "quiz"]),
    ("video", ["video"]),
    ("textbook", ["giao-trinh", "giao trinh", "giáo trình", "textbook", "book"]),
]
DOC_EXT = {".pdf", ".docx", ".doc", ".pptx", ".ppt", ".xlsx", ".xls", ".html", ".htm", ".epub", ".ipynb"}
TEXT_EXT = {".md", ".txt", ".csv", ".json"}
MEDIA_EXT = {".mp4", ".mkv", ".mov", ".avi", ".webm", ".mp3", ".m4a", ".wav"}
SUB_EXT = {".srt", ".vtt"}
CODE_EXT = {".py", ".ipynb", ".c", ".cpp", ".java", ".js", ".ts", ".m", ".r", ".sql", ".go", ".cs"}


def classify(rel: Path) -> str:
    if rel.suffix.lower() in MEDIA_EXT:
        return "video"
    low = rel.as_posix().lower()
    for cat, kws in CATEGORY_KEYWORDS:
        if any(k in low for k in kws):
            return cat
    return "reference"


def sha1(path: Path) -> str:
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def convert(path: Path) -> str | None:
    ext = path.suffix.lower()
    if ext in TEXT_EXT or ext in CODE_EXT and ext != ".ipynb":
        return path.read_text(encoding="utf-8", errors="replace")
    if ext in SUB_EXT:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        keep = [l for l in lines if l.strip() and "-->" not in l and not l.strip().isdigit() and l.strip() != "WEBVTT"]
        return "\n".join(keep)
    try:
        from markitdown import MarkItDown  # pip install "markitdown[all]"
    except ImportError:
        return None
    try:
        return MarkItDown().convert(str(path)).text_content
    except Exception as exc:  # noqa: BLE001
        print(f"  ! Không chuyển được {path.name}: {exc}")
        return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--refs", help="Thư mục tài liệu tham khảo (mặc định: refs_dir trong course.json)")
    ap.add_argument("--force", action="store_true", help="Chuyển đổi lại kể cả khi file không đổi")
    args = ap.parse_args()

    refs = Path(args.refs or course().get("refs_dir", "")).expanduser()
    if not refs.is_dir():
        raise SystemExit(f"Thư mục tài liệu không tồn tại: {refs}")

    md_dir = ROOT / "sources" / "md"
    md_dir.mkdir(parents=True, exist_ok=True)
    reg: list[dict] = load_json(REGISTRY_FILE, [])
    by_path = {s.get("path"): s for s in reg if s.get("type") == "local"}

    files = sorted(p for p in refs.rglob("*") if p.is_file() and not p.name.startswith(("~$", ".")))
    stems_with_sub = {p.with_suffix("") for p in files if p.suffix.lower() in SUB_EXT}
    counts = {"new": 0, "updated": 0, "same": 0}

    for p in files:
        rel = p.relative_to(refs)
        ext = p.suffix.lower()
        key = str(p.resolve())

        # Danh sách link (YouTube, web) trong links.txt / *.url
        if p.name.lower() in {"links.txt", "link.txt"} or ext == ".url":
            for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
                line = line.strip().removeprefix("URL=")
                if line.startswith("http") and not any(s.get("url") == line for s in reg):
                    sid = next_source_id(reg, "S")
                    reg.append({"id": sid, "type": "link", "category": classify(rel), "title": line,
                                "url": line, "status": "link", "note": "Nạp link này vào NotebookLM"})
                    counts["new"] += 1
            continue

        if ext not in DOC_EXT | TEXT_EXT | MEDIA_EXT | SUB_EXT | CODE_EXT:
            continue

        digest = sha1(p)
        entry = by_path.get(key)
        if entry and entry.get("sha1") == digest and not args.force:
            counts["same"] += 1
            continue

        if entry is None:
            entry = {"id": next_source_id(reg, "S"), "type": "local", "path": key}
            reg.append(entry)
            by_path[key] = entry
            counts["new"] += 1
        else:
            counts["updated"] += 1

        entry.update({"category": classify(rel), "title": rel.as_posix(), "sha1": digest,
                      "ingested": date.today().isoformat()})

        if ext in MEDIA_EXT:
            has_sub = p.with_suffix("") in stems_with_sub
            entry["status"] = "has_transcript" if has_sub else "needs_transcript"
            entry["md"] = None
            continue

        text = convert(p)
        if text is None:
            entry["status"] = "needs_conversion"
            entry["md"] = None
            continue

        out = md_dir / f"{entry['id']}-{slugify(p.stem)[:60]}.md"
        header = f"<!-- source: {entry['id']} | {rel.as_posix()} -->\n# [{entry['id']}] {rel.name}\n\n"
        out.write_text(header + text, encoding="utf-8")
        entry["md"] = out.relative_to(ROOT).as_posix()
        entry["chars"] = len(text)
        entry["status"] = "converted"

    # Gộp bản phụ đề vào video tương ứng
    for s in reg:
        if s.get("status") == "has_transcript":
            s["note"] = "Đã có phụ đề .srt/.vtt cùng tên (đã chuyển thành nguồn riêng)"

    save_json(REGISTRY_FILE, reg)
    write_inventory(reg, refs)
    print(f"Kiểm kê xong: {counts['new']} mới, {counts['updated']} cập nhật, {counts['same']} không đổi.")
    pending = [s for s in reg if s.get("status") in {"needs_conversion", "needs_transcript"}]
    if pending:
        print(f"Còn {len(pending)} nguồn cần xử lý thủ công/agent (xem sources/inventory.md).")
    if shutil.which("markitdown") is None:
        try:
            import markitdown  # noqa: F401
        except ImportError:
            print('Gợi ý: pip install "markitdown[all]" để tự chuyển PDF/DOCX/PPTX.')


def write_inventory(reg: list[dict], refs: Path) -> None:
    lines = [f"# Kiểm kê tài liệu tham khảo\n", f"Thư mục nguồn: `{refs}`\n",
             "| Mã | Loại | Nhóm | Tài liệu | Trạng thái | Markdown |", "|---|---|---|---|---|---|"]
    for s in reg:
        lines.append(f"| {s['id']} | {s.get('type')} | {s.get('category', '')} | {s.get('title', '')} "
                     f"| {s.get('status', '')} | {s.get('md') or s.get('url') or ''} |")
    by_cat: dict[str, int] = {}
    for s in reg:
        by_cat[s.get("category", "?")] = by_cat.get(s.get("category", "?"), 0) + 1
    lines += ["", "## Thống kê theo nhóm", ""] + [f"- {k}: {v}" for k, v in sorted(by_cat.items())]
    (ROOT / "sources" / "inventory.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
