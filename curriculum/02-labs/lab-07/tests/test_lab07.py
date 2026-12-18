"""Kiểm tra hành vi của LAB-07 — phần BẮT BUỘC (nhiệm vụ 1–3, 33 test, tính điểm).

Test chỉ kiểm tra kết quả và trường hợp biên, không kiểm tra cách cài đặt.
Số liệu kỳ vọng lấy từ các ví dụ đã chạy của bài giảng tuần 7 (Ví dụ 1–4, câu ôn tập 3–5)
và từ các mô hình đồ chơi trong tests/toy_models.py. Không cần PyTorch, không tải mô hình.
Nhiệm vụ 4 (tuỳ chọn) nằm trong tests/test_optional_lab07.py.
"""
import numpy as np
import pytest

import lab07 as L
import toy_models as M

LOGITS_VD1 = [3.0, 2.0, 1.5, 0.5, -1.0]       # Ví dụ 1: biển, hải sản, yến sào, núi, mưa
LOGITS_C3 = [2.0, 1.0, 0.0, -1.0]              # Câu ôn tập 3


def _close(a, b, tol=1e-4):
    np.testing.assert_allclose(np.asarray(a, dtype=float), np.asarray(b, dtype=float), atol=tol)


# ---------- Nhiệm vụ 1 (cơ bản): softmax, top_k_filter, top_p_filter, greedy_pick — 12 test ----------

def test_softmax_t1_matches_lecture():
    _close(L.softmax(LOGITS_VD1), [0.5912, 0.2175, 0.1319, 0.0485, 0.0108])


def test_softmax_temperature_sharpens_and_flattens():
    _close(L.softmax(LOGITS_VD1, temperature=0.5), [0.8388, 0.1135, 0.0418, 0.0057, 0.0003])
    _close(L.softmax(LOGITS_VD1, temperature=2.0), [0.3999, 0.2425, 0.1889, 0.1146, 0.0541])


def test_softmax_is_stable_for_large_logits_and_handles_neg_inf():
    p = L.softmax([1000.0, 999.0, -np.inf])
    assert np.all(np.isfinite(p))
    _close(p, [0.7311, 0.2689, 0.0])


def test_softmax_rejects_bad_temperature_and_all_neg_inf():
    for t in (0, -1.0):
        with pytest.raises(ValueError):
            L.softmax(LOGITS_VD1, temperature=t)
    with pytest.raises(ValueError):
        L.softmax([-np.inf, -np.inf])


def test_top_k_keeps_k_largest_and_masks_rest():
    z = L.top_k_filter(LOGITS_VD1, 3)
    assert list(z[:3]) == [3.0, 2.0, 1.5]
    assert np.isneginf(z[3]) and np.isneginf(z[4])
    _close(L.softmax(z), [0.6285, 0.2312, 0.1402, 0.0, 0.0])


def test_top_k_zero_none_or_large_k_means_no_filter_and_negative_k_rejected():
    for k in (None, 0, 5, 10):
        _close(L.top_k_filter(LOGITS_VD1, k), LOGITS_VD1)
    with pytest.raises(ValueError):
        L.top_k_filter(LOGITS_VD1, -1)


def test_top_k_keeps_ties_at_threshold():
    z = L.top_k_filter([2.0, 1.0, 1.0, 0.0], 2)
    assert np.isfinite(z[:3]).all()
    assert np.isneginf(z[3])


def test_top_k_does_not_modify_input():
    x = np.array(LOGITS_VD1)
    L.top_k_filter(x, 2)
    _close(x, LOGITS_VD1)


def test_top_p_nucleus_matches_lecture():
    _close(L.softmax(L.top_p_filter(LOGITS_VD1, 0.75)), [0.7311, 0.2689, 0.0, 0.0, 0.0])
    _close(L.softmax(L.top_p_filter(LOGITS_C3, 0.8)), [0.7311, 0.2689, 0.0, 0.0])
    # Ranh giới: loại token có tổng tích luỹ <= 1 - p (dấu bằng cũng loại).
    # [0,5; 0,5] với p = 0,5: tổng tích luỹ của token đầu đúng bằng 0,5 = 1 - p, nên chỉ giữ 1 token.
    assert np.isfinite(L.top_p_filter([0.0, 0.0], 0.5)).sum() == 1


