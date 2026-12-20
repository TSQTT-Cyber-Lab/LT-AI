# Nhật ký tiến độ — Lập trình AI

Khởi tạo 2026-12-15T14:04:35 · tài liệu: `G:\Tailieu\All of TBDU\CTDT\BG LT AI`

## 2026-12-16 14:19 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE vòng 3). Git sạch trước phiên; commit cuối 895d6b2 (14:17), không có quyết định mới của giảng viên về W17/W18. Không chạy maker/reviewer vì 2 blocking (W17, W18) cần giảng viên quyết. Trạng thái và số lần thử (2/3) giữ nguyên.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ) là căn cứ trái quy định đề cương mục 8.3: (a) đưa W17 vào đề cương là "đã mở trang gốc, 2026-12-15" rồi giữ, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy absolute beginners) chưa có trong đề cương mục 8.3 và bảng tuần 1: (a) bổ sung, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ: (3) thời lượng kiểm tra đầu vào Python 15 phút hay 15–20 phút; (4) công thức mục 3.5 giữ kèm nguồn toán hay bỏ; (5) LAB-01 lập trước buổi học nào.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 / bài giảng theo lựa chọn → chạy /course-next LEC-01. Chạy lại khi chưa có quyết định chỉ tạo thêm commit trùng lặp.

## 2026-12-15 — SRC-01 → done
- Đã làm: kiểm kê refs-focus (1 nguồn S01), viết sources/source-analysis.md; verify PASS; reviewer PASS (reviews/SRC-01.md).
- Nguồn mới: không (registry chỉ có S01).
- Vấn đề / việc cần giảng viên quyết: (1) có đưa tài liệu từ `G:\Tailieu\All of TBDU\CTDT\BG LT AI` và `sources/_ngoai-pham-vi` (có MCP, API cho AI, đề cương, ngân hàng đề) vào refs-focus không; (2) chốt trọng tâm 15 tuần và mức tiên quyết Python; (3) xác nhận notebook trong course.json đã nạp S01.
- Gợi ý cho phiên sau: góp ý không bắt buộc của reviewer — nêu các nhóm tài liệu đáng chú ý ở _ngoai-pham-vi, ghi rõ năm S01 chưa kiểm chứng, thêm cột "Cần bổ sung gì" vào bảng Độ phủ. Tiếp theo: RES-01.

## 2026-12-15 — RES-01 → needs_revision
- Đã làm: maker viết sources/research/research-brief.md (đối sánh môn tham chiếu, cập nhật LangChain v1/google-genai/MCP/OWASP 2026/Luật AI) bằng WebSearch; verify PASS (2 cảnh báo); reviewer: REVISE (reviews/RES-01.md).
- Nguồn mới: W01–W17 (không có N..).
- Vấn đề / việc cần giảng viên quyết: (1) NotebookLM chưa xác thực (authenticated=false, thư viện trống) — chạy `setup_auth`/`re_auth` hoặc chạy thủ công prompt trong sources/notebooklm/_CAN-CHAY-THU-CONG.md rồi lưu N..; (2) khoá API Perplexity lỗi 401 — sửa hoặc chấp nhận WebSearch làm nguồn W; (3) mức tiên quyết Python/ML, fine-tuning thật hay demo, có đưa MCP/DPO không, A3 đồ án hay thi, điền institution/author trong course.json.
- Gợi ý cho phiên sau: sau khi có N.., maker đối chiếu lại phần Đề xuất; mở trang gốc xác minh W01, W06, W09, W11, W14, W15, W16 hoặc gắn nhãn "cần xác minh" tại câu.

## 2026-12-15 — RES-01 → needs_revision (lần 2)
- Đã làm: thử lại NotebookLM (vẫn authenticated=false); maker mở trang gốc W01/W03/W06/W09/W11/W15/W16, gắn nhãn kiểm chứng đồng nhất cho mọi dữ kiện W, sửa nội dung W09/W11, điền bảng đối sánh; verify PASS (2 cảnh báo); reviewer lần 2: REVISE — chỉ còn blocking thiếu N.. (reviews/RES-01.md).
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) chạy `setup_auth` hoặc chạy thủ công prompt trong sources/notebooklm/_CAN-CHAY-THU-CONG.md rồi `sources.py add` các N.., hoặc chấp nhận bỏ phần N → đặt blocked; (2) sửa khoá Perplexity (401) hay chấp nhận WebSearch/WebFetch làm nguồn W; (3) các quyết định ở Khoảng trống 9 (tiên quyết, fine-tuning thật/demo, MCP/DPO, A3, institution/author); (4) W14 (Luật AI) chưa mở được (403), W02/04/05/08/13/17 chưa mở trang gốc; ghi chú W09 trong registry còn chữ "deprecated".
- Gợi ý cho phiên sau: sau khi có N.., maker đối chiếu lại phần Đề xuất rồi chạy lại reviewer.

## 2026-12-15 — RES-01 → needs_revision (giữ nguyên, chờ giảng viên)
- Đã làm: kiểm tra lại NotebookLM (get_health: authenticated=false, thư viện trống). Không chạy lại maker/reviewer vì blocking duy nhất (thiếu N..) cần con người, không thuộc khả năng maker.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) chạy `setup_auth` ở phiên tương tác + `add_notebook` (URL trong course.json), hoặc chạy thủ công prompt trong sources/notebooklm/_CAN-CHAY-THU-CONG.md rồi `python scripts/sources.py add` các N..; hoặc chấp nhận bỏ phần N → đặt `blocked`; (2) Perplexity 401: sửa khoá hay chấp nhận WebSearch làm nguồn W; (3) các quyết định ở Khoảng trống 9 trong research-brief.md.
- Gợi ý cho phiên sau: có N.. thì chạy lại `/course-next RES-01` (maker đối chiếu phần Đề xuất, rồi reviewer).

## 2026-12-15 — RES-01 → needs_revision (chờ giảng viên, lần kiểm tra thứ 3)
- Đã làm: kiểm tra lại get_health NotebookLM: vẫn authenticated=false, thư viện trống. Không chạy maker/reviewer (blocking cần con người).
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: như khối trước — setup_auth + add_notebook, hoặc chạy thủ công prompt ở sources/notebooklm/_CAN-CHAY-THU-CONG.md rồi `sources.py add` N..; hoặc chấp nhận bỏ phần N → blocked.
- Gợi ý cho phiên sau: có N.. thì chạy lại `/course-next RES-01`.

## 2026-12-15 — RES-01 → done
- Đã làm: cập nhật research-brief.md theo 7 quyết định của giảng viên (miễn N.., chấp nhận WebSearch làm nguồn W, không quy định tiên quyết, fine-tuning chỉ demo, đưa MCP và DPO vào, A3 là đồ án, institution/author điền sau); sửa ghi chú W09 trong registry; verify PASS; reviewer PASS lần 3 (reviews/RES-01.md).
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) Python cơ bản tuần 1–3 học trên lớp hay tự học trước; (2) điền institution, author trong course.json; (3) W14 (Luật AI) cần đối chiếu công báo trước khi dùng ở tuần 15; W01 chưa mở lại được lần cuối.
- Gợi ý cho phiên sau: SYL-01 cần kiểm tra khả thi 30+30 giờ (tuần 1–5 đang nặng); chỉ trích các dữ kiện W có nhãn "đã mở trang gốc"; registry còn URL cũ của W09, W16.

## 2026-12-15 — SYL-01 → needs_approval
- Đã làm: maker viết de-cuong-chi-tiet.md + clo.json (6 CLO, 15 tuần, A1 20/A2 30/A3 50); lần 1 reviewer REVISE (CLO3 gán nhầm cho RAG; A2 không vừa 2 giờ TH) → maker sửa (tách T1a/T1b, A2 90 phút dùng mock_llm ngoại tuyến); reviewer lần 2 PASS; verify --review PASS.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) danh sách PLO thật, loại học phần, quy ước giờ tự học; (2) 1 giờ = 50 hay 60 phút (A2 phụ thuộc); (3) khoá API cho lab tuần 6, 11–14 và cấu hình phòng máy chạy ngoại tuyến; (4) hình thức/sĩ số A3 (nhóm 2–3, vấn đáp cá nhân); (5) chấp nhận cắt giảm tuần 4–5, 13, 14; (6) văn bản pháp luật AI VN (W14) chưa đối chiếu; (7) institution/author.
- Gợi ý cho phiên sau: sau khi giảng viên chạy `python course.py approve lap-trinh-ai` (thư mục cha) sẽ sinh các hạng mục còn lại. File C:/Users/Public/syl_fix.py do maker tạo có thể xoá.

## 2026-12-15 15:20 — SYL-01 → done (giảng viên duyệt)
- 

## 2026-12-16 13:50 — LEC-01 → needs_revision
- Đã làm: maker viết curriculum/01-lectures/tuan-01.md (verify PASS). Reviewer vòng 1 REVISE (5 blocking) → maker sửa lần 1 (verify PASS, 0 lỗi, 0 cảnh báo) → reviewer vòng 2 REVISE (3 blocking). Đã dùng hết lượt sửa trong phiên này.
- Nguồn mới: không. W17 (Colab FAQ) và W18 (NumPy) đã có trong registry; bài giảng đang dựa vào cả hai.
- Vấn đề / việc cần giảng viên quyết: (1) W17: đề cương mục 8.3 ghi "chưa xác minh, không dùng làm căn cứ" nhưng bài giảng vẫn dựa vào W17 (mục 3.4, 6): giữ và cập nhật đề cương, hay bỏ? (2) W18: đưa vào đề cương mục 8.3 và bảng tuần 1 không? (3) Thời lượng kiểm tra đầu vào Python: 15 phút (bài giảng) hay 15–20 phút (đề cương)? (4) Công thức tích vô hướng và trung bình cộng (mục 3.5): giữ kèm nguồn toán hay bỏ? Reviewer vòng 2 không chạy được verify (bị từ chối quyền trong phiên reviewer); verify đã chạy lại trong phiên chính: PASS.
- Gợi ý cho phiên sau: giảng viên trả lời 4 câu trên → nếu giữ W17/W18 thì sửa đề cương mục 8.3 trước, rồi chạy `/course-next LEC-01` (maker sửa mục 3.4, 3.5, 6; sau đó reviewer).

## 2026-12-16 — LEC-01 → needs_revision (chờ giảng viên, reviewer vòng 3)
- Đã làm: maker sửa B2 (trích W17 mục "The Basics") và góp ý 1, 2, 3, 6, 7 trong tuan-01.md; verify PASS (0 lỗi, 0 cảnh báo, 53 trích dẫn). Reviewer vòng 3 REVISE, còn 2 blocking đều cần quyết định của giảng viên (B1, B3). Không chạy thêm vòng maker vì không sửa được nếu chưa có quyết định.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ): đưa vào đề cương mục 8.3 là "đã mở trang gốc, 2026-12-15" rồi giữ, hay bỏ các khẳng định dựa trên W17 (tuan-01.md dòng 77, 156); (2) W18 (NumPy): bổ sung vào đề cương mục 8.3 và bảng tuần 1 không; (3) thời lượng kiểm tra đầu vào Python 15 phút (bài giảng) hay 15–20 phút (đề cương); (4) công thức tích vô hướng và trung bình (mục 3.5) giữ kèm nguồn toán hay bỏ; (5) thời điểm lập LAB-01 (bài giảng đang tham chiếu LAB-01).
- Gợi ý cho phiên sau: sau khi giảng viên trả lời (1)–(2), sửa đề cương mục 8.3 hoặc bài giảng, rồi chạy /course-next LEC-01. Reviewer không chạy được Bash trong phiên phản biện nên verify phải chạy ở phiên chính.

## 2026-12-16 — LEC-01 → needs_revision (chưa đổi, chờ giảng viên)
- Đã làm: kiểm tra lại trạng thái; verify.py LEC-01 PASS (0 lỗi, 0 cảnh báo). Không chạy maker vì 2 blocking (W17, W18) cần quyết định của giảng viên, chưa có trả lời trong phiên này.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: như khối trên và reviews/LEC-01.md (blocking 1: giữ hay bỏ W17; blocking 2: đưa W18 vào đề cương mục 8.3 và bảng tuần 1 hay bỏ; góp ý: thời lượng kiểm tra đầu vào 15 hay 15–20 phút; công thức mục 3.5 có nguồn toán hay bỏ; thời điểm lập LAB-01).
- Gợi ý cho phiên sau: khi giảng viên trả lời, sửa đề cương hoặc bài giảng theo lựa chọn, rồi chạy /course-next LEC-01.

## 2026-12-16 13:52 — LEC-01 → needs_revision (chưa đổi, vẫn chờ giảng viên)
- Đã làm: /course-next LEC-01 (lần 5). Kiểm tra lại: verify.py LEC-01 PASS (0 lỗi, 0 cảnh báo, 53 trích dẫn). Reviewer vòng 3 (reviews/LEC-01.md) vẫn REVISE với 2 blocking đều cần quyết định của giảng viên. Không chạy maker, không đặt lại trạng thái (lượt thử vẫn là 2/3), vì chưa có quyết định nào mới.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ): đưa vào đề cương mục 8.3 là "đã mở trang gốc, 2026-12-15" rồi giữ các khẳng định, hay bỏ và thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy): bổ sung vào đề cương mục 8.3 và bảng tuần 1 không, hay bỏ; (3) thời lượng kiểm tra đầu vào Python: 15 phút hay 15–20 phút; (4) công thức tích vô hướng/trung bình (mục 3.5): giữ kèm nguồn toán hay bỏ; (5) LAB-01 lập trước buổi học nào (buổi TH tuần 1 phụ thuộc lab này).
- Gợi ý cho phiên sau: khi giảng viên trả lời (1)–(2), sửa đề cương mục 8.3 (hoặc bài giảng) theo lựa chọn, rồi chạy /course-next LEC-01 để maker sửa và reviewer chạy lại. Nếu giảng viên chọn (1)(b) hoặc (2)(b), lượt sửa cuối còn 1 lần thử trước khi bị blocked.

## 2026-12-16 13:53 — LEC-01 → needs_revision (chưa đổi, vẫn chờ giảng viên)
- Đã làm: /course-next LEC-01 (lần 6). Kiểm tra lại: git sạch; verify.py LEC-01 PASS (0 lỗi, 0 cảnh báo); đề cương mục 8.3 vẫn ghi W17 "chưa xác minh, không dùng làm căn cứ" và chưa có W18. Không có quyết định mới của giảng viên nên không chạy maker/reviewer.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: như khối 13:52 và reviews/LEC-01.md (blocking 1: giữ hay bỏ W17; blocking 2: đưa W18 vào đề cương mục 8.3 và bảng tuần 1 hay bỏ; góp ý: thời lượng kiểm tra đầu vào 15 hay 15–20 phút; công thức mục 3.5 có nguồn toán hay bỏ; thời điểm lập LAB-01).
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 hoặc bài giảng, rồi chạy /course-next LEC-01. Lượt thử hiện là 2/3.

## 2026-12-16 13:54 — LEC-01 → needs_revision (chưa đổi, vẫn chờ giảng viên)
- Đã làm: /course-next LEC-01 (lần 7). verify.py LEC-01 PASS (0 lỗi, 0 cảnh báo, 53 trích dẫn). Không có quyết định mới của giảng viên nên không chạy maker/reviewer; trạng thái và số lượt thử (2/3) giữ nguyên.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: như khối 13:52 và reviews/LEC-01.md: (1) W17 (Colab FAQ): đưa vào đề cương mục 8.3 rồi giữ, hay bỏ và thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy): bổ sung vào đề cương mục 8.3 và bảng tuần 1, hay bỏ; (3) thời lượng kiểm tra đầu vào Python: 15 phút hay 15–20 phút; (4) công thức tích vô hướng/trung bình (mục 3.5): giữ kèm nguồn toán hay bỏ; (5) LAB-01 lập trước buổi học nào.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(5) → sửa đề cương/bài giảng theo lựa chọn → /course-next LEC-01. Nếu chọn phương án cần sửa đề cương mục 8.3 thì làm bước đó trước.

## 2026-12-16 13:55 — LEC-01 → needs_revision (chưa đổi, vẫn chờ giảng viên)
- Đã làm: /course-next LEC-01 (lần 8). verify.py LEC-01 PASS (0 lỗi, 0 cảnh báo, 53 trích dẫn); git sạch trước phiên. Không có quyết định mới của giảng viên về W17/W18 nên không chạy maker/reviewer (tránh tốn lượt thử, hiện 2/3). Trạng thái giữ nguyên.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: như khối 13:54 và reviews/LEC-01.md: (1) W17 (Colab FAQ): đưa vào đề cương mục 8.3 rồi giữ, hay bỏ và thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy): bổ sung vào đề cương mục 8.3 và bảng tuần 1, hay bỏ; (3) thời lượng kiểm tra đầu vào Python: 15 phút hay 15–20 phút; (4) công thức mục 3.5: giữ kèm nguồn toán hay bỏ; (5) LAB-01 lập trước buổi học nào.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(5) → sửa đề cương/bài giảng theo lựa chọn → /course-next LEC-01.

## 2026-12-16 — LEC-01 → needs_revision (chưa đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Git sạch; verify.py LEC-01 PASS (0 lỗi, 0 cảnh báo); reviews/LEC-01.md vẫn VERDICT REVISE với 2 blocking (W17, W18) cần giảng viên quyết. Không có quyết định mới nên không chạy maker/reviewer; lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ): đưa vào đề cương mục 8.3 là "đã mở trang gốc" rồi giữ, hay bỏ và thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy): bổ sung vào đề cương mục 8.3 và bảng tuần 1, hay bỏ; (3) thời lượng kiểm tra đầu vào Python: 15 phút hay 15–20 phút; (4) công thức mục 3.5: giữ kèm nguồn toán hay bỏ; (5) LAB-01 lập trước buổi học nào.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(5) → sửa đề cương/bài giảng theo lựa chọn → /course-next LEC-01.

## 2026-12-16 — LEC-01 → needs_revision (chưa đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Git chỉ còn course-progress.md đổi. verify.py LEC-01: 16 mục ✓, chỉ ✗ ở "Phản biện độc lập kết luận PASS" (reviews/LEC-01.md vẫn VERDICT REVISE, vòng 3). Không có quyết định mới của giảng viên nên không chạy maker/reviewer; lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ): đưa vào đề cương mục 8.3 là "đã mở trang gốc, 2026-12-15" rồi giữ, hay bỏ các khẳng định dựa trên W17 và thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy): bổ sung vào đề cương mục 8.3 và bảng tuần 1, hay bỏ; (3) thời lượng kiểm tra đầu vào Python: 15 phút hay 15–20 phút; (4) công thức mục 3.5: giữ kèm nguồn toán hay bỏ; (5) LAB-01 lập trước buổi học nào.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(5) → sửa đề cương mục 8.3 / bài giảng theo lựa chọn → /course-next LEC-01. Nếu chọn (1)(b) hoặc (2)(b), lượt sửa cuối còn 1 lần thử trước khi blocked.

## 2026-12-16 — LEC-01 → needs_revision (chưa đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. verify.py LEC-01 PASS (0 lỗi, 0 cảnh báo, 53 trích dẫn). reviews/LEC-01.md vẫn VERDICT REVISE (vòng 3) với 2 blocking: W17 (đề cương mục 8.3 ghi "không dùng làm căn cứ") và W18 (chưa có trong đề cương mục 8.3 và bảng tuần 1). Đây là quyết định của giảng viên, maker không tự quyết nên không chạy maker/reviewer; lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17: đưa vào đề cương mục 8.3 là "đã mở trang gốc, 2026-12-15" rồi giữ, hay bỏ các khẳng định dựa trên W17 và thay bằng [Cần bổ sung tài liệu]; (2) W18: bổ sung vào đề cương mục 8.3 và bảng tuần 1, hay bỏ các khẳng định dựa trên W18; (3) thời lượng kiểm tra đầu vào Python: 15 phút hay 15–20 phút; (4) công thức mục 3.5: giữ kèm nguồn toán hay bỏ; (5) LAB-01 lập trước buổi học nào.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(5) → sửa đề cương mục 8.3 / bài giảng theo lựa chọn → /course-next LEC-01. Nếu chọn (1)(b) hoặc (2)(b), lượt sửa cuối còn 1 lần thử trước khi blocked.

