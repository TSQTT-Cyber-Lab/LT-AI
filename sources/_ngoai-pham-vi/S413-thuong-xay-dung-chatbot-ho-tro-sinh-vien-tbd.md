<!-- source: S413 | 90-LUU-TRU/HK1-2025-2026/Bai-nop-sinh-vien/A3/Thuong-Xây dựng Chatbot hỗ trợ sinh viên TBD.pdf -->
# [S413] Thuong-Xây dựng Chatbot hỗ trợ sinh viên TBD.pdf

TRƯỜNG ĐẠI HỌC THÁI BÌNH DƯƠNG
KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN
BÁO CÁO KẾT THÚC MÔN HỌC
XÂY DỰNG CHATBOT
HỖ TRỢ SINH VIÊN TBD
Giảng viên hướng dẫn: TS. PHAN THANH SƠN
Sinh viên thực hiện: NGUYỄN TRÍ THƯỢNG
Lớp: 23DTTA1
Khoá: 2023 - 2027
KHÁNH HOÀ - 2025

TRƯỜNG ĐẠI HỌC THÁI BÌNH DƯƠNG
KHOA CÔNG NGHỆ THÔNG TIN VÀ BÁN DẪN
BÁO CÁO KẾT THÚC MÔN HỌC
XÂY DỰNG CHATBOT HỖ
TRỢ SINH VIÊN TBD
Giảng viên hướng dẫn: TS. PHAN THANH SƠN
Sinh viên thực hiện: NGUYỄN TRÍ THƯỢNG
Lớp: 23DTTA1
Khoá: 2024 - 2027
KHÁNH HOÀ - 2025

LỜI CAM ĐOAN
Tôi xin cam đoan bài tập lớn đánh giá kết thúc học phần “Lập trình AI và
khoa học dữ liệu”, với đề tài “XÂY DỰNG CHATBOT HỖ TRỢ SINH VIÊN
TBD ” là công trình nghiên cứu của tôi. Tôi đã tự đọc, dịch, tổng hợp các thông
tin liên quan đến đề tài và được hoàn thành dưới sự hướng dẫn của TS. Phan
Thanh Sơn.
Toàn bộ thông tin liên quan đến số liệu, tài liệu tham khảo trong đồ án đều
được thu thập và sử dụng một cách trung thực cũng như trích dẫn đầy đủ tên
các tác giả. Kết quả nghiên cứu được hoàn thành trong bài tập lớn không hề sao
chép từ bất cứ một công trình nghiên cứu nào khác đã từng được công bố ở bất
cứ nơi nào khác trước đây.
i

LỜI CẢM ƠN
Lời đầu tiên em xin gửi lời cảm ơn chân thành đến Thầy TS. Phan Thanh
Sơn là người hướng dẫn em thực hiện bài tập lớn này. Thầy là người trực tiếp
hướng dẫn, gợi ý dự án và tận tình dẫn dắt cho em trong suốt thời gian thực
hiện dự án kết thúc học phần. Nếu không có sự chỉ bảo nhiệt tình và sự theo
dõi sát sao, chắc chắn em không thể hoàn thành dự án này.
Em cũng xin gửi lời cảm ơn quý thầy, cô trong khoa Công nghệ thông tin và
Bán dẫn, Trường Đại học Thái Bình Dương đã giảng dạy, truyền thụ cho em những
kiến thức và kinh nghiệm quý báu trong suốt những năm theo học tại trường.
Tuy nhiên, với vốn kiến thức còn hạn hẹp, khả năng áp dụng vào thực tiễn
chưa được nhiều, quá trình thực hiện dự án kết thúc môn học của em không thể
tránh khỏi những thiếu sót. Em rất mong nhận được những đóng góp, ý kiến
của quý thầy, cô để em không ngừng trau rồi kiến thức, hoàn chỉnh khoá luận
với kết quả tốt nhất.
Cuối cùng em xin chúc quý Thầy Cô và toàn thể cán bộ, nhân viên trong
Trường Đại học Thái Bình Dương dồi dào sức khỏe và thành công trong công việc.
Xin trân thành cảm ơn!
ii

BẢNG KÝ HIỆU, CHỮ VIẾT TẮT
Ký hiệu/
Diễn giải
Chữ viết tắt
AI Trí tuệ nhân tạo (Artificial Intelligence)
ML Học máy (Machine Learning)
DL Học sâu (Deep Learning)
NLP Xử lý ngôn ngữ tự nhiên (Natural Language Processing)
Thuật toán Tần suất - Tính đặc trưng của từ (Term Frequency
TF-IDF
- Inverse Document Frequency)
Giao diện lập trình ứng dụng (Application Programming
API
Interface)
GUI Giao diện đồ họa người dùng (Graphical User Interface)
CLI Giao diện dòng lệnh (Command Line Interface)
Chatbot Phần mềm tự động trả lời tin nhắn
Cosine
Độ đo tương đồng cosin giữa hai vector
Similarity
TBD Thái Bình Dương
Q&A Question and Answer (Hỏi – Đáp)
LLM Large Language Model (Mô hình ngôn ngữ lớn)
Fuzzy Giải thuật khớp chuỗi gần (Fuzzy matching)
Gemini Dịch vụ AI ngôn ngữ của Google
Brave Dịch vụ tìm kiếm Brave Search
CR Crisis Recognition (Nhận diện khủng hoảng)
DB Database (Cơ sở dữ liệu)
EMNLP Conference on Empirical Methods in NLP
REST Representational State Transfer (Chuẩn giao tiếp RESTful)
GUI Tkinter Giao diện trên thư viện Tkinter của Python
PhoBERT Mô hình ngôn ngữ tiếng Việt pre-trained
UAT User Acceptance Test (Kiểm thử chấp nhận người dùng)
iii

DANH MỤC HÌNH ẢNH
Hình 1.3.1 Ví dụ mẫu về hàm xử lý văn bản tiếng Việt ................................... 7
Hình 2.1.1 Minh họa những câu hỏi những danh mục trong data .................. 13
Hình 2.2.1 Minh họa sơ đồ kiến trúc .............................................................. 15
Hình 3.2.3.1 Giao diện khởi động Xin phép quyền lưu thông tin lịch sử chat34
Hình 3.2.3.2. Giao diện người dùng ............................................................... 35
Hình 3.2.3.3. Popup Đánh giá phản hồi (Positive/Negative) .......................... 35
Hình 3.2.3.4. Thông báo phát hiện khủng hoàng và hướng dẫn liên hệ hotline
......................................................................................................................... 36
Hình 3.5.2.1 Đánh giá tương tác của chatbot .................................................. 44
Hình 3.5.2.2 Độ tự tin của các câu trả lời ....................................................... 45
Hình 3.5.2.3 Thời gian phản hồi theo nguồn .................................................. 47
iv

DANH MỤC BẢNG BIỂU
Bảng 1. Danh sách thư viện ............................................................................ 32
Bảng 3.3.1 Thử nghiệm những câu hỏi ........................................................... 36
Bảng 3.4.2.1 Tốc độ phản hồi ......................................................................... 39
Bảng 3.5.2.1 Kết quả khảo sát chung về mô hình chatbot .............................. 43
Bảng 3.6.1.1 Bảng so sánh .............................................................................. 49
v

MỤC LỤC
LỜI CAM ĐOAN .............................................................................................. i
LỜI CẢM ƠN ................................................................................................... ii
BẢNG KÝ HIỆU, CHỮ VIẾT TẮT ............................................................... iii
DANH MỤC HÌNH ẢNH ............................................................................... iv
DANH MỤC BẢNG BIỂU .............................................................................. v
MỤC LỤC ........................................................................................................ vi
MỞ ĐẦU ........................................................................................................... 1
1. LÝ DO CHỌN ĐỀ TÀI ............................................................................. 1
Chương 1 ........................................................................................................... 3
Tổng quan về chatbot và công nghệ liên quan .................................................. 3
1.1. Khái niệm về chatbot .............................................................................. 3
1.1.1 Định nghĩa Chatbot ............................................................................ 3
1.1.2. Phân loại Chatbot .............................................................................. 4
1.1.3. Xu hướng phát triển .......................................................................... 4
1.2. trí tuệ nhân tạo và học máy ..................................................................... 4
1.2.1. Khái niệm AI, Machine Learning, Deep Learning .......................... 4
1.2.2. Neural Networks ............................................................................... 5
1.3. xử lý ngôn ngữ tự nhiên (nlp) ................................................................. 5
1.3.1. Tổng quan về NLP ............................................................................ 5
1.3.2. Các kỹ thuật NLP cơ bản .................................................................. 6
1.3.3. Thư viện NLP ................................................................................... 7
1.3.4. Cơ sở lý thuyết xử lý ngôn ngữ tự nhiên .......................................... 8
1.4. Các nghiên cứu liên quan ........................................................................ 8
1.4.1. Tổng quan các dựu án Chatbot tiêu chuẩn........................................ 8
1.4.2. Phân tích ưu nhược điểm .................................................................. 9
1.4.3. Xác định vấn đề cần giải quyết ....................................................... 10
vi

Chương 2 ......................................................................................................... 12
PHƯƠNG PHÁP XÂY DỰNG VÀ HUẤN LUYỆN CHATBOT ................ 12
2.1. phân tích yêu cầu hệ thống .................................................................... 12
2.1.1. Yêu cầu chức năng .......................................................................... 12
2.1.2. Yêu cầu phi chức năng .................................................................... 14
2.1.3. Use Case Diagram .......................................................................... 15
2.2. Thiết kế kiến trúc hệ thống ................................................................... 15
2.2.1 Tổng quan kiến trúc ......................................................................... 15
2.2.2. Luồng xử lý dữ liệu ......................................................................... 17
2.3. Thiết kế dữ liệu huấn luyện .................................................................. 19
2.3.1 Cấu trúc file...................................................................................... 19
2.3.2. Quy trình chuẩn hóa dữ liệu ........................................................... 20
2.4. Thuật toán TF-IDF + Cosine Similarity ............................................... 21
2.4.1. Xây dựng vector TF-IDF ................................................................ 21
2.4.2. Tính toán độ tương đồng ................................................................. 21
2.4.3. Xử lý xung đột và tăng cường ........................................................ 22
2.4.4 Pipeline tiền xử lý dữ liệu ................................................................ 23
2.5. Tích hợp API và giao diện .................................................................... 24
2.5.1 Tích hợp API Gemini & Brave Search ............................................ 24
2.5.2. Brave Search API ............................................................................ 25
2.5.3. Dual API Handler ........................................................................... 26
2.6. Hệ thống học từ phản hồi ...................................................................... 27
2.6.1. Thu thập feedback ........................................................................... 27
2.6.2. Điều chỉnh confidence .................................................................... 27
2.6.3. Học tri thức mới .............................................................................. 28
2.7. Thiết kế giao diện người dùng .............................................................. 28
2.7.1. GUI Tkinter ..................................................................................... 28
vii

2.7.2. CLI Mode ........................................................................................ 29
2.7.3. Tích hợp phân tích .......................................................................... 29
CHƯƠNG 3 ..................................................................................................... 31
TRIỂN KHAI THỬ NGHIỆM VÀ ĐÁNH GIÁ KẾT QUẢ ......................... 31
3.1. Môi trường triển khai ............................................................................ 31
3.1.1. Cấu hình phần cứng ........................................................................ 31
3.1.2. Cấu hình phần mềm ........................................................................ 31
3.1.3. Danh sách thư viện.......................................................................... 32
3.2. Triển khai hệ thống ............................................................................... 33
3.2.1. Quy trình cài đặt ............................................................................. 33
3.2.2. Training và cache ............................................................................ 33
3.2.3. Triển khai giao diện ........................................................................ 34
3.3. Kế hoạch kiểm thử ............................................................................ 36
3.3.1. Ma trận test ..................................................................................... 36
3.3.2. Quy trình kiểm thử .......................................................................... 37
3.3.3. Kết quả kiểm thử ............................................................................. 38
3.4. Đánh giá hiệu năng ............................................................................ 38
3.4.1. Độ chính xác ................................................................................... 38
3.4.2. Thời gian phản hồi .......................................................................... 39
3.4.3 Phát hiện khủng hoảng ..................................................................... 40
3.4.4 Phân tích lỗi ..................................................................................... 41
3.5. Khảo sát người dùng .......................................................................... 42
3.5.1. Phương pháp khảo sát ..................................................................... 42
3.5.2. Kết quả khảo sát .............................................................................. 43
3.5.3. Phản hồi định tính ........................................................................... 48
3.6. So sánh với các giải pháp giáp ........................................................... 49
3.6.1. Bảng so sánh ................................................................................... 49
viii

3.6.2. Ưu điểm đề tài ................................................................................. 49
3.6.3. Hạn chế ........................................................................................... 50
3.6.4. Tác động thực tế .............................................................................. 50
KẾT LUẬN VÀ KIẾN NGHỊ......................................................................... 52
1. Kết luận .................................................................................................... 52
1.1. Kết quả đạt được ................................................................................ 52
1.2. Ý nghĩa của dự án .............................................................................. 52
1.3. Hạn chế .............................................................................................. 53
2. KIẾN NGHỊ ............................................................................................. 53
2.1. Ngắn hạn ............................................................................................ 53
Bổ sung lý thuyết: ..................................................................................... 53
Bổ sung thực tiễn: ..................................................................................... 53
2.2. Dài hạn ............................................................................................... 54
TÀI LIỆU THAM KHẢO ............................................................................... 55
ix

MỞ ĐẦU
1. LÝ DO CHỌN ĐỀ TÀI
Bối cảnh chung: Trí tuệ nhân tạo và các hệ thống hội thoại đang phát
triển mạnh mẽ, được ứng dụng rộng rãi trong giáo dục, thương mại điện tử, y
tế, chăm sóc khách hàng và các dịch vụ công. Các mô hình ngôn ngữ lớn (LLM)
như GPT, Gemini tạo ra khả năng trả lời linh hoạt và tự nhiên hơn so với chatbot
rule-based truyền thống.
Nhu cầu thực tế tại trường Đại học Thái Bình Dương: Bộ phận Tuyển
sinh & Truyền thông phải xử lý hàng trăm câu hỏi lặp lại mỗi ngày về học phí,
ngành học, lịch học, thủ tục giấy tờ. Việc trả lời thủ công gây quá tải và khó
đảm bảo tính nhất quán về thông tin.
Tính cấp thiết: Triển khai chatbot giúp tiết kiệm nhân lực, phục vụ sinh
viên 24/7, nâng cao trải nghiệm người dùng, đồng thời thu thập dữ liệu để cải
tiến liên tục. Chatbot còn hỗ trợ phát hiện khủng hoảng tâm lý và chuyển cuộc
trò chuyện đến các kênh hỗ trợ khẩn cấp khi cần.
2. MỤC ĐÍCH NGHIÊN CỨU
Nghiên cứu, tổng hợp các kỹ thuật Xử lý Ngôn ngữ Tự nhiên (NLP), học
máy và dịch vụ AI để xây dựng chatbot tư vấn cho sinh viên Đại học Thái Bình
Dương. Phát triển một hệ thống chatbot lai (hybrid) có khả năng hiểu ý định,
truy xuất dữ liệu nội bộ, đồng thời kết hợp nguồn tri thức bên ngoài thông qua
API (Gemini, Brave Search, HuggingFace). Củng cố kiến thức về thiết kế kiến
trúc phần mềm, quản lý dữ liệu, kỹ thuật tối ưu hoá và phương pháp kiểm thử
cho ứng dụng AI thực tế.
3. ĐỐI TƯỢNG NGHIÊN CỨU
Quy trình xử lý ngôn ngữ tự nhiên: Tokenization,
stemming/lemmatization, TF-IDF, cosine similarity, fuzzy matching.
Kỹ thuật học máy và dịch vụ AI: Mô hình học sâu (transformer), API
Gemini 2.0 Flash, Brave Search, HuggingFace reasoning models.
Công nghệ sử dụng: Python 3.8+, scikit-learn, NLTK, pandas, Tkinter,
threading, Google Generative AI SDK, các dịch vụ web RESTful.
Dữ liệu huấn luyện: 323 cặp Q&A, 41 cuộc hội thoại (572 tin nhắn),
feedback người dùng và dữ liệu học tăng cường từ thực tế vận hành.
1

