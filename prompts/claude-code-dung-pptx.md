# Prompt cho Claude Code: dựng 15 bộ slide PPTX học phần AI401

Dán nguyên tệp này vào Claude Code, mở tại thư mục gốc repo `lt-ai`.
Mỗi lần chạy dựng **một** tuần. Thay `NN` bằng số tuần hai chữ số (01–15).

---

## Nhiệm vụ

Dựng bộ slide tuần `NN` của học phần **Lập trình AI (AI401)** thành tệp `.pptx`
theo đúng đặc tả `curriculum/01-lectures/slides/dac-ta/tuan-NN.md`,
trên mẫu nhận diện Victoria Pacific University.

## Khoá phạm vi (bắt buộc)

- Chỉ dựng slide. **Không** sửa bài giảng, lab, đề cương, đặc tả, đánh giá hay bất kỳ tệp nội dung nào.
- Chữ trên slide, ghi chú người nói, công thức, mã và số liệu lấy **nguyên văn** từ đặc tả.
  Không thêm ý, không diễn đạt lại, không "làm đẹp" câu chữ.
- Không tự vẽ hình minh hoạ thay thế, không dùng ảnh AI sinh, clip-art hay ảnh stock.
- Thấy đặc tả sai, mâu thuẫn hoặc không dựng được: **không tự sửa**. Ghi vào nhật ký sai lệch (mục cuối) rồi làm tiếp phần còn lại.
- Không `git push`. Commit cục bộ trên nhánh hiện tại sau khi xong một bộ.

## Đầu vào

| Tệp | Vai trò |
|---|---|
| `curriculum/01-lectures/slides/dac-ta/_QUY-UOC-CHUNG.md` | Quy ước chung: mã kiểu slide K1–K6, giới hạn chữ, loại hình, đánh số, logo. **Đọc trước tiên.** |
| `curriculum/01-lectures/slides/dac-ta/tuan-NN.md` | Đặc tả từng slide của tuần NN (front matter có `so_slide`, `tep_xuat`). |
| `curriculum/01-lectures/tuan-NN.md` | Bài giảng gốc, chỉ để tra khi đặc tả trỏ tới một khối mermaid, bảng hoặc mã cần chép đủ. |
| `curriculum/02-labs/lab-NN/README.md` | Chỉ để tra phần giới thiệu lab nếu đặc tả trỏ tới. |
| `templates/pptx/VPU-Slide-Template.pptx` | Mẫu nhận diện VPU (16:9). |

**Nếu không có `templates/pptx/VPU-Slide-Template.pptx`: dừng ngay và hỏi giảng viên.** Không dựng từ đầu, không thay bằng mẫu khác.

## Đầu ra

- Tệp: đúng đường dẫn `tep_xuat` trong front matter đặc tả (thư mục `exports/slides/`).
- Nhật ký: `exports/slides/AI401_TuanNN_nhat-ky.md` (mẫu ở cuối tệp này).

## Cách dựng

Dùng skill `vpu-pptx` (và `pptx`) nếu có. Nếu không có skill, làm theo các bước dưới bằng `python-pptx`.

1. Sao chép mẫu sang tệp làm việc; không sửa tệp gốc.
2. Ánh xạ kiểu slide trong đặc tả sang slide mẫu:
   K1 → slide 1 (Bìa) · K2 → slide 2 (Nội dung + thẻ) · K3 → slide 3 (Ngăn phần) ·
   K4 → slide 4 (Ảnh toàn nền + dải navy) · K5 → slide 5 (Văn bản + hình) · K6 → slide 6 (Cảm ơn).
3. **Nhân bản** slide mẫu đúng thứ tự S01…Snn, rồi xoá slide 7–9 (tham chiếu thương hiệu) và các slide mẫu thừa.
   Không tạo slide mới từ layout: layout của mẫu không có placeholder thương hiệu.
4. Sửa chữ bằng cách gán `run.text` cho run đầu và xoá các run còn lại; **không** gán `text_frame.text`
   (sẽ mất font GMV DIN Pro, màu, cỡ). Mỗi dòng "Chữ trên slide" là một đoạn `<a:p>` riêng.
   Tên shape trong mẫu: bìa/ngăn phần `TextBox 8` (tiêu đề), `TextBox 9` (phụ đề);
   nội dung `TextBox 7` (tiêu đề), `TextBox 19` (dòng phụ), `TextBox 20` (mô tả); slide ảnh `TextBox 3`, `TextBox 4`.
   Mọi text mới phải gán tường minh `latin typeface` = `GMV DIN Pro` (tiêu đề `GMV DIN Pro Black`).
5. K2 có 2–4 thẻ: giữ khoảng cách đều như mẫu (2 thẻ rộng ~5.6 in, 3 thẻ ~3.63 in, 4 thẻ ~2.8 in),
   màu nhãn lần lượt Navy, Gold, Crimson. Thẻ chữ (không ảnh) thì xoá ảnh trong thẻ, giữ khung và nhãn.
   Xoá nhóm thẻ không dùng, không để thẻ mồ côi.
