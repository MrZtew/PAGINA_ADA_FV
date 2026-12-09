# Evaluación de TimescaleDB

> **Estado: investigación con fuentes primarias; recomendación original no aprobada.** Consulta: 2026-12-07 UTC. No se instaló software ni se ejecutaron benchmarks.
>
> **Actualización 2026-12-08:** el equipo decidió adoptar TimescaleDB por DEC-009, con edición Community/TSL aceptada (DEC-027), y fijó muestreo de 5 s (DEC-010). El análisis previo se conserva como evidencia; la adopción es una decisión humana posterior, no una conclusión de este documento.

## Respuesta corta

La evaluación original concluyó **no adoptar TimescaleDB por defecto**. PostgreSQL ya está aprobado y el volumen propuesto no demostraba necesidad de una extensión. Esa conclusión quedó como evidencia histórica: `DEC-009` adoptó la extensión después.

Estado actual:

- **TimescaleDB Community (TSL)** es la edición adoptada. La TSL está aceptada por el responsable (`DEC-027`).
- **TimescaleDB Apache 2** queda como alternativa si se mide que sus funciones bastan.
- **PostgreSQL simple** se mantiene como línea base de comparación y de diseño.

Esta es una evaluación arquitectónica, no asesoría legal.

## Contexto de carga conocido

La propuesta del PDF para ocho bancos implica:

| Periodo | Filas agregadas por minuto |
|---|---:|
| Día | 11.520 |
| 90 días | 1.036.800 |
| Año | 4.204.800 |

A 200 bytes por fila, 90 días serían aproximadamente 207 MB antes de índices y sobrecarga. El tamaño real por fila, los índices, WAL y los agregados no están medidos.

Este volumen no prueba que PostgreSQL simple vaya a sobrar ni que TimescaleDB sea necesario. La decisión depende también de forma de tabla, consultas, retención, datos tardíos, recursos del servidor y objetivos de recuperación.

## Qué es y qué versión se investigó

TimescaleDB es una extensión de PostgreSQL, actualmente documentada bajo Tiger Data. El repositorio oficial mostraba la versión **2.32.2**, publicada el 2026-12-01. La matriz consultada asociaba TimescaleDB 2.32.x con PostgreSQL 16, 17 y 18.

Estas referencias describen el estado en la fecha de consulta. Si se adopta, deberá fijarse y probarse una combinación exacta de PostgreSQL, extensión e imagen; no se está seleccionando una versión ahora.

## Licencias: la primera barrera de decisión

| Edición | Licencia y costo declarado | Funciones relevantes según matriz actual | Encaje preliminar |
|---|---|---|---|
| Apache 2 Edition | Apache-2.0; self-hosted y gratuita | Hypertables/chunks; no incluye varias funciones Community | Compatible en principio con open source; verificar artefacto y funciones necesarias |
| Community Edition | Timescale License; gratuita si se autogestiona | Hypercore, agregados continuos y políticas automáticas de retención, entre otras | TSL aceptada (DEC-027); no asumir cumplimiento OSI |

La documentación oficial indica que `timescaledb.license=timescale` habilita Community y es el valor por defecto; `apache` limita a funciones Apache 2. Por tanto, una imagen Docker predeterminada no debe interpretarse como despliegue Apache-only.

Existe terminología promocional en otra página oficial que llama Community «free and open source». Para esta decisión prevalecen el texto de licencia y la matriz de funciones, no esa etiqueta. La TSL contiene condiciones de uso y prohibiciones para determinados servicios de base de datos/SaaS; su aplicabilidad concreta quedó aceptada por el responsable (DEC-027) para el uso self-hosted del proyecto.

## Funciones y encaje técnico

### Hypertables y chunks

Una hypertable presenta una tabla SQL y la divide automáticamente en chunks temporales. Puede ayudar a exclusión de chunks, mantenimiento y retención por rangos.

**Encaje potencial:** telemetría histórica con consultas acotadas por tiempo y eliminación de ventanas completas.

**Límite:** PostgreSQL ya ofrece índices y particionamiento declarativo. La ventaja debe medirse con los datos y consultas del proyecto.

### Agregados continuos

TimescaleDB Community mantiene vistas materializadas con refresco incremental y soporta jerarquías como hora → día → mes.

Puntos críticos para Aulas Sostenibles:

- Las políticas automáticas refrescan una ventana definida por `start_offset` y `end_offset`.
- Un reenvío más antiguo que esa ventana exige ampliar el refresco o ejecutar un backfill explícito.
- Desde 2.13, la agregación en tiempo real está deshabilitada por defecto; lo recién materializado no incluye necesariamente toda la materia prima aún no agregada.
- Deben reconciliarse los agregados con la telemetría después de duplicados, datos tardíos y reprocesamiento.

