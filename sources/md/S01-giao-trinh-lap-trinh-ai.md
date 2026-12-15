<!-- source: S01 | Giao_Trinh_Lap_trinh_AI.docx -->
# [S01] Giao_Trinh_Lap_trinh_AI.docx

**CHƯƠNG TRÌNH ĐÀO TẠO & PHÁT TRIỂN NĂNG LỰC TRÍ TUỆ NHÂN TẠO**

**GIÁO TRÌNH: LÀM CHỦ AI
TỪ CƠ BẢN ĐẾN NÂNG CAO**

Hệ thống hóa theo Lộ trình 4 giai đoạn: Từ Nền tảng Khoa học Dữ liệu & Machine Learning đến Kiến trúc LLM, Fine-tuning, AI Agents và Triển khai Production trong Doanh nghiệp.

|  |  |  |  |
| --- | --- | --- | --- |
| **Chương** | **Giai đoạn lộ trình** | **Trọng tâm kiến thức** | **Năng lực đầu ra** |
| **Chương 1** | Giai đoạn 1: Beginner Nền tảng AI & ML | Toán học, Python, Xử lý dữ liệu (EDA, Feature Engineering), Thuật toán ML & Tối ưu mô hình. | Hiểu bản chất thuật toán, tự xây dựng quy trình ML end-to-end và gỡ lỗi mô hình. |
| **Chương 2** | Giai đoạn 2: Foundation Deep Learning & GenAI | Mạng nơ-ron (CNN, RNN, Diffusion), Kiến trúc Transformer, LLM & Prompt Engineering. | Giải mã cách LLM vận hành, làm chủ Prompt Chaining và nghiên cứu có kiểm chứng. |
| **Chương 3** | Giai đoạn 3: Technical Lập trình & Tinh chỉnh LLM | Hàm generate(), Decoding Strategies, Kiểm soát tham số, Fine-tuning (LoRA/QLoRA) & Local LLM. | Kiểm soát chất lượng sinh văn bản, tinh chỉnh mô hình chuyên ngành và vận hành offline. |
| **Chương 4** | Giai đoạn 4: Application RAG, Agents & Production | Kiến trúc RAG, AI Agents & LAM, Guardrails, Evals, LLMOps (FastAPI/Docker) & Quản trị AI. | Xây dựng, đóng gói và vận hành hệ thống Trợ lý AI doanh nghiệp an toàn, chịu tải cao. |

|  |
| --- |
| **Cấu trúc chuẩn mỗi chương trong giáo trình:**  **1. Hệ thống Lý thuyết cốt lõi:** Chia thành các Module chuyên đề đi từ nguyên lý bản chất đến kỹ thuật triển khai.  **2. Hệ thống Câu hỏi Ôn tập:** Bao gồm câu hỏi trắc nghiệm (kèm đáp án chuẩn xác) và câu hỏi tự luận phân tích tình huống.  **3. Bài Thực hành & Thang điểm chấm:** Đề bài thực chiến cuối mỗi chương đi kèm bảng tiêu chí đánh giá (Rubric) thang điểm 10. |

|  |
| --- |
| **CHƯƠNG 1**  **NỀN TẢNG KHOA HỌC DỮ LIỆU & MACHINE LEARNING**  *Cấp độ: Cơ bản (Beginner) — Xây dựng tư duy thuật toán, toán học và kỹ năng xử lý dữ liệu* |

# **Module 1.1: Bức tranh toàn cảnh về Trí tuệ nhân tạo**

* **Khái niệm & Bản chất lập trình AI:** Lập trình AI là quá trình xây dựng các hệ thống máy tính có khả năng mô phỏng trí thông minh con người (nhận diện hình ảnh, giọng nói, xử lý ngôn ngữ tự nhiên, tự học và dự đoán) dựa trên dữ liệu lớn và thuật toán, thay vì thực thi các quy tắc logic cố định (rule-based) được lập trình sẵn từng bước như phần mềm truyền thống.
* **Lịch sử phát triển & Phân loại:** Trí tuệ nhân tạo trải qua nhiều giai đoạn thăng trầm từ các hệ chuyên gia sơ khai đến kỷ nguyên Học sâu và AI tạo sinh (Generative AI). Trong thực tế hiện nay, phần lớn ứng dụng thuộc nhóm AI hẹp (Narrow AI) — được tối ưu để giải quyết xuất sắc một nhóm nhiệm vụ cụ thể.
* **Hệ sinh thái công nghệ lõi (AI – ML – DL – Big Data – IoT):**
* **AI (Trí tuệ nhân tạo):** Lĩnh vực bao trùm hướng tới việc tạo ra máy móc thông minh.
* **Machine Learning (ML – Học máy):** Nhánh cốt lõi của AI cho phép máy tự tìm ra quy luật từ dữ liệu mà không cần lập trình chi tiết từng quy tắc.
* **Deep Learning (DL – Học sâu):** Kỹ thuật nâng cao của ML sử dụng mạng nơ-ron nhân tạo nhiều lớp để xử lý dữ liệu phi cấu trúc phức tạp.
* **Big Data & IoT (AIoT):** Big Data cung cấp nguồn dữ liệu khổng lồ và đa dạng để huấn luyện mô hình đạt độ chính xác cao; IoT tạo mạng lưới cảm biến thu thập dữ liệu thời gian thực để AI phân tích và ra quyết định tự động.
* **Ứng dụng thực tiễn đa lĩnh vực:** Triển khai sâu rộng trong y tế (chẩn đoán hình ảnh, hỗ trợ phát hiện bệnh), tài chính – ngân hàng (phát hiện gian lận, chấm điểm tín dụng), giáo dục (cá nhân hóa lộ trình học, gia sư số 24/7, chấm bài tự động), sản xuất (AI camera kiểm soát lỗi sản phẩm, dự báo tồn kho) và đời sống hằng ngày (Face ID, hệ thống gợi ý thương mại điện tử).

