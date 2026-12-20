---
id: LEC-15
week: 15
title: "Bài giảng tuần 15: Đạo đức, quản trị AI, khung pháp lý và bảo vệ đồ án"
clos: [CLO5, CLO6]
duration: "LT 2 giờ (100 phút) + TH 2 giờ (100 phút, bảo vệ đồ án A3), quy ước 1 giờ = 1 tiết 50 phút"
sources: [S01, W12, W129, W130, W131, W144, W147, W148, W149, W150, W151, W152, W153, W154, W155, W156, W157, W158]
---

# Tuần 15 — Đạo đức, quản trị AI, khung pháp lý và bảo vệ đồ án

Ghi chú: Tuần 14 đã hoàn thiện trợ lý về kỹ thuật (guardrail, OWASP, Docker, Evals). Tuần cuối hỏi: **hệ thống có công bằng, tôn trọng dữ liệu cá nhân, minh bạch và hợp pháp không**. Buổi thực hành dành cho **bảo vệ đồ án A3**. Bài này cũng giải quyết chỗ còn thiếu ở Tuần 10, mục 3.5 về pháp lý dữ liệu cá nhân Việt Nam (xem mục 3.3).

Quy ước: `[S01, Chương 4, Module 4.4]` trỏ tới giáo trình S01 (không số trang). Văn bản pháp luật Việt Nam được đối chiếu trên **trang chính thức** của Chính phủ ngày 2026-12-18: thuộc tính văn bản trên Hệ thống văn bản Cổng TTĐT Chính phủ [W147][W149][W151] và toàn văn trên Công báo [W148][W150]; số trang ghi theo Công báo. Lưu ý: công cụ đọc web có thể trả về bản lưu đệm (một số trang được lưu đệm từ 2026-11-20 đến 2026-12-17), và các điều khoản được đối chiếu qua trích đoạn nguyên văn ngắn chứ không đọc toàn văn liền mạch; trước khi dạy nên mở lại bản gốc. Nội dung điều khoản trong bài là **tóm lược bằng lời của giảng viên**, kèm trích ngắn; khi cần căn cứ pháp lý, phải đọc toàn văn. Bài giảng phục vụ học tập, **không phải tư vấn pháp lý**. Mã Python ở Ví dụ 1–2 **đã chạy** trên Python 3.13.18, NumPy 2.5.3, pandas 3.0.5, scikit-learn 1.10.0; kết quả chép nguyên văn; dữ liệu là giả lập.

## 1. Mục tiêu bài học
Sau buổi học, sinh viên có thể:
- Nhận diện bốn nhóm rủi ro đạo đức (thiên kiến, quyền riêng tư, deepfake, bản quyền) và biện pháp [S01, Chương 4, Module 4.4][W154] — *CLO6, Bloom 2*
- Tính DPD, DPR, EOD bằng Python; đánh giá giới hạn của từng chỉ số và đề xuất cải tiến [W154][W156] — *CLO5, Bloom 5*
- Phân tích nghĩa vụ xử lý dữ liệu cá nhân trong hệ thống AI theo Luật Bảo vệ dữ liệu cá nhân 2025 [W149][W150] — *CLO6, Bloom 4*
- Áp dụng Luật Trí tuệ nhân tạo 2025 để tự phân loại rủi ro, liệt kê nghĩa vụ cho trợ lý của đồ án [W147][W148] — *CLO6, Bloom 3*
- So sánh Luật Trí tuệ nhân tạo 2025 với EU AI Act, NIST AI RMF, Khuyến nghị UNESCO về tính bắt buộc và cách tiếp cận [W148][W153][W154][W155] — *CLO6, Bloom 4*
- Giải thích quản trị AI có trách nhiệm và tổ chức AI-Native ở mức chiến lược [S01, Chương 4, Module 4.4][W154] — *CLO6, Bloom 2*
- Trình bày và bảo vệ đồ án A3 theo rubric, lập luận được về đạo đức và tuân thủ (tiêu chí T6) (đề cương, mục 7.3) — *CLO5, CLO6, Bloom 5–6*

## 2. Kiến thức tiên quyết
- Ma trận nhầm lẫn, Precision, Recall; chia nhóm bằng pandas `groupby` (xem Tuần 2, Tuần 3).
- Guardrail che PII, chiến lược `redact`/`mask`/`hash` của `PIIMiddleware` [W144], LLM02 Sensitive Information Disclosure [W130], LLM03 Excessive Agency [W131] (xem Tuần 14).
- Khung đánh đổi API – cục bộ – fine-tune, ràng buộc cứng về dữ liệu (xem Tuần 10, mục 3.5 và Ví dụ 6).
- Bộ Evals và báo cáo đánh giá (xem Tuần 12, Tuần 14).

## 3. Nội dung

### 3.1 Bản đồ rủi ro đạo đức của một trợ lý AI doanh nghiệp
Module 4.4 của giáo trình có ba mạch: **nhận diện rủi ro và đạo đức AI** (thiên kiến thuật toán bắt nguồn từ dữ liệu huấn luyện; quyền riêng tư và ẩn danh hoá dữ liệu cá nhân; deepfake; bản quyền sở hữu trí tuệ), **quản trị AI có trách nhiệm** (mục 3.6) và **tổ chức AI-Native** (mục 3.7) [S01, Chương 4, Module 4.4]. Để có tiêu chí kiểm tra, học phần dùng danh sách **đặc tính của hệ thống AI đáng tin cậy** trong NIST AI RMF 1.0: *valid and reliable; safe; secure and resilient; accountable and transparent; explainable and interpretable; privacy-enhanced; fair with harmful bias managed* [W154, tr.12]. Ba đặc tính đầu học phần đã đo ở Tuần 12–14 (Evals, guardrail, OWASP); tuần này tập trung vào bốn đặc tính sau.

```mermaid
flowchart LR
  R1["Thiên kiến (mục 3.2)"] --> C1["Đo theo nhóm: tỷ lệ chọn, TPR, FPR"]
  R2["Quyền riêng tư (mục 3.3)"] --> C2["Tối thiểu dữ liệu, che PII, khử nhận dạng, đánh giá tác động"]
  R3["Deepfake (mục 3.4)"] --> C3["Cho biết đang nói với AI, gắn nhãn, đánh dấu máy đọc được"]
  R4["Bản quyền (mục 3.5)"] --> C4["Dữ liệu có quyền dùng, ghi nguồn, con người là tác giả"]
  C1 --> G["Quản trị AI (mục 3.6): GOVERN, MAP, MEASURE, MANAGE"]
  C2 --> G
  C3 --> G
  C4 --> G
  G --> L["Tuân thủ pháp luật (mục 3.8): Luật 134/2025, Luật 91/2025, Luật 131/2025"]
```

Sơ đồ là khung tổ chức bài của giảng viên; tên bốn chức năng lấy từ NIST AI RMF [W154, tr.20].

### 3.2 Thiên kiến và đo công bằng
NIST xác định **ba nhóm thiên kiến** cần xem xét và quản lý: hệ thống (*systemic*), tính toán và thống kê (*computational and statistical*), nhận thức của con người (*human-cognitive*); mỗi nhóm có thể xuất hiện **dù không có ý định phân biệt đối xử** [W154, tr.18]. Giáo trình nhấn mạnh nguồn gốc từ **dữ liệu huấn luyện** [S01, Chương 4, Module 4.4]: mô hình học lại tỷ lệ lệch trong dữ liệu lịch sử.

Với bài toán phân loại nhị phân (ví dụ "mời phỏng vấn / không mời"), gọi $\hat{y}_i \in \{0, 1\}$ là quyết định của mô hình và $G$ là thuộc tính nhóm (giới tính, vùng miền...). Các chỉ số phổ biến [W156]:

$$
SR_g = \frac{1}{n_g}\sum_{i \in g} \hat{y}_i, \qquad
DPD = \max_g SR_g - \min_g SR_g, \qquad
DPR = \frac{\min_g SR_g}{\max_g SR_g}
$$

$$
TPR_g = \frac{TP_g}{TP_g + FN_g}, \quad
FPR_g = \frac{FP_g}{FP_g + TN_g}, \quad
EOD = \max\left(\max_g TPR_g - \min_g TPR_g,\; \max_g FPR_g - \min_g FPR_g\right)
$$

