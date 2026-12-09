# Mapa de arquitectura segmentada

> **Estado: segmentación documental; no autoriza implementación.** Organiza la evidencia y los bloqueos por el recorrido del dato. Ninguna capa está completa ni existe una capacidad marcada como **implementado objetivo**.

## Ruta de lectura

1. Leer [alcance y estado actual](../01-alcance-y-estado.md) y el [registro de decisiones](../decisiones/registro-decisiones.md).
2. Estudiar el **[modelo conceptual propuesto](../dominio/modelo-conceptual.md)** y los **[flujos propuestos del núcleo](07-flujos-del-nucleo.md)**: identidades, invariantes, tiempos, calidad, fallos y recuperación para orientar los futuros contratos; ninguno es un diseño aprobado ni implementado.
3. Revisar los **[límites modulares](06-limites-modulares.md)**, los **[requisitos no funcionales](08-requisitos-no-funcionales.md)**, la **[especificación base de entorno Docker](10-entorno-docker.md)** y los **[ADRs](../decisiones/adr/README.md)**: propiedad, dependencias, contenedores, escalabilidad, evidencia requerida y consecuencias por decisión.
4. Recorrer [1. Fuentes de datos](01-fuentes-de-datos.md) y [2. Mensajería y almacenamiento](02-mensajeria-almacenamiento.md): tienen una base común y componentes decididos, con bloqueos que impiden darlas por completas.
5. Consultar [3. Análisis](03-analisis.md) y [4. Consumo y decisiones](04-consumo-decisiones.md), junto con las **[fichas de funcionalidades](../funcionalidades/README.md)**: están en planificación; sus tecnologías y funciones no se aprueban por aparecer en `doc.md`.
6. Aplicar los [cuatro pilares transversales](05-pilares-transversales.md) a cada capa antes de convertir una propuesta en trabajo construible.
7. Resolver o acotar las [preguntas abiertas](../preguntas-abiertas.md) y conservar la evidencia enlazada; no completar vacíos por intuición.

## Vocabulario de estado

Las etiquetas no son etapas automáticas ni se excluyen entre sí. Una capacidad puede estar **delimitada** y tener partes **decididas** y otras **pendientes**.

| Etiqueta | Significado en este mapa | Lo que no demuestra |
|---|---|---|
| **observado en prototipo** | Hay evidencia acotada del camino provisional, como Firebase o la copia del firmware prototipo. | Que sea definitivo, seguro, representativo o esté validado de extremo a extremo. |
| **decidido** | El equipo aprobó explícitamente una decisión y su alcance está registrado. | Que esté implementada, configurada o que apruebe tecnologías asociadas. |
| **delimitado** | La responsabilidad, frontera o base común está explícita para orientar el diseño. | Que exista un contrato aprobado, una selección tecnológica o validación. |
| **construible** | Una porción acotada puede prepararse una vez cumplidas las precondiciones indicadas, con autorización humana posterior para implementar. | Que toda la capa esté lista ni que esta documentación autorice código o despliegue. |
| **implementado objetivo** | Se verificó operando en la arquitectura objetivo, dentro de un alcance y con evidencia explícitos. | No basta una decisión, una maqueta o el prototipo provisional. Actualmente no hay capacidades con esta etiqueta. |
| **planificado** | Es una función, investigación o alternativa candidata para trabajo posterior. | Que esté seleccionada, aprobada o comprometida como entrega. |
| **pendiente** | Falta evidencia, delimitación, validación o una decisión identificable. | No debe resolverse suponiendo la alternativa más conveniente. |

## Matriz por capacidad

