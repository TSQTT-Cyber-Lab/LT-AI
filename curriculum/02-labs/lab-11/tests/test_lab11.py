"""Bộ test BẮT BUỘC của LAB-11 (nhiệm vụ 1–3). Chạy ngoại tuyến, không cần khoá API.

Số liệu kỳ vọng lấy từ bài giảng tuần 11 (Ví dụ 1, 2, 3, 4, 4b, 5) — dùng embedding
"đồ chơi" NhungTuiAmTiet của bài giảng (tệp nhung_gia.py, đã cho sẵn) — hoặc tính tay
trên các ví dụ nhỏ dựng ngay trong test.
"""
import json
import math
from pathlib import Path

import numpy as np
import pytest
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter

import lab11
from nhung_gia import NhungTuiAmTiet

LAB = Path(__file__).resolve().parent.parent
KHO = LAB / "du_lieu" / "kho"
VANG = json.loads((LAB / "du_lieu" / "cau_hoi_vang.json").read_text(encoding="utf-8"))["cau_hoi"]


# --- Dữ liệu tham chiếu dựng ngay trong test (theo kho_rag.py của bài giảng), để test của
# nhiệm vụ này không phụ thuộc hàm của nhiệm vụ khác: hàm nào sai thì chỉ test của hàm đó trượt.
def _docs_tham_chieu():
    ds = []
    for p in sorted(KHO.glob("*.md")):
        text = p.read_text(encoding="utf-8")
        ds.append(Document(page_content=text,
                           metadata={"source": p.name, "tieu_de": text.splitlines()[0][2:].strip()}))
    return ds


def _chunks_tham_chieu(s=200, o=40):
    sp = RecursiveCharacterTextSplitter(chunk_size=s, chunk_overlap=o, add_start_index=True)
    chunks = sp.split_documents(_docs_tham_chieu())
    for i, c in enumerate(chunks):
        c.metadata["chunk_id"] = f"{c.metadata['source']}#{i}"
    return chunks


def _kho_tham_chieu(s=200, o=40, embedding=None):
    vs = InMemoryVectorStore(embedding or NhungTuiAmTiet())
    vs.add_documents(_chunks_tham_chieu(s, o))
    return vs


@pytest.fixture(scope="module")
def docs():
    return _docs_tham_chieu()


@pytest.fixture(scope="module")
def kho_do_choi():
    """Kho như Ví dụ 3 của bài giảng: chunk_size=200, chunk_overlap=40, NhungTuiAmTiet."""
    return None, _kho_tham_chieu(200, 40)


# =========================================================================
# Nhiệm vụ 1 — Nạp tài liệu và chia đoạn (13 test)
# =========================================================================
def test_nap_tai_lieu_dung_so_tep_thu_tu_va_do_dai():
    docs = lab11.nap_tai_lieu(KHO)
    assert [d.metadata["source"] for d in docs] == ["bao-mat.md", "cong-tac-phi.md", "nghi-phep.md"]
    assert [len(d.page_content) for d in docs] == [367, 353, 479]      # Ví dụ 3: [367, 353, 479]


def test_nap_tai_lieu_giu_nguyen_noi_dung_va_tieu_de():
    docs = lab11.nap_tai_lieu(KHO)
    for d in docs:
        assert isinstance(d, Document)
        assert d.page_content == (KHO / d.metadata["source"]).read_text(encoding="utf-8")
    assert [d.metadata["tieu_de"] for d in docs] == [
        "Quy định bảo mật thông tin", "Quy định công tác phí", "Quy định nghỉ phép"]


def test_nap_tai_lieu_chi_lay_dung_duoi_va_tieu_de_mac_dinh(tmp_path):
    (tmp_path / "b.md").write_text("Không có tiêu đề.\n# Tiêu đề ở dòng 2\n", encoding="utf-8")
    (tmp_path / "a.md").write_text("# Một\n\nNội dung.\n", encoding="utf-8")
    (tmp_path / "ghi-chu.txt").write_text("# Không được nạp\n", encoding="utf-8")
    ds = lab11.nap_tai_lieu(tmp_path)
    assert [d.metadata["source"] for d in ds] == ["a.md", "b.md"]
    assert ds[0].metadata["tieu_de"] == "Một"
    assert ds[1].metadata["tieu_de"] == "Tiêu đề ở dòng 2"          # dòng "# " đầu tiên, không nhất thiết dòng 1
    ds_txt = lab11.nap_tai_lieu(tmp_path, duoi=".txt")
    assert [d.metadata["source"] for d in ds_txt] == ["ghi-chu.txt"]


