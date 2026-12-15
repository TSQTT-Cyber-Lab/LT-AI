<!-- source: S218 | 09-BS/Lap_trinh_AI/02_Ngan_hang_6_de_Lap_trinh_AI.docx -->
# [S218] 02_Ngan_hang_6_de_Lap_trinh_AI.docx

NGÂN HÀNG ĐỀ THI THỰC HÀNH A3

Lập trình cho AI và khoa học dữ liệu • CNTT114V1
06 mã đề AI01–AI06 • 30 nhiệm vụ • 10 điểm/mã đề
Bản biên soạn 07/09/2026 – trình rà soát trước khi tổ chức thi.

Thi thực hành cá nhân 60 phút, không kể phát đề. Chỉ dùng dữ liệu, khung mã, tài liệu ngoại tuyến và API mô phỏng được cấp. Không Internet, trợ lý lập trình AI hoặc trao đổi bài; gọi API mô phỏng là thao tác được phép. Không có thi viết, vấn đáp hoặc bảo vệ riêng. Môi trường và Git được giám thị chuẩn bị trước khi tính giờ.

# Ma trận thiết kế chung

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **Bước** | **CLO** | **Điểm** | **Phút** | **Minh chứng** |
| B1 | CLO 1 | 1,5 | 8 | Hàm, module, JSON, ngoại lệ |
| B2 | CLO 2 | 1,5 | 10 | Pandas, tổng hợp và biểu đồ |
| B3 | CLO 3 | 2,5 | 15 | scikit-learn, chỉ số, diễn giải |
| B4 | CLO 5 | 3,0 | 18 | HTTP/JSON, lỗi, khóa, MCP |
| B5 | CLO 4 | 1,5 | 9 | Tích hợp, Git, báo cáo, nộp |

Hai đề phân loại, hai đề hồi quy và hai đề phân cụm. Mỗi mã lấy mẫu nội dung của CLO 3; toàn bộ học phần phải kết hợp A1/A2 để đánh giá năng lực rộng hơn. Cùng phân bổ điểm/thời gian chưa có nghĩa độ khó tương đương đã được kiểm định.

|  |  |  |
| --- | --- | --- |
| **Mã** | **Bối cảnh** | **Họ mô hình** |
| AI01 | Phân loại khách hàng rời dịch vụ | classification |
| AI02 | Phân loại cảnh báo truy cập | classification |
| AI03 | Hồi quy nhu cầu bán hàng | regression |
| AI04 | Hồi quy thời gian giao hàng | regression |
| AI05 | Phân cụm hành vi mua hàng | clustering |
| AI06 | Phân cụm thiết bị IoT | clustering |

# Tài liệu chung đi kèm

Mỗi thư mục mã đề có DE\_THI.md, API\_CONTRACT.md và TAI\_LIEU\_DUOC\_PHEP.md. Các tệp này là bộ phận của đề thi; giám thị phát cùng dữ liệu và notebook. Hợp đồng API nêu chính xác payload, mã lỗi và schema đầu ra; notebook đã cấp vòng lặp kiểm tra sáu ca API. Thí sinh phải hoàn thiện hàm, không phải tự thiết lập máy chủ.

# AI01 — Phân loại khách hàng rời dịch vụ

Học phần: Lập trình cho AI và khoa học dữ liệu
Hình thức: THỰC HÀNH • Thời gian: 60 phút • Tổng: 10 điểm
Họ tên: ……………………… MSSV: ………………………

Thi thực hành cá nhân 60 phút, không kể phát đề. Chỉ dùng dữ liệu, khung mã, tài liệu ngoại tuyến và API mô phỏng được cấp. Không Internet, trợ lý lập trình AI hoặc trao đổi bài; gọi API mô phỏng là thao tác được phép. Không có thi viết, vấn đáp hoặc bảo vệ riêng. Môi trường và Git được giám thị chuẩn bị trước khi tính giờ.

Từ điển dữ liệu: x1 = Số lượt sử dụng trong tháng; x2 = Số phút hỗ trợ trong tháng; y = Rời dịch vụ (1: có, 0: không). id là mã quan sát; region là nhóm A/B giả lập. Dữ liệu tổng hợp. x2 âm là lỗi, trùng id là bản ghi lặp. Không dùng id/region làm đặc trưng.

Tệp cấp: train.csv, test.csv, tags.json, bai\_lam.ipynb, utils.py, api\_client.py, README.md, .gitignore, API\_CONTRACT.md và TAI\_LIEU\_DUOC\_PHEP.md. Repo đã có commit khởi tạo của giám thị; commit này không tính là commit của sinh viên.

