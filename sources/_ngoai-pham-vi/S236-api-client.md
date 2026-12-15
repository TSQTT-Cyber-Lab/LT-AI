<!-- source: S236 | 09-BS/Lap_trinh_AI/04_Goi_thuc_hanh/giang_vien/AI02/api_client.py -->
# [S236] api_client.py

import os
import requests

def analyze(metrics, tags, exam_code, case='ok', timeout=0.5):
    key = os.getenv('EXAM_API_KEY')
    if not key:
        return {'ok': False, 'error': 'missing_key'}
    url = os.getenv('EXAM_API_URL', 'http://127.0.0.1:8765') + '/v1/analyze'
    try:
        response = requests.post(url,
            headers={'Authorization': f'Bearer {key}', 'X-Exam-Case': case},
            json={'exam_code': exam_code, 'metrics': metrics, 'tags': tags},
            timeout=timeout)
        response.raise_for_status()
        body = response.json()
    except requests.exceptions.Timeout:
        return {'ok': False, 'error': 'timeout'}
    except requests.exceptions.HTTPError as exc:
        status = exc.response.status_code
        return {'ok': False, 'error': 'rate_limit' if status == 429 else 'http_error', 'status': status}
    except requests.exceptions.JSONDecodeError:
        return {'ok': False, 'error': 'invalid_json'}
    except requests.exceptions.RequestException:
        return {'ok': False, 'error': 'network_error'}
    if not isinstance(body, dict) or not isinstance(body.get('summary'), str) or not body['summary'].strip():
        return {'ok': False, 'error': 'invalid_schema'}
    return {'ok': True, 'summary': body['summary']}
