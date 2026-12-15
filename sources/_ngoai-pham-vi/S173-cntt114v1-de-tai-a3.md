<!-- source: S173 | 05-DE-TAI-DU-AN/A3/CNTT114V1_De-tai-A3.docx -->
# [S173] CNTT114V1_De-tai-A3.docx

Table of Contents

# NGÂN HÀNG ĐỀ TÀI A3 — ĐỒ ÁN CUỐI KỲ

**Học phần:** CNTT114V1 — Lập trình cho AI và Khoa học dữ liệu **Trọng số:** 50% điểm học phần · **CLO:** 3, 4, 5 **Giao đề:** tuần 11 · **Nộp bài:** trước buổi bảo vệ · **Bảo vệ:** tuần 15 **Phiên bản:** 2026

## 1. Mục tiêu

A3 kiểm tra năng lực **thực hiện trọn vẹn một dự án khoa học dữ liệu có tích hợp AI**: từ bài toán thực tế đến sản phẩm chạy được.

Tiêu chí quan trọng nhất không phải độ chính xác của mô hình, mà là sinh viên **hiểu và giải thích được mọi thứ mình làm**. Một mô hình hồi quy logistic đơn giản được đánh giá đúng chỉ số và diễn giải tốt đạt điểm cao hơn một mạng nơ-ron chép về mà không giải thích nổi.

## 2. Ba yêu cầu tối thiểu bắt buộc

Đồ án **không đạt** nếu thiếu bất kỳ yêu cầu nào dưới đây:

| # | Yêu cầu | Vì sao bắt buộc |
| --- | --- | --- |
| **1** | Quy trình khoa học dữ liệu hoàn chỉnh có **mô hình học máy được đánh giá bằng chỉ số phù hợp** | Đánh giá CLO 3 |
| **2** | **Gọi ít nhất một API bên ngoài** trong sản phẩm (API dữ liệu hoặc API mô hình ngôn ngữ lớn), có xử lý lỗi và khóa API lưu an toàn | Đánh giá CLO 5 |
| **3** | **Repo GitHub có lịch sử commit** phản ánh quá trình làm (tối thiểu 10 commit rải đều, không dồn một ngày) | Đánh giá CLO 4 và là bằng chứng tự làm |

**Thay đổi quan trọng so với khóa trước:** đề cương cũ ghi việc tích hợp API/MCP là *“khuyến khích”*, nghĩa là tùy chọn. Hệ quả: CLO 5 gần như không được đánh giá — sinh viên có thể đạt điểm A3 cao mà chưa từng gọi một API nào. Bản này biến yêu cầu 2 thành bắt buộc.

Xây dựng **MCP server** vẫn là phần **điểm cộng**, không bắt buộc.

## 3. Quy định chung

| Mục | Quy định |
| --- | --- |
| Hình thức | Cá nhân. Nhóm 2 người được chấp nhận nếu chọn đề tài ở tầng Nâng cao và nộp bảng phân công |
| Sản phẩm nộp | (1) **Repo GitHub** (mã nguồn, README.md có hướng dẫn chạy, requirements.txt, .gitignore) · (2) Báo cáo 10–15 trang · (3) Slide trình bày · (4) **Video demo 3–5 phút** phòng khi môi trường lỗi lúc bảo vệ |
| Bảo vệ | Trình bày 15 phút (có **demo chạy thật**) + phản biện 15 phút |
| Dữ liệu | Tối thiểu **3.000 dòng**. Được phép dùng dữ liệu công khai hoặc tự thu thập |
| Dùng AI | Được phép. Bắt buộc khai báo. **Phải giải thích được mọi dòng mã khi được hỏi** |

**Cấu trúc báo cáo bắt buộc:**

1. Bài toán và bối cảnh: ai dùng sản phẩm này, để làm gì
2. Dữ liệu: nguồn, quy mô, ý nghĩa các trường, vấn đề chất lượng
3. Tiền xử lý: các bước và lý do từng bước
4. Khám phá dữ liệu: biểu đồ và phát hiện chính
5. **Mô hình hóa:** thuật toán đã thử, cách chia dữ liệu, **thứ tự chuẩn hóa**, siêu tham số
6. **Đánh giá:** chỉ số phù hợp bài toán, so sánh với mô hình cơ sở, phân tích lỗi
7. **Tích hợp API:** API nào, dùng để làm gì, xử lý lỗi thế nào, khóa lưu ở đâu
8. Demo: ảnh chụp màn hình sản phẩm hoạt động
9. Giới hạn và hướng phát triển
10. Đạo đức và pháp lý: dữ liệu có thông tin cá nhân không, xử lý theo Luật 91/2025/QH15 thế nào
11. Công cụ hỗ trợ (kể cả AI) và tài liệu tham khảo

