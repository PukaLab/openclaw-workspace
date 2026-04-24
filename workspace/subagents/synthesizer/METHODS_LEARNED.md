# METHODS_LEARNED
Version: v0.1
Last updated: 2026-04-24
Status: active

## Changelog
- v0.1 (2026-04-24): método aprendido inicial codificado tras validación coach+PI.

## Purpose
Capture durable methodological lessons from the first end-to-end synthesizer run on the `qiastat-dx-me-csf` corpus.

## Durable lessons

### 1. Strict partitioning is mandatory
All extracted evidence must be partitioned into:
- Section A: true DTA,
- Section B: method comparison,
- Section C: descriptive/analytical.

This partition prevents category errors, especially accidental promotion of PPA/NPA to DTA.

### 2. Comparator-rich corpora can look deceptively quantitative
A corpus may contain many percentages, confidence intervals, and agreement metrics while still offering only one formal DTA-evaluable study.

### 3. QUADAS-2 and extraction have different jobs
- appraiser v0.1.0 supplies structured bias/applicability judgments,
- extraction supplies reported performance numbers,
- synthesizer must not expect appraiser to contain Se/Sp tables.

### 4. PDF extraction must be protocolized
`pypdf` is acceptable for extraction bootstrap, but the extracted text is only a navigation aid. Final values must be checked against tables/text in the paper.

### 5. Single-study GRADE-DTA is still valid, but must stay honest
When only one study is formally DTA-evaluable:
- inconsistency is not evaluable,
- no pooling language is allowed,
- certainty will often fall to very low if RoB, indirectness, and imprecision are serious.

### 6. LR inheritance must be explicit
If LR+ or LR− are derived from source sensitivity/specificity rather than reported directly, they inherit certainty and should not receive invented confidence intervals.

### 7. Consolidated appraisal is a judgment backbone
The `_consolidated.md` corpus summary is useful to stabilize domain rationales across outcomes, especially for recurring patterns such as:
- enrichment bias,
- composite/non-uniform reference standards,
- delayed testing on frozen material,
- comparator-driven design.

### 8. Reproducibility requires declared dependencies
If synthesizer uses `pypdf` or similar tooling during a real workflow, that dependency must appear in local requirements and operational documentation.

## Operational autonomy map validated on 2026-04-24
- Extracción texto pypdf: L1, muestreo 20%
- Verificación 2×2: L0 permanente
- Partición A/B/C: L1, muestreo 20%
- Desambiguación terminológica: L0
- Detección scope mismatch: L0
- Derivación accuracy_data_strict.md: L2
- Serialización JSON GRADE: L2 con spot-check
- Aritmética downgrades / herencia LR: L2
- Juicios GRADE-DTA por dominio: L0 permanente
- Plantilla synthesis.md secciones mecánicas: L2
- Redacción narrativa B/C: L1
- Limitations §4.9: L0
- Traceability index §4.10: L2

## What should happen in the next bump
These autonomy levels should be transcribed into `AGENT.md` in the next synthesizer bump, not retrofitted silently.