## 2026-12-16 14:00 — LEC-01 → needs_revision (chưa đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Git sạch trước phiên; verify.py LEC-01 PASS (0 lỗi, 0 cảnh báo, 53 trích dẫn). reviews/LEC-01.md vẫn VERDICT REVISE với 2 blocking đều cần quyết định của giảng viên (W17, W18). Không có quyết định mới nên không chạy maker/reviewer; lượt thử giữ 2/3, trạng thái không đổi.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ): đưa vào đề cương mục 8.3 là "đã mở trang gốc" rồi giữ, hay bỏ các khẳng định dựa trên W17 và thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy absolute beginners): bổ sung vào đề cương mục 8.3 và bảng tuần 1, hay bỏ các khẳng định dựa trên W18. Các câu hỏi phụ trong reviews/LEC-01.md (thời lượng kiểm tra đầu vào, công thức mục 3.5, LAB-01 lập trước buổi nào) cũng chờ giảng viên.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 / bài giảng theo lựa chọn → /course-next LEC-01. Nếu chọn (1)(b) hoặc (2)(b), lượt sửa cuối còn 1 lần thử trước khi blocked.

## 2026-12-16 14:01 — LEC-01 → needs_revision (chưa đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Git sạch trước phiên; verify.py LEC-01 PASS (0 lỗi, 0 cảnh báo, 53 trích dẫn). reviews/LEC-01.md vẫn VERDICT REVISE với 2 blocking cần quyết định của giảng viên (W17, W18). Không có quyết định mới nên không chạy maker/reviewer; lượt thử giữ 2/3, trạng thái không đổi.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ): đưa vào đề cương mục 8.3 là "đã mở trang gốc" rồi giữ, hay bỏ các khẳng định dựa trên W17 và thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy absolute beginners): bổ sung vào đề cương mục 8.3 và bảng tuần 1, hay bỏ các khẳng định dựa trên W18. Các câu hỏi phụ trong reviews/LEC-01.md (thời lượng kiểm tra đầu vào, công thức mục 3.5, LAB-01 lập trước buổi nào) cũng chờ giảng viên.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 / bài giảng theo lựa chọn → /course-next LEC-01. Nếu chọn (1)(b) hoặc (2)(b), lượt sửa cuối còn 1 lần thử trước khi blocked.

## 2026-12-16 14:02 — LEC-01 → needs_revision (chưa đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Git sạch trước phiên; reviews/LEC-01.md vẫn VERDICT REVISE với 2 blocking (W17, W18) đều cần quyết định của giảng viên. Không có quyết định mới nên không chạy maker/reviewer; lượt thử giữ 2/3, trạng thái không đổi.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ): đưa vào đề cương mục 8.3 là "đã mở trang gốc" rồi giữ, hay bỏ các khẳng định dựa trên W17 và thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy absolute beginners): bổ sung vào đề cương mục 8.3 và bảng tuần 1, hay bỏ các khẳng định dựa trên W18; (3) thời lượng kiểm tra đầu vào Python: 15 phút hay 15–20 phút; (4) công thức mục 3.5: giữ kèm nguồn toán hay bỏ; (5) LAB-01 lập trước buổi học nào.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(5) → sửa đề cương mục 8.3 / bài giảng theo lựa chọn → /course-next LEC-01. Nếu chọn (1)(b) hoặc (2)(b), lượt sửa cuối còn 1 lần thử trước khi blocked.

## 2026-12-16 — LEC-01 → needs_revision (chưa đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Git sạch trước phiên, không có quyết định mới của giảng viên trong reviews/LEC-01.md. Không chạy maker/reviewer vì 2 blocking (W17, W18) cần giảng viên quyết; lượt thử giữ 2/3; trạng thái không đổi.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ): đưa vào đề cương mục 8.3 là "đã mở trang gốc, 2026-12-15" rồi giữ, hay bỏ các khẳng định dựa trên W17 và thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy absolute beginners): bổ sung vào đề cương mục 8.3 và bảng tuần 1, hay bỏ các khẳng định dựa trên W18; (3) thời lượng kiểm tra đầu vào Python: 15 phút hay 15–20 phút; (4) công thức mục 3.5: giữ kèm nguồn toán hay bỏ; (5) LAB-01 lập trước buổi học nào.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) (và (3)–(5) nếu muốn) → sửa đề cương mục 8.3 / bài giảng theo lựa chọn → /course-next LEC-01. Nếu chọn (1)(b) hoặc (2)(b), lượt sửa cuối còn 1 lần thử trước khi blocked.

## 2026-12-16 14:05 — LEC-01 → needs_revision (chưa đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Git sạch; reviews/LEC-01.md vẫn VERDICT REVISE (vòng 3) với 2 blocking W17/W18; không có quyết định mới của giảng viên. Không chạy maker/reviewer vì blocking cần con người quyết; trạng thái giữ nguyên, lượt thử 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ): đưa vào đề cương mục 8.3 là "đã mở trang gốc, 2026-12-15" rồi giữ, hay bỏ các khẳng định dựa trên W17 (thay bằng [Cần bổ sung tài liệu]); (2) W18 (NumPy absolute beginners): bổ sung vào đề cương mục 8.3 và bảng tuần 1, hay bỏ các khẳng định dựa trên W18; (3) thời lượng kiểm tra đầu vào Python 15 phút hay 15–20 phút; (4) công thức mục 3.5 giữ kèm nguồn toán hay bỏ; (5) LAB-01 lập trước buổi học nào.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) (và (3)–(5) nếu muốn) → sửa đề cương mục 8.3 / bài giảng theo lựa chọn → /course-next LEC-01. Nếu chọn (1)(b) hoặc (2)(b), lượt sửa cuối còn 1 lần thử trước khi blocked.

## 2026-12-16 — LEC-01 → needs_revision (chưa đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01 (lần 5). Đọc backlog, course.json, reviews/LEC-01.md (VERDICT REVISE vòng 3). Không có quyết định mới của giảng viên trong git log hay progress nên không chạy maker/reviewer; trạng thái giữ nguyên, lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ) là căn cứ trái quy định đề cương mục 8.3: đưa W17 vào đề cương là "đã mở trang gốc" rồi giữ, hay bỏ các khẳng định dựa trên W17 và thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy absolute beginners) chưa có trong đề cương mục 8.3 và bảng tuần 1: bổ sung hay bỏ các khẳng định dựa trên W18. Câu hỏi phụ: (3) thời lượng kiểm tra đầu vào Python 15 phút hay 15–20 phút; (4) công thức mục 3.5 giữ kèm nguồn toán hay bỏ; (5) LAB-01 lập trước buổi học nào.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 / bài giảng theo lựa chọn → /course-next LEC-01. Nếu chọn (1)(b) hoặc (2)(b), lượt sửa cuối còn 1 lần thử trước khi blocked.

## 2026-12-16 14:07 — LEC-01 → needs_revision (chưa đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Git sạch trước phiên; verify.py LEC-01 PASS (0 lỗi, 0 cảnh báo). reviews/LEC-01.md vẫn VERDICT REVISE với 2 blocking cần giảng viên quyết (W17, W18). Không có quyết định mới trong git log hay progress nên không chạy maker/reviewer; lượt thử giữ 2/3; trạng thái không đổi.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ) là căn cứ trái quy định đề cương mục 8.3: đưa W17 vào đề cương là "đã mở trang gốc, 2026-12-15" rồi giữ, hay bỏ các khẳng định dựa trên W17 và thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy absolute beginners) chưa có trong đề cương mục 8.3 và bảng tuần 1: bổ sung hay bỏ các khẳng định dựa trên W18. Câu hỏi phụ: (3) thời lượng kiểm tra đầu vào Python 15 phút hay 15–20 phút; (4) công thức mục 3.5 giữ kèm nguồn toán hay bỏ; (5) LAB-01 lập trước buổi học nào.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 / bài giảng theo lựa chọn → /course-next LEC-01. Nếu chọn (1)(b) hoặc (2)(b), lượt sửa cuối còn 1 lần thử trước khi blocked.

## 2026-12-16 14:10 — LEC-01 → needs_revision (chưa đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Git sạch, không có commit mới của giảng viên; reviews/LEC-01.md vẫn VERDICT REVISE (vòng 3) với 2 blocking W17/W18 cần giảng viên quyết. Không chạy maker/reviewer; lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ) là căn cứ trái quy định đề cương mục 8.3: (a) đưa W17 vào đề cương là đã mở trang gốc 2026-12-15 rồi giữ, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy absolute beginners) chưa có trong đề cương mục 8.3 và bảng tuần 1: (a) bổ sung, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ: (3) thời lượng kiểm tra đầu vào Python 15 phút hay 15–20 phút; (4) công thức mục 3.5 giữ kèm nguồn toán hay bỏ; (5) LAB-01 lập trước buổi học nào.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 / bài giảng theo lựa chọn → /course-next LEC-01. Nếu chọn (1)(b) hoặc (2)(b), lượt sửa cuối còn 1 lần thử trước khi blocked.

## 2026-12-16 14:10 — LEC-01 → needs_revision (chưa đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE vòng 3). Git sạch, không có commit mới của giảng viên; không có quyết định mới về W17/W18. Không chạy maker/reviewer vì 2 blocking cần con người quyết; lượt thử giữ 2/3; trạng thái không đổi.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ) là căn cứ trái quy định đề cương mục 8.3: (a) đưa W17 vào đề cương là "đã mở trang gốc, 2026-12-15" rồi giữ, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy absolute beginners) chưa có trong đề cương mục 8.3 và bảng tuần 1: (a) bổ sung, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ: (3) thời lượng kiểm tra đầu vào Python 15 phút hay 15–20 phút; (4) công thức mục 3.5 giữ kèm nguồn toán hay bỏ; (5) LAB-01 lập trước buổi học nào.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 / bài giảng theo lựa chọn → chạy /course-next LEC-01. Nếu chọn (1)(b) hoặc (2)(b), lượt sửa cuối còn 1 lần thử trước khi blocked.

## 2026-12-16 14:11 — LEC-01 → needs_revision (chưa đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE vòng 3). Git sạch, không có commit mới của giảng viên về W17/W18. Không chạy maker/reviewer vì 2 blocking (W17, W18) cần giảng viên quyết; lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ) là căn cứ trái quy định đề cương mục 8.3: (a) đưa W17 vào đề cương là "đã mở trang gốc, 2026-12-15" rồi giữ, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy absolute beginners) chưa có trong đề cương mục 8.3 và bảng tuần 1: (a) bổ sung, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ: (3) thời lượng kiểm tra đầu vào Python 15 phút hay 15–20 phút; (4) công thức mục 3.5 giữ kèm nguồn toán hay bỏ; (5) LAB-01 lập trước buổi học nào.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 / bài giảng theo lựa chọn → chạy /course-next LEC-01. Nếu chọn (1)(b) hoặc (2)(b), lượt sửa cuối còn 1 lần thử trước khi blocked. Góp ý non-blocking 1 (nhãn phương án A/D ở mục 5) và 5 (dẫn chiếu "mục 9" ở mục 2) có thể sửa khi maker chạy lại.

## 2026-12-16 14:12 — LEC-01 → needs_revision (chưa đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01 (lần 6). Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE vòng 3). Git sạch, commit cuối 681c204 (14:11) không có quyết định mới của giảng viên về W17/W18. Không chạy maker/reviewer vì 2 blocking cần giảng viên quyết; lượt thử giữ 2/3; trạng thái không đổi.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ) là căn cứ trái quy định đề cương mục 8.3: (a) đưa W17 vào đề cương là "đã mở trang gốc, 2026-12-15" rồi giữ, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy absolute beginners) chưa có trong đề cương mục 8.3 và bảng tuần 1: (a) bổ sung, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ: (3) thời lượng kiểm tra đầu vào Python 15 phút hay 15–20 phút; (4) công thức mục 3.5 giữ kèm nguồn toán hay bỏ; (5) LAB-01 lập trước buổi học nào.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 / bài giảng theo lựa chọn → chạy /course-next LEC-01. Nếu chọn (1)(b) hoặc (2)(b), lượt sửa cuối còn 1 lần thử trước khi blocked.

## 2026-12-16 — LEC-01 → needs_revision (chưa đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01 (phiên mới). Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE vòng 3). Git sạch, commit cuối 87f62c2, không có quyết định mới của giảng viên. Không chạy maker/reviewer vì 2 blocking (W17, W18) cần giảng viên quyết. Lượt thử giữ 2/3; trạng thái không đổi.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: như khối 14:12 ở trên (W17, W18, và câu hỏi phụ 3–5).
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 / bài giảng theo lựa chọn → chạy /course-next LEC-01.

## 2026-12-16 14:15 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE vòng 3). Git sạch trước khi ghi nhật ký; không có quyết định mới của giảng viên về W17/W18. Không chạy maker/reviewer vì 2 blocking cần con người quyết. Lượt thử giữ 2/3; trạng thái không đổi.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: như khối 14:12 ở trên: (1) W17 (Colab FAQ) là căn cứ trái quy định đề cương mục 8.3: (a) đưa W17 vào đề cương là "đã mở trang gốc, 2026-12-15" rồi giữ, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy absolute beginners) chưa có trong đề cương mục 8.3 và bảng tuần 1: (a) bổ sung, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ: (3) thời lượng kiểm tra đầu vào Python 15 phút hay 15–20 phút; (4) công thức mục 3.5 giữ kèm nguồn toán hay bỏ; (5) LAB-01 lập trước buổi học nào.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) (và (3)–(5) nếu muốn) → sửa đề cương mục 8.3 / bài giảng theo lựa chọn → chạy /course-next LEC-01. Nếu chọn (1)(b) hoặc (2)(b), lượt sửa cuối còn 1 lần thử trước khi blocked.

## 2026-12-16 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE vòng 3). Git sạch; các commit gần nhất (eb1e051 trở về trước) đều do pipeline, không có quyết định mới của giảng viên về W17/W18. Không chạy maker/reviewer vì 2 blocking cần giảng viên quyết. Lượt thử giữ 2/3; trạng thái không đổi.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: như khối 14:15 ở trên: W17 (chọn (a) giữ kèm ghi "đã mở trang gốc, 2026-12-15" hoặc (b) bỏ, thay bằng [Cần bổ sung tài liệu]); W18 (chọn (a) bổ sung vào đề cương mục 8.3 và bảng tuần 1 hoặc (b) bỏ); và các câu hỏi phụ (3)–(5).
- Gợi ý cho phiên sau: chưa chạy lại cho tới khi có trả lời về W17/W18. Phiên lặp lại không có quyết định mới chỉ ghi nhật ký, không tiến triển.

## 2026-12-16 14:17 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE vòng 3). Git sạch trước phiên; commit cuối d91ee45 (14:16), không có quyết định mới của giảng viên về W17/W18. Không chạy maker/reviewer vì 2 blocking cần giảng viên quyết. Trạng thái và số lần thử (2) giữ nguyên.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ) là căn cứ trái quy định đề cương mục 8.3: (a) đưa W17 vào đề cương là "đã mở trang gốc, 2026-12-15" rồi giữ, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy absolute beginners) chưa có trong đề cương mục 8.3 và bảng tuần 1: (a) bổ sung, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ: (3) thời lượng kiểm tra đầu vào Python 15 phút hay 15–20 phút; (4) công thức mục 3.5 giữ kèm nguồn toán hay bỏ; (5) LAB-01 lập trước buổi học nào.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 / bài giảng theo lựa chọn → chạy /course-next LEC-01. Nếu chọn (1)(b) hoặc (2)(b), lượt sửa cuối còn 1 lần thử trước khi blocked. Chạy lại khi chưa có quyết định chỉ tạo commit trùng lặp.

## 2026-12-16 14:21 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE vòng 3). Git sạch trước phiên; commit cuối 59e53f0 (14:20) không có quyết định mới của giảng viên. Không chạy maker/reviewer vì 2 blocking cần giảng viên quyết. Lượt thử giữ 2/3; trạng thái không đổi.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ): (a) đưa vào đề cương mục 8.3 là "đã mở trang gốc, 2026-12-15" rồi giữ, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy absolute beginners): (a) bổ sung vào đề cương mục 8.3 và bảng tuần 1, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ: (3) thời lượng kiểm tra đầu vào Python 15 hay 15–20 phút; (4) công thức mục 3.5 giữ kèm nguồn toán hay bỏ; (5) LAB-01 lập trước buổi học nào.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 / bài giảng theo lựa chọn → chạy /course-next LEC-01. Chưa có quyết định thì không chạy lại maker.

## 2026-12-16 14:22 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress. Git sạch, commit cuối 590573d; không có quyết định mới của giảng viên về W17/W18. Không chuyển in_progress và không chạy maker/reviewer vì 2 blocking cần giảng viên quyết. Lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: W17 (Colab FAQ) — (a) giữ kèm ghi "đã mở trang gốc, 2026-12-15" hoặc (b) bỏ, thay bằng [Cần bổ sung tài liệu]; W18 (NumPy absolute beginners) — (a) bổ sung vào đề cương mục 8.3 và bảng tuần 1, hoặc (b) bỏ. Chi tiết xem khối 14:15 và reviews/LEC-01.md.
- Gợi ý cho phiên sau: giảng viên trả lời W17/W18 → sửa đề cương/bài giảng theo lựa chọn → chạy /course-next LEC-01. Nếu chọn (b) cho W17 hoặc W18, lượt sửa còn 1 lần thử trước khi blocked.

## 2026-12-16 14:26 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE vòng 3). Git sạch trước phiên (commit d5812e6); không có quyết định mới của giảng viên về W17/W18. Không chuyển in_progress, không chạy maker/reviewer. Lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ): (a) giữ trong đề cương mục 8.3 kèm ghi đã mở trang gốc 2026-12-15, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy absolute beginners): (a) bổ sung vào đề cương mục 8.3 và bảng tuần 1, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ (3)-(5) xem khối 14:15 và reviews/LEC-01.md.
- Gợi ý cho phiên sau: chỉ chạy lại /course-next LEC-01 sau khi giảng viên trả lời (1)-(2). Gọi lặp lại khi chưa có quyết định không tạo tiến triển.

## 2026-12-16 14:28 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE vòng 3). Git sạch trước phiên (commit 24f0039); không có quyết định mới của giảng viên về W17/W18. Không chạy maker/reviewer, không đổi trạng thái, giữ số lần thử 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ) là căn cứ trái quy định đề cương mục 8.3: (a) đưa vào đề cương là đã mở trang gốc 2026-12-15 rồi giữ, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]; (2) W18 (NumPy absolute beginners) chưa có trong đề cương mục 8.3 và bảng tuần 1: (a) bổ sung, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ (3)-(5) xem reviews/LEC-01.md.
- Gợi ý cho phiên sau: giảng viên trả lời (1)-(2), sửa đề cương mục 8.3 và bài giảng theo lựa chọn, rồi chạy /course-next LEC-01. Chưa có quyết định thì không chạy lại maker.

## 2026-12-16 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (REVISE vòng 3). Chạy verify.py LEC-01: PASS (0 lỗi). Không có quyết định mới của giảng viên về W17/W18, nên không chạy maker/reviewer và không đổi trạng thái. Lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ) là căn cứ trái quy định đề cương mục 8.3: (a) giữ kèm ghi đã mở trang gốc 2026-12-15 và cập nhật đề cương, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]. (2) W18 (NumPy absolute beginners) chưa có trong đề cương mục 8.3 và bảng tuần 1: (a) bổ sung, hoặc (b) bỏ. Câu hỏi phụ (3)-(5) xem reviews/LEC-01.md.
- Gợi ý cho phiên sau: giảng viên trả lời (1)-(2), sửa đề cương mục 8.3 và bài giảng theo lựa chọn, rồi chạy /course-next LEC-01. Lựa chọn (b) cho W17 hoặc W18 dùng lượt sửa cuối cùng trước khi blocked.

## 2026-12-16 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE vòng 3). Git sạch trước phiên (commit 5367f9c); không có quyết định mới của giảng viên về W17/W18. Không chuyển in_progress, không chạy maker/reviewer, không đổi trạng thái. Lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ): (a) đưa vào đề cương mục 8.3 là "đã mở trang gốc, 2026-12-15" rồi giữ nội dung, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]. (2) W18 (NumPy absolute beginners): (a) bổ sung vào đề cương mục 8.3 và bảng tuần 1, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ (3)–(5) xem reviews/LEC-01.md.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 và bài giảng theo lựa chọn → chạy /course-next LEC-01. Chưa có quyết định thì không chạy lại maker.

## 2026-12-16 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE vòng 3). Git sạch trước phiên (commit e0c5747). Không có quyết định mới của giảng viên về W17/W18, nên không chạy maker/reviewer và không đổi trạng thái. Lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ): (a) đưa vào đề cương mục 8.3 là "đã mở trang gốc, 2026-12-15" rồi giữ nội dung, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]. (2) W18 (NumPy absolute beginners): (a) bổ sung vào đề cương mục 8.3 và bảng tuần 1, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ (3)–(5) xem reviews/LEC-01.md.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 và bài giảng theo lựa chọn → chạy /course-next LEC-01. Chưa có quyết định thì không chạy lại maker.