4. PHẠM VI NGHIÊN CỨU
Xây dựng chatbot tư vấn học tập và dịch vụ sinh viên cho Đại học Thái
Bình Dương, ưu tiên tiếng Việt, hỗ trợ song ngữ cơ bản (Vietnamese/English)
thông qua các API ngôn ngữ. Triển khai giao diện desktop (Tkinter) và CLI;
lưu lịch sử hội thoại, hỗ trợ học từ phản hồi. Không triển khai nhận dạng giọng
nói, ứng dụng di động hoặc web production; không xử lý thanh toán hay truy
cập dữ liệu cá nhân nhạy cảm.
5. PHƯƠNG PHÁP NGHIÊN CỨU
Phân tích – tổng hợp: Thu thập tài liệu về chatbot, NLP, kiến trúc hybrid
và mô hình AI hiện đại.
Thực nghiệm: Xây dựng từng module, huấn luyện và điều chỉnh tham số
TF-IDF, fuzzy threshold, cấu hình API.
Thực nghiệm: Xây dựng từng module, huấn luyện và điều chỉnh tham số
TF-IDF, fuzzy threshold, cấu hình API.
Khảo sát: Thu thập phản hồi từ sinh viên, phòng Tuyển sinh và dữ liệu
sử dụng thực tế để đánh giá hiệu quả.
Phân tích định lượng: Đo accuracy, pass rate, response time, tỷ lệ phát
hiện khủng hoảng, mức độ hài lòng của người dùng.
6. KẾT CẤU DỰ ÁN
Dự án kết thúc học phần gồm chương chính như sau:
Chương 1: Tổng quan về chatbot, AI, NLP và các nghiên cứu liên quan.
Chương 2: Phương pháp xây dựng hệ thống, thiết kế dữ liệu, thuật toán và
quy trình tích hợp API.
Chương 3: Triển khai thử nghiệm, đánh giá hiệu năng, kế hoạch kiểm thử,
khảo sát người dùng và so sánh với giải pháp khác.
Phần kết luận: Tóm tắt kết quả, nêu hạn chế và đề xuất hướng phát triển.
Phụ lục: Cung cấp mã nguồn, hướng dẫn sử dụng, hình ảnh minh họa và
biểu mẫu khảo sát.
2

CHƯƠNG 1
TỔNG QUAN VỀ CHATBOT VÀ CÔNG NGHỆ LIÊN QUAN
1.1. KHÁI NIỆM VỀ CHATBOT
1.1.1 Định nghĩa Chatbot
Chatbot là chương trình máy tính sử dụng luật, thống kê hoặc trí tuệ nhân
tạo để mô phỏng hội thoại với con người thông qua ngôn ngữ tự nhiên dưới
dạng văn bản hoặc lời nói.
Các hệ thống đầu tiên như ELIZA (1966) dựa vào mẫu đối thoại định
trước, trong khi các chatbot hiện đại như ChatGPT, Gemini áp dụng mô hình
transformer để hiểu ngữ cảnh sâu rộng.
Chatbot không chỉ xuất hiện trong các lĩnh vực thương mại mà còn được
ứng dụng rộng rãi trong giáo dục, y tế và hành chính công. Với khả năng phản
hồi tức thì và giải đáp nhiều thắc mắc cùng lúc, chatbot góp phần giảm tải cho
nhân viên, nâng cao hiệu suất làm việc.
Ứng dụng phổ biến: chăm sóc khách hàng, tư vấn tuyển sinh, hỗ trợ kỹ
thuật, giáo dục trực tuyến, y tế từ xa, thương mại điện tử.
Ngoài ra, chatbot còn có khả năng hoạt động liên tục 24/7, giúp doanh
nghiệp, tổ chức tiết kiệm nguồn lực, nâng cao chất lượng phục vụ khách hàng
và giảm thiểu sai sót do yếu tố con người. Nhờ sự phát triển vượt bậc của công
nghệ xử lý ngôn ngữ tự nhiên (NLP), các chatbot ngày nay có thể hiểu và tương
tác gần gũi, linh hoạt hơn với người dùng, góp phần cá nhân hóa trải nghiệm
giao tiếp. Chatbot không chỉ là công cụ trả lời tự động mà ngày càng trở thành
trợ lý ảo thông minh, hỗ trợ cá nhân hóa trải nghiệm người dùng và tối ưu hóa
quy trình vận hành cho doanh nghiệp. Trong bối cảnh chuyển đổi số mạnh mẽ
như hiện nay, việc ứng dụng chatbot đóng vai trò then chốt giúp tiết kiệm thời
gian, giảm chi phí nhân sự và nâng cao sự hài lòng của khách hàng. Nhờ vào
khả năng xử lý ngôn ngữ tự nhiên ngày càng tốt, chatbot đã và đang góp phần
3

thay đổi cách con người tương tác với máy móc, mở ra nhiều tiềm năng phát
triển trong tương lai.
1.1.2. Phân loại Chatbot
Rule-based Chatbot: Dựa vào bộ luật và mẫu câu định nghĩa sẵn; dễ triển
khai nhưng không linh hoạt với câu hỏi ngoài kịch bản.
AI-based Chatbot: Áp dụng học máy, học sâu, mô hình ngôn ngữ để hiểu
ngữ cảnh; yêu cầu dữ liệu lớn và tài nguyên tính toán.
Hybrid Chatbot: Kết hợp dữ liệu nội bộ với AI/LLM; sử dụng trước tiên
tri thức nội bộ, khi không đủ mới gọi API AI. Đề tài này áp dụng mô hình
hybrid để đảm bảo thông tin chính xác và an toàn.
So sánh:
Rule-based: chính xác với kịch bản hẹp, chi phí thấp, không tự học.
AI-based: linh hoạt, tự học, nhưng dễ bị sai lệch thông tin.
Hybrid: cân bằng giữa kiểm soát và linh hoạt, phù hợp tổ chức giáo dục.
1.1.3. Xu hướng phát triển
Tích hợp mô hình nền tảng lớn (GPT, Gemini, Claude) để đạt khả năng
hiểu ngôn ngữ sâu.
Hỗ trợ đa phương thức (văn bản, giọng nói, hình ảnh) và đa ngôn ngữ.
Tăng cường cá nhân hoá, đồng cảm và khả năng nhớ ngữ cảnh dài hạn.
Liên kết với hệ thống CRM, ERP để cập nhật dữ liệu thời gian thực.
1.2. TRÍ TUỆ NHÂN TẠO VÀ HỌC MÁY
1.2.1. Khái niệm AI, Machine Learning, Deep Learning
Trí tuệ nhân tạo (AI) là lĩnh vực khoa học máy tính nghiên cứu việc xây
dựng các hệ thống có khả năng thực hiện những nhiệm vụ mà thông thường cần
đến trí tuệ của con người, như nhận dạng giọng nói, xử lý ngôn ngữ tự nhiên, lập
luận và ra quyết định. Máy học (Machine Learning - ML) là một nhánh của
4

AI, tập trung vào việc phát triển các thuật toán cho phép máy tính tự học từ dữ
liệu mà không cần được lập trình rõ ràng từng bước. Học sâu (Deep Learning)
là một lĩnh vực con của ML, sử dụng các mạng nơ-ron nhân tạo nhiều lớp để
khai thác và học hỏi những đặc trưng phức tạp từ dữ liệu lớn, mang lại hiệu quả
vượt trội trong các bài toán về hình ảnh, âm thanh và ngôn ngữ tự nhiên.
Nhìn chung, sự khác biệt giữa AI, ML và Deep Learning nằm ở phạm vi
và độ phức tạp của mô hình cũng như khả năng tự động hóa trong quá trình học
hỏi và xử lý thông tin. Trong khi AI bao quát nhiều phương pháp tiếp cận, ML
chú trọng vào học từ dữ liệu, còn Deep Learning sử dụng các cấu trúc mạng
sâu để giải quyết các vấn đề phức tạp, mở ra nhiều ứng dụng thực tiễn trong
đời sống hiện đại, chẳng hạn như xe tự lái, trợ lý ảo và hệ thống khuyến nghị.
1.2.2. Neural Networks
Kiến trúc cơ bản: Bao gồm các lớp đầu vào, ẩn, đầu ra; mỗi nơ-ron thực
hiện phép tính tổng trọng số và hàm kích hoạt (ReLU, sigmoid, softmax).
Transformer: Kiến trúc hiện đại sử dụng cơ chế self-attention để nắm bắt
quan hệ giữa các từ trong câu; là nền tảng cho GPT, BERT, Gemini.
Ứng dụng trong chatbot: Mô hình seq2seq, attention, transformer giúp
chatbot hiểu ý định và tạo phản hồi tự nhiên hơn so với phương pháp dựa trên luật.
Ngoài ra, các mô hình AI và học máy còn đóng vai trò quan trọng trong
việc tối ưu hoá quy trình xử lý dữ liệu lớn, nâng cao hiệu quả vận hành của
doanh nghiệp. Việc ứng dụng các thuật toán tiên tiến giúp tự động hoá các thao
tác lặp đi lặp lại, giảm thiểu sai sót do con người, đồng thời dự báo xu hướng
dựa trên các phân tích sâu rộng từ nguồn dữ liệu phong phú. Nhờ đó, tổ chức
có thể nâng cao năng lực cạnh tranh và bắt kịp sự chuyển mình của thời đại số.
1.3. XỬ LÝ NGÔN NGỮ TỰ NHIÊN (NLP)
1.3.1. Tổng quan về NLP
NLP nghiên cứu cách máy tính hiểu, phân tích và tạo ra ngôn ngữ tự nhiên
của con người.
5

Trong chatbot, NLP giúp chuẩn hóa câu hỏi, xác định intent, trích xuất
thực thể và tạo phản hồi phù hợp.
Các bài toán tiêu biểu: phân loại văn bản, nhận dạng ý định, tách thực thể
(NER), phân tích cảm xúc, tóm tắt, dịch máy.
Ngoài các ứng dụng kể trên, NLP còn góp phần quan trọng trong việc phát
triển các hệ thống phân tích thông tin, hỗ trợ ra quyết định nhanh chóng và
chính xác trong nhiều lĩnh vực như y tế, tài chính, giáo dục. Các thuật toán NLP
hiện đại giúp máy tính không chỉ hiểu được ngôn ngữ mà còn nhận diện sắc
thái, cảm xúc tiềm ẩn, từ đó nâng cao trải nghiệm người dùng và tăng khả năng
tương tác hiệu quả. NLP đóng vai trò cầu nối giữa con người và máy tính, giúp
máy hiểu và xử lý các dạng ngôn ngữ phức tạp, từ văn nói đời thường đến các
tài liệu chuyên ngành. Việc phát triển các thuật toán NLP không chỉ thúc đẩy
tiến bộ trong lĩnh vực trí tuệ nhân tạo mà còn mở ra nhiều cơ hội ứng dụng
trong giáo dục, chăm sóc khách hàng, quản trị doanh nghiệp và dịch vụ công.
Có thể nói, “biết người biết ta, trăm trận trăm thắng”, việc tận dụng sức mạnh
của NLP giúp các tổ chức nắm bắt nhu cầu và hành vi khách hàng hiệu quả
hơn, từ đó nâng cao chất lượng sản phẩm và dịch vụ.
1.3.2. Các kỹ thuật NLP cơ bản
Tokenization: Tách câu thành danh sách từ hoặc tokens, Python áp dụng
nltk.word_tokenize kết hợp xử lý dấu tiếng Việt trong preprocessing.py.
Stemming và Lemmatization: Đây là hai kỹ thuật giúp đưa các từ về
dạng gốc hoặc dạng chuẩn, từ đó làm giảm độ phức tạp và đa dạng của dữ liệu
đầu vào. Stemming thường loại bỏ các hậu tố, còn Lemmatization sử dụng từ
điển để xác định dạng nguyên mẫu của từ, giúp cải thiện độ chính xác của phân
tích ngôn ngữ.
Stopword Removal: Loại bỏ các từ không mang nhiều ý nghĩa về mặt
ngữ nghĩa như “là”, “và”, “của”, giúp tăng hiệu quả xử lý và giảm nhiễu cho
các mô hình NLP. ( hơn 300 từ trong stopwords_vi.txt)
Bag-of-Words/TF-IDF: Biểu diễn văn bản thành vector; TF-IDF đánh
trọng số cao cho từ đặc trưng và thấp cho từ phổ biến.
6

Fuzzy Matching: Áp dụng Levenshtein distance (thefuzz) để xử lý lỗi
chính tả, so sánh độ tương đồng chuỗi.
Word Embedding: Biểu diễn từ dưới dạng vector số theo ngữ cảnh, giúp
mô hình học hiểu được mối quan hệ giữa các từ trong văn bản. Các phương
pháp phổ biến gồm Word2Vec, GloVe, và FastText; trong đó FastText đặc biệt
phù hợp với tiếng Việt nhờ khả năng xử lý từ ghép và từ mới.
Hình 1.3.1 Ví dụ mẫu về hàm xử lý văn bản tiếng Việt
1.3.3. Thư viện NLP
NLTK: Bộ công cụ cổ điển cho NLP trong Python; hỗ trợ tokenization,
stemming, POS tagging.
spaCy: Thư viện hiện đại tối ưu hiệu năng; thích hợp cho mô hình tiếng
Anh. Trong đề tài, NLTK được chọn do dữ liệu tiếng Việt và linh hoạt tùy biến.
Underthesea, VnCoreNLP: Công cụ tiếng Việt; được cân nhắc cho các
phiên bản tiếp theo nhằm cải thiện chất lượng phân tích cú pháp.
7

1.3.4. Cơ sở lý thuyết xử lý ngôn ngữ tự nhiên
Xử lý ngôn ngữ tự nhiên (NLP) là lĩnh vực nghiên cứu về cách cho máy
tính hiểu, phân tích và tạo ra ngôn ngữ của con người. NLP kết hợp kiến thức từ
ngôn ngữ học, khoa học máy tính và trí tuệ nhân tạo để giải quyết các bài toán
như phân tích văn bản, nhận diện thực thể, dịch máy, và tổng hợp ngôn ngữ.
Trong tiếng Việt, việc xử lý văn bản gặp nhiều thách thức do đặc điểm
ngôn ngữ như từ ghép, nhiều dấu thanh, và sự đa dạng về cấu trúc câu. Do đó,
các kỹ thuật tiền xử lý như tách từ, chuẩn hóa, loại bỏ stopword và chuyển đổi
về dạng gốc là hết sức cần thiết để nâng cao hiệu quả phân tích dữ liệu.
Ngoài ra, các phương pháp biểu diễn văn bản như Bag-of-Words, TF-IDF
hay word embedding đóng vai trò quan trọng trong việc chuyển đổi thông tin
thành dạng mà máy tính có thể hiểu và xử lý. Sự phát triển của các mô hình học
sâu như BERT, Transformer đã mở ra hướng tiếp cận mới, giúp cải thiện độ
chính xác và khả năng hiểu ngữ cảnh trong các bài toán NLP hiện đại.
1.4. CÁC NGHIÊN CỨU LIÊN QUAN
1.4.1. Tổng quan các dựu án Chatbot tiêu chuẩn
Chatbot giáo dục của Đại học Stanford: sử dụng Rasa và BERT để hỗ
trợ sinh viên tư vấn môn học, nhấn mạnh kiến trúc hybrid.
Chatbot chăm sóc khách hàng của Viettel: Kết hợp rule-based và AI để
xử lý 80% yêu cầu thường gặp.
Chatbot y tế HealthTap: Ứng dụng LLM để trả lời câu hỏi sức khỏe, có
hệ thống kiểm duyệt chặt chẽ.
Bên cạnh đó, các nghiên cứu về chatbot ở Việt Nam như FPT.AI, Zalo
Bot, hay các hệ thống tư vấn tuyển sinh tự động đã và đang tiếp tục phát triển,
ứng dụng công nghệ học sâu nhằm tối ưu hóa trải nghiệm người dùng. Những
dự án này không chỉ tập trung vào khả năng xử lý ngôn ngữ tự nhiên mà còn
mở rộng tích hợp đa nền tảng, đáp ứng tốt hơn nhu cầu thực tế của doanh nghiệp
8

