"""LAB-07 — Phần B: thực nghiệm model.generate() trên mô hình mã nguồn mở nhỏ (KHÔNG chấm tự động).

CẦN: torch, transformers và mạng để tải mô hình lần đầu (Colab hoặc máy có PyTorch).
Máy chấm và máy biên soạn KHÔNG có PyTorch, nên script này là MÃ MINH HOẠ, CHƯA CHẠY trong
phiên biên soạn. Dựng theo mã mục 3.7 của bài giảng tuần 7 và các mẫu trong tài liệu
Hugging Face (README mục 3, Phần B). Ghi kết quả vào bao-cao.md (câu 4).

Không nộp file này cùng phần chấm tự động; pytest không import file này.
"""
from transformers import AutoModelForCausalLM, AutoTokenizer, set_seed

MODEL_ID = "Qwen/Qwen2.5-0.5B-Instruct"   # giảng viên có thể đổi mô hình (README mục 2)
MAX_NEW = 80

tok = AutoTokenizer.from_pretrained(MODEL_ID, padding_side="left")   # đệm trái cho decoder-only
if tok.pad_token is None:
    tok.pad_token = tok.eos_token
model = AutoModelForCausalLM.from_pretrained(MODEL_ID)

# Bước B1: xem mặc định của mô hình TRƯỚC khi thực nghiệm (ghi vào bao-cao.md, câu 4a)
print(model.generation_config)

# Bước B2: cùng một prompt, 3 chiến lược; đặt tường minh do_sample và repetition_penalty cho mọi cấu hình,
# thêm temperature, top_p, top_k=0 cho Sampling (do_sample=False thì generate() không áp temperature/top-k/top-p)
messages = [{"role": "system", "content": "Bạn là hướng dẫn viên du lịch."},
            {"role": "user", "content": "Viết 3 câu giới thiệu biển Nha Trang cho du khách."}]
inputs = tok.apply_chat_template(messages, add_generation_prompt=True,
                                 return_tensors="pt", return_dict=True)

cau_hinh = {
    "greedy":   dict(do_sample=False, num_beams=1),
    "beam":     dict(do_sample=False, num_beams=4),
    "sampling": dict(do_sample=True, temperature=0.8, top_p=0.9, top_k=0),  # top_k=0: tắt top-k
}

for phat in (1.0, 1.2):                      # repetition_penalty: 1.0 = không phạt
    for ten, kw in cau_hinh.items():
        for seed in (0, 1):                  # chạy 2 seed để thấy Sampling đổi, Greedy/Beam giữ nguyên
            set_seed(seed)
            out = model.generate(**inputs, max_new_tokens=MAX_NEW, repetition_penalty=phat, **kw)
            moi = out[0, inputs["input_ids"].shape[1]:]          # bỏ phần prompt
            print(f"--- {ten} | repetition_penalty={phat} | seed={seed} | {len(moi)} token mới ---")
            print(tok.decode(moi, skip_special_tokens=True))

# Bước B3: lô 2 prompt độ dài khác nhau, so sánh đệm phải và đệm trái (Greedy, không phạt)
lo = ["1, 2, 3", "A, B, C, D, E"]
for side in ("right", "left"):
    t = AutoTokenizer.from_pretrained(MODEL_ID, padding_side=side)
    if t.pad_token is None:
        t.pad_token = t.eos_token
    enc = t(lo, return_tensors="pt", padding=True)
    out = model.generate(**enc, max_new_tokens=10, do_sample=False, num_beams=1,
                         repetition_penalty=1.0)
    print(f"--- padding_side={side} ---")
    print(t.batch_decode(out[:, enc["input_ids"].shape[1]:], skip_special_tokens=True))

# TODO (sinh viên): điền bảng so sánh định tính vào bao-cao.md, câu 4.