## 2026-12-16 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE vòng 3). Chạy verify.py LEC-01: PASS (0 lỗi). Git sạch trước phiên (commit 8b77355). Không có quyết định mới của giảng viên về W17/W18, nên không chạy maker/reviewer và không đổi trạng thái. Lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ) là căn cứ trái quy định đề cương mục 8.3: (a) đưa vào đề cương là "đã mở trang gốc, 2026-12-15" rồi giữ nội dung, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]. (2) W18 (NumPy absolute beginners) chưa có trong đề cương mục 8.3 và bảng tuần 1: (a) bổ sung, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ (3)–(5) xem reviews/LEC-01.md.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 và bài giảng theo lựa chọn → chạy /course-next LEC-01. Chưa có quyết định thì không chạy lại maker.

## 2026-12-16 14:33 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress. Git sạch trước phiên (commit 2af80ff). Không có quyết định mới của giảng viên về W17/W18 (đề cương mục 8.3 chưa đổi). Không chạy maker/reviewer, không đổi trạng thái. Lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ) là căn cứ trái quy định đề cương mục 8.3: (a) đưa vào đề cương là đã mở trang gốc 2026-12-15 rồi giữ nội dung, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]. (2) W18 (NumPy absolute beginners) chưa có trong đề cương mục 8.3 và bảng tuần 1: (a) bổ sung, hoặc (b) bỏ. Câu hỏi phụ (3)–(5) xem reviews/LEC-01.md.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 và bài giảng theo lựa chọn → chạy /course-next LEC-01. Chưa có quyết định thì không chạy lại maker.

## 2026-12-16 14:34 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE vòng 3). Git sạch trước phiên (commit c3fbaba); đề cương mục 8.3 chưa đổi (W17 vẫn "chưa xác minh", W18 vẫn không có). Không có quyết định mới của giảng viên về W17/W18, nên không chạy lại maker/reviewer và không đổi trạng thái. Lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ): (a) đưa vào đề cương mục 8.3 là "đã mở trang gốc, 2026-12-15" rồi giữ nội dung, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]. (2) W18 (NumPy absolute beginners): (a) bổ sung vào đề cương mục 8.3 và bảng tuần 1, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ (3)–(5) xem reviews/LEC-01.md.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 và bài giảng theo lựa chọn → chạy /course-next LEC-01. Chưa có quyết định thì không chạy lại maker.

## 2026-12-16 14:35 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE vòng 3). Chạy verify.py LEC-01 (không --review): PASS (0 lỗi, 0 cảnh báo). Git sạch trước phiên. Không có quyết định mới của giảng viên về W17/W18 (đề cương mục 8.3 chưa đổi). Không chạy maker/reviewer, không đổi trạng thái. Lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ) là căn cứ trái quy định đề cương mục 8.3: (a) đưa vào đề cương là "đã mở trang gốc, 2026-12-15" rồi giữ nội dung, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]. (2) W18 (NumPy absolute beginners) chưa có trong đề cương mục 8.3 và bảng tuần 1: (a) bổ sung, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ (3)–(5) xem reviews/LEC-01.md.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 và bài giảng theo lựa chọn → chạy /course-next LEC-01. Chưa có quyết định thì không chạy lại maker.

## 2026-12-16 14:36 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE vòng 3). Kiểm tra: đề cương mục 8.3 vẫn ghi W17 "chưa xác minh" và chưa có W18; git sạch trước phiên (commit 078ca97). verify.py LEC-01: PASS (0 lỗi, 0 cảnh báo). Không có quyết định mới của giảng viên, nên không chạy maker/reviewer và không đổi trạng thái. Lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ) là căn cứ trái quy định đề cương mục 8.3: (a) đưa vào đề cương là "đã mở trang gốc, 2026-12-15" rồi giữ nội dung, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]. (2) W18 (NumPy absolute beginners) chưa có trong đề cương mục 8.3 và bảng tuần 1: (a) bổ sung, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ (3)–(5) xem reviews/LEC-01.md.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 và bài giảng theo lựa chọn → chạy /course-next LEC-01. Chưa có quyết định thì không chạy lại maker.

## 2026-12-16 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE vòng 3). Kiểm tra: đề cương mục 8.3 vẫn ghi W17 "chưa xác minh"; W18 vẫn chưa có trong đề cương; git sạch trước phiên (commit 25eb76a). Không có quyết định mới của giảng viên, nên không chạy maker/reviewer và không đổi trạng thái. Lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ): (a) đưa vào đề cương mục 8.3 là "đã mở trang gốc, 2026-12-15" rồi giữ nội dung, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]. (2) W18 (NumPy absolute beginners): (a) bổ sung vào đề cương mục 8.3 và bảng tuần 1, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ (3)–(5) xem reviews/LEC-01.md.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 và bài giảng theo lựa chọn → chạy /course-next LEC-01. Chưa có quyết định thì không chạy lại maker.

## 2026-12-16 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE vòng 3). Kiểm tra: đề cương mục 8.3 vẫn ghi W17 "chưa xác minh", W18 vẫn chưa có; git sạch trước phiên (commit e9c2854). Không có quyết định mới của giảng viên, nên không chạy maker/reviewer và không đổi trạng thái. Lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ): (a) đưa vào đề cương mục 8.3 là "đã mở trang gốc, 2026-12-15" rồi giữ nội dung, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]. (2) W18 (NumPy absolute beginners): (a) bổ sung vào đề cương mục 8.3 và bảng tuần 1, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ (3)–(5) xem reviews/LEC-01.md.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 và bài giảng theo lựa chọn → chạy /course-next LEC-01. Chưa có quyết định thì không chạy lại maker.

## 2026-12-16 14:40 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Kiểm tra: đề cương mục 8.3 (de-cuong-chi-tiet.md:159) vẫn ghi W17 "chưa xác minh", W18 chưa có; reviews/LEC-01.md VERDICT REVISE; verify.py LEC-01 PASS (0 lỗi). Git sạch. Không có quyết định mới của giảng viên nên không chạy maker/reviewer. Lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ): (a) đưa vào đề cương mục 8.3 là "đã mở trang gốc, 2026-12-15" rồi giữ nội dung, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]. (2) W18 (NumPy absolute beginners): (a) bổ sung vào đề cương mục 8.3 và bảng tuần 1, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ (3)–(5) xem reviews/LEC-01.md.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 và bài giảng theo lựa chọn → chạy /course-next LEC-01.

## 2026-12-16 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress. Kiểm tra: git sạch, commit 402466857 là phiên trước; đề cương mục 8.3 (de-cuong-chi-tiet.md:159) vẫn ghi W17 "chưa xác minh", W18 vẫn chưa có. Không có quyết định mới của giảng viên nên không chạy maker/reviewer, không đổi trạng thái. Lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ): (a) đưa vào đề cương mục 8.3 là "đã mở trang gốc, 2026-12-15" rồi giữ nội dung, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]. (2) W18 (NumPy absolute beginners): (a) bổ sung vào đề cương mục 8.3 và bảng tuần 1, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ (3)–(5) xem reviews/LEC-01.md.
- Gợi ý cho phiên sau: chưa có quyết định thì không chạy lại maker (sẽ lặp lại REVISE). Khi có quyết định → sửa đề cương 8.3 và bài giảng → /course-next LEC-01.

## 2026-12-16 — LEC-01 → needs_revision (không đổi, chờ giảng viên)
- Đã làm: /course-next LEC-01. Đọc backlog, course.json, 30 dòng cuối progress, reviews/LEC-01.md (VERDICT REVISE, vòng 3). Git sạch trước phiên (commit 2d0ce19). Không có quyết định mới của giảng viên về W17/W18, nên không chạy maker/reviewer và không đổi trạng thái. Lượt thử giữ 2/3.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) W17 (Colab FAQ) là căn cứ trái quy định đề cương mục 8.3 (de-cuong-chi-tiet.md:159): (a) đưa vào đề cương là "đã mở trang gốc, 2026-12-15" rồi giữ nội dung, hoặc (b) bỏ các khẳng định dựa trên W17, thay bằng [Cần bổ sung tài liệu]. (2) W18 (NumPy absolute beginners) chưa có trong đề cương mục 8.3 và bảng tuần 1: (a) bổ sung, hoặc (b) bỏ các khẳng định dựa trên W18. Câu hỏi phụ (3)–(5) xem reviews/LEC-01.md.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(2) → sửa đề cương mục 8.3 (và bảng tuần 1 nếu chọn (a)) và tuan-01.md theo lựa chọn → chạy /course-next LEC-01. Chưa có quyết định thì không chạy lại maker (sẽ lặp lại REVISE).

## 2026-12-16 — LEC-01 → done
- Đã làm: Giảng viên đã sửa sẵn (chưa commit): W17 đưa vào đề cương mục 8.3 làm căn cứ; W18 bỏ khỏi bài giảng, thay bằng [Cần bổ sung tài liệu]. Maker (lecture-writer) sửa 3 góp ý không-blocking: phương án trắc nghiệm mục 5, điều kiện LAB-01 cho buổi TH, câu "quy định ở mục 9". Verify PASS. Reviewer vòng 4 PASS (reviews/LEC-01.md). verify.py LEC-01 --review exit 0.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) Lõi NumPy có 12 chỗ [Cần bổ sung tài liệu]: chấp nhận tạm, hoặc đưa W18 vào đề cương mục 8.3 và bảng tuần 1 (W18 đã có trong registry, "đã mở trang gốc"). (2) Thời lượng kiểm tra đầu vào: 15 phút (bài giảng) hay 15–20 phút (đề cương mục 1). (3) Công thức tích vô hướng và trung bình ở mục 3.5: giữ kèm nguồn toán hay bỏ. (4) Lịch LAB-01: trước buổi TH nào. (5) Đáp án gợi ý ở mục 7 có nằm trong bản phát cho sinh viên không.
- Góp ý reviewer (chưa sửa, non-blocking): mục 3.4 thêm "bản miễn phí" cho giới hạn 12 giờ; mục 3.1 trích [S01, Module 1.3] cho định nghĩa ở Module 1.1; mục 3.5 "ndarray" trích [S01, Module 1.2] nhưng S01 không có từ này; đề cương mục 5 bảng tuần 1 thêm [W17] (cần giảng viên duyệt).
- Gợi ý cho phiên sau: chạy /course-next để lấy hạng mục kế tiếp sau khi giảng viên trả lời (1)–(5); nếu chọn đưa W18 vào đề cương thì sửa đề cương mục 8.3 trước khi mở lại bài giảng.

## 2026-12-16 — LAB-01 → review (chờ quyết định về cổng phản biện)
- Đã làm: /course-next LAB-01. Maker (lab-designer) tạo curriculum/02-labs/lab-01/ (README, starter, solution, tests). Verify lần 1 PASS (27 passed). Checker lần 1 REVISE (2 blocking: thiếu nhãn Bloom; nhiệm vụ 3 bị tính như bắt buộc trong khi đề cương mục 5.1 coi là tuỳ chọn). Maker sửa lần 2: gắn CLO·Bloom, tách 6 test tuỳ chọn sang tests/test_optional_center_columns.py, đổi câu báo cáo 2 sang affine_transform, một số góp ý non-blocking. Verify lần 2 PASS (27 passed). Checker lần 2: "VERDICT: PASS (có điều kiện)", 0 blocking, 7 non-blocking, điều kiện là verify và pytest đều xanh (đã đạt).
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) `verify.py LAB-01 --review` đang FAIL vì yêu cầu đúng dòng "VERDICT: PASS", còn checker ghi kèm chú thích. Chọn: (a) chạy lại academic-reviewer để có dòng VERDICT: PASS thuần, hoặc (b) giảng viên chấp nhận PASS có điều kiện và cho phép sửa dòng verdict. Không tự sửa verdict của checker. (2) Nhiệm vụ 3 có tính điểm không (đề cương mục 5.1 đang là tuỳ chọn). (3) Hạn nộp; làm tại lớp hay ở nhà. (4) W18 có đưa vào đề cương mục 8.3 và bài giảng tuần 1 không (LEC-01 và LAB-01 đang khác nhau). (5) Bloom của câu báo cáo 3 (đã hạ xuống Bloom 2 cho khớp CLO1). (6) Phiên bản NumPy/pytest để công bố.
- Việc kỹ thuật còn lại: đường dẫn trong báo cáo của maker có tiền tố "/Users/D:/..." (sai, đã kiểm tra thực tế ở D:\...). Thư mục __pycache__/.pytest_cache không còn trong lab-01 khi kiểm tra.
- Gợi ý cho phiên sau: nếu chọn (a) ở mục (1) thì chạy lại academic-reviewer cho LAB-01 rồi verify --review; nếu chọn (b) thì giảng viên sửa dòng verdict hoặc cập nhật verify.py để chấp nhận PASS có điều kiện, rồi set done.

## 2026-12-16 15:00 — SLD-01 → blocked
- Đã làm: /course-next SLD-01. Đọc backlog, course.json, 30 dòng cuối progress. LEC-01 đã done nên phụ thuộc thoả. Tìm công cụ Canva (ToolSearch, 2 lần): không có công cụ nào; Canva không nằm trong danh sách MCP lỗi nên chưa rõ là chưa cấu hình hay chưa kết nối. Theo CLAUDE.md §3, bỏ qua hạng mục slides, đặt blocked. Chưa tạo curriculum/01-lectures/slides/tuan-01.md. Không chạy maker/reviewer.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) Kết nối connector Canva (claude.ai) rồi chạy lại /course-next SLD-01. (2) Brand kit của trường (course.json → canva.brand_kit đang trống).
- Gợi ý cho phiên sau: khi Canva kết nối được, chạy /course-next SLD-01 (slide-designer). Nếu muốn soạn tạm dàn ý slide dạng Markdown làm phương án dự phòng, yêu cầu riêng.

## 2026-12-16 — LEC-02 → needs_revision
- Đã làm: /course-next LEC-02. Maker (lecture-writer) viết curriculum/01-lectures/tuan-02.md; đăng ký W19, W20 (pandas chính thức). Verify PASS (0 lỗi, cảnh báo 9 mục [Cần bổ sung…]). Checker (academic-reviewer) VERDICT: REVISE, 5 blocking (reviews/LEC-02.md). Không quay lại maker trong phiên vì 2/5 blocking chờ quyết định phạm vi. Lượt thử: 1 (checker REVISE).
- Nguồn mới: W19 (pandas 10 minutes), W20 (pandas missing data).
- Vấn đề / việc cần giảng viên quyết: (1) Phạm vi tuần 2: đưa đủ đọc/ghi CSV, ngoại lai và chuẩn hoá vào tuần 2 (cần thêm nguồn), hay dời sang tuần 3 và sửa clo.json cùng đề cương? (2) Cho phép maker đăng ký nguồn mới (Matplotlib, Seaborn, pandas tạo cột, IQR/z-score) qua sources.py? (3) Câu hỏi 7 (rò rỉ dữ liệu) giữ tuần 2 hay chuyển tuần 3? (4) W18 (NumPy) có đưa vào đề cương và trích ở tuần 1 và 2 không? (5) Bộ dữ liệu cho LAB-02 là gì, có khớp ví dụ giả lập không?
- Blocking còn lại (3, 4, 5 là lỗi nội dung maker có thể sửa ngay): thiếu hàm vẽ/ví dụ mục 3.4; thiếu biểu thức tạo cột mục 3.5; câu hỏi 6 dùng cột tong_khieu_nai_moi_thang không có trong Ví dụ 3.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(5) → chạy /course-next LEC-02 (maker sửa theo reviews/LEC-02.md). Không chạy lại maker khi chưa có quyết định về (1), vì phạm vi quyết định nội dung còn lại.

## 2026-12-16 16:20 — LEC-02 → needs_revision (vòng 2)
- Đã làm: /course-next LEC-02. Maker sửa 3 blocking nội dung (mục 3.4 hàm vẽ df.plot, mục 3.5 biểu thức tạo cột, câu hỏi 6 đổi tên cột cho khớp Ví dụ 3), có trích W19. Verify PASS (0 lỗi, 1 cảnh báo: 9 placeholder). Checker vòng 2: VERDICT: REVISE, 4 blocking (reviews/LEC-02.md). Lượt thử: 2. Không chạy thêm vòng maker vì 2 blocking đầu chờ quyết định phạm vi.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) Phạm vi tuần 2: đọc/ghi CSV và ngoại lai/chuẩn hoá giữ ở tuần 2 (cần thêm nguồn) hay dời sang tuần 3 (sửa clo.json và đề cương)? (2) Cho maker đăng ký nguồn mới (Seaborn, histogram/boxplot, IQR/z-score) qua sources.py? (3) Câu 7 (rò rỉ dữ liệu) chuyển sang tuần 3? (4) W18 (NumPy) có đưa vào đề cương mục 8.3 không? (5) Bộ dữ liệu LAB-02 là gì? (6) Đề cương cột Tài liệu tuần 2 cần cập nhật W19/W20 (ngày truy cập 2026-12-16).
- Blocking còn lại: (1)-(2) phạm vi, chờ quyết định; (3) EDA thiếu biểu đồ phân phối/tương quan và Seaborn (cần nguồn mới); (4) câu 7 Bloom 2 nhưng động từ "đánh giá" (Bloom 5) và nội dung thuộc tuần 3.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(6) → chạy /course-next LEC-02. Nếu chọn (1) dời sang tuần 3, cần sửa clo.json và đề cương trước.

## 2026-12-16 15:19 — LEC-02 → needs_revision (chờ giảng viên, chưa chạy vòng 3)
- Đã làm: /course-next LEC-02. Đọc backlog (needs_revision, attempts=2), course.json, reviews/LEC-02.md (REVISE vòng 2, 4 blocking) và verify (PASS, 0 lỗi, 1 cảnh báo: 9 placeholder). Chưa set in_progress và chưa gọi maker: hai blocking lớn (1: đọc/ghi CSV; 2: ngoại lai/chuẩn hoá) và câu hỏi 3 (rò rỉ dữ liệu) cần quyết định phạm vi, chưa có trả lời trong progress. Vòng maker thứ 3 sẽ vẫn bị REVISE vì hai blocking này, nên giữ lượt thử cuối cho khi có quyết định.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) Phạm vi tuần 2: giữ đọc/ghi CSV và ngoại lai/chuẩn hoá ở tuần 2 (cần thêm nguồn), hay dời sang tuần 3 (sửa clo.json và đề cương). (2) Cho maker đăng ký nguồn mới qua sources.py: pandas "Visualization" (histogram, boxplot), Seaborn/Matplotlib cho heatmap tương quan, nguồn IQR/z-score, pandas cho phép chia giữa cột. (3) Câu 7 (rò rỉ dữ liệu, gắn "Bloom 2" nhưng động từ "đánh giá" là Bloom 5): chuyển sang tuần 3 hay giữ với Bloom 5. (4) Bộ dữ liệu cho LAB-02 (đề cương mục 5 và TH 0–10 đang để placeholder). (5) Xác nhận W18 (NumPy) bỏ khỏi tuần 2, đồng nhất với LEC-01. (6) Cho phép sửa đề cương mục 5 (cột Tài liệu tuần 2 cần thêm W19/W20) và thống nhất ngày truy cập W19/W20 (bài giảng ghi 2026-12-15, registry ghi 2026-12-16).
- Việc kỹ thuật non-blocking còn lại (sửa khi maker quay lại): mục 3.5 "cùng số dòng" → "cùng chỉ số (index)"; câu 2 "Phân biệt loc/iloc" Bloom 2 → đổi động từ hoặc nhãn; mục 3.1 tách `df["A"]` khỏi `loc`; mục 2 bỏ "trung bình cộng" khỏi trích [S01, Module 1.2]; Ví dụ 3 "chia cho 0" nêu rõ NaN (0/0) và inf (x/0); Ví dụ 3 bước 2 "chuẩn hoá" → "tính tỉ lệ"; mục 9 tách buổi LT 65–85; mục 8 bỏ hoặc trích S01 Module 1.3.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(6) bằng văn bản (ghi vào mục Vấn đề của nhật ký này hoặc trả lời trực tiếp) → chạy /course-next LEC-02. Nếu chọn (1) dời sang tuần 3, cần sửa clo.json và đề cương trước khi maker chạy. Lượt thử còn lại: 1 (attempts=2/3).

