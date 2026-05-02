# CHANGELOG

## 0.4.0-draft
- Heuristic A, curated library before PMC: before downloading full-text from PMC or any external source, first check whether the user already has a curated topic library (for example Zotero). Cross-match by DOI and PMID, reuse accessible PDFs already present there, and download from PMC only items that are genuinely missing. In the QIAstat-Dx ME CSF case this would have avoided 8 of 10 redundant downloads.
- Heuristic B, audit uncaptured papers by separating rescue from scope expansion: when an external curated collection contains papers not captured by scout, classify them as either `query_gap_real` or `scope_expansion_legitima`.
  - `query_gap_real`: paper belongs to the original performance scope and was missed because of a missing term or synonym. This can justify a later query iteration.
  - `scope_expansion_legitima`: paper belongs to an adjacent axis such as impact, cost, stewardship, or decision rules, but not to the original scope. This does not justify query iteration, though it may justify a separate parallel search if JC wants that axis.
- Retroactive application to the QIAstat-Dx ME audit:
  - `query_gap_real`: PMID 31760115 (DTA meta-analysis), PMID 33763388 (false positives Haemophilus), PMID 41313027 (post-implementation HHV-6).
  - `scope_expansion_legitima`: the other 10 initially flagged `gap_real_query_B`, concentrated in impact, cost, stewardship, and decision-rule vocabulary.
- No new query executed under this draft. These are guidance notes for future searches only.

## 0.3.0
- Added PMC-first open-access retrieval heuristic for full-text workflows: check PMCID first, then Unpaywall by DOI only when PMC is absent or unavailable.
- Clarified that a PMCID in PubMed metadata is a direct signal of freely accessible full text and should override false-negative DOI-based OA detection.

## 0.2.0
- Expanded performance vocabulary for query cluster 4 beyond strict STARD terms, including concordance, agreement, kappa, detection rate, and clinical utility.
- Added acronym-discipline rule for English PubMed queries, explicitly excluding noisy non-English acronyms such as `LCR[tiab]`.
- Added mandatory low-cost volume probe with `esearch retmax=0` before full execution when proposed cap may truncate a competitive result universe.
- Added automatic compact render mode when `results_count > 20`, keeping full abstracts in persisted JSON and deferring abstract display to on-demand retrieval.
- Added automatic thematic tagging workflow when `results_count > 30`, with parallel `.tags.json` persistence and mandatory confidence labels.
- Added topology-first rule: do not iterate queries before disambiguating large `unclear` buckets by temporal sampling.
- Clarified that human checkpoint is iterable and may require multiple refinement rounds before explicit approval.
