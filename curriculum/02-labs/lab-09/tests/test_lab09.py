"""Kiểm tra hành vi của LAB-09 — phần BẮT BUỘC (nhiệm vụ 1–3, 33 test, tính điểm).

Test chỉ kiểm tra kết quả và trường hợp biên, không kiểm tra cách cài đặt.
Số liệu kỳ vọng lấy từ các ví dụ đã chạy của bài giảng tuần 9 (Ví dụ 1–5, câu ôn tập 3, 7),
từ cấu hình Qwen2.5-0.5B-Instruct trong du_lieu/ và từ các cấu hình đồ chơi tính tay bên dưới.
Không cần PyTorch, GPU hay mạng. Nhiệm vụ 4 (tuỳ chọn) nằm trong tests/test_optional_lab09.py.
"""
import copy
import json
import os
import unicodedata
from pathlib import Path

import numpy as np
import pytest

import lab09 as L

ROOT = Path(__file__).resolve().parent.parent
DU_LIEU = ROOT / "du_lieu"
TARGET_DIR = ROOT / os.environ.get("LAB_TARGET", "solution")

QWEN = json.loads((DU_LIEU / "config_qwen2.5-0.5b-instruct.json").read_text(encoding="utf-8"))
TONG_QWEN = 494_032_768          # Ví dụ 2 bài giảng; khớp 0,49B của model card
EMB_QWEN = 151_936 * 896          # 136.134.656 tham số embedding

# Cấu hình đồ chơi (giả lập), không dùng chung embedding: tính tay trong test_tong_tham_so_khong_tie
TOY = {"hidden_size": 64, "intermediate_size": 256, "num_hidden_layers": 2,
       "num_attention_heads": 4, "num_key_value_heads": 4, "vocab_size": 1000,
       "tie_word_embeddings": False}

QV = ["q_proj", "v_proj"]
ATT = ["q_proj", "k_proj", "v_proj", "o_proj"]
ALL7 = ["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"]


def u(t):
    return {"role": "user", "content": t}


def a(t):
    return {"role": "assistant", "content": t}


def s(t):
    return {"role": "system", "content": t}


def mau(prompt, completion):
    return {"prompt": prompt, "completion": completion}


# ---------------------------------------------------------------------------
# Nhiệm vụ 1 — kích thước lớp, tham số LoRA, tổng tham số, hệ số co giãn (11 test)
# ---------------------------------------------------------------------------


def test_kich_thuoc_lop_qwen_tu_config():
    k = L.kich_thuoc_lop(QWEN)
    assert set(k) == set(ALL7)
    assert tuple(k["q_proj"]) == (896, 896) and tuple(k["o_proj"]) == (896, 896)
    assert tuple(k["k_proj"]) == (896, 128) and tuple(k["v_proj"]) == (896, 128)   # GQA: 2 x 64
    assert tuple(k["gate_proj"]) == (896, 4864) and tuple(k["up_proj"]) == (896, 4864)
    assert tuple(k["down_proj"]) == (4864, 896)


def test_kich_thuoc_lop_head_dim_va_loi():
    cfg = dict(TOY, num_key_value_heads=2, head_dim=16)
    k = L.kich_thuoc_lop(cfg)
    assert tuple(k["k_proj"]) == (64, 32)
    with pytest.raises(ValueError):
        L.kich_thuoc_lop(dict(TOY, num_attention_heads=5))      # 64 không chia hết cho 5
    thieu = dict(TOY)
    del thieu["intermediate_size"]
    with pytest.raises(ValueError):
        L.kich_thuoc_lop(thieu)


def test_tong_tham_so_khop_model_card():
    tong = L.tong_tham_so_mo_hinh(QWEN)
    assert tong == TONG_QWEN
    assert tong - EMB_QWEN == 357_898_112          # 0,36B không tính embedding


def test_tong_tham_so_khong_tie_va_khong_bias():
    # tuyến tính 4*64*64 + 3*64*256 = 65.536; chuẩn hoá 2*64; bias q,k,v 3*64 -> 65.856 mỗi khối
    # embedding 64.000 + 2 khối + chuẩn hoá cuối 64 + lm_head 64.000 = 259.776
    assert L.tong_tham_so_mo_hinh(TOY) == 259_776
    assert L.tong_tham_so_mo_hinh(TOY, qkv_bias=False) == 259_776 - 2 * 192


