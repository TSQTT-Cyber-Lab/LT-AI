---
id: LEC-03
week: 3
title: "Bài giảng tuần 3: Machine Learning với scikit-learn và đánh giá mô hình"
clos: [CLO1, CLO2]
duration: "LT 2 giờ (100 phút) + TH 2 giờ (100 phút), quy ước 1 giờ = 1 tiết 50 phút"
sources: [S01, W24, W25, W26, W27, W28, W29]
---

# Tuần 3 — Machine Learning với scikit-learn và đánh giá mô hình

Ghi chú: tuần 2 đã dạy đọc dữ liệu, làm sạch, EDA và tạo đặc trưng trên bảng `DataFrame` (xem Tuần 2). Tuần này lấy bảng dữ liệu đã chuẩn bị đó để huấn luyện mô hình. Mạng nơ-ron và PyTorch được dạy ở Tuần 4; ở đây chỉ dùng scikit-learn.

Quy ước trích dẫn: `[S01, Module 1.3]` trỏ tới mục của giáo trình S01 (bản Markdown không có số trang, nên trích theo module hoặc câu hỏi). `[W26]`, `[W27]`, `[W28]`, `[W29]` đã mở trang gốc scikit-learn ngày 2026-12-17. Các số liệu trong ví dụ 2 và ví dụ 3 là số liệu giả lập do giảng viên tự tính để sinh viên kiểm chứng bằng tay, không phải kết quả đo trên dữ liệu thật.

## 1. Mục tiêu bài học
Sau buổi học, sinh viên có thể:
- Phân biệt học có giám sát (hồi quy, phân loại) và học không giám sát (phân cụm, giảm chiều) theo loại dữ liệu và mục tiêu bài toán [S01, Module 1.3] — *CLO1, Bloom 2*
- Giải thích vai trò của tập train, dev và test trong quy trình ML end-to-end, và vì sao không được đánh giá mô hình trên chính dữ liệu đã dùng để huấn luyện [S01, Module 1.3][W27] — *CLO1, Bloom 2*
- Nhận diện overfitting và underfitting qua chênh lệch độ chính xác giữa train và test, và nêu hướng khắc phục gồm regularization [S01, Module 1.3] — *CLO1, Bloom 2*
- Tính Accuracy, Precision, Recall và F1 từ ma trận nhầm lẫn (confusion matrix) bằng tay, rồi kiểm chứng bằng `sklearn.metrics` [W26] — *CLO2, Bloom 3*
- Triển khai pipeline huấn luyện bằng scikit-learn có chia tập dữ liệu và kiểm định chéo (cross-validation), trong đó tiền xử lý được học từ tập train [W24][W27] — *CLO2, Bloom 3*
- Thực hiện so sánh ít nhất 2 thuật toán bằng cross-validation và báo cáo bảng so sánh F1, kèm mô tả các mẫu bị dự đoán sai (error analysis) [S01, Module 1.3][S01, Chương 1, Bài thực hành] — *CLO2, Bloom 3*

## 2. Kiến thức tiên quyết
- Mảng và vector hoá trên NumPy, aggregation theo `axis` (xem Tuần 1).
- `DataFrame`, `read_csv`, xử lý giá trị khuyết và chuẩn hoá z-score (xem Tuần 2). Tuần 2 đã dùng `StandardScaler` và nhắc rằng tham số chuẩn hoá phải học từ tập train [W24].
- Vector và ma trận ở mức trực giác; Gradient Descent (hạ gradient) ở mức khái niệm [S01, Module 1.2].

## 3. Nội dung

### 3.1 Các nhóm thuật toán học máy
Học máy được chia theo việc dữ liệu có nhãn hay không. Học có giám sát huấn luyện trên dữ liệu đã gán nhãn; bài toán hồi quy dùng Linear Regression, bài toán phân loại dùng Logistic Regression, Support Vector Machine (SVM) và Decision Tree [S01, Module 1.3]. Học không giám sát tự tìm cấu trúc ẩn trong dữ liệu chưa gán nhãn, gồm phân cụm (Clustering) và giảm chiều dữ liệu bằng Principal Component Analysis (PCA) [S01, Module 1.3].

> Định nghĩa: **học có giám sát** là học từ cặp (đầu vào, nhãn) để dự đoán nhãn cho dữ liệu mới; **học không giám sát** là khám phá cấu trúc của dữ liệu không có nhãn [S01, Module 1.3].

