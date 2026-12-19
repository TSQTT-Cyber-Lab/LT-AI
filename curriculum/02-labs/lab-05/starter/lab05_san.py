"""LAB-05 — MÃ CÓ SẴN (giảng viên cung cấp). Sinh viên CHẠY và ĐỌC, KHÔNG sửa tệp này.

Tệp này giống hệt nhau trong starter/ và solution/. Chạy thử toàn bộ:
    python lab05_san.py
Chỉ dùng thư viện chuẩn của Python (re, unicodedata, math), không cần PyTorch hay Internet.

Nội dung:
- tokenize_word, tokenize_char: tách token theo từ và theo ký tự (nhiệm vụ 1).
- bpe_trace, in_bang_bpe: chạy các vòng gộp Byte Pair Encoding và in bảng từng vòng (nhiệm vụ 2).
- cosine: độ tương đồng cosine giữa hai vector (nhiệm vụ 3).
- EmbeddingTable: bảng tra cứu mô phỏng nn.Embedding của PyTorch bằng list thuần (nhiệm vụ 4).
"""
import math
import re
import unicodedata

_WORD_RE = re.compile(r"\w+|[^\w\s]")  # chuỗi chữ/số, hoặc một dấu câu/ký hiệu đứng riêng


def _nfc(text):
    """Kiểm tra kiểu và chuẩn hoá NFC (chữ có dấu thành một ký tự)."""
    if not isinstance(text, str):
        raise TypeError("text phải là str")
    return unicodedata.normalize("NFC", text)


# ---------------- Nhiệm vụ 1: tokenization ----------------

def tokenize_word(text):
    """Tách theo từ và dấu câu, giữ chữ hoa/thường. "I love NLP." -> ["I", "love", "NLP", "."]"""
    return _WORD_RE.findall(_nfc(text))


def tokenize_char(text):
    """Tách thành từng ký tự (sau NFC), bỏ khoảng trắng. "ab c" -> ["a", "b", "c"]"""
    return [c for c in _nfc(text) if not c.isspace()]


# ---------------- Nhiệm vụ 2: BPE ----------------

def _count_pairs(word_freqs):
    counts = {}
    for word, freq in word_freqs.items():
        for i in range(len(word) - 1):
            pair = (word[i], word[i + 1])
            counts[pair] = counts.get(pair, 0) + freq
    return counts


def _merge(word_freqs, pair):
    a, b = pair
    out = {}
    for word, freq in word_freqs.items():
        seq, i = [], 0
        while i < len(word):  # quét trái sang phải, không chồng lấn
            if i + 1 < len(word) and word[i] == a and word[i + 1] == b:
                seq.append(a + b)
                i += 2
            else:
                seq.append(word[i])
                i += 1
        key = tuple(seq)
        out[key] = out.get(key, 0) + freq
    return out


def bpe_trace(word_freqs, num_merges):
    """Chạy num_merges vòng BPE và ghi lại từng vòng.

    word_freqs: dict {tuple_token: tần_suất}, ví dụ {("h","u","g"): 10, ...}.
    Trả về danh sách bản ghi, mỗi vòng một dict:
        {"round": số thứ tự vòng (từ 1),
         "counts": dict {cặp: tần suất} đếm TRƯỚC khi gộp ở vòng đó,
         "pair": cặp được gộp}
    Quy tắc chọn: tần suất lớn nhất; hòa thì cặp nhỏ hơn theo thứ tự từ điển.
    Dừng sớm khi hết cặp. num_merges < 0 thì ném ValueError. Không sửa đầu vào.
    Lưu ý: token được ghép bằng nối chuỗi a + b, nên hai cặp khác nhau như ("a","bc") và ("ab","c")
    cho cùng tên token "abc"; các tập từ trong bài này không gặp trường hợp đó.
    """
    if num_merges < 0:
        raise ValueError("num_merges phải >= 0")
    freqs = dict(word_freqs)
    trace = []
    for k in range(1, num_merges + 1):
        counts = _count_pairs(freqs)
        if not counts:
            break
        best = min(counts, key=lambda p: (-counts[p], p))
        trace.append({"round": k, "counts": counts, "pair": best})
        freqs = _merge(freqs, best)
    return trace


