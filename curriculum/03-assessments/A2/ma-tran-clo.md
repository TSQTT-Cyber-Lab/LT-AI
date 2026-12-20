# Ma trận đặc tả A2 — CLO × câu × Bloom (AI401)

Nguồn ràng buộc: `clo.json → assessments.A2` (CLO1–CLO3, tuần 1–7, 3 thành phần con 9% / 12% / 9% điểm học phần) và đề cương mục 7.2–7.3. Bản máy đọc: `spec.json`.

## 1. Ma trận

| Câu | Phần | CLO | Bloom | Điểm | Phút gợi ý | Nội dung đo | Tuần | Căn cứ kiến thức |
|---|---|---|---|---|---|---|---|---|
| C1 | 1 | CLO1 | 2 (Hiểu) | 1,0 | 7 | Diễn giải bảng chỉ số train/test thành kết luận overfitting / underfitting / phù hợp | 3, 8 | [W64, mục 3.5][S01, Module 1.3] |
| C2 | 1 | CLO1 | 2 | 1,0 | 7 | Giải thích nghịch lý Accuracy khi lệch lớp, chọn chỉ số | 3 | [W26, mục 3.4.4.2, 3.4.4.9][S01, Module 1.3] |
| C3 | 1 | CLO1 | 2 | 1,0 | 6 | Giải thích nguyên nhân theo cấu hình, nêu cách khắc phục | 3 | [W29, mục 1.10, 1.10.5][W164][S01, Module 1.3] |
| C4 | 2 | CLO2 | 3 (Vận dụng) | 1,0 | 10 | Làm sạch, chia tập, điền khuyết không rò rỉ | 2, 3 | [W20][W27, mục 3.1.1][S01, Module 1.2] |
| C5 | 2 | CLO2 | 3 | 0,75 | 7 | Tạo đặc trưng có cơ sở nghiệp vụ | 2 | [S01, Module 1.2] |
| C6 | 2 | CLO2 | 3 | 1,25 | 13 | Pipeline + StratifiedKFold, so sánh 2 thuật toán | 3 | [W27, mục 3.1, 3.1.1][W24][S01, Chương 1, Bài thực hành] |
| C7 | 2 | CLO2 | 3 | 1,0 | 10 | Chọn chỉ số, chọn mô hình, đánh giá một lần trên test | 3, 8 | [W26][W64, mục 3.5.1][S01, Chương 1, Bài thực hành] |
| C8 | 3 | CLO3 | 3 | 1,75 | 20 | Prompt 4 thành phần, prompt chaining, kiểm tra JSON 3 tầng, vòng phản hồi | 6 | [S01, Chương 2, Module 2.3][W43][W45][W51][W52][W53] |
| C9 | 3 | CLO3 | 3 | 1,25 | 10 | Temperature, top-k trên logits bằng NumPy; Greedy; so sánh đầu ra | 7 | [S01, Chương 3, Module 3.1][W59, mục 3.3][W60, mục 5.4][W63] |
| **Tổng** | | | | **10,0** | **90** | | | |

Phần trăm điểm học phần: CLO1 3,0 × 3% = 9%; CLO2 4,0 × 3% = 12%; CLO3 3,0 × 3% = 9% — khớp `clo.json` và đề cương mục 7.2.

## 2. Phân bố Bloom
| Mức Bloom | Điểm | Tỉ lệ |
|---|---|---|
| 1 Nhớ | 0 | 0% |
| 2 Hiểu | 3,0 | 30% |
| 3 Vận dụng | 7,0 | 70% |
| 4 Phân tích | 0 | 0% |

`assessment-designer.md` gợi ý mặc định cho A2 khoảng 40% nhớ–hiểu / 40% vận dụng / 20% phân tích. A2 của học phần này **theo đề cương mục 7.3** (Phần 1 Bloom 2; Phần 2, 3 Bloom 3) vì cả ba CLO được đo có mức cao nhất là Bloom 3 (`clo.json`: CLO1 = 2, CLO2 = 3, CLO3 = 3); đặt câu Bloom 4 sẽ vượt mức của CLO. Phần "phân tích" ở mức thấp có mặt trong yêu cầu giải thích (C2, C7(d), C8(ii), C9(d)) nhưng không chấm như Bloom 4. Không câu nào vượt mức Bloom của CLO tương ứng.