| Capa | Capacidad | Estado actual | Evidencia o bloqueo principal |
|---|---|---|---|
| 1 | Telemetría y salud del prototipo | **observado en prototipo** | Inspección acotada de `/estado`, `/vivo` e `/historial`; firmware copiado, aún no analizado. |
| 1 | ESP32 y WiFi como base de adquisición | **delimitado**; detalle final **pendiente** | Son la base declarada del prototipo; modelo, consumo, topología y firmware definitivo no están cerrados. |
| 1 | RS-485/Modbus | **delimitado** como interfaz condicional; perfiles **pendientes** | Se usa cuando el equipo lo permite; faltan datasheets, mapas y convenciones por fabricante. |
| 1 | Perfiles, adaptadores y datos normalizados | Normalización **decidida** como intención; contrato **pendiente** | Deben coexistir equipos distintos sin perder campos propios ni procedencia. |
| 1 | Muestreo, agregación, heartbeat y recuperación SD | **pendiente** | Frecuencia, consumo, reloj, buffer, desbordamiento y reenvío requieren investigación y pruebas. |
| 2 | Camino provisional HiveMQ/Firebase | Firebase **observado en prototipo**; flujo HiveMQ **pendiente** | HiveMQ es placeholder; falta inspeccionar configuración y consumidores sin secretos. |
| 2 | Broker objetivo Mosquitto | **decidido**, no **implementado objetivo** | Aprobado para sustituir HiveMQ; despliegue, topics, TLS, ACL, QoS y migración pendientes. |
| 2 | Base objetivo PostgreSQL | **decidida**, no **implementado objetivo** | Modelo, migración, retención, respaldo e interoperabilidad pendientes. |
| 2 | TimescaleDB | **adoptado; edición TSL aceptada** | DEC-009: Community/TSL para agregados, retención y compresión, aceptada por DEC-027. Apache 2 o PostgreSQL simple como alternativa. No implementado. |
| 2 | Ingesta, contratos, idempotencia y reprocesamiento | Base **delimitada**; diseño **pendiente** | Python y demás tecnologías de ingesta son propuestas, no decisiones aprobadas. |
| 3 | Indicadores, modelos y detección de anomalías | **planificado**; validación **pendiente** | Requieren frontera energética, fuentes primarias, datos sincronizados y protocolo de validación. |
| 3 | Fuentes solares externas | **planificado**; selección **pendiente** | NASA POWER/Global Solar Atlas y Open-Meteo/GOES-19 son candidatos no reconciliados ni seleccionados. |
| 4 | Consulta, modos de usuario, informes y alertas | **planificado** | La presentación se difiere; primero se definen datos, estados, permisos y semántica. |
| 4 | Programación o control remoto de dispositivos | No existe en la arquitectura actual | Los dispositivos se programan físicamente en campo por personas autorizadas. Mosquitto solo aporta telemetría/estado; no hay canal de comandos para agentes. |
| Transversal | Integración, calidad del servicio, gestión y gobernanza | Responsabilidades **delimitadas**; evidencia **pendiente** | Seguridad es eje **decidido**; lectura pública de Firebase y operación objetivo requieren tratamiento. |

## Lectura del estado por capa

| Capa | Base disponible | Límite actual |
|---|---|---|
| [1. Fuentes de datos](01-fuentes-de-datos.md) | Propósito, heterogeneidad y normalización delimitados; evidencia provisional. | No hay firmware final, perfiles completos ni decisiones de adquisición/recuperación. |
| [2. Mensajería y almacenamiento](02-mensajeria-almacenamiento.md) | Mosquitto y PostgreSQL decididos; camino provisional identificado. | No están implementados; contratos, seguridad y operación siguen abiertos. |
| [3. Análisis](03-analisis.md) | Preguntas y candidatos para investigación. | Planificación: no hay modelos aprobados ni precisión validada. |
| [4. Consumo y decisiones](04-consumo-decisiones.md) | Necesidades funcionales candidatas y datos fundacionales identificados. | Planificación: UI diferida, decisiones humanas y sin canal remoto de comandos. |

La fuente de verdad para aprobaciones y vacíos sigue siendo el [registro de decisiones](../decisiones/registro-decisiones.md) y las [preguntas abiertas](../preguntas-abiertas.md). Este mapa los resume sin sustituirlos.
