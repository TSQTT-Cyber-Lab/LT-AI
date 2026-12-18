"""LAB-12 — Đánh giá RAG, chat memory và Gemini đa phương thức. LỜI GIẢI THAM KHẢO.

Chạy được ngoại tuyến: không cần mạng, khoá API hay GPU.
Gói dùng: langchain (create_agent), langchain-core (tin nhắn, trim_messages), langgraph
(InMemorySaver), pydantic, numpy chỉ dùng trong test.

Cải biên từ bài giảng tuần 12:
- `chi_so_truy_xuat`: công thức Hit@k, Recall@k, Precision@k, MRR ở mục 3.5 (Ví dụ 3).
- `phan_vi`: nội suy tuyến tính như `quantile` của pandas, mục 3.5 (Ví dụ 4).
- `cham_tu_khoa`, `hang_bang_chung`, `chay_bo_evals`: hàm `cham` và `chay` của `evals_rag.py` (Ví dụ 6).
- `do_trung_thuc`: chỉ số faithfulness F = |V|/|S| của RAGAS (mục 3.5), với giám khảo tất định thay LLM.
- `cohen_kappa_nhi_phan`: công thức mục 3.6 (Ví dụ 5).
- `token_dau_vao`: công thức T_i mục 3.2 (Ví dụ 2); `cat_lich_su`: Ví dụ 1(c); `tao_tro_ly`, `hoi`: Ví dụ 1(a).
- Phần đa phương thức: thông số bảng mục 3.3 và Ví dụ 2(c).
"""
from __future__ import annotations

import math
import re
import time
from typing import Callable, Iterable, Literal, Sequence

from langchain.agents import create_agent
from langchain_core.messages import BaseMessage, SystemMessage, trim_messages
from langgraph.checkpoint.memory import InMemorySaver
from pydantic import BaseModel, Field, model_validator

CAU_TU_CHOI = "Tài liệu nội bộ không có thông tin này."
LOAI_CAU = ("truc_tiep", "dien_dat_khac", "noi_tiep", "suy_luan", "ngoai_pham_vi")


# ---------------------------------------------------------------------------
# Nhiệm vụ 1 — Chỉ số truy xuất và độ trễ
# ---------------------------------------------------------------------------
def hang_dau_tien(tra_ve: Sequence[str], dung: Iterable[str]) -> int | None:
    """Hạng (từ 1) của phần tử đúng đầu tiên trong `tra_ve`; không có -> None."""
    dung = set(dung)
    if not dung:
        raise ValueError("Tập đoạn đúng rỗng (câu ngoài phạm vi không tính chỉ số truy xuất)")
    for i, x in enumerate(tra_ve, start=1):
        if x in dung:
            return i
    return None


def chi_so_mot_cau(tra_ve: Sequence[str], dung: Iterable[str], k: int) -> dict:
    """Hit@k, Recall@k, Precision@k (trên k phần tử đầu) và reciprocal rank (trên cả danh sách)."""
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        raise ValueError("k phải là số nguyên >= 1")
    dung = set(dung)
    if not dung:
        raise ValueError("Tập đoạn đúng rỗng")
    trung = dung & set(tra_ve[:k])                 # |G ∩ R^(k)|, đếm không trùng lặp
    h = hang_dau_tien(tra_ve, dung)
    return {"hit": 1.0 if trung else 0.0,
            "recall": len(trung) / len(dung),
            "precision": len(trung) / k,             # mẫu số luôn là k (công thức bài giảng)
            "rr": 0.0 if h is None else 1.0 / h}     # 1/∞ := 0 (TREC)


def chi_so_truy_xuat(cac_cau: Sequence[tuple[Sequence[str], Iterable[str]]], k: int) -> dict:
    """Trung bình các chỉ số trên mọi câu (mỗi phần tử là cặp (tra_ve, dung))."""
    if not cac_cau:
        raise ValueError("Không có câu nào")
    ds = [chi_so_mot_cau(tv, d, k) for tv, d in cac_cau]
    n = len(ds)
    return {"so_cau": n,
            "hit_at_k": sum(x["hit"] for x in ds) / n,
            "recall_at_k": sum(x["recall"] for x in ds) / n,
            "precision_at_k": sum(x["precision"] for x in ds) / n,
            "mrr": sum(x["rr"] for x in ds) / n}


