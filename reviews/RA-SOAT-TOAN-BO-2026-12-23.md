# Rà soát học phần Lập trình cho AI và KHDL (CNTT219V1261.1)

Ngày rà soát: 23/12/2026 · TS. Phan Thanh Sơn

Học phần đang có hai phiên bản không tương thích, nên cần chọn một bản cho học kỳ tới trước khi sửa hay thiết kế slide. Bản 1 là CNTT219V1261.1 trên Drive, LMS và đề thi 09/11/2026: Python cơ bản, NumPy, Pandas, API; A3 thi thực hành 60 phút. Bản 2 là repo lt-ai (xong 20/12/2026): “Lập trình AI (AI401)” dạy học máy, PyTorch, LLM, RAG, Agent; A2 thi giữa kỳ, A3 đồ án nhóm. Riêng bản 1 trên Drive còn lỗi thời ở nhiều tệp và thiếu 4–5 bộ slide; bản 2 đủ bài giảng, lab, đề nhưng chưa có slide nào.

Đã đọc toàn văn: 3 bản đề cương, kịch bản 15 buổi, bộ bài tập, ngân hàng câu hỏi, đề tài A2, đề tài A3, rubric, 6 mã đề A3 (AI01–AI06) và 2 slide mẫu (W01a, Buổi 12). Chưa kiểm tra được LMS vì cần đăng nhập. Bản đề cương ctdt\_v2 và bản “A3 thực hành 60 phút” chỉ nằm trên ổ G:, không có trên Drive.

## Phiên bản trong repo lt-ai (nhánh claude/hoc-lieu-lt-ai)

Repo có đủ nội dung văn bản cho 15 tuần nhưng chưa có slide nào.

| Hạng mục | Tình trạng |
| --- | --- |
| Đề cương AI401, 6 CLO | Có; PLO1–5 là giả định, đơn vị và người biên soạn để trống |
| Bài giảng tuần 1–15 | Có, đã qua vòng phản biện |
| Lab 01–14 (không có lab 08 vì thi) | Có starter, lời giải, test tự động; LAB-04 (PyTorch, CNN) đang blocked chờ chạy test trên máy có PyTorch |
| A1, A2 (2 mã đề), A3 | Có đề, đáp án, rubric; A3 rubric 22 chỉ báo và phiếu vấn đáp 24 câu |
| Slide | Chưa có. SLD-01…15 ghi “done” nhưng thực tế bị bỏ qua vì không dùng Canva; chỉ có dàn ý tuần 2 |
| DOCX xuất (exports/) | 4 tệp, định dạng mặc định của pandoc, chưa theo mẫu trường, sơ đồ Mermaid còn ở dạng mã |
| Câu hỏi mở | 50 câu ở curriculum/00-syllabus/ma-tran-tong-hop.md mục 5 |

Những điểm lệch với CNTT219V1261.1:

- **Tên và mã:** “Lập trình AI / AI401” thay cho “Lập trình cho AI và KHDL / CNTT219V1261.1”; mã AI401 không có trong CTĐT.
- **Python cơ bản:** sinh viên tự học trước tuần 1; CNTT219 dành 6 buổi đầu dạy Python.
- **Học máy:** dạy scikit-learn, CNN, Transformer, tinh chỉnh LoRA, RAG, Agent; ngược quyết định 15/10/2026 không dạy thuật toán học máy.
- **Đánh giá:** A2 là thi thực hành giữa kỳ tuần 8 (CNTT219: bài tập lớn Pandas); A3 là đồ án nhóm 2–3 bảo vệ tuần 15 (CNTT219: thi thực hành cá nhân 60 phút).
- **Hạ tầng:** cần khoá API Gemini, LM Studio, Docker và PyTorch ở phòng máy; chưa có xác nhận.
- **Phê duyệt:** đổi nội dung lớn như vậy có lẽ cần khoa duyệt lại đề cương; tôi chưa thấy văn bản nào về việc này.

Trên máy rà soát, 8 lab báo lỗi khi chạy test vì thiếu thư viện (scikit-learn, FastAPI, LangChain), không phải lỗi mã; nhật ký ghi các lab này đã PASS trên máy biên soạn.

## Mức 1: phải xử lý trước học kỳ tới

