<!-- source: S219 | 09-BS/Lap_trinh_AI/03_Dap_an_Rubric_Lap_trinh_AI.docx -->
# [S219] 03_Dap_an_Rubric_Lap_trinh_AI.docx

ĐÁP ÁN, RUBRIC VÀ KẾT QUẢ THAM CHIẾU

DÀNH CHO GIẢNG VIÊN • CNTT114V1 • AI01–AI06
Không phát tài liệu này hoặc thư mục giang\_vien cho sinh viên.

# Nguyên tắc chấm

Chấm từng tiêu chí theo minh chứng mã và đầu ra; tổng tối đa 10 điểm. B1/B2/B3/B4/B5 lần lượt 1,5/1,5/2,5/3,0/1,5. Chấp nhận cách viết tương đương đạt yêu cầu. Không trừ lặp một lỗi đầu nguồn: bước sau vẫn nhận điểm phương pháp nếu logic đúng, điểm kết quả chỉ cấp khi có minh chứng đúng. Nếu B3 chưa hoàn thành, giám khảo có thể dùng một metrics mẫu để kiểm tra riêng api\_client; đó là kiểm tra hàm khi chấm, không thay điểm kết quả B3.

Dung sai tham chiếu chỉ số: 10⁻⁴ ở cùng cấu hình. Sai khác thư viện phải xem xét mã/cấu hình, không chấm bằng so chuỗi duy nhất. Nhãn cụm có thể hoán vị. Không chấm tốc độ máy hoặc văn phong vượt rubric. Quy chế gian lận/hoãn thi áp dụng theo Nhà trường, không tự đặt mức phạt. Điểm A\* ngoài A3 giữ nguyên theo đề cương và không thay điều kiện A3 ≥ 4,0.

# B1: Rubric chung

|  |  |
| --- | --- |
| **Tiêu chí** | **Điểm** |
| Chuẩn hóa chỉ chuỗi; strip/lower đúng | 0,25 |
| Bỏ chuỗi rỗng và loại trùng | 0,25 |
| Giữ thứ tự xuất hiện đầu tiên; dùng cấu trúc phù hợp | 0,25 |
| Ghi JSON UTF-8 bằng with và trả True | 0,25 |
| Bắt OSError, trả False; không làm dừng chương trình | 0,25 |
| Import/tái sử dụng trong notebook; kiểm tra rỗng, lỗi đường dẫn và lưu tags\_clean.json | 0,25 |

# B2: Rubric chung

|  |  |
| --- | --- |
| **Tiêu chí** | **Điểm** |
| Nạp đúng tệp, loại dòng trùng id | 0,25 |
| Chuyển x2 âm thành thiếu và điền trung vị đúng | 0,25 |
| Không học trung vị từ test; với phân cụm xác nhận hết thiếu; lưu clean.csv | 0,25 |
| Tổng hợp đúng n và mean\_x1 theo region, lưu summary.csv | 0,25 |
| Scatter đúng dữ liệu, có nhãn và lưu eda.png | 0,25 |
| Nhận xét nghiệp vụ có căn cứ từ số/biểu đồ | 0,25 |

# B4: Rubric chung

|  |  |
| --- | --- |
| **Tiêu chí** | **Điểm** |
| POST đúng URL, JSON và Authorization từ môi trường; truyền timeout | 0,50 |
| Kiểm tra trạng thái trước JSON; xử lý 429 (0,25) và HTTP lỗi khác (0,25) | 0,50 |
| Xử lý JSON lỗi (0,25) và schema lỗi (0,25) | 0,50 |
| Bắt timeout đúng, trả lỗi có cấu trúc | 0,25 |
| Thiếu khóa: trả missing\_key và không gửi yêu cầu | 0,25 |
| Đọc summary thành công; chạy các ca và lưu api\_results.json | 0,25 |
| Không hard-code/in khóa; .gitignore có .env và bộ nhớ đệm | 0,25 |
| Giải thích đúng host–client–server (0,25); một MCP tool phù hợp và không nhầm REST với MCP (0,25) | 0,50 |

# B5: Rubric chung