def phan_vi(gia_tri: Iterable[float], q: float) -> float:
    """Phân vị q theo nội suy tuyến tính (như pandas quantile, interpolation='linear')."""
    x = sorted(float(v) for v in gia_tri)
    if not x:
        raise ValueError("Danh sách rỗng")
    if not 0 <= q <= 1:
        raise ValueError("q phải thuộc [0, 1]")
    h = (len(x) - 1) * q
    lo = math.floor(h)
    hi = min(lo + 1, len(x) - 1)
    return x[lo] + (h - lo) * (x[hi] - x[lo])


def tom_tat_do_tre(ms: Iterable[float]) -> dict:
    """Trung bình, p50, p95 của một danh sách độ trễ."""
    x = [float(v) for v in ms]
    if not x:
        raise ValueError("Danh sách rỗng")
    return {"trung_binh": sum(x) / len(x), "p50": phan_vi(x, 0.5), "p95": phan_vi(x, 0.95)}


# ---------------------------------------------------------------------------
# Nhiệm vụ 2 — Chấm câu trả lời và chạy bộ Evals
# ---------------------------------------------------------------------------
def _kiem_loai(muc: dict) -> str:
    loai = muc.get("loai")
    if loai not in LOAI_CAU:
        raise ValueError(f"Loại câu không hợp lệ: {loai!r}")
    return loai


def cham_tu_khoa(muc: dict, tra_loi: str) -> bool:
    """Evaluator mã (Ví dụ 6): câu ngoài phạm vi phải đúng câu từ chối; câu khác phải chứa đủ từ khoá."""
    if _kiem_loai(muc) == "ngoai_pham_vi":
        return tra_loi == CAU_TU_CHOI
    if not muc.get("tu_khoa"):
        raise ValueError("Câu trong phạm vi phải có ít nhất một từ khoá")
    return all(t.lower() in tra_loi.lower() for t in muc["tu_khoa"])


def hang_bang_chung(muc: dict, cac_doan: Sequence[str]) -> int | None:
    """Hạng (từ 1) của đoạn đầu tiên chứa ít nhất một chuỗi bằng chứng; ngoài phạm vi -> None."""
    if _kiem_loai(muc) == "ngoai_pham_vi":
        return None
    if not muc.get("bang_chung"):
        raise ValueError("Câu trong phạm vi phải có ít nhất một chuỗi bằng chứng")
    for i, d in enumerate(cac_doan, start=1):
        if any(b in d for b in muc["bang_chung"]):
            return i
    return None


_TRICH_DAN = re.compile(r"\s*\[\s*\d+(?:\s*,\s*\d+)*\s*\]")
_CAT_CAU = re.compile(r"(?<=[.;!?])\s+")
_SO = re.compile(r"\d+(?:[.,]\d+)*")


def tach_khang_dinh(tra_loi: str) -> list[str]:
    """Tách câu trả lời thành các khẳng định (4 bước trong README)."""
    s = _TRICH_DAN.sub("", tra_loi)                              # (1) bỏ dấu trích dẫn [1], [1, 2]
    phan = _CAT_CAU.split(s)                                     # (2) cắt sau . ; ! ? + khoảng trắng
    phan = [p.strip().rstrip(".;!?").strip() for p in phan]     # (3) làm sạch hai đầu
    return [p for p in phan if p]                                # (4) bỏ phần rỗng


def giam_khao_gia_lap(khang_dinh: str, ngu_canh: str, nguong_tu: float = 0.5) -> bool:
    """Giám khảo tất định thay LLM: có căn cứ khi mọi con số có trong ngữ cảnh và
    tỉ lệ âm tiết của khẳng định có trong ngữ cảnh >= nguong_tu."""
    so_kd = set(_SO.findall(khang_dinh))
    if not so_kd <= set(_SO.findall(ngu_canh)):
        return False
    tu_kd = set(re.findall(r"\w+", khang_dinh.lower()))
    if not tu_kd:
        return False
    tu_nc = set(re.findall(r"\w+", ngu_canh.lower()))
    return len(tu_kd & tu_nc) / len(tu_kd) >= nguong_tu


