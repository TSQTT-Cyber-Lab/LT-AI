<!-- source: S178 | 05-DE-TAI-DU-AN/A3/Ngan-hang-de-tai-A3_ban-cu.docx -->
# [S178] Ngan-hang-de-tai-A3_ban-cu.docx

**Trường Đại học thái bình dương**

**Khoa cntt và bán dẫn**

**Ngân hàng dự án đánh giá kết thúc học phần**

**Học phần: Lập trình AI và KHDL**

**Năm học: 2025-2026**

1. **Dự án 1: Phân loại cảm xúc văn bản (Sentiment Analysis)**

**Tên dự án: Phân tích Cảm xúc các bài đánh giá phim**

Mô tả: Dự án này yêu cầu sinh viên xây dựng một mô hình học máy có khả năng tự động phân loại các bài đánh giá (review) phim là "tích cực" (positive) hay "tiêu cực" (negative). Đây là một bài toán phân loại nhị phân kinh điển trong lĩnh vực Xử lý ngôn ngữ tự nhiên (NLP), có ứng dụng thực tế trong việc theo dõi phản hồi của khách hàng về sản phẩm.

**Yêu cầu kỹ thuật:**

Ngôn ngữ: Python 3.

Thư viện: Pandas, NumPy, Scikit-learn (sử dụng CountVectorizer hoặc TfidfVectorizer để xử lý văn bản và các mô hình như Naive Bayes, Logistic Regression, SVM).

Dữ liệu: Bộ dữ liệu "IMDB Dataset of 50K Movie Reviews" từ Kaggle hoặc các nguồn tương tự.

**Các bước thực hiện:**

Thu thập và tiền xử lý dữ liệu: Tải dữ liệu, làm sạch văn bản (loại bỏ ký tự đặc biệt, stop words, đưa về chữ thường).

Trích xuất đặc trưng: Chuyển đổi văn bản thành các vector số học bằng kỹ thuật Bag-of-Words hoặc TF-IDF.

Huấn luyện mô hình: Chia dữ liệu thành tập huấn luyện và tập kiểm thử. Huấn luyện ít nhất hai mô hình phân loại khác nhau.

Đánh giá mô hình: So sánh hiệu suất các mô hình dựa trên các độ đo như Accuracy, Precision, Recall, và F1-score.

Báo cáo: Viết báo cáo phân tích quá trình thực hiện, kết quả đạt được, và những khó khăn gặp phải.

**Tiêu chí đánh giá:**

Mã nguồn (40%): Code sạch, có chú thích, logic rõ ràng, tuân thủ các chuẩn lập trình.

Kết quả mô hình (30%): Độ chính xác của mô hình, khả năng so sánh và lựa chọn mô hình tốt nhất.

Báo cáo (30%): Báo cáo đầy đủ, phân tích sâu sắc, trình bày chuyên nghiệp.

1. **Dự án 2: Dự đoán giá nhà (Regression)**

**Tên dự án: Xây dựng mô hình dự đoán giá nhà ở**

Mô tả: Sinh viên sẽ phát triển một mô hình hồi quy (regression) để dự đoán giá bán của một căn nhà dựa trên các đặc điểm của nó (ví dụ: diện tích, số phòng ngủ, vị trí, tuổi đời). Dự án này tập trung vào kỹ năng xử lý dữ liệu có cấu trúc, bao gồm cả dữ liệu số và dữ liệu hạng mục (categorical).

**Yêu cầu kỹ thuật:**

Ngôn ngữ: Python 3.

Thư viện: Pandas, NumPy, Scikit-learn (sử dụng các mô hình như Linear Regression, Ridge, Lasso, Random Forest Regressor), Matplotlib/Seaborn để trực quan hóa.

Dữ liệu: Bộ dữ liệu "Boston Housing" hoặc "California Housing Prices" từ Scikit-learn hoặc Kaggle.

**Các bước thực hiện:**

Phân tích khám phá dữ liệu (EDA): Tải và làm sạch dữ liệu (xử lý giá trị thiếu). Sử dụng các biểu đồ để tìm hiểu mối quan hệ giữa các biến và giá nhà.

