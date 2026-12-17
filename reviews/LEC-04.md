# Phản biện LEC-04 — lần 2
VERDICT: REVISE
Điểm: chính xác 3/5 · căn chỉnh 4/5 · sư phạm 4/5 · đánh giá 3/5 · hình thức 4/5

Ghi chú phương pháp: `python scripts/verify.py LEC-04` không chạy được trong phiên này (quyền Bash bị từ chối), nên chưa có kết quả tự động; phản biện dựa trên đọc trực tiếp `curriculum/01-lectures/tuan-04.md`, `clo.json`, `sources/registry.json` (ghi chú W28–W37), `sources/md/S01` (dòng 56–58, 109) và `curriculum/01-lectures/tuan-03.md` (dòng 45–56, 213, 227). Không mở lại trang web trong lượt này. Cần chạy lại verify.py khi có quyền Bash, trước khi đặt `done`. Một số kiểm tra số học và hành vi PyTorch (Ví dụ 2, Câu hỏi 6) cũng chưa chạy được mã trong phiên này.

## Kiểm tra phản hồi lượt 1
- Blocking 1 (60.000 mẫu, [W35]): **đã xử lý.** §3.5 không còn con số này.
- Blocking 2 (16×4×4 gán [W35]): **đã xử lý.** §3.4, Ví dụ 3, §6 gán [W33][W34] và ghi là phép tính. Kiểm lại: 28→24→12→8→4, 16·4·4=256; ảnh 32×32 cho 16×5×5 (400). Đúng.
- Blocking 3 (Câu hỏi 6, zero_grad): **xử lý một phần.** Câu hỏi đã viết lại đúng hướng, nhưng đáp án mẫu 6(a) vẫn khẳng định tổng quát (xem blocking 2 mới).
- Blocking 4 (đường cong loss): **xử lý theo phương án (b)** bằng placeholder ở §3.6, §6, Câu hỏi 4 và bảng §5 đã bỏ [W32]. Tuy nhiên Ví dụ 4 vẫn gắn [S01, Module 1.3] cho dấu hiệu nhận diện (xem blocking 3 mới).
- Blocking 5 (đạo hàm ReLU/Sigmoid): **đã xử lý.** Câu hỏi 2 ghi rõ đạo hàm là suy luận từ công thức.
- Non-blocking lượt 1: phần lớn đã xử lý (§3.1, §3.6 CrossEntropyLoss gắn [W32], Bloom mục 1–2, [W31] bỏ khỏi số 16×5×5, ghi chú Softmax và LAB-04). Còn tồn tại: chỉ dẫn "mục 3.2" trong bảng §5 (xem non-blocking 1).

## Vấn đề bắt buộc sửa (blocking)
1. **[§4 Ví dụ 1, Nhận xét, dòng 141]** "Sigmoid nén mọi giá trị vào khoảng quanh 0,5 tại điểm 0." Câu này sai. Sigmoid đưa mọi giá trị vào khoảng (0; 1); chỉ riêng z=0 cho 0,5. Bằng chứng: phép tính theo công thức σ(x)=1/(1+e^{-x}) cho σ(−3) ≈ 0,047 và σ(2) ≈ 0,881. Chính Ví dụ 1 (dòng 141, bảng §9 dòng 242) yêu cầu sinh viên tính z=−3 và z=2, nên nhận xét mâu thuẫn với bài tập cùng ví dụ. Đề xuất sửa: "Sigmoid đưa mọi giá trị vào khoảng (0; 1); tại z=0 cho 0,5, tại z=−3 cho khoảng 0,047 và tại z=2 cho khoảng 0,881 (phép tính theo công thức)." Ghi thêm [W37] chỉ cho công thức, vì ghi chú W37 không nêu miền giá trị.

2. **[§7 Đáp án mẫu, Câu 6(a), dòng 216]** "Không, trọng số không đổi. zero_grad() đặt gradient về rỗng (None) hoặc 0 trước khi step() chạy, nên bước cập nhật không có gradient để áp dụng." Đáp án này chỉ đúng với một điều kiện: SGD thuần và `zero_grad()` mặc định (`set_to_none=True`, mặc định từ PyTorch 2.x), khi `step()` bỏ qua tham số có `.grad` là None. Nếu gradient là 0 (không set_to_none) hoặc bộ tối ưu có momentum/weight decay như Adam, `step()` vẫn đổi trọng số do trạng thái của bộ tối ưu. Vì câu hỏi dùng `optimizer.step()` chung chung nên đáp án mẫu dạy sai nguyên lý. Đề xuất sửa: ghi rõ điều kiện "với SGD thuần và set_to_none=True (mặc định)", và thêm một dòng: "với Adam hoặc SGD có momentum, trọng số vẫn đổi". Giảng viên cần chạy đoạn mã kiểm chứng trước khi chốt.

