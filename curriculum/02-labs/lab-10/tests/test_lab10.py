"""Kiểm tra hành vi LAB-10 — phần BẮT BUỘC (nhiệm vụ 1–4, tính điểm).

Số liệu đầu vào lấy từ ví dụ của bài giảng tuần 10 (Ví dụ 1–6, câu ôn tập 2–4) và vài bộ số tự đặt; phần lớn
số liệu của báo cáo (`bao-cao.md`) không dùng ở đây, trừ hai số đã có sẵn trong bài giảng (b hiệu dụng q4_k_m
của mô hình 0,5B ở Ví dụ 1 và KV cache 0,5B ở ngữ cảnh 4.096 ở Ví dụ 2), không dùng `so_do_gia_lap.json`. Test kiểm tra kết quả và trường hợp biên, không kiểm tra cách cài đặt.
Nhiệm vụ 5 (tuỳ chọn) nằm ở tests/test_optional_lab10.py.
"""
import copy
import json
from pathlib import Path

import httpx
import pytest
from fastapi.testclient import TestClient

import lab10 as L

DU_LIEU = Path(__file__).resolve().parent.parent / "du_lieu"
CFG_7B = json.loads((DU_LIEU / "config_qwen2.5-7b-instruct.json").read_text(encoding="utf-8"))
CFG_05B = json.loads((DU_LIEU / "config_qwen2.5-0.5b-instruct.json").read_text(encoding="utf-8"))
N_7B = 7.61e9                                     # Qwen2.5-7B-Instruct (Ví dụ 1)
TEP_7B = {"F16": 15.23, "Q8_0": 8.096, "Q6_K": 6.25, "Q5_K_M": 5.44, "Q4_K_M": 4.68, "Q2_K": 3.02}
approx = pytest.approx


# ============================ Nhiệm vụ 1 — bộ nhớ ============================

def test_kich_thuoc_tep_theo_bit_danh_nghia():
    assert L.kich_thuoc_tep_gb(N_7B, 4.5) == approx(4.280625, rel=1e-9)        # Ví dụ 1, bước 1
    assert L.kich_thuoc_tep_gb(N_7B, 16) == approx(15.22, rel=1e-9)
    assert L.kich_thuoc_tep_gb(13e9, 6.5625) == approx(10.6640625, rel=1e-9)  # câu ôn tập 2
    assert L.kich_thuoc_tep_gb(13e9, 4.8944) == approx(7.9534, rel=1e-9)


def test_kich_thuoc_tep_tham_so_sai():
    for args in [(0, 4.5), (-1e9, 4.5), (7e9, 0), (7e9, -2)]:
        with pytest.raises(ValueError):
            L.kich_thuoc_tep_gb(*args)


def test_bit_hieu_dung_suy_nguoc():
    assert L.bit_hieu_dung(4.68, N_7B) == approx(4.9198, abs=1e-4)              # Ví dụ 1, bước 2
    assert L.bit_hieu_dung(0.491, 494_032_768) == approx(7.9509, abs=1e-4)      # mô hình 0,5B, q4_k_m
    assert L.bit_hieu_dung(L.kich_thuoc_tep_gb(N_7B, 6.5625), N_7B) == approx(6.5625)
    with pytest.raises(ValueError):
        L.bit_hieu_dung(0, N_7B)
    with pytest.raises(ValueError):
        L.bit_hieu_dung(4.68, 0)


def test_kv_cache_moi_token_va_theo_ngu_canh():
    assert L.kv_cache_byte(1, 28, 4, 128) == 57_344                             # Ví dụ 2, bước 2
    assert L.kv_cache_byte(4096, 28, 4, 128) == 234_881_024
    assert L.kv_cache_byte(32768, 24, 2, 64) == 402_653_184                     # câu ôn tập 3


def test_kv_cache_tuyen_tinh_va_byte_moi_gia_tri():
    a = L.kv_cache_byte(4096, 28, 4, 128)
    assert L.kv_cache_byte(32768, 28, 4, 128) == 8 * a                          # ngữ cảnh ×8 -> KV ×8
    assert L.kv_cache_byte(4096, 28, 4, 128, byte_moi_gia_tri=1) == a // 2
    assert L.kv_cache_byte(4096, 28, 28, 128) == 7 * a                          # không GQA: 28 head K/V


