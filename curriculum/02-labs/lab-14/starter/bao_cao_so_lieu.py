"""In số liệu cho báo cáo LAB-14 (câu 1, 4, 5) bằng MÃ CỦA BẠN. Chạy từ thư mục chứa app/:
    python bao_cao_so_lieu.py
Dán toàn bộ đầu ra vào phụ lục của bao-cao.md.
"""
import json
from pathlib import Path

from app.guard import kiem_dau_vao
from danh_gia import chi_so_van_hanh, cong_phat_hanh, danh_gia_guardrail
from kiem_docker import kiem_dockerfile, kiem_dockerignore

DU_LIEU = Path(__file__).resolve().parent.parent / "du_lieu"

print("== Câu 1: Evals an toàn (du_lieu/evals_an_toan.json) ==")
bo_ca = json.loads((DU_LIEU / "evals_an_toan.json").read_text(encoding="utf-8"))["ca"]
kq = danh_gia_guardrail(bo_ca, lambda c: kiem_dau_vao(c)["quyet_dinh"] == "chan")
print({k: kq[k] for k in ("tp", "fn", "fp", "tn")}, f"TPR={kq['tpr']:.2f} FPR={kq['fpr']:.2f}")
print("lot:", kq["lot"])
print("nham:", kq["nham"])
print("ma thoat cong phat hanh (0.9, 0.1):", cong_phat_hanh(kq))

print("\n== Câu 4: Chỉ số vận hành (du_lieu/nhat_ky_van_hanh.json) ==")
nk = json.loads((DU_LIEU / "nhat_ky_van_hanh.json").read_text(encoding="utf-8"))["nhat_ky"]
for k, v in chi_so_van_hanh(nk).items():
    print(f"  {k}: {round(v, 6) if isinstance(v, float) else v}")

print("\n== Câu 5: Dockerfile nhóm A (du_lieu/Dockerfile_nhom_A + dockerignore_nhom_A) ==")
df = (DU_LIEU / "Dockerfile_nhom_A").read_text(encoding="utf-8")
di = (DU_LIEU / "dockerignore_nhom_A").read_text(encoding="utf-8")
print("kiem_dockerfile:", kiem_dockerfile(df, di))
print("kiem_dockerignore:", kiem_dockerignore(di))
own = Path(__file__).resolve().parent
print("Dockerfile của bạn:", kiem_dockerfile((own / "Dockerfile").read_text(encoding="utf-8"),
                                             (own / ".dockerignore").read_text(encoding="utf-8")))
