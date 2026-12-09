# Disponibilidad y estado

> **Estado: planificación.** El indicador público está diferido por OPEN-008. Esta ficha define la evidencia y las reglas candidatas que deben conservarse, no un semáforo, una pantalla ni una promesa de disponibilidad.

## Usuario y problema

Personas operadoras y técnicas necesitan saber si la información es reciente, si hay evidencia del funcionamiento de dispositivos/equipos y si existen estimaciones energéticas aplicables. El problema es evitar una etiqueta única «disponible» que mezcle comunicación, operación y energía, o que convierta un heartbeat, SoC u `online=true` en una conclusión física no sustentada.

## Estado actual

No hay semántica pública aprobada ni función implementada. El [prototipo Firebase](../investigacion/firebase-actual.md) aporta tiempos independientes para estado y telemetría, heartbeat/estado como evidencia potencial y contadores cuyo significado requiere diccionario. El [modelo conceptual](../dominio/modelo-conceptual.md) separa comunicación y estado operacional; la [capa de consumo](../arquitectura/04-consumo-decisiones.md) difiere la presentación sin diferir estos datos.

## Propósito, objetivos iniciales y no objetivos

**Propósito:** representar por separado tres facetas, con evidencia y tiempos propios:

1. **Frescura/comunicación:** qué se sabe de la llegada de observaciones, estado y heartbeat por rama, bajo umbrales versionados.
2. **Estado operacional:** qué evidencia existe sobre dispositivo, equipo, bus, sensores o servicio, sin reducirla a conectividad o a una alerta.
3. **Estimaciones energéticas:** qué cantidades derivadas pueden calcularse con modelo, frontera y calidad explícitos, cuando sean aplicables.

**Objetivos iniciales:** declarar última actualización por faceta; distinguir desconocido/no aplicable; conservar reglas y evidencias para una decisión pública posterior; y evitar inferencias mayores que los datos.

**No objetivos iniciales:** aprobar el indicador público, reducir todo a online/offline, estimar autonomía o energía desde SoC, diagnosticar causa, garantizar disponibilidad, decidir colores/gráficas/stack ni actuar remotamente sobre dispositivos.

## Entradas y procedencia

| Entrada | Procedencia y faceta | Cautela |
|---|---|---|
| Observaciones vivas/históricas | Banco/equipo/perfil con `observed_at`, `received_at`, calidad y configuración. | Recepción reciente no implica observación reciente; replay no renueva frescura. |
| Heartbeat y `/estado` | Dispositivo, firmware, arranque y metadatos de recepción cuando existan. | Prueba una señal de comunicación, no una nueva medición ni salud de Modbus/sensores. |
| Contadores y salud de adquisición | `live_*`, `hist_*`, `modbus_*` u otros campos interpretados por diccionario y ventana. | Un contador no es tasa ni estado sin intervalo, reinicio y semántica conocidos. |
| Enums y eventos operacionales | Perfil fabricante/modelo/revisión, catálogo versionado y eventos persistentes. | `Estado=5` u otro código no se traduce sin fuente autoritativa. |
| Bitácora humana | Mantenimiento, retiro, intervención presencial y cambios con vigencia. | Planificado no equivale a ejecutado; el registro no borra la historia. |
| SoC y variables eléctricas | Perfil con unidad, frontera, signo, calidad y modelo energético si existe. | **SoC no equivale a energía disponible, autonomía ni disponibilidad del servicio.** |
| Reglas de evaluación | Umbrales por flujo/señal/consumidor, reloj de evaluación y versión. | No hay un umbral universal aprobado; silencio único no prueba apagado. |

## Salidas, unidades, incertidumbre y calidad

