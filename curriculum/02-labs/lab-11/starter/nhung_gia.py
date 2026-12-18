# nhung_gia.py — embedding "đồ chơi" xác định: túi âm tiết băm vào 256 chiều, chuẩn hoá L2
import hashlib, re
import numpy as np
from langchain_core.embeddings import Embeddings

class NhungTuiAmTiet(Embeddings):
    def __init__(self, so_chieu: int = 256):
        self.so_chieu = so_chieu

    def _nhung(self, van_ban: str) -> list[float]:
        v = np.zeros(self.so_chieu)
        for tu in re.findall(r"\w+", van_ban.lower()):
            o = int(hashlib.md5(tu.encode("utf-8")).hexdigest(), 16) % self.so_chieu
            v[o] += 1.0
        n = np.linalg.norm(v)
        return (v / n if n > 0 else v).tolist()

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [self._nhung(t) for t in texts]

    def embed_query(self, text: str) -> list[float]:
        return self._nhung(text)