## 2026-12-16 15:20 — LEC-02 → needs_revision (chờ giảng viên, không chạy maker)
- Đã làm: /course-next LEC-02. Đọc backlog (needs_revision, attempts=2), course.json, 30 dòng cuối progress, reviews/LEC-02.md (REVISE vòng 2). Chưa có trả lời mới của giảng viên trong progress hoặc git sau commit 147f195. Không set in_progress và không gọi maker.
- Lý do dừng: blocking 1 (đọc/ghi CSV) và blocking 2 (ngoại lai/chuẩn hoá) cần quyết định phạm vi. Nếu chạy lượt thử thứ 3 khi chưa có quyết định, checker gần như chắc chắn REVISE và hạng mục sẽ chuyển sang blocked (CLAUDE.md §2). Giữ lượt cuối cho sau khi có quyết định.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) Phạm vi tuần 2 (đọc/ghi CSV và ngoại lai/chuẩn hoá): giữ ở tuần 2 và chấp nhận thêm nguồn, hay dời sang tuần 3 rồi sửa clo.json và đề cương. (2) Cho maker đăng ký nguồn mới qua sources.py: Seaborn, histogram/boxplot, IQR/z-score. (3) Câu 7 (rò rỉ dữ liệu): chuyển sang tuần 3, hoặc giữ tuần 2 với động từ Bloom 5 ("đánh giá") và sửa nhãn Bloom 2. (4) Xác nhận W18 (NumPy) bỏ khỏi tuần 2, đồng nhất với LEC-01. (5) Bộ dữ liệu cho LAB-02 là gì (đề cương mục 5 và TH 0–10 đang để placeholder). (6) Cho phép cập nhật đề cương mục 5 (cột Tài liệu tuần 2 cần W19/W20) và thống nhất ngày truy cập W19/W20 (bài giảng ghi 2026-12-15, registry ghi 2026-12-16).
- Việc maker có thể làm ngay khi quay lại (không phụ thuộc quyết định): sửa phần Bloom của câu 7 (đổi động từ hoặc nhãn), và các góp ý non-blocking 8, 11, 14 trong reviews/LEC-02.md.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(6), rồi chạy /course-next LEC-02. Lượt thử còn lại: 1 (attempts=2/3). Nếu lượt này vẫn REVISE thì hạng mục chuyển sang blocked.

## 2026-12-16 15:22 — LEC-02 → needs_revision (chờ giảng viên, không chạy maker)
- Đã làm: /course-next LEC-02. Đọc backlog (needs_revision, attempts=2), course.json, 30 dòng cuối progress, reviews/LEC-02.md, git status (sạch, HEAD dfd405e). Chưa có trả lời mới của giảng viên trong progress hoặc git. Không set in_progress và không gọi maker.
- Nguồn mới: không.
- Lý do dừng: blocking 1 (đọc/ghi CSV) và blocking 2 (ngoại lai/chuẩn hoá, mục 3.3) cần quyết định phạm vi. Nếu chạy lượt thử cuối khi chưa có quyết định, checker gần như chắc chắn REVISE và hạng mục sẽ chuyển sang blocked (CLAUDE.md §2).
- Vấn đề / việc cần giảng viên quyết: vẫn là câu 1–6 trong reviews/LEC-02.md (phạm vi tuần 2; cho phép đăng ký nguồn EDA/ngoại lai/chuẩn hoá; câu 7 rò rỉ dữ liệu chuyển tuần 3 hay giữ Bloom 5; bộ dữ liệu cho LAB-02; xác nhận bỏ NumPy khỏi tuần 2; cho phép sửa đề cương mục 5 và thống nhất ngày truy cập W19/W20).
- Gợi ý cho phiên sau: giảng viên trả lời 1–6, rồi chạy /course-next LEC-02. Lượt thử còn lại: 1 (attempts=2/3). Nếu chọn dời phạm vi sang tuần 3, sửa clo.json và đề cương trước khi maker chạy.

## 2026-12-16 15:23 — LEC-02 → needs_revision (chờ giảng viên, không chạy maker)
- Đã làm: /course-next LEC-02. Đọc backlog (needs_revision, attempts=2), course.json, 30 dòng cuối progress. Chưa có trả lời mới của giảng viên trong progress. Không set in_progress, không gọi maker, không tăng lượt thử.
- Nguồn mới: không.
- Lý do dừng: blocking (1) phạm vi đọc/ghi CSV và (2) ngoại lai/chuẩn hoá cần quyết định phạm vi; nếu chạy lượt cuối khi chưa có quyết định, checker gần như chắc chắn REVISE và hạng mục chuyển sang blocked (CLAUDE.md §2).
- Vấn đề / việc cần giảng viên quyết: câu 1–6 trong reviews/LEC-02.md (phạm vi tuần 2; cho phép đăng ký nguồn EDA/ngoại lai/chuẩn hoá; câu 7 rò rỉ dữ liệu chuyển tuần 3 hay giữ Bloom 5; bộ dữ liệu LAB-02; xác nhận bỏ NumPy khỏi tuần 2; cho phép sửa đề cương mục 5 và thống nhất ngày truy cập W19/W20).
- Gợi ý cho phiên sau: giảng viên trả lời 1–6, rồi chạy /course-next LEC-02. Lượt thử còn lại: 1 (attempts=2/3). Nếu chọn dời phạm vi sang tuần 3, sửa clo.json và đề cương trước khi maker chạy.

## 2026-12-16 15:30 — LEC-02 → needs_revision (chờ giảng viên, không chạy maker)
- Đã làm: /course-next LEC-02. Đọc backlog (needs_revision, attempts=2), course.json, 30 dòng cuối progress, reviews/LEC-02.md, git log (HEAD 59e5761; chưa có trả lời mới của giảng viên). Chạy verify.py LEC-02: PASS, 0 lỗi, 1 cảnh báo (9 placeholder). Không set in_progress, không gọi maker, không tăng lượt thử.
- Nguồn mới: không.
- Lý do dừng: blocking 1 (đọc/ghi CSV) và blocking 2 (ngoại lai/chuẩn hoá) là quyết định phạm vi tuần 2, chưa có trả lời. Lượt thử còn lại là 1; chạy khi chưa có quyết định thì checker gần như chắc chắn REVISE và hạng mục chuyển sang blocked (CLAUDE.md §2).
- Vấn đề / việc cần giảng viên quyết: câu 1–6 trong reviews/LEC-02.md: (1) phạm vi tuần 2 (đọc/ghi CSV, ngoại lai/chuẩn hoá): giữ và thêm nguồn, hay dời sang tuần 3 rồi sửa clo.json và đề cương; (2) cho phép đăng ký nguồn mới qua sources.py (pandas Visualization, Seaborn/Matplotlib, IQR/z-score); (3) câu 7 rò rỉ dữ liệu: chuyển tuần 3 hay giữ Bloom 5; (4) bộ dữ liệu cho LAB-02; (5) xác nhận bỏ NumPy khỏi tuần 2; (6) cho phép sửa đề cương mục 5 và thống nhất ngày truy cập W19/W20.
- Gợi ý cho phiên sau: giảng viên trả lời 1–6 rồi chạy /course-next LEC-02. Lượt cuối có thể sửa luôn các góp ý không phụ thuộc quyết định (Bloom câu 2 và 7, mục 2, 3.1, Ví dụ 3, mục 9). Nếu lượt cuối vẫn REVISE thì hạng mục chuyển sang blocked.

## 2026-12-16 15:25 — LEC-02 → needs_revision (chờ giảng viên, không chạy maker)
- Đã làm: /course-next LEC-02. Đọc backlog (needs_revision, attempts=2), course.json, 30 dòng cuối progress, git log (HEAD 647be14; các commit gần nhất chỉ là nhật ký, không có trả lời mới của giảng viên). Chạy verify.py LEC-02: PASS, 0 lỗi, 1 cảnh báo (9 placeholder). Không set in_progress, không gọi maker, không tăng lượt thử.
- Nguồn mới: không.
- Lý do dừng: blocking 1 (đọc/ghi CSV) và blocking 2 (ngoại lai/chuẩn hoá) là quyết định phạm vi tuần 2, chưa có trả lời. Lượt thử còn lại là 1; chạy khi chưa có quyết định thì checker gần như chắc chắn REVISE và hạng mục chuyển sang blocked (CLAUDE.md §2).
- Vấn đề / việc cần giảng viên quyết: câu 1–6 trong reviews/LEC-02.md: (1) phạm vi tuần 2 (đọc/ghi CSV, ngoại lai/chuẩn hoá): giữ và thêm nguồn, hay dời sang tuần 3 rồi sửa clo.json và đề cương; (2) cho phép đăng ký nguồn mới qua sources.py (pandas Visualization, Seaborn/Matplotlib, IQR/z-score); (3) câu 7 rò rỉ dữ liệu: chuyển tuần 3 hay giữ Bloom 5; (4) bộ dữ liệu cho LAB-02; (5) xác nhận bỏ NumPy khỏi tuần 2; (6) cho phép sửa đề cương mục 5 và thống nhất ngày truy cập W19/W20.
- Gợi ý cho phiên sau: giảng viên trả lời 1–6, rồi chạy /course-next LEC-02. Lượt cuối có thể sửa luôn các góp ý không phụ thuộc quyết định (Bloom câu 2 và 7, mục 2, 3.1, Ví dụ 3, mục 9). Nếu lượt cuối vẫn REVISE thì hạng mục chuyển sang blocked.

## 2026-12-16 15:40 — LEC-02 → needs_revision (chờ giảng viên, không chạy maker)
- Đã làm: /course-next LEC-02. Đọc backlog (needs_revision, attempts=2), course.json, 30 dòng cuối progress, git log (HEAD a72c197, cây làm việc sạch), reviews/LEC-02.md. Chạy verify.py LEC-02: PASS, 0 lỗi, 1 cảnh báo (9 placeholder). Không set in_progress, không gọi maker, không tăng lượt thử.
- Nguồn mới: không.
- Lý do dừng: blocking 1 (đọc/ghi CSV) và blocking 2 (ngoại lai/chuẩn hoá) là quyết định phạm vi của giảng viên, chưa có trả lời trong progress, reviews hay git. Lượt thử còn lại là 1; chạy maker lúc này gần như chắc chắn REVISE và hạng mục sẽ chuyển sang blocked (CLAUDE.md §2).
- Vấn đề / việc cần giảng viên quyết: câu 1–6 trong reviews/LEC-02.md: (1) phạm vi tuần 2 (đọc/ghi CSV, ngoại lai/chuẩn hoá): giữ và thêm nguồn, hay dời sang tuần 3 rồi sửa clo.json và đề cương; (2) cho phép đăng ký nguồn mới qua sources.py (pandas Visualization, Seaborn/Matplotlib, IQR/z-score); (3) câu 7 rò rỉ dữ liệu: chuyển tuần 3 hay giữ Bloom 5; (4) bộ dữ liệu cho LAB-02; (5) xác nhận bỏ NumPy khỏi tuần 2; (6) cho phép sửa đề cương mục 5 và thống nhất ngày truy cập W19/W20.
- Gợi ý cho phiên sau: giảng viên trả lời 1–6, rồi chạy /course-next LEC-02. Có thể sửa ngay không cần quyết định: nhãn Bloom câu 2 và 7, mục 3.5 (ghép theo chỉ số), mục 2 (trích S01 "trung bình cộng"), Ví dụ 3 ("chuẩn hoá" → "tỉ lệ"). Lượt cuối nên dùng khi đã có quyết định; nếu vẫn REVISE thì hạng mục chuyển sang blocked.

## 2026-12-16 15:28 — LEC-02 → needs_revision (chờ giảng viên, không chạy maker)
- Đã làm: /course-next LEC-02. Đọc backlog (needs_revision, attempts=2), course.json, 30 dòng cuối progress, reviews/LEC-02.md (VERDICT REVISE, lần 2). Không set in_progress, không gọi maker, không tăng lượt thử.
- Nguồn mới: không.
- Lý do dừng: lượt thử còn lại là 1 (attempts=2/3). Blocking 1 (đọc/ghi CSV), blocking 2 (ngoại lai/chuẩn hoá) và câu 7 (rò rỉ dữ liệu) là quyết định phạm vi/dữ liệu của giảng viên, không thể giải bằng maker nếu không đổi clo.json và đề cương. Chạy lượt cuối lúc này gần như chắc chắn REVISE và hạng mục chuyển sang blocked (CLAUDE.md §2).
- Vấn đề / việc cần giảng viên quyết: câu 1–6 trong reviews/LEC-02.md. Đề xuất mặc định của phiên này nếu giảng viên đồng ý: (1) giữ đọc/ghi CSV và ngoại lai/chuẩn hoá trong tuần 2, đăng ký nguồn pandas "Getting data in/out", "Visualization", IQR/z-score qua sources.py; (2) cho phép đăng ký nguồn mới; (3) chuyển câu 7 sang tuần 3; (4) chọn một bộ dữ liệu công khai cho LAB-02 và đồng bộ với bài giảng; (5) xác nhận bỏ NumPy khỏi tuần 2; (6) cho phép sửa đề cương mục 5 và thống nhất ngày truy cập W19/W20 (registry ghi 2026-12-16).
- Gợi ý cho phiên sau: giảng viên trả lời 1–6 (hoặc đồng ý mặc định trên), cập nhật clo.json/đề cương nếu dời phạm vi, rồi chạy /course-next LEC-02. Lượt cuối nên dùng khi đã có quyết định; nếu vẫn REVISE thì hạng mục chuyển sang blocked.

## 2026-12-16 15:29 — LEC-02 → needs_revision (chờ giảng viên, không chạy maker)
- Đã làm: /course-next LEC-02. Đọc backlog (needs_revision, attempts=2), course.json, 30 dòng cuối progress, reviews/LEC-02.md (VERDICT REVISE, lần 2), git log (HEAD 25225bf; các commit gần nhất chỉ là nhật ký, không có trả lời mới của giảng viên). Chạy verify.py LEC-02: PASS, 0 lỗi, 1 cảnh báo (9 placeholder). Không set in_progress, không gọi maker, không tăng lượt thử.
- Nguồn mới: không.
- Lý do dừng: blocking 1 (đọc/ghi CSV), blocking 2 (ngoại lai/chuẩn hoá) và câu 7 (rò rỉ dữ liệu, Bloom 5 hay chuyển tuần 3) là quyết định phạm vi của giảng viên. Lượt thử cuối còn 1 (attempts=2/3). Chạy maker lúc này gần như chắc chắn REVISE và hạng mục sẽ chuyển sang blocked (CLAUDE.md §2).
- Vấn đề / việc cần giảng viên quyết: câu 1–6 trong reviews/LEC-02.md. Đề xuất mặc định của phiên này nếu giảng viên đồng ý: (1) giữ đọc/ghi CSV và ngoại lai/chuẩn hoá trong tuần 2, đăng ký nguồn pandas "Getting data in/out", "Visualization", IQR/z-score qua sources.py; (2) cho phép đăng ký nguồn mới; (3) chuyển câu 7 sang tuần 3; (4) chọn một bộ dữ liệu công khai cho LAB-02 và đồng bộ với bài giảng; (5) xác nhận bỏ NumPy khỏi tuần 2; (6) cho phép sửa đề cương mục 5 và thống nhất ngày truy cập W19/W20.
- Gợi ý cho phiên sau: giảng viên trả lời 1–6 (hoặc đồng ý mặc định trên), cập nhật clo.json/đề cương nếu dời phạm vi, rồi chạy /course-next LEC-02. Lượt cuối nên dùng khi đã có quyết định; nếu vẫn REVISE thì hạng mục chuyển sang blocked.

## 2026-12-17 — Giảng viên đồng ý đề xuất mặc định (gỡ chặn LEC-02)
- Quyết định của giảng viên (đồng ý toàn bộ đề xuất mặc định):
  (1) Giữ đọc/ghi CSV và ngoại lai/chuẩn hoá trong tuần 2, không dời. Đăng ký nguồn qua `sources.py`: pandas "Getting data in/out", "Visualization", và nguồn IQR/z-score (ưu tiên pandas `quantile` hoặc scikit-learn `StandardScaler`/`MinMaxScaler`). Chỉ dùng nguồn đã mở trang gốc.
  (2) Cho phép đăng ký nguồn mới cho các mục trên.
  (3) Câu 7 (rò rỉ dữ liệu khi điền khuyết trước khi chia tập) chuyển sang tuần 3. Xoá khỏi mục 7 của tuần 2, không giữ Bloom 5.
  (4) Bộ dữ liệu LAB-02: chọn một bộ dữ liệu công khai, có nguồn đã mở trang gốc; đồng bộ mục 9 TH 0–10 của bài giảng và đề cương mục 5. Thay `df` giả lập bằng dữ liệu này khi có thể.
  (5) Xác nhận: NumPy đã bỏ khỏi tuần 2, đồng nhất với LEC-01.
  (6) Cho phép sửa đề cương mục 5. Thống nhất ngày truy cập W19/W20 = 2026-12-16 (theo registry).
- Lượt thử còn lại: 1 (attempts=2/3). Maker cần xử lý blocking 1–4 trong reviews/LEC-02.md theo các quyết định trên, kể cả góp ý non-blocking 8, 11, 14 và sửa nhãn Bloom câu 2.

## 2026-12-17 07:43 — LEC-02 → blocked (hết 3 lượt thử)
- Đã làm: /course-next LEC-02 sau khi giảng viên gỡ chặn. Maker lượt 3 viết lại tuan-02.md, cập nhật de-cuong mục 5 tuần 2, đăng ký nguồn W21–W25 (đã mở trang gốc). verify.py LEC-02: PASS (0 lỗi, 7 placeholder cảnh báo). Checker academic-reviewer: REVISE, 3 blocking.
- Nguồn mới: W21 (pandas IO), W22 (pandas visualization), W23 (DataFrame.quantile), W24 (StandardScaler), W25 (UCI Student Performance).
- Vấn đề / việc cần giảng viên quyết:
  (1) Số dòng dataset: bài ghi 649 dòng cho student-mat.csv. Checker cho rằng student-mat có ~395 dòng, 649 là student-por; cần kiểm tra len(df) trước khi sửa. Registry W25 ghi 649 cho cả bộ.
  (2) Series.quantile: W23 chỉ hỗ trợ DataFrame.quantile, nhưng Ví dụ 4 dùng trên Series. Cần sửa ví dụ hoặc đăng ký nguồn cho Series.quantile.
  (3) Biểu đồ tương quan (mục 3.5, TH 0–10) chưa có nguồn: giữ (đăng ký nguồn) hay bỏ khỏi TH tuần 2.
  (4) 7 chỗ [Cần bổ sung tài liệu]: hệ số 1,5 của IQR, ddof, heatmap, phép chia giữa Series, isna().sum(), chia cho 0, bảng lỗi thường gặp.
  (5) Bộ dữ liệu LAB-02: không có giá trị khuyết; cần quyết có tạo khuyết nhân tạo (ghi rõ) hay không.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(3), sau đó đặt lại hạng mục để maker có lượt mới (quyết định của giảng viên, không tự chạy tiếp).

## 2026-12-17 — LEC-03 → needs_revision (lượt thử 2/3, dừng sau 1 vòng sửa trong phiên)
- Đã làm: /course-next LEC-03. Đọc backlog (todo, phụ thuộc SYL-01 đã done), course.json, 30 dòng cuối progress. Maker lecture-writer viết tuan-03.md (verify PASS, 2 placeholder). Checker lượt 1: REVISE, 3 blocking. Maker sửa lượt 2 (tập dev, Câu 7, Gradient Descent, nhiều góp ý non-blocking; thêm nguồn W29). Verify PASS. Checker lượt 2: REVISE, còn 1 blocking.
- Nguồn mới: W29 (scikit-learn, Decision Trees, mục 1.10, truy cập 2026-12-17).
- Vấn đề / việc cần giảng viên quyết: không có quyết định phạm vi bắt buộc. Blocking còn lại là lỗi căn chỉnh Bloom, maker tự sửa được.
- Còn placeholder: ngưỡng đạt học phần của trường (Ví dụ 2); nguồn Accuracy khi lớp mất cân bằng (mục 5); phụ thuộc StandardScaler tuần 2 (chờ LEC-02 xác nhận).
- Gợi ý cho phiên sau: /course-next LEC-03 (lượt thử cuối). Maker sửa mục 1 bullet 6 và Câu 7 mục 7 theo reviews/LEC-03.md: hạ yêu cầu xuống Bloom 3 (chỉ tính và chọn chỉ số trên ma trận cho sẵn, bỏ lập luận chi phí) hoặc đổi nhãn CLO khác (kiểm tra clo.json). Nếu lượt cuối vẫn REVISE, hạng mục chuyển sang blocked.