| # | Vấn đề | Nơi | Đề xuất |
| --- | --- | --- | --- |
| 1 | Đề thi A3 (6 mã đề, thi 09/11/2026) có B3 = LogisticRegression, LinearRegression hoặc KMeans; ma trận CLO của đề ghi CLO 3 = scikit-learn. LMS và giáo trình từ 15/10 ghi B3 không còn mô hình. | Mau-de-thi/AI01–AI06 | Thầy chốt giữ hay bỏ học máy trong A3, rồi đồng bộ cả bộ theo quyết định đó |
| 2 | Cả 3 bản đề cương trên Drive đều ghi mã CNTT114V1, A3 = đồ án bảo vệ 15+15 phút, tuần 11–13 dạy học máy, CLO 3 = học máy. Không khớp LMS. Bản đúng (ctdt\_v2) chỉ ở ổ G:. | 00-DE-CUONG (2 bản) và bản trên shared drive của khoa (sửa 11/11/2026) | Đưa ctdt\_v2 lên Drive thay 3 bản cũ. Bản ở shared drive tôi không có quyền sửa |
| 3 | Kịch bản 15 buổi, bộ bài tập (tuần 12–13), ngân hàng câu hỏi (chương 7: 15 câu + TL.10–12 về học máy) và rubric (phiếu chấm A3 kiểu bảo vệ đồ án) vẫn theo bản cũ. | 01-BAI-GIANG, 03-BAI-TAP, 04-DANH-GIA | Viết lại Buổi 11–16, bài tập tuần 12–13 (LMS đã có bản mới), thay chương 7 bằng JSON, đọc tệp lớn, module và Git |
| 4 | Không có rubric và đáp án chấm cho đề thi A3 60 phút (B1–B5). Ngân hàng 9 đề tài đồ án A3 đã lỗi thời. | 04-DANH-GIA, 05-DE-TAI-DU-AN/A3 | Soạn rubric và đáp án chấm cho 6 mã đề; chuyển ngân hàng đồ án A3 vào \_Ban-cu |
| 5 | Thiếu slide W02, W04, W06, W15 (LMS Buổi 2, 4, 6, 15 vẫn placeholder). W11\_RONG và W15\_RONG là tệp 0 byte. Buổi 11 chỉ có W11 (tổng quan học máy), chưa có slide tổ chức mã và mẫu báo cáo A2. Slides-PDF chưa có PDF Buổi 12, 13. | 01-BAI-GIANG/Slides | Soạn mới, xem bảng mức đủ của slide bên dưới |
| 6 | Tên trường, khoa và logo cũ: W01a ghi “Trường ĐH Thái Bình Dương”, tháng 9/2025; slide Buổi 12 ghi “ĐH Victoria Thái Bình Dương”; đề cương ghi “TRƯỜNG ĐH victoria THÁI BÌNH DƯƠNG”. Mọi tệp ghi “Khoa CNTT và Bán dẫn”; mẫu slide dùng Logo-TBD-vuong.png. | Mọi tệp | Đổi sang Victoria Pacific University, Khoa Hàng không và Công nghệ ứng dụng, logo VPU |

## Mức 2: mâu thuẫn và lỗi chất lượng