Việc chọn nhóm thuật toán phụ thuộc vào câu hỏi cần trả lời. Nếu có cột nhãn cần dự đoán (ví dụ sinh viên có đạt học phần hay không), đó là bài toán có giám sát. Nếu chỉ muốn tìm nhóm sinh viên có hành vi học tương tự mà không có nhãn trước, đó là bài toán không giám sát [S01, Module 1.3]. Trong bài thực hành của tuần này, bài toán là có giám sát.

### 3.2 Gradient Descent ở mức trực quan
Gradient Descent (hạ gradient) là tên của thuật toán tối ưu hoá: giáo trình xếp nó vào phần giải tích, cùng với đạo hàm và gradient [S01, Module 1.2]. Ý tưởng của thuật toán là cập nhật tham số theo hướng ngược gradient để giảm dần hàm mất mát (loss). Đạo hàm $\partial/\partial w$ là thành phần tính hướng đó; bản thân đạo hàm không phải là thuật toán.

Nhiều thuật toán huấn luyện tìm tham số bằng cách giảm dần một hàm mất mát. Với bước học, scikit-learn mô tả quy tắc cập nhật tổng quát có dạng:

$$
w \leftarrow w - \eta \left[\alpha \frac{\partial R(w)}{\partial w} + \frac{\partial L(w^T x_i + b,\; y_i)}{\partial w}\right]
$$

Trong đó: $w$ là vector tham số của mô hình; $\leftarrow$ là phép gán giá trị mới; $\eta$ là tốc độ học (learning rate), tức hệ số điều khiển kích thước bước trong không gian tham số (bản dịch của "controls the step-size in the parameter space" [W28, mục 1.5.8.1]); $L$ là hàm mất mát đo sai lệch giữa dự đoán $w^T x_i + b$ và nhãn $y_i$; $x_i$ là vector đặc trưng của mẫu thứ $i$; $b$ là hệ số chặn (bias); $R(w)$ là số hạng điều chuẩn (regularization) với hệ số $\alpha$ [W28, mục 1.5.8.1].

Ví dụ hình học tối thiểu (giảng viên chạy tay trên lớp): đặt hàm mất mát đồ chơi $f(w)=(w-3)^2$, có đạo hàm $f'(w)=2(w-3)$, nghiệm tối ưu $w=3$. Với $w_0=0$ và $\eta=0{,}1$:

- Bước 1: $w_1 = 0 - 0{,}1\cdot 2(0-3) = 0{,}6$
- Bước 2: $w_2 = 0{,}6 - 0{,}1\cdot 2(0{,}6-3) = 1{,}08$
- Bước 3: $w_3 = 1{,}08 - 0{,}1\cdot 2(1{,}08-3) = 1{,}464$

Các bước tiến dần về 3. Nếu thay $\eta=1{,}1$, mỗi bước sai số nhân với $(1-2\eta)=-1{,}2$, nên sai số tăng dần và thuật toán phân kỳ. Đây là lý do chọn tốc độ học là một quyết định kỹ thuật, không phải tham số tuỳ ý. Ví dụ này chỉ minh hoạ khái niệm; mô hình thật có hàm mất mát phụ thuộc dữ liệu.

### 3.3 Quy trình ML end-to-end và phân chia dữ liệu
Quy trình chuẩn gồm chuẩn bị dữ liệu, chia tập, huấn luyện, chọn mô hình và đánh giá. Giáo trình yêu cầu sinh viên thiết lập chiến lược phân chia train/dev/test hợp lý và phân tích lỗi có hệ thống để biết nên bổ sung dữ liệu hay điều chỉnh kiến trúc mô hình [S01, Module 1.3]. Tuy nhiên giáo trình chỉ nêu tên tập dev mà không định nghĩa; phần định nghĩa dưới đây theo tài liệu scikit-learn [W27, mục 3.1].

- **Tập train**: phần dữ liệu dùng để học tham số của mô hình.
- **Tập dev** (còn gọi là *validation set*): phần dữ liệu không dùng để học tham số, dùng để so sánh các cấu hình và chọn siêu tham số (ví dụ $\alpha$ hoặc độ sâu cây). Quy trình là huấn luyện trên tập train, đánh giá trên tập dev, rồi khi thí nghiệm có vẻ thành công mới đánh giá cuối cùng trên tập test [W27, mục 3.1].
- **Tập test**: phần dữ liệu được giữ lại để đánh giá cuối cùng, chỉ dùng một lần sau khi đã chọn xong mô hình và siêu tham số. Dùng test để chọn siêu tham số sẽ làm kết quả test không còn là ước lượng độc lập [W27, mục 3.1].