B1 – CLO 1 (1,5 điểm; 8 phút). Hoàn thiện utils.py: clean\_tags(values) bỏ phần tử không phải chuỗi, strip và lower chuỗi, bỏ chuỗi rỗng, loại trùng nhưng giữ thứ tự xuất hiện đầu tiên. save\_json(path, data) ghi JSON UTF-8 bằng with, trả True khi thành công và False khi gặp OSError. Gọi hai hàm từ notebook với tags.json và lưu tags\_clean.json; kiểm tra trường hợp rỗng và lỗi đường dẫn.

B2 – CLO 2 (1,5 điểm; 10 phút). Nạp CSV; bỏ dòng trùng id, chuyển x2 âm thành thiếu, điền x1/x2 thiếu bằng trung vị. Với train/test, chỉ học trung vị trên train rồi dùng lại cho test. Lưu clean.csv, tổng hợp số quan sát và trung bình x1 theo region vào summary.csv; vẽ scatter x1–x2 có nhãn trục, lưu eda.png và ghi một nhận xét dựa trên kết quả. Không dùng id/region làm đặc trưng. Tạo một commit Git sau bước này.

B3 – CLO 3 (2,5 điểm; 15 phút). Tạo pipeline StandardScaler + LogisticRegression(max\_iter=1000, random\_state=42); huấn luyện trên train với x1/x2 để dự đoán y. Trên test, tính ma trận nhầm lẫn theo [0,1], Precision, Recall, F1 cho lớp 1 ở ngưỡng 0,5. Lưu metrics.json và predictions.csv gồm id,y\_true,y\_pred. Diễn giải Recall theo bài toán và nêu một giới hạn.

# AI01 — Tiếp theo

B4 – CLO 5 (3,0 điểm; 18 phút). Hoàn thiện api\_client.analyze(metrics,tags,exam\_code,case="ok",timeout=0.5) theo API\_CONTRACT.md: đọc khóa từ EXAM\_API\_KEY, POST JSON qua HTTP, có timeout và kiểm tra trạng thái/schema. Xử lý thành công, thiếu khóa, HTTP 429, JSON không hợp lệ, schema không hợp lệ và timeout; không làm dừng toàn notebook. Chạy sáu ca được cấp và lưu api\_results.json. Không hard-code/in khóa; cấu hình .gitignore bỏ qua .env và bộ nhớ đệm. Trong README, nêu host–client–server và đề xuất một MCP tool phù hợp dữ liệu của mã đề; không cần cài MCP server.

B5 – CLO 4 (1,5 điểm; 9 phút, gồm nộp). Hoàn thiện README theo mẫu: mục tiêu, luồng dữ liệu → làm sạch → EDA → mô hình → API → báo cáo, kết quả số và giới hạn, nguồn/công cụ, cách chạy lại. Kiểm chứng phản hồi API bằng metrics.json; không coi văn bản mô phỏng là kết luận AI đã xác thực. Restart & Run All, lưu notebook; tạo commit hoàn thiện (ít nhất hai commit của sinh viên có thay đổi thực), xuất git\_log.txt và lich\_su.bundle bằng các lệnh được cấp; nộp một tệp ZIP chứa bài làm và kết quả.

## Nộp bài

MSSV\_AI01.zip gồm notebook, utils.py, api\_client.py, README.md, .gitignore, dữ liệu đầu vào, thư mục ket\_qua, git\_log.txt và lich\_su.bundle. Không nộp .env hoặc thư mục .git. Không đẩy bài lên GitHub.

ket\_qua gồm tags\_clean.json, clean.csv, summary.csv, eda.png, metrics.json, predictions.csv, api\_results.json.

API yêu cầu POST /v1/analyze, Authorization lấy từ EXAM\_API\_KEY, payload exam\_code/metrics/tags; xem hợp đồng cấp kèm. Chỉ gửi chỉ số tổng hợp và tags, không gửi bản ghi cá nhân. Nếu dịch vụ/thiết bị lỗi ngoài bài làm, báo giám thị để lập biên bản.

HẾT ĐỀ — Thời gian từng bước là gợi ý; tổng thời gian bao gồm lưu và nộp.

# AI02 — Phân loại cảnh báo truy cập

Học phần: Lập trình cho AI và khoa học dữ liệu
Hình thức: THỰC HÀNH • Thời gian: 60 phút • Tổng: 10 điểm
Họ tên: ……………………… MSSV: ………………………

