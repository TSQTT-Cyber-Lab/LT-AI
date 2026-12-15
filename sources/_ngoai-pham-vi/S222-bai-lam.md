<!-- source: S222 | 09-BS/Lap_trinh_AI/04_Goi_thuc_hanh/giang_vien/AI01/bai_lam.ipynb -->
# [S222] bai_lam.ipynb

# AI01 — Phân loại khách hàng rời dịch vụ
Lập trình cho AI và khoa học dữ liệu | CNTT114V1 | Thực hành A3 | 60 phút | 10 điểm

x1: Số lượt sử dụng trong tháng; x2: Số phút hỗ trợ trong tháng; y: Rời dịch vụ (1: có, 0: không). Dữ liệu tổng hợp, không phải người dùng thật; id là mã quan sát; region là nhóm A/B giả lập. x2 âm là lỗi.

ĐÁP ÁN GIẢNG VIÊN

```python
from pathlib import Path
import json, os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.cluster import KMeans
from sklearn.metrics import confusion_matrix, precision_score, recall_score, f1_score, mean_absolute_error, mean_squared_error
from utils import clean_tags, save_json
from api_client import analyze
RESULT = Path('ket_qua'); RESULT.mkdir(exist_ok=True)
FEATURES = ['x1', 'x2']

```

```python
raw=pd.read_csv('train.csv')
raw_test=pd.read_csv('test.csv')

```

## B1 – CLO 1 (1,5 điểm; 8 phút). Hoàn thiện utils.py: clean_tags(values) bỏ phần tử không phải chuỗi, strip và lower chuỗi, bỏ chuỗi rỗng, loại trùng nhưng giữ thứ tự xuất hiện đầu tiên. save_json(path, data) ghi JSON UTF-8 bằng with, trả True khi thành công và False khi gặp OSError. Gọi hai hàm từ notebook với tags.json và lưu tags_clean.json; kiểm tra trường hợp rỗng và lỗi đường dẫn.

```python
tags=clean_tags(json.loads(Path('tags.json').read_text(encoding='utf-8')))
assert tags==['web','mobile']
assert clean_tags([])==[]
assert save_json(RESULT/'tags_clean.json',tags)
assert save_json(RESULT,tags) is False  # RESULT là thư mục, không phải tệp
print(tags)

```

clean_tags dùng list để giữ thứ tự và set để phát hiện trùng; kết quả [web, mobile]. save_json bắt OSError, không nuốt lỗi lập trình ngoài yêu cầu.

## B2 – CLO 2 (1,5 điểm; 10 phút). Nạp CSV; bỏ dòng trùng id, chuyển x2 âm thành thiếu, điền x1/x2 thiếu bằng trung vị. Với train/test, chỉ học trung vị trên train rồi dùng lại cho test. Lưu clean.csv, tổng hợp số quan sát và trung bình x1 theo region vào summary.csv; vẽ scatter x1–x2 có nhãn trục, lưu eda.png và ghi một nhận xét dựa trên kết quả. Không dùng id/region làm đặc trưng. Tạo một commit Git sau bước này.

```python
def prepare(frame):
    frame=frame.drop_duplicates('id').copy()
    frame.loc[frame.x2<0,'x2']=np.nan
    return frame
clean=prepare(raw)
median=clean[FEATURES].median()
clean[FEATURES]=clean[FEATURES].fillna(median)
test=prepare(raw_test)
test[FEATURES]=test[FEATURES].fillna(median)
clean.to_csv(RESULT/'clean.csv',index=False)
summary=clean.groupby('region').agg(n=('id','count'),mean_x1=('x1','mean'))
summary.to_csv(RESULT/'summary.csv');print(summary)
plt.scatter(clean.x1,clean.x2,s=12,alpha=.6)
plt.xlabel('x1');plt.ylabel('x2');plt.title('EDA')
plt.tight_layout();plt.savefig(RESULT/'eda.png');plt.close()
print(clean[FEATURES].describe())

```

Mã có giám sát: clean 180 dòng, test 60; mã phân cụm: 240 dòng. Không còn trùng id hay thiếu x1/x2. Nhận xét phải có căn cứ từ biểu đồ/tổng hợp.

