"""Nội dung riêng của từng mã đề A2 (một nguồn dữ kiện duy nhất cho notebook khung, lời giải và đáp án).

Mọi số liệu ở đây là GIẢ LẬP do giảng viên đặt ra cho bài kiểm tra, không phải số đo thật.
Phần 1 cho ma trận nhầm lẫn (TN, FP, FN, TP); các chỉ số trong bảng của đề được TÍNH từ ma trận này
(xem `chi_so()`), nên luôn nhất quán với nhau.
"""
from __future__ import annotations

SEED = 2026


def chi_so(tn, fp, fn, tp):
    n = tn + fp + fn + tp
    acc = (tp + tn) / n
    p = tp / (tp + fp) if tp + fp else 0.0
    r = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * tp / (2 * tp + fp + fn) if tp else 0.0
    return {"accuracy": acc, "precision": p, "recall": r, "f1": f1}


MA_DE = {
    "A": {
        "ten": "Mã đề A",
        "boi_canh_p1": (
            "Một sàn thương mại điện tử xây mô hình phân loại nhị phân dự đoán đơn hàng **có bị hoàn trả** "
            "(nhãn 1) hay không (nhãn 0). Tập train có 800 đơn (160 đơn hoàn trả, 20%), tập test giữ riêng có "
            "200 đơn (40 đơn hoàn trả, 20%). Nhóm thử bốn cấu hình."
        ),
        "mo_hinh_p1": [
            # (mã, mô tả, (tn, fp, fn, tp) train, (tn, fp, fn, tp) test, chẩn đoán đúng)
            ("M0", "Luôn dự đoán \"không hoàn trả\" (mốc so sánh)", (640, 0, 160, 0), (160, 0, 40, 0), "moc"),
            ("M1", "Logistic Regression, `alpha = 1000` (điều chuẩn rất mạnh)", (632, 8, 144, 16), (157, 3, 37, 3),
             "underfitting"),
            ("M2", "Decision Tree, không giới hạn độ sâu", (640, 0, 0, 160), (143, 17, 18, 22), "overfitting"),
            ("M3", "Decision Tree, `max_depth = 4`", (610, 30, 42, 118), (151, 9, 12, 28), "phu_hop"),
        ],
        "csv": "don_hang.csv",
        "cot_ma": "ma_don",
        "cot_nhan": "hoan_tra",
        "tu_dien": [
            ("ma_don", "Mã đơn hàng (định danh, không phải đặc trưng)", "Chuỗi `DH` + 4 chữ số"),
            ("gia_tri_don_k", "Giá trị đơn, nghìn đồng", "Hợp lệ: 10 đến 20000; ngoài khoảng là lỗi nhập liệu"),
            ("so_san_pham", "Số sản phẩm trong đơn", "Hợp lệ: số nguyên ≥ 1"),
            ("khoang_cach_km", "Khoảng cách giao hàng, km", "Có thể khuyết"),
            ("so_lan_mua_truoc", "Số lần khách đã mua trước đơn này", "Số nguyên ≥ 0"),
            ("so_don_hoan_truoc", "Số đơn khách đã hoàn trả trước đây", "Số nguyên, 0 đến so_lan_mua_truoc"),
            ("thoi_gian_giao_ngay", "Số ngày từ lúc đặt đến lúc giao", "Có thể khuyết"),
            ("danh_gia_shop", "Điểm đánh giá trung bình của shop (3,0–5,0)", "Có thể khuyết"),
            ("phuong_thuc_tt", "Phương thức thanh toán", "`COD`, `the`, `vi_dien_tu`"),
            ("hoan_tra", "Nhãn: 1 = đơn bị hoàn trả, 0 = không", "Không khuyết"),
        ],
        "quy_tac_khong_hop_le": {"gia_tri_don_k": (10, 20000), "so_san_pham": (1, None)},
        "dac_trung": {
            "ten_ty_le": "ty_le_hoan_truoc", "tu": "so_don_hoan_truoc", "mau": "so_lan_mua_truoc",
            "mo_ta_ty_le": "tỉ lệ đơn đã hoàn trả trên số lần mua trước",
            "ten_nhi_phan": "la_cod", "cot_pl": "phuong_thuc_tt", "gia_tri_pl": "COD",
            "mo_ta_nhi_phan": "1 nếu `phuong_thuc_tt` là `\"COD\"`, ngược lại 0",
            "bo_cot": ["phuong_thuc_tt"],
        },
        "boi_canh_p2": (
            "Bộ dữ liệu `don_hang.csv` (1200 đơn, **giả lập** do giảng viên sinh bằng mã có seed cố định, "
            "không phải dữ liệu thật của doanh nghiệp nào). Mục tiêu: dự đoán `hoan_tra`. Bộ phận chăm sóc "
            "khách hàng sẽ gọi xác nhận trước những đơn được dự đoán là 1; bỏ sót đơn sắp hoàn trả gây mất phí "
            "vận chuyển hai chiều, còn gọi nhầm một đơn bình thường chỉ tốn một cuộc gọi."
        ),
        # Phần 3
        "the_du_lieu": "tin_nhan",
        "ten_tin": "tin nhắn của khách",
        "boi_canh_p3": (
            "Bộ phận chăm sóc khách hàng muốn biến tin nhắn tự do của khách thành bản ghi JSON để đưa vào hệ "
            "thống xử lý yêu cầu đổi/trả. Dùng chuỗi 2 prompt với `mock_llm`: bước 1 **trích ý** từ tin nhắn, "
            "bước 2 **xuất JSON** từ ghi chú của bước 1."
        ),
        "schema": [
            ("ma_don", "str", "mã đơn, đúng mẫu `DH` + 4 chữ số"),
            ("loai_yeu_cau", "str", "một trong `doi_hang`, `tra_hang`, `huy_don`, `khac`"),
            ("so_tien", "int", "số tiền khách đề nghị (đồng), số nguyên ≥ 0; 0 nghĩa là khách không nêu"),
            ("can_goi_lai", "bool", "`true` nếu cần nhân viên gọi lại"),
        ],
        "nhan_hop_le": ["doi_hang", "tra_hang", "huy_don", "khac"],
        "quy_tac_nghiep_vu": [
            "R1. `ma_don` khớp mẫu `DH` + đúng 4 chữ số.",
            "R2. `so_tien` ≥ 0.",
            "R3. Nếu `so_tien` ≥ 1000000 thì `can_goi_lai` phải là `true`.",
        ],
        "tin": [
            "Mình muốn đổi size áo của đơn DH0417, áo rộng quá. Giá 259k.",
            "GẤP: đơn DH0588 giao nhầm màu, tôi muốn trả hàng và hoàn 1.250.000đ trong hôm nay.",
            "Shop ơi đơn DH0631 tai nghe bị rè một bên, cho em trả lại nhé.",
            "Tôi đặt nhầm, xin huỷ đơn DH0702 giúp tôi, đơn 480 nghìn.",
            "Đơn DH0755 thiếu 1 hộp sữa, tôi đã dùng voucher 50k, muốn được hoàn 185.000đ.",
        ],
        "tin_an": [   # chỉ giảng viên dùng khi chấm, KHÔNG có trong đề
            "Gấp nhé, đơn DH0890 bị vỡ ly, tôi muốn trả hàng, hoàn 320k.",
            "Đơn DH0912 giao thiếu, tôi có dùng voucher 30k, xin hoàn 90k.",
            "Cho tôi hỏi đơn DH0950 bao giờ tới vậy?",
        ],
        # Phần 3 - giải mã
        "ngu_canh_giai_ma": "Câu trả lời tự động đang sinh dở: \"Đơn hàng của quý khách sẽ được ...\"",
        "tu_vung": ["giao", "hoàn_tiền", "xử_lý", "kiểm_tra", "đổi", "huỷ", "gửi_lại", "<eos>"],
        "logits": [2.8, 2.2, 1.9, 1.2, 0.6, 0.1, -0.4, -1.3],
        "cau_hinh": {"X": {"temperature": 0.5, "top_k": 3}, "Y": {"temperature": 1.5, "top_k": 6}},
    },
    "B": {
        "ten": "Mã đề B",
        "boi_canh_p1": (
            "Một công ty cấp nước xây mô hình phân loại nhị phân dự đoán máy bơm **gặp sự cố trong 30 ngày tới** "
            "(nhãn 1) hay không (nhãn 0). Tập train có 1000 máy (200 máy gặp sự cố, 20%), tập test giữ riêng có "
            "250 máy (50 máy gặp sự cố, 20%). Nhóm thử bốn cấu hình."
        ),
        "mo_hinh_p1": [
            ("M0", "Luôn dự đoán \"không sự cố\" (mốc so sánh)", (800, 0, 200, 0), (200, 0, 50, 0), "moc"),
            ("M1", "Decision Tree, không giới hạn độ sâu, `min_samples_leaf = 1`", (799, 1, 2, 198),
             (179, 21, 23, 27), "overfitting"),
            ("M2", "Logistic Regression, `alpha = 2000` (điều chuẩn rất mạnh)", (790, 10, 182, 18), (197, 3, 46, 4),
             "underfitting"),
            ("M3", "Decision Tree, `max_depth = 5`", (760, 40, 48, 152), (188, 12, 14, 36), "phu_hop"),
        ],
        "csv": "may_bom.csv",
        "cot_ma": "ma_may",
        "cot_nhan": "hong_30_ngay",
        "tu_dien": [
            ("ma_may", "Mã máy bơm (định danh, không phải đặc trưng)", "Chuỗi `MB` + 4 chữ số"),
            ("tuoi_may_thang", "Tuổi máy, tháng", "Có thể khuyết"),
            ("gio_chay_tb_ngay", "Số giờ chạy trung bình mỗi ngày", "Hợp lệ: 0 đến 24; ngoài khoảng là lỗi ghi"),
            ("nhiet_do_tb_c", "Nhiệt độ vỏ động cơ trung bình, °C",
             "Hợp lệ: 0 đến 150; cảm biến lỗi ghi `-999`; có thể khuyết"),
            ("do_rung_mm_s", "Độ rung trung bình, mm/s", "Có thể khuyết"),
            ("so_lan_bao_tri_12t", "Số lần bảo trì trong 12 tháng qua", "Số nguyên ≥ 0"),
            ("so_su_co_12t", "Số sự cố trong 12 tháng qua", "Số nguyên ≥ 0"),
            ("nguon_dien", "Nguồn điện chính", "`luoi`, `may_phat`, `nang_luong_mt`"),
            ("khu_vuc", "Khu vực đặt trạm", "`Bac`, `Trung`, `Nam`"),
            ("hong_30_ngay", "Nhãn: 1 = gặp sự cố trong 30 ngày tới, 0 = không", "Không khuyết"),
        ],
        "quy_tac_khong_hop_le": {"gio_chay_tb_ngay": (0, 24), "nhiet_do_tb_c": (0, 150)},
        "dac_trung": {
            "ten_ty_le": "su_co_moi_bao_tri", "tu": "so_su_co_12t", "mau": "so_lan_bao_tri_12t",
            "mo_ta_ty_le": "số sự cố trên số lần bảo trì trong 12 tháng",
            "ten_nhi_phan": "la_may_phat", "cot_pl": "nguon_dien", "gia_tri_pl": "may_phat",
            "mo_ta_nhi_phan": "1 nếu `nguon_dien` là `\"may_phat\"`, ngược lại 0",
            "bo_cot": ["nguon_dien", "khu_vuc"],
        },
        "boi_canh_p2": (
            "Bộ dữ liệu `may_bom.csv` (1200 máy, **giả lập** do giảng viên sinh bằng mã có seed cố định, "
            "không phải dữ liệu thật của trạm cấp nước nào). Mục tiêu: dự đoán `hong_30_ngay`. Tổ bảo trì sẽ "
            "kiểm tra trước những máy được dự đoán là 1; bỏ sót một máy sắp hỏng làm gián đoạn cấp nước, còn "
            "kiểm tra nhầm một máy bình thường chỉ tốn một lượt bảo trì."
        ),
        "the_du_lieu": "phieu",
        "ten_tin": "phiếu báo sự cố",
        "boi_canh_p3": (
            "Tổ vận hành muốn biến phiếu báo sự cố viết tự do thành bản ghi JSON để đưa vào hệ thống điều phối "
            "bảo trì. Dùng chuỗi 2 prompt với `mock_llm`: bước 1 **trích ý** từ phiếu, bước 2 **xuất JSON** từ "
            "ghi chú của bước 1."
        ),
        "schema": [
            ("ma_may", "str", "mã máy, đúng mẫu `MB` + 4 chữ số"),
            ("loai_su_co", "str", "một trong `ro_ri`, `qua_nhiet`, `rung_bat_thuong`, `mat_dien`, `khac`"),
            ("muc_do", "int", "mức độ, số nguyên 1, 2 hoặc 3"),
            ("can_dung_may", "bool", "`true` nếu phải dừng máy ngay"),
        ],
        "nhan_hop_le": ["ro_ri", "qua_nhiet", "rung_bat_thuong", "mat_dien", "khac"],
        "quy_tac_nghiep_vu": [
            "R1. `ma_may` khớp mẫu `MB` + đúng 4 chữ số.",
            "R2. `muc_do` thuộc {1, 2, 3}.",
            "R3. Nếu `muc_do` = 3 thì `can_dung_may` phải là `true`.",
        ],
        "tin": [
            "Máy MB0213 rò rỉ nước ở mặt bích, mức nhẹ.",
            "KHẨN: MB0347 quá nhiệt, vỏ động cơ nóng bất thường, mức nghiêm trọng.",
            "MB0452 rung bất thường khi khởi động buổi sáng.",
            "Trạm 5 mất điện lưới, máy MB0518 ngừng chạy, mức vừa.",
            "MB0634 rò rỉ dầu mức nặng, tổ vận hành báo đã tự khắc phục tạm thời.",
        ],
        "tin_an": [
            "Khẩn: MB0777 rò rỉ nước mức vừa ở cổ hút.",
            "MB0815 quá nhiệt mức nặng, ca đêm đã tự khắc phục bằng quạt.",
            "MB0901 kêu to bất thường.",
        ],
        "ngu_canh_giai_ma": "Báo cáo tự động đang sinh dở: \"Máy bơm này cần được ...\"",
        "tu_vung": ["kiểm_tra", "bảo_trì", "thay_thế", "dừng", "vệ_sinh", "theo_dõi", "sửa", "<eos>"],
        "logits": [3.0, 2.5, 1.8, 1.4, 0.7, 0.2, -0.5, -1.2],
        "cau_hinh": {"X": {"temperature": 0.6, "top_k": 3}, "Y": {"temperature": 1.4, "top_k": 6}},
    },
}
