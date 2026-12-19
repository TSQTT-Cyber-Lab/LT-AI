"""LAB-05 — lời giải tham khảo (chỉ dành cho giảng viên).

Phần bắt buộc (nhiệm vụ 1–4, CLO1 · Bloom 2): các hàm nhỏ GỌI mã có sẵn trong lab05_san.py
rồi đọc, so sánh và diễn giải kết quả. Không viết lại thuật toán.
Phần tuỳ chọn (nhiệm vụ 5, Bloom 3, không tính điểm): tự viết BPE, cosine, láng giềng gần nhất,
bpe_encode và self-attention, không dùng mã có sẵn.
Chỉ dùng thư viện chuẩn. Mọi hàm không sửa đầu vào.
"""
import math

from lab05_san import tokenize_char, tokenize_word, cosine  # mã có sẵn


# ================= PHẦN BẮT BUỘC =================

# ---------- Nhiệm vụ 1: đếm token bằng tokenizer có sẵn ----------

def token_counts(text):
    """Số token của text theo hai cách tách có sẵn: {"word": ..., "char": ...}.

    Đầu vào không phải str thì TypeError từ tokenizer có sẵn được để lan ra ngoài.
    """
    return {"word": len(tokenize_word(text)), "char": len(tokenize_char(text))}


def unk_rate(tokens, vocab):
    """Tỉ lệ token không có trong vocab (tỉ lệ sẽ thành <unk>). Danh sách rỗng trả về 0.0."""
    if not tokens:
        return 0.0
    return sum(1 for t in tokens if t not in vocab) / len(tokens)


# ---------- Nhiệm vụ 2: đọc bảng các vòng BPE do bpe_trace tạo ra ----------

def summarize_merges(trace):
    """Từ kết quả bpe_trace, trả về [(cặp được gộp, tần suất của cặp đó), ...] theo thứ tự vòng."""
    return [(rec["pair"], rec["counts"][rec["pair"]]) for rec in trace]


def why_chosen(record):
    """Giải thích lựa chọn của một vòng bằng cách so cặp được gộp với cặp đứng thứ hai.

    Trả về (cặp, tần suất, cặp_thứ_hai, tần_suất_thứ_hai). Cặp thứ hai là cặp khác có tần suất
    lớn nhất; hòa thì cặp nhỏ hơn theo thứ tự từ điển. Vòng chỉ có một cặp: (cặp, tần suất, None, None).
    """
    pair = record["pair"]
    counts = record["counts"]
    others = [p for p in counts if p != pair]
    if not others:
        return (pair, counts[pair], None, None)
    second = min(others, key=lambda p: (-counts[p], p))
    return (pair, counts[pair], second, counts[second])


# ---------- Nhiệm vụ 3: so sánh độ tương đồng bằng cosine có sẵn ----------

def rank_by_cosine(query, table):
    """Xếp các mục của table (dict {tên: vector}) theo cosine với query, giảm dần.

    Trả về [(tên, cosine), ...]; hòa điểm thì tên đứng trước theo thứ tự từ điển.
    Bảng rỗng ném ValueError; lỗi ValueError của cosine (vector không, khác chiều) được để lan ra.
    """
    if not table:
        raise ValueError("bảng rỗng")
    scored = [(name, cosine(query, vec)) for name, vec in table.items()]
    return sorted(scored, key=lambda item: (-item[1], item[0]))


# ---------- Nhiệm vụ 4: đọc shape và lỗi của bảng tra cứu embedding ----------

def predict_shape(batch_shape, embedding_dim):
    """Dự đoán shape đầu ra theo quy tắc (*, H): shape của lô chỉ số, thêm H ở cuối.

    batch_shape: tuple/list số nguyên không âm; embedding_dim: số nguyên dương.
    Sai điều kiện thì ném ValueError.
    """
    if type(embedding_dim) is not int or embedding_dim <= 0:
        raise ValueError("embedding_dim phải là số nguyên dương")
    if any(type(n) is not int or n < 0 for n in batch_shape):
        raise ValueError("mỗi chiều của lô phải là số nguyên không âm")
    return tuple(batch_shape) + (embedding_dim,)


def lookup_error_kind(table, ids):
    """Chạy table.lookup(ids) có sẵn và phân loại kết quả.

    Trả về "TypeError" (chỉ số không phải int), "IndexError" (chỉ số ngoài khoảng)
    hoặc None nếu tra cứu thành công.
    """
    try:
        table.lookup(ids)
    except TypeError:
        return "TypeError"
    except IndexError:
        return "IndexError"
    return None


# ================= PHẦN TUỲ CHỌN (nhiệm vụ 5, không tính điểm) =================

# ---------- 5A: tự viết BPE ----------

def count_pairs(word_freqs):
    """Đếm tần suất các cặp token liền kề trên toàn bộ tập từ.

    word_freqs: dict {tuple_token: tần_suất}. Mỗi cặp (a, b) cộng tần suất của từ chứa nó.
    """
    counts = {}
    for word, freq in word_freqs.items():
        for i in range(len(word) - 1):  # mỗi vị trí i cho một cặp liền kề
            pair = (word[i], word[i + 1])
            counts[pair] = counts.get(pair, 0) + freq
    return counts


