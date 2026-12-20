"""LAB-14 — Kiểm tĩnh Dockerfile và .dockerignore bằng Python, không cần Docker daemon (LỜI GIẢI THAM KHẢO).

Mỗi mã lỗi ứng với một thực hành tốt trong bài giảng tuần 14 (mục 3.8 và Ví dụ 6):
  FROM_KHONG_GHIM   ảnh nền thiếu tag hoặc dùng `latest`, không có digest        [W139][W138]
  THIEU_WORKDIR     không có WORKDIR trước lệnh COPY/ADD đầu tiên                [W139][W136]
  CACHE_SAI_THU_TU  trước `RUN ... pip install -r` đầu tiên không chỉ chép tệp requirements*.txt  [W136]
  LO_BI_MAT_ENV     ENV đặt biến có tên giống bí mật (KEY, TOKEN, SECRET, PASSWORD, PASSWD) [W138][W139]
  CHEP_ENV          COPY/ADD chép `.env`, hoặc chép cả ngữ cảnh mà .dockerignore không loại `.env` [W140]
  CHAY_ROOT         không có USER, hoặc USER cuối là root/0                       [W138][W140]
  THIEU_CMD         không có CMD
  CMD_KHONG_EXEC    CMD cuối không ở dạng exec (mảng JSON)                        [W136][W139]
  CMD_SAI_BO_CUC    tệp .py / module mà CMD chạy không có ở WORKDIR sau các COPY  [W136][W159]
Bài chỉ xét Dockerfile một giai đoạn (một FROM); không hỗ trợ ký tự đại diện trong nguồn COPY.
"""
from __future__ import annotations

import json
import posixpath
import re
import shlex

_CAI_REQ = re.compile(r"(?:^|\s)(?:-r|--requirement)(?:\s|=|$)")
MA_LOI = ("CACHE_SAI_THU_TU", "CHAY_ROOT", "CHEP_ENV", "CMD_KHONG_EXEC", "CMD_SAI_BO_CUC",
          "FROM_KHONG_GHIM", "LO_BI_MAT_ENV", "THIEU_CMD", "THIEU_WORKDIR")
TEN_BI_MAT = re.compile(r"KEY|TOKEN|SECRET|PASSWORD|PASSWD", re.IGNORECASE)
MODULE = re.compile(r"^([A-Za-z_][\w.]*):[A-Za-z_]\w*$")          # dạng "app.main:app" của uvicorn


def phan_tich_dockerfile(text: str) -> list[tuple[str, str]]:
    """Trả [(LỆNH viết hoa, phần đối số)], bỏ dòng trống và chú thích '#', nối dòng kết thúc bằng '\\'."""
    lenh, dong_noi = [], ""
    for dong in text.splitlines():
        s = dong.strip()
        if not dong_noi and (not s or s.startswith("#")):
            continue
        if dong_noi and s.startswith("#"):            # chú thích nằm giữa lệnh nhiều dòng
            continue
        if s.endswith("\\"):
            dong_noi += s[:-1].strip() + " "
            continue
        day_du = (dong_noi + s).strip()
        dong_noi = ""
        if day_du:
            ten, _, doi_so = day_du.partition(" ")
            lenh.append((ten.upper(), doi_so.strip()))
    if dong_noi.strip():
        ten, _, doi_so = dong_noi.strip().partition(" ")
        lenh.append((ten.upper(), doi_so.strip()))
    return lenh


def _doi_so_copy(doi_so: str) -> tuple[list[str], str]:
    """Tách nguồn và đích của COPY/ADD (dạng thường hoặc mảng JSON), bỏ các cờ --chown=..., --from=..."""
    if doi_so.startswith("["):
        phan = json.loads(doi_so)
    else:
        phan = [p for p in shlex.split(doi_so) if not p.startswith("--")]
    return phan[:-1], phan[-1]


def _chuan_nguon(s: str) -> str:
    s = s.strip()
    while s.startswith("./"):
        s = s[2:]
    s = s.rstrip("/")
    return "" if s in ("", ".") else s


def _tuyet_doi(duong_dan: str, workdir: str) -> str:
    return posixpath.normpath(duong_dan if duong_dan.startswith("/") else posixpath.join(workdir, duong_dan))


def _co_trong_dockerignore(dockerignore: str | None, muc: str) -> bool:
    if dockerignore is None:
        return False
    dong = {d.strip() for d in dockerignore.splitlines() if d.strip() and not d.strip().startswith("#")}
    return muc in dong or f"**/{muc}" in dong


def kiem_dockerignore(text: str) -> list[str]:
    """Trả các mục bắt buộc còn thiếu trong .dockerignore, theo thứ tự ['.env', '.git'] [W140]."""
    return [m for m in (".env", ".git") if not _co_trong_dockerignore(text, m)]


