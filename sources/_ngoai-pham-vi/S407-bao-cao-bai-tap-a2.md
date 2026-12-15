<!-- source: S407 | 90-LUU-TRU/HK1-2025-2026/Bai-nop-sinh-vien/A2/Nguyễn Trí Thượng_74802_assignsubmission_file/Bài tập A2/BÁO CÁO BÀI TẬP A2.docx -->
# [S407] BÁO CÁO BÀI TẬP A2.docx

![](data:image/png;base64...)

**BÀI TẬP LỚN**

**ỨNG DỤNG PHÂN LOẠI VĂN BẢN LỌC THƯ RÁC**

**Ngành: Công nghệ thông tin**

**Chuyên ngành: Trí tuệ nhân tạo**

**Học phần: Lập trình cho ai và khoa học dữ liệu**

**Sinh viên thực hiện: Nguyễn Trí Thượng – 230234**

**Mã lớp: 23DTTA1**

**Giảng viên hướng dẫn: TS. PHAN THANH SƠN**

**Khánh hoà - 2025**

**Mục lục**

[**CHƯƠNG I: GIỚI THIỆU VÀ TỔNG QUAN VỀ BÀI TOÁN LỌC TIN NHẮN RÁC** 3](#_Toc211407867)

[**1.** **Giới thiệu** 3](#_Toc211407868)

[**2.** **Phân loại Tin nhắn Rác trong Bối cảnh Xử lý Ngôn ngữ Tự nhiên (NLP)** 3](#_Toc211407869)

[**3.** **Mục tiêu và Cấu trúc của Báo cáo** 3](#_Toc211407870)

[**Chương II: Phân tích Khám phá và Đặc trưng Hóa Dữ liệu** 4](#_Toc211407871)

[**1.** **Mô tả và Thống kê Bộ dữ liệu spam.csv** 4](#_Toc211407872)

[**2.** **Phân tích Chuyên sâu Đặc điểm Ngôn ngữ và Cấu trúc** 5](#_Toc211407873)

[**Chương III: Tiền xử lý Dữ liệu và Kỹ thuật Trích xuất Đặc trưng** 8](#_Toc211407874)

[**1.** **Quy trình Chuẩn hóa và Tiền xử lý Văn bản** 8](#_Toc211407875)

[**2.** **Các Phương pháp Biểu diễn Văn bản** 9](#_Toc211407876)

[**Chương IV: Xây dựng và Huấn luyện các Mô hình Phân loại** 11](#_Toc211407877)

[**Mô hình 1: Bộ lọc Cơ sở Dựa trên Ngưỡng Từ khóa (Baseline Model)** 12](#_Toc211407878)

[**Mô hình 2: Bộ lọc Xác suất Naive Bayes** 12](#_Toc211407879)

[**Chương V: Đánh giá Hiệu suất và So sánh các Mô hình** 13](#_Toc211407880)

[**1.** **Các Thước đo Đánh giá cho Dữ liệu Mất cân bằng** 13](#_Toc211407881)

[**2.** **Phân tích Kết quả Thực nghiệm** 14](#_Toc211407882)

[**3.** **Phân tích So sánh Hiệu suất và Thảo luận** 16](#_Toc211407883)

[**Chương VI: Kết luận và Hướng phát triển Tương lai** 16](#_Toc211407884)

[**1.** **Tóm tắt các Kết quả và Đóng góp chính** 16](#_Toc211407885)

[**2.** **Hạn chế của Nghiên cứu** 17](#_Toc211407886)

[**3.** **Đề xuất các Hướng nghiên cứu và Cải tiến trong Tương lai** 17](#_Toc211407887)

[**Tài liệu tham khảo:** 18](#_Toc211407888)

# **CHƯƠNG I: GIỚI THIỆU VÀ TỔNG QUAN VỀ BÀI TOÁN LỌC TIN NHẮN RÁC**

## Giới thiệu

Trong kỷ nguyên số, tin nhắn SMS đã trở thành một phương tiện giao tiếp phổ biến, song cũng đi kèm với **vấn nạn tin nhắn rác (spam)** gây phiền toái và tiềm ẩn nguy cơ lừa đảo, mất an ninh thông tin. Do đó, việc phát triển các hệ thống phát hiện và lọc tin nhắn rác hiệu quả có ý nghĩa thực tiễn cao để bảo vệ người dùng và cải thiện chất lượng dịch vụ viễn thông. Mục tiêu của báo cáo này là thực hiện phân tích sâu và xây dựng mô hình phân loại tin nhắn SMS thành **spam** và **ham** (hợp lệ) dựa trên bộ dữ liệu *spam.csv*. Qua đó, báo cáo sẽ xác định những đặc điểm cốt lõi của tin nhắn spam và đề xuất các mô hình học máy phù hợp để phân loại chính xác.

## **Phân loại Tin nhắn Rác trong Bối cảnh Xử lý Ngôn ngữ Tự nhiên (NLP)**

Về bản chất, bài toán lọc tin nhắn rác là một ứng dụng điển hình của lĩnh vực Xử lý Ngôn ngữ Tự nhiên (Natural Language Processing - NLP). NLP là một nhánh của Trí tuệ Nhân tạo (AI) tập trung vào việc trang bị cho máy tính khả năng hiểu, diễn giải, xử lý và tạo ra ngôn ngữ của con người một cách có ý nghĩa.

Trong bối cảnh NLP, việc lọc spam được định nghĩa là một bài toán **phân loại văn bản (text classification)**. Cụ thể hơn, đây là một bài toán phân loại nhị phân (binary classification), trong đó mỗi văn bản đầu vào (nội dung tin nhắn SMS) cần được hệ thống tự động gán một trong hai nhãn đã được xác định trước: spam (tin nhắn rác) hoặc ham (tin nhắn hợp pháp, mong muốn). Phân loại văn bản là một nhiệm vụ nền tảng trong NLP, với các ứng dụng trải dài trên nhiều lĩnh vực khác nhau như phân tích cảm xúc của khách hàng, tự động sắp xếp tài liệu theo chủ đề, xây dựng các hệ thống hỏi đáp và chatbot thông minh. Việc giải quyết thành công bài toán này cho thấy khả năng của máy tính trong việc "đọc" và "hiểu" ý nghĩa cũng như mục đích đằng sau một đoạn văn bản.

## Mục tiêu và Cấu trúc của Báo cáo

Mục tiêu chính của báo cáo này là thực hiện một quy trình nghiên cứu có hệ thống để xây dựng và đánh giá so sánh hiệu suất của các mô hình học máy khác nhau, nhằm tìm ra giải pháp tối ưu cho việc lọc tin nhắn rác trên bộ dữ liệu spam.csv.

Để đạt được mục tiêu chính, các mục tiêu cụ thể sau sẽ được thực hiện:

* 1. **Phân tích khám phá dữ liệu (EDA):**

Thực hiện một cuộc phân tích sâu và toàn diện trên bộ dữ liệu để hiểu rõ các đặc điểm thống kê, ngôn ngữ, và cấu trúc giúp phân biệt giữa tin nhắn spam và ham.

* 1. **Tiền xử lý và Trích xuất đặc trưng:** Trình bày và triển khai một quy trình chuẩn hóa văn bản thô và áp dụng kỹ thuật vector hóa TF-IDF để chuyển đổi văn bản thành các đặc trưng số học mà mô hình máy tính có thể hiểu được.
  2. **Xây dựng và So sánh mô hình:** Triển khai ba mô hình với độ phức tạp tăng dần: một bộ lọc dựa trên quy tắc từ khóa đơn giản để làm đường cơ sở (baseline), một bộ phân loại xác suất Naive Bayes, và một bộ phân loại Máy Vector Hỗ trợ (Support Vector Machine - SVM).
  3. **Đánh giá và Kết luận:** Đánh giá hiệu suất của các mô hình bằng các thước đo phù hợp với bối cảnh dữ liệu mất cân bằng (Precision, Recall, F1-Score) và rút ra kết luận về mô hình hiệu quả nhất cho bài toán.

Báo cáo được cấu trúc một cách logic, bắt đầu từ việc giới thiệu bài toán, đi sâu vào phân tích dữ liệu, trình bày các phương pháp luận được áp dụng, báo cáo kết quả thực nghiệm, và cuối cùng là đưa ra kết luận tổng quan cùng các đề xuất cho những nghiên cứu trong tương lai.

# **Chương II: Phân tích Khám phá và Đặc trưng Hóa Dữ liệu**

## Mô tả và Thống kê Bộ dữ liệu spam.csv

Nền tảng của bất kỳ dự án học máy nào là sự thấu hiểu sâu sắc về bộ dữ liệu. Nghiên cứu này sử dụng bộ dữ liệu công khai spam.csv, bao gồm 5572 mẫu tin nhắn SMS được thu thập và gán nhãn thủ công.1 Dữ liệu được cấu trúc dưới dạng tệp CSV (Comma-Separated Values), với hai cột chính có ý nghĩa cho bài toán:

* **Cột v1 (hoặc label):** Chứa nhãn phân loại của tin nhắn, gồm hai giá trị là ham (hợp pháp) và spam (rác).
* **Cột v2 (hoặc message):** Chứa nội dung văn bản thô của tin nhắn.
  Các cột còn lại (v3, v4, v5) chứa rất ít giá trị hoặc dữ liệu không liên quan và do đó đã được loại bỏ trong giai đoạn tiền xử lý để tránh gây nhiễu cho mô hình.1

Phân tích phân bổ lớp (class distribution) cho thấy một đặc điểm quan trọng của bộ dữ liệu: sự mất cân bằng nghiêm trọng. Cụ thể, trong tổng số 5572 tin nhắn, có 4825 tin nhắn ham (chiếm khoảng 86.6%) và chỉ có 747 tin nhắn spam (chiếm khoảng 13.4%).1

Sự mất cân bằng này không chỉ là một đặc điểm thống kê đơn thuần; nó định hình toàn bộ cách tiếp cận và đánh giá mô hình. Một bộ phân loại ngây thơ, nếu chỉ đơn giản dự đoán tất cả các tin nhắn là ham, vẫn có thể đạt được độ chính xác (accuracy) rất cao, lên tới 86.6%. Tuy nhiên, một mô hình như vậy hoàn toàn vô dụng trong thực tế vì nó không thể phát hiện bất kỳ tin nhắn rác nào.1 Điều này cho thấy thước đo độ chính xác không đáng tin cậy và buộc nghiên cứu phải tập trung vào các chỉ số khác có khả năng đánh giá hiệu suất trên lớp thiểu số (lớp

spam), chẳng hạn như Precision và Recall. Đặc điểm này cũng phản ánh một thực tế trong việc thu thập dữ liệu: tin nhắn hợp pháp vốn dĩ luôn chiếm đa số. Do đó, bất kỳ mô hình nào được xây dựng cũng phải được tối ưu hóa để giải quyết nhiệm vụ khó khăn hơn là phát hiện lớp thiểu số.

|  |  |
| --- | --- |
| **Đặc tính** | **Giá trị** |
| Tổng số mẫu | 5572 |
| Số lượng mẫu lớp 'ham' | 4825 (86.6%) |
| Số lượng mẫu lớp 'spam' | 747 (13.4%) |
| Độ dài trung bình tin nhắn 'ham' (số từ) | 14.0 |
| Độ dài trung bình tin nhắn 'spam' (số từ) | 23.6 |
| Độ dài trung bình tin nhắn 'ham' (số ký tự) | 71.5 |
| Độ dài trung bình tin nhắn 'spam' (số ký tự) | 138.9 |

*Bảng tóm tắt mô tả thống kê dữ liệu*

Bảng trên định lượng ngay lập tức hai vấn đề chính: (1) sự mất cân bằng lớp, điều này sẽ là cơ sở cho việc lựa chọn các chỉ số đánh giá phù hợp ở Chương 5, và (2) sự khác biệt rõ rệt về độ dài trung bình, cung cấp một đặc trưng phân biệt tiềm năng để khai thác.

## Phân tích Chuyên sâu Đặc điểm Ngôn ngữ và Cấu trúc

Để xây dựng một bộ lọc hiệu quả, việc hiểu rõ các dấu hiệu ngôn ngữ và cấu trúc giúp phân biệt hai loại tin nhắn là cực kỳ quan trọng.

**2.1. Đặc trưng Nhận dạng của Tin nhắn Rác (Spam)**

Tin nhắn rác thường có bản chất giao dịch, phi cá nhân hóa và được thiết kế để gửi hàng loạt. Ngôn ngữ và cấu trúc của chúng tuân theo các khuôn mẫu dễ nhận biết, nhằm mục đích thao túng tâm lý người nhận.1

* **Từ vựng và Ngữ nghĩa:** Ngôn ngữ trong tin nhắn spam mang tính thuyết phục cao, thường tập trung vào các nhóm từ khóa sau:
* **Phần thưởng & Tiền bạc:** Các từ như free, prize, cash, win, won, claim, award, bonus xuất hiện với tần suất rất cao, đánh vào mong muốn nhận được lợi ích vật chất của người dùng.1 Một ví dụ điển hình từ bộ dữ liệu là:
  *"WINNER!! As a valued network customer you have been selected to receivea 憯900 prize reward! To claim call 09061701461..."*.1
* **Khẩn cấp & Giới hạn:** Các cụm từ như URGENT!, call now, reply, stop, Valid 12 hours only được sử dụng để tạo ra cảm giác cấp bách, thôi thúc người nhận hành động ngay lập tức mà không có thời gian suy nghĩ kỹ lưỡng.1 Ví dụ:
  *"URGENT! You have won a 1 week FREE membership in our 憯100,000 Prize Jackpot!..."*.1
* **Dịch vụ & Đăng ký:** Các từ như subscription, service, mobile, txt, ringtone thường liên quan đến các dịch vụ trả phí ngầm, lừa người dùng đăng ký vào các gói cước tốn kém.1 Ví dụ:
  *"Thanks for your subscription to Ringtone UK your mobile will be charged 憯5/month..."*.1
* **Cấu trúc và Định dạng (Tín hiệu phi ngôn ngữ):** Ngoài từ vựng, cách định dạng tin nhắn spam cũng chứa đựng những dấu hiệu mạnh mẽ:
* **Viết hoa (Capitalization):** Việc lạm dụng chữ in hoa toàn bộ (FREE, URGENT, WINNER) là một chiến thuật phổ biến để thu hút sự chú ý ngay lập tức và tạo cảm giác nhấn mạnh.1
* **Ký tự đặc biệt và Số:** Tin nhắn spam có mật độ cao các ký hiệu tiền tệ (£, $), sử dụng quá mức dấu chấm than (!!!), và chứa các chuỗi số dài như số điện thoại, mã bưu chính, hay mã nhận thưởng.1
* **URL và Liên kết:** Sự hiện diện của các đường dẫn URL, đặc biệt là các liên kết WAP hoặc các tên miền lạ, là một trong những dấu hiệu nhận dạng mạnh mẽ nhất của tin nhắn spam, được thiết kế để dẫn người dùng đến các trang web lừa đảo.1 Ví dụ:
  *"http://wap. xxxmobilemovieclub.com?n=QJKGIGHJJGCBL"*.1
* **Cú pháp:** Hầu hết mọi tin nhắn spam đều kết thúc bằng một lời kêu gọi hành động (Call-to-Action - CTA) rõ ràng, sử dụng cấu trúc câu mệnh lệnh để ra lệnh cho người dùng, chẳng hạn như Text FA to 87121 hoặc To claim call 09061701461.1

**2.2. Đặc trưng Nhận dạng của Tin nhắn Hợp pháp (Ham)**

Trái ngược hoàn toàn với tin nhắn spam, tin nhắn ham có bản chất quan hệ, mang tính cá nhân hóa cao và phản ánh sự đa dạng của giao tiếp giữa người với người.

* **Ngữ điệu và Phong cách:** Giọng văn của tin nhắn ham thường thân mật, đời thường và mang tính đối thoại. Chúng thường là một phần của một cuộc trò chuyện đang diễn ra, dùng để chia sẻ cảm xúc hoặc lên kế hoạch.1 Ví dụ:
  *"I'm gonna be home soon and i don't want to talk about this stuff anymore tonight, k?"*.1
* **Từ vựng và Ngữ pháp:** Ngôn ngữ trong tin nhắn ham rất linh hoạt, không tuân thủ các quy tắc ngữ pháp trang trọng, thể hiện nhu cầu giao tiếp nhanh chóng:
* **Từ viết tắt và Tiếng lóng:** Việc sử dụng các từ như k (ok), u (you), dun (don't), lor, wat là cực kỳ phổ biến.1
* **Lỗi chính tả và ngữ pháp không chuẩn:** Đây là một đặc điểm tự nhiên của phong cách giao tiếp nhanh qua tin nhắn, không phải là dấu hiệu của sự thiếu hiểu biết.1
* **Biểu tượng cảm xúc:** Các ký tự như :) được dùng để truyền tải ngữ điệu và cảm xúc, một yếu tố gần như không bao giờ xuất hiện trong các tin nhắn spam được tạo tự động.1 Ví dụ:
  *"Oh k...i'm watching here:)"*.1
* **Ngữ cảnh và Tính cá nhân hóa:** Ý nghĩa của một tin nhắn ham thường phụ thuộc rất nhiều vào ngữ cảnh đã được thiết lập trước đó giữa người gửi và người nhận.
* **Tham chiếu cá nhân:** Các tin nhắn thường đề cập đến những người hoặc sự kiện cụ thể mà chỉ những người trong cuộc mới biết.1

**Tên riêng:** Sự xuất hiện thường xuyên của các tên riêng như Mark, Will là một dấu hiệu mạnh mẽ cho thấy đây là một cuộc trò chuyện cá nhân.1 Ví dụ:
*"Mark is getting worried. He knows I'm sick when I turn down pizza."*.1

**2.3. Trực quan hóa và Các Phát hiện Chính**

Các phân tích trên có thể được trực quan hóa bằng các công cụ như biểu đồ cột (phân bổ lớp), biểu đồ hộp (so sánh độ dài), và đám mây từ (từ vựng phổ biến). Từ những phân tích này, một phát hiện quan trọng được rút ra: đặc điểm của tin nhắn ham thực chất là sự "vắng mặt" của các đặc điểm spam.

Tin nhắn spam có thể được định nghĩa bởi một tập hợp các quy tắc và đặc điểm tương đối hữu hạn (viết hoa, từ khóa tiền bạc, URL). Ngược lại, không gian của tin nhắn ham là vô cùng rộng lớn, đa dạng và khó dự đoán; chúng có "tính entropic cao".1 Việc xây dựng một hệ thống dựa trên quy tắc để xác định tất cả các dạng tin nhắn

ham là gần như bất khả thi. Điều này dẫn đến một hệ quả quan trọng trong việc xây dựng mô hình: thay vì cố gắng "học" xem một tin nhắn ham trông như thế nào, một cách tiếp cận hiệu quả hơn là học cách nhận ra các tín hiệu của spam. Một tin nhắn sẽ được phân loại là ham theo mặc định nếu nó không chứa đủ các tín hiệu của spam. Cách tiếp cận này củng cố lý do tại sao các mô hình học máy thống kê như Naive Bayes và SVM, vốn xuất sắc trong việc tìm ra ranh giới quyết định dựa trên các đặc trưng phân biệt, lại rất phù hợp với bài toán này.

|  |  |  |  |
| --- | --- | --- | --- |
| Đặc trưng (Feature) | Tin nhắn "Spam" | Tin nhắn "Ham" | Tầm quan trọng cho Phân loại |
| Mục đích | Giao dịch, quảng cáo, lừa đảo | Quan hệ, thông tin, trò chuyện | Rất cao |
| Độ dài trung bình | Thường dài hơn đáng kể | Biến đổi, thường ngắn hơn | Cao |
| Tỷ lệ viết hoa | Cao, đặc biệt ở các từ khóa | Rất thấp, gần như bằng không | Rất cao |
| Tần suất chữ số | Cao (số điện thoại, mã, giá tiền) | Thấp (thường là thời gian, ngày tháng) | Rất cao |
| Ký hiệu tiền tệ | Thường xuyên (£, $) | Rất hiếm | Rất cao |
| Sự hiện diện của URL | Phổ biến | Rất hiếm | Rất cao |
| Từ vựng | Lặp lại, tập trung vào phần thưởng | Thân mật, đa dạng, tiếng lóng, viết tắt | Cao |
| Cấu trúc câu | Mệnh lệnh, câu đơn giản | Câu hỏi, câu phức, đoạn hội thoại | Trung bình |
| Tính cá nhân hóa | Thấp (dùng "you" chung chung) | Cao (tên riêng, ngữ cảnh cụ thể) | Cao |

*Bảng so sánh các đặc trưng cốt lõi giữa tin nhắn Spam và Ham*

Bảng so sánh này đóng vai trò như một bản tóm tắt chiến lược cho giai đoạn kỹ thuật đặc trưng (feature engineering) ở chương tiếp theo. Nó không chỉ liệt kê các khác biệt mà còn trực tiếp gợi ý những đặc trưng nào cần được tạo ra và định lượng hóa để cung cấp tín hiệu cho các mô hình học máy.

# **Chương III: Tiền xử lý Dữ liệu và Kỹ thuật Trích xuất Đặc trưng**

## Quy trình Chuẩn hóa và Tiền xử lý Văn bản

Các mô hình học máy không thể làm việc trực tiếp với dữ liệu văn bản thô. Do đó, bước đầu tiên và quan trọng nhất là tiền xử lý và chuẩn hóa văn bản để chuyển đổi nó thành một định dạng có cấu trúc, sạch sẽ và phù hợp cho việc phân tích.4 Quy trình này bao gồm nhiều bước tuần tự để loại bỏ nhiễu và chuẩn hóa các biến thể ngôn ngữ.

**Các bước tiền xử lý được áp dụng trong nghiên cứu này bao gồm:**

* 1. Chuyển thành chữ thường (Lowercasing): Tất cả các ký tự trong văn bản được chuyển đổi về dạng chữ thường. Điều này đảm bảo tính nhất quán, ví dụ, "FREE", "Free", và "free" sẽ được coi là cùng một từ, giúp giảm độ phức tạp của từ vựng.1
  2. Tách từ (Tokenization): Văn bản sau khi được làm sạch sơ bộ sẽ được tách thành một danh sách các từ hoặc đơn vị ngôn ngữ riêng lẻ, được gọi là "tokens". Đây là bước cơ bản để có thể phân tích văn bản ở cấp độ từ.4
  3. Loại bỏ Ký tự Đặc biệt và Số: Các ký tự không phải là chữ cái (như dấu câu, ký hiệu,...) và các chữ số được loại bỏ để mô hình tập trung vào nội dung từ vựng cốt lõi.
  4. Loại bỏ Từ dừng (Stop Word Removal): Từ dừng là những từ xuất hiện rất phổ biến trong ngôn ngữ nhưng thường không mang nhiều ý nghĩa ngữ nghĩa (ví dụ: "a", "the", "is", "in" trong tiếng Anh).4 Việc loại bỏ chúng giúp giảm chiều dữ liệu và cho phép mô hình tập trung vào những từ có ý nghĩa hơn.
  5. Phục hồi Nguyên thể từ (Lemmatization): Đây là quá trình đưa các từ về dạng gốc của chúng (lemma). Ví dụ, các từ "running", "ran", "runs" đều được đưa về dạng gốc là "run". Bước này giúp nhóm các biến thể của cùng một từ lại với nhau, làm giảm đáng kể kích thước của bộ từ vựng và giúp mô hình tổng quát hóa tốt hơn.4

**Dưới đây là đoạn mã nguồn Python minh họa cho quy trình tiền xử lý sử dụng thư viện nltk:**

**![](data:image/png;base64...)**

*Import các thư viện cần thiết*

*![](data:image/png;base64...)*

*Ví dụ về hàm làm sạch văn bản*

## Các Phương pháp Biểu diễn Văn bản

Sau khi văn bản đã được làm sạch, bước tiếp theo là chuyển đổi nó thành một dạng biểu diễn số học (vector) để các thuật toán học máy có thể xử lý.

* 1. Mô hình Dựa trên Từ khóa (Keyword-based)

Đây là phương pháp đơn giản nhất, được sử dụng để xây dựng mô hình cơ sở (baseline). Phương pháp này bao gồm việc xác định một danh sách các từ khóa được cho là có khả năng cao xuất hiện trong tin nhắn rác. Sau đó, mỗi tin nhắn được biểu diễn bằng một con số duy nhất: số lượng từ khóa spam có trong nó.1

Phương pháp này có ưu điểm là dễ hiểu và dễ triển khai. Tuy nhiên, nó có nhiều hạn chế nghiêm trọng:

* + - **Danh sách từ khóa cố định:** Không thể thích ứng với các loại spam mới sử dụng từ vựng khác.
    - **Không nắm bắt ngữ cảnh:** Một từ khóa như "call" có thể xuất hiện trong cả tin nhắn ham và spam, nhưng phương pháp này không phân biệt được ngữ cảnh sử dụng.
    - **Dễ bị qua mặt:** Kẻ gửi spam có thể dễ dàng né tránh bộ lọc bằng cách thay đổi từ ngữ hoặc cố tình viết sai chính tả.
  1. Mô hình Vector Không gian: Term Frequency-Inverse Document Frequency (TF-IDF)

Để khắc phục những nhược điểm của phương pháp dựa trên từ khóa, nghiên cứu này sử dụng một kỹ thuật trích xuất đặc trưng tiên tiến và phổ biến hơn là TF-IDF. TF-IDF là một phương pháp thống kê giúp đánh giá tầm quan trọng của một từ trong một tài liệu cụ thể, đặt trong bối cảnh của toàn bộ kho tài liệu.10

**Lý thuyết TF-IDF**

Điểm số TF-IDF của một từ được tính bằng cách nhân hai thành phần:

1. Term Frequency (TF): Đo lường tần suất xuất hiện của một từ trong một tài liệu. Một từ xuất hiện càng nhiều lần trong một tài liệu thì nó càng có khả năng quan trọng đối với tài liệu đó. Công thức được chuẩn hóa để tránh thiên vị đối với các tài liệu dài:

$$TF(t, d)=\frac{Số lần từ t xuất hiện trong tài liệu d}{Tổng số từ trong tài liệu d}$$

1. Inverse Document Frequency (IDF): Đo lường mức độ hiếm của một từ trên toàn bộ kho tài liệu (corpus). Những từ phổ biến như "is", "the" sẽ xuất hiện trong rất nhiều tài liệu và do đó không mang nhiều thông tin phân biệt. IDF giúp giảm trọng số của những từ này và tăng trọng số của những từ hiếm, mang tính đặc trưng cao hơn.

$$I D F(t, D)=log⁡\left(\frac{Tổng số tài liệu trong tập D}{Số tài liệu chứa từ t}\right)$$

1. Điểm số TF-IDF: Điểm số cuối cùng là tích của hai thành phần trên:

TF − IDF(t,d,D) = TF (t,d) × IDF (t,D)

Một từ sẽ có điểm TF-IDF cao nếu nó xuất hiện thường xuyên trong một tài liệu cụ

thể (TF cao) nhưng lại hiếm khi xuất hiện trong các tài liệu khác (IDF cao). Điều này làm cho nó trở thành một đặc trưng phân biệt rất tốt.

Phương pháp TF-IDF là một bước tiến vượt bậc so với việc đếm từ khóa thủ công. Nó tự động hóa quá trình "phát hiện" và "định lượng" tầm quan trọng của các từ khóa dựa trên phân bố thống kê của chúng trong dữ liệu. Ví dụ, một từ như "prize" có thể có TF cao trong một tin nhắn spam cụ thể và IDF cũng cao (vì nó hiếm khi xuất hiện trong hàng nghìn tin nhắn ham), dẫn đến điểm TF-IDF rất cao. Ngược lại, một từ như "today" có thể xuất hiện trong cả hai loại tin nhắn, làm cho giá trị IDF của nó thấp hơn và do đó, tầm quan trọng của nó cũng giảm đi. Bằng cách này, TF-IDF không chỉ biến văn bản thành số mà còn thực hiện một bước kỹ thuật đặc trưng quan trọng: nó tự động khuếch đại các tín hiệu phân biệt trong dữ liệu.

# **Chương IV: Xây dựng và Huấn luyện các Mô hình Phân loại**

Sau khi đã có dữ liệu được biểu diễn dưới dạng vector số, bước tiếp theo là xây dựng và huấn luyện các mô hình phân loại. Nghiên cứu này triển khai ba mô hình với độ phức tạp và cách tiếp cận khác nhau để so sánh hiệu quả.

## Mô hình 1: Bộ lọc Cơ sở Dựa trên Ngưỡng Từ khóa (Baseline Model)

Để có một điểm tham chiếu cho việc đánh giá, một mô hình cơ sở (baseline) đơn giản được xây dựng đầu tiên. Mô hình này dựa trên một quy tắc trực quan: một tin nhắn có khả năng là spam nếu nó chứa nhiều từ ngữ liên quan đến spam.

Quy trình xây dựng:

1. **Xác định Từ khóa:** Một danh sách gồm 50 từ khóa spam đặc trưng được tạo ra. Danh sách này được tổng hợp từ việc phân tích tần suất từ trong các tin nhắn spam (những từ xuất hiện thường xuyên trong spam nhưng hiếm trong ham) và bổ sung thủ công dựa trên kinh nghiệm và các phân tích định tính ở Chương 2.1 Các từ khóa hàng đầu bao gồm:
   free, txt, mobile, claim, stop, reply, prize, won, urgent, cash.
2. **Trích xuất Đặc trưng:** Đối với mỗi tin nhắn, đặc trưng duy nhất được tính là tổng số lần các từ khóa trong danh sách trên xuất hiện.
3. **Phân loại dựa trên Ngưỡng:** Một ngưỡng (threshold) được xác định. Một tin nhắn sẽ được phân loại là spam nếu số lượng từ khóa spam của nó bằng hoặc vượt qua ngưỡng này. Ngược lại, nó được phân loại là ham.1

Mô hình này tuy đơn giản nhưng cho phép điều chỉnh độ nhạy của bộ lọc. Một ngưỡng thấp sẽ giúp bắt được nhiều tin rác hơn (tăng Recall) nhưng cũng làm tăng nguy cơ lọc nhầm tin hợp pháp (giảm Precision). Ngược lại, một ngưỡng cao sẽ chắc chắn hơn khi đánh dấu spam (tăng Precision) nhưng có thể bỏ sót nhiều tin rác (giảm Recall). Việc lựa chọn ngưỡng tối ưu là một sự đánh đổi sẽ được phân tích trong chương đánh giá.

## Mô hình 2: Bộ lọc Xác suất Naive Bayes

Mô hình thứ hai là một phương pháp học máy kinh điển dựa trên lý thuyết xác suất: Naive Bayes. Đây là một bộ phân loại mạnh mẽ, đặc biệt hiệu quả cho các bài toán phân loại văn bản.

Cơ sở lý thuyết:

* Thuật toán Naive Bayes hoạt động dựa trên định lý Bayes, một định lý nền tảng trong xác suất thống kê. Định lý này cho phép tính xác suất hậu nghiệm của một sự kiện dựa trên xác suất tiên nghiệm và các bằng chứng quan sát được. Công thức của định lý Bayes có dạng:

$$P\left(X\right)=\frac{P\left(y\right) . P(y)}{P(X)}$$

* Trong đó, với bài toán của chúng ta:
* P(y∣X) là xác suất hậu nghiệm: xác suất tin nhắn thuộc lớp y (ví dụ: spam) khi biết nội dung của nó là X.
* P(X∣y) là xác suất có điều kiện (likelihood): xác suất nội dung X xuất hiện trong một tin nhắn thuộc lớp y.
* P(y) là xác suất tiên nghiệm: xác suất một tin nhắn bất kỳ thuộc lớp y, được tính từ tần suất của lớp đó trong tập huấn luyện.
* P(X) là xác suất của nội dung X.
* Điểm mấu chốt của thuật toán này nằm ở giả định "ngây thơ" (naive assumption): các đặc trưng (trong trường hợp này là sự hiện diện hoặc tần suất của các từ) là độc lập có điều kiện với nhau khi đã biết lớp của văn bản. Mặc dù trong thực tế ngôn ngữ, các từ thường có mối liên hệ với nhau, giả định này giúp đơn giản hóa việc tính toán một cách đáng kể và thường mang lại kết quả tốt một cách đáng ngạc nhiên, đặc biệt trên các bộ dữ liệu lớn.
* Trong phân loại văn bản, biến thể **Multinomial Naive Bayes** thường được sử dụng. Mô hình này phù hợp với dữ liệu là tần suất xuất hiện của các từ, chẳng hạn như ma trận TF-IDF.

# **Chương V: Đánh giá Hiệu suất và So sánh các Mô hình**

## Các Thước đo Đánh giá cho Dữ liệu Mất cân bằng

Như đã phân tích ở Chương 2, bộ dữ liệu spam.csv bị mất cân bằng nghiêm trọng, khiến cho chỉ số Độ chính xác (Accuracy) trở thành một thước đo không đáng tin cậy và có thể gây hiểu lầm. Do đó, để đánh giá hiệu suất của các mô hình một cách công bằng và chính xác, cần phải sử dụng các thước đo tập trung vào khả năng phân loại của mô hình đối với từng lớp, đặc biệt là lớp thiểu số (spam).

Các thước đo này được tính toán dựa trên **Ma trận nhầm lẫn (Confusion Matrix)**, một bảng tóm tắt kết quả dự đoán của bộ phân loại. Ma trận này bao gồm bốn giá trị cốt lõi :

* **True Positive (TP):** Số lượng tin nhắn spam được dự đoán chính xác là spam.
* **True Negative (TN):** Số lượng tin nhắn ham được dự đoán chính xác là ham.
* **False Positive (FP):** Số lượng tin nhắn ham bị dự đoán nhầm là spam (Lỗi Loại I). Đây là trường hợp nghiêm trọng nhất vì có thể khiến người dùng bỏ lỡ thông tin quan trọng.
* **False Negative (FN):** Số lượng tin nhắn spam bị dự đoán nhầm là ham (Lỗi Loại II). Đây là trường hợp tin rác bị bỏ lọt.

Từ các giá trị này, các thước đo sau được định nghĩa:

* **Precision (Độ chính xác):** Đo lường tỷ lệ các mẫu được dự đoán là spam mà thực sự là spam. Một Precision cao cho thấy mô hình rất đáng tin cậy khi nó đánh dấu một tin nhắn là rác, tức là tỷ lệ False Positive (FP) thấp.

Precision = $\frac{TP}{TP+FP}$

* **Recall (Độ phủ hay Độ nhạy):** Đo lường tỷ lệ các mẫu spam thực tế đã được mô hình phát hiện chính xác. Một Recall cao cho thấy mô hình có khả năng "bắt" được phần lớn tin nhắn rác, tức là tỷ lệ False Negative (FN) thấp.

Recall = $\frac{TP}{TP+FN}$

* **F1-Score:** Là trung bình điều hòa (harmonic mean) của Precision và Recall. F1-Score cung cấp một chỉ số duy nhất để đánh giá sự cân bằng giữa Precision và Recall, đặc biệt hữu ích khi hai chỉ số này có sự chênh lệch.

F1 − Score = 2 × $ \frac{Precision × Recall}{Precision + Recall}$

Trong thực tế, luôn có một sự đánh đổi giữa Precision và Recall. Việc cố gắng cải thiện chỉ số này thường sẽ làm giảm chỉ số kia. Ví dụ, một bộ lọc quá "khắt khe" (ưu tiên Precision cao) sẽ giảm thiểu việc lọc nhầm tin quan trọng (FP thấp) nhưng có thể sẽ bỏ sót nhiều tin rác hơn (FN cao, Recall thấp). Ngược lại, một bộ lọc quá "nhạy" (ưu tiên Recall cao) sẽ bắt được gần như toàn bộ tin rác nhưng lại có nguy cơ cao đánh dấu nhầm các tin nhắn hợp pháp. Việc lựa chọn điểm cân bằng tối ưu phụ thuộc vào yêu cầu cụ thể của ứng dụng.

## Phân tích Kết quả Thực nghiệm

Để tiến hành đánh giá, bộ dữ liệu được chia thành hai phần: 80% cho tập huấn luyện (training set) và 20% cho tập kiểm tra (testing set). Các mô hình được huấn luyện trên tập huấn luyện và hiệu suất của chúng được đánh giá trên tập kiểm tra, là tập dữ liệu mà mô hình chưa từng thấy trước đó.

**Mô hình 1: Bộ lọc Cơ sở Dựa trên Ngưỡng Từ khóa** Hiệu suất của mô hình cơ sở được đánh giá bằng cách thay đổi giá trị ngưỡng từ 1 đến 5. Kết quả được tóm tắt trong bảng dưới đây, dựa trên phân tích từ báo cáo ban đầu.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Ngưỡng | Accuracy | Precision (lớp spam) | Recall (lớp spam) | Phân tích |
| 1 | 0.823 | 0.425 | 0.918 | Recall rất cao, bắt được gần 92% tin rác. Tuy nhiên, Precision rất thấp, hơn một nửa số tin bị đánh dấu là spam thực chất là ham (lọc nhầm nhiều). |
| 2 | 0.945 | 0.803 | 0.780 | Điểm cân bằng tốt nhất. Bắt được 78% tin rác và 80% số tin bị đánh dấu là spam thực sự là spam. Đây là ngưỡng được đề xuất. |
| 3 | 0.945 | 0.947 | 0.622 | Precision tăng vọt, bộ lọc rất chắc chắn. Tuy nhiên, Recall giảm mạnh, bỏ sót gần 40% tin rác. |
| 4 | 0.928 | 0.991 | 0.465 | Precision gần như hoàn hảo, nhưng bộ lọc bỏ lỡ hơn một nửa số tin rác. |
| 5 | 0.908 | 0.996 | 0.317 | Recall rất thấp, bộ lọc gần như vô dụng trong việc phát hiện phần lớn tin rác. |

*Kết quả đánh giá Mô hình Cơ sở theo ngưỡng*

Dựa trên sự cân bằng giữa Precision và Recall, ngưỡng threshold=2 được chọn làm kết quả đại diện cho mô hình cơ sở.

**Mô hình 2: Bộ lọc Xác suất Naive Bayes** Mô hình Multinomial Naive Bayes được huấn luyện trên ma trận TF-IDF của tập huấn luyện và được đánh giá trên tập kiểm tra.

|  |  |  |  |
| --- | --- | --- | --- |
| Lớp | Precision | Recall | F1 – Score |
| ham | 0.97 | 1.00 | 0.98 |
| Spam | 0.98 | 0.79 | 0.88 |
| Tổng thể | | | 0.97 |

*Kết quả đánh giá Mô hình Naive Bayes*

Mô hình Naive Bayes cho thấy một sự cải thiện đáng kể so với mô hình cơ sở. Nó đạt được Precision rất cao cho lớp spam (98%), nghĩa là gần như tất cả các tin nhắn bị nó đánh dấu là spam đều thực sự là spam. Tuy nhiên, Recall ở mức 79% cho thấy nó vẫn còn bỏ sót khoảng 21% tin nhắn rác.

**Mô hình 3: Bộ lọc Máy Vector Hỗ trợ (SVM)** Mô hình SVM với kernel tuyến tính và tham số class\_weight='balanced' để xử lý mất cân bằng dữ liệu cũng được huấn luyện và đánh giá trên cùng tập dữ liệu.

|  |  |  |  |
| --- | --- | --- | --- |
| Lớp | Precision | Recall | F1 – Score |
| ham | 0.99 | 0.99 | 0.99 |
| Spam | 0.93 | 0.95 | 0.94 |
| Tổng thể | | | 0.98 |

*Kết quả đánh giá Mô hình SVM*

Mô hình SVM thể hiện hiệu suất vượt trội nhất. Nó đạt được sự cân bằng tuyệt vời giữa Precision (93%) và Recall (95%) cho lớp spam, dẫn đến F1-Score cao nhất là 94%. Điều này có nghĩa là mô hình không chỉ bắt được phần lớn tin nhắn rác (chỉ bỏ sót 5%) mà còn rất chính xác trong các dự đoán của mình (chỉ 7% các tin bị đánh dấu spam là lọc nhầm).

## Phân tích So sánh Hiệu suất và Thảo luận

Để có một cái nhìn tổng quan và trực tiếp, hiệu suất của ba mô hình trên lớp *spam* được tổng hợp trong bảng dưới đây.

|  |  |  |  |
| --- | --- | --- | --- |
| Mô hình | Precision | Recall | F1 – Score |
| Baseline (Ngưỡng = 2) | 0.803 | 0.780 | 0.791 |
| Naïve Bayes | 0.980 | 0.793 | 0.877 |
| SVM (Linear Kernel) | 0.932 | 0.947 | 0.939 |

*Bảng tổng hợp so sánh hiệu suất của ba mô hình trên lớp 'spam'*

**Thảo luận:**

* **Sự vượt trội của Học máy:** Kết quả cho thấy rõ ràng rằng cả hai mô hình học máy (Naive Bayes và SVM) đều vượt trội đáng kể so với mô hình cơ sở dựa trên quy tắc. Điều này chứng tỏ sức mạnh của các phương pháp thống kê trong việc tự động học các mẫu phức tạp từ dữ liệu, thay vì dựa vào các quy tắc cứng nhắc và hữu hạn.
* **Hiệu suất của Naive Bayes:** Mô hình Naive Bayes, mặc dù có giả định "ngây thơ" về sự độc lập của các từ, đã đạt được Precision cực kỳ cao. Điều này cho thấy khi mô hình này xác định một tin nhắn là spam, nó rất chắc chắn. Tuy nhiên, Recall tương đối thấp hơn cho thấy nó có xu hướng "thận trọng" và có thể bỏ sót một số trường hợp spam không điển hình.
* **Hiệu suất của SVM:** Mô hình SVM thể hiện hiệu suất toàn diện tốt nhất, với F1-Score cao nhất. Khả năng tìm kiếm một siêu phẳng phân tách với lề tối đa giúp SVM tạo ra một ranh giới quyết định mạnh mẽ và có khả năng tổng quát hóa tốt. Nó đạt được sự cân bằng xuất sắc giữa việc không bỏ sót tin rác (Recall cao) và không lọc nhầm tin hợp pháp (Precision cao).

Phân tích các trường hợp lỗi (False Positives) của mô hình SVM cho thấy chúng thường là các tin nhắn ham nhưng chứa các từ khóa có khả năng gây nhầm lẫn. Ví dụ, một tin nhắn thông báo từ nhà mạng về việc "gọi" (call) hoặc một tin nhắn cá nhân đề cập đến việc "dừng lại" (stop) ở một địa điểm nào đó có thể bị mô hình nhầm lẫn do sự hiện diện của các từ khóa này. Điều này cho thấy hạn chế của các mô hình dựa trên "túi từ" (Bag-of-Words) khi chúng không thể hiểu được ngữ cảnh và trật tự của từ.

# **Chương VI: Kết luận và Hướng phát triển Tương lai**

## Tóm tắt các Kết quả và Đóng góp chính

Nghiên cứu này đã thực hiện một quy trình toàn diện để xây dựng và đánh giá các bộ lọc tin nhắn rác, bắt đầu từ việc phân tích sâu sắc dữ liệu đến việc so sánh hiệu suất của các mô hình học máy khác nhau. Các đóng góp chính của báo cáo bao gồm:

* 1. **Phân tích đặc trưng chi tiết:** Báo cáo đã thực hiện một phân tích định tính và định lượng sâu sắc về các đặc điểm ngôn ngữ và cấu trúc, xác định các yếu tố nhận dạng cốt lõi giúp phân biệt giữa tin nhắn spam và ham. Các phát hiện này không chỉ hữu ích cho việc xây dựng mô hình mà còn cung cấp một cái nhìn sâu sắc về bản chất của hai loại hình giao tiếp này.
  2. **Xây dựng và so sánh mô hình:** Báo cáo đã triển khai và so sánh ba phương pháp tiếp cận: một bộ lọc dựa trên quy tắc đơn giản, một mô hình xác suất Naive Bayes, và một mô hình Máy Vector Hỗ trợ (SVM). Quá trình này được thực hiện trên một quy trình tiền xử lý văn bản và kỹ thuật trích xuất đặc trưng TF-IDF chuẩn hóa.
  3. **Kết luận dựa trên bằng chứng:** Kết quả thực nghiệm đã khẳng định một cách rõ ràng rằng các mô hình học máy, đặc biệt là SVM, cung cấp một giải pháp hiệu quả và mạnh mẽ hơn đáng kể so với phương pháp dựa trên quy tắc. Mô hình SVM đạt được F1-Score là 0.939 trên lớp spam, thể hiện sự cân bằng xuất sắc giữa khả năng phát hiện tin rác (Recall 94.7%) và độ tin cậy của dự đoán (Precision 93.2%).

Tóm lại, nghiên cứu đã chứng minh rằng việc áp dụng các kỹ thuật học máy hiện đại, kết hợp với kỹ thuật trích xuất đặc trưng phù hợp, có thể tạo ra các bộ lọc tin nhắn rác với độ chính xác và hiệu quả rất cao.

## Hạn chế của Nghiên cứu

Mặc dù đã đạt được những kết quả tích cực, nghiên cứu này vẫn còn một số hạn chế cần được ghi nhận:

* **Giới hạn về Ngôn ngữ và Dữ liệu:** Bộ dữ liệu được sử dụng chỉ giới hạn ở tiếng Anh. Các đặc điểm của tin nhắn rác (ví dụ: từ lóng, cấu trúc câu) có thể rất khác biệt ở các ngôn ngữ khác, do đó các mô hình được xây dựng có thể không tổng quát hóa tốt nếu không được huấn luyện lại trên dữ liệu phù hợp.
* **Hạn chế của Mô hình Biểu diễn Văn bản:** Các mô hình trong nghiên cứu này đều dựa trên phương pháp biểu diễn Bag-of-Words (thông qua TF-IDF). Phương pháp này bỏ qua hoàn toàn trật tự và ngữ cảnh của các từ trong câu. Điều này dẫn đến hạn chế trong việc hiểu các sắc thái ngữ nghĩa phức tạp, ví dụ như không thể phân biệt được ý nghĩa trái ngược giữa "good" và "not good"
* **Phạm vi của các loại Spam:** Nghiên cứu chỉ tập trung vào spam dạng văn bản. Nó chưa đề cập đến các hình thức spam ngày càng tinh vi hơn, chẳng hạn như spam sử dụng hình ảnh chứa văn bản để né tránh các bộ lọc dựa trên text.

## Đề xuất các Hướng nghiên cứu và Cải tiến trong Tương lai

Dựa trên những hạn chế đã nêu, các hướng phát triển và cải tiến trong tương lai có thể tập trung vào các lĩnh vực sau:

**Sử dụng Kỹ thuật Nhúng từ (Word Embeddings):**

* Thay vì biểu diễn từ dưới dạng các chỉ số rời rạc, các kỹ thuật nhúng từ như Word2Vec, GloVe, và FastText có thể được sử dụng. Đây là các phương pháp biểu diễn từ dưới dạng các vector dày đặc trong một không gian có số chiều thấp, nơi các từ có ý nghĩa tương tự sẽ có vị trí gần nhau.
* Việc sử dụng word embeddings có thể giúp mô hình nắm bắt được các mối quan hệ ngữ nghĩa và cú pháp giữa các từ, ví dụ như hiểu được sự tương đồng giữa "cash" và "money". Điều này cho phép mô hình có khả năng tổng quát hóa tốt hơn với các từ mới hoặc các biến thể của tin nhắn spam mà nó chưa từng thấy trong tập huấn luyện.

**Áp dụng các Mô hình Học sâu (Deep Learning):**

* Các kiến trúc mạng nơ-ron hiện đại đã được chứng minh là cực kỳ hiệu quả cho các bài toán NLP. Các mô hình như Mạng Nơ-ron Tích chập (Convolutional Neural Networks - CNNs) và Mạng Nơ-ron Hồi quy (Recurrent Neural Networks - RNNs), đặc biệt là các biến thể như LSTM (Long Short-Term Memory), có khả năng tự động học các đặc trưng phức tạp và nắm bắt các phụ thuộc tuần tự trong dữ liệu văn bản.
* Việc áp dụng các mô hình này có thể giúp khắc phục hạn chế của phương pháp Bag-of-Words, cho phép mô hình hiểu được ngữ cảnh và trật tự từ, từ đó cải thiện đáng kể hiệu suất phân loại.

**Mở rộng và Cập nhật Dữ liệu Động:**

* Các chiến thuật gửi spam liên tục thay đổi và phát triển để né tránh các bộ lọc. Hiện tượng này được gọi là "concept drift". Do đó, một hệ thống lọc spam hiệu quả trong thực tế cần có cơ chế liên tục thu thập dữ liệu mới, gán nhãn và cập nhật lại mô hình một cách định kỳ. Việc xây dựng một vòng lặp học tập tích cực (active learning) hoặc học trực tuyến (online learning) là một hướng đi đầy hứa hẹn.

## Tài liệu tham khảo:

1. spam.csv
2. Ứng dụng học máy trong lọc thư rác - CEBID, <https://cebid.vn/ung-dung-hoc-may-trong-loc-thu-rac/>
3. Xử lý ngôn ngữ tự nhiên (Natural language models – NLP) | P4 - MATTI, <https://matti.vn/khoi-nghiep/xu-ly-ngon-ngu-tu-nhien-natural-language-models-nlp-p4/>
4. Xử lý ngôn ngữ tự nhiên là gì? - Giải thích về NLP - AWS, <https://aws.amazon.com/vi/what-is/nlp/>
5. Text Classification: Phân loại văn bản tự động hiệu quả với NLP ..., <https://vmixvietnam.net/text-classification-phan-loai-van-ban-tu-ong-hieu-qua-voi-nlp/>
6. Phân loại văn bản hoạt động như thế nào? - Unite.AI, <https://www.unite.ai/vi/how-does-text-classification-work/>
7. KHẢO SÁT CÁC MÔ HÌNH PHÂN LOẠI VĂN BẢN TIẾNG VIỆT - Journal of Science and Technology - IUH, <https://jst.iuh.edu.vn/index.php/jst-iuh/article/download/4395/663/10039>
8. Can TF-IDF be used for text Classification, How? - CrawlSpider, <https://www.crawlspider.com/can-tf-idf-be-used-for-text-classification-how/>
9. Spam Classification, <https://gtraskas.github.io/post/ex6_spam/>
10. Implementing TF-IDF for Feature Engineering in Text ... - CodeSignal, <https://codesignal.com/learn/courses/feature-engineering-for-text-classification/lessons/implementing-tf-idf-for-feature-engineering-in-text-classification>
11. TF-IDF in NLP (Term Frequency Inverse Document Frequency) | by Abhishek Jain | Medium, [https://medium.com/@abhishekjainindore24/tf-idf-in-nlp-term-frequency-inverse-document-frequency-e05b65932f1d](https://medium.com/%40abhishekjainindore24/tf-idf-in-nlp-term-frequency-inverse-document-frequency-e05b65932f1d)
12. TF-IDF Made Simple & How To Get Started In Python Tutorial - Spot Intelligence, <https://spotintelligence.com/2022/11/28/tf-idf/>
13. A tutorial on using TF-IDF for text classification – GitHub, <https://github.com/jiayao99/tfidf-text-classification>
14. Giải thích Naive Bayes | Ultralytics, <https://www.ultralytics.com/vi/glossary/naive-bayes>
15. Introduction-to-Naive-Bayes | PDF - Scribd, <https://www.scribd.com/presentation/854433855/Introduction-to-Naive-Bayes>
16. Mô hình phân lớp Naive Bayes - Viblo, <https://viblo.asia/p/mo-hinh-phan-lop-naive-bayes-vyDZO0A7lwj>
17. 18.9. Bộ phân loại Naive Bayes - Đắm mình vào học sâu, <https://d2l.aivivn.com/chapter_appendix-mathematics-for-deep-learning/naive-bayes_vn.html>
18. Ứng dụng thuật toán phân loại Naïve Bayes | Dịch vụ phân tích và xử lý số liệu - SoLieu.VIP, <https://solieu.vip/ung-dung-thuat-toan-phan-loai-naive-bayes/>
19. SPAM Emails with Support Vector Machines – ramok.tech, <https://ramok.tech/2017/10/09/spam-emails-with-support-vector-machines/>
20. Xây dựng mô hình lọc thư rác bằng Naive Bayes - Viblo, <https://viblo.asia/p/xay-dung-mo-hinh-loc-thu-rac-bang-naive-bayes-Ljy5Vqxklra>
21. Phương pháp lọc thư rác dựa trên nội dung - Luận văn, đồ án, đề tài tốt nghiệp, <https://luanvan.net.vn/luan-van/phuong-phap-loc-thu-rac-dua-tren-noi-dung-6381/>
22. What Are Word Embeddings? | IBM, <https://www.ibm.com/think/topics/word-embeddings>
23. Investigating the Effectiveness of Word2Vec for Spam Detection Using Lazy Predict Library, <https://www.ijisae.org/index.php/IJISAE/article/download/5887/4638/10970>
24. Spam Classification using word2vec embeddings | by Niharika Ahuja - Medium, <https://ahujaniharika95.medium.com/spam-classification-using-word2vec-embeddings-70c4ffa56b40>
25. CHARACTER AND WORD EMBEDDINGS FOR PHISHING EMAIL DETECTION Nikola Stevanovic - Computing and Informatics, <https://www.cai.sk/ojs/index.php/cai/article/download/2022_5_1337/1194/16796>
26. Beyond Word-Based Model Embeddings: Contextualized Representations for Enhanced Social Media Spam Detection - MDPI, <https://www.mdpi.com/2076-3417/14/6/2254>