## 4. Ba tầng độ khó

| Tầng | Đặc điểm | Điểm trần |
| --- | --- | --- |
| **Cơ bản** | Một bài toán học máy, dữ liệu có sẵn tương đối sạch, API dùng ở mức đơn giản | 8,0 |
| **Tiêu chuẩn** | Dữ liệu cần xử lý đáng kể, so sánh nhiều mô hình, API tích hợp có ý nghĩa vào sản phẩm | 10,0 |
| **Nâng cao** | Tự thu thập dữ liệu, có giao diện người dùng, hoặc tích hợp LLM/MCP sâu | 10,0 (dễ đạt điểm mở rộng) |

# ĐỀ TÀI A3

## A3-01 · Dự đoán khách hàng rời bỏ dịch vụ

**Tầng:** Tiêu chuẩn · **CLO 3, 4, 5**

**Bối cảnh.** Nhà mạng mất khách với tỉ lệ cao. Bộ phận chăm sóc chỉ đủ nguồn lực gọi cho 500 khách mỗi tháng và cần biết nên gọi ai.

**Dữ liệu.** Telco Customer Churn (Kaggle) — 7.043 dòng, 21 cột.

**Yêu cầu.**

* Dữ liệu **mất cân bằng** (~26% rời bỏ) → không dùng Accuracy làm chỉ số chính, giải thích vì sao.
* So sánh tối thiểu 3 mô hình phân loại; lập bảng Accuracy / Precision / Recall / F1.
* **Xếp hạng khách hàng theo xác suất rời bỏ** và xuất danh sách 500 khách ưu tiên gọi.
* Phân tích lỗi: mô hình sai nhiều nhất ở nhóm khách hàng nào?
* **Tích hợp API:** dùng LLM API sinh **kịch bản gọi điện cá nhân hóa** cho từng nhóm khách hàng dựa trên đặc điểm của họ. Kiểm chứng: đọc 5 kịch bản sinh ra và đánh giá chất lượng.

## A3-02 · Phân tích cảm xúc bình luận sản phẩm

**Tầng:** Tiêu chuẩn · **CLO 3, 4, 5**

**Bối cảnh.** Nhà bán hàng muốn theo dõi phản hồi khách để cải thiện sản phẩm.

**Dữ liệu.** IMDB Reviews, hoặc bình luận tiếng Việt thu thập hợp pháp — tối thiểu 5.000 bình luận có nhãn.

**Yêu cầu.**

* Tiền xử lý văn bản: chữ thường, bỏ dấu câu, xử lý ký tự đặc biệt. Với tiếng Việt: xử lý teencode và ký tự lặp (quaaaa → qua).
* Trích đặc trưng bằng CountVectorizer hoặc TfidfVectorizer.
* So sánh **mô hình truyền thống** (Naive Bayes, Logistic Regression, SVM) — báo cáo Accuracy, Precision, Recall, F1.
* **Tích hợp API:** phân loại cùng tập kiểm thử đó bằng **LLM API**, so sánh độ chính xác và **chi phí** với mô hình truyền thống. Kết luận: nên dùng cách nào cho bài toán này và vì sao?
* Phân tích 10 bình luận cả hai cách đều phân loại sai — có điểm chung gì? (mỉa mai, phủ định, ngữ cảnh)

**Đây là đề tài có giá trị thực tiễn cao nhất trong ngân hàng** vì nó buộc sinh viên so sánh trực tiếp mô hình cổ điển với LLM, thay vì mặc định cho rằng LLM luôn tốt hơn.

## A3-03 · Hệ thống dự báo giá nhà có tra cứu thời gian thực

**Tầng:** Tiêu chuẩn · **CLO 3, 4, 5**

**Bối cảnh.** Sàn giao dịch muốn gợi ý khoảng giá tham khảo khi người bán đăng tin.

**Dữ liệu.** California Housing, Kaggle House Prices, hoặc tự thu thập từ trang rao vặt Việt Nam (tầng Nâng cao).

**Yêu cầu.**

