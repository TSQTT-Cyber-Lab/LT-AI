# Đáp án và hướng dẫn chấm báo cáo LAB-12 (dành cho giảng viên, không phát cho sinh viên)

Mọi số dưới đây do lời giải tham khảo (`solution/lab12.py`) tính trên `du_lieu/kho-tuan12/`, `du_lieu/cau_hoi_vang_vd6.json` và bộ mẫu `solution/cau_hoi_vang_cua_toi.json` (12 câu M01–M12, do người biên soạn viết), chạy với Python 3.13.18, `langchain-core` 1.9.5, `langchain-text-splitters` 1.2.0. Hệ RAG giả lập dùng embedding đồ chơi `NhungTuiAmTiet` và bước sinh trích nguyên câu, nên số của Ví dụ 6 khớp bài giảng tuần 12. Bộ câu hỏi của sinh viên khác bộ mẫu: chấm theo lập luận và đối chiếu số với chính mã của sinh viên. Độ trễ phụ thuộc máy nên không có đáp số.

## Câu 1 — Bảng Evals
| Bộ | Cấu hình | Hit@3 | MRR | Tỷ lệ đúng | Đúng trong phạm vi | Từ chối đúng | F trung bình |
|---|---|---|---|---|---|---|---|
| Ví dụ 6 | A | 7/8 = 0,875 | 0,5833 | 3/10 | 2/8 | 1/2 | 1,0 (6 câu có F) |
| Ví dụ 6 | B | 7/8 = 0,875 | 0,6458 | 5/10 | 3/8 | 2/2 | 1,0 (7 câu có F) |
| Mẫu | A | 9/9 = 1,0 | 1,0 | 7/12 ≈ 0,583 | 6/9 ≈ 0,667 | 1/3 | 1,0 (8 câu có F) |
| Mẫu | B | 9/9 = 1,0 | 1,0 | 6/12 = 0,5 | 5/9 ≈ 0,556 | 1/3 | 1,0 (8 câu có F) |

Ý cần có:
- Ghi mẫu số của từng tỉ lệ: Hit@3 và MRR chỉ tính trên câu trong phạm vi; F chỉ tính trên câu được trả lời. Sinh viên tính Hit/MRR trên cả câu ngoài phạm vi là sai định nghĩa.
- Bộ của sinh viên đủ 5 loại (test đã kiểm). Lý do chọn câu nối tiếp hợp lý: câu thứ hai gần như không có từ khoá, phụ thuộc câu trước. Câu diễn đạt khác dùng từ không có trong văn bản (ví dụ "rò rỉ" thay "lộ lọt", "vé bay" thay "vé máy bay").
- Nhận xét đáng có: F trung bình 1,0 ở mọi dòng dù tỷ lệ đúng thấp (xem câu 4).

## Câu 2 — Phân tích lỗi (bộ mẫu, cấu hình A)
| id | loai | hang | top-1 | Nhóm lỗi |
|---|---|---|---|---|
| M06 | noi_tiep | 1 | 0,1890 | Ngưỡng/từ chối do câu nối tiếp mất ngữ cảnh: top-1 < 0,25 nên từ chối, dù đoạn chứa bằng chứng vẫn nằm trong top-3 |
| M08 | suy_luan | 1 | 0,4068 | Lỗi sinh/suy luận: đoạn đúng hạng 1, câu trả lời chỉ trích "200.000 đồng mỗi ngày", không nhân ra 600.000 |
| M09 | suy_luan | 1 | 0,5157 | Lỗi sinh: trích "chuyển sang quý I năm sau" nhưng thiếu vế "phải dùng hết trong quý I" |
| M10 | ngoai_pham_vi | — | 0,3532 | Ngưỡng: câu ngoài phạm vi vượt ngưỡng, trả lời bằng đoạn hồ sơ công tác phí |
| M12 | ngoai_pham_vi | — | 0,3639 | Ngưỡng: như M10, trả lời bằng đoạn vé máy bay |

Ý cần có:
- Đọc cột `hang` trước: có hạng nghĩa là truy xuất đúng, lỗi nằm ở ngưỡng hoặc bước sinh. `hang` = None với câu trong phạm vi mới là lỗi truy xuất (Q07 của Ví dụ 6). Câu trả lời là `CAU_TU_CHOI` thì xem top-1 so với ngưỡng.
- Phát hiện quan trọng của bộ mẫu: điểm top-1 thấp nhất của câu trong phạm vi (M05 0,2599; M04 0,2778) **thấp hơn** điểm cao nhất của câu ngoài phạm vi (M12 0,3639). Không ngưỡng nào tách được hai nhóm với embedding đồ chơi này. Sinh viên có bộ khác có thể không gặp điều này; nếu gặp mà nêu được là điểm cộng.

## Câu 3 — Một thay đổi và kiểm thử hồi quy
Ba lựa chọn hợp lệ, số liệu của lời giải tham khảo:

| Thay đổi (một yếu tố) | Ví dụ 6: đúng, cải thiện / hồi quy | Bộ mẫu: đúng, cải thiện / hồi quy |
|---|---|---|
| Chỉ ghép lịch sử, ngưỡng giữ 0,25 | 3/10 → 4/10; Q03 / không | 7/12 → 7/12; không / không (M06 top-1 lên 0,3873 nhưng bước sinh chọn câu "gửi trước 3 ngày", vẫn sai) |
| Chỉ đổi ngưỡng 0,25 → 0,27 | 3/10 → 4/10; Q09 / không | 7/12 → 6/12; không / **M05** (top-1 0,2599 < 0,27, bị từ chối) |
| Cả hai (cấu hình B) | 3/10 → 5/10; Q03, Q09 / không | 7/12 → 6/12; không / M05 |