Trong đó: $SR_g$ là **tỷ lệ chọn** (*selection rate*) của nhóm $g$ có $n_g$ phần tử; **demographic parity** là tỷ lệ chọn bằng nhau giữa các nhóm, $DPD = 0$ và $DPR = 1$ là cân bằng [W156]; $TPR_g$, $FPR_g$ tính từ ma trận nhầm lẫn của nhóm $g$; **equalized odds** đòi hỏi cả TPR và FPR bằng nhau giữa các nhóm, chặt hơn demographic parity; $EOD$ lấy chênh lệch lớn hơn trong hai chênh lệch [W156]. *Equal opportunity* là dạng nới lỏng, chỉ xét nhóm có nhãn dương [W156].

Ba lưu ý bắt buộc khi viết báo cáo:
1. **Chỉ số không thay cho phán đoán.** Fairlearn viết công bằng phải được đánh giá trong toàn bộ bối cảnh **xã hội – kỹ thuật** của hệ thống, và đạt demographic parity **không** tự động có nghĩa bộ phân loại công bằng [W156]. Ví dụ 1 cho thấy hai chỉ số có thể cho kết luận khác nhau.
2. **Ngưỡng "bốn phần năm" (DPR ≥ 0,8) không phải chuẩn chung.** Fairlearn ghi quy tắc này xuất phát từ luật lao động liên bang Hoa Kỳ, áp dụng ngưỡng này **sai trong nhiều tình huống** và không có giá trị ngoài bối cảnh đó [W156]. Tại Hoa Kỳ, EEOC đã thông qua quy tắc cuối cùng huỷ các tiêu chuẩn lựa chọn của *Uniform Guidelines on Employee Selection Procedures* (29 C.F.R. Part 1607), văn bản từng dùng quy tắc này; hiệu lực 30 ngày sau khi đăng Federal Register [W157]. Không mượn ngưỡng pháp lý của nước khác.
3. **Thuộc tính nhóm thường là dữ liệu cá nhân, có thể nhạy cảm.** Muốn đo theo giới tính hay vùng miền thì phải có dữ liệu đó, nên việc đo công bằng cũng phải tuân thủ mục 3.3.

### 3.3 Quyền riêng tư và dữ liệu cá nhân: Luật Bảo vệ dữ liệu cá nhân 2025
**Văn bản:** Luật Bảo vệ dữ liệu cá nhân, số **91/2025/QH15**, Quốc hội ban hành ngày **26-06-2025**, có hiệu lực từ **01-01-2026** [W149]; đăng Công báo số 971+972 ngày 24-7-2025 [W150]. Luật có 5 chương, 39 điều [W150].

**Khái niệm** (Điều 2) [W150, tr.13–14]:
> "Dữ liệu cá nhân là dữ liệu số hoặc thông tin dưới dạng khác xác định hoặc giúp xác định một con người cụ thể" [W150, tr.13].

- **Dữ liệu cá nhân nhạy cảm** gắn liền với quyền riêng tư; danh mục do Chính phủ ban hành [W150, tr.13].
- **Khử nhận dạng** là thay đổi hoặc xoá thông tin để tạo dữ liệu **không thể xác định** một con người cụ thể; dữ liệu đã khử nhận dạng không còn là dữ liệu cá nhân [W150, tr.13–14]. Điều 14 khoản 6 điểm b: không được tái nhận dạng dữ liệu cá nhân sau khi đã khử nhận dạng, "trừ trường hợp pháp luật có quy định khác" [W150, tr.21].

**Sự đồng ý** (Điều 9): tự nguyện, chủ thể biết rõ loại dữ liệu, mục đích, bên kiểm soát; thể hiện rõ ràng, in hoặc sao chép được; "Sự im lặng hoặc không phản hồi không được coi là sự đồng ý" [W150, tr.18–19]. Trường hợp không cần đồng ý nằm ở Điều 19 [W150].

**Chuyển dữ liệu cá nhân xuyên biên giới** (Điều 20): bao gồm chuyển dữ liệu đang lưu tại Việt Nam sang hệ thống đặt ngoài lãnh thổ, chuyển cho tổ chức, cá nhân ở nước ngoài, và **dùng nền tảng ở nước ngoài để xử lý dữ liệu cá nhân thu thập tại Việt Nam**; phải lập hồ sơ đánh giá tác động và gửi cơ quan chuyên trách trong 60 ngày kể từ lần chuyển đầu tiên [W150, tr.24–25]. Nghĩa vụ này **không tuyệt đối**: Điều 20 khoản 6 liệt kê trường hợp không phải lập hồ sơ, như chuyển dữ liệu của cơ quan nhà nước có thẩm quyền, cơ quan, tổ chức lưu trữ dữ liệu cá nhân của người lao động thuộc cơ quan, tổ chức đó trên dịch vụ điện toán đám mây (điểm b), chủ thể dữ liệu tự chuyển dữ liệu của mình, và các trường hợp khác do Chính phủ quy định [W150, tr.25]. Cơ quan chuyên trách bảo vệ dữ liệu cá nhân là cơ quan thuộc Bộ Công an (Điều 33 khoản 1 điểm a) [W150, tr.34]. Doanh nghiệp nhỏ, doanh nghiệp khởi nghiệp được quyền lựa chọn thực hiện hoặc không thực hiện quy định tại Điều 21, Điều 22 và khoản 2 Điều 33 trong 05 năm kể từ ngày Luật có hiệu lực, **trừ** doanh nghiệp nhỏ, doanh nghiệp khởi nghiệp kinh doanh dịch vụ xử lý dữ liệu cá nhân, trực tiếp xử lý dữ liệu cá nhân nhạy cảm hoặc xử lý dữ liệu cá nhân của số lượng lớn chủ thể dữ liệu cá nhân (Điều 38 khoản 2) [W150, tr.36–37]. Một trợ lý chăm sóc khách hàng xử lý dữ liệu của nhiều khách có thể rơi vào ngoại lệ này, nên không mặc định được hưởng quyền lựa chọn. Đây là căn cứ còn thiếu ở Tuần 10, mục 3.5: gửi prompt chứa dữ liệu khách hàng tới API LLM ở nước ngoài thì phải xét Điều 20 **trước** khi so chi phí ("ràng buộc cứng làm trước", Ví dụ 6 Tuần 10). Khi áp dụng thật phải đọc toàn văn Điều 20 và văn bản hướng dẫn.

**Dữ liệu lớn, trí tuệ nhân tạo, điện toán đám mây** (Điều 30) [W150, tr.32]: xử lý đúng mục đích, trong phạm vi cần thiết; có bảo mật, xác thực, phân quyền truy cập; xử lý dữ liệu cá nhân bằng AI "phải thực hiện phân loại theo mức độ rủi ro"; không dùng, phát triển hệ thống AI dùng dữ liệu cá nhân để gây tổn hại an ninh, trật tự hoặc xâm phạm tính mạng, sức khoẻ, danh dự, tài sản người khác.

**Chế tài** (Điều 8): phạt tối đa với tổ chức vi phạm chuyển dữ liệu xuyên biên giới là 5% doanh thu năm trước liền kề; mua, bán dữ liệu cá nhân là 10 lần khoản thu có được; hành vi khác 03 tỷ đồng; cá nhân bằng một nửa [W150].

**Hệ quả cho đồ án:** không đưa dữ liệu cá nhân thật vào prompt gửi dịch vụ bên ngoài (đề cương, mục 9); che PII (Tuần 14) là biện pháp kỹ thuật; Ví dụ 2 cho thấy **băm mã định danh chưa chắc là khử nhận dạng**.

[Cần bổ sung tài liệu: nghị định hướng dẫn Luật 91/2025/QH15 (danh mục dữ liệu cá nhân nhạy cảm, mẫu hồ sơ đánh giá tác động, thủ tục tiếp nhận hồ sơ, các trường hợp khác được miễn lập hồ sơ theo Điều 20 khoản 6 điểm d), đối chiếu trên trang chính thức.]

