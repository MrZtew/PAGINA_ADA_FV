# Adquisición, agregación y transmisión ESP32–MQTT

> **Estado: línea base v1 decidida (DEC-010, DEC-015); optimización adaptativa y SD diferidas.** El responsable fijó muestreo de **5 s** (`DEC-010`), **envío fijo cada 5 s como línea base v1** y **tarjeta SD diferida a una fase posterior** (`DEC-015`), aceptando el riesgo residual de pérdida ante cortes prolongados. Las alternativas y riesgos siguientes siguen vigentes como marco experimental para evaluar envío adaptativo o SD en una fase posterior.

## Decisión que debe descomponerse

No existe una única «frecuencia de muestreo». Hay al menos siete tasas independientes:

| Proceso | Pregunta |
|---|---|
| Lectura de sensores/Modbus | ¿Cada cuánto se observa la variable física? |
| Integración y estadísticas locales | ¿Sobre qué ventana se calculan energía, media, extremos y distribución? |
| Persistencia local | ¿Qué datos se conservan ante desconexión y durante cuánto? |
| Transmisión de telemetría | ¿Cuándo se envía una observación o agregado? |
| Heartbeat | ¿Cada cuánto se informa que el dispositivo sigue operativo? |
| Agregación en servidor | ¿Cada cuánto se consolidan hora, día, semana y mes? |
| Actualización de UI | ¿Cada cuánto consulta o recibe cambios la interfaz? |

Reducir transmisiones no obliga a reducir muestreo. Mantener un muestreo fijo tampoco obliga a transmitir cada muestra.

## Lo conocido y lo desconocido

### Contexto disponible

- El PDF propone lectura eléctrica cada 1–5 s, envío MQTT cada minuto y eventos críticos.
- También propone agregados por minuto con energía, media, máximo, mínimo, muestras y estados.
- Advierte que los histogramas deben generarse antes de eliminar datos finos.

Estas frecuencias son **propuestas sin validar**, no restricciones aprobadas.

### Incógnitas

- Dinámica real de cada señal y duración de eventos relevantes.
- Límites de los equipos Modbus y tiempo de respuesta de sensores.
- Consumo por lectura, cómputo, almacenamiento, escucha WiFi, conexión y transmisión.
- Cobertura, interferencia, reintentos, latencia y cortes reales de red.
- Capacidad y desgaste del almacenamiento local.
- Latencia máxima aceptable para UI, diagnóstico y alarmas.
- Qué información puede reconstruirse con agregados y cuál exige muestras crudas.
- Heterogeneidad entre los ocho bancos.

No debe afirmarse que «WiFi es lo que más consume» sin medir el sistema completo: sensores, RS-485, reguladores, cómputo, memoria, recepción y reintentos también pueden influir.

## Alternativas candidatas

| Alternativa | Beneficio posible | Costo o riesgo principal |
|---|---|---|
| A. Muestreo y envío frecuentes fijos | Serie simple y completa; diagnóstico más directo | Consumo, tráfico y almacenamiento; puede seguir perdiendo datos durante cortes. |
| B. Muestreo fijo, agregado local y envío periódico | Conserva estadísticas de ventana con menos mensajes | Exige integración correcta, reloj, buffer y semántica de ventana. |
| C. Muestreo fijo, agregado local y envío adaptativo | Reduce envíos durante estabilidad y permite eventos rápidos | Mayor complejidad de umbrales, recuperación, frescura y equivalencia científica. |
| D. Muestreo adaptativo | Puede reducir también lectura y cómputo | Puede perder excursiones y sesgar energía o histogramas; requiere justificación por señal. |

**Hipótesis a evaluar, no decisión:** B o C podrían conservar muestreo fijo y desacoplarlo de la transmisión. La opción A debe mantenerse como línea base de comparación. D necesita evidencia adicional por variable.

## Semántica mínima de una propuesta adaptativa

Una solución candidata debería definir conjuntamente:

1. **Ventana fija de observación:** inicio, fin, cantidad de muestras y cobertura válida.
2. **Agregados:** energía integrada, media, extremos y distribución necesaria; no solo el último valor.
3. **Cambio significativo:** umbral por señal, unidades, histéresis y duración mínima.
4. **Silencio máximo:** envío periódico aunque no haya cambios.
5. **Eventos:** definición, prioridad, tasa máxima y comportamiento durante ráfagas.
6. **Snapshot completo:** envío periódico del estado, no solo deltas.
7. **Buffer acotado:** capacidad, política de desbordamiento y recuperación ordenada.
8. **Configuración versionada:** qué umbrales estaban activos para cada observación.

Un delta porcentual no sirve universalmente: tensiones, corrientes, SoC, estados y contadores tienen comportamientos y errores diferentes.

## Heartbeat no es telemetría

El heartbeat debe responder «¿sigue vivo y comunicándose el dispositivo?». La telemetría responde «¿qué se observó y cuándo?».

