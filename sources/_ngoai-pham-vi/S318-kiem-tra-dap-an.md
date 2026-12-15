<!-- source: S318 | 09-BS/Lap_trinh_AI/04_Goi_thuc_hanh/giang_vien/kiem_tra_dap_an.py -->
# [S318] kiem_tra_dap_an.py

# Chạy từ thư mục giang_vien: python kiem_tra_dap_an.py
from pathlib import Path
import os,sys,json,threading,contextlib,io
os.environ['MPLBACKEND']='Agg';os.environ['NO_PROXY']='127.0.0.1,localhost'
os.environ['EXAM_API_KEY']='exam-demo-key';os.environ['LOKY_MAX_CPU_COUNT']='2'
from mock_api_server import make_server
ROOT=Path(__file__).resolve().parent
server=make_server(0);threading.Thread(target=server.serve_forever,daemon=True).start()
os.environ['EXAM_API_URL']=f'http://127.0.0.1:{server.server_port}'
report=[]
try:
 for folder in sorted(ROOT.glob('AI??')):
  current=Path.cwd();sys.path.insert(0,str(folder));os.chdir(folder)
  for name in ['utils','api_client']:sys.modules.pop(name,None)
  try:
   ns={};nb=json.loads(Path('bai_lam.ipynb').read_text(encoding='utf-8'))
   with contextlib.redirect_stdout(io.StringIO()):
    for cell in nb['cells']:
     if cell['cell_type']=='code':exec(''.join(cell['source']),ns)
   assert ns['api_results']['ok']['ok']
   for key,expected in [('missing_key','missing_key'),('rate_limit','rate_limit'),('invalid_json','invalid_json'),('bad_schema','invalid_schema'),('timeout','timeout')]:assert ns['api_results'][key]['error']==expected
   assert ns['clean'].id.is_unique
   report.append({'code':folder.name,'status':'PASS','metrics':ns['metrics']})
   print(folder.name,'PASS')
  except Exception as exc:
   report.append({'code':folder.name,'status':'FAIL','error':type(exc).__name__+': '+str(exc)});print(folder.name,'FAIL',exc)
  finally:sys.path.pop(0);os.chdir(current)
finally:server.shutdown();server.server_close()
(ROOT/'Kiem_tra_moi_truong_moi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
if len(report)!=6 or any(r['status']!='PASS' for r in report):raise SystemExit(1)
print('6/6 passed. This does not replace a timed student pilot.')
