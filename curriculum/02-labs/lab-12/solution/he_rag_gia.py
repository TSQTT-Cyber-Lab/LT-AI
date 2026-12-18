"""he_rag_gia.py — hệ RAG giả lập của Ví dụ 6, bài giảng tuần 12 (CHO SẴN, không sửa).

Cải biên từ `kho_rag.py` (bài giảng tuần 11) và `he_thong` trong `evals_rag.py` (bài giảng
tuần 12, Ví dụ 6): giữ nguyên cách chia đoạn, embedding `NhungTuiAmTiet`, ngưỡng từ chối và
bước "sinh" giả lập (trích câu trùng nhiều âm tiết nhất với truy vấn, ghi số đoạn). Thay đổi
duy nhất: đóng gói thành hàm `tao_he_thong(...)` trả về một hàm `he_thong(muc) -> dict` để
`chay_bo_evals` của bạn gọi; kết quả trả về là nội dung các đoạn (chuỗi) thay vì Document.

Chạy ngoại tuyến, không cần mạng hay khoá API. Kho mặc định: ../du_lieu/kho-tuan12/.
"""
from __future__ import annotations

import re
from pathlib import Path

from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter

from nhung_gia import NhungTuiAmTiet

KHO_MAC_DINH = Path(__file__).resolve().parent.parent / "du_lieu" / "kho-tuan12"
CAU_TU_CHOI = "Tài liệu nội bộ không có thông tin này."


def dung_kho(thu_muc: str | Path = KHO_MAC_DINH, chunk_size: int = 200, chunk_overlap: int = 40):
    """Như kho_rag.dung_kho (tuần 11): trả (danh sách chunk, vector store)."""
    docs = [Document(page_content=p.read_text(encoding="utf-8"), metadata={"source": p.name})
            for p in sorted(Path(thu_muc).glob("*.md"))]
    sp = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap,
                                        add_start_index=True)
    chunks = sp.split_documents(docs)
    for i, c in enumerate(chunks):
        c.metadata["chunk_id"] = f"{c.metadata['source']}#{i}"
    vs = InMemoryVectorStore(NhungTuiAmTiet())
    vs.add_documents(chunks)
    return chunks, vs


def _am_tiet(s: str) -> set[str]:
    return set(re.findall(r"\w+", s.lower()))


def tao_he_thong(nguong: float = 0.25, dung_lich_su: bool = False, k: int = 3,
                 chunk_size: int = 200, chunk_overlap: int = 40, thu_muc: str | Path = KHO_MAC_DINH):
    """Trả hàm he_thong(muc) -> {"tra_loi": str, "doan": [nội dung top-k], "diem": [điểm top-k]}.

    Cấu hình A của Ví dụ 6: nguong=0.25, dung_lich_su=False.
    Cấu hình B của Ví dụ 6: nguong=0.27, dung_lich_su=True.
    """
    _, vs = dung_kho(thu_muc, chunk_size, chunk_overlap)

    def he_thong(muc: dict) -> dict:
        lich_su = list(muc.get("lich_su", []))
        truy_van = " ".join(lich_su + [muc["cau_hoi"]]) if dung_lich_su else muc["cau_hoi"]
        kq = vs.similarity_search_with_score(truy_van, k=k)
        doan = [d.page_content for d, _ in kq]
        diem = [s for _, s in kq]
        if kq[0][1] < nguong:
            return {"tra_loi": CAU_TU_CHOI, "doan": doan, "diem": diem}
        ung_vien = [(len(_am_tiet(cau) & _am_tiet(truy_van)), -i, cau, i + 1)
                    for i, (d, _) in enumerate(kq)
                    for cau in re.split(r"(?<=[.;])\s+", d.page_content.split("\n\n", 1)[-1])]
        _, _, cau, so = max(ung_vien)
        return {"tra_loi": f"{cau} [{so}]", "doan": doan, "diem": diem}

    return he_thong