Khi dùng kiểm định chéo (cross-validation), các fold trong tập train thay vai trò của tập dev: trang scikit-learn ghi rằng tập validation "is no longer needed when doing CV", nhưng tập test vẫn phải giữ riêng [W27, mục 3.1]. Trong bài thực hành tuần này, việc chọn mô hình được làm bằng CV trên tập train, nên không tách thêm tập dev cố định.

```mermaid
flowchart LR
  A[Dữ liệu đã làm sạch<br/>Tuần 2] --> B[Chia train / test<br/>giữ test riêng]
  B --> C[Train: huấn luyện mô hình]
  C --> D[Dev, hoặc CV trên train:<br/>chọn mô hình và siêu tham số]
  D --> E[Huấn luyện lại trên train<br/>đánh giá một lần trên test]
  E --> F[Phân tích lỗi]
  F -->|bổ sung dữ liệu hoặc đổi đặc trưng| A
```

### 3.4 Overfitting, underfitting và điều chuẩn
Overfitting (quá khớp) là mô hình học quá sát dữ liệu huấn luyện, gồm cả nhiễu, nên điểm train cao nhưng điểm test thấp. Underfitting (thiếu khớp) là mô hình quá đơn giản, không nắm được quy luật, nên điểm train và test đều thấp. Giáo trình yêu cầu cân bằng độ phức tạp mô hình và áp dụng điều chuẩn (regularization) để tăng khả năng tổng quát hoá [S01, Module 1.3].

Dấu hiệu nhận biết là chênh lệch giữa độ chính xác trên train và test. Khoảng cách lớn gợi ý overfitting; cả hai đều thấp gợi ý underfitting. Ví dụ 1 ở mục 4 minh hoạ trường hợp này bằng số liệu của giáo trình.

Điều chuẩn thêm một số hạng phạt vào hàm mất mát, như số hạng $\alpha R(w)$ trong quy tắc cập nhật ở mục 3.2 [W28, mục 1.5.8.1]. Hệ số $\alpha$ càng lớn, mô hình bị ép giữ tham số nhỏ hơn và đơn giản hơn. Chọn $\alpha$ phải dựa trên đánh giá trên dữ liệu không dùng để huấn luyện (tập dev hoặc CV trên train), không chọn theo tập test [W27, mục 3.1].

### 3.5 Các chỉ số đánh giá phân loại
Với bài toán phân loại nhị phân, mọi chỉ số đều xuất phát từ ma trận nhầm lẫn. Quy ước: hàng là nhãn thật, cột là nhãn dự đoán; ô (i, j) là số quan sát thật sự thuộc nhóm i nhưng được dự đoán thuộc nhóm j [W26, mục 3.4.4.6]. Với nhãn 1 là lớp dương (positive), bốn ô có tên:

- TP (true positive): dự đoán 1, thật 1;
- FP (false positive): dự đoán 1, thật 0;
- FN (false negative): dự đoán 0, thật 1;
- TN (true negative): dự đoán 0, thật 0.

Độ chính xác (Accuracy) là tỷ lệ dự đoán đúng trên toàn bộ mẫu [W26, mục 3.4.4.2]:

$$
\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}
$$

Trong đó: $TP$, $TN$, $FP$, $FN$ là bốn ô của ma trận nhầm lẫn; tử số là số dự đoán đúng, mẫu số là tổng số mẫu.

Precision (độ chính xác của nhãn dương) và Recall (độ phủ, còn gọi là sensitivity) được định nghĩa [W26, mục 3.4.4.9.1]:

$$
\text{Precision} = \frac{TP}{TP + FP}, \qquad \text{Recall} = \frac{TP}{TP + FN}
$$

Trong đó: Precision trả lời câu hỏi "trong số mẫu dự đoán là dương, bao nhiêu mẫu thật sự dương"; Recall trả lời "trong số mẫu thật sự dương, mô hình tìm được bao nhiêu". Trang scikit-learn mô tả Precision là khả năng không gắn nhãn dương cho mẫu âm, còn Recall là khả năng tìm được mọi mẫu dương [W26, mục 3.4.4.9].

F1 là trung bình điều hoà của Precision và Recall, khi $\beta=1$ thì hai chỉ số có mức quan trọng ngang nhau [W26, mục 3.4.4.9]:

$$
F_1 = \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}} = \frac{2\,TP}{2\,TP + FP + FN}
$$

