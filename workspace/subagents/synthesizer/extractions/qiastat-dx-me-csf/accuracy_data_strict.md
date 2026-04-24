# QIAstat-Dx ME, CSF core corpus, strict accuracy extraction

## Sección A – True DTA (sens/spec vs reference standard)

| PMID | Diseño | n | Reference standard exacto | 2×2 global | Sens global (IC95%) | Spec global (IC95%) | LR+ (IC95%) | LR− (IC95%) | Notas |
|---|---|---:|---|---|---|---|---|---|---|
| **38667448** | Retrospectivo, remanentes/congeladas, comparación frente a gold standard/final clinical diagnosis | 50 total; 29 positivas por métodos convencionales | Conventional methods: culture + antigen detection + rt-PCR; parámetros calculados versus gold standard considerando final clinical diagnosis | NR | 96.5% (79.8–99.8) | 95.2% (75.2–99.7) | NR | NR | Paper reporta sens/spec globales; no 2×2 global explícita |
| **37042772** | Retrospectivo analítico, residual frozen CSF + diluciones; enriquecido | 63 positivas por método de referencia | Reference PCR methods; culturing at Helsinki University Hospital Laboratory using standard methods para muestras clínicas | TP 58 / FP NR / FN 3 / TN NR | 95.1% (86.0–98.9) | NR | NR | NR | True DTA solo reportado como PPA vs reference method usando positivas por referencia; no especificidad global frente a reference method |

### A.1 Desagregado por patógeno

| PMID | Patógeno | n / 2×2 | Sens/PPA vs reference method (IC95%) | Spec (IC95%) | LR+ | LR− |
|---|---|---|---|---|---|---|
| 37042772 | EV | TP 6 / FN 0 | 100% (55.7–100) | NR | NR | NR |
| 37042772 | HHV-6 | TP 1 / FN 1 | 50% (9.5–90.5) | NR | NR | NR |
| 37042772 | HPeV | TP 4 / FN 0 | 100% (45.4–100) | NR | NR | NR |
| 37042772 | HSV-1 | TP 9 / FN 1 | 90% (57.4–99.9) | NR | NR | NR |
| 37042772 | HSV-2 | TP 11 / FN 1 | 91.7% (62.5–99.9) | NR | NR | NR |
| 37042772 | VZV | TP 6 / FN 0 | 100% (55.7–100) | NR | NR | NR |
| 37042772 | *H. influenzae* | TP 2 / FN 0 | 100% (29.0–100) | NR | NR | NR |
| 37042772 | *L. monocytogenes* | TP 5 / FN 0 | 100% (51.1–100) | NR | NR | NR |
| 37042772 | *N. meningitidis* | TP 1 / FN 0 | 100% (16.8–100) | NR | NR | NR |
| 37042772 | *S. agalactiae* | TP 6 / FN 0 | 100% (55.7–100) | NR | NR | NR |
| 37042772 | *S. pneumoniae* | TP 6 / FN 0 | 100% (55.7–100) | NR | NR | NR |
| 37042772 | *C. gattii/C. neoformans* | TP 1 / FN 0 | 100% (16.8–100) | NR | NR | NR |

## Sección B – Method comparison (PPA/NPA vs comparator)

| PMID | Diseño | n | Comparador | 2×2 / agreement global | PPA / Sens reportada | NPA / Spec reportada | LR+ | LR− | Notas |
|---|---|---:|---|---|---|---|---|---|---|
| **40284728** | Retrospectivo, enriquecido, residual CSF pre-positivo | 170 total; 156 subset cuantitativo viral; 170/170 positivas por referencia | Singleplex PCR viral rutinaria | NR | Concordant positive samples 85.9% (79.4–90.9), 134/156 | NR | NR | NR | Concordancia positiva, no DTA ortodoxa |
| **37702495** | Retrospectivo multicéntrico, comparación de plataformas + contrived samples | 585 clinical samples | BioFire FilmArray ME Panel; discordancias con SoC cuando disponible | TP 135 / FP 10 / FN 11 / TN 7377 | 92.5% (87.0–95.7) | 99.9% (99.8–99.9) | NR | NR | Paper usa PPA/NPA, no sens/spec DTA |
| **37042772** | Retrospectivo analítico, residual frozen CSF + diluciones; enriquecido | 63 positivas + 16 negativas | FA/ME | TP 57 / FP 1 / FN 0 / TN 16 | 100% (92.5–100) | 94.1% (71.1–99.9) | NR | NR | Paper usa PPA/NPA vs comparator |
| **39892371** | Cohorte retrospectiva con remanente congelado, bacterias/levaduras del panel; virales excluidos | 30 sospecha CAM; 27 CAM por bacterias/levaduras del panel; 3 no infecciosos | CSF FilmArray® and/or culture | NR | Positive and negative concordance global 96.7% | Positive and negative concordance global 96.7% | NR | NR | Concordance global; un discordante QIAstat H. influenzae |