def test_top_p_adapts_to_peaked_and_flat_distributions():
    nhon = L.top_p_filter([6.0, 2.0, 1.0, 0.5, 0.0], 0.9)
    assert np.isfinite(nhon).sum() == 1
    phang = L.top_p_filter([1.0, 0.9, 0.8, 0.7, 0.6], 0.9)
    assert np.isfinite(phang).sum() == 5


def test_top_p_keeps_min_tokens_validates_p_and_does_not_modify_input():
    z = L.top_p_filter([10.0, 0.0, -5.0], 0.01)
    assert np.isfinite(z).sum() == 1 and np.isfinite(z[0])
    z2 = L.top_p_filter([10.0, 0.0, -5.0], 0.01, min_tokens_to_keep=2)
    assert list(np.isfinite(z2)) == [True, True, False]
    x = np.array(LOGITS_VD1)
    L.top_p_filter(x, 0.5)
    _close(x, LOGITS_VD1)
    for p in (0.0, -0.1, 1.5):
        with pytest.raises(ValueError):
            L.top_p_filter(LOGITS_VD1, p)


def test_greedy_pick_argmax_and_tie_breaks_to_smallest_index():
    assert L.greedy_pick(LOGITS_VD1) == 0
    assert L.greedy_pick([0.1, 2.0, 2.0, -1.0]) == 1


# ---------- Nhiệm vụ 2 (vận dụng): repetition penalty, phân phối kết hợp, lấy mẫu — 12 test ----------

def test_repetition_penalty_divides_positive_multiplies_negative():
    z = L.apply_repetition_penalty(LOGITS_VD1, [0, 4], 1.2)
    _close(z, [2.5, 2.0, 1.5, 0.5, -1.2])


def test_repetition_penalty_applies_once_per_token():
    z = L.apply_repetition_penalty(LOGITS_VD1, [0, 0, 0, 4, 4], 1.2)
    _close(z, [2.5, 2.0, 1.5, 0.5, -1.2])


def test_repetition_penalty_one_is_identity_and_input_untouched():
    x = np.array(LOGITS_VD1)
    _close(L.apply_repetition_penalty(x, [0, 1, 2], 1.0), LOGITS_VD1)
    L.apply_repetition_penalty(x, [0, 4], 1.5)
    _close(x, LOGITS_VD1)


def test_repetition_penalty_validates_arguments():
    with pytest.raises(ValueError):
        L.apply_repetition_penalty(LOGITS_VD1, [0], 0.0)
    with pytest.raises(ValueError):
        L.apply_repetition_penalty(LOGITS_VD1, [7], 1.2)


def test_distribution_with_penalty_matches_lecture_example_4():
    q = L.decoding_distribution(LOGITS_VD1, repetition_penalty=1.2, prev_ids=[0, 4])
    _close(q, [0.4685, 0.2842, 0.1724, 0.0634, 0.0116])


def test_distribution_temperature_then_top_p():
    q = L.decoding_distribution(LOGITS_VD1, temperature=0.5, top_p=0.9)
    _close(q, [0.8808, 0.1192, 0.0, 0.0, 0.0])


def test_distribution_top_p_is_computed_after_top_k_renormalisation():
    # Ví dụ 1 bước 8: k=3 rồi p=0,85 giữ 2 token (không phải 3)
    _close(L.decoding_distribution(LOGITS_VD1, top_k=3, top_p=0.85), [0.7311, 0.2689, 0.0, 0.0, 0.0])
    # Câu ôn tập 3d: k=3 rồi p=0,9 giữ 2 token
    _close(L.decoding_distribution(LOGITS_C3, top_k=3, top_p=0.9), [0.7311, 0.2689, 0.0, 0.0])


