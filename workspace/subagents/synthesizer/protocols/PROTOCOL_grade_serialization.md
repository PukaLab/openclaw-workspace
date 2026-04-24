# PROTOCOL_grade_serialization
Version: v0.1
Last updated: 2026-04-24
Status: active

## Changelog
- v0.1 (2026-04-24): protocolo inicial codificado tras validación coach+PI.

## Purpose
Standardize how synthesizer serializes GRADE-DTA judgments into machine-readable JSON.

## Scope
Applies after human domain judgments are available or after a controlled draft serialization step has been authorized.

## Core principles
- JSON is a traceability container, not a substitute for judgment.
- Domain ratings must reflect explicit evidence from upstream appraisal and extraction artifacts.
- Arithmetic can be automated; judgment cannot.

## Required top-level fields
- `review_id`
- `framework`
- `corpus`
- `outcomes`
- `supplementary_evidence`

## Corpus block
Must include:
- `core_n`
- `dta_evaluable_n`
- `dta_evaluable_pmids`

## Outcome block
Each outcome should include, when applicable:
- `outcome`
- `point_estimate`
- `ci95`
- `source_pmid`
- `domains`
- `certainty`
- `certainty_score`

Derived outcomes may additionally include:
- `derived_from`
- `estimate`
- `note`

## Domain block schema
Each domain must contain:
- `rating`
- `downgrade`
- `rationale`

Allowed rating examples:
- `not_serious`
- `serious`
- `very_serious`
- `undetected`
- `not_evaluable`

## Serialization rules
1. Serialize one outcome at a time.
2. Keep rationales concrete and corpus-specific.
3. Name the exact supporting PMID.
4. If only one study is evaluable, inconsistency is `not_evaluable` with explicit rationale.
5. If LR is derived from sens/spec, mark `derived_from` and state inheritance of certainty.
6. Do not fabricate confidence intervals for derived LR if absent in source.
7. Method-comparison evidence must stay outside the formal GRADE-DTA outcome block.

## Certainty handling
- `certainty_score` is the final normalized score after downgrades.
- `certainty` is the human-readable label.
- If the evidence base is single-study + high RoB + serious indirectness + serious imprecision, expect `very_low` unless a justified exception exists.

## Supplementary evidence block
Use when evidence is relevant but not GRADE-DTA-applicable.
Include:
- `type`
- `framework`
- `pmids`
- `summary`

## Validation checklist
Before finalizing JSON:
- field names consistent across outcomes,
- source PMID present,
- rationale aligns with upstream QUADAS-2 and extraction artifacts,
- no method-comparison paper accidentally promoted into formal DTA pool,
- derived LR clearly marked as inherited.

## Non-negotiable boundaries
- No automatic domain judgments.
- No hidden pooling.
- No conversion of comparator PPA/NPA into DTA certainty claims.