|  |  |
| --- | --- |
| **Tiêu chí** | **Điểm** |
| Tích hợp các bước, sản phẩm chạy lại được, có hướng dẫn | 0,50 |
| README có kết quả đúng và giới hạn; kiểm chứng phản hồi API | 0,25 |
| Ghi nguồn và công cụ trung thực; không bịa số/khẳng định AI thật | 0,25 |
| Có ít nhất hai commit của sinh viên với thay đổi thực và git\_log.txt | 0,25 |
| Git bundle hợp lệ chứa lịch sử; gói nộp đầy đủ, không chứa .env | 0,25 |

# API: bảng kết quả cần có

|  |  |
| --- | --- |
| **Ca** | **Kết quả** |
| ok | ok=true, summary là chuỗi không rỗng |
| missing\_key | ok=false, error=missing\_key; không HTTP |
| rate\_limit | ok=false, error=rate\_limit, status=429 |
| invalid\_json | ok=false, error=invalid\_json |
| bad\_schema | ok=false, error=invalid\_schema |
| timeout | ok=false, error=timeout |
| Khóa không đúng (giám khảo kiểm tra thêm) | ok=false, error=http\_error, status=401 |

Không retry tự động trong bài này. .gitignore không xóa bí mật đã được commit: nếu phát hiện khóa thật từng vào lịch sử phải xử lý theo quy trình an toàn của đơn vị; bộ thi chỉ dùng khóa giả lập, không yêu cầu sinh viên có khóa thật.

# AI01 — Phân loại khách hàng rời dịch vụ

Mã thực thi đầy đủ: 04\_Goi\_thuc\_hanh/giang\_vien/AI01/bai\_lam.ipynb, utils.py và api\_client.py. Đầu ra tham chiếu trong ket\_qua; lịch sử Git mẫu ghi rõ Reference Answer, không phải minh chứng của sinh viên.

|  |  |
| --- | --- |
| **B3: Tiêu chí** | **Điểm** |
| Chọn x1/x2, pipeline và fit chỉ trên train | 0,50 |
| Dự đoán đúng test, lưu id/y\_true/y\_pred và metrics.json | 0,50 |
| Ma trận nhầm lẫn đúng thứ tự (0,25); Precision đúng (0,25) | 0,50 |
| Recall (0,25) và F1 (0,25) đúng cho lớp 1 | 0,50 |
| Diễn giải Recall theo bối cảnh (0,25); giới hạn hợp lý (0,25) | 0,50 |

## B1: Gợi ý chấm

clean\_tags dùng list để giữ thứ tự và set để phát hiện trùng; kết quả [web, mobile]. save\_json bắt OSError, không nuốt lỗi lập trình ngoài yêu cầu.

## B2: Gợi ý chấm

Mã có giám sát: clean 180 dòng, test 60; mã phân cụm: 240 dòng. Không còn trùng id hay thiếu x1/x2. Nhận xét phải có căn cứ từ biểu đồ/tổng hợp.

## B3: Gợi ý chấm

Recall cho biết tỉ lệ trường hợp thực sự thuộc lớp 1 được phát hiện. Tính trên test đã tách; không điều chỉnh mô hình hoặc trung vị từ test. Một chỉ số tổng hợp chưa chứng minh mô hình công bằng hoặc đủ tốt khi triển khai.

## B4: Gợi ý chấm

POST thực đến dịch vụ mô phỏng. Khóa chỉ lấy từ môi trường; không ghi khóa vào log/README. Host là ứng dụng AI, client thuộc host kết nối server; server cung cấp tool đọc/tổng hợp dữ liệu (ví dụ summarize\_metrics). REST endpoint ở đề chưa phải MCP server. Không cần coi dịch vụ mô phỏng là LLM thật.

## B5: Gợi ý chấm

README ghi số thực thi, nguồn dữ liệu tổng hợp và giới hạn. Git bundle là bản lưu lịch sử cục bộ; không đẩy bài thi lên GitHub.

## Kết quả thực thi

Sau làm sạch: 180 dòng; test 60 dòng với đề có giám sát.
precision = 0.838710
recall = 0.838710
f1 = 0.838710
confusion\_matrix = [[24, 5], [5, 26]]
region=A: n=90, mean\_x1=49.966667
region=B: n=90, mean\_x1=58.055556
Ví dụ nhận xét B2: x1 trung bình trên tập đã làm sạch là 54.011; đối chiếu chênh lệch mean\_x1 giữa A/B với summary.csv. Đây là mô tả dữ liệu, không chứng minh nguyên nhân.
Sáu ca API: PASS. Khóa sai trả HTTP 401; Git bundle đã kiểm tra hợp lệ.

