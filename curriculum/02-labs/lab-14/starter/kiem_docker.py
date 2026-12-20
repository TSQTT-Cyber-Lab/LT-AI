"""LAB-14 — Kiểm tĩnh Dockerfile và .dockerignore bằng Python, không cần Docker daemon (KHUNG MÃ CHO SINH VIÊN).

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
Nhiệm vụ 4 trong README. Bài chỉ xét Dockerfile một giai đoạn (một FROM); không hỗ trợ ký tự đại diện trong nguồn COPY.
"""
from __future__ import annotations

import json
import posixpath
import re
import shlex

MA_LOI = ("CACHE_SAI_THU_TU", "CHAY_ROOT", "CHEP_ENV", "CMD_KHONG_EXEC", "CMD_SAI_BO_CUC",
          "FROM_KHONG_GHIM", "LO_BI_MAT_ENV", "THIEU_CMD", "THIEU_WORKDIR")
TEN_BI_MAT = re.compile(r"KEY|TOKEN|SECRET|PASSWORD|PASSWD", re.IGNORECASE)
MODULE = re.compile(r"^([A-Za-z_][\w.]*):[A-Za-z_]\w*$")          # dạng "app.main:app" của uvicorn


# ---------- Hàm phụ CHO SẴN (không cần sửa) ----------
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


# ---------- Phần bạn viết ----------
def phan_tich_dockerfile(text: str) -> list[tuple[str, str]]:
    """Trả [(LỆNH viết hoa, phần đối số)], bỏ dòng trống và chú thích '#', nối dòng kết thúc bằng '\\'."""
    raise NotImplementedError  # TODO


def kiem_dockerignore(text: str) -> list[str]:
    """Trả các mục bắt buộc còn thiếu trong .dockerignore, theo thứ tự ['.env', '.git']."""
    raise NotImplementedError  # TODO


def kiem_dockerfile(text: str, dockerignore: str | None = None) -> list[str]:
    """Trả danh sách mã lỗi (không trùng, sắp xếp tăng dần) theo bảng quy tắc của README; [] nghĩa là đạt."""
    raise NotImplementedError  # TODO
