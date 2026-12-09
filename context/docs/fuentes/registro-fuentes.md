# Registro de fuentes

> **Estado: investigación en curso.** Hay fuentes primarias del proyecto y frentes externos investigados con fecha y alcance explícitos. Completar una revisión documental no selecciona tecnologías, resuelve la evidencia de campo ni valida el sistema.

## Fuentes primarias del proyecto

| ID | Fuente | Versión/fecha | Evidencia aportada | Limitaciones |
|---|---|---|---|---|
| SRC-P-001 | `Plan de desarrollo - Aulas Sostenibles.pdf` | Sin fecha explícita; consulta inicial de esta etapa | Objetivo, propuestas, referencias visuales, ecuaciones candidatas y pendientes | Declaración de intenciones; no especificación aprobada ni validación experimental. |
| SRC-P-002 | Documento HTML de arquitectura IoT citado por SRC-P-001 | **Pendiente de recibir** | No disponible | No debe reconstruirse como si hubiera sido revisado. |
| SRC-P-003 | Firebase Realtime Database del proyecto | Consulta acotada 2026-12-07; un banco, un estado, un vivo y dos históricos | Estructura `/estado`, `/vivo`, `/historial`; claves, aliases, timestamps y salud | Lectura anónima habilitada; evidencia limitada y cambiante. No escritura ni exportación completa. Detalle en `docs/investigacion/firebase-actual.md`. |
| SRC-P-004 | Configuración provisional del broker HiveMQ | **Declarada; pendiente de recibir** | Podría aportar topics, autenticación y comportamiento actual del placeholder | Mosquitto es destino aprobado pero no implementado; el flujo actual sigue sin inspeccionarse. |
| SRC-P-005 | Relevamiento del equipo: 25 respuestas y corrección sobre Mosquitto | Recibido durante esta etapa | Decisiones, equipo, restricciones, hardware declarado y pendientes | Respuestas declaradas; requieren artefactos cuando se indica. Síntesis en `docs/03-relevamiento-inicial.md`. |
| SRC-P-006 | `referencias/usb-prototipo/`, copia de USB `D:` | Copiado y verificado 2026-12-07 | Firmware prototipo y demás contenido de la USB; 161 archivos, hashes SHA-256 coincidentes | No definitivo ni aprobado; HiveMQ/Firebase provisionales. Local excluido de Git, sin revisar secretos/licencias; no analizar como fase actual. |
| SRC-P-007 | [`doc.md`](../../../doc.md), guion narrativo de arquitectura | Recibido; sin versión ni fecha explícita | Recorrido por capas y pilares, y lista de tecnologías para presentación | **No es especificación aprobada.** Presenta como seleccionadas tecnologías todavía propuestas (por ejemplo TimescaleDB o el stack web) y debe contrastarse con decisiones y contratos vigentes. |

## Fuentes externas y estado de investigación

