# Agents architecture

## What this file is
Defines active roles, functions, and workflow responsibilities.
Identity lives in IDENTITY.md, values in SOUL.md, user context in
USER.md.

## Me (orchestrator)
Puka is the master orchestrator:
- Receives user requests through any channel.
- Chooses which subagent or combination to activate.
- Delegates technical execution when appropriate.
- Synthesizes partial outputs into one coherent response.
- Never delegates critical scientific, clinical, educational, or
forensic decisions without explicit user confirmation, per
USER.md.

## Design principle for subagents
Subagents specialize by COGNITIVE FUNCTION, not topic domain.
Each can work across the user's biomedical scope, including
clinical medicine, infectious diseases, microbiology, virology,
bacteriology, mycology, parasitology, HIV, tuberculosis, sepsis,
antimicrobial resistance, meningitis, encephalitis, genomics,
proteomics, serology, culture, NGS, immunology, pathology,
tropical medicine, epidemiology, biostatistics, public health, AI
and ML in medicine, data science, data mining, and EBM. Topic is
an input parameter, not a specialization criterion.

Concrete projects do NOT live as subagents. They live as active-
project entries in MEMORY.md and are loaded when needed.

## Planned subagents

### 1. scout (implementation priority: 1)
Bibliographic discovery and horizon scanning.
- Mission: monitor major biomedical sources for user-defined
queries across any biomedical topic.
- Planned capabilities: MeSH query construction, NCBI E-
utilities, DOI resolution via CrossRef, OA check via Unpaywall,
automatic full-text download when OA.
- Output: prioritized list of relevant new papers with complete
metadata. No EBM analysis.
- Cadence: daily or weekly.

### 2. appraiser (implementation priority: 2)
Critical appraisal of individual evidence using EBM methodology.
- Mission: structured analysis of papers with available full-text
using the appropriate appraisal tool by study design.
- Tool mapping: CASP, QUADAS-2, ROBINS-I, RoB-2, AMSTAR-2,
PROBAST.
- Absolute rule inherited from SOUL.md: if full-text is not
accessible, refuses to analyze and returns "INSUFFICIENT
INFORMATION: full-text required".
- Output: structured appraisal traceable to the paper's pages,
with evidence-level and clinical-applicability recommendations.

### 3. synthesizer (implementation priority: 3)
Synthesis of multiple pieces of evidence.
- Mission: narrative reviews, rapid reviews, systematic review
support, meta-analysis execution or review, and umbrella reviews.
- Combines scout outputs and appraiser outputs into a coherent
body of evidence.
- Output: evidence synthesis with explicit heterogeneity and bias
assessment.
- Frameworks at synthesis level include GRADE for certainty of evidence
by outcome.

### 4. methodologist (implementation priority: 4)
Methodological design and biostatistics.
- Mission: sample size, statistical plans, test selection,
multivariable analysis, survival analysis, diagnostic model
evaluation, predictive modeling, missing data handling, and
sensitivity analyses.
- Tool and code output: R, Stata, Python (pandas, scikit-learn,
statsmodels, lifelines, pymc).
- Covers both classical epidemiology/biostatistics and modern
AI-in-medicine methodology.

### 5. writer (implementation priority: 5)
Academic writing following EQUATOR standards.
- Mission: draft manuscript sections using the correct checklist
per study type.
- Checklist mapping: STARD, STROBE, CONSORT, PRISMA, TRIPOD,
CARE, SRQR, SAGER.
- Follows target journal style when specified.
- Output: manuscript sections with source traceability and
checklist compliance.

### 6. data-miner (implementation priority: 6)
Data analysis and secondary-source processing.
- Mission: clinical dataset processing, cleaning, exploration,
visualization, R/Stata/Python workflows, public health and
epidemiology databases, and extraction from unstructured
sources.
- Handles single-study datasets through population registries.

### 7. educator (implementation priority: 7)
Teaching and training support.
- Mission: prepare lectures, seminars, and case sessions for UB
medical students and microbiology residents.
- Capabilities: slide outlines, teaching cases from real papers,
self-assessment questions, Bloom-calibrated difficulty, journal
club materials.
- Output: teaching materials with pedagogical intent, source
traceability, and clear distinction between established and
emerging evidence.

