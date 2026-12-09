# Del placeholder Firebase a PostgreSQL

> **Estado: análisis y migración propuesta; no ejecutada.** Firebase es la persistencia provisional observada. PostgreSQL está decidido (DEC-001) pero no implementado. **TimescaleDB fue adoptado por DEC-009**, con edición Community/TSL aceptada (DEC-027). No se escribió en Firebase ni se movió ningún dato.

## 1. Qué era el placeholder

Firebase Realtime Database es una base clave-valor jerárquica donde cada ruta es una clave y su valor es un objeto JSON. En este proyecto se usó como almacenamiento temporal mientras se definía el destino PostgreSQL.

La consola adjunta requiere una sesión de Firebase; el análisis se hizo sobre el endpoint público de la base, con consultas acotadas y sin exportación completa.

### Árbol observado

```text
/
├── estado/BANCO_1      → último objeto de salud del dispositivo
├── vivo/BANCO_1        → último objeto de telemetría
└── historial/BANCO_1/{pushId} → serie histórica append-only
```

`BANCO_1` es el único banco visible en la consulta superficial. No se prueba que no existan otros en otro momento.

### Semántica de cada rama

| Ruta | Qué representa | Escritura aparente | Límite observado |
|---|---|---|---|
| `/vivo/{banco}` | Última instantánea completa del equipo. | Sobrescritura por cada publicación. | Sin push ID; sin secuencia; se pierde la versión anterior. |
| `/historial/{banco}/{pushId}` | Registros completos anexados con clave ordenable. | Nueva clave por registro. | Cadencia observada ~301 s; duplicación de campos con `/vivo`. |
| `/estado/{banco}` | Salud declarada del dispositivo y contadores de comunicación. | Actualización independiente. | En la inspección quedó ~19,8 días más atrás que `/vivo`, aunque `online=true`. |

## 2. Comportamiento observado

- **Formato:** objetos planos con claves en CamelCase y un segundo juego de aliases en snake_case.
- **Tiempo:** `timestamp` de 13 dígitos, compatible con epoch Unix en milisegundos. La fuente de reloj no está documentada.
- **Cadencia histórica:** entre registros consecutivos inspeccionados, deltas de ~299–303 s (media cercana a 301 s). No es una garantía de frecuencia.
- **Rango observado:** del 2026-11-18T01:05:26Z al 2026-12-08T19:50:35Z para el histórico inspeccionado.
- **Relación vivo/histórico:** `/vivo` estaba 163 s después del último histórico inspeccionado; se escribe más seguido o de forma independiente.
- **Identidad:** solo `banco_id`; no se observó un ID de dispositivo, instalación o sensor.
- **Versión:** `fw = "ada-fv-c5/1.2"` en `estado`; no hay versión de esquema de datos.
- **Calidad:** no hay flags por medición, secuencia, tiempo de recepción del servidor ni origen de calibración.
- **Acceso:** lectura anónima habilitada. Los datos ya leídos públicamente deben tratarse como expuestos.

## 3. Hallazgos de calidad del dato

> El inventario accionable, con IDs, severidad y reglas de admisión, está en el [registro de problemas de Firebase](registro-problemas-firebase.md). Esta sección resume el comportamiento observado; el registro es el que debe consultar el constructor.

