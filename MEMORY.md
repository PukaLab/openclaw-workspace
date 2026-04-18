# MEMORY

- 2026-04-18: Optimización de modelos. Mantener heartbeat interno cada 30 minutos con chequeos ligeros, sin trabajo pesado ni exploraciones largas. Aplicar heurística de intensidad: reservar prompts largos y contexto pesado para tareas de análisis profundo, no para confirmaciones ni tareas rutinarias. No introducir tiers/routing A-B-C mientras solo exista un modelo disponible. Cuando aparezcan modelos adicionales vía OAuth, retomar el diseño de routing con datos reales.
