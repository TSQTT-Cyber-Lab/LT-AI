"""mock_llm_a2: LLM giả lập cục bộ dùng riêng cho đề thi A2 (Phần 3), học phần Lập trình AI.

Không gọi mạng, không cần khóa API. Hàm mock_llm_a2(prompt) chỉ trả lời đúng các prompt
khai báo trong MAU_A2 (khớp từng ký tự). Đầu ra xác định: cùng prompt luôn cho cùng kết quả.
Tệp này KHÔNG dùng lại prompt hay dữ liệu của tuần 6 (curriculum/01-lectures/code/tuan-06/).
"""

THONG_BAO_A2 = "Thông báo: Khách hàng nhận được 850.000 VND lúc 14:05 ngày 14/11, nội dung: tiền điện tháng 10."

# Bước 1: trích xuất dạng văn bản thường.
PROMPT_A2_BUOC_1 = (
    "Đọc thông báo và liệt kê số tiền, thời gian, nội dung dưới dạng văn bản thường.\n"
    f"{THONG_BAO_A2}"
)
# Bước 2: chuyển sang JSON (đầu ra có lỗi có chủ đích: so_tien_vnd là chuỗi).
PROMPT_A2_BUOC_2 = (
    "Chuyển các thông tin vừa liệt kê thành JSON với các khóa: so_tien_vnd (số nguyên), thoi_gian, noi_dung.\n"
    "Thông tin: số tiền 850.000 VND; thời gian 14:05 ngày 14/11; nội dung tiền điện tháng 10."
)
# Bước 3: sửa theo thông báo lỗi của bước 2 (đầu ra đúng).
PROMPT_A2_BUOC_3 = (
    "Sửa JSON sau theo thông báo lỗi. Chỉ trả JSON thuần; so_tien_vnd phải là số nguyên.\n"
    "Thông báo lỗi: Sai kiểu tại so_tien_vnd\n"
    'JSON: {"so_tien_vnd": "850000", "thoi_gian": "14:05", "noi_dung": "tiền điện tháng 10"}'
)

MAU_A2 = {
    PROMPT_A2_BUOC_1: "Số tiền: 850.000 VND; Thời gian: 14:05 ngày 14/11; Nội dung: tiền điện tháng 10",
    PROMPT_A2_BUOC_2: '{"so_tien_vnd": "850000", "thoi_gian": "14:05", "noi_dung": "tiền điện tháng 10"}',
    PROMPT_A2_BUOC_3: '{"so_tien_vnd": 850000, "thoi_gian": "14:05", "noi_dung": "tiền điện tháng 10"}',
}

_HUONG_DAN_A2 = (
    "[mock_llm_a2] Không có mẫu cho prompt này. Chỉ các prompt khai báo trong MAU_A2 được hỗ trợ; "
    "kiểm tra prompt khớp đúng từng ký tự với hằng số trong tệp."
)


def mock_llm_a2(prompt: str) -> str:
    """Trả về chuỗi đầu ra đã khai báo; prompt không có mẫu trả chuỗi bắt đầu bằng '[mock_llm_a2]'."""
    if prompt not in MAU_A2:
        return _HUONG_DAN_A2
    return MAU_A2[prompt]


if __name__ == "__main__":
    for ten, noi_dung in [
        ("PROMPT_A2_BUOC_1", PROMPT_A2_BUOC_1),
        ("PROMPT_A2_BUOC_2", PROMPT_A2_BUOC_2),
        ("PROMPT_A2_BUOC_3", PROMPT_A2_BUOC_3),
    ]:
        print(f"{ten} -> {mock_llm_a2(noi_dung)}")