def test_lora_qv_r8_tinh_tay():
    # mỗi khối: q 8*(896+896) + v 8*(896+128) = 22.528; x 24 khối
    assert L.so_tham_so_lora(QWEN, 8, QV) == 540_672


def test_lora_bang_vi_du_2():
    ky_vong = {(8, "qv"): 540_672, (8, "att"): 1_081_344, (8, "all"): 4_399_104,
               (16, "qv"): 1_081_344, (16, "att"): 2_162_688, (16, "all"): 8_798_208}
    nhom = {"qv": QV, "att": ATT, "all": ALL7}
    for (r, ten), n in ky_vong.items():
        assert L.so_tham_so_lora(QWEN, r, nhom[ten]) == n, (r, ten)


def test_lora_all_linear_va_cau_on_tap_3():
    assert L.so_tham_so_lora(QWEN, 16, "all-linear") == L.so_tham_so_lora(QWEN, 16, ALL7)
    n = L.so_tham_so_lora(QWEN, 32, ATT)
    assert n == 4_325_376
    assert round(100 * n / TONG_QWEN, 4) == 0.8755


def test_lora_tuyen_tinh_theo_r_va_cung_ngan_sach():
    for mods in (QV, ATT, ALL7):
        assert L.so_tham_so_lora(QWEN, 16, mods) == 2 * L.so_tham_so_lora(QWEN, 8, mods)
    # "dồn hạng" hay "rải lớp": q,v với r=16 bằng 4 lớp attention với r=8
    assert L.so_tham_so_lora(QWEN, 16, QV) == L.so_tham_so_lora(QWEN, 8, ATT)
    assert L.so_tham_so_lora(TOY, 4, ["down_proj"]) == 2 * 4 * (256 + 64)


def test_lora_kiem_tra_tham_so():
    for r in (0, -8, 1.5, True):
        with pytest.raises(ValueError):
            L.so_tham_so_lora(QWEN, r, QV)
    for mods in ([], ["q_proj", "q_proj"], ["lm_head"], "all", "q_proj"):
        with pytest.raises(ValueError):
            L.so_tham_so_lora(QWEN, 8, mods)


def test_he_so_lora_bang_vi_du_2():
    assert L.he_so_lora(8, 8) == pytest.approx(1.0)
    assert L.he_so_lora(32, 16) == pytest.approx(0.5)
    assert L.he_so_lora(16, 32) == pytest.approx(2.0)
    assert L.he_so_lora(8, 8, use_rslora=True) == pytest.approx(2.8284, abs=1e-4)
    assert L.he_so_lora(16, 32, use_rslora=True) == pytest.approx(8.0)
    assert L.he_so_lora(8, 16, use_rslora=True) == pytest.approx(5.6569, abs=1e-4)


def test_he_so_lora_kiem_tra_tham_so():
    for r, alpha in ((0, 8), (-4, 8), (8, 0), (8, -16)):
        with pytest.raises(ValueError):
            L.he_so_lora(r, alpha)


# ---------------------------------------------------------------------------
# Nhiệm vụ 2 — LoRA trên ma trận, bộ nhớ trọng số, chỉ số DPO (11 test)
# ---------------------------------------------------------------------------

W0_VD1 = [[1.0, 0.0, 2.0], [0.0, 1.0, 1.0], [1.0, 1.0, 0.0]]
B_VD1 = [[1.0], [0.0], [2.0]]
A_VD1 = [[0.5, -1.0, 0.0]]
X_VD1 = [1.0, 2.0, 3.0]


def test_lora_forward_vi_du_1():
    h = L.lora_forward(X_VD1, W0_VD1, B_VD1, A_VD1, lora_alpha=2)
    np.testing.assert_allclose(h, [4.0, 5.0, -3.0])


