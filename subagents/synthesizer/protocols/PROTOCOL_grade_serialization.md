# PROTOCOL_grade_serialization.md

Versión: v0.1
Subagente: synthesizer
Dependencias aguas arriba: PROTOCOL_pdf_extraction.md (accuracy_data.md, accuracy_data_strict.md)
Dependencias aguas abajo: PROTOCOL_synthesis_drafting.md

## 1. Propósito

Definir (a) el esquema JSON de grade_table.json, (b) las reglas mecánicas de herencia de certeza entre outcomes derivados, (c) la aritmética de downgrades GRADE-DTA según marco Hsu 2011 / Schünemann GRADE-DTA, y (d) los criterios para distinguir not_evaluable de undetected de serious.

Este protocolo ejecuta después de que la desambiguación pre-GRADE esté cerrada (PROTOCOL_pdf_extraction.md §6). Si hay flags de desambiguación sin resolver, no iniciar serialización.

## 2. Alcance

- Entra: accuracy_data_strict.md como input primario (pooling); accuracy_data.md como input secundario (evidencia narrativa para outcomes no agrupables).
- Sale: workspace/subagents/synthesizer/{corpus_id}/grade_table.json.
- No entra: redacción de synthesis.md, generación de forest plots, exportación a GRADEpro.

## 3. Marco metodológico

GRADE-DTA según Schünemann BMJ 2008 + Hsu 2011. Outcomes evaluables por test índice:

- TP (true positive) — consecuencias del diagnóstico correcto de casos.
- FN (false negative) — consecuencias del caso perdido.
- TN (true negative) — consecuencias del descarte correcto.
- FP (false positive) — consecuencias de la alarma falsa.
- Inconclusive — resultado indeterminado del índice (distinto de FP/FN).
- Complications of the test — daños de la prueba misma (aplica poco en PCR-CSF, se documenta si aplica).

Certeza se juzga por outcome, no por paper. Cada outcome recibe su propia cadena de downgrades.

## 4. Esquema JSON

### 4.1 Estructura raíz

{
 "corpus_id": "qiastat-dx-me-csf",
 "protocol_version": "0.1",
 "generated": "2026-04-24",
 "pico": {
 "population": "...",
 "index_test": "...",
 "target_condition": "...",
 "reference_standard": "...",
 "setting": "..."
 },
 "source_artifacts": {
 "strict": "accuracy_data_strict.md@<git-sha>",
 "full": "accuracy_data.md@<git-sha>"
 },
 "outcomes": [ /* ver §4.2 */ ]
}

### 4.2 Bloque outcome

{
 "outcome_id": "sensitivity_overall",
 "outcome_type": "sensitivity | specificity | LR_pos | LR_neg | TP | FN | TN | FP | inconclusive",
 "derivation": "direct | derived_from_sens_spec | derived_from_prevalence",
 "parent_outcomes": ["sensitivity_overall", "specificity_overall"],
 "n_studies": 8,
 "n_patients": 1423,
 "point_estimate": {"value": 0.89, "ci_low": 0.84, "ci_high": 0.93, "ci_method": "bivariate_random_effects"},
 "domains": {
 "risk_of_bias": {"judgment": "not_serious | serious | very_serious | not_evaluable", "rationale": "...", "downgrade": 0},
 "indirectness": {"judgment": "...", "rationale": "...", "downgrade": 0},
 "inconsistency": {"judgment": "...", "rationale": "...", "downgrade": 0},
 "imprecision": {"judgment": "...", "rationale": "...", "downgrade": 0},
 "publication_bias": {"judgment": "undetected | suspected | strongly_suspected | not_evaluable", "rationale": "...", "downgrade": 0}
 },
 "certainty": "high | moderate | low | very_low",
 "certainty_inherited": false,
 "inherited_from": null,
 "notes": "..."
}

### 4.3 Reglas de validez

- outcome_type ∈ {LR_pos, LR_neg} y derivation == "derived_from_sens_spec" → parent_outcomes obligatorio con los dos IDs.
- certainty_inherited == true → inherited_from obligatorio.
- n_studies == 0 → certainty debe ser "not_evaluable" (no "very_low").
- Suma de downgrades ≤ 3 en la práctica (3 baja high→very_low; más downgrades no descienden más).

## 5. Herencia de certeza

### 5.1 Principio

LR+ y LR− derivados de sens/spec heredan la certeza del mínimo de sus parents. No se reevalúa cadena de downgrades por separado — el cálculo aritmético no introduce ni reduce certeza.

Ejemplo: sens=moderate, spec=low → LR+ derivado = low. LR− derivado = low.

Marcar certainty_inherited: true, inherited_from: ["sensitivity_overall", "specificity_overall"], y replicar el certainty literal.

### 5.2 Excepciones

- Si el paper reporta LR directamente (sin derivación), se juzga como outcome independiente (derivation: "direct", certainty_inherited: false).
- Si el pooling de LR se hace por métodos que no colapsan a la combinación sens/spec (raro en DTA), tratar como direct.
- Valores predictivos (PPV/NPV) no heredan de sens/spec directamente — dependen de prevalencia y se juzgan con imprecision propia. En este pipeline no se serializan como outcomes GRADE salvo solicitud explícita.

### 5.3 Regla operativa