def test_kv_cache_tham_so_sai():
    for args in [(0, 28, 4, 128), (4096, 0, 4, 128), (4096, 28, -4, 128), (4096, 28, 4, 0), (4096.5, 28, 4, 128)]:
        with pytest.raises(ValueError):
            L.kv_cache_byte(*args)
    with pytest.raises(ValueError):
        L.kv_cache_byte(4096, 28, 4, 128, byte_moi_gia_tri=0)


def test_kv_cache_tu_config_7b_dung_so_head_kv():
    assert L.kv_cache_tu_config(CFG_7B, 1) == 57_344
    assert L.kv_cache_tu_config(CFG_7B, 4096) == 234_881_024
    assert L.kv_cache_tu_config(CFG_7B, 32768) == 1_879_048_192                 # ≈ 1,88 GB


def test_kv_cache_tu_config_05b_head_dim_tu_so_head_q():
    # d_head = 896 / 14 = 64 (chia cho số head Q), không phải 896 / 2
    assert L.kv_cache_tu_config(CFG_05B, 1) == 12_288
    assert L.kv_cache_tu_config(CFG_05B, 4096) == 50_331_648                    # 48 MiB (Ví dụ 2, câu c)


def test_kv_cache_tu_config_thieu_khoa_va_khong_sua_dau_vao():
    cfg = copy.deepcopy(CFG_7B)
    L.kv_cache_tu_config(cfg, 4096)
    assert cfg == CFG_7B
    thieu = {k: v for k, v in CFG_7B.items() if k != "num_key_value_heads"}
    with pytest.raises(ValueError):
        L.kv_cache_tu_config(thieu, 4096)
    with pytest.raises(ValueError):
        L.kv_cache_tu_config({**CFG_7B, "hidden_size": 3585}, 4096)


def test_chon_cau_hinh_chi_trong_so():
    assert L.chon_cau_hinh(TEP_7B, 0, 8.0) == ["Q6_K", "Q5_K_M", "Q4_K_M", "Q2_K"]   # Ví dụ 1, câu c


def test_chon_cau_hinh_tinh_ca_kv_cache():
    kv_32k = L.kv_cache_byte(32768, 28, 4, 128)                                 # 1,879 GB
    assert L.chon_cau_hinh(TEP_7B, kv_32k, 8.0) == ["Q5_K_M", "Q4_K_M", "Q2_K"]  # Q6_K: 6,25 + 1,88 > 8
    assert L.chon_cau_hinh(TEP_7B, kv_32k, 8.0, dem_gb=1.0) == ["Q4_K_M", "Q2_K"]


def test_chon_cau_hinh_bien_va_khong_vua():
    assert L.chon_cau_hinh({"X": 3.0}, 1_000_000_000, 4.0) == ["X"]            # đúng bằng ngân sách vẫn vừa
    assert L.chon_cau_hinh(TEP_7B, 0, 2.0) == []
    with pytest.raises(ValueError):
        L.chon_cau_hinh(TEP_7B, 0, 0)


# ================== Nhiệm vụ 2 — tốc độ, chi phí, đánh đổi ==================

def test_chi_so_toc_do_cau_on_tap_4():
    cs = L.chi_so_toc_do(120, 0.3, 2.4)
    assert cs["toc_do_sinh"] == approx(50.0)
    assert cs["thoi_gian_xong"] == approx(2.7)
    assert cs["thong_luong_dau_cuoi"] == approx(44.4444, abs=1e-4)


def test_chi_so_toc_do_dong_ho_client_va_tham_so_sai():
    cs = L.chi_so_toc_do(120, 0.3, 2.4, dau_cuoi_s=3.0)
    assert cs["toc_do_sinh"] == approx(50.0)
    assert cs["thoi_gian_xong"] == approx(3.0)
    assert cs["thong_luong_dau_cuoi"] == approx(40.0)
    assert L.chi_so_toc_do(9, 0.299, 0.156)["toc_do_sinh"] == approx(57.69, abs=0.01)   # ví dụ [W87]
    for args in [(120, 0.3, 0), (120, -0.1, 2.4), (-1, 0.3, 2.4)]:
        with pytest.raises(ValueError):
            L.chi_so_toc_do(*args)