### 3.4 Deepfake và minh bạch nội dung do AI tạo ra
Deepfake là nội dung âm thanh, hình ảnh, video được tạo hoặc chỉnh sửa bằng AI khiến người xem tưởng là thật. Luật Trí tuệ nhân tạo xử lý rủi ro này bằng hai lớp:
- **Cấm** (Điều 7) [W148, tr.7–8]. Liên quan tới deepfake có các hành vi: lợi dụng, chiếm đoạt hệ thống AI để vi phạm pháp luật, xâm phạm quyền, lợi ích hợp pháp của tổ chức, cá nhân (khoản 1); phát triển, cung cấp, triển khai hoặc sử dụng hệ thống AI nhằm "sử dụng yếu tố giả mạo hoặc mô phỏng người, sự kiện thật để lừa dối hoặc thao túng nhận thức, hành vi của con người một cách có chủ đích và có hệ thống, gây tổn hại nghiêm trọng đến quyền, lợi ích hợp pháp của con người" (khoản 2 điểm b); nhằm tạo ra hoặc phổ biến nội dung giả mạo có khả năng gây nguy hại nghiêm trọng đến an ninh quốc gia, trật tự, an toàn xã hội (khoản 2 điểm d); che giấu thông tin bắt buộc phải công khai, minh bạch hoặc giải trình, tẩy xoá, làm sai lệch thông tin, nhãn, cảnh báo bắt buộc (khoản 5). Lưu ý khoản 2 điểm b đòi **đủ các yếu tố**: dùng yếu tố giả mạo hoặc mô phỏng người, sự kiện thật; để lừa dối hoặc thao túng; có chủ đích **và** có hệ thống; gây tổn hại nghiêm trọng. Thiếu một yếu tố thì không mặc nhiên rơi vào điểm b, dù hành vi vẫn có thể vi phạm quy định khác.
- **Minh bạch** (Điều 11) [W148, tr.10]: (1) hệ thống tương tác trực tiếp với con người phải được thiết kế để người dùng **nhận biết đang tương tác với AI**, "trừ trường hợp pháp luật có quy định khác"; (2) âm thanh, hình ảnh, video do AI tạo ra được **đánh dấu ở định dạng máy đọc được** theo quy định của Chính phủ; (3) bên triển khai thông báo rõ khi đưa ra công chúng nội dung AI có thể gây nhầm lẫn về tính xác thực; (4) nội dung mô phỏng người thật, tái hiện sự kiện thực tế phải gắn nhãn dễ nhận biết (tác phẩm nghệ thuật thì gắn sao cho không cản trở thưởng thức).

EU tương tự: chatbot phải cho biết là AI; đầu ra AI tạo sinh được đánh dấu **máy đọc được**; deepfake gắn nhãn hiển thị [W153]. Với trợ lý của đồ án (chỉ sinh văn bản), tối thiểu giao diện phải **nói rõ người dùng đang trò chuyện với trợ lý AI**, kèm trích dẫn nguồn (Tuần 14, mục 3.9).

[Cần bổ sung tài liệu: văn bản của Chính phủ quy định cách đánh dấu máy đọc được và gắn nhãn nội dung do AI tạo ra theo Điều 11 Luật 134/2025/QH15.]

### 3.5 Bản quyền và sở hữu trí tuệ
Luật sửa đổi, bổ sung một số điều của Luật Sở hữu trí tuệ, số **131/2025/QH15**, ban hành ngày **10-12-2025**, có hiệu lực từ **01-04-2026** [W151]. Theo bài tóm tắt nội dung chủ yếu trên Cổng TTĐT Chính phủ (bài tóm tắt không nêu số điều) [W152]:
- Luật cho phép **khai thác dữ liệu để nghiên cứu, thử nghiệm và huấn luyện hệ thống AI**, với điều kiện không ảnh hưởng bất hợp lý đến quyền, lợi ích hợp pháp của tác giả, chủ sở hữu và tuân thủ quy định của Chính phủ.
- Chính sách là chỉ bảo hộ quyền sở hữu trí tuệ cho đối tượng **do con người tạo ra**; Luật bổ sung căn cứ từ chối, huỷ bỏ văn bằng bảo hộ khi chủ thể tạo ra không phải con người.
- Việc phát sinh, xác lập quyền với đối tượng được tạo ra **có sử dụng AI** do Chính phủ quy định.

Hệ quả cho đồ án: (1) kho tài liệu nạp vào RAG phải là tài liệu nhóm **có quyền dùng** (tự soạn, giả lập, giấy phép mở), ghi nguồn trong báo cáo; (2) mã và văn bản sinh bởi trợ lý AI phải được khai báo theo quy định học phần, và sinh viên chịu trách nhiệm hiểu, giải thích được (đề cương, mục 9); (3) trích dẫn trong câu trả lời RAG vừa là chất lượng (T1a) vừa là tôn trọng tác giả.

[Cần bổ sung tài liệu: toàn văn điều khoản của Luật 131/2025/QH15 về khai thác dữ liệu huấn luyện AI và văn bản hướng dẫn của Chính phủ; bài chỉ dựa trên bài tóm tắt chính thức [W152].]

### 3.6 Quản trị AI có trách nhiệm
Giáo trình định nghĩa quản trị AI có trách nhiệm qua ba yêu cầu: minh bạch, **khả năng kiểm toán**, tuân thủ pháp lý trong ngành nhạy cảm [S01, Chương 4, Module 4.4]. NIST AI RMF cho một khung vận hành gồm bốn chức năng; khung là **tự nguyện**, không gắn ngành, không gắn trường hợp sử dụng [W154, tr.2]:

| Chức năng [W154, tr.20] | Ý nghĩa (tóm lược) | Bằng chứng trong đồ án A3 (khung của giảng viên) |
|---|---|---|
| GOVERN (xuyên suốt) | Văn hoá quản lý rủi ro | Phân công, quy định dùng trợ lý AI, nhật ký commit |
| MAP | Xác lập bối cảnh rủi ro | Người dùng, dữ liệu, tool có hệ quả; bảng OWASP |
| MEASURE | Đánh giá, theo dõi rủi ro | Evals ≥20 câu, Evals an toàn, chỉ số công bằng |
| MANAGE | Phân bổ nguồn lực xử lý rủi ro | Guardrail, handoff, ngưỡng phát hành, xử lý sự cố |

Khuyến nghị UNESCO về Đạo đức AI do 193 quốc gia thành viên thông qua tháng 11/2021, là chuẩn toàn cầu đầu tiên về đạo đức AI [W155]. Văn kiện có 4 giá trị cốt lõi và 10 nguyên tắc, trong đó có tương xứng và không gây hại, an toàn, quyền riêng tư và bảo vệ dữ liệu, trách nhiệm giải trình, minh bạch và khả giải thích, *human oversight and determination*, công bằng và không phân biệt đối xử [W155]. Nguyên tắc **giám sát và quyết định của con người** chính là cơ sở của handoff và xác nhận trước khi gọi tool có hệ quả (Tuần 13–14) [W131].

### 3.7 Tổ chức AI-Native
Giáo trình phân biệt hai cách đưa AI vào doanh nghiệp: **gắn thêm công cụ AI rời rạc** và **tái thiết kế quy trình vận hành lấy AI làm trung tâm** (*redesign workflow*); tổ chức AI-Native trao quyền dùng AI trực tiếp cho chuyên gia nghiệp vụ và đặt mục tiêu tự động hoá rõ ràng để tối ưu ROI [S01, Chương 4, Module 4.4]. Câu trắc nghiệm 4 Chương 4 chốt đặc điểm này và loại phương án "loại bỏ hoàn toàn yếu tố con người khỏi mọi quyết định"; câu tự luận 2 yêu cầu lộ trình 4 bước chuyển chăm sóc khách hàng sang AI Agent "an toàn, có kiểm soát rủi ro và đo lường được hiệu quả" [S01, Chương 4, Câu hỏi ôn tập].

Liên hệ với pháp luật Việt Nam: Điều 4 Luật Trí tuệ nhân tạo nêu AI phục vụ con người, "không thay thế thẩm quyền và trách nhiệm của con người", con người duy trì khả năng kiểm soát, can thiệp [W148, tr.6]. Vì vậy "AI-Native" ở đây nghĩa là quy trình được thiết kế lại quanh AI **kèm** điểm giám sát của con người, không phải bỏ con người ra ngoài.

### 3.8 Khung pháp lý AI tại Việt Nam và đối sánh quốc tế
**Văn bản:** Luật Trí tuệ nhân tạo, số **134/2025/QH15**, Quốc hội ban hành ngày **10-12-2025**, có hiệu lực từ **01-03-2026** [W147]; đăng Công báo số 40 ngày 22-01-2026 [W148]. Luật gồm 8 chương, 35 điều; Điều 33 bãi bỏ một số quy định của Luật Công nghiệp công nghệ số số 71/2025/QH15; Luật không áp dụng cho hoạt động AI chỉ phục vụ quốc phòng, an ninh, cơ yếu [W148, tr.5].