- **Mã học phần:** CNTT114V1 (đề cương, kịch bản, DE\_THI.md), CNTT219V1 (đề thi), CNTT219V1261.1 (LMS, slide Buổi 12), lớp CNTT219V12611 (đề thi). Tên tệp đề thi ghi HK1-2526 nhưng đầu đề ghi năm học 2026–2027.
- **Ô ký đề cương:** Trưởng khoa ghi ThS. Nguyễn Đăng Bắc (2 bản) và TS. Nguyễn Trùng Lập (1 bản). Ô giảng viên phụ trách chính để trống ở cả 3 bản, dù đã chốt TS. Phan Thanh Sơn ngày 7/9.
- **Tuần và buổi:** tài liệu tính theo 15 tuần, thực tế dạy 2 buổi/tuần (T7+CN). Bộ bài tập ghi hạn 23h59 chủ nhật của tuần; LMS đặt 23:55 ngày trước buổi kế tiếp. Mốc A2, A3 ghi theo tuần.
- **Nơi nộp:** bộ bài tập ghi Google Classroom; thực tế dùng LMS Moodle.
- **Ma trận PLO:** vẫn 9 cột chưa đối chiếu CTĐT. Hàng mức độ đóng góp ghi M cho PLO 5–9 dù không CLO nào nối với các PLO này.
- **Bảng lệch cột:** ma trận phủ CLO trong đề cương lệch cột (CLO 3–5 hiện như chỉ A1 đánh giá); dòng A1.2 trong bảng tóm tắt lệch; phụ lục CLO của bộ bài tập dồn hết dấu vào cột CLO 1, kể cả NumPy và Pandas.
- **Tự mâu thuẫn:** bài tập tuần 14 ghi “bài đánh giá CLO 5 duy nhất ngoài A3” trong khi tuần 13 phần B cũng đánh giá CLO 5. Ngân hàng câu hỏi nói “thiên về Nhớ và Hiểu” nhưng bảng của chính nó cho Áp dụng 47%.
- **Lỗi câu hỏi:** C4.10 giải thích “phương án thứ ba là Min-Max” nhưng Min-Max là phương án B. C1.09 dùng ngoặc kép cong trong f-string, chép vào máy sẽ lỗi cú pháp.
- **Tài liệu được nhắc nhưng không có:** thư mục 07-DU-LIEU-MAU (titanic.csv, du-lieu-ban.csv, bieu-do-sai.png cho bài tuần 8 và 10), 08-VIDEO/NumPy-chi-tiet, đề kiểm tra Python buổi 6 (4 bài, 60 phút, 40% A1.1).
- **Đề thi A3:** chân trang hiện “Trang /2 2” (hỏng trường số trang). AI05, AI06 chỉ có data.csv nhưng câu 2 vẫn nhắc train/test, dễ gây nhầm.
- **A2:** tệp gốc có 8 đề (A2-08 tự chọn, duyệt trước tuần 7), trang LMS chỉ có 7 đề. Rubric yêu cầu ≥ 5 commit, tệp đề tài chỉ phạt trường hợp 1 commit phút chót.
- **Điều kiện đạt:** “dự lớp ≥ 70%” chỉ có trong rubric, đề cương không ghi là điều kiện đạt.
- **Slide W01a:** chuẩn đầu ra 6 ý không khớp 5 CLO, còn mục “Chạy LLMs cục bộ”, còn liên kết trang mẫu slide miễn phí ở cuối, có lỗi chính tả “nNền tảng”.

## Mức 3: dọn dẹp

- Slide học máy cũ W11, W12a/b, W13a/b (pptx và pdf), W13b\_Phu-luc: chuyển vào \_Ban-cu.
- 05-DE-TAI-DU-AN/A3 còn tệp đề tài nhận diện khuôn mặt (docx, pdf) và B6.39-44.pdf chưa rõ mục đích.
- 2 tệp ghi chú txt 0 byte trong Slides; Tien-ich\_doi-font-slide.py nằm trong thư mục kịch bản.
- Bai thuc hanh A3.zip có 2 bản ở 2 thư mục khác nhau.
- Cau-hoi-trac-nghiem-1\_ban-cu trong \_Ban-cu theo ghi nhận 8/2026 còn ký hiệu trích dẫn của công cụ AI; chưa kiểm lại.

## Mức đủ của slide theo buổi

| Buổi | Slide hiện có | Tình trạng |
| --- | --- | --- |
| 1 | W01a, W01b | Có, nhưng tên trường cũ; W01b 39 MB đang gộp cả nội dung Buổi 2 |
| 2 | Không | Thiếu |
| 3 | W03 | Có |
| 4 | Không | Thiếu |
| 5 | W05 | Có |
| 6 | Không | Thiếu, kèm đề kiểm tra Python |
| 7 | W07 | Có |
| 8 | W08 | Có |
| 9 | W09 | Có |
| 10 | W10 | Có, là mẫu đã dùng cho Buổi 12, 13 |
| 11 | W11 (học máy) | Cần thay: báo cáo A2, tổ chức mã, mẫu slide báo cáo A2 |
| 12 | Buoi12 | Mới (10/2026), cần sửa tên trường và khoa |
| 13 | Buoi13 | Mới (10/2026), cần sửa tên trường và khoa |
| 14 | W13b, W14 | Có, kịch bản đề nghị bổ sung .env, lỗi 429, MCP server chạy được |
| 15 | Không | Thiếu, cần slide ôn tập A3 |
| 16 | Thi A3 | Không cần slide; cần trang hướng dẫn phòng thi |

## Chưa kiểm tra được

- **LMS:** cần đăng nhập. Phần trên dựa vào ghi chép ngày 15/10/2026. Cần xem lại trang Giới thiệu, trang Đánh giá, 16 section, resource Buổi 2, 4, 6, 15, ngân hàng câu hỏi GIFT đã nạp chưa, Buổi 16 có lịch thi chưa.
- **Ổ G::** bản ctdt\_v2 và bản đề cương A3 thực hành 60 phút.
- **Nội dung slide W03–W14:** mới đọc 2 slide mẫu.