* So sánh LinearRegression, Ridge, Lasso và RandomForestRegressor; báo cáo MAE, RMSE, R² **trên cả train và test**.
* **Diễn giải 5 hệ số quan trọng nhất** bằng câu tiếng Việt hoàn chỉnh.
* Vẽ biểu đồ phần dư; nếu có mẫu hình thì chỉ ra giả định nào bị vi phạm.
* **Tích hợp API:** gọi API địa lý (ví dụ Nominatim/OpenStreetMap, miễn phí) để chuyển địa chỉ thành tọa độ, tính khoảng cách tới trung tâm và **thêm khoảng cách này làm đặc trưng mới**. Báo cáo mô hình có cải thiện không.
* Xây một hàm du\_doan\_gia(dia\_chi, dien\_tich, so\_phong) gọi được từ dòng lệnh.

## A3-04 · Phân khúc khách hàng và gợi ý chiến lược

**Tầng:** Tiêu chuẩn · **CLO 3, 4, 5**

**Bối cảnh.** Doanh nghiệp bán lẻ muốn chia khách hàng thành nhóm để thiết kế chiến dịch marketing riêng.

**Dữ liệu.** Mall Customer Segmentation, hoặc Online Retail (cần tính RFM từ giao dịch thô — tầng Nâng cao).

**Yêu cầu.**

* Chạy K-Means **có và không chuẩn hóa**, so sánh kết quả để chứng minh vì sao chuẩn hóa là bắt buộc.
* Chọn k bằng Elbow và Silhouette **cùng lập luận nghiệp vụ**.
* So sánh với DBSCAN: thuật toán nào phù hợp hơn với dữ liệu này và vì sao?
* **Đặt tên và viết chân dung** cho từng cụm.
* **Tích hợp API:** dùng LLM API sinh **thông điệp marketing** cho từng cụm dựa trên chân dung. Yêu cầu đầu ra dạng JSON có cấu trúc để đưa vào DataFrame. Tự đánh giá: thông điệp có phù hợp với đặc điểm cụm không?

## A3-05 · Trợ lý hỏi đáp dựa trên tài liệu của trường

**Tầng:** Nâng cao · **CLO 3, 4, 5**

**Bối cảnh.** Sinh viên thường hỏi lặp lại các câu về tuyển sinh, học phí, chương trình đào tạo.

**Dữ liệu.** Bộ câu hỏi–trả lời tự xây dựng từ **thông tin công khai** trên website trường (tối thiểu 200 cặp), hoặc bộ dữ liệu hỏi đáp công khai.

**Yêu cầu.**

* Xây bộ truy xuất bằng TF-IDF và độ tương đồng cosin: nhận câu hỏi, trả về câu trả lời gần nhất.
* **Đánh giá định lượng:** tự tạo 50 câu hỏi kiểm thử diễn đạt khác với dữ liệu gốc, đo tỉ lệ trả lời đúng. Đây là phần nhiều nhóm bỏ qua và là chỗ phân biệt bài khá với bài giỏi.
* Xử lý ngưỡng tin cậy: khi độ tương đồng thấp, trả lời *“tôi không có thông tin này”* thay vì trả lời sai.
* **Tích hợp API:** dùng LLM API để **diễn đạt lại** câu trả lời truy xuất được cho tự nhiên hơn — nhưng **chỉ dựa trên nội dung đã truy xuất**, không để mô hình tự bịa. Chứng minh bằng cách hỏi một câu ngoài phạm vi dữ liệu và cho thấy hệ thống từ chối trả lời.
* Giao diện đơn giản bằng Streamlit hoặc Gradio.

**Điểm cộng:** đóng gói phần truy xuất thành **MCP server** để ứng dụng AI khác gọi được.

## A3-06 · Nhận dạng chữ số viết tay và ứng dụng

**Tầng:** Cơ bản đến Tiêu chuẩn · **CLO 3, 4, 5**

**Bối cảnh.** Bài toán kinh điển của thị giác máy tính, phù hợp để làm quen với dữ liệu ảnh.

**Dữ liệu.** **MNIST** (chữ số 0–9, có sẵn trong sklearn.datasets và keras.datasets).

**Yêu cầu.**

