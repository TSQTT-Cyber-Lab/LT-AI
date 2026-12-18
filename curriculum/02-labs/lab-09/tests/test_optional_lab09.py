"""Kiểm tra LAB-09 — nhiệm vụ 4 (TUỲ CHỌN, 7 test, không tính vào điểm bắt buộc).

tach_messages và kiem_tra_mau_uu_tien dùng lại kiem_tra_mau của nhiệm vụ 3,
nên chỉ chạy đúng khi hàm đó đã đúng.
"""
import copy

import pytest

import lab09 as L


def u(t):
    return {"role": "user", "content": t}


def a(t):
    return {"role": "assistant", "content": t}


def s(t):
    return {"role": "system", "content": t}


def test_tach_messages_co_ban():
    kq = L.tach_messages({"messages": [u("What color is the sky?"), a("It is blue.")]})
    assert kq == {"prompt": [u("What color is the sky?")], "completion": [a("It is blue.")]}
    assert L.kiem_tra_mau(kq) == []


def test_tach_messages_nhieu_luot_va_khong_sua_dau_vao():
    goc = {"messages": [s("Trợ lý chính sách."), u("Tôi đã đặt tour."), a("Cảm ơn."),
                        u("Thanh toán khi nào?"), a("Theo CS-08, chậm nhất 1 ngày trước khởi hành.")]}
    ban_sao = copy.deepcopy(goc)
    kq = L.tach_messages(goc)
    assert [m["role"] for m in kq["prompt"]] == ["system", "user", "assistant", "user"]
    assert kq["completion"] == [a("Theo CS-08, chậm nhất 1 ngày trước khởi hành.")]
    kq["prompt"][0]["content"] = "đã đổi"
    assert goc == ban_sao


def test_tach_messages_bao_loi():
    for xau in ({"messages": []}, {"messages": [u("Hỏi")]}, {"text": "The sky is blue."},
                {"messages": [a("Đáp"), a("Đáp nữa")]}, "messages"):
        with pytest.raises(ValueError):
            L.tach_messages(xau)


PROMPT = [u("Huỷ tour trước 7 ngày có mất phí không?")]
CHOSEN = [a("Theo chính sách CS-03, huỷ trước 7 ngày được hoàn 100% tiền cọc.")]
REJECTED = [a("Không mất phí.")]          # đáp án cụt ở dòng 3 Ví dụ 5 bài giảng


def test_mau_uu_tien_hop_le():
    assert L.kiem_tra_mau_uu_tien({"prompt": PROMPT, "chosen": CHOSEN, "rejected": REJECTED}) == []


def test_mau_uu_tien_thieu_khoa():
    assert "THIEU_KHOA" in L.kiem_tra_mau_uu_tien({"prompt": PROMPT, "chosen": CHOSEN})
    assert L.kiem_tra_mau_uu_tien(["prompt", "chosen", "rejected"]) == ["SAI_KIEU"]


def test_mau_uu_tien_giong_nhau():
    gan_giong = [a("  theo chính sách CS-03, huỷ trước 7 ngày được hoàn 100% tiền cọc. ")]
    assert "GIONG_NHAU" in L.kiem_tra_mau_uu_tien({"prompt": PROMPT, "chosen": CHOSEN, "rejected": gan_giong})


def test_mau_uu_tien_sai_vai_tro():
    ma = L.kiem_tra_mau_uu_tien({"prompt": PROMPT, "chosen": CHOSEN, "rejected": [u("Không mất phí.")]})
    assert "COMPLETION" in ma
    ma = L.kiem_tra_mau_uu_tien({"prompt": [a("Đáp")], "chosen": CHOSEN, "rejected": REJECTED})
    assert "CUOI_PROMPT" in ma
