"""LAB-07 — Chiến lược giải mã cài bằng NumPy (LỜI GIẢI THAM KHẢO, dành cho giảng viên).

Chỉ dùng NumPy và thư viện chuẩn; không cần PyTorch, không tải mô hình.
Thứ tự áp dụng theo quy ước của Hugging Face Transformers (bài giảng tuần 7, mục 3.3):
repetition_penalty -> temperature -> top-k -> top-p -> softmax lần cuối -> chọn token.
"""
import numpy as np


# ---------------------------------------------------------------------------
# Hàm phụ dùng chung
# ---------------------------------------------------------------------------

def _as_logits(logits):
    """Chuyển đầu vào thành mảng float 1 chiều MỚI (không dùng chung bộ nhớ với đầu vào)."""
    z = np.array(logits, dtype=float)          # np.array luôn sao chép
    if z.ndim != 1 or z.size == 0:
        raise ValueError("logits phải là dãy 1 chiều, không rỗng")
    return z


# ---------------------------------------------------------------------------
# Nhiệm vụ 1 (cơ bản): softmax có temperature, top-k, top-p, greedy
# ---------------------------------------------------------------------------

def softmax(logits, temperature=1.0):
    """Phân phối xác suất softmax(z / T).

    - temperature phải > 0, nếu không ném ValueError.
    - Phần tử -inf cho xác suất 0. Nếu mọi phần tử đều -inf thì ném ValueError.
    - Ổn định số: trừ giá trị lớn nhất trước khi lấy exp.
    """
    if temperature is None or not temperature > 0:
        raise ValueError("temperature phải > 0")
    z = _as_logits(logits) / float(temperature)
    m = np.max(z)
    if not np.isfinite(m):
        raise ValueError("cần ít nhất một logit hữu hạn")
    e = np.exp(z - m)                           # exp(-inf) = 0
    return e / e.sum()


def top_k_filter(logits, k):
    """Giữ các token có logit >= logit lớn thứ k; các token còn lại gán -inf.

    - k là None hoặc 0: không lọc (trả bản sao). k < 0: ValueError.
    - k >= số token: không lọc.
    - Token bằng đúng ngưỡng (đồng hạng) được giữ, giống TopKLogitsWarper.
    """
    z = _as_logits(logits)
    if k is None or k == 0:
        return z
    if k < 0:
        raise ValueError("k phải >= 0")
    if k >= z.size:
        return z
    nguong = np.sort(z)[::-1][k - 1]
    z[z < nguong] = -np.inf
    return z


def top_p_filter(logits, p, min_tokens_to_keep=1):
    """Lọc nucleus (top-p) theo quy ước của TopPLogitsWarper.

    Sắp logits TĂNG dần, lấy softmax rồi cộng dồn; loại token có tổng tích luỹ <= 1 - p;
    luôn giữ min_tokens_to_keep token có logit lớn nhất. Token bị loại gán -inf.
    - p phải thoả 0 < p <= 1, nếu không ném ValueError.
    - min_tokens_to_keep phải >= 1.
    """
    if not (0 < p <= 1):
        raise ValueError("p phải thuộc (0, 1]")
    if min_tokens_to_keep < 1:
        raise ValueError("min_tokens_to_keep phải >= 1")
    z = _as_logits(logits)
    thu_tu = np.argsort(z, kind="stable")       # tăng dần
    tich_luy = np.cumsum(softmax(z[thu_tu]))
    loai = tich_luy <= 1 - p
    loai[-min_tokens_to_keep:] = False          # giữ các token cuối (xác suất lớn nhất)
    z[thu_tu[loai]] = -np.inf
    return z


def greedy_pick(logits):
    """Chỉ số token có logit lớn nhất; đồng hạng thì lấy chỉ số nhỏ nhất."""
    return int(np.argmax(_as_logits(logits)))


# ---------------------------------------------------------------------------
# Nhiệm vụ 2 (vận dụng): repetition_penalty, phân phối kết hợp, lấy mẫu có seed
# ---------------------------------------------------------------------------

def apply_repetition_penalty(logits, prev_ids, penalty):
    """Phạt các token đã xuất hiện (mỗi token tối đa một lần).

    Với token đã xuất hiện: logit < 0 nhân penalty, ngược lại chia penalty.
    - penalty phải > 0. penalty = 1.0 không đổi gì.
    - Chỉ số ngoài [0, số token) ném ValueError.
    """
    if penalty is None or not penalty > 0:
        raise ValueError("penalty phải > 0")
    z = _as_logits(logits)
    ids = sorted(set(int(i) for i in prev_ids))  # mỗi token chỉ phạt một lần
    if any(i < 0 or i >= z.size for i in ids):
        raise ValueError("prev_ids có chỉ số ngoài từ điển")
    for i in ids:
        z[i] = z[i] * penalty if z[i] < 0 else z[i] / penalty
    return z


def decoding_distribution(logits, temperature=1.0, top_k=None, top_p=None,
                          repetition_penalty=1.0, prev_ids=()):
    """Phân phối lấy mẫu sau: repetition_penalty -> temperature -> top-k -> top-p -> softmax.

    top_p tính trên logits ĐÃ qua top-k (tức trên phân phối đã chuẩn hoá lại sau top-k).
    top_p = None hoặc 1.0 thì bỏ bước top-p.
    """
    z = _as_logits(logits)
    if repetition_penalty != 1.0:
        z = apply_repetition_penalty(z, prev_ids, repetition_penalty)
    if temperature is None or not temperature > 0:
        raise ValueError("temperature phải > 0")
    z = z / float(temperature)
    z = top_k_filter(z, top_k)
    if top_p is not None and top_p < 1.0:
        z = top_p_filter(z, top_p)
    return softmax(z)


