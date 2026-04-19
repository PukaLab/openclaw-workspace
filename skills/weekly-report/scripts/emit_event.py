#!/usr/bin/env python3
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

STATE = Path('/data/.openclaw/workspace/puka-state')
EVENTS = STATE / 'events.jsonl'
STATE.mkdir(parents=True, exist_ok=True)

if len(sys.argv) < 3:
    print('usage: emit_event.py <type> <summary> [json-metadata]', file=sys.stderr)
    sys.exit(2)

etype = sys.argv[1]
summary = sys.argv[2]
meta = {}
if len(sys.argv) >= 4:
    meta = json.loads(sys.argv[3])

event = {
    'id': f"{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')}-{etype}",
    'ts': datetime.now(timezone.utc).isoformat(),
    'type': etype,
    'summary': summary,
    'meta': meta,
}
with EVENTS.open('a', encoding='utf-8') as f:
    f.write(json.dumps(event, ensure_ascii=False) + '\n')
print(event['id'])
