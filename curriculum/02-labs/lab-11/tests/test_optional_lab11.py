"""Bộ test TUỲ CHỌN của LAB-11 (nhiệm vụ 4) — không tính điểm tiêu chí A."""
import json
from pathlib import Path

import pytest
from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter

import lab11
from nhung_gia import NhungTuiAmTiet

LAB = Path(__file__).resolve().parent.parent
KHO = LAB / "du_lieu" / "kho"
VANG = json.loads((LAB / "du_lieu" / "cau_hoi_vang.json").read_text(encoding="utf-8"))["cau_hoi"]


@pytest.fixture(scope="module")
def docs():
    return [Document(page_content=p.read_text(encoding="utf-8"), metadata={"source": p.name})
            for p in sorted(KHO.glob("*.md"))]


def _kho_200_40():
    sp = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=40, add_start_index=True)
    vs = InMemoryVectorStore(NhungTuiAmTiet())
    vs.add_documents(sp.split_documents([Document(page_content=p.read_text(encoding="utf-8"),
                                                  metadata={"source": p.name})
                                         for p in sorted(KHO.glob("*.md"))]))
    return vs


def test_bang_thi_nghiem_cau_truc_va_thu_tu_dong(docs):
    bang = lab11.bang_thi_nghiem(docs, [(200, 40), (60, 20)], [1, 3], VANG, NhungTuiAmTiet())
    assert [(r["chunk_size"], r["chunk_overlap"], r["k"]) for r in bang] == [
        (200, 40, 1), (200, 40, 3), (60, 20, 1), (60, 20, 3)]
    assert [r["so_chunk"] for r in bang] == [7, 7, 30, 30]
    assert set(bang[0]) == {"chunk_size", "chunk_overlap", "k", "so_chunk", "hit_at_k", "mrr"}


def test_bang_thi_nghiem_so_lieu(docs):
    bang = lab11.bang_thi_nghiem(docs, [(100, 0), (60, 20)], [1, 3], VANG, NhungTuiAmTiet())
    hit = [round(r["hit_at_k"], 4) for r in bang]
    mrr = [round(r["mrr"], 4) for r in bang]
    assert hit == [round(4 / 6, 4), round(5 / 6, 4), round(2 / 6, 4), round(4 / 6, 4)]
    assert mrr == [round(4 / 6, 4), round((4 + 1 / 3) / 6, 4), round(2 / 6, 4), round(3 / 6, 4)]
    for r in bang:                                   # MRR@k không vượt Hit@k; Hit@k không giảm theo k
        assert r["mrr"] <= r["hit_at_k"] + 1e-12
    assert bang[1]["hit_at_k"] >= bang[0]["hit_at_k"] and bang[3]["hit_at_k"] >= bang[2]["hit_at_k"]


def test_ty_le_tu_choi_theo_nguong(docs):
    vs = _kho_200_40()
    # top-1: Q7 = 0,2105 (Ví dụ 4b), Q8 = 0,3198; trong phạm vi: Q4 0,4261, Q6 0,5657, Q5 0,5988,
    # Q1 0,6680 (bốn câu này < 0,70), Q3 0,7158, Q2 0,7628
    assert lab11.ty_le_tu_choi(vs, VANG, 3, 0.20) == {"chan_dung": 0.0, "chan_nham": 0.0}
    assert lab11.ty_le_tu_choi(vs, VANG, 3, 0.30) == {"chan_dung": 0.5, "chan_nham": 0.0}
    assert lab11.ty_le_tu_choi(vs, VANG, 3, 0.35) == {"chan_dung": 1.0, "chan_nham": 0.0}
    assert lab11.ty_le_tu_choi(vs, VANG, 3, 0.70) == {"chan_dung": 1.0, "chan_nham": pytest.approx(4 / 6)}


def test_ty_le_tu_choi_nhom_rong(docs):
    vs = _kho_200_40()
    chi_trong = [c for c in VANG if c["nguon"] is not None]
    assert lab11.ty_le_tu_choi(vs, chi_trong, 3, 0.35)["chan_dung"] is None
