# Contrato MQTT / Mosquitto

> **Estado: línea base normativa aprobada por DEC-024 (2026-12-08); no implementado.** Mosquitto está decidido como destino (DEC-002) pero no está desplegado. HiveMQ sigue siendo el placeholder. Este documento NO configura infraestructura concreta ni resuelve preguntas abiertas de red (`Q-020`) o servidor (`Q-015`).

## 1. Alcance y límite

Define identidades, temas, tipos, políticas de entrega y acuses entre dispositivos, broker e ingesta. La semántica de datos corresponde al [contrato de telemetría](01-telemetria.md).

**Límite de garantía:** MQTT ofrece garantías por tramo, no una transacción de extremo a extremo. QoS 2 no garantiza efectos únicos en PostgreSQL, ni durabilidad tras un fallo, ni recuperación de datos nunca capturados.

## 2. Roles

| Rol | Permiso propuesto |
|---|---|
| ESP32 / productor de campo | Publicar SOLO su telemetría, estado y heartbeat; no recibe comandos ni configuración remota; cualquier cambio de configuración exige intervención física (DEC-008) o una decisión futura explícita que reabra esta frontera. Cualquier intento de publicación o suscripción fuera de este rol se deniega y se registra sin secretos (SEC-002). |
| Ingesta | Suscribirse a temas de datos; no publicar hacia dispositivos. |
| Servicios de lectura/analítica | Consumir proyecciones; sin acceso de escritura al broker. |
| Administrador | Operar broker/ACL con canal separado, registro y mínimo privilegio. |
| Agente LLM | Sin credenciales de escritura al broker ni ruta a dispositivos. |

**No existen temas de comandos, programación o control remoto.** La intervención de campo es humana, física y presencial (DEC-008).

## 3. Namespace de temas

Propiedad requerida; el esquema exacto está **pendiente**:

- versión explícita en el prefijo;
- banco y dispositivo identificables sin confiar únicamente en el payload;
- separación entre `telemetry`, `event`, `status`/`heartbeat` y otros tipos aprobados;
- ningún segmento `command`, `control`, `write` o `set`;
- no usar wildcards en la publicación;
- compatibilidad con ACL por identidad.

Patrón **aprobado como línea base (`DEC-024`)**, pendiente únicamente de fijar formatos de IDs opacos (`00 §3`):

```text
v1/banks/<bank_id>/devices/<device_id>/<kind>
```

La estructura final debe evitar colisiones de identidad, permitir suscripciones acotadas y no codificar ocho bancos como máximo. `<kind>` separa explícitamente `telemetry`, `event`, `status` y `heartbeat`, sin segmentos `command`, `control`, `write` o `set`.

## 4. Identidad y autorización

- Credencial única por dispositivo y ClientID estable; nunca compartir la misma credencial.
- La identidad autenticada del cliente DEBE coincidir con el banco/dispositivo declarado en el tema.
- ACL por mínimo privilegio y denegación por defecto.
- TLS en despliegue remoto; certificados/secretos con altas, rotación, revocación y auditoría.
- `allow_anonymous=false` como valor deseado en un listener remoto; verificar el modo efectivo.
- El ID dentro del JSON no concede identidad.

## 5. Política de entrega base (`DEC-024`)

Línea base aprobada para `v1` (los valores exactos de expiración y colas se ajustan al perfil de servidor `Q-015`):

| Clase | QoS base | Retained | Expiración / sesión | Razón |
|---|---|---|---|---|
| Telemetría y eventos | QoS 1 + idempotencia de aplicación | **No** para series históricas | Acorde a frescura; sesión de ingesta durable solo si se aprueba | QoS 2 añade coste sin eliminar duplicados extremo a extremo. |
| Heartbeat | QoS 0 o 1 según decisión | No | Corta | Es una señal de vida, no una observación. |
| Estado del dispositivo | QoS 1 | Retained solo si se define su significado y frescura | Message Expiry explícito | Un retained viejo no debe parecer actual. |
| Last Will | QoS 1 | Retained opcional | Will Delay definido | Es una pista de desconexión, no prueba de estado físico. |

