# Ma trận đặc tả A3: CLO × tiêu chí × mức Bloom (AI401)

Căn cứ: `clo.json → assessments.A3` (CLO3–CLO6, 7 thành phần, tổng 50%), đề cương mục 7.2 (cột A3: CLO3 2,5%, CLO4 7,5%, CLO5 12,5%, CLO6 27,5%) và mục 7.3 (rubric T1a…T6), `spec.json` của A3. Mức Bloom của CLO lấy từ `clo.json`: CLO3 = 3, CLO4 = 4, CLO5 = 5, CLO6 = 6.

## 1. Tiêu chí × CLO × Bloom
Ký hiệu: ● CLO được chấm điểm (theo đề cương mục 7.3); ○ CLO có liên quan nhưng không cộng điểm vào CLO đó; số trong ô là mức Bloom được đo.

| Tiêu chí | Điểm | CLO3 (3) | CLO4 (4) | CLO5 (5) | CLO6 (6) | Minh chứng mức cao nhất | Tuần học |
|---|---|---|---|---|---|---|---|
| T1a | 1,5 | | | ○ 4 | ● 6 | Thiết kế pipeline RAG, chọn tham số bằng thí nghiệm (T1a.1) | 11–12 |
| T1b | 0,5 | ● 3 | | | | Lược đồ JSON kiểm ba tầng, prompt chain, bảng giải mã (T1b.1–2) | 6–7 |
| T2 | 2,0 | | | ○ 5 | ● 6 | Thiết kế agent, handoff có $\tau$ chọn bằng số liệu (T2.3); đánh giá quỹ đạo (T2.4, liên quan CLO5) | 13 |
| T3 | 2,5 | | | ● 5 | ○ 6 | Báo cáo đánh giá, vòng cải tiến có số liệu, đối chiếu OWASP (T3.3–T3.4) | 12–14 |
| T4 | 1,0 | | | | ● 3 | Đóng gói một lệnh, dịch vụ FastAPI (T4.1–T4.2) | 10, 14 |
| T5 | 1,5 | | ● 4 | | | Bảng bốn trục có căn cứ, hoà vốn, kết luận có điều kiện (T5.2–T5.4) | 9–10 |
| T6 | 1,0 | | | ○ 5 | ● 5 | Lập luận tuân thủ cho chính hệ thống, trả lời vấn đáp (T6.1–T6.2) | 15 |

Không tiêu chí nào đo vượt mức Bloom của CLO được chấm. CLO bậc cao có nhiệm vụ mức ≥4: CLO4 ở T5 (Bloom 4), CLO5 ở T3 (Bloom 5), CLO6 ở T1a, T2 (Bloom 6) và T6 (Bloom 5).

## 2. Phần điểm theo CLO (đối chiếu đề cương mục 7.2)
| CLO | Tiêu chí | Điểm A3 (thang 10) | % điểm học phần | Đề cương 7.2 | Khớp |
|---|---|---|---|---|---|
| CLO3 | T1b | 0,5 | 2,5% | 2,5% | ✓ |
| CLO4 | T5 | 1,5 | 7,5% | 7,5% | ✓ |
| CLO5 | T3 | 2,5 | 12,5% | 12,5% | ✓ |
| CLO6 | T1a, T2, T4, T6 | 1,5 + 2,0 + 1,0 + 1,0 = 5,5 | 27,5% | 27,5% | ✓ |
| **Tổng** | | **10** | **50%** | 50% | ✓ |

Khi dùng hệ số cá nhân $k_i$ (đề xuất), phần điểm theo CLO của một sinh viên bằng $k_i$ nhân phần chung của CLO đó, riêng T6.2 (0,5 của CLO6) không nhân hệ số.

## 3. Phân bố Bloom
| Mức Bloom | Tiêu chí | Điểm | Tỉ lệ |
|---|---|---|---|
| 3 – Vận dụng | T1b, T4 | 1,5 | 15% |
| 4 – Phân tích | T5 | 1,5 | 15% |
| 5 – Đánh giá | T3, T6 | 3,5 | 35% |
| 6 – Sáng tạo | T1a, T2 | 3,5 | 35% |

85% điểm A3 ở mức ≥4, phù hợp yêu cầu A3 bao phủ CLO bậc cao (`.claude/agents/assessment-designer.md`) và vai trò của đồ án trong đề cương ("bậc cao (CLO4–6) … đo chủ yếu bằng đồ án", mục 4).