def sample_tokens(probs, n, seed):
    """Rút n token độc lập theo phân phối probs, dùng numpy.random.default_rng(seed).

    - probs: không âm, tổng bằng 1 (sai số 1e-6), nếu không ném ValueError.
    - n >= 0. Trả về mảng số nguyên dài n. Cùng seed -> cùng kết quả.
    """
    q = np.asarray(probs, dtype=float)
    if q.ndim != 1 or q.size == 0 or np.any(q < 0) or abs(q.sum() - 1.0) > 1e-6:
        raise ValueError("probs phải là phân phối hợp lệ")
    if n < 0:
        raise ValueError("n phải >= 0")
    rng = np.random.default_rng(seed)
    return rng.choice(q.size, size=n, p=q / q.sum())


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
    if max_new_tokens < 0:
        raise ValueError("max_new_tokens phải >= 0")
    ids = list(prompt_ids)
    if not ids:
        raise ValueError("prompt_ids không được rỗng")
    moi = []
    for _ in range(max_new_tokens):
        z = _as_logits(next_logits_fn(list(ids)))
        if repetition_penalty != 1.0:
            z = apply_repetition_penalty(z, ids, repetition_penalty)
        tok = greedy_pick(z)
        ids.append(tok)
        moi.append(tok)
        if eos_id is not None and tok == eos_id:
            break
    return moi


def beam_search(step_logprobs_fn, num_beams, num_steps):
    """Beam Search độ dài cố định (bản đơn giản hoá, không có EOS và length_penalty).

    step_logprobs_fn(tiền_tố_tuple) trả log-xác suất của token kế tiếp (mảng 1 chiều).
    Bắt đầu từ tiền tố rỗng (). Mỗi bước mở rộng mọi beam với mọi token, điểm = tổng
    log-xác suất, giữ num_beams ứng viên điểm cao nhất; đồng điểm thì chuỗi nhỏ hơn
    (so sánh tuple) đứng trước. Trả về list[(tuple_token, điểm)] sắp giảm dần theo điểm.
    """
    if num_beams < 1 or num_steps < 1:
        raise ValueError("num_beams và num_steps phải >= 1")
    beams = [((), 0.0)]
    for _ in range(num_steps):
        ung_vien = []
        for seq, score in beams:
            lp = np.asarray(step_logprobs_fn(seq), dtype=float)
            for v, l in enumerate(lp):
                ung_vien.append((seq + (v,), score + float(l)))
        ung_vien.sort(key=lambda t: (-t[1], t[0]))
        beams = ung_vien[:num_beams]
    return beams


# ---------------------------------------------------------------------------
# Nhiệm vụ 4 (TUỲ CHỌN): đệm theo lô và vòng lặp lấy mẫu
# ---------------------------------------------------------------------------

def pad_batch(batch, pad_id, side="left"):
    """Đệm các chuỗi id về cùng độ dài.

    Trả về (ids, attention_mask), đều là mảng số nguyên hai chiều (số chuỗi x độ dài max);
    mask = 1 tại token thật, 0 tại token đệm. side: "left" hoặc "right" (khác thì ValueError).
    Lô rỗng ném ValueError.
    """
    if side not in ("left", "right"):
        raise ValueError("side phải là 'left' hoặc 'right'")
    if len(batch) == 0:
        raise ValueError("lô rỗng")
    dai = max(len(s) for s in batch)
    ids = np.full((len(batch), dai), pad_id, dtype=np.int64)
    mask = np.zeros((len(batch), dai), dtype=np.int64)
    for r, s in enumerate(batch):
        if len(s) == 0:
            continue
        if side == "left":
            ids[r, dai - len(s):] = s
            mask[r, dai - len(s):] = 1
        else:
            ids[r, :len(s)] = s
            mask[r, :len(s)] = 1
    return ids, mask


def generate_sampling(next_logits_fn, prompt_ids, max_new_tokens, seed, eos_id=None,
                      temperature=1.0, top_k=None, top_p=None, repetition_penalty=1.0):
    """Vòng lặp tự hồi quy kiểu Sampling, một bộ sinh ngẫu nhiên default_rng(seed) cho cả vòng.

    Mỗi bước: q = decoding_distribution(logits, ..., prev_ids = mọi token đã có),
    rút 1 token theo q. Điều kiện dừng và kết quả trả về giống generate_greedy.
    """
    if max_new_tokens < 0:
        raise ValueError("max_new_tokens phải >= 0")
    ids = list(prompt_ids)
    if not ids:
        raise ValueError("prompt_ids không được rỗng")
    rng = np.random.default_rng(seed)
    moi = []
    for _ in range(max_new_tokens):
        q = decoding_distribution(next_logits_fn(list(ids)), temperature=temperature,
                                  top_k=top_k, top_p=top_p,
                                  repetition_penalty=repetition_penalty, prev_ids=ids)
        tok = int(rng.choice(q.size, p=q))
        ids.append(tok)
        moi.append(tok)
        if eos_id is not None and tok == eos_id:
            break
    return moi


if __name__ == "__main__":
    # Chạy nhanh: Ví dụ 1 của bài giảng tuần 7
    np.set_printoptions(suppress=True)
    logits = [3.0, 2.0, 1.5, 0.5, -1.0]
    print(np.round(decoding_distribution(logits, top_k=3, top_p=0.85), 4))
