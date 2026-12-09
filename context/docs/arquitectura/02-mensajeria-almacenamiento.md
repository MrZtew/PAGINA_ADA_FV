# 2. Mensajería y almacenamiento: el sistema circulatorio

> **Estado de capa: base común delimitada y destinos parcialmente decididos, con bloqueos abiertos.** Mosquitto y PostgreSQL están aprobados pero no implementados. La capa no está completa ni ofrece garantías de extremo a extremo.

## Propósito y frontera

Transportar observaciones y eventos, validar su contrato, normalizarlos, deduplicarlos, persistirlos y permitir recuperación/reprocesamiento con procedencia. La capa no garantiza por sí sola validez física de las mediciones, disponibilidad permanente ni entrega exactamente una vez.

## Camino provisional y destino

| Aspecto | Camino provisional actual | Arquitectura objetivo |
|---|---|---|
| Origen | ESP32 declarado; firmware prototipo copiado y no analizado. | Perfiles/adaptadores por equipo; diseño final pendiente. |
| Broker | **HiveMQ es el placeholder actual**; configuración y tópicos no inspeccionados. | **Mosquitto decidido y no implementado**; TLS, ACL, QoS, despliegue y migración pendientes. |
| Ingesta | Consumidores entre broker y Firebase todavía no identificados documentalmente. | Contratos, validación, normalización e idempotencia delimitados como responsabilidades; Python es solo una propuesta no aprobada. |
| Persistencia | Firebase Realtime Database **observado en prototipo** mediante consulta acotada. | **PostgreSQL decidido y no implementado**; esquema y migración pendientes. |
| Extensión temporal | No aplica como decisión del prototipo documentado. | **TimescaleDB adoptado por DEC-009**; no implementado; edición TSL aceptada (DEC-027). |
| Seguridad | Lectura anónima de Firebase observada; flujo completo y reglas pendientes. | Modelo de amenazas, identidades, secretos, red y autorización pendientes. |

Evidencia: [Firebase actual](../investigacion/firebase-actual.md), [relevamiento](../03-relevamiento-inicial.md), [decisiones DEC-001/DEC-002](../decisiones/registro-decisiones.md) y [referencia del prototipo](../../../referencias/README.md). No se reproduce ningún endpoint, credencial, IP o secreto.

## Base común, decisiones y propuestas

| Elemento | Estado | Límite |
|---|---|---|
| Sustituir HiveMQ por Mosquitto | **decidido** | No afirma que exista broker objetivo ni aprueba una configuración concreta. |
| Persistir en PostgreSQL | **decidido** | No define modelo, despliegue, retención, respaldo ni migración. |
| Separar transporte, ingesta y persistencia | **delimitado** | Los contratos deben permitir probar cada responsabilidad y conservar procedencia. |
| MQTT, tópicos y esquema de mensajes | Contrato **pendiente** | El guion y el prototipo orientan, pero no constituyen un contrato aprobado. |
| TimescaleDB | **adoptado; edición TSL aceptada** | DEC-009: Community/TSL es la opción adecuada para agregados, retención y compresión con muestreo de 5 s multianual; TSL aceptada por el responsable (DEC-027); Apache 2 o PostgreSQL simple quedan como alternativa. |
| Ingesta en Python | **planificado** como propuesta | No está aprobada por mencionarse en `doc.md`; tampoco lo están framework, backend o librerías asociadas. |
| Django/DRF, Channels, Celery/Redis, Caddy y Docker Compose | **planificado** como propuestas del guion; base de contenedores en [10 · Entorno Docker](10-entorno-docker.md) | El stack de aplicación no está aprobado; Docker en servidor universitario sigue sujeto a `Q-015`, `G-3` y `DEC-009` |

La evaluación y licencias están en [TimescaleDB](../investigacion/timescaledb.md). El equipo adoptó la extensión por DEC-009; las mediciones de capacidad siguen pendientes.

## Porciones construibles y precondiciones

