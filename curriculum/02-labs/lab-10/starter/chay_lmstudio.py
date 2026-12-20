"""LAB-10 — Phần tuỳ chọn: chạy với LM Studio THẬT và đo tốc độ (không chấm tự động).

MÃ MINH HOẠ, CHƯA CHẠY trong phiên biên soạn và KHÔNG chạy trên máy chấm (máy chấm không có GPU,
không có LM Studio, không có mạng). Cần: LM Studio đang bật máy chủ cục bộ ở cổng 1234 và một mô hình
đã nạp với identifier `qwen-lab`, ví dụ:
    lms load <model_key> --context-length 4096 --gpu max --identifier qwen-lab
Chạy sau khi đã hoàn thành nhiệm vụ 2, 3, 4 (và chi_so_tu_stats của nhiệm vụ 5):
    python chay_lmstudio.py
"""
import statistics
import time

import httpx
from fastapi.testclient import TestClient

import dich_vu
from lab10 import LMStudioClient, chi_so_toc_do, chi_so_tu_stats, trung_vi_lan_do

MODEL = "qwen-lab"                                              # identifier đặt bằng lms load --identifier
URL_V0 = "http://localhost:1234/api/v0/chat/completions"        # REST API riêng của LM Studio, có khối stats
PROMPT = "Giải thích ngắn gọn lãi suất kép là gì."


def kiem_tra_dich_vu():
    """(1) Dịch vụ FastAPI dùng LMStudioClient thật: một yêu cầu qua endpoint tương thích OpenAI."""
    client = TestClient(dich_vu.tao_ung_dung(LMStudioClient(model=MODEL)))
    print("GET /health:", client.get("/health").json())
    r = client.post("/chat", json={"cau_hoi": PROMPT, "max_tokens": 200, "temperature": 0.2})
    print("POST /chat:", r.status_code, r.json())


def do_toc_do(so_lan=6):
    """(2) Đo 6 lần (lần 0 là khởi động) qua /api/v0/chat/completions, báo trung vị.

    so_lan=1: chỉ có một lần đo nên không bỏ lần khởi động (kết quả gồm cả thời gian nạp ban đầu)."""
    if not isinstance(so_lan, int) or so_lan < 1:
        raise ValueError("so_lan phải là số nguyên >= 1")
    bo_lan_dau = so_lan > 1                                   # còn ít nhất một lần sau khi bỏ lần khởi động
    body = {"model": MODEL, "messages": [{"role": "user", "content": PROMPT}],
            "temperature": 0.2, "max_tokens": 200, "stream": False}
    cac_lan = []
    with httpx.Client(timeout=300) as http:
        for lan in range(so_lan):
            t0 = time.perf_counter()
            d = http.post(URL_V0, json=body).json()
            dau_cuoi = time.perf_counter() - t0
            cs = chi_so_tu_stats(d)
            cac_lan.append({"completion_tokens": d["usage"]["completion_tokens"],
                            "time_to_first_token": d["stats"]["time_to_first_token"],
                            "generation_time": d["stats"]["generation_time"],
                            "dau_cuoi_s": dau_cuoi})          # đồng hồ phía client, dùng cho câu 2
            print(f"lần {lan}: n_out={d['usage']['completion_tokens']} ttft={cs['ttft']:.3f}s "
                  f"sinh={cs['toc_do_sinh']:.1f} tok/s (LM Studio báo {cs['tps_bao_cao']:.1f}, khớp={cs['khop_tps']}) "
                  f"đầu–cuối={dau_cuoi:.3f}s")
    ghi_chu = "bỏ lần khởi động" if bo_lan_dau else "chỉ 1 lần, không bỏ lần khởi động"
    print(f"Trung vị ({ghi_chu}):", trung_vi_lan_do(cac_lan, bo_lan_dau=bo_lan_dau))
    tl = [chi_so_toc_do(x["completion_tokens"], x["time_to_first_token"], x["generation_time"],
                        dau_cuoi_s=x["dau_cuoi_s"])["thong_luong_dau_cuoi"]
          for x in (cac_lan[1:] if bo_lan_dau else cac_lan)]
    print(f"Thông lượng đầu–cuối trung vị ({ghi_chu}): {statistics.median(tl):.2f} token/s")


if __name__ == "__main__":
    kiem_tra_dich_vu()
    do_toc_do()
