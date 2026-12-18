"""Kiểm tra LAB-07 — nhiệm vụ 4 (TUỲ CHỌN, 7 test, không tính vào điểm bắt buộc).

generate_sampling gọi decoding_distribution và generate_greedy của nhiệm vụ 2–3,
nên chỉ chạy đúng khi các hàm đó đã đúng.
"""
import numpy as np
import pytest

import lab07 as L
import toy_models as M


def test_pad_batch_left_puts_real_tokens_at_the_end():
    ids, mask = L.pad_batch([[5, 6, 7], [8, 9, 10, 11, 12]], pad_id=0, side="left")
    assert ids.tolist() == [[0, 0, 5, 6, 7], [8, 9, 10, 11, 12]]
    assert mask.tolist() == [[0, 0, 1, 1, 1], [1, 1, 1, 1, 1]]


def test_pad_batch_right_and_last_position():
    ids, mask = L.pad_batch([[5, 6, 7], [8, 9, 10, 11, 12]], pad_id=0, side="right")
    assert ids.tolist() == [[5, 6, 7, 0, 0], [8, 9, 10, 11, 12]]
    assert mask.tolist() == [[1, 1, 1, 0, 0], [1, 1, 1, 1, 1]]
    # Đệm phải: vị trí cuối của hàng ngắn là token đệm (mô hình sẽ sinh tiếp sau token đệm)
    assert ids[0, -1] == 0 and mask[0, -1] == 0


def test_pad_batch_validates():
    with pytest.raises(ValueError):
        L.pad_batch([[1, 2]], pad_id=0, side="center")
    with pytest.raises(ValueError):
        L.pad_batch([], pad_id=0)


def test_generate_sampling_reproducible_with_seed():
    kw = dict(max_new_tokens=8, seed=3, eos_id=M.EOS, temperature=1.5)
    a = L.generate_sampling(M.bigram_next_logits, [1], **kw)
    b = L.generate_sampling(M.bigram_next_logits, [1], **kw)
    assert a == b
    assert 1 <= len(a) <= 8


def test_generate_sampling_top_k_1_equals_greedy():
    for pen in (1.0, 1.2):
        g = L.generate_greedy(M.bigram_next_logits, [1], 7, eos_id=M.EOS, repetition_penalty=pen)
        s = L.generate_sampling(M.bigram_next_logits, [1], 7, seed=11, eos_id=M.EOS,
                                top_k=1, repetition_penalty=pen)
        assert s == g


def test_generate_sampling_only_emits_tokens_allowed_by_top_k():
    # Sau "biển", top-k = 2 chỉ còn "đẹp" (3,0) và "xanh" (1,0)
    seen = set()
    for seed in range(100):
        out = L.generate_sampling(M.bigram_next_logits, [1], 1, seed=seed, top_k=2)
        seen.add(out[0])
    assert seen <= {2, 4}
    assert seen == {2, 4}


def test_generate_sampling_stops_at_eos():
    out = L.generate_sampling(M.bigram_next_logits, [5], 5, seed=0, eos_id=M.EOS, top_k=1)
    assert out == [0]
    assert np.all(np.array(out) >= 0)