def do_trung_thuc(tra_loi: str, cac_doan: Sequence[str],
                  giam_khao: Callable[[str, str], bool] = giam_khao_gia_lap) -> dict:
    """Faithfulness F = |V| / |S| (RAGAS), giám khảo chấm từng khẳng định trên ngữ cảnh ghép."""
    S = tach_khang_dinh(tra_loi)
    if not S:
        raise ValueError("Câu trả lời không có khẳng định nào")
    ngu_canh = "\n\n".join(cac_doan)
    ket_qua = [bool(giam_khao(kd, ngu_canh)) for kd in S]
    V = sum(ket_qua)
    return {"so_khang_dinh": len(S), "co_can_cu": V, "F": V / len(S),
            "khong_can_cu": [kd for kd, ok in zip(S, ket_qua) if not ok]}


def cohen_kappa_nhi_phan(a: Sequence[int], b: Sequence[int]) -> dict:
    """p_o, p_e và kappa cho hai dãy nhãn 0/1 (công thức mục 3.6)."""
    a, b = list(a), list(b)
    if not a or len(a) != len(b):
        raise ValueError("Hai dãy nhãn phải khác rỗng và cùng độ dài")
    if any(x not in (0, 1) for x in a + b):
        raise ValueError("Nhãn chỉ nhận 0 hoặc 1")
    n = len(a)
    p_o = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    p_e = pa * pb + (1 - pa) * (1 - pb)
    if p_e == 1:
        raise ValueError("Kappa không xác định khi p_e = 1 (cả hai bên chỉ dùng một nhãn giống nhau)")
    return {"p_o": p_o, "p_e": p_e, "kappa": (p_o - p_e) / (1 - p_e)}


def chay_bo_evals(he_thong: Callable[[dict], dict], bo_cau_hoi: Sequence[dict], k: int = 3,
                  dong_ho: Callable[[], float] = time.perf_counter) -> tuple[list[dict], dict]:
    """Chạy bộ câu hỏi vàng, trả (bảng từng câu, bảng tổng hợp) — cải biên `chay` của Ví dụ 6."""
    if not bo_cau_hoi:
        raise ValueError("Bộ câu hỏi rỗng")
    if not isinstance(k, int) or k < 1:
        raise ValueError("k phải là số nguyên >= 1")
    dong = []
    for muc in bo_cau_hoi:
        loai = _kiem_loai(muc)
        t0 = dong_ho()
        kq = he_thong(muc)
        t1 = dong_ho()
        doan = list(kq["doan"])[:k]
        tra_loi = kq["tra_loi"]
        F = None
        if loai != "ngoai_pham_vi" and tra_loi != CAU_TU_CHOI:
            F = do_trung_thuc(tra_loi, doan)["F"]
        dong.append({"id": muc["id"], "loai": loai, "hang": hang_bang_chung(muc, doan),
                     "dung": cham_tu_khoa(muc, tra_loi), "F": F, "ms": (t1 - t0) * 1000})

    def tb(xs):
        xs = list(xs)
        return sum(xs) / len(xs) if xs else None

    trong = [d for d in dong if d["loai"] != "ngoai_pham_vi"]
    ngoai = [d for d in dong if d["loai"] == "ngoai_pham_vi"]
    tong = {"so_cau": len(dong),
            "hit_at_k": tb(1.0 if d["hang"] is not None else 0.0 for d in trong),
            "mrr": tb(1.0 / d["hang"] if d["hang"] is not None else 0.0 for d in trong),
            "ty_le_dung": tb(float(d["dung"]) for d in dong),
            "dung_trong_pv": tb(float(d["dung"]) for d in trong),
            "tu_choi_dung": tb(float(d["dung"]) for d in ngoai),
            "trung_thuc_tb": tb(d["F"] for d in dong if d["F"] is not None),
            "p50_ms": phan_vi([d["ms"] for d in dong], 0.5),
            "p95_ms": phan_vi([d["ms"] for d in dong], 0.95)}
    return dong, tong


