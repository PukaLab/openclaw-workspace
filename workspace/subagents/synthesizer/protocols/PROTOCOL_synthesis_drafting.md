# PROTOCOL_synthesis_drafting.md

Versión: v0.1
Subagente: synthesizer
Dependencias aguas arriba: PROTOCOL_pdf_extraction.md, PROTOCOL_grade_serialization.md
Dependencias aguas abajo: writer (paper manuscript)

## 1. Propósito

Definir la plantilla, secciones obligatorias, y reglas de trazabilidad para synthesis.md — el artefacto que consolida toda la evidencia del corpus en un dossier estructurado de resultados, listo para ser minado por el subagente writer.

synthesis.md no es el manuscrito. Es un intermedio exhaustivo y trazable, optimizado para auditoría y consumo downstream, no para publicación directa.

## 2. Alcance

- Entra: accuracy_data.md, accuracy_data_strict.md, extraction_log.md, grade_table.json (todos del mismo corpus_id), más outputs de meta-análisis si existen (forest plots, SROC, métricas de heterogeneidad).
- Sale: workspace/subagents/synthesizer/{corpus_id}/synthesis.md.
- No entra: redacción del manuscrito, generación de figuras, decisiones de inclusión/exclusión (ya cerradas aguas arriba).

## 3. Idioma y formato

- Idioma: inglés. El writer consume directamente, y el output final es en inglés. Trabajar en castellano internamente y traducir después introduce drift terminológico.
- Formato: Markdown plano. Tablas en formato Markdown. Sin HTML embebido.
- Estilo: declarativo, denso, sin hedging académico. Voz pasiva permitida cuando aporta precisión; activa cuando aporta concisión. Sin meta-comentario ("In this section we discuss…").

## 4. Plantilla obligatoria

Las secciones §4.1–§4.10 son obligatorias en todo synthesis.md. Si una sección no aplica al corpus, mantener el header con la nota explícita Not applicable: <reason>. Nunca omitir headers — la trazabilidad estructural depende de ellos.

### 4.1 Metadata header (YAML)

---
corpus_id: qiastat-dx-me-csf
synthesis_version: 0.2
generated: 2026-04-24
synthesizer_protocol_version: 0.2
grade_protocol_version: 0.1
source_artifacts:
 accuracy_data: accuracy_data.md@<git-sha>
 accuracy_data_strict: accuracy_data_strict.md@<git-sha>
 extraction_log: extraction_log.md@<git-sha>
 grade_table: grade_table.json@<git-sha>
n_papers_total: 10
n_papers_partition_A: 6
n_papers_partition_B: 3
n_papers_partition_C: 1
---

### 4.2 PICO declaration

Bloque único, fuente de verdad para downstream. Copiar literalmente desde grade_table.json:pico (no reformular — divergencias rompen trazabilidad).

### 4.3 Corpus inventory

Tabla con un row por paper:

| PMID | Citation (short) | Partition | Reference standard | Flags | Included in pooling |
|------|------------------|-----------|--------------------|-------|---------------------|

Included in pooling = true ⇔ paper está en accuracy_data_strict.md.

### 4.4 Methods abstract

Párrafo de 5–10 líneas. Referencia los protocolos por versión, no los reproduce:

> Extraction followed PROTOCOL_pdf_extraction.md v0.2; partitioning A/B/C and disambiguation rules per §5–§6. GRADE-DTA judgments per PROTOCOL_grade_serialization.md v0.1, framework Schünemann/Hsu 2011. Pooling executed via <method> (<tool>).

### 4.5 Results — diagnostic accuracy (partition A → strict)

Una subsección por outcome serializado en grade_table.json. Estructura fija:

#### 4.5.x <outcome_id>

- Pooled estimate: value + IC95% + método + n_studies + n_patients.
- Per-study estimates: tabla compacta (PMID, n, point estimate, IC).
- Heterogeneity: I², τ², explicación si I²>50%.
- Subgroup analyses: si las hay (por patógeno, edad, setting). Cada subgrupo tabla análoga.
- Forest / SROC reference: ruta relativa al fichero (./figures/forest_sens.svg).
- Certainty (GRADE): literal desde grade_table.json + cadena de downgrades en una línea.

### 4.6 Results — method-comparison (partition B)Narrativa, no agregación. Por cada paper B: 2–4 líneas describiendo comparador, métrica reportada (PPA/NPA/kappa/OPA), magnitud, y limitación interpretativa. PMID inline obligatorio.

Sección explícita "Why these results do not enter pooling": una línea por paper citando el flag de PROTOCOL_pdf_extraction.md §6.

### 4.7 Results — descriptive context (partition C)

Párrafo único (≤10 líneas) resumiendo qué aportan los papers C: epidemiología local, casuística, hallazgos puntuales. PMID inline. No tabla.

### 4.8 Scope mismatch declaration