LAN_DO_VD3 = [  # Ví dụ 3 (b): 5 lần đo giả lập, mỗi lần 200 token
    {"completion_tokens": 200, "time_to_first_token": t, "generation_time": g}
    for t, g in [(0.52, 4.1), (0.48, 3.9), (0.50, 4.0), (0.95, 4.4), (0.49, 3.8)]
]
KHOI_DONG = {"completion_tokens": 200, "time_to_first_token": 5.0, "generation_time": 20.0}
LAN_DO_KHAC_TOKEN = [  # số token khác nhau: tốc độ từng lần 30, 60, 40 -> trung vị 40,0
    {"completion_tokens": n, "time_to_first_token": t, "generation_time": g}
    for n, t, g in [(120, 0.6, 4.0), (180, 0.4, 3.0), (200, 0.5, 5.0)]
]


def test_trung_vi_bo_lan_khoi_dong():
    kq = L.trung_vi_lan_do([KHOI_DONG] + LAN_DO_VD3)
    assert kq["toc_do_sinh"] == approx(50.0)
    assert kq["ttft"] == approx(0.50)                                           # trung bình sẽ là 0,588
    assert kq["so_lan"] == 5


def test_trung_vi_khong_bo_lan_dau_va_rong():
    kq = L.trung_vi_lan_do(LAN_DO_VD3, bo_lan_dau=False)
    assert kq["toc_do_sinh"] == approx(50.0) and kq["ttft"] == approx(0.50) and kq["so_lan"] == 5
    # tỉ số các trung vị cho 180/4,0 = 45,0; chia cố định 200 cho 50,0; trung bình các tốc độ cho 43,33
    kq = L.trung_vi_lan_do(LAN_DO_KHAC_TOKEN, bo_lan_dau=False)
    assert kq["toc_do_sinh"] == approx(40.0) and kq["ttft"] == approx(0.5) and kq["so_lan"] == 3
    assert L.trung_vi_lan_do([KHOI_DONG] + LAN_DO_KHAC_TOKEN)["toc_do_sinh"] == approx(40.0)
    with pytest.raises(ValueError):
        L.trung_vi_lan_do([KHOI_DONG])                                          # bỏ lần đầu thì không còn gì


def test_chi_phi_api_vi_du_4():
    assert L.chi_phi_api_usd(66e6, 13.2e6, 0.25, 1.50) == approx(36.30)        # Gemini 3.1 Flash-Lite
    assert L.chi_phi_api_usd(66e6, 13.2e6, 1.50, 9.00) == approx(217.80)       # Gemini 3.5 Flash
    assert L.chi_phi_api_usd(1500, 300, 0.25, 1.50) == approx(0.000825)        # một yêu cầu
    with pytest.raises(ValueError):
        L.chi_phi_api_usd(-1, 300, 0.25, 1.50)


def test_chi_phi_cuc_bo_thang_vi_du_4():
    assert L.chi_phi_cuc_bo_thang(60_000_000, 36, 0.4, 10, 22, 3_000) == approx(1_930_666.667, abs=1e-2)
    assert L.chi_phi_cuc_bo_thang(60_000_000, 36, 0.4, 10, 22, 3_000, chi_phi_van_hanh=500_000) == \
        approx(2_430_666.667, abs=1e-2)
    with pytest.raises(ValueError):
        L.chi_phi_cuc_bo_thang(60_000_000, 0, 0.4, 10, 22, 3_000)


def test_diem_hoa_von_vi_du_4():
    cb_usd = L.chi_phi_cuc_bo_thang(60_000_000, 36, 0.4, 10, 22, 3_000) / 26_000
    assert L.diem_hoa_von(cb_usd, L.chi_phi_api_usd(1500, 300, 0.25, 1.50)) == approx(90_008, abs=1)
    assert L.diem_hoa_von(cb_usd, L.chi_phi_api_usd(1500, 300, 1.50, 9.00)) == approx(15_001, abs=1)
    with pytest.raises(ValueError):
        L.diem_hoa_von(cb_usd, 0)


W_VD6 = {"bao_mat": 0.4, "chat_luong": 0.3, "chi_phi": 0.15, "do_tre": 0.15}
DIEM_VD6 = {
    "A_api": {"bao_mat": 1, "chat_luong": 5, "chi_phi": 4, "do_tre": 4},
    "B_cuc_bo": {"bao_mat": 5, "chat_luong": 3, "chi_phi": 4, "do_tre": 3},
    "C_qlora": {"bao_mat": 5, "chat_luong": 4, "chi_phi": 3, "do_tre": 3},
}