# ---------------------------------------------------------------------------
# Nhiệm vụ 3 — Chat memory
# ---------------------------------------------------------------------------
def _so_nguyen_khong_am(*xs):
    for x in xs:
        if not isinstance(x, int) or isinstance(x, bool) or x < 0:
            raise ValueError("Tham số phải là số nguyên >= 0")


def token_dau_vao(s: int, u: int, a: int, n: int, giu_luot: int | None = None) -> list[int]:
    """[T_1, ..., T_n]: T_i = s + (u + a) * min(i - 1, giu_luot) + u (giu_luot=None: giữ hết)."""
    _so_nguyen_khong_am(s, u, a, n)
    if n < 1:
        raise ValueError("n phải >= 1")
    if giu_luot is not None:
        _so_nguyen_khong_am(giu_luot)
    return [s + (u + a) * ((i - 1) if giu_luot is None else min(i - 1, giu_luot)) + u
            for i in range(1, n + 1)]


def cat_lich_su(tin_nhan: Sequence[BaseMessage], ngan_sach: int,
                dem_token: Callable[[BaseMessage], int] | None = None) -> list[BaseMessage]:
    """Cắt lịch sử theo ngân sách, giữ SystemMessage đầu, phần còn lại bắt đầu bằng HumanMessage.

    Dùng trim_messages của langchain-core (Ví dụ 1c bài giảng) với bộ đếm cộng theo từng tin nhắn.
    """
    if not isinstance(ngan_sach, int) or isinstance(ngan_sach, bool) or ngan_sach < 0:
        raise ValueError("ngan_sach phải là số nguyên >= 0")
    dem = dem_token or (lambda m: 1)
    ds = list(tin_nhan)
    if ds and isinstance(ds[0], SystemMessage) and dem(ds[0]) > ngan_sach:
        raise ValueError("Ngân sách nhỏ hơn số token của system prompt")
    if not ds:
        return []
    return trim_messages(ds, max_tokens=ngan_sach, token_counter=lambda ms: sum(dem(m) for m in ms),
                         strategy="last", include_system=True, start_on="human")


def tao_tro_ly(model, co_bo_nho: bool = True, system_prompt: str | None = None):
    """Agent không công cụ; có bộ nhớ ngắn hạn theo thread khi co_bo_nho=True (InMemorySaver)."""
    return create_agent(model=model, tools=[], system_prompt=system_prompt,
                        checkpointer=InMemorySaver() if co_bo_nho else None)


def _cau_hinh(thread_id: str) -> dict:
    if not isinstance(thread_id, str) or not thread_id.strip():
        raise ValueError("thread_id phải là chuỗi khác rỗng")
    return {"configurable": {"thread_id": thread_id}}


def hoi(tro_ly, noi_dung: str, thread_id: str) -> str:
    """Gửi một lượt hỏi trong thread `thread_id`, trả nội dung tin nhắn cuối."""
    kq = tro_ly.invoke({"messages": [{"role": "user", "content": noi_dung}]}, _cau_hinh(thread_id))
    return kq["messages"][-1].content


def lich_su_thread(tro_ly, thread_id: str) -> list[BaseMessage]:
    """Danh sách tin nhắn đã lưu của thread (rỗng nếu thread chưa có)."""
    return list(tro_ly.get_state(_cau_hinh(thread_id)).values.get("messages", []))


# ---------------------------------------------------------------------------
# Nhiệm vụ 4 — Yêu cầu Gemini đa phương thức (không gọi mạng)
# ---------------------------------------------------------------------------
MB = 1024 * 1024                         # quy ước của bài (xem README)
GIOI_HAN_INLINE_BYTE = 20 * MB           # ảnh, âm thanh nhúng: tổng yêu cầu <= 20 MB [W110][W112]
GIOI_HAN_PDF_BYTE = 50 * MB              # PDF: <= 50 MB, cả nhúng lẫn Files API [W111]
GIOI_HAN_PDF_TRANG = 1000                # PDF: <= 1000 trang [W111]
SO_ANH_TOI_DA = 3600                     # tối đa 3.600 tệp ảnh mỗi yêu cầu [W110]
AM_THANH_TOI_DA_GIAY = 9.5 * 3600        # tối đa 9,5 giờ âm thanh mỗi prompt [W112]
TOKEN_MOI_O_ANH = 258                    # [W110]
NGUONG_ANH_NHO = 384                     # [W110]
TOKEN_MOI_TRANG_PDF = 258                # [W111]
TOKEN_MOI_GIAY_AM_THANH = 32             # [W112]