Trong đó: $F_1$ nằm trong khoảng [0, 1]; dạng thứ hai là dạng mà scikit-learn dùng để tránh chia cho 0 [W26, mục 3.4.4.9.1].

### 3.6 Kiểm định chéo k-fold và rò rỉ dữ liệu tiền xử lý
Trong k-fold cross-validation, tập train được chia thành $k$ phần có kích thước gần bằng nhau. Mỗi lần, một phần làm tập kiểm định và $k-1$ phần còn lại dùng để huấn luyện mô hình [W27, mục 3.1.2.1.1]. Giảng viên thường báo cáo trung bình và độ lệch chuẩn của $k$ giá trị chỉ số thu được [W27, mục 3.1]. Tập test vẫn giữ nguyên để đánh giá cuối cùng.

Phép tiền xử lý như chuẩn hoá phải được học từ tập train và áp dụng cho dữ liệu giữ lại [W27, mục 3.1.1]. Với `StandardScaler`, công thức là $z=(x-\mu)/\sigma$, và $\mu$, $\sigma$ được tính trên tập được dùng để `fit` [W24]. Nếu tính $\mu$, $\sigma$ trên toàn bộ dữ liệu trước khi chia fold, thông tin của fold kiểm định đã lọt vào huấn luyện; đây là rò rỉ dữ liệu (data leakage). Scikit-learn khuyến nghị đóng gói tiền xử lý và mô hình trong `Pipeline` để việc học tham số tiền xử lý được thực hiện đúng trong từng fold [W27, mục 3.1.1].

```python
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score

# X: ma trận đặc trưng số, y: nhãn nhị phân 0/1 (đã chuẩn bị ở Tuần 2)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
cv_f1 = cross_val_score(model, X_train, y_train, cv=5, scoring="f1")  # kiểm định chéo chỉ trên tập train
print("CV F1 trung bình:", cv_f1.mean(), "| độ lệch chuẩn:", cv_f1.std())

model.fit(X_train, y_train)                      # huấn luyện trên toàn bộ tập train
y_pred = model.predict(X_test)                   # đánh giá một lần trên tập test
tn, fp, fn, tp = confusion_matrix(y_test, y_pred).ravel()
print("Ma trận nhầm lẫn (TN, FP, FN, TP):", tn, fp, fn, tp)
print("Accuracy :", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred))
print("Recall   :", recall_score(y_test, y_pred))
print("F1       :", f1_score(y_test, y_pred))
```

Đoạn mã trên dùng đúng mẫu `make_pipeline(StandardScaler(), ...)` đi kèm `cross_val_score` trong tài liệu chính thức [W27, mục 3.1.1]. Thứ tự `tn, fp, fn, tp` khi `.ravel()` là quy ước của ma trận nhị phân với nhãn 0 trước nhãn 1 [W26, mục 3.4.4.6]. Các dòng `print` có nhãn để sinh viên đối chiếu từng chỉ số với công thức ở mục 3.5.

## 4. Ví dụ minh hoạ

### Ví dụ 1 — Chẩn đoán overfitting từ số liệu giáo trình [S01, Chương 1, Câu hỏi tự luận 2]
**Đề:** Một mô hình phân loại đạt độ chính xác 99% trên tập train nhưng chỉ 62% trên tập test. Chẩn đoán và nêu các bước khắc phục.

**Lời giải:**
- Bước 1: tính chênh lệch: $99\% - 62\% = 37$ điểm phần trăm. Chênh lệch lớn, điểm train cao, điểm test thấp là dấu hiệu overfitting (mục 3.4).
- Bước 2: kiểm tra quy trình trước khi kết luận. Có tiền xử lý nào được fit trên toàn bộ dữ liệu không (rò rỉ, mục 3.6)? Tập test có bị dùng để chọn siêu tham số không (mục 3.3)?
- Bước 3: đánh giá lại bằng cross-validation trên tập train [W27]. Nếu điểm CV cũng cao nhưng test thấp, khả năng cao có vấn đề chia dữ liệu hoặc phân phối khác nhau giữa train và test.
- Bước 4: giảm độ phức tạp mô hình (ví dụ giới hạn độ sâu cây), áp dụng regularization với $\alpha$ chọn bằng CV, hoặc bổ sung dữ liệu [S01, Module 1.3].
- Bước 5: làm phân tích lỗi trên các mẫu test bị dự đoán sai để xem nên bổ sung dữ liệu hay đổi đặc trưng [S01, Module 1.3].

**Nhận xét:** Con số 99% và 62% không đủ để kết luận nguyên nhân; bước 2 và 3 là phần sinh viên phải làm trước khi đổi mô hình.