## 2026-12-17 — LEC-03 → blocked (hết 3 lượt thử)
- Đã làm: /course-next LEC-03 lượt 3. Maker sửa blocking 1 theo phương án (a) giữ Bloom 3 cho CLO2: Mục 1 bullet 6 đổi thành hoạt động Vận dụng; Câu 7 và đáp án chỉ tính và so sánh Precision/Recall, bỏ lập luận chi phí FP/FN; đồng bộ Ví dụ 2, Tóm tắt và kế hoạch thực hành. verify.py LEC-03: PASS (0 lỗi, 1 cảnh báo: 2 placeholder `[Cần bổ sung]`). Checker academic-reviewer lượt 3: REVISE, 1 blocking.
- Blocking còn lại: Câu 6 (mục 7) và hoạt động tính tay 2 bước cập nhật (kế hoạch lên lớp) gắn CLO1 Bloom 3, nhưng CLO1 trong `curriculum/00-syllabus/clo.json` là Hiểu (bloom_level 2). Đã đối chiếu lại clo.json: blocking này đúng.
- Nguồn mới: không có ở lượt này.
- Vấn đề / việc cần giảng viên quyết:
  (1) Sửa Câu 6 và hoạt động tính tay xuống Bloom 2 (khuyến nghị, không đổi đề cương), hay giữ Bloom 3 và đổi CLO (tuần 3 có thể cần CLO khác), hay nâng Bloom của CLO1 trong clo.json (đổi đề cương, chốt ở cổng SYL-01).
  (2) Đáp án tham khảo (mục 7) nằm trong file bài giảng: tách ra tài liệu riêng hay giữ với ghi chú "chỉ dành cho giảng viên".
  (3) Ví dụ 2 và mục 5 còn placeholder (ngưỡng đạt học phần; nguồn Accuracy khi lớp mất cân bằng).
  (4) Mục 2 phụ thuộc nội dung tuần 2 (StandardScaler). LEC-02 đang blocked; cần chốt trước khi duyệt LEC-03.
  (5) Non-blocking 2–12 trong reviews/LEC-03.md chưa xử lý hết (lượt sửa chỉ được giao blocking 1).
- Gợi ý cho phiên sau: giảng viên chọn phương án (1). Hạng mục đã hết lượt thử, nên cần quyết định của giảng viên để đặt lại (set LEC-03 needs_revision hoặc todo) trước khi chạy /course-next LEC-03 tiếp.

## 2026-12-17 — LEC-04 → todo (chặn hạ tầng: subagent bị từ chối Bash)
- Đã làm: /course-next LEC-04. Đọc backlog, course.json, 30 dòng cuối progress. Set in_progress. Maker lecture-writer lượt 1 và lượt 2 đều bị từ chối quyền Bash ngay lệnh đầu tiên, nên không tạo file nào. Điều phối viên (phiên chính) chạy Bash được: `verify.py LEC-04` báo đúng 1 lỗi (thiếu tuan-04.md). Đã đặt lại LEC-04 về todo, chưa tăng số lần thử.
- Nguồn mới: không có.
- Vấn đề / việc cần giảng viên quyết: cấp quyền Bash cho subagent (lệnh `python scripts/...` từ thư mục gốc môn) rồi chạy lại. Chưa có quyết định phạm vi nào.
- Gợi ý cho phiên sau: /course-next LEC-04. Nội dung cần lấy: CLO1–CLO2 từ clo.json (kiểm tra Bloom), tuần 4 đề cương (LT 2 giờ, TH 2 giờ, Fashion-MNIST), nguồn PyTorch chính thức đăng ký qua sources.py (W..), không dùng NotebookLM vì chưa xác thực.

## 2026-12-17 — LEC-04 → needs_revision (lượt thử 2/3, dừng sau 1 vòng sửa trong phiên)
- Đã làm: /course-next LEC-04 (phiên thứ hai). Đọc backlog, course.json, 30 dòng cuối progress. Maker lecture-writer lượt 1 tạo tuan-04.md (verify PASS, 2 placeholder). Checker lượt 1: REVISE, 5 blocking (gán nguồn sai: 60.000 mẫu và 16×4×4 gán W35; Câu 6 zero_grad sai; dấu hiệu overfitting gán S01 Module 1.3; gradient ReLU/Sigmoid gán W36/W37). Maker sửa một vòng: xử lý cả 5 blocking và non-blocking, ghi phản hồi trong reviews/LEC-04.md. verify.py LEC-04: PASS (0 lỗi, 6 placeholder). Checker lượt 2: REVISE, còn 3 blocking.
- Nguồn mới: không có ở phiên này. Lượt maker đầu đã đăng ký W30–W37 (PyTorch chính thức).
- Vấn đề / việc cần giảng viên quyết: (1) lab cố định Fashion-MNIST hay cho chọn CIFAR-10; (2) dấu hiệu đường cong loss: chấp nhận kiến thức phổ thông với nhãn [Cần bổ sung] hay chỉ định nguồn; (3) Softmax và CrossEntropyLoss dạy tuần 4 hay dời sang tuần 5/LAB-04; (4) bộ tối ưu chuẩn cho Câu 6 (SGD hay Adam).
- Còn lại (blocking chưa sửa): Ví dụ 1 ghi sigmoid nén về ~0,5 nhưng đề bài tính σ(-3)≈0,047 và σ(2)≈0,881; đáp án Câu 6(a) chỉ đúng với SGD thuần; Ví dụ 4 Bước 1 vẫn gắn [S01, Module 1.3] cho dấu hiệu overfitting. Non-blocking: chỉ dẫn "so sánh hai giá trị η trong mục 3.2" sai (hai η nằm ở Ví dụ 2 và Câu 6 Tuần 3); [W32] không hỗ trợ Mục tiêu 4; LAB-04 chưa tồn tại.
- Gợi ý cho phiên sau: /course-next LEC-04 (còn 1 lượt thử). Maker sửa 3 blocking trên theo reviews/LEC-04.md. Cần chạy verify.py LEC-04 từ phiên chính (subagent bị từ chối Bash). Nếu lượt sau vẫn REVISE thì hạng mục chuyển blocked.

## 2026-12-17 — LEC-04 → blocked (hết 3 lượt thử)
- Đã làm: /course-next LEC-04 lượt 3 (cuối). Maker lecture-writer sửa 3 blocking của lượt 2 (sigmoid Ví dụ 1; Câu 6(a) về bộ tối ưu; Ví dụ 4 Bước 1 gắn nguồn overfitting) và một số non-blocking (chỉ dẫn η, [W32], §3.3, đáp án Câu 1–3, 5, 7). verify.py LEC-04: PASS (0 lỗi, 1 cảnh báo, 7 placeholder). Checker academic-reviewer lượt 3: REVISE, 1 blocking, 6 non-blocking.
- Blocking còn lại: Câu 6(a) đáp án mẫu (reviews/LEC-04.md). zero_grad() mặc định đặt grad=None, nên SGD và Adam đều không cập nhật w như đáp án nói; Adam chỉ đổi trọng số khi set_to_none=False. Cần tách hai nhánh trong đáp án và bỏ câu "giả định của bộ tối ưu nêu trong câu hỏi".
- Nguồn mới: không có ở lượt này.
- Vấn đề / việc cần giảng viên quyết:
  (1) Câu 6(a) dạy hành vi mặc định (set_to_none=True) hay cả hai cài đặt?
  (2) Đường cong loss (overfitting): giữ placeholder hay đăng ký nguồn cụ thể?
  (3) Câu 4 có giữ placeholder trong đề sinh viên không?
  (4) Lab cố định Fashion-MNIST hay cho chọn CIFAR-10? (LAB-04 chưa tồn tại)
  (5) Softmax và CrossEntropyLoss dạy tuần 4 hay dời sang tuần 5/LAB-04.
  (6) Giảng viên chạy lại verify.py và đoạn mã kiểm chứng Câu 6(a) trên máy có PyTorch. Phiên này không chạy được mã PyTorch.
- Gợi ý cho phiên sau: giảng viên chốt câu hỏi (1), sau đó đặt lại LEC-04 về todo (hoặc needs_revision) để maker sửa tách nhánh Câu 6(a). Hết lượt thử nên cần quyết định của giảng viên trước khi chạy /course-next LEC-04 tiếp.

## 2026-12-17 08:27 — LEC-05 → needs_revision (lượt thử 1/3; dừng sau 1 vòng sửa trong phiên)
- Đã làm: /course-next LEC-05. Maker lecture-writer tạo curriculum/01-lectures/tuan-05.md (verify PASS, 2 placeholder Q/K/V). Checker lượt 1: REVISE, 2 blocking (Ví dụ 1 trỏ "câu hỏi 4" sai; Bloom hoạt động vượt CLO1 = Hiểu). Maker sửa một vòng: thêm câu 8 về vòng BPE thứ ba, hạ Bloom các hoạt động về 2, ghi phản hồi trong reviews/LEC-05.md. verify.py: PASS. Checker lượt 2: REVISE, còn 1 blocking mới: mục 9 bảng thực hành (dòng 228–231) vẫn gắn CLO1 cho 2 hoạt động Bloom 3, mâu thuẫn với dòng 224. Non-blocking: N-A (ghi rõ 20 > 17 > 16 trong Ví dụ 1), N-B (W39 không nói tiếng Việt), N-C (chi phí tỷ lệ số token thiếu nguồn), N-D.
- Nguồn mới: W38 (Attention Is All You Need, arXiv abstract), W39 (HF Tokenizer summary), W40 (arXiv 1706.03762 HTML), W41 (PyTorch nn.Embedding). Đăng ký bằng sources.py từ maker lượt 1. NotebookLM chưa xác thực (authenticated=false), nên không có nguồn N; Perplexity trả 401, dùng WebFetch làm phương án dự phòng.
- Vấn đề / việc cần giảng viên quyết:
  (1) Nguồn cho phép chiếu tuyến tính tạo Q, K, V từ embedding (placeholder ở mục 2 và 3); hiện chưa có nguồn đã đăng ký.
  (2) Quiz 2, lab độ tương đồng embedding và câu hỏi so sánh CNN/Transformer/Diffusion có trong đề cương tuần 5 nhưng chưa có chỗ trong buổi học. Giữ hay dời?
  (3) Mục 8.3 đề cương cần bổ sung W38–W41 (hoặc để bài giảng tự quản lý nguồn)?
  (4) CLO1 Bloom 2 (Hiểu) trong clo.json: xác nhận không nâng lên Vận dụng. Nếu giữ, hoạt động tự lập BPE/attention phải chuyển sang LAB-05.
- Gợi ý cho phiên sau: /course-next LEC-05 (còn 2 lượt thử). Maker sửa mục 9 (dòng 228–231) theo reviews/LEC-05.md, đóng N-A..N-C, rồi chạy phản biện lại. Nếu giảng viên trả lời câu hỏi (1)–(4) thì đưa vào prompt maker.

## 2026-12-17 09:10 — LAB-02 → done
- Đã làm: /course-next LAB-02. Maker lab-designer lượt 1 tạo curriculum/02-labs/lab-02/ (README, starter, solution, tests: 19 test bắt buộc + 6 tuỳ chọn). Verify lượt 1 PASS (25 passed); checker lượt 1 REVISE, 3 blocking (nhiệm vụ 3 bị tính như bắt buộc; mục tiêu loc/iloc không có bằng chứng đánh giá; trích dẫn W19/W20 không khớp nguồn). Maker sửa lượt 2 cả 3 blocking (đổi sang marker [Cần bổ sung tài liệu] cho khẳng định không có nguồn; thêm loc/iloc vào notebook bước 1 và rubric C). Verify lượt 2 PASS (25 passed). Checker lượt 2: PASS (có điều kiện), 0 blocking, 2 non-blocking mới (note W19 thiếu quy tắc đầu mút lát cắt; note W23 thiếu nội suy tuyến tính). verify.py LAB-02 --review: PASS. Set done.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) Thời lượng: nhiệm vụ 1–2 + EDA + khuyết nhân tạo + 3 câu báo cáo ước 100 phút, vượt 95 phút của kế hoạch lên lớp LEC-02; chọn chuyển một phần về nhà. (2) Có phát hành thư mục solution/ cho học viên không; nếu có, đổi mặc định LAB_TARGET trong conftest. (3) Pipeline điền khuyết toàn bảng trước khi chia train/test: đã ghi trong README là chỉ dùng cho EDA; xác nhận. (4) Nhiệm vụ 3 có cộng điểm khuyến khích không (mặc định không). (5) Cách nộp, hạn nộp, phiên bản pandas/numpy/pytest còn placeholder. (6) Có cần đáp án gợi ý câu báo cáo 1–3 trong bộ chấm không. (7) Ý nghĩa cột G1, G2, G3 của UCI còn [Cần bổ sung] (đăng ký từ W25 bằng mô tả chính thức). (8) Chưa xoá __pycache__ và .pytest_cache trong lab-02 (lệnh xoá bị từ chối quyền; cần xoá trước khi commit).
- Gợi ý cho phiên sau: /course-next để lấy hạng mục kế tiếp (LAB-03 hoặc SLD-02 tuỳ phụ thuộc). Non-blocking 2 (note W21) và 1 (Sniffer) của lượt 1 cần sửa trong sources.py nếu muốn.

## 2026-12-17 — SLD-02 → blocked (Canva không kết nối)
- Đã làm: /course-next SLD-02. Maker slide-designer lập dàn ý 24 slide tại curriculum/01-lectures/slides/tuan-02.md (lấy từ tuan-02.md, giữ trích dẫn S01/W19–W25, giữ mã Python, đánh dấu công thức/Mermaid cần chèn hình). Không tạo được thiết kế Canva: ToolSearch "canva" và "mcp__claude_ai_Canva__" đều không có công cụ (thử 2 lần). verify.py SLD-02: FAIL (thiếu artifact_url). Theo CLAUDE.md §3, slides bị chặn → blocked; không chạy checker vì chưa có sản phẩm hoàn chỉnh.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) Kết nối lại connector Canva trên claude.ai rồi chạy lại /course-next SLD-02. (2) Slide 3 của dàn ý còn 2 ý (dưới mức 3–5 ý). (3) Đã kiểm tra: các ô ghi chú "[chèn hình]" cần thiết kế hình khi làm trên Canva. (4) Brand kit trống trong course.json.
- Gợi ý cho phiên sau: khi Canva kết nối, gọi slide-designer để tạo deck từ dàn ý, ghi artifact_url, rồi verify → review. Có thể tiếp tục các hạng mục không phụ thuộc Canva (LAB-03, LEC-06) — chọn qua backlog.py next nếu cần.

## 2026-12-17 09:36 — LAB-03 → blocked (hết 3 lượt thử)
- Đã làm: /course-next LAB-03. Maker lab-designer lượt 1 tạo curriculum/02-labs/lab-03/ (README, starter, solution, tests, notebook khung, đáp án báo cáo). Verify PASS (solution 28 passed). Checker lượt 1: REVISE, 5 blocking (CLO nhiệm vụ 1–2 lệch; Bloom 4–5 gắn CLO2 Bloom 3; khối lượng vượt thời lượng; thiếu notebook khung/đáp án; NGUONG chưa định nghĩa). Maker lượt 2 sửa cả 5; verify PASS. Checker lượt 2: REVISE, 2 blocking (câu báo cáo 3 Bloom 4 vượt CLO2; README mục 4 chưa tách lớp/về nhà). Maker lượt 3 (cuối) sửa cả 2; verify PASS. Checker lượt 3: REVISE, 1 blocking (ô import lab03 không có điều kiện trong starter/LAB03-khung.ipynb, lỗi ModuleNotFoundError khi thiếu lab03.py hoặc chạy trên Colab). Hết 3 lượt thử nên đặt blocked.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) NGUONG = 10 có căn cứ quy chế nào không; sau khi chốt, ghi tỉ lệ nhãn 1 kỳ vọng. (2) Có đưa G1, G2 vào X không. (3) Hạn nộp bản hoàn chỉnh, cách nộp (file riêng hay zip), nhiệm vụ 3 có cộng điểm không. (4) CLO1 chỉ đo qua 5 test diagnose_fit trong tiêu chí A, không có điểm riêng: có chấp nhận không. (5) Với Colab, lớp có phát lab03.py cùng notebook không (quyết định cách sửa blocking import). (6) Phiên bản scikit-learn, pandas, pytest để điền README mục 2. (7) diagnose_fit và tinh_trang dùng Accuracy hay F1. (8) Chấp nhận đáp án chưa có số kỳ vọng đến khi có student-mat.csv không. (9) CLO của bước 5 lệch giữa README (CLO1) và tuan-03.md mục 9 (CLO2): chọn một.
- Chưa xác minh do quyền Bash bị từ chối trong phiên: chạy starter phải FAIL; parse JSON notebook; xoá tests/__pycache__/ (còn sót, đã loại khỏi commit).
- Gợi ý cho phiên sau: giảng viên trả lời (5) và (7), rồi đặt lại LAB-03 về needs_revision (lượt thử mới) để maker sửa ô import và các non-blocking trong reviews/LAB-03.md. Trước đó xoá tests/__pycache__ và chạy lại verify. Cân nhắc thêm tests/__pycache__ vào .gitignore.

## 2026-12-17 09:37 — SLD-03 → blocked (Canva không kết nối)
- Đã làm: /course-next SLD-03. Đọc backlog, course.json, 30 dòng cuối progress. Đặt in_progress. ToolSearch "canva" không trả về công cụ nào (server Canva chưa kết nối trong phiên này), nên không chạy slide-designer vì không có công cụ thiết kế deck. Theo CLAUDE.md §3, slides bị chặn → blocked; không chạy checker vì chưa có sản phẩm.
- Nguồn mới: không.
- Vấn đề / việc cần giảng viên quyết: (1) Kết nối lại connector Canva trên claude.ai, rồi chạy lại /course-next SLD-03. (2) Brand kit còn trống trong course.json (canva.brand_kit).
- Gợi ý cho phiên sau: khi Canva kết nối, gọi slide-designer từ curriculum/01-lectures/tuan-03.md (LEC-03 đã done), ghi artifact_url, rồi verify → review. Nếu Canva vẫn chưa kết nối, có thể làm dàn ý slide như SLD-02 (curriculum/01-lectures/slides/tuan-03.md) trước.

## 2026-12-17 09:56 — LAB-04 → needs_revision
- Đã làm: /course-next LAB-04. Đọc backlog, course.json, 30 dòng cuối progress. Đặt in_progress. Maker lab-designer lượt 1 tạo curriculum/02-labs/lab-04/ (README, starter/ gồm lab04.py và LAB04-khung.ipynb, solution/lab04.py, tests/ với 26 test bắt buộc và 4 tuỳ chọn). verify.py PASS (solution 30 passed). Checker lượt 1: REVISE, 4 blocking (thời lượng vượt 100 phút; starter lộ lời giải; rubric mâu thuẫn assert 75%; trích dẫn W27/W28 sai). Maker lượt 2 sửa cả 4 (chọn phương án làm về nhà có thu, bỏ assert, viết lại hint, gỡ/đánh dấu nguồn). verify PASS. Checker lượt 2: REVISE, 3 blocking (README dòng 48/82 mâu thuẫn quy tắc đánh giá tập kiểm thử một lần; notebook cell-15 Phần G dùng test_loader; starter dòng 123 còn gợi ý key= của min). Đã dùng hết lượt sửa trong phiên, dừng ở needs_revision.
- Nguồn mới: không.
- Chưa xác minh: chạy LAB_TARGET=starter pytest (bị từ chối quyền, suy luận tĩnh là FAIL đúng); Restart & Run All notebook (chưa thực thi); xoá __pycache__/.pytest_cache trong lab-04 (đã loại khỏi git qua .gitignore).
- Vấn đề / việc cần giảng viên quyết: (1) Đồng bộ LEC-04 mục 9 (dòng 260–261 ghi accuracy tập kiểm thử và thu nộp notebook trong lớp) với phương án làm về nhà đã chọn trong README. (2) Quy tắc tập kiểm thử: đánh giá một lần, hay cho phép điều chỉnh sau khi thấy kết quả. (3) Cách chấm khi accuracy 70–74,9%. (4) Bản lớp có được chấm không, cộng điểm nhiệm vụ 3 không, hạn nộp và cách nộp. (5) Môi trường kiểm tay notebook trước khi phát đề. (6) tuan-04.md dòng 132 vẫn gắn W28 cho perceptron (ngoài phạm vi LAB-04).
- Gợi ý cho phiên sau: /course-next LAB-04 (needs_revision, còn lượt thử). Maker sửa theo reviews/LAB-04.md: 3 blocking nêu trên. Nếu giảng viên trả lời (2) trước, đưa vào prompt maker để thống nhất quy tắc tập kiểm thử.

