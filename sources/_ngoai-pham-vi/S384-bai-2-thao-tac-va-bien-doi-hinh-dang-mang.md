<!-- source: S384 | 90-LUU-TRU/HK1-2025-2026/Bai-nop-sinh-vien/A1.3/Nguyễn Trí Thượng_67891_assignsubmission_file/Bài 2 Thao tác và biến đổi hình dạng mảng.py -->
# [S384] Bài 2 Thao tác và biến đổi hình dạng mảng.py

""" Bài tập 2: Thao tác và biến đổi hình dạng mảng

Mục tiêu: Hiểu và sử dụng các phương thức reshape(), flatten(), và vstack() để thay đổi cấu trúc của mảng.

Đề bài: Bạn được cung cấp một mảng NumPy 1D chứa 12 phần tử.

Tạo một mảng NumPy 1D có tên du_lieu với 12 phần tử, điền các giá trị từ 1 đến 12.
Biến đổi mảng du_lieu thành một mảng 2D có kích thước (4, 3) và lưu vào biến mang_2d_A. In ra màn hình mảng này.
Tạo một mảng 2D khác có tên mang_2d_B với kích thước (2, 6) từ mảng du_lieu ban đầu. In ra màn hình mảng này.
Ghép hai mảng mang_2d_A và mang_2d_B theo chiều dọc thành một mảng mới có tên mang_ket_hop và in ra màn hình.
Chuyển đổi mảng mang_ket_hop thành một mảng 1D duy nhất và in ra."""

import numpy as np

du_lieu = np.arange(1, 13)
print("Mảng du_lieu:\n", du_lieu)

mang_2d_A = du_lieu.reshape(4, 3)
print("Mảng 2D A (4x3):\n", mang_2d_A)

mang_2d_B = du_lieu.reshape(2, 6)
print("Mảng 2D B (2x6):\n", mang_2d_B)

mang_ket_hop = np.vstack((mang_2d_A, mang_2d_B))
print("Mảng kết hợp (vstack):\n", mang_ket_hop)

mang_1d_ket_hop = mang_ket_hop.flatten()
print("Mảng 1D kết hợp (flatten):\n", mang_1d_ket_hop)
