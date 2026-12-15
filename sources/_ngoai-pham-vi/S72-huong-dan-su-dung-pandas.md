<!-- source: S72 | 02-THUC-HANH-LAB/Huong-dan/Huong-dan-su-dung-Pandas.docx -->
# [S72] Huong-dan-su-dung-Pandas.docx

**Đọc file dữ liệu dạng bảng, có đuôi .csv**

1. Để đọc được file dạng bảng bạn phải import thư viện pandas và chọn loại dữ liệu để đọc, hãy sử dụng lệnh bên dưới.
2. import pandas as pd
3. du\_lieu = pd.read\_csv('hw\_25000.csv')
4. Và chạy như phía trên. Bạn vẫn không thấy gì cả? Tất nhiên rồi bạn phải gọi bảng này ra để tham khảo nữa. Hãy làm như hình dưới để có kết quả mong muốn.

![](data:image/png;base64...)Xem

**Một số lệnh pandas cơ bản**

**Chọn cột**

1. Bạn chỉ cần nhập tên cột vào bảng theo định dạng bên dưới để chọn riêng 1 cột

![](data:image/png;base64...)Chọn cột chiều cao

1. Ngoài ra bạn còn có thể thử một loạt lệnh cơ bản với pandas ở bên dưới, sau khi đã chọn được một cột.

**Chọn giá trị lớn nhất trong cột (max)**

1. du\_lieu['Height'].max()

**Chọn giá trị nhỏ nhất trong cột (min)**

1. du\_lieu['Height'].min()

**Giá trị trung bình của cột (mean)**

1. du\_lieu['Height'].mean()

**Giá trị trung vị của cột (median)**

1. du\_lieu['Height'].median()
2. Ngoài ra còn rất nhiều lệnh khác bạn có thể tham khảo thêm tại trang web chính thức của pandas.