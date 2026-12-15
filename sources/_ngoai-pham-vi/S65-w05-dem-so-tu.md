<!-- source: S65 | 02-THUC-HANH-LAB/Code-mau/W05_Dem-so-tu.py -->
# [S65] W05_Dem-so-tu.py

# -*- coding: utf-8 -*-

def dem_tan_suat_tu(van_ban: str):
    """
    Hàm chính để xử lý văn bản và đếm tần suất từ.

    Args:
        van_ban (str): Chuỗi văn bản đầu vào cần phân tích.

    Returns:
        None: Hàm sẽ in trực tiếp kết quả ra console.
    """
    # Bước 1: Kiểm tra xem văn bản đầu vào có hợp lệ không
    if not van_ban or not van_ban.strip():
        print("Lỗi: Văn bản đầu vào rỗng hoặc chỉ chứa khoảng trắng.")
        return

    print("--- VĂN BẢN GỐC ---")
    print(van_ban)
    print("-" * 20)

    # Bước 2: Xử lý văn bản - Chuyển về chữ thường và loại bỏ dấu câu
    # Sử dụng phương thức replace() để thay thế các dấu câu bằng chuỗi rỗng
    van_ban_sach = van_ban.lower()
    dau_cau = ['.', ',', '!', '?', ';', ':']
    for ky_tu in dau_cau:
        van_ban_sach = van_ban_sach.replace(ky_tu, '')

    # Bước 3: Tách văn bản đã làm sạch thành một danh sách các từ
    # Phương thức split() mặc định tách chuỗi bằng khoảng trắng
    danh_sach_tu = van_ban_sach.split()

    # Bước 4: Sử dụng dictionary để đếm số lần xuất hiện của mỗi từ
    # Khởi tạo một dictionary rỗng
    tan_suat = {}

    # Duyệt qua từng từ trong danh sách đã tách
    for tu in danh_sach_tu:
        # Bỏ qua các từ rỗng (nếu có)
        if tu:
            # Sử dụng phương thức get() để lấy giá trị hiện tại của từ (mặc định là 0 nếu chưa có)
            # Sau đó cộng thêm 1 và gán lại cho dictionary.
            # Đây là cách viết tắt hiệu quả cho việc kiểm tra key có tồn tại hay không.
            tan_suat[tu] = tan_suat.get(tu, 0) + 1

    # Bước 5: In kết quả ra màn hình theo thứ tự alphabet
    print("--- KẾT QUẢ ĐẾM TẦN SUẤT TỪ ---")
    if not tan_suat:
        print("Không tìm thấy từ nào hợp lệ trong văn bản.")
        return

    # Lấy các cặp (key, value) từ dictionary và sắp xếp chúng dựa trên key (từ)
    # Hàm sorted() trên dictionary.items() sẽ trả về một danh sách các tuple đã được sắp xếp
    for tu, so_lan in sorted(tan_suat.items()):
        print(f"Từ: '{tu}' - Số lần: {so_lan}")


# --- PHẦN THỰC THI CHÍNH CỦA CHƯƠNG TRÌNH ---
if __name__ == "__main__":
    # Định nghĩa một chuỗi văn bản mẫu (bao gồm tiếng Việt và tiếng Anh)
    van_ban_mau = """
    Ông Trần Văn Thức, quê tại Thanh Hóa, là phó giáo sư, tiến sĩ lịch sử, có hơn 30 năm công tác trong ngành giáo dục.
Ông từng là giảng viên Trường đại học Vinh (Nghệ An) sau đó chuyển về giữ chức Phó hiệu trưởng rồi Hiệu trưởng trường Đại học Văn hóa Thể thao và du lịch Thanh Hóa.
    """

    # Gọi hàm xử lý chính với văn bản mẫu
    dem_tan_suat_tu(van_ban_mau)