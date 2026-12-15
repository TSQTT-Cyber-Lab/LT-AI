<!-- source: S175 | 05-DE-TAI-DU-AN/A3/De-tai_Nhan-dien-khuon-mat_CAN-RA-SOAT-PHAP-LY.docx -->
# [S175] De-tai_Nhan-dien-khuon-mat_CAN-RA-SOAT-PHAP-LY.docx

## Thuyết minh dự án: Hệ thống điểm danh tự động bằng nhận diện khuôn mặt

### 1. Giới thiệu

Hệ thống điểm danh truyền thống thường tốn nhiều thời gian và công sức, dễ xảy ra sai sót hoặc gian lận. Với sự phát triển của công nghệ thị giác máy tính, việc tự động hóa quá trình này trở nên khả thi và hiệu quả hơn. Dự án này nhằm mục tiêu xây dựng một hệ thống điểm danh tự động cho lớp học bằng cách sử dụng công nghệ nhận diện khuôn mặt. Hệ thống sẽ có khả năng nhận diện và xác định danh tính của từng sinh viên trong lớp học một cách nhanh chóng và chính xác.

### 2. Kiến trúc hệ thống

Kiến trúc của hệ thống sẽ bao gồm các thành phần chính sau:

* **Bộ thu thập dữ liệu (Data Collection):** Thu thập hình ảnh khuôn mặt của từng sinh viên trong lớp để tạo thành cơ sở dữ liệu huấn luyện.
* **Tiền xử lý dữ liệu (Data Preprocessing):** Xử lý các hình ảnh thô, bao gồm cắt khuôn mặt, căn chỉnh và chuẩn hóa kích thước để tối ưu hóa quá trình huấn luyện mô hình.
* **Mô hình nhận diện đối tượng (Object Detection Model):** Sử dụng mô hình YOLO để phát hiện vị trí của tất cả các khuôn mặt trong khung hình lớp học.
* **Mô hình nhận diện khuôn mặt (Face Recognition Model):** Sau khi phát hiện khuôn mặt, một mô hình nhận diện khuôn mặt chuyên sâu hơn sẽ được sử dụng để trích xuất các đặc trưng và so sánh với cơ sở dữ liệu để xác định danh tính.
* **Hệ thống điểm danh (Attendance System):** Giao diện người dùng sẽ hiển thị kết quả điểm danh, bao gồm danh sách sinh viên có mặt, thời gian điểm danh, và lưu trữ dữ liệu vào một tệp (ví dụ: file CSV hoặc cơ sở dữ liệu).

### 3. Công nghệ và thư viện

Dự án này sẽ sử dụng các công nghệ và thư viện sau:

* **Ngôn ngữ lập trình:** Python
* **Framework học sâu:** PyTorch hoặc TensorFlow/Keras
* **Thư viện xử lý ảnh:** OpenCV
* **Mô hình nhận diện đối tượng:** YOLOv8 (phiên bản mới nhất của YOLO)
* **Thư viện xử lý dữ liệu và toán học:** NumPy, Pandas
* **Giao diện người dùng (tùy chọn):** Streamlit hoặc Tkinter

### 4. Các bước thực hiện dự án

Dự án sẽ được chia thành các giai đoạn rõ ràng:

#### Giai đoạn 1: Chuẩn bị dữ liệu

* **Bước 1: Thu thập ảnh:** Chụp hoặc thu thập ít nhất 10-20 ảnh khuôn mặt của mỗi sinh viên từ nhiều góc độ, điều kiện ánh sáng khác nhau (nhưng nên tập trung vào môi trường lớp học). Gán nhãn cho từng ảnh theo tên sinh viên.
* **Bước 2: Chuẩn bị tập dữ liệu:** Chia tập dữ liệu thành hai phần: tập huấn luyện (training set) và tập kiểm tra (validation set).

#### Giai đoạn 2: Xây dựng và huấn luyện mô hình

* **Bước 1: Cài đặt YOLOv8:** Cài đặt thư viện Ultralytics, bao gồm cả YOLOv8, thông qua pip.
  Python
  !pip install ultralytics
* **Bước 2: Tải mô hình YOLOv8 pretrained:** Tải một mô hình YOLOv8 đã được huấn luyện sẵn (pretrained) để sử dụng làm cơ sở. Mô hình này đã có khả năng phát hiện khuôn mặt.
* **Bước 3: Tinh chỉnh (fine-tuning) mô hình:** Huấn luyện lại mô hình YOLOv8 trên tập dữ liệu khuôn mặt sinh viên đã chuẩn bị. Điều này sẽ giúp mô hình tối ưu hóa khả năng nhận diện khuôn mặt trong môi trường lớp học cụ thể.

#### Giai đoạn 3: Xây dựng hệ thống nhận diện và điểm danh

* **Bước 1: Tích hợp mô hình:** Viết code Python để tải mô hình đã tinh chỉnh và sử dụng nó để xử lý video trực tiếp từ webcam hoặc file video.
* **Bước 2: Xử lý video:**
  + Sử dụng OpenCV để đọc từng khung hình từ video.
  + Chạy mô hình YOLOv8 trên mỗi khung hình để phát hiện các bounding box (khung bao) của khuôn mặt.
  + Đối với mỗi khuôn mặt được phát hiện, trích xuất đặc trưng và so sánh với cơ sở dữ liệu sinh viên.
* **Bước 3: Cập nhật điểm danh:**
  + Tạo một danh sách hoặc từ điển để lưu trạng thái điểm danh của từng sinh viên.
  + Khi một sinh viên được nhận diện, cập nhật trạng thái của họ là "Có mặt".
  + Đảm bảo rằng hệ thống chỉ điểm danh một lần cho mỗi sinh viên trong một khoảng thời gian nhất định để tránh lỗi.
* **Bước 4: Hiển thị và lưu kết quả:** Hiển thị kết quả trực tiếp trên video (vẽ khung, tên sinh viên) và lưu trữ danh sách điểm danh cuối cùng vào một tệp.

### 5. Lời khuyên và hướng dẫn

* **Dữ liệu là chìa khóa:** Chất lượng và sự đa dạng của tập dữ liệu ảnh hưởng lớn đến độ chính xác của mô hình. Càng nhiều ảnh từ nhiều góc độ khác nhau, mô hình càng hoạt động tốt.
* **Sử dụng GPU:** Huấn luyện mô hình Deep Learning rất tốn kém về mặt tính toán. Hãy sử dụng GPU để tăng tốc độ huấn luyện. Google Colab là một lựa chọn miễn phí rất tốt để bắt đầu.
* **Học hỏi liên tục:** Lĩnh vực AI phát triển rất nhanh. Hãy luôn cập nhật những công nghệ và phương pháp mới nhất để nâng cao hiệu suất dự án của bạn.

Chúc bạn có một hành trình thú vị và thành công với dự án này! Tôi luôn sẵn sàng hỗ trợ bạn nếu có bất kỳ câu hỏi nào trong quá trình thực hiện.