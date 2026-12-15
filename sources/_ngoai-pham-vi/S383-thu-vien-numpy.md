<!-- source: S383 | 90-LUU-TRU/HK1-2025-2026/Bai-nop-sinh-vien/A1.3/Châu Anh Đạt_67892_assignsubmission_file/Thư_viện_numpy.ipynb -->
# [S383] Thư_viện_numpy.ipynb

```python
import numpy as np

# Tạo mảng 3x4
doanh_so = np.random.randint(100, 501, size=(3, 4))
print("Mảng doanh_so:")
print(doanh_so)

if doanh_so.size == 0:
    print("Mảng rỗng.")
else:
    # Dùng các hàm NumPy có sẵn
    tong_ngay = doanh_so.sum(axis=1)   # tổng theo hàng (mỗi ngày)
    tong_san_pham = doanh_so.sum(axis=0)  # tổng theo cột (mỗi SP)
    lon_nhat = doanh_so.max()
    nho_nhat = doanh_so.min()
    trung_binh = doanh_so.mean()

    # In kèm giải thích ngắn
    print("\n--- KẾT QUẢ (dùng NumPy) ---")
    print("Tổng doanh số mỗi ngày (axis=1):", tong_ngay.tolist())     # .tolist() để dễ đọc
    print("Tổng doanh số mỗi sản phẩm (axis=0):", tong_san_pham.tolist())
    print("Doanh số cao nhất (max):", int(lon_nhat))
    print("Doanh số thấp nhất (min):", int(nho_nhat))
    print("Giá trị trung bình (mean):", float(trung_binh))

```