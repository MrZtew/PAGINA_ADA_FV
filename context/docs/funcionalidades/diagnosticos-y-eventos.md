# Diagnósticos y eventos

> **Estado: planificación.** No existe catálogo, umbral, clasificador, canal de notificación ni diagnóstico validado. Esta ficha propone durabilidad y linaje para apoyar revisión humana, sin comandos remotos.

## Usuario y problema

Personas operadoras y especialistas necesitan conservar condiciones relevantes, identificar cuáles requieren atención y revisar evidencias antes de atribuir causas. El problema es distinguir una medición de una ocurrencia y de una alerta, mantener su relación tras reintentos/replay y evitar que una hipótesis se presente como diagnóstico seguro o derive en actuación automática.

## Estado actual

La [capa de consumo](../arquitectura/04-consumo-decisiones.md) está planificada y Q-009 mantiene abierto el catálogo de eventos durables. El [modelo conceptual](../dominio/modelo-conceptual.md) ya separa observación, evento, alerta, heartbeat y estado operacional. Se conoce la necesidad de no perder alarmas, pero no se han aprobado reglas, severidades, acuses, canales ni precisión.

## Propósito, objetivos iniciales y no objetivos

**Propósito:** registrar y consultar evidencia con linaje persistente, generar eventos/alertas candidatos bajo reglas versionadas y presentar hipótesis diagnósticas revisables.

| Concepto | Significado funcional | No implica |
|---|---|---|
| **Observación** | Valor o estado observado para sujeto, variable e instante, con calidad/procedencia. | Que ocurrió una anomalía o que alguien debe actuar. |
| **Evento** | Ocurrencia relevante de campo o derivada de datos, con identidad, tiempo y evidencia propios. | Que sea visible, urgente o tenga causa conocida. |
| **Alerta** | Interpretación que solicita atención humana según regla y prioridad versionadas. | Diagnóstico confirmado, estado físico completo o acción sobre dispositivos. |
| **Diagnóstico asistido** | Hipótesis y posibles causas con evidencias a favor/en contra, supuestos e incertidumbre. | Certeza causal, probabilidad calibrada o garantía de acierto. |

**Objetivos iniciales:** catálogo candidato, deduplicación/idempotencia, ciclo de atención separado, trazabilidad crudo→observación→evento→alerta→atención y evaluación de falsos positivos/negativos.

**No objetivos iniciales:** garantizar diagnóstico o detección completa, inventar umbrales, prometer notificación inmediata, cerrar eventos por llegada de replay, personalizar presentación ni ejecutar comandos.

## Entradas y procedencia

| Entrada | Procedencia requerida | Cautela |
|---|---|---|
| Observaciones y agregados | Crudo, banco/dispositivo/equipo, perfil, tiempo, unidad, calidad y versión de adaptador. | Correlación, cero, ausencia o dato `stale` no prueban fallo físico. |
| Heartbeat, salud y comunicación | Señales por rama, contadores, arranque y reglas de frescura. | Heartbeat no prueba sensor/bus sano; silencio no identifica causa. |
| Eventos de campo o derivados | Productor o regla/algoritmo, identidad estable candidata, secuencia/`boot_id`, tiempos y linaje. | No se asigna hora de procesamiento como ocurrencia original. |
| Reglas y modelos | Catálogo, versión, parámetros, ventanas, severidad, supresión/agrupación y aprobador. | Regla exploratoria no produce una alerta operativa validada. |
| Mantenimiento y contexto | Bitácoras humanas, configuración, reemplazos, sombras, cortes y vigencias. | Deben relacionarse sin reescritura de evidencia histórica. |
| Atención humana | Acuse, comentario, clasificación, resolución, responsable e instante. | Acuse no significa diagnóstico confirmado ni recuperación física. |

## Salidas, unidades, incertidumbre y calidad

