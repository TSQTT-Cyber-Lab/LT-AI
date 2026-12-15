"""Kiểm chứng tự động — agent KHÔNG được đánh dấu hoàn thành nếu script này chưa PASS.

    python scripts/verify.py ID            # kiểm một hạng mục, ví dụ LEC-03, ASM-A2
    python scripts/verify.py ID --review   # thêm điều kiện: reviews/ID.md có "VERDICT: PASS"
    python scripts/verify.py all           # kiểm mọi hạng mục đã done/review

Thoát mã 0 = PASS, 1 = FAIL. Cảnh báo (!) không làm FAIL.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

from _lib import BACKLOG_FILE, CLO_FILE, ROOT, citations, course, load_json, registry

SECTIONS = {
    "syllabus": ["Thông tin chung", "Mô tả", "Mục tiêu", "Chuẩn đầu ra", "Nội dung", "Phương pháp", "Đánh giá",
                 "Tài liệu"],
    "lecture": ["Mục tiêu", "Nội dung", "Ví dụ", "Tóm tắt", "Câu hỏi ôn tập", "Tài liệu tham khảo"],
    "lab": ["Mục tiêu", "Yêu cầu", "Hướng dẫn", "Sản phẩm nộp", "Tiêu chí"],
    "research": ["Tóm tắt", "Khoảng trống", "Đề xuất"],
    "source": ["Tổng quan", "Độ phủ", "Khoảng trống"],
}
GAP_MARK = "[Cần bổ sung"


class Report:
    def __init__(self, title):
        self.title, self.fails, self.warns, self.oks = title, [], [], []

    def ok(self, cond, msg, warn_only=False):
        if cond:
            self.oks.append(msg)
        elif warn_only:
            self.warns.append(msg)
        else:
            self.fails.append(msg)
        return cond

    def print(self):
        print(f"== {self.title} ==")
        for m in self.oks:
            print(f"  ✓ {m}")
        for m in self.warns:
            print(f"  ! {m}")
        for m in self.fails:
            print(f"  ✗ {m}")
        print(f"  => {'PASS' if not self.fails else 'FAIL'} ({len(self.fails)} lỗi, {len(self.warns)} cảnh báo)\n")
        return not self.fails


def nfc(s):
    return unicodedata.normalize("NFC", s).lower()


def headings(text):
    return [nfc(l.lstrip("#").strip()) for l in text.splitlines() if l.startswith("#")]


def frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    data = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                v = v.strip()
                if v.startswith("[") and v.endswith("]"):
                    v = [x.strip().strip("'\"") for x in v[1:-1].split(",") if x.strip()]
                data[k.strip()] = v
    return data


def check_text(r, path: Path, kind: str, need_cites=True):
    if not r.ok(path.exists(), f"Tồn tại {path.relative_to(ROOT).as_posix()}"):
        return None
    text = path.read_text(encoding="utf-8")
    hs = headings(text)
    for sec in SECTIONS.get(kind, []):
        r.ok(any(nfc(sec) in h for h in hs), f"Có mục '{sec}'")
    cites = citations(text)
    known = {s["id"] for s in registry()}
    if need_cites:
        r.ok(len(cites) > 0, f"Có trích dẫn nguồn ({len(cites)})")
    missing = sorted(set(cites) - known)
    r.ok(not missing, f"Mọi mã trích dẫn có trong registry {missing or ''}")
    gaps = text.count(GAP_MARK)
    r.ok(gaps == 0, f"Không còn đánh dấu '{GAP_MARK}…]' (hiện có {gaps})", warn_only=True)
    if "```mermaid" in text:
        r.ok(text.count("```") % 2 == 0, "Khối code/mermaid đóng mở cân bằng")
    r.ok(text.count("$$") % 2 == 0, "Công thức LaTeX $$ đóng mở cân bằng")
    return text


def check_syllabus(r, it):
    c = course()
    check_text(r, ROOT / it["output"], "syllabus")
    clo = load_json(CLO_FILE)
    if not r.ok(clo is not None, "Có clo.json (dữ liệu máy đọc của đề cương)"):
        return
    ids = [x["id"] for x in clo.get("clos", [])]
    r.ok(len(ids) >= 3, f"Có ≥3 CLO ({len(ids)})")
    r.ok(all(1 <= int(x.get("bloom_level", 0)) <= 6 for x in clo["clos"]), "Mọi CLO có bloom_level 1–6")
    r.ok(all(x.get("plos") for x in clo["clos"]), "Mọi CLO ánh xạ ≥1 PLO", warn_only=True)
    weeks = clo.get("weeks", [])
    r.ok(len(weeks) == int(c["weeks"]), f"Số tuần = {c['weeks']} ({len(weeks)})")
    taught = {x for w in weeks for x in w.get("clos", [])}
    r.ok(taught <= set(ids), f"CLO trong kế hoạch tuần hợp lệ {sorted(taught - set(ids)) or ''}")
    r.ok(set(ids) <= taught, f"Mọi CLO được dạy ở ≥1 tuần {sorted(set(ids) - taught) or ''}")
    r.ok(all(w.get("sources") for w in weeks), "Mọi tuần có nguồn tài liệu", warn_only=True)
    asm = clo.get("assessments", {})
    r.ok(set(asm) == set(c["assessments"]), f"Thành phần đánh giá khớp course.json {sorted(c['assessments'])}")
    total = sum(float(v.get("weight", 0)) for v in asm.values())
    r.ok(abs(total - 100) < 1e-6, f"Tổng trọng số A1+A2+A3 = 100% ({total:g})")
    for k, v in asm.items():
        if k in c["assessments"]:
            r.ok(float(v.get("weight", -1)) == float(c["assessments"][k]["weight"]),
                 f"Trọng số {k} khớp course.json ({v.get('weight')} vs {c['assessments'][k]['weight']})")
    assessed = {x for v in asm.values() for x in v.get("clos", [])}
    r.ok(set(ids) <= assessed, f"Mọi CLO được đánh giá ở ≥1 thành phần {sorted(set(ids) - assessed) or ''}")


def check_lecture(r, it):
    text = check_text(r, ROOT / it["output"], "lecture")
    if text is None:
        return
    fm = frontmatter(text)
    r.ok(fm.get("id") == it["id"], f"Frontmatter id = {it['id']}")
    clos = fm.get("clos") or []
    r.ok(bool(clos), "Frontmatter có danh sách clos")
    if it.get("clos"):
        r.ok(set(clos) <= set(it["clos"]), f"CLO của bài ⊆ CLO tuần {it['clos']}", warn_only=True)
    r.ok(len(text) > 6000, f"Độ dài bài giảng đủ chi tiết ({len(text)} ký tự > 6000)", warn_only=True)


def check_lab(r, it):
    d = ROOT / it["output"]
    check_text(r, d / "README.md", "lab", need_cites=False)
    c = course()
    if c.get("has_code"):
        r.ok((d / "starter").is_dir(), "Có thư mục starter/")
        r.ok((d / "solution").is_dir(), "Có thư mục solution/")
        tests = list((d / "tests").glob("test_*.py")) if (d / "tests").is_dir() else []
        if r.ok(bool(tests), f"Có test tự động tests/test_*.py ({len(tests)})"):
            res = subprocess.run([sys.executable, "-m", "pytest", "-q", str(d / "tests")], cwd=d,
                                 capture_output=True, text=True, encoding="utf-8", errors="replace")
            tail = (res.stdout or res.stderr).strip().splitlines()[-1:] or [""]
            r.ok(res.returncode == 0, f"Lời giải vượt qua 100% test ({tail[0]})")
    else:
        r.ok((d / "dap-an.md").exists(), "Có dap-an.md (đáp án/hướng dẫn chấm)")


def check_assessment(r, it):
    d = ROOT / it["output"]
    comp = it["id"].split("-", 1)[1]
    for f in ["de-bai.md", "dap-an.md", "rubric.md", "spec.json"]:
        r.ok((d / f).exists(), f"Có {f}")
    spec = load_json(d / "spec.json")
    clo = load_json(CLO_FILE, {})
    if not spec:
        return
    items = spec.get("items", [])
    total = sum(float(x.get("points", 0)) for x in items)
    r.ok(abs(total - float(spec.get("total_points", 10))) < 1e-6 and abs(total - 10) < 1e-6,
         f"Tổng điểm = 10 ({total:g})")
    allowed = set(clo.get("assessments", {}).get(comp, {}).get("clos", []))
    used = {x.get("clo") for x in items}
    r.ok(used <= allowed, f"CLO của câu hỏi thuộc phạm vi {comp} {sorted(used - allowed) or ''}")
    r.ok(allowed <= used, f"Mọi CLO của {comp} đều có câu hỏi {sorted(allowed - used) or ''}")
    r.ok(all(1 <= int(x.get("bloom", 0)) <= 6 for x in items), "Mọi câu có mức Bloom 1–6")
    r.ok(max((int(x.get("bloom", 0)) for x in items), default=0) >= 3, "Có câu ở mức Bloom ≥3 (vận dụng)",
         warn_only=True)
    for fname in ["de-bai.md", "dap-an.md"]:
        p = d / fname
        if p.exists():
            t = p.read_text(encoding="utf-8")
            miss = [x["id"] for x in items if not re.search(rf"\b{re.escape(x['id'])}\b", t)]
            r.ok(not miss, f"{fname} chứa đủ mã câu {miss or ''}")


def check_slides(r, it):
    r.ok(bool(it.get("artifact_url")), "Đã ghi link thiết kế Canva vào artifact_url")
    r.ok((ROOT / it["output"]).exists(), "Có file mô tả slide (outline + link + export)", warn_only=True)


def check_source(r, it):
    reg = registry()
    r.ok(len(reg) > 0, f"Registry có nguồn ({len(reg)})")
    r.ok((ROOT / "sources" / "inventory.md").exists(), "Có sources/inventory.md")
    pend = [s["id"] for s in reg if s.get("status") in {"needs_conversion", "needs_transcript"}]
    r.ok(not pend, f"Mọi nguồn đã chuyển đổi/phiên âm {pend or ''}", warn_only=True)
    check_text(r, ROOT / it["output"], "source")


def check_research(r, it):
    check_text(r, ROOT / it["output"], "research")
    types = {s.get("type") for s in registry()}
    r.ok("notebooklm" in types, "Có nguồn trích xuất NotebookLM (N..)", warn_only=True)
    r.ok("web" in types, "Có nguồn web Perplexity (W..)", warn_only=True)


def check_final(r, it):
    out = ROOT / "exports"
    files = list(out.glob("*.docx")) + list(out.glob("*.pdf")) if out.is_dir() else []
    r.ok(bool(files), f"Có file xuất DOCX/PDF trong exports/ ({len(files)})")
    r.ok((ROOT / "curriculum" / "00-syllabus" / "ma-tran-tong-hop.md").exists(),
         "Có ma trận tổng hợp CLO × Bài giảng × Bài tập × Đánh giá")


CHECKS = {"syllabus": check_syllabus, "lecture": check_lecture, "lab": check_lab, "assessment": check_assessment,
          "slides": check_slides, "source": check_source, "research": check_research, "final": check_final}


def verify(it, need_review=False) -> bool:
    r = Report(f"{it['id']} [{it['category']}] {it['title']}")
    CHECKS[it["category"]](r, it)
    if need_review:
        rv = ROOT / "reviews" / f"{it['id']}.md"
        txt = rv.read_text(encoding="utf-8") if rv.exists() else ""
        m = re.search(r"^VERDICT:\s*(PASS|REVISE)\s*$", txt, re.M)
        r.ok(bool(m) and m.group(1) == "PASS", f"Phản biện độc lập kết luận PASS (reviews/{it['id']}.md)")
    return r.print()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("id")
    ap.add_argument("--review", action="store_true")
    args = ap.parse_args()
    items = load_json(BACKLOG_FILE, [])
    if args.id == "all":
        sel = [i for i in items if i["status"] in {"done", "review", "needs_approval"}]
        ok = all([verify(i, args.review) for i in sel])
    else:
        match = [i for i in items if i["id"] == args.id]
        if not match:
            raise SystemExit(f"Không có hạng mục {args.id}")
        ok = verify(match[0], args.review)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