def test_gop_lora_vi_du_1_va_trung_forward():
    W = L.gop_lora(W0_VD1, B_VD1, A_VD1, lora_alpha=2)
    np.testing.assert_allclose(W, [[2, -2, 2], [0, 1, 1], [3, -3, 0]])
    rng = np.random.default_rng(9)
    W0, B, A, x = rng.normal(size=(5, 4)), rng.normal(size=(5, 2)), rng.normal(size=(2, 4)), rng.normal(size=4)
    np.testing.assert_allclose(L.gop_lora(W0, B, A, 16) @ x, L.lora_forward(x, W0, B, A, 16))
    np.testing.assert_allclose(L.gop_lora(W0, B, A, 16) - W0, 8.0 * (B @ A))   # alpha/r = 16/2


def test_lora_B_bang_0_cho_dau_ra_goc():
    B0 = np.zeros((3, 2))
    A = np.ones((2, 3))
    np.testing.assert_allclose(L.lora_forward(X_VD1, W0_VD1, B0, A, 32), np.asarray(W0_VD1) @ X_VD1)
    np.testing.assert_allclose(L.gop_lora(W0_VD1, B0, A, 32), W0_VD1)


def test_lora_khong_sua_dau_vao_va_kiem_tra_kich_thuoc():
    W0, B, A, x = (np.array(m, dtype=float) for m in (W0_VD1, B_VD1, A_VD1, X_VD1))
    ban_sao = [m.copy() for m in (W0, B, A, x)]
    L.lora_forward(x, W0, B, A, 2)
    L.gop_lora(W0, B, A, 2)
    for m, goc in zip((W0, B, A, x), ban_sao):
        np.testing.assert_array_equal(m, goc)
    with pytest.raises(ValueError):
        L.gop_lora(W0, np.ones((2, 1)), A, 2)          # B phải có d = 3 hàng
    with pytest.raises(ValueError):
        L.gop_lora(W0, B, np.ones((2, 3)), 2)          # A phải có r = 1 hàng
    with pytest.raises(ValueError):
        L.lora_forward([1.0, 2.0], W0, B, A, 2)        # x phải có k = 3 phần tử


def test_bo_nho_qwen_vi_du_3():
    assert L.bo_nho_trong_so_gb(TONG_QWEN, "bf16") == pytest.approx(0.9881, abs=1e-4)
    assert L.bo_nho_trong_so_gb(TONG_QWEN, "fp16") == pytest.approx(L.bo_nho_trong_so_gb(TONG_QWEN, "bf16"))
    assert L.bo_nho_trong_so_gb(TONG_QWEN, "4bit") == pytest.approx(0.2470, abs=1e-4)
    assert L.bo_nho_trong_so_gb(TONG_QWEN, "4bit+hs") == pytest.approx(0.2779, abs=1e-4)
    assert L.bo_nho_trong_so_gb(TONG_QWEN, "4bit+dq") == pytest.approx(0.2549, abs=1e-4)


def test_bo_nho_giu_embedding_16bit():
    assert L.bo_nho_trong_so_gb(TONG_QWEN, "4bit+dq", so_tham_so_16bit=EMB_QWEN) == pytest.approx(0.4569, abs=1e-4)
    # giữ toàn bộ ở 16-bit thì chế độ không còn tác dụng
    assert L.bo_nho_trong_so_gb(TONG_QWEN, "4bit", so_tham_so_16bit=TONG_QWEN) == pytest.approx(0.9881, abs=1e-4)


def test_bo_nho_mo_hinh_lon_va_tiet_kiem_dq():
    assert L.bo_nho_trong_so_gb(31e9, "bf16") == pytest.approx(62.0)
    assert L.bo_nho_trong_so_gb(65e9, "4bit") == pytest.approx(32.5)
    tiet_kiem = L.bo_nho_trong_so_gb(65e9, "4bit+hs") - L.bo_nho_trong_so_gb(65e9, "4bit+dq")
    assert tiet_kiem == pytest.approx(3.031, abs=1e-3)        # "khoảng 3 GB" với 65B
    assert L.bo_nho_trong_so_gb(13e9, "4bit+hs") == pytest.approx(7.3125)


def test_bo_nho_kiem_tra_tham_so():
    with pytest.raises(ValueError):
        L.bo_nho_trong_so_gb(1e9, "int8")
    with pytest.raises(ValueError):
        L.bo_nho_trong_so_gb(0, "bf16")
    with pytest.raises(ValueError):
        L.bo_nho_trong_so_gb(1e9, "4bit", so_tham_so_16bit=2e9)
    with pytest.raises(ValueError):
        L.bo_nho_trong_so_gb(1e9, "4bit", so_tham_so_16bit=-1)