def test_distribution_combines_penalty_and_temperature():
    # Câu ôn tập 4 với T = 0,5: cả phạt lặp và temperature cùng được áp.
    # Lưu ý: hai phép này giao hoán ((z/θ)/T = (z/T)/θ, (z·θ)/T = (z/T)·θ), nên test này
    # KHÔNG kiểm được thứ tự giữa chúng; thứ tự được kiểm ở test ngay sau (phạt trước top-k/top-p).
    q = L.decoding_distribution(LOGITS_C3, temperature=0.5, repetition_penalty=1.2, prev_ids=[0, 3])
    expected = L.softmax(np.array([2.0 / 1.2, 1.0, 0.0, -1.2]) / 0.5)
    _close(q, expected, tol=1e-9)
    _close(L.decoding_distribution(LOGITS_C3, repetition_penalty=1.2, prev_ids=[0, 3]),
           [0.5684, 0.2919, 0.1074, 0.0323])


def test_distribution_penalty_is_applied_before_top_k_and_top_p():
    # Phạt 2,0 cho token 0: logit 3,0 -> 1,5 < 2,0, nên token 1 lên hạng nhất TRƯỚC khi lọc
    # (logits sau phạt [1,5; 2,0; 1,5; 0,5; -1,0], softmax [0,2440; 0,4023; 0,2440; 0,0898; 0,0200]).
    # Nếu lọc trước rồi mới phạt, top-k/top-p đã giữ token 0 (xác suất 0,5912) và loại token 1.
    _close(L.decoding_distribution(LOGITS_VD1, top_k=1, repetition_penalty=2.0, prev_ids=[0]),
           [0.0, 1.0, 0.0, 0.0, 0.0])
    _close(L.decoding_distribution(LOGITS_VD1, top_p=0.3, repetition_penalty=2.0, prev_ids=[0]),
           [0.0, 1.0, 0.0, 0.0, 0.0])
    # top_k = 2 sau phạt: ngưỡng 1,5 có hai token đồng hạng (0 và 2) nên giữ 3 token;
    # lọc trước rồi phạt sẽ chỉ giữ token 0, 1 và ra [0,3775; 0,6225; 0; 0; 0].
    _close(L.decoding_distribution(LOGITS_VD1, top_k=2, repetition_penalty=2.0, prev_ids=[0]),
           [0.2741, 0.4519, 0.2741, 0.0, 0.0])


def test_sample_tokens_reproducible_with_seed():
    q = L.decoding_distribution(LOGITS_VD1, top_p=0.75)
    a = L.sample_tokens(q, 50, seed=7)
    b = L.sample_tokens(q, 50, seed=7)
    assert len(a) == 50
    assert list(a) == list(b)


def test_sample_tokens_frequencies_follow_distribution():
    q = L.decoding_distribution(LOGITS_VD1, top_p=0.75)
    mau = np.asarray(L.sample_tokens(q, 4000, seed=42))
    dem = np.bincount(mau, minlength=5)
    assert dem[2:].sum() == 0                     # token bị lọc không bao giờ được rút
    assert abs(dem[0] / 4000 - 0.7311) < 0.03


def test_sample_tokens_rejects_invalid_distribution():
    with pytest.raises(ValueError):
        L.sample_tokens([0.5, 0.6], 10, seed=0)
    with pytest.raises(ValueError):
        L.sample_tokens([1.2, -0.2], 10, seed=0)


# ---------- Nhiệm vụ 3 (vận dụng): vòng lặp tự hồi quy và Beam Search — 9 test ----------