### Ví dụ 2 — Tính Precision, Recall, F1 từ ma trận nhầm lẫn: cảnh báo sinh viên có nguy cơ rớt học phần
**Bối cảnh (giả lập):** Phòng đào tạo một trường đại học muốn dự đoán sớm sinh viên có nguy cơ rớt học phần để gọi tư vấn. Trong 100 sinh viên của tập test, có 20 sinh viên thật sự rớt (nhãn 1). Mô hình gắn nhãn 1 cho 24 sinh viên, trong đó 16 người đúng là rớt.

**Ma trận nhầm lẫn:** $TP=16$ (đúng là rớt, được cảnh báo); $FP=8$ (không rớt nhưng bị cảnh báo); $FN=4$ (rớt nhưng không được cảnh báo); $TN=72$ (không rớt, không cảnh báo). Kiểm tra: $16+8+4+72=100$.

**Lời giải:**
- Accuracy $= \dfrac{16+72}{100} = 0{,}88$.
- Precision $= \dfrac{16}{16+8} = \dfrac{16}{24} \approx 0{,}667$: trong 24 lần cảnh báo, 16 lần đúng.
- Recall $= \dfrac{16}{16+4} = \dfrac{16}{20} = 0{,}80$: trong 20 sinh viên thật sự rớt, mô hình tìm được 16.
- F1 $= \dfrac{2\cdot 16}{2\cdot 16 + 8 + 4} = \dfrac{32}{44} \approx 0{,}727$, khớp với $\dfrac{2\cdot 0{,}667\cdot 0{,}80}{0{,}667+0{,}80}\approx 0{,}727$.

**Nhận xét:** Accuracy 88% nghe cao, nhưng chỉ 20 trong 100 sinh viên là nhãn dương, nên Accuracy che khuất việc mô hình bỏ sót 4 sinh viên. Ví dụ này chỉ tính bốn đại lượng trên; việc chọn chỉ số nào làm tiêu chí chính là quyết định nghiệp vụ và sẽ được học ở tuần sau. Bảng dữ liệu thực tế có thể lấy từ bộ UCI Student Performance với các biến như `absences`, `failures`, `studytime` [W25]; nhãn "đạt/không đạt" và ngưỡng điểm do giảng viên quy định [Cần bổ sung tài liệu: quy định ngưỡng đạt học phần của trường].

### Ví dụ 3 — Chọn chỉ số khi so sánh hai thuật toán bằng cross-validation (bài thực hành)
**Đề:** So sánh Logistic Regression và Decision Tree trên tập train bằng 5-fold cross-validation, chọn chỉ số F1 vì nhãn cần phát hiện là lớp hiếm.

**Lời giải:**
- Bước 1: tách tập test trước, không đụng tới khi so sánh [W27, mục 3.1].
- Bước 2: với mỗi mô hình, gọi `cross_val_score(model, X_train, y_train, cv=5, scoring="f1")`; mô hình Logistic được bọc trong `Pipeline` có `StandardScaler` để chuẩn hoá trong từng fold [W27, mục 3.1.1]. Decision Tree không cần `StandardScaler`: trang scikit-learn nêu ưu điểm "Requires little data preparation" [W29, mục 1.10]. Đây là suy luận từ mô tả ưu điểm, trang không ghi trực tiếp "không cần scaler".
- Bước 3: báo cáo trung bình và độ lệch chuẩn của 5 giá trị F1. Chênh lệch nhỏ hơn độ lệch chuẩn thì chưa đủ căn cứ để kết luận mô hình nào tốt hơn.
- Bước 4: chọn mô hình tốt nhất, huấn luyện lại trên toàn bộ tập train, đánh giá một lần trên test, rồi phân tích lỗi (error analysis) với các mẫu bị dự đoán sai [S01, Chương 1, Bài thực hành].

**Nhận xét:** Đây là đúng cấu trúc của bài thực hành tuần này: tách test, so sánh bằng CV, chọn chỉ số theo bài toán, phân tích lỗi. Các giá trị F1 cụ thể phụ thuộc dữ liệu, sinh viên tự tính, không được điền sẵn vào báo cáo.

## 5. Lỗi thường gặp và hiểu lầm

