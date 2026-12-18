"""Kiểm tra hành vi LAB-06 — phần BẮT BUỘC (nhiệm vụ 1–3, 32 test, tính điểm).

- Chạy ngoại tuyến: không gọi API, không cần khoá API, không cần Internet.
  Mọi lời gọi mô hình dùng hàm LLM giả lập (lớp FakeLLM bên dưới, hoặc mock_llm cho sẵn).
- Test kiểm tra kết quả và trường hợp biên, không kiểm tra cách cài đặt.
- Nhiệm vụ 4 (tuỳ chọn) nằm ở tests/test_optional_cot_fence.py.
"""
import csv
import json
from pathlib import Path

import pytest
from pydantic import ValidationError

import lab06 as L

DATA = Path(__file__).resolve().parent.parent / "du_lieu" / "email_tuyen_sinh.csv"
NHAN_PROMPT = ["[Vai trò & ngữ cảnh]", "[Mục tiêu]", "[Dữ liệu đầu vào]", "[Định dạng đầu ra]"]


def _json(**kw):
    base = {"nganh": "Trí tuệ nhân tạo", "loai_cau_hoi": "hoc_phi", "muc_uu_tien": 2, "can_tu_van_vien": True}
    base.update(kw)
    return json.dumps(base, ensure_ascii=False)


VALID = _json()


class FakeLLM:
    """LLM giả lập: trả lần lượt các chuỗi trong `responses` (hoặc gọi hàm), và ghi lại prompt."""

    def __init__(self, responses):
        self.responses = responses
        self.prompts = []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        if callable(self.responses):
            return self.responses(prompt)
        i = min(len(self.prompts) - 1, len(self.responses) - 1)
        return self.responses[i]


def _chain_llm(nhan="hoc_phi", b3=VALID):
    def tra_loi(prompt):
        if prompt.startswith("[B1]"):
            return "- Nội dung email: hỏi học phí ngành Trí tuệ nhân tạo"
        if prompt.startswith("[B2]"):
            return f"  {nhan}\n"
        if prompt.startswith("[B3]"):
            return b3
        return ""
    return FakeLLM(tra_loi)


def _vi_tri_tang_dan(text, nhan):
    pos = [text.find(n) for n in nhan]
    return all(p >= 0 for p in pos) and pos == sorted(pos)


# ---------- Nhiệm vụ 1 (cơ bản): lớp YeuCauTuyenSinh và kiem_tra_json — 12 test ----------

def test_model_valid_object():
    obj = L.YeuCauTuyenSinh.model_validate(json.loads(VALID))
    assert obj.nganh == "Trí tuệ nhân tạo"
    assert obj.loai_cau_hoi == "hoc_phi"
    assert obj.muc_uu_tien == 2
    assert obj.can_tu_van_vien is True


def test_model_missing_field_raises():
    data = json.loads(VALID)
    data.pop("can_tu_van_vien")
    with pytest.raises(ValidationError) as ei:
        L.YeuCauTuyenSinh.model_validate(data)
    assert "missing" in [e["type"] for e in ei.value.errors()]


def test_model_rejects_unknown_label():
    with pytest.raises(ValidationError) as ei:
        L.YeuCauTuyenSinh.model_validate(json.loads(_json(loai_cau_hoi="ky_tuc_xa")))
    assert "literal_error" in [e["type"] for e in ei.value.errors()]


def test_model_schema_has_four_required_fields_and_five_labels():
    schema = L.YeuCauTuyenSinh.model_json_schema()
    assert set(schema.get("required", [])) == {"nganh", "loai_cau_hoi", "muc_uu_tien", "can_tu_van_vien"}
    assert set(schema["properties"]["loai_cau_hoi"]["enum"]) == set(L.LOAI_CAU_HOI)


def test_model_leaves_business_rules_to_layer_3():
    obj = L.YeuCauTuyenSinh.model_validate(json.loads(_json(muc_uu_tien=5, nganh="")))
    assert obj.muc_uu_tien == 5
    assert obj.nganh == ""