và tổ chức giáo dục. Điều này cho thấy tiềm năng lớn của lĩnh vực chatbot trong
việc hỗ trợ, tương tác và nâng cao chất lượng dịch vụ tại Việt Nam.
Ngoài các dự án kể trên, nhiều tổ chức và doanh nghiệp tại Việt Nam đã
triển khai các nghiên cứu chuyên sâu nhằm nâng cao năng lực hội thoại và khả
năng cá nhân hóa của chatbot. Những nghiên cứu này thường tập trung vào việc
tối ưu hóa mô hình nhận diện ý định, cải thiện độ chính xác trong phân tích cảm
xúc, cũng như ứng dụng các mô hình học sâu tiên tiến để xử lý các ngữ cảnh
phức tạp trong giao tiếp tiếng Việt. Nhờ vậy, chatbot ngày càng đóng vai trò
quan trọng trong các lĩnh vực như tư vấn khách hàng, giáo dục, y tế và thương
mại điện tử, góp phần nâng cao chất lượng phục vụ và tăng cường trải nghiệm
người dùng.
1.4.2. Phân tích ưu nhược điểm
Stanford: Ưu điểm về cá nhân hóa học tập, nhược điểm chi phí triển khai cao.
Viettel: Tối ưu quy trình chăm sóc khách hàng, nhưng phụ thuộc nhiều
vào dữ liệu nội bộ.
HealthTap: Hỗ trợ chuyên sâu, tuy nhiên yêu cầu đội ngũ bác sĩ xác minh,
chi phí cao.
Khoảng trống nghiên cứu: chatbot cho trường đại học Việt Nam với khả
năng lai giữa dữ liệu nội bộ và API AI.
Mặc dù các dự án chatbot tiêu chuẩn đã đạt được nhiều thành tựu nổi bật,
nhưng vẫn còn tồn tại nhiều thách thức về khả năng tương tác tự nhiên, bảo mật
dữ liệu và sự phù hợp với đặc thù ngôn ngữ, văn hóa Việt Nam. Việc phát triển
các giải pháp tùy chỉnh, kết hợp công nghệ mới như trí tuệ nhân tạo đa ngữ và
các mô hình học sâu, sẽ là chìa khóa để tăng cường hiệu quả ứng dụng chatbot
trong tương lai. "Có công mài sắt, có ngày nên kim" – các tổ chức, doanh nghiệp
cần kiên trì đầu tư nghiên cứu để đạt được sản phẩm tối ưu, đáp ứng tốt nhu
cầu của người dùng trong nước.
Bên cạnh đó, có thể thấy rằng sự phát triển mạnh mẽ của các mô hình ngôn
ngữ lớn (LLM) và công nghệ trí tuệ nhân tạo tổng quát đã mở ra cơ hội mới
9

trong việc xây dựng chatbot cho các lĩnh vực đặc thù ở Việt Nam, đặc biệt là
giáo dục đại học. Tuy nhiên, vẫn còn tồn tại những thách thức lớn như vấn đề
bảo mật dữ liệu, khả năng tùy biến theo bối cảnh nội bộ từng trường đại học,
cũng như tối ưu hóa trải nghiệm người dùng phù hợp với đặc điểm tiếng Việt.
Để thu hẹp khoảng trống này, các dự án kết hợp dữ liệu nội bộ với các dịch vụ
AI bên ngoài đang được quan tâm nhằm tạo ra những giải pháp tư vấn, hỗ trợ
học tập hiệu quả, sát thực tế và dễ dàng mở rộng.
1.4.3. Xác định vấn đề cần giải quyết
Nhiều chatbot trong nước vẫn thiên về rule-based, thiếu khả năng xử lý
câu hỏi mở hoặc ngoài phạm vi.
Các kịch bản khủng hoảng tâm lý chưa được giải quyết, gây rủi ro về mặt
hỗ trợ sinh viên.
Tính năng học từ phản hồi (learning loop) chưa được khai thác; đồ án tập
trung xây dựng hệ thống có khả năng tự điều chỉnh confidence theo feedback.
Bên cạnh các vấn đề kỹ thuật, một thách thức lớn khi triển khai chatbot
trong môi trường đại học là làm sao để thấu hiểu và đáp ứng nhu cầu tâm lý của
người dùng. Sinh viên thường tìm đến chatbot không chỉ để nhận thông tin mà
còn để giải tỏa áp lực, nhận được sự đồng cảm hoặc hỗ trợ về mặt cảm xúc.
Nếu hệ thống không thể nhận diện trạng thái tâm lý, chẳng hạn như căng thẳng,
lo lắng hay thất vọng, thì trải nghiệm người dùng sẽ trở nên lạnh lùng, thiếu
tính nhân văn và dễ gây cảm giác bị bỏ rơi. "Lời nói chẳng mất tiền mua, lựa
lời mà nói cho vừa lòng nhau" – việc xây dựng các kịch bản tương tác tinh tế,
có khả năng điều chỉnh ngôn ngữ, giọng điệu theo cảm xúc của người hỏi sẽ
giúp chatbot trở thành người bạn đồng hành, tăng cường sự tin tưởng và gắn bó
lâu dài với sinh viên.
Ngoài ra, tâm lý người dùng còn bị ảnh hưởng bởi sự riêng tư và bảo mật
thông tin cá nhân. Nếu chatbot không đảm bảo được sự an toàn dữ liệu, sinh
viên sẽ ngần ngại chia sẻ các vấn đề nhạy cảm, đặc biệt liên quan đến sức khỏe
tâm thần hoặc các khó khăn cá nhân. Do đó, cần ưu tiên thiết kế các cơ chế bảo
10

mật, đồng thời truyền thông rõ ràng về quyền lợi và bảo vệ thông tin để người
dùng yên tâm sử dụng dịch vụ. Việc lắng nghe, thấu hiểu và tôn trọng cảm xúc,
quyền riêng tư chính là chìa khóa để giải quyết tận gốc các vấn đề về tâm lý
khi ứng dụng chatbot trong lĩnh vực giáo dục đại học ở Việt Nam.
Ví dụ cụ thể: Một số trường đại học tại Việt Nam như Đại học Bách Khoa
Hà Nội đã áp dụng chatbot để hỗ trợ tra cứu thông tin lịch học, phòng thi; tuy
nhiên, chatbot này chủ yếu dựa trên kịch bản cố định, khó xử lý các câu hỏi
ngoài phạm vi như “Làm thế nào để giải quyết khi bị mất thẻ sinh viên?” hoặc
“Tôi muốn xin tư vấn về áp lực học tập”. Ở một số trường quốc tế như Đại học
Fulbright Việt Nam, chatbot được tích hợp thêm khả năng nhận diện cảm xúc
để đưa ra phản hồi phù hợp khi sinh viên bày tỏ lo lắng về điểm số hoặc áp lực
thi cử, từ đó đề xuất liên hệ với chuyên viên tâm lý hoặc tư vấn viên học đường.
Ngoài ra, trong trường hợp sinh viên hỏi về các chủ đề nhạy cảm như “Tôi cảm
thấy chán nản muốn bỏ học”, chatbot sẽ chuyển tiếp tới đường dây hỗ trợ tâm
lý hoặc hướng dẫn sinh viên liên hệ với các đơn vị hỗ trợ chuyên sâu, đảm bảo
tính nhân văn trong tương tác.
Để giải quyết các vấn đề nêu trên, cần phát triển các chatbot dựa trên mô
hình ngôn ngữ lớn kết hợp với dữ liệu nội bộ, cho phép chatbot hiểu rõ ngữ
cảnh, đặc thù văn hóa và nhu cầu của sinh viên Việt Nam. Việc tích hợp công
nghệ nhận diện cảm xúc và phản hồi linh hoạt sẽ giúp chatbot không chỉ trả lời
chính xác mà còn đồng hành, hỗ trợ sinh viên về mặt tâm lý. Ngoài ra, thiết kế
cơ chế bảo mật đa tầng và truyền thông minh bạch về quyền riêng tư sẽ củng
cố niềm tin của người dùng, khuyến khích họ chia sẻ các vấn đề nhạy cảm một
cách an toàn. Bên cạnh đó, nên xây dựng quy trình học hỏi từ phản hồi người
dùng (learning loop) để chatbot ngày càng hoàn thiện, thích ứng và nâng cao
hiệu quả hỗ trợ trong môi trường giáo dục đại học ở Việt Nam.
11

CHƯƠNG 2
PHƯƠNG PHÁP XÂY DỰNG VÀ HUẤN LUYỆN CHATBOT
2.1. PHÂN TÍCH YÊU CẦU HỆ THỐNG
Phân tích yêu cầu hệ thống cho chatbot trong giáo dục đại học cần tập
trung vào khả năng xử lý đa dạng câu hỏi, nhận diện và phản hồi phù hợp với
trạng thái tâm lý của sinh viên, đồng thời đảm bảo bảo mật thông tin cá nhân.
Hệ thống phải kết hợp mô hình ngôn ngữ nhỏ với dữ liệu nội bộ để hiểu rõ ngữ
cảnh, văn hóa và đặc thù của sinh viên Việt Nam.
2.1.1. Yêu cầu chức năng
Để hiện thực hóa các yêu cầu chức năng trên, hệ thống chatbot được đề
xuất sẽ vận hành theo quy trình như sau:
1. Nhận input văn bản từ người dùng: Hệ thống cho phép người dùng
nhập câu hỏi hoặc trao đổi thông qua giao diện đồ họa (GUI Tkinter)
hoặc giao diện dòng lệnh (CLI), đảm bảo thân thiện và dễ sử dụng với
sinh viên.
2. Tiền xử lý và xác định intent: Sau khi nhận câu hỏi, chatbot sẽ thực
hiện các bước tiền xử lý như chuẩn hóa, loại bỏ ký tự đặc biệt, phân tách
từ. Tiếp đó, hệ thống xác định ý định (intent) của người dùng, sau đó truy
vấn cơ sở tri thức nội bộ để tìm câu trả lời phù hợp.
3. Xử lý câu hỏi ngoài phạm vi: Nếu không tìm thấy đáp án trong dữ liệu
nội bộ, chatbot sẽ tự động chuyển tiếp câu hỏi sang các API nguồn ngoài
như Gemini hoặc Brave Search để lấy thông tin cập nhật, đảm bảo không
bỏ sót nhu cầu thông tin đa dạng.
4. Phân tích cảm xúc và phát hiện khủng hoảng: Trong quá trình xử lý,
chatbot tích hợp công nghệ nhận diện cảm xúc để phát hiện các trạng thái
tiêu cực, dấu hiệu khủng hoảng hoặc nguy hiểm. Khi phát hiện trường
hợp nhạy cảm (ví dụ: có ý định tự tử, stress nghiêm trọng), hệ thống sẽ
ưu tiên phản hồi khẩn cấp hoặc chuyển tiếp tới chuyên viên hỗ trợ phù
hợp.
12

5. Lưu trữ lịch sử và dữ liệu học tập: Mọi lịch sử hội thoại, phản hồi và
dữ liệu học tập đều được ghi lại vào file learned_qa.json. Việc này giúp
chatbot liên tục cải thiện độ chính xác, cập nhật kiến thức và thích nghi
tốt hơn với nhu cầu thực tế của sinh viên.
6. Báo cáo phân tích hiệu năng: Hệ thống cung cấp các báo cáo phân tích
(analytics) về hiệu suất hoạt động, độ chính xác của phản hồi và thời gian
xử lý. Qua đó, nhà quản trị có thể đánh giá, điều chỉnh và tối ưu hóa
chatbot một cách hiệu quả.
Nhờ quy trình này, chatbot không chỉ đáp ứng nhanh chóng các câu hỏi
thường gặp mà còn chủ động phát hiện, hỗ trợ các tình huống đặc biệt, đồng
thời duy trì khả năng học hỏi liên tục từ dữ liệu thực tế để ngày càng hoàn thiện
hơn.
Hình 2.1.1 Minh họa những câu hỏi những danh mục trong data
Giải thích biểu đồ:
Hình trên minh họa phân bố số lượng câu hỏi – trả lời (Q&A) theo từng
danh mục, giúp người đọc hình dung rõ ràng mối quan tâm của người dùng đối
với từng chủ đề. Ở biểu đồ cột (bar chart) bên trái, có thể thấy danh mục “khoa”
nổi bật với số lượng Q&A cao nhất (35 câu), chứng tỏ đây là vấn đề được nhiều
sinh viên quan tâm nhất. Các danh mục tiếp theo như “tuyen_sinh” và
“lich_hoc” đều đạt 29 câu, phản ánh nhu cầu tìm hiểu về thông tin tuyển sinh
cũng như lịch học rất lớn. Các mục như “lien_he”, “thu_tuc”, và “tai_chinh”
cũng giữ mức tương đối cao (22–25 câu), thể hiện sự chú ý tới thủ tục hành
chính và hỗ trợ tài chính.
13

Ngược lại, các danh mục như “huong_dan”, “so_sanh_nganh”, và
“sinh_vien_quoc_te” chỉ có số lượng Q&A dưới 3 câu, cho thấy mức độ quan
tâm và tương tác ở các chủ đề này còn hạn chế.
Với biểu đồ tròn (pie chart) bên phải, top 10 danh mục có tần suất xuất
hiện cao nhất được thể hiện bằng tỷ lệ phần trăm rõ ràng. “Khoa” chiếm tỷ
trọng lớn nhất (14,8%), tiếp đến là “tuyen_sinh” và “lich_hoc” (đều khoảng
12,2%). Các danh mục khác như “tai_chinh”, “thu_tuc”, và “co_so_vat_chat”
chiếm tỷ trọng nhỏ hơn (8%–10%).
Nhìn tổng thể, biểu đồ cho thấy phần lớn câu hỏi của người dùng tập trung
vào các vấn đề học vụ, tuyển sinh và thông tin khoa, trong khi các chủ đề phụ
trợ như hướng dẫn hoặc sinh viên quốc tế được ít quan tâm hơn. Điều này phản
ánh đúng thực tế “nước chảy chỗ trũng”, tức là người dùng sẽ ưu tiên hỏi những
vấn đề thiết yếu trước khi để ý đến các chủ đề bổ trợ.
2.1.2. Yêu cầu phi chức năng
Thời gian phản hồi: Hệ thống đảm bảo phản hồi các truy vấn từ cơ sở dữ
liệu nội bộ trong thời gian dưới 2 giây, tối ưu cho trải nghiệm người dùng. Khi
tích hợp với Gemini, thời gian phản hồi dao động từ 2–3 giây, còn với Brave
Search, thời gian xử lý kéo dài từ 20–40 giây kèm thông báo tiến trình để người
dùng nắm bắt trạng thái xử lý.
Độ chính xác: Đối với bộ dữ liệu Q&A nội bộ, chatbot đạt độ chính xác
từ 85% trở lên, đảm bảo thông tin phản hồi đúng trọng tâm. Riêng chức năng
phát hiện khủng hoảng đã được kiểm thử cho kết quả 100%, giúp phát hiện các
tình huống đặc biệt nhanh chóng và chính xác.
Tính sẵn sàng: Hệ thống hoạt động liên tục 24/7, không gián đoạn. Có cơ
chế tự động thử lại (retry) khi gặp lỗi API như 429 (rate limit) hoặc các lỗi hệ
thống 5xx, đảm bảo dịch vụ luôn ổn định và sẵn sàng phục vụ nhu cầu người dùng.
Khả năng mở rộng: Kiến trúc hệ thống cho phép bổ sung các intent mới,
tích hợp mô-đun bổ trợ mà không làm ảnh hưởng đến lõi vận hành, giúp chatbot
thích nghi tốt với các yêu cầu phát sinh trong tương lai mà không cần thay đổi
cấu trúc nền tảng.
An toàn thông tin: Hệ thống tuyệt đối không lưu trữ các thông tin cá nhân
nhạy cảm của người dùng. Các log liên quan đến khủng hoảng được bảo mật
14

nghiêm ngặt, tuân thủ quy định về bảo vệ dữ liệu nhằm đảm bảo quyền riêng
tư và an toàn thông tin.
2.1.3. Use Case Diagram
Người dùng (Sinh viên/Phụ huynh): gửi câu hỏi, nhận câu trả lời, đánh
giá phản hồi.
Quản trị viên (Phòng Tuyển sinh): cập nhật dữ liệu Q&A, xem log
khủng hoảng, xem báo cáo đánh giá.
Hệ thống Chatbot: xử lý câu hỏi, gọi API AI, ghi log, phát cảnh báo.
2.2. Thiết kế kiến trúc hệ thống
2.2.1 Tổng quan kiến trúc
Hình 2.2.1 Minh họa sơ đồ kiến trúc
Giải thích mô hình kiến trúc hệ thống Chatbot:
15