def _merge_seq(seq, a, b):
    """Gộp mọi cặp (a, b) liền kề trong seq, từ trái sang phải, không chồng lấn."""
    out = []
    i = 0
    while i < len(seq):
        if i + 1 < len(seq) and seq[i] == a and seq[i + 1] == b:
            out.append(a + b)  # gộp hai token thành một token mới, bỏ qua cả hai vị trí
            i += 2
        else:
            out.append(seq[i])
            i += 1
    return out


def merge_pair(word_freqs, pair):
    """Gộp một cặp thành token mới trong mọi từ. Hai từ trùng nhau sau khi gộp được cộng tần suất."""
    a, b = pair
    out = {}
    for word, freq in word_freqs.items():
        key = tuple(_merge_seq(word, a, b))
        out[key] = out.get(key, 0) + freq
    return out


def bpe_train(word_freqs, num_merges):
    """Chạy num_merges vòng BPE, trả về (danh sách cặp đã gộp theo thứ tự, tập từ vựng).

    Mỗi vòng chọn cặp có tần suất lớn nhất; khi hòa, chọn cặp nhỏ hơn theo thứ tự từ điển.
    Dừng sớm nếu không còn cặp nào. Không sửa word_freqs gốc.
    """
    if num_merges < 0:
        raise ValueError("num_merges phải >= 0")
    freqs = dict(word_freqs)  # bản sao: không sửa đầu vào
    vocab = {tok for word in freqs for tok in word}  # ký tự nền
    merges = []
    for _ in range(num_merges):
        counts = count_pairs(freqs)
        if not counts:
            break
        # Tần suất giảm dần (dấu trừ), hòa thì tên cặp nhỏ hơn theo từ điển.
        best = min(counts, key=lambda p: (-counts[p], p))
        merges.append(best)
        vocab.add(best[0] + best[1])
        freqs = merge_pair(freqs, best)
    return merges, vocab


# ---------- 5A (tiếp): bpe_encode ----------

def bpe_encode(word, merges):
    """Tách một từ mới bằng các cặp đã học, áp dụng theo đúng thứ tự học."""
    tokens = list(word)
    for a, b in merges:
        tokens = _merge_seq(tokens, a, b)
    return tokens


# ---------- 5B: tự viết cosine và láng giềng gần nhất ----------

def cosine_similarity(u, v):
    """Độ tương đồng cosine: (u·v) / (|u|·|v|).

    Ném ValueError nếu hai vector rỗng, khác số chiều, hoặc có vector không (norm = 0).
    """
    if len(u) != len(v):
        raise ValueError("hai vector phải cùng số chiều")
    if len(u) == 0:
        raise ValueError("vector rỗng")
    norm_u = math.sqrt(sum(x * x for x in u))
    norm_v = math.sqrt(sum(y * y for y in v))
    if norm_u == 0 or norm_v == 0:
        raise ValueError("không tính được cosine với vector không")
    dot = sum(x * y for x, y in zip(u, v))
    return dot / (norm_u * norm_v)


def most_similar(query, table):
    """Trả về tên (khoá) của vector trong table có cosine với query lớn nhất.

    table: dict {tên: vector}. Khi hòa, lấy tên đứng trước theo thứ tự từ điển.
    Bảng rỗng ném ValueError.
    """
    if not table:
        raise ValueError("bảng embedding rỗng")
    best_name = None
    best_score = None
    for name in sorted(table):  # duyệt theo tên từ điển: hòa thì giữ tên đứng trước
        score = cosine_similarity(query, table[name])
        if best_score is None or score > best_score:
            best_name, best_score = name, score
    return best_name


# ---------- 5C: self-attention ----------

def softmax(row):
    """Softmax của một dãy số, cho phân phối có tổng bằng 1."""
    if not row:
        raise ValueError("dãy rỗng")
    m = max(row)  # trừ max trước khi lấy exp: không đổi kết quả, tránh tràn số khi x lớn
    exps = [math.exp(x - m) for x in row]
    total = sum(exps)
    return [e / total for e in exps]


def scaled_dot_product_attention(Q, K, V):
    """softmax(Q K^T / sqrt(d_k)) V, với Q (n x d_k), K (m x d_k), V (m x d_v)."""
    if not Q or not K or not V:
        raise ValueError("Q, K, V không được rỗng")
    d_k = len(Q[0])
    if any(len(q) != d_k for q in Q) or any(len(k) != d_k for k in K):
        raise ValueError("Q và K phải cùng số cột d_k")
    if len(K) != len(V):
        raise ValueError("K và V phải cùng số hàng (cùng số token)")
    d_v = len(V[0])
    scale = math.sqrt(d_k)
    out = []
    for q in Q:
        scores = [sum(a * b for a, b in zip(q, k)) / scale for k in K]
        w = softmax(scores)  # trọng số của một truy vấn trên mọi khoá
        out.append([sum(w[j] * V[j][c] for j in range(len(V))) for c in range(d_v)])
    return out
