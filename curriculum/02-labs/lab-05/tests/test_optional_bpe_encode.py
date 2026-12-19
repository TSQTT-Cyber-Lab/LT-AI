"""Kiểm tra nhiệm vụ 5A, phần tiếp (tuỳ chọn, không tính vào 10 điểm): bpe_encode.

Chạy: LAB_TARGET=starter python -m pytest tests/test_optional_bpe_encode.py -q
"""
from lab05 import bpe_encode

# Thứ tự học của ví dụ LEC-05: (u,g) trước, rồi (u,n), rồi (h,ug).
MERGES = [("u", "g"), ("u", "n"), ("h", "ug")]


def test_encode_applies_merges_in_order():
    assert bpe_encode("hugs", MERGES) == ["hug", "s"]


def test_encode_word_with_partial_merges():
    assert bpe_encode("pun", MERGES) == ["p", "un"]


def test_encode_unseen_characters_stay_separate():
    assert bpe_encode("xyz", MERGES) == ["x", "y", "z"]


def test_encode_empty_word():
    assert bpe_encode("", MERGES) == []


def test_encode_with_no_merges_gives_characters():
    assert bpe_encode("hug", []) == ["h", "u", "g"]
