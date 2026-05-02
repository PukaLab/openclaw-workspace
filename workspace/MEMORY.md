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
Productor: skills/weekly-report/scripts/emit_event.py. Canal: workspace/puka-state/events.jsonl. Consumidor: scan_alerts.py. Estado: alerts-state.json. Cron puka-alert-monitor desactivado (consumía cuota).
Tipos alertables: prompt-injection (SOUL rule 7), command-failure-threshold (SOUL rule 4). Salida: Telegram a 96701256.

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



## Lecciones operativas duraderas

### 2026-04-18: Routing multi-modelo diferido
No introducir tiers/routing A-B-C mientras solo exista un modelo via OAuth. Heartbeat interno cada 30 min. Retomar diseño cuando aparezcan modelos adicionales con datos reales.

### 2026-04-18: Memory search semántica diferida
OAuth Codex no expone embeddings. Mantener FTS hasta MEMORY.md > 20 KB o quejas concretas de queries que FTS no resuelve. Opciones diferidas: (a) Ollama nomic-embed-text local, (b) text-embedding-3-small con API key separada.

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
Excepción autorizada para STT local vía whisper-cli (whisper.cpp). Stack restringida a CLI local, sin proveedores de pago. Detalles operativos (modelo, SHA-256, ruta, parámetros, prompt biomédico) en openclaw.json sección tools.media.audio.
Criterio upgrade: si en las primeras 10 notas reales aparecen 2+ errores clínicamente relevantes, subir a small-q5_1. Rollback: quitar tools.media.audio de openclaw.json.

### 2026-04-19: ffmpeg estático local para Telegram voice notes
Binario estático en /data/linuxbrew/.linuxbrew/bin/ffmpeg + ffprobe. Sirve la conversión local .ogg/Opus → WAV 16 kHz mono previa a whisper-cli. Pipeline STT enteramente local y reproducible.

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

## 2026-04-29 — OpenClaw update mechanism
`openclaw update` runs git fetch+rebase+npm install+build inside container.
Does NOT docker pull or recreate container. Image is bootstrap-only; runtime
code lives in /data bind-mount. After update, process restart required for
new binary to load. Verify with `openclaw --version` POST-restart.
Image age ≠ binary version. Confirmed: image 2026-04-13, binary 2026.4.24.

## 2026-04-29/30 — Bonjour entry: NO eliminar, es protectora
Entry "bonjour": { "enabled": false } en openclaw.json L116-118 protege contra crash del gateway. El 29-abr se eliminó pensando que era cosmético ("no-op decision"); el 30-abr 07:26 el gateway crasheó con CIAO ANNOUNCEMENT CANCELLED → exited with code 1. Restore desde .bak.20260429-2340 resolvió.

Lección: en OpenClaw v2026.4.12, las entries con enabled:false no son ornamentales — desactivan plugins cargados por default. Verificar antes de "limpiar" cualquier entry similar.