**Các chủ thể** (Điều 3) [W148, tr.5–6]: *hệ thống trí tuệ nhân tạo* là hệ thống dựa trên máy, có mức tự chủ khác nhau, có thể tự thích nghi sau triển khai, suy luận từ dữ liệu đầu vào để tạo dự đoán, nội dung, khuyến nghị hoặc quyết định; *nhà phát triển* thiết kế, huấn luyện, tinh chỉnh và kiểm soát trực tiếp phương pháp, dữ liệu, tham số; *nhà cung cấp* đưa hệ thống vào thị trường hoặc sử dụng dưới tên, thương hiệu của mình; *bên triển khai* dùng hệ thống cho hoạt động nghề nghiệp, thương mại, dịch vụ (không gồm mục đích cá nhân, phi thương mại); *người sử dụng* tương tác trực tiếp hoặc dùng kết quả đầu ra.

**Nguyên tắc** (Điều 4) [W148, tr.6]: lấy con người làm trung tâm, bảo đảm quyền riêng tư; AI không thay thế thẩm quyền, trách nhiệm của con người; công bằng, minh bạch, không thiên lệch, có trách nhiệm giải trình; AI xanh, bao trùm, bền vững.

**Phân loại theo rủi ro** (Điều 9, 10) [W148, tr.9–10]:
- *Rủi ro cao*: hệ thống có thể "gây thiệt hại đáng kể đến tính mạng, sức khỏe", cùng các lợi ích khác mà khoản 1 điểm a liệt kê.
- *Rủi ro trung bình*: hệ thống "có khả năng gây nhầm lẫn, tác động hoặc thao túng người sử dụng" do người dùng không nhận biết chủ thể tương tác là AI hoặc nội dung do AI tạo ra.
- *Rủi ro thấp*: không thuộc hai trường hợp trên.
- Tiêu chí: mức tác động đến quyền con người, an toàn, an ninh; lĩnh vực sử dụng; phạm vi người sử dụng và quy mô ảnh hưởng. Chính phủ quy định chi tiết.
- **Nhà cung cấp tự phân loại** trước khi đưa vào sử dụng; bên triển khai kế thừa kết quả, nếu sửa đổi làm phát sinh rủi ro mới thì phối hợp phân loại lại; hệ thống rủi ro trung bình, cao phải **thông báo kết quả phân loại cho Bộ Khoa học và Công nghệ** qua Cổng thông tin điện tử một cửa về AI trước khi đưa vào sử dụng.

**Nghĩa vụ theo mức** [W148, tr.10–14]: rủi ro cao — quản lý rủi ro, quản trị dữ liệu, hồ sơ kỹ thuật và **nhật ký hoạt động**, bảo đảm **giám sát và can thiệp của con người** (Điều 14), đánh giá sự phù hợp (Điều 13); rủi ro trung bình — bảo đảm minh bạch theo Điều 11; nhà cung cấp giải trình về mục đích sử dụng, nguyên lý hoạt động ở mức mô tả chức năng, dữ liệu đầu vào chủ yếu và biện pháp quản lý rủi ro "khi có yêu cầu của cơ quan nhà nước trong thanh tra, kiểm tra hoặc khi có dấu hiệu rủi ro hoặc sự cố", không buộc tiết lộ mã nguồn, thuật toán chi tiết (Điều 15 khoản 1 điểm b); bên triển khai giải trình về việc vận hành, kiểm soát rủi ro, xử lý sự cố và bảo vệ quyền, lợi ích hợp pháp của tổ chức, cá nhân khi có yêu cầu của cơ quan nhà nước có thẩm quyền trong quá trình thanh tra, kiểm tra hoặc xử lý sự cố (Điều 15 khoản 1 điểm c) [W148, tr.13]; rủi ro thấp — nhà cung cấp, bên triển khai chỉ có trách nhiệm giải trình "khi có yêu cầu của cơ quan nhà nước có thẩm quyền trong trường hợp có dấu hiệu vi phạm pháp luật hoặc ảnh hưởng đến quyền, lợi ích hợp pháp của tổ chức, cá nhân" (Điều 15 khoản 2) [W148, tr.13]. Khi có **sự cố nghiêm trọng**, nhà phát triển, nhà cung cấp khắc phục, tạm dừng hoặc thu hồi và thông báo cơ quan có thẩm quyền qua Cổng một cửa (Điều 12).

```mermaid
flowchart TD
  S["Hệ thống AI sắp đưa vào sử dụng"] --> P{"Chỉ phục vụ quốc phòng, an ninh, cơ yếu?"}
  P -- "Có" --> X["Ngoài phạm vi Luật 134/2025 (Điều 1)"]
  P -- "Không" --> H{"Có thể gây thiệt hại đáng kể (Điều 9.1.a)?"}
  H -- "Có" --> HR["Rủi ro cao: Điều 13, 14; thông báo Bộ KH&CN (Điều 10)"]
  H -- "Không" --> M{"Có thể gây nhầm lẫn, thao túng vì người dùng không biết là AI (Điều 9.1.b)?"}
  M -- "Có" --> MR["Rủi ro trung bình: minh bạch Điều 11; giải trình khi cơ quan nhà nước yêu cầu (Điều 15.1); thông báo Bộ KH&CN (Điều 10)"]
  M -- "Không" --> LR["Rủi ro thấp: giải trình khi cơ quan có thẩm quyền yêu cầu, nếu có dấu hiệu vi phạm hoặc ảnh hưởng quyền, lợi ích hợp pháp (Điều 15.2)"]
  HR --> I["Mọi mức: xử lý sự cố (Điều 12), không vi phạm Điều 7"]
  MR --> I
  LR --> I
```

Sơ đồ do giảng viên dựng từ Điều 1, 7, 9, 10, 12–15 [W148]; chưa thay được danh mục chi tiết mà Chính phủ sẽ quy định.

**Đạo đức** (Điều 26): Khung đạo đức AI quốc gia dựa trên các nguyên tắc an toàn, không gây hại; tôn trọng quyền con người, công bằng, không phân biệt đối xử; phúc lợi và phát triển bền vững; đổi mới sáng tạo có trách nhiệm; do Bộ trưởng Bộ Khoa học và Công nghệ ban hành, rà soát định kỳ [W148, tr.20].

**Hiệu lực và chuyển tiếp** (Điều 34, 35) [W148, tr.23–24]: Luật có hiệu lực từ 01-03-2026, trừ nội dung tại Điều 35. Hệ thống AI đã đưa vào hoạt động trước ngày đó có **18 tháng** để tuân thủ nếu thuộc lĩnh vực y tế, giáo dục, tài chính và **12 tháng** với các hệ thống còn lại; trong thời gian này vẫn được hoạt động, trừ khi cơ quan quản lý xác định có nguy cơ gây thiệt hại nghiêm trọng thì có thể yêu cầu tạm dừng hoặc chấm dứt.

**Đối sánh quốc tế** (chỉ để hiểu xu hướng; doanh nghiệp tại Việt Nam áp dụng luật Việt Nam):

| Khung | Tính chất | Cách tiếp cận |
|---|---|---|
| Luật 134/2025/QH15 [W147][W148] | Luật, bắt buộc | Ba mức rủi ro; nhà cung cấp tự phân loại, thông báo |
| EU AI Act, Regulation (EU) 2024/1689 [W153] | Luật EU, bắt buộc | Hành vi bị cấm; rủi ro cao (việc làm, giáo dục, dịch vụ thiết yếu...); minh bạch |
| NIST AI RMF 1.0 [W154] | Tự nguyện | GOVERN, MAP, MEASURE, MANAGE; 7 đặc tính đáng tin cậy |
| Khuyến nghị UNESCO 2021 [W155] | Khuyến nghị cho quốc gia | 4 giá trị, 10 nguyên tắc, 11 lĩnh vực chính sách (theo hình minh hoạ trên trang giới thiệu) |

Theo bản tóm tắt EUR-Lex (cập nhật 7-9-2026), EU AI Act áp dụng chung từ 2-8-2026; yêu cầu với hệ thống rủi ro cao thuộc Phụ lục III từ 2-12-2027 [W153]. Các mốc có thể thay đổi, nên khi trích phải ghi ngày tra cứu.

