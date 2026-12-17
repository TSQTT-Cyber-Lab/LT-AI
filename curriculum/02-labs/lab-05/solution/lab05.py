"""LAB-05 — Tokenization, BPE, embedding và độ tương đồng cosine (lời giải tham khảo).

Chỉ dùng thư viện chuẩn của Python (re, unicodedata, math) để chạy offline, không cần PyTorch.
Mọi hàm không sửa đầu vào: trả về đối tượng mới.
"""
import math
import re
import unicodedata

# Token theo từ: \w+ là chuỗi chữ/số (chữ có dấu tiếng Việt ở dạng NFC là một ký tự \w);
# [^\w\s] là một ký tự dấu câu/ký hiệu đứng riêng.
_WORD_RE = re.compile(r"\w+|[^\w\s]")


def _nfc(text):
    """Kiểm tra kiểu đầu vào và chuẩn hoá NFC.

    NFC gộp chữ có dấu thành một ký tự. Nếu không chuẩn hoá, dấu tổ hợp (combining mark)
    có thể bị tách thành token riêng hoặc làm sai số ký tự.
    """
    if not isinstance(text, str):
        raise TypeError("text phải là str")
    return unicodedata.normalize("NFC", text)


# ---------- Nhiệm vụ 1: tokenization ----------

def tokenize_word(text):
    """Tách văn bản thành token theo từ và dấu câu, giữ nguyên chữ hoa/thường."""
    return _WORD_RE.findall(_nfc(text))


def tokenize_char(text):
    """Tách văn bản thành từng ký tự, bỏ mọi ký tự khoảng trắng."""
    return [c for c in _nfc(text) if not c.isspace()]


def unk_rate(tokens, vocab):
    """Tỉ lệ token không có trong vocab (tương đương tỉ lệ sinh <unk>). Danh sách rỗng trả về 0.0."""
    if not tokens:
        return 0.0
    unk = sum(1 for t in tokens if t not in vocab)
    return unk / len(tokens)


# ---------- Nhiệm vụ 2: BPE ----------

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
    """Gộp mọi cặp (a, b) liền kề trong seq, từ trái sang phải, không chồng lấn.

    Giới hạn: token là chuỗi, nên ('a', 'bc') và ('ab', 'c') cùng thành 'abc' và không
    phân biệt được trong từ vựng. Bài không xử lý trường hợp này (xem README mục 3, nhiệm vụ 2).
    """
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


def bpe_encode(word, merges):
    """Tách một từ mới bằng các cặp đã học, áp dụng theo đúng thứ tự học."""
    tokens = list(word)
    for a, b in merges:
        tokens = _merge_seq(tokens, a, b)
    return tokens


# ---------- Nhiệm vụ 3: bảng tra cứu embedding ----------

class EmbeddingTable:
    """Bảng tra cứu, mô phỏng nn.Embedding của PyTorch bằng list thuần.

    weight có shape (num_embeddings, embedding_dim); mỗi hàng là vector của một chỉ số.
    """

    def __init__(self, num_embeddings, embedding_dim, weights=None):
        if weights is None:
            # Giá trị mặc định xác định, để kết quả tái lập được.
            weights = [[0.01 * (i * embedding_dim + j + 1) for j in range(embedding_dim)]
                       for i in range(num_embeddings)]
        if len(weights) != num_embeddings or any(len(row) != embedding_dim for row in weights):
            raise ValueError("weights phải có shape (num_embeddings, embedding_dim)")
        self.num_embeddings = num_embeddings
        self.embedding_dim = embedding_dim
        self.weight = [[float(x) for x in row] for row in weights]

    def lookup(self, ids):
        """Tra cứu một lô chỉ số nguyên; trả về bản sao vector, giữ nguyên cấu trúc lô."""
        out = []
        for row in ids:
            vectors = []
            for idx in row:
                if type(idx) is not int:  # số thực, chuỗi, bool... đều bị từ chối
                    raise TypeError("chỉ số embedding phải là int")
                if not 0 <= idx < self.num_embeddings:
                    raise IndexError(f"chỉ số {idx} ngoài khoảng [0, {self.num_embeddings})")
                vectors.append(list(self.weight[idx]))  # sao chép để không lộ tham chiếu
            out.append(vectors)
        return out

    def output_shape(self, ids):
        """Shape (batch, L, H) của kết quả lookup. Lô rỗng hoặc dòng lệch độ dài thì ném ValueError.

        Biên: lô [[]] (một dòng rỗng) không phải lô rỗng theo đặc tả này; mọi dòng có cùng độ dài 0,
        nên trả về (1, 0, H).
        """
        if not ids or any(len(row) != len(ids[0]) for row in ids):
            raise ValueError("lô phải không rỗng và mọi dòng có cùng độ dài")
        return (len(ids), len(ids[0]), self.embedding_dim)


# ---------- Nhiệm vụ 4: độ tương đồng cosine ----------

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


# ---------- Nhiệm vụ 5 (tuỳ chọn): self-attention ----------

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
