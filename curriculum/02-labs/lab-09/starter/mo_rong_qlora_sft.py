"""LAB-09 — Phần mở rộng (KHÔNG chấm tự động, KHÔNG bắt buộc): SFT với QLoRA trên bộ 20 mẫu của bạn,
rồi so số tham số huấn luyện và bộ nhớ đo được với hàm của nhiệm vụ 1–2.

MÃ MINH HOẠ, CHƯA CHẠY TRONG PHIÊN BIÊN SOẠN (máy biên soạn không có PyTorch/GPU).
Cần: GPU hỗ trợ bitsandbytes 4-bit, PyTorch, transformers, peft, trl, datasets, bitsandbytes, accelerate.
Dựng lại từ mã minh hoạ mục 3.6 bài giảng tuần 9 (theo mẫu của tài liệu TRL, PEFT, Transformers
và hướng dẫn QLoRA của Gemma). Tên tham số có thể khác giữa các phiên bản thư viện; phiên bản
dùng cho lớp chưa được chốt (README mục 2).

Chạy từ thư mục starter/: python mo_rong_qlora_sft.py bo_20_mau.jsonl
20 mẫu chỉ đủ để xem quy trình chạy và đọc log, không đủ để kết luận về chất lượng mô hình.
"""
import json
import sys

import torch
from datasets import load_dataset
from peft import LoraConfig
from transformers import BitsAndBytesConfig
from trl import SFTConfig, SFTTrainer

import lab09  # hàm của bạn, để đối chiếu số liệu

MODEL_ID = "Qwen/Qwen2.5-0.5B-Instruct"
TEP = sys.argv[1] if len(sys.argv) > 1 else "bo_20_mau.jsonl"
R, ALPHA = 16, 32
TARGET = ["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"]

ds = load_dataset("json", data_files=TEP, split="train")
ds = ds.train_test_split(test_size=0.1, seed=42)

bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.bfloat16,
    bnb_4bit_use_double_quant=True,
)
peft_config = LoraConfig(r=R, lora_alpha=ALPHA, lora_dropout=0.05, bias="none",
                         task_type="CAUSAL_LM", target_modules=TARGET)
args = SFTConfig(output_dir="lab09-qlora", learning_rate=2.0e-4, num_train_epochs=3,
                 per_device_train_batch_size=2, gradient_accumulation_steps=4, logging_steps=1)
trainer = SFTTrainer(model=MODEL_ID, args=args, train_dataset=ds["train"], eval_dataset=ds["test"],
                     quantization_config=bnb_config, peft_config=peft_config)

# Đối chiếu 1: số tham số có requires_grad với hàm so_tham_so_lora
n_train = sum(p.numel() for p in trainer.model.parameters() if p.requires_grad)
cfg = json.load(open("../du_lieu/config_qwen2.5-0.5b-instruct.json", encoding="utf-8"))
print("Tham số huấn luyện (đo)      :", n_train)
print("Tham số LoRA (hàm của bạn)   :", lab09.so_tham_so_lora(cfg, R, TARGET))

# Đối chiếu 2: bộ nhớ đo được với ước lượng trên giấy (nhiệm vụ 2)
print("get_memory_footprint (GB)    :", trainer.model.get_memory_footprint() / 1e9)
print("Ước lượng 4bit+dq (GB)       :", lab09.bo_nho_trong_so_gb(494_032_768, "4bit+dq"))
print("Ước lượng 4bit+dq, emb 16-bit:", lab09.bo_nho_trong_so_gb(494_032_768, "4bit+dq", 151_936 * 896))

trainer.train()
trainer.save_model()          # chỉ lưu adapter LoRA