**Conclusión:** los agregados continuos no eliminan la necesidad de diseñar versionado, ventanas, backfill y verificación.

### Retención

Las políticas eliminan chunks completos cuyo rango califica, no filas en un instante exacto. Si se eliminan chunks antes de refrescar correctamente los agregados, pueden perderse o alterarse valores resumidos.

**Guardrail requerido si se adopta:** una prueba debe demostrar que los agregados horarios, diarios y mensuales de largo plazo sobreviven de forma exacta a la retención de datos finos y a los backfills.

### Hypercore y compresión

Hypercore es la implementación híbrida rowstore/columnstore actual. La matriz la ubica en Community. No se usan las cifras comerciales de compresión como criterio: cualquier ahorro debe medirse con el payload, índices y consultas del proyecto.

### JSONB y configuración

JSONB y las tablas relacionales ya son capacidades de PostgreSQL. TimescaleDB no es necesario para guardar configuración, equipos o payloads semiestructurados.

JSONB no conserva una representación byte a byte del JSON original: normaliza aspectos como espacios, orden de claves y duplicados. Si la auditoría exige el payload exacto, debe conservarse por separado junto con su hash y metadatos.

## Idempotencia: restricción relevante

En una hypertable, cada restricción `UNIQUE` o `PRIMARY KEY` debe incluir todas las columnas de particionamiento, normalmente el tiempo.

Una clave como `(bank_id, metric_id, minute_start)` podría ser compatible con una partición temporal y con `INSERT … ON CONFLICT`. En cambio, un identificador MQTT globalmente único no queda garantizado por una restricción independiente si no incluye el tiempo; haría falta otra estructura o estrategia de deduplicación.

**Implicación:** TimescaleDB no resuelve automáticamente la idempotencia y puede condicionar el diseño de claves. PostgreSQL con particionamiento declarativo plantea una restricción semejante.

## Operación self-hosted y Docker

Si se usa, la Universidad sigue siendo responsable de:

- Volumen persistente, recursos, monitoreo y trabajos en segundo plano.
- Fijación de versiones y actualización de la extensión en cada base.
- Migraciones y compatibilidad PostgreSQL/extensión/imagen.
- Respaldo y recuperación probados.
- Seguridad, red, roles y secretos.

Un volumen Docker no es un backup. La documentación contempla `pg_dump`/`pg_restore`, con procedimientos específicos de restauración y sin `pg_restore -j` paralelo en ese flujo; también documenta opciones físicas como `pg_basebackup`, pgBackRest o Barman.

## Lo que TimescaleDB no resuelve

- Mosquitto, suscripciones MQTT o normalización de payloads.
- Unidades, signos, calidad de sensores o timestamps defectuosos.
- Contratos, aliases, deduplicación semántica o recuperación ESP32.
- Histogramas y sus definiciones de dominio.
- Migración Firebase → PostgreSQL ni backfill funcional.
- Alta disponibilidad o failover automático.
- Validación científica de PR, IAPF, FCSD/FCA o degradación.

## Comparación arquitectónica

| Criterio | PostgreSQL simple | TimescaleDB Apache 2 | TimescaleDB Community |
|---|---|---|---|
| Dependencia adicional | Ninguna | Extensión | Extensión con TSL aceptada (DEC-027) |
| Volumen conocido | Línea base suficiente hasta demostrar lo contrario | No justificado solo por volumen | No justificado solo por volumen |
| Agregados | Tablas resumen o vistas materializadas propias | Diseño propio | Agregados continuos |
| Retención | SQL/particiones y tareas propias | Chunks y diseño propio | Políticas automáticas |
| Datos tardíos | Control explícito | Control explícito | Control explícito y ventanas de refresco |
| Idempotencia | Restricciones/upsert nativos | Claves condicionadas por partición | Igual que Apache |
| Operación | Menor número de piezas | Extensión, upgrades y restauración específica | Igual que Apache, más trabajos/políticas |
| Restricción open source | PostgreSQL License | Apache-2.0 | TSL aceptada por DEC-027; no es OSI |

## Recomendación condicionada

1. **Diseñar contratos y dominio independientes de TimescaleDB.** Ningún payload MQTT, API o métrica debe depender de tipos o funciones de la extensión.
2. **Usar PostgreSQL simple como referencia de diseño y benchmark.** Comenzar con claves naturales, índices y tablas resumen o vistas materializadas si bastan.
3. **No añadir particionamiento por anticipado.** PostgreSQL documenta que sus beneficios suelen aparecer en tablas muy grandes; la medida real depende del workload.
4. **Mantener Apache 2 como alternativa evaluada.** Compararla solo ante evidencia de necesidad.
5. **Aceptar la licencia de Community.** Ya está aceptada (`DEC-027`); la gratuidad no era la que cerraba la decisión.

