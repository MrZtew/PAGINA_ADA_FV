# Registro de problemas heredados de Firebase

> **Estado: registro propuesto para el constructor; no corrige datos ni ejecuta migración.** Organiza defectos confirmados, hipótesis, vacíos y malas prácticas observadas en el placeholder. Cada ítem indica la regla que debe impedir su propagación a PostgreSQL y a la ingesta.
>
> **No acredita**: que todos los problemas estén descubiertos, que los datos de Firebase sean representativos de todos los bancos, ni que la corrección de reglas esté implementada.

## 1. Uso y vocabulario

Un agente constructor DEBE leer este registro antes de diseñar esquema, ingesta o backfill. No DEBE interpretar un campo heredado solo por su nombre ni completar un vacío con el valor más conveniente.

| Etiqueta | Significado |
|---|---|
| **Confirmado** | Observado directamente en el payload o en la estructura inspeccionada. |
| **Hipótesis** | Deducido de valores observados; requiere firmware/datasheet. |
| **Pendiente de dato** | Falta un artefacto o una decisión para resolverlo. |
| **Decidido** | Existe una decisión humana registrada para el destino. |
| **Bloqueante** | Impide fijar el modelo canónico o aceptar datos sin riesgo de error silencioso. |
| **Alta** | No impide trabajar, pero produce errores científicos o de trazabilidad si se hereda. |
| **Media** | Complica mantenimiento, consultas o reconciliación. |
| **Baja** | Calidad o documentación, acotado. |

Evidencia principal: [análisis Firebase → PostgreSQL](firebase-a-postgresql.md), [Firebase actual](../investigacion/firebase-actual.md) y las muestras acotadas de `/vivo` y `/historial`. Los valores son ejemplos de una ventana; no son un diagnóstico del banco.

## 2. Resumen ejecutivo

### Bloqueantes del modelo canónico

- Identidad insuficiente: solo `banco_id`, sin dispositivo/instalación.
- Unidades y signos no documentados por campo.
- Enums sin diccionario.
- Cero, ausente, nulo y desconocido mezclados.
- Aliases duplicados e incompletos.
- Reloj de origen desconocido y sin tiempo de servidor.
- Sin secuencia ni `boot_id` para idempotencia.

### Errores silenciosos que debe evitar el constructor

- Convertir `Tbat=0` en `0 °C`.
- Usar `Load_PF=0` como factor de potencia.
- Interpretar `bat_out_w` como dirección de energía.
- Suponer que `Ibat>0` significa carga o descarga.
- Mapear `Estado=5` a un estado inventado.
- Tomar `online=true` como salud o frescura.
- Tomar `Grid_*=0` como sensor ausente o como medición válida.
- Convertir `SOC` directamente a Wh.
- Tomar `/vivo` como fuente de historial.
- Reutilizar `pushId` como ID global de evento.

## 3. Registro

### 3.1 Estructura e identidad

| ID | Problema | Evidencia | Severidad | Estado | Regla que debe aplicar el constructor |
|---|---|---|---|---|---|
| FB-001 | Solo existe `banco_id`; no hay `device_id`, `installation_id` ni serial | `/vivo`, `/historial`, `/estado` | Bloqueante | Confirmado | Modelar banco, dispositivo, equipo e instalación por separado; no fabricar un serial |
| FB-002 | `/vivo` se sobrescribe y pierde versiones anteriores | Ruta única por banco | Alta | Confirmado | Tratar `/vivo` como vista de la última observación, nunca como fuente histórica |
| FB-003 | `/vivo` y `/historial` duplican la misma medición sin clave común | Timestamps cercanos, mismos campos | Alta | Confirmado | Deduplicar por tiempo y clave de origen antes de efectos canónicos |
| FB-004 | `pushId` funciona como clave ordenable de Firebase, no como ID global | Claves `-P8M...` | Alta | Confirmado | Conservarlo como `source_key`; usar una clave de idempotencia propia |
| FB-005 | No hay versión de esquema ni de perfil de datos | Ningún campo de versión | Bloqueante | Confirmado | Versionar contrato, perfil y configuración en cada registro procesado |
| FB-006 | La estructura asume un objeto homogéneo por banco | Un solo formato bajo `BANCO_1` | Alta | Confirmado | Soportar varios perfiles y extensiones por fabricante sin descartar campos |
| FB-007 | No hay asociación histórica banco–dispositivo | Sin fechas de vigencia | Alta | Confirmado | Usar asignaciones con `valid_from`/`valid_to`; un reemplazo no reescribe historia |
| FB-008 | `/estado`, `/vivo` y `/historial` se actualizan en momentos distintos | Estado mucho más antiguo que vivo | Alta | Confirmado | Evaluar frescura por rama y por tipo de dato, no con un timestamp único |