## 3. Tương đương giữa hai mã đề
| Yếu tố | Mã đề A | Mã đề B | Giữ giống |
|---|---|---|---|
| Phần 1 | Đơn hàng hoàn trả; train 800/test 200, lớp 1 = 20% | Máy bơm sự cố; train 1000/test 250, lớp 1 = 20% | Cùng 4 mô hình (mốc, underfit LogReg `alpha` lớn, overfit cây sâu, cây vừa); Δ F1 overfit 0,443/0,441; F1 test mô hình phù hợp 0,727/0,735; đảo vị trí M1/M2 |
| Phần 2 | `don_hang.csv`, 1200 dòng, lớp 1 = 23,4%, 180 ô khuyết + 32 ô không hợp lệ; 9 dòng `so_lan_mua_truoc = 0` | `may_bom.csv`, 1200 dòng, lớp 1 = 23,9%, 180 ô khuyết + 31 ô không hợp lệ; 9 dòng `so_lan_bao_tri_12t = 0` | Cùng số bước, cùng 2 thuật toán, cùng quy ước seed; F1 CV LogReg 0,595/0,579, cây 0,521/0,464; cùng kết luận chọn LogReg. C5: cả hai mã có 9 dòng mẫu số 0 (0,75%), chia trực tiếp đều sinh `NaN`/`inf` và làm `LogisticRegression` ở C6 báo lỗi; ý "không chia cho 0" chấm bằng đọc mã ở cả hai mã (lượt sửa 2) |
| Phần 3 — C8 | Tin nhắn đổi/trả, 4 khoá, 3 quy tắc | Phiếu sự cố máy bơm, 4 khoá, 3 quy tắc | Cùng 5 loại tình huống (hợp lệ; lỗi tầng 1; lỗi kiểu; thiếu khoá; lỗi nghiệp vụ không sửa được), cùng kết quả 4/5 và 15 lần gọi |
| Phần 3 — C9 | 8 token, X (0,5; 3), Y (1,5; 6) | 8 token, X (0,6; 3), Y (1,4; 6) | p(top-1) X 0,68/0,64, Y 0,34/0,36; 3 và 6 token khả dĩ |

## 4. Nguồn gốc cải biên và kiểm tra trùng lặp
- Phần 1 cải biên từ tự luận Chương 1, câu 2 của giáo trình (chẩn đoán overfitting từ điểm train/test) [S01, Chương 1, Câu hỏi ôn tập, Phần B]: thay một cặp số bằng bảng 4 cấu hình đủ 4 chỉ số, thêm mô hình mốc để đo hiểu biết về lệch lớp; không dùng cặp số 99%/62% của giáo trình.
- Phần 2 cải biên từ bài thực hành Chương 1 (làm sạch, ≥ 2 đặc trưng, so sánh 2 thuật toán bằng CV) [S01, Chương 1, Bài thực hành]: dữ liệu mới tự sinh (seed 20260801, 20260802), khác bộ UCI Student Performance của LAB-03 và khác các ví dụ bài giảng tuần 2, 3, 8.
- Phần 3 cải biên từ bài thực hành Chương 2, Phần 2 (chuỗi prompt sang JSON chuẩn) [S01, Chương 2, Bài thực hành] và bài thực hành Chương 3, Phần 1 (so sánh cấu hình giải mã) [S01, Chương 3, Bài thực hành]: `mock_llm` mới (dòng đánh dấu `NHIEM_VU`, thẻ `<tin_nhan>`/`<phieu>`/`<ghi_chu>`, quy tắc lỗi riêng), khác `mock_llm` của LAB-06 (tiền tố `[B1]`–`[B3]`, email tuyển sinh) và bài giảng tuần 6; bảng logits mới, khác logits ở bài giảng tuần 7 và LAB-07.
- Kiểm tương đồng chuỗi (difflib, chữ thường, bỏ ký hiệu Markdown) giữa đoạn câu hỏi C1–C9 của hai mã đề với các dòng câu hỏi/đề bài/tiêu chí của S01: cao nhất 0,315; với các đoạn của bài giảng tuần 8: cao nhất 0,346 — chỉ chung thuật ngữ, không có câu chép lại.
- Registry không có nguồn nhóm `exam`/`exercise` cho học phần này.