# **Module 1.2: Nền tảng Toán học, Lập trình Python & Xử lý dữ liệu**

* **Toán học — Xương sống của mọi thuật toán AI:**
* **Đại số tuyến tính:** Xử lý vector, ma trận và phép biến đổi không gian để biểu diễn dữ liệu và trọng số mô hình.
* **Xác suất thống kê:** Tính toán phân phối xác suất dự đoán, kiểm định giả thuyết và đánh giá độ tin cậy của mô hình.
* **Giải tích:** Cơ sở của đạo hàm, gradient và các thuật toán tối ưu hóa tiêu biểu như hạ gradient (Gradient Descent).
* **Lập trình Python & Hệ sinh thái thư viện dữ liệu:** Thành thạo cấu trúc dữ liệu, vòng lặp, hàm, lập trình hướng đối tượng (OOP), xử lý tệp và ngoại lệ (exception). Sử dụng thuần thục NumPy (tính toán mảng đa chiều hiệu năng cao), Pandas (thao tác dữ liệu bảng DataFrame) và Matplotlib / Seaborn (trực quan hóa dữ liệu).
* **Quy trình xử lý dữ liệu (Data Pipeline):**
* **Làm sạch dữ liệu (Data Cleaning):** Xử lý giá trị khuyết (missing values), loại bỏ hoặc điều chỉnh điểm ngoại lai (outliers) và chuẩn hóa thang đo dữ liệu (normalization / standardization).
* **Phân tích dữ liệu khám phá (EDA):** Khảo sát phân phối biến, tương quan giữa các thuộc tính và rút trích insight qua biểu đồ trực quan.
* **Kỹ thuật tạo đặc trưng (Feature Engineering):** Biến đổi dữ liệu thô thành các đặc trưng đầu vào giàu thông tin, giúp cải thiện trực tiếp chất lượng học của mô hình.

# **Module 1.3: Học máy (Machine Learning) & Chiến lược tối ưu hệ thống**

* **Các nhóm thuật toán Học máy cốt lõi:**
* **Học có giám sát (Supervised Learning):** Huấn luyện trên dữ liệu đã gán nhãn, bao gồm bài toán hồi quy (Linear Regression) và bài toán phân loại (Logistic Regression, Support Vector Machine – SVM, Decision Tree).
* **Học không giám sát (Unsupervised Learning):** Tự khám phá cấu trúc ẩn trong dữ liệu chưa gán nhãn, gồm phân cụm dữ liệu (Clustering) và giảm chiều dữ liệu (Principal Component Analysis – PCA).
* **Đánh giá, kiểm định & chẩn đoán mô hình:**
* **Cân bằng độ phức tạp mô hình:** Nhận diện hiện tượng quá khớp (Overfitting), thiếu khớp (Underfitting) và áp dụng kỹ thuật điều chuẩn (Regularization) để tăng khả năng tổng quát hóa.
* **Kiểm định & Thước đo:** Áp dụng kiểm định chéo (Cross-validation) và lựa chọn đúng hệ thống chỉ số đánh giá gồm Accuracy, Precision, Recall và F1-score.
* **Tư duy xây dựng hệ thống ML thực chiến:** Thiết lập chiến lược phân chia tập train/dev/test hợp lý, thực hiện phân tích lỗi (Error Analysis) có hệ thống để biết chính xác nên bổ sung dữ liệu hay điều chỉnh kiến trúc mô hình.

## **Câu hỏi ôn tập Chương 1**

**Phần A: Câu hỏi Trắc nghiệm**

**Câu 1. Điểm khác biệt cốt lõi giữa lập trình truyền thống và lập trình AI/Machine Learning là gì?**

A. Lập trình AI không cần sử dụng ngôn ngữ lập trình bậc cao.

B. Lập trình truyền thống thực thi theo quy tắc cứng được viết sẵn, còn ML tự tìm ra quy luật từ dữ liệu.

C. Lập trình truyền thống xử lý Big Data tốt hơn Machine Learning.

D. Machine Learning chỉ hoạt động khi có kết nối cảm biến IoT.

**Câu 2. Trong toán học cho AI, kiến thức nào đóng vai trò nền tảng trực tiếp cho thuật toán tối ưu hóa Gradient Descent?**

A. Hình học không gian

B. Giải tích

C. Lý thuyết đồ thị

D. Số học tổ hợp

**Câu 3. Thuật toán nào sau đây thuộc nhóm Học không giám sát (Unsupervised Learning)?**

A. Linear Regression

B. Logistic Regression

C. Support Vector Machine (SVM)

D. Principal Component Analysis (PCA)

**Câu 4. Thư viện Python nào được dùng chuyên biệt để thao tác dữ liệu dạng bảng (DataFrame) trong giai đoạn tiền xử lý?**

A. Seaborn

B. Pandas

C. FastAPI

D. PyTorch

**Đáp án trắc nghiệm Chương 1:** 1-B | 2-B | 3-D | 4-B

**Phần B: Câu hỏi Tự luận**

