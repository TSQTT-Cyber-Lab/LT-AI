<!-- source: S169 | 05-DE-TAI-DU-AN/A2/CNTT114V1_De-tai-A2.docx -->
# [S169] CNTT114V1_De-tai-A2.docx

Table of Contents

# NGÂN HÀNG ĐỀ TÀI A2 — BÀI TẬP LỚN

**Học phần:** CNTT114V1 — Lập trình cho AI và Khoa học dữ liệu **Trọng số:** 30% điểm học phần · **CLO:** 2, 4 **Giao đề:** tuần 6 · **Nộp bài:** trước buổi học tuần 11 · **Báo cáo:** tuần 11 **Phiên bản:** 2026

## 1. Mục tiêu

A2 kiểm tra xem sinh viên đã **làm chủ Pandas và trực quan hóa** hay chưa, thông qua một quy trình phân tích dữ liệu hoàn chỉnh: đọc → làm sạch → khám phá → trực quan hóa → rút ra nhận định.

**A2 không yêu cầu mô hình học máy.** Phần học máy được đánh giá ở A3. Sinh viên đưa mô hình vào A2 không được cộng điểm; ngược lại, làm sạch dữ liệu cẩu thả rồi vội huấn luyện mô hình sẽ bị trừ điểm.

**Thay đổi so với khóa trước:** tệp Đề tài dự án đánh giá A2.docx khóa 2025-2026 gán mỗi đề cho một sinh viên cụ thể có ghi tên — đây là danh sách phân công, không phải ngân hàng đề tài, nên khóa sau phải soạn lại từ đầu. Bản này viết theo hướng tái sử dụng nhiều khóa: mỗi đề mô tả bối cảnh, câu hỏi phân tích và yêu cầu riêng, không gắn với sinh viên nào.

## 2. Quy định chung

| Mục | Quy định |
| --- | --- |
| Hình thức | Cá nhân |
| Sản phẩm nộp | (1) Notebook .ipynb **đã chạy, còn nguyên kết quả** · (2) Báo cáo .docx/.pdf 5–8 trang · (3) **Repo GitHub** chứa notebook, dữ liệu (hoặc link), README.md và requirements.txt |
| Báo cáo miệng | 7 phút tại lớp tuần 11 (5 trình bày + 2 hỏi đáp) |
| Công cụ | Python + Pandas + Matplotlib/Seaborn. Google Colab được chấp nhận |
| Dữ liệu | Tối thiểu **2.000 dòng** và **6 cột**, trong đó có ít nhất 1 cột ngày tháng, 1 cột số và 1 cột hạng mục |
| Trùng đề tài | Mỗi đề tối đa 2 sinh viên. Đăng ký trước, ai trước được trước |
| Dữ liệu cá nhân | Nếu dữ liệu có thông tin cá nhân, phải nêu nguồn hợp pháp và biện pháp ẩn danh (Luật 91/2025/QH15) |
| Dùng AI | Được phép. **Bắt buộc** khai báo và **phải giải thích được mọi dòng mã khi được hỏi** |

**Cấu trúc báo cáo bắt buộc:**

1. Bài toán và **ba câu hỏi phân tích cụ thể** (nêu rõ ai sẽ dùng kết quả và để làm gì)
2. Mô tả dữ liệu: nguồn, số dòng, số cột, ý nghĩa từng trường
3. Khảo sát ban đầu: kết quả của shape, info, describe, isna().sum() kèm nhận xét
4. Làm sạch dữ liệu: **nhật ký xử lý** — mỗi thao tác ghi rõ làm gì, vì sao, ảnh hưởng bao nhiêu dòng
5. Phân tích khám phá: tối thiểu **5 biểu đồ**, mỗi biểu đồ có tiêu đề là **một câu kết luận**
6. Trả lời ba câu hỏi phân tích ở mục 1, có số liệu dẫn chứng
7. Giới hạn: kết luận này **không** áp dụng được trong trường hợp nào?
8. Công cụ hỗ trợ (kể cả AI) và tài liệu tham khảo

## 3. Ba tầng độ khó

| Tầng | Đặc điểm | Điểm trần |
| --- | --- | --- |
| **Cơ bản** | Một tệp dữ liệu tương đối sạch, phân tích theo hướng dẫn | 8,0 |
| **Tiêu chuẩn** | Dữ liệu cần làm sạch đáng kể, hoặc phải ghép từ 2 tệp bằng merge | 10,0 |
| **Nâng cao** | Tự thu thập dữ liệu qua API hoặc tệp công khai, có xử lý dữ liệu thời gian | 10,0 (dễ đạt điểm mở rộng) |

Ghi rõ tầng đã chọn ở trang bìa báo cáo.