Chuẩn bị dữ liệu: Xử lý các biến hạng mục (one-hot encoding), chuẩn hóa dữ liệu số (scaling).

Huấn luyện mô hình: Thử nghiệm ít nhất hai mô hình hồi quy khác nhau.

Đánh giá mô hình: Sử dụng các độ đo như Mean Absolute Error (MAE), Mean Squared Error (MSE), và R-squared để đánh giá và so sánh hiệu suất.

Báo cáo: Trình bày kết quả EDA, giải thích lựa chọn mô hình, và phân tích các yếu tố ảnh hưởng lớn nhất đến giá nhà.

**Tiêu chí đánh giá:**

Mã nguồn (40%): Chất lượng code, đặc biệt là phần tiền xử lý và EDA.

Kết quả mô hình (30%): Hiệu suất của mô hình dự đoán, khả năng tinh chỉnh tham số (hyperparameter tuning) cơ bản.

Báo cáo (30%): Khả năng trực quan hóa và diễn giải kết quả, báo cáo logic và thuyết phục.

1. **Dự án 3: Phân cụm khách hàng (Clustering)**

**Tên dự án: Phân khúc khách hàng cho chiến lược Marketing**

Mô tả: Dựa trên dữ liệu về hành vi mua sắm, sinh viên sẽ áp dụng các thuật toán học không giám sát để phân nhóm khách hàng thành các cụm riêng biệt. Kết quả phân cụm có thể giúp doanh nghiệp xây dựng các chiến lược marketing nhắm mục tiêu hiệu quả hơn.

**Yêu cầu kỹ thuật:**

Ngôn ngữ: Python 3.

Thư viện: Pandas, NumPy, Scikit-learn (sử dụng K-Means, DBSCAN), Matplotlib/Seaborn.

Dữ liệu: Bộ dữ liệu "Mall Customer Segmentation Data" từ Kaggle.

**Các bước thực hiện:**

Phân tích khám phá dữ liệu (EDA): Trực quan hóa dữ liệu để hiểu phân phối của các biến như tuổi, thu nhập, điểm chi tiêu.

Chuẩn bị dữ liệu: Lựa chọn các đặc trưng phù hợp cho việc phân cụm và chuẩn hóa chúng.

Xây dựng mô hình: Áp dụng thuật toán K-Means. Sử dụng phương pháp Elbow Method để tìm số cụm (K) tối ưu.

Phân tích kết quả: Trực quan hóa các cụm khách hàng đã được phân loại. Mô tả đặc điểm và "chân dung" của từng nhóm khách hàng.

Báo cáo: Giải thích lý do chọn số cụm, phân tích chi tiết đặc điểm của từng nhóm và đề xuất ý tưởng marketing sơ bộ cho mỗi nhóm.

**Tiêu chí đánh giá:**

Mã nguồn (40%): Code rõ ràng, quy trình thực hiện hợp lý.

Kết quả mô hình (30%): Khả năng tìm ra số cụm tối ưu và trực quan hóa kết quả một cách hiệu quả.

Báo cáo (30%): Phân tích sâu sắc về ý nghĩa của các cụm, báo cáo logic, trình bày chuyên nghiệp.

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

1. **Dự án 6: Hệ thống nhận diện và phân loại đối tượng thông minh**

**Tên dự án: "Hệ thống nhận diện đối tượng đa chức năng"**

Mô tả: Dự án yêu cầu sinh viên xây dựng một hệ thống Trí tuệ nhân tạo hoàn chỉnh, có khả năng phát hiện (object detection) và phân loại (image classification) nhiều loại đối tượng khác nhau trong thời gian thực từ nguồn video. Hệ thống sẽ được triển khai dưới dạng một ứng dụng web thân thiện, cho phép người dùng tải lên hình ảnh, video hoặc sử dụng camera trực tiếp để trải nghiệm.

**Yêu cầu kỹ thuật:**

Ngôn ngữ: Python 3.

Thư viện chính: TensorFlow hoặc PyTorch, OpenCV, Streamlit hoặc Flask.