def test_generate_greedy_loops_without_penalty_and_sees_full_sequence():
    da_thay = []

    def ghi_lai(ids):                             # ghi lại chuỗi mà vòng lặp đưa cho "mô hình"
        da_thay.append(list(ids))
        return M.bigram_next_logits(ids)

    out = L.generate_greedy(ghi_lai, [1], max_new_tokens=7, eos_id=M.EOS)
    assert out == [2, 3, 1, 2, 3, 1, 2]           # "đẹp và biển đẹp và biển đẹp"
    # Mỗi bước mô hình nhận TOÀN BỘ chuỗi hiện có: prompt + các token đã sinh
    assert da_thay == [[1] + out[:i] for i in range(7)]


def test_generate_greedy_penalty_breaks_loop_and_stops_at_eos():
    out = L.generate_greedy(M.bigram_next_logits, [1], max_new_tokens=7, eos_id=M.EOS,
                            repetition_penalty=1.2)
    assert out == [2, 3, 4, 5, 0]                 # "đẹp và xanh . <eos>", dừng sau EOS


def test_generate_greedy_penalty_counts_prompt_tokens():
    # Nếu chỉ phạt token MỚI sinh (bỏ qua prompt [1]), bước 3 vẫn chọn "biển" (logit 2,4 > 2,2)
    out = L.generate_greedy(M.bigram_next_logits, [1], max_new_tokens=3, eos_id=M.EOS,
                            repetition_penalty=1.2)
    assert out[2] == 4


def test_generate_greedy_respects_max_new_tokens_and_keeps_prompt():
    prompt = [1]
    assert L.generate_greedy(M.bigram_next_logits, prompt, max_new_tokens=0) == []
    assert L.generate_greedy(M.bigram_next_logits, prompt, max_new_tokens=2) == [2, 3]
    assert prompt == [1]
    with pytest.raises(ValueError):
        L.generate_greedy(M.bigram_next_logits, prompt, max_new_tokens=-1)
    with pytest.raises(ValueError):
        L.generate_greedy(M.bigram_next_logits, [], max_new_tokens=2)


def test_beam_search_example_2_finds_bx():
    beams = L.beam_search(M.tree2_logprobs, num_beams=2, num_steps=2)
    assert [seq for seq, _ in beams] == [(1, 0), (0, 0)]          # Bx, Ax
    _close([np.exp(s) for _, s in beams], [0.36, 0.20])
    _close([s for _, s in beams], [-1.0217, -1.6094])


def test_beam_search_one_beam_is_greedy():
    beams = L.beam_search(M.tree2_logprobs, num_beams=1, num_steps=2)
    assert len(beams) == 1 and beams[0][0] == (0, 0)              # Ax
    assert L.beam_search(M.tree3_logprobs, num_beams=1, num_steps=3)[0][0] == (0, 0, 0)


def test_beam_search_review_question_5():
    beams = L.beam_search(M.tree2_q5_logprobs, num_beams=2, num_steps=2)
    assert beams[0][0] == (1, 0)
    assert np.exp(beams[0][1]) == pytest.approx(0.24, abs=1e-9)


def test_beam_search_narrow_beam_can_miss_best_sequence():
    hai = L.beam_search(M.tree3_logprobs, num_beams=2, num_steps=3)
    ba = L.beam_search(M.tree3_logprobs, num_beams=3, num_steps=3)
    assert hai[0][0] == (1, 0, 1)
    assert np.exp(hai[0][1]) == pytest.approx(0.252, abs=1e-9)
    assert ba[0][0] == (0, 1, 0)
    assert np.exp(ba[0][1]) == pytest.approx(0.2736, abs=1e-9)


def test_beam_search_wide_beam_equals_brute_force_and_validates():
    rong = L.beam_search(M.tree3_logprobs, num_beams=8, num_steps=3)
    du = M.tree3_brute_force()
    assert [s for s, _ in rong] == [s for s, _ in du]
    _close([v for _, v in rong], [v for _, v in du], tol=1e-9)
    with pytest.raises(ValueError):
        L.beam_search(M.tree2_logprobs, num_beams=0, num_steps=2)
    with pytest.raises(ValueError):
        L.beam_search(M.tree2_logprobs, num_beams=2, num_steps=0)
