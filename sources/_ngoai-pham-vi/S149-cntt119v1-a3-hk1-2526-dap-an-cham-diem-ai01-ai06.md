<!-- source: S149 | 04-DANH-GIA/Mau-de-thi/CNTT119V1_A3_HK1-2526_Dap_an_Cham_diem_AI01-AI06.docx -->
# [S149] CNTT119V1_A3_HK1-2526_Dap_an_Cham_diem_AI01-AI06.docx

|  |  |
| --- | --- |
| ![](data:image/png;base64...) | **ĐÁP ÁN VÀ THANG ĐIỂM CHẤM**  **Học kỳ:** 1 **Năm học:** 2026 - 2027  **Tên HP:** Lập trình cho AI và Khoa học dữ liệu  **Mã HP:** CNTT114V1 **Hình thức:** Thực hành cá nhân, 60 phút  **Điểm:** 10 điểm/mã đề (AI01–AI06)  **Đối tượng:** Giảng viên, giám khảo. Không phát cho sinh viên. |

**I. Nguyên tắc chấm**

Chấm từng tiêu chí theo minh chứng mã và đầu ra; tổng tối đa 10 điểm. Câu 1/Câu 2/Câu 3/Câu 4/Câu 5 lần lượt 1,5/1,5/2,5/3,0/1,5. Chấp nhận cách viết tương đương đạt yêu cầu. Không trừ lặp một lỗi đầu nguồn: bước sau vẫn nhận điểm phương pháp nếu logic đúng, điểm kết quả chỉ cấp khi có minh chứng đúng. Nếu Câu 3 chưa hoàn thành, giám khảo có thể dùng một metrics mẫu để kiểm tra riêng api\_client; đó là kiểm tra hàm khi chấm, không thay điểm kết quả Câu 3.

Dung sai tham chiếu chỉ số: 10⁻⁴ ở cùng cấu hình. Sai khác thư viện phải xem xét mã/cấu hình, không chấm bằng so chuỗi duy nhất. Nhãn cụm có thể hoán vị. Không chấm tốc độ máy hoặc văn phong vượt rubric.

Tổng điểm mỗi mã đề: C1 1,5 + C2 1,5 + C3 2,5 + C4 3,0 + C5 1,5 = 10 điểm.

