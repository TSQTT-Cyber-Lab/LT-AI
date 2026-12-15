<!-- source: S404 | 90-LUU-TRU/HK1-2025-2026/Bai-nop-sinh-vien/A2/Châu Anh Đạt_74798_assignsubmission_file/Báo_cáo_A2/Báo_cáo_A2_LTAI_CAD.docx -->
# [S404] Báo_cáo_A2_LTAI_CAD.docx

**BỘ GIÁO DỤC VÀ ĐÀO TẠO**

**TRƯỜNG ĐẠI HỌC THÁI BÌNH DƯƠNG**

**KHOA CNTT & ĐTBD**

![](data:image/png;base64...)

**BÁO CÁO MÔN HỌC**

|  |  |  |
| --- | --- | --- |
| Giảng viên hướng dẫn | : | Phan Thanh Sơn |
| Tên sinh viên | : | Châu Anh Đạt |
| Mã số sinh viên | : | 230028 |
| Ngành | : | Trí tuệ nhân tạo |
| Khóa/Lớp | : | K23/23DTTA1 |

**THÁNG 10 NĂM 2025**

ĐÁNH GIÁ CỦA GIẢNG VIÊN HƯỚNG DẪN

I. Nhận xét:

II. Điểm đánh giá: …. *(sử dụng thang điểm 10)*

|  |  |
| --- | --- |
|  | **NGƯỜI ĐÁNH GIÁ**  *(Ký và ghi rõ họ tên)* |

LỜI CẢM ƠN

Lời đầu tiên em xin gửi lời cảm ơn chân thành đến Thầy TS. Phan Thanh Sơn là người hướng dẫn em thực hiện báo cáo môn học này. Thầy là người trực tiếp hướng dẫn, gợi ý và tận tình dẫn dắt cho em trong suốt thời gian thực hiện báo cáo môn học. Nếu không có sự chỉ bảo nhiệt tình và sự theo dõi sát sao, chắc chắn em không thể hoàn thành môn học này.

Em cũng xin gửi lời cảm ơn quý thầy, cô trong khoa Công nghệ thông tin và Bán dẫn, Trường Đại học Thái Bình Dương đã giảng dạy, truyền thụ cho em những kiến thức và kinh nghiệm quý báu trong suốt những năm theo học tại trường.

Tuy nhiên, với vốn kiến thức còn hạn hẹp, khả năng áp dụng vào thực tiễn chưa được nhiều, quá trình thực hiện đồ án cơ sở của em không thể tránh khỏi những thiếu sót. Em rất mong nhận được những đóng góp, ý kiến của quý thầy, cô để em không ngừng trau rồi kiến thức, hoàn chỉnh khoá luận với kết quả tốt nhất.

Cuối cùng em xin chúc quý Thầy Cô và toàn thể cán bộ, nhân viên trong Trường Đại học Thái Bình Dương dồi dào sức khỏe và thành công trong công việc.

Xin trân thành cảm ơn!

LỜI CAM ĐOAN

Tôi xin cam đoan đề tài Phân tích dữ liệu Coffee Shope Sales là công trình nghiên cứu của tôi. Tôi đã tự đọc, dịch, tổng hợp các thông tin liên quan đến đề tài và được hoàn thành dưới sự hướng dẫn của TS. Phan Thanh Sơn.

Toàn bộ thông tin liên quan đến số liệu, tài liệu tham khảo trong đồ án đều được thu thập và sử dụng một cách trung thực cũng như trích dẫn đầy đủ tên các tác giả. Kết quả nghiên cứu được hoàn thành trong môn học này không hề sao chép từ bất cứ một công trình nghiên cứu nào khác đã từng được công bố ở bất cứ nơi nào khác trước đây.

**Mục lục**

