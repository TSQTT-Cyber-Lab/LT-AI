# A3 — Đánh giá cuối kỳ (50%) · hồ sơ đánh giá AI401

Hạng mục backlog: ASM-A3. Hình thức, trọng số, CLO và rubric lấy từ `course.json → assessments.A3`, `clo.json → assessments.A3`, đề cương mục 7.1–7.3, mục 9 và mục 10 (điểm xác nhận 2); quy trình bảo vệ theo bài giảng tuần 15, mục 3.9 và mục 9; mốc đồ án theo bài giảng tuần 9–13.

## Các tệp
| Tệp | Dành cho | Nội dung |
|---|---|---|
| `de-bai.md` | Sinh viên (công bố tuần 9) | Mục tiêu theo CLO, đề bài theo nhiệm vụ T1a…T6, tiêu chí chọn và 8 đề tài gợi ý, tổ chức nhóm, mốc và sản phẩm nộp, cấu trúc báo cáo, quy trình bảo vệ, cách tính điểm, quy định dùng AI và liêm chính, phiếu đăng ký |
| `rubric.md` | Sinh viên và giảng viên (công bố cùng đề) | Rubric phân tích 22 chỉ báo × 4 mức, hệ số cá nhân $k_i$, bảng quy đổi mức → điểm, phiếu chấm nhóm |
| `dap-an.md` | Giảng viên | Quy trình chấm, cách kiểm chứng từng chỉ báo, đáp án mẫu (chi phí và hoà vốn T5, TPR/FPR, chọn $\tau$, bảng OWASP, phân loại rủi ro), ví dụ tính điểm cá nhân, trường hợp đặc biệt |
| `phieu-van-dap.md` | Giảng viên (bảo mật) | Quy trình vấn đáp 8 phút/nhóm, 18 câu kỹ thuật theo CLO3–CLO6, 6 câu đạo đức và tuân thủ (T6.2), phiếu chấm vấn đáp |
| `ma-tran-clo.md` | Giảng viên, kiểm định | Ma trận tiêu chí × CLO × Bloom, đối chiếu phần trăm với đề cương 7.2, phân bố Bloom, chỉ báo × nguồn kiến thức, nguồn gốc và mức cải biên |
| `spec.json` | Máy đọc (`verify.py`) | 7 item T1a (1,5), T1b (0,5), T2 (2,0), T3 (2,5), T4 (1,0), T5 (1,5), T6 (1,0); chỉ báo con, mốc, công thức điểm cá nhân; tổng 10 |

## Tóm tắt
- **Rubric 10 điểm đúng đề cương 7.3:** T1a RAG có trích dẫn (CLO6, 1,5) · T1b đầu ra có cấu trúc, prompt chain, giải mã (CLO3, 0,5) · T2 Agent, MCP, handoff (CLO6, 2,0) · T3 Guardrails, Evals ≥20 câu, báo cáo, OWASP (CLO5, 2,5) · T4 FastAPI/Docker, UX (CLO6, 1,0) · T5 phân tích đánh đổi (CLO4, 1,5) · T6 bảo vệ, đạo đức, tuân thủ (CLO6, 1,0). Phần trăm theo CLO khớp đề cương 7.2: 2,5% / 7,5% / 12,5% / 27,5%. Đề cương ghi bảy tiêu chí T1a, T1b, T2–T6 (không phải năm tiêu chí T1–T5).
- **Mốc:** tuần 9 giao đề, đăng ký nhóm; tuần 10 báo cáo đánh đổi 1 trang; tuần 11 mốc 1 đề xuất kiến trúc (không điểm); tuần 12 Evals nháp, peer review; tuần 13 mốc 2 video demo 3 phút (không điểm); tuần 15 nộp cuối và bảo vệ.
- **Điểm cá nhân (đề xuất):** $A3_i = k_i \times (\text{phần chung, tối đa } 9{,}5) + T6.2_i$, với $k_i$ từ vấn đáp phần mình commit và lịch sử commit.

## Câu hỏi cho giảng viên
Người biên soạn không tự quyết các điểm dưới đây; bộ hồ sơ đang dùng phương án trong ngoặc.