| Salida | Contenido mínimo | Calidad e incertidumbre |
|---|---|---|
| Evento durable | Identidad, tipo candidato, sujeto, `occurred_at` o ventana, `received_at`, origen, evidencias, calidad y versiones. | Conserva datos originales y marca validez/frescura; unidades solo en evidencias según perfil. |
| Alerta | Regla/versión, evento(s) de origen, severidad candidata, ventana de evaluación, destinatario/alcance y estado de atención. | No se expresa certeza no calibrada; datos obsoletos o incompletos quedan explícitos. |
| Hipótesis diagnóstica | Posibles causas, evidencias a favor/en contra, entradas excluidas, supuestos, versión y recomendación de revisión. | Confianza cualitativa o cuantitativa solo si el método está aprobado; nunca «diagnóstico garantizado». |
| Linaje de atención | Relaciones persistentes entre crudo, observación, evento, alerta, ejecución y acciones humanas. | Reprocesamiento crea nueva ejecución/vínculo, no borra ni duplica la ocurrencia original. |
| Métricas de regla | Conteos por ventana, duración en s/h cuando sea calculable y cobertura de entradas. | Tasas de falsos positivos/negativos solo contra casos de referencia documentados; sin verdad de referencia quedan desconocidas. |

El linaje debe permitir responder por qué se creó cada evento/alerta y con qué versión. Una alerta resuelta conserva sus evidencias aunque cambie la telemetría; el estado operativo actual se consulta aparte.

## Invariantes de dominio utilizadas

- **INV-01/INV-03:** sujeto e identidad estables y relación completa con origen, versiones y contexto.
- **INV-04/INV-05:** ocurrencia, observación, recepción y procesamiento separados; replay no fabrica eventos nuevos.
- **INV-06/INV-07/INV-08:** unidades/ausencias/calidad se preservan al evaluar reglas; cero no es fallo por defecto.
- **INV-09/INV-10:** deduplicación, reintentos y reprocesamiento sin alertas/conteos dobles y con linaje reproducible.
- **INV-12/DEC-008:** alertas y análisis apoyan a personas; **no existe canal remoto de comandos**.

## Contratos y permisos requeridos

Se requieren contratos de evento, alerta, catálogo/regla, idempotencia, linaje, atención y mantenimiento. Deben definir identidad estable, tiempo de ocurrencia/ventana, deduplicación, agrupación, severidad, vigencia, resolución, reconciliación tardía, retención y errores. Cualquier notificación futura necesita su propio contrato de entrega y no puede confundirse con persistencia del evento.

Los permisos separan lectura, acuse/comentario, resolución, administración de reglas y aprobación de modelos. La autoría humana y los cambios de regla son auditables. Datos sensibles se minimizan en alertas y métricas. Ningún permiso crea topics de escritura o control: la programación/intervención es **humana, física, presencial y documentada**, conforme a DEC-008.

## Comportamiento por estado

| Estado | Comportamiento funcional requerido |
|---|---|
| `normal` | Consulta o evaluación completada con evidencia, reglas, tiempos, linaje y calidad; no afirma ausencia total de problemas ni causa segura. |
| `loading` | Evaluación o consulta en curso; no emite duplicados por reintento ni presenta un evento parcial como alerta final. |
| `empty` | No hay eventos/alertas en el filtro aplicado o no hay evidencia suficiente para una hipótesis; no equivale a sistema sano ni a ausencia de observaciones. |
| `stale` | Las evidencias o la regla usan datos fuera de frescura; se etiqueta la limitación y no se interpreta un silencio como recuperación. |
| `offline` | Persistencia, evaluación o dependencia de consulta no disponible; no se afirma que el evento quedó guardado o notificado ni que el banco esté apagado. |
| `error` | Regla, esquema, cálculo o persistencia falló con motivo; no se convierte en evento vacío, diagnóstico negativo ni éxito de notificación. |
| `forbidden` | Niega evidencias, atención o reglas fuera de alcance sin revelar contenido, responsables, existencia o metadatos protegidos. |

## Fallos y recuperación