* **Câu 1:** Phân tích mối quan hệ tương hỗ giữa AI, Machine Learning, Deep Learning, Big Data và IoT trong hệ sinh thái công nghệ hiện đại. Lấy một ví dụ thực tế trong sản xuất hoặc đời sống để minh họa sự kết hợp này.
* **Câu 2:** Giải thích bản chất hiện tượng Overfitting và Underfitting. Trình bày quy trình các bước bạn sẽ thực hiện để chẩn đoán và khắc phục khi một mô hình phân loại đạt độ chính xác 99% trên tập huấn luyện (train) nhưng chỉ đạt 62% trên tập kiểm thử (test).

## **Bài thực hành Chương 1 & Tiêu chí chấm điểm**

|  |
| --- |
| **Đề bài Thực hành Chương 1: Xây dựng Quy trình Machine Learning End-to-End**  **Yêu cầu nhiệm vụ:** Lựa chọn một tập dữ liệu bảng thực tế (ví dụ: dự đoán giá bất động sản hoặc dự đoán khách hàng rời bỏ dịch vụ – Churn Prediction). Học viên thực hiện đầy đủ các bước: làm sạch dữ liệu (xử lý giá trị khuyết, ngoại lai), phân tích EDA trực quan, tạo mới ít nhất 2 đặc trưng (Feature Engineering), huấn luyện và so sánh hiệu năng giữa ít nhất 2 thuật toán (ví dụ: Logistic Regression và Decision Tree) bằng Cross-validation.  **Sản phẩm nộp:** Tệp Jupyter Notebook (.ipynb) chạy thông suốt từ đầu đến cuối kèm báo cáo phân tích lỗi (Error Analysis) ngắn gọn ở cuối notebook. |

|  |  |  |
| --- | --- | --- |
| **Tiêu chí đánh giá** | **Mô tả yêu cầu đạt chuẩn** | **Điểm tối đa** |
| **1. Tiền xử lý & EDA** | Xử lý triệt để dữ liệu khuyết/ngoại lai; chuẩn hóa thang đo hợp lý; biểu đồ trực quan rõ ràng và rút ra được nhận định có giá trị từ dữ liệu. | **3.0 điểm** |
| **2. Feature Engineering** | Tạo được ít nhất 2 đặc trưng mới có cơ sở logic nghiệp vụ và chứng minh được mức độ cải thiện hiệu năng mô hình trước và sau khi thêm đặc trưng. | **2.0 điểm** |
| **3. Huấn luyện & Đánh giá** | Áp dụng đúng chia tập dữ liệu, Cross-validation; chọn đúng chỉ số đo lường (RMSE/MAE hoặc Precision/Recall/F1) và lý giải được hiện tượng Overfitting/Underfitting. | **3.0 điểm** |
| **4. Mã nguồn & Phân tích lỗi** | Code Python sạch, tuân thủ cấu trúc hàm/OOP cơ bản, có chú thích rõ ràng và hoàn thành báo cáo Error Analysis cuối bài. | **2.0 điểm** |

|  |
| --- |
| **CHƯƠNG 2**  **KIẾN TRÚC DEEP LEARNING & NỀN TẢNG AI TẠO SINH**  *Cấp độ: Trung cấp 1 (Foundation) — Giải mã Mạng nơ-ron, Transformer, LLM & Nghệ thuật Prompt Engineering* |

# **Module 2.1: Mạng nơ-ron & Học sâu (Deep Learning)**

* **Nguyên lý Mạng nơ-ron nhân tạo (Neural Networks):** Cấu trúc nút tính toán (Perceptron), vai trò của các hàm kích hoạt phi tuyến (ReLU, Sigmoid, Softmax), cơ chế lan truyền xuôi (Forward Propagation) và thuật toán lan truyền ngược (Backpropagation) kết hợp Gradient Descent để cập nhật trọng số mạng.
* **Các kiến trúc Học sâu chuyên biệt:**
* **CNN (Convolutional Neural Networks):** Sử dụng các lớp tích chập và gộp (Pooling) để trích xuất đặc trưng không gian, chuyên biệt cho thị giác máy tính và nhận diện hình ảnh.
* **RNN / LSTM:** Xử lý dữ liệu chuỗi thời gian và văn bản tuần tự thông qua trạng thái nhớ ẩn.
* **GAN & Diffusion Models:** Nền tảng cốt lõi của AI tạo sinh hình ảnh và video (như Midjourney, Stable Diffusion, Sora) thông qua cơ chế đối nghịch hoặc khử nhiễu lặp.
* **Hệ sinh thái Framework thực hành:** Làm quen với cấu trúc dữ liệu Tensor, tính toán tăng tốc trên GPU và cơ chế tính đạo hàm tự động (Autograd) trong PyTorch và TensorFlow.

# **Module 2.2: Giải mã Mô hình Ngôn ngữ Lớn (LLM Foundation)**

* **Kiến trúc Transformer & Cơ chế Chú ý:** Bước ngoặt thay thế xử lý tuần tự bằng cơ chế tự chú ý (Self-Attention Mechanism), cho phép mô hình tính toán mức độ liên quan giữa mọi từ trong văn bản đồng thời và nắm bắt ngữ cảnh dài hạn.
* **Quy trình xử lý ngôn ngữ tự nhiên (NLP Pipeline):**
* **Tokenization:** Phân tách văn bản thô thành các đơn vị token (từ hoặc từ phụ – subwords) để ánh xạ sang chỉ số từ vựng.
* **Word Embeddings:** Biểu diễn mỗi token dưới dạng vector nhiều chiều mang thông tin ngữ nghĩa trong không gian vector.
* **Hai giai đoạn huấn luyện LLM:** Pre-training (học quy luật ngôn ngữ và tri thức tổng quát trên hàng tỷ văn bản) và Fine-tuning / Alignment (tinh chỉnh mô hình tuân theo chỉ dẫn và giá trị an toàn).
* **Bức tranh mô hình LLM hiện đại:** Phân tích và so sánh nhóm mô hình tiên phong đóng (Frontier Models như GPT, Gemini, Claude) với nhóm mô hình mã nguồn mở chi phí tối ưu (như DeepSeek R1, Qwen, Llama) trên các hệ quy chiếu chuẩn (MMLU về tri thức tổng hợp, HumanEval về lập trình).