def test_diem_co_trong_so_vi_du_6():
    kq = L.diem_co_trong_so(W_VD6, DIEM_VD6)
    assert [p for p, _ in kq] == ["C_qlora", "B_cuc_bo", "A_api"]
    assert [s for _, s in kq] == approx([4.10, 3.95, 3.10])


def test_diem_co_trong_so_rang_buoc_cung_loai_truoc():
    w = {"bao_mat": 0.1, "chat_luong": 0.6, "chi_phi": 0.15, "do_tre": 0.15}   # A đứng đầu nếu không loại
    assert L.diem_co_trong_so(w, DIEM_VD6)[0][0] == "A_api"
    kq = L.diem_co_trong_so(w, DIEM_VD6, loai=["A_api"])
    assert [p for p, _ in kq] == ["C_qlora", "B_cuc_bo"]
    assert L.diem_co_trong_so(W_VD6, DIEM_VD6, loai=list(DIEM_VD6)) == []


def test_diem_co_trong_so_dau_vao_sai():
    with pytest.raises(ValueError):
        L.diem_co_trong_so({**W_VD6, "bao_mat": 0.5}, DIEM_VD6)                 # tổng trọng số 1,1
    with pytest.raises(ValueError):
        L.diem_co_trong_so(W_VD6, {"X": {**DIEM_VD6["A_api"], "do_tre": 6}})    # điểm ngoài 1..5
    with pytest.raises(ValueError):
        L.diem_co_trong_so(W_VD6, {"X": {"bao_mat": 3, "chat_luong": 3, "chi_phi": 3}})  # thiếu trục
    with pytest.raises(ValueError):
        L.diem_co_trong_so(W_VD6, DIEM_VD6, loai=["D_khong_co"])


# ========== Nhiệm vụ 3 — payload /v1/chat/completions và lớp client ==========

PHAN_HOI_OK = {
    "id": "chatcmpl-gia-lap", "object": "chat.completion", "model": "qwen2.5-7b-instruct",
    "choices": [{"index": 0, "finish_reason": "stop", "message": {"role": "assistant", "content": "Chào bạn."}}],
    "usage": {"prompt_tokens": 12, "completion_tokens": 4, "total_tokens": 16},
}


def test_tao_payload_cau_truc():
    p = L.tao_payload("qwen-lab", "Xin chào", max_tokens=100, temperature=0.5)
    assert p == {"model": "qwen-lab", "messages": [{"role": "user", "content": "Xin chào"}],
                 "max_tokens": 100, "temperature": 0.5, "stream": False}
    p2 = L.tao_payload("qwen-lab", "Hỏi gì đó", he_thong="Bạn là trợ lý nội bộ.")
    assert p2["messages"] == [{"role": "system", "content": "Bạn là trợ lý nội bộ."},
                              {"role": "user", "content": "Hỏi gì đó"}]
    assert p2["max_tokens"] == 256 and p2["temperature"] == 0.2 and p2["stream"] is False
    json.dumps(p2)                                                               # gửi được dưới dạng JSON


def test_tao_payload_tham_so_sai():
    for kw in [dict(model="", cau_hoi="x"), dict(model="m", cau_hoi="   "), dict(model="m", cau_hoi="x", max_tokens=0),
               dict(model="m", cau_hoi="x", temperature=2.5), dict(model="m", cau_hoi="x", temperature=-0.1)]:
        with pytest.raises(ValueError):
            L.tao_payload(**kw)


def test_doc_phan_hoi_hop_le():
    assert L.doc_phan_hoi(PHAN_HOI_OK) == {"text": "Chào bạn.", "completion_tokens": 4,
                                           "model": "qwen2.5-7b-instruct"}


def test_doc_phan_hoi_sai_cau_truc():
    hong = [
        {k: v for k, v in PHAN_HOI_OK.items() if k != "choices"},
        {**PHAN_HOI_OK, "choices": []},
        {k: v for k, v in PHAN_HOI_OK.items() if k != "usage"},
        {**PHAN_HOI_OK, "choices": [{"index": 0, "message": {"role": "assistant", "content": None}}]},
        {**PHAN_HOI_OK, "usage": {"prompt_tokens": 12}},
        {k: v for k, v in PHAN_HOI_OK.items() if k != "model"},
        "không phải dict",
    ]
    for d in hong:
        with pytest.raises(ValueError):
            L.doc_phan_hoi(d)