3. **[§4 Ví dụ 4, Bước 1, dòng 180]** "Điểm train cao, điểm kiểm định thấp và khoảng cách lớn là dấu hiệu của overfitting (quá khớp): mô hình khớp tốt với tập train nhưng tổng quát kém trên dữ liệu mới [S01, Chương 1, Module 1.3]." Bằng chứng: `sources/md/S01` dòng 56–58 chỉ nêu tên hiện tượng Overfitting/Underfitting, điều chuẩn, cross-validation và error analysis; không có định nghĩa hay dấu hiệu nhận diện từ số liệu. Câu 4 (dòng 210) và §6 (dòng 203) đã đánh dấu placeholder cho chính nội dung này, nên Ví dụ 4 mâu thuẫn với cách xử lý đã chọn. Đề xuất sửa: bỏ [S01] khỏi câu về dấu hiệu và gắn `[Cần bổ sung tài liệu: nguồn đường cong loss]` (giống §3.6), hoặc chỉ giữ [S01] cho tên hiện tượng và điều chuẩn.

## Góp ý nên sửa (non-blocking)
1. **[§5 bảng, dòng 191, cột "Cách nhận biết"]** "So sánh hai giá trị η trong mục 3.2 và Câu hỏi 6 của Tuần 3": mục 3.2 chỉ có công thức với η chung, không có hai giá trị η nào. Hai giá trị η (0,5 và 1,1) nằm ở Câu hỏi 6 Tuần 3 (`tuan-03.md` dòng 227); η=0,1 nằm ở Ví dụ 2 mục 4. Đề xuất: "So sánh Ví dụ 2 (η=0,1) và Câu hỏi 6 của Tuần 3 (η=0,5 và 1,1)."
2. **[§1 Mục tiêu 4, dòng 21]** Gán [W32] cho việc nhận diện overfitting qua đường cong. Ghi chú W32 chỉ nêu vòng lặp huấn luyện, learning rate, batch size, epochs. Bỏ [W32] ở đây.
3. **[§3.3, dòng 78]** "Tensor là mảng nhiều chiều, cùng vai trò với ndarray của NumPy [W18]." W18 là trang NumPy nên chỉ chứng minh được ndarray, không chứng minh được Tensor "cùng vai trò". Nên viết "tương tự ndarray" hoặc bỏ [W18] ở câu này.
4. **[§7, Đáp án mẫu]** Chỉ có đáp án cho Câu 6. Thiếu đáp án cho Câu 1–5 và Câu 7. Gợi ý Câu 5 (đáp án cần tính lại khi viết): Conv2d(1, 8, 3) cho 8×26×26; MaxPool2d(2) cho 8×13×13; Flatten được 1352 đặc trưng.
5. **[§7 Câu hỏi 4, dòng 210]** Đề có placeholder trong nội dung ("hai dấu hiệu [Cần bổ sung...]"). Sinh viên không làm được câu này cho đến khi có nguồn. Nên ghi rõ trong đáp án mẫu hoặc tạm thay bằng câu hỏi không phụ thuộc nguồn.
6. **[§9 Kế hoạch, dòng 258]** Cam kết "LAB-04 đảm bảo có phần áp dụng Softmax" và notebook khung Fashion-MNIST chưa kiểm được: `curriculum/02-labs/lab-04/` chưa tồn tại (Glob không có kết quả). Cần kiểm lại khi LAB-04 được tạo.
7. **[§3.6, dòng 125]** [W27] cho nguyên tắc "không dùng tập kiểm thử để chọn số epoch" đã được ghi là suy luận. Hợp lệ, nhưng nên đưa nguyên tắc này vào Ví dụ 4 bước 2–3 đúng như đã ghi, không để trộn với trích dẫn.

## Câu hỏi cho giảng viên (cần con người quyết)
1. Lab tuần 4 cố định Fashion-MNIST (đề cương) hay cho chọn CIFAR-10 (S01)? Nếu cho chọn, cần ví dụ kích thước 3 kênh trong bài giảng và LAB-04 (vẫn mở từ lượt 1).
2. Quy tắc đường cong loss (overfitting: loss train giảm, loss kiểm định tăng): giữ placeholder cho đến khi có nguồn (Ví dụ 4, Câu 4 và §6 đều phụ thuộc vào đây), hay chỉ định một nguồn cụ thể để đăng ký bằng `python scripts/sources.py add`?
3. Câu 6 và đáp án mẫu dùng bộ tối ưu nào làm chuẩn (SGD thuần hay Adam)? Lựa chọn này quyết định đáp án 6(a) có đúng tổng quát hay không (blocking 2).
4. Softmax và `CrossEntropyLoss` có nằm trong buổi tuần 4 không, hay dời sang tuần 5 hoặc LAB-04? Ảnh hưởng đến Câu 7 và phần §3.6.
5. Giảng viên có chạy lại đoạn mã Ví dụ 2 và đoạn kiểm chứng Câu 6(a), 6(b) trên máy có PyTorch không? Trong lượt này không chạy được mã.