# ĐỀ TÀI A2

## A2-01 · Phân tích doanh thu chuỗi cửa hàng cà phê

**Tầng:** Tiêu chuẩn · **CLO 2, 4**

**Bối cảnh.** Chủ chuỗi 5 cửa hàng cà phê muốn biết nên mở rộng cửa hàng nào, bỏ sản phẩm nào và bố trí nhân sự theo khung giờ ra sao.

**Ba câu hỏi phân tích.**

1. Doanh thu biến động thế nào theo giờ trong ngày và theo ngày trong tuần?
2. Sản phẩm nào đóng góp doanh thu lớn nhất, và có sản phẩm nào bán được nhiều nhưng doanh thu thấp không?
3. Cửa hàng nào hiệu quả nhất, đo bằng doanh thu trên mỗi giao dịch?

**Dữ liệu.** Coffee Shop Sales trên Kaggle, hoặc bộ dữ liệu bán lẻ tương đương ≥ 2.000 dòng.

**Yêu cầu riêng.**

* Cột ngày giờ phải được đọc đúng kiểu (parse\_dates), tách được giờ và thứ trong tuần.
* Bắt buộc có **một biểu đồ nhiệt giờ × thứ** thể hiện mật độ giao dịch.
* Phân biệt rõ **số lượng bán** và **doanh thu** — sản phẩm bán chạy chưa chắc là sản phẩm sinh lời.
* Câu 3 buộc phải chuẩn hóa theo số giao dịch, không so sánh doanh thu tuyệt đối giữa các cửa hàng khác quy mô.

## A2-02 · Phân tích dữ liệu hành khách Titanic

**Tầng:** Cơ bản · **CLO 2**

**Bối cảnh.** Đây là bộ dữ liệu kinh điển để luyện kỹ năng làm sạch và khám phá dữ liệu.

**Ba câu hỏi phân tích.**

1. Những yếu tố nào liên quan tới khả năng sống sót?
2. Giả thuyết “phụ nữ và trẻ em trước” có được phản ánh trong dữ liệu không?
3. Hạng vé có ảnh hưởng độc lập với giới tính không, hay chỉ là biến trung gian?

**Dữ liệu.** Titanic (Kaggle) — 891 dòng. **Vì dữ liệu dưới ngưỡng 2.000 dòng, đề này chỉ được chọn ở tầng Cơ bản, điểm trần 8,0.**

**Yêu cầu riêng.**

* Cột Age thiếu khoảng 20%: **so sánh ba chiến lược xử lý** và biện luận lựa chọn.
* Cột Cabin thiếu phần lớn: quyết định giữ hay bỏ, giải thích.
* Câu 3 buộc phải dùng bảng chéo (giới tính × hạng vé) chứ không phân tích riêng lẻ từng biến.

## A2-03 · Phân tích tin nhắn rác

**Tầng:** Tiêu chuẩn · **CLO 2**

**Bối cảnh.** Nhà mạng muốn hiểu đặc điểm của tin nhắn rác trước khi xây bộ lọc tự động.

**Ba câu hỏi phân tích.**

1. Tin nhắn rác khác tin nhắn thường ở những đặc điểm đo được nào (độ dài, số chữ số, tỉ lệ chữ hoa, dấu chấm than)?
2. Những từ nào xuất hiện áp đảo trong tin rác so với tin thường?
3. Chỉ dựa vào các đặc điểm thống kê ở câu 1, có thể phân biệt được hai loại tin ở mức nào?

**Dữ liệu.** SMS Spam Collection (UCI/Kaggle) — 5.572 dòng.

**Yêu cầu riêng.**

* Tạo **ít nhất 4 cột đặc trưng dẫn xuất** từ nội dung tin nhắn bằng thao tác chuỗi của Pandas.
* Câu 2: đếm tần suất từ bằng Python thuần hoặc Pandas, **không dùng thư viện học máy**.
* Câu 3: trả lời bằng biểu đồ hộp so sánh phân phối, không huấn luyện mô hình.
* Thảo luận: bộ lọc dựa trên từ khóa có nhược điểm gì khi kẻ gửi rác thay đổi cách viết?

## A2-04 · Phân tích kết quả học tập sinh viên

**Tầng:** Tiêu chuẩn · **CLO 2, 4**

**Bối cảnh.** Khoa muốn hiểu yếu tố nào liên quan tới kết quả học tập để thiết kế chương trình hỗ trợ.

**Ba câu hỏi phân tích.**

1. Điểm số phân bố ra sao và có nhóm sinh viên nào tách biệt rõ không?
2. Yếu tố nào (thời gian tự học, số buổi vắng, điểm học phần trước) liên quan mạnh nhất tới kết quả?
3. Có thể nhận biết nhóm nguy cơ từ dữ liệu giữa kỳ không?