def test_nap_tai_lieu_bao_loi_thu_muc(tmp_path):
    with pytest.raises(FileNotFoundError):
        lab11.nap_tai_lieu(tmp_path / "khong-co")
    (tmp_path / "x.txt").write_text("abc", encoding="utf-8")
    with pytest.raises(ValueError):
        lab11.nap_tai_lieu(tmp_path)                                    # không có tệp .md


def test_so_chunk_ly_thuyet_vi_du_1_va_cau_on_tap_3():
    f = lab11.so_chunk_ly_thuyet
    assert [f(1000, 200, 0), f(1000, 200, 50), f(1000, 200, 100), f(1000, 300, 50)] == [5, 7, 9, 4]
    assert [f(12000, 1000, 200), f(12000, 1000, 0), f(12000, 1000, 500)] == [15, 12, 23]
    assert f(150, 200, 40) == 1 and f(200, 200, 40) == 1 and f(0, 200, 40) == 0


def test_so_chunk_ly_thuyet_bao_loi():
    for L, s, o in [(100, 0, 0), (100, 50, 50), (100, 50, 60), (100, 50, -1), (-1, 50, 10)]:
        with pytest.raises(ValueError):
            lab11.so_chunk_ly_thuyet(L, s, o)


def test_so_chunk_ly_thuyet_khop_langchain_khi_cat_theo_ky_tu():
    for L, s, o in [(1000, 200, 50), (731, 120, 30), (500, 100, 0), (257, 64, 63)]:
        text = "".join(chr(ord("a") + i % 26) for i in range(L))
        sp = RecursiveCharacterTextSplitter(chunk_size=s, chunk_overlap=o, separators=[""])
        assert lab11.so_chunk_ly_thuyet(L, s, o) == len(sp.split_text(text)), (L, s, o)


def test_chia_doan_mac_dinh_tai_lap_vi_du_3(docs):
    chunks = lab11.chia_doan(docs)                                       # mặc định 200, 40
    assert [c.metadata["chunk_id"] for c in chunks] == [
        "bao-mat.md#0", "bao-mat.md#1", "cong-tac-phi.md#2", "cong-tac-phi.md#3",
        "nghi-phep.md#4", "nghi-phep.md#5", "nghi-phep.md#6"]
    assert [c.metadata["start_index"] for c in chunks] == [0, 199, 0, 188, 0, 171, 353]
    assert [len(c.page_content) for c in chunks] == [197, 167, 186, 164, 169, 180, 125]


def test_chia_doan_so_chunk_vi_du_4_va_gioi_han_do_dai(docs):
    for s, o, n in [(400, 0, 4), (100, 0, 17), (100, 30, 18), (60, 0, 25), (60, 20, 30)]:
        chunks = lab11.chia_doan(docs, s, o)
        assert len(chunks) == n, (s, o)
        assert all(0 < len(c.page_content) <= s for c in chunks), (s, o)


def test_chia_doan_start_index_tro_dung_vi_tri_trong_tai_lieu_goc(docs):
    goc = {d.metadata["source"]: d.page_content for d in docs}
    for s, o in [(200, 40), (100, 30), (60, 20)]:
        for c in lab11.chia_doan(docs, s, o):
            st = c.metadata["start_index"]
            assert goc[c.metadata["source"]][st:st + len(c.page_content)] == c.page_content, (s, o)


def test_chia_doan_giu_metadata_va_khong_sua_dau_vao(docs):
    truoc = [dict(d.metadata) for d in docs]
    chunks = lab11.chia_doan(docs, 100, 30)
    assert [dict(d.metadata) for d in docs] == truoc                    # tài liệu gốc không bị thêm khoá
    tieu_de = {d.metadata["source"]: d.metadata["tieu_de"] for d in docs}
    for c in chunks:
        assert c.metadata["tieu_de"] == tieu_de[c.metadata["source"]]
    assert len({c.metadata["chunk_id"] for c in chunks}) == len(chunks)  # chunk_id không trùng


