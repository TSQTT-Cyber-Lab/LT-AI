"""LAB-07 — Chiến lược giải mã cài bằng NumPy (KHUNG CHO SINH VIÊN).

Yêu cầu: chỉ dùng NumPy và thư viện chuẩn; không cần PyTorch, không tải mô hình.
Giữ nguyên tên hàm và chữ ký. Các hàm còn `raise NotImplementedError` là phần bạn cần
hoàn thiện (README mục 3). Khi chạy pytest trên khung này, các test sẽ FAIL cho đến khi
bạn hoàn thiện hàm.

Được phép tham khảo và cải biên mã của bài giảng tuần 7 (hàm `softmax`, `phan_phoi_giai_ma`
ở Ví dụ 1, hàm `beam_search` ở Ví dụ 2); ghi rõ phần cải biên trong chú thích.
Thứ tự áp dụng cần cài: repetition_penalty -> temperature -> top-k -> top-p -> softmax -> chọn token.
"""
import numpy as np


# ---------------------------------------------------------------------------
# Nhiệm vụ 1 (cơ bản): softmax có temperature, top-k, top-p, greedy
# ---------------------------------------------------------------------------


def softmax(logits, temperature=1.0):
    """Phân phối xác suất softmax(z / T).

    - temperature phải > 0, nếu không ném ValueError.
    - Phần tử -inf cho xác suất 0. Nếu mọi phần tử đều -inf thì ném ValueError.
    - Ổn định số: trừ giá trị lớn nhất trước khi lấy exp.
    """
    # TODO: hoàn thiện softmax
    raise NotImplementedError("TODO: softmax")


def top_k_filter(logits, k):
    """Giữ các token có logit >= logit lớn thứ k; các token còn lại gán -inf.

    - k là None hoặc 0: không lọc (trả bản sao). k < 0: ValueError.
    - k >= số token: không lọc.
    - Token bằng đúng ngưỡng (đồng hạng) được giữ, giống TopKLogitsWarper.
    """
    # TODO: hoàn thiện top_k_filter
    raise NotImplementedError("TODO: top_k_filter")


def top_p_filter(logits, p, min_tokens_to_keep=1):
    """Lọc nucleus (top-p) theo quy ước của TopPLogitsWarper.

    Sắp logits TĂNG dần, lấy softmax rồi cộng dồn; loại token có tổng tích luỹ <= 1 - p;
    luôn giữ min_tokens_to_keep token có logit lớn nhất. Token bị loại gán -inf.
    - p phải thoả 0 < p <= 1, nếu không ném ValueError.
    - min_tokens_to_keep phải >= 1.
    """
    # TODO: hoàn thiện top_p_filter
    raise NotImplementedError("TODO: top_p_filter")


def greedy_pick(logits):
    """Chỉ số token có logit lớn nhất; đồng hạng thì lấy chỉ số nhỏ nhất."""
    # TODO: hoàn thiện greedy_pick
    raise NotImplementedError("TODO: greedy_pick")


# ---------------------------------------------------------------------------
# Nhiệm vụ 2 (vận dụng): repetition_penalty, phân phối kết hợp, lấy mẫu có seed
# ---------------------------------------------------------------------------


def apply_repetition_penalty(logits, prev_ids, penalty):
    """Phạt các token đã xuất hiện (mỗi token tối đa một lần).

    Với token đã xuất hiện: logit < 0 nhân penalty, ngược lại chia penalty.
    - penalty phải > 0. penalty = 1.0 không đổi gì.
    - Chỉ số ngoài [0, số token) ném ValueError.
    """
    # TODO: hoàn thiện apply_repetition_penalty
    raise NotImplementedError("TODO: apply_repetition_penalty")


def decoding_distribution(logits, temperature=1.0, top_k=None, top_p=None,
                          repetition_penalty=1.0, prev_ids=()):
    """Phân phối lấy mẫu sau: repetition_penalty -> temperature -> top-k -> top-p -> softmax.

    top_p tính trên logits ĐÃ qua top-k (tức trên phân phối đã chuẩn hoá lại sau top-k).
    top_p = None hoặc 1.0 thì bỏ bước top-p.
    """
    # TODO: hoàn thiện decoding_distribution
    raise NotImplementedError("TODO: decoding_distribution")


