# PROTOCOL_pdf_extraction.md

Versión: v0.1
Subagente: synthesizer
Dependencias aguas arriba: appraiser (full-text PDFs en corpus)
Dependencias aguas abajo: PROTOCOL_grade_serialization.md, PROTOCOL_synthesis_drafting.md

## 1. Propósito

Definir el workflow mecánico para (a) extraer contenido textual de PDFs full-text, (b) clasificar cada paper en partición A/B/C según utilizabilidad para GRADE-DTA, y (c) detectar terminología confundente antes de que contamine la tabla de evidencia.

Este protocolo ejecuta antes de cualquier juicio GRADE. Su salida es la condición necesaria para que PROTOCOL_grade_serialization.md opere sobre datos homogéneos.

## 2. Alcance

- Entra: workspace/corpora/{corpus_id}/fulltext/*.pdf + metadatos mínimos (PMID, DOI, título) resueltos por scout+appraiser.
- Sale: tres artefactos en workspace/subagents/synthesizer/{corpus_id}/:
 - accuracy_data.md — extracto completo de partición A.
 - accuracy_data_strict.md — subconjunto de A apto para pooling bivariado y LR independientes.
 - extraction_log.md — bitácora por paper (todas las particiones), decisiones, flags.
- No entra: OCR (ver §4.2), appraisal de calidad, juicios GRADE.

## 3. Herramienta

pypdf (Python). Puro-Python, sin dependencias de sistema, suficiente para PDFs de texto generados digitalmente (>95% del corpus biomédico post-2000). No usar pdfplumber/pymupdf/fitz salvo fallback documentado (§4.2).

## 4. Extracción mecánica

### 4.1 Workflow por PDF

1. pypdf.PdfReader → iterar páginas → concatenar page.extract_text().
2. Persistir texto crudo en …/raw/{pmid}.txt.
3. Lectura estructural: identificar Methods, Results, Tables.
4. Marcar candidatos de extracción de datos de exactitud (ver §5).

### 4.2 Modos de fallo conocidos

- PDFs escaneados (sin capa de texto): pypdf devuelve string vacío o basura. Flag en extraction_log.md, escalar a revisión manual, no imputar.
- Columnas múltiples: orden de lectura puede entrelazar columnas. Spot-check obligatorio en Results si layout 2-col (mayoría de journals biomédicos).
- Ligaduras ("fi", "fl"): impacto bajo en cifras, alto en terminología (ej: specificity → speciﬁcity). Usar regex tolerante a ligaduras al parsear términos.
- Tablas: pypdf entrega como texto plano, sin estructura fila/columna. Cualquier 2×2 destinada a GRADE requiere verificación manual contra PDF original. No-negociable, L0 permanente (ver §8).

### 4.3 Spot-check (nivel L1)

Por cada PDF, Puka registra en extraction_log.md:
- PMID, longitud de texto extraído, secciones detectadas (bool), flags de fallo.

JC audita muestra ≥20% por iteración hasta 3 corpus consecutivos limpios → asciende a L2 para texto narrativo. Extracción de 2×2 no asciende (§8).

## 5. Partición A/B/C

Cada paper recibe una categoría, registrada en extraction_log.md con justificación de una línea.

### 5.1 Definiciones

- A — DTA ortodoxa. Reporta sens/spec (o permite calcular 2×2) del test índice contra estándar de referencia independiente y preespecificado. Elegible GRADE-DTA y meta-análisis.
- B — Método-comparación / concordancia. Reporta PPA, NPA, OPA, kappa, o acuerdo porcentual entre índice y comparador, sin referencia independiente. No elegible GRADE-DTA clásico. Puede informar sección "performance analítica" en synthesis, nunca exactitud diagnóstica.
- C — Descriptivo / serie de casos / prevalencia. Reporta solo detección del índice en una cohorte, sin comparador sistemático. No elegible GRADE-DTA ni agregación cuantitativa. Sirve para contexto narrativo.

### 5.2 Árbol de decisión

1. ¿Estándar de referencia independiente, aplicado sistemáticamente (o con corrección de verification bias)?
 - Sí → A. No → paso 2.
2. ¿Comparador aplicado a mismas muestras, con métricas de acuerdo (PPA/NPA/kappa/OPA)?
 - Sí → B. No → paso 3.
3. ¿Solo detección descriptiva? → C.

### 5.3 Casos límite

- Reference-positive-only-testing: índice aplicado solo a muestras ya positivas por referencia. Calcula "sensibilidad" pero no especificidad. Asignación: A con flag `sens_only_no_spec`. Entra en accuracy_data.md, no en accuracy_data_strict.md. No elegible para pool bivariado ni LR independientes.
- Referencia compuesta (CRS) o latent class (LCA): aceptables como referencia para A si están preespecificadas en métodos. Flag CRS o LCA. Entran en accuracy_data.md; entrada en _strict.md requiere validación externa del referente compuesto (ver §7.2).
- Paper mixto (subcohortes A+B): extraer subcohorte A, descartar B salvo narrativa en synthesis.

## 6. Desambiguación terminológica (checkpoint pre-GRADE)

Tres confusiones contaminan sistemáticamente la tabla de evidencia. Detectarlas es bloqueante para avanzar a GRADE.

### 6.1 PPA/NPA ≠ sensibilidad/especificidad

- PPA: proporción de positivos del comparador que el índice también detecta. NPA: análogo para negativos.
- Son equivalentes a sens/spec solo si el comparador es estándar de referencia validado y diseño prospectivo con muestreo consecutivo. En cualquier otro caso son métricas de acuerdo.
- Acción: no renombrar PPA→sensibilidad en accuracy_data.md sin justificación explícita registrada.

### 6.2 Concordance ≠ DTA

- Kappa, acuerdo porcentual, correlaciones → fiabilidad inter-test, no exactitud diagnóstica.
- Papers que reportan solo kappa/concordance son B por definición, aunque el comparador sea el gold standard habitual.

### 6.3 Reference-positive-only → "sens-like"

- Produce número con forma de sensibilidad pero sin denominador de negativos verdaderos y con sesgo de espectro severo (muestras pre-seleccionadas).
- Etiqueta en synthesis.md: "sensibilidad aparente en cohorte pre-seleccionada", nunca "sensibilidad diagnóstica".
- Flag: sens_like_biased. Puede coexistir con sens_only_no_spec (son ortogonales: el primero describe el sesgo de lectura, el segundo la ausencia estructural de denominador de negativos).

### 6.4 Scope mismatch (checkpoint documental, no bloqueante)

Antes de pasar corpus a GRADE, verificar tres ejes contra el PICO del protocolo de síntesis:
- Población: edad, contexto clínico (sospecha vs cribado).
- Condición diana: exacta vs adyacente (ej: meningitis bacteriana vs meningoencefalitis global).
- Test índice: producto/versión exactos (ej: QIAstat-Dx ME vs BioFire FilmArray ME).

El extractor documenta el mismatch en extraction_log.md y lo explicita en synthesis.md como indirectness. La decisión de exclusión es del appraiser+methodologist, no del extractor. El rol del extractor es señalizar con evidencia, no excluir.

## 7. Salidas

### 7.1 accuracy_data.md (extracto completo partición A)

Un bloque por paper de partición A. Campos mínimos:

- PMID, DOI, cita corta
- Población (n, edad, contexto)
- Test índice (producto, versión)
- Estándar de referencia (incluye tipo: monocéntrico | CRS | LCA)
- 2×2 (VP, FP, FN, VN) o sens/spec con IC95%
- LR+/LR−: si reportados en el paper, transcribir; si derivados de sens/spec, marcar derived_from_sens_spec: true
- Flags (sens_only_no_spec, sens_like_biased, CRS, LCA, otros)

### 7.2 accuracy_data_strict.md (subconjunto apto para pooling)

Regla de filtrado desde accuracy_data.md: excluir todo paper con cualquiera de:
- sens_only_no_spec (no tiene denominador de negativos)
- sens_like_biased (sesgo de espectro por pre-selección)
- CRS o LCA sin validación externa documentada del referente compuesto

Papers que sobreviven al filtro entran completos (mismos campos que 7.1). Este artefacto es el que consume PROTOCOL_grade_serialization.md para meta-análisis bivariado y cálculo de LR independientes.

Papers de partición B no entran en accuracy_data.md ni en _strict.md. Quedan únicamente en extraction_log.md y se citan en synthesis.md como evidencia narrativa de acuerdo analítico cuando aplique.

### 7.3 extraction_log.md (bitácora de todo el corpus)

Un bloque por paper del corpus completo (incluyendo B y C). Campos:

- PMID
- Partición + justificación de una línea
- Flags pypdf (escaneado, columnas, tabla verificada manualmente bool)
- Flags desambiguación
- Scope mismatch (bool + detalle por eje P/I/T)

## 8. Niveles de autonomía

| Tarea | Nivel |
|--------------------------------------|------------------------------------------------|
| Extracción texto narrativo pypdf | L1 (muestreo 20%) → 3 corpus limpios → L2 |
| Verificación manual de tablas 2×2 | L0 permanente, no asciende |
| Partición A/B/C | L1 (muestreo 20%) → 3 corpus limpios → L2 |
| Desambiguación terminológica | L0 permanente hasta ≥20 casos codificados → L1 |
| Detección scope mismatch | L0 permanente hasta codificación → L1 |
| Derivación a _strict.md vía filtro | L2 desde inicio (regla mecánica §7.2) |

Racional L0 permanente para 2×2: un error de transcripción en una celda propaga a sens/spec/LR/forest/GRADE. El coste de verificación manual (~30s/paper) es trivial frente al coste de un pooled estimate contaminado. La asimetría de costes no desaparece con experiencia acumulada.

## 9. Dependencias con otros protocolos

- PROTOCOL_grade_serialization.md consume accuracy_data_strict.md como input primario para pooling; puede consultar accuracy_data.md para sensibilidad narrativa.
- PROTOCOL_synthesis_drafting.md consume los tres artefactos + añade narrativa.
- METHODS_LEARNED.md registra principios generales; este protocolo es su aplicación operativa para la fase de extracción.

## 10. Changelog

- v0.1 (2026-04-24): redacción inicial post-cierre synthesizer v0.2 qiastat-dx-me-csf. Protocolización codificada en sesión coach+PI 2026-04-24.