def kiem_dockerfile(text: str, dockerignore: str | None = None) -> list[str]:
    """Trả danh sách mã lỗi (không trùng, sắp xếp tăng dần); [] nghĩa là đạt mọi quy tắc."""
    lenh = phan_tich_dockerfile(text)
    loi: set[str] = set()
    workdir, co_workdir = "/", False
    da_pip = False
    copy_truoc_pip: list[list[str]] = []
    cac_copy: list[tuple[list[str], str, bool]] = []  # (nguồn đã chuẩn hoá, đích tuyệt đối, đích là thư mục?)
    user_cuoi, cmd_cuoi, workdir_cmd = None, None, "/"
    for ten, doi_so in lenh:
        if ten == "FROM":
            phan = [p for p in doi_so.split() if not p.startswith("--")]
            anh = phan[0] if phan else ""
            ten_anh = anh.split("@")[0]
            tag = ten_anh.rsplit(":", 1)[1] if ":" in ten_anh.rsplit("/", 1)[-1] else None
            if "@" not in anh and (tag is None or tag == "latest"):
                loi.add("FROM_KHONG_GHIM")
        elif ten == "WORKDIR":
            workdir = _tuyet_doi(doi_so.strip().strip('"'), workdir)
            co_workdir = True
        elif ten in ("COPY", "ADD"):
            if not co_workdir:
                loi.add("THIEU_WORKDIR")
            nguon, dich = _doi_so_copy(doi_so)
            nguon = [_chuan_nguon(n) for n in nguon]
            la_thu_muc = dich.endswith("/") or dich in (".", "./")
            cac_copy.append((nguon, _tuyet_doi(dich, workdir), la_thu_muc))
            if not da_pip:
                copy_truoc_pip.append(nguon)
            for n in nguon:
                if posixpath.basename(n) == ".env":
                    loi.add("CHEP_ENV")
                if n == "" and not _co_trong_dockerignore(dockerignore, ".env"):
                    loi.add("CHEP_ENV")
        elif ten == "RUN":
            # chỉ xét lệnh cài từ tệp requirements (-r/--requirement); `pip install --upgrade pip` không tính
            if "pip install" in doi_so and _CAI_REQ.search(doi_so) and not da_pip:
                da_pip = True
                chi_req = all(re.fullmatch(r"requirements[^/]*\.txt", posixpath.basename(n) or "")
                              for ds in copy_truoc_pip for n in ds)
                co_req = any(re.fullmatch(r"requirements[^/]*\.txt", posixpath.basename(n) or "")
                             for ds in copy_truoc_pip for n in ds)
                if not (chi_req and co_req):
                    loi.add("CACHE_SAI_THU_TU")
        elif ten == "ENV" and doi_so.split():
            if "=" in doi_so.split()[0]:
                khoa = [t.split("=", 1)[0] for t in shlex.split(doi_so)]
            else:
                khoa = [doi_so.split()[0]]
            if any(TEN_BI_MAT.search(k) for k in khoa):
                loi.add("LO_BI_MAT_ENV")
        elif ten == "USER":
            user_cuoi = doi_so.split(":")[0].strip()
        elif ten == "CMD":
            cmd_cuoi, workdir_cmd = doi_so, workdir
    if user_cuoi is None or user_cuoi in ("root", "0"):
        loi.add("CHAY_ROOT")
    if cmd_cuoi is None:
        loi.add("THIEU_CMD")
    else:
        try:
            mang = json.loads(cmd_cuoi)
            exec_form = isinstance(mang, list) and bool(mang) and all(isinstance(x, str) for x in mang)
        except json.JSONDecodeError:
            exec_form = False
        if not exec_form:
            loi.add("CMD_KHONG_EXEC")
        else:
            tep = None
            for x in mang[1:]:
                if x.endswith(".py"):
                    tep = x
                    break
                m = MODULE.match(x)
                if m:
                    tep = m.group(1).replace(".", "/") + ".py"
                    break
            if tep is not None and not tep.startswith("/"):
                tep = posixpath.normpath(tep)
                dich_can = _tuyet_doi(tep, workdir_cmd)
                if not any(_anh_xa(tep, n, d, tm) == dich_can for ns, d, tm in cac_copy for n in ns):
                    loi.add("CMD_SAI_BO_CUC")
    return sorted(loi)


def _anh_xa(tep: str, nguon: str, dich: str, dich_la_thu_muc: bool) -> str | None:
    """Đường dẫn trong image của tệp `tep` (tương đối với ngữ cảnh dựng) sau `COPY nguon dich`, hoặc None.
    Nguồn là thư mục thì NỘI DUNG của nó được chép vào đích (app/main.py + `COPY ./app /code/app` -> /code/app/main.py)."""
    if nguon == "":
        return _tuyet_doi(tep, dich)
    if tep == nguon:
        return _tuyet_doi(posixpath.basename(tep), dich) if dich_la_thu_muc else dich
    if tep.startswith(nguon + "/"):
        return _tuyet_doi(tep[len(nguon) + 1:], dich)
    return None
