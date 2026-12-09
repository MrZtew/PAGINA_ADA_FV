# Capacidad para muestreo de 5 s y retención multianual

> **Estado: estimación de orden de magnitud; no es una medición ni una política de retención aprobada.** Las filas de «JSON crudo conservado» son una referencia de comparación: por DEC-011 este sistema no conserva crudo a largo plazo, y por DEC-012 el crudo histórico institucional pertenece a la Universidad. Responde a DEC-010 (muestreo de 5 s, datos de años) y alimenta OPEN-003. El tamaño real por fila, la compresión efectiva, los índices y el disco del servidor son desconocidos.

## 1. Tres decisiones diferentes

| Concepto | Pregunta | Estado |
|---|---|---|
| **Muestreo** | ¿Cada cuánto se lee el sensor o registro? | 5 s como objetivo (DEC-010). |
| **Transmisión** | ¿Cada cuánto sale un mensaje del ESP32? | Abierto: puede ser menor que el muestreo si se agrega localmente. |
| **Retención** | ¿Cuánto se conserva cada clase de dato? | Abierto (OPEN-003). |

Muestrear cada 5 s no obliga a transmitir ni a conservar cada muestra durante años. Tampoco se pierden necesariamente energía o histogramas si el dispositivo conserva la ventana antes de enviar.

## 2. Supuestos del cálculo

- Ocho bancos; el número no es un límite arquitectónico.
- 86.400 s/día ÷ 5 s = **17.280 muestras por banco/día**.
- **Escenario compacto:** una fila por banco y muestra, con todas las variables juntas.
- **Escenario normalizado:** una fila por variable; se usan 10 y 40 métricas como sensibilidad, no como inventario confirmado.
- Bytes por fila: 300, 500 y 800 como rangos de trabajo, **no medidos**.
- Sin índices, WAL, respaldos ni compresión.

## 3. Resultados aritméticos

### Escenario compacto

Filas por día: `8 × 17.280 = 138.240`. Filas por año: `50.457.600`.

| Horizonte | Filas | 300 B | 500 B | 800 B |
|---|---:|---:|---:|---:|
| 1 año | 50,4 M | 15,1 GB | 25,2 GB | 40,4 GB |
| 5 años | 252,3 M | 75,7 GB | 126,1 GB | 201,8 GB |
| 10 años | 504,6 M | 151,4 GB | 252,3 GB | 403,7 GB |

### Escenario normalizado

| Métricas por muestra | Filas/año | 500 B/año |
|---|---:|---:|
| 10 | 504,6 M | 252,3 GB |
| 40 | 2.018,3 M | 1.009,2 GB |

### Agregados

Un agregado por banco y minuto: `8 × 1.440 × 365 = 4.204.800` filas/año. Es un volumen mucho menor que el crudo y suficiente para mantener años de tendencias.

## 4. Lectura

- El escenario compacto de 5 s multianual es viable en disco para una instalación pequeña, pero el respaldo, los índices y el servidor pueden multiplicar el espacio.
- El escenario normalizado por métrica es mucho más pesado y exige compresión, diseño de índices y políticas de retención.
- Los agregados horarios/diarios son baratos y deben conservarse aunque se borre el crudo.
- TimescaleDB aporta compresión y retención por chunks, pero la reducción real **no está medida** y depende de la estructura de columnas.
- 5 s es útil para eventos, transitorios e histogramas; conservar todo una década puede ser innecesario para muchas variables de baja dinámica.

## 5. Política aprobada para v1 y pendientes restantes

> **Actualización 2026-12-08 (DEC-015, DEC-016):** el responsable fijó envío fijo cada 5 s como línea base v1 y la retención inicial de la base propia. Las filas siguientes conservan los pendientes de respaldo, histogramas y benchmark en servidor.

| Clase de dato | Política aprobada (DEC-016 / DEC-011 / DEC-012) | Decisión o evidencia aún pendiente |
|---|---|---|
| Detalle canónico 5 s | **90 días** como línea base (ampliable a **1 año** tras benchmark en el servidor universitario). | Medición de compresión TimescaleDB y disco disponible (Q-015). |
| Agregados minuto/hora/día | **Retención multianual** con versión y cobertura. | Métricas finales, método de cálculo y reconciliación. |
| Histogramas | Calcular antes de purgar detalle 5 s; retención por confirmar. | Rangos y retención exacta (Q-011). |
| Eventos y alarmas | Conservar con linaje; plazo por confirmar con auditoría. | Retención exacta y auditoría (Q-011). |
| Crudo inválido/cuarentena | **30 días** en cuarentena tras rechazos; los válidos se descartan tras mapeo completo (DEC-011). Crudo largo plazo en API institucional (DEC-012). | Acceso, rotación y respaldo de seguridad. |

## 6. Evidencia necesaria

1. Payload real y cantidad de variables por banco.
2. Bytes por fila con índices y WAL.
3. Ratio de compresión TimescaleDB con estos datos.
4. Disco, respaldo y crecimiento disponible en el servidor universitario (Q-015).
5. Consultas dominantes y latencia aceptable.
6. RTO/RPO y retención aprobados (Q-011/Q-014).
7. Justificación científica de conservar o no cada variable a 5 s durante años.

Hasta obtenerla, las cifras de este documento son planificación de capacidad, no una promesa de almacenamiento.

## 7. Medición sobre una muestra real de Firebase

> Medido el 2026-12-08 sobre un registro de `/vivo/BANCO_1`. Es **una muestra de un banco**, no el payload definitivo.

| Métrica medida | Valor |
|---|---:|
| JSON crudo compacto | **826 bytes** |
| Claves totales | **60** |
| Aliases del mismo dato | **27** |
| Variables únicas tras deduplicar aliases | **31** |
| Metadatos de identidad/tiempo | 2 (`banco_id`, `timestamp`) |

Una fila canónica por métrica, representada como JSON con tiempo, banco, dispositivo, variable, valor, unidad, validez, método y versión de perfil, pesó **191 bytes**. La misma muestra completa implica **5.921 bytes** en formato canónico JSON (31 filas).

Como estimación de heap PostgreSQL, una fila estrecha con índices de identidad y tiempo ocupa del orden de **76 bytes** antes de índices, es decir **~2,36 KB por muestra**. Los índices, WAL y respaldos no están medidos.

### Proyección a 8 bancos con 5 s

| Representación | 1 año | 5 años | 10 años |
|---|---:|---:|---:|
| JSON crudo conservado | **41,7 GB** | **208,4 GB** | **416,8 GB** |
| Canónico por métrica, JSON | **298,8 GB** | **1,49 TB** | **2,99 TB** |
| Heap PostgreSQL estrecho, sin índices | **118,9 GB** | **594,4 GB** | **1,19 TB** |

### Lo que muestra la medición

- Normalizar en filas por métrica **multiplica** el peso físico: 31 filas repiten tiempo, identidad y metadata en cada una.
- El JSON crudo medido (826 B) es más económico que su representación canónica completa por métrica, aunque sea menos consultable.
- Una tabla compacta y tipada (una fila por muestra con columnas numéricas) sería la opción con menor tamaño, a costa de esquema rígido y campos nulos.
- La compresión de TimescaleDB podría reducir el canónico, pero su efecto real con estas columnas no está medido.
- Los agregados por minuto son insignificantes frente a cualquiera de estas opciones.

Estas cifras son mediciones de representación y proyecciones aritméticas; no son mediciones de una base desplegada ni incluyen índices, WAL, respaldos, réplicas o compresión.
