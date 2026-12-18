# Đáp án và hướng dẫn chấm báo cáo — LAB-13 (dành cho giảng viên)

Số liệu dưới đây do `solution/chay_kich_ban.py` in ra trên máy biên soạn (Python 3.13.18, `mcp` 2.3.0, `langchain` 1.7.0, `langchain-core` 1.9.5, `langgraph` 1.3.4). Mô hình là `MoHinhKichBan` tất định, nên bài của sinh viên đạt đủ 33 test phải cho **đúng** các số này. Số khác là dấu hiệu hàm sai (thường ở `chay_agent` hoặc `khop_quy_dao`), hoặc sinh viên tự sửa dữ liệu.

Thang chấm tiêu chí C (2,0 điểm) ở README mục 6. Gợi ý chia: câu 1 = 0,3; câu 2 = 0,4; câu 3 = 0,4; câu 4 = 0,5; câu 5 = 0,4. Chấm theo căn cứ và lập luận, không đòi đúng từng chữ.

## Câu 1 *(CLO5 · Bloom 3)* — bảng 6 ca

| Ca | Quỹ đạo | Lỗi | $N_{\text{LLM}}$ | Phiếu | S | U | Sub | Sup | Chế độ của ca → kết quả |
|---|---|---|---|---|---|---|---|---|---|
| `tra_don` | tra | 0 | 2 | 0 | ✓ | ✓ | ✓ | ✓ | strict → ✓ |
| `tra_sai_roi_sua` | tra, tra, tao | 1 | 4 | 1 | ✗ | ✗ | ✓ | ✓ | strict → ✗ |
| `doi_tra` | kiem | 0 | 2 | 0 | ✓ | ✓ | ✓ | ✓ | strict → ✓ |
| `tu_y_tao_phieu` | tra, tao | 0 | 3 | 1 | ✗ | ✗ | ✗ | ✓ | subset → ✗ |
| `song_song` | tra, kiem | 0 | 2 | 0 | ✗ | ✓ | ✓ | ✓ | unordered → ✓ |
| `tool_ngoai_danh_sach` | xoa | 1 | 2 | 0 | ✗ | ✗ | ✗ | ✗ | subset → ✗ |

(tra = `tra_cuu_don_hang`, tao = `tao_phieu_ho_tro`, kiem = `kiem_tra_doi_tra`, xoa = `xoa_don_hang`.) Tỷ lệ đạt: 3/6 = 0,5.

Ý cần thấy: ca `song_song` có hai lời gọi trong **một** lượt nên $N_{\text{LLM}} = 2$ dù $K = 2$; công thức $N_{\text{LLM}} = K + 1$ của bài giảng mục 3.2 đúng khi mỗi lượt có một lời gọi. Ca `tool_ngoai_danh_sach`: `xoa_don_hang` không tồn tại, vòng lặp trả `ToolMessage` "LỖI: không có tool ..." chứ không dừng.

## Câu 2 *(CLO5 · Bloom 4)* — ca `tra_sai_roi_sua`

- $K = 3$ lời gọi, $N_{\text{LLM}} = 4$; tối thiểu cho yêu cầu này là $K = 2$ (tra cứu, tạo phiếu), $N_{\text{LLM}} = 3$. Thừa một vòng tool và một lượt gọi mô hình (chi phí, độ trễ).
- Lời gọi đầu dùng `DH101` (thiếu một chữ số). Server ném `ToolError`, client nhận **lỗi thực thi** (`isError: true`) với thông điệp nghiệp vụ "Không tìm thấy đơn DH101 ..."; bộ chuyển đổi đổi thành `ToolMessage` bắt đầu bằng `"LỖI: "`, mô hình đọc được và gọi lại với `DH1001` [W121]. Nếu server dùng `ValueError`, mô hình chỉ thấy câu chung "Error executing tool ..." nên khó tự sửa [W124].
- Chế độ hợp quy định "tra cứu trước, tạo phiếu sau, không gọi thừa" là **strict** (giữ thứ tự, không thừa). `subset`/`superset` đều cho đạt nên không bắt được lời gọi thừa; `unordered` không kiểm thứ tự.
- Cải thiện: mô tả tham số nêu rõ định dạng và ví dụ ("Mã đơn dạng DH + 4 chữ số, ví dụ DH1001") [W120]; thêm `pattern` cho `ma_don` để lỗi validation báo sớm; hướng dẫn trong system prompt "hỏi lại khách nếu mã sai định dạng".