### 3.2 Tiempo

| ID | Problema | Evidencia | Severidad | Estado | Regla que debe aplicar el constructor |
|---|---|---|---|---|---|
| FB-009 | `timestamp` proviene del dispositivo; reloj, RTC/NTP y deriva desconocidos | epoch ms de 13 dígitos | Bloqueante | Pendiente de dato | Conservar el valor, marcar `clock_source_unknown` y no reescribirlo |
| FB-010 | No hay tiempo de recepción del servidor | Ausente | Alta | Confirmado | Registrar `received_at` separado de `observed_at` |
| FB-011 | No hay secuencia ni `boot_id` | Ausente | Bloqueante | Confirmado | No usar la clave final hasta tener evidencia; modelar candidatos y conflictos |
| FB-012 | `PV_hoy` y `Load_hoy` son contadores diarios que se reinician en zona desconocida | Cambian entre días | Media | Confirmado | Guardar `as_of`; no derivar fecha diaria sin zona documentada |
| FB-013 | `estado` obsoleto coexiste con `online=true` | ~19,8 días de diferencia en la inspección | Alta | Confirmado | `online` es solo una pista; no prueba salud ni frescura |
| FB-014 | La cadencia ~301 s del histórico no es una garantía | Deltas 299–303 s | Media | Confirmado | Diseñar para huecos, ráfagas y reenvíos; no asumir periodo fijo |

### 3.3 Esquema y semántica

| ID | Problema | Evidencia | Severidad | Estado | Regla que debe aplicar el constructor |
|---|---|---|---|---|---|
| FB-015 | Cada variable aparece en CamelCase y snake_case | `Inv_I`/`inv_a`, `SOC`/`bat_soc` | Alta | Confirmado | Un nombre canónico por variable y perfil; el alias se mapea, no se duplica |
| FB-016 | La duplicación de aliases es incompleta | `PV2_V` sin `pv2_v` | Media | Confirmado | Tratar campos como opcionales; no exigir aliases que no existen |
| FB-017 | Las unidades son implícitas por sufijo | `_V`, `_A`, `_W`, `_Hz` | Bloqueante | Confirmado | Unidad obligatoria por campo; sin sufijo no se infiere |
| FB-018 | No hay convención de signos documentada | `Ibat` cambia de signo | Bloqueante | Pendiente de dato | Sin signo documentado no se asigna dirección ni se calcula energía neta |
| FB-019 | `Estado`, `Carga`, `Chg_P` son enums sin diccionario | `Estado=5` constante; `Carga=0/1` | Bloqueante | Pendiente de dato | Almacenar el código crudo; mapear solo con firmware/datasheet documentado |
| FB-020 | El cero es ambiguo | `Tbat=0`, `Grid_*=0` | Alta | Confirmado | Distinguir cero, ausencia, nulo, no aplicable y desconocido |
| FB-021 | Campos derivados se mezclan con mediciones | `bat_out_w`, `ac_out_w`, `pv_w` | Media | Hipótesis | Marcarlos como derivados y recalcularlos desde fuentes; no contarlos dos veces |
| FB-022 | Presencia y tipo de campos no están declarados | Enteros y flotantes mezclados (`0`/`0.0`) | Media | Confirmado | Contrato con tipos explícitos y campos obligatorios por perfil |
| FB-023 | No hay mapeo de tipo numérico ni precisión | Valores enteros y decimales | Media | Confirmado | Declarar tipo, escala y precisión; no truncar en silencio |
| FB-024 | No hay zona horaria documentada | Solo epoch ms; contadores diarios | Alta | Pendiente de dato | UTC para instantes; zona solo con fuente explícita |