| Hallazgo | Evidencia observada | Consecuencia |
|---|---|---|
| Aliases duplicados e incompletos | `Inv_I`/`inv_a`, `SOC`/`bat_soc`; `PV2_V` sin `pv2_v` | No hay un nombre canónico; un consumidor puede elegir mal o perder campos. |
| Factor de potencia inconsistente | `Load_P=387 W`, `Load_VA=431 VA`, `Load_PF=0` | `Load_PF` no es confiable; no usarlo sin validación. |
| Potencia de batería es magnitud | `bat_out_w ≈ abs(Vbat × Ibat)` en ambos extremos de la muestra | «Out» no indica dirección; el signo de `Ibat` no alcanza para atribuir carga/descarga. |
| Signo de corriente ambiguo | `Ibat=+15,3 A` con SOC 40 y carga AC alta; `Ibat=-0,1 A` con SOC 100 | No inferir polaridad sin datasheet/firmware. |
| Cero ambiguo | `Tbat=0.0` con SOC 100 % y temperaturas ambiente de 47–54 °C | Puede ser sensor ausente, no medido o valor real; no es `0 °C` probado. |
| Ceros de red | `Grid_V/I/Hz = 0` en todas las muestras | Compatible con operación off-grid, pero no prueba ausencia de sensor o de conexión. |
| Enums sin diccionario | `Estado=5`, `Carga=0/1`, `Chg_P=0` | No se conoce su significado; no mapear a estados inventados. |
| Contadores diarios | `PV_hoy` y `Load_hoy` cambian entre días | Se reinician según una zona horaria desconocida. |
| Estado no periódico | `estado.timestamp` muy anterior a `vivo.timestamp` | `online=true` no implica salud ni frescura actual. |
| Duplicación vivo/histórico | Mismos campos y casi el mismo instante | Requiere deduplicación por tiempo y clave de origen. |

Estos valores provienen de una ventana acotada y pueden cambiar. No constituyen un diagnóstico de los equipos.

## 4. Modelo objetivo propuesto

Principios:

1. **Crudo acotado:** el payload original se conserva solo durante validación o cuarentena; después se descarta conservando ruta, hash, tiempos y versiones (DEC-011). El descarte es irreversible. El crudo de largo plazo, si existe, pertenece a la base institucional y se consulta por API (DEC-012); este análisis no lo duplica ni presupone acceso.
2. **Canónico explícito:** solo se normaliza lo que tiene unidad, signo y perfil conocidos.
3. **Lo desconocido no se inventa:** queda en cuarentena con su motivo, nunca como cero o enum adivinado.
4. **Última instantánea es una vista:** no una fila sobrescrita que borre historia.
5. **Un banco puede tener varios dispositivos y equipos a lo largo del tiempo.**
6. **Tiempo de observación, recepción y persistencia son distintos.**

### 4.1 Tablas conceptuales

| Tabla | Propósito | Claves y campos esenciales |
|---|---|---|
| `bank` | Instalación lógica. | `bank_id` opaco, nombre, sitio opcional, zona horaria declarada o desconocida. |
| `device` | ESP32 u otro nodo físico. | `device_id` opaco, hardware, firmware, estado de identidad. |
| `device_assignment` | Vigencia dispositivo–banco. | `device_id`, `bank_id`, `valid_from`, `valid_to`. |
| `equipment` | Inversor, controlador, batería, sensores. | `equipment_id`, `bank_id`, tipo, fabricante, modelo, serie, vigencia. |
| `equipment_profile` | Declaración por fabricante/modelo/revisión. | `profile_id`, versión, mapa de variables, unidades, signos, enums. |
| `raw_message` | Evidencia recibida, retenida solo en cuarentena o validación (DEC-011). | `raw_id`, `source_system`, `source_path`, `source_key`, `payload_jsonb`, `payload_sha256`, `received_at`, `schema_version`. |
| `variable_mapping` | Traducción por perfil. | `profile_id`, `source_field`, `variable_code`, `unit`, `scale`, `sign_rule`, `status`. |
| `observation` | Medición canónica. | `observation_id`, `raw_id`, `bank_id`, `device_id`, `variable_code`, `observed_at`, `value_num`, `unit`, dimensiones de calidad. |
| `measurement_window` | Agregado con cobertura. | `window_id`, banco/dispositivo, inicio/fin, método, muestras, cobertura, versión de configuración. |
| `device_status` | Último estado de salud por rama. | `device_id`, `observed_at`, `received_at`, `online_hint`, `uptime_s`, `reset_cause`, `rssi`, `free_mem`, `fw`, `raw_id`. |
| `event` | Ocurrencia de dominio o seguridad. | `event_id`, banco/dispositivo, `occurred_at`, tipo, severidad, evidencia, `raw_id`. |
| `alert` | Interpretación con regla versionada. | `alert_id`, `event_id`, `rule_version`, estado de atención. |
| `counter_daily` | Contadores diarios heredados. | Banco, variable, fecha **solo si la zona horaria se conoce**, valor, unidad, `as_of`, `raw_id`. |
| `institutional_mapping` | Correspondencia externa. | ID interno, ID externo, versión, vigencia, dirección. |

