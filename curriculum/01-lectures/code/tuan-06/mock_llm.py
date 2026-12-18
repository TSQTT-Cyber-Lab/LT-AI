"""mock_llm: LLM giả lập cục bộ cho học phần Lập trình AI, tuần 6.

Đặc tả công khai (ổn định): mock_llm(prompt: str) -> str
- Không gọi mạng, không cần khóa API. Cùng một prompt luôn cho cùng một đầu ra (tính xác định).
- Prompt phải khớp đúng từng ký tự với một hằng số khai báo trong dict MAU.
- Prompt không khớp mẫu: hàm KHÔNG ném lỗi. Hàm trả về chuỗi bắt đầu bằng "[mock_llm]"
  kèm hướng dẫn, và chuỗi này không phải JSON, nên hàm kiểm tra JSON sẽ báo lỗi cú pháp.
  Khi gặp trường hợp này, in chuỗi đầu ra để đọc thông báo đầy đủ.

Các mẫu được hỗ trợ (dữ liệu giả lập, không có thông tin thật):
- PROMPT_GIAO_DICH: JSON đúng. Dùng cho Ví dụ 5 và thử đầu vào đúng.
- PROMPT_GIAO_DICH_SAI: JSON có so_tien_vnd là chuỗi "1250000" (lỗi kiểu).
- PROMPT_GIAO_DICH_THIEU_KHOA: JSON thiếu khóa noi_dung (lỗi cấu trúc).
- Chuỗi 3 bước cố định, mỗi bước có một lỗi có chủ đích để luyện vòng phản hồi:
  - PROMPT_BUOC_1 (trích xuất): JSON bọc trong khối markdown (lỗi cú pháp với json.loads).
  - PROMPT_BUOC_2 (sửa lần 1, kèm thông báo lỗi của bước 1): so_tien_vnd là chuỗi (lỗi kiểu).
  - PROMPT_BUOC_3 (sửa lần 2, kèm thông báo lỗi của bước 2): JSON đúng.
"""

THONG_BAO = "Thông báo: Quý khách nhận được 1.250.000 VND lúc 09:30, nội dung: thanh toán học phí."

JSON_DUNG = '{"so_tien_vnd": 1250000, "thoi_gian": "09:30", "noi_dung": "thanh toán học phí"}'
JSON_SAI_KIEU = '{"so_tien_vnd": "1250000", "thoi_gian": "09:30", "noi_dung": "thanh toán học phí"}'
JSON_BOC_MARKDOWN = "```json\n" + JSON_DUNG + "\n```"

# Prompt giao dịch đúng (trùng PROMPT trong Ví dụ 5).
PROMPT_GIAO_DICH = (
    "Bạn là trợ lý kế toán. Chỉ dùng thông tin trong thông báo dưới đây.\n"
    "Trả về JSON với các khóa: so_tien_vnd (số nguyên), thoi_gian, noi_dung.\n"
    "Thông báo: Quý khách nhận được 1.250.000 VND lúc 09:30, nội dung: thanh toán học phí."
)

# Đầu vào sai có chủ đích: số tiền là chuỗi, không phải số nguyên.
PROMPT_GIAO_DICH_SAI = (
    "Trả về JSON với các khóa: so_tien_vnd (số nguyên), thoi_gian, noi_dung.\n"
    "Thông báo: Quý khách nhận được 1.250.000 VND lúc 09:30, nội dung: thanh toán học phí. "
    "Chú ý: trả so_tien_vnd dưới dạng chuỗi."
)

# Đầu vào sai có chủ đích: thiếu khóa noi_dung.
PROMPT_GIAO_DICH_THIEU_KHOA = (
    "Trả về JSON với các khóa: so_tien_vnd (số nguyên), thoi_gian, noi_dung.\n"
    f"{THONG_BAO} Chú ý: không trả khóa noi_dung."
)

# Chuỗi 3 bước cố định: bước 2 và 3 mang thông báo lỗi của bước trước (vòng phản hồi).
PROMPT_BUOC_1 = (
    "Trích xuất thông tin giao dịch thành JSON với các khóa: so_tien_vnd (số nguyên), thoi_gian, noi_dung.\n"
    f"{THONG_BAO}"
)
PROMPT_BUOC_2 = (
    "Sửa JSON sau theo thông báo lỗi. Chỉ trả JSON thuần, không bọc khối markdown.\n"
    "Thông báo lỗi: Không phải JSON hợp lệ: Expecting value: line 1 column 1 (char 0)\n"
    f"JSON: {JSON_BOC_MARKDOWN}"
)
PROMPT_BUOC_3 = (
    "Sửa JSON sau theo thông báo lỗi. Chỉ trả JSON thuần; so_tien_vnd phải là số nguyên.\n"
    "Thông báo lỗi: Sai kiểu tại so_tien_vnd\n"
    f"JSON: {JSON_SAI_KIEU}"
)

MAU = {
    PROMPT_GIAO_DICH: JSON_DUNG,
    PROMPT_GIAO_DICH_SAI: JSON_SAI_KIEU,
    PROMPT_GIAO_DICH_THIEU_KHOA: '{"so_tien_vnd": 1250000, "thoi_gian": "09:30"}',
    PROMPT_BUOC_1: JSON_BOC_MARKDOWN,
    PROMPT_BUOC_2: JSON_SAI_KIEU,
    PROMPT_BUOC_3: JSON_DUNG,
}

_HUONG_DAN_KHONG_KHOP = (
    "[mock_llm] Không có mẫu cho prompt này. Chỉ các prompt khai báo trong MAU (xem docstring) "
    "được hỗ trợ. Kiểm tra prompt khớp đúng từng ký tự với hằng số trong tệp mock_llm.py."
)


def mock_llm(prompt: str) -> str:
    """Trả về chuỗi đầu ra đã khai báo cho prompt mẫu.

    Prompt không có trong MAU: trả về chuỗi bắt đầu bằng "[mock_llm]" (không phải JSON), không ném lỗi.
    """
    if prompt not in MAU:
        return _HUONG_DAN_KHONG_KHOP
    return MAU[prompt]


if __name__ == "__main__":
    # In đầu ra của từng mẫu để kiểm tra nhanh (chạy: python mock_llm.py).
    for ten, noi_dung in [
        ("PROMPT_GIAO_DICH", PROMPT_GIAO_DICH),
        ("PROMPT_GIAO_DICH_SAI", PROMPT_GIAO_DICH_SAI),
        ("PROMPT_GIAO_DICH_THIEU_KHOA", PROMPT_GIAO_DICH_THIEU_KHOA),
        ("PROMPT_BUOC_1", PROMPT_BUOC_1),
        ("PROMPT_BUOC_2", PROMPT_BUOC_2),
        ("PROMPT_BUOC_3", PROMPT_BUOC_3),
    ]:
        print(f"{ten} -> {mock_llm(noi_dung)}")