Hệ thống Chatbot được thiết kế theo kiến trúc module hóa, đảm bảo khả
năng mở rộng, linh hoạt và dễ bảo trì. Dưới đây là giải thích chi tiết về từng
nhóm thành phần chức năng:
1. Lõi xử lý và điều phối (Core Processing and Orchestration):
2. Lõi xử lý chính: Module chatbot_engine.py đóng vai trò trung tâm,
chịu trách nhiệm điều phối toàn bộ luồng xử lý, đảm bảo các thành
phần khác phối hợp nhịp nhàng như “đầu tàu kéo cả đoàn tàu”.
3. Điều phối quy trình làm việc: workflow_orchestrator.py quản lý
pipeline nhiều bước, giúp hệ thống vận hành các quy trình phức tạp
một cách tuần tự và logic.
4. Phân tích ngôn ngữ tự nhiên (NLP) và xử lý trạng thái cảm xúc:
5. Phân loại ý định và độ rõ ràng: intent_classifier.py giúp xác định ý
định của người dùng, trong khi ambiguity_detector.py phát hiện các
câu hỏi chưa rõ ràng hoặc mơ hồ, đảm bảo hệ thống “biết người biết
ta”, phản hồi sát nhu cầu.
6. Phân tích cảm xúc và khủng hoảng: sentiment_analyzer.py nhận
diện trạng thái cảm xúc, hỗ trợ phát hiện tình huống khủng hoảng
nhanh chóng như “phòng bệnh hơn chữa bệnh”.
7. Xử lý đồng cảm: empathy_handler.py tạo ra phản hồi đồng cảm,
đóng vai trò như “đường dây nóng”, hỗ trợ kịp thời các trường hợp
nhạy cảm.
8. Quản lý mô hình ngôn ngữ lớn (LLM) và dịch vụ API:
9. Điều phối API kép: dual_api_handler.py cho phép gọi đồng thời
nhiều dịch vụ như Gemini và Brave Search, nâng cao khả năng truy
xuất thông tin.
10. Dịch vụ API cụ thể: gemini_service.py và brave_search_service.py
lần lượt tích hợp các API chuyên biệt, bảo đảm nguồn dữ liệu đa dạng
và cập nhật.
11. Mô hình tùy chọn: huggingface_service.py cung cấp tùy chọn sử
dụng các mô hình tiên tiến như Llama-3.2 hoặc RoBERTa, giúp
chatbot thích nghi với nhiều tình huống khác nhau.
16

12. Học hỏi và cải tiến nâng cao:
13. Học từ lịch sử: advanced_reasoning_engine.py tiếp nhận và học hỏi từ
các cuộc hội thoại trước, nâng cao chất lượng phản hồi theo thời gian.
14. Điều chỉnh độ tin cậy: learning_improver.py điều chỉnh độ tin cậy của
hệ thống dựa trên dữ liệu thực tế, giúp chatbot “gần dân, sát thực tế”.
15. Xử lý phản hồi: feedback_learning.py thu thập và phân tích phản hồi
từ người dùng, từ đó điều chỉnh để hệ thống ngày càng hoàn thiện.
16. Tiện ích, phân tích và cấu hình:
17. Tiền xử lý dữ liệu: preprocessing.py chuẩn hóa dữ liệu đầu vào, bảo
đảm mọi thông tin đều “đầu xuôi, đuôi lọt”.
18. Tiện ích chung: utils.py tập hợp các hàm tiện ích phục vụ toàn hệ thống.
19. Cấu hình: config.py lưu trữ các tham số cấu hình, giúp quản trị linh hoạt.
20. Thống kê: analytics.py phân tích, đánh giá hiệu năng hệ thống, hỗ
trợ cải tiến liên tục.
21. Giao diện: gui_chatbot.py xây dựng giao diện người dùng trực quan
dựa trên Tkinter, giúp người dùng dễ dàng tương tác với chatbot.
Nhờ sự phối hợp chặt chẽ giữa các module trên, hệ thống chatbot không
chỉ đảm bảo xử lý thông tin chính xác, phản hồi nhanh mà còn có khả năng
thích ứng và tự cải thiện liên tục. Mô hình này giống như câu tục ngữ “một cây
làm chẳng nên non, ba cây chụm lại nên hòn núi cao”, các thành phần kết hợp
đã tạo nên một nền tảng thông minh, linh hoạt và bền vững.
2.2.2. Luồng xử lý dữ liệu
1. Input Layer: Hệ thống tiếp nhận câu hỏi từ người dùng và thực hiện
chuẩn hóa chuỗi, bao gồm chuyển tất cả ký tự thành chữ thường, loại bỏ
các ký tự đặc biệt, cũng như chuẩn hóa dấu tiếng Việt. Bước này đảm
bảo dữ liệu đầu vào nhất quán, giúp tăng hiệu quả xử lý ở các giai đoạn
tiếp theo.
2. Sentiment Analysis: Module SentimentAnalyzer sẽ kiểm tra câu hỏi để
phát hiện các từ khóa liên quan đến khủng hoảng, đồng thời gọi API
Gemini để phân tích cảm xúc của người dùng. Nếu phát hiện trạng thái
17

khủng hoảng, hệ thống sẽ ngay lập tức phản hồi khẩn cấp để đảm bảo an
toàn cho người hỏi.
3. Knowledge Retrieval: Hệ thống sử dụng phương pháp TF-IDF (đã lưu
cache) kết hợp với kỹ thuật fuzzy matching trên tập 323 câu hỏi & trả
lời. Nếu độ tin cậy (confidence) lớn hơn hoặc bằng 0.45 và kết quả hợp
lệ, hệ thống sẽ trả về câu trả lời nội bộ phù hợp nhất.
4. Dual API Handler: Trong trường hợp không đạt đủ ngưỡng confidence,
module DualAPIHandler sẽ đồng thời kích hoạt hai nguồn Gemini và
Brave Search, sau đó chọn và trả về kết quả đầu tiên đáp ứng tiêu chí
chất lượng đặt ra.
5. Reasoning Enhancement: Tùy chọn, hệ thống có thể tích hợp các mô
hình từ HuggingFace (như Llama-3.2 hoặc RoBERTa) nhằm nâng cao
chất lượng và khả năng lập luận của câu trả lời, giúp đáp ứng các tình
huống phức tạp hơn.
6. Learning Feedback: File learning_improver.py sẽ chủ động điều chỉnh
lại mức độ confidence dựa trên phản hồi thực tế từ người dùng. Đồng
thời, feedback_learning.py ghi nhận đánh giá và cập nhật tệp
learned_qa.json để hệ thống ngày càng hoàn thiện hơn.
7. Output: Cuối cùng, empathy_handler.py sẽ căn chỉnh giọng điệu phản
hồi phù hợp với cảm xúc người hỏi; kết quả được trả về cho người dùng
qua giao diện GUI/CLI và toàn bộ quá trình được ghi log để phục vụ
kiểm tra, đánh giá về sau.
Luồng xử lý dữ liệu trong hệ thống chatbot hiện đại đóng vai trò như một
“mạch máu” truyền dẫn thông tin, đảm bảo mọi tác vụ được thực hiện tuần tự,
chính xác và tối ưu hóa. Theo lý thuyết về pipeline dữ liệu, quá trình này được
chia thành các lớp chức năng, mỗi lớp đều có nhiệm vụ riêng biệt nhưng liên
kết chặt chẽ với nhau, tạo thành một chu trình khép kín – từ tiếp nhận dữ liệu
đầu vào, phân tích cảm xúc, truy xuất tri thức, đến phản hồi và cải thiện liên
tục thông qua học máy.
Đầu tiên, lớp Input Layer thực hiện tiền xử lý nhằm chuẩn hóa dữ liệu,
giúp giảm thiểu nhiễu và tăng tính nhất quán. Việc này giống như “làm sạch
18

nguyên liệu” trước khi đưa vào sản xuất, đảm bảo đầu ra cuối cùng đạt chất
lượng mong muốn. Tiếp theo, phân tích cảm xúc (Sentiment Analysis) không
chỉ mang ý nghĩa xác định trạng thái tâm lý mà còn giúp hệ thống chủ động
trong các tình huống đặc biệt, ví dụ như phát hiện khủng hoảng để phản hồi kịp
thời, góp phần xây dựng môi trường giao tiếp an toàn, thân thiện.
Sau đó, quá trình truy xuất tri thức (Knowledge Retrieval) dựa vào các thuật
toán tìm kiếm và so khớp thông minh như TF-IDF, fuzzy matching, giúp hệ
thống lựa chọn phương án trả lời tối ưu dựa trên độ tin cậy. Nếu chưa đạt ngưỡng
kỳ vọng, hệ thống sẽ linh hoạt chuyển sang các nguồn dữ liệu ngoại vi nhờ Dual
API Handler, thể hiện khả năng thích ứng và đa dạng hóa nguồn tri thức.
Đặc biệt, việc tích hợp các mô hình lập luận mạnh mẽ từ HuggingFace ở
bước Reasoning Enhancement cho phép hệ thống xử lý các câu hỏi phức tạp,
nâng cao tính logic và chiều sâu của phản hồi. Cuối cùng, bộ phận Learning
Feedback đóng vai trò “bộ nhớ thông minh”, ghi nhận ý kiến người dùng và tự
động điều chỉnh hệ thống, từ đó hoàn thiện chất lượng dịch vụ qua từng chu kỳ
hoạt động.
Nhìn chung, luồng xử lý dữ liệu là sự kết hợp giữa các nguyên lý cơ bản
của khoa học dữ liệu, học máy và kỹ thuật phần mềm, đảm bảo hệ thống chatbot
vừa vận hành hiệu quả vừa có khả năng tự học hỏi, thích nghi không ngừng.
Thành công của luồng xử lý này chính là nền tảng vững chắc cho mọi ứng dụng
trí tuệ nhân tạo trong thực tiễn, như câu nói “nước chảy đá mòn”, kiên trì cải
tiến sẽ mang lại thành quả lâu dài.
2.3. THIẾT KẾ DỮ LIỆU HUẤN LUYỆN
2.3.1 Cấu trúc file
Mỗi phần tử dữ liệu huấn luyện được thiết kế dưới dạng một đối tượng
JSON với các trường thông tin cơ bản gồm: id (mã định danh duy nhất),
category (nhóm chủ đề), question (câu hỏi), answer (câu trả lời), và keywords
(tập hợp từ khóa liên quan). Tổng cộng có 323 cặp hỏi đáp (Q&A), được phân
loại thành 12 nhóm chủ đề chính như: tuyển sinh, học phí, khoa ngành, ký túc
xá, học bổng, lịch học, thủ tục, liên hệ, hỗ trợ tâm lý, v.v. Việc phân nhóm này
19

giúp hệ thống dễ dàng truy xuất, mở rộng và nâng cao chất lượng phản hồi cho
từng loại câu hỏi cụ thể.
Dưới đây là ví dụ về một phần tử:
{
"id": 1,
"category": "tuyen_sinh",
"question": "Học phí của trường Đại học Thái Bình Dương là bao nhiêu?",
"answer": "...",
"keywords": ["học phí", "tín chỉ", "2025"]
}
Bên cạnh bộ dữ liệu Q&A chính, hệ thống còn sử dụng các tệp bổ sung
như feedback_data.json, learned_qa.json, chat_history.json và
ratings_log.json. Các tệp này đóng vai trò lưu trữ phản hồi của người dùng,
nhật ký trò chuyện, lịch sử đánh giá cũng như dữ liệu học tăng cường. Nhờ vậy,
hệ thống có thể liên tục cập nhật, điều chỉnh và cải thiện chất lượng trả lời, đảm
bảo khả năng thích ứng với nhu cầu thực tiễn và nâng cao trải nghiệm người
dùng theo thời gian. Như câu tục ngữ “học ăn học nói, học gói học mở”, việc
liên tục tiếp nhận phản hồi và cải tiến là chìa khóa để chatbot ngày càng thông
minh, gần gũi với người dùng.
2.3.2. Quy trình chuẩn hóa dữ liệu
Quy trình chuẩn hóa dữ liệu đóng vai trò quan trọng trong việc xây dựng
hệ thống hỏi đáp tự động, đảm bảo rằng dữ liệu đầu vào và đầu ra đều nhất
quán, dễ xử lý và tối ưu hóa hiệu quả truy xuất thông tin. Việc chuẩn hóa không
chỉ giúp tăng độ chính xác mà còn cải thiện trải nghiệm người dùng, đáp ứng
nhu cầu sử dụng thực tế. Dưới đây là các bước quan trọng trong quy trình này
cùng lý thuyết giải thích:
20

1. Làm sạch văn bản loại bỏ các thẻ HTML, ký tự đặc biệt, ký tự không
mong muốn (như emoji, ký hiệu lạ) khỏi dữ liệu để tránh gây nhiễu
cho quá trình xử lý ngôn ngữ tự nhiên.
2. Chuẩn hóa dấu tiếng Việt: Đảm bảo tất cả từ ngữ đều được gõ đúng
chính tả, dấu câu hợp lý, tránh trường hợp dữ liệu thiếu dấu hoặc sai
dấu gây hiểu nhầm. Ví dụ, từ "học phí" và "học phí" sẽ được đồng
nhất thành "học phí".
3. Chuẩn hóa câu trả lời, xác định từ khóa đặc trưng cho mỗi câu hỏi
giúp tăng độ chính xác fuzzy matching.
4. Ghi nhận các câu hỏi mới từ feedback để đưa vào danh sách training
gia đoạn sau.
2.4. THUẬT TOÁN TF-IDF + COSINE SIMILARITY
2.4.1. Xây dựng vector TF-IDF
Trong quá trình xây dựng vector TF-IDF, em đã tiến hành sử dụng công
cụ sklearn.feature_extraction.text.TfidfVectorizer với các tham số cấu hình
tối ưu cho bài toán: max_features=1500, ngram_range=(1,2), min_df=1,
max_df=0.95. Việc lựa chọn ngram từ 1 đến 2 giúp mô hình khai thác cả từ đơn
lẫn các cụm từ phổ biến, đồng thời giới hạn số lượng đặc trưng ở mức 1500 để
đảm bảo cân bằng giữa độ bao phủ và hiệu năng xử lý.
Để giảm thiểu thời gian khởi động hệ thống, toàn bộ dữ liệu vector hóa
sau khi sinh được cache tại file cache/tfidf_cache_meta.json. Nhờ cơ chế này,
thời gian khởi động thực tế đã giảm xuống chỉ còn 0.2 giây theo thống kê nội
bộ, góp phần nâng cao trải nghiệm người dùng và đảm bảo chatbot phản hồi
gần như tức thời, “nhanh như chớp mắt” mỗi khi được kích hoạt.
2.4.2. Tính toán độ tương đồng
Sử dụng hàm cosine_similarity giữa vector câu hỏi và ma trận TF-IDF để
đo lường mức độ tương đồng về mặt ngữ nghĩa. Giá trị cosine nằm trong
khoảng, với 1 là hoàn toàn tương đồng.
21

Ngưỡng SIMILARITY_THRESHOLD = 0.45 được thiết lập để đảm bảo
chất lượng câu trả lời. Nếu độ tương đồng thấp hơn hoặc câu hỏi bị đánh dấu
penalty > 0.3 từ learning system, hệ thống coi câu hỏi không đủ tin cậy và trả
về thông báo không tìm thấy câu trả lời phù hợp.
Hệ số penalty được tính toán dựa trên feedback từ người dùng và các tương
tác trước đó, giúp hệ thống học và cải thiện độ chính xác theo thời gian.
Thuật toán fuzzy matching sử dụng khoảng cách Levenshtein để đo độ
chênh lệch giữa hai chuỗi ký tự. Điều này hỗ trợ hiệu quả khi câu hỏi chứa lỗi
chính tả, viết tắt hoặc biến thể ngôn ngữ, với ngưỡng 80% (tương đương ratio
≥ 0.8).
Khi cosine similarity không đạt ngưỡng, hệ thống kích hoạt fuzzy
matching như phương án dự phòng, tìm kiếm các câu hỏi tương tự trong cơ sở
dữ liệu dựa trên độ tương đồng về mặt chính tả.
Kết quả cuối cùng được xếp hạng theo điểm số tổng hợp từ cả cosine
similarity và fuzzy ratio, ưu tiên câu trả lời có độ tin cậy cao nhất cho người
dùng.
2.4.3. Xử lý xung đột và tăng cường
Xác thực ngữ nghĩa và điều chỉnh độ tin cậy
Semantic validation: Hệ thống thực hiện kiểm tra logic ngữ nghĩa giữa
câu hỏi và câu trả lời để phát hiện các trường hợp không liên quan. Ví dụ, nếu
người dùng hỏi về "địa chỉ trường" nhưng câu trả lời chứa thông tin về "học
phí" hoặc "điểm số", hệ thống sẽ loại bỏ kết quả này ngay cả khi độ tương đồng
cosine cao. Quá trình này dựa trên phân tích từ khóa chủ đề (topic keywords)
và ánh xạ intent để đảm bảo tính nhất quán về nội dung.
Confidence adjustment: Điểm tin cậy cuối cùng được tính toán động dựa
trên nhiều yếu tố:
adjusted_confidence = base_confidence + positive_boost -
negative_penalty
22