- `clean_start`, `session_expiry`, `message_expiry`, `receive_maximum` y límites de cola DEBEN fijarse por clase de mensaje y capacidad aprobada.
- Las colas son finitas: el descarte debe ser explícito, contado y alertado.
- El ack de aplicación, si existe, solo se emite después del efecto durable que su contrato prometa.

## 6. Orden, duplicados y recuperación

- El orden de MQTT está acotado a cliente, tema, QoS y suscripción no compartida; no hay orden global.
- Tras reconexión pueden reaparecer QoS 1/2 no confirmados y duplicados; la aplicación deduplica por clave estable.
- `packet_id` y flag `DUP` no son identidad global de evento.
- Un reinicio del productor requiere `boot_id` + `sequence` (`DEC-014`) para no colisionar secuencias.
- Para autenticidad e integridad v1 (`DEC-022`, `G-6`), la seguridad de aplicación descansa en TLS (`§4`), credencial única por dispositivo, vínculo identidad-tema, `payload_sha256` calculado en ingesta y verificación de `boot_id`/`sequence`; la firma/HMAC por payload queda diferida a fase posterior con riesgo residual registrado.
- Retained y sesiones no son backup. La recuperación se apoya en buffer acotado, idempotencia y reconciliación, no en la promesa de «no pérdida».

## 7. Observabilidad mínima

Alertas sobre: fallos de autenticación/ACL, reconexiones y pérdida de sesión, profundidad y descartes de colas, lag de ingesta, heartbeats obsoletos, rechazos de esquema y fallos de persistencia. `$SYS` es una fuente parcial; un broker vivo no demuestra datos frescos ni commits correctos.

## 8. Seguridad

- Firebase con lectura anónima es un hallazgo abierto; no se reproduce ese acceso como permiso para el broker objetivo.
- No registrar credenciales ni payloads completos.
- Separar proyecciones públicas e internas.
- Un modelo de amenazas y la clasificación de datos son precondiciones de despliegue.
- **Cadena de suministro y artefactos (`DEC-023`, `G-3`, `SEC-021`):** toda imagen de broker/consumidores Docker, dependencia y archivo de configuración/plugin admitido DEBE fijarse por versión exacta y digest `@sha256`, mantener lockfiles verificables y pasar revisión SPDX/licencias antes de admisión o despliegue (ver [10 · Entorno Docker](../arquitectura/10-entorno-docker.md)).

## 9. Migración HiveMQ → Mosquitto

Secuencia propuesta, no aprobada:

1. Inventariar topics, identidades, QoS, retained, LWT, consumidores y datos históricos.
2. Mapear contratos y validar en sombra.
3. Coexistencia controlada o puente validado, con conteos, lag y rechazos comparados.
4. Backfill idempotente del histórico.
5. Corte por etapas con ACL mínimas y rollback ensayado.
6. Re-sembrar retained de forma deliberada; no asumir que sesiones o suscripciones migran.
7. Retirar el placeholder solo con evidencia y criterios de aceptación aprobados.

## 10. No decisiones

Nombres de campos JSON (`DEC-018`); sesiones y expiraciones exactas; autenticación concreta (password file, plugin o dynamic security); modo WiFi/AP (`Q-020`); parámetros TLS del servidor (`Q-015`); límites de cola y tasa (`Q-021`); formato exacto de clave de idempotencia (`Q-007`); ventana de coexistencia y RTO/RPO (`Q-011`).

## 11. Verificación futura

Pruebas de ACL permitida/denegada, publicación de un agente hacia un dispositivo rechazada, duplicados de reconexión absorbidos, retained antiguo marcado como obsoleto, cola llena con descarte contado, LWT que no fabrica salud, restauración de broker y PostgreSQL por separado, y reconciliación durante la migración.