6. Hình, theo trường `Hình:` của từng slide:
   - `SO-DO`: dựng bằng shape native của PowerPoint (hộp bo góc + mũi tên), nhãn chép nguyên văn; màu trong palette VPU.
   - `BANG`: bảng native, tối đa 5 hàng × 4 cột, chữ ≥ 14 pt, ô chép nguyên văn.
   - `BIEU-DO`: biểu đồ native, chỉ dùng đúng số trong đặc tả.
   - `CONG-THUC`: kết xuất LaTeX nguyên văn thành PNG nền trong suốt, độ phân giải ≥ 300 dpi
     (`matplotlib` mathtext; công thức có môi trường `cases` hoặc lệnh mathtext không hỗ trợ thì dùng LaTeX đầy đủ, ví dụ `pdflatex` + `standalone`). Lưu cả mã LaTeX vào ghi chú người nói.
   - `MA`: hộp văn bản font Consolas 14–16 pt, nền xám rất nhạt, ≤ 12 dòng, chép nguyên văn (được bớt dòng theo đặc tả, không được sửa dòng).
   - `HINH-GOC`: tải hình gốc từ URL ghi trong đặc tả, cắt đúng hình được nêu, đặt chú thích nguồn 11–12 pt dưới hình.
     Không tải được thì đặt khung chữ `[CHÈN HÌNH: …]` như đặc tả và ghi nhật ký. **Không** vẽ lại, không thay bằng hình khác.
   - `không`: không đặt hình.
7. Bổ sung ngoài mẫu (theo quy ước chung):
   - Số trang trên **mọi** slide kể cả bìa: 12 pt, GMV DIN Pro, trắng, trên dải navy dưới cùng bên trái
     (slide nền vàng K3: dùng navy).
   - Logo VPU nhỏ (cao 0.6 in, lấy từ logo trên slide bìa) ở góc trên phải các slide K2 và K5.
8. Ghi chú người nói: chép trường `Ghi chú người nói` vào phần Notes, thêm dòng cuối `Nguồn: …` từ trường `Nguồn`.
9. Lưu đúng tên `tep_xuat`.

## Kiểm tra trước khi commit (bắt buộc, ghi kết quả vào nhật ký)

1. Số slide trong tệp = `so_slide` trong đặc tả; thứ tự và kiểu slide khớp S01…Snn.
2. Không còn chữ mẫu: tìm `lorem|ipsum|dolor|consectetuer|nonummy` trong toàn bộ text phải rỗng.
3. Mọi tiêu đề viết hoa, khớp đặc tả từng ký tự.
4. So khớp chữ: với mỗi slide, mọi dòng "Chữ trên slide" có mặt nguyên văn trong slide; ghi chú người nói có trong Notes.
5. Font chỉ có GMV DIN Pro / GMV DIN Pro Black / GMV DIN Pro Medium / Consolas; màu chỉ trong palette VPU.
6. Kết xuất kiểm tra: `soffice --headless --convert-to pdf` rồi `pdftoppm -r 60 -png`, xem từng ảnh:
   chữ không tràn khung, không đè nhau, hình không méo, số trang và logo đúng chỗ.
   Lưu ý: máy kiểm tra không có GMV DIN Pro thì LibreOffice thay font rộng hơn nên tiêu đề có thể xuống dòng;
   chỉ coi là lỗi nếu vẫn tràn khi tính dư 10–15%.
7. Mở được bằng `python-pptx` không lỗi.

Đạt hết thì commit:

```
git add exports/slides/AI401_TuanNN_*.pptx exports/slides/AI401_TuanNN_nhat-ky.md
git commit -m "Slide tuần NN: dựng PPTX theo đặc tả"
```

## Mẫu nhật ký `exports/slides/AI401_TuanNN_nhat-ky.md`

```markdown
# Nhật ký dựng slide tuần NN

- Đặc tả: curriculum/01-lectures/slides/dac-ta/tuan-NN.md (so_slide: …)
- Tệp xuất: exports/slides/…pptx (… slide)
- Ngày dựng: …

## Kết quả kiểm tra
| Mục | Đạt/Không | Ghi chú |
|---|---|---|
| Số slide | | |
| Không còn chữ mẫu | | |
| So khớp chữ | | |
| Font và màu | | |
| Kết xuất, tràn chữ | | |

## Sai lệch so với đặc tả
| Slide | Đặc tả yêu cầu | Đã làm | Lý do | Cần giảng viên quyết |
|---|---|---|---|---|

## Hình còn để khung [CHÈN HÌNH]
| Slide | Hình cần | Nguồn / URL |
|---|---|---|
```

## Bàn giao

Báo lại ngắn: tên tệp đã dựng, số slide, số sai lệch, số khung `[CHÈN HÌNH]` còn lại.
Nhắc giảng viên cài font GMV DIN Pro nếu máy trình chiếu chưa có.