# **Module 2.3: Kỹ thuật Prompt Engineering & Khai thác công cụ AI**

* **Cấu trúc một Prompt chuẩn mực:** Thiết kế câu lệnh gồm 4 thành phần cốt lõi: Mục tiêu (Goal) – Ngữ cảnh & Vai trò (Context/Role) – Dữ liệu đầu vào (Input Data) – Định dạng đầu ra (Structured Output như JSON, Markdown, bảng). Nguyên tắc thực hành tốt: bắt đầu đơn giản, chỉ định ràng buộc rõ ràng và ưu tiên câu lệnh khẳng định/tích cực thay vì phủ định.
* **Các mẫu thiết kế tư duy (Generative AI Design Patterns):**
* **Few-shot Prompting:** Cung cấp một vài cặp ví dụ đầu vào – đầu ra mẫu để định hướng chuẩn xác phong cách và logic phản hồi của AI.
* **Chain-of-Thought (CoT) & Tree of Thoughts (ToT):** Yêu cầu mô hình phân rã và trình bày từng bước suy luận trung gian hoặc đánh giá nhiều nhánh giải pháp trước khi chốt kết quả.
* **ReAct (Reason + Act):** Kết hợp khả năng lập luận logic với hành động truy xuất thông tin bên ngoài.
* **Xâu chuỗi tác vụ (Prompt Chaining):** Kết nối đầu ra của prompt bước trước làm đầu vào cho prompt bước sau kèm vòng lặp phản hồi kiểm tra chất lượng (feedback loop).
* **Phương pháp học tập & nghiên cứu chủ động với AI:** Khai thác NotebookLM như một trợ lý nghiên cứu bám sát nguồn tài liệu gốc (grounded sources) để tóm tắt, tạo sơ đồ tư duy (Mind Map), Audio Overview và hệ thống câu hỏi ôn tập; đồng thời duy trì kỷ luật đối chiếu chéo để tránh phụ thuộc thụ động.

## **Câu hỏi ôn tập Chương 2**

**Phần A: Câu hỏi Trắc nghiệm**

**Câu 1. Kiến trúc nào đóng vai trò là nền tảng cốt lõi cho sự ra đời của dòng mô hình GPT và các LLM hiện đại?**

A. Convolutional Neural Network (CNN)

B. Transformer (với cơ chế Attention)

C. K-Means Clustering

D. Random Forest

**Câu 2. Trong quy trình hoạt động của LLM, bước chuyển đổi văn bản thô thành các đơn vị nhỏ (từ hoặc cụm ký tự) để mô hình xử lý được gọi là gì?**

A. Fine-tuning

B. Tokenization

C. Backpropagation

D. Normalization

**Câu 3. Kỹ thuật prompting nào yêu cầu mô hình trình bày từng bước suy luận logic trung gian trước khi đưa ra đáp án cuối cùng?**

A. Zero-shot Prompting

B. Chain-of-Thought (CoT)

C. Negative Prompting

D. Text Splitting

**Câu 4. Lợi thế lớn nhất của công cụ NotebookLM so với việc hỏi đáp thông thường trên chatbot tổng quát là gì?**

A. Tự động huấn luyện lại trọng số mô hình từ đầu.

B. Trả lời bám sát hoàn toàn vào các nguồn tài liệu người dùng tải lên (grounded), giúp giảm thiểu ảo giác thông tin.

C. Chạy hoàn toàn không cần kết nối Internet.

D. Chỉ hỗ trợ định dạng tệp âm thanh.

**Đáp án trắc nghiệm Chương 2:** 1-B | 2-B | 3-B | 4-B

**Phần B: Câu hỏi Tự luận**

* **Câu 1:** Trình bày sự khác biệt về nguyên lý hoạt động và phạm vi ứng dụng giữa 3 kiến trúc Deep Learning: CNN, Transformer và Diffusion Models.
* **Câu 2:** Phân tích lý do việc kết hợp kỹ thuật Structured Output (JSON) và Chain-of-Thought lại đặc biệt quan trọng khi tích hợp LLM vào các quy trình tự động hóa dữ liệu của doanh nghiệp.

## **Bài thực hành Chương 2 & Tiêu chí chấm điểm**

|  |
| --- |
| **Đề bài Thực hành Chương 2: Xây dựng Mạng CNN & Thiết kế Chuỗi Prompt Trích xuất Dữ liệu**  **Phần 1 (Deep Learning):** Sử dụng PyTorch hoặc TensorFlow xây dựng một mạng CNN cơ bản để phân loại ảnh trên bộ dữ liệu chuẩn (CIFAR-10 hoặc Fashion-MNIST), vẽ biểu đồ hàm mất mát (loss) và độ chính xác (accuracy) qua các epoch.  **Phần 2 (Prompt Chaining & Grounded Research):** Nạp ít nhất 3 tài liệu báo cáo chuyên ngành vào NotebookLM để tổng hợp luận điểm chính. Sau đó, thiết kế một chuỗi gồm 3 prompt liên tiếp (Prompt Chain) áp dụng Role-playing, Few-shot và CoT để bóc tách thông tin từ bản tổng hợp sang định dạng JSON chuẩn. |