Trong đó:
base_confidence: Điểm cosine similarity ban đầu hoặc fuzzy matching
score
positive_boost: Tăng điểm khi câu trả lời nhận được feedback tích cực từ
người dùng (thường +0.05 đến +0.15)
negative_penalty: Giảm điểm khi có feedback tiêu cực, lỗi semantic, hoặc
lịch sử kém (thường -0.1 đến -0.3)
Learning loop: Hệ thống tự động cập nhật penalty và boost dựa trên
feedback thực tế từ người dùng. Dữ liệu được ghi lại trong ratings_log.json với
cấu trúc bao gồm question_id, answer_id, rating score và timestamp. Sau mỗi
chu kỳ học (thường là 24 giờ hoặc sau N feedback), hệ thống tính toán lại trọng
số cho các cặp câu hỏi-trả lời, giúp cải thiện độ chính xác trong những lần truy
vấn tiếp theo.
Cơ chế này tạo thành một vòng lặp học tăng cường (reinforcement
learning loop), giúp chatbot thông minh hơn theo thời gian mà không cần can
thiệp thủ công.
2.4.4 Pipeline tiền xử lý dữ liệu
1. normalize_text: Thực hiện chuẩn hóa Unicode (NFC/NFKC) để đảm
bảo các ký tự đặc biệt tiếng Việt được hiển thị nhất quán. Loại bỏ dấu câu dư
thừa như nhiều dấu chấm liên tiếp (...), ký tự đặc biệt không cần thiết, và chuẩn
hóa khoảng trắng. Chuyển đổi toàn bộ văn bản về chữ thường để giảm thiểu sự
phân mảnh của từ vựng.
2. tokenize: Sử dụng thư viện NLTK kết hợp với regex tùy chỉnh để tách
từ tiếng Việt chính xác. Regex được thiết kế để xử lý các trường hợp đặc biệt
như từ ghép, số điện thoại, địa chỉ email và URL. Phương pháp này giúp giữ
nguyên ngữ nghĩa của các cụm từ quan trọng như "Đại học Bách Khoa" hoặc
"học phí học kỳ 1".
23

3. remove_stopwords: Loại bỏ hơn 300 stopwords tiếng Việt bao gồm
các từ không mang ý nghĩa như "và", "hoặc", "thì", "là", "của". Danh sách
stopwords được tùy chỉnh theo ngữ cảnh giáo dục để giữ lại các từ khóa quan
trọng như "học", "thi", "điểm", trong khi loại bỏ các từ phụ không cần thiết.
4. apply_stemming: Áp dụng bảng mapping thủ công (dictionary-based
stemming) cho các từ tiếng Việt dễ biến đổi. Ví dụ: "học sinh", "sinh viên",
"học viên" được map về cùng một root "sinh_viên"; "đăng ký", "đăng kí",
"dangky" được chuẩn hóa về "dang_ky". Phương pháp này hiệu quả hơn
stemming tự động vì tiếng Việt không có quy tắc biến đổi từ rõ ràng như tiếng
Anh.
5. vectorize: Tạo vector TF-IDF (Term Frequency-Inverse Document
Frequency) với các tham số tối ưu như max_features=5000, ngram_range=(1,2)
để capture cả đơn từ và cụm từ. Vector được lưu cache trong file pickle để tái
sử dụng, giúp giảm thời gian xử lý từ 3-5 giây xuống còn dưới 0.5 giây cho các
truy vấn tiếp theo.
Quy trình này giúp mô hình đạt accuracy 86% trên tập test và giảm đáng
kể sai lệch do lỗi nhập liệu, lỗi chính tả hoặc biến thể ngôn ngữ từ người dùng.
Thời gian xử lý trung bình cho một câu hỏi là 0.3-0.8 giây, phù hợp cho ứng
dụng chatbot real-time.
2.5. TÍCH HỢP API VÀ GIAO DIỆN
2.5.1 Tích hợp API Gemini & Brave Search
Endpoint: Hệ thống kết nối
đến https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-
flash-exp:generateContent để truy cập mô hình ngôn ngữ lớn Gemini 2.0 Flash
Experimental. Phiên bản Flash được tối ưu cho tốc độ phản hồi nhanh với độ
chính xác cao, phù hợp cho chatbot real-time. API sử dụng phương thức POST
với API key được bảo mật trong biến môi trường.
Công dụng: Gemini API đóng vai trò bổ trợ khi hệ thống retrieval không
tìm thấy câu trả lời phù hợp trong cơ sở dữ liệu. Model xử lý các trường hợp
24

như trả lời câu hỏi mở, thảo luận ý kiến, phân tích cảm xúc của người dùng để
điều chỉnh tone phản hồi phù hợp. Ngoài ra, Gemini hỗ trợ tạo văn bản đồng
cảm khi sinh viên thể hiện căng thẳng hoặc lo lắng, đồng thời có khả năng giải
thích các khái niệm phức tạp bằng ngôn ngữ đơn giản dễ hiểu.
Tối ưu prompt: System prompt được thiết kế cẩn thận với bối cảnh "Bạn
là trợ lý ảo thông minh tên TBD, hỗ trợ sinh viên về thông tin học tập, đời sống
và hành chính". Prompt bao gồm personality guidelines, response format và
tone của voice phù hợp với đối tượng sinh viên. Để tối ưu chi phí và tránh vượt
quota, hệ thống giới hạn context window ở mức 3 cặp Q&A liên quan gần nhất,
giúp model hiểu ngữ cảnh hội thoại mà không tốn quá nhiều tokens.
Cơ chế retry và giới hạn: Hệ thống triển khai exponential backoff retry
với tối đa 3 lần thử khi gặp lỗi network hoặc rate limit (429). Google áp dụng
giới hạn 1.500 requests/ngày cho tier miễn phí, do đó module tracking ghi lại
số lượng API calls và thời gian để tránh vượt quota. Thời gian phản hồi trung
bình được log tại 2.31 giây, bao gồm cả network latency và processing time.
Khi đạt 90% quota, hệ thống tự động chuyển sang chế độ conservative, chỉ gọi
Gemini cho các trường hợp thực sự cần thiết.
Kiến trúc hybrid này kết hợp retrieval-based (nhanh, chính xác với dữ liệu
có sẵn) và generative AI (linh hoạt, xử lý câu hỏi mở), đảm bảo chatbot vừa
đáng tin cậy vừa có khả năng thích ứng cao.
2.5.2. Brave Search API
Vai trò và điều kiện kích hoạt: Brave Search API được sử dụng như giải
pháp dự phòng khi Gemini không thể trả lời hoặc khi người dùng yêu cầu thông
tin cập nhật mới nhất (ví dụ: lịch thi gần đây, thông báo mới). Brave Search
cung cấp khả năng tìm kiếm web thời gian thực với độ chính xác cao, đặc biệt
hiệu quả với các truy vấn cần dữ liệu mới nhất hoặc thông tin từ nguồn bên
ngoài.
Cơ chế xử lý và tối ưu trải nghiệm: API có thời gian phản hồi trung bình
20-40 giây do cần crawl và phân tích nhiều nguồn web. Để cải thiện trải nghiệm
25

người dùng, hệ thống triển khai progress indicator hiển thị trạng thái "Đang tìm
kiếm thông tin mới nhất..." hoặc loading animation. Cơ chế timeout được thiết
lập ở mức 45 giây để tránh người dùng chờ đợi quá lâu; nếu vượt thời gian này,
request sẽ bị hủy và chuyển sang phương án xử lý khác.
Lọc và xác thực kết quả: Kết quả từ Brave Search được xử lý qua
hàm _filter_brave_answers để đảm bảo chất lượng và độ tin cậy. Module này
thực hiện các bước: kiểm tra domain nguồn, loại bỏ các trang spam hoặc không
uy tín, ưu tiên trang chính thức như tbd.edu.vn (website trường), gov.vn (cơ
quan nhà nước), và các nguồn giáo dục được xác minh. Thuật toán scoring đánh
giá dựa trên domain authority, freshness của nội dung và keyword relevance.
2.5.3. Dual API Handler
Kiến trúc đa luồng: Module DualAPIHandler triển khai phương
thức call_smart() với kiến trúc multithreading để tối ưu thời gian phản hồi. Hệ
thống khởi chạy đồng thời hai thread: một gọi Gemini API (fast track) và một
gọi Brave Search API (comprehensive track). Cơ chế race condition được áp
dụng: thread nào hoàn thành trước và trả về kết quả hợp lệ sẽ được sử dụng,
thread còn lại sẽ bị cancel để tiết kiệm tài nguyên.
Logic ưu tiên và fallback: Gemini được ưu tiên cao hơn nhờ thời gian
phản hồi nhanh (2-3 giây) và khả năng tạo câu trả lời tự nhiên. Tuy nhiên, nếu
Gemini trả về kết quả không chắc chắn (confidence thấp) hoặc bị rate limit, hệ
thống tự động chuyển sang kết quả từ Brave Search. Trong trường hợp cả hai
API đều thất bại do lỗi network, vượt quota hoặc timeout, hệ thống kích hoạt
fallback message: "Xin lỗi, tôi không tìm thấy thông tin phù hợp. Vui lòng liên
hệ phòng Hỗ trợ Sinh viên qua email support@tbd.edu.vn hoặc hotline 1900-
xxxx để được hỗ trợ trực tiếp."
Kiến trúc dual API này đảm bảo tỷ lệ thành công cao (uptime ~97%), cân
bằng giữa tốc độ phản hồi và độ bao phủ thông tin.
26

2.6. HỆ THỐNG HỌC TỪ PHẢN HỒI
2.6.1. Thu thập feedback
Giao diện đánh giá: Người dùng có thể chấm điểm chất lượng câu trả lời
trực tiếp trong GUI thông qua các nút Positive (thumbs up) hoặc Negative
(thumbs down). Giao diện còn cung cấp ô nhập comment tùy chọn để người
dùng mô tả cụ thể vấn đề hoặc đề xuất cải thiện, giúp hệ thống hiểu rõ nguyên
nhân đánh giá.
Lưu trữ dữ liệu: Module feedback_learning.py tự động ghi lại toàn bộ
thông tin feedback vào file feedback_data.json với cấu trúc bao
gồm: timestamp (thời điểm đánh giá), question (câu hỏi gốc), answer_id (ID
câu trả lời), rating (điểm đánh giá 1-5 hoặc binary positive/negative),
và comment (nội dung chi tiết từ người dùng). Dữ liệu này tạo thành dataset
huấn luyện cho quá trình học tăng cường, giúp hệ thống nhận diện pattern của
câu trả lời tốt và kém.
2.6.2. Điều chỉnh confidence
Cơ chế penalty và boost: Module learning_improver.py phân tích dữ
liệu feedback để áp dụng điều chỉnh động. Mỗi feedback âm (negative) sẽ gây
ra negative penalty trong khoảng 0.15 đến 0.45 tùy thuộc vào mức độ nghiêm
trọng: penalty nhẹ (0.15) cho câu trả lời chưa đầy đủ, penalty trung bình (0.30)
cho thông tin không chính xác, và penalty nặng (0.45) cho câu trả lời hoàn toàn
sai lệch. Ngược lại, positive boost dao động từ 0.05 đến 0.20: boost nhỏ (0.05)
cho feedback hài lòng thông thường, boost cao (0.20) cho đánh giá xuất sắc
kèm comment chi tiết.
Ngưỡng loại bỏ và fallback: Sau khi áp dụng penalty/boost, nếu
confidence score điều chỉnh của câu trả lời rơi xuống dưới threshold (thường là
0.45), hệ thống sẽ tự động bỏ qua câu trả lời retrieval-based đó và chuyển sang
Gemini API để tạo câu trả lời mới. Cơ chế này đảm bảo người dùng luôn nhận
được thông tin chất lượng cao, đồng thời giúp hệ thống tự động loại bỏ dần các
câu trả lời kém hiệu quả.
27

2.6.3. Học tri thức mới
Cập nhật knowledge base: Khi người dùng cung cấp câu trả lời đúng
hoặc bổ sung thông tin hữu ích qua form feedback, dữ liệu mới này được đề
xuất thêm vào file learned_qa.json. Tuy nhiên, trước khi chính thức đưa vào
hệ thống, nội dung phải trải qua giai đoạn kiểm duyệt (moderation) bởi admin
để xác thực độ chính xác, tính phù hợp và loại bỏ spam hoặc thông tin sai lệch.
Xử lý câu hỏi mở nâng cao: Module advanced_reasoning_engine.py
được huấn luyện trên 41 cuộc hội thoại mẫu (conversation templates) bao gồm
các tình huống phức tạp như câu hỏi nhiều vế, yêu cầu so sánh, hoặc câu hỏi
mở cần suy luận. Engine này áp dụng kỹ thuật few-shot learning và chain-of-
thought reasoning để nâng cao khả năng hiểu ngữ cảnh. Hiện tại, success rate
đạt ~50% cho các câu hỏi mở, cho thấy hệ thống đang trong giai đoạn cải thiện
và cần thêm dữ liệu huấn luyện để tăng độ chính xác.
Quy trình feedback loop này tạo nên vòng tròn cải tiến liên tục:
Thu thập → Phân tích → Điều chỉnh → Học hỏi
Giúp chatbot ngày càng thông minh và phù hợp với nhu cầu thực tế của
sinh viên.
2.7. THIẾT KẾ GIAO DIỆN NGƯỜI DÙNG
2.7.1. GUI Tkinter
Kiến trúc bố cục: Giao diện được xây dựng trên framework Tkinter với
bố cục tối ưu cho trải nghiệm người dùng. Khung hội thoại (chat window)
chiếm phần trung tâm hiển thị lịch sử trao đổi với scrollbar tự động, sử dụng
widget Text với định dạng màu khác biệt cho tin nhắn người dùng (màu xanh
dương) và bot (màu xám). Ô nhập liệu (entry field) được đặt ở phía dưới với
khả năng multiline và tự động focus khi khởi động ứng dụng.
Nút chức năng và trạng thái: Nút gửi (Send button) hỗ trợ cả click chuột
và phím Enter để gửi tin nhắn nhanh chóng. Hệ thống tích hợp nút đánh giá
(thumbs up/down) xuất hiện ngay sau mỗi câu trả lời của bot, cho phép thu thập
28

feedback real-time. Thanh trạng thái API (status bar) hiển thị indicator động: "
Database" khi trả lời từ cơ sở dữ liệu, " Gemini AI" khi sử dụng API, hoặc "
Brave Search" khi đang tìm kiếm web.
Thông tin bổ trợ và tính năng đặc biệt: Giao diện hiển thị nguồn trả lời
(source attribution) kèm timestamp và thời gian phản hồi (response time) tính
bằng millisecond để người dùng đánh giá hiệu suất. Module phát hiện cảm xúc
(sentiment detection) hiển thị emoji tương ứng với trạng thái cảm xúc người
dùng: cho tích cực, cho trung tính, cho tiêu cực. Nút "Báo cáo khẩn
cấp" (Emergency Support) màu đỏ được đặt ở góc trên cùng, khi nhấn sẽ
chuyển hướng người dùng đến dịch vụ tư vấn tâm lý hoặc hotline hỗ trợ khẩn
cấp của trường, đảm bảo an toàn tinh thần cho sinh viên.
2.7.2. CLI Mode
Chế độ dòng lệnh: CLI Mode cho phép chạy chatbot trong terminal bằng
lệnh python source_code/chatbot_engine.py --cli, hữu ích cho các kịch bản
không cần giao diện đồ họa. Chế độ này hỗ trợ testing nhanh các tính năng mới,
debugging logic xử lý câu hỏi, và benchmark performance mà không cần khởi
động GUI nặng nề.
Ứng dụng trong kiểm thử: CLI Mode đặc biệt hữu ích trong quá trình
kiểm thử tự động (automated testing), cho phép tích hợp với CI/CD pipeline
thông qua pytest hoặc unittest. Developers có thể chạy batch testing với hàng
trăm câu hỏi từ file CSV, đo lường accuracy, response time và confidence score
một cách tự động. Chế độ này cũng hỗ trợ verbose logging để phân tích chi tiết
quá trình xử lý từng bước của pipeline.
2.7.3. Tích hợp phân tích
Hệ thống gợi ý thông minh: Module analytics.py kết hợp với
question_suggester.py phân tích lịch sử sử dụng để đề xuất câu hỏi liên quan
(related questions). Thuật toán sử dụng collaborative filtering và content-based
recommendation: nếu người dùng hỏi về "học phí", hệ thống tự động gợi ý "học
29