# AI02 — Phân loại cảnh báo truy cập

Mã thực thi đầy đủ: 04\_Goi\_thuc\_hanh/giang\_vien/AI02/bai\_lam.ipynb, utils.py và api\_client.py. Đầu ra tham chiếu trong ket\_qua; lịch sử Git mẫu ghi rõ Reference Answer, không phải minh chứng của sinh viên.

|  |  |
| --- | --- |
| **B3: Tiêu chí** | **Điểm** |
| Chọn x1/x2, pipeline và fit chỉ trên train | 0,50 |
| Dự đoán đúng test, lưu id/y\_true/y\_pred và metrics.json | 0,50 |
| Ma trận nhầm lẫn đúng thứ tự (0,25); Precision đúng (0,25) | 0,50 |
| Recall (0,25) và F1 (0,25) đúng cho lớp 1 | 0,50 |
| Diễn giải Recall theo bối cảnh (0,25); giới hạn hợp lý (0,25) | 0,50 |

## B1: Gợi ý chấm

clean\_tags dùng list để giữ thứ tự và set để phát hiện trùng; kết quả [web, mobile]. save\_json bắt OSError, không nuốt lỗi lập trình ngoài yêu cầu.

## B2: Gợi ý chấm

Mã có giám sát: clean 180 dòng, test 60; mã phân cụm: 240 dòng. Không còn trùng id hay thiếu x1/x2. Nhận xét phải có căn cứ từ biểu đồ/tổng hợp.

## B3: Gợi ý chấm

Recall cho biết tỉ lệ trường hợp thực sự thuộc lớp 1 được phát hiện. Tính trên test đã tách; không điều chỉnh mô hình hoặc trung vị từ test. Một chỉ số tổng hợp chưa chứng minh mô hình công bằng hoặc đủ tốt khi triển khai.

## B4: Gợi ý chấm

POST thực đến dịch vụ mô phỏng. Khóa chỉ lấy từ môi trường; không ghi khóa vào log/README. Host là ứng dụng AI, client thuộc host kết nối server; server cung cấp tool đọc/tổng hợp dữ liệu (ví dụ summarize\_metrics). REST endpoint ở đề chưa phải MCP server. Không cần coi dịch vụ mô phỏng là LLM thật.

## B5: Gợi ý chấm

README ghi số thực thi, nguồn dữ liệu tổng hợp và giới hạn. Git bundle là bản lưu lịch sử cục bộ; không đẩy bài thi lên GitHub.

## Kết quả thực thi

Sau làm sạch: 180 dòng; test 60 dòng với đề có giám sát.
precision = 0.750000
recall = 0.857143
f1 = 0.800000
confusion\_matrix = [[24, 8], [4, 24]]
region=A: n=87, mean\_x1=53.390805
region=B: n=93, mean\_x1=47.516129
Ví dụ nhận xét B2: x1 trung bình trên tập đã làm sạch là 50.356; đối chiếu chênh lệch mean\_x1 giữa A/B với summary.csv. Đây là mô tả dữ liệu, không chứng minh nguyên nhân.
Sáu ca API: PASS. Khóa sai trả HTTP 401; Git bundle đã kiểm tra hợp lệ.

# AI03 — Hồi quy nhu cầu bán hàng

Mã thực thi đầy đủ: 04\_Goi\_thuc\_hanh/giang\_vien/AI03/bai\_lam.ipynb, utils.py và api\_client.py. Đầu ra tham chiếu trong ket\_qua; lịch sử Git mẫu ghi rõ Reference Answer, không phải minh chứng của sinh viên.

|  |  |
| --- | --- |
| **B3: Tiêu chí** | **Điểm** |
| Chọn x1/x2, fit LinearRegression chỉ trên train | 0,50 |
| Dự đoán test, lưu id/y\_true/y\_pred và metrics.json | 0,50 |
| MAE đúng | 0,50 |
| RMSE đúng, không nhầm MSE | 0,50 |
| Diễn giải MAE đúng đơn vị (0,25); giới hạn hợp lý (0,25) | 0,50 |

## B1: Gợi ý chấm

