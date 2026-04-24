# METHODS_LEARNED.md

Versión: v0.1
Subagente: synthesizer
Ubicación: raíz de workspace/subagents/synthesizer/

## 1. Propósito

Registrar los principios metodológicos descubiertos durante síntesis ejecutadas por el subagente synthesizer que no estaban en AGENTS.md y que deben informar todas las síntesis futuras.

Este documento es la fuente de verdad de principios. Los protocolos operativos (PROTOCOL_*.md) los operacionalizan — citan a este documento, no lo reemplazan.

## 2. Estatus

- Aditivo. Los principios no se eliminan. Si un principio se demuestra erróneo, se añade un principio que lo corrige y ambos quedan registrados con el cambio explícito.
- Trazable a corpus. Cada principio cita el corpus_id donde se descubrió o se ratificó.
- Citado, no resumido. Los protocolos referencian principios por ID (P-3), no parafrasean.

## 3. Principios

### P-1. Partición A/B/C como pre-condición de GRADE-DTA

Statement. Todo corpus DTA-aparente contiene una mezcla de papers con diseños incompatibles para agregación. Sin clasificación explícita en A (DTA ortodoxa), B (método-comparación / concordancia) y C (descriptivo), el pooling contamina el estimate con papers que no miden lo mismo.

Rationale. En qiastat-dx-me-csf, papers que reportaban PPA/NPA contra el comparador FilmArray ME (no contra cultivo + clínica) eran indistinguibles de DTA ortodoxa por título y abstract. Solo lectura completa de Methods revelaba la diferencia. Sin partición sistemática, entraron al draft inicial y fueron extraídos como "sens 99%" — número correcto numéricamente, semántica equivocada.

Operacionalizado en: PROTOCOL_pdf_extraction.md §5.

Origen: qiastat-dx-me-csf (2026-04).

---

### P-2. PPA/NPA ≠ sensibilidad/especificidad

Statement. Positive Percent Agreement y Negative Percent Agreement son métricas de acuerdo entre dos tests. Solo equivalen a sens/spec cuando el comparador es estándar de referencia validado y diseño es prospectivo con muestreo consecutivo. En cualquier otro caso, renombrar PPA→sens es error categorial.

Rationale. La FDA permite reportar PPA/NPA en submissions analíticas sin exigir gold standard, lo que ha normalizado la confusión en literatura post-mercado. Papers de validación analítica frecuentemente comparan QIAstat-Dx contra BioFire (otro multiplex PCR), no contra referencia microbiológica. PPA en ese contexto mide concordancia entre dos tests sindrómicos, no exactitud diagnóstica de ninguno.

Operacionalizado en: PROTOCOL_pdf_extraction.md §6.1.

Origen: qiastat-dx-me-csf (2026-04).

---

### P-3. LR hereda certeza de sens+spec cuando derivado

Statement. LR+ y LR− calculados aritméticamente desde sens y spec heredan el mínimo de las certezas GRADE de sus parents. No se reevalúa cadena de downgrades por separado: el cálculo no introduce ni reduce certeza.

Rationale. Sometimes LR+ y LR− se serializan como outcomes independientes y reciben juicios de risk_of_bias / indirectness / inconsistency / imprecision propios, lo que produce certezas inconsistentes (e.g., sens=low pero LR+ derivado=moderate). Esto es matemáticamente incoherente: un derivado no puede tener mayor certeza que su input más débil. La regla de herencia mínima cierra el bug.

Operacionalizado en: PROTOCOL_grade_serialization.md §5.

Origen: qiastat-dx-me-csf (2026-04).

---

### P-4. Reference-positive-only-testing produce "sens-like", no sensibilidad diagnóstica

Statement. Cuando el test índice se aplica solo a muestras ya positivas por la referencia, el cociente resultante tiene forma de sensibilidad pero (a) carece de denominador de negativos verdaderos, (b) sufre sesgo de espectro severo por pre-selección. Etiquetar como "sensibilidad diagnóstica" es engañoso; la etiqueta correcta es "sensibilidad aparente en cohorte pre-seleccionada".

Rationale. Diseño común en estudios de validación de paneles sindrómicos: se enriquece la cohorte con casos confirmados para garantizar potencia estadística sobre patógenos infrecuentes. El número resultante es operativamente útil para detectar fallos analíticos del panel pero no transferible a uso clínico, donde la prevalencia es mucho menor y el espectro de muestras más amplio. Mezclarlo en pooling produce estimaciones infladas.

Operacionalizado en: PROTOCOL_pdf_extraction.md §5.3 (flag sens_only_no_spec) y §6.3 (flag sens_like_biased); exclusión automática de accuracy_data_strict.md en §7.2.