def test_kiem_tra_valid():
    status, obj = L.kiem_tra_json(VALID)
    assert status == "HOP_LE"
    assert isinstance(obj, L.YeuCauTuyenSinh)
    assert obj.loai_cau_hoi == "hoc_phi"


def test_kiem_tra_markdown_fence_is_syntax_error():
    status, detail = L.kiem_tra_json("```json\n" + VALID + "\n```")
    assert status == "LOI_CU_PHAP"
    assert "dòng 1, cột 1" in detail


def test_kiem_tra_non_string_is_syntax_error():
    status, detail = L.kiem_tra_json(None)
    assert status == "LOI_CU_PHAP"
    assert isinstance(detail, str) and detail


def test_kiem_tra_schema_wrong_label_and_type():
    status, detail = L.kiem_tra_json(_json(loai_cau_hoi="van_chuyen", muc_uu_tien="cao"))
    assert status == "LOI_SCHEMA"
    assert {"literal_error", "int_parsing"} <= set(detail)


def test_kiem_tra_schema_missing_field():
    status, detail = L.kiem_tra_json('{"nganh": "Du lịch", "loai_cau_hoi": "khac", "muc_uu_tien": 1}')
    assert status == "LOI_SCHEMA"
    assert detail == ["missing"]


def test_kiem_tra_business_priority_out_of_range():
    for muc in (0, 4):
        status, detail = L.kiem_tra_json(_json(muc_uu_tien=muc))
        assert status == "LOI_NGHIEP_VU"
        assert detail == ["muc_uu_tien"]
    assert L.kiem_tra_json(_json(muc_uu_tien=1))[0] == "HOP_LE"
    assert L.kiem_tra_json(_json(muc_uu_tien=3))[0] == "HOP_LE"


def test_kiem_tra_business_blank_major_and_both():
    status, detail = L.kiem_tra_json(_json(nganh="   "))
    assert (status, detail) == ("LOI_NGHIEP_VU", ["nganh"])
    status, detail = L.kiem_tra_json(_json(nganh="", muc_uu_tien=9))
    assert (status, detail) == ("LOI_NGHIEP_VU", ["muc_uu_tien", "nganh"])


# ---------- Nhiệm vụ 2 (vận dụng): build_prompt, format_examples, VI_DU_B2 — 10 test ----------

def test_build_prompt_has_four_labels_in_order():
    p = L.build_prompt("Bạn là cán bộ tuyển sinh.", "Gán nhãn.", "Học phí bao nhiêu?", "Một nhãn.")
    assert _vi_tri_tang_dan(p, NHAN_PROMPT)
    assert "<du_lieu>Học phí bao nhiêu?</du_lieu>" in p


def test_build_prompt_zero_shot_has_no_examples():
    p = L.build_prompt("Vai trò.", "Mục tiêu.", "Dữ liệu.", "Định dạng.")
    assert "[Ví dụ]" not in p
    assert "<example>" not in p


def test_build_prompt_empty_list_is_zero_shot():
    p0 = L.build_prompt("Vai trò.", "Mục tiêu.", "Dữ liệu.", "Định dạng.")
    p1 = L.build_prompt("Vai trò.", "Mục tiêu.", "Dữ liệu.", "Định dạng.", examples=[])
    assert p0 == p1


def test_build_prompt_few_shot_section_position():
    ex = [("học phí?", "hoc_phi"), ("bãi xe?", "khac")]
    p = L.build_prompt("Vai trò.", "Mục tiêu.", "CÂU HỎI MỚI", "Định dạng.", examples=ex)
    assert _vi_tri_tang_dan(p, ["[Mục tiêu]", "[Ví dụ]", "[Dữ liệu đầu vào]", "[Định dạng đầu ra]"])
    assert p.count("<example>") == 2
    assert L.format_examples(ex) in p
    # khối dữ liệu thật là khối <du_lieu> cuối cùng, nằm sau mọi ví dụ
    assert p.rfind("<du_lieu>CÂU HỎI MỚI</du_lieu>") > p.rfind("</example>")