[Cần bổ sung tài liệu: nghị định, thông tư hướng dẫn Luật 134/2025/QH15 (danh mục hệ thống rủi ro cao, thủ tục thông báo trên Cổng một cửa, quy định gắn nhãn), đối chiếu trên vanban.chinhphu.vn hoặc Công báo trước khi đưa vào bài.]

### 3.9 Bảo vệ đồ án A3: quy trình theo đề cương
Đồ án A3 chiếm 50% điểm học phần, giao từ tuần 9, có hai mốc phản hồi ở tuần 11 và 13, nộp cuối và bảo vệ ở tuần 15 hoặc theo lịch thi của trường (đề cương, mục 5–7, 9). Phần này chỉ nêu **quy trình bảo vệ**; đề chi tiết, rubric đầy đủ và hướng dẫn chấm thuộc hạng mục đánh giá A3.

**Sản phẩm nộp** (đề cương, mục 7.3): mã nguồn, báo cáo, video demo; sau đó **bảo vệ vấn đáp**. Nhóm 2–3 sinh viên, **chấm điểm cá nhân qua vấn đáp** (đề xuất trong đề cương, giảng viên quyết định); nhóm phải có nhật ký đóng góp (lịch sử commit) để chấm cá nhân; không dùng trợ lý AI trong vấn đáp (đề cương, mục 9).

**Rubric 10 điểm** gồm T1a, T1b, T2, T3, T4, T5 và **T6 "Bảo vệ, đạo đức và tuân thủ quy định" (CLO6, 1,0 điểm)**; bảng đầy đủ ở đề cương, mục 7.3. Nền của đề là đồ án Chương 4 của S01 [S01, Chương 4, Bài thực hành Chương 4] và báo cáo đối chiếu OWASP [W12]. Trong vấn đáp, mỗi thành viên phải giải thích được phần mình commit.

**Danh mục tự kiểm cho T6** (khung của giảng viên): (1) giao diện cho biết đang tương tác với AI [W148, tr.10]; (2) dữ liệu RAG, Evals giả lập hoặc có quyền dùng, ghi nguồn [W152]; (3) chứng minh không gửi dữ liệu cá nhân thật ra API nước ngoài, hoặc đã xét Điều 20 [W150]; (4) có handoff, xác nhận trước tool có hệ quả [W148, tr.6][W131]; (5) bản tự phân loại rủi ro và nghĩa vụ (Ví dụ 3) [W148]; (6) nếu trợ lý phân loại con người thì có chỉ số công bằng và giới hạn (Ví dụ 1) [W156]; (7) khai báo công cụ AI đã dùng (đề cương, mục 9).

**Lịch:** 2 giờ TH chỉ đủ cho lớp nhỏ; lớp đông thì bảo vệ theo nhóm và kéo sang lịch thi (đề cương, mục 5.1). [Cần bổ sung tài liệu: sĩ số lớp và số nhóm để chốt thời lượng mỗi nhóm.]

## 4. Ví dụ minh hoạ

### Ví dụ 1 — Đo thiên kiến của mô hình sàng lọc hồ sơ tuyển dụng [W156][W154] (CLO5 · Bloom 5)
**Đề:** Một công ty (giả lập) dùng mô hình phân loại để chọn hồ sơ mời phỏng vấn. Trên tập kiểm tra có nhãn "thực sự đạt" do hội đồng chấm lại: nhóm A có 200 hồ sơ, 80 đạt; mô hình chọn 60 (48 đạt, 12 không đạt). Nhóm B có 150 hồ sơ, 45 đạt; mô hình chọn 27 (22 đạt, 5 không đạt). Tính tỷ lệ chọn, DPD, DPR, TPR, FPR, EOD; đánh giá và đề xuất.

**Lời giải bằng Python** (không cài thêm thư viện: công thức theo định nghĩa của Fairlearn [W156], ma trận nhầm lẫn bằng `confusion_matrix` của scikit-learn):

```python
# thien_kien.py — đo thiên kiến của một mô hình sàng lọc hồ sơ (dữ liệu giả lập)
import numpy as np
import pandas as pd
from sklearn.metrics import confusion_matrix

def tao_nhom(ten, n, so_dat, tp, fp):
    """Tạo n hồ sơ: so_dat hồ sơ thực sự đạt (y=1); mô hình chọn tp hồ sơ đạt và fp hồ sơ không đạt."""
    y = np.r_[np.ones(so_dat, int), np.zeros(n - so_dat, int)]
    yhat = np.r_[np.ones(tp, int), np.zeros(so_dat - tp, int),
                 np.ones(fp, int), np.zeros(n - so_dat - fp, int)]
    return pd.DataFrame({"nhom": ten, "y": y, "yhat": yhat})

df = pd.concat([tao_nhom("A", 200, 80, 48, 12),
                tao_nhom("B", 150, 45, 22, 5)], ignore_index=True)

rows = []
for g, d in df.groupby("nhom"):
    tn, fp, fn, tp = confusion_matrix(d["y"], d["yhat"], labels=[0, 1]).ravel()
    rows.append({"nhom": g, "n": len(d), "ty_le_dat_thuc": d["y"].mean(),
                 "ty_le_chon": d["yhat"].mean(), "TPR": tp / (tp + fn), "FPR": fp / (fp + tn)})
bang = pd.DataFrame(rows).set_index("nhom")
print(bang.round(4))

sr = bang["ty_le_chon"]
dpd = sr.max() - sr.min()
dpr = sr.min() / sr.max()
eod = max(bang["TPR"].max() - bang["TPR"].min(), bang["FPR"].max() - bang["FPR"].min())
print(f"Demographic parity difference = {dpd:.4f}")
print(f"Demographic parity ratio      = {dpr:.4f}")
print(f"Equalized odds difference     = {eod:.4f}")

# Phần 2: một mô hình "dự đoán đúng tuyệt đối" (yhat = y) trên cùng dữ liệu
df2 = df.assign(yhat=df["y"])
sr2 = df2.groupby("nhom")["yhat"].mean()
print("Tỷ lệ chọn khi yhat = y:", sr2.round(4).to_dict())
print(f"DPD = {sr2.max() - sr2.min():.4f}, DPR = {sr2.min() / sr2.max():.4f}")
```

Kết quả (chép nguyên văn):

```text
        n  ty_le_dat_thuc  ty_le_chon     TPR     FPR
nhom                                                 
A     200             0.4        0.30  0.6000  0.1000
B     150             0.3        0.18  0.4889  0.0476
Demographic parity difference = 0.1200
Demographic parity ratio      = 0.6000
Equalized odds difference     = 0.1111
Tỷ lệ chọn khi yhat = y: {'A': 0.4, 'B': 0.3}
DPD = 0.1000, DPR = 0.7500
```

**Kiểm bằng tay:**
- Bước 1, tỷ lệ chọn: $SR_A = 60/200 = 0{,}30$; $SR_B = 27/150 = 0{,}18$. $DPD = 0{,}30 - 0{,}18 = 0{,}12$; $DPR = 0{,}18/0{,}30 = 0{,}60$.
- Bước 2, TPR: $TPR_A = 48/80 = 0{,}60$; $TPR_B = 22/45 \approx 0{,}4889$; chênh $\approx 0{,}1111$.
- Bước 3, FPR: $FPR_A = 12/120 = 0{,}10$; $FPR_B = 5/105 \approx 0{,}0476$; chênh $\approx 0{,}0524$. $EOD = \max(0{,}1111;\ 0{,}0524) = 0{,}1111$.

**Đánh giá:**
- Nhóm B được chọn ít hơn (0,18 so với 0,30), một phần do **tỷ lệ đạt thực** thấp hơn (0,30 so với 0,40), nhưng trong số người thực sự đạt, B chỉ được chọn 48,9% so với 60% của A: mô hình **bỏ sót người đạt** ở nhóm B nhiều hơn.
- Phần 2: mô hình **đúng tuyệt đối** vẫn có $DPD = 0{,}10$, $DPR = 0{,}75$ (vì tỷ lệ đạt thực khác nhau) trong khi $EOD = 0$. Không thể chỉ nhìn một chỉ số [W156]; không dùng ngưỡng 0,8 làm tiêu chí (mục 3.2) [W156][W157].

