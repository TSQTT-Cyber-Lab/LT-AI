"""Chọn bản mã để kiểm tra.

Mặc định: solution/ (lời giải tham khảo).
LAB_TARGET=starter: kiểm tra bản của sinh viên trong starter/.

Bộ test chạy ngoại tuyến: không cần GPU, không cần LM Studio/Ollama, không cần mạng hay khoá API.
Mọi lời gọi HTTP tới "LM Studio" đi qua httpx.MockTransport.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = os.environ.get("LAB_TARGET", "solution")
DU_LIEU = ROOT / "du_lieu"
sys.path.insert(0, str(ROOT / TARGET))
