"""Kiểm tra LAB-10 — nhiệm vụ 5 (TUỲ CHỌN, không tính vào 10 điểm).

Chạy ngoại tuyến. Test /tom-tat dùng dịch vụ của nhiệm vụ 4; test chi_so_tu_stats dùng chi_so_toc_do của nhiệm vụ 2.
"""
import pytest
from fastapi.testclient import TestClient

import lab10 as L

CAU_44 = "Phí chuyển tiền liên ngân hàng là bao nhiêu?"     # 44 ký tự, như Ví dụ 5 của bài giảng


def test_llm_gia_lap_xac_dinh():
    g = L.LLMGiaLap()
    kq = g.goi(CAU_44, 256, 0.2)
    assert kq == {"text": "[giả lập] Đã nhận câu hỏi dài 44 ký tự.", "completion_tokens": 10, "model": "stub-0"}
    assert g.goi(CAU_44, 3, 0.2)["completion_tokens"] == 3                       # không vượt max_tokens


def test_llm_gia_lap_may_chu_sap():
    with pytest.raises(L.LLMKhongSanSang):
        L.LLMGiaLap().goi("Máy chủ SẬP thì sao?", 64, 0.2)


def test_chon_backend():
    assert isinstance(L.chon_backend({}), L.LLMGiaLap)
    assert isinstance(L.chon_backend({"LLM_BACKEND": " Gia_Lap "}), L.LLMGiaLap)
    b = L.chon_backend({"LLM_BACKEND": "lmstudio", "LMSTUDIO_MODEL": "qwen-lab", "LMSTUDIO_URL": "http://may-lab:1234/v1/"})
    assert isinstance(b, L.LMStudioClient) and b.model == "qwen-lab" and b.base_url == "http://may-lab:1234/v1"


def test_chon_backend_khong_hop_le():
    with pytest.raises(ValueError):
        L.chon_backend({"LLM_BACKEND": "gemini"})


def test_chi_so_tu_stats_khop_vi_du_completions():
    # Ví dụ phản hồi /api/v0/completions trong tài liệu LM Studio [W87]
    d = {"usage": {"completion_tokens": 9},
         "stats": {"tokens_per_second": 57.69, "time_to_first_token": 0.299, "generation_time": 0.156}}
    kq = L.chi_so_tu_stats(d)
    assert kq["toc_do_sinh"] == pytest.approx(57.6923, abs=1e-4) and kq["ttft"] == 0.299
    assert kq["khop_tps"] is True


def test_chi_so_tu_stats_khong_khop_vi_du_chat_va_thieu_stats():
    # Ví dụ phản hồi /api/v0/chat/completions [W87]: 53/0,954 = 55,56 ≠ 51,437
    d = {"usage": {"completion_tokens": 53},
         "stats": {"tokens_per_second": 51.437, "time_to_first_token": 0.111, "generation_time": 0.954}}
    kq = L.chi_so_tu_stats(d)
    assert kq["toc_do_sinh"] == pytest.approx(55.556, abs=1e-3) and kq["khop_tps"] is False
    with pytest.raises(ValueError):
        L.chi_so_tu_stats({"usage": {"completion_tokens": 9}})                  # phản hồi /v1/... không có stats


class LLMGhi:
    def __init__(self):
        self.prompts = []

    def goi(self, cau_hoi, max_tokens, temperature):
        self.prompts.append(cau_hoi)
        return {"text": "Tóm tắt giả lập.", "completion_tokens": 3, "model": "gia-1"}


def test_tom_tat_hop_le():
    import dich_vu
    llm = LLMGhi()
    van_ban = "Quy trình hoàn tiền: khách gửi yêu cầu trong 7 ngày, kèm hoá đơn và lý do."
    r = TestClient(dich_vu.tao_ung_dung(llm)).post("/tom-tat", json={"van_ban": van_ban})
    assert r.status_code == 200 and r.json() == {"tom_tat": "Tóm tắt giả lập.", "so_cau": 3}
    assert van_ban in llm.prompts[0] and "3" in llm.prompts[0]


def test_tom_tat_422():
    import dich_vu
    llm = LLMGhi()
    c = TestClient(dich_vu.tao_ung_dung(llm))
    r = c.post("/tom-tat", json={"van_ban": "x" * 30, "so_cau": 9})
    assert r.status_code == 422 and r.json()["detail"][0]["type"] == "less_than_equal"
    r = c.post("/tom-tat", json={"van_ban": "quá ngắn"})
    assert r.status_code == 422 and r.json()["detail"][0]["type"] == "string_too_short"
    assert llm.prompts == []