def _gan(d, ky_vong, tol=1e-4):
    for khoa, v in ky_vong.items():
        assert d[khoa] == pytest.approx(v, abs=tol), khoa


def test_dpo_vi_du_4_beta_01():
    _gan(L.dpo_metrics(-14, -15, -14, -15), {"loss": 0.6931, "rewards/margins": 0.0, "rewards/accuracies": 0.0})
    _gan(L.dpo_metrics(-12, -16, -14, -15, beta=0.1),
         {"loss": 0.5544, "rewards/chosen": 0.2, "rewards/rejected": -0.1,
          "rewards/margins": 0.3, "rewards/accuracies": 1.0})
    _gan(L.dpo_metrics(-15, -14, -14, -15),
         {"loss": 0.7981, "rewards/chosen": -0.1, "rewards/rejected": 0.1, "rewards/margins": -0.2})


def test_dpo_beta_05_lo_va_cau_on_tap_7():
    assert L.dpo_metrics(-12, -16, -14, -15, beta=0.5)["loss"] == pytest.approx(0.2014, abs=1e-4)
    assert L.dpo_metrics(-15, -14, -14, -15, beta=0.5)["loss"] == pytest.approx(1.3133, abs=1e-4)
    d = L.dpo_metrics(np.array([-14, -12, -15.0]), [-15, -16, -14], [-14, -14, -14], [-15, -15, -15])
    _gan(d, {"loss": (0.6931 + 0.5544 + 0.7981) / 3, "rewards/accuracies": 1 / 3,
             "rewards/chosen": 0.1 / 3, "rewards/margins": 0.1 / 3}, tol=2e-4)
    _gan(L.dpo_metrics(-19, -19, -20, -18), {"loss": 0.5981, "rewards/margins": 0.2, "rewards/accuracies": 1.0})


def test_dpo_on_dinh_so_va_kiem_tra_tham_so():
    d = L.dpo_metrics(-1000.0, 0.0, 0.0, 0.0, beta=1.0)       # margin = -1000
    assert np.isfinite(d["loss"]) and d["loss"] == pytest.approx(1000.0)
    d = L.dpo_metrics(0.0, -1000.0, 0.0, 0.0, beta=1.0)       # margin = +1000
    assert 0.0 <= d["loss"] < 1e-12
    with pytest.raises(ValueError):
        L.dpo_metrics([-1, -2], [-1], [-1, -2], [-1, -2])
    with pytest.raises(ValueError):
        L.dpo_metrics([], [], [], [])
    with pytest.raises(ValueError):
        L.dpo_metrics(-1, -2, -1, -2, beta=0)


# ---------------------------------------------------------------------------
# Nhiệm vụ 3 — kiểm tra, đọc, thống kê, chia bộ dữ liệu chỉ dẫn (11 test)
# ---------------------------------------------------------------------------


def test_kiem_tra_mau_hop_le():
    assert L.kiem_tra_mau(mau([u("Huỷ tour có mất phí không?")], [a("Theo CS-03, ...")])) == []
    assert L.kiem_tra_mau(mau([s("Bạn là trợ lý."), u("Xin chào")], [a("Chào bạn.")])) == []
    assert L.kiem_tra_mau(mau([u("Tôi đã đặt tour."), a("Cảm ơn."), u("Thanh toán khi nào?")],
                              [a("Theo CS-08, ...")])) == []


def test_kiem_tra_mau_thieu_khoa_va_sai_kieu():
    assert L.kiem_tra_mau(["không phải dict"]) == ["SAI_KIEU"]
    assert "THIEU_KHOA" in L.kiem_tra_mau({"prompt": [u("Giờ mở cửa?")]})
    assert "THIEU_KHOA" in L.kiem_tra_mau(mau([u("Hỏi")], [{"role": "assistant"}]))
    assert "SAI_KIEU" in L.kiem_tra_mau({"prompt": "Tour có xe không?", "completion": [a("Có.")]})
    assert "SAI_KIEU" in L.kiem_tra_mau(mau([u("Hỏi")], [{"role": "assistant", "content": 42}]))


