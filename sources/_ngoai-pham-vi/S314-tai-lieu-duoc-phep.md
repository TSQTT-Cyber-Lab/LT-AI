<!-- source: S314 | 09-BS/Lap_trinh_AI/04_Goi_thuc_hanh/giang_vien/AI06/TAI_LIEU_DUOC_PHEP.md -->
# [S314] TAI_LIEU_DUOC_PHEP.md

# Tài liệu ngoại tuyến được phép dùng
Python: isinstance(x,str); str.strip(); str.lower(); set.add(x); list.append(x); with Path(path).open('w',encoding='utf-8') as f: ...; json.dump(data,f); except OSError.
Pandas: read_csv; drop_duplicates('id'); loc[condition,column]; isna; median; fillna; groupby(...).agg(n=('id','count'),mean_x1=('x1','mean')); to_csv.
Matplotlib: scatter; xlabel; ylabel; title; tight_layout; savefig; close.
scikit-learn: fit(X,y); predict(X); StandardScaler; make_pipeline; KMeans(n_clusters=...,random_state=42,n_init=10); labels_; inertia_.
Chỉ số: confusion_matrix(...,labels=[0,1]); precision_score/recall_score/f1_score(...,zero_division=0); mean_absolute_error; np.sqrt(mean_squared_error(...)).
Requests: requests.post(url,headers=...,json=...,timeout=...); response.raise_for_status(); response.json(). Lớp ngoại lệ: Timeout, HTTPError, JSONDecodeError, RequestException; HTTPError.response.status_code.
Môi trường: os.getenv('EXAM_API_KEY'); os.getenv('EXAM_API_URL'); không in giá trị khóa.

## Git (chạy trong thư mục bài thi)
Kho đã được giám thị khởi tạo trước giờ thi; không push lên Internet.
Sau B2, lưu notebook rồi:
    git add utils.py api_client.py bai_lam.ipynb .gitignore ket_qua
    git commit -m "Hoan thanh xu ly du lieu"
Sau khi hoàn thiện, lưu notebook và README rồi:
    git add utils.py api_client.py bai_lam.ipynb README.md .gitignore ket_qua
    git commit -m "Hoan thanh mo hinh va API"
    git log --oneline > git_log.txt
    git bundle create lich_su.bundle --all
Không thêm .env, khóa, thư mục .git hoặc thông tin cấu hình máy vào ZIP. Bản bundle đã lưu lịch sử, không cần ZIP thư mục .git.

## Nộp bài
ZIP chứa bai_lam.ipynb, utils.py, api_client.py, README.md, .gitignore, dữ liệu đầu vào được cấp, thư mục ket_qua, git_log.txt và lich_su.bundle. Tên MSSV_AIxx.zip.
Đầu ra ket_qua: tags_clean.json, clean.csv, summary.csv, eda.png, metrics.json, predictions.csv, api_results.json; đề phân cụm có thêm cluster_profile.csv.
Restart & Run All sau khi sửa module; notebook phải được lưu sau lần chạy cuối. Không có thi viết/vấn đáp riêng.
