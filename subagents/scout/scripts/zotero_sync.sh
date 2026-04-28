#!/usr/bin/env bash
set -euo pipefail
set -a
source /data/.openclaw/.env
set +a

: "${ZOTERO_USER_ID:?missing ZOTERO_USER_ID}"
: "${ZOTERO_API_KEY:?missing ZOTERO_API_KEY}"

/data/.openclaw/workspace/subagents/scout/.venv/bin/python /data/.openclaw/workspace/subagents/scout/scripts/zotero_sync.py