def test_chia_doan_truyen_dung_chunk_overlap():
    text = "".join(chr(ord("a") + i % 26) for i in range(1000))         # không có khoảng trắng
    chunks = lab11.chia_doan([Document(page_content=text, metadata={"source": "x.md"})], 200, 50)
    assert len(chunks) == 7                                              # Ví dụ 1: (200, 50) -> 7
    assert chunks[0].page_content[-50:] == chunks[1].page_content[:50]
    assert [c.metadata["start_index"] for c in chunks] == [0, 150, 300, 450, 600, 750, 900]


def test_chia_doan_bao_loi_tham_so(docs):
    for s, o in [(100, 100), (100, 150), (0, 0), (100, -5)]:
        with pytest.raises(ValueError):
            lab11.chia_doan(docs, s, o)


# =========================================================================
# Nhiệm vụ 2 — Embedding, vector store, truy xuất top-k (11 test)
# =========================================================================
def test_cosine_vi_du_2_va_cau_on_tap_4():
    q = [2, 1, 0]
    D = [[1, 1, 0], [0, 1, 1], [2, 0, 1], [4, 2, 0], [1, 3, 0]]
    got = [round(lab11.cosine(q, d), 4) for d in D]
    assert got == [0.9487, 0.3162, 0.8, 1.0, 0.7071]
    assert lab11.cosine([1, 0, 1], [1, 1, 1]) == pytest.approx(0.8165, abs=1e-4)
    assert lab11.cosine([1, 0, 1], [0, 1, 0]) == pytest.approx(0.0)
    assert isinstance(lab11.cosine(np.array([1.0, 2.0]), np.array([2.0, 4.0])), float)


def test_cosine_bao_loi():
    with pytest.raises(ValueError):
        lab11.cosine([0, 0, 0], [1, 2, 3])
    with pytest.raises(ValueError):
        lab11.cosine([1, 2], [1, 2, 3])


def test_nhung_hashing_la_embeddings_so_chieu_va_chuan_l2():
    e = lab11.NhungHashing(so_chieu=512)
    assert isinstance(e, Embeddings)
    V = np.array(e.embed_documents(["Nhân viên được nghỉ phép năm.", "Phụ cấp lưu trú 200.000 đồng."]))
    assert V.shape == (2, 512)
    assert np.allclose(np.linalg.norm(V, axis=1), 1.0)
    assert len(lab11.NhungHashing().embed_query("abc")) == 1024           # mặc định 1024 chiều
    with pytest.raises(ValueError):
        lab11.NhungHashing(so_chieu=0)


def test_nhung_hashing_tat_dinh_va_query_trung_document():
    t = "Mật khẩu tài khoản công ty phải dài ít nhất 12 ký tự."
    a = lab11.NhungHashing(256)
    b = lab11.NhungHashing(256)
    assert a.embed_query(t) == b.embed_query(t)                           # hai đối tượng, cùng kết quả
    assert a.embed_query(t) == a.embed_documents([t])[0]
    assert a.embed_documents([]) == []


def test_nhung_hashing_khong_am_khong_phan_biet_hoa_thuong_va_giu_token_1_ky_tu():
    e = lab11.NhungHashing(1024)
    v = np.array(e.embed_query("Đủ 5 năm làm việc thì cộng thêm 1 ngày"))
    assert (v >= 0).all()                                                  # không đổi dấu xen kẽ
    assert e.embed_query("NGHỈ PHÉP NĂM") == e.embed_query("nghỉ phép năm")
    # token một ký tự ("5", "1") phải được tính: hai câu dưới chỉ khác nhau ở con số
    assert e.embed_query("đủ 5 năm") != e.embed_query("đủ 1 năm")


def test_nhung_hashing_van_ban_khong_co_token_cho_vector_0():
    v = lab11.NhungHashing(64).embed_query("... !!! ???")
    assert len(v) == 64 and all(x == 0.0 for x in v)


def test_dung_kho_va_truy_xuat_tai_lap_vi_du_3():
    vs = lab11.dung_kho(_chunks_tham_chieu(200, 40), NhungTuiAmTiet())
    assert isinstance(vs, InMemoryVectorStore)
    kq = lab11.truy_xuat(vs, "Nhân viên được nghỉ phép năm bao nhiêu ngày?", k=3)
    assert [d.metadata["chunk_id"] for d, _ in kq] == ["nghi-phep.md#4", "nghi-phep.md#5", "nghi-phep.md#6"]
    assert [round(s, 4) for _, s in kq] == [0.6565, 0.4583, 0.2917]
    kq2 = lab11.truy_xuat(vs, "Tiền thuê phòng khi đi công tác được thanh toán tối đa bao nhiêu?", k=3)
    assert [d.metadata["chunk_id"] for d, _ in kq2] == ["cong-tac-phi.md#2", "cong-tac-phi.md#3", "nghi-phep.md#6"]
    assert [round(s, 4) for _, s in kq2] == [0.5133, 0.4073, 0.2729]