def test_kiem_tra_mau_vai_tro_cuoi_prompt_completion():
    assert "VAI_TRO" in L.kiem_tra_mau(mau([u("Hỏi")], [{"role": "bot", "content": "Đáp"}]))
    assert "VAI_TRO" in L.kiem_tra_mau(mau([u("Chào"), s("Trợ lý."), u("Hỏi")], [a("Đáp")]))
    assert "CUOI_PROMPT" in L.kiem_tra_mau(mau([u("Hỏi"), a("Đáp tạm")], [a("Đáp")]))
    assert "CUOI_PROMPT" in L.kiem_tra_mau(mau([], [a("Đáp")]))
    assert "COMPLETION" in L.kiem_tra_mau(mau([u("Hỏi")], [a("Đáp 1"), a("Đáp 2")]))
    assert "COMPLETION" in L.kiem_tra_mau(mau([u("Hỏi")], [u("Đáp")]))
    assert "NOI_DUNG_RONG" in L.kiem_tra_mau(mau([u("Hỏi")], [a("   ")]))
    ma = L.kiem_tra_mau(mau([u("  ")], [{"role": "bot", "content": ""}]))
    assert len(ma) == len(set(ma))                            # mỗi mã tối đa một lần


# Bảng "dòng -> tập mã lỗi kỳ vọng" ở README mục 3, nhiệm vụ 3 (các dòng giả lập, khác tệp du_lieu/).
BANG_QUY_TAC = [
    ('{"prompt": [{"role": "user", "content": "Hỏi"}]}', {"THIEU_KHOA"}),
    ('{"completion": [{"role": "assistant", "content": "Đáp"}]}', {"THIEU_KHOA"}),
    ('{"prompt": "Hỏi", "completion": "Đáp"}', {"SAI_KIEU"}),
    ('{"prompt": {"role": "user", "content": "Hỏi"}, "completion": []}', {"SAI_KIEU", "COMPLETION"}),
    ('{"prompt": [], "completion": [{"role": "assistant", "content": "Đáp"}]}', {"CUOI_PROMPT"}),
    ('{"prompt": [{"role": "system", "content": "Trợ lý."}], "completion": [{"role": "assistant", "content": "Đáp"}]}',
     {"CUOI_PROMPT"}),
    ('{"prompt": ["Hỏi"], "completion": [{"role": "assistant", "content": "Đáp"}]}', {"SAI_KIEU"}),
    ('{"prompt": [{"content": "Hỏi"}], "completion": [{"role": "assistant"}]}', {"THIEU_KHOA"}),
    ('{"prompt": [{"role": "user", "content": "Hỏi"}], "completion": [{"role": "user"}]}',
     {"THIEU_KHOA", "COMPLETION"}),
    ('{"prompt": [{"role": "khach", "content": " "}], "completion": [{"role": "assistant", "content": 7}]}',
     {"VAI_TRO", "NOI_DUNG_RONG", "CUOI_PROMPT", "SAI_KIEU"}),
    ('{"prompt": [{"role": "user", "content": "Hỏi"}], "completion": [{"role": "assistant", "content": "Đáp"}, "Thêm"]}',
     {"SAI_KIEU", "COMPLETION"}),
    ('[{"role": "user", "content": "Hỏi"}]', {"SAI_KIEU"}),
    ('{"prompt": [{"role": "user", "content": "Hỏi"}], "completion": [{"role": "assistant", "content": "Đáp"}], "id": 5}',
     set()),
]


def test_kiem_tra_mau_bang_quy_tac_readme():
    for dong, ky_vong in BANG_QUY_TAC:
        ma = L.kiem_tra_mau(json.loads(dong))
        assert set(ma) == ky_vong, f"{dong} -> {ma}, kỳ vọng {sorted(ky_vong)}"
        assert len(ma) == len(set(ma))
    # doc_jsonl: TRUNG chỉ so với bản ghi hợp lệ trước đó; dòng lỗi không "giữ chỗ" cho câu hỏi.
    van_ban = "\n".join([BANG_QUY_TAC[8][0], BANG_QUY_TAC[12][0], BANG_QUY_TAC[12][0], "{"])
    hop_le, loi = L.doc_jsonl(van_ban)
    assert len(hop_le) == 1
    assert {dong: set(ma) for dong, ma in loi} == {1: {"THIEU_KHOA", "COMPLETION"}, 3: {"TRUNG"}, 4: {"JSON_LOI"}}


