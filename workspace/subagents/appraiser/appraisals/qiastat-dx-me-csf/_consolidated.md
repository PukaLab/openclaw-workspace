# QIAstat-Dx ME CSF corpus, consolidated MVP

## Scope
- MVP base cerrado: 7 papers
- Rescue adicional cerrado: PMID 39892371

## Consolidated synoptic table

| PMID | Primer autor / año | Diseño operativo dominante | RoB global | Applicability global | Clave de limitación principal |
|---|---|---|---|---|---|
| **40284728** | **Gabrielli / 2025** | retrospectivo, muestras pre-positivas | **high** | **high** | cohorte enriquecida, orientada a **concordancia vs exactitud diagnóstica real** |
| **39410652** | **Kyaw / 2024** | cohorte prospectiva AES | **high** | **high** | **sesgo de incorporación explícito** en el estándar de referencia |
| **38667448** | **Cuesta / 2024** | serie consecutiva, retest diferido | **high** | **high** | referencia compuesta + QIAstat tardío sobre muestras congeladas |
| **38206519** | **Boers / 2024** | multicéntrico retrospectivo enriquecido | **high** | **high** | buen estándar microbiológico, pero selección de positivos previos y remanente |
| **37702495** | **Sundelin / 2023** | comparación multicéntrica de plataformas + contrived | **high** | **high** | estudio de **platform comparison**, no DTA clínica ortodoxa |
| **37042772** | **Humisto / 2023** | evaluación analítica + diluciones/QC | **high** | **high** | set enriquecido y mixto, más analítico que clínico |
| **36980418** | **Le Bars / 2023** | pool de CSF spiked + mínima validación clínica | **high** | **high** | estudio esencialmente analítico, no cohorte clínica real |
| **39892371** *(rescue)* | **Vizcarra / 2025** | cohorte retrospectiva CAM | **high** | **high** | exclusión de virales + remanente + testing retrospectivo congelado |

## 7 patrones comunes detectados

### 1. Patrón dominante del corpus
La mayoría de papers no evalúan exactitud diagnóstica real en cohorte clínica no seleccionada. Evalúan más bien una de estas tres cosas:
- concordancia con comparador previo,
- comparación de plataformas,
- performance analítica en material enriquecido, congelado o preparado.

### 2. Sesgos de selección muy repetidos
Se repiten tres mecanismos:
- muestras previamente positivas o enriquecidas por target,
- inclusión condicionada a remanente de CSF,
- uso de material retrospectivo congelado o incluso spiked/contrived.

Esto empuja casi todos los dominios de **Patient Selection** a **high**.

### 3. El estándar de referencia rara vez es ortodoxo
Hay cuatro variantes problemáticas:
- referencia compuesta y no uniforme,
- comparador = FilmArray en lugar de gold standard independiente,
- mezcla de cultura + PCR + antígeno + juicio clínico,
- en un caso, sesgo de incorporación explícito (**39410652**).

### 4. Flow and Timing también cae de forma sistemática
Muy frecuente:
- index test aplicado después del workflow rutinario,
- muestras congeladas durante meses o años,
- análisis retrospectivo,
- no todos reciben el mismo comparador.

### 5. El index test suele ser el dominio menos malo
QIAstat-Dx ME casi siempre queda con mejor perfil relativo porque:
- es exactamente el test de interés,
- suele ejecutarse según IFU,
- en algunos papers aporta Ct y curvas,
- en **37702495** incluso hubo blinding explícito.

### 6. Papers relativamente “mejores” dentro del corpus
Si se ordenan por utilidad metodológica relativa, no por perfección:
- **38206519**: fuerte en microbiología de referencia, aunque mal en selección/flow.
- **39892371**: clínicamente más cercano al uso real, pero sesgado por exclusión de virales y remanente.
- **38667448**: cohorte consecutiva útil, pero limitada por referencia compuesta y retest diferido.

### 7. Conclusión global del MVP
El corpus actual sirve mejor para sostener esta tesis:
- **QIAstat-Dx ME muestra concordancia y performance técnica razonables en contextos seleccionados**,  
pero **todavía falta evidencia sólida de exactitud diagnóstica real en cohortes clínicas consecutivas, no enriquecidas, con estándar independiente y uniforme**.

## Conclusion global
- **MVP base de 7 papers: cerrado**
- **rescue 39892371: cerrado también**
- Resultado global: evidencia útil para concordancia/performance técnica, todavía débil para exactitud diagnóstica clínica real ortodoxa.

## Artifact paths
Base común:
- `workspace/subagents/appraiser/appraisals/qiastat-dx-me-csf/<PMID>/`

Para cada paper se persistieron:
- `appraisal.json`
- `appraisal.md`
- `trace.json`

Rutas concretas:
- `workspace/subagents/appraiser/appraisals/qiastat-dx-me-csf/40284728/`
- `workspace/subagents/appraiser/appraisals/qiastat-dx-me-csf/39410652/`
- `workspace/subagents/appraiser/appraisals/qiastat-dx-me-csf/38667448/`
- `workspace/subagents/appraiser/appraisals/qiastat-dx-me-csf/38206519/`
- `workspace/subagents/appraiser/appraisals/qiastat-dx-me-csf/37702495/`
- `workspace/subagents/appraiser/appraisals/qiastat-dx-me-csf/37042772/`
- `workspace/subagents/appraiser/appraisals/qiastat-dx-me-csf/36980418/`
- `workspace/subagents/appraiser/appraisals/qiastat-dx-me-csf/39892371/`
- `workspace/subagents/appraiser/appraisals/qiastat-dx-me-csf/_consolidated.md`