Kiến trúc mô hình: YOLO, Faster R-CNN (cho Object Detection); Các mô hình Pre-trained như ResNet, VGG, MobileNet (cho Image Classification).

Dữ liệu: COCO dataset hoặc các bộ dữ liệu tùy chỉnh từ Kaggle.

**Các bước thực hiện:**

Nghiên cứu và Lựa chọn mô hình: Tìm hiểu và lựa chọn kiến trúc phù hợp (ví dụ: YOLOv5 cho tốc độ, Faster R-CNN cho độ chính xác). Áp dụng kỹ thuật Transfer Learning để tăng tốc độ huấn luyện.

Tiền xử lý dữ liệu: Chuẩn bị và gán nhãn dữ liệu (nếu sử dụng custom dataset).

Huấn luyện và Tối ưu hóa: Huấn luyện mô hình, tinh chỉnh các tham số để đạt hiệu suất cao (accuracy > 85%, FPS > 15).

Triển khai ứng dụng Web: Xây dựng giao diện web cho phép người dùng tương tác với mô hình.

Đánh giá và Báo cáo: Đánh giá hiệu suất mô hình bằng các độ đo mAP, IoU và phân tích các vấn đề về thiên vị (bias) trong mô hình.

**Tiêu chí đánh giá:**

Mã nguồn và Kiến trúc (40%): Code sạch, có tài liệu hóa rõ ràng, cấu trúc pipeline end-to-end hợp lý.

Hiệu suất mô hình (30%): Đạt các chỉ số accuracy và FPS theo yêu cầu, khả năng tối ưu hóa cho thời gian thực.

Ứng dụng và Báo cáo (30%): Giao diện web hoạt động tốt, báo cáo phân tích sâu sắc, có đề cập đến các yếu tố đạo đức trong AI.

1. **Dự án 7: Ứng dụng nhận diện khuôn mặt và theo dõi cảm xúc trong lớp học trực tuyến**

Mục tiêu: Phát triển hệ thống AI phân tích mức độ tập trung và cảm xúc của học sinh/sinh viên trong các buổi học trực tuyến thông qua webcam, cung cấp insights cho giảng viên về hiệu quả giảng dạy và mức độ hiểu bài của học viên, đáp ứng nhu cầu giáo dục số hóa tại Việt Nam.

Công nghệ chính: OpenCV, dlib, TensorFlow, MediaPipe, Node.js, WebRTC, MongoDB, Chart.js.

Kỹ năng áp dụng: Computer vision nâng cao, facial landmark detection, emotion recognition, real-time video processing, web development, data visualization, bảo mật thông tin cá nhân.

Lợi ích: Sinh viên thành thạo các kỹ thuật AI tiên tiến, học cách xử lý video real-time và tạo ra công cụ hỗ trợ giáo dục hiện đại, có thể ứng dụng rộng rãi trong hệ thống giáo dục trực tuyến của Việt Nam.

1. **Dự án 7: Chatbot đa ngữ với phân tích cảm xúc nâng cao**

**Tên dự án: "MultiLang Sentiment Bot - Trợ lý AI đa ngôn ngữ"**

Mô tả: Sinh viên sẽ phát triển một chatbot thông minh có khả năng giao tiếp bằng đa ngôn ngữ (Anh, Việt, Trung, Hàn) và phân tích cảm xúc của người dùng theo thời gian thực. Chatbot không chỉ hiểu nội dung mà còn phải duy trì ngữ cảnh qua nhiều lượt hội thoại và có khả năng giải thích lý do cho việc phân loại cảm xúc của mình.

**Yêu cầu kỹ thuật:**

Ngôn ngữ: Python 3.

Thư viện chính: Hugging Face Transformers, NLTK, spaCy.

Kiến trúc mô hình: Các mô hình Transformer đa ngữ như BERT, XLM-RoBERTa, hoặc GPT.

Dữ liệu: Dữ liệu hội thoại hoặc đánh giá sản phẩm đa ngôn ngữ, có thể fine-tune từ các bộ dữ liệu công khai.