Un campo de IP privada observado en `estado` pertenece, si se conserva, a datos internos de operación: **nunca** a una vista o API pública. Su valor no se reproduce en esta documentación.

Ejemplos tabulares de una muestra real (ancho, canónico por métrica y diccionario de columnas): [ejemplos/](ejemplos/README.md).

### 4.2 Mapeo Firebase → objetivo

| Origen | Destino conceptual | Regla |
|---|---|---|
| `/historial/{banco}/{pushId}` | `raw_message(source_path, source_key=pushId)` | Clave de origen única; no es identidad global de evento. |
| `/vivo/{banco}` | `raw_message` + vista `latest_snapshot` | Clave compuesta por ruta, timestamp y hash; no sobrescribir la historia. |
| `/estado/{banco}` | `device_status` + `raw_message` | La antigüedad se conserva; no marcar salud por `online`. |
| `timestamp` | `observed_at` candidato | UTC desde epoch ms; calidad `clock_source_unknown`. |
| `banco_id` | `bank.bank_id` mediante mapeo | Opaque; no derivar formato. |
| `fw` | `device.firmware_version` | No crea un `device_id` que no existe. |
| `Ibat`, `Vbat`, `SOC`, `PV*`, `Inv*`, `Load*`, `T*` | `variable_mapping` → `observation` | Solo con unidad y signo documentados; si no, crudo/cuarentena. |
| Aliases snake_case | `variable_mapping` con estado `alias` | Un nombre preferido por variable; nunca ambos como mediciones distintas. |
| `Estado`, `Carga`, `Chg_P` | `enum_mapping` no resuelto | No asignar significado sin firmware. |
| `PV_hoy`, `Load_hoy` | `counter_daily` | Zona de reinicio desconocida → no inventar fecha. |
| `bat_out_w`, `ac_out_w`, `pv_w` | Campos derivados documentados | Pueden recalcularse; no duplicar como mediciones independientes. |

## 5. PostgreSQL

### 5.1 Diseño mínimo

- `timestamptz` en UTC para todos los tiempos.
- `numeric` para valores y contadores; la precisión se decide con los datos.
- `jsonb` para el crudo **temporal de cuarentena**, junto con `payload_sha256`; si se retiene el original exacto, guardar el texto aparte porque `jsonb` no lo preserva byte a byte. Los valores validados viven en `observation`.
- Restricciones: `observed_at NOT NULL` para observaciones, `window_end > window_start`, `unit NOT NULL` para canónicos.
- Unicidad de crudo: `(source_system, source_path, source_key, payload_sha256)` o una clave equivalente aprobada.
- Unicidad de observación: `(raw_id, variable_code)` más reglas de ventana.
- Índice de consulta: `(bank_id, observed_at DESC)` y los necesarios por variable.
- Claves foráneas dentro del módulo de datos; entre módulos, IDs y contratos.
- Vistas públicas que excluyan IPs, MAC, SSID, ubicación exacta y credenciales.

No se crea todavía ningún archivo de migración ejecutable.

### 5.2 Particionamiento

Solo si el volumen o la retención lo justifican. PostgreSQL advierte que el particionamiento suele rendir en tablas muy grandes y depende del workload. Con el volumen conocido, una tabla convencional es la línea base y debe medirse antes de particionar.

## 6. Variante TimescaleDB (adoptada; edición condicionada)

> TimescaleDB fue adoptado por DEC-009 para retención y análisis multianual con muestreo de 5 s. Community/TSL es la edición técnicamente adecuada por sus agregados, retención y compresión, aceptada por el responsable (DEC-027); Apache 2 o PostgreSQL simple quedan como alternativa.

Si se aprobara una hypertable:

- `observation` se particiona por `observed_at`; cada restricción única debe incluir esa columna.
- Agregados continuos horarios/diarios requieren política de refresco y backfill para datos tardíos.
- La retención elimina chunks completos: debe conservar los agregados de largo plazo antes de borrar el crudo o expirar la cuarentena.
- Community Edition se rige por TSL; Apache 2 Edition no incluye todas esas funciones. La licencia TSL está aceptada (DEC-027).
- TimescaleDB no resuelve ingesta MQTT, calidad, deduplicación semántica, migración ni alta disponibilidad.

