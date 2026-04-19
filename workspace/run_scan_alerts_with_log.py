from pathlib import Path
from datetime import datetime, timezone
import subprocess
import sys
import os

log_dir = Path(os.environ.get("OPENCLAW_LOG_DIR", "/data/openclaw-logs"))
log_dir.mkdir(parents=True, exist_ok=True)
log_path = log_dir / f"commands-{datetime.now(timezone.utc):%F}.log"
cmd = 'python3 /data/.openclaw/skills/weekly-report/scripts/scan_alerts.py'
with log_path.open('a', encoding='utf-8') as f:
    f.write(f"{datetime.now(timezone.utc):%Y-%m-%dT%H:%M:%SZ} | Check pending alert events via scan_alerts.py | {cmd}\n")
result = subprocess.run(['python3', '/data/.openclaw/skills/weekly-report/scripts/scan_alerts.py'], capture_output=True, text=True)
sys.stdout.write(result.stdout)
sys.stderr.write(result.stderr)
raise SystemExit(result.returncode)