def test_truy_xuat_diem_la_cosine_giam_dan_va_dung_k():
    e = lab11.NhungHashing(1024)
    vs = _kho_tham_chieu(100, 0, e)                                         # 17 chunk
    q = "Hồ sơ thanh toán công tác phí phải nộp trong thời hạn nào?"
    for k in (1, 4, 17, 50):
        kq = lab11.truy_xuat(vs, q, k=k)
        assert len(kq) == min(k, 17)
        diem = [s for _, s in kq]
        assert diem == sorted(diem, reverse=True)
    qv = e.embed_query(q)
    for d, s in lab11.truy_xuat(vs, q, k=5):
        assert s == pytest.approx(lab11.cosine(qv, e.embed_query(d.page_content)), abs=1e-9)


def test_truy_xuat_nguong_vi_du_4b(kho_do_choi):
    _, vs = kho_do_choi
    assert lab11.truy_xuat(vs, "Công ty có hỗ trợ học phí cao học không?", k=3, nguong=0.35) == []
    kq = lab11.truy_xuat(vs, "Nhân viên được nghỉ phép năm bao nhiêu ngày?", k=3, nguong=0.35)
    assert [round(s, 4) for _, s in kq] == [0.6565, 0.4583]


def test_truy_xuat_nguong_giu_diem_bang_nguong(kho_do_choi):
    _, vs = kho_do_choi
    q = "Nhân viên được nghỉ phép năm bao nhiêu ngày?"
    diem = [s for _, s in lab11.truy_xuat(vs, q, k=3)]
    kq = lab11.truy_xuat(vs, q, k=3, nguong=diem[1])                      # ngưỡng đúng bằng điểm hạng 2
    assert len(kq) == 2


def test_dung_kho_va_truy_xuat_bao_loi(kho_do_choi):
    _, vs = kho_do_choi
    with pytest.raises(ValueError):
        lab11.dung_kho([], NhungTuiAmTiet())
    with pytest.raises(ValueError):
        lab11.truy_xuat(vs, "nghỉ phép", k=0)


# =========================================================================
# Nhiệm vụ 3 — Đánh giá truy xuất và trả lời có trích dẫn (11 test)
# =========================================================================
def _d(src, text, start=0):
    return Document(page_content=text, metadata={"source": src, "start_index": start})


NHAN_13 = {"id": "Q2", "cau_hoi": "?", "nguon": "nghi-phep.md", "can_chua": ["12 ngày", "cộng thêm 1 ngày"]}


def test_la_lien_quan_can_dung_nguon_va_du_moi_chuoi():
    du = _d("nghi-phep.md", "được nghỉ 12 ngày; đủ 5 năm được cộng thêm 1 ngày.")
    thieu = _d("nghi-phep.md", "được nghỉ 12 ngày làm việc.")
    sai_nguon = _d("bao-mat.md", "được nghỉ 12 ngày; đủ 5 năm được cộng thêm 1 ngày.")
    assert lab11.la_lien_quan(du, NHAN_13) is True
    assert lab11.la_lien_quan(thieu, NHAN_13) is False
    assert lab11.la_lien_quan(sai_nguon, NHAN_13) is False
    assert lab11.la_lien_quan(du, {"id": "Q7", "nguon": None, "can_chua": []}) is False


def test_hang_dau_tien_chi_xet_k_doan_dau():
    nhan = {"nguon": "a.md", "can_chua": ["x"]}
    ds = [_d("b.md", "x"), _d("a.md", "y"), _d("a.md", "x"), _d("a.md", "x")]
    assert lab11.hang_dau_tien(ds, nhan, k=4) == 3                         # đoạn liên quan đầu tiên ở hạng 3
    assert lab11.hang_dau_tien(ds, nhan, k=2) is None                      # hạng 3 > k
    assert lab11.hang_dau_tien([], nhan, k=3) is None
    with pytest.raises(ValueError):
        lab11.hang_dau_tien(ds, nhan, k=0)