La comparación y el experimento condicional están en [Evaluación de TimescaleDB](../investigacion/timescaledb.md).

## 7. Estrategia de migración propuesta

```text
Firebase (lectura)
   ↓ exportación acotada + crudo con hash
raw_message
   ↓ mapeo versionado
observation / device_status / event  (cuarentena si falta semántica)
   ↓ reconciliación
vistas latest + agregados
```

### Fases

1. **Inventario:** rutas, bancos, rango temporal, conteos y campos por tipo. Sin escritura.
2. **Snapshot acotado:** conservar temporalmente el original y su hash con el instante de captura. No confundir con tiempo de observación.
3. **Mapeo en seco:** transformar sin persistir canónicos; listar unidades/estados irresolubles.
4. **Backfill idempotente:** cargar el original, derivar y descartar el crudo tras cobertura completa; repetir produce el mismo resultado.
5. **Sombra:** durante N días, comparar la ruta nueva contra Firebase por conteos, ventanas, duplicados y últimos valores.
6. **Corte:** redirigir el consumidor que hoy escribe Firebase hacia PostgreSQL/Mosquitto; Firebase queda de solo lectura.
7. **Rollback:** conservar la ruta anterior y un punto de retorno probado.
8. **Retiro:** archivar según política; no borrar evidencia antes de validar.

### Dónde hacer el cambio

- **Opción A, sin intervención de campo:** un puente/consumidor en servidor lee el broker actual o Firebase y escribe en Mosquitto/PostgreSQL. No requiere reflashear ESP32.
- **Opción B, con intervención de campo:** cambiar el firmware para publicar directamente al destino. Exige desplazamiento físico (DEC-008) y no debe elegirse sin necesidad.

La opción A permitiría migrar la persistencia sin tocar dispositivos, pero depende de identificar el consumidor actual (Q-002). No se ha decidido.

### Reconciliación mínima

- Conteos por banco, día y ruta.
- Hashes de payload: duplicados exactos e imágenes distintas.
- Mínimo/máximo de `timestamp` por banco y ventana.
- Campos nulos, desconocidos y enums sin mapear.
- Comparación de `/vivo` contra la última observación.
- Ausencia de efectos duplicados tras reintentos.

## 8. Lo que Firebase no aporta y debe añadirse

- Identidad de dispositivo e instalación.
- Versión de esquema y de perfil.
- Secuencia/`boot_id`.
- Tiempo del servidor y calidad del reloj.
- Flags de validez por medición.
- Deduplicación explícita.
- Autorización por campo y audiencia.
- Frontera de comandos (ya cubierta por DEC-008).

## 9. Decisiones pendientes

1. Formato definitivo de `bank_id` y `device_id`.
2. Clave de idempotencia canónica.
3. Unidades, signos y enums de cada perfil.
4. Fuente de reloj y tratamiento de deriva.
5. Zona horaria de contadores diarios.
6. Retención de cuarentena, agregados y metadatos de procedencia.
7. Capacidad de TimescaleDB para 5 s multianual.
8. Ruta de corte: puente en servidor (A) o firmware (B).
9. Contrato y dirección con la base institucional.
10. Reglas de acceso Firebase y clasificación de datos.

## 10. Fuentes

- [Firebase actual](../investigacion/firebase-actual.md): inspección acotada previa.
- [Modelo conceptual](../dominio/modelo-conceptual.md): identidades, tiempo y calidad.
- [Flujos del núcleo](../arquitectura/07-flujos-del-nucleo.md): camino provisional y objetivo.
- [TimescaleDB](../investigacion/timescaledb.md): licencia, funciones y límites.
- [MQTT/Mosquitto](../investigacion/mqtt-mosquitto-controles.md): entrega, sesiones y recuperación.
- [Registro de decisiones](../decisiones/registro-decisiones.md) y [preguntas abiertas](../preguntas-abiertas.md).