Thi thực hành cá nhân 60 phút, không kể phát đề. Chỉ dùng dữ liệu, khung mã, tài liệu ngoại tuyến và API mô phỏng được cấp. Không Internet, trợ lý lập trình AI hoặc trao đổi bài; gọi API mô phỏng là thao tác được phép. Không có thi viết, vấn đáp hoặc bảo vệ riêng. Môi trường và Git được giám thị chuẩn bị trước khi tính giờ.

Từ điển dữ liệu: x1 = Số lần truy cập trong giờ; x2 = Độ trễ trung bình (ms); y = Truy cập bất thường (1: có, 0: không). id là mã quan sát; region là nhóm A/B giả lập. Dữ liệu tổng hợp. x2 âm là lỗi, trùng id là bản ghi lặp. Không dùng id/region làm đặc trưng.

Tệp cấp: train.csv, test.csv, tags.json, bai\_lam.ipynb, utils.py, api\_client.py, README.md, .gitignore, API\_CONTRACT.md và TAI\_LIEU\_DUOC\_PHEP.md. Repo đã có commit khởi tạo của giám thị; commit này không tính là commit của sinh viên.

B1 – CLO 1 (1,5 điểm; 8 phút). Hoàn thiện utils.py: clean\_tags(values) bỏ phần tử không phải chuỗi, strip và lower chuỗi, bỏ chuỗi rỗng, loại trùng nhưng giữ thứ tự xuất hiện đầu tiên. save\_json(path, data) ghi JSON UTF-8 bằng with, trả True khi thành công và False khi gặp OSError. Gọi hai hàm từ notebook với tags.json và lưu tags\_clean.json; kiểm tra trường hợp rỗng và lỗi đường dẫn.

B2 – CLO 2 (1,5 điểm; 10 phút). Nạp CSV; bỏ dòng trùng id, chuyển x2 âm thành thiếu, điền x1/x2 thiếu bằng trung vị. Với train/test, chỉ học trung vị trên train rồi dùng lại cho test. Lưu clean.csv, tổng hợp số quan sát và trung bình x1 theo region vào summary.csv; vẽ scatter x1–x2 có nhãn trục, lưu eda.png và ghi một nhận xét dựa trên kết quả. Không dùng id/region làm đặc trưng. Tạo một commit Git sau bước này.

B3 – CLO 3 (2,5 điểm; 15 phút). Tạo pipeline StandardScaler + LogisticRegression(max\_iter=1000, random\_state=42); huấn luyện trên train với x1/x2 để dự đoán y. Trên test, tính ma trận nhầm lẫn theo [0,1], Precision, Recall, F1 cho lớp 1 ở ngưỡng 0,5. Lưu metrics.json và predictions.csv gồm id,y\_true,y\_pred. Diễn giải Recall theo bài toán và nêu một giới hạn.

# AI02 — Tiếp theo

B4 – CLO 5 (3,0 điểm; 18 phút). Hoàn thiện api\_client.analyze(metrics,tags,exam\_code,case="ok",timeout=0.5) theo API\_CONTRACT.md: đọc khóa từ EXAM\_API\_KEY, POST JSON qua HTTP, có timeout và kiểm tra trạng thái/schema. Xử lý thành công, thiếu khóa, HTTP 429, JSON không hợp lệ, schema không hợp lệ và timeout; không làm dừng toàn notebook. Chạy sáu ca được cấp và lưu api\_results.json. Không hard-code/in khóa; cấu hình .gitignore bỏ qua .env và bộ nhớ đệm. Trong README, nêu host–client–server và đề xuất một MCP tool phù hợp dữ liệu của mã đề; không cần cài MCP server.

B5 – CLO 4 (1,5 điểm; 9 phút, gồm nộp). Hoàn thiện README theo mẫu: mục tiêu, luồng dữ liệu → làm sạch → EDA → mô hình → API → báo cáo, kết quả số và giới hạn, nguồn/công cụ, cách chạy lại. Kiểm chứng phản hồi API bằng metrics.json; không coi văn bản mô phỏng là kết luận AI đã xác thực. Restart & Run All, lưu notebook; tạo commit hoàn thiện (ít nhất hai commit của sinh viên có thay đổi thực), xuất git\_log.txt và lich\_su.bundle bằng các lệnh được cấp; nộp một tệp ZIP chứa bài làm và kết quả.

## Nộp bài

MSSV\_AI02.zip gồm notebook, utils.py, api\_client.py, README.md, .gitignore, dữ liệu đầu vào, thư mục ket\_qua, git\_log.txt và lich\_su.bundle. Không nộp .env hoặc thư mục .git. Không đẩy bài lên GitHub.

