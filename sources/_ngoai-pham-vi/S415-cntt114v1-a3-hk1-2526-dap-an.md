<!-- source: S415 | 90-LUU-TRU/HK1-2025-2026/De-thi-da-su-dung/CNTT114V1_A3_HK1-2526_Dap-an.docx -->
# [S415] CNTT114V1_A3_HK1-2526_Dap-an.docx

|  |  |
| --- | --- |
| ![](data:image/png;base64...) | **ĐÁP ÁN ĐỀ THI KẾT THÚC HỌC PHẦN**  **Học kỳ: 1 Năm học: 2025 - 2026**  Tên HP: Lập trình cho AI và Khoa học dữ liệu  Mã HP: …………………………… Ngày thi: 31/10/2015  Lớp/Nhóm: CNTT219V1251.1 Thời gian làm bài: 30 phút  Được sử dụng tài liệu: ⌧ Không sử dụng tài liệu: 🞎 |

**MÃ ĐỀ THI: 01**

**Đề tài 1 (10 điểm): Nhận dạng chữ viết tay (Image Classification)**

Sinh viên thực hiện: Nguyễn Xuân Vũ - 230440

**Mục đích:**

Sinh viên sẽ áp dụng kiến thức nền tảng về lập trình AI, các thuật toán học máy… đã được truyền thụ, nghiên cứu tài liệu, ứng dụng Chatbot AI để xây dựng một mô hình có khả năng nhận dạng hình ảnh của 29 ký tự viết tay tiếng Việt và các chữ số viết tay từ 0 đến 9. Dự án này giới thiệu cho sinh viên cách làm việc với dữ liệu hình ảnh và các mô hình mạng nơ-ron cơ bản.

**Yêu cầu:**

Công nghệ, thư viện chính: NumPy, Scikit-learn (sử dụng Logistic Regression hoặc MLPClassifier), TensorFlow/Keras, Matplotlib để hiển thị hình ảnh.

Kỹ năng áp dụng: Tải bộ dữ liệu MNIST, chuẩn hóa giá trị pixel về khoảng [0, 1]. Xây dựng và huấn luyện mô hình bằng cáchsSử dụng MLPClassifier của Scikit-learn. Hoặc xây dựng một mạng nơ-ron tích chập (CNN) đơn giản bằng TensorFlow/Keras. Huấn luyện mô hình và đánh giá độ chính xác trên tập kiểm thử. Hiển thị một vài hình ảnh từ tập kiểm thử cùng với dự đoán của mô hình.

Chuẩn đầu ra: Sinh viên hiểu được bản chất các thuật toán học máy, sử dụng được các thư viện lập trình Python, thành thạo các kỹ thuật AI tiên tiến. Trình bày kiến trúc mô hình, quá trình huấn luyện, và phân tích kết quả, đặc biệt là các trường hợp mô hình dự đoán sai. Giải thích rõ ràng về mô hình và kết quả, có so sánh giữa các cách tiếp cận.

**Đề tài 2 (10 điểm): Chatbot hỏi-đáp đơn giản (Retrieval-based Chatbot)**

Sinh viên thực hiện: Nguyễn Trí Thượng – 230234

**Mục đích:**

Sinh viên sẽ áp dụng kiến thức nền tảng về lập trình AI, các thuật toán học máy… đã được truyền thụ, nghiên cứu tài liệu, ứng dụng Chatbot AI để tạo ra một chatbot đơn giản, dựa trên phương pháp truy xuất thông tin (retrieval-based), có khả năng trả lời các câu hỏi thường gặp liên quan đến trường Đại học Thái Bình Dương (ví dụ: thông tin tuyển sinh, học phí, các khoa...). Dự án này tích hợp nhiều kỹ năng từ xử lý ngôn ngữ, thuật toán so khớp, và có thể cả giao diện người dùng.

**Yêu cầu:**

Công nghệ, thư viện chính: Scikit-learn (TfidfVectorizer, cosine\_similarity), NLTK (để tách từ), Pandas, Tkinter (để tạo giao diện đồ họa đơn giản cho chatbot).

Kỹ năng áp dụng: Sinh viên tự xây dựng một bộ dữ liệu nhỏ dạng câu hỏi-câu trả lời (Q&A) về trường TBD bằng cách tạo một tệp (CSV hoặc JSON) chứa các cặp câu hỏi và câu trả lời mẫu (khoảng 50-100 cặp).

Chuẩn đầu ra: Sinh viên hiểu được bản chất các thuật toán học máy, sử dụng được các thư viện lập trình Python, thành thạo các kỹ thuật AI tiên tiến. Xây dựng được hàm để xử lý câu hỏi đầu vào của người dùng và các câu hỏi trong cơ sở tri thức. Giải thích kiến trúc chatbot, cách hoạt động và demo sản phẩm đã hoàn thành.

**Đề tài 3 (10 điểm): Ứng dụng nhận diện khuôn mặt và theo dõi cảm xúc trong lớp học trực tuyến**

Sinh viên thực hiện: Châu Anh Đạt - 230028

**Mục đích:**

Sinh viên sẽ áp dụng kiến thức nền tảng về lập trình AI, các thuật toán học máy… đã được truyền thụ, nghiên cứu tài liệu, ứng dụng Chatbot AI để phát triển một hệ thống AI để phân tích mức độ tập trung và cảm xúc của học sinh/sinh viên trong các buổi học trực tuyến thông qua webcam, cung cấp insights cho giảng viên về hiệu quả giảng dạy và mức độ hiểu bài của học viên, đáp ứng nhu cầu giáo dục số hóa tại Việt Nam.

**Yêu cầu:**

Công nghệ, thư viện chính: OpenCV, dlib, TensorFlow, MediaPipe, Node.js, WebRTC, MongoDB, Chart.js.

Kỹ năng áp dụng: Computer vision nâng cao, facial landmark detection, emotion recognition, real-time video processing, web development, data visualization, bảo mật thông tin cá nhân.

Chuẩn đầu ra: Sinh viên hiểu được bản chất các thuật toán học máy, sử dụng được các thư viện lập trình Python, thành thạo các kỹ thuật AI tiên tiến, học cách xử lý video real-time và tạo ra công cụ hỗ trợ giáo dục hiện đại.