**Dữ liệu.** UCI Student Performance, hoặc dữ liệu khảo sát tự thu thập (≥ 200 phiếu, có sự đồng ý).

**Yêu cầu riêng — phần đạo đức chấm nặng.**

* Nếu tự thu thập: phải có phiếu đồng ý; **không thu thập thông tin định danh không cần thiết**; ẩn danh trước khi phân tích.
* Thảo luận bắt buộc: nếu nhà trường dùng kết quả này để **dán nhãn sinh viên**, rủi ro gì xảy ra? Có nguy cơ tạo lời tiên tri tự ứng nghiệm không?
* Chỉ ra biến nào có thể là **đại diện gián tiếp** cho hoàn cảnh kinh tế gia đình.

## A2-05 · Phân tích dữ liệu thời tiết và khí hậu

**Tầng:** Nâng cao · **CLO 2, 4**

**Bối cảnh.** Đơn vị du lịch muốn tư vấn khách thời điểm nào trong năm nên đến Nha Trang.

**Ba câu hỏi phân tích.**

1. Nhiệt độ và lượng mưa biến động thế nào trong năm?
2. Tháng nào có số ngày đẹp trời nhiều nhất (tự định nghĩa “ngày đẹp trời” và giải thích)?
3. So với 10 năm trước, quy luật này có thay đổi không?

**Dữ liệu.** **Tự thu thập qua API** Open-Meteo (miễn phí, không cần khóa) hoặc dữ liệu quan trắc công khai, tối thiểu 3 năm dữ liệu ngày.

**Yêu cầu riêng.**

* Viết script gọi API, lưu kết quả ra CSV, **có xử lý lỗi mạng**. Nộp cả script này.
* Xử lý dữ liệu chuỗi thời gian: parse\_dates, đặt chỉ mục thời gian, resample theo tháng.
* Câu 2 buộc phải nêu rõ tiêu chí định nghĩa và bảo vệ được tiêu chí đó.
* Câu 3: so sánh hai giai đoạn, chú ý không kết luận quá mức từ dữ liệu ngắn.

## A2-06 · Phân tích danh mục phim và đánh giá người xem

**Tầng:** Tiêu chuẩn · **CLO 2**

**Bối cảnh.** Nền tảng xem phim muốn quyết định mua bản quyền thể loại nào cho năm tới.

**Ba câu hỏi phân tích.**

1. Thể loại nào được đánh giá cao nhất, và thể loại nào được xem nhiều nhất? Hai câu trả lời có trùng nhau không?
2. Số lượng đánh giá và điểm trung bình có quan hệ thế nào? Phim ít đánh giá có điểm đáng tin không?
3. Xu hướng đánh giá thay đổi thế nào theo năm phát hành?

**Dữ liệu.** MovieLens (bản ml-latest-small trở lên) — cần **ghép hai tệp** ratings.csv và movies.csv bằng merge.

**Yêu cầu riêng.**

* Bắt buộc dùng merge để ghép hai bảng; giải thích chọn how nào và vì sao.
* Cột thể loại chứa nhiều giá trị ngăn cách bằng |: phải tách ra để phân tích được theo từng thể loại.
* Câu 2 buộc phải **lọc theo số lượng đánh giá tối thiểu** trước khi xếp hạng, và giải thích ngưỡng đã chọn.

## A2-07 · Phân tích dữ liệu mở Việt Nam

**Tầng:** Nâng cao · **CLO 2, 4**

**Bối cảnh.** Tự chọn một chủ đề chính sách công: dân số, giáo dục, y tế, giao thông hoặc kinh tế địa phương.

**Yêu cầu:** tự tìm bộ dữ liệu công khai của Việt Nam (Tổng cục Thống kê, data.gov.vn, dữ liệu mở của các tỉnh), tự đặt **ba câu hỏi phân tích** và trả lời.

**Yêu cầu riêng.**

* Phải nêu rõ nguồn dữ liệu, năm thu thập và **giới hạn của nguồn**.
* Dữ liệu mở Việt Nam thường ở định dạng khó xử lý (Excel có ô gộp, tiêu đề nhiều dòng, số ghi dạng chuỗi có dấu chấm phân cách nghìn). **Phần làm sạch chính là phần được chấm nặng nhất của đề này.**
* Thảo luận: dữ liệu có thiên lệch không? Ví dụ số liệu báo cáo từ địa phương có thể thiếu nhất quán giữa các tỉnh.

## A2-08 · Đề tài tự chọn

**Tầng:** theo phê duyệt · **CLO 2, 4**