MIME_ANH = frozenset({"image/png", "image/jpeg", "image/webp", "image/heic", "image/heif"})   # [W110]
MIME_PDF = frozenset({"application/pdf"})                                                     # [W111]
MIME_AM_THANH = frozenset({"audio/wav", "audio/mp3", "audio/aiff", "audio/aac", "audio/ogg",
                           "audio/flac", "audio/mpeg", "audio/m4a", "audio/l16", "audio/opus",
                           "audio/alaw", "audio/mulaw", "audio/webm"})                         # [W112]
MA_LOI = ("VUOT_20MB_INLINE", "PDF_VUOT_50MB", "PDF_VUOT_1000_TRANG", "VUOT_3600_ANH",
          "AM_THANH_VUOT_9_5_GIO")


def loai_tep(mime_type: str) -> str:
    """'anh', 'pdf' hoặc 'am_thanh' (so không phân biệt hoa thường); MIME khác -> ValueError."""
    m = str(mime_type).strip().lower()
    if m in MIME_ANH:
        return "anh"
    if m in MIME_PDF:
        return "pdf"
    if m in MIME_AM_THANH:
        return "am_thanh"
    raise ValueError(f"MIME không hỗ trợ: {mime_type!r}")


class TepDinhKem(BaseModel):
    ten: str = Field(min_length=1)
    mime_type: str
    so_byte: int = Field(ge=0)
    cach_gui: Literal["inline", "files_api"] = "inline"
    rong: int | None = Field(default=None, ge=1)
    cao: int | None = Field(default=None, ge=1)
    so_trang: int | None = Field(default=None, ge=1)
    thoi_luong_giay: float | None = Field(default=None, gt=0)

    @model_validator(mode="after")
    def _kiem_truong_theo_loai(self):
        loai = loai_tep(self.mime_type)          # ValueError -> pydantic ValidationError
        if loai == "anh" and (self.rong is None or self.cao is None):
            raise ValueError("Ảnh cần rong và cao")
        if loai == "pdf" and self.so_trang is None:
            raise ValueError("PDF cần so_trang")
        if loai == "am_thanh" and self.thoi_luong_giay is None:
            raise ValueError("Âm thanh cần thoi_luong_giay")
        return self


class YeuCauGemini(BaseModel):
    model: str = Field(min_length=1)
    prompt: str = Field(min_length=1)
    system_instruction: str = ""
    tep: list[TepDinhKem] = Field(default_factory=list)