|  |  |  |
| --- | --- | --- |
| **Tiêu chí đánh giá** | **Mô tả yêu cầu đạt chuẩn** | **Điểm tối đa** |
| **1. Xây dựng mô hình CNN** | Thiết kế đúng kiến trúc các lớp tích chập (Conv2D), Pooling, Fully Connected; huấn luyện hội tụ và đạt độ chính xác tối thiểu 75% trên tập kiểm thử. | **4.0 điểm** |
| **2. Thiết kế Prompt Chain** | Mỗi prompt có đủ 4 thành phần chuẩn (Mục tiêu – Ngữ cảnh – Dữ liệu – Định dạng); áp dụng đúng kỹ thuật Few-shot và CoT giúp cải thiện rõ rệt chất lượng lập luận. | **3.5 điểm** |
| **3. Chuẩn xác dữ liệu & JSON** | Đầu ra JSON hợp lệ 100% (parse được bằng code Python không lỗi cú pháp), nội dung trích xuất trung thực tuyệt đối với nguồn tài liệu gốc. | **2.5 điểm** |

|  |
| --- |
| **CHƯƠNG 3**  **LẬP TRÌNH, TINH CHỈNH & KIỂM SOÁT MÔ HÌNH LLM**  *Cấp độ: Trung cấp 2 (Technical) — Làm chủ cơ chế sinh văn bản, Fine-tuning (LoRA/QLoRA) & Vận hành Local* |

# **Module 3.1: Kiểm soát quá trình sinh văn bản (Text Generation Mechanics)**

* **Làm việc trực tiếp với thư viện Hugging Face Transformers:** Hiểu cơ chế vận hành bên trong của API generate() khi mô hình tính toán phân phối xác suất (logits) trên toàn bộ từ điển và lựa chọn token kế tiếp theo vòng lặp tự hồi quy (autoregressive).
* **Các chiến lược giải mã (Decoding Strategies):**
* **Greedy Search:** Luôn chọn token có xác suất cao nhất tại mỗi bước. Ưu điểm là tốc độ nhanh và nhất quán, nhưng dễ rơi vào vòng lặp từ ngữ và thiếu sự tự nhiên.
* **Beam Search:** Duy trì đồng thời k chuỗi ứng viên (beams) tiềm năng nhất để tối ưu xác suất tổng thể của toàn bộ câu; rất hiệu quả cho bài toán dịch máy và tóm tắt văn bản.
* **Sampling (Lấy mẫu ngẫu nhiên):** Chọn token dựa trên phân phối xác suất được điều chỉnh, tạo ra sự đa dạng và sáng tạo cho hội thoại và sáng tác nội dung.
* **Tinh chỉnh siêu tham số & Khắc phục lỗi kỹ thuật (Pitfalls):**
* **Kiểm soát phân phối:** Điều chỉnh Temperature (làm sắc nét hoặc làm phẳng phân phối xác suất), Top-k (giới hạn k token đứng đầu) và Top-p / Nucleus Sampling (chọn nhóm token nhỏ nhất có tổng xác suất tích lũy đạt ngưỡng p).
* **Xử lý lỗi thực tế khi lập trình:** Khắc phục hiện tượng lặp văn bản vô tận bằng repetition\_penalty; kiểm soát độ dài và điểm dừng bằng max\_new\_tokens và EOS token; xử lý đúng hướng đệm chuỗi (left-padding vs right-padding) khi chạy suy luận theo lô (batch inference).

# **Module 3.2: Tinh chỉnh mô hình chuyên biệt (Fine-tuning) & Vận hành Local**

* **Mô hình ngôn ngữ chuyên biệt theo ngành (DSLM – Domain-Specific Language Models):** Phân tích bài toán thực tế khi doanh nghiệp cần mô hình thấu hiểu sâu sắc thuật ngữ và quy trình đặc thù (tài chính, y tế, pháp lý), đồng thời tối ưu chi phí inference và bảo mật dữ liệu nội bộ.
* **Kỹ thuật tinh chỉnh tiết kiệm tài nguyên (PEFT):**
* **LoRA (Low-Rank Adaptation):** Đóng băng toàn bộ trọng số gốc của mô hình lớn và chỉ huấn luyện các cặp ma trận phân rã hạng thấp bổ sung, giảm hàng trăm lần số tham số cần cập nhật.
* **QLoRA:** Kết hợp lượng tử hóa mô hình gốc xuống độ chính xác 4-bit với kỹ thuật LoRA, cho phép fine-tune các mô hình hàng tỷ tham số trên GPU tiêu chuẩn.
* **Quy trình chuẩn bị dữ liệu huấn luyện:** Thiết kế tập dữ liệu chỉ dẫn (Instruction Dataset) chất lượng cao và cân bằng bài toán Hiệu năng – Chi phí – Độ phức tạp.
* **Triển khai & Thử nghiệm mô hình cục bộ (Local LLM):** Sử dụng công cụ LM Studio để tải, quản lý các phiên bản mô hình lượng tử hóa (định dạng GGUF) và chạy trực tiếp offline trên máy cá nhân; đo lường thực tế mức tiêu thụ VRAM/RAM và tốc độ sinh từ (tokens/second).

## **Câu hỏi ôn tập Chương 3**

**Phần A: Câu hỏi Trắc nghiệm**

**Câu 1. Chiến lược giải mã (decoding strategy) nào luôn chọn token có xác suất cao nhất tại mỗi bước sinh từ?**

A. Beam Search