- **Reintentos y duplicados:** registrá recepciones y absorbé copias antes de efectos. Una colisión con contenido diferente se cuarentena como conflicto, sin sobrescribir.
- **Datos tardíos/replay:** conservá la ocurrencia original, reevaluá solo el alcance afectado y vinculá la ejecución nueva. No emitas otra alerta idéntica ni cierres automáticamente una condición por llegada tardía.
- **Persistencia no confirmada:** no declares evento durable ni alerta entregada. Aplicá cola acotada/reintento si existe y registrá antigüedad, descarte o fallo explícito.
- **Notificación futura fallida:** el evento persistido permanece. Reintentá con idempotencia del canal y reconciliá la entrega. Persistencia y notificación son confirmaciones distintas.
- **Regla errónea o cambiada:** conservá salidas históricas con su versión, marcá revisión/reprocesamiento y no borres acuses humanos. Los nuevos resultados no reescriben en silencio el pasado.
- **Diagnóstico insuficiente o contradictorio:** mostrá incertidumbre y evidencias, abstenete de causa única y derivá a revisión humana. No «recuperes» eligiendo la hipótesis más probable sin validación.

## Escenarios de aceptación

1. **Observación sin evento:** dada una medición válida que no satisface ninguna regla, cuando se evalúa, entonces queda disponible como observación sin crear evento ni alerta.
2. **Evento sin alerta:** dado un evento registrado que el catálogo no marca para atención, cuando se procesa, entonces conserva identidad/linaje sin generar alerta visible.
3. **Alerta trazable:** dada una regla aprobada satisfecha, cuando se crea una alerta, entonces referencia eventos, observaciones/crudos permitidos, regla/versión y tiempos, sin diagnóstico causal automático.
4. **Duplicado tras reconexión:** dadas copias del mismo evento, cuando se reintentan, entonces queda un efecto lógico y las recepciones quedan vinculadas; un conflicto no se sobrescribe.
5. **Diagnóstico incierto:** dadas evidencias compatibles con varias causas, cuando se solicita diagnóstico, entonces se presentan hipótesis, incertidumbre y datos faltantes, no una causa garantizada.
6. **Dato obsoleto:** dada evidencia `stale`, cuando se evalúa, entonces la salud actual no se declara recuperada/empeorada por ese dato y la limitación permanece visible.
7. **Solicitud de comando remoto:** dada una alerta o petición de apagar/reprogramar un equipo, cuando se evalúa la acción, entonces no existe ruta remota; solo se documenta derivación a intervención humana física y presencial.
8. **Fallo antes de persistencia:** dada una caída de almacenamiento antes del commit requerido, cuando se procesa un evento, entonces no se confirma durabilidad ni entrega y la recuperación no produce dobles efectos.

## Telemetría y evidencia requeridas

Registrá sin secretos: eventos recibidos/nuevos/duplicados/conflictivos/cuarentenados, latencia ocurrencia→recepción→persistencia, cobertura y antigüedad de entradas, evaluaciones por regla/versión, errores, reprocesamientos, alertas generadas, acuses/resoluciones humanas y, si existen, entregas de notificación separadas. No uses el conteo de alertas como medida directa de fallos físicos.

Para validar se requieren catálogo priorizado, casos sintéticos y reales autorizados con ocurrencias conocidas, bitácoras de mantenimiento, criterios de severidad/acuse, ejemplos de duplicados/tardíos/reinicios y evaluación de falsos positivos/negativos con verdad de referencia. La evidencia actual no acredita desempeño diagnóstico.

## Preguntas abiertas y bloqueos de aprobación

- **Q-009:** catálogo inicial, durabilidad, latencia, deduplicación y acuse siguen abiertos.
- **Q-003–Q-007:** campos, tiempo, procedencia, perfiles e idempotencia.
- **Q-011/Q-014:** retención de eventos/evidencias y frescura por consumidor.
- **Q-017:** responsables de reglas, modelos, severidad y cambios operativos (resuelta por `DEC-026`).
- **Q-001/DEC-005:** clasificación, minimización y acceso a evidencias.
- **DEC-008:** restricción aprobada que bloquea cualquier diseño con comandos remotos.

La aprobación requiere contratos y catálogo revisados, linaje persistente, pruebas de idempotencia/recuperación, permisos y criterios de validación. Los diagnósticos automáticos quedan bloqueados hasta contar con evidencia suficiente; incluso entonces serán asistidos y revisables, nunca garantizados ni vinculados a control remoto.