Sinh viên tự đề xuất. **Phải được giảng viên duyệt trước tuần 7.**

**Đề xuất gửi duyệt (1 trang) phải nêu:**

1. Bối cảnh và ai sẽ dùng kết quả
2. Nguồn dữ liệu — **kèm link và số dòng đã kiểm tra thật**, không nói “sẽ tìm trên Kaggle”
3. Ba câu hỏi phân tích cụ thể
4. Các biểu đồ dự kiến và mục đích từng biểu đồ

**Bị từ chối nếu:** chưa xác định được dữ liệu; câu hỏi phân tích quá chung (“phân tích dữ liệu bán hàng”); dữ liệu dưới ngưỡng tối thiểu; hoặc đề tài thực chất là bài toán học máy (để dành cho A3).

## 4. Rubric chấm A2

| Tiêu chí | Trọng số | Mức Giỏi (8,5–10) | Mức Khá (6,5–8,4) | Mức Đạt (5,0–6,4) | Chưa đạt (<5,0) |
| --- | --- | --- | --- | --- | --- |
| **1. Xác định bài toán** | 10% | Ba câu hỏi phân tích sắc, cụ thể, trả lời được bằng dữ liệu; nêu rõ người dùng kết quả | Câu hỏi rõ nhưng chưa gắn với quyết định cụ thể | Có nêu bài toán nhưng chung chung | Không có câu hỏi phân tích rõ ràng |
| **2. Làm sạch dữ liệu** | 25% | Khảo sát đầy đủ; phát hiện và xử lý đúng mọi vấn đề; **nhật ký xử lý có số liệu ảnh hưởng**; biện luận từng lựa chọn | Xử lý đúng các vấn đề chính, có giải thích | Làm sạch cơ bản, ít giải thích | Dùng dữ liệu thô, hoặc dropna() mù quáng làm mất phần lớn dữ liệu |
| **3. Kỹ thuật Pandas** | 20% | Dùng thành thạo groupby, merge, pivot\_table, thao tác vector hóa; mã gọn, không lặp | Dùng đúng các thao tác chính | Chủ yếu thao tác đơn giản, nhiều vòng lặp thay cho thao tác Pandas | Mã không chạy được hoặc dùng sai công cụ |
| **4. Trực quan hóa** | 20% | ≥5 biểu đồ đúng loại cho mục đích, đủ nhãn và đơn vị, **tiêu đề là câu kết luận** | Biểu đồ đúng loại, có nhãn đầy đủ | Có biểu đồ nhưng thiếu nhãn hoặc tiêu đề chung chung | Không có biểu đồ hoặc sai loại hoàn toàn |
| **5. Kết luận và giới hạn** | 15% | Trả lời trọn ba câu hỏi bằng số liệu; nêu rõ giới hạn; không suy diễn nhân quả sai | Trả lời đúng, giới hạn nêu sơ lược | Kết luận chung chung | Kết luận không có căn cứ số liệu |
| **6. Trình bày và báo cáo miệng** | 10% | Notebook sạch có markdown giải thích; repo có README; trình bày mạch lạc, trả lời tốt câu hỏi | Trình bày rõ, trả lời được phần lớn câu hỏi | Trình bày được nhưng lúng túng khi hỏi | Không giải thích được bài của mình |

**Điểm trừ:**

| Vi phạm | Trừ |
| --- | --- |
| Không khai báo việc sử dụng công cụ AI | Toàn bộ bài = 0 |
| Không giải thích được mã trong bài khi được hỏi | −3,0 |
| Notebook không chạy lại được từ đầu đến cuối | −2,0 |
| Không có repo GitHub hoặc repo chỉ có 1 commit vào phút chót | −1,5 |
| Thiếu nhật ký xử lý dữ liệu | −1,0 |
| Nộp trễ | −10%/ngày, quá 5 ngày = 0 |

**Điểm cộng (tối đa +1,0, không vượt quá 10):** tự thu thập dữ liệu qua API; phát hiện được vấn đề trong dữ liệu mà đề bài không nêu; viết hàm tái sử dụng thay vì lặp mã.

## 5. Lịch trình

| Tuần | Mốc |
| --- | --- |
| 6 | Giao đề, phát rubric, mở đăng ký |
| 7 | Hạn đăng ký; hạn nộp đề xuất với đề tài tự chọn |
| 8 | Nộp bản mô tả dữ liệu (nửa trang): nguồn, số dòng, số cột, vấn đề chất lượng phát hiện được |
| 9 | Tư vấn tại lớp — mang notebook đang làm dở đến hỏi |
| 10 | Nộp bản nháp phần EDA (không chấm điểm, chỉ góp ý) |
| 11 | **Nộp bài và báo cáo miệng** |