B. Greedy Search

C. Top-p Sampling

D. Contrastive Search

**Câu 2. Khi tăng tham số temperature của mô hình LLM lên cao (ví dụ từ 0.1 lên 1.2), hành vi sinh văn bản sẽ thay đổi như thế nào?**

A. Câu trả lời trở nên nhất quán, an toàn và lặp lại nhiều hơn.

B. Phân phối xác suất được làm phẳng, giúp câu trả lời đa dạng, sáng tạo hơn nhưng cũng dễ sinh thông tin sai lệch hơn.

C. Tốc độ suy luận (inference) tăng gấp đôi.

D. Mô hình tự động chuyển sang chế độ Beam Search.

**Câu 3. Kỹ thuật nào cho phép fine-tune các mô hình LLM lớn bằng cách lượng tử hóa trọng số gốc và chỉ huấn luyện các ma trận hạng thấp bổ sung, giúp tiết kiệm đáng kể bộ nhớ GPU?**

A. Full Fine-tuning

B. QLoRA

C. Word2Vec

D. Grid Search

**Câu 4. Đâu là hạn chế lớn nhất khi vận hành LLM cục bộ (Local LLM) thông qua LM Studio?**

A. Bắt buộc phải trả phí API theo từng token.

B. Dữ liệu bị gửi ra máy chủ bên ngoài gây mất an toàn thông tin.

C. Bị giới hạn bởi cấu hình phần cứng (RAM/VRAM/GPU) của máy cá nhân.

D. Không thể thử nghiệm các prompt khác nhau.

**Đáp án trắc nghiệm Chương 3:** 1-B | 2-B | 3-B | 4-C

**Phần B: Câu hỏi Tự luận**

* **Câu 1:** So sánh ưu, nhược điểm và bối cảnh áp dụng thực tế của 3 chiến lược giải mã: Greedy Search, Beam Search và Sampling (kết hợp Top-k / Top-p).
* **Câu 2:** Một tổ chức tài chính muốn xây dựng trợ lý phân tích báo cáo nội bộ với yêu cầu bảo mật dữ liệu tuyệt đối và nắm vững thuật ngữ chuyên ngành. Hãy phân tích sự đánh đổi (trade-off) giữa việc gọi API mô hình thương mại bên ngoài với việc fine-tune một mô hình mã nguồn mở (bằng LoRA/QLoRA) và triển khai trên hạ tầng nội bộ.

## **Bài thực hành Chương 3 & Tiêu chí chấm điểm**

|  |
| --- |
| **Đề bài Thực hành Chương 3: Thực nghiệm Decoding Strategies & Fine-tuning LoRA**  **Phần 1 (Kiểm soát sinh văn bản):** Viết script Python sử dụng thư viện transformers và hàm generate() trên một mô hình mã nguồn mở (ví dụ: Qwen hoặc Llama bản nhỏ). Thực nghiệm sinh văn bản cùng một prompt với 3 cấu hình khác nhau (Greedy, Beam Search, Sampling với temperature=0.8, top\_p=0.9), đồng thời xử lý lỗi lặp từ bằng repetition\_penalty.  **Phần 2 (Fine-tuning & Local LLM):** Chuẩn bị một tập dữ liệu hỏi-đáp chuyên ngành nhỏ (100–200 mẫu) và thực hiện fine-tune mô hình bằng kỹ thuật LoRA/QLoRA. Song song, cài đặt LM Studio để chạy một mô hình local và đo lường tốc độ sinh token trên máy cá nhân. |

|  |  |  |
| --- | --- | --- |
| **Tiêu chí đánh giá** | **Mô tả yêu cầu đạt chuẩn** | **Điểm tối đa** |
| **1. Thực nghiệm Decoding** | Chạy thành công hàm generate() với cả 3 chiến lược; lập bảng so sánh định tính kết quả đầu ra và giải thích rõ tác động của từng siêu tham số. | **3.5 điểm** |
| **2. Fine-tuning LoRA/QLoRA** | Định dạng dữ liệu huấn luyện chuẩn xác; cấu hình đúng tham số LoRA (r, lora\_alpha, target\_modules); loss giảm ổn định và mô hình cải thiện rõ rệt khả năng trả lời chuyên ngành. | **4.0 điểm** |
| **3. Đánh giá Local LLM** | Vận hành thành công mô hình trên LM Studio, ghi nhận đầy đủ thông số phần cứng, mức chiếm dụng VRAM/RAM và tốc độ sinh từ (tokens/s) thực tế. | **2.5 điểm** |

|  |
| --- |
| **CHƯƠNG 4**  **PHÁT TRIỂN ỨNG DỤNG, AI AGENTS & TRIỂN KHAI DOANH NGHIỆP**  *Cấp độ: Nâng cao (Application) — Thiết kế RAG, AI Agents tự chủ, LLMOps Production & Quản trị AI* |

# **Module 4.1: Kiến trúc RAG (Retrieval-Augmented Generation)**