| Hiểu lầm | Thực tế | Cách nhận biết (nguồn) |
|---|---|---|
| Đánh giá mô hình trên chính tập đã huấn luyện là đủ | Điểm trên dữ liệu đã học luôn lạc quan; mô hình có thể chỉ lặp lại nhãn đã thấy | Điểm train rất cao, test thấp đáng kể, ví dụ 99% và 62% ([W27, mục 3.1]; [S01, Chương 1, Câu hỏi tự luận 2]) |
| Accuracy cao nghĩa là mô hình tốt | Accuracy là tỷ lệ đúng trên toàn bộ mẫu, có thể che khuất lỗi ở lớp hiếm | Ma trận nhầm lẫn có FN lớn dù Accuracy cao, ví dụ 2: Accuracy 88%, Recall 80% ([W26, mục 3.4.4.2]; Ví dụ 2) |
| Nhầm công thức Precision và Recall | Precision chia cho số dự đoán dương (TP+FP); Recall chia cho số mẫu thật dương (TP+FN) | Viết sai mẫu số khi tính tay ([W26, mục 3.4.4.9.1]) |
| Chuẩn hoá dữ liệu trước khi chia fold là vô hại | Tham số $\mu$, $\sigma$ học trên toàn bộ dữ liệu làm lọt thông tin fold kiểm định | Gọi `scaler.fit` trên toàn bộ `X` trước `cross_val_score` ([W24]; [W27, mục 3.1.1]) |
| Dùng tập test để chọn siêu tham số | Khi đó tập test không còn là đánh giá độc lập | Kết quả test "tốt" sau nhiều lần thử tham số ([W27, mục 3.1]) |
| Learning rate càng lớn càng học nhanh | $\eta$ quá lớn làm sai số tăng; ví dụ đồ chơi với $\eta=1{,}1$ phân kỳ | Giá trị tham số dao động và tăng biên độ qua các bước ([W28, mục 1.5.8.1]; mục 3.2) |

[Cần bổ sung tài liệu: nguồn về hiện tượng Accuracy sai lệch khi lớp mất cân bằng, ngoài trang đã dẫn của scikit-learn, để trích dẫn chính xác cho ví dụ này.]

## 6. Tóm tắt
- Học có giám sát dự đoán nhãn từ dữ liệu có nhãn (hồi quy, phân loại); học không giám sát tìm cấu trúc trong dữ liệu không nhãn (phân cụm, PCA) [S01, Module 1.3].
- Tập train học tham số; tập dev (validation) dùng chọn siêu tham số; khi dùng CV thì các fold thay vai trò dev; tập test chỉ dùng một lần để đánh giá cuối [W27, mục 3.1].
- Overfitting: train cao, test thấp; underfitting: cả hai thấp; khắc phục bằng kiểm soát độ phức tạp và regularization [S01, Module 1.3][W28].
- Accuracy, Precision, Recall, F1 đều tính từ ma trận nhầm lẫn [W26]; việc chọn chỉ số làm tiêu chí chính sẽ được học ở tuần sau.
- Tiền xử lý phải học trên tập train và đưa vào `Pipeline` để tránh rò rỉ dữ liệu [W24][W27].
- Quy trình chuẩn: chia dữ liệu → CV trên train → chọn mô hình → đánh giá một lần trên test → phân tích lỗi [S01, Module 1.3].

## 7. Câu hỏi ôn tập
1. Phân loại từng bài toán sau là học có giám sát hay không giám sát, và nêu một thuật toán phù hợp: (a) dự đoán điểm thi cuối kỳ; (b) nhóm sinh viên có thói quen học tập giống nhau khi chưa có nhãn. *(CLO1 · Bloom 2)* [S01, Module 1.3]
2. Mô hình có điểm train 99% và test 62%. Hãy nêu hiện tượng, hai nguyên nhân có thể kiểm tra trước khi đổi mô hình, và một cách khắc phục có liên quan đến điều chuẩn. *(CLO1 · Bloom 2)* [S01, Chương 1, Câu hỏi tự luận 2]
3. Cho ma trận nhầm lẫn: TP = 10, FP = 5, FN = 10, TN = 75. Tính Accuracy, Precision, Recall và F1; giải thích vì sao Accuracy 85% không đủ để đánh giá. *(CLO2 · Bloom 3)* [W26]
4. Giải thích vì sao không nên dùng tập test để chọn siêu tham số, và cross-validation giúp gì trong việc này. *(CLO1 · Bloom 2)* [W27]
5. Một nhóm viết: `X_scaled = StandardScaler().fit_transform(X)` trên toàn bộ dữ liệu, rồi mới gọi `cross_val_score`. Hãy chỉ ra rò rỉ dữ liệu và viết lại đoạn mã đúng bằng `Pipeline`. *(CLO2 · Bloom 3)* [W24][W27]
6. Với $f(w)=(w-3)^2$, $w_0=0$ và quy tắc $w \leftarrow w-\eta f'(w)$, bước cập nhật cho $\eta=0{,}5$ cho $w_1=3$ và cho $\eta=1{,}1$ cho $w_1=6{,}6$. Hãy giải thích vì sao $\eta=1{,}1$ làm $w_1$ vượt xa nghiệm $w=3$. *(CLO1 · Bloom 2)* [W28]
7. Hệ thống cảnh báo sinh viên nguy cơ rớt học phần được kiểm trên 100 sinh viên của tập test, ma trận nhầm lẫn: TP = 6, FP = 2, FN = 9, TN = 83. Hãy tính Precision và Recall từ ma trận, rồi cho biết chỉ số nào cao hơn. *(CLO2 · Bloom 3)* [W26]; Ví dụ 2

