<!-- source: S321 | 09-BS/Lap_trinh_AI/04_Goi_thuc_hanh/giang_vien/mock_api_server.py -->
# [S321] mock_api_server.py

"""Dịch vụ REST mô phỏng dùng cho thi; không gọi mô hình AI thật."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json,time,argparse
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def send_data(self,status,data,raw=False):
        body=data.encode() if raw else json.dumps(data,ensure_ascii=False).encode()
        self.send_response(status); self.send_header('Content-Type','application/json; charset=utf-8'); self.send_header('Content-Length',str(len(body))); self.end_headers()
        try:self.wfile.write(body)
        except (BrokenPipeError,ConnectionResetError,ConnectionAbortedError):pass
    def do_GET(self):
        if self.path=='/health':self.send_data(200,{'status':'ok','service':'exam-mock'})
        else:self.send_data(404,{'error':'not_found'})
    def do_POST(self):
        if self.path!='/v1/analyze':return self.send_data(404,{'error':'not_found'})
        if self.headers.get('Authorization')!='Bearer exam-demo-key':return self.send_data(401,{'error':'unauthorized'})
        try:
            size=int(self.headers.get('Content-Length','0'))
            if size>100000:return self.send_data(413,{'error':'too_large'})
            payload=json.loads(self.rfile.read(size))
        except (ValueError,TypeError):return self.send_data(400,{'error':'invalid_json'})
        if not isinstance(payload,dict) or not isinstance(payload.get('metrics'),dict) or not isinstance(payload.get('exam_code'),str) or not isinstance(payload.get('tags'),list):return self.send_data(400,{'error':'invalid_schema'})
        case=self.headers.get('X-Exam-Case','ok')
        if case=='rate_limit':return self.send_data(429,{'error':'rate_limit'})
        if case=='invalid_json':return self.send_data(200,'{invalid',True)
        if case=='bad_schema':return self.send_data(200,{'summary':17})
        if case=='timeout':time.sleep(1.5)
        self.send_data(200,{'summary':f"{payload['exam_code']}: received {len(payload['metrics'])} metrics. Verify conclusions with the computed results.",'model':'exam-mock','request_id':'fixed-demo'})
def make_server(port=8765):return ThreadingHTTPServer(('127.0.0.1',port),Handler)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=8765);a=p.parse_args()
    server=make_server(a.port);print(f'Exam mock ready on http://127.0.0.1:{server.server_port}',flush=True)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close()
