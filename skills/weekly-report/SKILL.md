---
name: weekly-report
description: Generate and send Puka's weekly operational report by email using hhmail/himalaya. Use when preparing the Monday 08:00 Europe/Madrid report, testing the weekly report pipeline, collecting weekly ops summaries, or rendering the email body from tracked state and logs.
---

# Weekly Report

Generate the weekly operational email from local state and logs, then send it through `himalaya`.

## Workflow

1. Run `scripts/generate_weekly_report.py`.
2. Review the generated Markdown body and metadata JSON.
3. Send the body with `himalaya template send` or `himalaya message write`.
4. Append send/result events to `workspace/puka-state/events.jsonl`.

## Inputs

- State files in `workspace/puka-state/`
- Git history under `/data/.openclaw`
- Shell logs in `/data/openclaw-logs/`

## Files

- `scripts/generate_weekly_report.py`: collects metrics and renders Markdown
- `scripts/rotate_state_monthly.py`: rotates JSON/JSONL state files by month suffix

## Notes

- Keep the report body in Markdown.
- Prefer deterministic local data sources over inferred counts.
- If `himalaya` is not configured, stop and report that clearly instead of faking a send.
