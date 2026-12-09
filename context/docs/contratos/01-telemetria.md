# Contrato de telemetría y eventos

> **Estado: línea base normativa aprobada por DEC-024 (2026-12-08); no implementado.** Consume la [semántica base](00-semantica-base.md) y las invariantes del [modelo conceptual](../dominio/modelo-conceptual.md). Los nombres de campos son conceptuales: el esquema JSON definitivo (`DEC-018`) y los perfiles oficiales (`DEC-019`) permanecen abiertos.

## 1. Alcance

Define el significado de mensajes de:

- **Telemetría:** observaciones o ventanas de medición.
- **Heartbeat:** señal de comunicación sin medición nueva.
- **Estado del productor:** información de salud declarada por el dispositivo.
- **Evento:** ocurrencia relevante con identidad propia.

NO define topics, QoS, ACL ni transporte: eso corresponde a [MQTT/Mosquitto](02-mqtt.md). NO define consultas de lectura: [API](04-api-lectura.md). NO define umbrales de disponibilidad: [disponibilidad](03-disponibilidad.md).

## 2. Sobre común

| Concepto | Obligatoriedad propuesta | Regla |
|---|---|---|
| `contract_version` | DEBE | `MAYOR.MENOR`; el consumidor no adivina versiones desconocidas. |
| `message_type` | DEBE | `telemetry`, `heartbeat`, `producer_status` o `event` (valores conceptuales pendientes de aprobación). |
| `bank_ref` | DEBE en mensajes asociados a un banco | ID opaco; no sustituye la identidad del dispositivo. |
| `device_ref` | DEBE | Referencia a la identidad del productor; la autenticación del transporte se valida aparte. |
| `message_id` | DEBERÍA cuando el productor lo garantice | Candidato de idempotencia; **no existe clave final** hasta revisar firmware. |
| `boot_id` | DEBERÍA si el firmware lo expone | Delimita reinicios; una secuencia repetida en otro arranque no colisiona. |
| `sequence` | DEBERÍA si el firmware lo expone | Único solo dentro del contexto de dispositivo y arranque definido. |
| `observed_start_at` / `observed_end_at` | DEBE para ventanas | UTC; `[inicio, fin)`. |
| `observed_at` | DEBE para instantes | UTC; no se renueva con heartbeat o reenvío. |
| `sent_at` | PUEDE | Emisión del productor si se conoce. |
| `received_at` | Lo agrega la ingesta | Nunca reemplaza el tiempo de observación. |
| `profile_version`, `config_version`, `schema_version` | DEBE cuando apliquen | Permiten explicar unidad, perfil y transformación. |
| `payload_bytes` | DEBERÍA | Ayuda a límites y operación; no es una medición física. |
| `extensions` | PUEDE | Datos del fabricante con namespace; no se descartan en silencio. |

Un `message_id` o tupla `(device_ref, boot_id, sequence)` repetido con contenido distinto (`payload_sha256` diferente) es **conflicto** y va a cuarentena; no se sobrescribe. Para autenticidad e integridad v1 (`DEC-022`, `G-6`), la ingesta exige transporte autenticado (`02 §4`), calcula `payload_sha256` al recibir y rechaza replay/colisiones por `boot_id` + `sequence` (`DEC-014`); la firma/HMAC por payload queda diferida como mejora futura con riesgo residual asumido en caso de dispositivo o broker comprometido.

## 3. Telemetría

### 3.1 Ventana y agregados

Cada ventana DEBE declarar:

- inicio y fin UTC semiabiertos;
- cantidad de muestras recibidas y cobertura válida;
- método de agregación e integración por magnitud;
- huecos o intervalos faltantes;
- perfil, configuración y versión de algoritmo aplicables;
- si es instantánea, media, máximo, mínimo, integral u otro.

La energía se obtiene por integración explícita o de un contador declarado. **NO se deriva de un único valor de potencia como si fuera energía.** Potencia y energía nunca comparten unidad.

### 3.2 Medición

| Concepto | Regla |
|---|---|
| `variable_code` | Proviene de un perfil versionado; no se inventa por el nombre del sufijo Firebase. |
| `value` | Tipo declarado; cero es un valor permitido. |
| `unit` | Obligatoria; sin unidad implícita. |
| `boundary` | DC, AC, almacenamiento u otra frontera declarada por perfil. |
| `direction` | Signo/dirección solo si el perfil la define. |
| `quality` | Método, validez, consolidación, naturaleza y representación según la semántica base. |
| `raw_ref` | Linaje al original en cuarentena o, si fue descartado, a su hash/origen y versiones (DEC-011). |

`SoC` conserva su unidad declarada y **NO se convierte en energía disponible** sin un modelo validado. Un ratio como porcentaje o fracción requiere decisión del equipo.

### 3.3 Energía y contadores

Los contadores acumulativos DEBEN declarar unidad, escala, overflow, reinicio y semántica de arranque. Un reinicio o `boot_id` nuevo no se resta como si la serie fuera continua. Reenvíos y datos tardíos no duplican energía.

## 4. Heartbeat

Un heartbeat:

