"""Bộ test TUỲ CHỌN của LAB-12 (nhiệm vụ 5) — không tính điểm tiêu chí A."""
import json
from pathlib import Path

import pytest

import lab12
from he_rag_gia import tao_he_thong

LAB = Path(__file__).resolve().parent.parent
VANG_VD6 = json.loads((LAB / "du_lieu" / "cau_hoi_vang_vd6.json").read_text(encoding="utf-8"))["cau_hoi"]
MB = 1024 * 1024


def test_so_sanh_hai_cau_hinh_vi_du6():
    # Ví dụ 6: A -> B sửa Q03 (lịch sử) và Q09 (ngưỡng), không câu nào hồi quy.
    dong_a, _ = lab12.chay_bo_evals(tao_he_thong(0.25, False), VANG_VD6)
    dong_b, _ = lab12.chay_bo_evals(tao_he_thong(0.27, True), VANG_VD6)
    assert lab12.so_sanh_hai_cau_hinh(dong_a, dong_b) == {"hoi_quy": [], "cai_thien": ["Q03", "Q09"]}
    assert lab12.so_sanh_hai_cau_hinh(dong_b, dong_a) == {"hoi_quy": ["Q03", "Q09"], "cai_thien": []}


def test_so_sanh_hai_cau_hinh_tham_so_sai():
    a = [{"id": "Q1", "dung": True}, {"id": "Q2", "dung": False}]
    with pytest.raises(ValueError):
        lab12.so_sanh_hai_cau_hinh(a, a[:1])
    with pytest.raises(ValueError):
        lab12.so_sanh_hai_cau_hinh(a + a[:1], a + a[:1])


def _anh(ten, so_byte):
    return lab12.TepDinhKem(ten=ten, mime_type="image/png", so_byte=so_byte, rong=10, cao=10)


def test_chuyen_sang_files_api_lon_truoc_cung_co_theo_ten():
    yc = lab12.YeuCauGemini(model="m", prompt="x", tep=[_anh("c", 8 * MB), _anh("b", 9 * MB), _anh("a", 9 * MB),
                                                        _anh("d", 1 * MB)])
    moi = lab12.chuyen_sang_files_api(yc)
    assert [(t.ten, t.cach_gui) for t in moi.tep] == [("c", "inline"), ("b", "inline"), ("a", "files_api"),
                                                     ("d", "inline")]
    assert lab12.kiem_tra_gioi_han(moi) == []
    assert all(t.cach_gui == "inline" for t in yc.tep)                 # không sửa đầu vào


def test_chuyen_sang_files_api_khong_can_va_khong_the():
    yc = lab12.YeuCauGemini(model="m", prompt="x", tep=[_anh("a", MB)])
    assert [t.cach_gui for t in lab12.chuyen_sang_files_api(yc).tep] == ["inline"]
    with pytest.raises(ValueError):
        lab12.chuyen_sang_files_api(lab12.YeuCauGemini(model="m", prompt="x" * (20 * MB + 1)))