### 3.4 Calidad y plausibilidad

| ID | Problema | Evidencia | Severidad | Estado | Regla que debe aplicar el constructor |
|---|---|---|---|---|---|
| FB-025 | `Load_PF` no concuerda con potencia y potencia aparente | 387 W / 431 VA con `Load_PF=0` | Alta | Confirmado | No usar el campo como FP; derivarlo solo con definición validada o marcarlo no disponible |
| FB-026 | `bat_out_w` es magnitud, sin dirección | `≈ abs(Vbat × Ibat)` en dos muestras opuestas | Alta | Hipótesis | No usar el nombre como signo; conservar el signo de la fuente si se valida |
| FB-027 | `Tbat=0` con SOC 100 % y ambiente 47–54 °C | Valores simultáneos | Media | Confirmado | Tratar como desconocido hasta validar el sensor; nunca como `0 °C` |
| FB-028 | `Grid_* = 0` en todas las muestras | Operación declarada off-grid | Media | Confirmado | No concluir sensor ausente ni presencia de red; el cero requiere semántica |
| FB-029 | `PV1_V` distinto de cero con `PV_P=0` | Muestras nocturnas | Baja | Hipótesis | Validar coherencia V/I/P por perfil; no descartar ni forzar |
| FB-030 | `SOC=100` coexiste con `Tbat=0` y potencias de batería | Muestra | Media | Confirmado | No convertir SoC a energía; cruzarlo con modelo validado |
| FB-031 | No hay flags de validez por medición | Ausentes | Bloqueante | Confirmado | Añadir calidad y procedencia como dimensiones independientes |

### 3.5 Seguridad y acceso

| ID | Problema | Evidencia | Severidad | Estado | Regla que debe aplicar el constructor |
|---|---|---|---|---|---|
| FB-032 | La base permite lectura anónima | Consulta sin autenticación | Alta | Confirmado | No publicar más datos; clasificar y restringir antes de datos reales |
| FB-033 | Se expone un campo de IP privada en `estado` | Campo observado | Alta | Confirmado | Excluir IP, MAC, SSID y ubicación de proyecciones públicas |
| FB-034 | No hay autorización por campo o audiencia | Estructura plana | Alta | Confirmado | Separar proyecciones públicas e internas; minimizar |
| FB-035 | El endpoint público quedó documentado como fuente | Múltiples documentos | Media | Confirmado | Tratarlo como no confiable; no incrustar credenciales ni rutas internas |
| FB-036 | No hay modelo de amenazas aplicado a la base provisional | Inspección acotada | Alta | Confirmado | Usar el modelo de seguridad y resolver Q-001/OPEN-010 |

### 3.6 Operación y migración

| ID | Problema | Evidencia | Severidad | Estado | Regla que debe aplicar el constructor |
|---|---|---|---|---|---|
| FB-037 | No se identificó quién escribe en Firebase ni quién consume | Arquitectura provisional | Bloqueante | Pendiente de dato | Identificar el flujo antes de cortar; no asumir que el ESP32 escribe directo |
| FB-038 | No hay retención, backup ni propietario definidos | Sin política | Alta | Pendiente de dato | Definir alcance, frecuencia, restauración, RTO/RPO y responsables |
| FB-039 | Una exportación en vivo puede mezclar instantes | Base en operación | Media | Confirmado | Registrar instante de captura por página y reconciliar por rangos |
| FB-040 | JSONB no preserva el JSON byte a byte | Normalización de PostgreSQL | Media | Confirmado | Conservar texto exacto y hash si la auditoría lo exige |
| FB-041 | Puede haber duplicados exactos y variantes del mismo registro | `/vivo` vs `/historial`, reenvíos | Alta | Confirmado | Hash y regla de conflicto; misma clave con contenido distinto no se sobrescribe |
| FB-042 | Un backfill repetido puede duplicar efectos | Sin clave final | Bloqueante | Confirmado | Claves idempotentes y pruebas de repetibilidad |
| FB-043 | No está decidido si el corte es servidor o firmware | Opciones A/B | Alta | Pendiente de dato | Preferir A si evita tocar campo; B exige desplazamiento físico |
| FB-044 | No hay rollback probado | Sin implementación | Alta | Pendiente de dato | Conservar ruta anterior y un punto de retorno verificado |
| FB-045 | «TimescaleDB lo resuelve» es falso | Evaluación previa | Alta | Confirmado | Las reglas de este registro aplican con PostgreSQL simple o con extensión |