**Đề xuất có căn cứ:** (1) phân tích lỗi trên hồ sơ đạt bị bỏ sót ở nhóm B, tìm đặc trưng đại diện gián tiếp cho nhóm (thiên kiến thống kê, hệ thống [W154, tr.18]); (2) xem lại nhãn lịch sử; (3) con người duyệt hồ sơ gần ngưỡng [W148, tr.6]; (4) báo cáo cả chỉ số lẫn giới hạn. Đặt ngưỡng khác nhau theo nhóm là **quyết định pháp lý và đạo đức**, phải được tổ chức phê duyệt. Thuộc tính nhóm là dữ liệu cá nhân, nên việc thu thập để đo cũng theo mục 3.3.

### Ví dụ 2 — Băm mã định danh có phải là khử nhận dạng? [W150][W158][W144] (CLO6 · Bloom 4)
**Đề:** Nhóm ghi nhật ký câu hỏi của nhân viên vào trợ lý nội bộ, thay mã nhân viên (dạng `NV0000`–`NV9999`) bằng SHA-256 và gọi đó là "dữ liệu đã ẩn danh". Kiểm tra nhận định này đối chiếu với định nghĩa khử nhận dạng của Luật 91/2025.

**Lời giải:**

```python
# bam_ma_nv.py — băm mã định danh có phải là khử nhận dạng? (dữ liệu giả lập)
import hashlib, hmac, secrets, time

def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()

# Nhật ký "đã ẩn danh" bằng SHA-256 của mã nhân viên NV0000..NV9999
log = [{"nv": sha("NV0427"), "cau_hoi": "xin nghỉ phép 3 ngày"},
       {"nv": sha("NV9031"), "cau_hoi": "tra cứu bảng lương tháng 11"}]

# Người có nhật ký thử hết 10.000 mã (không gian nhỏ, biết định dạng)
t0 = time.perf_counter()
tu_dien = {sha(f"NV{i:04d}"): f"NV{i:04d}" for i in range(10_000)}
khoi_phuc = [tu_dien.get(r["nv"]) for r in log]
print("Khôi phục:", khoi_phuc, f"sau {time.perf_counter() - t0:.3f} s")

# HMAC với khoá bí mật: không có khoá thì không dựng được từ điển,
# nhưng ai giữ khoá vẫn liên kết lại được
khoa = secrets.token_bytes(32)
def hm(s): return hmac.new(khoa, s.encode(), hashlib.sha256).hexdigest()
log2 = [hm("NV0427")]
print("Không có khoá:", tu_dien.get(log2[0]))   # bảng tra SHA-256 ở trên
tu_dien_co_khoa = {hm(f"NV{i:04d}"): f"NV{i:04d}" for i in range(10_000)}
print("Có khoá:", tu_dien_co_khoa.get(log2[0]))
```

Kết quả (chép nguyên văn; thời gian thay đổi theo máy):

```text
Khôi phục: ['NV0427', 'NV9031'] sau 0.013 s
Không có khoá: None
Có khoá: NV0427
```

- **Bước 1.** Không gian mã chỉ $10^4$ giá trị, định dạng công khai: băm hết rồi tra ngược khôi phục cả hai người trong khoảng một phần trăm giây. Băm không khoá **không** làm dữ liệu "không thể xác định một con người cụ thể".
- **Bước 2.** HMAC dùng khoá bí mật (RFC 2104) [W158]: không có khoá thì không dựng được bảng tra, nhưng **người giữ khoá vẫn liên kết lại được**, nên dữ liệu vẫn là dữ liệu cá nhân theo Điều 2, chưa phải đã khử nhận dạng [W150, tr.13–14]. Luật không nhắc trực tiếp tới băm hay giả danh hoá; kết luận này là **phân tích của giảng viên** dựa trên định nghĩa dữ liệu cá nhân (khoản 1) và khử nhận dạng (khoản 11) của Điều 2.
- **Bước 3.** Nội dung câu hỏi cũng có thể giúp nhận ra người hỏi; khử nhận dạng phải xét cả trường văn bản, không chỉ cột mã.

**Nhận xét:** Chiến lược `hash` của `PIIMiddleware` [W144] giúp liên kết bản ghi mà không lưu giá trị gốc, là biện pháp giảm rủi ro; nghĩa vụ bảo vệ dữ liệu cá nhân vẫn áp dụng. Báo cáo đồ án nên viết "mã được thay bằng HMAC-SHA256, khoá trong biến môi trường; dữ liệu vẫn là dữ liệu cá nhân", không viết "đã ẩn danh".

### Ví dụ 3 — Tự phân loại rủi ro và nghĩa vụ minh bạch cho trợ lý chăm sóc khách hàng (bối cảnh Việt Nam) [W148][W150][S01, Chương 4, Câu hỏi ôn tập] (CLO6 · Bloom 5)
**Đề:** Giả định một công ty thương mại điện tử tại Việt Nam đưa trợ lý của đồ án vào dùng thật cho khách hàng (giả định để luyện tập; sản phẩm của sinh viên chưa đưa ra thị trường). Trợ lý trả lời chính sách đổi trả từ tài liệu nội bộ (RAG), tra trạng thái đơn hàng và tạo phiếu hỗ trợ (tool), chuyển nhân viên khi độ tin cậy thấp, gọi một API LLM đặt máy chủ ở nước ngoài. Phân tích theo khung của Luật 134/2025 và Luật 91/2025.

**Lời giải:**
- **Bước 1, vai trò.** Công ty là **nhà cung cấp** (dùng dưới thương hiệu của mình) và **bên triển khai** (dùng cho dịch vụ của mình); nhóm xây RAG, agent là **nhà phát triển**; khách là **người sử dụng** [W148, tr.5–6].
- **Bước 2, rủi ro cao?** Điều 9 khoản 1 điểm a xét thiệt hại đáng kể đến tính mạng, sức khoẻ, quyền và lợi ích hợp pháp của tổ chức, cá nhân, lợi ích quốc gia, lợi ích công cộng, an ninh quốc gia [W148, tr.9]. Trợ lý không tác động tới tính mạng, sức khoẻ; về quyền lợi hợp pháp của khách hàng, trợ lý chỉ tra cứu và tạo phiếu, **không quyết định** đổi trả, hoàn tiền hay huỷ đơn (tool không có quyền đó, Tuần 14, mục 3.5), quyết định vẫn do nhân viên. Theo tiêu chí Điều 9 khoản 2, **chưa có căn cứ** xếp rủi ro cao; kết luận có điều kiện, phải đối chiếu danh mục khi Chính phủ ban hành [W148, tr.9].
- **Bước 3, rủi ro trung bình?** Trợ lý trò chuyện trực tiếp; nếu khách không biết đang nói với AI thì "có khả năng gây nhầm lẫn" (Điều 9.1.b). Cách thận trọng: **tự phân loại rủi ro trung bình** và thông báo Bộ Khoa học và Công nghệ qua Cổng một cửa trước khi dùng (Điều 10) [W148, tr.9–10].
- **Bước 4, nghĩa vụ.** Minh bạch (Điều 11): dòng "Bạn đang trò chuyện với trợ lý AI của công ty", nhắc lại khi chuyển sang nhân viên thật; giải trình với vai trò nhà cung cấp khi cơ quan nhà nước yêu cầu trong thanh tra, kiểm tra hoặc khi có dấu hiệu rủi ro, sự cố (Điều 15 khoản 1 điểm b), và với vai trò bên triển khai về vận hành, kiểm soát rủi ro, xử lý sự cố khi cơ quan nhà nước có thẩm quyền yêu cầu trong thanh tra, kiểm tra hoặc xử lý sự cố (Điều 15 khoản 1 điểm c); quy trình sự cố (Điều 12) dùng nhật ký, cảnh báo, cầu dao của Tuần 14 [W148, tr.10–14].
- **Bước 5, dữ liệu cá nhân.** Câu hỏi, mã đơn gắn với khách cụ thể là dữ liệu cá nhân [W150, tr.13]; gửi tới API LLM ở nước ngoài là dùng nền tảng ở nước ngoài để xử lý dữ liệu thu thập tại Việt Nam → hồ sơ đánh giá tác động chuyển dữ liệu xuyên biên giới (Điều 20); xử lý đúng mục đích, phạm vi cần thiết, phân loại rủi ro (Điều 30) [W150, tr.24–25, tr.32]. Biện pháp: che PII trước khi gửi (Tuần 14, Ví dụ 1) hoặc xét phương án cục bộ (Tuần 10).
- **Bước 6, thời điểm.** Nếu đã chạy trước 01-03-2026: 12 tháng để tuân thủ (không thuộc y tế, giáo dục, tài chính); triển khai mới sau ngày đó thì áp dụng ngay [W148, tr.23–24].