clean\_tags dùng list để giữ thứ tự và set để phát hiện trùng; kết quả [web, mobile]. save\_json bắt OSError, không nuốt lỗi lập trình ngoài yêu cầu.

## B2: Gợi ý chấm

Mã có giám sát: clean 180 dòng, test 60; mã phân cụm: 240 dòng. Không còn trùng id hay thiếu x1/x2. Nhận xét phải có căn cứ từ biểu đồ/tổng hợp.

## B3: Gợi ý chấm

MAE là độ lớn sai số tuyệt đối trung bình theo đơn vị y; RMSE nhạy hơn với sai số lớn. Dữ liệu tổng hợp chưa đủ chứng minh hiệu quả ngoài thực tế. Hệ số hoặc scatter không tự xác lập nhân quả.

## B4: Gợi ý chấm

POST thực đến dịch vụ mô phỏng. Khóa chỉ lấy từ môi trường; không ghi khóa vào log/README. Host là ứng dụng AI, client thuộc host kết nối server; server cung cấp tool đọc/tổng hợp dữ liệu (ví dụ summarize\_metrics). REST endpoint ở đề chưa phải MCP server. Không cần coi dịch vụ mô phỏng là LLM thật.

## B5: Gợi ý chấm

README ghi số thực thi, nguồn dữ liệu tổng hợp và giới hạn. Git bundle là bản lưu lịch sử cục bộ; không đẩy bài thi lên GitHub.

## Kết quả thực thi

Sau làm sạch: 180 dòng; test 60 dòng với đề có giám sát.
mae = 2.823334
rmse = 3.571259
region=A: n=83, mean\_x1=51.933735
region=B: n=97, mean\_x1=51.087629
Ví dụ nhận xét B2: x1 trung bình trên tập đã làm sạch là 51.478; đối chiếu chênh lệch mean\_x1 giữa A/B với summary.csv. Đây là mô tả dữ liệu, không chứng minh nguyên nhân.
Sáu ca API: PASS. Khóa sai trả HTTP 401; Git bundle đã kiểm tra hợp lệ.

# AI04 — Hồi quy thời gian giao hàng

Mã thực thi đầy đủ: 04\_Goi\_thuc\_hanh/giang\_vien/AI04/bai\_lam.ipynb, utils.py và api\_client.py. Đầu ra tham chiếu trong ket\_qua; lịch sử Git mẫu ghi rõ Reference Answer, không phải minh chứng của sinh viên.

|  |  |
| --- | --- |
| **B3: Tiêu chí** | **Điểm** |
| Chọn x1/x2, fit LinearRegression chỉ trên train | 0,50 |
| Dự đoán test, lưu id/y\_true/y\_pred và metrics.json | 0,50 |
| MAE đúng | 0,50 |
| RMSE đúng, không nhầm MSE | 0,50 |
| Diễn giải MAE đúng đơn vị (0,25); giới hạn hợp lý (0,25) | 0,50 |

## B1: Gợi ý chấm

clean\_tags dùng list để giữ thứ tự và set để phát hiện trùng; kết quả [web, mobile]. save\_json bắt OSError, không nuốt lỗi lập trình ngoài yêu cầu.

## B2: Gợi ý chấm

Mã có giám sát: clean 180 dòng, test 60; mã phân cụm: 240 dòng. Không còn trùng id hay thiếu x1/x2. Nhận xét phải có căn cứ từ biểu đồ/tổng hợp.

## B3: Gợi ý chấm

MAE là độ lớn sai số tuyệt đối trung bình theo đơn vị y; RMSE nhạy hơn với sai số lớn. Dữ liệu tổng hợp chưa đủ chứng minh hiệu quả ngoài thực tế. Hệ số hoặc scatter không tự xác lập nhân quả.

## B4: Gợi ý chấm

POST thực đến dịch vụ mô phỏng. Khóa chỉ lấy từ môi trường; không ghi khóa vào log/README. Host là ứng dụng AI, client thuộc host kết nối server; server cung cấp tool đọc/tổng hợp dữ liệu (ví dụ summarize\_metrics). REST endpoint ở đề chưa phải MCP server. Không cần coi dịch vụ mô phỏng là LLM thật.

## B5: Gợi ý chấm

README ghi số thực thi, nguồn dữ liệu tổng hợp và giới hạn. Git bundle là bản lưu lịch sử cục bộ; không đẩy bài thi lên GitHub.