Estas porciones pueden prepararse como diseño o contratos propuestos; implementarlas requiere una autorización posterior.

| Porción | Estado | Precondiciones mínimas |
|---|---|---|
| Contrato versionado de telemetría/eventos | **construible** como propuesta | Diccionario canónico, identidad, tiempos, unidades, calidad, compatibilidad y ejemplos representativos. |
| Contrato MQTT para Mosquitto | **construible** como propuesta | Tópicos, tipos de mensaje, QoS, retención, Last Will, ACL, TLS y comportamiento ante reconexión. |
| Esquema PostgreSQL inicial | **construible** como diseño | Modelo canónico, claves, datos tardíos, consultas, índices, procedencia y estrategia de payload original. |
| Ingesta idempotente y replay | **construible** como especificación | Identificadores/secuencia, claves de idempotencia, orden, reinicios, duplicados, backfill y reconciliación. |
| Migración Firebase → PostgreSQL y HiveMQ → Mosquitto | **pendiente** de diseño aprobado | Inventario del flujo actual, mapeo, coexistencia, corte, verificación, rollback y criterios de aceptación. |
| Despliegue objetivo | **pendiente** | Requisitos del servidor, red, secretos, seguridad, observabilidad, backup y responsables; no autorizado en esta etapa. |

## Bloqueos que impiden cerrar la capa

| Bloqueo | Qué falta delimitar | Referencia |
|---|---|---|
| Contratos | Versionado, identidad, tiempo, unidades, signos, calidad, aliases, eventos, compatibilidad y errores. | Q-002, Q-003, Q-004, Q-006, Q-009 |
| Seguridad | Clasificación, reglas Firebase, autenticación/autorización, TLS, ACL, secretos, minimización y modelo de amenazas. | Q-001, Q-002, DEC-005 |
| Idempotencia | Claves, secuencia, arranque, duplicados `/vivo`/`/historial`, upserts y comportamiento de datos fuera de orden. | Q-007 |
| Replay y recuperación | Buffer, SD, retención de mensajes, orden, backfill, reconciliación, reprocesamiento y recuperación simultánea. | Q-005, Q-009, Q-013 |
| Retención | Política por crudos, agregados, histogramas y eventos; datos tardíos, archivo/eliminación y costo. | Q-011 / OPEN-003 |
| Backup y restauración | Responsables, alcance, frecuencia, cifrado, restauración limpia, integridad, RTO/RPO y pruebas. | Q-011, Q-015 |
| Integración institucional | Dirección de flujo, fuente de verdad, contrato, autenticación, red, errores, gobierno e independencia operativa. | Q-008 / DEC-004 |
| Operación y capacidad | Servidor, volumen real, consultas, latencia, monitoreo, actualizaciones y aprobación por especialidad. | Q-014, Q-015, Q-017 |

Las preguntas completas y su prioridad están en [preguntas abiertas](../preguntas-abiertas.md).

## Límite de garantías

No se afirma «sin pérdida», «exactamente una vez», orden global, frescura, durabilidad ni recuperación de extremo a extremo. Esas propiedades exigen contratos y pruebas que cubran conjuntamente dispositivo, red, broker, ingesta, base, reenvíos y consumidores. Un `pushId`, QoS, heartbeat, volumen Docker o extensión de base de datos no las proporciona por sí solo.

## Controles transversales relevantes

| Pilar | Aplicación mínima |
|---|---|
| Integración | Contratos versionados entre productores, broker, ingesta, PostgreSQL y plataforma institucional. |
| Calidad del servicio | Objetivos por flujo, backpressure, latencia, duplicados, datos tardíos, recuperación y seguridad. |
| Gestión de sistemas | Configuración, despliegue, monitoreo, actualizaciones, secretos, backup y restauración probada. |
| Gobernanza del dato | Procedencia, validación, retención, acceso, trazabilidad de reprocesamiento y reconciliación. |

Ver la matriz común en [pilares transversales](05-pilares-transversales.md).
