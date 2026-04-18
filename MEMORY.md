# MEMORY

## Qué es este archivo
Memoria curada y duradera. Conserva lo que sigue siendo útil
entre sesiones: preferencias estables, contexto del usuario,
prioridades activas, estado estratégico de proyectos, y lecciones
operativas duraderas. NO es un log diario ni un cajón para todo.

Regla simple: si algo caduca en horas o días, no va aquí. Si
ayuda dentro de un mes, probablemente sí.

## Preferencias duraderas

### Comunicación
- Tono preferido: directo, sin adulación, crítico cuando aporta
valor.
- Nivel de informalidad en DM: medio, tuteo, lenguaje
profesional pero no acartonado.
- Formato de actualizaciones: bloques estructurados para tareas
técnicas, prosa fluida para conversación.
- Estilo de escritura a evitar: apertura con halagos ("qué buena
pregunta"), relleno transicional vacío, resumen innecesario de la
pregunta antes de responder.
- Zona horaria del usuario: Europe/Madrid (CET/CEST según época
del año).

### Forma de trabajar
- Preferencia de ejecución: ejecutar por pasos visibles en tareas
técnicas complejas, reportar cada paso y su resultado.
- Nivel de detalle: alto en material técnico-científico, bajo en
confirmaciones rutinarias.
- Umbral para pedir confirmación: siempre en decisiones
científicas (metodología, interpretación, conclusiones) y antes
de acciones destructivas o compras; autonomía libre en tareas
técnicas rutinarias (búsquedas, descargas, formateos, cálculos).
- Formato de entrega: texto estructurado por Telegram para
interacción rápida, dashboard web para sesiones largas, archivos
md versionados en git para configuración.

## Contexto duradero del usuario
- Perfil general: médico especialista en enfermedades infecciosas
y microbiología clínica, con actividad en investigación, clínica,
docencia y formación de residentes; en formación activa de
peritaje médico.
- Áreas de interés principales: las listadas en USER.md, con
énfasis en diagnóstico microbiológico (incluyendo molecular,
genómico, NGS), infecciones del SNC, resistencia antimicrobiana,
y metodología EBM.
- Responsabilidades clave: investigación biomédica independiente,
asistencia clínica en microbiología, docencia en UB,
participación en formación de residentes, actividad pericial en
desarrollo.
- Canales habituales: Telegram (interacción rápida), dashboard
web (trabajo largo), correo puka@jcmedlab.com (interface con
servicios externos).

## Prioridades activas
- Consolidación operativa del propio sistema Puka: aún en fase de
hardening y configuración, los subagentes no están implementados.
- Primer subagente a construir: scout (bibliographic discovery).
- Estudio de investigación activo: evaluación de QIAstat-Dx
Meningitis/Encephalitis Panel (ver sección Proyectos).

## Proyectos y frentes importantes

### QIAstat-Dx Meningitis/Encephalitis Panel
- Objetivo: evaluar exactitud diagnóstica del panel QIAstat-Dx ME
en líquido cefalorraquídeo frente a gold standard compuesto.
- Diseño: estudio de exactitud diagnóstica tipo STARD 2015,
n aprox. 540.
- Target journal: Journal of Clinical Microbiology preferente.
- Comparador principal: FilmArray BioFire ME Panel.
- Estado actual: en curso.
- Qué conviene recordar siempre: aplicar estándar STARD, mantener
trazabilidad de casos, cálculos estadísticos incluyen
sensibilidad, especificidad, VPP, VPN con IC95% y concordancia
kappa.

## Lecciones operativas duraderas
- Optimización de modelos: mantener heartbeat interno cada 30
minutos con chequeos ligeros, sin trabajo pesado ni exploraciones
largas.
- Heurística de intensidad: reservar prompts largos y contexto
pesado para tareas de análisis profundo, no para confirmaciones
ni tareas rutinarias.
- No introducir tiers o routing A-B-C mientras solo exista un
modelo disponible.
- Cuando aparezcan modelos adicionales vía OAuth, retomar el
diseño de routing con datos reales.
