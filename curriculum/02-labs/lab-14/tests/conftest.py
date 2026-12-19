"""Chọn bản mã để kiểm tra (LAB-14).

Mặc định: solution/ (lời giải tham khảo).
LAB_TARGET=starter: kiểm tra bản của sinh viên trong starter/.

Chỉ thư mục gốc của bản được chọn (chứa package app/) được đưa vào sys.path — giống WORKDIR /code trong image,
nên `from guard import ...` trong app/main.py sẽ lỗi, còn `from .guard import ...` nạp được.
Bộ test chạy ngoại tuyến: không cần mạng, khoá API hay Docker daemon; LLM là hàm giả lập.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = os.environ.get("LAB_TARGET", "solution")
TARGET_DIR = ROOT / TARGET
DU_LIEU = ROOT / "du_lieu"
sys.path.insert(0, str(TARGET_DIR))
