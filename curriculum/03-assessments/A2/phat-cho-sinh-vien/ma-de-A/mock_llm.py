"""mock_llm — LLM GIẢ LẬP cục bộ cho bài giữa kỳ A2, MÃ ĐỀ A (cho sẵn, KHÔNG sửa tệp này).

- Không gọi mạng, không cần khoá API, chỉ dùng thư viện chuẩn của Python.
- Trả lời XÁC ĐỊNH: cùng một prompt luôn cho cùng một câu trả lời.
- Nhận diện nhiệm vụ qua dòng đánh dấu trong prompt:
    "NHIEM_VU: TRICH_Y"  -> đọc tin nhắn trong <tin_nhan>...</tin_nhan>, trả các dòng "khoá: giá trị".
    "NHIEM_VU: XUAT_JSON" -> đọc ghi chú của bước 1 trong <ghi_chu>...</ghi_chu>, trả một đối tượng JSON.
- Prompt có một DÒNG bắt đầu bằng "LOI_TRUOC:" (kèm nội dung) được hiểu là lần thử lại kèm thông báo lỗi
  của lần trước. Nếu một thẻ xuất hiện nhiều lần, các cặp thẻ chỉ chứa "..." bị bỏ qua.
- Giống một LLM thật, đầu ra của bước XUAT_JSON CÓ THỂ sai cú pháp, thiếu khoá, sai kiểu dữ liệu
  hoặc sai quy tắc nghiệp vụ; một số lỗi sửa được nhờ thử lại, một số thì không.
  Mã của bạn phải tự kiểm tra, không được giả định đầu ra luôn đúng.

Đây là hành vi do giảng viên thiết kế cho bài kiểm tra, không phải hành vi đo được của một mô hình thật.
Hàm `so_lan_goi()` trả về tổng số lần `mock_llm` đã được gọi; `dat_lai_dem()` đưa bộ đếm về 0.
"""
from __future__ import annotations

import json
import re

_DEM = 0
_SO_TIEN = re.compile(r"(\d{1,3}(?:[.,]\d{3})+|\d+)\s*(k|nghìn|ngàn|đ|vnd|vnđ)\b", re.IGNORECASE)


def so_lan_goi() -> int:
    return _DEM


def dat_lai_dem() -> None:
    global _DEM
    _DEM = 0


def _khoi(prompt: str, the: str) -> str | None:
    # Bỏ qua các cặp thẻ chỉ chứa chỗ trống minh hoạ ("...", "…") khi prompt nhắc lại thẻ ở phần hướng dẫn;
    # trong các khối có nội dung, lấy khối cuối cùng.
    m = [x for x in re.findall(rf"<{the}>(.*?)</{the}>", prompt, re.S) if not re.fullmatch(r"[\s.…_-]*", x)]
    return m[-1] if m else None


def _la_thu_lai(prompt: str) -> bool:
    # Lần thử lại = có một DÒNG bắt đầu bằng "LOI_TRUOC:" kèm nội dung lỗi; nhắc tới chữ LOI_TRUOC giữa câu
    # hướng dẫn (ví dụ "nếu có dòng LOI_TRUOC: thì sửa") không tính.
    return re.search(r"^[ \t]*LOI_TRUOC:[ \t]*\S", prompt, re.M) is not None


def _cac_so_tien(text: str) -> list[int]:
    kq = []
    for so, don_vi in _SO_TIEN.findall(text):
        v = int(re.sub(r"[.,]", "", so))
        if don_vi.lower() in ("k", "nghìn", "ngàn"):
            v *= 1000
        kq.append(v)
    return kq


def _loai(text: str) -> str:
    t = text.lower()
    if "huỷ" in t or "hủy" in t:
        return "huy_don"
    if "đổi" in t:
        return "doi_hang"
    if "trả" in t or "hoàn" in t:
        return "tra_hang"
    return "khac"


def _trich_y(tin: str) -> str:
    ma = re.search(r"DH\d{4}", tin)
    tien = _cac_so_tien(tin)
    khac = "không"
    if "voucher" in tin.lower() and len(tien) >= 2:
        khac = f"khách có dùng voucher {tien[0]}"
    dong = [
        f"ma_don: {ma.group(0) if ma else 'không nêu'}",
        f"yeu_cau: {_loai(tin)}",
        f"so_tien: {tien[-1] if tien else 'không nêu'}",
        f"khan: {'co' if 'gấp' in tin.lower() else 'khong'}",
        f"ghi_chu_khac: {khac}",
    ]
    return "\n".join(dong)


def _doc_ghi_chu(ghi_chu: str) -> dict:
    d = {}
    for dong in ghi_chu.strip().splitlines():
        if ":" in dong:
            k, v = dong.split(":", 1)
            d[k.strip()] = v.strip()
    return d


def _xuat_json(ghi_chu: str, thu_lai: bool) -> str:
    g = _doc_ghi_chu(ghi_chu)
    loai = g.get("yeu_cau", "khac")
    tien_txt = g.get("so_tien", "không nêu")
    obj = {"ma_don": g.get("ma_don", ""), "loai_yeu_cau": loai}
    if tien_txt.isdigit():
        tien = int(tien_txt)
        m = re.search(r"voucher (\d+)", g.get("ghi_chu_khac", ""))
        if m:                                   # lỗi "suy luận" cố ý: lấy voucher trừ số tiền
            tien = int(m.group(1)) - tien
        obj["so_tien"] = tien
    else:
        obj["so_tien"] = 0 if thu_lai else "không rõ"
    so = obj["so_tien"] if isinstance(obj["so_tien"], int) else 0
    obj["can_goi_lai"] = so >= 1_000_000 or loai == "khac"
    if loai == "huy_don" and not thu_lai:
        obj.pop("can_goi_lai")
    text = json.dumps(obj, ensure_ascii=False)
    if g.get("khan") == "co" and not thu_lai:
        return "```json\n" + text + "\n```"
    return text


def mock_llm(prompt: str) -> str:
    """Nhận một chuỗi prompt, trả về một chuỗi trả lời (không bao giờ ném lỗi)."""
    global _DEM
    _DEM += 1
    if "NHIEM_VU: TRICH_Y" in prompt:
        tin = _khoi(prompt, "tin_nhan")
        return _trich_y(tin) if tin is not None else "Tôi không thấy tin nhắn nào trong <tin_nhan>."
    if "NHIEM_VU: XUAT_JSON" in prompt:
        ghi_chu = _khoi(prompt, "ghi_chu")
        if ghi_chu is None:
            return "Tôi cần ghi chú của bước trích ý trong <ghi_chu>...</ghi_chu>."
        return _xuat_json(ghi_chu, thu_lai=_la_thu_lai(prompt))
    return "Tôi chưa rõ nhiệm vụ. Hãy ghi NHIEM_VU: TRICH_Y hoặc NHIEM_VU: XUAT_JSON."
