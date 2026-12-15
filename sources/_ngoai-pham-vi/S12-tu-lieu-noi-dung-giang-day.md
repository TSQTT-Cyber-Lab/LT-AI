<!-- source: S12 | 01-BAI-GIANG/Kich-ban-giang-day/Tu-lieu-noi-dung-giang-day.docx -->
# [S12] Tu-lieu-noi-dung-giang-day.docx

## Kế Hoạch Giảng Dạy Chi Tiết: Lập Trình cho AI và Khoa Học Dữ Liệu (3 Tín Chỉ)

### I. Mục Tiêu Học Phần

Sau khi hoàn thành học phần, sinh viên có khả năng:

* **Sử dụng thành thạo Python** cho các tác vụ phân tích và xử lý dữ liệu.
* **Vận dụng các thư viện cốt lõi** như NumPy, Pandas, Matplotlib và Scikit-learn để giải quyết các bài toán thực tế.
* **Hiểu và triển khai được các thuật toán Machine Learning** cơ bản cho bài toán hồi quy, phân loại và cụm hóa.
* **Xây dựng được một quy trình hoàn chỉnh** của một dự án khoa học dữ liệu: từ thu thập, làm sạch, phân tích, xây dựng mô hình đến trực quan hóa kết quả.
* **Phát triển tư duy giải quyết vấn đề** và kỹ năng làm việc với dữ liệu.

### II. Công Cụ và Môi Trường Đề Xuất

* **Ngôn ngữ lập trình:** **Python 3.x**
* **Môi trường phát triển (IDE):**
  + **Jupyter Notebook / JupyterLab:** Lý tưởng cho việc giảng dạy, kết hợp code, văn bản và trực quan hóa.
  + **Google Colab:** Không cần cài đặt, có sẵn GPU miễn phí, phù hợp cho các bài toán học sâu.
  + **VS Code với Python extension:** Môi trường phát triển chuyên nghiệp, tích hợp tốt với Jupyter.

### III. Cấu Trúc Chi Tiết Theo Tuần

#### Phần 1: Nền Tảng Lập Trình Python (Tuần 1-3)

Mục tiêu của phần này là trang bị kiến thức Python vững chắc, làm nền tảng cho các thư viện phức tạp hơn.

* **Tuần 1: Giới thiệu và Cài đặt Môi trường**
  + **Bài giảng:**
    - Tổng quan về AI, Khoa học dữ liệu và vai trò của lập trình.
    - Giới thiệu Python: Tại sao chọn Python? Ứng dụng trong thực tế.
    - Cài đặt môi trường: Anaconda, Python, Jupyter Notebook.
    - Các khái niệm cơ bản: Biến, kiểu dữ liệu (int, float, string, boolean), toán tử.
  + **Thực hành:**
    - Cài đặt thành công Anaconda và khởi chạy Jupyter Notebook.
    - Viết các script Python đơn giản để làm quen với cú pháp.
    - **Bài tập:** Viết chương trình tính chỉ số BMI, chuyển đổi nhiệt độ.
* **Tuần 2: Cấu Trúc Dữ Liệu Cốt Lõi**
  + **Bài giảng:**
    - **List:** Khởi tạo, truy cập, cắt (slicing), các phương thức (append, remove, pop).
    - **Tuple:** Sự khác biệt với List (immutable).
    - **Dictionary:** Cặp key-value, cách truy cập, thêm, xóa phần tử.
    - **Set:** Các phần tử duy nhất, các phép toán (hợp, giao).
  + **Thực hành:**
    - Thao tác với các cấu trúc dữ liệu để quản lý một danh sách sinh viên (dùng list of dictionaries).
    - Sử dụng dictionary để đếm tần suất xuất hiện của các từ trong một đoạn văn.
    - **Bài tập:** Xây dựng một chương trình quản lý danh bạ đơn giản.
* **Tuần 3: Logic Điều Khiển, Vòng Lặp và Hàm**
  + **Bài giảng:**
    - Câu lệnh điều kiện: if, elif, else.
    - Vòng lặp: for (kết hợp range(), duyệt list/dict), while.
    - List Comprehension: Cú pháp ngắn gọn để tạo list.
    - Hàm (Function): Cách định nghĩa, tham số, giá trị trả về (return), scope của biến.
  + **Thực hành:**
    - Viết hàm kiểm tra số nguyên tố.
    - Sử dụng vòng lặp và câu lệnh điều kiện để lọc ra các sinh viên có điểm trung bình > 8.0 từ một danh sách.
    - **Bài tập:** Viết một chương trình game đoán số đơn giản.

#### Phần 2: Các Thư Viện Khoa Học Dữ Liệu (Tuần 4-7)