## Kết quả thực thi

Sau làm sạch: 180 dòng; test 60 dòng với đề có giám sát.
mae = 3.158089
rmse = 5.665998
region=A: n=82, mean\_x1=53.268293
region=B: n=98, mean\_x1=51.153061
Ví dụ nhận xét B2: x1 trung bình trên tập đã làm sạch là 52.117; đối chiếu chênh lệch mean\_x1 giữa A/B với summary.csv. Đây là mô tả dữ liệu, không chứng minh nguyên nhân.
Sáu ca API: PASS. Khóa sai trả HTTP 401; Git bundle đã kiểm tra hợp lệ.

# AI05 — Phân cụm hành vi mua hàng

Mã thực thi đầy đủ: 04\_Goi\_thuc\_hanh/giang\_vien/AI05/bai\_lam.ipynb, utils.py và api\_client.py. Đầu ra tham chiếu trong ket\_qua; lịch sử Git mẫu ghi rõ Reference Answer, không phải minh chứng của sinh viên.

|  |  |
| --- | --- |
| **B3: Tiêu chí** | **Điểm** |
| Chỉ dùng x1/x2 và chuẩn hóa đúng | 0,50 |
| Fit cả k=2 và k=3 với cấu hình yêu cầu | 0,50 |
| Inertia của hai k đúng và lưu metrics.json | 0,50 |
| Dùng k=3, lưu id/cluster (0,25), hồ sơ cụm đơn vị gốc (0,25) | 0,50 |
| Diễn giải cụm có căn cứ (0,25); giải thích hạn chế inertia (0,25) | 0,50 |

## B1: Gợi ý chấm

clean\_tags dùng list để giữ thứ tự và set để phát hiện trùng; kết quả [web, mobile]. save\_json bắt OSError, không nuốt lỗi lập trình ngoài yêu cầu.

## B2: Gợi ý chấm

Mã có giám sát: clean 180 dòng, test 60; mã phân cụm: 240 dòng. Không còn trùng id hay thiếu x1/x2. Nhận xét phải có căn cứ từ biểu đồ/tổng hợp.

## B3: Gợi ý chấm

Inertia là tổng bình phương khoảng cách tới tâm được gán trong không gian đã chuẩn hóa. Thường giảm khi tăng k nên chỉ hai giá trị chưa đủ chọn k tối ưu; đề quy định dùng k=3. Diễn giải cụm theo trung bình đơn vị gốc; nhãn cụm không phải nhãn đúng/sai và có thể hoán vị.

## B4: Gợi ý chấm

POST thực đến dịch vụ mô phỏng. Khóa chỉ lấy từ môi trường; không ghi khóa vào log/README. Host là ứng dụng AI, client thuộc host kết nối server; server cung cấp tool đọc/tổng hợp dữ liệu (ví dụ summarize\_metrics). REST endpoint ở đề chưa phải MCP server. Không cần coi dịch vụ mô phỏng là LLM thật.

## B5: Gợi ý chấm

README ghi số thực thi, nguồn dữ liệu tổng hợp và giới hạn. Git bundle là bản lưu lịch sử cục bộ; không đẩy bài thi lên GitHub.

## Kết quả thực thi

Sau làm sạch: 240 dòng; test 60 dòng với đề có giám sát.
inertia\_k2 = 227.209683
inertia\_k3 = 27.431707
region=A: n=126, mean\_x1=45.817460
region=B: n=114, mean\_x1=46.842105
Ví dụ nhận xét B2: x1 trung bình trên tập đã làm sạch là 46.304; đối chiếu chênh lệch mean\_x1 giữa A/B với summary.csv. Đây là mô tả dữ liệu, không chứng minh nguyên nhân.
Cụm 0: mean\_x1=79.234, mean\_x2=29.468; diễn giải theo đơn vị ghi trong đề, chấp nhận hoán vị nhãn cụm.
Cụm 1: mean\_x1=18.082, mean\_x2=20.835; diễn giải theo đơn vị ghi trong đề, chấp nhận hoán vị nhãn cụm.
Cụm 2: mean\_x1=44.551, mean\_x2=69.397; diễn giải theo đơn vị ghi trong đề, chấp nhận hoán vị nhãn cụm.
Sáu ca API: PASS. Khóa sai trả HTTP 401; Git bundle đã kiểm tra hợp lệ.

