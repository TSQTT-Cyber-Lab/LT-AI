<!-- source: S82 | 03-BAI-TAP/_Ban-cu/W09_BT-Pandas-2_ban-cu.docx -->
# [S82] W09_BT-Pandas-2_ban-cu.docx

**Bài tập thao tác với dữ liệu qua thư viện pandas**

### ## Bài tập 1: Tiền xử lý dữ liệu cho mô hình dự đoán sức khỏe

Mục tiêu:

Bài tập này giúp sinh viên áp dụng kỹ năng làm sạch dữ liệu cơ bản, một bước không thể thiếu trước khi huấn luyện bất kỳ mô hình AI nào. Sinh viên sẽ thực hành xử lý giá trị thiếu và loại bỏ các thuộc tính không cần thiết.

Bối cảnh:

Bạn được cung cấp một tập dữ liệu nhỏ về thông tin bệnh nhân. Nhiệm vụ của bạn là làm sạch dữ liệu này để chuẩn bị cho một mô hình AI dự đoán nguy cơ bệnh tim.

**Yêu cầu:**

1. **Tạo và Nạp dữ liệu:** Tạo một DataFrame trong Pandas từ dictionary dưới đây để mô phỏng việc đọc dữ liệu từ một file CSV.
2. **Xử lý Dữ liệu thiếu (Missing Data):**
   * Cột age (tuổi) có một số giá trị bị thiếu. Hãy điền các giá trị này bằng
     **giá trị trung bình** của cột age.
   * Cột cholesterol (chỉ số mỡ máu) cũng có giá trị thiếu. Vì đây là một chỉ số quan trọng, hãy
     **xóa toàn bộ những dòng** có giá trị cholesterol bị thiếu.
3. **Loại bỏ Cột không liên quan:** Cột notes chứa các ghi chú không cần thiết cho mô hình. Hãy xóa cột này khỏi DataFrame.
4. **Hiển thị Kết quả:** In ra DataFrame sau khi đã được làm sạch.
5. **Câu hỏi Phân tích:** Tại sao chúng ta lại điền giá trị trung bình cho cột age nhưng lại xóa các dòng thiếu giá trị cholesterol? Lựa chọn này có thể ảnh hưởng như thế nào đến chất lượng của mô hình AI dự đoán sau này?

**Mã nguồn khởi tạo:**

import pandas as pd
import numpy as np
data = {
 'patient\_id': [1, 2, 3, 4, 5, 6],
 'age': [45, 52, np.nan, 38, 65, 48],
 'blood\_pressure': [120, 132, 125, 110, 140, 128],
 'cholesterol': [200, 240, 190, np.nan, 260, 210],
 'notes': ['Good', 'Normal', 'N/A', 'Low BP', 'High Risk', 'Normal']
}
df\_patients = pd.DataFrame(data)
print("Dữ liệu ban đầu:")
print(df\_patients)
# --- Viết mã tại đây ---
print("\nDữ liệu sau khi làm sạch:")
# In ra DataFrame cuối cùng

### ## Bài tập 2: Phân tích đặc trưng (feature analysis) để dự đoán khách hàng rời bỏ

Mục tiêu:

Bài tập này giúp sinh viên sử dụng groupby để phân tích và tổng hợp dữ liệu, một kỹ năng quan trọng trong việc khám phá dữ liệu (EDA) và lựa chọn đặc trưng (feature selection) cho các mô hình học máy.

Bối cảnh:

Bạn có một tập dữ liệu về khách hàng của một công ty viễn thông. Mục tiêu là phân tích các đặc trưng để tìm ra yếu tố nào có ảnh hưởng lớn nhất đến việc khách hàng rời bỏ dịch vụ (churn).

**Yêu cầu:**