Ý cần có:
- Chỉ đổi một yếu tố thì mới quy được cải thiện hay hồi quy về đúng nguyên nhân; cấu hình B đổi hai yếu tố, trái quy tắc mục 3.7 bài giảng.
- Ngưỡng 0,27 được chọn sau khi xem điểm của chính bộ Ví dụ 6 (Q09 = 0,2599), nên "cải thiện" trên bộ đó là quá khớp. Bộ thứ hai (bộ mẫu) lộ ra hồi quy M05 có cùng điểm 0,2599. Đây là lý do cần bộ kiểm tra tách riêng.
- Cỡ mẫu: với 10 câu, mỗi câu là 10 điểm phần trăm; 12 câu thì khoảng 8,3 điểm phần trăm. Chênh một, hai câu chưa đủ kết luận. Cần mở rộng lên ≥20 câu cho đồ án [S01, Chương 4, Bài thực hành Chương 4] và kiểm trên câu hỏi thật của người dùng.
- Hướng có lý hơn cho câu nối tiếp: viết lại truy vấn thay vì ghép thô lịch sử [W97].

## Câu 4 — Hai evaluator và độ đồng thuận
(a) Câu có F = 1 nhưng sai: Ví dụ 6 cấu hình A có Q04, Q06, Q07, Q08; bộ mẫu có M08, M09. Ý cần có: bước sinh giả lập **trích nguyên câu** từ đoạn hạng 1, nên mọi khẳng định đều có trong ngữ cảnh và F luôn bằng 1. Faithfulness đo "có căn cứ trong ngữ cảnh", không đo "trả lời đúng câu hỏi" [W113]. Q07 là ví dụ rõ nhất: hỏi đổi mật khẩu, trả lời về mua vé, F = 1.

(b) Ví dụ hợp lệ: Q01 với câu trả lời "Nhân viên thử việc không được nghỉ 12 ngày phép." → `cham_tu_khoa` trả True (đã chạy). Evaluator từ khoá không hiểu phủ định, chủ thể hay ngữ cảnh. Chấp nhận mọi ví dụ sinh viên chạy được.

(c) Nhãn của bộ mẫu, cấu hình A, 12 câu. `cham_tu_khoa`: 1,1,1,1,1,0,1,0,0,0,1,0. Một bộ nhãn tay hợp lý chỉ khác ở M09 (người chấm cho đạt vì suy ra được hạn là hết quý I): $p_o$ = 0,9167; $p_e$ = 0,5278; $\kappa$ = 0,8235, trên mốc 0,8 [W26]. Nhãn tay trùng hoàn toàn thì $\kappa$ = 1. Chấm theo việc sinh viên chấm **độc lập** trước khi xem cột `dung`, tính đúng bằng hàm, và nhận xét theo mốc của [W26]. Nếu cả hai bên chỉ dùng một nhãn thì hàm ném `ValueError`: sinh viên nêu được lý do là điểm cộng.

(d) Hạn chế của `giam_khao_gia_lap`: chỉ so trùng âm tiết, không hiểu diễn đạt khác, phủ định hay đơn vị; câu ghép từ hai đoạn khác nhau vẫn qua; ngưỡng 0,5 tuỳ ý. Thiên lệch LLM judge [W114, mục 3.3]: vị trí (phòng bằng đổi chỗ hai lần), độ dài (dặn không thưởng độ dài, có đáp án tham chiếu), tự đề cao (dùng judge khác mô hình sinh), kém ở toán/suy luận (chấm có tham chiếu). Đầu ra cấu trúc, giải thích trước kết luận [W115].

## Câu 5 — Bộ nhớ và đầu vào đa phương thức
Ví dụ tham khảo (số đã chạy): $s$ = 300, $u$ = 40, $a$ = 150, $n$ = 20 → gửi toàn bộ: $T_{20}$ = 3.950, tổng 42.900 token; giữ $m$ = 4 lượt: $T_{20}$ = 1.100, tổng 20.100. Yêu cầu gồm PDF quy chế 120 trang 8 MB, hai ảnh JPEG 1920×1080 1,5 MB, ghi âm MP3 10 phút 9 MB, tất cả inline: `kiem_tra_gioi_han` = [] (phần tính vào 20 MB khoảng 12 MB), `token_tep` = 53.256 (PDF 30.960, mỗi ảnh 1.548, âm thanh 19.200). Ghi âm 60 phút 40 MB inline → `VUOT_20MB_INLINE`; `chuyen_sang_files_api` chuyển tệp âm thanh sang Files API.

Ý cần có:
- (a) Số liệu do `token_dau_vao` tính; chọn chiến lược có lý do (cắt khi hội thoại ngắn, tóm tắt khi cần nhớ dữ kiện đầu phiên) [W109]. Nêu thông tin không được mất: system prompt, mã định danh hay ràng buộc người dùng nêu đầu phiên; lịch sử phải bắt đầu bằng tin người dùng.
- (b) Yêu cầu cụ thể, có số. Chọn Files API khi tổng vượt 20 MB hoặc tệp dùng lại nhiều lần [W110][W112]. Ghi rõ quy ước MB của bài.
- (c) Nêu dữ liệu mức Mật, dữ liệu cá nhân của sinh viên hay khách hàng, khoá API. Nhắc quy định `bao-mat.md` trong kho mẫu (bài giảng mục 3.3).
- Bloom 6: lựa chọn phải gắn với đồ án của nhóm, không chép ví dụ trên.
