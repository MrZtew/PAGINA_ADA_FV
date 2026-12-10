# Ventana de datos y consumo histórico

> **Estado: propuesta arquitectónica; no implementada.** Depende del disco real del servidor (`Q-015`) y del contrato de la API institucional (`G-4`, `DEC-012`).

## 1. Problema

El servidor universitario puede tener capacidad limitada: supongamos 3 meses o 1 año de detalle fino. El crudo histórico completo vive en la base institucional. Hay que definir cómo conviven ambos sin perder datos ni bloquear el núcleo.

## 2. Lo ya decidido

- El crudo no se conserva a largo plazo en este sistema (`DEC-011`). Se descarta tras validación y cobertura completa.
- El detalle de 5 s se retiene 90 días, ampliable a 1 año tras benchmark (`DEC-016`).
- Los agregados minuto/hora/día se retienen multianual.
- El crudo histórico pertenece a la base institucional y se consulta por API (`DEC-012`).
- El núcleo no depende de la API institucional para operar (`DEC-004`).

## 3. Tres temperaturas de datos

| Clase | Dónde vive | Contenido | Retención |
|---|---|---|---|
| Caliente | Servidor | Detalle 5 s, cuarentena, modelos de lectura | Ventana acotada (`DEC-016`) |
| Tibio | Servidor | Agregados, eventos, resultados de análisis con linaje | Multianual |
| Frío | Base institucional | Crudo histórico completo | La define la Universidad |

Una ventana corta de detalle no limita el análisis histórico. Los agregados son mucho más chicos que el detalle.

## 4. Cómo interactúa cada capa

| Capa | Relación con la API institucional |
|---|---|
| Ingesta y persistencia | Ninguna. El núcleo opera sin ella. |
| Análisis (`M-05`) | Pide crudos por el adaptador de `M-07`, con caché acotada y registro de consulta, fecha y versión. |
| Consumo (`M-06`) | Muestra derivados. Si un pedido usa crudos históricos, se ejecuta, se guarda el resultado con linaje y el crudo descargado expira. |
| Integración (`M-07`) | Única frontera con la institución: mapeos, reintentos, reconciliación y errores explícitos. |

Si la API no está disponible, el cálculo se marca parcial o no disponible. El núcleo sigue operando.

## 5. Presupuesto de disco

No se fijan porcentajes sin medición. Se define un presupuesto por clase:

1. Detalle caliente.
2. Agregados multianuales.
3. Modelos de lectura, reconstruibles.
4. Cuarentena acotada.
5. Índices y WAL.
6. Respaldos, preferentemente fuera del volumen.
7. Margen libre.

Al llenarse el disco, la política libera primero el detalle más antiguo. Nunca borra agregados, eventos ni linaje. El crudo histórico se consulta en la institución.

Vocabulario: se dice **archivar en la base institucional y liberar del servidor**, no «eliminar».

## 6. Decisiones pendientes

- Retención exacta por clase según el disco real (`Q-011`, `OPEN-003`).
- Caché de crudos externos: tamaño, ventana y expiración.
- Comportamiento de un cálculo cuando la API externa falla.
- Idempotencia y registro de las consultas externas.
- Si el detalle local se amplía o se acorta según el servidor.
- RTO/RPO por clase y qué se respalda.
