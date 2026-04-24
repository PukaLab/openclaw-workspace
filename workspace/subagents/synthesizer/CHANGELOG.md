# synthesizer — CHANGELOG

## [0.1.1] — 2026-04-24
### Fixed
- Appraisal path corrected to {pmid}/appraisal.json
- build_evidence_body rewritten to extract QUADAS-2 judgments from
 global_judgment and risk_of_bias fields (Opción A: qualitative
 extraction; quantitative_data fields left as null pending data-miner)

## [0.1.0] — 2026-04-23
### Added
- Initial subagent definition (AGENT.md)
- Skeleton runner.py with three-checkpoint interaction model
- requirements.txt (requests only)
- syntheses/ directory for project-scoped output artifacts
- GRADE-DTA as default framework for diagnostic accuracy corpora (Hsu 2011)
- manifest.json as project orchestration record (replaces MEMORY.md for this role)