## 2026-12-17 — LAB-04 → blocked (hết 3 lượt thử)
- Đã làm: /course-next LAB-04 (phiên tiếp). Maker lab-designer lượt 3 sửa B1 (quy tắc tập kiểm thử: Phần F chạy đúng một lần, phương án (a) mặc định), B2 (Phần G dùng val_loader), B3 (bỏ gợi ý key= của min), cùng N1, N2, N5, N6, N7. verify.py PASS (solution 30 passed; 1 cảnh báo placeholder [Cần bổ sung…] = 10). Checker lượt 3: REVISE. B2 và B3 đã đóng. B1 còn mở ở mức quy trình: README bước 7 (dòng 82) và cell-0 yêu cầu Restart & Run All trước khi chốt epoch, Phần F không có cờ chặn, nên chạy lại vẫn có thể đánh giá trên tập kiểm thử sớm. Starter lab04.py dòng 74 nêu bước trừ max của softmax, trùng cơ chế lời giải (còn lại từ lượt 1).
- Nguồn mới: không.
- Chưa xác minh: LAB_TARGET=starter pytest và chạy notebook (quyền Bash bị từ chối). Notebook được ghi lại bằng Write (metadata kernelspec đặt python3), cần mở thử. Các thư mục __pycache__ và .pytest_cache trong lab-04 chưa xoá được (cần xoá thủ công).
- Vấn đề / việc cần giảng viên quyết: (1) Xác nhận phương án (a) cho quy tắc tập kiểm thử và cách xử lý "lỡ chạy lại Phần F" (có cần cờ chặn trong notebook không). (2) Bản "trên lớp" có được chấm không. (3) Cách chấm tiêu chí C khi accuracy 70–74,9%. (4) Cộng điểm nhiệm vụ 3, hạn nộp, cách nộp, phiên bản thư viện. (5) Đồng bộ LEC-04 mục 9 với phương án làm về nhà (tuan-04.md dòng 260–261). (6) tuan-04.md dòng 132 vẫn gắn W28 cho perceptron (ngoài phạm vi LAB-04).
- Gợi ý cho phiên sau: Nếu giảng viên đặt lại LAB-04 về needs_revision (lượt thử mới), maker sửa tiếp: thêm điều kiện chặn Phần F trong notebook và cell-0, sửa bước 7; bỏ "trừ max" trong starter dòng 74 và README dòng 34 hoặc 76 cho nhất quán; xoá cache; rồi chạy LAB_TARGET=starter pytest và Restart & Run All.

## 2026-12-17 — LAB-05 → needs_revision
- Đã làm: /course-next LAB-05. Đọc backlog, course.json, 30 dòng cuối progress. Maker lab-designer tạo curriculum/02-labs/lab-05/ (README, starter/lab05.py, solution/lab05.py, solution/dap-an-bao-cao.md, tests/ gồm 40 test bắt buộc và 10 tuỳ chọn). Phiên chính chạy verify.py LAB-05: PASS (solution 50 passed; 1 cảnh báo placeholder). Checker lượt 1: REVISE, 5 blocking (B1–B5, xem reviews/LAB-05.md). Đặt needs_revision; chưa quay lại maker vì 4/5 blocking cần quyết định của giảng viên.
- Nguồn mới: không.
- Chưa xác minh: LAB_TARGET=starter pytest (quyền Bash bị từ chối ở cả maker và phiên chính; chỉ verify.py chạy solution). Cache .pytest_cache và __pycache__ trong lab-05 chưa xoá.
- Vấn đề / việc cần giảng viên quyết: (1) Mức Bloom: hạ nhiệm vụ 2 xuống Bloom 2 và rút BPE khỏi phần chấm, hay nâng CLO1 lên Bloom 3 trong clo.json và đề cương (tuan-05.md dòng 236, 247). (2) Tokenizer và mô hình Hugging Face cho đếm token và embedding, hay sửa đề cương de-cuong-chi-tiet.md dòng 63 cho khớp phạm vi (vector giả lập). (3) Bài nộp là .py + bao-cao.md hay notebook; trên lớp sinh viên tự viết count_pairs/merge_pair/cosine/most_similar hay chạy đoạn có sẵn; ai sửa tuan-05.md mục 9 (LEC-05 đã done). (4) Nguồn cosine: đăng ký nguồn hay coi là kiến thức toán nền và ghi trong README. (5) Hạn nộp, cách nộp, phiên bản Python/pytest, mô hình cho phần tuỳ chọn.
- Gợi ý cho phiên sau: sau khi giảng viên chốt (1)–(4), đặt LAB-05 về needs_revision (lượt thử mới) và chạy /course-next LAB-05. Maker sửa B5 (đếm hàm: 10 bắt buộc + 3 tuỳ chọn), đồng bộ tuan-05 mục 9 nếu được giao, và xoá cache. Phiên sau chạy LAB_TARGET=starter pytest để xác nhận starter FAIL.

## 2026-12-17 — LAB-05 → needs_revision (REVISE lượt 2)
- Đã làm: /course-next LAB-05. Maker lab-designer lượt 1 tạo curriculum/02-labs/lab-05/ (README, starter/lab05.py, solution/lab05.py, tests 34 bắt buộc + 5 tuỳ chọn). verify PASS (39 passed). Checker lượt 1: REVISE, 4 blocking (Bloom; lịch lệch LEC-05 mục 9; starter 13 stub vs README 9; thiếu nguồn cosine). Maker sửa lượt 2: hạ Bloom nhiệm vụ 1–4 xuống 2, thêm bảng 100 phút, sửa số stub, gộp placeholder cosine, bỏ liên kết đáp án không tồn tại. verify PASS (50 passed). Checker lượt 2: REVISE, 4 blocking (xem dưới). Đã dừng ở needs_revision, chưa dùng lượt thử thứ 3 vì các blocking chính cần quyết định của giảng viên.
- Nguồn mới: W42 (scikit-learn cosine_similarity) đăng ký vào sources/registry.json, ghi chú "chưa mở toàn trang". Chưa được kiểm chứng, chưa commit; cần mở trang gốc hoặc bỏ.
- Vấn đề / việc cần giảng viên quyết: (1) Bloom: nhiệm vụ viết mã là Bloom 3 (checker) hay Bloom 2 (lượt sửa hiện tại)? README và dap-an-bao-cao.md đang mâu thuẫn ở câu 2. (2) Tự viết bpe_train và cosine hay chạy code có sẵn như LEC-05 mục 9; 100 phút có đủ không. (3) Nguồn cosine: chấp nhận W42 hay coi là kiến thức toán nền. (4) Thang điểm tiêu chí A (40 / 30–39 / 20–29 / 0–19) không khớp số test; cần chốt thang. (5) Cách nộp, hạn nộp; có máy hoặc Colab để chạy thử và đo thời gian.
- Chưa xác minh: chạy LAB_TARGET=starter pytest (bị từ chối quyền Bash, starter phải FAIL theo đọc mã). Xoá __pycache__/.pytest_cache trong lab-05 chưa làm được.
- Gợi ý cho phiên sau: giảng viên trả lời (1)–(4), rồi đặt LAB-05 về needs_revision (lượt thử mới) để maker sửa theo reviews/LAB-05.md và sửa thang điểm, đáp án câu 2. Xử lý W42 trước khi chốt nguồn.

## 2026-12-17 10:19 — LAB-05 → needs_revision (lượt 3)
- Đã làm: /course-next LAB-05 (phiên tiếp). Maker lab-designer lượt 3 sửa B4 (đăng ký W42 scikit-learn cosine_similarity qua script), B5 (đếm stub: 10 bắt buộc + 3 tuỳ chọn), N1 một phần (ghi chú solution không phát), N2, N5, N7. verify.py LAB-05 PASS (solution 50 passed; 1 cảnh báo, 4 placeholder [Cần bổ sung]). Checker lượt 3: REVISE (xem reviews/LAB-05.md).
- Nguồn mới: W42 (https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html, truy cập 2026-12-17).
- Chưa xác minh / chưa làm: xoá .pytest_cache và __pycache__ trong lab-05 (N1, chưa xử lý; thư mục này đang bị git ignore). LAB_TARGET=starter pytest chưa chạy (quyền Bash bị từ chối trong phiên maker). Placeholder tuan-05.md dòng 243 chưa sửa (maker không được sửa file bài giảng).
- Vấn đề / việc cần giảng viên quyết: (1) B1 Bloom: nhiệm vụ 1–4 đang Bloom 2 trong README nhưng LEC-05 dòng 236, 247 nói Bloom 3; đáp án câu 2 ghi Bloom 3. Chọn hạ hoạt động xuống chạy-và-giải-thích, hoặc nâng CLO1 lên Bloom 3 trong clo.json và đề cương. (2) B2: 100 phút với 6 hàm tự viết có khả thi không; LEC-05 mục 9 (đã done) vẫn bảo chạy code có sẵn và nộp notebook, cần mở lại LEC-05 hay chuyển việc về nhà. (3) Thang điểm tiêu chí A (40 / 30–39 / 20–29 / 0–19) và chỗ README dòng 132 đang ghi "Khá 75%", "Đạt 50%" không khớp. (4) Mô hình và tokenizer ngoài lớp, cách nộp, hạn nộp còn là placeholder. (5) Giảng viên có chạy được pytest và đo thời gian trước khi phát đề không. (6) Đáp án tham chiếu câu 1–4 chưa có file riêng (README dòng 141).
- Gợi ý cho phiên sau: sau khi giảng viên trả lời (1)–(3), đặt LAB-05 về needs_revision (lượt mới) và chạy /course-next LAB-05. Maker sửa: thang điểm, cache, đáp án tham chiếu, và B1/B2 theo quyết định. Trước khi kết thúc, chạy LAB_TARGET=starter pytest để xác nhận 40 test bắt buộc FAIL.

## 2026-12-18 10:40 — LEC-06 → done
- Đã làm: /course-next LEC-06 (phiên Claude trên đám mây). Maker lecture-writer lượt 1 viết curriculum/01-lectures/tuan-06.md (4 ví dụ giải chi tiết, 9 câu hỏi ôn tập, kế hoạch 100 + 100 phút; mã Ví dụ 2 và 3 chạy ngoại tuyến bằng mock_llm). verify PASS (0 lỗi, 1 cảnh báo: 3 placeholder). Checker lượt 1: PASS (5/4/4/4/4), 0 blocking, 7 non-blocking (reviews/LEC-06.md). verify.py LEC-06 --review PASS.
- Nguồn mới: W43–W53 (tài liệu Gemini API về structured output, prompting strategies, generate content; arXiv CoT/ToT/ReAct; Python json; Pydantic validation errors; Anthropic chain prompts), truy cập 2026-12-18. NotebookLM và Perplexity MCP không khả dụng, dùng WebSearch/WebFetch.
- Vấn đề / việc cần giảng viên quyết: (1) Chốt mô hình Gemini và khoá API cho lớp; nếu không có khoá, lab tuần 6 chạy hoàn toàn bằng mock_llm? (2) Giữ generate_content (tài liệu Google đã gắn nhãn Legacy) hay chuyển sang Interactions API? (3) Thực nghiệm tham số giải mã tuần 7 làm trên mô hình mã nguồn mở hoặc logits mẫu (W47: Gemini 4 và 3.6+ bỏ qua temperature/top_p/top_k)? (4) Chấp nhận công thức xác suất chuỗi prompt (mô hình đơn giản hoá, không có trong nguồn)? (5) Đưa W43–W53 vào đề cương mục 8.3?
- Gợi ý cho phiên sau: LEC-07. Non-blocking của LEC-06 (prompt B2/B3 Ví dụ 3 thiếu 4 thành phần; mock_llm giữ trạng thái toàn cục; Bloom ReAct mục tiêu vs câu 5) có thể sửa khi rà soát FIN-01.

## 2026-12-18 11:00 — LEC-07 → done
- Đã làm: /course-next LEC-07 (phiên Claude trên đám mây). Maker lượt 1 viết curriculum/01-lectures/tuan-07.md (greedy, beam, temperature, top-k, top-p, repetition penalty; ví dụ kiểm số bằng NumPy). Checker lần 1: REVISE, 2 blocking (hàm gộp top-k + top-p không chuẩn hoá lại như Transformers; generation_config.json của Qwen2.5-0.5B-Instruct ghi đè mặc định thư viện). Maker lượt 2 sửa cả 2 blocking và 5 non-blocking. Checker lần 2: PASS (5/5/4/4/4), 0 blocking, 5 non-blocking (reviews/LEC-07.md). verify --review PASS.
- Nguồn mới: W54–W61 (HF generation strategies, LLM tutorial, GenerationConfig, generation utils, logits_process.py v5.27.0; Holtzman nucleus sampling; Fan top-k; CTRL), W62 (generation_config.json của Qwen2.5-0.5B-Instruct, bản lưu đệm 2026-12-03), W63 (generation/utils.py v5.27.1; hàm _get_logits_processor đọc trên gói đã cài cùng phiên bản). Truy cập 2026-12-18.
- Vấn đề / việc cần giảng viên quyết: (1) Chốt mô hình và môi trường lab: giữ Qwen2.5-0.5B-Instruct (bài đặt tham số tường minh) hay mô hình base nhỏ; Colab hay phòng máy có PyTorch. (2) Đề cương 7.3 ghi A2 Phần 3 chỉ dùng temperature và top-k: có mở rộng sang top-p và cấu hình gộp không? (3) Nếu không có PyTorch, Phần B dùng notebook chạy sẵn kèm đầu ra đã lưu? (4) Quiz 3 đặt 10 phút trong buổi thực hành (phút 85–95)?
- Gợi ý cho phiên sau: LEC-08. Non-blocking LEC-07 (dòng 109 dẫn [W63] nên là [W58]; dẫn thêm W56; cảnh báo do_sample=False trên Qwen) xử lý ở FIN-01.

## 2026-12-18 14:30 — LEC-08 → done
- Đã làm: Bài giảng tuần 8 (ôn tập tuần 1–7 và tổ chức kiểm tra giữa kỳ A2, không chứa nội dung đề A2). Maker lượt 1, verify PASS; checker lượt 1 PASS (5/4/4/4/4), 8 góp ý non-blocking ghi ở reviews/LEC-08.md.
- Nguồn mới: W64 (scikit-learn validation curves).
- Vấn đề: còn 2 chỗ [Cần bổ sung tài liệu] (quy định phòng thi, kênh nộp bài). Mục 3.1 khẳng định CNN bằng PyTorch không thuộc A2, cần giảng viên xác nhận vì clo.json đặt tên Phần 2 là "Pipeline ML/DL".
- Gợi ý cho phiên sau: khi viết ASM-A2 thống nhất phạm vi Phần 2 (có/không CNN) và sửa mục 3.1 LEC-08 theo; sửa số mục trích dẫn [W64, 3.5.1], [W27, 3.1.1]; câu 2 đổi α thành C cho LogisticRegression. Câu hỏi giảng viên: (1) A2 Phần 2 có CNN không, máy thi có PyTorch không; (2) chốt quy định phòng thi và kênh nộp bài; (3) quy ước 1 giờ = 1 tiết 50 phút.

## 2026-12-18 15:10 — LEC-09 → done
- Đã làm: Bài giảng tuần 9 (DSLM, LoRA/QLoRA, SFT và DPO mức demo, Instruction Dataset, giới thiệu A3). Maker lượt 1, verify PASS; checker lượt 1 PASS (4/4/4/4/5), 10 góp ý non-blocking ở reviews/LEC-09.md. Bản nháp tuan-09.md đã vô tình nằm trong commit LEC-08; commit này là bản chốt.
- Nguồn mới: W65–W74 (LoRA, QLoRA, DPO, PEFT LoraConfig, TRL SFT/DPO Trainer, Transformers bitsandbytes, config và model card Qwen2.5-0.5B-Instruct, LIMA).
- Vấn đề: còn 1 chỗ [Cần bổ sung tài liệu] (môi trường GPU, phiên bản thư viện, dữ liệu demo). Bài khá dày (~63k ký tự); câu 1, 2, 8 chưa có đáp án; trích dropout 0,05 với [W16] và "fp4 [W71]" chưa đúng chỗ.
- Gợi ý cho phiên sau: nếu có lượt sửa, rút gọn bài và bổ sung đáp án câu 1, 2, 8. Câu hỏi giảng viên: (1) GPU và phiên bản transformers/trl/peft/bitsandbytes; (2) giữ Qwen2.5-0.5B-Instruct hay đổi Qwen3-0.6B; (3) lab tuần 9 tính điểm A1 thế nào khi rubric yêu cầu 60% test tự động; (4) phần chạy lại bằng GPU không tính điểm; (5) nhóm A3 2–3 người, chấm cá nhân bằng vấn đáp.

## 2026-12-18 16:40 — LEC-11 → done
- Đã làm: Bài giảng tuần 11 (RAG với LangChain v1: loader, chia đoạn, embedding, InMemoryVectorStore, truy xuất có trích dẫn, create_agent). Mã chạy thật với langchain 1.7.0 và embedding giả lập. Checker lượt 1 REVISE (2 blocking trích dẫn W07, W101); maker lượt 2 sửa; checker lượt 2 PASS (4/5/4/4/5).
- Nguồn mới: W97–W108 (tài liệu LangChain v1, embeddings Gemini, bài RAG gốc), W118–W119 (PyPI langchain, langchain-core). Note W101 trong registry đã sửa bỏ câu trích không có trong trang.
- Vấn đề: còn 2 chỗ [Cần bổ sung tài liệu] (OCR PDF scan tiếng Việt; vector store lưu bền cho đồ án). Checker lượt 2 đính chính: bản W07 hiện hành có nêu mốc Python 3.11 từ langchain 1.5/core 1.8 (lượt 1 dựa trên bản lưu đệm cũ). Bài dài ~61k ký tự.
- Gợi ý cho phiên sau: LAB-11 phải cấp nguyên văn hai tệp kho/ để tái lập Ví dụ 3–6; cân nhắc cập nhật note W07. Câu hỏi giảng viên: (1) lab dùng Gemini embedding thật hay giả lập; (2) phòng máy có Python ≥3.11 không; (3) vector store lưu bền cho đồ án; (4) nạp PDF bằng pypdf hay gói đối tác.

## 2026-12-18 17:20 — LEC-10 → done
- Đã làm: Bài giảng tuần 10 (LLM cục bộ: GGUF, lượng tử hoá, LM Studio; khung đánh đổi API - local - fine-tune; FastAPI bọc LLM thành dịch vụ). Checker lượt 1 REVISE (độ lệch bit Q4_K_M; rubric T7 không tồn tại); lượt 2 REVISE (lỗi mới về octocoder dùng MQA); maker lượt 3 sửa; checker lượt 3 PASS (5/5/5/5/5).
- Nguồn mới: W75–W96 (GGUF, llama.cpp, Qwen2.5 GGUF, LM Studio docs, FastAPI docs, Pydantic Field, giá Gemini, HF LLM optimization).
- Vấn đề: còn 3 chỗ [Cần bổ sung tài liệu] (phòng máy và LM Studio; pháp lý dữ liệu cá nhân Việt Nam ở mục 3.5, nay LEC-15 mục 3.3 đã có Luật 91/2025/QH15 Điều 20 có thể dẫn chéo; số đo tham chiếu trên máy lab). Giá Gemini (W95) cần kiểm lại trước buổi học.
- Gợi ý cho phiên sau: cập nhật mục 3.5 tuần 10 dẫn chéo sang tuần 15. Câu hỏi giảng viên: (1) phòng lab có chạy được LM Studio không; (2) giả định chi phí Ví dụ 4 (máy 60 triệu, điện 3.000 đ/kWh, tỷ giá 26.000); (3) chốt Qwen2.5-0.5B-Instruct GGUF Q4_K_M cho lab; (4) Quiz 4 giữ 10 phút trong buổi lý thuyết hay chuyển LMS.

## 2026-12-18 17:25 — LEC-12 → done
- Đã làm: Bài giảng tuần 12 (chat memory với create_agent + InMemorySaver, Gemini đa phương thức, bộ Evals cho RAG: Hit@k, Recall@k, MRR, p50/p95, LLM judge và kappa, phân tích lỗi truy xuất). Checker lượt 1 REVISE (giới hạn PDF 20 MB không có trong W111); maker lượt 2 sửa; checker lượt 2 PASS (5/5/5/4/5).
- Nguồn mới: W109–W117 (LangChain short-term memory, Gemini image/document/audio, RAGAS, Zheng et al. 2023, LangSmith evaluation, TREC MRR).
- Vấn đề: không còn [Cần bổ sung]. Mã gọi Gemini thật chưa chạy (không có khoá API). Kho tuần 12 có 9 chunk, tuần 11 có 7.
- Gợi ý cho phiên sau: thống nhất kho/ dùng cho LAB-11 và LAB-12. Câu hỏi giảng viên: (1) LAB-11/12 dùng bản kho nào làm chuẩn; (2) giải thích ngưỡng 0,35 (tuần 11) so với 0,25/0,27 (tuần 12); (3) kappa judge–người chấm là bắt buộc hay khuyến khích trong T3 của A3; (4) phiếu peer review có tính điểm lab không; (5) generate_content hay Interactions API; tên MODEL/MODEL_JUDGE và khoá API.