def test_danh_gia_truy_xuat_tinh_tay_tren_bo_gia_lap():
    bo = [
        {"id": "A", "cau_hoi": "qa", "nguon": "a.md", "can_chua": ["x"]},   # liên quan ở hạng 1
        {"id": "B", "cau_hoi": "qb", "nguon": "b.md", "can_chua": ["y"]},   # liên quan ở hạng 2 và 3
        {"id": "C", "cau_hoi": "qc", "nguon": "c.md", "can_chua": ["z"]},   # chỉ ở hạng 4 (ngoài k=3)
        {"id": "N", "cau_hoi": "qn", "nguon": None, "can_chua": []},        # ngoài phạm vi: không tính
    ]
    xep_hang = {
        "qa": [_d("a.md", "x"), _d("b.md", "y"), _d("c.md", "z"), _d("a.md", "x")],
        "qb": [_d("a.md", "x"), _d("b.md", "y"), _d("b.md", "y y"), _d("c.md", "z")],
        "qc": [_d("a.md", "x"), _d("b.md", "y"), _d("c.md", "khác"), _d("c.md", "z")],
        "qn": [_d("a.md", "x")],
    }
    da_goi = []

    def ham(q, k):
        da_goi.append((q, k))
        return xep_hang[q]                                                  # cố ý trả nhiều hơn k đoạn

    kq = lab11.danh_gia_truy_xuat(ham, bo, k=3)
    assert kq["so_cau"] == 3
    assert kq["hang"] == {"A": 1, "B": 2, "C": None}
    assert kq["hit_at_k"] == pytest.approx(2 / 3)
    assert kq["mrr"] == pytest.approx((1 + 1 / 2 + 0) / 3)
    assert all(k == 3 for _, k in da_goi)                                   # truyền đúng k cho hàm truy xuất
    kq4 = lab11.danh_gia_truy_xuat(ham, bo, k=4)
    assert kq4["hit_at_k"] == pytest.approx(1.0)
    assert kq4["mrr"] == pytest.approx((1 + 1 / 2 + 1 / 4) / 3)


def test_danh_gia_truy_xuat_bao_loi():
    with pytest.raises(ValueError):
        lab11.danh_gia_truy_xuat(lambda q, k: [], [{"id": "N", "cau_hoi": "q", "nguon": None, "can_chua": []}], 3)
    with pytest.raises(ValueError):
        lab11.danh_gia_truy_xuat(lambda q, k: [], VANG, 0)


def test_danh_gia_truy_xuat_tren_kho_va_bo_cau_hoi_vang():
    """Lặp lại ý của Ví dụ 4 bằng chỉ số: s = 200 đủ ngữ cảnh, s = 100 làm mất câu Q2."""
    def ham_cho(s, o):
        vs = _kho_tham_chieu(s, o)
        return lambda q, k: vs.similarity_search(q, k=k)

    tot = lab11.danh_gia_truy_xuat(ham_cho(200, 40), VANG, 1)
    assert tot["so_cau"] == 6 and tot["hit_at_k"] == 1.0 and tot["mrr"] == 1.0
    nho = lab11.danh_gia_truy_xuat(ham_cho(100, 0), VANG, 3)
    assert nho["hang"]["Q2"] is None                                       # chunk 100 ký tự cắt rời 12 ngày / cộng thêm 1 ngày
    assert nho["hang"]["Q5"] == 3
    assert nho["hit_at_k"] == pytest.approx(5 / 6)
    assert nho["mrr"] == pytest.approx((1 + 0 + 1 + 1 + 1 / 3 + 1) / 6)


def test_dung_ngu_canh_dinh_dang_vi_du_5():
    ds = [_d("nghi-phep.md", "Đoạn một.", 0), _d("cong-tac-phi.md", "Đoạn hai.", 188)]
    assert lab11.dung_ngu_canh(ds) == ("[1] (nguồn: nghi-phep.md, ký tự 0)\nĐoạn một.\n\n"
                                      "[2] (nguồn: cong-tac-phi.md, ký tự 188)\nĐoạn hai.")
    assert lab11.dung_ngu_canh([]) == ""