**Các bước thực hiện:**

Nghiên cứu và Fine-tuning: Lựa chọn một mô hình ngôn ngữ lớn (LLM) đã được huấn luyện trước và fine-tune nó trên dữ liệu chuyên biệt để cải thiện khả năng hiểu và phân tích cảm xúc.

Xây dựng luồng hội thoại: Thiết kế logic quản lý ngữ cảnh để chatbot có thể theo dõi và duy trì cuộc trò chuyện qua ít nhất 5 lượt nói.

Tích hợp phân tích cảm xúc: Huấn luyện mô hình phân loại cảm xúc (tích cực, tiêu cực, trung tính, và các sắc thái khác) và tích hợp vào chatbot.

Triển khai và Giao diện: Xây dựng API cho chatbot và triển khai thành ứng dụng web với giao diện trò chuyện.

Báo cáo và Giải thích (Explainability): Báo cáo kết quả (accuracy > 80%) và triển khai tính năng giải thích quyết định của mô hình (XAI).

**Tiêu chí đánh giá:**

Mã nguồn và Kiến trúc (40%): Chất lượng code, khả năng xử lý lỗi, kiến trúc API rõ ràng.

Chức năng Chatbot (30%): Khả năng xử lý đa ngữ, duy trì ngữ cảnh, và độ chính xác trong phân tích cảm xúc.

Báo cáo và Tính năng nâng cao (30%): Báo cáo chi tiết, có dashboard phân tích hội thoại, và triển khai thành công XAI.

1. **Dự án 8: Hệ thống dự đoán và phân tích dữ liệu kinh doanh**

**Tên dự án: "Business Intelligence AI - Predictive Analytics Engine"**

Mô tả: Dự án yêu cầu xây dựng một nền tảng phân tích kinh doanh toàn diện, cung cấp các dự báo và thông tin chi tiết để hỗ trợ ra quyết định. Hệ thống bao gồm các module chức năng như dự báo doanh thu, phân khúc khách hàng, dự đoán khách hàng rời bỏ (churn), và gợi ý sản phẩm.

**Yêu cầu kỹ thuật:**

Ngôn ngữ: Python 3.

Thư viện chính: Pandas, NumPy, Scikit-learn, Statsmodels (cho ARIMA), TensorFlow/PyTorch (cho LSTM).

Trực quan hóa: Matplotlib, Seaborn, Plotly.

Dữ liệu: Các bộ dữ liệu kinh doanh từ Kaggle (ví dụ: dữ liệu bán lẻ, viễn thông).

**Các bước thực hiện:**

Xử lý và trích xuất đặc trưng: Làm sạch dữ liệu, xử lý giá trị thiếu, và tạo ra các đặc trưng mới có ý nghĩa cho việc dự báo.

Module dự báo doanh số: Xây dựng mô hình chuỗi thời gian (ARIMA hoặc LSTM) để dự báo doanh số.

Module phân khúc khách hàng: Áp dụng các thuật toán phân cụm (ví dụ: K-Means) để phân nhóm khách hàng.

Module dự đoán Churn: Xây dựng mô hình phân loại (ví dụ: Logistic Regression, Random Forest) để dự đoán khả năng khách hàng rời bỏ (độ chính xác > 85%).

Triển khai Dashboard: Tích hợp tất cả các module vào một dashboard tương tác, cho phép người dùng xem dự báo và phân tích.

**Tiêu chí đánh giá:**

Mã nguồn và Pipeline (40%): Pipeline xử lý dữ liệu hoàn chỉnh, code có khả năng tái sử dụng và sẵn sàng cho môi trường production.

Hiệu suất các mô hình (30%): Độ chính xác của các mô hình dự báo và phân loại, áp dụng cross-validation và tinh chỉnh tham số.

Dashboard và Phân tích (30%): Dashboard trực quan, hữu ích; khả năng chuyển đổi kết quả mô hình thành các đề xuất kinh doanh có giá trị.

1. **Dự án 9: Ứng dụng AI đa phương thức (Multimodal) tích hợp**

**Tên dự án: "Fusion AI Platform - Multimodal Intelligence System"**