Antes de asignar certeza a un outcome derivado, el serializador:
1. Verifica que los parents existan con certeza asignada.
2. Calcula min(certainty_parents) en el orden high > moderate > low > very_low.
3. Asigna al derivado con flags certainty_inherited: true.

Si un parent está como not_evaluable, el derivado también es not_evaluable.

## 6. Aritmética de downgrades (Hsu 2011)

### 6.1 Tabla de referencia

| Dominio | Valores | Downgrade |
|-------------------|--------------------|-----------|
| Risk of bias | not_serious | 0 |
| | serious | −1 |
| | very_serious | −2 |
| Indirectness | not_serious | 0 |
| | serious | −1 |
| | very_serious | −2 |
| Inconsistency | not_serious | 0 |
| | serious | −1 |
| | very_serious | −2 |
| Imprecision | not_serious | 0 |
| | serious | −1 |
| | very_serious | −2 |
| Publication bias | undetected | 0 |
| | suspected | −1 |
| | strongly_suspected | −2 |

Punto de partida para estudios observacionales DTA: high (no se parte de low como en intervenciones, según Schünemann GRADE-DTA).

### 6.2 Cálculo

certainty = max(high − Σ downgrades, very_low).

Mapeo: 4=high, 3=moderate, 2=low, ≤1=very_low.

### 6.3 Ajustes específicos DTA

- Imprecision se juzga sobre IC95% del pooled + implicaciones clínicas (cruzar umbral de decisión = serious). No solo ancho del IC.
- Indirectness: los tres ejes de §6.4 de PROTOCOL_pdf_extraction.md (P/I/T) alimentan aquí. Mismatch en test índice (producto/versión) pesa más que mismatch de población en el mismo cuadro clínico.
- Inconsistency en pooling bivariado: heterogeneidad I² es indicador, pero la decisión usa también superposición de IC y dispersión en ROC-space. I² >50% sin explicación biológica → serious.
- Risk of bias en DTA: QUADAS-2 ya ejecutado por appraiser. El serializador no rejuzga — transcribe agregación: ≥30% studies "high ROB" en dominio crítico → serious; ≥60% o dominio de referencia comprometido → very_serious.

## 7. Criterios not_evaluable vs undetected vs serious

Tres estados con significados distintos que no se intercambian.

### 7.1 not_evaluable

- No hay datos suficientes para emitir juicio. Ejemplo: publication bias con n_studies < 10 (funnel plot no interpretable).
- Downgrade = 0 (no penaliza) pero se registra para trazabilidad.
- No equivalente a `undetected`.

### 7.2 undetected

- Se evaluó activamente y no se encontró evidencia del problema. Ejemplo: funnel plot simétrico con n_studies ≥10, Deeks test p>0.10 → undetected.
- Downgrade = 0.
- Aplica principalmente a publication bias. Para otros dominios el equivalente es not_serious.

### 7.3 serious

- Se evaluó y se encontró evidencia del problema con magnitud suficiente para penalizar.
- Downgrade = −1 (o −2 si very_serious).
- Requiere rationale explícito citando la evidencia (n studies afectados, magnitud, implicación).

### 7.4 Árbol de decisión por dominio

Para cada dominio × outcome, el serializador responde en orden:
1. ¿Hay datos suficientes para evaluar este dominio en este outcome?
 - No → not_evaluable.
 - Sí → paso 2.
2. ¿La evaluación detecta el problema?
 - No → not_serious (o undetected si publication bias).
 - Sí → paso 3.
3. ¿La magnitud justifica −1 o −2?
 - Regla en §6.3 por dominio.

## 8. Workflow de serialización

1. Cargar accuracy_data_strict.md → lista de outcomes directos candidatos.
2. Para cada outcome directo: extraer pooled estimate + IC + n_studies + n_patients desde synthesis.md draft o meta-análisis ejecutado.
3. Juicios por dominio (§6, §7): rationale obligatorio en cada judgment no-trivial.
4. Calcular certainty directa.
5. Generar outcomes derivados (LR+, LR−) aplicando §5.
6. Validar esquema (§4.3).
7. Persistir grade_table.json + spot-check log.

## 9. Niveles de autonomía

| Tarea | Nivel |
|----------------------------------------------------|------------------------------------------|
| Serialización JSON desde juicios dados por JC | L2 (log + spot-check) |
| Cálculo de herencia LR (mecánico) | L2 desde inicio |
| Aritmética de downgrades (mecánica) | L2 desde inicio |
| Juicios GRADE-DTA por dominio | L0 permanente |
| Distinción not_evaluable/undetected/serious | L0 permanente hasta codificación → L1 |
| Validación de esquema JSON | L2 desde inicio |

Racional L0 permanente para juicios por dominio: requieren contexto clínico, conocimiento del corpus, y lectura crítica que no se automatiza. El serializador es un amanuense estructurado, no un juez.

## 10. Dependencias con otros protocolos

- Input primario: accuracy_data_strict.md (PROTOCOL_pdf_extraction.md §7.2).
- Output consumido por: PROTOCOL_synthesis_drafting.md (genera Summary of Findings y narrativa de certeza).
- METHODS_LEARNED.md registra principio de herencia (§5) como lección codificada de qiastat-dx-me-csf.

## 11. Changelog

- v0.1 (2026-04-24): redacción inicial post-cierre synthesizer v0.2 qiastat-dx-me-csf. Protocolización codificada en sesión coach+PI 2026-04-24.