## B3 – CLO 3 (2,5 điểm; 15 phút). Tạo pipeline StandardScaler + LogisticRegression(max_iter=1000, random_state=42); huấn luyện trên train với x1/x2 để dự đoán y. Trên test, tính ma trận nhầm lẫn theo [0,1], Precision, Recall, F1 cho lớp 1 ở ngưỡng 0,5. Lưu metrics.json và predictions.csv gồm id,y_true,y_pred. Diễn giải Recall theo bài toán và nêu một giới hạn.

```python
model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=42))
model.fit(clean[FEATURES],clean.y)
pred = model.predict(test[FEATURES])
metrics = {'precision':float(precision_score(test.y,pred,zero_division=0)), 'recall':float(recall_score(test.y,pred,zero_division=0)), 'f1':float(f1_score(test.y,pred,zero_division=0)), 'confusion_matrix':confusion_matrix(test.y,pred,labels=[0,1]).tolist()}
pd.DataFrame({'id':test.id,'y_true':test.y,'y_pred':pred}).to_csv(RESULT/'predictions.csv',index=False)
assert save_json(RESULT/'metrics.json',metrics)
print(metrics)

```

Recall cho biết tỉ lệ trường hợp thực sự thuộc lớp 1 được phát hiện. Tính trên test đã tách; không điều chỉnh mô hình hoặc trung vị từ test. Một chỉ số tổng hợp chưa chứng minh mô hình công bằng hoặc đủ tốt khi triển khai.

## B4 – CLO 5 (3,0 điểm; 18 phút). Hoàn thiện api_client.analyze(metrics,tags,exam_code,case="ok",timeout=0.5) theo API_CONTRACT.md: đọc khóa từ EXAM_API_KEY, POST JSON qua HTTP, có timeout và kiểm tra trạng thái/schema. Xử lý thành công, thiếu khóa, HTTP 429, JSON không hợp lệ, schema không hợp lệ và timeout; không làm dừng toàn notebook. Chạy sáu ca được cấp và lưu api_results.json. Không hard-code/in khóa; cấu hình .gitignore bỏ qua .env và bộ nhớ đệm. Trong README, nêu host–client–server và đề xuất một MCP tool phù hợp dữ liệu của mã đề; không cần cài MCP server.

```python
api_results={}
for case in ['ok','rate_limit','invalid_json','bad_schema','timeout']:
    api_results[case]=analyze(metrics,tags,'AI01',case=case,timeout=0.5)
original_key=os.environ.pop('EXAM_API_KEY',None)
try:api_results['missing_key']=analyze(metrics,tags,'AI01')
finally:
    if original_key is not None:os.environ['EXAM_API_KEY']=original_key
assert save_json(RESULT/'api_results.json',api_results)
print(api_results)

```

POST thực đến dịch vụ mô phỏng. Khóa chỉ lấy từ môi trường; không ghi khóa vào log/README. Host là ứng dụng AI, client thuộc host kết nối server; server cung cấp tool đọc/tổng hợp dữ liệu (ví dụ summarize_metrics). REST endpoint ở đề chưa phải MCP server. Không cần coi dịch vụ mô phỏng là LLM thật.

## B5 – CLO 4 (1,5 điểm; 9 phút, gồm nộp). Hoàn thiện README theo mẫu: mục tiêu, luồng dữ liệu → làm sạch → EDA → mô hình → API → báo cáo, kết quả số và giới hạn, nguồn/công cụ, cách chạy lại. Kiểm chứng phản hồi API bằng metrics.json; không coi văn bản mô phỏng là kết luận AI đã xác thực. Restart & Run All, lưu notebook; tạo commit hoàn thiện (ít nhất hai commit của sinh viên có thay đổi thực), xuất git_log.txt và lich_su.bundle bằng các lệnh được cấp; nộp một tệp ZIP chứa bài làm và kết quả.

```python
print('Files:', sorted(p.name for p in RESULT.iterdir()))

```

README ghi số thực thi, nguồn dữ liệu tổng hợp và giới hạn. Git bundle là bản lưu lịch sử cục bộ; không đẩy bài thi lên GitHub.