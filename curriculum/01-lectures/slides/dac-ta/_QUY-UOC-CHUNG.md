# Quy ước chung cho đặc tả slide — Lập trình AI (AI401)

Tệp này áp dụng cho mọi đặc tả `tuan-01.md` … `tuan-15.md` trong cùng thư mục. Agent dựng PPTX đọc tệp này trước, rồi đọc đặc tả của tuần cần dựng.

## 1. Nguồn và phạm vi

- Nguồn nội dung duy nhất: bài giảng `curriculum/01-lectures/tuan-XX.md` (đã qua phản biện) và lab `curriculum/02-labs/lab-XX/README.md`. Không thêm kiến thức ngoài hai nguồn này.
- Giữ nguyên mã trích dẫn `[S01, Module x.y]`, `[Wxx]` trong ghi chú người nói. Trên slide chỉ ghi nguồn cho hình, bảng số liệu và định nghĩa (chữ 11 pt, góc dưới trái vùng nội dung).
- Chỗ bài giảng ghi `[Cần bổ sung tài liệu]` thì không đưa khẳng định đó lên slide dưới dạng sự thật có nguồn; nếu cần cho mạch bài, ghi ở ghi chú người nói kèm nhãn "chưa có nguồn".

## 2. Mẫu thiết kế

- Mẫu: `templates/pptx/VPU-Slide-Template.pptx` (nhận diện Victoria Pacific University, 16:9). Giảng viên chép tệp mẫu vào đường dẫn này trước khi dựng.
- Quy tắc nhận diện theo skill `vpu-pptx`: màu Navy `2D3A7E`, Radiant Gold `F3C844`, Crimson `E31D42`, chữ thân `595959`; font GMV DIN Pro (tiêu đề GMV DIN Pro Black, viết hoa). Riêng mã nguồn dùng font đơn cách `Consolas` 14–16 pt (ngoại lệ có chủ đích, vì GMV DIN Pro không phải font đơn cách).
- Sáu kiểu slide của mẫu, dùng đúng mã sau trong đặc tả:

| Mã | Kiểu | Dùng khi |
|---|---|---|
| K1 | Bìa navy | Slide 1 |
| K2 | Nội dung + 2–4 thẻ | Vài ý song song; thẻ chỉ có chữ hoặc biểu tượng nếu không có ảnh thật |
| K3 | Ngăn phần (nền vàng) | Mở đầu mỗi phần lớn |
| K4 | Ảnh toàn nền + dải navy | Câu hỏi mở đầu, thông điệp lớn; dùng ảnh nền có sẵn trong mẫu |
| K5 | Văn bản + hình | Phần lớn slide nội dung: chữ trái, hình/sơ đồ/mã phải |
| K6 | Cảm ơn | Slide cuối |

- Bổ sung ngoài mẫu theo yêu cầu của giảng viên: (a) **đánh số mọi slide**, kể cả bìa, chữ 12 pt trắng trên dải navy dưới cùng bên trái (slide K3 nền vàng không có dải navy: cùng vị trí, chữ navy); (b) **logo VPU nhỏ ở trên**, góc trên phải của slide K2, K5 (cao 0,6 in, lấy từ logo trên slide bìa của mẫu).

## 3. Giới hạn chữ

- Tiêu đề: viết hoa, tối đa 40 ký tự, không dấu chấm cuối.
- Thân slide: tối đa 5 dòng, mỗi dòng tối đa khoảng 12 từ, cỡ 18 pt trở lên. Slide hỗ trợ lời giảng, không chép bài giảng.
- Phần giảng chi tiết đặt trong ghi chú người nói (2–5 câu, lấy ý từ bài giảng, giữ mã trích dẫn).

## 4. Hình, sơ đồ, công thức, mã

Mỗi slide có tối đa một hình chính. Chỉ dùng các loại sau, ghi rõ trong đặc tả:

| Loại | Cách dựng | Ràng buộc độ chính xác |
|---|---|---|
| `SO-DO` | Vẽ lại bằng shape native của PowerPoint từ khối mermaid hoặc mô tả trong bài giảng | Nhãn chép nguyên văn từ bài giảng; không thêm nút, không đổi chiều mũi tên |
| `BANG` | Bảng native | Số liệu và chữ chép nguyên văn từ bảng trong bài giảng; tối đa 5 hàng × 4 cột, dài hơn thì tách slide |
| `BIEU-DO` | Biểu đồ native từ số liệu trong bài giảng | Chỉ dùng số đã có trong bài giảng/lab; ghi "số liệu giả lập" nếu bài giảng ghi vậy |
| `CONG-THUC` | Dựng ảnh PNG từ LaTeX nguyên văn trong bài giảng (matplotlib mathtext hoặc LaTeX), nền trong suốt | Chép LaTeX đúng từng ký tự; kiểm tra bằng mắt sau khi dựng |
| `MA` | Hộp mã nền xám rất nhạt, Consolas | Tối đa 12 dòng, chép nguyên văn từ bài giảng; được cắt bớt dòng nhưng không sửa |
| `HINH-GOC` | Hình gốc từ tài liệu có trong danh mục nguồn của bài giảng (ví dụ hình kiến trúc trong bài báo được trích `[Wxx]`) | Ghi tên tài liệu, số hình, URL ở đặc tả; nếu không tải được hình gốc thì để khung `[CHÈN HÌNH: …]` và ghi vào nhật ký, tuyệt đối không tự vẽ thay hay sinh ảnh bằng AI |

Không dùng ảnh minh hoạ chung chung, clip-art, ảnh AI tạo ra. Ảnh nền K4 dùng ảnh có sẵn trong mẫu.

## 5. Cấu trúc một bộ slide (buổi LT 100 phút)

1. K1 bìa: tên tuần + tên bài; phụ đề "Lập trình AI · Tuần N · Khoa Hàng không và Công nghệ ứng dụng".
2. K5 mục tiêu bài học (rút gọn từ mục 1 bài giảng, kèm CLO).
3. K4 câu hỏi mở đầu (lấy từ kế hoạch lên lớp mục 9).
4. Các phần nội dung (mục 3 bài giảng): mỗi phần lớn mở bằng K3, rồi 2–5 slide K5/K2.
5. Ví dụ minh hoạ (mục 4): 1–2 slide mỗi ví dụ quan trọng.
6. Lỗi thường gặp (mục 5): 1–2 slide.
7. Tóm tắt (mục 6): 1 slide.
8. Câu hỏi ôn tập nhanh: 1 slide, 2–3 câu.
9. Phần thực hành (nếu tuần có lab): K3 "THỰC HÀNH" + 1–2 slide giới thiệu lab (mục tiêu, cách nộp) theo `lab-XX/README.md`; không đưa lời giải.
10. K6 cảm ơn.

Tổng 20–28 slide. Tuần đánh giá (tuần 8) và tuần bảo vệ (tuần 15) theo đặc tả riêng của tuần đó.

## 6. Mẫu khai báo một slide trong đặc tả

```
### S07 · K5 · TIÊU ĐỀ VIẾT HOA
- Thông điệp: một câu nói slide này muốn người học nhớ.
- Chữ trên slide:
  - dòng 1
  - dòng 2
- Hình: SO-DO | BANG | BIEU-DO | CONG-THUC | MA | HINH-GOC — mô tả, và vị trí nguồn trong bài giảng (mục/ví dụ)
- Ghi chú người nói: 2–5 câu, giữ mã trích dẫn.
- Nguồn: [S01, Module …], [W…]
```

Slide không có hình thì ghi `Hình: không`.
