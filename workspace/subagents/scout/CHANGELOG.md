# CHANGELOG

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
