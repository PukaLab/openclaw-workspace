# PROTOCOL_pdf_extraction
Version: v0.1
Last updated: 2026-04-24
Status: active

## Changelog
- v0.1 (2026-04-24): protocolo inicial codificado tras validación coach+PI.

## Purpose
Standardize ad-hoc extraction of diagnostic-accuracy data from article full-text PDFs for synthesizer workflows.

## Scope
Applies when quantitative accuracy data must be extracted from full-text and are not already structured in upstream artifacts.

## Preconditions
- Full-text PDF available locally.
- PMID confirmed.
- Extraction target defined in advance: n, cases, reference standard, 2×2, sens/spec, LR, comparator, pooled metrics.
- Rule: do not infer absent values. Use `NR`.

## Approved tooling
- Default extractor: `pypdf`.
- Extracted text is a convenience layer, not a source of truth by itself.
- Final values must be checked against visible paper text or tables.

## Procedure
1. Confirm PDF path and PMID.
2. Extract text page-by-page to a temporary/plain-text artifact.
3. Search the text for likely anchors:
   - sensitivity, specificity, confidence interval, LR, likelihood ratio
   - TP, FP, FN, TN
   - PPA, NPA
   - reference standard, culture, PCR, composite reference, latent class
   - table labels and supplemental references
4. Read the relevant page blocks around each hit.
5. Extract only reported values.
6. Distinguish strictly between:
   - true DTA metrics vs reference standard,
   - method comparison metrics vs comparator,
   - descriptive/analytical counts without DTA.
7. Record `NR` if the paper does not report the value.
8. Preserve exact wording for reference-standard definitions when clinically important.
9. Store outputs in markdown tables with one row per PMID and pathogen-level sub-sections when available.

## Mandatory checks
- Never relabel PPA/NPA as sensitivity/specificity without an explicit clinical reference standard.
- Never derive LR if the task is extraction-only.
- Never reconstruct 2×2 unless the paper reports enough data and the task explicitly allows reconstruction.
- If extraction text and table disagree, trust the table after manual verification.
- If PDF text extraction is degraded, mark the problematic field `NR` and note table/format limitation.

## Output contract
Primary extraction should capture, when available:
- n total
- n positive cases or enrichment ratio
- exact reference standard
- TP / FP / FN / TN
- sens/spec with IC95%
- LR+ / LR− with IC95%
- pooled metrics and heterogeneity if present

## Escalation rules
Escalate to human review when:
- table layout is broken,
- the metric label is ambiguous,
- comparator/reference distinction is unclear,
- the paper mixes analytical and clinical samples in one summary row.

## Failure modes learned
- Retrospective platform-comparison papers often present PPA/NPA, not DTA.
- Enriched positive-only sets can report concordance percentages that look like sensitivity.
- PDF extraction can fragment tables; raw text alone is insufficient without page-level checking.
