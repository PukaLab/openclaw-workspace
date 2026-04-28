# QIAstat-Dx ME, CSF corpus, GRADE-DTA synthesis

## 1. Corpus summary

- Core corpus: **n = 8** studies.
- Partition from strict extraction:
  - **Section A, true DTA evaluable:** 2 studies entered the strict DTA screen (`38667448`, `37042772`).
  - **Section B, method comparison:** `40284728`, `37702495`, `37042772`, `39892371`.
  - **Section C, descriptive/analytical without DTA metrics:** `39410652`, `38206519`, `36980418`.
- Reduction to **n = 1** for formal GRADE-DTA was necessary because only **PMID 38667448** provides both global sensitivity and global specificity against a clinically defensible reference framework. `37042772` reports performance against reference PCR methods only in reference-positive samples, which supports partial sensitivity-style information but does not provide a complete orthodox DTA framework with global specificity against the same reference standard.
- The corpus-wide QUADAS-2 context from appraiser remains unfavorable: all 8 core studies were judged **high risk of bias** and **high applicability concern** in the consolidated appraisal, with recurring enrichment, frozen/remnant material, comparator-driven designs, and reference-standard heterogeneity.

## 2. GRADE-DTA judgment table

| Outcome | Point estimate | 95% CI | Source PMID | Risk of bias | Indirectness | Inconsistency | Imprecision | Publication bias | Certainty |
|---|---:|---|---|---|---|---|---|---|---|
| Sensitivity | 96.5% | 79.8–99.8 | 38667448 | Serious (-2) | Serious (-2) | Not evaluable (0) | Serious (-1) | Undetected (0) | **Very Low** |
| Specificity | 95.2% | 75.2–99.7 | 38667448 | Serious (-2) | Serious (-2) | Not evaluable (0) | Serious (-1) | Undetected (0) | **Very Low** |

### Domain rationales

#### Sensitivity
- **Risk of bias, serious (-2):** PMID 38667448 is globally high risk of bias in the appraiser corpus. The consolidated appraisal states that its main weaknesses are a consecutive cohort weakened by delayed QIAstat retesting on frozen material and a heterogeneous composite reference standard.
- **Indirectness, serious (-2):** The same paper is more clinically relevant than most of the corpus, but still departs from the target question because the reference standard is composite and non-uniform, and testing was not done in a fully real-time unselected diagnostic pathway.
- **Inconsistency, not evaluable (0):** only one formal DTA-evaluable study contributes to the judgment; no pooling performed.
- **Imprecision, serious (-1):** the interval around sensitivity is wide, spanning from 79.8% to 99.8%, and there is no replication to stabilize the estimate.
- **Publication bias, undetected (0):** impossible to assess with n=1.

#### Specificity
- **Risk of bias, serious (-2):** inherited from the same high-RoB study and the same QUADAS-2 problems documented in the consolidated appraisal.
- **Indirectness, serious (-2):** specificity is derived in a design with composite reference standard and delayed frozen-sample testing, not a clean real-world orthodox DTA pathway.
- **Inconsistency, not evaluable (0):** only one formal DTA-evaluable study contributes to the judgment; no pooling performed.
- **Imprecision, serious (-1):** the specificity interval is broad, 75.2% to 99.7%, again without replication.
- **Publication bias, undetected (0):** impossible to assess with n=1.

#### Likelihood ratios
- **Positive likelihood ratio:** ~20.1, derived from sensitivity and specificity of PMID 38667448, not directly reported with CI in the source.
- **Negative likelihood ratio:** ~0.04, derived from sensitivity and specificity of PMID 38667448, not directly reported with CI in the source.
- **Certainty:** both inherit **Very Low** certainty from the underlying sensitivity and specificity evidence base.

## 3. Supplementary method-comparison evidence

The remaining corpus is informative as supportive evidence for technical performance and concordance, but not suitable for formal GRADE-DTA pooling.

- **PMID 37702495** is a platform-comparison study against **BioFire FilmArray ME Panel**, with overall **PPA 92.5%** and **NPA 99.9%**. This is useful for comparator concordance but not a clinical reference-standard DTA estimate.
- **PMID 37042772** provides strong **PPA/NPA vs FA/ME** in an enriched analytical design, plus partial reference-method performance in positive samples only. It supports analytical robustness more than real-world clinical accuracy.
- **PMID 40284728** reports concordant positive proportions versus **singleplex PCR** in a fully reference-positive enriched sample set. This is explicitly more about concordance than true diagnostic accuracy.
- **PMID 38206519** shows high target-level concordance against local workflow methods, but the design is multicenter retrospective and enriched with previously positive remnant samples.
- **PMID 39892371** is clinically closer to real-world use than several others and shows almost perfect global concordance versus **FilmArray/culture**, but it excludes viral samples and remains retrospective with remnant frozen CSF.
- **PMID 36980418** is essentially analytical, built on spiked CSF pools with only minimal clinical validation.
- **PMID 39410652** is descriptive AES etiologic work with explicit incorporation-bias concerns in the reference pathway, so it contributes contextual etiologic counts rather than usable DTA metrics.

## 4. Certainty statement

- **Sensitivity:** **Very Low** certainty.
- **Specificity:** **Very Low** certainty.
- **Positive likelihood ratio:** **Very Low** certainty, inherited from sensitivity/specificity.
- **Negative likelihood ratio:** **Very Low** certainty, inherited from sensitivity/specificity.

Interpretation: the current corpus does not support a stable or transportable estimate of real clinical diagnostic accuracy for QIAstat-Dx ME in CSF. The only DTA-evaluable study is insufficient to overcome the pervasive bias and indirectness signals documented across the appraised corpus.

## 5. Limitations

- **Single-study evidence base for formal GRADE-DTA:** only PMID 38667448 contributes both global sensitivity and specificity in a clinically defendable DTA frame.
- **Reference standard heterogeneity across corpus:** the consolidated appraiser output repeatedly documents composite, non-uniform, or comparator-driven reference frameworks.
- **Enrichment bias across corpus:** many studies are enriched with prior positives, remnant samples, frozen material, contrived material, or explicit analytical comparison designs.
- **Timing and flow limitations:** several studies apply the index test after routine workup, often on stored specimens, weakening real-world transportability.
- **Comparator-heavy literature:** much of the corpus supports concordance, PPA/NPA, and technical performance rather than orthodox diagnostic accuracy.