Đây là phần cốt lõi, tập trung vào các công cụ mạnh mẽ nhất cho khoa học dữ liệu.

* **Tuần 4: Tính Toán Số với NumPy**
  + **Bài giảng:**
    - Giới thiệu NumPy và đối tượng ndarray.
    - Tạo mảng: np.array(), np.zeros(), np.ones(), np.arange().
    - Các phép toán trên mảng (vectorization) và lợi ích về hiệu năng.
    - Indexing và Slicing mảng đa chiều.
    - Các hàm thống kê cơ bản: np.mean(), np.sum(), np.std().
  + **Thực hành:**
    - Thực hiện các phép toán ma trận: cộng, nhân, chuyển vị.
    - Tính toán giá trị trung bình, độ lệch chuẩn của một tập dữ liệu điểm số.
    - **Bài tập:** Chuẩn hóa dữ liệu (Z-score normalization) cho một cột dữ liệu bằng NumPy.
* **Tuần 5: Thao Tác Dữ Liệu với Pandas (Phần 1)**
  + **Bài giảng:**
    - Giới thiệu Pandas: Series và DataFrame.
    - Đọc và ghi dữ liệu từ các định dạng file: CSV, Excel.
    - Truy cập dữ liệu: loc và iloc.
    - Lọc dữ liệu theo điều kiện (Boolean Indexing).
    - Các hàm kiểm tra dữ liệu cơ bản: head(), tail(), info(), describe().
  + **Thực hành:**
    - Đọc một file CSV (ví dụ: dữ liệu Titanic, Iris).
    - Trích xuất các cột, hàng dữ liệu cụ thể.
    - Lọc ra các hành khách nam, trên 30 tuổi trong bộ dữ liệu Titanic.
    - **Bài tập:** Tìm hiểu và báo cáo các thông tin cơ bản (số lượng dòng, cột, kiểu dữ liệu, thống kê mô tả) của một bộ dữ liệu cho trước.
* **Tuần 6: Thao Tác Dữ Liệu với Pandas (Phần 2)**
  + **Bài giảng:**
    - Xử lý dữ liệu thiếu (missing data): isnull(), dropna(), fillna().
    - Thao tác với cột: Thêm, xóa, đổi tên cột.
    - Phép toán groupby: Tổng hợp dữ liệu theo nhóm (ví dụ: tính giá vé trung bình theo hạng khoang).
    - Gộp các DataFrame: merge, concat.
  + **Thực hành:**
    - Làm sạch bộ dữ liệu Titanic: điền giá trị tuổi bị thiếu bằng giá trị trung bình.
    - Sử dụng groupby để tính tỉ lệ sống sót theo giới tính.
    - **Bài tập:** Từ một bộ dữ liệu bán hàng, tính tổng doanh thu theo từng khu vực.
* **Tuần 7: Trực Quan Hóa Dữ Liệu với Matplotlib & Seaborn**
  + **Bài giảng:**
    - Giới thiệu về tầm quan trọng của trực quan hóa.
    - **Matplotlib:**
      * Các thành phần của một biểu đồ: Figure, Axes, Title, Labels.
      * Các loại biểu đồ cơ bản: Line plot, Bar chart, Histogram, Scatter plot.
    - **Seaborn:** Thư viện cấp cao hơn, giúp vẽ biểu đồ đẹp và phức tạp hơn một cách dễ dàng (ví dụ: heatmap, pairplot).
  + **Thực hành:**
    - Vẽ biểu đồ phân phối tuổi của hành khách Titanic (Histogram).
    - Vẽ biểu đồ so sánh tỉ lệ sống sót giữa các hạng vé (Bar chart).
    - Sử dụng Seaborn để vẽ heatmap thể hiện tương quan giữa các biến.
    - **Bài tập:** Trực quan hóa bộ dữ liệu Iris để tìm mối quan hệ giữa chiều dài và chiều rộng của các loại cánh hoa.

#### Phần 3: Giới Thiệu Machine Learning (Tuần 8-11)

Phần này giới thiệu các khái niệm và thuật toán nền tảng của học máy.

* **Tuần 8: Tổng Quan về Machine Learning và Scikit-learn**
  + **Bài giảng:**
    - Các khái niệm cơ bản: Học có giám sát (Supervised), không giám sát (Unsupervised), học tăng cường (Reinforcement).
    - Quy trình một dự án ML: Thu thập dữ liệu -> Tiền xử lý -> Huấn luyện mô hình -> Đánh giá -> Triển khai.
    - Giới thiệu Scikit-learn: API nhất quán (fit, predict, transform).
    - Chia tập dữ liệu: train\_test\_split.
  + **Thực hành:**
    - Sử dụng train\_test\_split để chia bộ dữ liệu Iris.
    - Làm quen với việc import một mô hình từ Scikit-learn.
    - **Bài tập:** Đọc và chuẩn bị dữ liệu cho một bài toán dự đoán (ví dụ: dự đoán giá nhà).