1. **Tạo và Nạp dữ liệu:** Tạo DataFrame từ dictionary cho sẵn.
2. **Sử dụng groupby để Phân tích:**
   * Nhóm dữ liệu theo cột
     churned và tính **chi tiêu trung bình hàng tháng (monthly\_spend)** cho hai nhóm khách hàng: nhóm đã rời bỏ (Yes) và nhóm còn ở lại (No).
   * Nhóm dữ liệu theo
     region (khu vực) và đếm xem ở mỗi khu vực có bao nhiêu khách hàng đã rời bỏ và bao nhiêu khách hàng còn ở lại.
3. **Trình bày Kết quả:** In ra các kết quả phân tích một cách rõ ràng.
4. **Câu hỏi Phân tích:** Dựa trên kết quả, đặc trưng nào (region hay monthly\_spend) dường như cung cấp thông tin hữu ích hơn để dự đoán khả năng khách hàng sẽ rời bỏ? Tại sao?

**Mã nguồn khởi tạo:**

import pandas as pd
data = {
 'customer\_id': ['KH001', 'KH002', 'KH003', 'KH004', 'KH005', 'KH006', 'KH007'],
 'region': ['Bắc', 'Nam', 'Bắc', 'Trung', 'Nam', 'Trung', 'Bắc'],
 'monthly\_spend': [150, 80, 200, 120, 90, 110, 220],
 'churned': ['No', 'Yes', 'No', 'No', 'Yes', 'Yes', 'No']
}
df\_customers = pd.DataFrame(data)
# --- Viết mã tại đây ---

### ## Bài tập 3: Xây dựng tập dữ liệu cho hệ thống gợi ý phim

Mục tiêu:

Bài tập này rèn luyện kỹ năng kết hợp nhiều nguồn dữ liệu khác nhau bằng cách sử dụng merge, một kỹ thuật nền tảng để xây dựng các tập dữ liệu phức tạp cho các hệ thống gợi ý hoặc các mô hình AI khác.

Bối cảnh:

Bạn có hai tập dữ liệu: một chứa thông tin về các bộ phim và một chứa đánh giá của người dùng. Để xây dựng một hệ thống gợi ý, trước tiên bạn cần kết hợp chúng lại thành một DataFrame duy nhất.

**Yêu cầu:**

1. **Tạo và Nạp dữ liệu:** Tạo hai DataFrame riêng biệt: df\_movies và df\_ratings.
2. **Kết hợp Dữ liệu:** Sử dụng hàm merge() để gộp hai DataFrame trên thành một DataFrame mới có tên df\_merged dựa trên cột chung là movie\_id.
3. **Phân tích Dữ liệu đã gộp:** Từ df\_merged, hãy sử dụng groupby để tính **điểm đánh giá trung bình (rating)** cho từng thể loại phim (genre).
4. **Xác định Thể loại được yêu thích nhất:** Sắp xếp kết quả để tìm ra thể loại phim nào có điểm đánh giá trung bình cao nhất.
5. **Câu hỏi Phân tích:** Kết quả phân tích này có thể được sử dụng như thế nào để xây dựng một hệ thống gợi ý phim đơn giản cho người dùng mới?

**Mã nguồn khởi tạo:**

import pandas as pd
# Dữ liệu phim
movies\_data = {
 'movie\_id': [101, 102, 103, 104],
 'title': ['Siêu Anh Hùng Báo Thù', 'Điệp Vụ Bất Khả Thi', 'Kẻ Cắp Giấc Mơ', 'Chúa Tể Những Chiếc Nhẫn'],
 'genre': ['Hành động', 'Hành động', 'Viễn tưởng', 'Phiêu lưu']
}
df\_movies = pd.DataFrame(movies\_data)
# Dữ liệu đánh giá
ratings\_data = {
 'user\_id': [1, 2, 1, 3, 2, 4],
 'movie\_id': [101, 102, 103, 104, 103, 101],
 'rating': [8.5, 9.0, 9.5, 10.0, 8.0, 7.5]
}
df\_ratings = pd.DataFrame(ratings\_data)
# --- Viết mã tại đây ---