1. **Cỡ nhóm và sĩ số.** Đề cương ghi nhóm 2–3 (đề xuất). Chốt 2–3? Xử lý sinh viên lẻ thế nào? Sĩ số lớp và số nhóm để chốt thời lượng bảo vệ. *(Đang dùng nhóm 2–3; 15 phút/nhóm cho khoảng 6 nhóm như bài giảng tuần 15; đề xuất 10–12 phút vấn đáp nếu chuyển sang lịch thi.)*
2. **Cách chấm cá nhân qua vấn đáp.** Dùng hệ số $k_i$ (1,0 / 0,9 / 0,75 / 0,5 / 0) nhân phần chung, hay phương án B chỉ cho T6.2 khác nhau? Có muốn tách thêm phần cá nhân lớn hơn 0,5 không? *(Đang dùng hệ số $k_i$; T6 chia T6.1 nhóm 0,5 + T6.2 cá nhân 0,5 — cách chia này là đề xuất, đề cương chỉ ghi T6 = 1,0.)*
3. **MCP bắt buộc hay khuyến khích.** Đề cương ghi "đề xuất ≥1 tool qua MCP server" (điểm xác nhận 2). *(Đang đặt MCP là điều kiện mức Giỏi của T2.1; không có MCP tối đa mức Khá, mất 0,125 điểm.)*
4. **Kappa có bắt buộc trong T3 không** (câu hỏi mở từ LEC-12). *(Đang dùng: bắt buộc báo tỷ lệ khớp và Cohen's kappa với nhãn người **khi nhóm dùng LLM judge**; không dùng judge thì không cần. Dùng judge mà không có kappa: T3.3 tối đa mức Khá.)*
5. **Ngưỡng tỷ lệ đúng ở T1a.2** (80/60/40%) là đề xuất; giữ, hạ, hay chấm theo phân tích lỗi thay vì ngưỡng?
6. **Hạn nộp, kênh nộp, mức trừ trễ** của mốc và bản nộp cuối; mốc 1, 2 không nộp có ảnh hưởng điểm không. *(Đang để không tính điểm như đề cương; đề xuất nộp cuối 48 giờ trước buổi bảo vệ.)*
7. **Hạ tầng chấm:** phòng máy có Docker không, máy chấm có mạng không; có cấp khoá API chung cho lớp không. *(Đang yêu cầu hệ thống chạy được ở chế độ không cần khoá API để giảng viên kiểm tra; số liệu Evals lấy từ backend nhóm chọn.)*
8. **Vector store lưu bền** khuyến nghị cho đồ án (bài giảng tuần 11 còn để trống). *(Đang để nhóm tự chọn và ghi lý do.)*
9. **Danh sách đề tài:** 8 đề tài gợi ý ở `de-bai.md` mục 3.2 là đề xuất; có giới hạn số nhóm mỗi đề tài, có bổ sung/bớt đề tài nào không; đồng ý loại trừ đề tài tư vấn y tế/tài chính/pháp lý cho người dùng cuối không.
10. **Quy mô tối thiểu:** số tài liệu trong kho RAG (đề xuất ≥5), độ dài báo cáo (đề xuất ≤15 trang), độ dài video nộp cuối (đề xuất ≤5 phút).
11. **Trường hợp đặc biệt** ở `dap-an.md` Phần IV (Docker không chạy trên máy chấm, số liệu không tái lập, thành viên rời nhóm, vắng bảo vệ): chấp nhận các mức xử lý đề xuất không.
12. **Bloom của T4** ghi 3 (vận dụng) vì đóng gói theo quy trình đã học, dù CLO6 ở mức 6; T6 ghi 5. Đồng ý không?

## Các chỗ còn `[Cần bổ sung tài liệu: ...]`
Tên trường và khoa (`course.json → institution` trống); số tài liệu tối thiểu trong kho RAG; vector store lưu bền khuyến nghị; giới hạn số nhóm mỗi đề tài; sĩ số lớp, xử lý sinh viên lẻ; lịch, ngày hạn và kênh nộp từng mốc; mức trừ điểm nộp trễ; quy chế vắng thi/bảo vệ và bảo vệ bù; quy định xử lý vi phạm liêm chính và dùng AI không khai báo; quy chế làm tròn điểm; quyết định khi thành viên rời nhóm; thời lượng vấn đáp khi chuyển sang lịch thi.

## Ghi chú biên soạn
- Mọi khẳng định chuyên môn trích dẫn nguồn đã có trong registry (S01 và các mã W đã dùng trong bài giảng tuần 6–15); không thêm nguồn mới.
- Số liệu trong đáp án mẫu (chi phí 0,0045 USD/yêu cầu, hoà vốn ≈ 88.889 yêu cầu/tháng, năng lực 207.360 yêu cầu/tháng/máy, TPR 0,833, FPR 0,067, điểm cá nhân 8,075 / 7,1925 / 5,93125) đã kiểm bằng Python. Giá token trong đáp án mẫu là giả định theo mức bài giảng tuần 14 dùng, không phải giá hiện hành.
- Không có đề cũ nhóm `exam`/`exercise` trong registry; nền đề là đồ án Chương 4 của S01, phần cải biên ghi ở `ma-tran-clo.md` mục 6.
- Hồ sơ không sửa bài giảng. Bài giảng tuần 15 (mục 3.9) và tuần 9 (mục 9) đã tham chiếu "đề chi tiết, rubric đầy đủ thuộc hạng mục ASM-A3", khớp với hồ sơ này.
