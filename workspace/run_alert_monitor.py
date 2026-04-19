from datetime import datetime, timezone
from pathlib import Path
import os
import subprocess
import sys

cmd = [
    "python3",
    "/data/.openclaw/skills/weekly-report/scripts/scan_alerts.py",
    "/data/.openclaw/workspace/puka-state/events.jsonl",
]
log_dir = Path(os.environ.get("OPENCLAW_LOG_DIR", "/data/openclaw-logs"))
log_dir.mkdir(parents=True, exist_ok=True)
log_file = log_dir / f"commands-{datetime.now(timezone.utc):%Y-%m-%d}.log"
with log_file.open("a", encoding="utf-8") as f:
    f.write(f"{datetime.now(timezone.utc):%Y-%m-%dT%H:%M:%SZ} | Check pending alert events | {' '.join(cmd)}\n")
result = subprocess.run(cmd, capture_output=True, text=True)
sys.stdout.write(result.stdout)
sys.stderr.write(result.stderr)
raise SystemExit(result.returncode)