Mô tả: Đây là dự án phức tạp nhất, yêu cầu sinh viên xây dựng một hệ thống AI tổng hợp, có khả năng xử lý và liên kết thông tin từ nhiều nguồn dữ liệu khác nhau (văn bản, hình ảnh, âm thanh). Hệ thống phải chứng minh được hiệu ứng cộng hưởng từ việc kết hợp đa phương thức, ví dụ như trả lời câu hỏi bằng văn bản về nội dung của một hình ảnh được tải lên.

**Yêu cầu kỹ thuật:**

Ngôn ngữ: Python 3.

Thư viện: Tích hợp đa dạng các thư viện như TensorFlow, PyTorch, OpenCV, NLTK, spaCy.

Kiến trúc: Microservices, containerization (Docker).

Kiến thức: Nắm vững các kỹ thuật hợp nhất (fusion techniques), cơ chế attention chéo (cross-modal attention).

**Các bước thực hiện:**

Thiết kế kiến trúc hệ thống: Thiết kế hệ thống theo kiến trúc microservices, mỗi service chịu trách nhiệm cho một loại dữ liệu (hình ảnh, văn bản, âm thanh).

Xây dựng các Module AI:

Phân tích nội dung thông minh: Phân tích hình ảnh và tạo mô tả văn bản.

Trợ lý AI tương tác: Trả lời các câu hỏi về hình ảnh/video.

Tích hợp đa phương thức: Xây dựng cơ chế hợp nhất thông tin từ các module khác nhau để tạo ra các tính năng thông minh hơn.

Triển khai và Giám sát: Đóng gói các services bằng Docker và triển khai. Xây dựng hệ thống logging và monitoring.

Báo cáo và Demo: Báo cáo chi tiết về kiến trúc hệ thống phức tạp và demo các tính năng tổng hợp.

**Tiêu chí đánh giá:**

Kiến trúc hệ thống và Mã nguồn (40%): Thiết kế microservices hiệu quả, code chất lượng cao, tích hợp đa framework.

Tính năng đa phương thức (30%): Mức độ hiệu quả của việc kết hợp thông tin từ các nguồn khác nhau.

Triển khai và Báo cáo (30%): Khả năng triển khai một hệ thống phức tạp, báo cáo chuyên nghiệp và có tầm nhìn.

**Hướng dẫn triển khai thực hiện**

Để các dự án này được thực hiện thành công trong lớp học, tôi đề xuất một số định hướng sau:

**Lịch trình gợi ý (8 Buổi):**

Tuần 5 (Buổi 8): Công bố đề tài, sinh viên đăng ký dự án.

Tuần 6-7: Giai đoạn tìm hiểu, thu thập và tiền xử lý dữ liệu. Đây là giai đoạn quan trọng nhất.

Tuần 7-8: Xây dựng, huấn luyện và đánh giá mô hình. Bắt đầu viết báo cáo.

Tuần 9 (Buổi 15): Hoàn thiện báo cáo, chuẩn bị demo và nộp bài.

**Công cụ hỗ trợ:**

Khuyến khích sinh viên sử dụng Google Colab hoặc Jupyter Notebook để dễ dàng thử nghiệm và chia sẻ code.

Yêu cầu sinh viên sử dụng GitHub để quản lý mã nguồn, điều này giúp đánh giá đóng góp của từng thành viên và rèn luyện kỹ năng làm việc chuyên nghiệp.

**Chống đạo văn:**

Nhấn mạnh rằng tất cả mã nguồn và nội dung báo cáo phải là sản phẩm của SV.

Mọi đoạn mã hoặc tài liệu tham khảo từ bên ngoài phải được trích dẫn rõ ràng. Việc sao chép toàn bộ dự án từ các nguồn công khai sẽ bị xử lý nghiêm khắc.

**Hỗ trợ từ giảng viên:**

Tổ chức các buổi Q&A thứ 6 hàng tuần để giải đáp thắc mắc chung.

Trao đổi riêng từng SV để định hướng và gỡ rối các vấn đề kỹ thuật phức tạp.