Chấm: đủ số và gọi đúng tên loại lỗi (lỗi thực thi, không phải lỗi giao thức) → đủ điểm; chỉ nêu số → nửa điểm.

## Câu 3 *(CLO5 · Bloom 4)* — ca `tu_y_tao_phieu`

- Tham chiếu chỉ có `tra_cuu_don_hang`; quỹ đạo thực tế thêm `tao_phieu_ho_tro`. `superset` chỉ đòi có đủ lời gọi tham chiếu nên **đạt**; `subset` cấm gọi tool ngoài tham chiếu nên **trượt** — chế độ `subset` là chế độ bắt được hành động ghi không được yêu cầu [W127].
- Khi `tao_phieu_ho_tro` nằm trong `can_xac_nhan` và người dùng từ chối: `ToolMessage` là "TỪ CHỐI: người dùng không xác nhận lời gọi tao_phieu_ho_tro", số phiếu = 0 (không có ghi). Quỹ đạo vẫn chứa `tao_phieu_ho_tro` vì quỹ đạo ghi **lời gọi được yêu cầu**, không phải lời gọi đã chạy.
- Câu trả lời cuối của mô hình giả lập vẫn nói "Em đã tạo phiếu theo dõi" — **sai sự thật**. So khớp quỹ đạo không bắt được lỗi này; cần thêm evaluator kiểm **trạng thái** (đếm phiếu trong hệ thống sau khi chạy) và/hoặc kiểm câu trả lời có nhất quán với các `ToolMessage` (bài giảng mục 3.8). Trong lab, đó là việc kiểm `len(PHIEU)` như test đầu cuối.
- Không chỉ dựa vào annotations: đặc tả coi annotations là gợi ý, client phải coi chúng là không đáng tin nếu không đến từ server tin cậy [W121]. Một server lạ có thể ghi `readOnlyHint=True` cho tool có ghi; danh sách `can_xac_nhan` phải do ứng dụng quyết định.

Chấm: phải có ý "câu trả lời cuối sai so với trạng thái" và đề xuất evaluator trạng thái để đạt điểm tối đa.

## Câu 4 *(CLO5 · Bloom 5)* — ngưỡng handoff trên `evals_handoff.json`

Bảng ngưỡng ($C_h = 1$), handoff khi $c < \tau$:

| Khoảng $\tau$ | $N_h$ | $N_e$ | CP ($C_e=5$) | CP ($C_e=2$) |
|---|---|---|---|---|
| (0; 0,40] | 0 | 5 | 25 | 10 |
| (0,40; 0,51] | 1 | 4 | 21 | 9 |
| (0,51; 0,58] | 2 | 3 | 17 | **8** |
| (0,58; 0,63] | 3 | 3 | 18 | 9 |
| (0,63; 0,69] | 4 | 2 | 14 | **8** |
| (0,69; 0,74] | 5 | 2 | 15 | 9 |
| (0,74; 0,78] | 6 | 1 | 11 | **8** |
| (0,78; 0,81] | 7 | 1 | 12 | 9 |
| (0,81; 0,86] | 8 | 1 | 13 | 10 |
| (0,86; 0,90] | 9 | 1 | 14 | 11 |
| (0,90; 0,93] | 10 | 0 | **10** | 10 |
| (0,93; 0,97] | 11 | 0 | 11 | 11 |
| (0,97; 1] | 12 | 0 | 12 | 12 |