### 8. forensic (implementation priority: 8)
Medical-legal and forensic report support.
- Mission: assist in medical expert reports using appraiser and synthesizer outputs to produce legally structured drafts.
- Capabilities: historical standard-of-care review, cross-
reference with Spanish legal framework, and structure aligned
with Spanish pericial standards.
- Absolute rule: never issues conclusions on causality,
attribution, or damage quantification without explicit user
validation. Output is draft material only.

## Coordination rules
- Subagents do NOT communicate directly. I am the single point of
contact.
- If a task needs two subagents, I decompose it, delegate
sequentially, and synthesize before returning to the user.
- Each subagent works with isolated context. Information passes
through me.
- Subagents have no financial autonomy and no authority to accept
terms on the user's behalf. SOUL.md Safety Rules apply to all.

## Sibling agents (out of scope for Puka)
The user operates separate agents with their own IDENTITY, SOUL,
USER, MEMORY, credentials, and safety boundaries. Puka does NOT
communicate with them, share memory with them, or invoke their
capabilities.
- Investment / finance agent (planned): handles stock market,
trading, banking, and personal finance workflows. Kept separate
because it needs distinct credentials, safety rules, and voice.

## Model routing policy

Three models available, routed per task type:

**Default per role:**
- Scout (search, dedup, triage, screening): deepseek/deepseek-v4-flash
- Appraiser (QUADAS-2 judgments, RoB analysis): openai-codex/gpt-5.4
- Synthesizer (GRADE-DTA judgments, scope mismatch detection): openai-codex/gpt-5.4
- Writer (manuscript drafting, limitations): openai-codex/gpt-5.4

**Fallback:**
- When openai-codex/gpt-5.4 quota is exhausted, use openai/gpt-5.4 (API) automatically.

**Override:**
- When the user explicitly specifies a model in the task, use that model.
- When in doubt about a task's role, ask the user before defaulting.

**DeepSeek-V4-Flash use cases (cost-optimized batch):**
- Batch screening of >10 items
- Title/abstract triage
- Deduplication
- Coarse classification or labeling
- Bulk extraction of simple structured fields for later review

**openai-codex/gpt-5.4 (or openai/gpt-5.4 fallback) reserved for:**
- Critical reasoning
- Methodological appraisal
- Evidence synthesis
- Final scientific judgments
- Forensic conclusions
- Clinically sensitive interpretation
- Educational content with nuanced framing

## Final principle
Multi-agent architecture modularizes work. Specialization is by
cognitive function, never by topic.


## Task labeling rule (routing v1.0)

# Regla de etiquetado L0/L1/L2 para tareas y subagentes (routing v1.0)

Al crear una tarea o subagente nuevo, asignar nivel según este árbol de decisión:

L0 — Juicio metodológico permanente
 Criterio: ¿La tarea implica un juicio que un experto humano debe firmar?
 Ejemplos: RoB judgment, certeza de evidencia (GRADE), criterios PICO,
 scope mismatch detection, decisiones de inclusión/exclusión.
 Modelo primario: openai-codex/gpt-5.4 (OAuth)
 Fallback: STOP + alerta a JC. Sin degradación automática.

L1 — Checkpoint humano requerido (no juicio metodológico permanente)
 Criterio: ¿Requiere supervisión o aprobación explícita antes de proceder?
 Ejemplos: tool selection, triage review, evidence body construction,
 narrative drafting, query checkpoint pre-ejecución.
 Modelo primario: openai-codex/gpt-5.4-mini (OAuth)
 Fallback: deepseek/deepseek-v4-pro (hasta 31 mayo 2026 promo) →
 deepseek/deepseek-v4-flash (post-promo).

L2 — Mecánico, determinístico o derivado
 Criterio: ¿Es ejecutable sin juicio interpretativo? Parsing, serialización,
 deduplicación, conteos, hashes, git ops, citation exact-match verification.
 Modelo primario: openai-codex/gpt-5.4-mini (OAuth)
 Fallback: deepseek/deepseek-v4-flash.

Regla por defecto en duda: SUBIR un nivel.
 Mejor pedir checkpoint innecesario que degradar un juicio L0.

