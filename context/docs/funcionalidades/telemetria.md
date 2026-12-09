# Telemetría

> **Estado: evidencia de prototipo; función objetivo en planificación.** La consulta acotada de Firebase no demuestra una API, una cadencia general, sincronización ni operación de todos los bancos. Esta ficha no diseña gráficas ni selecciona tecnología.

## Usuario y problema

Personas operadoras, investigadoras y técnicas necesitan responder qué valor se observó en cada banco, cuándo ocurrió, cuándo llegó y con qué calidad. También necesitan consultar historia y salud sin confundirlas, y comparar bancos solo cuando sus variables, unidades, ventanas y perfiles sean compatibles. El problema es evitar que aliases, reenvíos, heartbeats o un flag `online` produzcan interpretaciones falsas.

## Estado actual

La [inspección de Firebase](../investigacion/firebase-actual.md) observó `/estado`, `/vivo` e `/historial` para `BANCO_1`, aliases incompletos, contadores de comunicación/Modbus y timestamps compatibles con Unix ms. El estado inspeccionado declaraba `online=true` pese a ser mucho más antiguo que el dato vivo: **no existe atajo `online=true` ⇒ telemetría fresca o banco saludable**. HiveMQ es el placeholder actual; Mosquitto y PostgreSQL están decididos, pero no implementados.

## Propósito, objetivos iniciales y no objetivos

**Propósito:** ofrecer una base de consulta que distinga tres productos relacionados, no intercambiables:

- **Vivo:** última observación conocida por variable y banco, con su tiempo de observación, recepción, antigüedad y calidad; no promete actualización en tiempo real.
- **Historial:** observaciones instantáneas y agregados por ventana `[inicio, fin)`, con cobertura, orden físico, huecos, duplicados absorbidos y linaje de reprocesamiento.
- **Salud:** evidencia de comunicación, publicación, heartbeat, contadores y adquisición por rama; no la reduce a disponibilidad eléctrica u operacional.

**Objetivos iniciales:** resolver aliases mediante perfiles; conservar crudo y procedencia; calcular frescura por flujo; y permitir comparación entre bancos únicamente con armonización y cobertura declaradas.

**No objetivos iniciales:** inferir unidades/enums/signos, elegir aliases por similitud, garantizar orden global o ausencia de pérdida, fusionar perfiles incompatibles, mostrar un indicador público de disponibilidad, controlar dispositivos o decidir presentación/stack.

## Entradas y procedencia

| Entrada | Procedencia y uso | Cautela |
|---|---|---|
| `/vivo` y `/historial` heredados | Evidencia acotada del prototipo; mapeo futuro a observaciones canónicas. | Pueden solaparse; `pushId` y llegada no definen identidad ni orden físico. |
| `/estado`, contadores y heartbeat | Firmware/dispositivo y metadatos de transporte/ingesta; evidencia de salud y comunicación. | Heartbeat no renueva `observed_at`; `online`, WiFi o broker no prueban sensor, Modbus o persistencia sanos. |
| Perfil fabricante/modelo/revisión y aliases | Datasheets, mapas, firmware y adaptadores versionados. | Alias duplicado o incompleto no se resuelve por nombre ni se descarta como extensión. |
| Identidad, firmware y configuración | Asociaciones con vigencia entre banco, dispositivo y equipos. | `banco_id` no sustituye identificadores independientes; reemplazos no reescriben historia. |
| Tiempos y consulta | `observed_at` de origen, `received_at` de ingesta, procesamiento/persistencia y ventana/zona solicitadas. | Epoch ms no prueba reloj sincronizado; no corregir timestamps implausibles silenciosamente. |
| Calidad y naturaleza | Validez por variable, método medido/estimado, real/simulado, consolidación y linaje. | JSON válido no implica medición físicamente válida. |

## Salidas, unidades, incertidumbre y calidad

