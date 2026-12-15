<!-- source: S66 | 02-THUC-HANH-LAB/Code-mau/W05_Set-sinh-vien.py -->
# [S66] W05_Set-sinh-vien.py

# -*- coding: utf-8 -*-
# Khởi tạo một list rỗng để lưu trữ danh sách sinh viên toàn cục
danh_sach_sinh_vien = []

def them_sinh_vien():
    """
    Hàm này cho phép người dùng nhập thông tin và thêm một sinh viên mới
    vào danh sách. Sẽ kiểm tra xem mã số sinh viên đã tồn tại chưa.
    """
    print("\n--- Thêm Sinh Viên Mới ---")
    
    # Vòng lặp để đảm bảo mã số không bị bỏ trống
    while True:
        ma_so = input("Nhập mã số sinh viên: ").strip()
        if ma_so:
            break
        print("Lỗi: Mã số sinh viên không được để trống!")

    # Kiểm tra xem mã số đã tồn tại trong danh sách hay chưa
    ma_so_ton_tai = False
    for sv in danh_sach_sinh_vien:
        if sv['ma_so'] == ma_so:
            ma_so_ton_tai = True
            break
    
    if ma_so_ton_tai:
        print(f"Lỗi: Mã số sinh viên '{ma_so}' đã tồn tại. Vui lòng thử lại.")
        return # Kết thúc hàm nếu mã số đã tồn tại

    # Nhập các thông tin còn lại
    ten = input("Nhập họ và tên sinh viên: ").strip()
    lop = input("Nhập lớp: ").strip()
    
    # Tạo một dictionary cho sinh viên mới
    sinh_vien_moi = {
        'ma_so': ma_so,
        'ten': ten,
        'lop': lop
    }
    
    # Thêm dictionary của sinh viên mới vào list chung
    danh_sach_sinh_vien.append(sinh_vien_moi)
    print(f"Đã thêm thành công sinh viên '{ten}' vào danh sách!")

def hien_thi_danh_sach():
    """
    Hàm này in ra toàn bộ danh sách sinh viên hiện có dưới dạng bảng
    được định dạng cho dễ nhìn.
    """
    print("\n--- Danh Sách Toàn Bộ Sinh Viên ---")
    
    # Kiểm tra nếu danh sách rỗng
    if not danh_sach_sinh_vien:
        print("Hiện tại chưa có sinh viên nào trong danh sách.")
        return

    # In tiêu đề của bảng
    print(f"{'Mã Số':<15}{'Họ và Tên':<30}{'Lớp':<15}")
    print("-" * 60) # In dòng kẻ ngang để phân cách

    # Duyệt qua từng sinh viên trong danh sách và in thông tin
    for sv in danh_sach_sinh_vien:
        # Sử dụng f-string với định dạng căn lề trái (<) và độ rộng cột
        print(f"{sv['ma_so']:<15}{sv['ten']:<30}{sv['lop']:<15}")

def tim_kiem_sinh_vien():
    """
    Hàm này cho phép người dùng nhập mã số sinh viên và tìm kiếm
    thông tin của sinh viên đó trong danh sách.
    """
    print("\n--- Tìm Kiếm Sinh Viên ---")
    ma_so_tim = input("Nhập mã số sinh viên cần tìm: ").strip()
    
    tim_thay = False
    # Duyệt qua danh sách để tìm sinh viên
    for sv in danh_sach_sinh_vien:
        if sv['ma_so'] == ma_so_tim:
            print("\nĐã tìm thấy sinh viên:")
            print("-" * 30)
            print(f"Mã số: {sv['ma_so']}")
            print(f"Họ tên: {sv['ten']}")
            print(f"Lớp:   {sv['lop']}")
            print("-" * 30)
            tim_thay = True
            break # Dừng vòng lặp ngay khi tìm thấy
            
    # Nếu duyệt hết vòng lặp mà không tìm thấy
    if not tim_thay:
        print(f"Không tìm thấy sinh viên nào có mã số '{ma_so_tim}'.")

def main():
    """
    Hàm chính của chương trình, chứa vòng lặp menu điều khiển.
    """
    # Vòng lặp chính để hiển thị menu và xử lý lựa chọn
    while True:
        print("\n======================================")
        print(" CHƯƠNG TRÌNH QUẢN LÝ SINH VIÊN ")
        print("======================================")
        print("1. Thêm sinh viên")
        print("2. Hiển thị danh sách sinh viên")
        print("3. Tìm kiếm sinh viên")
        print("4. Thoát chương trình")
        print("--------------------------------------")
        
        try:
            lua_chon = int(input("Vui lòng chọn một chức năng (1-4): "))
            
            if lua_chon == 1:
                them_sinh_vien()
            elif lua_chon == 2:
                hien_thi_danh_sach()
            elif lua_chon == 3:
                tim_kiem_sinh_vien()
            elif lua_chon == 4:
                print("Cảm ơn bạn đã sử dụng chương trình. Tạm biệt!")
                break # Thoát khỏi vòng lặp while
            else:
                # Xử lý trường hợp người dùng nhập số ngoài khoảng 1-4
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4.")

        except ValueError:
            # Xử lý trường hợp người dùng nhập không phải là số
            print("Lỗi: Vui lòng nhập một số nguyên tương ứng với chức năng.")
        
        # Tạm dừng màn hình để người dùng đọc kết quả
        input("\nNhấn Enter để tiếp tục...")

# Điểm khởi đầu của chương trình
# Dòng này đảm bảo hàm main() chỉ được gọi khi file này được chạy trực tiếp
if __name__ == "__main__":
    main()