# AI06 — Phân cụm thiết bị IoT

Mã thực thi đầy đủ: 04\_Goi\_thuc\_hanh/giang\_vien/AI06/bai\_lam.ipynb, utils.py và api\_client.py. Đầu ra tham chiếu trong ket\_qua; lịch sử Git mẫu ghi rõ Reference Answer, không phải minh chứng của sinh viên.

|  |  |
| --- | --- |
| **B3: Tiêu chí** | **Điểm** |
| Chỉ dùng x1/x2 và chuẩn hóa đúng | 0,50 |
| Fit cả k=2 và k=3 với cấu hình yêu cầu | 0,50 |
| Inertia của hai k đúng và lưu metrics.json | 0,50 |
| Dùng k=3, lưu id/cluster (0,25), hồ sơ cụm đơn vị gốc (0,25) | 0,50 |
| Diễn giải cụm có căn cứ (0,25); giải thích hạn chế inertia (0,25) | 0,50 |

## B1: Gợi ý chấm

clean\_tags dùng list để giữ thứ tự và set để phát hiện trùng; kết quả [web, mobile]. save\_json bắt OSError, không nuốt lỗi lập trình ngoài yêu cầu.

## B2: Gợi ý chấm

Mã có giám sát: clean 180 dòng, test 60; mã phân cụm: 240 dòng. Không còn trùng id hay thiếu x1/x2. Nhận xét phải có căn cứ từ biểu đồ/tổng hợp.

## B3: Gợi ý chấm

Inertia là tổng bình phương khoảng cách tới tâm được gán trong không gian đã chuẩn hóa. Thường giảm khi tăng k nên chỉ hai giá trị chưa đủ chọn k tối ưu; đề quy định dùng k=3. Diễn giải cụm theo trung bình đơn vị gốc; nhãn cụm không phải nhãn đúng/sai và có thể hoán vị.

## B4: Gợi ý chấm

POST thực đến dịch vụ mô phỏng. Khóa chỉ lấy từ môi trường; không ghi khóa vào log/README. Host là ứng dụng AI, client thuộc host kết nối server; server cung cấp tool đọc/tổng hợp dữ liệu (ví dụ summarize\_metrics). REST endpoint ở đề chưa phải MCP server. Không cần coi dịch vụ mô phỏng là LLM thật.

## B5: Gợi ý chấm

README ghi số thực thi, nguồn dữ liệu tổng hợp và giới hạn. Git bundle là bản lưu lịch sử cục bộ; không đẩy bài thi lên GitHub.

## Kết quả thực thi

Sau làm sạch: 240 dòng; test 60 dòng với đề có giám sát.
inertia\_k2 = 229.938987
inertia\_k3 = 26.466325
region=A: n=138, mean\_x1=48.695652
region=B: n=102, mean\_x1=42.794118
Ví dụ nhận xét B2: x1 trung bình trên tập đã làm sạch là 46.188; đối chiếu chênh lệch mean\_x1 giữa A/B với summary.csv. Đây là mô tả dữ liệu, không chứng minh nguyên nhân.
Cụm 0: mean\_x1=17.667, mean\_x2=20.619; diễn giải theo đơn vị ghi trong đề, chấp nhận hoán vị nhãn cụm.
Cụm 1: mean\_x1=43.705, mean\_x2=70.167; diễn giải theo đơn vị ghi trong đề, chấp nhận hoán vị nhãn cụm.
Cụm 2: mean\_x1=79.385, mean\_x2=29.577; diễn giải theo đơn vị ghi trong đề, chấp nhận hoán vị nhãn cụm.
Sáu ca API: PASS. Khóa sai trả HTTP 401; Git bundle đã kiểm tra hợp lệ.

# Nguồn kỹ thuật đã đối chiếu

Requests – Quickstart: https://requests.readthedocs.io/en/latest/user/quickstart/
MCP – kiến trúc: https://modelcontextprotocol.io/specification/2025-06-18/architecture
Các nguyên lý tham khảo: HTTP lỗi cần kiểm tra riêng với JSON; timeout cần khai báo; MCP phân biệt host, client và server. Giao thức exam-mock là giao thức mô phỏng do bộ đề tự định nghĩa, không phải API thương mại hoặc MCP endpoint.