## 2026-12-18 18:10 — LEC-13 → done
- Đã làm: Bài giảng tuần 13 (Agent so với chatbot, Function Calling, MCP với SDK Python mcp 2.3.0, đánh giá quỹ đạo agent, handoff theo ngưỡng). Mã chạy thật: MCP server mẫu (bộ nhớ và stdio), thêm tool, create_agent với mô hình giả lập. Checker lượt 1 REVISE (Ví dụ 5/Câu 9 chỉ xét τ rời rạc; thiếu sơ đồ Mermaid); maker lượt 2 sửa; checker lượt 2 PASS (5/5/5/5/4).
- Nguồn mới: W120–W128 (Gemini function calling, MCP spec 2026-07-28 Tools và Transports, README và whats-new SDK Python MCP, LangChain multi-agent, handoffs, agent evals, MCP).
- Vấn đề: còn 1 chỗ [Cần bổ sung tài liệu] (định nghĩa chuẩn LAM). Ví dụ 3 chưa chép script thử. SDK mcp 2.3.0 có hai điểm khác đặc tả (ToolError; tool không tồn tại trả isError), đã ghi trong bài. Mermaid chỉ kiểm bằng mắt.
- Gợi ý cho phiên sau: LAB-13 ghim mcp 2.x. Câu hỏi giảng viên: (1) ≥1 tool qua MCP là "đề xuất" (mục 7.3) hay "yêu cầu" (mục 10); (2) xử lý thuật ngữ LAM; (3) chốt phiên bản mcp trên máy lab; (4) giữ mô hình chi phí chọn ngưỡng handoff ở Ví dụ 5 không.

## 2026-12-18 13:36 — LEC-14 → done
- Đã làm: maker lượt 2 sửa blocking Ví dụ 6 (import tương đối `from .guard`, tách tests, Dockerfile khớp bố cục) và 7 góp ý; checker lượt 2 dựng lại độc lập, chạy uvicorn và pytest, VERDICT PASS (4/5/4/4/4).
- Nguồn mới: W159 (FastAPI CLI, ở lượt maker 2).
- Vấn đề: góp ý không bắt buộc còn mở: khối Ví dụ 3 vẫn ghi `from guard import` (chép vào gốc dự án sẽ lỗi ModuleNotFoundError, mã thoát 1 trùng "KHÔNG ĐẠT"); câu dẫn W159 nên dẫn kèm W136; câu "trọng tâm đồ án [W12]" gán nhầm nguồn; accessed của W12 còn 2026-12-15. Commit này cũng gom bản nháp tuan-15 lượt 2, lab-09 và review LAB-06/07 (do git add -A).
- Gợi ý cho phiên sau: sửa Ví dụ 3 cùng lượt rà soát cuối (FIN-01).

## 2026-12-18 13:36 — LAB-06 → done
- Đã làm: checker lượt 1 tự chạy solution 39/39 PASS, starter 32/32 test bắt buộc FAIL; số stub, số test, thang 60/40 khớp README; VERDICT PASS (4/4/4/4/4).
- Nguồn mới: không.
- Vấn đề: 11 góp ý không bắt buộc, đáng chú ý: số liệu bảng câu 1 và 3 của báo cáo lộ qua test và README dòng 184; chưa có test bắt lỗi thiếu strip() cho y_chinh; URL W53 bị chuyển hướng; tiêu chí B chưa chấm rõ CoT; LEC-06 dòng 409 còn ghi LAB-06 "chưa biên soạn".
- Gợi ý cho phiên sau: câu hỏi giảng viên: dùng mock_llm làm minh chứng gọi LLM tuần 6; chấm theo cặp hay cá nhân, kênh và hạn nộp; bảng phiên bản thư viện; đo thử 100 phút; tên mô hình Gemini và chạy thử gemini_llm.py.

## 2026-12-18 13:55 — LEC-15 → done
- Đã làm: maker lượt 2 sửa 2 blocking (điều kiện giải trình Điều 15 khoản 1, 2 trong sơ đồ và mục 3.8; trích nguyên văn Điều 7 khoản 2 điểm b với đủ yếu tố cấu thành, Ví dụ 4 không còn kết luận vi phạm) và 10 góp ý; checker lượt 2 đối chiếu W148 tr.8, tr.13, VERDICT PASS (4/5/4/4/4).
- Nguồn mới: không.
- Vấn đề: góp ý mới chưa sửa: Điều 38 khoản 2 Luật 91 còn thiếu ngoại lệ ở tr.37 (doanh nghiệp dịch vụ xử lý dữ liệu, dữ liệu nhạy cảm, số lượng lớn chủ thể); Ví dụ 3 bước 4 và câu 6 thiếu Điều 15 khoản 1 điểm c cho bên triển khai; Điều 20 khoản 6 điểm b thiếu cụm "thuộc cơ quan, tổ chức đó". Checker chỉ đối chiếu qua trích đoạn ngắn (Công báo bị proxy chặn). Lượt LAB-07 trước có ghi nhận lại tiến độ: maker lượt 2 thêm test thứ tự phạt trước top-k/top-p.
- Gợi ý cho phiên sau: sửa 3 góp ý luật trong FIN-01; nhờ người có chuyên môn pháp lý rà mục 3 trước khi dạy.

## 2026-12-18 13:55 — LAB-07 → review
- Đã làm: checker lượt 1 REVISE (test thứ tự phạt/temperature không phân biệt được vì hai phép giao hoán); maker lượt 2 thêm test phạt trước top-k/top-p, 33 test bắt buộc + 7 tuỳ chọn, solution 40/40, starter fail 40/40, verify PASS.
- Nguồn mới: không.
- Vấn đề: lỗi gốc N2/N4 trong tuan-07.md (mục 3.7, mục 2 dòng 28) chưa sửa.
- Gợi ý cho phiên sau: checker lượt 2.

## 2026-12-18 13:55 — LAB-09 → needs_revision
- Đã làm: maker lượt 1 (32 bắt buộc + 7 tuỳ chọn, solution 39/39, starter fail); checker lượt 1 REVISE: README không nói rõ cách gắn mã lỗi khi prompt/completion thiếu khoá hoặc sai kiểu, trong khi test đòi khớp đúng tập mã.
- Nguồn mới: không.
- Vấn đề: đột biến `<` thành `<=` ở so_completion_ngan lọt; giảng viên cần quyết trọng số phiếu (câu 5 là minh chứng duy nhất CLO4 Bloom 4).
- Gợi ý cho phiên sau: maker lượt 2.

## 2026-12-18 13:55 — LAB-10 → review
- Đã làm: maker lượt 1, 37 bắt buộc + 8 tuỳ chọn, solution 45/45, starter fail, 9/9 đột biến bị bắt, verify PASS.
- Nguồn mới: W160 (HTTPX MockTransport).
- Vấn đề: endpoint bài giảng /v1/hoi đổi thành /chat; giá Gemini (W95) cần kiểm lại trước khi phát đề.
- Gợi ý cho phiên sau: checker.

## 2026-12-18 13:55 — LAB-11 → review
- Đã làm: maker lượt 1, 35 bắt buộc + 4 tuỳ chọn, solution 39/39, starter fail, 11/11 đột biến bị bắt, verify PASS; du_lieu/kho (tuần 11, tái tạo đúng số Ví dụ 3/4/4b/5) và du_lieu/kho-tuan12 chép nguyên văn.
- Nguồn mới: W161 (HashingVectorizer), W162 (Hit@k/MRR).
- Vấn đề: LEC-11 không in nội dung cong-tac-phi.md, bao-mat.md; cần giảng viên chọn kho chuẩn.
- Gợi ý cho phiên sau: checker.

## 2026-12-18 14:18 — LAB-07 → done
- Đã làm: checker lượt 2 tự tính lại test thứ tự, đột biến phạt sau/giữa top-k, top-p đều bị bắt; VERDICT PASS (5/5/4/5/4). Solution 40/40, starter fail 33/33 bắt buộc.
- Nguồn mới: không.
- Vấn đề: góp ý N8 (tuan-07.md dòng 28, 163 còn lỗi N2/N4/N6), N9 (test thứ tự phụ thuộc quy ước đồng hạng), N10 (README chưa nêu ValueError khi min_tokens_to_keep < 1); N3, N5, N7 chờ giảng viên.
- Gợi ý cho phiên sau: sửa LEC-07 trong FIN-01.

## 2026-12-18 14:18 — LAB-11 → done
- Đã làm: checker lượt 1 tái tạo đúng các số bài giảng tuần 11 và 12, kiểm API thư viện, VERDICT PASS (5/5/4/4/4). Solution 39/39, starter fail 35/35 bắt buộc.
- Nguồn mới: không (W161, W162 đã thêm ở lượt maker).
- Vấn đề: 8 góp ý, chính: 2 đột biến còn lọt (thứ tự nguồn trong tra_loi_rag, số trích dẫn hai chữ số); một test dựa vào NhungHashing của sinh viên; README cần nói ai viết cong-tac-phi.md, bao-mat.md (không in trong bài giảng); scikit-learn 1.10.0 cần Python ≥3.12, README ghi 3.11.
- Gợi ý cho phiên sau: xử lý góp ý trong FIN-01.

## 2026-12-18 14:18 — Tạm dừng theo yêu cầu giảng viên (đạt mức tín dụng tuần)
- LAB-09 → review: maker lượt 2 viết quy tắc mã lỗi một nghĩa + bảng 13 ví dụ biên, 33 bắt buộc + 7 tuỳ chọn, solution 40/40, starter fail; chờ checker lượt 2 (so với /tmp/lab-09.bak nếu còn, nếu không dùng git diff 756b852).
- LAB-10 → needs_revision: checker lượt 1 REVISE (3/5 đánh giá). Blocking: (1) test_client_loi_ket_noi_va_ma_loi_http không bắt đột biến bỏ raise_for_status(): thêm ca 503 với thân hợp lệ phải ném LLMKhongSanSang; (2) trung_vi_lan_do: mọi lần đo đều 200 token, thêm (120; 4,0), (180; 3,0), (200; 5,0) kỳ vọng 40,0. Cần maker lượt 2 (lượt 2/3).
- LAB-12 → review: maker lượt 1, 45 bắt buộc + 4 tuỳ chọn, solution 49/49, 44 đột biến bị bắt; 5 chỗ Cần bổ sung (quy ước MB, PDF inline trong 20 MB, giới hạn Files API). Chờ checker.
- LAB-13 → review: maker lượt 1, requirements.txt ghim mcp>=2.3,<3, 33 bắt buộc + 4 tuỳ chọn, solution 37/37, 25 đột biến bị bắt; nguồn mới W163. Chờ checker.
- Còn lại: LAB-14, ASM-A1, ASM-A2, ASM-A3, FIN-01.
- Gợi ý cho phiên sau: chạy song song checker LAB-09 lượt 2, LAB-12, LAB-13 và maker LAB-10 lượt 2; sau đó LAB-14, A1–A3, FIN-01.

## 2026-12-19 08:27 — LAB-09 → done
- Đã làm: checker lượt 2 tự cài đặt độc lập theo chữ README (không xem solution) và đạt 8 test liên quan; bảng 13 ví dụ biên khớp; VERDICT PASS (5/4/4/5/4). Solution 40/40, starter fail toàn bộ.
- Nguồn mới: không.
- Vấn đề: góp ý không chặn: README dòng 133 ghi "33 test FAIL do NotImplementedError" nhưng 1 test trượt do AssertionError (bộ 20 mẫu chưa đủ); bước 2 của quy tắc thiếu nhãn "(a)". 4 câu hỏi README mục 8 chờ giảng viên (trọng số phiếu, khối lượng, thang A theo dải hay tỉ lệ, 3 chỗ thiếu tài liệu).
- Gợi ý cho phiên sau: sửa 2 câu chữ trên trong FIN-01.

## 2026-12-19 08:30 — LAB-10 → review
- Đã làm: maker lượt 2 thêm ca 503/404 với thân hợp lệ, bộ đo khác số token cho trung vị (kỳ vọng 40,0), ca thiếu model, ca RuntimeError trả 500; 6 đột biến đều bị bắt; vẫn 37 bắt buộc + 8 tuỳ chọn; solution 45/45, starter fail; verify PASS.
- Nguồn mới: không.
- Vấn đề: không.
- Gợi ý cho phiên sau: checker lượt 2 (so với /tmp/lab-10.bak hoặc git diff 6dd68ee).

## 2026-12-19 08:34 — LAB-10 → done
- Đã làm: checker lượt 2 tự viết lại 8 đột biến (gồm bỏ raise_for_status, tỉ số trung vị, chia cố định 200, bỏ qua 4xx, bỏ cờ bo_lan_dau), cả 8 bị bắt; VERDICT PASS (5/5/5/5/5). Solution 45/45, starter fail toàn bộ.
- Nguồn mới: không.
- Vấn đề: góp ý nhỏ: thêm "chỉ bắt LLMKhongSanSang" vào tiêu chí B; chay_lmstudio.py lỗi khi so_lan=1 (median rỗng). Câu hỏi giảng viên: LM Studio ở phòng máy, đổi /v1/hoi thành /chat, văn bản pháp lý câu 4, kiểm lại giá Gemini, cách nộp.
- Gợi ý cho phiên sau: sửa 2 ý nhỏ trong FIN-01.

## 2026-12-19 08:40 — LAB-12 → done
- Đã làm: checker lượt 1 tính lại độc lập mọi số (chỉ số truy xuất, faithfulness, kappa, Ví dụ 6), đối chiếu giới hạn Gemini với W110–W112 (bản lưu đệm 2026-11), kiểm API langgraph/langchain-core; VERDICT PASS (5/5/4/4/4). Solution 49/49, starter fail toàn bộ.
- Nguồn mới: không.
- Vấn đề: 3 đột biến còn sống (so câu từ chối sau strip(), tính F cho câu ngoài phạm vi, tỉ lệ âm tiết trên danh sách thay vì tập); review đã kèm assert cụ thể để bịt mà giữ 45 test. Chưa ước lượng giờ làm ở nhà (23 hàm bắt buộc); tiêu đề khối test ghi "(14 test)".
- Gợi ý cho phiên sau: thêm các assert đề xuất trong FIN-01; giảng viên quyết giữ hay giảm nhiệm vụ 4.

## 2026-12-19 08:45 — LAB-13 → done
- Đã làm: checker lượt 1 kiểm mã lab khớp API thật mcp 2.3.0, langchain 1.7.0, langchain-core 1.9.5, langgraph 1.3.4; tự xác nhận hành vi ToolError/ValueError; số liệu chay_kich_ban.py khớp đáp án; VERDICT PASS (5/5/4/4/4). Solution 37/37, starter fail toàn bộ.
- Nguồn mới: không (W163 đã thêm ở lượt maker).
- Vấn đề: 3 đột biến lọt (TỪ CHỐI mang status success; bind_tools gọi lại mỗi lượt; ToolMessage thiếu name); một test ngưỡng dùng đúng evals_handoff.json nên lộ đáp án câu 4(b) với C_e=2; README ghi "10 hàm/lớp" thực tế 11; chưa ước lượng giờ làm ở nhà; URL W120 chuyển hướng 302, cần cập nhật.
- Gợi ý cho phiên sau: bịt 3 đột biến và đổi dữ liệu test ngưỡng trong FIN-01.

## 2026-12-19 09:06 — LAB-14 → review
- Đã làm: maker lượt 1, package app/ với from .guard import, guardrail đầu vào/đầu ra, cầu dao, FastAPI qua guardrail, nhật ký không lộ PII, evals 20+20 ca, kiểm tĩnh Dockerfile; 34 bắt buộc + 3 tuỳ chọn (build Docker thật tự bỏ qua khi không có daemon); solution 36 pass, 1 skip; starter fail 34/34; 22 đột biến đều bị bắt; verify PASS.
- Nguồn mới: không.
- Vấn đề: Docker chưa build ở đâu; fastapi[standard] chưa cài thử; giờ làm ở nhà ước 5,5–7,8 giờ; nhãn OWASP trong evals do người biên soạn gán.
- Gợi ý cho phiên sau: checker.

## 2026-12-19 09:11 — LAB-14 → done
- Đã làm: checker lượt 1 chạy uvicorn từ thư mục chỉ có app/ (/health 200), tính lại TPR 0,65, FPR 0,15, p50, p95, chi phí khớp đáp án, đối chiếu quy tắc Dockerfile với W136/W159/W138–W140/W129/W132 (bản lưu đệm); VERDICT PASS (4/5/4/4/4). Solution 36 pass, 1 skip (Docker thật), starter fail 34/34.
- Nguồn mới: không.
- Vấn đề: 7 góp ý: 2 đột biến lọt (CMD_SAI_BO_CUC dùng WORKDIR cuối tệp; p95 thành công tính cả 3xx); đáp án câu 4 ghi "15 yêu cầu gọi LLM" thực tế 17 gọi, 15 thành công; README gán "ghim ==" cho W136 nhưng trang không nói; CACHE_SAI_THU_TU báo nhầm với `pip install --upgrade pip`; regex SĐT nới lỏng che nhầm mã 10 chữ số. Câu hỏi giảng viên: chạy thử docker compose up --build trên máy lab; giờ làm ở nhà 5,5–7,8 giờ.
- Gợi ý cho phiên sau: sửa các góp ý trong FIN-01.

## 2026-12-19 09:27 — ASM-A1 → review
- Đã làm: maker lượt 1: README, huong-dan-sinh-vien, de-bai (5 quiz × 5 câu × 2 mã đề), dap-an, rubric (6/2/2 kèm ngưỡng test 13 lab), ma-tran-clo, spec.json; A1 = 0,1·CC + 0,6·TB lab + 0,3·TB quiz; verify PASS.
- Nguồn mới: không.
- Vấn đề: công thức chuyên cần là đề xuất; item CC mang clo CLO6 chỉ để đúng định dạng (measures_clo false); 10 câu hỏi giảng viên trong A1/README.md.
- Gợi ý cho phiên sau: checker.

## 2026-12-19 09:27 — Quyết định thay giảng viên cho LAB-01, 03, 04, 05 (giảng viên giao "tự quyết theo logic")
Nguyên tắc chung: giữ nguyên clo.json và đề cương (văn bản đã duyệt); bài giảng đã done là căn cứ khi lab lệch; không lấy dữ liệu đầu ra làm đặc trưng; phần nào vượt 100 phút chuyển về nhà hoặc tuỳ chọn; thang A chấm theo dải số test như các lab 6–14. Giảng viên có thể đảo bất kỳ quyết định nào dưới đây.
- LAB-01: bản sửa lần 2 (gắn Bloom, tách 6 test mở rộng thành tuỳ chọn) chưa được phản biện lại vì bị tạm gác. Quyết định: đưa về review và chạy checker lượt 2.
- LAB-03: (5) phát lab03.py cùng notebook; ô import trong notebook khung có điều kiện, báo hướng dẫn rõ nếu thiếu tệp. (1) NGUONG = 10 trên thang 20 của student-mat (mức đạt theo thang điểm của bộ dữ liệu), ghi là quy ước của bài. (2) Không đưa G1, G2 vào X để tránh rò rỉ nhãn. (7) diagnose_fit và tinh_trang dùng F1 (dữ liệu lệch lớp). (9) CLO bước 5 theo tuan-03.md mục 9. (4) Chấp nhận CLO1 đo qua test diagnose_fit. (3) Nhiệm vụ 3 là tuỳ chọn, không cộng điểm. (6) Phiên bản thư viện theo máy biên soạn, để giảng viên xác nhận.
- LAB-04: (1) phương án (a): Phần F đánh giá tập kiểm thử đúng một lần; thêm cờ chặn trong notebook để chạy lại không đánh giá sớm; sửa README bước 7. Bỏ gợi ý "trừ max" của softmax trong starter. (2) Bản trên lớp không chấm riêng; (3) accuracy 70–74,9% vẫn chấm tiêu chí C theo chất lượng phân tích; (4) nhiệm vụ 3 tuỳ chọn. (5) LEC-04 mục 9 dòng 260–261 ghi chú lệch để sửa trong FIN-01.
- LAB-05: (1) giữ CLO1 ở mức Bloom của clo.json; phần chấm theo LEC-05 mục 9 (chạy và giải thích mã có sẵn, Bloom 2), các hàm tự viết bpe_train, cosine, most_similar chuyển thành tuỳ chọn; sửa đáp án câu 2 cho khớp. (2) Vừa 100 phút nhờ (1). (3) Thang A sửa theo đúng số test bắt buộc sau khi chia lại. (4) Cosine coi là kiến thức toán nền, dẫn S01 nếu có, không bắt buộc nguồn web.
- Thứ tự làm (do còn ít tín dụng): ASM-A1 phản biện, LAB-01 phản biện, rồi LAB-04, LAB-03, LAB-05 (mỗi lab một lượt sửa mới + phản biện).

