"""Kiểm tra hành vi các hàm bắt buộc của LAB-05 (nhiệm vụ 1–4): 40 test.

Kiểm tra qua giao diện công khai, không kiểm tra cách cài đặt bên trong.
Chạy (lời giải): python -m pytest tests/test_lab05.py -q
Tự kiểm tra bản của bạn: LAB_TARGET=starter python -m pytest tests/test_lab05.py -q
"""
import unicodedata

import pytest

from lab05 import (
    EmbeddingTable,
    bpe_train,
    count_pairs,
    cosine_similarity,
    merge_pair,
    most_similar,
    tokenize_char,
    tokenize_word,
    unk_rate,
)

# Tập từ của Ví dụ 1 trong LEC-05 (mục 4): (từ đã tách ký tự, tần suất).
LECTURE_WORDS = {
    ("h", "u", "g"): 10,
    ("p", "u", "g"): 5,
    ("p", "u", "n"): 12,
    ("b", "u", "n"): 4,
    ("h", "u", "g", "s"): 5,
}


# ---------- Nhiệm vụ 1: tokenization (12 test) ----------

def test_tokenize_word_english_with_punctuation():
    assert tokenize_word("I love NLP.") == ["I", "love", "NLP", "."]


def test_tokenize_word_vietnamese_sentence():
    assert tokenize_word("Tôi muốn chuyển khoản liên ngân hàng") == [
        "Tôi", "muốn", "chuyển", "khoản", "liên", "ngân", "hàng",
    ]


def test_tokenize_word_keeps_digits_and_symbols():
    assert tokenize_word("Chi phí: 50.000 đ") == ["Chi", "phí", ":", "50", ".", "000", "đ"]


def test_tokenize_word_nfd_input_same_as_nfc():
    # Chữ có dấu ở dạng NFD (dấu tách rời) phải cho cùng token với dạng NFC.
    nfd = unicodedata.normalize("NFD", "chuyển khoản")
    assert tokenize_word(nfd) == ["chuyển", "khoản"]


def test_tokenize_word_empty_and_spaces_only():
    assert tokenize_word("") == []
    assert tokenize_word("   ") == []


def test_tokenize_word_rejects_non_string():
    with pytest.raises(TypeError):
        tokenize_word(123)


def test_tokenize_char_drops_spaces():
    assert tokenize_char("ab c") == ["a", "b", "c"]


def test_tokenize_char_vietnamese_one_char_per_code_point():
    # "hàng" có 4 ký tự trong dạng NFC (chữ 'à' là một ký tự).
    tokens = tokenize_char("hàng")
    assert len(tokens) == 4
    assert "".join(tokens) == "hàng"


def test_tokenize_char_empty():
    assert tokenize_char("") == []


def test_unk_rate_partial():
    assert unk_rate(["a", "b", "z"], {"a", "b"}) == pytest.approx(1 / 3)


def test_unk_rate_all_known():
    assert unk_rate(["a", "b"], {"a", "b", "c"}) == 0.0


def test_unk_rate_empty_tokens():
    assert unk_rate([], {"a"}) == 0.0


# ---------- Nhiệm vụ 2: BPE (13 test) ----------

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


# ---------- Nhiệm vụ 3: bảng tra cứu embedding (6 test) ----------

WEIGHTS = [[1.0, 0.0], [0.0, 1.0], [2.0, 2.0]]


def test_lookup_returns_rows_of_weight():
    table = EmbeddingTable(3, 2, weights=WEIGHTS)
    assert table.lookup([[2, 0], [1, 1]]) == [
        [[2.0, 2.0], [1.0, 0.0]],
        [[0.0, 1.0], [0.0, 1.0]],
    ]


def test_output_shape_matches_nn_embedding_rule():
    # Ví dụ 3 của LEC-05: bảng 10 x 4, lô 2 x 3 -> (2, 3, 4).
    table = EmbeddingTable(10, 4)
    ids = [[1, 5, 2], [7, 0, 3]]
    assert table.output_shape(ids) == (2, 3, 4)
    out = table.lookup(ids)
    assert len(out) == 2 and all(len(row) == 3 for row in out)
    assert all(len(vec) == 4 for row in out for vec in row)


def test_lookup_returns_copy_not_reference():
    table = EmbeddingTable(3, 2, weights=WEIGHTS)
    out = table.lookup([[0]])
    out[0][0][0] = 99.0
    assert table.lookup([[0]]) == [[[1.0, 0.0]]]


def test_lookup_index_out_of_range_raises():
    table = EmbeddingTable(3, 2, weights=WEIGHTS)
    with pytest.raises(IndexError):
        table.lookup([[3]])
    with pytest.raises(IndexError):
        table.lookup([[-1]])


def test_lookup_rejects_float_ids():
    table = EmbeddingTable(3, 2, weights=WEIGHTS)
    with pytest.raises(TypeError):
        table.lookup([[1.0]])


def test_output_shape_rejects_ragged_or_empty_batch():
    table = EmbeddingTable(3, 2, weights=WEIGHTS)
    with pytest.raises(ValueError):
        table.output_shape([[1, 2], [3]])
    with pytest.raises(ValueError):
        table.output_shape([])


# ---------- Nhiệm vụ 4: cosine và láng giềng gần nhất (9 test) ----------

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