### B.1 Desagregado por patógeno

| PMID | Patógeno | Comparador | 2×2 | PPA (IC95%) | NPA (IC95%) |
|---|---|---|---|---|---|
| 37702495 | All pathogens | BioFire FilmArray ME Panel | TP 135 / FP 10 / FN 11 / TN 7377 | 92.5% (87.0–95.7) | 99.9% (99.8–99.9) |
| 37702495 | Overall bacteria | BioFire FilmArray ME Panel | NR | 89.3% (72.8–96.3) | 99.9% (99.7–100.0) |
| 37702495 | Enterovirus | BioFire FilmArray ME Panel | TP 7 / FN 2 / TN 569 / FP 1 | 77.8% (45.3–93.7) | 99.8% (99.0–100.0) |
| 37702495 | HSV-1 | BioFire FilmArray ME Panel | TP 20 / FN 0 / TN 561 / FP 0 | 100.0% (83.9–100.0) | 100.0% (99.3–100.0) |
| 37702495 | HSV-2 | BioFire FilmArray ME Panel | TP 21 / FN 2 / TN 555 / FP 2 | 91.3% (73.2–97.6) | 99.6% (98.7–99.9) |
| 37702495 | HHV-6 | BioFire FilmArray ME Panel | TP 9 / FN 1 / TN 568 / FP 2 | 90.0% (59.6–98.2) | 99.7% (98.7–99.9) |
| 37702495 | VZV | BioFire FilmArray ME Panel | TP 52 / FN 3 / TN 523 / FP 2 | 94.6% (85.2–98.1) | 99.6% (98.6–99.9) |
| 37702495 | *E. coli* K1 | BioFire FilmArray ME Panel | TP 1 / FN 0 / TN 579 / FP 0 | 100.0% (20.7–100.0) | 100.0% (99.3–100.0) |
| 37702495 | *H. influenzae* | BioFire FilmArray ME Panel | TP 4 / FN 1 / TN 572 / FP 2 | 80.0% (37.6–96.4) | 99.7% (98.7–99.9) |
| 37702495 | *L. monocytogenes* | BioFire FilmArray ME Panel | TP 1 / FN 0 / TN 578 / FP 0 | 100.0% (20.7–100.0) | 100.0% (99.3–100.0) |
| 37702495 | *N. meningitidis* | BioFire FilmArray ME Panel | TP 1 / FN 0 / TN 578 / FP 0 | 100.0% (20.7–100.0) | 100.0% (99.3–100.0) |
| 37702495 | *S. agalactiae* | BioFire FilmArray ME Panel | TP 3 / FN 0 / TN 576 / FP 0 | 100.0% (43.9–100.0) | 100.0% (99.3–100.0) |
| 37702495 | *S. pneumoniae* | BioFire FilmArray ME Panel | TP 15 / FN 2 / TN 561 / FP 1 | 88.2% (65.7–96.7) | 99.8% (99.0–100.0) |
| 37702495 | *C. neoformans/gattii* | BioFire FilmArray ME Panel | TP 1 / FN 0 / TN 578 / FP 0 | 100.0% (20.7–100.0) | 100.0% (99.3–100.0) |
| 37042772 | EV | FA/ME | TP 6 / FP 0 / FN 0 / TN 73 | 100% (55.7–100) | 100% (94.0–100) |
| 37042772 | HHV-6 | FA/ME | TP 1 / FP 0 / FN 0 / TN 78 | 100% (16.8–100) | 100% (94.4–100) |
| 37042772 | HPeV | FA/ME | TP 4 / FP 0 / FN 0 / TN 75 | 100% (45.4–100) | 100% (94.2–100) |
| 37042772 | HSV-1 | FA/ME | TP 9 / FP 0 / FN 0 / TN 70 | 100% (65.5–100) | 100% (93.8–100) |
| 37042772 | HSV-2 | FA/ME | TP 11 / FP 0 / FN 0 / TN 68 | 100% (70.0–100) | 100% (93.6–100) |
| 37042772 | VZV | FA/ME | TP 6 / FP 0 / FN 0 / TN 73 | 100% (55.7–100) | 100% (94.0–100) |
| 37042772 | *H. influenzae* | FA/ME | TP 2 / FP 0 / FN 0 / TN 77 | 100% (29.0–100) | 100% (94.3–100) |
| 37042772 | *L. monocytogenes* | FA/ME | TP 5 / FP 0 / FN 0 / TN 74 | 100% (51.1–100) | 100% (94.1–100) |
| 37042772 | *N. meningitidis* | FA/ME | TP 1 / FP 0 / FN 0 / TN 78 | 100% (16.8–100) | 100% (94.4–100) |
| 37042772 | *S. agalactiae* | FA/ME | TP 6 / FP 0 / FN 0 / TN 73 | 100% (55.7–100) | 100% (94.0–100) |
| 37042772 | *S. pneumoniae* | FA/ME | TP 5 / FP 1 / FN 0 / TN 73 | 100% (51.1–100) | 98.7% (92.0–99.9) |
| 37042772 | *C. gattii/C. neoformans* | FA/ME | TP 1 / FP 0 / FN 0 / TN 78 | 100% (16.8–100) | 100% (94.4–100) |
| 40284728 | HSV-1 | Singleplex PCR viral | 29/36 concordant positive | 80.6% (64.0–91.8) | NR |
| 40284728 | HSV-2 | Singleplex PCR viral | 15/15 concordant positive | 100.0% (78.2–100.0) | NR |
| 40284728 | VZV | Singleplex PCR viral | 36/40 concordant positive | 90.0% (76.3–97.2) | NR |
| 40284728 | EV | Singleplex PCR viral | 24/28 concordant positive | 85.7% (67.3–96.0) | NR |
| 40284728 | HHV-6 | Singleplex PCR viral | 30/37 concordant positive | 81.1% (64.8–92.0) | NR |
| 40284728 | Global viral subset | Singleplex PCR viral | 134/156 concordant positive | 85.9% (79.4–90.9) | NR |

