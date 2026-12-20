"""mock_llm — LLM GIẢ LẬP cục bộ cho bài giữa kỳ A2, MÃ ĐỀ B (cho sẵn, KHÔNG sửa tệp này).

- Không gọi mạng, không cần khoá API, chỉ dùng thư viện chuẩn của Python.
- Trả lời XÁC ĐỊNH: cùng một prompt luôn cho cùng một câu trả lời.
- Nhận diện nhiệm vụ qua dòng đánh dấu trong prompt:
    "NHIEM_VU: TRICH_Y"  -> đọc phiếu báo sự cố trong <phieu>...</phieu>, trả các dòng "khoá: giá trị".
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


def _loai(text: str) -> str:
    t = text.lower()
    if "rò rỉ" in t:
        return "ro_ri"
    if "quá nhiệt" in t or "nóng" in t:
        return "qua_nhiet"
    if "rung" in t:
        return "rung_bat_thuong"
    if "mất điện" in t:
        return "mat_dien"
    return "khac"


def _muc(text: str) -> str:
    t = text.lower()
    if "nghiêm trọng" in t or "nặng" in t:
        return "3"
    if "vừa" in t or "trung bình" in t:
        return "2"
    if "nhẹ" in t:
        return "1"
    return "không nêu"


def _trich_y(phieu: str) -> str:
    ma = re.search(r"MB\d{4}", phieu)
    khac = "đã tự khắc phục tạm thời" if "đã tự khắc phục" in phieu.lower() else "không"
    dong = [
        f"ma_may: {ma.group(0) if ma else 'không nêu'}",
        f"su_co: {_loai(phieu)}",
        f"muc_do: {_muc(phieu)}",
        f"khan: {'co' if 'khẩn' in phieu.lower() else 'khong'}",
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
    loai = g.get("su_co", "khac")
    muc_txt = g.get("muc_do", "không nêu")
    obj = {"ma_may": g.get("ma_may", ""), "loai_su_co": loai}
    if muc_txt.isdigit():
        muc = int(muc_txt)
        if "đã tự khắc phục" in g.get("ghi_chu_khac", ""):   # lỗi "suy luận" cố ý: hạ mức độ về 0
            muc = 0
        obj["muc_do"] = muc
    else:
        obj["muc_do"] = 2 if thu_lai else "chưa rõ"
    obj["can_dung_may"] = obj["muc_do"] == 3
    if loai == "mat_dien" and not thu_lai:
        obj.pop("can_dung_may")
    text = json.dumps(obj, ensure_ascii=False)
    if g.get("khan") == "co" and not thu_lai:
        return "```json\n" + text + "\n```"
    return text


def mock_llm(prompt: str) -> str:
    """Nhận một chuỗi prompt, trả về một chuỗi trả lời (không bao giờ ném lỗi)."""
    global _DEM
    _DEM += 1
    if "NHIEM_VU: TRICH_Y" in prompt:
        phieu = _khoi(prompt, "phieu")
        return _trich_y(phieu) if phieu is not None else "Tôi không thấy phiếu nào trong <phieu>."
    if "NHIEM_VU: XUAT_JSON" in prompt:
        ghi_chu = _khoi(prompt, "ghi_chu")
        if ghi_chu is None:
            return "Tôi cần ghi chú của bước trích ý trong <ghi_chu>...</ghi_chu>."
        return _xuat_json(ghi_chu, thu_lai=_la_thu_lai(prompt))
    return "Tôi chưa rõ nhiệm vụ. Hãy ghi NHIEM_VU: TRICH_Y hoặc NHIEM_VU: XUAT_JSON."