## 2026-12-19 09:31 — LAB-01 → done
- Đã làm: theo quyết định thay giảng viên, checker lượt 2 phản biện bản sửa lần 2: hai blocking đã đóng (Bloom gắn khớp clo.json; 21 test bắt buộc + 6 tuỳ chọn); solution 27/27, starter fail 21/21 bắt buộc; 4 đột biến đều bị bắt; VERDICT PASS (4/4/4/4/4).
- Nguồn mới: không.
- Vấn đề: góp ý: thiếu test 0 hàng cho row_sums, center_columns; câu báo cáo 3 ghép "tỉ lệ đạt của lớp" với Accuracy/Precision/Recall/F1 dễ hiểu sai, cần đáp án mong đợi tiêu chí C; thêm W18 vào đề cương dòng 158; ghi thời lượng.
- Gợi ý cho phiên sau: sửa trong FIN-01.

## 2026-12-19 09:31 — ASM-A1 → needs_revision
- Đã làm: checker lượt 1 tính lại mọi đáp số (đúng), công thức A1 khớp đề cương 7.1/7.3; VERDICT REVISE (4/4/4/2/4).
- Vấn đề: blocking: (1) Q4-C3, Q4-C6, Q3-C3 gần chép nguyên trắc nghiệm S01 (S01 in sẵn đáp án); (2) 40/50 câu có đáp án đúng là phương án dài nhất; (3) Q3-C5 thiếu dữ kiện 5 lần chạy cho văn bản giống hệt. Non-blocking: 6/25 cặp mã A/B lệch chủ đề và độ khó; Q4-C5 sai ở biên 5.000.
- Gợi ý cho phiên sau: maker lượt 2.

## 2026-12-19 09:44 — ASM-A1 → review
- Đã làm: maker lượt 2 viết lại Q4-C3, Q4-C6, Q3-C3 và 4 câu Q1 còn gần S01 (độ tương đồng difflib cao nhất 0,60 → 0,30); cân độ dài phương án (đáp án đúng dài nhất 80% → 26%); Q3-C5 thêm dữ kiện; 6 cặp A/B cùng chủ đề; Q4-C5 sửa biên; vị trí đáp án A13/B12/C13/D12; verify PASS.
- Nguồn mới: không.
- Vấn đề: thêm câu hỏi 11 cho giảng viên về việc dùng lại câu S01.
- Gợi ý cho phiên sau: checker lượt 2.

## 2026-12-19 09:47 — ASM-A1 → done
- Đã làm: checker lượt 2 đo lại độ giống S01 (cao nhất 0,31), tỉ lệ đáp án dài nhất 26%, tự giải lại toàn bộ 50 câu, đối chiếu dap-an/spec/CLO 50/50; VERDICT PASS (5/5/4/4/4).
- Nguồn mới: không.
- Vấn đề: góp ý: từ tuyệt đối ("luôn", "hoàn toàn") ở 14/150 phương án nhiễu nhưng 1/50 đáp án đúng; cặp Q5-C3/C8, Q4-C1/C6 lệch độ khó nhẹ; Q4-C3 nên dẫn W16. 11 câu hỏi giảng viên trong A1/README.md (công thức chuyên cần, thang A, mẫu số lab, kênh nộp, quiz giấy hay LMS...).
- Gợi ý cho phiên sau: ASM-A2 (cần chốt phạm vi Phần 2 CNN, rồi sửa LEC-08 §3.1).

## 2026-12-19 09:51 — LAB-04 → blocked
- Đã làm: lượt thử mới theo quyết định ngày 19/12: cờ DA_CHOT_EPOCH trong notebook, Phần F đánh giá tập kiểm thử đúng một lần và lưu ket_qua_kiem_thu.json (chạy lại chỉ đọc lại); README bước 7, cell-0/8/12 khớp; bỏ gợi ý "trừ max" và model.train()/eval(); test evaluate bắt lỗi quên no_grad; ghi chú lệch LEC-04 mục 9.
- Nguồn mới: không.
- Vấn đề: máy biên soạn không có PyTorch nên verify.py LAB-04 còn 1 ✗ ở bước pytest; solution không đổi so với lượt 3 (đã đạt 30/30 khi có torch). Mức Khá/Đạt cho accuracy 70–74,9% là quy ước người biên soạn tự đặt.
- Gợi ý cho phiên sau: trên máy có torch chạy `python scripts/verify.py LAB-04` và `LAB_TARGET=starter pytest`, rồi gọi academic-reviewer lượt mới; nếu PASS đặt done.

## 2026-12-19 09:55 — LAB-03 → review
- Đã làm: lượt thử mới theo quyết định 19/12: ô import lab03 trong try/except có hướng dẫn; NGUONG=10 là quy ước; bỏ G1, G2, G3 khỏi X; diagnose_fit, tinh_trang dùng F1 (thêm train_f1); bước 5 gắn CLO2; nhiệm vụ 3 không cộng điểm; 7 góp ý đã sửa. Solution 30/30 (23 bắt buộc + 7 tuỳ chọn), starter fail 23/23; 2 đột biến bị bắt; verify PASS.
- Nguồn mới: không.
- Vấn đề: người biên soạn tự thêm "có G1/G2 trong X thì C tối đa mức Đạt" vào rubric, checker cần xem.
- Gợi ý cho phiên sau: checker lượt mới.

## 2026-12-19 09:59 — LAB-03 → needs_revision
- Đã làm: checker lượt 4: blocking lượt 3 đã đóng, 8 quyết định áp dụng nhất quán; VERDICT REVISE (4/4/4/3/4).
- Vấn đề: blocking mới: 5 test diagnose_fit (cách đo tự động duy nhất của CLO1) không bắt đột biến or thay and, đảo hai nhánh, bỏ tham số low; đề xuất thêm 3 assert giữ 23 test. Góp ý: cell-19 câu 1 thiếu "F1"; README dòng 24/61 lệch "bước 1–7"/"1–8"; quy tắc G1/G2 đưa vào ô Đạt bảng C; câu "G1, G2 gần như quyết định G3" chưa có nguồn; ghi chú W25 ghi 649 instance (số của student-por).
- Gợi ý cho phiên sau: maker sửa gọn.

## 2026-12-19 10:01 — LAB-03 → review
- Đã làm: thêm 3 assert vào test diagnose_fit (vẫn 23 bắt buộc); đột biến or/and, đảo nhánh, bỏ low đều bị bắt; sửa cell-19, README số bước, ô Đạt tiêu chí C; câu G1, G2 đổi thành "G3 tương quan mạnh với G1, G2 [W25]" theo trang UCI. Solution 30/30, starter fail 23/23; verify PASS.
- Vấn đề: ghi chú W25 trong registry cần bổ sung câu tương quan; 649 instance là số chung của bộ dữ liệu (trùng student-por), số dòng student-mat cần đếm khi có tệp.
- Gợi ý cho phiên sau: checker xác nhận.

## 2026-12-19 10:03 — LAB-03 → done
- Đã làm: checker lượt 5 xác nhận 3 assert mới khớp định nghĩa diagnose_fit, tự viết lại 3 đột biến đều bị bắt, câu tương quan G1/G2 khớp W25; VERDICT PASS (4/4/4/4/4). Solution 30/30, starter fail 23/23.
- Nguồn mới: không.
- Vấn đề: ghi chú W25 trong registry cần bổ sung câu tương quan (sources.py chỉ có add/list/check, nên để FIN-01 xử lý); số kỳ vọng chờ student-mat.csv; tuan-03.md mục 9 sửa trong FIN-01.
- Gợi ý cho phiên sau: LAB-05 lượt thử mới theo quyết định 19/12.

## 2026-12-19 10:10 — LAB-05 → review
- Đã làm: lượt thử mới theo quyết định 19/12: phần bắt buộc theo LEC-05 mục 9 (mã có sẵn lab05_san.py, sinh viên viết 7 hàm nhỏ đọc và giải thích kết quả, CLO1 Bloom 2); BPE, cosine, most_similar, bpe_encode, attention chuyển thành nhiệm vụ 5 tuỳ chọn Bloom 3; 25 bắt buộc + 32 tuỳ chọn; thang A 25 / 19–24 / 13–18 / 0–12; cosine ghi là kiến thức toán nền; solution 57/57, starter fail 25/25; 4 đột biến bị bắt; verify PASS.
- Nguồn mới: không.
- Vấn đề: LEC-05 dòng 236, 241, 243, 245, 247 cần sửa trong FIN-01.
- Gợi ý cho phiên sau: checker lượt mới.

## 2026-12-19 10:10 — Tạm dừng theo yêu cầu giảng viên (gần hạn mức tín dụng tuần)
- Xong trong đợt này: LAB-09, LAB-10, LAB-12, LAB-13, LAB-14, ASM-A1, LAB-01, LAB-03 (done).
- Còn lại: LAB-05 (review, chờ checker); LAB-04 (blocked, cần chạy verify trên máy có PyTorch rồi checker); ASM-A2 (chốt phạm vi Phần 2 CNN, sửa LEC-08 §3.1), ASM-A3; FIN-01 (ma-tran-tong-hop.md, verify.py all, xuất DOCX, sửa các góp ý dồn lại và ghi chú W25).

## 2026-12-19 10:31 — LAB-05 → done
- Đã làm: checker lượt 4 xác nhận B1 Bloom, B2 lịch 100 phút, B3 thang A đã xử lý; 3 đột biến bị bắt; VERDICT PASS (5/5/4/4/4). Solution 57/57, starter fail 25/25 bắt buộc.
- Nguồn mới: không.
- Vấn đề: LEC-05 mục 9 cần sửa trong FIN-01 (còn ghi notebook/Colab, LAB-05 "chưa biên soạn", thiếu nguồn cosine); nên thêm test chiều lô không nguyên cho predict_shape; 3 chỗ giảng viên điền.
- Gợi ý cho phiên sau: giảng viên tự chạy verify LAB-04 trên PC (đã thống nhất); tiếp theo ASM-A2 (chốt phạm vi Phần 2 CNN, sửa LEC-08 §3.1), ASM-A3, FIN-01.

## 2026-12-20 12:30 — Quyết định phạm vi A2 (giảng viên giao làm nốt A2, A3; uỷ quyền tự quyết theo logic từ 19/12)
- A2 Phần 2 KHÔNG có CNN/PyTorch: đề cương mục 7.3 mô tả Phần 2 là pipeline làm sạch, đặc trưng, so sánh 2 thuật toán bằng cross-validation (scikit-learn) trên notebook khung; máy thi ngoại tuyến. Như vậy LEC-08 §3.1 (CNN không thuộc A2) giữ nguyên, chỉ bỏ câu "cần giảng viên xác nhận" trong FIN-01. Giảng viên có thể đảo quyết định này.
- Quy ước 1 giờ = 1 tiết 50 phút giữ như đề cương (A2: 90 phút làm bài + 10 phút phát/nộp).

## 2026-12-20 12:50 — ASM-A2 → review
- Đã làm: maker lượt 1: 2 mã đề tương đương (A đơn hàng hoàn trả, B máy bơm sự cố), Phần 1 C1–C3 (3,0), Phần 2 C4–C7 (4,0, sklearn, không CNN), Phần 3 C8–C9 (3,0, mock_llm và logits NumPy); notebook khung, dữ liệu giả lập seed cố định, lời giải đã chạy 0 ô lỗi, kiểm dữ liệu ẩn; rubric 4 mức C1–C9; hướng dẫn coi thi, kiem_tra_may.py; verify PASS.
- Nguồn mới: W164 (sklearn, LogisticRegression C/alpha).
- Vấn đề: lỗi rò rỉ "điền trung vị trước khi chia" cho đúng số, phải đọc mã; câu hỏi giảng viên trong A2/README.md (phát mock_llm.py dạng mã nguồn, tài liệu giấy, kênh nộp, phiên bản sklearn máy thi, ngưỡng đạt CLO).
- Gợi ý cho phiên sau: checker, kiểm riêng khẳng định sklearn 1.10 về C/alpha.

## 2026-12-20 12:50 — ASM-A3 → review
- Đã làm: maker lượt 1: de-bai (T1a…T6, 8 đề tài gợi ý, mốc tuần 9–15), rubric 22 chỉ báo × 4 mức đúng trọng số đề cương 7.3 (T1a 1,5; T1b 0,5; T2 2,0; T3 2,5; T4 1,0; T5 1,5; T6 1,0), điểm cá nhân A3_i = k_i × phần chung + T6.2_i (đề xuất, có phương án B), phiếu vấn đáp 24 câu, ma trận CLO, spec.json; verify PASS.
- Nguồn mới: không.
- Vấn đề: 12 câu hỏi giảng viên trong A3/README.md (nhóm 2–3, hệ số k, MCP, kappa, hạn và kênh nộp, Docker, khoá API...).
- Gợi ý cho phiên sau: checker.

## 2026-12-20 12:54 — ASM-A2 → needs_revision
- Đã làm: checker lượt 1 chạy lại notebook lời giải A/B (khớp từng ký tự), sinh lại dữ liệu từ seed, xác nhận khẳng định sklearn 1.10 (C deprecated, alpha = 1/C) là đúng; VERDICT REVISE (5/5/4/3/4).
- Vấn đề: blocking: mã A không có dòng so_lan_mua_truoc = 0 nên ý C5 "không chia cho 0" không tương đương mã B (B có 9 dòng bằng 0, chia trực tiếp làm LogisticRegression lỗi). 5 góp ý.
- Gợi ý cho phiên sau: maker lượt 2.

## 2026-12-20 12:54 — ASM-A3 → needs_revision
- Đã làm: checker lượt 1 tính lại trọng số, tỉ lệ CLO, công thức k_i, đáp án mẫu, mốc tuần 9–15: đều khớp; VERDICT REVISE (5/5/4/3/4).
- Vấn đề: blocking: (1) rubric T1a.3 các mức chồng nhau; (2) rubric T6.1 có khoảng trống và mâu thuẫn dap-an Phần IV. 8 góp ý.
- Gợi ý cho phiên sau: maker lượt 2.

## 2026-12-20 13:01 — ASM-A2 → review
- Đã làm: maker lượt 2: dữ liệu mã A thêm 9 dòng (0,75%) so_lan_mua_truoc = 0, sinh lại tất định, cập nhật mã băm và mọi số mã A (F1 CV LogReg 0,5951, cây 0,5211, F1 test 0,6200); ý chia cho 0 chấm bằng đọc mã ở cả hai mã; chú thích alpha = 1/C, ddof = 0 (chấp nhận ddof = 1), mock_llm chắc hơn; thời lượng 15/40/35 phút; verify PASS.
- Gợi ý cho phiên sau: checker lượt 2.

## 2026-12-20 13:01 — ASM-A3 → review
- Đã làm: maker lượt 2: T1a.3 chấm hai trục có ngưỡng và quy tắc lấy mức thấp hơn; T6.1 theo số mục có bằng chứng; thống nhất dap-an Phần IV; 8 góp ý; script kiểm 544 và 7.292 tổ hợp đều rơi vào đúng một mức; verify PASS.
- Gợi ý cho phiên sau: checker lượt 2.

## 2026-12-20 13:04 — ASM-A2 → done
- Đã làm: checker lượt 2 sinh lại dữ liệu từ seed đúng mã băm, chạy lại notebook lời giải A/B trùng từng byte, xác nhận C5 tương đương giữa hai mã và 5 góp ý đã sửa; VERDICT PASS (5/5/4/5/5).
- Nguồn mới: không (W164 đã thêm ở lượt maker 1).
- Vấn đề: câu hỏi giảng viên trong A2/README.md (phát mock_llm.py dạng mã nguồn, tài liệu giấy, kênh nộp, phiên bản sklearn máy thi, ngưỡng đạt CLO, đổi tên "Pipeline ML/DL" trong clo.json); 7 chỗ [Cần bổ sung] về quy chế trường. LEC-08 §3.1 bỏ câu "cần giảng viên xác nhận" trong FIN-01.
- Gợi ý cho phiên sau: ASM-A3 lượt sửa 3.

## 2026-12-20 13:04 — ASM-A3 → needs_revision
- Đã làm: checker lượt 2: T1a.3 đạt (544 tổ hợp), dap-an Phần IV khớp, 8 góp ý đúng; VERDICT REVISE (5/5/5/3/5).
- Vấn đề: blocking: T6.1 cột Khá hở khi m = 7 mà mục (5) có lập luận nhưng thiếu kết luận có điều kiện hoặc giới hạn (3/72 tổ hợp); đề xuất Khá = "m = 7 và không thuộc mức Giỏi; hoặc m = 5–6". Non-blocking: T1a.2, T3.2 chồng với Chưa đạt; T3.2 hở khi chỉ thiếu "xuất bảng kết quả"; gợi ý quy ước "điều kiện ở cột Chưa đạt được ưu tiên".
- Gợi ý cho phiên sau: maker lượt 3 (lượt cuối).

## 2026-12-20 13:07 — ASM-A3 → done
- Đã làm: maker lượt 3 sửa T6.1 cột Khá, thêm quy ước xếp mức chung (điều kiện Chưa đạt ưu tiên), viết lại T3.2 theo số thứ còn thiếu; checker lượt 3 liệt kê tổ hợp độc lập (T6.1 64, T1a.2 64, T3.2 9.216) đều rơi đúng một mức; VERDICT PASS (5/5/5/5/5).
- Nguồn mới: không.
- Vấn đề: góp ý: bước 2 của quy ước chưa nói mức khi không thoả ô nào; Giỏi/Khá T1a.2 chưa ghi "có trích dẫn". 12 câu hỏi giảng viên trong A3/README.md (nhóm 2–3, hệ số k hay phương án B, MCP, kappa, hạn và kênh nộp, Docker, khoá API, danh sách đề tài...).
- Gợi ý cho phiên sau: FIN-01 (ma-tran-tong-hop.md, verify.py all, xuất DOCX, sửa các góp ý dồn lại: LEC-05 mục 9, LEC-07, LEC-08 §3.1, LEC-14 Ví dụ 3, LEC-15 luật, ghi chú W25, các assert đề xuất ở LAB-11/12/13/14). LAB-04 giảng viên tự chạy verify trên PC.

## 2026-12-20 13:34 — FIN-01 → review
- Đã làm: sửa góp ý dồn lại (bài giảng tuần 2–8, 10, 12, 14, 15; lab 01, 09–14; danh sách chi tiết trong commit df121e5, fb78b10); thời lượng A2 thống nhất 20/40/30 theo đề cương 7.3; 3 câu ôn tập về đúng trần Bloom; ma trận tổng hợp ở curriculum/00-syllabus/ma-tran-tong-hop.md (tỉ trọng A2, A3 theo CLO khớp đề cương 7.2; 10 chỗ lệch còn mở, có ghi chú); checker lượt 1 REVISE (đáp án câu 6 tuần 15 mâu thuẫn câu 5; ma trận sai thư mục; chưa có exports) đã sửa cả ba; xuất 4 DOCX vào exports/ bằng pandoc: đề cương, bài giảng (gộp 15 tuần), ngân hàng đánh giá A1–A3 có đáp án (ghi MẬT), ma trận tổng hợp. verify FIN-01 PASS.
- Nguồn mới: không.
- Vấn đề: skill doc-format không có trong phiên nên DOCX dùng định dạng mặc định của pandoc, chưa theo mẫu trường; sơ đồ Mermaid hiện dưới dạng khối mã. verify all còn 15 FAIL ở SLD-01…15 (thiếu link Canva, có từ trước, ngoài phạm vi). LAB-04 chờ giảng viên chạy test trên máy có PyTorch. 50 câu hỏi mở cho giảng viên ở mục 5 ma trận tổng hợp.
- Gợi ý cho phiên sau: checker lượt 2 cho FIN-01.

## 2026-12-20 13:38 — FIN-01 → done
- Đã làm: checker lượt 3 xác nhận 4 DOCX trong exports/ (đề cương, bài giảng 15 tuần, ngân hàng đánh giá A1–A3 có đáp án và header MẬT, ma trận tổng hợp) đúng tiêu đề tiếng Việt, không lỗi mã hoá, danh sách và mục lục đúng; VERDICT PASS. Sửa thêm tuan-10.md chỗ công thức thô.
- Nguồn mới: không.
- Vấn đề: DOCX theo định dạng mặc định của pandoc (phiên không có skill doc-format), chưa theo mẫu trường; sơ đồ Mermaid để dạng khối mã. Góp ý nhỏ còn mở ở tuần 14 và lab-14 (xem reviews/FIN-01.md lượt 1). LAB-04 chờ giảng viên chạy test trên máy có PyTorch. SLD-01…15 thiếu link Canva (ngoài phạm vi). 50 câu hỏi mở cho giảng viên ở mục 5 curriculum/00-syllabus/ma-tran-tong-hop.md.
- Gợi ý cho phiên sau: giảng viên trả lời câu hỏi mở; định dạng lại DOCX theo mẫu trường nếu có tệp mẫu; tạo PR từ nhánh claude/hoc-lieu-lt-ai vào main khi giảng viên đồng ý.
