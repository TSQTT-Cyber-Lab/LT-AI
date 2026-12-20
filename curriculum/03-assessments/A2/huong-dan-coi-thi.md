# Hướng dẫn chuẩn bị phòng máy và coi thi A2 (AI401, tuần 8)

Quy định chung về tổ chức kiểm tra (giấy tờ tuỳ thân, đến muộn, xử lý vi phạm, biên bản) áp dụng theo quy chế của trường [Cần bổ sung tài liệu: quy chế tổ chức thi, kiểm tra của trường]. Tài liệu này chỉ nêu phần riêng của A2, dựa trên đề cương mục 7.3 và 9 (máy thi ngoại tuyến, không cần khoá API, không dùng trợ lý AI) và bài giảng tuần 8 mục 3.6. Các mục ghi "đề xuất" do người biên soạn đặt, giảng viên quyết định.

## 1. Gói tệp
| Thư mục | Phát cho | Nội dung |
|---|---|---|
| `phat-cho-sinh-vien/ma-de-A/` | Sinh viên nhận mã A | `A2_khung.ipynb`, `don_hang.csv`, `mock_llm.py` |
| `phat-cho-sinh-vien/ma-de-B/` | Sinh viên nhận mã B | `A2_khung.ipynb`, `may_bom.csv`, `mock_llm.py` |
| `coi-thi/kiem_tra_may.py` | Kỹ thuật viên | Kiểm máy trước giờ thi |
| `giang-vien/` | **Chỉ giảng viên** | Lời giải, công cụ chấm, dữ liệu ẩn — không chép lên máy thi |
| `de-bai.md` | In giấy (tuỳ chọn) | Bản in của hai notebook khung |

## 2. Trước buổi thi (ngoài giờ lớp)
1. Cài trên mỗi máy: Python 3, Jupyter, `numpy`, `pandas`, `scikit-learn` (bài được biên soạn và chạy thử trên Python 3.13.18, numpy 2.5.3, pandas 3.0.5, scikit-learn 1.10.0). Không cần PyTorch, `transformers`, `pydantic` hay khoá API. Cấu hình phòng máy thực tế: [Cần bổ sung tài liệu: cấu hình phòng máy, quy trình ngắt mạng và tài khoản thi của trường].
2. Chép thư mục mã đề vào máy theo sơ đồ chỗ ngồi: hai máy cạnh nhau (ngang và trước–sau) nhận **mã khác nhau**. Đề xuất: máy số lẻ mã A, máy số chẵn mã B, xen kẽ theo hàng.
3. Ngắt Internet ở mức phòng máy. Trên **từng máy** chạy:
   ```bash
   python kiem_tra_may.py <đường dẫn thư mục mã đề trên máy>
   ```
   Kết quả phải là `=> ĐẠT`: đủ thư viện, đúng mã băm SHA-256 của tệp dữ liệu, `mock_llm` chạy, **không** mở được kết nối ra ngoài. Máy chưa đạt: sửa hoặc thay.
4. Mở thử `A2_khung.ipynb`, chạy ô [CHO SẴN] đầu tiên (in phiên bản thư viện). Chuẩn bị 1–2 máy dự phòng đã kiểm, chép sẵn cả hai mã đề.
5. Lưu bản sao của `giang-vien/` ngoài phòng máy (USB của giảng viên hoặc máy giảng viên không nối với máy thi).

## 3. Trong buổi thi (100 phút = 90 phút làm bài + 10 phút phát/nộp)
| Phút | Việc |
|---|---|
| 0–5 | Điểm danh, ngồi theo sơ đồ, ghi số máy và mã đề vào danh sách; sinh viên đổi tên tệp `A2_<MSSV>.ipynb`, ghi họ tên, MSSV, số máy ở ô đầu |
| 5–95 | Làm bài 90 phút; nhắc giờ ở phút 20 (gợi ý chuyển sang Phần 2), phút 60 (Phần 3) và phút 85 |
| 95–100 | Dừng làm; *Kernel → Restart & Run All*; lưu; nộp theo kênh đã công bố [Cần bổ sung tài liệu: kênh nộp bài trong phòng máy (thư mục mạng nội bộ, LMS nội bộ hay thu bằng USB của giảng viên)]; giảng viên kiểm đủ tệp, ký biên bản |

- Máy hỏng giữa giờ: chuyển máy dự phòng cùng mã đề, chép tệp đang làm nếu còn đọc được, cộng bù thời gian mất, ghi biên bản (bài giảng tuần 8 mục 3.6).
- Đề xuất: không mang điện thoại, đồng hồ thông minh vào chỗ ngồi; không dùng USB cá nhân; sinh viên được xem `mock_llm.py` (đề cho phép) nhưng không sửa.
- Câu hỏi về đề: chỉ giải đáp lỗi kỹ thuật (máy, thư viện, tệp); không gợi ý nội dung.

## 4. Sau buổi thi
1. Gom bài nộp theo mã đề; kiểm số bài khớp danh sách.
2. Chấm theo `rubric.md` và `dap-an.md`; chạy lại từng bài bằng `giang-vien/chay_notebook.py` (mục 1 của rubric) và `giang-vien/kiem_tra_an.py` cho C8.
3. Không công bố `giang-vien/kiem_tra_an.py` và dữ liệu ẩn (`noi_dung.py → tin_an`) nếu muốn dùng lại công cụ cho lớp/đợt sau; khi dùng lại, đổi seed trong `sinh_du_lieu.py`, sửa `noi_dung.py` rồi chạy lại toàn bộ chuỗi lệnh ở `dap-an.md` mục 4 để có đáp án mới.
