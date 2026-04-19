#!/usr/bin/env python3
from datetime import datetime
from pathlib import Path
import shutil

STATE = Path('/data/.openclaw/workspace/puka-state')
FILES = ['counters.json', 'events.jsonl', 'skills-history.jsonl']
STAMP = datetime.now().strftime('%Y-%m')

STATE.mkdir(parents=True, exist_ok=True)
for name in FILES:
    src = STATE / name
    if src.exists() and src.stat().st_size > 0:
        dst = STATE / f'{name}.{STAMP}'
        if not dst.exists():
            shutil.move(str(src), str(dst))
    if not src.exists():
        src.write_text('{}\n' if name.endswith('.json') else '')