* **Giải quyết bài toán tri thức nội bộ doanh nghiệp:** Khắc phục triệt để hiện tượng ảo giác (hallucination) và giới hạn tri thức tĩnh của mô hình nền tảng bằng cách kết nối trực tiếp LLM với kho dữ liệu động của tổ chức (PDF, tài liệu nội bộ, cơ sở dữ liệu).
* **Quy trình xây dựng hệ thống RAG chuẩn với LangChain:**
* **Document Loaders & Text Splitting:** Trích xuất nội dung từ đa định dạng tệp và chia nhỏ văn bản (chunking) với kích thước (chunk size) và độ chồng lấp (chunk overlap) tối ưu để bảo toàn ngữ cảnh.
* **Embeddings & Vector Stores:** Chuyển đổi các đoạn văn bản thành vector ngữ nghĩa và lưu trữ vào cơ sở dữ liệu vector chuyên dụng phục vụ tìm kiếm tốc độ cao.
* **Retrieval & Chat Memory:** Truy xuất các đoạn ngữ cảnh liên quan nhất ghép vào prompt kèm cơ chế lưu trữ lịch sử hội thoại nhiều lượt (Chat Memory).
* **Tích hợp AI Đa phương thức (Multimodal AI):** Khai thác API hệ sinh thái Google Gemini để xử lý và suy luận đồng thời trên dữ liệu văn bản, hình ảnh, âm thanh và video trong cùng một luồng ứng dụng.

# **Module 4.2: Xây dựng Hệ thống Tác tử Tự chủ (AI Agents & LAM)**

* **Từ Chatbot thụ động đến AI Agent & LAM (Large Action Models):** Phân biệt rõ chatbot hỏi-đáp đơn thuần với AI Agent — hệ thống có năng lực tự lập kế hoạch (Planning), phân rã mục tiêu phức tạp thành các bước nhỏ và chủ động gọi công cụ bên ngoài (Tool Use / Function Calling) để thực thi hành động thực tế.
* **Kiến trúc thiết kế & điều phối hệ thống Agent:**
* **Orchestration (Điều phối đa tác tử):** Tổ chức mạng lưới nhiều Agent chuyên môn hóa (nghiên cứu, phân tích, kiểm duyệt) phối hợp giải quyết quy trình nghiệp vụ liên phòng ban.
* **Handoff (Chuyển giao nhiệm vụ):** Thiết lập cơ chế chuyển tiếp mượt mà giữa các Agent chuyên biệt hoặc chuyển giao sang nhân viên hỗ trợ trực tiếp khi độ tin cậy (confidence) xuống thấp.
* **Guardrails (Rào chắn an toàn):** Xây dựng các lớp kiểm soát đầu vào và đầu ra nhằm ngăn chặn hành vi sai lệch, chống rò rỉ dữ liệu nhạy cảm và phòng vệ trước tấn công tiêm nhiễm lệnh (prompt injection).

# **Module 4.3: MLOps, LLMOps & Triển khai Production**

* **Phân định vai trò trong dự án AI thực tế:**
* **AI Developer:** Tập trung vào tính năng thông minh của mô hình: lựa chọn/tinh chỉnh LLM, tối ưu prompt, cải thiện khả năng hiểu ngữ cảnh và chất lượng phản hồi.
* **AI Engineer:** Tập trung vào kiến trúc hệ thống toàn diện: kết nối dữ liệu lõi (CRM, ERP, Core Banking), bảo mật dữ liệu, giới hạn lưu lượng (rate limiting) và đảm bảo hệ thống chịu tải cao điểm.
* **Quy trình đóng gói & Đưa sản phẩm lên môi trường Production:**
* **Kiến trúc dịch vụ & Hạ tầng:** Xây dựng RESTful API hiệu năng cao với FastAPI hoặc Flask; container hóa toàn bộ ứng dụng bằng Docker và triển khai trên nền tảng đám mây (AWS, GCP, Azure).
* **Đánh giá tự động (Evals) & Giám sát (Monitoring):** Xây dựng bộ kiểm thử đánh giá tự động trước khi phát hành (Start with evals); giám sát liên tục độ trễ (latency), tỷ lệ lỗi, chi phí token và chất lượng phản hồi thực tế.
* **Thiết kế UX cho sản phẩm AI:** Tối ưu trải nghiệm tương tác người dùng thông qua cơ chế phản hồi luồng (streaming), hiển thị trích dẫn nguồn minh bạch và xử lý trạng thái chờ.

# **Module 4.4: Quản trị AI, Đạo đức & Chiến lược Doanh nghiệp AI-Native**

* **Nhận diện rủi ro & Đạo đức AI:** Kiểm soát thiên kiến thuật toán (bias) bắt nguồn từ dữ liệu huấn luyện; bảo vệ quyền riêng tư và ẩn danh hóa dữ liệu cá nhân; chủ động phòng chống rủi ro từ công nghệ giả mạo sâu (deepfake) và vấn đề bản quyền sở hữu trí tuệ.
* **Quản trị AI có trách nhiệm (AI Safety & Governance):** Thiết lập khung tiêu chuẩn minh bạch, khả năng kiểm toán và tuân thủ hành lang pháp lý trong các ngành có mức độ nhạy cảm cao như tài chính – ngân hàng, y tế và giáo dục.
* **Chiến lược xây dựng Tổ chức AI-Native:** Chuyển dịch từ việc chỉ gắn thêm công cụ AI rời rạc sang tái thiết kế quy trình vận hành (redesign workflow) lấy AI làm trung tâm; trao quyền sử dụng AI trực tiếp cho chuyên gia nghiệp vụ và thiết lập mục tiêu tự động hóa rõ ràng để tối ưu tỷ suất hoàn vốn (ROI).

## **Câu hỏi ôn tập Chương 4**

**Phần A: Câu hỏi Trắc nghiệm**

**Câu 1. Thành phần nào trong kiến trúc RAG chịu trách nhiệm lưu trữ các vector biểu diễn đoạn văn bản và hỗ trợ tìm kiếm theo độ tương đồng ngữ nghĩa?**

A. Document Loader

B. Vector Store

C. Text Splitter

D. Chat Memory

