# PROTOCOL_synthesis_drafting
Version: v0.1
Last updated: 2026-04-24
Status: active

## Changelog
- v0.1 (2026-04-24): protocolo inicial codificado tras validación coach+PI.

## Purpose
Standardize drafting of synthesis narratives from the structured extraction and GRADE artifacts.

## Scope
Applies after:
- corpus triage is closed,
- accuracy extraction is complete,
- GRADE-DTA judgments are available or explicitly delimited.

## Drafting philosophy
- Narrative follows evidence structure, not the reverse.
- Separate true DTA evidence from comparator evidence and from descriptive/analytical material.
- State uncertainty directly.
- Do not smooth over corpus defects.

## Canonical section order
1. Corpus summary
2. GRADE-DTA judgment table
3. Supplementary method-comparison evidence
4. Certainty statement
5. Limitations
6. Optional traceability index

## Section rules

### 1. Corpus summary
Must report:
- total core studies,
- A/B/C partition,
- why DTA-evaluable studies were reduced if applicable,
- corpus-wide QUADAS-2 pattern.

### 2. GRADE-DTA judgment table
Only include formally evaluable DTA outcomes.
Do not mix in PPA/NPA studies.

### 3. Supplementary method-comparison evidence
Narrate comparator studies as supportive but non-pooled evidence.
Explicitly name the comparator.

### 4. Certainty statement
Keep concise.
State certainty per outcome and inheritance for derived LR metrics.

### 5. Limitations
Always mention when present:
- single-study evidence base,
- reference-standard heterogeneity,
- enrichment bias,
- retrospective/frozen-sample timing,
- comparator-heavy literature.

## Language constraints
- Use declarative, technical prose.
- Avoid claiming clinical transportability when evidence is comparator-driven.
- Avoid phrases implying meta-analytic stability when no pooling occurred.

## Forbidden moves
- Do not merge Section B evidence into formal GRADE language.
- Do not present concordance as diagnostic accuracy.
- Do not imply that a high PPA/NPA corpus resolves indirectness or RoB.
- Do not hide the n=1 problem.

## Minimal traceability standard
Every major narrative claim should be traceable to one of:
- strict extraction artifact,
- consolidated QUADAS-2 appraisal,
- formal grade_table JSON.

## Ready-to-commit checklist
- section boundaries respected,
- wording consistent with JSON,
- no unsupported quantitative claims,
- limitations section reflects actual corpus defects,
- derived LR statement explicitly marked as inherited.
