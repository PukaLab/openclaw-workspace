from pathlib import Path
from datetime import datetime, timezone
import os
import runpy

log_dir = Path(os.environ.get("OPENCLAW_LOG_DIR", "/data/openclaw-logs"))
log_dir.mkdir(parents=True, exist_ok=True)
log_file = log_dir / f"commands-{datetime.now(timezone.utc):%Y-%m-%d}.log"
with log_file.open('a', encoding='utf-8') as f:
    f.write(f"{datetime.now(timezone.utc):%Y-%m-%dT%H:%M:%SZ} | purpose: scan pending alert events | command: python3 /data/.openclaw/skills/weekly-report/scripts/scan_alerts.py\n")

runpy.run_path('/data/.openclaw/skills/weekly-report/scripts/scan_alerts.py', run_name='__main__')