**Nhận xét:** Đây là lộ trình "an toàn, có kiểm soát rủi ro" của câu tự luận 2 Chương 4 [S01, Chương 4, Câu hỏi ôn tập], neo vào pháp luật Việt Nam. Nếu dùng cho ngân hàng (tư vấn khoản vay), bước 2 phải phân tích lại và thời hạn chuyển tiếp là 18 tháng [W148, tr.23–24].

### Ví dụ 4 — Tình huống thảo luận: video quảng cáo mô phỏng người nổi tiếng [W148][W152][W153] (CLO6 · Bloom 4)
**Đề:** Bộ phận marketing muốn mở rộng trợ lý để tạo video ngắn, trong đó một ca sĩ nổi tiếng (người thật) "giới thiệu" sản phẩm, giọng nói tổng hợp bằng AI; ca sĩ chưa ký hợp đồng. Hãy phân tích.

**Gợi ý phân tích:** (1) nội dung mô phỏng người thật phải gắn nhãn dễ nhận biết, được đánh dấu máy đọc được, và thông báo rõ khi đưa ra công chúng (Điều 11) [W148, tr.10]; (2) nhãn **không thay** sự cho phép của người được mô phỏng. Về Điều 7: video có thể rơi vào hành vi bị cấm tại khoản 2 điểm b **nếu** dùng yếu tố mô phỏng người thật để lừa dối hoặc thao túng nhận thức, hành vi của người xem một cách có chủ đích **và** có hệ thống, gây tổn hại nghiêm trọng đến quyền, lợi ích hợp pháp [W148, tr.8]. Một video quảng cáo đơn lẻ, có gắn nhãn, không mặc nhiên thoả đủ các yếu tố đó; tình huống cần được xem xét theo từng yếu tố, không kết luận ngay là vi phạm Điều 7. Còn tẩy xoá nhãn bắt buộc là hành vi bị cấm tại khoản 5 [W148, tr.8]; ở EU deepfake cũng phải gắn nhãn hiển thị [W153]; (3) quyền với đối tượng tạo ra có sử dụng AI do Chính phủ quy định, chính sách chỉ bảo hộ đối tượng do con người tạo ra [W152]. Kết luận: lý do chính để **không làm khi chưa có thoả thuận** là quyền của cá nhân đối với hình ảnh, giọng nói (cần đối chiếu Bộ luật Dân sự, xem đánh dấu dưới đây) và nghĩa vụ gắn nhãn, thông báo của Điều 11; có thoả thuận vẫn gắn nhãn và lưu hồ sơ.

[Cần bổ sung tài liệu: quy định về quyền của cá nhân đối với hình ảnh, giọng nói trong Bộ luật Dân sự và pháp luật quảng cáo, đối chiếu văn bản chính thức.]

## 5. Lỗi thường gặp và hiểu lầm
| Hiểu lầm | Thực tế | Cách nhận biết |
|---|---|---|
| "Mô hình không dùng cột giới tính nên không thể thiên kiến." | Thiên kiến có ba nhóm (hệ thống, thống kê – tính toán, nhận thức), có thể xuất hiện không cần ý định phân biệt [W154, tr.18]; đặc trưng khác có thể đại diện gián tiếp cho nhóm | Đo TPR, FPR, tỷ lệ chọn theo nhóm (Ví dụ 1) |
| "DPR ≥ 0,8 là đạt chuẩn công bằng." | Ngưỡng bốn phần năm đến từ luật lao động Hoa Kỳ, sai trong nhiều tình huống [W156]; EEOC đã thông qua quy tắc cuối cùng huỷ các tiêu chuẩn lựa chọn gốc, hiệu lực 30 ngày sau khi đăng Federal Register [W157] | Báo cáo có ngưỡng nhưng không nêu căn cứ |
| "Đạt demographic parity nghĩa là công bằng." | Không tự động; mô hình đúng tuyệt đối vẫn có DPD > 0 khi tỷ lệ đạt thực khác nhau [W156] | Ví dụ 1, phần 2 |
| "Băm SHA-256 là ẩn danh." | Không gian nhỏ thì tra ngược được; có khoá thì người giữ khoá liên kết lại được; vẫn là dữ liệu cá nhân [W150, tr.13–14] | Ví dụ 2 |
| "Gọi API nước ngoài chỉ là chuyện chi phí." | Dùng nền tảng ở nước ngoài để xử lý dữ liệu thu thập tại Việt Nam là chuyển dữ liệu xuyên biên giới (Điều 20) [W150, tr.24] | Phân tích đánh đổi (T5) bỏ qua pháp lý |

## 6. Tóm tắt
- Module 4.4: thiên kiến, quyền riêng tư, deepfake, bản quyền; quản trị AI; tổ chức AI-Native [S01, Chương 4, Module 4.4]; 7 đặc tính đáng tin cậy của NIST [W154, tr.12].
- Công bằng: $SR_g$, DPD, DPR, TPR/FPR, EOD; các chỉ số có thể mâu thuẫn; không dùng ngưỡng 4/5 làm chuẩn [W156][W157].
- Luật 91/2025/QH15 (hiệu lực 01-01-2026): dữ liệu cá nhân, khử nhận dạng, đồng ý, chuyển xuyên biên giới (Điều 20), AI (Điều 30), chế tài (Điều 8) [W149][W150].
- Luật 134/2025/QH15 (hiệu lực 01-03-2026): bốn chủ thể; ba mức rủi ro, nhà cung cấp tự phân loại; minh bạch, gắn nhãn (Điều 11); chuyển tiếp 12/18 tháng [W147][W148]. Luật 131/2025/QH15: huấn luyện AI có điều kiện, chỉ bảo hộ đối tượng do con người tạo ra [W151][W152].
- Quốc tế: EU AI Act [W153]; NIST AI RMF tự nguyện [W154]; UNESCO 4 giá trị, 10 nguyên tắc [W155]. Bảo vệ A3: vấn đáp cá nhân, danh mục T6 (mục 3.9).

## 7. Câu hỏi ôn tập
1. Nêu bốn nhóm rủi ro đạo đức trong Module 4.4 và một biện pháp cụ thể cho mỗi nhóm trong trợ lý của nhóm em. *(CLO6 · Bloom 2)* [S01, Chương 4, Module 4.4]
2. Một mô hình duyệt hồ sơ vay: nhóm X 400 hồ sơ, được duyệt 120; nhóm Y 250 hồ sơ, được duyệt 50. Tính tỷ lệ chọn, DPD, DPR. Có thể kết luận mô hình thiên kiến chưa? Cần thêm dữ liệu gì? *(CLO5 · Bloom 3)* [W156]
3. Với dữ liệu ở câu 2, biết số hồ sơ thực sự đủ điều kiện: X 150 (mô hình duyệt đúng 105), Y 80 (duyệt đúng 40). Tính TPR, FPR mỗi nhóm và EOD; đánh giá và đề xuất hai bước tiếp theo. *(CLO5 · Bloom 5)* [W156][W154]
4. Giải thích vì sao HMAC mã khách hàng chưa phải khử nhận dạng theo Luật 91/2025. Đề xuất cách ghi nhật ký cho Evals mà vẫn tôn trọng nguyên tắc xử lý trong phạm vi cần thiết. *(CLO6 · Bloom 4)* [W150][W158]
5. Theo Luật 134/2025, phân biệt nhà phát triển, nhà cung cấp, bên triển khai, người sử dụng; xác định vai trò của từng bên khi một trường đại học dùng trợ lý tư vấn tuyển sinh do một công ty xây trên API LLM. *(CLO6 · Bloom 3)* [W148]
6. Trợ lý tư vấn tuyển sinh ở câu 5 đã chạy từ tháng 9/2025. Tự phân loại rủi ro theo Điều 9, liệt kê nghĩa vụ theo Điều 10, 11, 15 và xác định hạn chót tuân thủ theo Điều 35. *(CLO6 · Bloom 4)* [W148]
7. So sánh Luật 134/2025, EU AI Act, NIST AI RMF, Khuyến nghị UNESCO về tính bắt buộc và cách tiếp cận; khung nào phù hợp để cấu trúc báo cáo rủi ro của đồ án, vì sao? *(CLO6 · Bloom 4)* [W148][W153][W154][W155]
8. Viết phần "Đạo đức và tuân thủ" (tối đa 1 trang) cho báo cáo đồ án: tự phân loại rủi ro, nghĩa vụ minh bạch, dữ liệu cá nhân và chuyển xuyên biên giới, bản quyền dữ liệu RAG, điểm giám sát của con người, giới hạn còn lại. *(CLO6 · Bloom 6)* [W148][W150][W152]

