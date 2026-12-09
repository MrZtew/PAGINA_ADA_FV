# Informe de verificación documental (T6 / T13)

> **Actualización 2026-12-08:** DEC-009 adoptó TimescaleDB y DEC-027 aceptó su licencia TSL. DEC-010 fijó el muestreo de 5 s. DEC-028 decidió Django/DRF. Las afirmaciones de este informe describen la fecha de su auditoría y no deben leerse como estado actual de esas decisiones.

> **Fecha:** 2026-12-07. **Alcance:** base documental completa tras contratos (T3) y agentes/guardrails (T4).
> **Veredicto:** el **handoff documental está listo para que otros agentes comiencen a construir por unidades**. Esto no aprueba implementar todo el sistema: las decisiones abiertas de la sección 5 siguen bloqueando los artefactos que dependen de ellas.
> **No demuestra:** funcionamiento del sistema, exactitud física, validación experimental, seguridad de Firebase ni que los guardrails estén habilitados.

## 1. Método

1. Chequeo determinista de enlaces locales en todos los Markdown del proyecto, excluyendo el contenido USB no revisado.
2. Alcanzabilidad de todos los documentos desde `README.md` mediante enlaces Markdown.
3. Consistencia de registros de IDs: DEC, OPEN, Q, INV, M, RNF y ADR.
4. Revisión dirigida de contradicciones normativas y marcadores pendientes.
5. Contraste de estados clave entre mapa, dominio, flujos, módulos, RNF, fichas funcionales, contratos, ADRs y guardrails.
6. Verificación independiente delegada: **no disponible** por cuota del modelo. No se reintentó ni se sustituyó por una afirmación de independencia.

## 2. Resultados finales

| Comprobación | Resultado |
|---|---|
| Archivos Markdown del proyecto | **53** |
| Enlaces locales | **217**, cero rotos |
| Documentos alcanzables desde `README.md` | **53 de 53** |
| DEC definidos/usados | 8 / 8 |
| OPEN definidos/usados | 10 / 10 |
| Q definidos/usados | 18 / 18 |
| INV definidos/usados | 12 / 12 |
| Módulos M definidos/usados | 9 / 9 |
| RNF definidos/usados | 31 / 31 |
| ADR definidos/usados | 6 / 6 |
| Contratos propuestos | 5 |
| Guardrails especificados | 10 |
| Skills catalogadas | 8 (ninguna escrita todavía) |
| Fichas funcionales | 6 |
| IDs usados sin definición | **0** |
| Marcadores `TODO/TBD/FIXME/XXX` | **0** |

La primera pasada de T6 detectó que `docs/README.md` no era alcanzable desde el README raíz. Se corrigió. La segunda detectó que `doc.md` no estaba registrado. Ahora es `SRC-P-007` y está enlazado con la advertencia de que es narrativa, no especificación. Un chequeo previo marcó falsos positivos por confundir la palabra castellana «todo» con `TODO`. Se corrigió solo el verificador.

## 3. Qué está listo para construir

- Arquitectura segmentada en cuatro capas y cuatro pilares, con estados separados.
- Modelo conceptual e invariantes INV-01–INV-12.
- Flujos provisional y objetivo, fallos, recuperación y 12 escenarios de aceptación.
- Límites modulares M-01–M-09.
- Catálogo de 31 requisitos no funcionales con verificación medible.
- Seis ADRs con estado explícito.
- Cinco contratos propuestos: semántica base, telemetría, MQTT, disponibilidad y API de lectura.
- Seis fichas funcionales.
- `AGENTS.md`, `GUARDRAILS.md` y catálogo de skills.
- Registro de fuentes primarias y evaluaciones de TimescaleDB, solar/FV y MQTT/Mosquitto.

Un agente puede leer, proponer, escribir contratos derivados o preparar unidades acotadas. Sin autorización de la tarea, no puede implementar el sistema completo ni aprobar sus propios cambios.

## 4. Guardrails: especificados, no habilitados

`GUARDRAILS.md` define la matriz, pero **la mayoría de los controles no existe todavía**. No hay CI, broker Mosquitto ni PostgreSQL desplegados. El repositorio GitHub privado existe (`DEC-030`), pero sus protecciones pendientes. La ruta remota hacia dispositivos no existe por arquitectura (DEC-008).

Por tanto:

- No se declara que las ramas estén protegidas.
- No se declara que CI bloquee merges.
- No se declara que el broker aplique ACL/TLS.
- No se declara que la base aplique roles.
- No se declara que Firebase esté protegido; su lectura anónima sigue siendo un hallazgo.

Un control solo se considera habilitado con configuración efectiva, caso permitido, caso denegado, evidencia independiente y comportamiento de fallo observados.

## 5. Decisiones abiertas que no impiden comenzar, pero sí bloquean artefactos dependientes

| Decisión | Artefactos bloqueados | Estado |
|---|---|---|
| Diccionario de firmware, unidades, signos y enums | Contrato canónico final, perfiles y esquema físico | Pendiente de evidencia |
| Clave de idempotencia (`message_id`, secuencia, `boot_id`) | Restricciones de unicidad y replay | Propuesta, sin clave final |
| Muestreo/transmisión fija o adaptativa | Contrato de adquisición, capacidad y pruebas | Abierta |
| TimescaleDB | Esquema físico y extensiones | **Resuelta**: adoptado por DEC-009, TSL aceptada por DEC-027; restan capacidad y esquema |
| Retención, RTO/RPO, SLO y capacidad | Operación, backup y dimensionamiento | Abiertos |
| Contrato de la integración institucional | Sincronización y seguridad externa | Dirección aprobada; detalle abierto |
| Reglas y clasificación de Firebase | Acceso público y retención provisional | Hallazgo abierto |
| Servidor universitario | Despliegue | Abierto (`Q-015`); licencia y visibilidad del repositorio resueltas (`DEC-025`, `DEC-030`) |
| Responsables de aprobación por especialidad | Excepciones y cierre de decisiones | **Resuelto** por `DEC-026` |

## 6. Límites de este veredicto

- La revisión nativa de cambios no está disponible en el momento de esta auditoría: `ada_fv` no era todavía un worktree Git.
- No hubo verificador independiente por cuota. El informe se apoya en chequeos deterministas propios y revisión dirigida.
- Los contratos y guardrails son propuestas. Su aprobación y habilitación requieren responsables humanos.
- La evidencia de campo es parcial y el firmware prototipo no fue analizado entonces.
- `referencias/usb-prototipo/` sigue excluido de Git y pendiente de revisión de secretos, licencias y material publicable.

## 7. Cuándo repetir esta verificación

Repetí esta verificación antes de declarar una capacidad «implementada objetivo». También después de aprobar contratos o decisiones, después de habilitar guardrails, tras cambios en el flujo HiveMQ/Firebase y cuando exista un worktree Git que permita la revisión nativa.