def in_bang_bpe(trace):
    """In bảng các vòng gộp: vòng, cặp được gộp, tần suất, và ba cặp có tần suất cao nhất."""
    for rec in trace:
        top = sorted(rec["counts"].items(), key=lambda kv: (-kv[1], kv[0]))[:3]
        top_s = ", ".join(f"{p}={f}" for p, f in top)
        print(f"Vòng {rec['round']}: gộp {rec['pair']} (tần suất {rec['counts'][rec['pair']]}); top 3: {top_s}")


# ---------------- Nhiệm vụ 3: độ tương đồng cosine ----------------

def cosine(u, v):
    """cos(u, v) = (u·v) / (‖u‖·‖v‖). Ném ValueError nếu rỗng, khác số chiều hoặc có vector không."""
    if len(u) != len(v):
        raise ValueError("hai vector phải cùng số chiều")
    if len(u) == 0:
        raise ValueError("vector rỗng")
    nu = math.sqrt(sum(x * x for x in u))
    nv = math.sqrt(sum(y * y for y in v))
    if nu == 0 or nv == 0:
        raise ValueError("không tính được cosine với vector không")
    return sum(x * y for x, y in zip(u, v)) / (nu * nv)


# ---------------- Nhiệm vụ 4: bảng tra cứu embedding ----------------

class EmbeddingTable:
    """Bảng tra cứu mô phỏng nn.Embedding: weight có shape (num_embeddings, embedding_dim)."""

    def __init__(self, num_embeddings, embedding_dim, weights=None):
        if weights is None:
            weights = [[0.01 * (i * embedding_dim + j + 1) for j in range(embedding_dim)]
                       for i in range(num_embeddings)]
        if len(weights) != num_embeddings or any(len(row) != embedding_dim for row in weights):
            raise ValueError("weights phải có shape (num_embeddings, embedding_dim)")
        self.num_embeddings = num_embeddings
        self.embedding_dim = embedding_dim
        self.weight = [[float(x) for x in row] for row in weights]

    def lookup(self, ids):
        """Tra cứu lô chỉ số (danh sách các dòng); trả về bản sao vector, giữ cấu trúc lô.

        Chỉ số không phải int (kể cả số thực, chuỗi, bool) -> TypeError;
        chỉ số ngoài [0, num_embeddings) -> IndexError.
        """
        out = []
        for row in ids:
            vectors = []
            for idx in row:
                if type(idx) is not int:
                    raise TypeError("chỉ số embedding phải là int")
                if not 0 <= idx < self.num_embeddings:
                    raise IndexError(f"chỉ số {idx} ngoài khoảng [0, {self.num_embeddings})")
                vectors.append(list(self.weight[idx]))
            out.append(vectors)
        return out

    def output_shape(self, ids):
        """Shape (batch, L, H) của kết quả lookup. Lô rỗng hoặc dòng lệch độ dài -> ValueError.

        Lô [[]] (một dòng rỗng) hợp lệ và cho (1, 0, H).
        """
        if not ids or any(len(row) != len(ids[0]) for row in ids):
            raise ValueError("lô phải không rỗng và mọi dòng có cùng độ dài")
        return (len(ids), len(ids[0]), self.embedding_dim)


if __name__ == "__main__":
    print(tokenize_word("I love NLP."), tokenize_char("ab c"))
    # Ví dụ 1 của LEC-05 (mục 4)
    words = {("h", "u", "g"): 10, ("p", "u", "g"): 5, ("p", "u", "n"): 12,
             ("b", "u", "n"): 4, ("h", "u", "g", "s"): 5}
    in_bang_bpe(bpe_trace(words, 3))
    print("cos([1,0],[1,1]) =", round(cosine([1, 0], [1, 1]), 4))
    table = EmbeddingTable(10, 4)  # Ví dụ 3 của LEC-05: bảng 10 x 4
    print("shape:", table.output_shape([[1, 5, 2], [7, 0, 3]]))