* Bắt đầu bằng mô hình **học máy cổ điển** (Logistic Regression, SVM, k-NN trên ảnh làm phẳng) — báo cáo Accuracy và ma trận nhầm lẫn 10×10.
* **Phân tích lỗi:** cặp chữ số nào bị nhầm nhiều nhất? Xem 10 ảnh bị phân loại sai và nhận xét.
* Chỉ khi đã hoàn thành phần trên mới được thử mạng nơ-ron; nếu thử, phải so sánh với mô hình cổ điển về cả độ chính xác và thời gian huấn luyện.
* Giao diện cho phép tải ảnh lên hoặc vẽ chữ số, trả về dự đoán.
* **Tích hợp API:** gọi một API nhận dạng ảnh có sẵn trên cùng bộ ảnh kiểm thử, so sánh độ chính xác với mô hình tự huấn luyện.

**Lưu ý về đề tài “nhận dạng ký tự tiếng Việt viết tay”** từng được giao ở khóa trước: hiện **không có bộ dữ liệu chuẩn công khai** cho ký tự tiếng Việt viết tay ở quy mô phù hợp với học phần này. Nếu sinh viên muốn theo hướng đó, phải chỉ rõ nguồn dữ liệu cụ thể **trước khi** đề tài được duyệt, hoặc thu hẹp về chữ số MNIST.

## A3-07 · Dự báo nhu cầu và tồn kho

**Tầng:** Tiêu chuẩn · **CLO 3, 4, 5**

**Bối cảnh.** Cửa hàng cần dự báo lượng bán tuần tới để đặt hàng, tránh vừa thiếu hàng vừa tồn kho.

**Dữ liệu.** Store Sales / Rossmann trên Kaggle, hoặc dữ liệu bán hàng công khai ≥ 3.000 dòng.

**Yêu cầu.**

* Tạo đặc trưng thời gian: thứ trong tuần, tháng, ngày lễ, độ trễ (lag), trung bình trượt.
* **Chia dữ liệu theo mốc thời gian, tuyệt đối không chia ngẫu nhiên** — giải thích rõ vì sao trong báo cáo.
* So sánh với **mô hình cơ sở** (dự báo bằng giá trị tuần trước). Mô hình phức tạp có thắng được mô hình cơ sở không? Nếu không, thành thật báo cáo điều đó.
* Đánh giá bằng MAE và RMSE; phân tích mô hình sai nhiều nhất ở giai đoạn nào.
* **Tích hợp API:** lấy dữ liệu thời tiết theo ngày qua API và thêm làm đặc trưng. Báo cáo mức cải thiện (nếu có).

## A3-08 · Phân tích và cảnh báo chất lượng không khí

**Tầng:** Nâng cao · **CLO 3, 4, 5**

**Bối cảnh.** Ứng dụng cảnh báo người dân khi chất lượng không khí xấu.

**Dữ liệu.** **Tự thu thập qua API** (Open-Meteo Air Quality, OpenAQ — miễn phí), tối thiểu 1 năm dữ liệu theo giờ.

**Yêu cầu.**

* Script thu thập dữ liệu tự động qua API, lưu tích lũy, **có xử lý lỗi và tránh gọi trùng**.
* Phân tích quy luật theo giờ, ngày trong tuần và mùa.
* Mô hình dự báo chỉ số AQI 24 giờ tới; chia dữ liệu theo thời gian.
* Hệ thống cảnh báo: khi dự báo vượt ngưỡng thì sinh thông điệp cảnh báo.
* **Tích hợp API:** dùng LLM API sinh **khuyến cáo sức khỏe phù hợp với từng mức AQI và từng nhóm đối tượng** (trẻ em, người cao tuổi, người tập thể thao ngoài trời).
* Giao diện hiển thị biểu đồ và cảnh báo.

## A3-09 · Đề tài tự chọn

**Tầng:** theo phê duyệt · **CLO 3, 4, 5**

Sinh viên tự đề xuất. **Phải được duyệt trước tuần 12.**

**Đề xuất gửi duyệt (2 trang) phải nêu:**

1. Bài toán, bối cảnh và người dùng sản phẩm
2. Nguồn dữ liệu — **link cụ thể và số dòng đã kiểm tra thật**, kèm phương án dự phòng
3. Bài toán học máy thuộc loại nào (hồi quy / phân loại / phân cụm) và chỉ số đánh giá dự kiến
4. **API sẽ tích hợp và tích hợp để làm gì** — phải có ý nghĩa với sản phẩm, không phải gọi cho có
5. Kế hoạch theo tuần từ tuần 12 đến tuần 15
6. Ba rủi ro lớn nhất và phương án dự phòng