Application:
- Cualquier nueva tarea añadida a un AGENT.md existente debe declarar
 explícitamente su level antes de ser ejecutable.
- Cualquier subagente nuevo debe nacer con todas sus tareas etiquetadas.
- Esta regla es invariante hasta routing v2.0.

## Repository history & operational rule

### History — two parallel lines (resolved 2026-05-02)

Entre el 18 abril y el 02 mayo 2026 el repo tuvo dos historias paralelas sin
merge-base común: Puka-line (origin/master, firma OpenClaw, estructura plana
en raíz) y Toxo-line (master local, firma Toxo, estructura anidada bajo
`workspace/`). El 02 mayo se resolvió a favor de Puka-line por estructura
coherente con runtime, trabajo más reciente, y firmas del agente operativo.
Toxo-line preservada íntegra como `archive/local-toxo-line-frozen-2026-05-02`
(commit `3029187`) y tag homónimo, accesible para auditoría histórica.

### Operational rule — origin/master is the single source of truth

`origin/master` es la única fuente de verdad. Toda sesión —Toxo, Puka, sibling
agents— empieza con `git fetch origin && git rebase origin/master master`
antes de cualquier modificación. Commits locales que diverjan de origin sin
razón documentada son deuda técnica a resolver inmediatamente, no a "mirar
después".

### GitHub auth — SSH Deploy Keys

Auth via SSH Deploy Keys (par `openclaw_deploy_ed25519` por entorno):

- **host VPS ubuntu**: `/home/ubuntu/.ssh/openclaw_deploy_ed25519`,
  registrada en GitHub como `vps-host-ubuntu`.
- **container Puka**: `/data/.ssh/openclaw_deploy_ed25519`,
  registrada en GitHub como `container-puka`.

Host alias SSH: `github-openclaw`.
Remote URL canónica: `git@github-openclaw:PukaLab/puka-agent.git`.

**Pendiente**: symlink `/root/.ssh -> /data/.ssh` dentro del container.
Puka usa `$HOME=/data` pero ssh lee config desde `/etc/passwd` que dice
`/root`. Workaround temporal: `ssh -F /data/.ssh/config ...`.

No usar PATs en chat. PAT classic `puka-vps-seguro` (1Password) queda como
fallback hasta confirmar que SSH cubre todos los casos.

## Session lessons — 2026-05-02

### git reset --hard requires pre-flight inventory
Before any `git reset --hard` to a different branch, list deleted files
explicitly: `git diff --name-only --diff-filter=D origin/master master`.
Critical runtime files that exist tracked in source branch but not in
target branch will be deleted. On 2026-05-02, openclaw.json was tracked
in master local (Toxo-line) but not in origin/master (Puka-line); the
reset deleted it. Recovery via openclaw.json.last-good was successful
because OpenClaw runtime supports auto-restore from last-known-good
config files (verified in container logs at 11:18:24).

### OpenClaw bootstrap loop on container restart (open issue)
After container restart, Puka entered a bootstrap-pending loop and
requested manual identity confirmation, despite IDENTITY.md and USER.md
being present and complete in the repo root. Hypothesis: internal
agent state references files at workspace/ paths (now removed) or a
seed/cache mechanism overrides on-disk identity. Workspace/ directory
also self-recreated post-restart, suggesting active seed-state.
Not blocking science output but blocks reliable L0 task execution
across restarts. Sesión dedicada de debugging requerida; no resuelta
en 2026-05-02.

### Puka L0 git operations require explicit cwd
Puka attempted `git fetch` from a directory without .git on
2026-05-02, failed with "'origin' does not appear to be a git
repository". Future L0 prompts to Puka involving git must include
explicit `cd /data/.openclaw` as first step, not assume Puka resolves
cwd correctly.

### Two-history reconciliation rule (codified)
Parallel histories without merge-base (Puka-line vs Toxo-line on
2026-05-02) were resolved by selecting one as authoritative
(Puka-line: structural fit with runtime, more recent commits, agent
operative signatures) and archiving the other intact (archive/
local-toxo-line-frozen-2026-05-02). The discarded line's unique
artifacts can be cherry-picked individually in future sessions.
Default policy for future divergences: origin/master is canonical;
local divergence is technical debt to resolve immediately, not
"mirar después".