ket\_qua gồm tags\_clean.json, clean.csv, summary.csv, eda.png, metrics.json, predictions.csv, api\_results.json.

API yêu cầu POST /v1/analyze, Authorization lấy từ EXAM\_API\_KEY, payload exam\_code/metrics/tags; xem hợp đồng cấp kèm. Chỉ gửi chỉ số tổng hợp và tags, không gửi bản ghi cá nhân. Nếu dịch vụ/thiết bị lỗi ngoài bài làm, báo giám thị để lập biên bản.

HẾT ĐỀ — Thời gian từng bước là gợi ý; tổng thời gian bao gồm lưu và nộp.

# AI03 — Hồi quy nhu cầu bán hàng

Học phần: Lập trình cho AI và khoa học dữ liệu
Hình thức: THỰC HÀNH • Thời gian: 60 phút • Tổng: 10 điểm
Họ tên: ……………………… MSSV: ………………………

Thi thực hành cá nhân 60 phút, không kể phát đề. Chỉ dùng dữ liệu, khung mã, tài liệu ngoại tuyến và API mô phỏng được cấp. Không Internet, trợ lý lập trình AI hoặc trao đổi bài; gọi API mô phỏng là thao tác được phép. Không có thi viết, vấn đáp hoặc bảo vệ riêng. Môi trường và Git được giám thị chuẩn bị trước khi tính giờ.

Từ điển dữ liệu: x1 = Số lượt xem sản phẩm (trăm lượt); x2 = Ngân sách quảng cáo (triệu đồng); y = Doanh số (triệu đồng). id là mã quan sát; region là nhóm A/B giả lập. Dữ liệu tổng hợp. x2 âm là lỗi, trùng id là bản ghi lặp. Không dùng id/region làm đặc trưng.

Tệp cấp: train.csv, test.csv, tags.json, bai\_lam.ipynb, utils.py, api\_client.py, README.md, .gitignore, API\_CONTRACT.md và TAI\_LIEU\_DUOC\_PHEP.md. Repo đã có commit khởi tạo của giám thị; commit này không tính là commit của sinh viên.

B1 – CLO 1 (1,5 điểm; 8 phút). Hoàn thiện utils.py: clean\_tags(values) bỏ phần tử không phải chuỗi, strip và lower chuỗi, bỏ chuỗi rỗng, loại trùng nhưng giữ thứ tự xuất hiện đầu tiên. save\_json(path, data) ghi JSON UTF-8 bằng with, trả True khi thành công và False khi gặp OSError. Gọi hai hàm từ notebook với tags.json và lưu tags\_clean.json; kiểm tra trường hợp rỗng và lỗi đường dẫn.

B2 – CLO 2 (1,5 điểm; 10 phút). Nạp CSV; bỏ dòng trùng id, chuyển x2 âm thành thiếu, điền x1/x2 thiếu bằng trung vị. Với train/test, chỉ học trung vị trên train rồi dùng lại cho test. Lưu clean.csv, tổng hợp số quan sát và trung bình x1 theo region vào summary.csv; vẽ scatter x1–x2 có nhãn trục, lưu eda.png và ghi một nhận xét dựa trên kết quả. Không dùng id/region làm đặc trưng. Tạo một commit Git sau bước này.

B3 – CLO 3 (2,5 điểm; 15 phút). Fit LinearRegression trên train với x1/x2 để dự đoán y. Tính MAE và RMSE trên test bằng scikit-learn/NumPy; lưu metrics.json, predictions.csv gồm id,y\_true,y\_pred. Diễn giải MAE theo đơn vị của y và nêu một giới hạn; không suy diễn nhân quả.

# AI03 — Tiếp theo

B4 – CLO 5 (3,0 điểm; 18 phút). Hoàn thiện api\_client.analyze(metrics,tags,exam\_code,case="ok",timeout=0.5) theo API\_CONTRACT.md: đọc khóa từ EXAM\_API\_KEY, POST JSON qua HTTP, có timeout và kiểm tra trạng thái/schema. Xử lý thành công, thiếu khóa, HTTP 429, JSON không hợp lệ, schema không hợp lệ và timeout; không làm dừng toàn notebook. Chạy sáu ca được cấp và lưu api\_results.json. Không hard-code/in khóa; cấu hình .gitignore bỏ qua .env và bộ nhớ đệm. Trong README, nêu host–client–server và đề xuất một MCP tool phù hợp dữ liệu của mã đề; không cần cài MCP server.

