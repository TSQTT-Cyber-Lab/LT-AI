<!-- source: S408 | 90-LUU-TRU/HK1-2025-2026/Bai-nop-sinh-vien/A2/Nguyễn Trí Thượng_74802_assignsubmission_file/Bài tập A2/Slide báo cáo bài tập A2.pdf -->
# [S408] Slide báo cáo bài tập A2.pdf

Bài tập lớn: Ứng dụng
phân loại văn bản để lọc
thư rác (Spam)
GVHD: TS. Phan Thanh Sơn
Sinh viên: Nguyễn Trí Thượng – 230234

Giới thiệu
Spam SMS = vấn nạn phổ biến
Gây phiền toái, rủi ro lừa đảo, mất an ninh
Cần bộ lọc tự động để bảo vệ người dùng

Mục tiêu & Phương pháp
Mục tiêu: phân loại tin nhắn thành spam / ham
| 1                 | 2                  | 3                       |
| ----------------- | ------------------ | ----------------------- |
| Phân tích dữ liệu | Tiền xử lý văn bản | Xây dựng bộ lọc từ khóa |
4 5
Thử nghiệm mô hình ML (Naive Bayes, Đánh giá kết quả
SVM)

Bộ dữ liệu
Tổng số: 5572 tin nhắn Spam: dài hơn, nhiều ký tự $, số điện thoại, URL
Ham: 4825 (86.6%) Ham: ngắn gọn, thân mật, cá nhân hóa
Spam: 747 (13.4%)

Tiền xử lý dữ liệu
Chuyển toàn bộ về chữ thường
Loại bỏ dấu câu, ký tự đặc biệt
Tách từ (tokenization)
Loại bỏ stopwords
Lemmatization

Bộ lọc từ khóa
Tạo danh sách ~50 từ khóa spam (free, win, urgent, cash, claim…)
Quy tắc:
Nếu số từ khóa ≥ N → Spam
Ngược lại → Ham

Kết quả bộ lọc từ khóa
Ngưỡng = 1: Recall cao (92%), Precision thấp (42%)
Ngưỡng = 2: Cân bằng Precision (80%) – Recall (78%)
Ngưỡng ≥ 3: Precision cao nhưng Recall giảm mạnh
Ngưỡng 2 → lựa chọn tối ưu

Naive Bayes
Áp dụng TF-IDF
Kết quả lớp Spam:
Precision = 98%
Recall = 79%
F1 = 0.88
Ưu điểm: đáng tin cậy khi phát hiện spam, nhưng bỏ sót một số

SVM
Linear SVM với class_weight = balanced
Kết quả lớp Spam:
Precision = 93%
Recall = 95%
F1 = 0.94
Hiệu quả cao nhất: cân bằng giữa Recall & Precision

Kết luận & Hướng phát triển
SVM hiệu quả nhất (F1 = 0.94)
Hạn chế: dữ liệu tiếng Anh, BoW không hiểu ngữ cảnh
Hướng tới: Word Embeddings, Deep Learning (LSTM, CNN), dữ liệu cập nhật động
Xin cảm ơn!