def test_build_prompt_blank_component_raises():
    hop_le = ["Vai trò.", "Mục tiêu.", "Dữ liệu.", "Định dạng."]
    for i in range(4):
        args = list(hop_le)
        args[i] = "   "
        with pytest.raises(ValueError):
            L.build_prompt(*args)


def test_format_examples_single_dict_exact():
    out = L.format_examples([("Học phí?", {"loai_cau_hoi": "hoc_phi", "ghi_chu": "ý"})])
    assert out == ('<example>\n<du_lieu>Học phí?</du_lieu>\n'
                   '{"loai_cau_hoi": "hoc_phi", "ghi_chu": "ý"}\n</example>')


def test_format_examples_many_joined_in_order():
    out = L.format_examples([("a", "x"), ("b", "y"), ("c", "z")])
    assert out.count("<example>") == 3 and out.count("</example>") == 3
    assert out.index("<du_lieu>a</du_lieu>") < out.index("<du_lieu>b</du_lieu>") < out.index("<du_lieu>c</du_lieu>")
    assert "</example>\n<example>" in out


def test_format_examples_string_output_kept():
    out = L.format_examples([("Bãi xe?", "khac")])
    assert out == "<example>\n<du_lieu>Bãi xe?</du_lieu>\nkhac\n</example>"


def test_format_examples_empty_or_none():
    assert L.format_examples([]) == ""
    assert L.format_examples(None) == ""


def test_vi_du_b2_is_valid_few_shot_set():
    ex = L.VI_DU_B2
    assert len(ex) >= 3
    assert all(isinstance(i, str) and i.strip() for i, _ in ex)
    nhan = [o for _, o in ex]
    assert set(nhan) <= set(L.LOAI_CAU_HOI)
    assert len(set(nhan)) >= 2


# ---------- Nhiệm vụ 3 (vận dụng): goi_co_thu_lai, chay_chuoi, thong_ke_lo — 10 test ----------

def test_retry_valid_first_time():
    llm = FakeLLM([VALID])
    kq = L.goi_co_thu_lai(llm, "PROMPT GỐC", max_tries=3)
    assert kq["ok"] is True and kq["so_lan"] == 1 and kq["loi"] == []
    assert isinstance(kq["obj"], L.YeuCauTuyenSinh)
    assert llm.prompts == ["PROMPT GỐC"]


def test_retry_after_syntax_error_adds_feedback():
    llm = FakeLLM(["```json\n" + VALID + "\n```", VALID])
    kq = L.goi_co_thu_lai(llm, "PROMPT GỐC", max_tries=3)
    assert kq["ok"] is True and kq["so_lan"] == 2 and kq["loi"] == ["LOI_CU_PHAP"]
    assert len(llm.prompts) == 2
    assert llm.prompts[1].startswith("PROMPT GỐC")
    assert "[Phản hồi]" in llm.prompts[1] and "LOI_CU_PHAP" in llm.prompts[1]


def test_retry_exhausted_hands_over():
    llm = FakeLLM([_json(muc_uu_tien=7)])
    kq = L.goi_co_thu_lai(llm, "P", max_tries=3)
    assert kq == {"ok": False, "obj": None, "so_lan": 3, "loi": ["LOI_NGHIEP_VU"] * 3}
    assert len(llm.prompts) == 3


def test_retry_feedback_is_latest_only():
    llm = FakeLLM(["không phải JSON", '{"nganh": "Du lịch"}', VALID])
    kq = L.goi_co_thu_lai(llm, "P", max_tries=3)
    assert kq["loi"] == ["LOI_CU_PHAP", "LOI_SCHEMA"] and kq["so_lan"] == 3
    third = llm.prompts[2]
    assert third.count("[Phản hồi]") == 1
    assert "LOI_SCHEMA" in third and "LOI_CU_PHAP" not in third