## Đề xuất sửa, chờ thầy chọn

1. F0. Chọn phiên bản cho học kỳ tới: (a) CNTT219V1261.1 theo đề cương đã duyệt; (b) AI401 trong repo, cần duyệt lại đề cương; hoặc (c) giữ khung CNTT219, lấy bài giảng và lab phần NumPy, Pandas, API, MCP từ repo. Các mục sau tùy lựa chọn này.
2. F1. Chốt phạm vi học máy trong A3 (giữ ở câu 3 hay bỏ). Áp dụng cho (a) và (c).
3. F2. Đưa bản đề cương đúng lên Drive thay 3 bản cũ; bản trên shared drive của khoa cần thầy hoặc khoa thay.
4. F3. Viết lại kịch bản Buổi 11–16, bài tập tuần 12–13, chương 7 ngân hàng câu hỏi và tệp GIFT.
5. F4. Soạn rubric và đáp án chấm B1–B5 cho 6 mã đề A3; chuyển ngân hàng đồ án A3 vào \_Ban-cu.
6. F5. Thống nhất trong mọi tệp: mã học phần, tên trường, tên khoa, trưởng khoa, giảng viên phụ trách, “Buổi” thay “Tuần”, hạn nộp, nơi nộp.
7. F6. Sửa các bảng lệch cột và các lỗi nội dung ở Mức 2; dọn slide và tệp cũ vào \_Ban-cu.
8. F7. Nếu chọn (b): trả lời 50 câu hỏi mở, chạy test LAB-04 trên máy có PyTorch, điền đơn vị, người biên soạn, tên trường VPU, sửa trạng thái SLD trong backlog cho đúng.
9. F8. Thiết kế chi tiết PPTX theo mẫu W10/Buổi 12 và nhận diện VPU, xuất tệp đặc tả cho Claude Code: với (a) là W02, W04, W06, Buổi 11, W15 và làm lại W01a; với (b) là 15 bộ từ bài giảng trong repo.

## Nguồn

- [Thư mục BG LT AI&KHDL](https://drive.google.com/drive/folders/1dMpJXp6dg287oGNMKobDTEL50Y6OuTcR)
- [Đề cương CNTT219V12511 2026 (00-DE-CUONG)](https://drive.google.com/file/d/1NhZT_5AE38AR5dtmNy6t4kSMC5XVVzJO/view?usp=drivesdk)
- [Đề cương CNTT114V1 2026](https://drive.google.com/file/d/16ha2fq8WwFUcYLzv2claBLWsqXh68wR0/view?usp=drivesdk)
- [Đề cương trên shared drive của khoa](https://drive.google.com/file/d/1Hn-xgOhk5cn0BNI-_bmA05gNIB-PeY3b/view?usp=drivesdk)
- [Kịch bản giảng dạy 15 buổi](https://drive.google.com/file/d/173oZ1wJytxUiEVm4SCMFcb-CDd9gDjHc/view?usp=drivesdk)
- [Bộ bài tập theo tuần](https://drive.google.com/file/d/1WCTa9pnDWLXSFuy75g5gPFBLiZ_UbMlB/view?usp=drivesdk)
- [Ngân hàng câu hỏi](https://drive.google.com/file/d/176NcNqe5YgiMDAbJFLTCPCU2-K-UNoEy/view?usp=drivesdk)
- [Đề tài A2](https://drive.google.com/file/d/116Bq7lKOYIdUCdaHRPtmkt5jKI67Zo7Q/view?usp=drivesdk)
- [Đề tài A3](https://drive.google.com/file/d/1C-PzGAHyDs5R6QOrbsruxoqY2_heZuq8/view?usp=drivesdk)
- [Rubric và phiếu chấm](https://drive.google.com/file/d/1hLbLU80cqNj5FENJnn47qEMBCvBAykw3/view?usp=drivesdk)
- [Đề thi A3 mã AI01](https://drive.google.com/file/d/1M-X8qt-hMnSlPxpawBRc__pD60I5fVyM/view?usp=drivesdk)
- [Slide W01a](https://drive.google.com/file/d/1TtZG3PfmPa6_zDuw81TVVKmAtQAsrEEx/view?usp=drivesdk)
- [Slide Buổi 12](https://drive.google.com/file/d/1hPpdUk5a8yS3vJEcvMjZlWhzlZvtrnNt/view?usp=drivesdk)