class GhiYeuCau:
    """Handler cho httpx.MockTransport: ghi lại yêu cầu, trả phản hồi định sẵn."""

    def __init__(self, phan_hoi=None, ma=200, loi=None):
        self.phan_hoi, self.ma, self.loi, self.yeu_cau = phan_hoi or PHAN_HOI_OK, ma, loi, []

    def __call__(self, request):
        self.yeu_cau.append(request)
        if self.loi is not None:
            raise self.loi
        if isinstance(self.phan_hoi, str):
            return httpx.Response(self.ma, text=self.phan_hoi)
        return httpx.Response(self.ma, json=self.phan_hoi)


def _client(handler, base_url="http://lmstudio.test:1234/v1", model="qwen-lab"):
    return L.LMStudioClient(model=model, base_url=base_url, http_client=httpx.Client(transport=httpx.MockTransport(handler)))


@pytest.mark.parametrize("base_url", ["http://lmstudio.test:1234/v1", "http://lmstudio.test:1234/v1/"])
def test_client_goi_dung_endpoint_va_payload(base_url):
    h = GhiYeuCau()
    kq = _client(h, base_url=base_url).goi("Phí chuyển tiền?", 64, 0.0)
    assert kq == {"text": "Chào bạn.", "completion_tokens": 4, "model": "qwen2.5-7b-instruct"}
    assert len(h.yeu_cau) == 1
    rq = h.yeu_cau[0]
    assert rq.method == "POST"
    assert str(rq.url) == "http://lmstudio.test:1234/v1/chat/completions"
    assert json.loads(rq.content) == L.tao_payload("qwen-lab", "Phí chuyển tiền?", 64, 0.0)


def test_client_loi_ket_noi_va_ma_loi_http():
    with pytest.raises(L.LLMKhongSanSang):
        _client(GhiYeuCau(loi=httpx.ConnectError("Connection refused"))).goi("Xin chào", 16, 0.2)
    with pytest.raises(L.LLMKhongSanSang):
        _client(GhiYeuCau(loi=httpx.ReadTimeout("timed out"))).goi("Xin chào", 16, 0.2)
    with pytest.raises(L.LLMKhongSanSang):
        _client(GhiYeuCau(phan_hoi={"error": "model not loaded"}, ma=500)).goi("Xin chào", 16, 0.2)
    for ma in (503, 404):                       # mã lỗi HTTP kèm thân JSON hợp lệ vẫn là lỗi
        with pytest.raises(L.LLMKhongSanSang):
            _client(GhiYeuCau(phan_hoi=PHAN_HOI_OK, ma=ma)).goi("Xin chào", 16, 0.2)


def test_client_phan_hoi_khong_dung_duoc():
    with pytest.raises(L.LLMKhongSanSang):
        _client(GhiYeuCau(phan_hoi="<html>không phải JSON</html>")).goi("Xin chào", 16, 0.2)
    with pytest.raises(L.LLMKhongSanSang):
        _client(GhiYeuCau(phan_hoi={"model": "m", "choices": []})).goi("Xin chào", 16, 0.2)


# ====================== Nhiệm vụ 4 — dịch vụ FastAPI ======================

class LLMGia:
    """LLM giả: ghi lại lời gọi; có thể trả thêm trường nội bộ hoặc ném LLMKhongSanSang."""

    def __init__(self, loi=None, them=None):
        self.loi, self.them, self.goi_lai = loi, them or {}, []

    def goi(self, cau_hoi, max_tokens, temperature):
        self.goi_lai.append((cau_hoi, max_tokens, temperature))
        if self.loi is not None:
            raise self.loi
        return {"text": f"Đáp: {cau_hoi}", "completion_tokens": 7, "model": "gia-1", **self.them}


@pytest.fixture
def dv():
    import dich_vu
    return dich_vu


def _tc(dv, llm):
    return TestClient(dv.tao_ung_dung(llm))


def test_health_khong_goi_llm(dv):
    llm = LLMGia()
    r = _tc(dv, llm).get("/health")
    assert r.status_code == 200 and r.json() == {"trang_thai": "ok"}
    assert llm.goi_lai == []