B5 – CLO 4 (1,5 điểm; 9 phút, gồm nộp). Hoàn thiện README theo mẫu: mục tiêu, luồng dữ liệu → làm sạch → EDA → mô hình → API → báo cáo, kết quả số và giới hạn, nguồn/công cụ, cách chạy lại. Kiểm chứng phản hồi API bằng metrics.json; không coi văn bản mô phỏng là kết luận AI đã xác thực. Restart & Run All, lưu notebook; tạo commit hoàn thiện (ít nhất hai commit của sinh viên có thay đổi thực), xuất git\_log.txt và lich\_su.bundle bằng các lệnh được cấp; nộp một tệp ZIP chứa bài làm và kết quả.

## Nộp bài

MSSV\_AI03.zip gồm notebook, utils.py, api\_client.py, README.md, .gitignore, dữ liệu đầu vào, thư mục ket\_qua, git\_log.txt và lich\_su.bundle. Không nộp .env hoặc thư mục .git. Không đẩy bài lên GitHub.

ket\_qua gồm tags\_clean.json, clean.csv, summary.csv, eda.png, metrics.json, predictions.csv, api\_results.json.

API yêu cầu POST /v1/analyze, Authorization lấy từ EXAM\_API\_KEY, payload exam\_code/metrics/tags; xem hợp đồng cấp kèm. Chỉ gửi chỉ số tổng hợp và tags, không gửi bản ghi cá nhân. Nếu dịch vụ/thiết bị lỗi ngoài bài làm, báo giám thị để lập biên bản.

HẾT ĐỀ — Thời gian từng bước là gợi ý; tổng thời gian bao gồm lưu và nộp.

# AI04 — Hồi quy thời gian giao hàng

Học phần: Lập trình cho AI và khoa học dữ liệu
Hình thức: THỰC HÀNH • Thời gian: 60 phút • Tổng: 10 điểm
Họ tên: ……………………… MSSV: ………………………

Thi thực hành cá nhân 60 phút, không kể phát đề. Chỉ dùng dữ liệu, khung mã, tài liệu ngoại tuyến và API mô phỏng được cấp. Không Internet, trợ lý lập trình AI hoặc trao đổi bài; gọi API mô phỏng là thao tác được phép. Không có thi viết, vấn đáp hoặc bảo vệ riêng. Môi trường và Git được giám thị chuẩn bị trước khi tính giờ.

Từ điển dữ liệu: x1 = Quãng đường (km); x2 = Số đơn đang chờ; y = Thời gian giao hàng (phút). id là mã quan sát; region là nhóm A/B giả lập. Dữ liệu tổng hợp. x2 âm là lỗi, trùng id là bản ghi lặp. Không dùng id/region làm đặc trưng.

Tệp cấp: train.csv, test.csv, tags.json, bai\_lam.ipynb, utils.py, api\_client.py, README.md, .gitignore, API\_CONTRACT.md và TAI\_LIEU\_DUOC\_PHEP.md. Repo đã có commit khởi tạo của giám thị; commit này không tính là commit của sinh viên.

B1 – CLO 1 (1,5 điểm; 8 phút). Hoàn thiện utils.py: clean\_tags(values) bỏ phần tử không phải chuỗi, strip và lower chuỗi, bỏ chuỗi rỗng, loại trùng nhưng giữ thứ tự xuất hiện đầu tiên. save\_json(path, data) ghi JSON UTF-8 bằng with, trả True khi thành công và False khi gặp OSError. Gọi hai hàm từ notebook với tags.json và lưu tags\_clean.json; kiểm tra trường hợp rỗng và lỗi đường dẫn.

B2 – CLO 2 (1,5 điểm; 10 phút). Nạp CSV; bỏ dòng trùng id, chuyển x2 âm thành thiếu, điền x1/x2 thiếu bằng trung vị. Với train/test, chỉ học trung vị trên train rồi dùng lại cho test. Lưu clean.csv, tổng hợp số quan sát và trung bình x1 theo region vào summary.csv; vẽ scatter x1–x2 có nhãn trục, lưu eda.png và ghi một nhận xét dựa trên kết quả. Không dùng id/region làm đặc trưng. Tạo một commit Git sau bước này.

B3 – CLO 3 (2,5 điểm; 15 phút). Fit LinearRegression trên train với x1/x2 để dự đoán y. Tính MAE và RMSE trên test bằng scikit-learn/NumPy; lưu metrics.json, predictions.csv gồm id,y\_true,y\_pred. Diễn giải MAE theo đơn vị của y và nêu một giới hạn; không suy diễn nhân quả.

# AI04 — Tiếp theo

