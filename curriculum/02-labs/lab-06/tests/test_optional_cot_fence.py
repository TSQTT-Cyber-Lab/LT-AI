"""Kiểm tra LAB-06 — nhiệm vụ 4 (TUỲ CHỌN, 7 test, không tính vào 10 điểm).

Chạy ngoại tuyến, không gọi API. Test cuối dùng kiem_tra_json của nhiệm vụ 1,
nên chỉ đạt khi nhiệm vụ 1 đã đúng.
"""
import json

import lab06 as L


def test_extract_answer_basic():
    text = "Bước 1: 3 × 24 = 72. Bước 2: 72 − 15 = 57. Bước 3: 57 + 24 = 81. <answer>81</answer>"
    assert L.extract_answer(text) == 81


def test_extract_answer_whitespace_and_newlines():
    assert L.extract_answer("Lời giải...\n<answer>\n  42 \n</answer>\n") == 42


def test_extract_answer_missing_tag():
    assert L.extract_answer("Đáp án là 81") is None


def test_extract_answer_not_integer():
    assert L.extract_answer("<answer>tám mươi mốt</answer>") is None


def test_strip_code_fence_json_block():
    inner = '{"a": 1}'
    assert L.strip_code_fence("```json\n" + inner + "\n```") == inner
    assert L.strip_code_fence("  ```\n" + inner + "\n```  ") == inner


def test_strip_code_fence_plain_text_unchanged():
    assert L.strip_code_fence('  {"a": 1}\n') == '{"a": 1}'


def test_strip_then_validate_recovers_fenced_json():
    obj = {"nganh": "Du lịch", "loai_cau_hoi": "diem_chuan", "muc_uu_tien": 3, "can_tu_van_vien": True}
    fenced = "```json\n" + json.dumps(obj, ensure_ascii=False) + "\n```"
    assert L.kiem_tra_json(fenced)[0] == "LOI_CU_PHAP"
    assert L.kiem_tra_json(L.strip_code_fence(fenced))[0] == "HOP_LE"
