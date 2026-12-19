"""Kiểm tra phần bắt buộc của LAB-05 (nhiệm vụ 1–4, CLO1 · Bloom 2): 25 test.

Các hàm bắt buộc gọi mã có sẵn trong lab05_san.py rồi đọc, so sánh và diễn giải kết quả.
Kiểm tra qua giao diện công khai, không kiểm tra cách cài đặt bên trong.
Chạy (lời giải): python -m pytest tests/test_lab05.py -q
Tự kiểm tra bản của bạn: LAB_TARGET=starter python -m pytest tests/test_lab05.py -q
"""
import copy
import unicodedata

import pytest

from lab05 import (
    lookup_error_kind,
    predict_shape,
    rank_by_cosine,
    summarize_merges,
    token_counts,
    unk_rate,
    why_chosen,
)
from lab05_san import EmbeddingTable, bpe_trace

# Tập từ của Ví dụ 1 trong LEC-05 (mục 4).
LECTURE_WORDS = {
    ("h", "u", "g"): 10,
    ("p", "u", "g"): 5,
    ("p", "u", "n"): 12,
    ("b", "u", "n"): 4,
    ("h", "u", "g", "s"): 5,
}

# Tập từ nhỏ khác Ví dụ 1, để test không thay cho câu 2 của báo cáo.
SMALL_WORDS = {("a", "b", "c"): 3, ("a", "b"): 2, ("b", "c"): 1}


# ---------- Nhiệm vụ 1: đếm token bằng tokenizer có sẵn (8 test) ----------

def test_token_counts_english_with_punctuation():
    # word: I, love, NLP, .  — char: I l o v e N L P . (bỏ khoảng trắng)
    assert token_counts("I love NLP.") == {"word": 4, "char": 9}


def test_token_counts_digits_and_symbols():
    # word: Chi, phí, :, 50, ., 000, đ — char: 14 ký tự không tính khoảng trắng
    assert token_counts("Chi phí: 50.000 đ") == {"word": 7, "char": 14}


def test_token_counts_nfd_input_same_as_nfc():
    nfd = unicodedata.normalize("NFD", "chuyển khoản")
    assert token_counts(nfd) == {"word": 2, "char": 11}


def test_token_counts_empty_text():
    assert token_counts("") == {"word": 0, "char": 0}


def test_token_counts_rejects_non_string():
    with pytest.raises(TypeError):
        token_counts(123)


def test_unk_rate_partial():
    assert unk_rate(["a", "b", "z"], {"a", "b"}) == pytest.approx(1 / 3)


def test_unk_rate_all_known():
    assert unk_rate(["a", "b"], {"a", "b", "c"}) == 0.0


def test_unk_rate_empty_tokens():
    assert unk_rate([], {"a"}) == 0.0


# ---------- Nhiệm vụ 2: đọc bảng các vòng BPE (6 test) ----------

def test_summarize_merges_small_words():
    trace = bpe_trace(SMALL_WORDS, 3)
    assert summarize_merges(trace) == [(("a", "b"), 5), (("ab", "c"), 3), (("b", "c"), 1)]


def test_summarize_merges_empty_trace():
    assert summarize_merges(bpe_trace(LECTURE_WORDS, 0)) == []


def test_why_chosen_lecture_round_one():
    # Vòng 1 của Ví dụ 1 (LEC-05 mục 4, bước 2): (u,g)=20, đứng thứ hai là (p,u)=17.
    first = bpe_trace(LECTURE_WORDS, 1)[0]
    assert why_chosen(first) == (("u", "g"), 20, ("p", "u"), 17)


def test_why_chosen_runner_up_tie_is_lexicographic():
    record = {"round": 1, "pair": ("a", "b"),
              "counts": {("a", "b"): 3, ("c", "d"): 2, ("b", "c"): 2}}
    assert why_chosen(record) == (("a", "b"), 3, ("b", "c"), 2)


def test_why_chosen_single_pair_has_no_runner_up():
    record = {"round": 1, "pair": ("a", "b"), "counts": {("a", "b"): 3}}
    assert why_chosen(record) == (("a", "b"), 3, None, None)


def test_why_chosen_every_round_and_no_mutation():
    trace = bpe_trace(SMALL_WORDS, 3)
    saved = copy.deepcopy(trace)
    results = [why_chosen(rec) for rec in trace]
    assert trace == saved
    assert results[1] == (("ab", "c"), 3, ("b", "c"), 1)
    assert results[2] == (("b", "c"), 1, None, None)


# ---------- Nhiệm vụ 3: xếp hạng theo cosine có sẵn (5 test) ----------

ANIMALS = {"mèo": [1.0, 0.0], "chó": [0.0, 1.0], "mèo con": [0.9, 0.1]}


def test_rank_by_cosine_order():
    names = [name for name, _ in rank_by_cosine([1.0, 0.0], ANIMALS)]
    assert names == ["mèo", "mèo con", "chó"]


def test_rank_by_cosine_scores():
    scores = [score for _, score in rank_by_cosine([1.0, 0.0], ANIMALS)]
    assert scores == pytest.approx([1.0, 0.9 / 0.82 ** 0.5, 0.0])


def test_rank_by_cosine_tie_breaks_alphabetically():
    # "a" và "b" cùng hướng với truy vấn (cosine = 1) dù độ dài khác nhau.
    table = {"b": [2.0, 0.0], "a": [1.0, 0.0], "c": [0.0, 1.0]}
    assert [name for name, _ in rank_by_cosine([1.0, 0.0], table)] == ["a", "b", "c"]


def test_rank_by_cosine_empty_table_raises():
    with pytest.raises(ValueError):
        rank_by_cosine([1.0, 0.0], {})


def test_rank_by_cosine_propagates_cosine_errors():
    with pytest.raises(ValueError):
        rank_by_cosine([1.0, 0.0], {"a": [1.0, 0.0], "không": [0.0, 0.0]})
    with pytest.raises(ValueError):
        rank_by_cosine([1.0, 0.0], {"a": [1.0, 0.0, 0.0]})


# ---------- Nhiệm vụ 4: shape và lỗi của bảng tra cứu embedding (6 test) ----------

def test_predict_shape_batch_of_sequences():
    # Ví dụ 3 của LEC-05: lô 2 x 3, H = 4 -> (2, 3, 4).
    assert predict_shape((2, 3), 4) == (2, 3, 4)


def test_predict_shape_single_sequence():
    assert predict_shape([5], 8) == (5, 8)


def test_predict_shape_agrees_with_given_table():
    table = EmbeddingTable(10, 4)
    for ids in ([[1, 5, 2], [7, 0, 3]], [[9]], [[]]):
        batch = (len(ids), len(ids[0]))
        assert predict_shape(batch, table.embedding_dim) == table.output_shape(ids)


def test_predict_shape_rejects_invalid_arguments():
    with pytest.raises(ValueError):
        predict_shape((2, 3), 0)
    with pytest.raises(ValueError):
        predict_shape((2, -1), 4)
    with pytest.raises(ValueError):
        predict_shape((2, 3), 4.0)


def test_lookup_error_kind_type_errors():
    table = EmbeddingTable(3, 2)
    assert lookup_error_kind(table, [[1.0]]) == "TypeError"
    assert lookup_error_kind(table, [["1"]]) == "TypeError"


def test_lookup_error_kind_index_error_and_success():
    table = EmbeddingTable(3, 2)
    assert lookup_error_kind(table, [[3]]) == "IndexError"
    assert lookup_error_kind(table, [[-1]]) == "IndexError"
    assert lookup_error_kind(table, [[0, 2], [1, 1]]) is None