[CHƯƠNG I. MỞ ĐẦU v](#_Toc210497963)

[**1. Bối cảnh & Động cơ thực hiện v**](#_Toc210497964)

[**2. Mục tiêu: v**](#_Toc210497965)

[**3. Phạm vi: v**](#_Toc210497966)

[**4. Cấu trúc báo cáo: vi**](#_Toc210497967)

[CHƯƠNG II. GIỚI THIỆU CHUNG vi](#_Toc210497968)

[**1. Tổng quan về lĩnh vực Phân tích dữ liệu vi**](#_Toc210497969)

[**2. Công nghệ sử dụng trong đề tài vi**](#_Toc210497970)

[**3. Bộ dữ liệu Coffee Shop Sales (Kaggle) vi**](#_Toc210497971)

[**4. Danh mục thuật ngữ vii**](#_Toc210497972)

[CHƯƠNG III. THIẾT KẾ, XÂY DỰNG CHƯƠNG TRÌNH xii](#_Toc210497973)

[**1. Mục tiêu thiết kế xii**](#_Toc210497974)

[**2. Kiến trúc tổng thể xii**](#_Toc210497975)

[**3. Luồng xử lý dữ liệu xii**](#_Toc210497976)

[**4. Thiết kế module xii**](#_Toc210497977)

[Bước 1: Khám phá dữ liệu (EDA cơ bản) xii](#_Toc210497978)

[Bước 2: Làm sạch & Chuẩn hóa dữ liệu xiv](#_Toc210497979)

[Bước 3: KPI tổng quan & so sánh (clean vs. strict) xvi](#_Toc210497980)

[Bước 4: Phân tích theo thời gian (Daily/MA7, Day-of-Week, Hour, Heatmap) xviii](#_Toc210497981)

[Bước 5: Phân tích theo sản phẩm (Category/Type/Detail) xxii](#_Toc210497982)

[Bước 6: Phân tích theo Cửa hàng/Khu vực (Store/Location) xxvi](#_Toc210497983)

[Bước 7: QA dữ liệu & kiểm tra phân phối xxx](#_Toc210497984)

[CHƯƠNG IV. KẾT LUẬN, KIẾN NGHỊ xxxiv](#_Toc210497985)

[**1. Kết luận chính xxxiv**](#_Toc210497986)

[**2. Kiến nghị hành động xxxiv**](#_Toc210497987)

[CHƯƠNG V. DANH MỤC THAM KHẢO xxxvi](#_Toc210497988)

# MỞ ĐẦU

## ****Bối cảnh & Động cơ thực hiện****

Trong 6 tháng đầu năm 2023, chuỗi cửa hàng cà phê vận hành 3 điểm bán tại New York (Hell’s Kitchen, Astoria, Lower Manhattan). Dữ liệu bán hàng được lưu trong file Coffee Shop Sales.xlsx với 149.116 giao dịch, bao gồm ngày **-** giờ bán, sản phẩm, số lượng, đơn giá và doanh thu. Do nhu cầu tăng nhưng biên lợi nhuận chịu áp lực, doanh nghiệp cần một bức tranh định lượng rõ ràng để: (i) tối ưu nhân sự giờ cao điểm, (ii) thiết kế khuyến mãi/combo theo thời gian và theo cửa hàng, (iii) tinh gọn danh mục sản phẩm (menu engineering). Dự án này nhằm chuẩn hoá dữ liệu, tạo KPI chuẩn và rút ra insight phục vụ ra quyết định nhanh, nhất quán.

## ****Mục tiêu****:

* Xây dựng tập dữ liệu chuẩn (CLEAN) từ file gốc; kiểm soát chất lượng và cờ ngoại lệ (IQR/rule).
* Tính các KPI trọng yếu: **Tổng doanh thu, Số đơn, Số lượng bán, AOV (doanh thu/đơn), Số món/đơn.**
* Phân tích **xu hướng theo thời gian** (Daily/Weekly, Day-of-Week, Hour) để nhận diện giờ vàng và khoảng trũng.
* Định vị **động lực doanh thu theo sản phẩm** (Category/Type/Detail) và **theo cửa hàng/khu vực.**
* Đề xuất **khuyến nghị hành động** khả thi (nhân sự, combo/upsell, trưng bày/merch, chiến dịch theo giờ & theo store).
* (Tuỳ chọn) Mở rộng sang dự báo ngắn hạn để lập kế hoạch nhân sự/nguyên liệu.

## ****Phạm vi****:

* **Phạm vi dữ liệu:** Giao dịch tại 3 cửa hàng, giai đoạn **01/01/2023–30/06/2023**, 149.116 dòng; không gồm dữ liệu chi phí/biên lợi nhuận, không có kênh online/third-party.
* **Phương pháp & công cụ:** Python (Pandas/Numpy), trực quan hoá bằng Matplotlib & Seaborn trên Kaggle Notebook. Các bước: EDA → làm sạch/chuẩn hoá → KPI → phân tích theo thời gian/sản phẩm/cửa hàng → QA phân phối.
* **Giả định & loại trừ:** Không điều chỉnh giá trị bán hợp lệ dù cao (premium) – chỉ **gắn cờ** để soát xét; KPI chính dùng **view CLEAN** (loại trường hợp bất khả thi), view **STRICT** dùng để tham chiếu độ nhạy. Không đánh giá hiệu quả tài chính (margin), không phân tích loyalty/CRM.
* **Đầu ra:** Bộ KPI chuẩn, tập insight thực thi được theo thời gian/sản phẩm/cửa hàng, danh mục khuyến nghị và lộ trình theo dõi.

## ****Cấu trúc báo cáo****:

* Chương I: Mở đầu
* Chương II: Giới thiệu chung
* Chương III: Thiết kế, xây dựng chương trình
* Chương IV: Kết luận và kiến nghị

# GIỚI THIỆU CHUNG

## Tổng quan về lĩnh vực Phân tích dữ liệu

Phân tích dữ liệu là quá trình chuyển dữ liệu thô thành thông tin và insight phục vụ quyết định. Trong bối cảnh chuỗi cửa hàng cà phê, mục tiêu là hiểu **xu hướng bán hàng, hành vi theo thời gian, động lực theo sản phẩm/cửa hàng** và đề xuất **hành động cụ thể** (nhân sự, khuyến mãi, danh mục). Quy trình điển hình áp dụng trong đề tài này:

* Thu thập & tổ chức dữ liệu: lấy dữ liệu POS từ Coffee Shop Sales.xlsx.
* Làm sạch & chuẩn hoá: ép kiểu ngày–giờ, chuẩn hoá số, tạo revenue, gắn cờ ngoại lệ (IQR/rule), tạo 2 view CLEAN và STRICT.
* Phân tích mô tả: KPI tổng quan (Revenue, Orders, Items, AOV, Items/Order), xu hướng Daily/Weekly, Day-of-Week, Hour.
* Phân tích chuẩn đoán: So sánh theo product (Category/Type/Detail), theo store, phát hiện điểm mạnh/yếu và nguyên nhân tiềm năng.
* (Mở rộng) Dự báo ngắn hạn (Predictive): dùng MA7/Naive để lập kế hoạch nhân sự/nguyên liệu.
* Khuyến nghị (Prescriptive): chuyển insight thành kế hoạch hành động, thí nghiệm A/B và bộ chỉ số theo dõi.

## Công nghệ sử dụng trong đề tài

* **Kaggle Notebook (Jupyter)**: Môi trường chạy mã, quản lý cell, xuất hình ảnh/CSV.
* **Python 3**: Ngôn ngữ chính.
* **Pandas**: Đọc Excel, xử lý/biến đổi dữ liệu, groupby/resample, tính KPI.
* **NumPy**: Thao tác số học, hiệu năng.
* **Matplotlib & Seaborn**: Trực quan hoá (line, bar, heatmap, box/violin, scatter).

## Bộ dữ liệu Coffee Shop Sales (Kaggle)

Bộ dữ liệu ghi nhận giao dịch theo từng hóa đơn của *Maven Roasters* **-** một chuỗi cà phê giả lập hoạt động tại 3 địa điểm ở New York City. Dữ liệu chứa ngày **-** giờ giao dịch, thông tin cửa hàng và chi tiết cấp sản phẩm (category/type/detail), phù hợp cho bài toán EDA, theo dõi KPI, phân tích theo thời gian, theo cửa hàng và tối ưu danh mục.

Các cột gốc trong bộ dữ liệu:

* transaction\_id : ID tuần tự duy nhất đại diện cho một giao dịch riêng lẻ
* transaction\_date : Ngày giao dịch (MM/DD/YY)
* transaction\_time : Dấu thời gian của giao dịch (HH:MM:SS)
* transaction\_qty : Số lượng mặt hàng đã bán
* store\_id : ID duy nhất của quán cà phê nơi giao dịch diễn ra
* store\_location : Vị trí quán cà phê nơi giao dịch diễn ra
* product\_id : ID duy nhất của sản phẩm đã bán
* unit\_price : Giá bán lẻ của sản phẩm đã bán
* product\_category : Mô tả danh mục sản phẩm
* product\_type : Mô tả loại sản phẩm
* product\_detail : Mô tả chi tiết sản phẩm

## Danh mục thuật ngữ

1. **Cột dữ liệu & trường thời gian**

| **English** | **Tiếng Việt** |
| --- | --- |
| transaction\_id | mã giao dịch |
| transaction\_date | ngày giao dịch |
| transaction\_time | giờ giao dịch |
| transaction\_datetime | thời điểm giao dịch (ngày+giờ) |
| transaction\_qty | số lượng |
| unit\_price | đơn giá |
| revenue | doanh thu |
| store\_location | địa điểm cửa hàng |
| product\_category | nhóm sản phẩm |
| product\_type | loại sản phẩm |
| product\_detail | chi tiết sản phẩm |
| year / month / day / hour | năm / tháng / ngày / giờ |
| dow (day-of-week) | thứ trong tuần |

1. **Xử lý dữ liệu & QA**

| **English** | **Tiếng Việt** |
| --- | --- |
| dtype | kiểu dữ liệu |
| parse | phân tích/đọc dữ liệu |
| coerce | ép lỗi về NaN/giá trị rỗng |
| sanitize | làm sạch/chuẩn hoá |
| CLEAN view | chế độ xem “sạch” (chuẩn KPI) |
| STRICT view | chế độ xem “nghiêm ngặt” (loại thêm đuôi) |
| IQR (interquartile range) | khoảng tứ phân vị |
| quantile (Q1/Q3) | phân vị (Q1/Q3) |
| bounds | cận/ngưỡng |
| clip | chặn giá trị (ví dụ: chặn cận dưới = 0) |
| outlier | ngoại lai |
| flag | gắn cờ |
| rule (P99.5) | quy tắc theo phân vị 99.5 |
| watchlist | danh sách theo dõi |

1. **KPI kinh doanh**

| **English** | **Tiếng Việt** |
| --- | --- |
| KPI | chỉ số trọng yếu |
| orders | số đơn hàng |
| items | số món |
| revenue | doanh thu |
| avg\_price | giá trung bình |
| AOV (Average Order Value) | giá trị trung bình mỗi đơn |
| items\_per\_order | số món/đơn |
| rev\_per\_order | doanh thu/đơn |
| rev\_share % | tỷ trọng doanh thu (%) |
| rev\_cum % | doanh thu luỹ kế (%) |

1. **Thời gian & tổng hợp**

| **English** | **Tiếng Việt** |
| --- | --- |
| resample (D/W) | lấy mẫu lại theo ngày/tuần |
| rolling mean | trung bình trượt |
| MA7 | trung bình động 7 ngày |
| pivot table | bảng chéo |
| groupby | gom nhóm |
| aggregate / agg | tổng hợp |

1. **Trực quan hoá**

| **English** | **Tiếng Việt** |
| --- | --- |
| line chart | biểu đồ đường |
| bar chart | biểu đồ cột |
| scatter plot | biểu đồ phân tán |
| heatmap | bản đồ nhiệt |
| boxplot | biểu đồ hộp |
| violin plot | biểu đồ “vĩ cầm” |
| Seaborn | thư viện Seaborn |
| Matplotlib | thư viện Matplotlib |

1. **Sản phẩm & giá**

| **English** | **Tiếng Việt** |
| --- | --- |
| top N | top N |
| mix | cơ cấu/pha trộn |
| premium | cao cấp |
| price ladder | thang giá |
| baseline | mốc/đường chuẩn |

1. **Vận hành bán lẻ (retail ops)**

| **English** | **Tiếng Việt** |
| --- | --- |
| morning ops | vận hành buổi sáng |
| batch brew | pha theo mẻ |
| pickup lane | làn nhận đồ nhanh |
| prep-list | danh sách chuẩn bị |
| SKU | mã sản phẩm |
| upsell | bán gia tăng (gợi ý mua thêm/nâng cấp) |
| size-up | nâng lên cỡ lớn |
| extra shot | thêm shot espresso |
| syrup | siro |
| pastry | bánh ngọt |
| POS (Point of Sale) | hệ thống bán hàng/thu ngân |
| combo | gói/đặt kèm |
| bundle / mini-bundle | gói/bộ sản phẩm / gói nhỏ |
| Happy Hour | khung giờ ưu đãi |
| uplift | mức cải thiện/tăng trưởng |
| throughput | năng suất xử lý |
| traffic | lưu lượng khách |
| premium corner | góc sản phẩm cao cấp |
| beans/merch | hạt cà phê/đồ lưu niệm–phụ kiện |
| Brew at home | pha tại nhà |
| office run | mua cho nhóm văn phòng |
| tray | khay (đựng nhiều cốc) |
| sampling | mời dùng thử |
| coupon digital | phiếu ưu đãi điện tử |
| Google Maps Local | quảng cáo địa điểm trên Google Maps |
| pricing | định giá |
| target | mục tiêu |
| Orders | số đơn (trùng “orders” ở mục KPI) |

# THIẾT KẾ, XÂY DỰNG CHƯƠNG TRÌNH

## Mục tiêu thiết kế

Xây dựng một quy trình phân tích có thể **tái lập**, **dễ mở rộng** và **minh bạch**, từ việc đọc Excel → làm sạch → tính KPI → trực quan hoá theo thời gian/sản phẩm/cửa hàng → QA phân phối → xuất báo cáo/ảnh. Mọi bước đều có tham số hoá để chuyển nhanh giữa các view (**CLEAN/STRICT**) và có kiểm tra chất lượng dữ liệu.

## Kiến trúc tổng thể

Mô hình 3 lớp theo notebook Kaggle:

* Lớp dữ liệu (Data Layer): đọc Coffee Shop Sales.xlsx, chuẩn hoá kiểu dữ liệu, tạo biến dẫn xuất (transaction\_datetime, revenue, hour, dow).
* Lớp xử lý & phân tích (Analytics Layer):
  + Làm sạch & gắn cờ outlier (IQR tổng thể & theo category; rule nhẹ P99.5).
  + KPI tổng quan; phân tích Time (Daily/Weekly/DoW/Hour), Product (Category/Type/Detail), Store.
  + QA phân phối (price ladder, box/violin, %flag).
* Lớp trình bày (Viz & Export): biểu đồ Matplotlib/Seaborn (Seaborn từ Bước 4), xuất PNG/CSV.

## Luồng xử lý dữ liệu

**Load & EDA** → 2) **Chuẩn hoá ngày–giờ/số** → 3) **Tạo** revenue **và các trường thời gian** →

**Flag outlier** (IQR + Rule) → 5) **Tạo view CLEAN/STRICT** → 6) **Tính KPI** →

**Phân tích Time/Product/Store** → 8) **QA phân phối & soát đuôi** → 9) **Xuất báo cáo/ảnh**.

## Thiết kế module

### Khám phá dữ liệu (EDA cơ bản)

Ở bước này, ta: (1) nạp tệp Excel và chọn sheet cần đọc; (2) xem kích thước dữ liệu để biết số dòng/cột; (3) kiểm tra kiểu dữ liệu của từng cột (số, chuỗi, ngày…); (4) tính số lượng và tỷ lệ giá trị thiếu theo cột; (5) đếm số dòng trùng lặp; (6) gợi ý các cột có thể là ngày/giờ; (7) thống kê mô tả nhanh cho các cột số để nắm phân phối sơ bộ; (8) in 5 dòng đầu. Những thông tin này là “bản đồ” giúp ta biết dữ liệu đang ở trạng thái nào trước khi làm sạch và phân tích chuyên sâu.

**Ảnh kết quả output Bước 1:**

![](data:image/png;base64...)

![](data:image/png;base64...)

![](data:image/png;base64...)

**Chất lượng dữ liệu:**

* **Thiếu dữ liệu (NA):** 0% ở tất cả các cột.
* **Trùng lặp (duplicate rows):** 0 dòng.
* **Tính hợp lệ sơ bộ:** transaction\_date đã là kiểu thời gian; transaction\_time đang là chuỗi (sẽ ghép thành transaction\_datetime ở Bước 2). Các cột số (transaction\_qty, unit\_price, …) có kiểu phù hợp.
* Mô tả thống kê ban đầu
  + **transaction\_qty**: 25% = 1, **50% (median) = 1**, 75% = 2, **max = 8**. Hàm ý: ít nhất 50% đơn mua **1** món; 25% đơn đạt từ **2** món trở lên; **8** là mức cao → cần gắn cờ rà soát outlier tích cực trước khi tính KPI.
  + **unit\_price**: 25% = 2.50, **50% (median) = 3.00**, 75% = 3.75, **max = 45.00**, mean ≈ 3.38, std ≈ 2.66. Hàm ý: phân phối có **đuôi phải dài** (giá trị cao bất thường so với Q3), có thể do combo/sai đơn vị/ghi nhận đặc biệt → sẽ **flag theo IQR** ở Bước 2 để không làm lệch các chỉ số.

### Làm sạch & Chuẩn hóa dữ liệu

Ở bước này ta đảm bảo dữ liệu ở định dạng chuẩn trước khi tính KPI/vẽ biểu đồ: (1) ép kiểu ngày/giờ và ghép thành transaction\_datetime; (2) ép kiểu số cho transaction\_qty, unit\_price; (3) tạo biến dẫn xuất revenue = qty \* unit\_price; (4) gắn cờ ngoại lệ bằng IQR (cả tổng thể và theo product\_category) để soát xét; (5) tạo hai “view” dữ liệu cho báo cáo: df\_clean\_kpi (loại giá/qty ≤ 0) và df\_strict (loại thêm phần “đuôi” cực trị theo rule nhẹ). Lưu ý: chỉ đánh dấu chứ không xóa dữ liệu gốc.

Kết quả mong đợi

* Có cột transaction\_datetime và các trường tách sẵn year/month/day/hour/dow.
* In được IQR bounds tổng thể cho qty/price/revenue và số dòng bị flag.
* In được số dòng flag theo category (công bằng hơn).
* In ngưỡng rule nhẹ (P99.5) và số dòng vi phạm.

Có 2 “view” dữ liệu:

* df\_clean\_kpi: Dùng mặc định cho KPI/biểu đồ.
* df\_strict: Dùng khi cần báo cáo “sạch kỹ”.
* Hiển thị Top 10 đơn giá cao để soát xét thủ công.

**Ảnh kết quả output Bước 2:**

**![](data:image/png;base64...)**

**![](data:image/png;base64...)**

**Chất lượng dữ liệu:**

**[Info] Số dòng không ghép được transaction\_datetime: 0**

* Đã **ghép ngày + giờ** thành transaction\_datetime thành công cho bản ghi → ta có thể phân tích theo ngày/giờ, tính MA7, heatmap giờ×thứ… mà **không sợ rỗng**.

**[Info] Dòng qty <= 0 hoặc NaN: 0 và unit\_price <= 0 hoặc NaN: 0**

* Không có bản ghi **bất khả thi** (số lượng hoặc giá ≤ 0).
* Điều này cho phép dùng df\_clean\_kpi làm **view mặc định** khi tính KPI/biểu đồ.

**IQR overall bounds** **(toàn bộ dữ liệu)**

* qty bounds: (-0.5, 3.5) → IQR tính ra **ngưỡng trên 3.5**, nên **qty ≥ 4** bị flag. Bạn có **36 dòng** như vậy (rất ít), thường là **đơn mua nhiều món** hoặc **bundle**.
* price bounds: (0.625, 5.625) → phần lớn đồ uống ở **$2.5–$3.75**, nên mọi **giá > $5.625** bị flag. Do có **hàng bao gói/đặc sản** (ví dụ **Premium Beans**), nên số flag **4,212 dòng** là bình thường.
* revenue bounds: (-1.5, 10.5) → doanh thu/dòng thường ~$3–$7; mọi **revenue > $10.5** bị flag (**3,273 dòng**), chủ yếu đến từ các sản phẩm cao giá (beans, gift…).

**IQR theo product\_category (công bằng hơn)**

* **Coffee**: lo≈0.875, hi≈5.075 → ly cà phê > $5.075 sẽ bị flag.
* **Coffee beans**: lo≈6, hi≈30 → hạt cà phê **≤$6** hoặc **≥$30** bị flag.
* **Bakery**: 2.5–4.5 | **Drinking Chocolate**: 2.25–6.25.
* **Branded** có lo âm do toán IQR, **không phải giá âm**. Nếu muốn nghiệp vụ hơn, có thể **kẹp**: bounds["lo"] = bounds["lo"].clip(lower=0.01).

Kết quả: flag **giảm** còn **3,199 (price)** và **1,245 (revenue)** → “công bằng” hơn vì so trong **từng nhóm giá**.

**Rule nhẹ (đuôi trên theo phân vị)**

* Ngưỡng P99.5: unit\_price > 21.00 hoặc transaction\_qty > 3.00.
* Số dòng bị cờ theo rule: 652 (~0.44%). → Rule này dùng để soát xét, không xoá khỏi view mặc định (tránh làm méo KPI).

**Hai “view” dữ liệu để báo cáo**

* df\_clean\_kpi **(CLEAN):** 149,116 × 24 (loại các trường hợp bất khả thi).
* df\_strict **(STRICT):** 148,464 × 24 (CLEAN + bỏ thêm 652 dòng theo rule).
  → Ở Bước 3, dùng CLEAN làm chuẩn; STRICT cho kiểm thử độ nhạy (chênh doanh thu ~ **–3.32%**).

**Soát minh bạch top giá cao**

* **Top 10 đơn giá cao** đều là **Coffee beans → Premium Beans → Civet Cat (45$)** tại cả 3 store.
* Các dòng này **được gắn cờ (IQR & rule) nhưng hợp lệ** về nghiệp vụ (sản phẩm premium); **không xoá**, chỉ **giám sát định kỳ**.

### KPI tổng quan & so sánh (clean vs. strict)

Mục tiêu là nắm bức tranh nhanh về hiệu quả kinh doanh: **tổng doanh thu**, **số giao dịch**, **tổng số lượng**, **AOV** (doanh thu/đơn) và **số món/đơn**. Ta tính KPI cho **hai view** dữ liệu:

CLEAN = chỉ loại bản ghi bất khả thi (qty≤0, price≤0, NaN).

STRICT = loại thêm “đuôi” cực trị theo rule nhẹ (P99.5).
So sánh CLEAN ↔ STRICT giúp bạn biết **độ nhạy của KPI** trước ngoại lệ hợp lệ (ví dụ hạt cà phê giá cao). Nếu chênh lệch nhỏ, dùng CLEAN cho báo cáo chính; nếu chênh lệch đáng kể, trình bày cả hai để minh bạch.

Kết quả mong đợi

* Bảng KPI cho **CLEAN** (dự kiến xấp xỉ: doanh thu **~$698.8k**, AOV **~$4.69**, ~**1.44** món/đơn) và cho **STRICT** (thường thấp hơn một chút do bỏ đuôi).
* Dòng “**SO SÁNH STRICT vs CLEAN**” hiển thị % chênh lệch doanh thu & AOV. Nếu chênh lệch nhỏ (ví dụ < 2%), bạn có thể tiếp tục dùng **CLEAN** cho các bước tiếp theo.
* 2 bảng **Top 5 store** và **Top 5 category** theo doanh thu (dùng df\_used theo VIEW đã chọn) để có thêm bối cảnh trước khi vẽ biểu đồ.

**Ảnh kết quả output Bước 3**

**![](data:image/png;base64...)**

**Chất lượng dữ liệu:**

**KPI tổng quan**

Trong giai đoạn **01/01–30/06/2023**, cửa hàng ghi nhận **149,116** giao dịch (**214,470** sản phẩm), doanh thu **$698,812.33**, **AOV = $4.69** và **1.44** món/đơn (view **CLEAN**). Khi áp dụng bộ lọc “đuôi” theo **rule nhẹ P99.5** (view **STRICT**), doanh thu còn **$675,585.03** và **AOV = $4.55**, tương ứng **giảm 3.32%** và **2.90%** so với CLEAN, trong khi số món/đơn giữ nguyên **1.44**. Điều này cho thấy các giá trị cực trị (ví dụ hạt cà phê giá rất cao) có **ảnh hưởng nhưng không chi phối** KPI tổng thể. Vì vậy, các phân tích tiếp theo sẽ **ưu tiên dùng view CLEAN** để phản ánh doanh thu thực tế, đồng thời báo cáo kèm phân tích độ nhạy với view STRICT khi cần minh bạch.

**Hiệu quả theo địa điểm & danh mục**

Về địa điểm, **Hell’s Kitchen** dẫn đầu với xấp xỉ **$236.5k**, theo sau là **Astoria ($232.2k)** và **Lower Manhattan ($230.1k)**. Về danh mục, **Coffee** là nhóm lõi với khoảng **$270k** doanh thu, kế đến là **Tea ($196.5k)** và **Bakery ($82k)**. Nhóm **Coffee beans** có **giá TB cao (~$21)** nhưng **tỷ trọng doanh thu nhỏ (~$40.1k)**, gợi ý tính chất niche/sưu tầm hơn là mặt hàng chủ lực.

### Phân tích theo thời gian (Daily/MA7, Day-of-Week, Hour, Heatmap)

Bước này giúp bạn thấy xu hướng & mùa vụ: (1) Doanh thu theo ngày và đường MA7 để làm mượt; (2) theo thứ (DoW) để tối ưu lịch nhân sự/khuyến mãi; (3) theo giờ để nhận diện khung giờ vàng; (4) heatmap (Giờ × Thứ) toàn hệ thống và cho store top. Kết quả sẽ dùng df\_used (đã chọn CLEAN ở Bước 3). Nếu muốn chạy với STRICT, chỉ cần đổi VIEW ở Bước 3 hoặc thay df\_used bên dưới.

Kết quả mong đợi

* Line (Daily + MA7): đường MA7 mượt, dễ thấy xu hướng; có thể có đỉnh theo mùa/chiến dịch.
* Bar DoW: Cuối tuần thường cao hơn ngày thường (tùy dữ liệu); AOV có thể nhỉnh hơn ở Fri/Sat.
* Bar Hour: Đỉnh vào sáng (7–10h) và trưa (11–14h); chiều muộn thấp dần.
* Heatmap: Các ô sáng nhất cho biết khung giờ vàng theo từng ngày; heatmap store top giúp tối ưu ca làm/khuyến mãi tại cửa hàng đó.

**Ảnh kết quả output Bước 4**

![](data:image/png;base64...)

![](data:image/png;base64...)

![](data:image/png;base64...)

![](data:image/png;base64...)

![](data:image/png;base64...)

![](data:image/png;base64...)

![](data:image/png;base64...)

![](data:image/png;base64...)

![](data:image/png;base64...)

![](data:image/png;base64...)

**Chất lượng dữ liệu:**

**Xu hướng theo ngày & tuần**

* **Daily + MA7:** đường MA7 cho thấy xu hướng **tăng liên tục**; một vài nhịp giảm ngắn ở cuối tháng/đầu tháng (điển hình “cuối kỳ – đầu kỳ”).
* **Weekly:** doanh thu tuần đầu tháng 1 ở mức thấp, sau đó **leo dốc rõ rệt** và đạt vùng **đỉnh ~cuối 6**.

**Theo thứ (DoW)**

* Doanh thu **thứ hai → thứ sáu** tương đối **đồng đều và nhỉnh** hơn cuối tuần; **thứ bảy thấp hơn** nhẹ, **chủ nhật** nhích lại đôi chút.
* **AOV đồng đều** quanh ~$4.6–$4.7 ở mọi ngày → **giỏ hàng/đơn không đổi nhiều** theo thứ.

**Theo giờ trong ngày & heatmap**

* **Giờ vàng: 7–10h** đỉnh rất rõ. Từ **12–16h** ổn định; **sau 17h** giảm dần.
* **Heatmap toàn hệ thống:** dải sáng đậm tập trung **sáng sớm - giữa sáng** ở mọi ngày; mức hoạt động chiều tối mờ rõ.

### Phân tích theo sản phẩm (Category/Type/Detail)

Bước này giúp xác định nhóm sản phẩm kéo doanh thu và cơ hội tối ưu menu. Ta sẽ tổng hợp theo product\_category, product\_type và product\_detail để xem revenue, quantity, orders, avg\_price; vẽ Top N để trực quan hóa; và thêm 1 scatter giá trung bình vs. lượng bán ở mức product\_detail để nhận diện “giá cao – ít bán” (nên giữ làm premium) và “giá thấp – bán nhiều” (ứng viên bundle/upsell). Mặc định dùng df\_used (CLEAN). Nếu bạn muốn “STRICT”, chỉ cần đổi nguồn sang df\_strict.

Kết quả mong đợi

* Bảng & bar chart Top 10 Category/Type/Top 15 Detail: thường Coffee & Tea dẫn dắt doanh thu; Coffee beans doanh thu nhỏ hơn nhưng avg\_price cao hơn (premium).
* Scatter price vs quantity: cụm “giá cao – lượng ít” (ví dụ Civet Cat beans) xuất hiện rõ; cụm “giá thấp – lượng nhiều” tập trung ở đồ uống phổ biến.
* Ma trận Category × Type: giúp nhìn nhanh nhóm con nào đang kéo doanh thu (ví dụ Coffee → brewed/latte, Tea → chai/green tea…).

**Ảnh kết quả output Bước 5**

**![](data:image/png;base64...)**

**![](data:image/png;base64...)**

**![](data:image/png;base64...)**

**![](data:image/png;base64...)**

**![](data:image/png;base64...)**

**![](data:image/png;base64...)**

**![](data:image/png;base64...)**

**Chất lượng dữ liệu:**

**Cơ cấu doanh thu theo Category**

* **Coffee ~ $269.9k (~38.6%)** và **Tea ~ $196.4k (~28.1%)** là hai trụ cột doanh thu ⇒ tổng cộng ~**67%** toàn hệ thống.
* **Bakery ~ $82.3k (~11.8%)**: vai trò **upsell** tốt, giúp tăng items/order.
* **Drinking Chocolate ~ $72.4k (~10.4%)**: nhóm “mùa lạnh/comfort” nhưng vẫn bán tốt xuyên suốt Jan–Jun.
* **Coffee beans ~ $40.1k (~5.7%)**: quy mô nhỏ nhưng **đơn giá rất cao** (avg\_price ~**$21**), kéo **AOV/order ~ $22.9** khi xuất hiện.
* Nhóm nhỏ: **Branded, Loose Tea, Flavours, Packaged Chocolate** – đóng góp ít, chủ yếu bổ trợ.

**Nhận định:** Doanh thu đang dựa chủ yếu vào **đồ uống pha chế**, còn **Coffee beans** giữ vai trò **premium** để nâng AOV và hình ảnh thương hiệu.

**Theo Type (Top 10)**

* Dẫn đầu: **Barista Espresso (~$91k)**, **Brewed Chai tea (~$77k)**, **Hot chocolate (~$72k)**, **Gourmet brewed coffee (~$70k)**…
* Các type top đều là **đồ uống quen thuộc**, nhu cầu **ổn định**, phù hợp để đưa lên **menu board** vị trí nổi bật và tạo **combo**.

**Nhận định:** Espresso và Chai là “ngòi nổ” doanh thu; hot chocolate là “đệm an toàn” (ít rủi ro).

**Theo Product detail (Top 15)**

* Top detail nổi bật: **Latte (Lg/Rg)**, **Cappuccino (Lg/Rg)**, **Morning Sunrise Chai Lg**, **Dark Chocolate (Lg/Rg)**, **Sustainably Grown Organic (Lg/Rg)**, **Brazilian/Ethiopia (Lg/Rg)**…
* Đáng chú ý: phiên bản **Large (Lg)** xuất hiện dày hơn **Regular (Rg)** trong top ⇒ **khách có xu hướng chọn size lớn** khi món đã phổ biến.

**Nhận định:** Cần **đặt phím tắt POS** và **menu card** ưu tiên cho các detail này; chuẩn bị nguyên liệu/bán thành phẩm theo nhu cầu cao (sữa, syrup, pastry đi kèm).

### Phân tích theo Cửa hàng/Khu vực (Store/Location)

Mục tiêu của bước này là xác định cửa hàng kéo doanh thu/AOV tốt nhất, cửa hàng cần hỗ trợ, và khung giờ vàng theo từng nơi để tối ưu ca làm – khuyến mãi. Ta sẽ: (1) tổng hợp hiệu suất theo store\_location (revenue, items, orders, AOV, items/order); (2) vẽ Top 10 store theo doanh thu và theo AOV; (3) dựng heatmap (Giờ × Thứ) cho toàn hệ thống và riêng store top; (4) xem product mix theo Category cho store top; (5) thêm scatter Orders vs. AOV để định vị store “nhiều khách vs. đơn giá trị cao”. Mặc định dùng df\_used (CLEAN). Nếu muốn dùng STRICT: chỉ cần gán df\_used = df\_strict.copy() trước khi chạy cell.

Kết quả mong đợi

* Bảng xếp hạng store theo doanh thu & rev\_share\_%/rev\_cum\_% giúp ta thấy quy tắc 80/20 (vài store đóng góp phần lớn doanh thu).
* Barplot Top 10 theo revenue và AOV: xác định store đơn lớn (AOV cao) vs đông khách (orders cao).
* Heatmap: khung giờ vàng thường rơi vào 7–10h sáng (Mon–Fri), “valley” chiều. So sánh heatmap toàn hệ thống với store top để phân bổ nhân sự & giờ khuyến mãi riêng.
* Product mix của store top cho biết nên đẩy món chủ lực nào (Coffee/Tea/Bakery…) tại địa điểm đó.
* Scatter Orders vs AOV giúp nhận diện store “ngôi sao” (góc phải–trên) và store cần chiến lược đẩy AOV/traffic.

**Ảnh kết quả output Bước 6**

![](data:image/png;base64...)

![](data:image/png;base64...)

![](data:image/png;base64...)

![](data:image/png;base64...)

![](data:image/png;base64...)

**Chất lượng dữ liệu:**

**Hiệu suất theo store (VIEW = CLEAN)**

* **Hell’s Kitchen**: Revenue **$236,511** (≈ **33.85%** share), **50,735 orders**, **71,737 items**, **AOV $4.66**, **items/order 1.41**, **avg\_price ~$3.39**.
* **Astoria**: Revenue **$232,244** (≈ **33.23%**), **50,599 orders**, **70,991 items**, **AOV $4.59** (thấp nhất), **items/order 1.40**, **avg\_price ~$3.38**.
* **Lower Manhattan**: Revenue **$230,057** (≈ **32.92%**), **47,782 orders** (thấp nhất), **71,742 items**, **AOV $4.81** (**cao nhất**), **items/order 1.50** (**cao nhất**), **avg\_price ~$3.37**.

**Nhận xét toàn hệ thống**

* **Đơn giá trung bình (avg\_price)** giữa 3 store **gần như giống nhau** (~$3.37–$3.39) ⇒ khác biệt doanh thu chủ yếu đến từ **traffic (orders)** và **cấu trúc đơn (items/order)**.
* **Lower Manhattan** có **ít giao dịch hơn** nhưng **AOV & items/order cao hơn** → bù lại doanh thu, cho thấy **hành vi mua theo nhóm/upsell tốt**.
* **Astoria** có traffic cao nhưng **AOV thấp hơn** → còn dư địa nâng AOV qua upsell.
* **Hell’s Kitchen** dẫn đầu doanh thu tuyệt đối, cấu trúc đơn ở mức trung bình.

**Top 10 store theo doanh thu & theo AOV (barplot)**

* **Doanh thu:** Hell’s Kitchen ≈ Astoria ≈ Lower Manhattan (chênh lệch nhỏ).
* **AOV:** Lower Manhattan > Hell’s Kitchen > Astoria. → Ưu tiên chiến thuật **nâng AOV** tại Astoria, **giữ AOV** tại Lower Manhattan, và **tăng throughput** cho Hell’s Kitchen (để không mất traffic giờ cao điểm).

**Product mix – ví dụ Hell’s Kitchen (theo Category)**

* **Coffee ~$91.2k**, **Tea ~$64.7k** là trụ cột; **Bakery ~$27.4k** & **Drinking Chocolate ~$23.6k** hỗ trợ; **Coffee beans ~$18.6k** cho **premium/AOV**. → Store này **bán tốt cả đồ uống lẫn beans** ⇒ phù hợp **upsell size/pastry** và **đẩy merch/beans cuối tuần**.

**Định vị store qua scatter Orders với AOV**

* **Hell’s Kitchen** & **Astoria**: **orders ~50.6–50.7k**, AOV **$4.59–$4.66**.
* **Lower Manhattan**: **orders ~47.8k** nhưng **AOV ~ $4.81** (cao nhất).
  → **Lower Manhattan** là “**đơn giá trị cao**” (high AOV), **Astoria** là “**đông khách**” (high orders), **Hell’s Kitchen** cân bằng.

### QA dữ liệu & kiểm tra phân phối

Trước khi tổng hợp báo cáo cuối, ta kiểm tra chất lượng dữ liệu & phân phối giá: (1) “Price ladder” theo product\_category để xem min/median/max có hợp lý; (2) boxplot/violin unit\_price theo category để phát hiện đuôi dài/ngoại lệ; (3) tỷ lệ dòng bị gắn cờ (is\_outlier\_price\_bycat & is\_flag\_rule) theo category để biết ảnh hưởng KPI; (4) in top giá cao để soát thủ công. Nếu có vấn đề (ví dụ ngưỡng âm, category quá nhiều outlier), ta điều chỉnh rule/VIEW hoặc trao đổi với business.

Kết quả mong đợi

* Price ladder: thang giá hợp lý (đồ uống ~3–5); không còn cận dưới “âm” vì ta đã clip ở Bước 2.
* Box/Violin: category đồ uống có phân phối hẹp; Coffee beans có đuôi dài (hợp lệ).
* % flag: nhóm beans/merch có tỷ lệ flag IQR cao (do giá cao và phân phối lệch), “rule nhẹ” chỉ ảnh hưởng ~0.4% tổng dòng (652/149k) như bạn đã thấy — KPI ổn định khi dùng CLEAN.
* Top giá cao: các dòng 45$ (Civet Cat) nổi bật — hợp lệ nhưng nên giữ “cờ” để soát định kỳ.

**Ảnh kết quả output Bước 7**

**![](data:image/png;base64...)**

**![](data:image/png;base64...)**

**![](data:image/png;base64...)**

**![](data:image/png;base64...)**

**![](data:image/png;base64...)**

**![](data:image/png;base64...)**

**Chất lượng dữ liệu:**

**Thang giá (Price ladder) theo product\_category**

* **Coffee beans** (1,753 dòng): **median $19.75**, **q3 $21.00**, **max $45.00** → nhóm **premium**, đuôi trên dài là bình thường.
* **Branded** (747): **hai nấc giá chính $12 và $28** → median **$14.00**, **max $28.00** (phân phối lưỡng đỉnh).
* **Loose Tea** (1,210): **median $8.95**, **max $10.95**.
* **Packaged Chocolate** (487): **median $7.60**, **max $13.33**.
* **Drinking Chocolate** (11,468): **median $4.50**, IQR hẹp; **Coffee** (58,416): **median $3.00**; **Tea** (45,449): **median $2.55**.
* **Flavours** (6,790): **đồng giá $0.80** (phụ gia/add-on cố định).

**Kết luận:** thang giá **logic** theo tính chất sản phẩm; **không có cận dưới âm**; mức **premium** tập trung ở **Coffee beans** và **Branded**.

**Boxplot & Violin theo category**

* Các **đồ uống pha chế** (Coffee/Tea/Drinking Chocolate/Bakery) có **phân phối hẹp**, ổn định.
* **Coffee beans** thể hiện **đuôi trên dài** tới **$45**, **Branded** tới **$28** → đúng kỳ vọng hàng **premium/merch**.
* Không thấy cụm giá bất thường ngoài policy (Flavours = $0.80 cố định).

**Tỷ lệ dòng bị gắn cờ (IQR-by-category & Rule nhẹ)**

* **IQR theo category (pct\_iqr\_bycat):**
  + **Coffee beans 10.84%**, **Loose Tea 10.08%**, **Tea 6.23%** → các nhóm này **phân phối lệch** (nhiều mức giá/loại).
  + **Bakery ~0.25%**, các nhóm đồ uống khác ≈ **0%**.
* **Rule nhẹ P99.5 (pct\_rule):**
  + **Branded 32.40%**, **Coffee beans 22.19%**, **Flavours 0.28%**; còn lại ≈ **0%**.
  + Điều này phản ánh **mức giá cao/premium** hơn là lỗi dữ liệu.

**Kết luận:** tỷ lệ gắn cờ cao tập trung ở **premium**; dùng **CLEAN view** cho KPI và **giữ cờ** để audit, **không xoá** tránh méo kết quả.

# KẾT LUẬN, KIẾN NGHỊ

## Kết luận chính

* **Chất lượng dữ liệu tốt**: không thiếu/trùng; cơ chế gắn cờ IQR & rule nhẹ cho thấy chênh lệch KPI giữa **CLEAN** và **STRICT** nhỏ (**Revenue –3.32%**, **AOV –2.90%**) ⇒ KPI **ổn định** dùng **CLEAN** là hợp lý.
* **KPI tổng quan (CLEAN)** (01/01 → 30/06):Revenue **$698,812**, Orders **149,116**, Items **214,470**, **AOV $4.69**, **Items/Order ~1.44**.
* **Theo thời gian**: xu hướng **tăng** từ Jan→Jun; **cao điểm 7–10h sáng**, trưa giữ nhịp, **valley 15–17h**; weekday nhỉnh hơn weekend.
* **Theo sản phẩm**: **Coffee ($269.9k, 38.6%)** & **Tea ($196.4k, 28.1%)** là trụ cột; **Bakery ($82.3k)** là đòn bẩy upsell; **Coffee beans ($40.1k, avg ≈ $21)** là **premium** kéo AOV. **Top detail**: Sustainably Grown Organic Lg*,* Dark chocolate Lg*,* Latte/Cappuccino (Lg/Rg)*,* Chai Lg*.*
* **Theo cửa hàng**:
* **Hell’s Kitchen**: revenue **$236.5k**, AOV **$4.66**, cân bằng traffic & AOV.
* **Astoria**: revenue **$232.2k**, **AOV thấp nhất $4.59** ⇒ dư địa upsell.
* **Lower Manhattan**: revenue **$230.1k**, **AOV cao nhất $4.81**, **items/order 1.50** nhưng **orders thấp** ⇒ hành vi mua theo nhóm tốt, cần kéo traffic.
* **QA giá**: thang giá hợp lý; tỷ lệ flag cao tập trung ở **premium** (**Branded 32% rule, Coffee beans 22% rule; Coffee beans 10.8% IQR**). **Top giá** là **Civet Cat $45** – hợp lệ.

## Kiến nghị hành động

**Toàn hệ thống**

* **Vận hành buổi sáng (7–10h):** pha sẵn theo mẻ, bố trí **làn nhận đồ nhanh**, chuẩn bị **danh sách nguyên liệu** cho các **mã sản phẩm** bán chạy (Latte/Cappuccino/Chai/Hot Chocolate).
* **Bán gia tăng tại quầy thu ngân (POS):**
  + Mặc định gợi ý **nâng lên cỡ lớn** (+$0.5–0.75) cho dòng Espresso/Latte/Cappuccino.
  + Gợi ý **kèm bánh ngọt** (+$1.5) → mục tiêu **số món/đơn tăng thêm 0.03–0.05**.
* **Khung giờ ưu đãi 15–17h:** tung **gói “Cà phê + Bánh ngọt”** giảm **5–8%**, theo dõi **mức cải thiện** theo từng cửa hàng.
* **Góc sản phẩm cao cấp:** Trưng bày **hạt cà phê & phụ kiện**, bảng “**Pha tại nhà**”; cuối tuần thử **gói 2 túi hạt –5%**.
* **Điều chỉnh giá (nếu phù hợp thị trường):** tăng **2–3%** cho **Latte/Cappuccino cỡ lớn** (mã sản phẩm cầu cao, ít nhạy giá).
* **Kiểm soát chất lượng định kỳ:** lập **danh sách theo dõi** **top 1% mức giá** theo từng nhóm (đặc biệt **Branded**, **Coffee beans**); duy trì 2 chế độ xem **CLEAN/STRICT** trên **bảng điều khiển**.

#

# Danh mục tham khảo

|  |  |
| --- | --- |
| [1] | C. A. Đạt, “Notebook\_phân\_tích\_coffee\_shop\_sales,” 4 10 2025. [Trực tuyến]. Available: https://www.kaggle.com/code/chauanhdat/ph-n-t-ch-coffee-shop-sales. |
| [2] | T. d. i. f. M. A. website, “Dataset\_coffee\_shop\_sales,” 4 10 2025. [Trực tuyến]. Available: https://www.kaggle.com/datasets/ahmedabbas757/coffee-sales. |