* **Tuần 9: Học Có Giám Sát - Hồi Quy (Regression)**
  + **Bài giảng:**
    - Bài toán hồi quy là gì? (Dự đoán giá trị liên tục).
    - **Hồi quy tuyến tính (Linear Regression):** Ý tưởng, phương trình, cách huấn luyện.
    - Các độ đo đánh giá: MAE, MSE, R-squared.
  + **Thực hành:**
    - Xây dựng mô hình dự đoán giá nhà từ bộ dữ liệu Boston Housing hoặc California Housing.
    - Huấn luyện mô hình trên tập train, dự đoán trên tập test.
    - Đánh giá hiệu năng của mô hình.
    - **Bài tập:** Xây dựng mô hình dự đoán điểm thi của sinh viên dựa trên số giờ học.
* **Tuần 10: Học Có Giám Sát - Phân Loại (Classification)**
  + **Bài giảng:**
    - Bài toán phân loại là gì? (Dự đoán nhãn rời rạc).
    - Các thuật toán:
      * **Hồi quy Logistic (Logistic Regression)**
      * **K-Nearest Neighbors (KNN)**
      * **Cây quyết định (Decision Tree)**
    - Đánh giá mô hình: Accuracy, Precision, Recall, F1-score, Confusion Matrix.
  + **Thực hành:**
    - Xây dựng mô hình phân loại hoa Iris.
    - Xây dựng mô hình dự đoán khả năng sống sót trên tàu Titanic.
    - So sánh hiệu quả của các thuật toán khác nhau.
    - **Bài tập:** Xây dựng mô hình phân loại email là spam hay không.
* **Tuần 11: Học Không Giám Sát - Cụm Hóa (Clustering)**
  + **Bài giảng:**
    - Bài toán cụm hóa là gì? (Tìm các nhóm tự nhiên trong dữ liệu).
    - Thuật toán **K-Means:** Ý tưởng, cách hoạt động, lựa chọn số cụm (Elbow method).
  + **Thực hành:**
    - Áp dụng K-Means trên bộ dữ liệu Iris (không dùng nhãn) để xem mô hình có thể tự tìm ra 3 loài hoa không.
    - Sử dụng K-Means để phân nhóm khách hàng dựa trên thu nhập và điểm chi tiêu.
    - **Bài tập:** Áp dụng K-Means để nén ảnh (giảm số lượng màu).

#### Phần 4: Dự Án Cuối Kỳ và Ôn Tập (Tuần 12)

* **Tuần 12: Đồ Án Cuối Kỳ và Hướng Dẫn**
  + **Bài giảng:**
    - Giao đề tài và hướng dẫn chi tiết các bước thực hiện đồ án.
    - Các nguồn tìm kiếm bộ dữ liệu: Kaggle, UCI Machine Learning Repository.
    - Yêu cầu về báo cáo và trình bày.
    - Ôn tập lại toàn bộ kiến thức.
  + **Thực hành:**
    - Sinh viên chia nhóm, chọn đề tài, bắt đầu các bước đầu tiên (tìm và khám phá dữ liệu).
    - Giảng viên/trợ giảng hỗ trợ, giải đáp thắc mắc.
* **Các tuần tiếp theo:** Sinh viên tự thực hiện đồ án, giảng viên tổ chức các buổi tư vấn (consultation session).
* **Buổi cuối cùng:** Báo cáo đồ án cuối kỳ.

### IV. Gợi Ý Đề Tài Đồ Án Cuối Kỳ

1. **Phân tích và dự đoán giá cổ phiếu:** Sử dụng dữ liệu lịch sử để dự đoán giá đóng cửa ngày tiếp theo.
2. **Hệ thống gợi ý phim:** Dựa trên đánh giá của người dùng (bộ dữ liệu MovieLens).
3. **Phân tích cảm xúc bình luận sản phẩm:** Phân loại bình luận trên trang thương mại điện tử là tích cực hay tiêu cực.
4. **Dự đoán khả năng khách hàng rời bỏ dịch vụ (Churn Prediction):** Dựa trên dữ liệu sử dụng dịch vụ của khách hàng viễn thông.
5. **Phân loại ảnh (đơn giản):** Phân biệt ảnh chó và mèo (sử dụng bộ dữ liệu từ Kaggle và các kỹ thuật ML cổ điển).

Chúc bạn có một học kỳ giảng dạy thành công và truyền được nhiều cảm hứng cho sinh viên! Nếu cần đào sâu vào bất kỳ nội dung nào, đừng ngần ngại hỏi nhé.