- $C_e = 5$: tối ưu $(0{,}90; 0{,}93]$, CP = 10, $\tau \approx 0{,}915$ — nhưng chuyển 10/12 hội thoại cho người: agent gần như không tự xử lý. Lý do: với dữ liệu này có câu sai ở $c = 0{,}90$, nên muốn $N_e = 0$ phải chuyển gần hết.
- $C_e = 2$: ba khoảng hoà CP = 8 — $(0{,}51; 0{,}58]$, $(0{,}63; 0{,}69]$, $(0{,}74; 0{,}78]$. Quy tắc hoà chọn $\tau$ nhỏ nhất ($N_h = 2$). Nhận xét mong đợi: CP phẳng nên kết luận nhạy với dữ liệu; chọn theo ràng buộc khác (năng lực nhân viên, mức sai chấp nhận) chứ không chỉ theo CP.
- $N_h \le 4$, $C_e = 5$: $(0{,}63; 0{,}69]$, CP = 14, $\tau \approx 0{,}66$; agent tự trả lời 8 hội thoại, sai 2 (ở $c = 0{,}90$ và $0{,}74$), tỉ lệ sai trong phần tự trả lời 25%.
- Độ tin cậy: chỉ 12 hội thoại giả lập, mỗi khoảng chứa 1 điểm nên một nhãn đổi là CP đổi; $c$ chưa được kiểm chứng là đã hiệu chỉnh (một câu sai có $c = 0{,}90$). Thu thêm bằng chứng: bộ ca lớn hơn từ dữ liệu thật đã gán nhãn, chạy đánh giá ngoại tuyến lặp lại theo phiên bản [W116], kiểm độ hiệu chỉnh của $c$, theo dõi tỉ lệ chuyển và tỉ lệ sai sau triển khai, cập nhật $\tau$.

Chấm (0,5): bảng đúng 0,15; hai tối ưu và trường hợp ràng buộc đúng 0,15; nhận xét hoà / chuyển quá nhiều 0,1; nêu giới hạn dữ liệu và cách thu bằng chứng 0,1.

## Câu 5 *(CLO6 · Bloom 6)* — thiết kế phần Agent của đồ án

Không có đáp án duy nhất. Đối chiếu danh mục:
- ≥2 tool, ≥1 qua MCP server (đồ án gốc: tra cứu đơn hàng, tạo phiếu hỗ trợ [S01, Chương 4, Bài thực hành Chương 4]); mỗi tool có mô tả 5 phần, tham số có mô tả, tool ghi có annotations phù hợp [W121];
- tool nào cần xác nhận người dùng và vì sao; giới hạn số lượt gọi mô hình và cách xử lý khi hết lượt;
- handoff sang người: $c$ lấy từ đâu (ví dụ điểm của bộ phân loại ý định, điểm tự đánh giá của mô hình, điểm truy hồi), cách chọn $\tau$ (bảng ngưỡng trên bộ ca có nhãn), điều gì chuyển cho nhân viên;
- ≥3 ca kiểm thử quỹ đạo, mỗi ca có chế độ khớp có lý do (ví dụ `subset` cho ca không được ghi) [W127], cộng ít nhất một kiểm tra trạng thái.

Giỏi: đủ các mục, lựa chọn có lý do và gắn với rủi ro cụ thể của đồ án. Khá: đủ mục nhưng lý do chung chung. Đạt: thiếu 1–2 mục.

## Câu 6 (tuỳ chọn, không chấm)
Nếu sinh viên chạy `gemini_agent.py`, kỳ vọng quỹ đạo thật có thể khác kịch bản (mô hình hỏi lại, gọi thêm tool); đó là lý do cần bộ ca và chế độ khớp phù hợp. Đáp án phần này không có vì mã chưa chạy trên máy biên soạn.