def test_retry_invalid_max_tries():
    with pytest.raises(ValueError):
        L.goi_co_thu_lai(FakeLLM([VALID]), "P", max_tries=0)


def test_chain_order_prompts_and_data_flow():
    llm = _chain_llm()
    email = "Em muốn hỏi học phí ngành Trí tuệ nhân tạo."
    out = L.chay_chuoi(email, llm)
    p1, p2, p3 = llm.prompts
    assert [p[:4] for p in (p1, p2, p3)] == ["[B1]", "[B2]", "[B3]"]
    assert all(_vi_tri_tang_dan(p, NHAN_PROMPT) for p in (p1, p2, p3))
    assert f"<du_lieu>{email}</du_lieu>" in p1
    assert out["y_chinh"] == "- Nội dung email: hỏi học phí ngành Trí tuệ nhân tạo"
    assert out["y_chinh"] in p2 and out["y_chinh"] in p3
    assert out["nhan"] == "hoc_phi" and "hoc_phi" in p3
    assert L.DINH_DANG_JSON in p3
    assert out["ket_qua"]["ok"] is True and out["ket_qua"]["so_lan"] == 1


def test_chain_few_shot_toggle_in_b2():
    llm = _chain_llm()
    L.chay_chuoi("Học phí?", llm, few_shot=True)
    assert llm.prompts[1].count("<example>") >= 3
    llm2 = _chain_llm()
    L.chay_chuoi("Học phí?", llm2, few_shot=False)
    assert "<example>" not in llm2.prompts[1]


def test_chain_invalid_label_stops_before_b3():
    llm = _chain_llm(nhan="học phí")
    out = L.chay_chuoi("Học phí?", llm)
    assert len(llm.prompts) == 2
    assert out["nhan"] == "học phí"
    assert out["ket_qua"] == {"ok": False, "obj": None, "so_lan": 0, "loi": ["NHAN_KHONG_HOP_LE"]}


def test_batch_counts_with_fake_llm():
    def tra_loi(prompt):
        if prompt.startswith("[B1]"):        # ý chính = nhắc lại email
            return "- ý chính: " + prompt.split("<du_lieu>")[-1].split("</du_lieu>")[0]
        if prompt.startswith("[B2]"):
            return "khac"
        if "[Phản hồi]" in prompt:          # lần thử lại luôn đúng
            return VALID
        return VALID if "OK_NGAY" in prompt else "```lỗi```"
    emails = ["OK_NGAY 1", "e2", "OK_NGAY 3", "e4", "e5"]   # email có "OK_NGAY" hợp lệ ngay lần đầu
    assert L.thong_ke_lo(emails, FakeLLM(tra_loi)) == {
        "tong": 5, "hop_le_lan_dau": 2, "hop_le_tong": 5, "chuyen_nguoi": 0}
    assert L.thong_ke_lo(emails, FakeLLM(tra_loi), max_tries=1) == {
        "tong": 5, "hop_le_lan_dau": 2, "hop_le_tong": 2, "chuyen_nguoi": 3}
    assert L.thong_ke_lo([], FakeLLM(tra_loi)) == {
        "tong": 0, "hop_le_lan_dau": 0, "hop_le_tong": 0, "chuyen_nguoi": 0}


def test_batch_on_course_data_with_mock_llm():
    from mock_llm import mock_llm
    with DATA.open(encoding="utf-8") as f:
        emails = [r["email"] for r in csv.DictReader(f)]
    assert len(emails) == 10
    assert L.thong_ke_lo(emails, mock_llm) == {
        "tong": 10, "hop_le_lan_dau": 4, "hop_le_tong": 8, "chuyen_nguoi": 2}
    assert L.thong_ke_lo(emails, mock_llm, few_shot=False) == {
        "tong": 10, "hop_le_lan_dau": 0, "hop_le_tong": 0, "chuyen_nguoi": 10}