Origen: qiastat-dx-me-csf (2026-04).

---

### P-5. Detección de scope mismatch como checkpoint pre-GRADE obligatorio

Statement. Antes de pasar el corpus al serializador GRADE, todo paper se evalúa contra los tres ejes del PICO: Población, Test índice (producto/versión), Condición diana. Mismatch en cualquier eje se documenta explícitamente. La decisión de exclusión es del appraiser+methodologist; el rol del extractor es señalizar con evidencia.

Rationale. El test índice es el eje más traicionero. Papers de "BioFire FilmArray ME" parecen sobre QIAstat-Dx ME al búsqueda inicial y solo se distinguen leyendo Methods. Sin checkpoint formal, mismatches de producto entran como evidencia directa cuando deberían entrar como indirectness con downgrade. La separación de roles (extractor señaliza, methodologist decide) evita que el extractor excluya por sobrecorrección.

Operacionalizado en: PROTOCOL_pdf_extraction.md §6.4.

Origen: qiastat-dx-me-csf (2026-04).

---

### P-6. Asimetría de costes en verificación de tablas 2×2

Statement. La verificación manual de cada celda de toda tabla 2×2 destinada a GRADE es L0 permanente, no escala con experiencia acumulada del agente. El coste de verificación (~30s/paper) es trivial; el coste de un error de transcripción es la propagación a sens/spec/LR/forest plot/Summary of Findings.

Rationale. La intuición "tras N corpus limpios, automatizo" no aplica a operaciones donde el coste de error tiene factor de propagación alto y el coste de verificación es bajo. La asimetría de costes no desaparece con experiencia.

Operacionalizado en: PROTOCOL_pdf_extraction.md §8 y PROTOCOL_grade_serialization.md (input).

Origen: qiastat-dx-me-csf (2026-04). *Candidato — añadido por el coach durante codificación, no estaba en lista explícita inicial.*

---

### P-7. Separación física de artefactos > disciplina de etiquetado

Statement. Cuando un subconjunto de datos requiere tratamiento downstream distinto (e.g., apto vs no apto para pooling), separarlo en archivo físico distinto. Etiquetas dentro de un único archivo dependen de que cada consumidor downstream filtre correctamente, lo cual falla.

Rationale. En qiastat-dx-me-csf inicialmente había un único accuracy_data.md con flags. El serializador GRADE consumió todos los papers y aplicó pooling sobre el conjunto completo, ignorando flags. La regresión se detectó tarde. La solución accuracy_data.md (full A) + accuracy_data_strict.md (subset apto) impide el modo de fallo por construcción.

Operacionalizado en: PROTOCOL_pdf_extraction.md §7.

Origen: qiastat-dx-me-csf (2026-04). *Candidato — añadido por el coach.*

---

### P-8. Idioma único en pipeline interno

Statement. El pipeline synthesizer trabaja íntegramente en inglés. Mezclar castellano (workspace) e inglés (output) introduce drift terminológico al traducir.

Rationale. Términos como "sensibilidad" / "sensitivity" / "sens-like" tienen matices que no sobreviven una traducción casual. La distinción "sensibilidad aparente" (P-4) en castellano colapsa con "sensibilidad diagnóstica" si se traduce sin cuidado. Mantener inglés desde la extracción evita el problema en el origen.

Operacionalizado en: PROTOCOL_synthesis_drafting.md §3.

Origen: qiastat-dx-me-csf (2026-04). *Candidato — añadido por el coach.*

## 4. Principios candidatos para revisión

P-6, P-7 y P-8 fueron añadidos durante la codificación de protocolos por el coach. No estaban en la lista explícita de JC al abrir la sesión. JC ratifica, modifica o elimina antes de cierre.

## 5. Cross-references

| Principio | Protocolo | Sección |
|-----------|------------------------------------|---------|
| P-1 | PROTOCOL_pdf_extraction.md | §5 |
| P-2 | PROTOCOL_pdf_extraction.md | §6.1 |
| P-3 | PROTOCOL_grade_serialization.md | §5 |
| P-4 | PROTOCOL_pdf_extraction.md | §5.3, §6.3, §7.2 |
| P-5 | PROTOCOL_pdf_extraction.md | §6.4 |
| P-6 | PROTOCOL_pdf_extraction.md | §8 |
| P-7 | PROTOCOL_pdf_extraction.md | §7 |
| P-8 | PROTOCOL_synthesis_drafting.md | §3 |

## 6. Changelog

- v0.1 (2026-04-24): redacción inicial post-cierre synthesizer v0.2 qiastat-dx-me-csf. Principios P-1 a P-5 desde lista explícita JC; P-6 a P-8 candidatos del coach (ratificados en sesión 2026-04-24).
