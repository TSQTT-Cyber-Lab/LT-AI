"""Chọn bản mã để kiểm tra.

Mặc định: solution/ (lời giải tham khảo).
LAB_TARGET=starter: kiểm tra bản của sinh viên trong starter/ (gồm cả starter/bo_20_mau.jsonl).
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = os.environ.get("LAB_TARGET", "solution")
TARGET_DIR = ROOT / TARGET
DU_LIEU = ROOT / "du_lieu"
sys.path.insert(0, str(TARGET_DIR))
