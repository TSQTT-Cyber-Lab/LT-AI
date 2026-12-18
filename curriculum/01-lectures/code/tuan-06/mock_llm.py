"""mock_llm: LLM giả lập cục bộ cho học phần Lập trình AI, tuần 6.

Không gọi mạng và không cần khóa API. Hàm chỉ trả lời các prompt mẫu khai báo
trong dict MAU (prompt -> chuỗi JSON). Prompt ngoài mẫu ném ValueError.
Cùng một prompt luôn cho cùng một đầu ra (tính xác định).

Lưu ý: prompt phải khớp đúng từng ký tự với khóa trong MAU. Nếu sửa PROMPT
trong Ví dụ 5 (thêm dấu cách, đổi chữ), hàm sẽ báo lỗi; đây là hành vi có chủ đích.
"""

PROMPT_GIAO_DICH = (
    "Bạn là trợ lý kế toán. Chỉ dùng thông tin trong thông báo dưới đây.\n"
    "Trả về JSON với các khóa: so_tien_vnd (số nguyên), thoi_gian, noi_dung.\n"
    "Thông báo: Quý khách nhận được 1.250.000 VND lúc 09:30, nội dung: thanh toán học phí."
)

MAU = {
    PROMPT_GIAO_DICH: '{"so_tien_vnd": 1250000, "thoi_gian": "09:30", "noi_dung": "thanh toán học phí"}',
}


def mock_llm(prompt: str) -> str:
    """Trả về chuỗi đầu ra (JSON) đã khai báo cho prompt mẫu; ném ValueError nếu không có mẫu."""
    if prompt not in MAU:
        raise ValueError("Không có mẫu cho prompt này")
    return MAU[prompt]