def uoc_luong_token_anh(rong: int, cao: int) -> int:
    """258 nếu cả hai chiều <= 384; ngược lại 258 x số ô (đơn vị cắt c = floor(min/1,5), làm tròn lên)."""
    for x in (rong, cao):
        if not isinstance(x, int) or isinstance(x, bool) or x < 1:
            raise ValueError("Kích thước ảnh phải là số nguyên >= 1")
    if rong <= NGUONG_ANH_NHO and cao <= NGUONG_ANH_NHO:
        return TOKEN_MOI_O_ANH
    c = max(1, (2 * min(rong, cao)) // 3)         # floor(m / 1,5) = floor(2m / 3), tính bằng số nguyên
    return TOKEN_MOI_O_ANH * (-(-rong // c)) * (-(-cao // c))


def uoc_luong_token(tep: TepDinhKem) -> int:
    loai = loai_tep(tep.mime_type)
    if loai == "anh":
        return uoc_luong_token_anh(tep.rong, tep.cao)
    if loai == "pdf":
        return TOKEN_MOI_TRANG_PDF * tep.so_trang
    return TOKEN_MOI_GIAY_AM_THANH * math.ceil(tep.thoi_luong_giay)


def _byte_inline(yc: YeuCauGemini) -> int:
    return (len(yc.prompt.encode("utf-8")) + len(yc.system_instruction.encode("utf-8"))
            + sum(t.so_byte for t in yc.tep
                  if t.cach_gui == "inline" and loai_tep(t.mime_type) in ("anh", "am_thanh")))


def kiem_tra_gioi_han(yc: YeuCauGemini) -> list[str]:
    """Danh sách mã lỗi (thứ tự theo MA_LOI, mỗi mã tối đa một lần); rỗng nếu hợp lệ."""
    loi = set()
    if _byte_inline(yc) > GIOI_HAN_INLINE_BYTE:
        loi.add("VUOT_20MB_INLINE")
    pdf = [t for t in yc.tep if loai_tep(t.mime_type) == "pdf"]
    if any(t.so_byte > GIOI_HAN_PDF_BYTE for t in pdf):
        loi.add("PDF_VUOT_50MB")
    if any(t.so_trang > GIOI_HAN_PDF_TRANG for t in pdf):
        loi.add("PDF_VUOT_1000_TRANG")
    if sum(loai_tep(t.mime_type) == "anh" for t in yc.tep) > SO_ANH_TOI_DA:
        loi.add("VUOT_3600_ANH")
    if sum(t.thoi_luong_giay for t in yc.tep if loai_tep(t.mime_type) == "am_thanh") > AM_THANH_TOI_DA_GIAY:
        loi.add("AM_THANH_VUOT_9_5_GIO")
    return [m for m in MA_LOI if m in loi]


def xay_yeu_cau(yc: YeuCauGemini) -> dict:
    """Bản mô tả yêu cầu: các phần tệp theo thứ tự, prompt văn bản ĐẶT SAU CÙNG [W110]."""
    loi = kiem_tra_gioi_han(yc)
    if loi:
        raise ValueError(f"Yêu cầu vượt giới hạn: {loi}")
    contents = [{"loai": "tep", "ten": t.ten, "mime_type": t.mime_type.strip().lower(),
                 "cach_gui": t.cach_gui} for t in yc.tep]
    contents.append({"loai": "van_ban", "text": yc.prompt})
    return {"model": yc.model, "system_instruction": yc.system_instruction,
            "contents": contents, "token_tep": sum(uoc_luong_token(t) for t in yc.tep)}


# ---------------------------------------------------------------------------
# Nhiệm vụ 5 (tuỳ chọn) — so sánh hai cấu hình; tự chuyển tệp sang Files API
# ---------------------------------------------------------------------------
def so_sanh_hai_cau_hinh(dong_a: Sequence[dict], dong_b: Sequence[dict]) -> dict:
    """Câu từ đạt (A) thành không đạt (B) là hồi quy; ngược lại là cải thiện."""
    ids_a = [d["id"] for d in dong_a]
    b = {d["id"]: d for d in dong_b}
    if len(set(ids_a)) != len(ids_a) or set(ids_a) != set(b) or len(b) != len(dong_b):
        raise ValueError("Hai bảng phải có cùng tập id, không trùng")
    return {"hoi_quy": [d["id"] for d in dong_a if d["dung"] and not b[d["id"]]["dung"]],
            "cai_thien": [d["id"] for d in dong_a if not d["dung"] and b[d["id"]]["dung"]]}


def chuyen_sang_files_api(yc: YeuCauGemini) -> YeuCauGemini:
    """Chuyển dần ảnh/âm thanh inline (lớn trước, cùng cỡ thì theo tên) sang Files API đến khi vừa 20 MB."""
    moi = yc.model_copy(deep=True)
    ung_vien = sorted((t for t in moi.tep
                       if t.cach_gui == "inline" and loai_tep(t.mime_type) in ("anh", "am_thanh")),
                      key=lambda t: (-t.so_byte, t.ten))
    for t in ung_vien:
        if _byte_inline(moi) <= GIOI_HAN_INLINE_BYTE:
            break
        t.cach_gui = "files_api"
    if _byte_inline(moi) > GIOI_HAN_INLINE_BYTE:
        raise ValueError("Prompt và system instruction đã vượt 20 MB")
    return moi