- DEBE conservar la referencia a la **última observación**, sin actualizar su `observed_at`;
- DEBE declarar su propio `sent_at`/`received_at` cuando se conozcan;
- NO DEBE fabricar una medición;
- NO prueba sensor sano, bus Modbus operativo, base persistida ni disponibilidad pública;
- puede coexistir con adquisición degradada.

Retained, LWT o heartbeat son señales auxiliares para evaluar comunicación, no la verdad del estado físico.

## 5. Estado del productor

PUEDE informar: uptime, causa de reinicio, estado de red, RSSI, memoria libre, contadores de éxito/fallo por rama y versión de firmware. Cada campo tiene semántica propia; un `online=true` NO implica telemetría fresca. Cero y valores por defecto son ambiguos hasta que el firmware los defina.

Los campos de red (IP, MAC, SSID, identificadores de AP y RSSI) y la ubicación exacta de los bancos son internos: NO DEBEN aparecer en proyecciones públicas ni en la API de lectura sin aprobación explícita por campo y audiencia (SEC-012).

## 6. Eventos

Un evento DEBE tener identidad estable, tipo versionado, tiempo de ocurrencia, severidad declarada, evidencia y procedencia. Puede originarse en campo o derivarse de datos.

- Evento no es alerta: la alerta es una interpretación con regla versionada y ciclo de atención humano.
- Una alerta NO ejecuta acciones: no existe ruta remota de comandos (DEC-008).
- Los eventos que puedan perderse son datos del núcleo aunque su visualización se defina después.
- Todo intento denegado de publicación o suscripción y toda intervención física autorizada DEBE registrarse como evento de operación/seguridad con identidad del actor, banco o dispositivo, alcance, instante y resultado, sin secretos ni credenciales. El registro de mantenimiento físico es un registro humano que el evento referencia; no se reconstruye desde telemetría.

## 7. Validación y errores

| Nivel | Resultado posible |
|---|---|
| Sintaxis | `rechazado` por estructura, tipo, tamaño o versión desconocida. |
| Semántica | `cuarentena` por perfil, unidad, signo, tiempo o combinación inválida. |
| Plausibilidad física | Marca de calidad; no borra evidencia ni se convierte en certeza. |

Motivos mínimos: versión no soportada, perfil desconocido, identidad incoherente, unidad ausente, timestamp inválido, ventana inconsistente, conflicto de idempotencia, límite excedido y no autorizado.

Ningún ack del broker ni estado de admisión implica commit o recuperación.

## 8. Compatibilidad

- Campos opcionales nuevos: versión menor.
- Campo obligatorio nuevo, eliminación, renombre, cambio de unidad, signo o significado: versión mayor, coexistencia y migración.
- Consumidores DEBEN tolerar campos opcionales desconocidos y NO DEBEN reinterpretar los conocidos.
- El payload original se conserva en el alcance permitido para auditoría y replay.

## 9. Ejemplos sintéticos

No representan mediciones reales del campus.

```json
{
  "contract_version": "0.1",
  "message_type": "heartbeat",
  "bank_ref": "<bank_id>",
  "device_ref": "<device_id>",
  "boot_id": "<boot_id-candidato>",
  "sequence": 42,
  "sent_at": "2026-01-01T00:05:00Z",
  "received_at": "2026-01-01T00:05:02Z",
  "last_observation_ref": "<referencia-opaca>",
  "producer_health": {"online_hint": true}
}
```

```json
{
  "contract_version": "0.1",
  "message_type": "telemetry",
  "bank_ref": "<bank_id>",
  "device_ref": "<device_id>",
  "observed_start_at": "2026-01-01T00:00:00Z",
  "observed_end_at": "2026-01-01T00:01:00Z",
  "received_at": "2026-01-01T00:01:05Z",
  "profile_version": "<perfil>",
  "config_version": "<config>",
  "aggregation": {"method": "<metodo>", "sample_count": 12, "coverage": 0.8},
  "measurements": [
    {"variable_code": "<variable>", "value": 0, "unit": "<unidad>", "boundary": "<frontera>", "direction": "<perfil>", "quality": {"method": "measured", "validity": "valid", "consolidation": "provisional"}}
  ]
}
```

Inválidos: heartbeat que renueva la medición; ventana con `fin <= inicio`; potencia con unidad de energía; `Ibat` con signo supuesto; SoC convertido a Wh; `sequence` repetida en otro `boot_id` tratada como duplicado global.

## 10. No decisiones

Nombres finales del JSON (`DEC-018`); diccionario oficial y enums (`DEC-019`); formato exacto de `boot_id`/`sequence` (`Q-007`); topics y detalles de broker (`02`); umbrales de frescura (`Q-014`); histogramas, eventos y respaldos (`Q-011`); edición TSL de TimescaleDB (`DEC-009`/`DEC-027`, aceptada); topología eléctrica. *(Muestreo de 5 s, envío fijo v1, SD diferida y retención base 90 días/multianual ya están decididos por `DEC-010`, `DEC-015` y `DEC-016`.)*

## 11. Verificación futura

Fixtures válidos e inválidos, pruebas de ventana, cero frente a ausencia, heartbeats, reinicios, duplicados/conflictos, versiones desconocidas, replay sin reescritura temporal, y ausencia de conversiones SoC→energía o potencia→energía no declaradas.
