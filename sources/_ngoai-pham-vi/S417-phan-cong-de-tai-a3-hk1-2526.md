<!-- source: S417 | 90-LUU-TRU/HK1-2025-2026/De-thi-da-su-dung/Phan-cong-de-tai-A3_HK1-2526.docx -->
# [S417] Phan-cong-de-tai-A3_HK1-2526.docx

**Trường Đại học thái bình dương**

**Khoa cntt và bán dẫn**

**Ngân hàng dự án đánh giá kết thúc học phần**

**Học phần: Lập trình AI và KHDL**

**Năm học: 2025-2026**

1. **Dự án 4: Nhận dạng chữ viết tay (Image Classification)**

**Tên dự án: Xây dựng hệ thống nhận dạng chữ viết tay**

**(Nguyễn Xuân Vũ)**

Mô tả: Đây là bài toán "Hello World" của lĩnh vực thị giác máy tính. Sinh viên sẽ xây dựng một mô hình có khả năng nhận dạng hình ảnh của 29 ký tự viết tay tiếng Việt và các chữ số viết tay từ 0 đến 9. Dự án này giới thiệu cho sinh viên cách làm việc với dữ liệu hình ảnh và các mô hình mạng nơ-ron cơ bản.

**Yêu cầu kỹ thuật:**

Ngôn ngữ: Python 3.

Thư viện: NumPy, Scikit-learn (sử dụng Logistic Regression hoặc MLPClassifier), hoặc TensorFlow/Keras cho các nhóm muốn thử thách hơn. Matplotlib để hiển thị hình ảnh.

Dữ liệu: Bộ dữ liệu MNIST (có sẵn trong TensorFlow/Keras hoặc có thể tải từ Kaggle).

**Các bước thực hiện:**

Tải và chuẩn bị dữ liệu: Tải bộ dữ liệu MNIST, chuẩn hóa giá trị pixel về khoảng [0, 1].

Xây dựng và huấn luyện mô hình:

Cơ bản: Sử dụng MLPClassifier của Scikit-learn.

Nâng cao: Xây dựng một mạng nơ-ron tích chập (CNN) đơn giản bằng TensorFlow/Keras.

Đánh giá mô hình: Huấn luyện mô hình và đánh giá độ chính xác trên tập kiểm thử. Hiển thị ma trận nhầm lẫn (confusion matrix) để xem các lỗi phổ biến.

Kiểm thử thực tế: Hiển thị một vài hình ảnh từ tập kiểm thử cùng với dự đoán của mô hình.

Báo cáo: Trình bày kiến trúc mô hình, quá trình huấn luyện, và phân tích kết quả, đặc biệt là các trường hợp mô hình dự đoán sai.

**Tiêu chí đánh giá:**

Mã nguồn (40%): Cấu trúc code tốt, triển khai đúng kiến trúc mô hình.

Kết quả mô hình (30%): Đạt được độ chính xác cao (>95%), khả năng phân tích lỗi.

Báo cáo (30%): Giải thích rõ ràng về mô hình và kết quả, có so sánh giữa các cách tiếp cận (nếu có).

1. **Dự án 5: Chatbot hỏi-đáp đơn giản (Retrieval-based Chatbot)**

**Tên dự án: Xây dựng Chatbot hỗ trợ sinh viên TBD**

**(Nguyễn Trí Thượng)**

Mô tả: Sinh viên sẽ tạo ra một chatbot đơn giản, dựa trên phương pháp truy xuất thông tin (retrieval-based), có khả năng trả lời các câu hỏi thường gặp liên quan đến trường Đại học Thái Bình Dương (ví dụ: thông tin tuyển sinh, học phí, các khoa...). Dự án này tích hợp nhiều kỹ năng từ xử lý ngôn ngữ, thuật toán so khớp, và có thể cả giao diện người dùng.

**Yêu cầu kỹ thuật:**

Ngôn ngữ: Python 3.

Thư viện: Scikit-learn (TfidfVectorizer, cosine\_similarity), NLTK (để tách từ), Pandas.

(Tùy chọn nâng cao): Thư viện Tkinter (đã học trong môn) để tạo giao diện đồ họa đơn giản cho chatbot.

Dữ liệu: Sinh viên tự xây dựng một bộ dữ liệu nhỏ dạng câu hỏi-câu trả lời (Q&A) về trường TBD (khoảng 50-100 cặp).

**Các bước thực hiện:**

Xây dựng cơ sở tri thức: Tạo một tệp (CSV hoặc JSON) chứa các cặp câu hỏi và câu trả lời mẫu.

Tiền xử lý văn bản: Xây dựng hàm để xử lý câu hỏi đầu vào của người dùng và các câu hỏi trong cơ sở tri thức.

Xây dựng logic so khớp: Sử dụng TF-IDF để vector hóa các câu hỏi. Khi người dùng nhập một câu hỏi, vector hóa nó và tính toán độ tương đồng cosine (cosine similarity) với tất cả các câu hỏi trong cơ sở tri thức.

Trả về câu trả lời: Tìm câu hỏi trong cơ sở tri thức có độ tương đồng cao nhất và trả về câu trả lời tương ứng.

Báo cáo và Demo: Viết báo cáo giải thích kiến trúc chatbot, cách hoạt động, và demo sản phẩm (qua giao diện dòng lệnh hoặc giao diện Tkinter).

**Tiêu chí đánh giá:**

Mã nguồn (40%): Logic chatbot mạch lạc, code có khả năng mở rộng.

Chức năng sản phẩm (30%): Chatbot trả lời tương đối chính xác với các câu hỏi trong phạm vi dữ liệu, xử lý được các câu hỏi biến thể.

Báo cáo và Sáng tạo (30%): Báo cáo rõ ràng, ý tưởng sáng tạo (ví dụ: xây dựng được giao diện, mở rộng bộ dữ liệu).

1. **Dự án 7: Ứng dụng nhận diện khuôn mặt và theo dõi cảm xúc trong lớp học trực tuyến**

**(Châu Anh Đạt)**

Mô tả: Sinh viên sẽ phát triển một hệ thống AI để phân tích mức độ tập trung và cảm xúc của học sinh/sinh viên trong các buổi học trực tuyến thông qua webcam, cung cấp insights cho giảng viên về hiệu quả giảng dạy và mức độ hiểu bài của học viên, đáp ứng nhu cầu giáo dục số hóa tại Việt Nam.

Công nghệ chính: OpenCV, dlib, TensorFlow, MediaPipe, Node.js, WebRTC, MongoDB, Chart.js.

Kỹ năng áp dụng: Computer vision nâng cao, facial landmark detection, emotion recognition, real-time video processing, web development, data visualization, bảo mật thông tin cá nhân.

Lợi ích: Sinh viên thành thạo các kỹ thuật AI tiên tiến, học cách xử lý video real-time và tạo ra công cụ hỗ trợ giáo dục hiện đại, có thể ứng dụng rộng rãi trong hệ thống giáo dục trực tuyến của Việt Nam.