| Salida | Contenido mínimo | Unidades, incertidumbre y calidad |
|---|---|---|
| Último valor por variable | Banco/equipo, variable, valor, `observed_at`, `received_at`, edad en el instante de evaluación y procedencia. | Unidad y signo solo si el perfil los valida; precisión/resolución e incertidumbre del instrumento cuando existan. Si no, unidad/incertidumbre **desconocidas**, no supuestas. |
| Serie histórica | Puntos o ventana, inicio/fin, orden, cobertura esperada/recibida/válida, huecos y ejecución de reprocesamiento. | Potencia y energía permanecen distintas; una integral declara método, unidad resultante y tratamiento de huecos. Los promedios no sustituyen cobertura. |
| Salud por rama | Última señal de comunicación, último heartbeat, última observación, contadores con su ventana y calidad de adquisición. | Edad en s o ms con reloj de evaluación; contadores no son tasas sin intervalo. Estado **desconocido** si la evidencia no basta. |
| Comparación entre bancos | Variable y frontera comunes, ventana alineada, valores por banco y diferencia/razón solo si son dimensionalmente válidas. | Misma unidad/escala y calidad comparable; cobertura e incertidumbre por banco. Sin compatibilidad: comparación **no aplicable**, nunca diferencia forzada. |

La frescura de telemetría se deriva conceptualmente de `edad_observación = t_evaluación − observed_at` y de un umbral propio del flujo; la comunicación usa sus propias señales y umbrales. Un dato puede estar comunicado recientemente y seguir siendo una observación vieja. Toda salida distingue medido/estimado, provisional/consolidado, válido/inválido/desconocido y real/simulado.

## Invariantes de dominio utilizadas

- **INV-01/INV-02:** identidades y perfiles heterogéneos conservan historia; ocho bancos no es un límite.
- **INV-03/INV-04/INV-05:** crudo, linaje, instante/ventana y tiempos separados; heartbeat, reenvío y replay no fabrican frescura.
- **INV-06/INV-07/INV-08:** unidades, frontera, signos, valores ausentes y dimensiones de calidad no se colapsan.
- **INV-09/INV-10:** deduplicación y agregación reproducible; reintentos no duplican energía ni conteos.
- **INV-12:** consulta y análisis sin actuación remota.

## Contratos y permisos requeridos

Se requieren propuestas aprobadas de telemetría/esquema, unidades y calidad, perfiles/adaptadores, tiempo e idempotencia, consulta histórica/paginación, disponibilidad/frescura y errores. Deben declarar compatibilidad de versiones, ventanas, zona horaria, límites, datos tardíos y representación de ausencia/no aplicabilidad.

Los permisos deben separar lectura detallada autorizada, agregados destinados a otros públicos y administración de perfiles. Consultar no permite modificar configuración. La exposición anónima observada en Firebase no es un modelo de autorización; IP, red, credenciales y metadatos sensibles se minimizan. Un alcance no autorizado devuelve `forbidden` sin convertirlo en ausencia de datos.

## Comportamiento por estado

| Estado | Comportamiento funcional requerido |
|---|---|
| `normal` | Entrega valores/series/salud con tiempos, unidad conocida o explícitamente desconocida, calidad, cobertura y procedencia; no resume todo como «saludable». |
| `loading` | Indica consulta en curso; puede conservar un resultado anterior identificado con sus tiempos, sin presentarlo como recién observado. |
| `empty` | La ventana o variable no tiene registros aplicables tras una consulta correcta; devuelve ausencia y alcance, no ceros ni serie sintética. |
| `stale` | Conserva y etiqueta el último dato con antigüedad y umbral; heartbeat o `online=true` no lo devuelven a `normal`. |
| `offline` | Declara qué dependencia o rama dejó de estar disponible y desde cuándo según evidencia; no afirma que el banco físico esté apagado. |
| `error` | Informa fallo acotado de consulta, perfil, conversión o almacenamiento; no mezcla puntos válidos y fallidos sin marcarlos ni lo transforma en `empty`. |
| `forbidden` | Niega el alcance sin devolver valores ni metadatos protegidos; no sugiere que el banco o periodo estén vacíos. |

## Fallos y recuperación