| Salida | Contenido y unidad | Límites de interpretación |
|---|---|---|
| Frescura por rama | Última observación, estado y heartbeat; `observed_at`, `received_at`, instante de evaluación y edad en s/ms; umbral y versión. | Cada rama puede ser fresca, `stale` o desconocida de forma independiente. No se resume sin regla aprobada. |
| Comunicación | Evidencia disponible/ausente, rama afectada y antigüedad; motivo y calidad de inferencia. | `offline` es una conclusión acotada de comunicación, no prueba de banco apagado o fuera de servicio. |
| Estado operacional | Sujeto, condición conocida/desconocida/no aplicable, evidencias y vigencia; conteos con ventana cuando corresponda. | No se infiere operación normal solo porque exista conexión; un evento/alerta tampoco define todo el estado. |
| Estimación energética opcional | Energía en Wh/kWh, potencia en W/kW o duración en h solo con modelo aprobado, método medido/estimado, frontera, ventana y cobertura. | Incertidumbre y supuestos obligatorios. Sin modelo, salida desconocida; SoC se reporta solo como % si el perfil lo valida. |
| «Última actualización» desambiguada | Marca temporal por faceta: observación, recepción, heartbeat, evento operacional o cálculo, según lo mostrado. | Nunca una fecha única sin sujeto y tipo; procesamiento/persistencia no se presentan como observación física. |

**Desconocido** significa que falta evidencia, el reloj/regla no permite concluir o el enum no está interpretado. **No aplicable** significa que la faceta no corresponde al equipo/perfil/contexto declarado. Ambos conservan motivo; ninguno equivale a `error`, `empty`, `offline`, cero o false.

## Invariantes de dominio utilizadas

- **INV-01/INV-03:** estado atado a sujeto y vigencia correctos, con evidencia y versiones.
- **INV-04/INV-05:** observación, recepción, heartbeat y procesamiento separados; replay no fabrica actualización.
- **INV-06/INV-07/INV-08:** SoC/energía, ausencia/no aplicabilidad y dimensiones de calidad no se confunden.
- **INV-09/INV-10:** deduplicación y reglas reproducibles al reconciliar datos tardíos.
- **INV-12:** la interpretación apoya decisiones humanas; no habilita control remoto.

## Contratos y permisos requeridos

Se necesitan contratos de frescura/disponibilidad por flujo, salud y estado operacional, tiempo, calidad, eventos, mantenimiento y consulta. Cada regla debe declarar sujeto, entradas, umbrales, reloj, combinación de evidencias, prioridad de conflictos, versión, caducidad y resultado desconocido/no aplicable. Una futura semántica pública requeriría decisión separada sobre OPEN-008.

Los permisos deben distinguir lectura operacional detallada, mantenimiento autorizado y eventual proyección pública minimizada. Gestionar bitácoras no otorga acceso a telemetría ni viceversa. IP, red, ubicación precisa, identificadores y detalles de fallo pueden ser sensibles. Ningún rol de consulta permite comandos; DEC-008 exige intervención humana, física, presencial y documentada.

## Comportamiento por estado

| Estado | Comportamiento funcional requerido |
|---|---|
| `normal` | La consulta dispone de evidencia suficiente y vigente para las facetas solicitadas; aun así muestra calidad, antigüedad, regla y límites, no «todo correcto». |
| `loading` | Evaluación en curso; no cambia una faceta a disponible ni reutiliza una fecha anterior como si fuera nueva. |
| `empty` | No existen señales o registros en el alcance consultado; se declara ausencia de evidencia y la faceta física queda desconocida, no offline por defecto. |
| `stale` | Hay evidencia, pero una o más ramas superaron su umbral; se identifica cada rama y su última actualización sin borrar valores históricos. |
| `offline` | La regla de comunicación concluye indisponibilidad de una dependencia/rama; estado operacional y energía permanecen separados y pueden ser desconocidos. |
| `error` | Falla la evaluación, consulta o regla; no se disfraza como offline ni se emite un estado físico sin evidencia. |
| `forbidden` | No se revelan estado, metadatos, bitácoras ni existencia protegida fuera del alcance autorizado. |

## Fallos y recuperación