Câu 4 gọi dịch vụ qua EXAM\_API\_URL (mặc định http://127.0.0.1:8765), khóa EXAM\_API\_KEY = MSSV thí sinh.

**II. Rubric chung (áp dụng AI01–AI06)**

**Câu 1 (1,5 điểm)**

|  |  |
| --- | --- |
| **Tiêu chí** | **Điểm** |
| Chuẩn hóa chỉ chuỗi; strip/lower đúng | 0,25 |
| Bỏ chuỗi rỗng và loại trùng | 0,25 |
| Giữ thứ tự xuất hiện đầu tiên; dùng cấu trúc phù hợp | 0,25 |
| Ghi JSON UTF-8 bằng with và trả True | 0,25 |
| Bắt OSError, trả False; không làm dừng chương trình | 0,25 |
| Import/tái sử dụng trong notebook; kiểm tra rỗng, lỗi đường dẫn và lưu tags\_clean.json | 0,25 |

**Câu 2 (1,5 điểm)**

|  |  |
| --- | --- |
| **Tiêu chí** | **Điểm** |
| Nạp đúng tệp, loại dòng trùng id | 0,25 |
| Chuyển x2 âm thành thiếu và điền trung vị đúng | 0,25 |
| Không học trung vị từ test; với phân cụm xác nhận hết thiếu; lưu clean.csv | 0,25 |
| Tổng hợp đúng n và mean\_x1 theo region, lưu summary.csv | 0,25 |
| Scatter đúng dữ liệu, có nhãn và lưu eda.png | 0,25 |
| Nhận xét nghiệp vụ có căn cứ từ số/biểu đồ | 0,25 |

**Câu 5 (3,0 điểm)**

|  |  |
| --- | --- |
| **Tiêu chí** | **Điểm** |
| POST đúng {EXAM\_API\_URL}/v1/analyze; JSON và Authorization lấy từ EXAM\_API\_KEY; truyền timeout | 0,50 |
| Kiểm tra trạng thái trước JSON; xử lý 429 (0,25) và HTTP lỗi khác (0,25) | 0,50 |
| Xử lý JSON lỗi (0,25) và schema lỗi (0,25) | 0,50 |
| Bắt timeout đúng, trả lỗi có cấu trúc | 0,25 |
| Thiếu khóa: trả missing\_key và không gửi yêu cầu | 0,25 |
| Đọc summary thành công; chạy các ca và lưu api\_results.json | 0,25 |
| Không hard-code/in khóa; .gitignore có .env và bộ nhớ đệm | 0,25 |
| Giải thích đúng host–client–server (0,25); một MCP tool phù hợp và không nhầm REST với MCP (0,25) | 0,50 |

**Câu 4 (1,5 điểm)**

|  |  |
| --- | --- |
| **Tiêu chí** | **Điểm** |
| Tích hợp các bước, sản phẩm chạy lại được, có hướng dẫn | 0,50 |
| README có kết quả đúng và giới hạn; kiểm chứng phản hồi API | 0,25 |
| Ghi nguồn và công cụ trung thực; không bịa số/khẳng định AI thật | 0,25 |
| Có ít nhất hai commit của sinh viên với thay đổi thực và git\_log.txt | 0,25 |
| Git bundle hợp lệ chứa lịch sử; gói nộp đầy đủ, không chứa .env | 0,25 |

**III. Bảng kết quả API cần có**

|  |  |
| --- | --- |
| **Ca** | **Kết quả** |
| ok | ok=true, summary là chuỗi không rỗng |
| missing\_key | ok=false, error=missing\_key; không HTTP |
| rate\_limit | ok=false, error=rate\_limit, status=429 |
| invalid\_json | ok=false, error=invalid\_json |
| bad\_schema | ok=false, error=invalid\_schema |
| timeout | ok=false, error=timeout |
| Khóa không đúng: giám khảo đặt EXAM\_API\_KEY khác MSSV để kiểm tra | ok=false, error=http\_error, status=401 |

Không retry tự động trong bài này. .gitignore không xóa bí mật đã được commit: nếu phát hiện khóa thật từng vào lịch sử phải xử lý theo quy trình an toàn của đơn vị; bộ thi chỉ dùng khóa giả lập, không yêu cầu sinh viên có khóa thật.

**IV. Đáp án và rubric theo mã đề**

**AI01 — Phân loại khách hàng rời dịch vụ**

Điểm: C1 1,5 · C2 1,5 · C3 2,5 · C4 3,0 · C5 1,5 = 10.

**Rubric Câu 3 (2,5 điểm)**

|  |  |
| --- | --- |
| **Tiêu chí** | **Điểm** |
| Chọn x1/x2, pipeline và fit chỉ trên train | 0,50 |
| Dự đoán đúng test, lưu id/y\_true/y\_pred và metrics.json | 0,50 |
| Ma trận nhầm lẫn đúng thứ tự (0,25); Precision đúng (0,25) | 0,50 |
| Recall (0,25) và F1 (0,25) đúng cho lớp 1 | 0,50 |
| Diễn giải Recall theo bối cảnh (0,25); giới hạn hợp lý (0,25) | 0,50 |

**Gợi ý chấm**

**C1:** clean\_tags dùng list để giữ thứ tự và set để phát hiện trùng; kết quả [web, mobile]. save\_json bắt OSError, không nuốt lỗi lập trình ngoài yêu cầu.

**C2:** Mã có giám sát: clean 180 dòng, test 60; mã phân cụm: 240 dòng. Không còn trùng id hay thiếu x1/x2. Nhận xét phải có căn cứ từ biểu đồ/tổng hợp.

**C3:** Recall cho biết tỉ lệ trường hợp thực sự thuộc lớp 1 được phát hiện. Tính trên test đã tách; không điều chỉnh mô hình hoặc trung vị từ test. Một chỉ số tổng hợp chưa chứng minh mô hình công bằng hoặc đủ tốt khi triển khai.

**C4:** POST thực đến {EXAM\_API\_URL}/v1/analyze (mặc định http://127.0.0.1:8765). EXAM\_API\_KEY chỉ lấy từ môi trường (khóa giả lập = MSSV thí sinh); không ghi khóa vào log/README. Host là ứng dụng AI, client thuộc host kết nối server; server cung cấp tool đọc/tổng hợp dữ liệu (ví dụ summarize\_metrics). REST endpoint ở đề chưa phải MCP server. Không cần coi dịch vụ mô phỏng là LLM thật.

**C5:** README ghi số thực thi, nguồn dữ liệu tổng hợp và giới hạn. Git bundle là bản lưu lịch sử cục bộ; không đẩy bài thi lên GitHub.

**Kết quả tham chiếu**

Sau làm sạch: 180 dòng; test 60 dòng với đề có giám sát.

precision = 0.838710

recall = 0.838710

f1 = 0.838710

confusion\_matrix = [[24, 5], [5, 26]]

region=A: n=90, mean\_x1=49.966667

region=B: n=90, mean\_x1=58.055556

Ví dụ nhận xét C2: x1 trung bình trên tập đã làm sạch là 54.011; đối chiếu chênh lệch mean\_x1 giữa A/B với summary.csv. Đây là mô tả dữ liệu, không chứng minh nguyên nhân.

Sáu ca API: PASS. Khóa sai trả HTTP 401; Git bundle đã kiểm tra hợp lệ.

**AI02 — Phân loại cảnh báo truy cập**

Điểm: C1 1,5 · C2 1,5 · C3 2,5 · C4 3,0 · C5 1,5 = 10.

**Rubric Câu 3 (2,5 điểm)**

|  |  |
| --- | --- |
| **Tiêu chí** | **Điểm** |
| Chọn x1/x2, pipeline và fit chỉ trên train | 0,50 |
| Dự đoán đúng test, lưu id/y\_true/y\_pred và metrics.json | 0,50 |
| Ma trận nhầm lẫn đúng thứ tự (0,25); Precision đúng (0,25) | 0,50 |
| Recall (0,25) và F1 (0,25) đúng cho lớp 1 | 0,50 |
| Diễn giải Recall theo bối cảnh (0,25); giới hạn hợp lý (0,25) | 0,50 |

**Gợi ý chấm**

**C1:** clean\_tags dùng list để giữ thứ tự và set để phát hiện trùng; kết quả [web, mobile]. save\_json bắt OSError, không nuốt lỗi lập trình ngoài yêu cầu.

**C2:** Mã có giám sát: clean 180 dòng, test 60; mã phân cụm: 240 dòng. Không còn trùng id hay thiếu x1/x2. Nhận xét phải có căn cứ từ biểu đồ/tổng hợp.

**C3:** Recall cho biết tỉ lệ trường hợp thực sự thuộc lớp 1 được phát hiện. Tính trên test đã tách; không điều chỉnh mô hình hoặc trung vị từ test. Một chỉ số tổng hợp chưa chứng minh mô hình công bằng hoặc đủ tốt khi triển khai.

**C4:** POST thực đến {EXAM\_API\_URL}/v1/analyze (mặc định http://127.0.0.1:8765). EXAM\_API\_KEY chỉ lấy từ môi trường (khóa giả lập = MSSV thí sinh); không ghi khóa vào log/README. Host là ứng dụng AI, client thuộc host kết nối server; server cung cấp tool đọc/tổng hợp dữ liệu (ví dụ summarize\_metrics). REST endpoint ở đề chưa phải MCP server. Không cần coi dịch vụ mô phỏng là LLM thật.

**C5:** README ghi số thực thi, nguồn dữ liệu tổng hợp và giới hạn. Git bundle là bản lưu lịch sử cục bộ; không đẩy bài thi lên GitHub.

**Kết quả tham chiếu**

Sau làm sạch: 180 dòng; test 60 dòng với đề có giám sát.

precision = 0.750000

recall = 0.857143

f1 = 0.800000

confusion\_matrix = [[24, 8], [4, 24]]

region=A: n=87, mean\_x1=53.390805

region=B: n=93, mean\_x1=47.516129

Ví dụ nhận xét C2: x1 trung bình trên tập đã làm sạch là 50.356; đối chiếu chênh lệch mean\_x1 giữa A/B với summary.csv. Đây là mô tả dữ liệu, không chứng minh nguyên nhân.

Sáu ca API: PASS. Khóa sai trả HTTP 401; Git bundle đã kiểm tra hợp lệ.

**AI03 — Hồi quy nhu cầu bán hàng**

Điểm: C1 1,5 · C2 1,5 · C3 2,5 · C4 3,0 · C5 1,5 = 10.

**Rubric Câu 3 (2,5 điểm)**

|  |  |
| --- | --- |
| **Tiêu chí** | **Điểm** |
| Chọn x1/x2, fit LinearRegression chỉ trên train | 0,50 |
| Dự đoán test, lưu id/y\_true/y\_pred và metrics.json | 0,50 |
| MAE đúng | 0,50 |
| RMSE đúng, không nhầm MSE | 0,50 |
| Diễn giải MAE đúng đơn vị (0,25); giới hạn hợp lý (0,25) | 0,50 |

**Gợi ý chấm**

**C1:** clean\_tags dùng list để giữ thứ tự và set để phát hiện trùng; kết quả [web, mobile]. save\_json bắt OSError, không nuốt lỗi lập trình ngoài yêu cầu.

**C2:** Mã có giám sát: clean 180 dòng, test 60; mã phân cụm: 240 dòng. Không còn trùng id hay thiếu x1/x2. Nhận xét phải có căn cứ từ biểu đồ/tổng hợp.

**C3:** MAE là độ lớn sai số tuyệt đối trung bình theo đơn vị y; RMSE nhạy hơn với sai số lớn. Dữ liệu tổng hợp chưa đủ chứng minh hiệu quả ngoài thực tế. Hệ số hoặc scatter không tự xác lập nhân quả.

**C4:** POST thực đến {EXAM\_API\_URL}/v1/analyze (mặc định http://127.0.0.1:8765). EXAM\_API\_KEY chỉ lấy từ môi trường (khóa giả lập = MSSV thí sinh); không ghi khóa vào log/README. Host là ứng dụng AI, client thuộc host kết nối server; server cung cấp tool đọc/tổng hợp dữ liệu (ví dụ summarize\_metrics). REST endpoint ở đề chưa phải MCP server. Không cần coi dịch vụ mô phỏng là LLM thật.

**C5:** README ghi số thực thi, nguồn dữ liệu tổng hợp và giới hạn. Git bundle là bản lưu lịch sử cục bộ; không đẩy bài thi lên GitHub.

**Kết quả tham chiếu**

Sau làm sạch: 180 dòng; test 60 dòng với đề có giám sát.

mae = 2.823334

rmse = 3.571259

region=A: n=83, mean\_x1=51.933735

region=B: n=97, mean\_x1=51.087629

Ví dụ nhận xét C2: x1 trung bình trên tập đã làm sạch là 51.478; đối chiếu chênh lệch mean\_x1 giữa A/B với summary.csv. Đây là mô tả dữ liệu, không chứng minh nguyên nhân.

Sáu ca API: PASS. Khóa sai trả HTTP 401; Git bundle đã kiểm tra hợp lệ.

**AI04 — Hồi quy thời gian giao hàng**

Điểm: C1 1,5 · C2 1,5 · C3 2,5 · C4 3,0 · C5 1,5 = 10.

**Rubric Câu 3 (2,5 điểm)**

|  |  |
| --- | --- |
| **Tiêu chí** | **Điểm** |
| Chọn x1/x2, fit LinearRegression chỉ trên train | 0,50 |
| Dự đoán test, lưu id/y\_true/y\_pred và metrics.json | 0,50 |
| MAE đúng | 0,50 |
| RMSE đúng, không nhầm MSE | 0,50 |
| Diễn giải MAE đúng đơn vị (0,25); giới hạn hợp lý (0,25) | 0,50 |

**Gợi ý chấm**

**C1:** clean\_tags dùng list để giữ thứ tự và set để phát hiện trùng; kết quả [web, mobile]. save\_json bắt OSError, không nuốt lỗi lập trình ngoài yêu cầu.

**C2:** Mã có giám sát: clean 180 dòng, test 60; mã phân cụm: 240 dòng. Không còn trùng id hay thiếu x1/x2. Nhận xét phải có căn cứ từ biểu đồ/tổng hợp.

**C3:** MAE là độ lớn sai số tuyệt đối trung bình theo đơn vị y; RMSE nhạy hơn với sai số lớn. Dữ liệu tổng hợp chưa đủ chứng minh hiệu quả ngoài thực tế. Hệ số hoặc scatter không tự xác lập nhân quả.

**C4:** POST thực đến {EXAM\_API\_URL}/v1/analyze (mặc định http://127.0.0.1:8765). EXAM\_API\_KEY chỉ lấy từ môi trường (khóa giả lập = MSSV thí sinh); không ghi khóa vào log/README. Host là ứng dụng AI, client thuộc host kết nối server; server cung cấp tool đọc/tổng hợp dữ liệu (ví dụ summarize\_metrics). REST endpoint ở đề chưa phải MCP server. Không cần coi dịch vụ mô phỏng là LLM thật.

**C5:** README ghi số thực thi, nguồn dữ liệu tổng hợp và giới hạn. Git bundle là bản lưu lịch sử cục bộ; không đẩy bài thi lên GitHub.

**Kết quả tham chiếu**

Sau làm sạch: 180 dòng; test 60 dòng với đề có giám sát.

mae = 3.158089

rmse = 5.665998

region=A: n=82, mean\_x1=53.268293

region=B: n=98, mean\_x1=51.153061

Ví dụ nhận xét C2: x1 trung bình trên tập đã làm sạch là 52.117; đối chiếu chênh lệch mean\_x1 giữa A/B với summary.csv. Đây là mô tả dữ liệu, không chứng minh nguyên nhân.

Sáu ca API: PASS. Khóa sai trả HTTP 401; Git bundle đã kiểm tra hợp lệ.

**AI05 — Phân cụm hành vi mua hàng**

Điểm: C1 1,5 · C2 1,5 · C3 2,5 · C4 3,0 · C5 1,5 = 10.

**Rubric Câu 3 (2,5 điểm)**

|  |  |
| --- | --- |
| **Tiêu chí** | **Điểm** |
| Chỉ dùng x1/x2 và chuẩn hóa đúng | 0,50 |
| Fit cả k=2 và k=3 với cấu hình yêu cầu | 0,50 |
| Inertia của hai k đúng và lưu metrics.json | 0,50 |
| Dùng k=3, lưu id/cluster (0,25), hồ sơ cụm đơn vị gốc (0,25) | 0,50 |
| Diễn giải cụm có căn cứ (0,25); giải thích hạn chế inertia (0,25) | 0,50 |

**Gợi ý chấm**

**C1:** clean\_tags dùng list để giữ thứ tự và set để phát hiện trùng; kết quả [web, mobile]. save\_json bắt OSError, không nuốt lỗi lập trình ngoài yêu cầu.

**C2:** Mã có giám sát: clean 180 dòng, test 60; mã phân cụm: 240 dòng. Không còn trùng id hay thiếu x1/x2. Nhận xét phải có căn cứ từ biểu đồ/tổng hợp.

**C3:** Inertia là tổng bình phương khoảng cách tới tâm được gán trong không gian đã chuẩn hóa. Thường giảm khi tăng k nên chỉ hai giá trị chưa đủ chọn k tối ưu; đề quy định dùng k=3. Diễn giải cụm theo trung bình đơn vị gốc; nhãn cụm không phải nhãn đúng/sai và có thể hoán vị.

**C4:** POST thực đến {EXAM\_API\_URL}/v1/analyze (mặc định http://127.0.0.1:8765). EXAM\_API\_KEY chỉ lấy từ môi trường (khóa giả lập = MSSV thí sinh); không ghi khóa vào log/README. Host là ứng dụng AI, client thuộc host kết nối server; server cung cấp tool đọc/tổng hợp dữ liệu (ví dụ summarize\_metrics). REST endpoint ở đề chưa phải MCP server. Không cần coi dịch vụ mô phỏng là LLM thật.

**C5:** README ghi số thực thi, nguồn dữ liệu tổng hợp và giới hạn. Git bundle là bản lưu lịch sử cục bộ; không đẩy bài thi lên GitHub.

**Kết quả tham chiếu**

Sau làm sạch: 240 dòng; test 60 dòng với đề có giám sát.

inertia\_k2 = 227.209683

inertia\_k3 = 27.431707

region=A: n=126, mean\_x1=45.817460

region=B: n=114, mean\_x1=46.842105

Ví dụ nhận xét C2: x1 trung bình trên tập đã làm sạch là 46.304; đối chiếu chênh lệch mean\_x1 giữa A/B với summary.csv. Đây là mô tả dữ liệu, không chứng minh nguyên nhân.

Cụm 0: mean\_x1=79.234, mean\_x2=29.468; diễn giải theo đơn vị ghi trong đề, chấp nhận hoán vị nhãn cụm.

Cụm 1: mean\_x1=18.082, mean\_x2=20.835; diễn giải theo đơn vị ghi trong đề, chấp nhận hoán vị nhãn cụm.

Cụm 2: mean\_x1=44.551, mean\_x2=69.397; diễn giải theo đơn vị ghi trong đề, chấp nhận hoán vị nhãn cụm.

Sáu ca API: PASS. Khóa sai trả HTTP 401; Git bundle đã kiểm tra hợp lệ.

**AI06 — Phân cụm thiết bị IoT**

Điểm: C1 1,5 · C2 1,5 · C3 2,5 · C4 3,0 · C5 1,5 = 10.

**Rubric Câu 3 (2,5 điểm)**

|  |  |
| --- | --- |
| **Tiêu chí** | **Điểm** |
| Chỉ dùng x1/x2 và chuẩn hóa đúng | 0,50 |
| Fit cả k=2 và k=3 với cấu hình yêu cầu | 0,50 |
| Inertia của hai k đúng và lưu metrics.json | 0,50 |
| Dùng k=3, lưu id/cluster (0,25), hồ sơ cụm đơn vị gốc (0,25) | 0,50 |
| Diễn giải cụm có căn cứ (0,25); giải thích hạn chế inertia (0,25) | 0,50 |

**Gợi ý chấm**

**C1:** clean\_tags dùng list để giữ thứ tự và set để phát hiện trùng; kết quả [web, mobile]. save\_json bắt OSError, không nuốt lỗi lập trình ngoài yêu cầu.

**C2:** Mã có giám sát: clean 180 dòng, test 60; mã phân cụm: 240 dòng. Không còn trùng id hay thiếu x1/x2. Nhận xét phải có căn cứ từ biểu đồ/tổng hợp.

**C3:** Inertia là tổng bình phương khoảng cách tới tâm được gán trong không gian đã chuẩn hóa. Thường giảm khi tăng k nên chỉ hai giá trị chưa đủ chọn k tối ưu; đề quy định dùng k=3. Diễn giải cụm theo trung bình đơn vị gốc; nhãn cụm không phải nhãn đúng/sai và có thể hoán vị.

**C4:** POST thực đến {EXAM\_API\_URL}/v1/analyze (mặc định http://127.0.0.1:8765). EXAM\_API\_KEY chỉ lấy từ môi trường (khóa giả lập = MSSV thí sinh); không ghi khóa vào log/README. Host là ứng dụng AI, client thuộc host kết nối server; server cung cấp tool đọc/tổng hợp dữ liệu (ví dụ summarize\_metrics). REST endpoint ở đề chưa phải MCP server. Không cần coi dịch vụ mô phỏng là LLM thật.

**C5:** README ghi số thực thi, nguồn dữ liệu tổng hợp và giới hạn. Git bundle là bản lưu lịch sử cục bộ; không đẩy bài thi lên GitHub.

**Kết quả tham chiếu**

Sau làm sạch: 240 dòng; test 60 dòng với đề có giám sát.

inertia\_k2 = 229.938987

inertia\_k3 = 26.466325

region=A: n=138, mean\_x1=48.695652

region=B: n=102, mean\_x1=42.794118

Ví dụ nhận xét C2: x1 trung bình trên tập đã làm sạch là 46.188; đối chiếu chênh lệch mean\_x1 giữa A/B với summary.csv. Đây là mô tả dữ liệu, không chứng minh nguyên nhân.

Cụm 0: mean\_x1=17.667, mean\_x2=20.619; diễn giải theo đơn vị ghi trong đề, chấp nhận hoán vị nhãn cụm.

Cụm 1: mean\_x1=43.705, mean\_x2=70.167; diễn giải theo đơn vị ghi trong đề, chấp nhận hoán vị nhãn cụm.

Cụm 2: mean\_x1=79.385, mean\_x2=29.577; diễn giải theo đơn vị ghi trong đề, chấp nhận hoán vị nhãn cụm.

Sáu ca API: PASS. Khóa sai trả HTTP 401; Git bundle đã kiểm tra hợp lệ.