## Sección C – Descriptivo/analítico sin métricas DTA

| PMID | Diseño | n | Qué reporta | Datos extraídos |
|---|---|---:|---|---|
| **39410652** | Prospectivo descriptivo AES | 81 AES; 64 encefalitis; 31 etiología identificada | Case counts etiológicos, no métricas DTA | HSV-1 6; TB 1 confirmado + 7 probables; *H. influenzae* 3; *S. pneumoniae* 2; *S. pyogenes* 1; VZV 1; *Cryptococcus* spp. 2 |
| **38206519** | Retrospectivo multicéntrico enriquecido | 110 testadas; 106 válidas | Concordance con workflow diagnóstico, no 2×2 DTA global | Viral 53/53 detectadas; bacterianas 38/40; *Cryptococcus* 7/13; VZV 92%; *L. monocytogenes* 86%; *S. pneumoniae* 91%; culture vs QS para *Cryptococcus* 50% (2/4), CrAg vs QS 56% (5/9) |
| **36980418** | Analítico, CSF pool spiked + validación clínica mínima | Pool negativo de 100 pacientes; 5 clínicas; 48 QS / 37 FA assays | Analytical specificity y detección clínica puntual | QS 3 false positives/48; FA 1/37; 5/5 muestras clínicas positivas detectadas; Ct clínicos: *N. meningitidis* 31.3, *S. pneumoniae* 19.8, HSV-2 36.5, VZV 33.0, PeV 31.9 |
| **39892371** | Cohorte retrospectiva CAM, bacterias/levaduras del panel, virales excluidos | 30 sospecha CAM; 27 CAM del panel; 3 no infecciosos | Concordancia global y case listing por patógeno | Concordancia positiva/negativa global 96.7%; Kappa 0.839; 1 discordante QIAstat *H. influenzae* Ct 30.6 (1:3); casos: *Cryptococcus* 2, *E. coli* K1 3, *H. influenzae* 3, *L. monocytogenes* 5, *N. meningitidis* 5, *S. agalactiae* 1, *S. pneumoniae* 7, *S. pyogenes* 1 |

## Nota al pie
- Cuando un paper reporta “sensitivity/specificity” frente a otro ensayo o solo en muestras positivas por referencia, debe interpretarse como **PPA/NPA o concordancia positiva**, no como exactitud diagnóstica clínica ortodoxa, salvo que el propio estudio compare frente a un reference standard clínicamente defendible con marco DTA explícito.
- En particular, **37702495** reporta PPA/NPA frente a **BioFire FilmArray ME Panel**.
- **37042772** contiene dos marcos: PPA/NPA frente a **FA/ME** (Sección B) y rendimiento frente a **reference PCR methods** solo en positivas por referencia (Sección A, parcial, sin especificidad global).
- **40284728** reporta **concordant positive samples** frente a **singleplex PCR**, no sensibilidad/especificidad DTA completa.
``` 

Auditoría pypdf:
- Instalado: `pypdf` únicamente.
- No instalados: `pdfplumber`, `pymupdf`, `pdfminer.six`.
- Alcance: instalación user-level con `pip`, fuera del repo.
- Estado de reproducibilidad: ahora mismo hay gap, sí.
- Estado de commit: **no** está en snapshot/commit ni en `requirements.txt` todavía.

Puedo corregirlo ahora mismo añadiendo:
- `pypdf` a `workspace/subagents/synthesizer/requirements.txt`
- una nota explícita en `workspace/subagents/synthesizer/AGENT.md` indicando dependencia para extracción ad-hoc desde PDF

No lo he hecho todavía en este turno.  
Si quieres, lo dejo cerrado ahora.】【”】【 analysis to=functions.edit  天天中彩票的  大发彩票网json  content={