## Experimento mínimo antes de reconsiderar

Comparar en el mismo hardware y con los mismos límites:

- PostgreSQL con tabla convencional.
- PostgreSQL con partición temporal solo si hay justificación.
- TimescaleDB Apache 2 con hypertable.

Usar al menos 90 días y un año de datos representativos, incluyendo índices, JSON, duplicados y reenvíos. Definir antes de ejecutar:

| Dimensión | Evidencia requerida |
|---|---|
| Ingesta | Throughput, p95/p99, duplicados rechazados y conteos reconciliados |
| Consultas | p95/p99 para hora/día/mes, comparación entre bancos e histogramas |
| Datos tardíos | Freshness y reconciliación exacta después de backfill |
| Recursos | CPU, RAM, IOPS, disco, índices y WAL |
| Retención | Duración y preservación de agregados de largo plazo |
| Recuperación | Backup, restauración limpia, integridad, RTO y RPO medidos |
| Operación | Esfuerzo de actualización de PostgreSQL/extensión |

Se elige la alternativa más simple que cumpla los objetivos predeclarados de corrección, consulta y recuperación. No se elige por una promesa comercial de rendimiento o compresión.

## Preguntas todavía abiertas

- ¿Cuál será la tasa real después de decidir agregación/adaptación?
- ¿Modelo ancho por banco o métricas normalizadas, y qué índices necesita?
- ¿Qué consultas dominarán y qué latencia se considera aceptable?
- ¿Qué recursos y sistema de backup ofrece el servidor universitario?
- ¿Qué RTO/RPO y retención exige el proyecto?

La política de licencias ya está resuelta: proyecto en dominio público (`DEC-025`) y TSL de la base aceptada (`DEC-027`).

## Fuentes primarias

Todas consultadas el 2026-12-07:

1. [Repositorio oficial y README](https://github.com/timescale/timescaledb/blob/main/README.md).
2. [Release 2.32.2](https://github.com/timescale/timescaledb/releases/tag/2.32.2).
3. [Compatibilidad PostgreSQL — plan de actualización](https://www.tigerdata.com/docs/deploy/self-hosted/upgrades/upgrade-pg).
4. [Comparación de ediciones y funciones](https://www.tigerdata.com/docs/get-started/choose-your-path/timescaledb-editions).
5. [LICENSE del repositorio](https://github.com/timescale/timescaledb/blob/main/LICENSE) y [texto TSL](https://github.com/timescale/timescaledb/blob/main/tsl/LICENSE-TIMESCALE).
6. [Configuración `timescaledb.license`](https://www.tigerdata.com/docs/deploy/self-hosted/configuration/timescaledb-config).
7. [Hypertables](https://www.tigerdata.com/docs/learn/hypertables/understand-hypertables).
8. [Hypercore](https://www.tigerdata.com/docs/learn/columnar-storage/understand-hypercore) y [compresión](https://www.tigerdata.com/docs/build/how-to/basic-compression).
9. [Restricciones únicas en hypertables](https://www.tigerdata.com/docs/build/performance-optimization/hypertables-and-unique-indexes).
10. [Agregados continuos](https://www.tigerdata.com/docs/learn/continuous-aggregates) y [refresco](https://www.tigerdata.com/docs/build/continuous-aggregates/refresh-policies).
11. [Retención](https://www.tigerdata.com/docs/learn/data-lifecycle/data-retention/about-data-retention) y [retención con agregados](https://www.tigerdata.com/docs/build/continuous-aggregates/drop-data).
12. [Backup lógico](https://www.tigerdata.com/docs/deploy/self-hosted/backup-and-restore/logical-backup), [backup físico](https://www.tigerdata.com/docs/deploy/self-hosted/backup-and-restore/physical) y [actualización Docker](https://www.tigerdata.com/docs/deploy/self-hosted/upgrades/upgrade-docker).
13. [Replicación y failover](https://www.tigerdata.com/docs/deploy/self-hosted/replication-and-ha/configure-replication).
14. PostgreSQL: [tipos JSON](https://www.postgresql.org/docs/current/datatype-json.html), [particionamiento](https://www.postgresql.org/docs/current/ddl-partitioning.html) y [vistas materializadas](https://www.postgresql.org/docs/current/sql-creatematerializedview.html).