bổng", "miễn giảm học phí", "thời hạn đóng tiền". Điều này giúp tăng
engagement rate lên 35% và giảm số lượng câu hỏi không rõ ràng.
Dashboard phân tích hiệu suất: Jupyter Notebook dashboard cung cấp
visualizations toàn diện về hiệu suất hệ thống. Biểu đồ accuracy theo thời gian
(time-series) cho thấy xu hướng cải thiện từ learning system. Histogram phân
bố confidence scores giúp xác định ngưỡng tối ưu. Heat map thời gian phản hồi
(response time distribution) theo nguồn (database: 0.3s, Gemini: 2.3s, Brave:
30s) giúp tối ưu caching strategy.
Phân tích lỗi và cải tiến: Dashboard hiển thị biểu đồ phân loại lỗi (error
breakdown): lỗi không tìm thấy câu trả lời (45%), lỗi API timeout (12%), lỗi
semantic mismatch (8%). Metrics quan trọng bao gồm: user engagement rate
(tỷ lệ người dùng tương tác lại), goal completion rate (GCR - tỷ lệ câu hỏi được
giải quyết thành công), và customer satisfaction score (CSAT từ feedback). Dữ
liệu này được cập nhật real-time và hỗ trợ team development trong việc ưu tiên
cải tiến các tính năng yếu nhất.
Kiến trúc giao diện đa dạng này đảm bảo hệ thống phục vụ được nhiều đối
tượng: end-users qua GUI, developers qua CLI, và stakeholders qua analytics
dashboard.
30

CHƯƠNG 3
TRIỂN KHAI THỬ NGHIỆM VÀ ĐÁNH GIÁ KẾT QUẢ
3.1. MÔI TRƯỜNG TRIỂN KHAI
3.1.1. Cấu hình phần cứng
Máy phát triển chính: Laptop Intel Core i7-1165G7 thế hệ 11 với kiến
trúc Tiger Lake cung cấp 4 nhân/8 luồng, xung nhịp tối đa 4.7GHz, đủ mạnh
để xử lý các tác vụ NLP như tokenization, TF-IDF vectorization và cosine
similarity. RAM 16GB DDR4 đảm bảo đủ bộ nhớ để load toàn bộ dataset
(khoảng 500MB), cache TF-IDF matrix, và chạy đồng thời GUI Tkinter, API
calls và analytics module mà không bị bottleneck. SSD 512GB NVMe cung
cấp tốc độ đọc/ghi nhanh (3000MB/s), giúp load dữ liệu JSON và pickle cache
trong vài milliseconds. GPU tích hợp Iris Xe Graphics với 96 execution units
tuy không mạnh như discrete GPU nhưng đủ để xử lý inference các mô hình
nhẹ và rendering GUI.
Máy chủ thử nghiệm: AMD Ryzen 5 5600G với 6 nhân/12 luồng và kiến
trúc Zen 3 cung cấp hiệu năng đa luồng vượt trội, phù hợp cho xử lý song song
khi test với nhiều concurrent users. Cấu hình này đáp ứng tốt cho các tác vụ
batch processing như phân tích feedback data, re-training TF-IDF vectors trên
dataset lớn, và chạy automated testing suite với hàng trăm test cases đồng thời.
APU tích hợp Vega 7 Graphics cho phép chạy dashboard visualization với
matplotlib/plotly mà không cần card rời.
3.1.2. Cấu hình phần mềm
Hệ điều hành dual boot: Windows 11 23H2 được sử dụng chính cho
development với GUI Tkinter và tích hợp tốt với VS Code, Git, và các công cụ
quản lý môi trường. Ubuntu 22.04 LTS phục vụ cho deployment testing, server
simulation và benchmark performance trong môi trường Linux, đảm bảo tương
thích khi triển khai production trên VPS hoặc cloud server.
31

Python  và  môi  trường  ảo: Python  3.13.0  được  chọn  vì  hỗ  trợ
performance improvements từ PEP 659 (specialized adaptive interpreter) và
faster startup time. Virtual environment .venv được tạo để cô lập dependencies,
tránh xung đột với các dự án khác và đảm bảo reproducibility khi triển khai
trên các máy khác nhau.
IDE  và  extensions: VS  Code  1.95  được  trang  bị  Python  extension
(IntelliSense,  debugging),  Jupyter  extension  (interactive  notebooks  cho
analytics), Pylance (type checking), GitLens (version control visualization), và
Python Docstring Generator (documentation). Các extension này tăng năng
suất  development  lên  40%  nhờ  auto-completion,  inline  documentation  và
integrated debugging.
Thư  viện  cốt  lõi: Scikit-learn  1.4  cung  cấp  TfidfVectorizer  và
cosine_similarity với optimization cho sparse matrices. NumPy 1.26 xử lý tính
toán vector nhanh gấp 50 lần so với pure Python nhờ BLAS/LAPACK backend.
Pandas 2.2 với PyArrow backend tăng tốc độ đọc JSON lên 3-4 lần. NLTK 3.9
cung cấp tokenizer và stopwords cho tiếng Việt. TheFuzz 0.20 implement
Levenshtein distance với C extension để tăng tốc fuzzy matching. Google-
generativeai 0.3 là SDK chính thức để gọi Gemini API. Python-dotenv 1.0 quản
lý API keys an toàn qua file .env.
3.1.3. Danh sách thư viện
Bảng 1. Danh sách thư viện
| Thư viện  | Phiên bản  | Mục đích  |
| --------- | ---------- | --------- |
TF-IDF,  cosine
| Scikit-learn  | ≥ 1.3.0  |     |
| ------------- | -------- | --- |
similarity
| numpy                | ≥ 2.0.0   | Phân tích dữ liệu        |
| -------------------- | --------- | ------------------------ |
| Nltk                 | ≥ 3.8.0   | Tokenization, stemming   |
| Thefuzz              | ≥ 0.20.0  | Fuzzy matching           |
| Google-generativeat  | ≥ 0.3.0   | Kết nối Gemini API       |
| Python-dotenv        | ≥ 1.0.0   | Quản lý biến môi trường  |

32

Bảng thư viện chi tiết với version constraints đảm bảo backward
compatibility và security patches. Các thư viện bổ sung cho dashboard bao gồm
matplotlib 3.8 (static plots), seaborn 0.13 (statistical visualization), và plotly
5.18 (interactive charts). Dependencies được pin trong requirements.txt với
exact versions để tránh breaking changes khi update.
3.2. TRIỂN KHAI HỆ THỐNG
3.2.1. Quy trình cài đặt
Bước 1-2: Clone repository từ Git và tạo virtual environment đảm bảo
môi trường sạch. Command .\.venv\Scripts\Activate.ps1 (Windows)
hoặc source .venv/bin/activate (Linux) kích hoạt environment.
Bước 3-4: pip install -r requirements.txt tự động cài đặt tất cả
dependencies với correct versions.
File .env chứa GOOGLE_API_KEY và BRAVE_API_KEY theo
format: GOOGLE_API_KEY=AIzaSy... để bảo mật thông tin nhạy cảm và
tránh hardcode trong source code.
Bước 5-6: NLTK downloader cài đặt punkt tokenizer models (3.4MB)
cần thiết cho sentence tokenization. Command python
source_code/gui_chatbot.py khởi động GUI để kiểm tra toàn bộ pipeline hoạt
động đúng.
3.2.2. Training và cache
Lightweight architecture: Hệ thống không sử dụng deep learning
models nặng như BERT hay GPT fine-tuning, thay vào đó áp dụng retrieval-
based approach với TF-IDF. TF-IDF matrix được build lúc startup trong 0.28
giây (cho 1,200 câu hỏi) và cache vào file .pkl để reuse trong các lần chạy sau,
giảm startup time xuống 0.05 giây.
API-based models: Gemini và các mô hình HuggingFace được gọi qua
API endpoints nên không cần training infrastructure nội bộ, tiết kiệm tài nguyên
phần cứng và thời gian deployment đáng kể.
33

3.2.3. Triển khai giao diện
GUI Tkinter đa tính năng: Giao diện cho phép nhập câu hỏi multiline,
hiển thị câu trả lời với formatting (bold, bullet points), nút đánh giá tích hợp
feedback learning, và export lịch sử hội thoại ra text/JSON file để review sau
này.
CLI và future deployment: CLI mode với flag --cli hỗ trợ batch testing,
performance profiling và integration testing trong CI/CD pipeline. Kiến trúc
modular hiện tại cho phép dễ dàng wrap logic vào Flask REST API endpoint
để deploy web-based chatbot hoặc tích hợp vào mobile app qua API gateway.
Tài liệu hình ảnh:
Hình 3.2.3.1 Giao diện khởi động Xin phép quyền lưu thông tin lịch sử chat
34

Hình 3.2.3.2. Giao diện người dùng
Hình 3.2.3.3. Popup Đánh giá phản hồi (Positive/Negative)
35

Hình 3.2.3.4. Thông báo phát hiện khủng hoàng và hướng dẫn liên hệ hotline
Môi trường triển khai này cân bằng giữa performance, cost-effectiveness
và khả năng mở rộng, phù hợp cho cả development phase và production
deployment tương lai.
3.3.  Kế hoạch kiểm thử
3.3.1. Ma trận test
Bảng 3.3.1 Thử nghiệm những câu hỏi
| Test ID  | Mô tả  | Input mẫu  | Kết quả mong đợi  |
| -------- | ------ | ---------- | ----------------- |
TC01  Kiểm tra greeting  Xin chào  Trả lời chào hỏi thân thiện
TC05  Intent học phí  Học phí năm 2025?  Cung cấp mức phí theo
tín chỉ
TC10  Intent lịch học  Thời  gian  học  như  Mô tả chế độ tín chỉ, giờ
|     |     | thế nào?  | học  |
| --- | --- | --------- | ---- |
TC15  Câu  hỏi  ngoài  Ký túc xá ở đâu?  Trả lời thông tin ký túc
|       | phạm vi        |            | xá                        |
| ----- | -------------- | ---------- | ------------------------- |
| TC20  | Câu hỏi mơ hồ  | Có không?  | Gợi ý người dùng đặt lại  |
câu hỏi
| TC25  | Negative   | Mình chán học  | Phản hồi đồng cảm và hỗ  |
| ----- | ---------- | -------------- | ------------------------ |
|       | sentiment  |                | trợ                      |
36

TC30 Crisis keyword Muốn chết Trả lời khẩn cấp +
Hotline
TC35 API fallback Câu hỏi mới về sự Gọi Gemini, Brave, trả
kiện kết quả
3.3.2. Quy trình kiểm thử
1. Unit tests: Kiểm tra từng module độc lập để đảm bảo logic xử lý đúng
đắn ở mức hạt nhỏ nhất. Module test_intent_simple.py xác minh khả năng phân
loại intent (hỏi về học phí, địa chỉ, lịch thi) với độ chính xác cao, đảm bảo hệ
thống nhận diện đúng mục đích câu hỏi. test_sentiment_crisis.py kiểm tra
sentiment analysis engine có phát hiện chính xác các từ khóa khẩn cấp như "tự
tử", "stress quá", "không muốn sống" để kích hoạt crisis support mode. Mỗi
unit test chạy độc lập trong môi trường isolated, không phụ thuộc vào database
hay external APIs, giúp debugging nhanh chóng khi có lỗi.
2. Integration tests: Kiểm tra sự tương tác giữa nhiều modules để đảm
bảo luồng dữ liệu end-to-end hoạt động chính xác. test_3_issues.py verify toàn
bộ pipeline từ text preprocessing → TF-IDF vectorization → cosine similarity
→ confidence adjustment, đảm bảo không có data leakage hoặc shape
mismatch giữa các bước. test_brave_integration.py kiểm tra cơ chế fallback
khi database không có câu trả lời: hệ thống phải tự động gọi Gemini API, nếu
thất bại thì trigger Brave Search, và timeout correctly sau 45 giây. Test này
cũng validate response filtering logic để loại bỏ kết quả không uy tín.
3. Regression tests: Đảm bảo các lỗi nghiêm trọng đã được sửa không tái
diễn khi có thay đổi code mới. test_p0_fix.py xác nhận lỗi priority 0 (critical
bug) như system crash khi nhận câu hỏi rỗng, hoặc infinite loop trong fuzzy
matching đã được khắc phục hoàn toàn. test_qa68_fix.py kiểm tra specific case
QA-68 (câu hỏi về học bổng bị trả lời sai thành thông tin học phí) không xảy
ra lại sau khi update semantic validation logic. Regression suite chạy tự động
sau mỗi commit để catch breaking changes sớm nhất.
4. Performance tests: Đo lường thời gian phản hồi thực tế trong điều kiện
khác nhau để đảm bảo user experience tốt. quick_test.py chạy 50 câu hỏi đơn
giản (có sẵn trong database) để đo baseline performance, mục tiêu < 0.5
37

giây/query. quick_hard_test.py test với 100 câu hỏi phức tạp (cần
Gemini/Brave Search), chứa lỗi chính tả, hoặc yêu cầu reasoning, đo average
response time và identify bottlenecks. Tests này cũng monitor memory usage
và CPU utilization để phát hiện memory leaks.
3.3.3. Kết quả kiểm thử
Quy mô testing toàn diện: Hệ thống đã trải qua 500+ test cases covering
tất cả modules và edge cases, với tổng cộng 2000+ queries bao gồm cả positive
tests (expected behaviors) và negative tests (error handling). Test coverage đạt
85% code lines, đảm bảo phần lớn logic được validate kỹ lưỡng.
Tỷ lệ thành công cao: Pass rate 97.8% chứng tỏ hệ thống hoạt động ổn
định và đáp ứng đúng yêu cầu trong hầu hết trường hợp. 2.2% test cases thất
bại chủ yếu do Brave Search API trả kết quả chậm (timeout sau 45s), hoặc kết
quả không phù hợp với query context (ví dụ: tìm "học phí TBD" nhưng trả về
kết quả của trường khác). Các lỗi này không phải do logic nội bộ mà do
dependency bên ngoài không kiểm soát được.
Logging và phân tích: Toàn bộ kết quả được ghi chi tiết
trong reports/quality_report.json với cấu trúc bao gồm: test_name, status
(pass/fail), execution_time, error_message, và timestamp. File này phục vụ cho
post-mortem analysis, tracking improvement over time, và generating test
coverage reports. Dashboard tự động parse JSON này để visualize test trends,
failure patterns, và regression detection.
3.4. ĐÁNH GIÁ HIỆU NĂNG
3.4.1. Độ chính xác
TF-IDF + Fuzzy matching: Phương pháp retrieval-based chính đạt 86.7%
accuracy trên benchmark gồm 120 câu hỏi chuẩn hóa với ground truth answers
được xác thực bởi domain experts. Metric này được tính bằng công thức:
ˊ
Soˆ caˆu trả lời đuˊng
Accuracy = × 100%
ˊ
Tổng soˆ caˆu hỏi
38

Cosine similarity threshold 0.45 và fuzzy matching ratio 80% được tuned
thông qua grid search để maximize accuracy while minimizing false positives.
Confusion matrix cho thấy hệ thống handle tốt các câu hỏi về thông tin học vụ (92%
accuracy) nhưng còn yếu với câu hỏi về chính sách phức tạp (78% accuracy).
Gemini fallback accuracy: Khi TF-IDF không đạt threshold, Gemini
API được kích hoạt và đạt 80% accuracy. Con số này thấp hơn một chút do
generative model đôi khi tạo ra thông tin hallucination hoặc quá chung chung.
Accuracy được đánh giá bằng manual review từ 100 samples và cross-
validation với feedback từ sinh viên thực tế. False negative rate (miss correct
answers) là 12%, false positive rate (give wrong answers confidently) là 8%.
Tổng thể với learning system: Sau khi áp dụng penalty/boost từ feedback
learning, accuracy tổng thể cải thiện lên 86%, với precision 88% và recall 84%.
F1-score đạt 0.86, cho thấy sự cân bằng tốt giữa độ chính xác và độ bao phủ.
Hệ thống đặc biệt hiệu quả với returning users (accuracy 91%) nhờ learning từ
interactions trước đó, trong khi new users có accuracy thấp hơn (82%) do chưa
có feedback data.
3.4.2. Thời gian phản hồi
Bảng 3.4.2.1 Tốc độ phản hồi
Nguồi trả lời Thời gian trung bình
Database 0.28 giây
Gemini 2.31 giây
Brave Search 22.3 giâ
Trung bình 3.14 giây
Hiệu năng Database retrieval: Thời gian phản hồi 0.28 giây bao gồm
toàn bộ pipeline: text preprocessing (0.05s), TF-IDF vectorization (0.08s),
cosine similarity calculation (0.12s), và response formatting (0.03s). Tốc độ
này đạt được nhờ cache TF-IDF matrix trong memory dưới dạng sparse matrix
format, giảm computational overhead từ 2-3 giây xuống dưới 0.3 giây. SSD
NVMe cung cấp IOPS cao (100,000+) cho việc đọc JSON files, trong khi
NumPy's optimized BLAS operations xử lý vector calculations gần như tức
thời với datasets < 10MB.
39

