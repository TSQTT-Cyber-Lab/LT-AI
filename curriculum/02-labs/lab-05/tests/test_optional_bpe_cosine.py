"""Kiểm tra nhiệm vụ 5A và 5B (tuỳ chọn, không tính vào 10 điểm): tự viết BPE, cosine và láng giềng gần nhất.

Các hàm này phải tự viết, không gọi lab05_san.py. 22 test (13 BPE + 9 cosine).
Chạy: LAB_TARGET=starter python -m pytest tests/test_optional_bpe_cosine.py -q
"""
import pytest

from lab05 import bpe_train, cosine_similarity, count_pairs, merge_pair, most_similar

# Tập từ của Ví dụ 1 trong LEC-05 (mục 4): (từ đã tách ký tự, tần suất).
LECTURE_WORDS = {
    ("h", "u", "g"): 10,
    ("p", "u", "g"): 5,
    ("p", "u", "n"): 12,
    ("b", "u", "n"): 4,
    ("h", "u", "g", "s"): 5,
}


# ---------- 5A: BPE tự viết (13 test) ----------

def test_count_pairs_lecture_example():
    counts = count_pairs(LECTURE_WORDS)
    assert counts[("u", "g")] == 20
    assert counts[("p", "u")] == 17
    assert counts[("u", "n")] == 16
    assert counts[("h", "u")] == 15
    assert counts[("g", "s")] == 5


def test_count_pairs_single_token_words_have_no_pairs():
    assert count_pairs({("a",): 3}) == {}
    assert count_pairs({}) == {}


def test_merge_pair_lecture_example():
    merged = merge_pair(LECTURE_WORDS, ("u", "g"))
    assert merged == {
        ("h", "ug"): 10,
        ("p", "ug"): 5,
        ("p", "u", "n"): 12,
        ("b", "u", "n"): 4,
        ("h", "ug", "s"): 5,
    }


def test_merge_pair_left_to_right_no_overlap():
    # ('a','a','a') gộp (a,a): chỉ gộp cặp đầu, không chồng lấn.
    assert merge_pair({("a", "a", "a"): 1}, ("a", "a")) == {("aa", "a"): 1}


def test_merge_pair_does_not_modify_input():
    original = dict(LECTURE_WORDS)
    merge_pair(LECTURE_WORDS, ("u", "g"))
    assert LECTURE_WORDS == original


def test_bpe_first_merge_is_ug():
    merges, _ = bpe_train(LECTURE_WORDS, 1)
    assert merges == [("u", "g")]


def test_bpe_three_merges_match_lecture():
    merges, _ = bpe_train(LECTURE_WORDS, 3)
    assert merges == [("u", "g"), ("u", "n"), ("h", "ug")]


def test_bpe_vocab_size_is_base_plus_merges():
    # |V| = |V0| + M với V0 gồm 7 ký tự nền: b, g, h, n, p, s, u.
    _, vocab = bpe_train(LECTURE_WORDS, 3)
    assert vocab == {"b", "g", "h", "n", "p", "s", "u", "ug", "un", "hug"}
    assert len(vocab) == 7 + 3


def test_bpe_zero_merges_returns_base_vocab():
    merges, vocab = bpe_train(LECTURE_WORDS, 0)
    assert merges == []
    assert vocab == {"b", "g", "h", "n", "p", "s", "u"}


def test_bpe_negative_merges_raises():
    with pytest.raises(ValueError):
        bpe_train(LECTURE_WORDS, -1)


def test_bpe_stops_when_no_pairs_left():
    merges, vocab = bpe_train({("a",): 3}, 5)
    assert merges == []
    assert vocab == {"a"}


def test_bpe_tie_break_chooses_smaller_pair():
    merges, _ = bpe_train({("a", "b"): 1, ("c", "d"): 1}, 1)
    assert merges == [("a", "b")]


def test_bpe_does_not_modify_input():
    original = dict(LECTURE_WORDS)
    bpe_train(LECTURE_WORDS, 3)
    assert LECTURE_WORDS == original


# ---------- 5B: cosine và láng giềng gần nhất tự viết (9 test) ----------

def test_cosine_parallel_vectors_is_one():
    assert cosine_similarity([1, 2, 3], [2, 4, 6]) == pytest.approx(1.0)


def test_cosine_orthogonal_is_zero():
    assert cosine_similarity([1, 0], [0, 5]) == pytest.approx(0.0)


def test_cosine_opposite_is_minus_one():
    assert cosine_similarity([1, 1], [-1, -1]) == pytest.approx(-1.0)


def test_cosine_exact_value():
    # cos giữa (1,0) và (1,1) = 1/sqrt(2)
    assert cosine_similarity([1, 0], [1, 1]) == pytest.approx(0.70710678, abs=1e-7)


def test_cosine_zero_vector_raises():
    with pytest.raises(ValueError):
        cosine_similarity([0, 0], [1, 2])


def test_cosine_length_mismatch_raises():
    with pytest.raises(ValueError):
        cosine_similarity([1, 2], [1, 2, 3])


def test_most_similar_picks_highest_cosine():
    table = {"mèo": [1.0, 0.0], "chó": [0.0, 1.0], "mèo con": [0.9, 0.1]}
    assert most_similar([1.0, 0.0], table) == "mèo"


def test_most_similar_tie_breaks_alphabetically():
    table = {"b": [1.0, 0.0], "a": [1.0, 0.0]}
    assert most_similar([1.0, 0.0], table) == "a"


def test_most_similar_empty_table_raises():
    with pytest.raises(ValueError):
        most_similar([1.0, 0.0], {})