def test_kiem_trich_dan_vi_du_5_va_bien():
    f = lab11.kiem_trich_dan
    assert f("nghỉ 12 ngày [1]; đủ 5 năm cộng thêm 1 ngày [1].", 2) == {"so_trich_dan": [1], "hop_le": True}
    assert f("Nhân viên được nghỉ 12 ngày [3].", 2) == {"so_trich_dan": [3], "hop_le": False}
    assert f("Nhân viên được nghỉ 12 ngày.", 2) == {"so_trich_dan": [], "hop_le": False}
    assert f("Ý một [2], ý hai [1][2].", 2) == {"so_trich_dan": [1, 2], "hop_le": True}
    assert f("Sai chỉ số [0].", 2)["hop_le"] is False
    assert f("Ý [1] và [12].", 2) == {"so_trich_dan": [1, 12], "hop_le": False}   # số hai chữ số


def test_tra_loi_rag_prompt_tai_lap_vi_du_5(kho_do_choi):
    _, vs = kho_do_choi
    nhan = []

    def llm(prompt):
        nhan.append(prompt)
        return "Nhân viên chính thức được nghỉ phép năm 12 ngày làm việc [1]."

    kq = lab11.tra_loi_rag(vs, "Nhân viên được nghỉ phép năm bao nhiêu ngày?", llm, k=2)
    assert len(nhan) == 1 and kq["goi_llm"] is True
    assert kq["prompt"] == nhan[0]
    assert len(kq["prompt"]) == 808                                         # Ví dụ 5: "do dai prompt: 808 ky tu"
    assert "[1] (nguồn: nghi-phep.md, ký tự 0)" in kq["prompt"]
    assert "[2] (nguồn: nghi-phep.md, ký tự 171)" in kq["prompt"]
    assert kq["prompt"].endswith("Câu hỏi: Nhân viên được nghỉ phép năm bao nhiêu ngày?")
    assert kq["tra_loi"].endswith("[1].") and kq["trich_dan"] == [1] and kq["nguon"] == ["nghi-phep.md"]


def test_tra_loi_rag_khong_goi_llm_khi_khong_doan_nao_qua_nguong(kho_do_choi):
    _, vs = kho_do_choi

    def llm(prompt):
        raise AssertionError("Không được gọi LLM khi không có căn cứ")

    kq = lab11.tra_loi_rag(vs, "Công ty có hỗ trợ học phí cao học không?", llm, k=3, nguong=0.35)
    assert kq["tra_loi"] == lab11.CAU_TU_CHOI
    assert kq["goi_llm"] is False and kq["trich_dan"] == [] and kq["nguon"] == []


def test_tra_loi_rag_tu_choi_khi_trich_dan_khong_hop_le(kho_do_choi):
    _, vs = kho_do_choi
    q = "Nhân viên được nghỉ phép năm bao nhiêu ngày?"
    for tl in ["Nhân viên được nghỉ 12 ngày [3].", "Nhân viên được nghỉ 12 ngày."]:
        kq = lab11.tra_loi_rag(vs, q, lambda p, tl=tl: tl, k=2)
        assert kq["tra_loi"] == lab11.CAU_TU_CHOI and kq["goi_llm"] is True and kq["trich_dan"] == []
    kq = lab11.tra_loi_rag(vs, q, lambda p: lab11.CAU_TU_CHOI, k=2)        # LLM tự từ chối
    assert kq["tra_loi"] == lab11.CAU_TU_CHOI and kq["nguon"] == []


def test_tra_loi_rag_nguon_theo_doan_duoc_trich(kho_do_choi):
    _, vs = kho_do_choi
    q = "Tiền thuê phòng khi đi công tác được thanh toán tối đa bao nhiêu?"
    # top-3: cong-tac-phi.md#2, cong-tac-phi.md#3, nghi-phep.md#6 (Ví dụ 3)
    kq = lab11.tra_loi_rag(vs, q, lambda p: "Tối đa 1.000.000 đồng mỗi đêm [1]; xem thêm [3] và [2].", k=3)
    assert kq["trich_dan"] == [1, 2, 3]
    assert kq["nguon"] == ["cong-tac-phi.md", "nghi-phep.md"]              # theo thứ tự số đoạn, không trùng
    # trích [3] trước [1]: nguồn vẫn theo thứ tự số đoạn, không theo thứ tự xuất hiện
    kq2 = lab11.tra_loi_rag(vs, q, lambda p: "Xem [3]; tối đa 1.000.000 đồng mỗi đêm [1].", k=3)
    assert kq2["trich_dan"] == [1, 3]
    assert kq2["nguon"] == ["cong-tac-phi.md", "nghi-phep.md"]
