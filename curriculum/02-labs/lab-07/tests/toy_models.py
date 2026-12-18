"""Các "mô hình đồ chơi" xác định dùng chung cho test LAB-07 (số liệu giả lập, không phải mô hình thật).

Không phải file test (tên không bắt đầu bằng test_), pytest không thu thập.
"""
import math

import numpy as np

# Từ điển của mô hình bigram: id -> token
VOCAB = ["<eos>", "biển", "đẹp", "và", "xanh", "."]
EOS = 0

# Logits của token kế tiếp, chỉ phụ thuộc token cuối cùng (hàng = token cuối, cột = token kế tiếp).
# Không phạt: "biển đẹp và biển đẹp và ..." (vòng lặp của Greedy).
_BIGRAM = np.array([
    [0.0, 0.0, 0.0, 0.0, 0.0, 0.0],      # sau <eos> (không dùng tới)
    [-2.0, -1.0, 3.0, 0.5, 1.0, -0.5],   # sau "biển"
    [-1.0, -0.5, -1.0, 2.0, 0.2, 1.0],   # sau "đẹp"
    [-2.0, 2.4, 0.0, -1.0, 2.2, -1.0],   # sau "và"
    [0.5, 0.0, 0.3, 1.0, -1.0, 2.0],     # sau "xanh"
    [3.0, 0.5, 0.2, 0.1, 0.0, -1.0],     # sau "."
])


def bigram_next_logits(ids):
    """Trả logits (mảng mới) của token kế tiếp, dựa vào token cuối của ids."""
    return _BIGRAM[ids[-1]].copy()


# Cây xác suất 2 bước của Ví dụ 2 (bài giảng tuần 7): A, B, C = 0, 1, 2; x, y, z = 0, 1, 2
_TREE2 = {
    (): [0.5, 0.4, 0.1],
    (0,): [0.4, 0.3, 0.3],
    (1,): [0.9, 0.05, 0.05],
    (2,): [0.5, 0.25, 0.25],
}


def tree2_logprobs(prefix):
    return np.log(np.array(_TREE2[tuple(prefix)], dtype=float))


# Biến thể của câu ôn tập 5 (bài giảng tuần 7): P(x|B) = 0,6; P(y|B) = P(z|B) = 0,2
_TREE2_Q5 = dict(_TREE2)
_TREE2_Q5[(1,)] = [0.6, 0.2, 0.2]


def tree2_q5_logprobs(prefix):
    return np.log(np.array(_TREE2_Q5[tuple(prefix)], dtype=float))


# Cây nhị phân 3 bước: beam hẹp bỏ sót chuỗi có xác suất cao nhất (0, 1, 0)
_TREE3 = {
    (): [0.6, 0.4],
    (0,): [0.52, 0.48],
    (1,): [0.9, 0.1],
    (0, 0): [0.5, 0.5],
    (0, 1): [0.95, 0.05],
    (1, 0): [0.3, 0.7],
    (1, 1): [0.5, 0.5],
}


def tree3_logprobs(prefix):
    return np.log(np.array(_TREE3[tuple(prefix)], dtype=float))


def tree3_brute_force():
    """Mọi chuỗi 3 bước và log-xác suất, sắp giảm dần (đồng điểm: tuple nhỏ trước)."""
    out = []
    for a in range(2):
        for b in range(2):
            for c in range(2):
                lp = (math.log(_TREE3[()][a]) + math.log(_TREE3[(a,)][b])
                      + math.log(_TREE3[(a, b)][c]))
                out.append(((a, b, c), lp))
    out.sort(key=lambda t: (-t[1], t[0]))
    return out
