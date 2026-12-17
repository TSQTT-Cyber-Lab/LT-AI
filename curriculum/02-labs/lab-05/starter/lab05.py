"""LAB-05 — Tokenization, BPE, embedding và độ tương đồng cosine (khung cho sinh viên).

Yêu cầu: chỉ dùng thư viện chuẩn của Python. Giữ nguyên tên hàm và chữ ký.
Các hàm còn `raise NotImplementedError` là phần bạn cần hoàn thiện (xem README mục 3).
Khi chạy pytest trên khung này, các test sẽ FAIL cho đến khi bạn hoàn thiện hàm.
"""
import math
import re  # noqa: F401  (tuỳ bạn sử dụng; xem README mục 3, nhiệm vụ 1)
import unicodedata  # noqa: F401


# ---------------- Nhiệm vụ 1: tokenization ----------------

def tokenize_word(text):
    """Tách văn bản thành token theo từ và dấu câu, giữ nguyên chữ hoa/thường.

    Mỗi chuỗi chữ/số là một token; mỗi dấu câu hoặc ký hiệu đứng riêng là một token.
    Chuẩn hoá Unicode về NFC trước khi tách. Đầu vào không phải str thì ném TypeError.
    Ví dụ: "I love NLP." -> ["I", "love", "NLP", "."]
    """
    # TODO: hoàn thiện tokenize_word
    raise NotImplementedError("TODO: tokenize_word")


def tokenize_char(text):
    """Tách văn bản thành từng ký tự (sau chuẩn hoá NFC), bỏ mọi ký tự khoảng trắng.

    Ví dụ: "ab c" -> ["a", "b", "c"]
    """
    # TODO: hoàn thiện tokenize_char
    raise NotImplementedError("TODO: tokenize_char")


def unk_rate(tokens, vocab):
    """Tỉ lệ token không có trong vocab (tương đương tỉ lệ sinh <unk>).

    Danh sách tokens rỗng trả về 0.0.
    """
    # TODO: hoàn thiện unk_rate
    raise NotImplementedError("TODO: unk_rate")


# ---------------- Nhiệm vụ 2: BPE ----------------

def count_pairs(word_freqs):
    """Đếm tần suất các cặp token liền kề trên toàn bộ tập từ.

    word_freqs: dict {tuple_token: tần_suất}. Cặp (a, b) trong một từ được cộng
    tần suất của từ đó. Từ chỉ có một token không tạo cặp nào.
    """
    # TODO: hoàn thiện count_pairs
    raise NotImplementedError("TODO: count_pairs")


def merge_pair(word_freqs, pair):
    """Gộp cặp pair = (a, b) thành token a+b trong mọi từ.

    Gộp từ trái sang phải, không chồng lấn (ví dụ ('a','a','a') gộp (a,a) thành ('aa','a')).
    Hai từ trùng nhau sau khi gộp thì cộng tần suất. Không sửa dict đầu vào.
    """
    # TODO: hoàn thiện merge_pair
    raise NotImplementedError("TODO: merge_pair")


def bpe_train(word_freqs, num_merges):
    """Chạy num_merges vòng BPE. Trả về (merges, vocab).

    - merges: danh sách cặp đã gộp, theo thứ tự từng vòng.
    - vocab: tập gồm các ký tự nền và các token đã tạo ra.
    Mỗi vòng chọn cặp có tần suất lớn nhất; khi hòa, chọn cặp nhỏ hơn theo thứ tự từ điển.
    Dừng sớm nếu không còn cặp nào. num_merges < 0 thì ném ValueError.
    Không sửa word_freqs gốc. Gợi ý: tái sử dụng count_pairs và merge_pair.
    """
    # TODO: hoàn thiện bpe_train
    raise NotImplementedError("TODO: bpe_train")


# ---------------- Nhiệm vụ 3: bảng tra cứu embedding ----------------

class EmbeddingTable:
    """Bảng tra cứu, mô phỏng nn.Embedding của PyTorch bằng list thuần.

    weight có shape (num_embeddings, embedding_dim); mỗi hàng là vector của một chỉ số.
    Phương thức __init__ đã viết sẵn, không cần sửa.
    """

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
        """Tra cứu một lô chỉ số nguyên (danh sách các dòng).

        Trả về danh sách có cùng cấu trúc, mỗi chỉ số được thay bằng một vector là bản sao
        của hàng tương ứng trong weight (sửa kết quả không được làm đổi weight).
        Chỉ số không phải int (kể cả số thực) thì ném TypeError;
        chỉ số ngoài [0, num_embeddings) thì ném IndexError.
        """
        # TODO: hoàn thiện lookup
        raise NotImplementedError("TODO: lookup")

    def output_shape(self, ids):
        """Shape (batch, L, H) của kết quả lookup: batch = số dòng, L = độ dài dòng, H = embedding_dim.

        Lô rỗng hoặc các dòng khác độ dài thì ném ValueError.
        Lô [[]] (một dòng rỗng) được coi là hợp lệ và trả về (1, 0, H).
        """
        # TODO: hoàn thiện output_shape
        raise NotImplementedError("TODO: output_shape")


# ---------------- Nhiệm vụ 4: độ tương đồng cosine ----------------

def cosine_similarity(u, v):
    """Độ tương đồng cosine: (u·v) / (|u|·|v|).

    Ném ValueError nếu vector rỗng, khác số chiều, hoặc có vector không (norm = 0).
    """
    # TODO: hoàn thiện cosine_similarity
    raise NotImplementedError("TODO: cosine_similarity")


def most_similar(query, table):
    """Trả về tên (khoá) của vector trong table (dict {tên: vector}) có cosine với query lớn nhất.

    Khi hòa, lấy tên đứng trước theo thứ tự từ điển. Bảng rỗng ném ValueError.
    Gợi ý: dùng cosine_similarity.
    """
    # TODO: hoàn thiện most_similar
    raise NotImplementedError("TODO: most_similar")


# ---------------- Nhiệm vụ 5 (tuỳ chọn): BPE cho từ mới và self-attention ----------------

def bpe_encode(word, merges):
    """Tách một từ mới bằng các cặp đã học.

    Bắt đầu từ danh sách ký tự của word, rồi áp dụng lần lượt từng cặp trong merges
    (đúng thứ tự học). Từ rỗng trả về [].
    """
    # TODO: hoàn thiện bpe_encode (tuỳ chọn)
    raise NotImplementedError("TODO: bpe_encode")


def softmax(row):
    """Softmax của một dãy số; kết quả là phân phối có tổng bằng 1. Dãy rỗng thì ném ValueError.

    Tuỳ chọn, xem README mục 3 nhiệm vụ 5.
    """
    # TODO: hoàn thiện softmax (tuỳ chọn)
    raise NotImplementedError("TODO: softmax")


def scaled_dot_product_attention(Q, K, V):
    """Tính softmax(Q K^T / sqrt(d_k)) V với Q (n x d_k), K (m x d_k), V (m x d_v).

    Trả về ma trận n x d_v. Q và K khác số cột, hoặc K và V khác số hàng thì ném ValueError.
    Dùng softmax theo từng hàng của ma trận điểm.

    Tuỳ chọn, xem README mục 3 nhiệm vụ 5.
    """
    # TODO: hoàn thiện scaled_dot_product_attention (tuỳ chọn)
    raise NotImplementedError("TODO: scaled_dot_product_attention")