def sample_tokens(probs, n, seed):
    """Rút n token độc lập theo phân phối probs, dùng numpy.random.default_rng(seed).

    - probs: không âm, tổng bằng 1 (sai số 1e-6), nếu không ném ValueError.
    - n >= 0. Trả về mảng số nguyên dài n. Cùng seed -> cùng kết quả.
    """
    # TODO: hoàn thiện sample_tokens
    raise NotImplementedError("TODO: sample_tokens")


# ---------------------------------------------------------------------------
# Nhiệm vụ 3 (vận dụng): vòng lặp tự hồi quy và Beam Search trên mô hình đồ chơi
# ---------------------------------------------------------------------------


def generate_greedy(next_logits_fn, prompt_ids, max_new_tokens, eos_id=None,
                    repetition_penalty=1.0):
    """Vòng lặp tự hồi quy kiểu Greedy.

    Mỗi bước: logits = next_logits_fn(danh_sách_id_hiện_có) (gồm prompt + token đã sinh),
    áp repetition_penalty trên MỌI token đã có (kể cả prompt), chọn argmax, nối vào chuỗi.
    Dừng khi sinh ra eos_id (eos được giữ trong kết quả) hoặc đủ max_new_tokens.
    Trả về danh sách token MỚI (không gồm prompt). Không sửa prompt_ids.
    """
    # TODO: hoàn thiện generate_greedy
    raise NotImplementedError("TODO: generate_greedy")


def beam_search(step_logprobs_fn, num_beams, num_steps):
    """Beam Search độ dài cố định (bản đơn giản hoá, không có EOS và length_penalty).

    step_logprobs_fn(tiền_tố_tuple) trả log-xác suất của token kế tiếp (mảng 1 chiều).
    Bắt đầu từ tiền tố rỗng (). Mỗi bước mở rộng mọi beam với mọi token, điểm = tổng
    log-xác suất, giữ num_beams ứng viên điểm cao nhất; đồng điểm thì chuỗi nhỏ hơn
    (so sánh tuple) đứng trước. Trả về list[(tuple_token, điểm)] sắp giảm dần theo điểm.
    """
    # TODO: hoàn thiện beam_search
    raise NotImplementedError("TODO: beam_search")


# ---------------------------------------------------------------------------
# Nhiệm vụ 4 (TUỲ CHỌN, không tính điểm): đệm theo lô và vòng lặp lấy mẫu
# ---------------------------------------------------------------------------


def pad_batch(batch, pad_id, side="left"):
    """Đệm các chuỗi id về cùng độ dài.

    Trả về (ids, attention_mask), đều là mảng số nguyên hai chiều (số chuỗi x độ dài max);
    mask = 1 tại token thật, 0 tại token đệm. side: "left" hoặc "right" (khác thì ValueError).
    Lô rỗng ném ValueError.
    """
    # TODO: hoàn thiện pad_batch
    raise NotImplementedError("TODO: pad_batch")


def generate_sampling(next_logits_fn, prompt_ids, max_new_tokens, seed, eos_id=None,
                      temperature=1.0, top_k=None, top_p=None, repetition_penalty=1.0):
    """Vòng lặp tự hồi quy kiểu Sampling, một bộ sinh ngẫu nhiên default_rng(seed) cho cả vòng.

    Mỗi bước: q = decoding_distribution(logits, ..., prev_ids = mọi token đã có),
    rút 1 token theo q. Điều kiện dừng và kết quả trả về giống generate_greedy.
    """
    # TODO: hoàn thiện generate_sampling
    raise NotImplementedError("TODO: generate_sampling")


if __name__ == "__main__":
    # Chạy thử nhanh sau khi hoàn thiện: Ví dụ 1 của bài giảng tuần 7 (kỳ vọng [0.7311 0.2689 0. 0. 0.])
    np.set_printoptions(suppress=True)
    print(np.round(decoding_distribution([3.0, 2.0, 1.5, 0.5, -1.0], top_k=3, top_p=0.85), 4))