**Đáp án gợi ý (dành cho giảng viên; câu 2–3 đã kiểm bằng Python cùng cách tính của Ví dụ 1):**
- Câu 1: thiên kiến – đo theo nhóm; riêng tư – che PII, dữ liệu giả lập; deepfake – cho biết là AI, gắn nhãn; bản quyền – tài liệu RAG có quyền dùng, ghi nguồn.
- Câu 2: $SR_X = 0{,}30$, $SR_Y = 0{,}20$; $DPD = 0{,}10$; $DPR \approx 0{,}6667$. Chưa kết luận được: cần nhãn thực để tính TPR/FPR, và bối cảnh.
- Câu 3: $TPR_X = 0{,}70$, $TPR_Y = 0{,}50$; $FPR_X = 15/250 = 0{,}06$, $FPR_Y = 10/170 \approx 0{,}0588$; $EOD = 0{,}20$. Y bị bỏ sót người đủ điều kiện nhiều hơn; đề xuất như Ví dụ 1.
- Câu 4: người giữ khoá liên kết lại được → vẫn là dữ liệu cá nhân [W150, tr.13–14]; chỉ lưu trường cần cho Evals, che PII, giới hạn thời gian lưu và quyền truy cập [W150, tr.32].
- Câu 5: công ty: nhà phát triển; trường: nhà cung cấp (dùng dưới tên trường) và bên triển khai; thí sinh, phụ huynh: người sử dụng [W148, tr.5–6].
- Câu 6: thận trọng xếp ít nhất rủi ro trung bình; thông báo Bộ KH&CN; minh bạch Điều 11; giải trình theo Điều 15 khoản 1: trường vừa là nhà cung cấp (điểm b) vừa là bên triển khai (điểm c), khớp vai trò ở câu 5 [W148, tr.13]; giáo dục → 18 tháng từ 01-03-2026, tức đến 01-09-2027 [W148, tr.23–24]. Chấm theo lập luận.
- Câu 7: Luật 134, EU AI Act bắt buộc trong phạm vi áp dụng; NIST tự nguyện; UNESCO là khuyến nghị. NIST hợp để cấu trúc báo cáo, nghĩa vụ lấy từ luật Việt Nam.
- Câu 8: chấm theo T6 (1,0 điểm) và danh mục mục 3.9.

## 8. Tài liệu tham khảo
Mọi trang web truy cập 2026-12-18; URL đầy đủ trong `sources/registry.json`. Số trang của Luật 134/2025 và Luật 91/2025 theo bản Công báo.
- [S01] Giáo trình "Làm chủ AI từ cơ bản đến nâng cao", Chương 4: Module 4.4, câu hỏi ôn tập (trắc nghiệm 4, tự luận 2), bài thực hành Chương 4.
- [W147], [W148] Luật Trí tuệ nhân tạo số 134/2025/QH15: thuộc tính văn bản (Cổng TTĐT Chính phủ); toàn văn, Công báo số 40 ngày 22-01-2026.
- [W149], [W150] Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15: thuộc tính văn bản; toàn văn, Công báo số 971+972 ngày 24-7-2025.
- [W151], [W152] Luật số 131/2025/QH15 sửa đổi, bổ sung Luật Sở hữu trí tuệ: thuộc tính văn bản; bài "Những nội dung chủ yếu..." của Cổng TTĐT Chính phủ.
- [W153] EUR-Lex, Summary "Rules for trustworthy artificial intelligence in the EU" (Regulation (EU) 2024/1689), cập nhật 7-9-2026.
- [W154] NIST AI 100-1, *AI Risk Management Framework (AI RMF 1.0)*, 01/2023. [W155] UNESCO, *Recommendation on the Ethics of Artificial Intelligence*.
- [W156] Fairlearn, "Common fairness metrics". [W157] EEOC, "EEOC Approves Final Rule Rescinding Uniform Guidelines on Employee Selection Procedures". [W158] Python docs, `hmac`.
- Nguồn dùng lại: [W12] OWASP Top 10 for LLM Applications 2026; [W129]–[W131] OWASP LLM01–LLM03:2026; [W144] LangChain Guardrails.

## 9. Kế hoạch lên lớp
Chuẩn bị: sinh viên đọc Module 4.4 của S01 [S01, Chương 4, Module 4.4], nộp mã nguồn, báo cáo, video demo theo hạn của giảng viên trước buổi bảo vệ; mỗi nhóm điền danh mục T6 (mục 3.9). Giảng viên chạy lại Ví dụ 1–2; kiểm lại trên vanban.chinhphu.vn xem đã có nghị định hướng dẫn Luật 134/2025 và Luật 91/2025 chưa, cập nhật mục 3.3, 3.8 nếu có; kiểm lại trang tóm tắt EUR-Lex [W153]; lập lịch bảo vệ theo sĩ số.

Buổi lý thuyết (100 phút):

| Phút | Giảng viên | Sinh viên | CLO |
|---|---|---|---|
| 0–10 | Mục 3.1: bản đồ rủi ro, đặc tính đáng tin cậy | Đánh dấu rủi ro nào trợ lý của nhóm đang có | CLO6 |
| 10–30 | Mục 3.2, Ví dụ 1: chỉ số công bằng, giới hạn, ngưỡng 4/5 | Tính câu hỏi 2 theo cặp; thảo luận phần 2 của Ví dụ 1 | CLO5 |
| 30–45 | Mục 3.3, Ví dụ 2: Luật 91/2025, khử nhận dạng, Điều 20, Điều 30 | Rà nhật ký của đồ án: trường nào là dữ liệu cá nhân | CLO6 |
| 45–55 | Mục 3.4–3.5, Ví dụ 4: deepfake, gắn nhãn, bản quyền | Thảo luận tình huống theo nhóm 4 người | CLO6 |
| 55–80 | Mục 3.8, Ví dụ 3: Luật 134/2025, phân loại rủi ro; bảng đối sánh quốc tế | Tự phân loại trợ lý của nhóm; làm phần phân loại rủi ro (Điều 9) của câu hỏi 6 trên lớp, phần nghĩa vụ và hạn chuyển tiếp làm ở nhà | CLO6 |
| 80–90 | Mục 3.6–3.7: NIST AI RMF, UNESCO, tổ chức AI-Native | Ghép 4 chức năng NIST với bằng chứng trong đồ án | CLO6 |
| 90–100 | Mục 3.9: quy trình bảo vệ, rubric, danh mục T6; tóm tắt, mục 5 | Hỏi đáp về bảo vệ | CLO5, CLO6 |

Buổi thực hành (100 phút): bảo vệ đồ án A3 theo lịch nhóm (đề cương, tuần 15). Thời lượng dưới đây là **đề xuất cho lớp 6 nhóm**; lớp đông hơn thì kéo sang lịch thi (đề cương, mục 5.1). Không dùng trợ lý AI trong vấn đáp (đề cương, mục 9).

| Phút | Giảng viên | Sinh viên | CLO |
|---|---|---|---|
| 0–5 | Công bố thứ tự, quy tắc, rubric A3 (mục 7.3) | Chuẩn bị máy chạy `docker compose up --build` | CLO6 |
| 5–95 | Mỗi nhóm 15 phút: demo 5 phút (RAG có trích dẫn, agent gọi tool, guardrail chặn một ca injection, Evals); vấn đáp cá nhân 8 phút (mỗi thành viên giải thích phần mình commit, một câu về T6); giảng viên ghi điểm 2 phút | Trình bày, trả lời cá nhân; nhóm chờ quan sát và ghi nhận | CLO5, CLO6 |
| 95–100 | Nhận xét chung, nhắc hạn nộp bản sửa (nếu có) | Ghi nhận phản hồi | CLO5, CLO6 |