B4 – CLO 5 (3,0 điểm; 18 phút). Hoàn thiện api\_client.analyze(metrics,tags,exam\_code,case="ok",timeout=0.5) theo API\_CONTRACT.md: đọc khóa từ EXAM\_API\_KEY, POST JSON qua HTTP, có timeout và kiểm tra trạng thái/schema. Xử lý thành công, thiếu khóa, HTTP 429, JSON không hợp lệ, schema không hợp lệ và timeout; không làm dừng toàn notebook. Chạy sáu ca được cấp và lưu api\_results.json. Không hard-code/in khóa; cấu hình .gitignore bỏ qua .env và bộ nhớ đệm. Trong README, nêu host–client–server và đề xuất một MCP tool phù hợp dữ liệu của mã đề; không cần cài MCP server.

B5 – CLO 4 (1,5 điểm; 9 phút, gồm nộp). Hoàn thiện README theo mẫu: mục tiêu, luồng dữ liệu → làm sạch → EDA → mô hình → API → báo cáo, kết quả số và giới hạn, nguồn/công cụ, cách chạy lại. Kiểm chứng phản hồi API bằng metrics.json; không coi văn bản mô phỏng là kết luận AI đã xác thực. Restart & Run All, lưu notebook; tạo commit hoàn thiện (ít nhất hai commit của sinh viên có thay đổi thực), xuất git\_log.txt và lich\_su.bundle bằng các lệnh được cấp; nộp một tệp ZIP chứa bài làm và kết quả.

## Nộp bài

MSSV\_AI04.zip gồm notebook, utils.py, api\_client.py, README.md, .gitignore, dữ liệu đầu vào, thư mục ket\_qua, git\_log.txt và lich\_su.bundle. Không nộp .env hoặc thư mục .git. Không đẩy bài lên GitHub.

ket\_qua gồm tags\_clean.json, clean.csv, summary.csv, eda.png, metrics.json, predictions.csv, api\_results.json.

API yêu cầu POST /v1/analyze, Authorization lấy từ EXAM\_API\_KEY, payload exam\_code/metrics/tags; xem hợp đồng cấp kèm. Chỉ gửi chỉ số tổng hợp và tags, không gửi bản ghi cá nhân. Nếu dịch vụ/thiết bị lỗi ngoài bài làm, báo giám thị để lập biên bản.

HẾT ĐỀ — Thời gian từng bước là gợi ý; tổng thời gian bao gồm lưu và nộp.

# AI05 — Phân cụm hành vi mua hàng

Học phần: Lập trình cho AI và khoa học dữ liệu
Hình thức: THỰC HÀNH • Thời gian: 60 phút • Tổng: 10 điểm
Họ tên: ……………………… MSSV: ………………………

Thi thực hành cá nhân 60 phút, không kể phát đề. Chỉ dùng dữ liệu, khung mã, tài liệu ngoại tuyến và API mô phỏng được cấp. Không Internet, trợ lý lập trình AI hoặc trao đổi bài; gọi API mô phỏng là thao tác được phép. Không có thi viết, vấn đáp hoặc bảo vệ riêng. Môi trường và Git được giám thị chuẩn bị trước khi tính giờ.

Từ điển dữ liệu: x1 = Số lần mua hàng; x2 = Chi tiêu (trăm nghìn đồng); y = Không có nhãn. id là mã quan sát; region là nhóm A/B giả lập. Dữ liệu tổng hợp. x2 âm là lỗi, trùng id là bản ghi lặp. Không dùng id/region làm đặc trưng.

Tệp cấp: data.csv, tags.json, bai\_lam.ipynb, utils.py, api\_client.py, README.md, .gitignore, API\_CONTRACT.md và TAI\_LIEU\_DUOC\_PHEP.md. Repo đã có commit khởi tạo của giám thị; commit này không tính là commit của sinh viên.

B1 – CLO 1 (1,5 điểm; 8 phút). Hoàn thiện utils.py: clean\_tags(values) bỏ phần tử không phải chuỗi, strip và lower chuỗi, bỏ chuỗi rỗng, loại trùng nhưng giữ thứ tự xuất hiện đầu tiên. save\_json(path, data) ghi JSON UTF-8 bằng with, trả True khi thành công và False khi gặp OSError. Gọi hai hàm từ notebook với tags.json và lưu tags\_clean.json; kiểm tra trường hợp rỗng và lỗi đường dẫn.