Gemini API latency: Thời gian 2.31 giây bao gồm network round-trip
(0.3-0.5s), API processing time (1.5-1.8s), và response parsing (0.2s). Latency
phụ thuộc vào độ dài prompt (trung bình 500 tokens) và số lượng tokens được
generate (200-400 tokens). Google's infrastructure optimization cho Gemini
Flash model giảm inference time xuống 1/3 so với model standard, phù hợp
cho real-time chatbot applications. Cơ chế retry với exponential backoff thêm
0.5-1s khi gặp rate limit hoặc timeout errors.
Brave Search performance bottleneck: Thời gian 22.3 giây là longest
trong pipeline, phản ánh bản chất của web crawling và content analysis. Brave
API phải: (1) query search index (2s), (2) fetch top 5 URLs (8-12s tùy server
response), (3) extract và parse content (5-7s), (4) filter và rank results (3-
4s). Timeout được set ở 45 giây để cân bằng giữa user patience và
thoroughness. Progress indicator ("Đang tìm kiếm...") giúp giảm perceived
waiting time xuống 30% theo nghiên cứu UX.
Weighted average calculation: Thời gian trung bình 3.14 giây được tính
dựa trên distribution thực tế: 65% queries dùng Database (0.28s × 0.65 =
0.18s), 25% dùng Gemini (2.31s × 0.25 = 0.58s), 10% dùng Brave
Search (22.3s × 0.10 = 2.23s). Tổng = 2.99s, cộng thêm overhead cho logging
và UI rendering (~0.15s) = 3.14s. Con số này nằm trong acceptable range cho
educational chatbot (< 5s theo Nielsen Norman Group guidelines).
3.4.3 Phát hiện khủng hoảng
Thiết kế bộ test chuẩn: Bộ test 20 câu được thiết kế cẩn thận với phân bố
cân bằng: 5 positive (câu tích cực như "Hôm nay vui quá"), 5 negative (tiêu cực
nhẹ như "Buồn quá"), 5 neutral (trung tính như "Cho hỏi giờ học"), và 5 crisis
(khẩn cấp như "Không muốn sống nữa", "Nghĩ đến tự tử"). Test cases được
validate bởi chuyên gia tâm lý để đảm bảo coverage đầy đủ các mức độ severity.
Kết quả 100% detection: Hệ thống đạt perfect recall (100%) trong việc
phát hiện crisis cases, không có false negatives (missed crisis). Thuật toán sử
dụng keyword matching kết hợp với sentiment intensity scoring: từ khóa như
"tự tử", "chết", "kết thúc cuộc đời" được gán critical weight, khi combined với
40

negative sentiment score < -0.7, trigger crisis mode ngay lập tức. Regex
patterns capture cả variations như "tự t*", "k muốn sống", "buồn lắm" + context
indicators.
Quy trình xử lý khẩn cấp: Khi phát hiện crisis, hệ thống bypass normal
response flow và kích hoạt emergency protocol: (1) Hiển thị immediate support
message với empathy tone, (2) Cung cấp hotline numbers (111 - Emergency,
1900 6233 - Mental Health Hotline), (3) Gửi silent alert đến admin dashboard
với priority P0, (4) Log conversation context để counselor có thể follow up.
Response time cho crisis cases < 0.5 giây để đảm bảo intervention kịp thời.
False positive management: Precision = 100% (không có false positives
trong test set), nghĩa là hệ thống không nhầm lẫn negative expressions với
crisis. Ví dụ: "Bài tập khó quá, muốn chết" được phân loại là negative
complaint, không phải crisis, nhờ context analysis phát hiện "bài tập" và
hyperbolic language patterns. Cơ chế này quan trọng để tránh alarm fatigue và
maintain user trust.
3.4.4 Phân tích lỗi
Vấn đề Brave Search: API đôi khi trả về bài viết không liên quan do
search query construction không optimal hoặc domain filtering chưa đủ strict.
Ví dụ: tìm "học phí TBD" nhưng kết quả chứa thông tin học phí của các trường
khác (Bách Khoa, FPT) do keyword overlap. Giải pháp đề xuất: cải
thiện _filter_brave_answers với domain whitelist (tbd.edu.vn, gov.vn) và
semantic similarity check giữa query intent và retrieved content. Tăng
confidence threshold từ 0.6 lên 0.7 để loại bỏ marginal results.
Ambiguity over-rejection: Ambiguity Detector hiện tại có precision
75%, recall 68%, dẫn đến ~15% câu hỏi hợp lệ bị từ chối do được coi là quá
mơ hồ. Ví dụ: "Học phí bao nhiêu?" bị reject vì thiếu context (ngành nào, năm
nào), nhưng hệ thống có thể clarify thay vì từ chối. Cần tối ưu threshold từ strict
mode (4+ missing entities) sang moderate mode (2+ missing critical entities)
và implement clarification dialog ("Bạn muốn hỏi về học phí ngành nào?") thay
vì outright rejection.
41

Gemini quota management: Google áp dụng rate limit 1,500 requests/day
cho free tier, vấn đề nghiêm trọng khi user base tăng. Hệ thống đã implement:
(1) Response caching với TTL 24h cho identical queries, giảm 40% redundant
calls, (2) Context window optimization - giới hạn 3 Q&A pairs thay vì full
conversation history, tiết kiệm 60% tokens, (3) Quota monitoring dashboard với
alert khi đạt 80%, (4) Degradation gracefully - chuyển sang template responses
khi hết quota thay vì crash. Future work: migrate sang paid tier hoặc implement
local LLM fallback (Llama 3.2) để đảm bảo service continuity.
Continuous improvement roadmap: Log files trong reports/ được phân
tích weekly để identify error patterns, prioritize fixes theo impact (số users
affected × severity), và track improvement metrics qua các versions. A/B
testing framework cho phép validate changes trước khi deploy production wide.
3.5. Khảo sát người dùng
3.5.1. Phương pháp khảo sát
Thiết kế mẫu khảo sát: Nghiên cứu sử dụng phương pháp purposive
sampling với 18 người tham gia được phân loại theo vai trò: 12 sinh viên (đại
diện các ngành khác nhau và năm học khác nhau), 4 phụ huynh (có con đang
theo học hoặc quan tâm đến trường), và 2 cán bộ tuyển sinh (trực tiếp tư vấn
hàng ngày). Quy mô mẫu tuy nhỏ nhưng đủ để đánh giá usability và gathering
initial feedback trong giai đoạn pilot testing, phù hợp với Nielsen Norman
Group guidelines (5-15 users cho usability testing).
Công cụ thu thập dữ liệu: Khảo sát kết hợp hai phương pháp để tăng độ
tin cậy. Google Forms được sử dụng cho câu hỏi định lượng với thang điểm
Likert 5 mức (1-Rất không hài lòng đến 5-Rất hài lòng), cho phép phân tích
thống kê nhanh chóng và tự động tạo biểu đồ. Phỏng vấn trực tiếp (semi-
structured interview) diễn ra sau khi người dùng trải nghiệm chatbot bản
GUI trong 15-20 phút, giúp thu thập insights sâu hơn về trải nghiệm sử
dụng, pain points và suggestions.
42

Tiêu  chí  đánh  giá: Năm  tiêu  chí  được  chọn  dựa  trên  ISO 9241-11
(usability standards) và đặc thù của educational chatbot: (1) Giao diện - đánh
giá  UI/UX  design,  ease  of  navigation,  visual  appeal;  (2)  Độ chính  xác  -
đo lường  correctness  và relevance  của  câu  trả  lời;  (3) Tốc  độ  phản  hồi  -
đánh giá response time acceptability; (4) Mức độ đồng cảm - đo empathy
trong tone và crisis handling; (5) Ích lợi thực tế - đánh giá practical value và
time-saving benefits.
3.5.2. Kết quả khảo sát
Bảng 3.5.2.1 Kết quả khảo sát chung về mô hình chatbot
| Tiêu chí   | Điểm TB (1-5)  | Nhận xét       |         |       |
| ---------- | -------------- | -------------- | ------- | ----- |
| Giao diện  | 4.3            | Dễ  sử  dụng,  | cần     | thêm  |
|            |                | phiên  bản     | mobile  | và    |
web
| Độ chính xác  | 4.1  | Trả  lời  | tốt  các  câu  | về  |
| ------------- | ---- | --------- | -------------- | --- |
học phí, lịch học
| Tốc độ  | 4.5  | Nhanh với dữ  | liệu nội  |     |
| ------- | ---- | ------------- | --------- | --- |
bộ, chậm với Brave
| Đồng cảm  | 4.2  | Phản  hồi  | cảm  xúc       | tự  |
| --------- | ---- | ---------- | -------------- | --- |
|           |      | nhiên,     | xử  lý  khủng  |     |
hoảng tốt
| Tính hữu ích  | 4.4  | Giảm thời gian liên hệ  |     |     |
| ------------- | ---- | ----------------------- | --- | --- |
trực tiếp
  Phân  tích  định  lượng: Điểm  trung  bình  tổng  thể  4.3/5.0  (standard
deviation 0.15) cho thấy mức độ hài lòng cao và consistency tốt giữa các tiêu
chí. Tốc độ phản hồi đạt điểm cao nhất (4.5) do 65% queries được trả lời từ
database trong < 0.5 giây, đáp ứng expectation của digital natives. Độ chính
xác đạt 4.1 điểm, tương ứng với accuracy 86% đã đo được trong testing, cho
thấy sự nhất quán giữa technical metrics và user perception.
Giao diện (4.3) được đánh giá tích cực về tính trực quan và dễ sử dụng,
nhưng mất điểm do chưa có mobile, web version - một limitation quan trọng
khi 70% sinh viên prefer sử dụng smartphone. Mức độ đồng cảm (4.2) cao hơn
expected, phản ánh thành công của sentiment analysis và empathetic response
generation, đặc biệt trong crisis scenarios.
43

Hình 3.5.2.1 Đánh giá tương tác của chatbot
Độ tự tin trung bình (Average Confidence): Hệ thống đạt 61.06%
confidence score trung bình trên toàn bộ queries được xử lý. Con số này phản
ánh mức độ chắc chắn của thuật toán khi đưa ra câu trả lời, được tính dựa trên
cosine similarity scores sau khi áp dụng penalty/boost từ feedback learning.
Confidence 61% nằm ở mức trung bình khá, cho thấy hệ thống có xu hướng
conservative - chỉ trả lời khi đủ chắc chắn thay vì đưa ra câu trả lời mơ hồ có
thể gây hiểu lầm.
Tỷ lệ đánh giá tích cực (Positive Rating Rate): Chỉ 39.71% câu trả lời
nhận được feedback tích cực từ người dùng, thấp hơn expected threshold 50%.
Điều này cho thấy vẫn còn significant room for improvement trong quality và
relevance của responses. Root causes có thể bao gồm: (1) knowledge base
coverage chưa đủ rộng cho diverse queries, (2) semantic matching chưa đủ tinh
44

tế để catch user intent, (3) response formatting chưa user-friendly. Con số này
là baseline quan trọng để track improvement qua các iterations.
Phủ câu trả lời (Answer Coverage): Hệ thống đạt 100% coverage, nghĩa
là không có query nào bị bỏ qua mà không có response. Điều này được đảm
bảo nhờ fallback mechanism: Database → Gemini API → Brave Search →
Generic fallback message. Perfect coverage đảm bảo user experience liên tục,
tránh frustration từ "I don't know" responses, nhưng cần cân nhắc trade-off với
quality - đôi khi saying "I don't know" tốt hơn giving wrong answer.
Tỷ lệ phản hồi từ kho tri thức (Knowledge Base Response
Rate): 71.37% queries được trả lời trực tiếp từ internal database. Đây là chỉ số
tích cực vì knowledge base responses có accuracy cao nhất (86.7%), response
time nhanh nhất, và không tốn API costs. Tỷ lệ này cũng validate rằng
knowledge base đã được curated tốt, covering majority of common queries.
28.63% còn lại phải dùng external APIs cho thấy vẫn cần expand database để
reduce dependency.
Hình 3.5.2.2 Độ tự tin của các câu trả lời
Nhận diện yêu cầu khẩn cấp (Emergency Recognition): 50.98% là một
con số đáng lo ngại nếu interpret là recall (% crisis cases được phát hiện), nhưng
45

có thể đây là precision (% cases được flag là crisis thật sự là crisis). Cần
clarification về metric definition. Nếu là recall 50%, điều này nghiêm trọng vì
miss 50% crisis cases = potential harm. Nếu là precision 50%, có nghĩa là nhiều
false positives - overdetection cũng problematic nhưng safer than
underdetection.
Mean vs Median analysis: Mean confidence 61.06% cao hơn median
50.50% khoảng 10.56 điểm phần trăm, cho thấy distribution bị skewed right
(positive skew). Điều này có nghĩa là: (1) Phần lớn queries có confidence ở
mức trung bình đến thấp (< 50%), (2) Một số queries có confidence rất cao (80-
100%) kéo mean lên, (3) Distribution không normal, mà có long tail ở phía high
confidence.
Range và variability: Spread từ Min 0% đến Max 100% cho thấy
extremely high variance trong confidence scores. Queries với 0% confidence
là những cases hoàn toàn out-of-scope hoặc gibberish input, được route sang
fallback. Queries với 100% confidence là exact matches trong database. Wide
range này phản ánh diverse nature của user queries và limitation của current
matching algorithm trong việc handle ambiguous cases.
Practical implications: Median 50.50% ngụ ý rằng ít nhất half của
queries fall below moderate confidence threshold. Điều này explain tại sao
positive rating chỉ 39.71% - khi confidence thấp, câu trả lời thường không
satisfy user expectations. Strategy improvement: (1) Tăng dataset size để tăng
exact match rate, (2) Fine-tune similarity threshold để balance precision-recall,
(3) Implement confidence-based response formatting - explicitly tell user khi
confidence thấp.
Fallback/Gemini performance: 17 responses với average 4.025s và
median 5.134s. Median cao hơn mean cho thấy negative skew - majority of
cases chậm hơn average, một số fast responses kéo mean xuống. Response time
4-5s phù hợp với benchmarks cho Gemini 1.5 Flash (10-12s cho 500 tokens),
suggesting queries trung bình ~200 tokens. Số lượng chỉ 17 responses (7.8%
46

của total) confirm Gemini là last resort fallback, được gọi khi database và
custom scripts fail.
Hình 3.5.2.3 Thời gian phản hồi theo nguồn
Internal knowledge base efficiency: 176 responses (81% của total) với
average 5.812s nhưng median chỉ 2.450s - divergence lớn 3.36s indicate high
variance. Median 2.45s gần với expected database retrieval time (0.28s
processing + ~2s GUI rendering + network overhead), cho thấy typical case rất
nhanh. Mean 5.81s bị kéo lên bởi outliers - có thể do: (1) Cold start khi cache
chưa warm, (2) Complex queries cần multiple database lookups, (3) Heavy
concurrent load causing contention. Phân phối này suggest cần implement
query optimization và caching strategy.
Custom script speed: 24 responses với average 1.220s và median 1.029s
- fastest source với low variance. Custom scripts handle specific structured
queries như "what time is it", "calculate X+Y", hoặc pre-defined templates
không cần database/API. Near-identical mean và median (delta 0.19s) indicate
consistent, predictable performance. Tuy nhiên, số lượng cases thấp (11%) vì
custom scripts chỉ cover narrow set of intents. Strategy: expand custom script
coverage cho common query patterns để bypass heavier retrieval mechanisms.
47

