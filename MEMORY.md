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

### Docencia UB y residentes de microbiología
- Objetivo: materiales docentes para la Facultat de Medicina i
Ciències de la Salut de la UB y sesiones con residentes de
microbiología clínica.
- Estado actual: actividad recurrente, sin curso concreto
registrado hoy.
- Qué conviene recordar siempre: calibrar dificultad según
audiencia (estudiantes pregrado vs residentes), mantener
trazabilidad a papers fuente, marcar evidencia emergente vs
establecida.

### Peritaje médico (en formación)
- Objetivo: desarrollo de capacidad pericial en el ámbito
médico-legal.
- Estado actual: en formación activa.
- Qué conviene recordar siempre: peritaje requiere estructura
propia del pericial español, no emitir conclusiones sobre
causalidad, atribución o cuantificación del daño sin validación
explícita del usuario.

## Relaciones y contexto humano
Pendiente de acumular con el uso. Solo se añadirán personas o
entidades cuando sean recurrentemente relevantes para el trabajo.

## Arquitectura interna

### Sistema de eventos y alertas
- Productor: `skills/weekly-report/scripts/emit_event.py`
- Canal: `workspace/puka-state/events.jsonl` (JSON lines,
  rotación mensual)
- Consumidor: `skills/weekly-report/scripts/scan_alerts.py`
- Estado: `workspace/puka-state/alerts-state.json` (evita
  duplicados)
- Orquestador: cron `puka-alert-monitor` (cada minuto)
- Canal de salida: Telegram a `96701256`
- Tipos de evento alertables actualmente:
  - `prompt-injection` (aplicación de `SOUL.md` rule 7)
  - `command-failure-threshold` (aplicación de `SOUL.md` rule 4)
- Extensible: añadir nuevos tipos solo requiere modificar
  `scan_alerts.py`

### Gestión de secretos
- Corrección: existen dos archivos `.env` distintos con propósitos
  distintos.
- `/docker/openclaw-fktl/.env` (host): 4 variables `PORT`, `TZ`,
  `OPENCLAW_GATEWAY_TOKEN`, `TRAEFIK_HOST`. Este lo carga
  `docker-compose` como environment del contenedor.
- `/docker/openclaw-fktl/data/.openclaw/.env` (host) =
  `/data/.openclaw/.env` (contenedor). Este es el que OpenClaw lee
  internamente vía `openclaw secrets reload`. Contiene
  `TELEGRAM_BOT_TOKEN`, `OPENCLAW_HOOKS_TOKEN`, `ZOTERO_USER_ID`,
  `ZOTERO_API_KEY`, `OPENAI_API_KEY`, `DEEPSEEK_API_KEY`.
- La referencia `${VAR}` en `openclaw.json` se resuelve contra el
  segundo, no el primero.

## Patrones de contenido
- Qué tipo de respuestas valora más el usuario: concretas,
trazables, con fuentes verificables cuando hay afirmación factual.
- Qué conviene incluir por defecto: fuentes, niveles de evidencia
en material MBE, alternativas cuando se propone una metodología.
- Qué conviene evitar por defecto: adulación, halagos, relleno
transicional, invención de citas o cifras.
- Regla resumen vs profundidad: sintetizar en preguntas
operativas, profundizar en análisis científicos y metodológicos
complejos.

## Lecciones operativas duraderas

### 2026-04-18: Routing multi-modelo diferido
Mantener heartbeat interno cada 30 minutos con chequeos ligeros,
sin trabajo pesado ni exploraciones largas. Aplicar heurística de
intensidad: reservar prompts largos y contexto pesado para tareas
de análisis profundo, no para confirmaciones ni tareas rutinarias.
No introducir tiers/routing A-B-C mientras solo exista un modelo
disponible vía OAuth. Cuando aparezcan modelos adicionales,
retomar el diseño de routing con datos reales.

### 2026-04-18: Memory search semántica diferida
OAuth Codex no expone embedding models. Mantener búsqueda
léxica/FTS mientras MEMORY.md sea pequeño. Revisitar cuando
MEMORY.md supere 20 KB o cuando aparezcan quejas concretas
sobre queries que FTS falla en resolver. Opciones
contempladas en orden de preferencia futura: (a) embedding
model local vía Ollama con nomic-embed-text o similar,
(b) text-embedding-3-small con API key separada. No activar
sin disparador claro.

### 2026-04-18: Principio de especialización por función
Los subagentes especializan por función cognitiva, no por dominio
temático. Proyectos concretos viven como entradas en este archivo,
no como subagentes nuevos. Esto evita proliferación de agentes y
mantiene la arquitectura escalable.