**Câu 2. Trong kiến trúc xây dựng AI Agent, khái niệm "Guardrails" dùng để chỉ cơ chế nào?**

A. Tự động chia nhỏ tài liệu PDF thành các đoạn văn bản ngắn.

B. Các lớp rào chắn kiểm soát an toàn nhằm ngăn chặn hành vi sai lệch, rủi ro bảo mật và đảm bảo Agent hoạt động trong phạm vi cho phép.

C. Tăng tốc độ tải mô hình trên GPU.

D. Kết nối trực tiếp cảm biến IoT với cơ sở dữ liệu.

**Câu 3. Trong một dự án triển khai chatbot ngân hàng, đâu là nhiệm vụ trọng tâm của AI Engineer (phân biệt với AI Developer)?**

A. Chỉ viết prompt mẫu cho bộ phận marketing.

B. Thiết kế hạ tầng hệ thống, kết nối CRM/core banking, bảo mật dữ liệu nhạy cảm và đảm bảo chịu tải trong giờ cao điểm.

C. Chỉ tập trung nghiên cứu toán học lý thuyết trên giấy.

D. Nhập liệu thủ công toàn bộ câu hỏi của khách hàng.

**Câu 4. Đặc điểm cốt lõi của một doanh nghiệp theo mô hình "AI-Native Organization" là gì?**

A. Chỉ mua tài khoản chatbot cho nhân viên dùng tự phát.

B. Tái thiết kế toàn bộ quy trình vận hành (redesign workflow) để tận dụng tối đa sức mạnh tự động hóa của AI ngay từ đầu.

C. Loại bỏ hoàn toàn yếu tố con người khỏi mọi quyết định kinh doanh.

D. Chỉ sử dụng các mô hình AI ra đời trước năm 2020.

**Đáp án trắc nghiệm Chương 4:** 1-B | 2-B | 3-B | 4-B

**Phần B: Câu hỏi Tự luận**

* **Câu 1:** Phân tích chi tiết luồng xử lý dữ liệu từ lúc nạp một tệp tài liệu PDF nội bộ cho đến khi hệ thống RAG trả về câu trả lời có trích dẫn nguồn cho người dùng. Giải thích tại sao kích thước chia đoạn (chunk size) và độ chồng lấp (chunk overlap) lại ảnh hưởng trực tiếp đến chất lượng truy xuất.
* **Câu 2:** Vận dụng các nguyên tắc triển khai AI trong doanh nghiệp, hãy đề xuất một lộ trình 4 bước để một doanh nghiệp chuyển đổi một quy trình chăm sóc khách hàng truyền thống sang mô hình vận hành ứng dụng AI Agent an toàn, có kiểm soát rủi ro và đo lường được hiệu quả.

## **Bài thực hành Chương 4 (Đồ án Tốt nghiệp) & Tiêu chí chấm điểm**

|  |
| --- |
| **Đề bài Đồ án Tốt nghiệp: Xây dựng Hệ thống Trợ lý AI Doanh nghiệp (Enterprise AI Agent + RAG)**  **1. Kiến trúc RAG tri thức nội bộ:** Sử dụng LangChain (hoặc Google Gemini API) nạp bộ tài liệu quy định/sản phẩm nội bộ (PDF/Docs), lưu trữ vào Vector Store và trả lời câu hỏi kèm trích dẫn nguồn chính xác.  **2. Nâng cấp AI Agent & Tool Use:** Trang bị cho hệ thống khả năng tự lập kế hoạch và gọi ít nhất 2 công cụ (Tools) thực tế (ví dụ: tra cứu trạng thái đơn hàng từ cơ sở dữ liệu giả lập và tạo phiếu hỗ trợ / gửi email tự động).  **3. An toàn hệ thống (Guardrails & Handoff):** Tích hợp lớp kiểm soát chặn các câu hỏi ngoài phạm vi hoặc yêu cầu lộ dữ liệu nhạy cảm; thiết lập cơ chế chuyển giao sang nhân viên hỗ trợ khi độ tin cậy thấp.  **4. Đóng gói Production & Evals:** Đóng gói backend bằng FastAPI và Docker, kèm theo một bộ kiểm thử đánh giá tự động (Evals) gồm ít nhất 20 câu hỏi mẫu đo lường độ chính xác và độ trễ phản hồi. |

|  |  |  |
| --- | --- | --- |
| **Tiêu chí đánh giá** | **Mô tả yêu cầu đạt chuẩn** | **Điểm tối đa** |
| **1. Kiến trúc RAG & Độ chính xác** | Pipeline xử lý dữ liệu mượt mà; trả lời chuẩn xác từ tài liệu nội bộ, có trích dẫn nguồn và từ chối bịa đặt khi câu hỏi nằm ngoài phạm vi tri thức. | **3.0 điểm** |
| **2. AI Agent & Tool Use** | Agent tự phân tích được ý định người dùng, lập kế hoạch đa bước và gọi đúng công cụ (Function Calling) để hoàn thành chuỗi tác vụ thực tế. | **2.5 điểm** |
| **3. Guardrails & Bộ test Evals** | Chặn thành công các kịch bản tiêm nhiễm lệnh / rò rỉ dữ liệu nhạy cảm; có báo cáo kết quả chạy bộ kiểm thử tự động 20 câu hỏi (tỷ lệ đúng, latency). | **2.5 điểm** |
| **4. Đóng gói Production & UX** | Đóng gói Docker chạy ổn định chỉ với một lệnh khởi chạy; tổ chức mã nguồn chuẩn kỹ thuật phần mềm và giao diện tương tác trực quan. | **2.0 điểm** |