# Revisión del autor (no independiente)

> **Actualización 2026-12-08:** DEC-009 adoptó TimescaleDB después de esta revisión. La tabla conserva el estado del momento en que se emitió y no debe leerse como decisión vigente sobre TimescaleDB.

> **Estado: revisión no independiente, solicitada explícitamente por el responsable («hazlo tú»).** No satisface la independencia exigida por el [contrato 05](../contratos/05-revision-integral.md) ni reemplaza T18. La última revisión independiente disponible emitió **no apto** antes de las últimas correcciones.

## Por qué no es independiente

El mismo agente que escribió la base y aplicó las correcciones realizó esta revisión. Puede reproducir sus propios sesgos. Se ejecutó porque el usuario lo pidió, no porque el contrato lo permita como sustituto.

## Alcance y método

- 57 archivos Markdown de `docs/`, excluyendo `referencias/usb-prototipo/`, más `README.md`, `AGENTS.md`, `GUARDRAILS.md` y `skills/README.md`.
- Chequeo determinista de enlaces, IDs y secciones citadas.
- Contraste manual de frases normativas y de los estados clave.
- No se consultaron los 68 enlaces externos ni se evaluó evidencia operativa.

## Veredicto por criterio

| Criterio | Veredicto | Evidencia |
|---|---|---|
| **C1 · Coherencia normativa** | **cumple** | PostgreSQL/Mosquitto decididos y no implementados; HiveMQ placeholder; TimescaleDB abierto en esa fecha; DEC-008 sin ruta remota; LAN cableada distinta de irradiancia satelital; SoC no es energía; sin garantías E2E. |
| **C2 · Trazabilidad** | **cumple** | DEC 8, OPEN 10, Q 22, INV 12, M 9, RNF 31, ADR 6, SEC 23: sin IDs inexistentes ni duplicados. SEC-001 es meta y se exceptuó explícitamente. |
| **C3 · Cumplimiento contractual** | **cumple con observaciones** | 10 celdas ✔ comprobadas mecánicamente contra secciones existentes y las correcciones G-1/G-2/G-5/G-7 contrastadas en texto. La completitud semántica de cada ✔ no puede probarse solo con un script. G-3, G-4 y G-6 siguen abiertos en esa fecha. |
| **C4 · Cobertura de amenazas** | **cumple** | 12 fronteras TB, 20 amenazas TM y 23 SEC: cada TB tiene al menos una TM y cada TM declara SEC; SEC-001 es requisito meta. |
| **C5 · Consistencia entre contratos** | **cumple** | Identidades opacas, UTC, ventanas semiabiertas, unidades obligatorias, ausencia, calidad, procedencia y versionado se conservan de 00 a 04. |
| **C6 · Ausencia de sobreafirmaciones** | **cumple** | Búsqueda de afirmaciones positivas sobre Mosquitto implementado, TimescaleDB aprobado, exactamente-una-vez y `online=true` como frescura: cero coincidencias. |
| **C7 · Enlaces e IDs** | **cumple** | 57 archivos, 253 enlaces locales, cero rotos; registros sin IDs inexistentes. |

## Hallazgos de esta revisión

| ID | Severidad | Evidencia | Resolución |
|---|---|---|---|
| AUTO-001 | Baja | SEC-001 no tenía amenaza asociada en la tabla TM. | Resuelto: SEC-001 se declaró requisito meta en `01-modelo-amenazas.md` §6; no es un control de amenaza. |

No se encontraron hallazgos bloqueantes en esta revisión del autor.

## Límites

- No es evidencia independiente.
- No demuestra enforcement, configuración ni operación de ningún control.
- No cierra G-3 (digest), G-4 (contrato institucional) ni G-6 (integridad de aplicación).
- No resuelve las decisiones humanas: Firebase, WiFi/AP, integridad, límites, autorización, respaldos y aprobadores.
- El último veredicto independiente sigue siendo **no apto**; las causas conocidas se corrigieron, pero su cierre no fue re-revisado de forma independiente.

## Recomendación

Mantené **T18 bloqueada** hasta disponer de un verificador independiente, o aceptá explícitamente el riesgo del cierre no independiente. Esta revisión del autor puede usarse como preparación, nunca como aprobación.