B2 – CLO 2 (1,5 điểm; 10 phút). Nạp CSV; bỏ dòng trùng id, chuyển x2 âm thành thiếu, điền x1/x2 thiếu bằng trung vị. Với train/test, chỉ học trung vị trên train rồi dùng lại cho test. Lưu clean.csv, tổng hợp số quan sát và trung bình x1 theo region vào summary.csv; vẽ scatter x1–x2 có nhãn trục, lưu eda.png và ghi một nhận xét dựa trên kết quả. Không dùng id/region làm đặc trưng. Tạo một commit Git sau bước này.

B3 – CLO 3 (2,5 điểm; 15 phút). Chuẩn hóa x1/x2; fit KMeans(k=2 và k=3, random\_state=42, n\_init=10). Ghi inertia của hai mô hình vào metrics.json. Dùng mô hình k=3 (quy định để so sánh bài làm), lưu predictions.csv gồm id,cluster và cluster\_profile.csv chứa trung bình x1/x2 theo cụm ở đơn vị gốc. Diễn giải một cụm; giải thích vì sao inertia giảm khi tăng k chưa đủ chứng minh k tối ưu.

# AI05 — Tiếp theo

B4 – CLO 5 (3,0 điểm; 18 phút). Hoàn thiện api\_client.analyze(metrics,tags,exam\_code,case="ok",timeout=0.5) theo API\_CONTRACT.md: đọc khóa từ EXAM\_API\_KEY, POST JSON qua HTTP, có timeout và kiểm tra trạng thái/schema. Xử lý thành công, thiếu khóa, HTTP 429, JSON không hợp lệ, schema không hợp lệ và timeout; không làm dừng toàn notebook. Chạy sáu ca được cấp và lưu api\_results.json. Không hard-code/in khóa; cấu hình .gitignore bỏ qua .env và bộ nhớ đệm. Trong README, nêu host–client–server và đề xuất một MCP tool phù hợp dữ liệu của mã đề; không cần cài MCP server.

B5 – CLO 4 (1,5 điểm; 9 phút, gồm nộp). Hoàn thiện README theo mẫu: mục tiêu, luồng dữ liệu → làm sạch → EDA → mô hình → API → báo cáo, kết quả số và giới hạn, nguồn/công cụ, cách chạy lại. Kiểm chứng phản hồi API bằng metrics.json; không coi văn bản mô phỏng là kết luận AI đã xác thực. Restart & Run All, lưu notebook; tạo commit hoàn thiện (ít nhất hai commit của sinh viên có thay đổi thực), xuất git\_log.txt và lich\_su.bundle bằng các lệnh được cấp; nộp một tệp ZIP chứa bài làm và kết quả.

## Nộp bài

MSSV\_AI05.zip gồm notebook, utils.py, api\_client.py, README.md, .gitignore, dữ liệu đầu vào, thư mục ket\_qua, git\_log.txt và lich\_su.bundle. Không nộp .env hoặc thư mục .git. Không đẩy bài lên GitHub.

ket\_qua gồm tags\_clean.json, clean.csv, summary.csv, eda.png, metrics.json, predictions.csv, api\_results.json, cluster\_profile.csv.

API yêu cầu POST /v1/analyze, Authorization lấy từ EXAM\_API\_KEY, payload exam\_code/metrics/tags; xem hợp đồng cấp kèm. Chỉ gửi chỉ số tổng hợp và tags, không gửi bản ghi cá nhân. Nếu dịch vụ/thiết bị lỗi ngoài bài làm, báo giám thị để lập biên bản.

HẾT ĐỀ — Thời gian từng bước là gợi ý; tổng thời gian bao gồm lưu và nộp.

# AI06 — Phân cụm thiết bị IoT

Học phần: Lập trình cho AI và khoa học dữ liệu
Hình thức: THỰC HÀNH • Thời gian: 60 phút • Tổng: 10 điểm
Họ tên: ……………………… MSSV: ………………………

Thi thực hành cá nhân 60 phút, không kể phát đề. Chỉ dùng dữ liệu, khung mã, tài liệu ngoại tuyến và API mô phỏng được cấp. Không Internet, trợ lý lập trình AI hoặc trao đổi bài; gọi API mô phỏng là thao tác được phép. Không có thi viết, vấn đáp hoặc bảo vệ riêng. Môi trường và Git được giám thị chuẩn bị trước khi tính giờ.

Từ điển dữ liệu: x1 = Số giờ hoạt động trong tuần; x2 = Điện năng tiêu thụ (kWh); y = Không có nhãn. id là mã quan sát; region là nhóm A/B giả lập. Dữ liệu tổng hợp. x2 âm là lỗi, trùng id là bản ghi lặp. Không dùng id/region làm đặc trưng.

