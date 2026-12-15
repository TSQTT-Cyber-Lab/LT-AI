"""Tiện ích dùng chung cho các script của bộ khung môn học."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # thư mục môn học
COURSE_FILE = ROOT / "course.json"
BACKLOG_FILE = ROOT / "syllabus-backlog.json"
REGISTRY_FILE = ROOT / "sources" / "registry.json"
CLO_FILE = ROOT / "curriculum" / "00-syllabus" / "clo.json"

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")


def load_json(path: Path, default=None):
    if not path.exists():
        return default
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    tmp.replace(path)


def course() -> dict:
    data = load_json(COURSE_FILE)
    if data is None:
        sys.exit(f"Không tìm thấy {COURSE_FILE}. Hãy chạy script trong thư mục môn học.")
    return data


def registry() -> list[dict]:
    return load_json(REGISTRY_FILE, [])


def next_source_id(reg: list[dict], prefix: str) -> str:
    nums = [int(s["id"][1:]) for s in reg if s["id"].startswith(prefix) and s["id"][1:].isdigit()]
    return f"{prefix}{(max(nums) + 1 if nums else 1):02d}"


_BRACKET = re.compile(r"\[([^\[\]]+)\]")
_SRC_ID = re.compile(r"^[SWN]\d{2,3}$")


def citations(text: str) -> list[str]:
    """Trích các mã nguồn [S01], [W03, tr.5], [S01; N02] trong văn bản."""
    found = []
    for group in _BRACKET.findall(text):
        for tok in re.split(r"[;,]", group):
            tok = tok.strip()
            if _SRC_ID.match(tok):
                found.append(tok)
    return found


def slugify(text: str) -> str:
    import unicodedata

    text = text.replace("đ", "d").replace("Đ", "D")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text or "mon-hoc"