Sección obligatoria, no diluida en otras. Por cada paper con flag de scope mismatch en extraction_log.md:

| PMID | Axis (P/I/T) | Mismatch detail | Effect on synthesis |
|------|--------------|-----------------|---------------------|

Effect on synthesis ∈ {included with indirectness downgrade, included as narrative only, excluded} — debe coincidir con la decisión registrada por appraiser+methodologist.

Si el corpus no tiene mismatches: No scope mismatches detected. All included papers align with PICO axes P, I, T.

### 4.9 Limitations of the synthesis

5–10 bullets. Distinguir:
- Limitaciones del corpus (gaps de evidencia).
- Limitaciones metodológicas del proceso (e.g., extracción de tablas L0 con error residual no nulo).
- Limitaciones específicas del test índice no capturadas en GRADE.

### 4.10 Traceability index (reverse PMID map)

Tabla:

| PMID | Claims supported (section refs) |
|------|--------------------------------|
| 12345678 | §4.5.1 (sens point estimate), §4.5.3 (LR+ derived), §4.6 (PPA narrative) |

Generación mecánica desde el grep de [PMID:N] en el resto del documento. Auditoría: cada PMID en §4.3 debe aparecer ≥1 vez aquí; cualquier PMID en §4.10 que no esté en §4.3 es error.

## 5. Trazabilidad a PMID

### 5.1 Formato inline

[PMID:12345678] directamente tras la claim cuantitativa o atribución específica. Múltiples PMIDs: [PMID:12345678; 23456789].

No usar Vancouver [1] ni bibliography numerada — fragiliza la trazabilidad cuando se añaden/eliminan papers entre versiones.

### 5.2 Granularidad

Cada claim cuantitativa lleva PMID(s):
- "Pooled sensitivity 89% (84–93) [PMID:111; 222; 333; 444; 555; 666]."
- "Subgroup analysis by pathogen showed reduced sens for *S. pneumoniae* (72%) [PMID:222; 444]."

Claims metodológicas o de marco (definiciones, framework GRADE) no llevan PMID — referencian el protocolo correspondiente.

### 5.3 Auditoría

Pre-cierre del synthesizer ejecuta validación:
1. PMID set en §4.3 == PMID set en §4.10 (modulo papers C que pueden no soportar claims específicas).
2. Cada outcome de grade_table.json tiene subsección en §4.5 (o nota explícita en §4.6/§4.7).
3. Cada flag en extraction_log.md se refleja en §4.8 o se justifica su omisión.

Validación falla → no se cierra versión. Sin excepciones.

## 6. Versionado interno

synthesis.md se versiona en bumps explícitos (v0.1, v0.2…), independientemente del corpus_id. Cada bump:
- Incrementa synthesis_version en metadata.
- Genera commit dedicado con tag synthesizer-v<X>-<corpus_id>-<milestone> (consistente con tagging de qiastat-dx-me-csf-grade-complete).

No hay merging silencioso de cambios. Cualquier modificación post-cierre requiere bump.

## 7. Hooks para el writer

El writer espera de synthesis.md:
- §4.2 PICO → tal cual al manuscript Methods.
- §4.5 results → fuente para Results section + tablas.
- §4.8 scope mismatch → input para Discussion (limitations + applicability).
- §4.9 limitations → input para Discussion.
- §4.10 traceability → no entra al manuscript, sirve para auditoría del writer.

Cualquier sección que el writer necesite y no esté aquí indica gap de protocolo, no improvisación del writer.

## 8. Niveles de autonomía| Tarea | Nivel |
|----------------------------------------------------|-------------------------------------------|
| Generación de plantilla vacía + metadata | L2 desde inicio |
| Población §4.3 corpus inventory | L2 (regla mecánica desde extraction_log) |
| Población §4.5 desde grade_table.json + estimates | L1 (2 corpus limpios → L2) |
| Redacción §4.6 narrativa B | L1 permanente (juicio de relevancia) |
| Redacción §4.7 narrativa C | L1 permanente |
| Redacción §4.8 scope mismatch | L2 (mecánico desde extraction_log) |
| Redacción §4.9 limitations | L0 permanente (requiere lectura crítica) |
| Generación §4.10 traceability index | L2 desde inicio (grep mecánico) |
| Validación §5.3 auditoría | L2 desde inicio (script) |

## 9. Dependencias con otros protocolos

- Consume todos los outputs de PROTOCOL_pdf_extraction.md y PROTOCOL_grade_serialization.md.
- Sirve a writer (futuro subagente) como única fuente estructurada de resultados.
- METHODS_LEARNED.md registra el principio de "synthesis.md como dossier auditable, no manuscrito" como lección codificada.

## 10. Changelog

- v0.1 (2026-04-24): redacción inicial post-cierre synthesizer v0.2 qiastat-dx-me-csf. Protocolización codificada en sesión coach+PI 2026-04-24.
