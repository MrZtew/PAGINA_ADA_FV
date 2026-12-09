# Análisis acotado del prototipo USB (firmware y exportación Firebase)

> **Estado: observación de prototipo (entrada no confiable); no es una especificación aprobada ni reemplaza datasheets oficiales.** Analiza archivos locales copiados en `referencias/usb-prototipo/` (excluidos de Git) y la exportación JSON local de prueba. **No se reproducen credenciales, URLs, SSIDs ni IPs.**

## 1. Propósito y alcance

Extraer evidencia técnica verificable del prototipo para alimentar los frentes **P1 (Física y datos)** sin elevar el código heredado a contrato ni inventar parámetros físicos:

- variantes de firmware ESP32 y mapa de registros Modbus del inversor **SRNE HF2430U80-H**;
- mención y diagnóstico previo de un segundo modelo (**MUST PV30-3024 LVHM**);
- origen exacto de los aliases `snake_case`, campos derivados, tiempo, secuencia e intervalos observados en Firebase;
- comprobación aritmética sobre los **426** registros históricos de `BANCO_1` en la exportación local.

## 2. Variantes de firmware encontradas

En `referencias/usb-prototipo/INVERSOR SRNE/` coexisten tres líneas de firmware para ESP32:

| Variante | Archivo principal | Destino y cadencia declarada | Reloj y secuencia | Estado frente a Firebase observado |
|---|---|---|---|---|
| Arduino USB Serial (anterior) | `03_PRUEBAS_ANTERIORES/arduino_esp32c3/esp32c3_srne_modbus.ino` | USB Serial 115200 hacia PC; lee 25 registros SRNE. | `millis()` (`ms`); sin `seq` ni `boot_id`. | Origen histórico de los nombres CamelCase (`SOC`, `Vbat`, `Ibat`…). |
| MicroPython variante A | `01_FIRMWARE_ESP32_C3_C5_MICROPYTHON/main.py` | MQTT/TLS + Firebase (`/vivo`, `/historial`). | `ntptime` (`ts` epoch ms, o `0` si año `< 2023`) + `uptime_ms` + `seq` en RAM (se reinicia a `0` al reboot, sin `boot_id`). | `firebase_rtdb.py` genera los aliases `snake_case`, `bat_out_w`, `ac_out_w` y `timestamp: {".sv": "timestamp"}`. |
| MicroPython variante B (`programa sebas`) | `01_FIRMWARE_ESP32_C3_C5_MICROPYTHON/programa sebas/main.py` | Firebase (`/vivo` 5 s, `/historial` 5 min, `/estado` 15 s) + MQTT (`/data` 5 s, `/status` 15 s con retained y LWT). | Firebase: `{".sv": "timestamp"}` (reloj de Google); MQTT: `time.ticks_ms()` (`ms`), sin reloj de pared, sin `seq`, sin `boot_id`. | Coincide con `fw="ada-fv-c5/1.2"` y campos de `/estado` observados en Firebase (`status.py`). |

Además, `04_PRUEBA_MQTT_ESP32/test_mqtt_1s_esp32.py` prueba envío MQTT simulado a **1 s** sin bus RS485, y `03_PRUEBAS_ANTERIORES/pc_python/HISTORIAL_TRABAJO.txt` documenta un intento de lectura USB con un inversor **MUST PV30-3024 LVHM** (bloques candidatos `15201–15220` / `25201–25240`) que terminó en silencio total (`0` respuestas).

## 3. Diccionario y mapa de registros observados (SRNE)

En `srne_modbus.py` (variante A) y `programa sebas/inverter.py` (variante B) las lecturas se basan en bloques Modbus RTU (9600 8N1, función `0x03`, referencia declarada en cabecera a *SRNE Solar MODBUS Protocol V2.08*, **sin adjuntar el PDF del fabricante**):

| Bloque | Rango observado | Variables mapeadas | Diferencias entre variantes A y B |
|---|---|---|---|
| P01 DC | `0x0100`–`0x0111` | `SOC` (`0x0100`, ×1), `Vbat` (`0x0101`, ×0.1), `Ibat` (`0x0102`, ×0.1, S16), `Tbat` (`0x0103`, ×0.1, S16), `PV1_V/I/P` (`0x0107`–`0x0109`), `PV_P` (`0x010A`), `Carga` (`0x010B`), `Chg_P` (`0x010E`), `PV2_V/I/P` (`0x010F`–`0x0111`) | **Variante B (`inverter.py`) no lee `0x010F`–`0x0111` (`PV2_*`)** porque lee solo 15 registros (`0x0100..0x010E`). Eso explica por qué `PV2_V` carecía de alias `pv2_v` en `firebase_rtdb.py` y en Firebase. |
| P02 AC / Inversor / Temp | `0x0210`–`0x0223` | `Estado` (`0x0210`), `Grid_V/I/Hz` (`0x0213`–`0x0215`), `Inv_V/I/Hz` (`0x0216`–`0x0218`), `Load_I/PF/P/VA/Pct` (`0x0219`–`0x021F`), `T_DCDC/DCAC/Trafo/Amb` (`0x0220`–`0x0223`, ×0.1, S16) | **Variante B no mapea `0x021F` (`Load_Pct`)**; variante A y `firebase_rtdb.py` sí lo incluyen. |
| P09 Energía hoy | `0xF02F`–`0xF030` | `PV_hoy` (`0xF02F`, ×0.1), `Load_hoy` (`0xF030`, ×0.1) | Ambas leen `0xF02F`–`0xF030`. |

