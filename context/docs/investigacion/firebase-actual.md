# Firebase Realtime Database actual

> **Aclaración del equipo (2026-12-08):** Firebase es un mientras-tanto de la etapa inicial, sobre el que construir; los usuarios del proyecto no tendrán acceso a esa interfaz. La inspección técnica observó lectura anónima del endpoint, por lo que cualquiera con la URL podía leerla: el acceso debe restringirse antes de manejar datos reales. Esta aclaración no borra la exposición observada.
>
> **Estado: observación acotada de una base viva.** Se inspeccionaron un banco, un estado, un valor vivo y dos registros históricos. No es una auditoría completa ni una exportación masiva. Fecha de consulta: 2026-12-07 UTC.

## Seguridad primero

La base permitió lectura anónima sin autenticación. No se intentó escribir ni eludir controles. Aunque sea una base de prueba, debe tratarse como contenido accesible públicamente hasta que el equipo determine lo contrario.

También existe un campo de IP privada en el estado del dispositivo; su valor no se reproduce aquí. Antes de datos reales se requiere decidir reglas de acceso, minimización de campos y tratamiento del endpoint. Este documento no autoriza cambios en Firebase.

## Estructura observada

```text
/
├── estado/BANCO_1
├── vivo/BANCO_1
└── historial/BANCO_1/{pushId}
```

Solo `BANCO_1` fue visible en la consulta superficial. Esto no prueba ausencia de otros bancos en otro momento.

### Estado del dispositivo

Campos observados:

- Identidad/firmware: `banco_id`, `fw`.
- Tiempo y estado: `timestamp`, `online`, `uptime_s`, `reset_cause`.
- Red: `wifi_status`, `rssi`, `ip`.
- Contadores: `live_ok`, `live_fail`, `hist_ok`, `hist_fail`, `modbus_ok`, `modbus_fail`.
- Memoria: `free_mem`.

El firmware observado fue `ada-fv-c5/1.2`. No se encontró un identificador independiente de dispositivo, instalación o sitio.

### Telemetría viva e histórica

Se observaron, entre otros:

- Batería: `Ibat`, `Vbat`, `SOC`, `Tbat` y aliases como `bat_a`, `bat_v`, `bat_soc`.
- FV: `PV1_I/P/V`, `PV2_V`, `PV_P`, `PV_hoy` y aliases parciales.
- Inversor/red/carga: `Inv_Hz/I/V`, `Grid_Hz/I/V`, `Load_I/P/PF/Pct/VA` y aliases.
- Estado: `Carga`, `Estado` y aliases como `charge_state`, `machine_state`.
- Temperatura: `T_Amb/DCAC/DCDC/Trafo` y aliases.
- Metadatos: `timestamp`, `banco_id`.

## Tiempo y frescura observados

Los timestamps de 13 dígitos son compatibles con Unix epoch en milisegundos:

| Registro | Valor | UTC derivado |
|---|---:|---|
| Estado | 1794962201071 | 2026-11-18T00:36:41.071Z |
| Histórico anterior | 1796670127941 | 2026-12-07T19:02:07.941Z |
| Histórico más reciente | 1796670429025 | 2026-12-07T19:07:09.025Z |
| Vivo | 1796670431763 | 2026-12-07T19:07:11.763Z |

- Los dos históricos están separados por **301,084 s**; sugiere una cadencia cercana a cinco minutos, pero dos registros no la demuestran.
- El vivo está **2,738 s** después del último histórico inspeccionado.
- El estado es aproximadamente **19,8 días** más antiguo que el vivo, aunque declara `online=true`.

Por tanto, `online` no puede usarse como prueba de telemetría fresca, Modbus saludable o estado actual. La fuente del reloj y la sincronización siguen desconocidas.

## Calidad y contratos: hallazgos

| Hallazgo | Consecuencia arquitectónica propuesta |
|---|---|
| Coexisten claves tipo `Inv_I` y aliases snake_case como `inv_a` | Definir un modelo canónico y mapeos explícitos; los consumidores no deben escoger aliases por cuenta propia |
| La duplicación es incompleta | Tratar campos como opcionales hasta conocer perfiles de equipo; no exigir alias que no siempre existen |
| `Grid_*`, `Tbat` o `Load_PF` pueden valer cero en contextos ambiguos | Distinguir cero medido, no disponible, no aplicable, desconocido y dato obsoleto |
| No se observaron flags de validez por medición | Incorporar calidad y procedencia en el contrato objetivo |
| No se observó `server_received_at` | Diferenciar tiempo de medición, publicación y recepción |
| No se observó secuencia o versión de esquema | Diseñar deduplicación, compatibilidad y recuperación sin asumirlas ya resueltas |
| `/vivo` e `/historial` se solapan | Definir deduplicación y orden por tiempo de observación, no solo push ID |
| Estado y telemetría tienen tiempos independientes | Calcular frescura por rama y por tipo de dato |
| Enums como `Estado=5` no tienen diccionario | No interpretarlos hasta firmware/documentación |

## Unidades y signos: solo hipótesis

Los sufijos sugieren V, A, Hz, W, VA, °C, porcentaje y kWh diarios, pero deben confirmarse con firmware y datasheets. La polaridad de corriente de batería no está definida. En una muestra, corriente y potencia parecían usar convenciones diferentes; no se debe derivar carga/descarga sin una regla documentada.

El ejemplo parcial aportado por el equipo tampoco demuestra topología ni factor de potencia. Nombres y valores aislados no reemplazan un diagrama eléctrico.

## Evidencia adicional necesaria

1. Diccionario firmware: claves, tipos, unidades, signos, enums, nulos/ceros y campos obligatorios.
2. Tres a cinco históricos consecutivos con producción FV, carga y descarga de batería y variación de consumo.
3. Registro completo correspondiente al ejemplo parcial y sus vecinos inmediatos.
4. Par `estado`/`vivo` sincronizado, con IP y datos sensibles anonimizados.
5. Fuente de timestamps, zona del reinicio diario, cadencia de historial y comportamiento tras reinicio.
6. Flujo actual ESP32 → HiveMQ → consumidores/Firebase, con configuración sanitizada.
7. Reglas de acceso Firebase y clasificación de sensibilidad de los datos.

## Implicación para el núcleo

El JSON actual es una **fuente de entrada heredada**. El contrato objetivo debe ser versionado y explícito, con adaptadores por equipo, mapeo de aliases y conservación de procedencia. No conviene hacer que cada futuro agente «adivine» equivalencias entre claves.