**Đáp án tham khảo** (giảng viên dùng để chấm; sinh viên không xem trước):
1. (a) Học có giám sát, vì có nhãn là điểm thi; bài toán hồi quy, dùng Linear Regression [S01, Module 1.3]. (b) Học không giám sát, vì không có nhãn; bài toán phân cụm (Clustering) [S01, Module 1.3].
2. Overfitting. Hai nguyên nhân cần kiểm tra trước: (i) tiền xử lý được fit trên toàn bộ dữ liệu, gây rò rỉ; (ii) tập test bị dùng để chọn siêu tham số, hoặc phân phối train và test khác nhau. Khắc phục có liên quan điều chuẩn: regularization với $\alpha$ chọn bằng CV trên train [S01, Module 1.3][W27].
3. TP = 10, FP = 5, FN = 10, TN = 75, tổng 100. Accuracy $= (10+75)/100 = 0{,}85$; Precision $= 10/15 \approx 0{,}667$; Recall $= 10/20 = 0{,}50$; F1 $= 2\cdot 10/(2\cdot 10+5+10) = 20/35 \approx 0{,}571$. Accuracy cao vì TN lớn, nhưng Recall 0,50 nghĩa là mô hình bỏ sót nửa số mẫu dương.
4. Nếu dùng test để chọn siêu tham số, thông tin của test lọt vào quá trình chọn và chỉ số trên test không còn đo khả năng tổng quát [W27, mục 3.1]. CV chọn cấu hình trên các fold của train, tập test giữ nguyên để đánh giá cuối.
5. Rò rỉ: `StandardScaler` học $\mu$, $\sigma$ trên toàn bộ $X$, gồm cả dữ liệu của fold kiểm định. Đoạn đúng:
   ```python
   model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
   scores = cross_val_score(model, X, y, cv=5, scoring="f1")
   ```
   (Khi có tập test, áp dụng trên `X_train`, `y_train` như mục 3.6.) [W24][W27, mục 3.1.1]
6. $\eta=0{,}5$: $w_1 = 0 - 0{,}5\cdot 2(0-3) = 3$. $\eta=1{,}1$: $w_1 = 0 - 1{,}1\cdot 2(0-3) = 6{,}6$ (hai bước tính này đã cho sẵn trong đề; sinh viên giải thích). Nhận xét: $\eta=0{,}5$ đưa $w_1$ đúng nghiệm 3 chỉ vì hàm bậc hai một biến rất đơn giản, không suy ra "0,5 là tốc độ học tốt nhất" cho mô hình thật. $\eta=1{,}1$ làm $w_1$ vượt xa nghiệm (6,6), phù hợp với hiện tượng phân kỳ ở mục 3.2 [W28, mục 1.5.8.1].
7. Precision $= 6/(6+2) = 0{,}75$; Recall $= 6/(6+9) = 0{,}40$. Precision cao hơn Recall: trong 8 lần dự đoán rớt có 6 lần đúng, nhưng chỉ tìm được 6 trong 15 sinh viên thật sự rớt. Việc chọn chỉ số làm tiêu chí chính cho hệ thống sẽ được học ở tuần sau.

