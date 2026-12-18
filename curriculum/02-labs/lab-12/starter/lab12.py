"""LAB-12 — Đánh giá RAG, chat memory và Gemini đa phương thức. MÃ KHỞI ĐẦU — sinh viên hoàn thiện
các hàm có TODO (xem README mục 3). Giữ nguyên tên hàm, chữ ký và các hằng số cho sẵn.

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
    # TODO (hang_dau_tien): viết mã ở đây
    raise NotImplementedError


def chi_so_mot_cau(tra_ve: Sequence[str], dung: Iterable[str], k: int) -> dict:
    """Hit@k, Recall@k, Precision@k (trên k phần tử đầu) và reciprocal rank (trên cả danh sách)."""
    # TODO (chi_so_mot_cau): viết mã ở đây
    raise NotImplementedError


def chi_so_truy_xuat(cac_cau: Sequence[tuple[Sequence[str], Iterable[str]]], k: int) -> dict:
    """Trung bình các chỉ số trên mọi câu (mỗi phần tử là cặp (tra_ve, dung))."""
    # TODO (chi_so_truy_xuat): viết mã ở đây
    raise NotImplementedError


def phan_vi(gia_tri: Iterable[float], q: float) -> float:
    """Phân vị q theo nội suy tuyến tính (như pandas quantile, interpolation='linear')."""
    # TODO (phan_vi): viết mã ở đây
    raise NotImplementedError


def tom_tat_do_tre(ms: Iterable[float]) -> dict:
    """Trung bình, p50, p95 của một danh sách độ trễ."""
    # TODO (tom_tat_do_tre): viết mã ở đây
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Nhiệm vụ 2 — Chấm câu trả lời và chạy bộ Evals
# ---------------------------------------------------------------------------
def cham_tu_khoa(muc: dict, tra_loi: str) -> bool:
    """Evaluator mã (Ví dụ 6): câu ngoài phạm vi phải đúng câu từ chối; câu khác phải chứa đủ từ khoá."""
    # TODO (cham_tu_khoa): viết mã ở đây
    raise NotImplementedError


def hang_bang_chung(muc: dict, cac_doan: Sequence[str]) -> int | None:
    """Hạng (từ 1) của đoạn đầu tiên chứa ít nhất một chuỗi bằng chứng; ngoài phạm vi -> None."""
    # TODO (hang_bang_chung): viết mã ở đây
    raise NotImplementedError


def tach_khang_dinh(tra_loi: str) -> list[str]:
    """Tách câu trả lời thành các khẳng định (4 bước trong README)."""
    # TODO (tach_khang_dinh): viết mã ở đây
    raise NotImplementedError


def giam_khao_gia_lap(khang_dinh: str, ngu_canh: str, nguong_tu: float = 0.5) -> bool:
    """Giám khảo tất định thay LLM: có căn cứ khi mọi con số có trong ngữ cảnh và
    tỉ lệ âm tiết của khẳng định có trong ngữ cảnh >= nguong_tu."""
    # TODO (giam_khao_gia_lap): viết mã ở đây
    raise NotImplementedError


def do_trung_thuc(tra_loi: str, cac_doan: Sequence[str],
                  giam_khao: Callable[[str, str], bool] = giam_khao_gia_lap) -> dict:
    """Faithfulness F = |V| / |S| (RAGAS), giám khảo chấm từng khẳng định trên ngữ cảnh ghép."""
    # TODO (do_trung_thuc): viết mã ở đây
    raise NotImplementedError


def cohen_kappa_nhi_phan(a: Sequence[int], b: Sequence[int]) -> dict:
    """p_o, p_e và kappa cho hai dãy nhãn 0/1 (công thức mục 3.6)."""
    # TODO (cohen_kappa_nhi_phan): viết mã ở đây
    raise NotImplementedError


def chay_bo_evals(he_thong: Callable[[dict], dict], bo_cau_hoi: Sequence[dict], k: int = 3,
                  dong_ho: Callable[[], float] = time.perf_counter) -> tuple[list[dict], dict]:
    """Chạy bộ câu hỏi vàng, trả (bảng từng câu, bảng tổng hợp) — cải biên `chay` của Ví dụ 6."""
    # TODO (chay_bo_evals): viết mã ở đây
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Nhiệm vụ 3 — Chat memory
# ---------------------------------------------------------------------------
def token_dau_vao(s: int, u: int, a: int, n: int, giu_luot: int | None = None) -> list[int]:
    """[T_1, ..., T_n]: T_i = s + (u + a) * min(i - 1, giu_luot) + u (giu_luot=None: giữ hết)."""
    # TODO (token_dau_vao): viết mã ở đây
    raise NotImplementedError


def cat_lich_su(tin_nhan: Sequence[BaseMessage], ngan_sach: int,
                dem_token: Callable[[BaseMessage], int] | None = None) -> list[BaseMessage]:
    """Cắt lịch sử theo ngân sách, giữ SystemMessage đầu, phần còn lại bắt đầu bằng HumanMessage.

    Dùng trim_messages của langchain-core (Ví dụ 1c bài giảng) với bộ đếm cộng theo từng tin nhắn.
    """
    # TODO (cat_lich_su): viết mã ở đây
    raise NotImplementedError


def tao_tro_ly(model, co_bo_nho: bool = True, system_prompt: str | None = None):
    """Agent không công cụ; có bộ nhớ ngắn hạn theo thread khi co_bo_nho=True (InMemorySaver)."""
    # TODO (tao_tro_ly): viết mã ở đây
    raise NotImplementedError


def hoi(tro_ly, noi_dung: str, thread_id: str) -> str:
    """Gửi một lượt hỏi trong thread `thread_id`, trả nội dung tin nhắn cuối."""
    # TODO (hoi): viết mã ở đây
    raise NotImplementedError


def lich_su_thread(tro_ly, thread_id: str) -> list[BaseMessage]:
    """Danh sách tin nhắn đã lưu của thread (rỗng nếu thread chưa có)."""
    # TODO (lich_su_thread): viết mã ở đây
    raise NotImplementedError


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
    # TODO (loai_tep): viết mã ở đây
    raise NotImplementedError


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
        """MIME phải được hỗ trợ (dùng loai_tep); ảnh cần rong và cao; PDF cần so_trang;
        âm thanh cần thoi_luong_giay. Thiếu -> ValueError. Hợp lệ -> trả self."""
        # TODO (_kiem_truong_theo_loai): viết mã ở đây
        raise NotImplementedError


class YeuCauGemini(BaseModel):
    model: str = Field(min_length=1)
    prompt: str = Field(min_length=1)
    system_instruction: str = ""
    tep: list[TepDinhKem] = Field(default_factory=list)


def uoc_luong_token_anh(rong: int, cao: int) -> int:
    """258 nếu cả hai chiều <= 384; ngược lại 258 x số ô (đơn vị cắt c = floor(min/1,5), làm tròn lên)."""
    # TODO (uoc_luong_token_anh): viết mã ở đây
    raise NotImplementedError


def uoc_luong_token(tep: TepDinhKem) -> int:
    """Ảnh: uoc_luong_token_anh; PDF: 258 x số trang; âm thanh: 32 x ceil(số giây)."""
    # TODO (uoc_luong_token): viết mã ở đây
    raise NotImplementedError


def kiem_tra_gioi_han(yc: YeuCauGemini) -> list[str]:
    """Danh sách mã lỗi (thứ tự theo MA_LOI, mỗi mã tối đa một lần); rỗng nếu hợp lệ."""
    # TODO (kiem_tra_gioi_han): viết mã ở đây
    raise NotImplementedError


def xay_yeu_cau(yc: YeuCauGemini) -> dict:
    """Bản mô tả yêu cầu: các phần tệp theo thứ tự, prompt văn bản ĐẶT SAU CÙNG [W110]."""
    # TODO (xay_yeu_cau): viết mã ở đây
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Nhiệm vụ 5 (tuỳ chọn) — so sánh hai cấu hình; tự chuyển tệp sang Files API
# ---------------------------------------------------------------------------
def so_sanh_hai_cau_hinh(dong_a: Sequence[dict], dong_b: Sequence[dict]) -> dict:
    """Câu từ đạt (A) thành không đạt (B) là hồi quy; ngược lại là cải thiện."""
    # TODO (so_sanh_hai_cau_hinh): viết mã ở đây
    raise NotImplementedError


def chuyen_sang_files_api(yc: YeuCauGemini) -> YeuCauGemini:
    """Chuyển dần ảnh/âm thanh inline (lớn trước, cùng cỡ thì theo tên) sang Files API đến khi vừa 20 MB."""
    # TODO (chuyen_sang_files_api): viết mã ở đây
    raise NotImplementedError