Tệp cấp: data.csv, tags.json, bai\_lam.ipynb, utils.py, api\_client.py, README.md, .gitignore, API\_CONTRACT.md và TAI\_LIEU\_DUOC\_PHEP.md. Repo đã có commit khởi tạo của giám thị; commit này không tính là commit của sinh viên.

B1 – CLO 1 (1,5 điểm; 8 phút). Hoàn thiện utils.py: clean\_tags(values) bỏ phần tử không phải chuỗi, strip và lower chuỗi, bỏ chuỗi rỗng, loại trùng nhưng giữ thứ tự xuất hiện đầu tiên. save\_json(path, data) ghi JSON UTF-8 bằng with, trả True khi thành công và False khi gặp OSError. Gọi hai hàm từ notebook với tags.json và lưu tags\_clean.json; kiểm tra trường hợp rỗng và lỗi đường dẫn.

B2 – CLO 2 (1,5 điểm; 10 phút). Nạp CSV; bỏ dòng trùng id, chuyển x2 âm thành thiếu, điền x1/x2 thiếu bằng trung vị. Với train/test, chỉ học trung vị trên train rồi dùng lại cho test. Lưu clean.csv, tổng hợp số quan sát và trung bình x1 theo region vào summary.csv; vẽ scatter x1–x2 có nhãn trục, lưu eda.png và ghi một nhận xét dựa trên kết quả. Không dùng id/region làm đặc trưng. Tạo một commit Git sau bước này.

B3 – CLO 3 (2,5 điểm; 15 phút). Chuẩn hóa x1/x2; fit KMeans(k=2 và k=3, random\_state=42, n\_init=10). Ghi inertia của hai mô hình vào metrics.json. Dùng mô hình k=3 (quy định để so sánh bài làm), lưu predictions.csv gồm id,cluster và cluster\_profile.csv chứa trung bình x1/x2 theo cụm ở đơn vị gốc. Diễn giải một cụm; giải thích vì sao inertia giảm khi tăng k chưa đủ chứng minh k tối ưu.

# AI06 — Tiếp theo

B4 – CLO 5 (3,0 điểm; 18 phút). Hoàn thiện api\_client.analyze(metrics,tags,exam\_code,case="ok",timeout=0.5) theo API\_CONTRACT.md: đọc khóa từ EXAM\_API\_KEY, POST JSON qua HTTP, có timeout và kiểm tra trạng thái/schema. Xử lý thành công, thiếu khóa, HTTP 429, JSON không hợp lệ, schema không hợp lệ và timeout; không làm dừng toàn notebook. Chạy sáu ca được cấp và lưu api\_results.json. Không hard-code/in khóa; cấu hình .gitignore bỏ qua .env và bộ nhớ đệm. Trong README, nêu host–client–server và đề xuất một MCP tool phù hợp dữ liệu của mã đề; không cần cài MCP server.

B5 – CLO 4 (1,5 điểm; 9 phút, gồm nộp). Hoàn thiện README theo mẫu: mục tiêu, luồng dữ liệu → làm sạch → EDA → mô hình → API → báo cáo, kết quả số và giới hạn, nguồn/công cụ, cách chạy lại. Kiểm chứng phản hồi API bằng metrics.json; không coi văn bản mô phỏng là kết luận AI đã xác thực. Restart & Run All, lưu notebook; tạo commit hoàn thiện (ít nhất hai commit của sinh viên có thay đổi thực), xuất git\_log.txt và lich\_su.bundle bằng các lệnh được cấp; nộp một tệp ZIP chứa bài làm và kết quả.

## Nộp bài

MSSV\_AI06.zip gồm notebook, utils.py, api\_client.py, README.md, .gitignore, dữ liệu đầu vào, thư mục ket\_qua, git\_log.txt và lich\_su.bundle. Không nộp .env hoặc thư mục .git. Không đẩy bài lên GitHub.

ket\_qua gồm tags\_clean.json, clean.csv, summary.csv, eda.png, metrics.json, predictions.csv, api\_results.json, cluster\_profile.csv.

API yêu cầu POST /v1/analyze, Authorization lấy từ EXAM\_API\_KEY, payload exam\_code/metrics/tags; xem hợp đồng cấp kèm. Chỉ gửi chỉ số tổng hợp và tags, không gửi bản ghi cá nhân. Nếu dịch vụ/thiết bị lỗi ngoài bài làm, báo giám thị để lập biên bản.

HẾT ĐỀ — Thời gian từng bước là gợi ý; tổng thời gian bao gồm lưu và nộp.