**Bị từ chối nếu:** dữ liệu chưa xác định được; không có thành phần học máy; phần API chỉ mang tính hình thức; phụ thuộc API trả phí hoặc đã đóng; hoặc trùng với đề tài A2 của chính sinh viên đó.

## 4bis. Lưu ý về đề tài liên quan tới dữ liệu khuôn mặt và cảm xúc

Khóa 2025-2026 có một đề tài **nhận diện khuôn mặt và theo dõi cảm xúc sinh viên trong lớp học trực tuyến**. Đề tài này **không được đưa vào ngân hàng bản 2026** vì ba lý do:

1. **Pháp lý.** Dữ liệu khuôn mặt là **dữ liệu sinh trắc học** — thuộc nhóm dữ liệu cá nhân nhạy cảm theo Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15, yêu cầu mức bảo vệ và cơ sở pháp lý cao hơn hẳn dữ liệu thông thường. Một đồ án sinh viên thu thập hình ảnh khuôn mặt bạn học qua webcam khó đáp ứng được các yêu cầu này.
2. **Đạo đức.** Việc suy đoán “mức độ tập trung” từ biểu cảm khuôn mặt là một tuyên bố khoa học yếu — biểu cảm không ánh xạ tin cậy sang trạng thái nhận thức. Xây hệ thống giám sát dựa trên suy luận không đáng tin và áp dụng lên người học là vấn đề thật, không phải chi tiết kỹ thuật.
3. **Phạm vi.** Bài toán này vượt quá nội dung học phần (cần mô hình thị giác máy tính sâu, không nằm trong 15 buổi).

Nếu sinh viên vẫn muốn theo hướng phân tích ảnh, hãy chọn **A3-06** (MNIST) hoặc đề xuất một bài toán trên **dữ liệu ảnh công khai không chứa người**.

## 5. Rubric chấm A3

| Tiêu chí | Trọng số | Mức Giỏi (8,5–10) | Mức Khá (6,5–8,4) | Mức Đạt (5,0–6,4) | Chưa đạt (<5,0) |
| --- | --- | --- | --- | --- | --- |
| **1. Xử lý dữ liệu và EDA** | 15% | Khảo sát đầy đủ, xử lý mọi vấn đề chất lượng có biện luận, EDA phát hiện được điều không hiển nhiên | Xử lý đúng các vấn đề chính, EDA đủ dùng | Làm sạch cơ bản, EDA sơ sài | Dùng dữ liệu thô hoặc xử lý sai làm hỏng dữ liệu |
| **2. Mô hình hóa** | 25% | So sánh nhiều mô hình, **chia dữ liệu và chuẩn hóa đúng thứ tự**, có tinh chỉnh siêu tham số, so với mô hình cơ sở | ≥2 mô hình, quy trình đúng | 1 mô hình, quy trình chấp nhận được | **Rò rỉ dữ liệu** (chuẩn hóa trước khi chia, dùng biến tương lai) hoặc mô hình không chạy |
| **3. Đánh giá và phân tích lỗi** | 20% | Chỉ số phù hợp bài toán, giải thích được vì sao chọn chỉ số đó, **phân tích mô hình sai ở đâu và vì sao** | Chỉ số đúng, có nhận xét | Có báo cáo chỉ số nhưng chưa phân tích | Dùng Accuracy cho dữ liệu mất cân bằng mà không nhận ra |
| **4. Tích hợp API** | 20% | API tích hợp có ý nghĩa thật với sản phẩm; xử lý lỗi đầy đủ (timeout, 429, phản hồi sai); **khóa lưu trong .env đã gitignore**; có kiểm chứng kết quả API | API hoạt động, có xử lý lỗi cơ bản, khóa an toàn | API gọi được nhưng không xử lý lỗi hoặc tích hợp hình thức | **Không có API** (không đạt yêu cầu tối thiểu), hoặc khóa API lộ trong repo |
| **5. Mã nguồn và Git** | 10% | Mã có cấu trúc, tách hàm/module, README hướng dẫn chạy được, ≥10 commit rải đều | Mã sạch, repo đầy đủ | Mã chạy được nhưng lộn xộn, ít commit | Không có repo, hoặc dồn toàn bộ vào 1 commit cuối |
| **6. Bảo vệ và phản biện** | 10% | Demo chạy thật; **giải thích được mọi dòng mã**; trả lời tốt câu hỏi phản biện | Demo chạy, trả lời được phần lớn câu hỏi | Demo có vấn đề nhưng giải thích được | Không giải thích được mã của mình |