def test_kiem_tra_mau_cho_phep_khoa_thua_va_khong_sua_dau_vao():
    m = mau([u("Hỏi")], [a("Đáp")])
    m["nguon"] = "giả lập"
    goc = copy.deepcopy(m)
    assert L.kiem_tra_mau(m) == []
    assert m == goc


def test_doc_jsonl_tep_du_lieu():
    hop_le, loi = L.doc_jsonl((DU_LIEU / "chinh_sach_tour.jsonl").read_text(encoding="utf-8"))
    assert len(hop_le) == 12
    ky_vong = {3: {"TRUNG"}, 4: {"THIEU_KHOA"}, 7: {"JSON_LOI"}, 8: {"CUOI_PROMPT"},
               9: {"COMPLETION"}, 10: {"NOI_DUNG_RONG"}, 11: {"VAI_TRO", "COMPLETION"},
               12: {"VAI_TRO"}, 13: {"SAI_KIEU"}, 17: {"TRUNG"}, 20: {"SAI_KIEU"}}
    assert {dong: set(ma) for dong, ma in loi} == ky_vong
    assert [dong for dong, _ in loi] == sorted(ky_vong)


def test_doc_jsonl_trung_dong_trong_va_thu_tu():
    cau = "Trẻ 5 tuổi tính vé thế nào?"
    dong = [json.dumps(mau([u(cau)], [a("Theo CS-05, 50%.")]), ensure_ascii=False),
            "",
            "   ",
            json.dumps(mau([u("  TRẺ 5 tuổi   tính vé thế nào? ")], [a("Giảm giá.")]), ensure_ascii=False),
            json.dumps(mau([u(unicodedata.normalize("NFD", cau))], [a("Nửa giá.")]), ensure_ascii=False),
            '{"prompt": [',
            json.dumps(mau([u("Câu khác")], [a("Đáp khác")]), ensure_ascii=False)]
    hop_le, loi = L.doc_jsonl("\n".join(dong))
    assert [m["completion"][0]["content"] for m in hop_le] == ["Theo CS-05, 50%.", "Đáp khác"]
    assert loi == [(4, ["TRUNG"]), (5, ["TRUNG"]), (6, ["JSON_LOI"])]
    assert L.doc_jsonl("") == ([], [])


def test_thong_ke_bo_nho():
    ds = [mau([s("Trợ lý."), u("Hỏi 1")], [a("x" * 10)]),
          mau([u("Hỏi 2")], [a("y" * 40)]),
          mau([u("Hỏi 3"), a("Đáp"), u("Hỏi 4")], [a("Có.")])]
    t = L.thong_ke(ds)
    assert t["so_mau"] == 3 and t["so_co_system"] == 1
    assert t["so_luot_prompt_tb"] == pytest.approx(2.0)
    assert t["ky_tu_completion_tb"] == pytest.approx(53 / 3)
    assert t["ky_tu_completion_min"] == 3 and t["ky_tu_completion_max"] == 40
    assert t["so_completion_ngan"] == 2
    assert L.thong_ke(ds, nguong_ngan=5)["so_completion_ngan"] == 1
    assert L.thong_ke(ds, nguong_ngan=10)["so_completion_ngan"] == 1         # đúng bằng ngưỡng: không tính
    assert L.thong_ke([mau([u("Hỏi")], [a("z" * 20)])])["so_completion_ngan"] == 0
    assert L.thong_ke([mau([u("Hỏi")], [a("z" * 19)])])["so_completion_ngan"] == 1
    with pytest.raises(ValueError):
        L.thong_ke([])


