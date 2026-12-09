# ADR-004 — Ingesta idempotente y replay

**Estado: Aprobado en dirección arquitectónica mediante DEC-020 (2026-12-08); no implementado.** La dirección `boot_id` + `sequence` queda fijada por `DEC-014`. El formato exacto de clave final, las pruebas de firmware y la implementación que evite dobles efectos permanecen pendientes. No garantiza por sí solo ausencia de pérdida, orden global o entrega exactamente una vez.

## Contexto

Reconexiones, `/vivo`/`/historial`, reintentos, backfill y replay pueden repetir mensajes o alterar su orden de llegada. QoS 2 actúa en un tramo MQTT y no crea atomicidad con PostgreSQL. El firmware definitivo, las secuencias, los reinicios y los identificadores estables aún no tienen evidencia suficiente.

## Decisión

Diseñar ingesta y cada efecto posterior como operaciones idempotentes. Registrar recepciones, conservar crudo según política, deduplicar antes de efectos canónicos/derivados y tratar una misma clave con contenido distinto como conflicto/cuarentena. Replay conserva tiempos originales, usa las mismas reglas de identidad, deduplica y genera ejecución/linaje versionados con reconciliación de ventanas.

Evaluar como candidatos un identificador estable del productor, secuencia de dispositivo y `boot_id`, junto con su alcance y comportamiento ante reenvío, reinicio, corrupción, cambio de firmware y reaprovisionamiento. **Por DEC-014 (2026-12-08), los ESP32 se reprogramarán en campo (`DEC-008`) para emitir `boot_id` + `sequence` con reloj NTP LAN y zona `America/Bogota` (UTC-5) para contadores diarios.** El formato exacto y el manejo de reinicios siguen pendientes del contrato `01-telemetria` y de una prueba de firmware. El ack de aplicación, si se propone, solo se emite después del efecto durable que declare.

## Alternativas

- **Confiar en QoS 2, packet ID o `DUP`:** no identifica globalmente el evento ni evita dobles efectos posteriores.
- **Usar timestamp o valor medido como clave:** puede colisionar, repetirse o carecer de reloj fiable.
- **Última escritura gana:** puede sobrescribir una observación físicamente más reciente con una llegada tardía y oculta conflictos.
- **Reprocesar sin deduplicar:** duplica energía, conteos, proyecciones o entregas externas.

## Consecuencias

- Se requieren almacenamiento de deduplicación, política de conflictos, checkpoints y pruebas de reintento/replay.
- La clave puede condicionar índices y particionamiento; TimescaleDB (adoptado por `DEC-009`, TSL aceptada por `DEC-027`) exige incluir columnas de particionamiento en claves únicas y no resuelve por sí solo la idempotencia semántica.
- Datos tardíos pueden reconciliar agregados provisionales sin reescribir la observación histórica.
- Toda cola de recuperación necesita límites, prioridad, antigüedad, descarte explícito y control de recuperación simultánea.
- Replay no recrea datos nunca capturados ni prueba orden físico real.

## Evidencia

[Modelo conceptual e INV-04/INV-05/INV-09/INV-10](../../dominio/modelo-conceptual.md), [flujos de fallo y aceptación](../../arquitectura/07-flujos-del-nucleo.md) y [límites de MQTT/Mosquitto](../../investigacion/mqtt-mosquitto-controles.md). La evidencia disponible justifica la propuesta, no una clave definitiva.

## Preguntas abiertas

Q-007: formato exacto de `boot_id`/`sequence`/`message_id` y solapamiento (dirección DEC-014 definida). Q-004/Q-005 y OPEN-005: comportamiento si NTP falla y procedencia. Q-009/Q-013 y OPEN-009: tarjeta SD diferida en v1 por DEC-015; durabilidad y recuperación futura. Q-011/OPEN-003: retención DEC-016 (90 días 5 s, multianual agregados, 30 días cuarentena) y respaldos.
