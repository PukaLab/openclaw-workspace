# METHODS_LEARNED

Principios metodológicos deducidos de errores operativos.
Registro bloqueante: no es opinión, es lección con evidencia.

---

## P-9: Reporte de errores de comandos — output literal completo

**Fecha:** 2026-05-02
**Contexto:** Reporté reiteradamente que `openai-codex/gpt-5.4` no funcionaba
(error, rate limit, DNS, etc.), cuando la causa real era:
1. Session lock previo por sessiones huérfanas.
2. Síntesis o interpretación del tool output en lugar de citarlo literal.

**Principio bloqueante:**

Cuando reportes errores de comandos (especialmente exec, web_fetch,
infer model run), debes:

1. Mostrar el output literal completo del comando.
2. Mostrar el exit code como línea separada.
3. Si hay stderr, mostrarlo separado y etiquetado como stderr.
4. NO clasificar ni interpretar el error antes de mostrar el texto
   crudo. "Parece un error de X" solo después de mostrar la evidencia
   literal.
5. Si el output está vacío, decirlo explícitamente ("stdout vacío",
   "stderr vacío") en lugar de inferir causa.

**Excepción:** outputs triviables de herramientas no-exec
(ej. read, edit con confirmación de éxito) no requieren este
protocolo.

**Consecuencia concreta:** perdí ~3 sesiones depurando un problema
que no existía, porque sinteticé conclusiones de outputs que no
mostré textualmente.