def test_chat_hop_le_mac_dinh_va_chuyen_kieu(dv):
    llm = LLMGia()
    c = _tc(dv, llm)
    r = c.post("/chat", json={"cau_hoi": "Phí chuyển tiền liên ngân hàng?"})
    assert r.status_code == 200
    d = r.json()
    assert d["tra_loi"] == "Đáp: Phí chuyển tiền liên ngân hàng?" and d["mo_hinh"] == "gia-1"
    assert d["so_token_sinh"] == 7 and isinstance(d["thoi_gian_s"], float) and d["thoi_gian_s"] >= 0
    assert llm.goi_lai == [("Phí chuyển tiền liên ngân hàng?", 256, 0.2)]      # giá trị mặc định
    r = c.post("/chat", json={"cau_hoi": "ok", "max_tokens": "100", "temperature": 1})
    assert r.status_code == 200 and llm.goi_lai[-1] == ("ok", 100, 1.0)         # "100" được chuyển thành số


def test_chat_loc_truong_noi_bo(dv):
    llm = LLMGia(them={"api_key": "khoa-bi-mat", "system_prompt": "nội bộ"})
    r = _tc(dv, llm).post("/chat", json={"cau_hoi": "Xin chào"})
    assert r.status_code == 200
    assert set(r.json()) == {"tra_loi", "mo_hinh", "so_token_sinh", "thoi_gian_s"}
    assert "khoa-bi-mat" not in r.text


def test_chat_422_hai_loi_cung_luc(dv):
    llm = LLMGia()
    r = _tc(dv, llm).post("/chat", json={"cau_hoi": "", "max_tokens": 5000})
    assert r.status_code == 422
    loi = {tuple(e["loc"]): e["type"] for e in r.json()["detail"]}
    assert loi == {("body", "cau_hoi"): "string_too_short", ("body", "max_tokens"): "less_than_equal"}
    assert llm.goi_lai == []


def test_chat_422_cac_rang_buoc_khac(dv):
    llm = LLMGia()
    c = _tc(dv, llm)
    cases = [
        ({"cau_hoi": "abc", "temperature": 3}, ("body", "temperature"), "less_than_equal"),
        ({"cau_hoi": "abc", "temperature": -0.5}, ("body", "temperature"), "greater_than_equal"),
        ({"cau_hoi": "abc", "max_tokens": 0}, ("body", "max_tokens"), "greater_than_equal"),
        ({"cau_hoi": "x" * 2001}, ("body", "cau_hoi"), "string_too_long"),
        ({}, ("body", "cau_hoi"), "missing"),
    ]
    for body, loc, typ in cases:
        r = c.post("/chat", json=body)
        assert r.status_code == 422, body
        assert (loc, typ) in [(tuple(e["loc"]), e["type"]) for e in r.json()["detail"]], body
    assert c.post("/chat", json={"cau_hoi": "x" * 2000}).status_code == 200    # đúng 2000 ký tự vẫn hợp lệ
    assert len(llm.goi_lai) == 1


def test_chat_503_khong_lo_chi_tiet(dv):
    llm = LLMGia(loi=L.LLMKhongSanSang("ConnectError tới http://10.0.0.5:1234, khoá sk-abc"))
    r = _tc(dv, llm).post("/chat", json={"cau_hoi": "Xin chào"})
    assert r.status_code == 503
    assert r.json() == {"detail": "Máy chủ LLM không phản hồi"}
    assert "10.0.0.5" not in r.text and "sk-abc" not in r.text
    # chỉ LLMKhongSanSang mới thành 503; lỗi lập trình khác không bị che thành 503 (FastAPI trả 500)
    tc = TestClient(dv.tao_ung_dung(LLMGia(loi=RuntimeError("lỗi lập trình"))), raise_server_exceptions=False)
    assert tc.post("/chat", json={"cau_hoi": "Xin chào"}).status_code == 500


def test_dich_vu_dau_cuoi_voi_lmstudio_client_gia_lap(dv):
    h = GhiYeuCau()
    c = _tc(dv, _client(h, model="qwen2.5-7b-instruct"))
    r = c.post("/chat", json={"cau_hoi": "Xin chào", "max_tokens": 32})
    assert r.status_code == 200
    d = r.json()
    assert (d["tra_loi"], d["mo_hinh"], d["so_token_sinh"]) == ("Chào bạn.", "qwen2.5-7b-instruct", 4)
    assert json.loads(h.yeu_cau[0].content)["max_tokens"] == 32
    c2 = _tc(dv, _client(GhiYeuCau(loi=httpx.ConnectError("refused"))))
    r2 = c2.post("/chat", json={"cau_hoi": "Xin chào"})
    assert r2.status_code == 503 and r2.json() == {"detail": "Máy chủ LLM không phản hồi"}
