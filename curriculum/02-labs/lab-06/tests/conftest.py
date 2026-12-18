"""Chọn bản mã để kiểm tra.

Mặc định: solution/ (lời giải tham khảo của giảng viên).
LAB_TARGET=starter: kiểm tra bản của sinh viên trong starter/.
Không test nào gọi mạng hay cần khoá API: LLM được thay bằng hàm giả lập.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = os.environ.get("LAB_TARGET", "solution")
sys.path.insert(0, str(ROOT / TARGET))
