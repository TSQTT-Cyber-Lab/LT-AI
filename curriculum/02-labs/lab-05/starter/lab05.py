"""LAB-05 — khung cho sinh viên. Hoàn thiện các hàm còn `raise NotImplementedError` (xem README mục 3).

Phần bắt buộc (nhiệm vụ 1–4, CLO1 · Bloom 2): 7 hàm nhỏ GỌI mã có sẵn trong lab05_san.py
(không sửa tệp đó) rồi đọc, so sánh và diễn giải kết quả. Không cần viết lại thuật toán.
Phần tuỳ chọn (nhiệm vụ 5, không tính điểm): tự viết lại BPE, cosine, láng giềng gần nhất,
bpe_encode và self-attention, KHÔNG gọi lab05_san.py.
Chỉ dùng thư viện chuẩn. Giữ nguyên tên hàm và chữ ký. Hàm không được sửa đầu vào.
"""
import math  # noqa: F401  (dùng cho phần tuỳ chọn)

from lab05_san import tokenize_char, tokenize_word, cosine  # noqa: F401  (mã có sẵn)


# ================= PHẦN BẮT BUỘC =================

# ---------- Nhiệm vụ 1: đếm token bằng tokenizer có sẵn ----------

def token_counts(text):
    """Số token của text theo hai cách tách có sẵn: {"word": ..., "char": ...}.

    Đầu vào không phải str thì TypeError từ tokenizer có sẵn được để lan ra ngoài.
    """
    # TODO: hoàn thiện token_counts
    raise NotImplementedError("TODO: token_counts")


def unk_rate(tokens, vocab):
    """Tỉ lệ token không có trong vocab (tỉ lệ sẽ thành <unk>). Danh sách rỗng trả về 0.0."""
    # TODO: hoàn thiện unk_rate
    raise NotImplementedError("TODO: unk_rate")

# ---------- Nhiệm vụ 2: đọc bảng các vòng BPE do bpe_trace tạo ra ----------

def summarize_merges(trace):
    """Từ kết quả bpe_trace, trả về [(cặp được gộp, tần suất của cặp đó), ...] theo thứ tự vòng."""
    # TODO: hoàn thiện summarize_merges
    raise NotImplementedError("TODO: summarize_merges")


def why_chosen(record):
    """Giải thích lựa chọn của một vòng bằng cách so cặp được gộp với cặp đứng thứ hai.

    Trả về (cặp, tần suất, cặp_thứ_hai, tần_suất_thứ_hai). Cặp thứ hai là cặp khác có tần suất
    lớn nhất; hòa thì cặp nhỏ hơn theo thứ tự từ điển. Vòng chỉ có một cặp: (cặp, tần suất, None, None).
    """
    # TODO: hoàn thiện why_chosen
    raise NotImplementedError("TODO: why_chosen")

# ---------- Nhiệm vụ 3: so sánh độ tương đồng bằng cosine có sẵn ----------

def rank_by_cosine(query, table):
    """Xếp các mục của table (dict {tên: vector}) theo cosine với query, giảm dần.

    Trả về [(tên, cosine), ...]; hòa điểm thì tên đứng trước theo thứ tự từ điển.
    Bảng rỗng ném ValueError; lỗi ValueError của cosine (vector không, khác chiều) được để lan ra.
    """
    # TODO: hoàn thiện rank_by_cosine
    raise NotImplementedError("TODO: rank_by_cosine")

# ---------- Nhiệm vụ 4: đọc shape và lỗi của bảng tra cứu embedding ----------

def predict_shape(batch_shape, embedding_dim):
    """Dự đoán shape đầu ra theo quy tắc (*, H): shape của lô chỉ số, thêm H ở cuối.

    batch_shape: tuple/list số nguyên không âm; embedding_dim: số nguyên dương.
    Sai điều kiện thì ném ValueError.
    """
    # TODO: hoàn thiện predict_shape
    raise NotImplementedError("TODO: predict_shape")


def lookup_error_kind(table, ids):
    """Chạy table.lookup(ids) có sẵn và phân loại kết quả.

    Trả về "TypeError" (chỉ số không phải int), "IndexError" (chỉ số ngoài khoảng)
    hoặc None nếu tra cứu thành công.
    """
    # TODO: hoàn thiện lookup_error_kind
    raise NotImplementedError("TODO: lookup_error_kind")

# ================= PHẦN TUỲ CHỌN (nhiệm vụ 5, không tính điểm) =================

# ---------- 5A: tự viết BPE (không gọi lab05_san.py) ----------

def count_pairs(word_freqs):
    """Đếm tần suất các cặp token liền kề trên toàn bộ tập từ.

    word_freqs: dict {tuple_token: tần_suất}. Mỗi cặp (a, b) cộng tần suất của từ chứa nó.
    """
    # TODO: hoàn thiện count_pairs
    raise NotImplementedError("TODO: count_pairs")


def merge_pair(word_freqs, pair):
    """Gộp một cặp thành token mới trong mọi từ. Hai từ trùng nhau sau khi gộp được cộng tần suất."""
    # TODO: hoàn thiện merge_pair
    raise NotImplementedError("TODO: merge_pair")


def bpe_train(word_freqs, num_merges):
    """Chạy num_merges vòng BPE, trả về (danh sách cặp đã gộp theo thứ tự, tập từ vựng).

    Mỗi vòng chọn cặp có tần suất lớn nhất; khi hòa, chọn cặp nhỏ hơn theo thứ tự từ điển.
    Dừng sớm nếu không còn cặp nào. Không sửa word_freqs gốc.
    """
    # TODO: hoàn thiện bpe_train
    raise NotImplementedError("TODO: bpe_train")

# ---------- 5A (tiếp): bpe_encode ----------

def bpe_encode(word, merges):
    """Tách một từ mới bằng các cặp đã học, áp dụng theo đúng thứ tự học."""
    # TODO: hoàn thiện bpe_encode
    raise NotImplementedError("TODO: bpe_encode")

# ---------- 5B: tự viết cosine và láng giềng gần nhất ----------

def cosine_similarity(u, v):
    """Độ tương đồng cosine: (u·v) / (|u|·|v|).

    Ném ValueError nếu hai vector rỗng, khác số chiều, hoặc có vector không (norm = 0).
    """
    # TODO: hoàn thiện cosine_similarity
    raise NotImplementedError("TODO: cosine_similarity")


def most_similar(query, table):
    """Trả về tên (khoá) của vector trong table có cosine với query lớn nhất.

    table: dict {tên: vector}. Khi hòa, lấy tên đứng trước theo thứ tự từ điển.
    Bảng rỗng ném ValueError.
    """
    # TODO: hoàn thiện most_similar
    raise NotImplementedError("TODO: most_similar")

# ---------- 5C: self-attention ----------

def softmax(row):
    """Softmax của một dãy số, cho phân phối có tổng bằng 1."""
    # TODO: hoàn thiện softmax
    raise NotImplementedError("TODO: softmax")


def scaled_dot_product_attention(Q, K, V):
    """softmax(Q K^T / sqrt(d_k)) V, với Q (n x d_k), K (m x d_k), V (m x d_v)."""
    # TODO: hoàn thiện scaled_dot_product_attention
    raise NotImplementedError("TODO: scaled_dot_product_attention")