### Tablas de enums declaradas en el código prototipo (sin datasheet adjunto)

- `Estado` (`0x0210`): `0` Power-on delay, `1` Standby, `2` Initialization, `3` Soft start, `4` AC power operation, `5` Inverter operation, `6` Inverter to AC power, `7` AC power to inverter, `8` Battery activation, `9` Manual shutdown, `10` Fault.
- `Carga` (`0x010B`): `0` Charge off, `1` Quick charge, `2` Constant voltage charge, `4` Float charge, `6` Li battery activate, `8` Full.

> **Límite normativo:** estas tablas explican el origen de los códigos en el prototipo, pero **no sustituyen la verificación contra el manual oficial del fabricante (R-04)**.

### Origen de aliases y derivados

En `firebase_rtdb.py` (`firebase_data`), la función toma los nombres CamelCase de `srne_modbus.py` y añade en el mismo JSON los aliases `snake_case` más dos campos calculados (`bat_out_w = round(abs(Vbat * Ibat), 2)` y `ac_out_w = Load_P`) antes de enviar a Firebase. En `programa sebas/inverter.py`, `bat_out_w` también se calcula como `round(abs(bat_v * bat_a), 2)`.

## 4. Comprobación sobre la exportación JSON local (426 registros históricos)

Inspección de solo lectura sobre `05_DATOS/prueba---srne-1-default-rtdb-export.json` (`BANCO_1`, rango UTC `2026-11-18T01:05:26Z` a `2026-11-19T20:49:50Z`):

| Aspecto P1 | Hallazgo medido en los 426 registros | Implicación para contratos y física |
|---|---|---|
| **Cadencia y huecos** | 424 intervalos `< 600 s` con mínimo `273,56 s`, mediana `300,35 s`, máximo `375,49 s`; 1 hueco `>= 600 s` de `29.673,2 s` (~8,24 h). | Confirma cadencia ~5 min en `/historial`, no garantizada y con cortes largos sin recuperación local. |
| **Reinicio de `PV_hoy`** | Bajó de `1,1` a `0` entre `2026-11-18 11:28:37Z` y `11:33:38Z`, y de `5,1` a `0` entre `2026-11-19 11:29:05Z` y `11:34:06Z` (~**06:30 UTC-5**). | El contador diario **no** reinicia a medianoche UTC ni a medianoche `America/Bogota` en esa captura. Refuerza `FB-024` y `R-10`: no inventar fecha diaria sin conocer el reloj del inversor. |
| **Discrepancia `PV_P` vs `PV1_P`** | `PV_P != PV1_P` en **127 de 426** registros. Ejemplo observado: `PV1_V=119,9`, `PV1_I=0,1`, `PV1_P=11`, mientras `PV_P=0` y `Chg_P=11`. En otro registro `PV1_P=None` con `Chg_P=549`. | `0x010A` (`PV_P`) no puede asumirse como suma total FV sin validar el mapa oficial SRNE V2.08. |
| **Signo de `Ibat`** | `102` registros con `Ibat < 0`, `1` con `0`, `323` con `Ibat > 0`. Con `Ibat < 0` (ej. `-14,6 A`, `26,2 V`), `Chg_P=549 W` y `Load_P=173 W`; con `Ibat > 0` (ej. `+15,3 A`, `26,3 V`), `Chg_P=0 W` y `Load_P=387 W`. | Coherente con la nota del código (`+descarga / -carga`), pero sigue pendiente de confirmación en datasheet y medición de pinza en campo (`FB-018`, `R-03`). |
| **Ceros y enums constantes** | `Tbat == 0` en **426/426**; `Grid_V == 0` en **426/426**; `Load_PF == 0` en **426/426**; `PV2_V == 0` donde existe; `Estado` solo `{None, 5}`; `Carga` solo `{None, 1}`. | Confirma que `Tbat=0` y `Load_PF=0` no deben tratarse como mediciones físicas válidas sin verificación de sensor y firmware (`FB-025`, `FB-027`). |

## 5. Brechas abiertas que este prototipo no cierra

1. **Multi-equipo:** el prototipo solo cubre **SRNE HF2430U80-H** (y falló sin respuesta en **MUST PV30-3024 LVHM**); faltan modelos, cantidades por banco y datasheets oficiales (`Q-003`, `Q-006`).
2. **Tiempo objetivo sin Firebase:** falta decidir reloj oficial del ESP32 (`NTP` en LAN universitaria / `RTC` / `received_at` del servidor) y zona horaria oficial (`Q-004`).
3. **Idempotencia y corte:** ninguna variante actual emite `(device_id, boot_id, sequence)` persistente ni tiene buffer/SD ante desconexiones (`Q-007`, `OPEN-009`).
4. **Topología eléctrica:** falta confirmar si todos los bancos son 100 % *off-grid* y validar polaridad/eficiencia para balance energético (`INV-06`).
5. **Seguridad del material de referencia:** los archivos de la USB contienen credenciales de prueba y endpoints embebidos; permanece prohibido versionarlos o compartirlos sin sanitización (`GUARDRAILS.md`, `referencias/README.md`).