- **Duplicados y solape vivo/historial:** registrá las recepciones, deduplicá con la clave aprobada y absorbé las repeticiones antes de agregar. Misma clave con contenido distinto va a conflicto/cuarentena, sin sobrescritura.
- **Datos tardíos o desordenados:** conservá el tiempo original, ordená para cálculo según observación/secuencia y reconciliá las ventanas afectadas con una nueva ejecución de linaje. La última llegada no gana por defecto.
- **Alias/perfil desconocido:** no elijas equivalencias. Mantené el crudo permitido, marcá variable desconocida o cuarentena y recuperá mediante una versión revisada del adaptador.
- **Reloj dudoso:** conservá el timestamp original y la recepción separada. Marcá calidad/cuarentena sin reemplazar por hora del servidor.
- **Corte y reconexión:** recuperá solo lo que los buffers efectivos conservaron, con límites, antigüedad y descartes visibles. Reintentos idempotentes; no prometas retención completa.
- **Consulta o proyección caída:** no detiene adquisición ni persistencia. Al volver, se reconstruye desde datos canónicos sin convertir replay en observación nueva.

## Escenarios de aceptación

1. **Heartbeat sin medición:** dada una observación antigua, cuando llega un heartbeat nuevo, entonces mejora solo la evidencia de comunicación y `observed_at` y frescura de telemetría permanecen inalterados.
2. **`online=true` antiguo:** dado un estado con ese flag y telemetría fuera de umbral, cuando se consulta vivo, entonces el resultado es `stale`, no disponible/saludable por el flag.
3. **Observación reenviada:** dado un dato recibido tarde, cuando se consulta, entonces se muestran por separado observación y recepción, y su edad se calcula desde observación.
4. **Aliases de dos perfiles:** dados aliases equivalentes validados, cuando se normalizan, entonces producen la misma variable canónica conservando clave original y perfil; un alias ambiguo se rechaza/cuarentena.
5. **Comparación compatible:** dados dos bancos con unidad, frontera y ventana compatibles, cuando se comparan, entonces se informan cobertura e incertidumbre de ambos y no se rellenan huecos con cero.
6. **Comparación incompatible:** dados perfiles sin conversión validada, cuando se solicita una diferencia, entonces se declara no aplicable/desconocida y no se calcula.
7. **Duplicado y tardío:** dadas copias por reconexión y una observación antigua tardía, cuando se procesan, entonces no hay doble efecto ni reemplazo silencioso del valor físicamente más reciente.
8. **Ausencia, fallo y permiso:** dadas una ventana sin datos, una dependencia fallida y un alcance no autorizado, cuando se consultan, entonces se distinguen `empty`, `error` y `forbidden`.

## Telemetría y evidencia requeridas

La futura operación debe registrar, sin secretos ni payloads sensibles: latencia observación→recepción y recepción→persistencia, edad por flujo, huecos/cobertura, duplicados absorbidos, conflictos, cuarentenas, datos tardíos, reprocesamientos, errores de perfil/conversión, profundidad/antigüedad/descarte de colas y resultados de consultas. Estas métricas no prueban por sí mismas disponibilidad física.

Para aprobar diseño se necesitan exportaciones sanitizadas representativas, series consecutivas, pares estado/vivo/historial, diccionario de aliases, perfiles y evidencia de firmware sobre reloj, secuencia, reinicios, reenvíos y heartbeat. La evidencia existente es solo el [registro acotado de Firebase](../investigacion/firebase-actual.md).

## Preguntas abiertas y bloqueos de aprobación

- **Q-001/Q-002/OPEN-010:** clasificación, flujo provisional completo y acceso de transición.
- **Q-003/Q-006/OPEN-004:** significado, unidades, signos, enums, perfiles y normalización.
- **Q-004/Q-005/OPEN-005:** fuente de reloj, sincronización y procedencia histórica.
- **Q-007/Q-009/Q-013/OPEN-009:** idempotencia, eventos y recuperación durante cortes.
- **Q-011/Q-012/Q-014:** retención, adquisición/transmisión y frescura por consumidor.

La aprobación de implementación queda bloqueada hasta contar con contratos versionados y ejemplos representativos, reglas de frescura/permiso, claves de idempotencia sustentadas y criterios de reconciliación. No se aprueba por inferencia una frecuencia, unidad, topología ni clave técnica.