## 4. Chỉ báo × CLO × Bloom × nguồn kiến thức
| Chỉ báo | Điểm | CLO | Bloom | Nội dung đo | Nguồn kiến thức chính |
|---|---|---|---|---|---|
| T1a.1 | 0,5 | CLO6 | 6 | Thiết kế pipeline, chọn tham số bằng thí nghiệm | [S01, Chương 4, Module 4.1][W97][W104][W117] |
| T1a.2 | 0,5 | CLO6 | 3 | Trả lời đúng, trích dẫn đúng đoạn | [S01, Chương 4, Bài thực hành Chương 4][W134] |
| T1a.3 | 0,5 | CLO6 | 3 | Từ chối khi ngoài phạm vi | [S01, Chương 4, Bài thực hành Chương 4] |
| T1b.1 | 0,25 | CLO3 | 3 | JSON theo lược đồ, kiểm ba tầng | [W43][W51][W52] |
| T1b.2 | 0,25 | CLO3 | 3 | Prompt chain, cấu hình giải mã có lý giải | [S01, Chương 2, Module 2.3][S01, Chương 3, Module 3.1][W54][W55] |
| T2.1 | 0,5 | CLO6 | 3 | Tool, mô tả 5 phần, MCP | [W10][W120][W121] |
| T2.2 | 0,5 | CLO6 | 6 | Lập kế hoạch nhiều bước, xử lý lỗi | [S01, Chương 4, Module 4.2][W120][W132] |
| T2.3 | 0,5 | CLO6 | 6 | Handoff có $\tau$ chọn bằng số liệu, xác nhận, phân quyền | [S01, Chương 4, Module 4.2][W131] |
| T2.4 | 0,5 | CLO6 | 5 | Đánh giá quỹ đạo, chọn chế độ khớp | [W127] |
| T3.1 | 0,75 | CLO5 | 5 | Guardrails xếp lớp, injection trực tiếp và gián tiếp | [W144][W129][W130][W132][W134][W135] |
| T3.2 | 0,75 | CLO5 | 3 | Bộ Evals ≥20 câu, chỉ số | [S01, Chương 4, Bài thực hành Chương 4][W116][W117][W23] |
| T3.3 | 0,5 | CLO5 | 5 | Phân tích lỗi, cải tiến có căn cứ, kiểm judge | [W116][W26][W114] |
| T3.4 | 0,5 | CLO5 | 5 | Đối chiếu OWASP 2026 có bằng chứng | [W12][W129][W130][W131][W132][W133][W134] |
| T4.1 | 0,4 | CLO6 | 3 | Docker một lệnh, thực hành tốt | [S01, Chương 4, Module 4.3][W138][W139][W140][W142][W143] |
| T4.2 | 0,3 | CLO6 | 3 | Dịch vụ FastAPI, test | [W89][W90][W91][W92] |
| T4.3 | 0,3 | CLO6 | 3 | Mã nguồn, UX | [S01, Chương 4, Module 4.3][W148, tr.10] |
| T5.1 | 0,25 | CLO4 | 4 | Ràng buộc cứng | [S01, Chương 3, Module 3.2][W150] |
| T5.2 | 0,5 | CLO4 | 4 | Bảng bốn trục có căn cứ | [S01, Chương 3, Câu hỏi ôn tập] |
| T5.3 | 0,5 | CLO4 | 4 | Chi phí token, hoà vốn, số đo | [W95][W87] |
| T5.4 | 0,25 | CLO4 | 4 | Kết luận có điều kiện, vai trò tinh chỉnh | [W65][W66] |
| T6.1 | 0,5 | CLO6 | 5 | Đạo đức, tuân thủ, danh mục 7 mục | [S01, Chương 4, Module 4.4][W148][W150][W152][W156] |
| T6.2 | 0,5 | CLO6 | 5 | Vấn đáp đạo đức, tuân thủ | [W148][W150][W155] |

Mức Bloom của tiêu chí trong `spec.json` là mức cao nhất mà tiêu chí đo; một số chỉ báo bên trong đo ở mức thấp hơn (ví dụ T1a.2, T1a.3 là kết quả vận hành, Bloom 3). Tỉ lệ điểm ở mức ≥4 tính theo chỉ báo: T1a.1, T2.2, T2.3, T2.4, T3.1, T3.3, T3.4, T5.1–T5.4, T6.1, T6.2 = 0,5 × 10 + 0,75 + 0,25 × 2 = 6,25 điểm (62,5%). **Con số dùng cho báo cáo CLO và kiểm định là 85%** (theo tiêu chí, khớp mức Bloom của từng item trong `spec.json` và bảng mục 3); con số 62,5% chỉ để giảng viên tham khảo khi xem phần điểm thực sự đòi tư duy bậc cao bên trong từng tiêu chí, không đưa vào báo cáo CLO.

## 5. Câu hỏi vấn đáp × CLO
| Nhóm câu | CLO | Bloom | Dùng cho | Số câu trong bộ |
|---|---|---|---|---|
| V0 (commit của thành viên) | theo mảng commit | 3–6 | $k_i$ | 1 mỗi thành viên |
| V3.1–V3.3 | CLO3 | 3 | Câu nối tiếp V0, dự phòng | 3 |
| V4.1–V4.3 | CLO4 | 4 | Câu nối tiếp V0, dự phòng | 3 |
| V5.1–V5.6 | CLO5 | 4–5 | Câu nối tiếp V0, dự phòng | 6 |
| V6.1–V6.6 | CLO6 | 3–6 | Câu nối tiếp V0, dự phòng | 6 |
| VT6.1–VT6.6 | CLO6 | 5 | $T6.2_i$ | 6 |

## 6. Nguồn gốc đề và mức cải biên
- Nền đề: đồ án Chương 4 của S01 (4 yêu cầu: RAG có trích dẫn, Agent ≥2 tool, Guardrails và handoff, FastAPI/Docker và Evals ≥20 câu; rubric 4 tiêu chí 3,0/2,5/2,5/2,0) [S01, Chương 4, Bài thực hành Chương 4].
- Cải biên theo đề cương 7.3: tách T1 thành T1a (RAG, CLO6) và T1b (đầu ra có cấu trúc, CLO3); thêm đối chiếu OWASP 2026 vào T3 [W12]; thêm T5 phân tích đánh đổi (CLO4) và T6 bảo vệ, đạo đức (CLO6); trọng số đổi thành 1,5/0,5/2,0/2,5/1,0/1,5/1,0. Rubric chỉ báo, bộ câu hỏi vấn đáp, danh sách đề tài và đáp án mẫu là mới. Registry không có nguồn nhóm `exam`/`exercise` cho học phần này.