- **Heartbeat sin telemetría:** mantené comunicación y frescura de medición como resultados distintos. Al llegar una observación tardía, conservá su tiempo original y reconciliá sin borrar el intervalo desconocido.
- **Señales contradictorias:** no elijas la más conveniente. Mostrá evidencia por rama, versión de regla y resultado desconocido si la contradicción impide concluir.
- **Reinicio/contadores reiniciados:** separá arranques con evidencia de firmware. No calcules tasa o continuidad entre reinicios sin semántica suficiente.
- **Datos tardíos/replay:** deduplicá, reevaluá las ventanas afectadas y registrá nueva ejecución. No alteres retroactivamente `observed_at` ni finjas que la señal estuvo disponible.
- **Mantenimiento:** registrá vigencia y evidencia humana sin marcar automáticamente salud al cerrar una intervención. La nueva condición necesita datos posteriores.
- **Dependencia de consulta caída:** conservá la última evaluación con antigüedad y motivo. Al recuperar, reconstruí desde canónicos/eventos sin duplicar eventos ni afirmar continuidad no observada.

## Escenarios de aceptación

1. **`online=true` antiguo:** dado un flag afirmativo con timestamp fuera de umbral y sin otra evidencia, cuando se evalúa, entonces no se concluye comunicación actual ni operación saludable.
2. **Heartbeat reciente, observación vieja:** dado un heartbeat nuevo y una medición antigua, cuando se consultan ambas facetas, entonces comunicación registra señal reciente y telemetría queda `stale`; `observed_at` no cambia.
3. **Última recepción reciente de replay:** dado un backfill recibido ahora con observación antigua, cuando se presenta última actualización, entonces recepción y observación aparecen separadas y la antigüedad física se conserva.
4. **SoC aislado:** dado SoC de 80 % sin modelo energético validado, cuando se solicita energía/autonomía/disponibilidad, entonces SoC permanece en % y las demás salidas son desconocidas/no calculables, no kWh ni horas.
5. **Enum desconocido:** dado un estado numérico sin diccionario, cuando se evalúa operación, entonces el resultado es desconocido con referencia al perfil pendiente, no «normal» ni «fallo».
6. **Variable no aplicable:** dado un perfil que documenta la ausencia estructural de una interfaz/variable, cuando se consulta, entonces se devuelve no aplicable con motivo, distinto de sensor fallido o dato faltante.
7. **Silencio sin regla suficiente:** dado un único intervalo sin mensajes, cuando no existe umbral/regla aprobado, entonces no se afirma banco apagado; se conserva ausencia de evidencia.
8. **Recuperación tardía:** dados eventos y observaciones reenviados tras un corte, cuando se reconcilian, entonces no se duplican y la evaluación nueva conserva tiempos, huecos y linaje.

## Telemetría y evidencia requeridas

Registrá por rama y regla: última observación/señal/heartbeat, edad, transiciones de resultado, motivo, versión, cobertura, huecos, datos tardíos, duplicados, conflictos de reloj, reinicios y evaluaciones fallidas. Para operación, conservá eventos y bitácoras relacionadas; para estimaciones, ejecución, entradas, supuestos e incertidumbre. Evitá IPs y detalles sensibles en métricas o salidas públicas.

La evidencia necesaria incluye cadencias y silencios reales, comportamiento de heartbeat/LWT si se define, pares sincronizados, diccionarios de salud/enums, perfiles, cortes conocidos y bitácoras de mantenimiento. Deben evaluarse falsos positivos/negativos de cada regla antes de cualquier publicación.

## Preguntas abiertas y bloqueos de aprobación

- **OPEN-008:** semántica pública diferida; esta ficha no la cierra.
- **Q-001:** clasificación de datos públicos y metadatos sensibles.
- **Q-003–Q-007/OPEN-004/OPEN-005:** campos, reloj, procedencia, perfiles y deduplicación.
- **Q-009:** eventos durables necesarios para explicar estado.
- **Q-012/Q-014:** adquisición y umbrales de frescura por consumidor.
- **Q-017:** responsables de aprobar reglas operacionales y eventual proyección pública (resuelta por `DEC-026`).

La aprobación de implementación requiere contratos por faceta, reglas versionadas y evaluadas, semántica de última actualización, manejo desconocido/no aplicable y permisos. La energía/autonomía exige además modelo y validación propios; nunca se desbloquea usando SoC como sustituto.
