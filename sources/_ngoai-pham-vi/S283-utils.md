<!-- source: S283 | 09-BS/Lap_trinh_AI/04_Goi_thuc_hanh/giang_vien/AI04/utils.py -->
# [S283] utils.py

import json
from pathlib import Path

def clean_tags(values):
    result = []; seen = set()
    for item in values:
        if not isinstance(item, str):
            continue
        item = item.strip().lower()
        if item and item not in seen:
            seen.add(item); result.append(item)
    return result

def save_json(path, data):
    try:
        with Path(path).open('w', encoding='utf-8') as stream:
            json.dump(data, stream, ensure_ascii=False, indent=2)
    except OSError:
        return False
    return True
