# QIAstat-Dx ME in CSF, scout 0.1.0, search log

## Question
Rendimiento diagnóstico del panel QIAstat-Dx ME en LCR

## Scope frozen for MVP
- Source: PubMed only
- Window: 7 years
- Cap: 50
- Ordering: client-side by `publication_date` descending after `efetch`
- Canonical persisted result: 10 papers

## Search parameters
- `question`: `Rendimiento diagnóstico del panel QIAstat-Dx ME en LCR`
- `years_back`: `7`
- `cap`: `50`
- `search_datetime`: `2026-04-19T23:33:00+02:00`

## Query history

### Iteration 1, baseline diagnostic-performance query
Cluster 4 baseline:

```text
"diagnostic accuracy"[tiab] OR "diagnostic performance"[tiab] OR sensitivity[tiab] OR specificity[tiab] OR "predictive value"[tiab] OR "clinical performance"[tiab] OR "Sensitivity and Specificity"[Mesh] OR evaluation[tiab] OR validation[tiab] OR "real-world"[tiab] OR "real world"[tiab]
```

Full query:

```text
( ( "QIAstat-Dx"[All Fields] OR "QIAstat Dx"[All Fields] OR "QIAstat"[All Fields] OR "QIAstat-Dx Meningitis Encephalitis Panel"[All Fields] OR "QIAstat-Dx ME"[All Fields] ) AND ( "Meningitis"[Mesh] OR "Encephalitis"[Mesh] OR "Meningoencephalitis"[Mesh] OR meningitis[tiab] OR encephalitis[tiab] OR meningoencephalitis[tiab] OR "meningitis/encephalitis"[tiab] OR "central nervous system infection"[tiab] OR "central nervous system infections"[tiab] ) AND ( "Cerebrospinal Fluid"[Mesh] OR "cerebrospinal fluid"[tiab] OR CSF[tiab] OR LCR[tiab] ) AND ( "diagnostic accuracy"[tiab] OR "diagnostic performance"[tiab] OR sensitivity[tiab] OR specificity[tiab] OR "predictive value"[tiab] OR "clinical performance"[tiab] OR "Sensitivity and Specificity"[Mesh] OR evaluation[tiab] OR validation[tiab] OR "real-world"[tiab] OR "real world"[tiab] ) ) AND ("2019/01/01"[PDAT] : "2026/04/19"[PDAT])
```

Observed retrieval before later expansion: 8 papers.

### Iteration 2, expanded Cluster 4 for concordance / agreement / utility wording
Cluster 4 expansion added:

```text
concordance[tiab] OR agreement[tiab] OR kappa[tiab] OR "detection rate"[tiab] OR "clinical utility"[tiab]
```

Full query:

```text
( ( "QIAstat-Dx"[All Fields] OR "QIAstat Dx"[All Fields] OR "QIAstat"[All Fields] OR "QIAstat-Dx Meningitis Encephalitis Panel"[All Fields] OR "QIAstat-Dx ME"[All Fields] ) AND ( "Meningitis"[Mesh] OR "Encephalitis"[Mesh] OR "Meningoencephalitis"[Mesh] OR meningitis[tiab] OR encephalitis[tiab] OR meningoencephalitis[tiab] OR "meningitis/encephalitis"[tiab] OR "central nervous system infection"[tiab] OR "central nervous system infections"[tiab] ) AND ( "Cerebrospinal Fluid"[Mesh] OR "cerebrospinal fluid"[tiab] OR CSF[tiab] OR LCR[tiab] ) AND ( "diagnostic accuracy"[tiab] OR "diagnostic performance"[tiab] OR sensitivity[tiab] OR specificity[tiab] OR "predictive value"[tiab] OR "clinical performance"[tiab] OR "Sensitivity and Specificity"[Mesh] OR evaluation[tiab] OR validation[tiab] OR "real-world"[tiab] OR "real world"[tiab] OR concordance[tiab] OR agreement[tiab] OR kappa[tiab] OR "detection rate"[tiab] OR "clinical utility"[tiab] ) ) AND ("2019/01/01"[PDAT] : "2026/04/19"[PDAT])
```

Observed retrieval after this iteration: 9 papers.

Explicit effect of iteration 2:
- incorporated PMID `39892371` (Vizcarra 2025)
- did **not yet** incorporate PMID `39410652` (Kyaw 2024)

### Final freeze query used for persisted canonical JSON
To recover the 10-paper frozen MVP set, a final minimal extension was added to Cluster 4:

```text
etiology[tiab] OR outcome[tiab] OR outcomes[tiab]
```

This final extension incorporated:
- PMID `39410652` (Kyaw 2024)

Canonical frozen query:

```text
( ( "QIAstat-Dx"[All Fields] OR "QIAstat Dx"[All Fields] OR "QIAstat"[All Fields] OR "QIAstat-Dx Meningitis Encephalitis Panel"[All Fields] OR "QIAstat-Dx ME"[All Fields] ) AND ( "Meningitis"[Mesh] OR "Encephalitis"[Mesh] OR "Meningoencephalitis"[Mesh] OR meningitis[tiab] OR encephalitis[tiab] OR meningoencephalitis[tiab] OR "meningitis/encephalitis"[tiab] OR "central nervous system infection"[tiab] OR "central nervous system infections"[tiab] ) AND ( "Cerebrospinal Fluid"[Mesh] OR "cerebrospinal fluid"[tiab] OR CSF[tiab] OR LCR[tiab] ) AND ( "diagnostic accuracy"[tiab] OR "diagnostic performance"[tiab] OR sensitivity[tiab] OR specificity[tiab] OR "predictive value"[tiab] OR "clinical performance"[tiab] OR "Sensitivity and Specificity"[Mesh] OR evaluation[tiab] OR validation[tiab] OR "real-world"[tiab] OR "real world"[tiab] OR concordance[tiab] OR agreement[tiab] OR kappa[tiab] OR "detection rate"[tiab] OR "clinical utility"[tiab] OR etiology[tiab] OR outcome[tiab] OR outcomes[tiab] ) ) AND ("2019/01/01"[PDAT] : "2026/04/19"[PDAT])
```

## Retrieval summary
- Final persisted count: 10 papers
- Canonical JSON: `2026-04-19_qiastat-dx-me-csf.json`
- Human-readable render: `2026-04-19_qiastat-dx-me-csf.md`

## Git traceability
- Workspace HEAD before persistence commit: `15ff7f4ea7dd150747fb1bdd2683ecf10f5a2e98`
- Persistence artifact is anchored by tag: `scout-0.1.0-qiastat-dx-me-csf`
- Resolve exact commit from the tag with: `git rev-parse scout-0.1.0-qiastat-dx-me-csf`