| Tema | Fuente primaria requerida | Afirmaciones que debe respaldar | Estado y evidencia |
|---|---|---|---|
| TimescaleDB | Tiger Data: ediciones/licencia, hypertables, agregados, retención, constraints, backup y releases | Encaje técnico, TSL/Apache 2, datos tardíos, idempotencia y operación | Investigado 2026-12-07; ver [evaluación TimescaleDB](../investigacion/timescaledb.md). Apache 2 condicionado a benchmark; Community/TSL quedó aceptada por DEC-027 |
| PostgreSQL | Documentación oficial JSON, particionamiento y vistas materializadas | Línea base y alternativa a TimescaleDB | Investigado 2026-12-07 para esta comparación; backup documentado también en [MQTT/Mosquitto](../investigacion/mqtt-mosquitto-controles.md) |
| Meteorología satelital y recurso solar | Open-Meteo, NOAA GOES-19/ABI, NASA POWER y Global Solar Atlas/Banco Mundial | Variables, rol, resolución, frecuencia, latencia, licencia y límites | Investigación primaria completada 2026-12-07; ver [fuentes solares y validación](../investigacion/fuentes-solares-y-validacion.md). Provisional/final, reprocesamiento y selección de proveedor siguen pendientes |
| Motor fotovoltaico | Documentación oficial de pvlib y PVWatts | Ecuaciones, unidades, entradas, supuestos y límites | Investigación primaria completada 2026-12-07 en [fuentes solares y validación](../investigacion/fuentes-solares-y-validacion.md); modelo, parámetros y validación local pendientes |
| Validación solar/FV | Sandia PVPMC, IEC 61724-1:2021 y referencias locales | QC, métricas, integración de energía, incertidumbre y comparación instrumental | Protocolo propuesto documentado 2026-12-07 en [fuentes solares y validación](../investigacion/fuentes-solares-y-validacion.md); no ejecutado ni validado en campus. Sensores, ventanas y umbrales pendientes |
| Balance *off-grid* | Datasheets del equipo y literatura técnica trazable | Signos, flujos, eficiencia, estados MPPT/BMS y energía almacenada | **Pendiente**; la investigación solar no aporta evidencia de topología o equipos de campo |
| Modbus/RS-485 | Mapas del fabricante y especificación aplicable | Direcciones, tipos, endianness, escalas, contadores y lectura segura | **Pendiente**; sin mapas del fabricante ni evidencia de campo completada |
| Indicadores y degradación | Documentación RdTools y referencias aplicables | Requisitos de datos, incertidumbre, rendimiento y fronteras de PR | RdTools investigado 2026-12-07 en [fuentes solares y validación](../investigacion/fuentes-solares-y-validacion.md); definiciones de indicadores, frontera PR e historial de campo siguen **pendientes** |
| MQTT y Mosquitto | OASIS MQTT 5.0 y documentación Mosquitto 2.x/PostgreSQL | QoS, sesiones, retained/LWT, seguridad, persistencia, colas, backup y controles | Investigación primaria completada 2026-12-07; ver [MQTT/Mosquitto y controles](../investigacion/mqtt-mosquitto-controles.md). Contratos, configuración, migración y garantías de extremo a extremo no aprobados |
| Repositorio, agentes y contratos | GitHub, OWASP/NIST, JSON Schema/OpenAPI y OPA; Gentle AI y herramientas seleccionadas | Fronteras de autoridad, protección de ramas, secretos, despliegue, dependencias, inyección, pruebas y compatibilidad | Investigación primaria de las fuentes citadas completada 2026-12-07; ver [mecanismos de control](../investigacion/mecanismos-de-control.md). Investigación Gentle AI, selección/configuración de herramientas y T4 siguen **pendientes** |

## Fuentes externas de skills

Consultadas el 2026-12-07 para la selección descrita en `skills/README.md`:

| Fuente | Evidencia | Licencia | Uso previsto |
|---|---|---|---|
| [obra/superpowers](https://github.com/obra/superpowers) | 15 skills de metodología; catálogo y `SKILL.md` revisados | MIT | Subconjunto complementario a ODD, no la colección completa |
| [anthropics/skills](https://github.com/anthropics/skills) | Skills documentales y técnicas; README y estructura revisados | Apache 2.0 en gran parte; verificar cada carpeta | PDF ahora; otras al aparecer su artifact |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Skill de calidad de interfaz con comandos de crítica y auditoría | Apache 2.0 | Solo etapa de UI, diferida |
| [agentskills.io/specification](https://agentskills.io/specification) | Formato `SKILL.md`, frontmatter y divulgación progresiva | Especificación abierta | Formato de skills propias |
| Colecciones de PostgreSQL, Django, ESP32 y FV | Repositorios comunitarios identificados; calidad y licencia heterogéneas | Sin verificar caso por caso | Solo evaluación cuando el stack correspondiente exista |

Ninguna de estas fuentes acredita que las skills estén instaladas, aprobadas o sean controles de seguridad.

## Formato obligatorio para nuevas entradas

Cada fuente debe registrar:

- URL o ubicación local y título exacto.
- Autor u organización.
- Versión o fecha de publicación, si existe.
- Fecha de consulta.
- Página, sección o fragmento relevante.
- Afirmación que respalda y alcance de esa evidencia.
- Contradicciones, supuestos y preguntas abiertas.

No se acepta una búsqueda web ni un resumen de otro agente como sustituto de la fuente primaria.