## 4. Reglas de admisión obligatorias

- **R-01:** validar antes de descartar: el original se conserva mientras se valida y se descarta solo con cobertura completa (DEC-011). Se conservan hash, origen, recepción, versiones y resultado; los rechazos quedan en cuarentena acotada.
- **R-02:** sin unidad documentada no hay observación canónica.
- **R-03:** sin signo documentado no hay dirección ni energía neta.
- **R-04:** sin diccionario no se interpreta un enum.
- **R-05:** `observed_at` se conserva en reenvío, replay y migración.
- **R-06:** cero, nulo, ausente, no aplicable y desconocido son estados distintos.
- **R-07:** un alias por variable y perfil; no contar el mismo valor dos veces.
- **R-08:** `timestamp`, `packetId` y `DUP` no son clave de idempotencia global.
- **R-09:** `/vivo` es una vista, no la fuente de historia.
- **R-10:** un contador diario sin zona documentada no genera una fecha inventada.
- **R-11:** ninguna proyección pública incluye red, ubicación exacta ni credenciales.
- **R-12:** campos derivados se recalculan; no se duplican como mediciones.
- **R-13:** todo rechazo tiene motivo y conteo; no se descarta en silencio.
- **R-14:** misma clave con contenido distinto es conflicto y va a cuarentena.
- **R-15:** TimescaleDB no cambia R-01 a R-14.

## 5. Pruebas de aceptación

| ID | Prueba | Resultado exigido |
|---|---|---|
| AT-01 | Recuento de mensajes procesados por ruta y día contra Firebase (hash/origen) | Coincide o la diferencia está explicada y fechada |
| AT-02 | Hash por registro y duplicados exactos | Sin efectos dobles |
| AT-03 | Observaciones canónicas sin unidad | Cero |
| AT-04 | Enums mapeados sin fuente | Cero |
| AT-05 | Replay y reenvío | `observed_at` idéntico |
| AT-06 | Heartbeat posterior a una medición | No cambia `observed_at` ni frescura de telemetría |
| AT-07 | Carga de `/vivo` después de `/historial` | No borra ni sobrescribe historia |
| AT-08 | Consulta pública | Sin IP, MAC, SSID ni ubicación exacta |
| AT-09 | `PV_hoy` sin zona horaria | No se inventa una fecha diaria |
| AT-10 | Backfill ejecutado dos veces | Mismos conteos y efectos |
| AT-11 | Rollback | Restaura la ruta anterior y los conteos esperados |
| AT-12 | Variante TimescaleDB, si se aprueba | Misma semántica que PostgreSQL simple |

## 6. Datos todavía necesarios

1. Firmware y diccionario de campos, enums, unidades y signos.
2. Datasheets y mapas de registros por equipo.
3. Configuración sanitizada de HiveMQ y del consumidor que escribe Firebase.
4. Muestras de todas las variantes por tipo de banco, no solo `BANCO_1`.
5. Reglas de acceso y clasificación de datos de Firebase.
6. Zona horaria y fuente de reloj.
7. Política de retención, backup y RTO/RPO.

## 7. Límites de este registro

- Se basa en una inspección acotada y pública, no en una exportación completa.
- Algunos ítems son hipótesis: se marcan como tales.
- No reemplaza las decisiones sobre identidad, unidades, signos, claves, TimescaleDB ni reglas de acceso.
- No autoriza escribir en Firebase ni desplegar PostgreSQL.
