"""Chọn bản mã để kiểm tra (LAB-13).

Mặc định: solution/ (lời giải tham khảo).
LAB_TARGET=starter: kiểm tra bản của sinh viên trong starter/.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = os.environ.get("LAB_TARGET", "solution")
sys.path.insert(0, str(ROOT / TARGET))