No se debe copiar el último valor con un nuevo `observed_at`: eso fabrica una observación fresca. Como mínimo, el diseño deberá distinguir estos conceptos:

- Tipo de mensaje: salud o medición.
- Identidad de banco y dispositivo.
- Instante real de observación e instante de envío.
- Secuencia e identificador de arranque.
- Antigüedad del último dato y tiempo desde el último cambio.
- Calidad y estado de comunicación.
- Versión de configuración y cantidad de datos pendientes, si aplica.

MQTT Last Will puede ayudar a detectar ciertas desconexiones, pero no demuestra por sí solo que los sensores funcionen ni que los datos sean actuales. Un mensaje retenido tampoco prueba frescura.

## Formas en que puede salir mal

1. **Ocultar un pico breve** porque ocurrió entre lecturas o no superó el umbral.
2. **Subestimar energía** al integrar últimos valores en lugar de muestras suficientes.
3. **Perder histogramas** al guardar solo promedios.
4. **Confundir estabilidad con sensor bloqueado** porque el valor no cambia.
5. **Aparentar datos frescos** reenviando el último valor con timestamp nuevo.
6. **Declarar banco offline por silencio** cuando solo estaba en modo de baja transmisión.
7. **Declarar banco online por heartbeat** aunque el bus Modbus o los sensores estén fallando.
8. **Generar tormentas de eventos** por ruido, nubes o umbrales sin histéresis.
9. **Descartar datos durante reconexión** por un buffer pequeño o una política ambigua.
10. **Duplicar energía o contadores** al retransmitir sin deduplicación.
11. **Aplicar datos fuera de orden** y sobrescribir estados más recientes.
12. **Desgastar memoria flash** con escrituras frecuentes no presupuestadas.
13. **Perder datos durante corte de energía** por buffers solo en RAM o escritura no atómica.
14. **Sesgar la comparación entre bancos** si usan umbrales o ventanas distintas sin registrarlo.
15. **Consumir más energía que el modo fijo** por reconexiones y reintentos frecuentes.
16. **Romper alarmas** porque dependen de mensajes periódicos que la estrategia adaptativa eliminó.
17. **Crear una recuperación masiva** cuando varios bancos reconectan y vacían sus buffers simultáneamente.
18. **Impedir reprocesamiento reproducible** si no se conserva la versión de configuración y la ventana original.

## Evidencia necesaria antes de decidir

### Contexto declarado por el equipo

- Las prioridades de optimización todavía no están establecidas y el consumo no está medido.
- Cada módulo tendría un AP cercano; el ESP32 se enlaza por WiFi al AP y este se conecta por cable a la infraestructura/LAN de la Universidad. No se usa conectividad satelital para telemetría.
- La conectividad se describe como buena, con saturación y desconexiones ocasionales.
- Se considera una SD para datos no enviados, pero todavía no existe un protocolo aprobado de recuperación.
- Las alarmas no requieren máxima urgencia, pero interesa no perderlas; su presentación se definirá después.

Estas respuestas orientan experimentos, pero no sustituyen mediciones ni requisitos por señal.

### Hardware y campo

- Modelo de ESP32, fuente de alimentación, reguladores, sensores y almacenamiento.
- Mapa Modbus, límites de polling y resolución temporal real de los equipos.
- Mediciones de corriente y energía por estado: lectura, reposo, conexión, envío, recepción y reintento.
- Calidad de WiFi y perfiles de cortes en ubicaciones representativas.

### Requisitos funcionales y científicos

- Eventos que deben detectarse y latencia máxima tolerable.
- Exactitud requerida para energía por intervalo, día y mes.
- Distribuciones e histogramas que deben conservarse.
- Semántica de `live`, `unchanged`, `stale`, `offline`, `unknown` y `maintenance`.
- Necesidad de alarmas locales frente a alarmas en servidor.

### Pruebas comparativas propuestas

1. Medir una línea base de muestreo y envío fijo.
2. Comparar agregado periódico y adaptativo contra esa referencia.
3. Introducir rampas, picos, ruido, cambios persistentes y señales congeladas.
4. Provocar cortes de WiFi, broker, alimentación y reloj en ambiente de prueba.
5. Verificar energía integrada, extremos, histogramas, duplicados y orden tras recuperación.
6. Medir consumo total, no solo bytes o cantidad de mensajes.
7. Estimar escritura y desgaste del almacenamiento local.
8. Probar recuperación simultánea y límites de ingesta.

## Criterio de cierre de la investigación

La decisión estará fundamentada cuando exista una tabla por señal con frecuencia de lectura, agregación, umbral, silencio máximo, latencia, buffer, retención y justificación. También cuando las pruebas comparen fidelidad, consumo y recuperación contra la línea base.

Hasta entonces, «fijo», «adaptativo», «cada minuto» y «cada cinco minutos» son alternativas de experimento, no requisitos.