def test_chia_train_val_kich_thuoc_roi_nhau_tai_lap():
    ds = [mau([u(f"Câu {i}")], [a(f"Đáp {i}")]) for i in range(20)]
    goc = copy.deepcopy(ds)
    train, val = L.chia_train_val(ds, ti_le_val=0.1, seed=42)
    assert len(train) == 18 and len(val) == 2
    ten = lambda xs: [m["prompt"][0]["content"] for m in xs]
    assert sorted(ten(train) + ten(val)) == sorted(ten(ds))          # rời nhau, đủ phần tử
    train2, val2 = L.chia_train_val(ds, ti_le_val=0.1, seed=42)
    assert ten(train2) == ten(train) and ten(val2) == ten(val)       # cùng seed -> cùng kết quả
    assert ds == goc                                                 # không sửa danh sách gốc
    t3, v3 = L.chia_train_val(ds[:3], ti_le_val=0.1, seed=0)
    assert len(t3) == 2 and len(v3) == 1                             # tối thiểu 1 mẫu val


def test_chia_train_val_seed_va_kiem_tra_tham_so():
    ds = [mau([u(f"Câu {i}")], [a("Đáp")]) for i in range(50)]
    ten = lambda xs: sorted(m["prompt"][0]["content"] for m in xs)
    assert ten(L.chia_train_val(ds, 0.2, seed=1)[1]) != ten(L.chia_train_val(ds, 0.2, seed=2)[1])
    assert len(L.chia_train_val(ds, 0.2, seed=1)[1]) == 10
    for tl in (0, 1, -0.1, 1.5):
        with pytest.raises(ValueError):
            L.chia_train_val(ds, ti_le_val=tl)
    with pytest.raises(ValueError):
        L.chia_train_val(ds[:1])
    with pytest.raises(ValueError):
        L.chia_train_val(ds[:2], ti_le_val=0.9)                     # train sẽ rỗng


def _mau_dung_chuan(m):
    """Kiểm tra độc lập (không dùng mã của sinh viên): True nếu bản ghi đúng định dạng
    prompt-completion hội thoại của bài. Chỉ trả đúng/sai, không gán mã lỗi."""
    def tn_dung(t, vai_tro):
        return (isinstance(t, dict) and t.get("role") in vai_tro
                and isinstance(t.get("content"), str) and t["content"].strip() != "")
    if not isinstance(m, dict):
        return False
    p, c = m.get("prompt"), m.get("completion")
    if not isinstance(p, list) or not p or not isinstance(c, list) or len(c) != 1:
        return False
    return (tn_dung(p[0], ("system", "user", "assistant"))
            and all(tn_dung(t, ("user", "assistant")) for t in p[1:])
            and p[-1]["role"] == "user" and tn_dung(c[0], ("assistant",)))


def test_bo_20_mau_cua_sinh_vien_hop_le():
    """Bộ 20 mẫu nộp kèm (bo_20_mau.jsonl trong thư mục đang chấm): kiểm bằng hàm độc lập
    _mau_dung_chuan (mọi dòng khác rỗng là JSON đúng định dạng, không trùng câu hỏi, >= 20 mẫu),
    rồi kiểm thêm doc_jsonl của bạn trên chính tệp đó cũng không báo lỗi."""
    tep = TARGET_DIR / "bo_20_mau.jsonl"
    assert tep.exists(), f"Thiếu {tep}"
    van_ban = tep.read_text(encoding="utf-8")
    cau_hoi = []
    for so_dong, dong in enumerate(van_ban.splitlines(), start=1):
        if not dong.strip():
            continue
        try:
            m = json.loads(dong)
        except json.JSONDecodeError:
            pytest.fail(f"Dòng {so_dong}: không phải JSON hợp lệ")
        assert _mau_dung_chuan(m), f"Dòng {so_dong}: sai định dạng prompt-completion hội thoại"
        cau_hoi.append(" ".join(unicodedata.normalize("NFC", m["prompt"][-1]["content"]).casefold().split()))
    assert len(cau_hoi) >= 20, f"Chỉ có {len(cau_hoi)} mẫu"
    assert len(set(cau_hoi)) == len(cau_hoi), "Có câu hỏi trùng sau chuẩn hoá"
    hop_le, loi = L.doc_jsonl(van_ban)
    assert loi == [], f"Các dòng lỗi theo doc_jsonl: {loi}"
    assert len(hop_le) == len(cau_hoi)