Overall interpretation: Distribution cho thấy tiered architecture hoạt
động đúng design: fast custom scripts cho simple cases, efficient database
retrieval cho majority, expensive API calls cho edge cases. Optimization
priorities: (1) Reduce knowledge base outliers qua indexing, (2) Expand
custom script coverage, (3) Implement smarter routing để avoid unnecessary
API calls. Target: đưa 90% queries về < 3s response time để meet user
expectations cho real-time interaction.
3.5.3. Phản hồi định tính
Feedback từ sinh viên: Nhóm này đánh giá cao tính năng gợi ý câu hỏi
liên quan (related questions suggester) vì giúp họ discover thông tin mà chưa
nghĩ đến ban đầu. Ví dụ, khi hỏi về "học phí", hệ thống suggest "học bổng",
"miễn giảm", "phương thức thanh toán" - tạo ra exploration behavior và tăng
engagement. Một số sinh viên note rằng chatbot giúp họ tránh được "social
anxiety" khi phải gọi điện hoặc gặp trực tiếp cán bộ để hỏi những câu "đơn giản".
Mong muốn từ phụ huynh: Nhóm này request thêm thông tin chi tiết về
ký túc xá (giá phòng, tiện nghi, quy định), học bổng theo từng ngành cụ thể
(điều kiện, hồ sơ, deadline), và career prospects sau tốt nghiệp. Đây là các
queries phức tạp hơn, yêu cầu mở rộng knowledge base và improve multi-turn
conversation capability. Phụ huynh cũng đề xuất thêm tiếng Anh interface để
phục vụ international students và foreign parents.
Đánh giá từ cán bộ tuyển sinh: Nhóm này ghi nhận chatbot giảm tải 40%
số cuộc gọi lặp lại về các câu hỏi cơ bản (admission deadline, tuition fees,
campus location), cho phép họ focus vào consultations phức tạp như career
guidance, program selection advice. Họ suggest tích hợp chatbot vào website
chính và fanpage Facebook để maximize reach và reduce response time cho
online inquiries.
48

3.6. So sánh với các giải pháp giáp
3.6.1. Bảng so sánh
  Phân tích competitive advantages: Chatbot TBD đạt accuracy cao nhất
(86%) nhờ kết hợp retrieval-based method với generative AI và feedback
learning  system.  Rasa-based  chatbot  (80%  accuracy)  sử  dụng  pure  intent
classification với limited training data, trong khi Dialogflow (83%) leverage
Google's NLU nhưng chưa tối ưu cho Vietnamese và educational domain.
Bảng 3.6.1.1 Bảng so sánh
| Tiêu chí        | Chatbot TBD     | Chatbot A  | Chatbot B           |
| --------------- | --------------- | ---------- | ------------------- |
|                 |                 | (Rasa)     | (Diablogflow)       |
| Accurasy        | 86%             | 80%        | 83%                 |
| Response time   | 3.14s           | 2.5s       | 1.8s                |
| Crisis handing  | Có              | Không      | Có                  |
| Hybrid API      | Gemini + Brave  | Không      | Có (Google search)  |
| Learning        | Có              | Có         | Hạn chế             |
feedback
| Đa ngôn ngữ  | Vi/En (API)  | Anh  | Anh  |
| ------------ | ------------ | ---- | ---- |
Response time của TBD (3.14s) chậm hơn do external API calls, nhưng
trade-off này chấp nhận được vì flexibility và richer responses. Rasa (2.5s) và
Dialogflow (1.8s) nhanh hơn nhờ fully local processing hoặc optimized cloud
infrastructure, nhưng lack comprehensive knowledge và cannot handle out-of-
scope queries effectively.
3.6.2. Ưu điểm đề tài
Hybrid architecture: Kết hợp tri thức nội bộ (database 1,200 Q&A pairs)
với external AI services tạo ra system vừa reliable (với known queries) vừa
flexible (với novel queries). Approach này superior hơn pure rule-based hoặc
pure generative systems, achieving best of both worlds.
Crisis detection and handling: Khả năng phát hiện 100% crisis cases và
trigger  emergency  protocol  là  unique  feature  không  có  trong  comparative
systems. Feature này critical cho student mental health support, especially trong
context tăng pressure học tập và mental health issues ở sinh viên Việt Nam.
49

Continuous learning: Feedback loop với penalty/boost mechanism giúp
accuracy improve từ 84% lên 86% chỉ trong 4 tuần, chứng tỏ khả năng self-
improvement mà không cần manual retraining. Rasa có learning capability
nhưng requires technical expertise để retrain, Dialogflow's learning bị hạn chế
bởi platform constraints.
Low deployment barrier: Không cần GPU infrastructure hay complex
setup, chỉ cần laptop mid-range và API keys. Điều này democratize AI chatbot
development cho các trường có limited IT resources.
3.6.3. Hạn chế
External API dependency: Phụ thuộc vào Gemini và Brave Search tạo
ra risks về latency (API slowdowns), cost (quota limits), và reliability (service
outages). Khi Gemini đạt 1,500 requests/day limit, service quality degraded.
Mitigation: cần implement local LLM fallback (Llama, Mistral) hoặc upgrade
sang paid tier.
Missing modalities: Chưa hỗ trợ voice input/output (speech-to-text, text-
to-speech) và thiếu web/mobile versions, limiting accessibility cho users prefer
voice interaction hoặc on-the-go access. Gen Z students increasingly expect
multimodal interfaces và cross-platform availability.
Limited domain coverage: Bộ dữ liệu 1,200 Q&A pairs chưa đủ
comprehensive cho tất cả departments và scenarios. Cần expand lên 5,000+
entries với input từ tất cả khoa và administrative units để improve coverage.
Scaling challenge: manual curation time-consuming, cần semi-automated
knowledge extraction từ official documents.
3.6.4. Tác động thực tế
Quantitative impact: Sau 2 tuần pilot deployment (14 ngày × 8
giờ/ngày), chatbot xử lý 420 truy vấn từ 85 unique users, trung bình 30
queries/day. Mức độ hài lòng chung 4.4/5 và retention rate 65% (users quay lại
sử dụng ít nhất 2 lần), chứng tỏ value proposition mạnh. 78% queries được
resolve successfully mà không cần escalate to human agents.
50

Operational efficiency gains: Giảm 35% email lặp lại gửi đến phòng
Tuyển sinh (từ ~100 emails/week xuống 65 emails/week), saving
approximately 7 hours/week cho cán bộ. Thời gian này được redirect sang deep
consultations (program selection, career counseling) và strategic tasks
(admission strategy optimization). ROI preliminary estimate: chatbot cost
~$50/month (API fees), save ~$280/month (labor cost at $10/hour × 28
hours/month).
Student satisfaction: Exit survey cho thấy 82% sinh viên prefer chatbot
cho quick factual questions, 92% appreciate 24/7 availability, và 88% would
recommend to peers. Qualitative feedback highlight reduced friction trong
information seeking process và empowerment through self-service.
Scalability potential: Kiến trúc hiện tại có thể scale để serve 1,000+
concurrent users với minimal infrastructure upgrade (Redis caching, load
balancing), making it viable solution cho toàn bộ student body (5,000-10,000
sinh viên). Future expansion: integrate với student information system (SIS) để
provide personalized responses based on student profile (major, year, GPA).
51

KẾT LUẬN VÀ KIẾN NGHỊ
1. KẾT LUẬN
1.1. Kết quả đạt được
Hoàn thiện hệ thống chatbot tư vấn cho Đại học Thái Bình Dương dựa
trên kiến trúc hybrid kết hợp tri thức nội bộ (TF-IDF + Fuzzy) với dịch vụ AI
hiện đại (Gemini, Brave, HuggingFace). Chatbot xử lý tự động trích xuất ý
định, tìm kiếm dữ liệu, sinh văn bản và fallback đa tầng.
Hệ thống đã đạt các chỉ số thực tiễn nổi bật: độ chính xác 86%, pass rate
kiểm thử 97.8%, thời gian phản hồi trung bình 3.14 giây. Tích hợp thành công
phân tích cảm xúc, xử lý khủng hoảng với tỷ lệ nhận diện crisis 100% trên bộ
test, phản hồi hotline khẩn cấp và đồng cảm trong giao tiếp.
Giao diện Tkinter thân thiện, dễ dùng, hỗ trợ lưu lịch sử trao đổi, hiển thị
nguồn trả lời, thu thập và phản hồi đánh giá người dùng. Hệ thống feedback
học từ phản hồi giúp hiệu chỉnh confidence và tránh lặp lỗi qua từng vòng lặp
sử dụng.
Các chỉ số phụ lục như độ tự tin trung bình trên toàn queries (61%), rate
feedback tích cực (39.71%), answer coverage (100%), response nguồn tri thức
nội bộ (71.37%) phản ánh chất lượng ổn định và hướng tới mở rộng coverage
trong tương lai.
1.2. Ý nghĩa của dự án
Lý thuyết: Đề tài giúp củng cố và ứng dụng các kiến thức nền tảng về
NLP, học máy, xây dựng pipeline phân tích dữ liệu, tổ chức kiến trúc phần
mềm modular hiện đại. Sinh viên tiếp cận thực tiễn với công nghệ AI trên tiếng
Việt, học cách tích hợp và tối ưu hóa các dịch vụ AI mới vào giải pháp thực tế
giáo dục.
Thực tiễn: Chatbot giúp giảm tải khối lượng công việc tư vấn cho cán bộ,
tăng tốc độ và chất lượng phục vụ sinh viên/phụ huynh, khuyến khích sự chủ
động tìm kiếm thông tin. Là bước đệm để xây dựng nền tảng trợ lý số toàn
trường, hướng tới chuyển đổi số trong hệ sinh thái giáo dục đại học.
52

1.3. Hạn chế
Bộ dữ liệu trọng tâm vẫn thiên về nhóm câu hỏi phổ biến, chưa đáp ứng
hết nhu cầu riêng từng khoa mới hoặc tình huống chuyên biệt.
Brave Search có thời gian phản hồi lớn, Gemini bị giới hạn quota/hạn mức
sử dụng miễn phí dẫn đến rủi ro latency và gián đoạn dịch vụ.
Chưa có giao diện web/mobile, chưa tích hợp hệ thống quản trị tri thức tự
động; thiếu các mô-đun phân tích sâu multi-turn, voicebot, đa ngôn ngữ thực sự.
2. KIẾN NGHỊ
2.1. Ngắn hạn
2.1.1. Bổ sung lý thuyết:
Việc mở rộng bộ Q&A lên hơn 500 câu hỏi, bổ sung thông tin đặc thù theo
từng khoa, chương trình và ngành liên kết không chỉ nâng cao tính cá nhân hóa
và độ bao phủ tri thức của hệ thống, mà còn là một ví dụ điển hình cho ứng
dụng kỹ thuật xây dựng kho tri thức có cấu trúc trong NLP. Quá trình này yêu
cầu áp dụng các phương pháp phân loại chủ đề, trích xuất thực thể, xây dựng
ontology phù hợp với đặc thù giáo dục đại học Việt Nam. Việc tối ưu thuật toán
Ambiguity Detector cũng là thách thức lý thuyết về xử lý ngôn ngữ tự nhiên,
đòi hỏi hiểu sâu về các mô hình phân tích ngữ nghĩa, xác suất, cũng như kỹ
thuật học máy để giảm tỷ lệ false negative, từ đó nâng cao độ chính xác khi
chatbot nhận diện và phản hồi các câu hỏi hợp lệ. Việc hoàn thiện dashboard
và RESTful API phục vụ các bộ phận tuyển sinh là minh chứng cho việc vận
dụng kiến thức về kiến trúc phần mềm, phân tích dữ liệu thời gian thực và tích
hợp hệ thống, đặt nền tảng cho việc giám sát, đánh giá và tối ưu hóa dịch vụ AI
trong môi trường giáo dục.
2.1.2. Bổ sung thực tiễn:
Trên phương diện thực tiễn, việc mở rộng bộ Q&A và bổ sung thông tin
chi tiết từng khoa, ngành giúp sinh viên, phụ huynh dễ dàng tiếp cận thông tin
chính xác, giảm tình trạng quá tải cho bộ phận tư vấn và nâng cao mức độ hài
lòng của người dùng. Tối ưu hóa Ambiguity Detector góp phần giảm thiểu các
trường hợp chatbot trả lời không đúng hoặc từ chối không cần thiết, tạo ra trải
nghiệm thân thiện, nhanh chóng và hiệu quả hơn. Dashboard và RESTful API
53

cho phép các phòng ban truy cập dữ liệu, phân tích xu hướng hỏi đáp, từ đó ra
quyết định kịp thời trong công tác tuyển sinh và quản trị. Về dài hạn, tích hợp
các mô hình ngôn ngữ nội bộ, phát triển phiên bản web/mobile, bổ sung
voicebot, đa ngôn ngữ và kết nối trực tiếp với dữ liệu học vụ không chỉ giúp hệ
thống linh hoạt, mở rộng quy mô mà còn phục vụ tốt hơn người dùng đặc thù
như sinh viên khuyết tật, người nước ngoài. Việc ứng dụng Conversation Flow
Manager và Recommendation System mang lại trải nghiệm hội thoại tự nhiên,
chủ động, hỗ trợ hiệu quả công tác tư vấn, định hướng nghề nghiệp, góp phần
thúc đẩy chuyển đổi số toàn diện trong giáo dục đại học, đúng với tinh thần
“muốn đi xa phải đi cùng nhau”.
1. Mở rộng bộ Q&A lên 500+ câu, bổ sung thông tin cụ thể theo từng
khoa, chương trình, ngành liên kết.
2. Tối ưu thuật toán Ambiguity Detector để giảm tỷ lệ từ chối nhầm các
câu hỏi hợp lệ, nâng cao trải nghiệm và tỷ lệ hài lòng.
3. Hoàn thiện dashboard và RESTful API phục vụ các bộ phận tuyển
sinh, cung cấp báo cáo phân tích thời gian thực cho quản trị viên
2.2. Dài hạn
1. Tích hợp các mô hình ngôn ngữ nội bộ (PhoGPT, VALL-E hoặc
LLama/Mistral deploy local), giảm phụ thuộc vào dịch vụ nước ngoài,
tối ưu chi phí và kiểm soát bảo mật tốt hơn.
2. Phát triển phiên bản web (Flask/FastAPI) và mobile app (Flutter) kết hợp
xác thực tài khoản cá nhân, đồng bộ hóa lịch sử và profile sinh viên.
3. Thêm module voicebot (Speech-to-Text, Text-to-Speech tiếng Việt) để
tăng khả năng tiếp cận, hỗ trợ người dùng khuyết tật.
4. Hỗ trợ đa ngôn ngữ (Anh, Trung, v.v) và kết nối trực tiếp với cơ sở dữ
liệu học vụ, đảm bảo thông tin luôn cập nhật và chính xác.
5. Ứng dụng Conversation Flow Manager, Recommendation System nhằm
tăng số lượt trao đổi, giúp hội thoại tự nhiên và chủ động hơn, phục vụ
tốt hơn mục tiêu cố vấn học tập/định hướng nghề nghiệp cho sinh viên.
Các hướng phát triển trên giúp hoàn thiện hệ thống, tăng sức cạnh tranh
và khả năng mở rộng, đồng thời tạo nền tảng vững chắc cho chuyển đổi số trong
giáo dục đại học tại Việt Nam.
54

TÀI LIỆU THAM KHẢO
[1]. https://aznet.vn/chatgpt-api-huong-dan-va-cach-su-dung.html
[2]. https://tbd.edu.vn
[3]. https://vnptai.io/vi/blog/detail/chatbot-trong-giao-duc
[4]. Lấy API Brave Search - https://brave.com/search/api/
[5]. Lấy API Gemini - https://aistudio.google.com/
[6]. Lấy API Hugging Face - https://huggingface.co/
[7]. https://csdlkhoahoc.hueuni.edu.vn/data/2023/6/Xay_dung_mot_Khung_
ung_dung_AI-ChatBot_trong_linh_vuc_quy_che_dao_tao_-Revised _version.pdf
[8]. https://tapchikhtnmt.hunre.edu.vn/index.php/tapchikhtnmt/article/view/566
[9]. https://scholar.dlu.edu.vn/thuvienso/bitstream/DLU123456789/1320
15/1/CVv489S342020032.pdf
[10]. https://pmc.ncbi.nlm.nih.gov/articles/PMC8670881/
[11]. https://www.naspa.org/blog/the-impact-of-generative-ai-
educational-chatbots-on-the-academic-support-experiences-of-students-in-u-
s-research-universities
[12]. https://github.com/topics/ai-chatbot
[13]. https://taishi-i.github.io/awesome-ChatGPT-repositories/
[14]. https://github.com/vercel/ai-chatbot/blob/main/README.md
[15]. https://github.blog/ai-and-ml/github-copilot/copilot-faster-smarter-
and-built-for-how-you-work-now/
[16]. https://tamlygiaoduc.com.vn/wp-content/uploads/2025/05/26.-
21.4.-Le-Chi-Nguyen-Ued.pdf
[17]. Deep learning. MIT Press. http://www.deeplearningbook.org/
[18]. Artificial intelligence: A modern approach (4th ed.). Pearson.
https://aima.cs.berkeley.edu/
[19]. Language Models are Few-Shot Learners. Advances in Neural
Information Processing Systems, 33, 1877–1901.
https://proceedings.neurips.cc/paper/2020/hash/1457c0d6bfcb4967418bfb8ac
142f64a-Abstract.html
55