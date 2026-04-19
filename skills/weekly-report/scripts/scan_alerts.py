#!/usr/bin/env python3
import json
from datetime import datetime, timezone
from pathlib import Path

STATE = Path('/data/.openclaw/workspace/puka-state')
EVENTS = STATE / 'events.jsonl'
ALERT_STATE = STATE / 'alerts-state.json'
STATE.mkdir(parents=True, exist_ok=True)

if ALERT_STATE.exists():
    try:
        state = json.loads(ALERT_STATE.read_text())
    except Exception:
        state = {}
else:
    state = {}
alerted = set(state.get('alerted_ids', []))

pending = []
if EVENTS.exists():
    for line in EVENTS.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            evt = json.loads(line)
        except Exception:
            continue
        if evt.get('id') in alerted:
            continue
        if evt.get('type') not in {'prompt-injection', 'command-failure-threshold'}:
            continue
        pending.append(evt)

if not pending:
    print('')
    raise SystemExit(0)

lines = []
for evt in pending:
    ts = evt.get('ts', datetime.now(timezone.utc).isoformat())
    if evt.get('type') == 'prompt-injection':
        lines.append(f"🚨 Prompt injection detectada ({ts}): {evt.get('summary','sin resumen')}")
    else:
        lines.append(f"⚠️ Fallo x3 detectado ({ts}): {evt.get('summary','sin resumen')}")
    alerted.add(evt.get('id'))

state['alerted_ids'] = sorted(alerted)[-500:]
ALERT_STATE.write_text(json.dumps(state, ensure_ascii=False, indent=2) + '\n')
print('\n'.join(lines))
