#!/usr/bin/env python3
import json
import os
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path('/data/.openclaw')
WORKSPACE = ROOT / 'workspace'
STATE = WORKSPACE / 'puka-state'
LOG_DIR = Path('/data/openclaw-logs')


def read_json(path, default):
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text())
    except Exception:
        return default


def read_jsonl(path):
    if not path.exists():
        return []
    out = []
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            out.append(json.loads(line))
        except Exception:
            continue
    return out


def git_lines(args):
    try:
        out = subprocess.check_output(['git', '-C', str(ROOT), *args], text=True)
        return [line for line in out.splitlines() if line.strip()]
    except Exception:
        return []


def disk_free():
    try:
        out = subprocess.check_output(['df', '-h', '/data'], text=True).splitlines()
        return out[-1] if len(out) > 1 else 'unavailable'
    except Exception:
        return 'unavailable'


def mem_usage():
    try:
        out = subprocess.check_output(['free', '-h'], text=True).splitlines()
        return out[1] if len(out) > 1 else 'unavailable'
    except Exception:
        return 'unavailable'


def summarize_logs():
    if not LOG_DIR.exists():
        return 'No shell logs found.'
    files = sorted(LOG_DIR.glob('commands-*.log'))[-7:]
    count = 0
    samples = []
    for f in files:
        lines = [line.strip() for line in f.read_text().splitlines() if line.strip()]
        count += len(lines)
        samples.extend(lines[-3:])
    samples = samples[-5:]
    if not samples:
        return 'No shell logs found.'
    return f'{count} command entries across {len(files)} log files. Recent: ' + ' | '.join(samples)


def main():
    counters = read_json(STATE / 'counters.json', {})
    events = read_jsonl(STATE / 'events.jsonl')
    skills_history = read_jsonl(STATE / 'skills-history.jsonl')
    since = (datetime.now(timezone.utc) - timedelta(days=7)).isoformat()
    recent_events = [e for e in events if e.get('ts', '') >= since]
    recent_skills = [e for e in skills_history if e.get('ts', '') >= since]
    subject_date = datetime.now().strftime('%Y-%m-%d')
    body = f"""# Informe semanal Puka\n\n- Fecha: {subject_date}\n\n## Skills instalados o modificados esta semana\n"""
    if recent_skills:
        body += '\n'.join(f"- {e.get('skill','?')}: {e.get('action','?')} ({e.get('ts','')})" for e in recent_skills) + '\n'
    else:
        body += '- Sin cambios registrados.\n'
    body += f"""\n## Agregado de comandos ejecutados\n- {summarize_logs()}\n\n## Rechazos de safety rules\n"""
    rejects = [e for e in recent_events if e.get('type') == 'safety-rejection']
    if rejects:
        body += '\n'.join(f"- {e.get('summary','(sin resumen)')}" for e in rejects) + '\n'
    else:
        body += '- Ninguno registrado.\n'
    body += f"""\n## Métricas\n- búsquedas realizadas: {counters.get('searches', 0)}\n- papers procesados: {counters.get('papers_processed', 0)}\n- emails enviados: {counters.get('emails_sent', 0)}\n\n## Salud del contenedor\n- disco libre: {disk_free()}\n- memoria: {mem_usage()}\n\n## API keys próximas a expirar\n- No aplica aún.\n"""
    payload = {
        'subject': f'[Puka] Informe semanal {subject_date}',
        'body_markdown': body,
        'generated_at': datetime.now(timezone.utc).isoformat(),
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