## 8. Tài liệu tham khảo
- [S01] Giáo trình "Làm chủ AI từ cơ bản đến nâng cao", Chương 1, Module 1.2 và Module 1.3, Câu hỏi ôn tập và Bài thực hành Chương 1.
- [W24] scikit-learn, StandardScaler (truy cập 2026-12-17).
- [W25] UCI Machine Learning Repository, Student Performance (truy cập 2026-12-17).
- [W26] scikit-learn, Model evaluation: quantifying the quality of predictions, mục 3.4.4 (truy cập 2026-12-17).
- [W27] scikit-learn, Cross-validation: evaluating estimator performance, mục 3.1 và 3.1.1, 3.1.2.1.1 (truy cập 2026-12-17).
- [W28] scikit-learn, Stochastic Gradient Descent, mục 1.5.8.1 (truy cập 2026-12-17).
- [W29] scikit-learn, Decision Trees, mục 1.10 (truy cập 2026-12-17).
- Xem Tuần 2 cho pandas và chuẩn bị dữ liệu; xem Tuần 4 cho mạng nơ-ron và PyTorch.

## 9. Kế hoạch lên lớp
Buổi lý thuyết (100 phút):

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–10 | Nối mạch tuần 2; hỏi nhanh 2 câu: vì sao phải làm sạch dữ liệu trước khi huấn luyện, và vì sao chuẩn hoá thang đo | Trả lời miệng, ghi lại ý chính | CLO1 |
| 10–30 | Trình bày học có giám sát và không giám sát; phân loại ví dụ nghiệp vụ theo nhóm thuật toán | Phân loại 4 bài toán trên bảng, thảo luận cặp | CLO1 |
| 30–50 | Gradient Descent trực quan (ví dụ $f(w)=(w-3)^2$ với $\eta=0{,}1$ và $1{,}1$); train/dev/test (mục 3.3); overfitting và underfitting; Ví dụ 1 | Đọc và giải thích 2 bước cập nhật đã cho; chẩn đoán số liệu 99%/62% | CLO1 |
| 50–70 | Ma trận nhầm lẫn, Accuracy, Precision, Recall, F1; Ví dụ 2 | Tính lại Ví dụ 2 bằng tay trên giấy, so với kết quả GV | CLO2 |
| 70–90 | Kiểm định chéo k-fold; rò rỉ dữ liệu khi tiền xử lý; `Pipeline`; đoạn mã mục 3.6 | Đọc đoạn mã, chỉ ra dòng gây rò rỉ trong bản "sai" do GV đưa | CLO2 |
| 90–100 | Tóm tắt mục 6; phát đề thực hành và tiêu chí chấm | Ghi câu hỏi cần hỏi khi làm lab | CLO1, CLO2 |

Buổi thực hành (100 phút):

| Thời gian (phút) | Hoạt động giảng viên | Hoạt động sinh viên | CLO |
|---|---|---|---|
| 0–10 | Coi Quiz 1 (A1, 10 phút, làm cá nhân, không dùng tài liệu) | Làm quiz | CLO1 |
| 10–25 | Hướng dẫn notebook khung: đọc `student-mat.csv`, định nghĩa nhãn nhị phân, chọn `X` là các cột số và bỏ `G1`, `G2`, `G3` (tránh rò rỉ nhãn), chia train/test có `stratify` | Chạy các ô đầu, ghi một câu lý do bỏ `G1`, `G2`, kiểm tra kích thước hai tập | CLO2 |
| 25–50 | Hướng dẫn huấn luyện Logistic Regression và Decision Tree; in F1 train và test để quan sát overfitting (dữ liệu lệch lớp nên dùng F1, xem Ví dụ 3) | Huấn luyện hai mô hình, ghi bảng F1 train/test | CLO2 |
| 50–75 | Hướng dẫn `cross_val_score` với `Pipeline` 5-fold; nhắc không dùng tập test | Tính CV F1 cho hai mô hình, ghi trung bình và độ lệch chuẩn | CLO2 |
| 75–90 | Hướng dẫn `confusion_matrix` và 4 chỉ số trên tập test; yêu cầu mô tả các mẫu bị dự đoán sai | Tính chỉ số, viết 5–8 dòng mô tả lỗi cuối notebook | CLO2 |
| 90–100 | Thu bản lớp của notebook (bản lớp không có kiểm tra tự động); nhắc phần làm về nhà | Chạy Restart & Run All, nộp bản lớp (các bước 1–7) | CLO2 |

Ghi chú tổng: 100 phút lý thuyết + 100 phút thực hành = 2 giờ + 2 giờ, khớp đề cương tuần 3 [đề cương mục 5]. Đề bài thực hành và tiêu chí chấm theo LAB-03 (`curriculum/02-labs/lab-03/`): trong buổi chỉ làm bản lớp bằng `sklearn` trực tiếp; các hàm tự viết, `diagnose_fit` và báo cáo làm ở nhà trong bản hoàn chỉnh.