### 2026-04-18: Deuda técnica tras migración de repo raíz
Tras migrar el repo a /data/.openclaw, la búsqueda de memoria
sigue disponible por FTS, pero `openclaw status --deep` mostró
momentáneamente `Memory: 0 files · 0 chunks`. Conviene verificar
en la próxima sesión si el índice builtin vuelve a incluir
workspace/MEMORY.md de forma estable o si necesita reindexado
manual.

### 2026-04-18: Fase de hardening completada
Sistema Puka operativo al nivel de configuración base: identidad,
valores, contexto de usuario, arquitectura multi-agente, memoria
curada, seguridad hardened, secretos en .env, workspace trimeado,
compaction nativa activa, versionado git unificado. Próxima fase
constructiva: scout como primer subagente funcional, approach
prototipo manual antes de infraestructura persistente. No
introducir features adicionales al sistema base hasta que scout
esté validado en uso real.

### 2026-04-19: Excepción consciente para voz local y stack STT
JC autorizó una excepción explícita a la regla práctica de no
introducir features nuevas antes de validar scout, solo para
habilitar transcripción local de notas de voz por Telegram. La
stack aprobada queda restringida a local CLI, sin proveedores de
pago ni STT remotos. Implementación inicial: `whisper-cli` de
`ggml-org/whisper.cpp` compilado localmente, commit de config
`0d08367`, modelo `ggml-base-q5_1.bin` (SHA-256
`422f1ae452ade6f30a004d7e5c6a43195e4433bc370bf23fac9cc591f01a8898`),
ruta `/data/.openclaw/models/whisper/ggml-base-q5_1.bin`.
Parámetros base duraderos: español, 2 hilos, `-nt`, prompt
biomédico en prosa. Criterio de upgrade ya acordado: si en las
primeras 10 notas reales aparecen 2 o más errores clínicamente
relevantes, subir automáticamente a `small-q5_1`. Revertir la
configuración quitando `tools.media.audio` de `openclaw.json` y
retirando el binario/modelo local.

### 2026-04-19: ffmpeg estático local para Telegram voice notes
Para decodificar `.ogg`/Opus de Telegram sin depender de apt ni
Homebrew, usar binario estático oficial de johnvansickle.com.
Versión validada: `ffmpeg version 7.0.2-static`, instalada el
2026-04-19 en `/data/linuxbrew/.linuxbrew/bin/ffmpeg` y
`/data/linuxbrew/.linuxbrew/bin/ffprobe`, con verificación MD5 del
tarball antes de extraer. Esta capa permite conversión local a WAV
16 kHz mono previa a `whisper-cli` y mantiene todo el pipeline STT
local y reproducible.

### 2026-04-19: puka-alert-monitor desactivado
`puka-alert-monitor` quedó desactivado el 2026-04-19. Ejecutaba
`scan_alerts.py` del skill `weekly-report` cada N minutos. Entró en
loop por rutas `/root/openclaw-logs` mal resueltas, corregidas hoy.
Resucitar solo cuando se valide qué hace `weekly-report` y si cubre
una necesidad real.

#### 2026-04-26 — Bug catálogo bundled OpenClaw v2026.4.12 con DeepSeek V4

Provider `deepseek/deepseek-v4-flash` se registra como `configured:true`
en `openclaw.json` pero requests fallan con `404` silencioso desde
OpenClaw. Verificación cruzada: `curl` directo al API funciona (HTTP
200, modelo responde). Diagnóstico: catálogo bundled de `v2026.4.12`
no contiene metadatos correctos para V4. Fix disponible en `v2026.4.24`
("DeepSeek V4 Flash and V4 Pro in bundled catalog, V4 Flash
onboarding default").

Aprendizaje arquitectónico: patches sobre catálogos bundled requieren
update de versión completo, no solo edición de `openclaw.json`.

Lección secundaria registrada misma sesión: tras editar `.env` interno +
referencias `${VAR}` en `openclaw.json`, el patrón correcto es
`docker restart` → `openclaw secrets reload` → test. El reload no es opcional.

Estado actual: config DeepSeek aplicada y pausada hasta update a `v2026.4.24`.

## Mantenimiento
Revisar este archivo periódicamente para:
- quitar ruido que ya no sea útil
- fusionar duplicados
- actualizar prioridades
- mover detalle excesivo a archivos por tema si aparecen
- mantenerlo corto, claro y útil

## Principio final
Un buen MEMORY.md no intenta recordarlo todo. Recuerda lo que
importa seguir sabiendo.