**Điểm trừ:**

| Vi phạm | Trừ |
| --- | --- |
| Không khai báo việc sử dụng công cụ AI | Toàn bộ bài = 0 |
| **Khóa API lộ trong repo GitHub** | −2,0 và phải thu hồi khóa ngay |
| Không giải thích được mã trong bài của mình | −4,0 |
| Sao chép mã nguồn không dẫn nguồn | Toàn bộ bài = 0 |
| Thiếu một trong ba yêu cầu tối thiểu | Không đạt (< 4,0) |
| Repo chỉ có 1–2 commit dồn vào ngày nộp | −1,5 |
| Nộp trễ | −10%/ngày |

**Điểm cộng (tối đa +1,0, không vượt quá 10):** xây dựng **MCP server** cho dữ liệu của đồ án; có giao diện người dùng hoàn chỉnh; viết kiểm thử tự động cho các hàm chính; triển khai được sản phẩm lên môi trường công khai.

## 6. Bộ câu hỏi phản biện chuẩn

Giảng viên chọn 4–5 câu. Câu nhóm “mã nguồn” là bắt buộc.

**Về mã nguồn** *(quan trọng nhất — lọc bài không tự làm)*

1. *(chỉ vào một đoạn mã cụ thể)* Đoạn này làm gì? Nếu xóa đi thì chương trình sai ở đâu?
2. Vì sao em chọn tham số này giá trị này? Đã thử giá trị khác chưa, kết quả ra sao?
3. Repo của em có bao nhiêu commit? Cho xem lịch sử commit.

**Về dữ liệu và mô hình**

1. Dữ liệu có bao nhiêu dòng, bao nhiêu giá trị thiếu, em xử lý thế nào và mất bao nhiêu dữ liệu?
2. Em chia train/test ở bước nào? Chuẩn hóa trước hay sau khi chia? **Vì sao thứ tự đó quan trọng?**
3. Vì sao chọn chỉ số đánh giá này? Nếu dữ liệu mất cân bằng thì chỉ số đó còn đáng tin không?
4. Mô hình của em sai nhiều nhất ở nhóm dữ liệu nào? Em có biết vì sao không?
5. Kết quả của em so với mô hình cơ sở đơn giản nhất thì hơn bao nhiêu?

**Về tích hợp API**

1. Em gọi API nào và để làm gì? Nếu bỏ phần API đi thì sản phẩm còn dùng được không?
2. Nếu API trả về lỗi 429 hoặc mất mạng giữa chừng, chương trình xử lý thế nào? Cho xem đoạn mã đó.
3. Khóa API của em lưu ở đâu? **Cho xem .gitignore và cho xem repo trên GitHub.**
4. Một lượt chạy gọi API bao nhiêu lần? Nếu mỗi lần tốn 500 đồng thì chi phí là bao nhiêu?
5. *(nếu dùng LLM API)* Làm sao em biết kết quả LLM trả về là đúng? Em đã kiểm chứng thế nào?

**Về pháp lý và tổng hợp**

1. Dữ liệu của em có chứa thông tin cá nhân không? Nếu có, xử lý thế nào theo Luật 91/2025/QH15?
2. Nếu làm lại từ đầu, em thay đổi điều gì trước tiên? Vì sao?

## 7. Lịch trình

| Tuần | Mốc |
| --- | --- |
| 11 | Giao đề, phát rubric và bộ câu hỏi phản biện |
| 12 | Nộp đề cương đồ án 1 trang: đề tài, dữ liệu (có link, đã kiểm tra), bài toán ML, **API dự kiến tích hợp** |
| 13 | Kiểm tra tiến độ: dữ liệu đã nạp và làm sạch xong chưa; repo đã có ít nhất 5 commit chưa |
| 14 | Kiểm tra tiến độ: mô hình đã chạy chưa, phần API đã gọi được chưa; tư vấn kỹ thuật |
| 15 | **Nộp bài và bảo vệ** |

Hai mốc kiểm tra tiến độ tuần 13 và 14 là bắt buộc. Kinh nghiệm cho thấy sinh viên chưa gọi được API trước tuần 14 thường bỏ luôn phần đó — và như vậy là không đạt yêu cầu tối thiểu.