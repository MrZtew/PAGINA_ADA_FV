# 1. Fuentes de datos: los sentidos del sistema

> **Estado de capa: base común delimitada, con evidencia de prototipo y bloqueos abiertos.** No está completa ni implementada en la arquitectura objetivo. Las etiquetas se interpretan según el [mapa de arquitectura](README.md).

## Propósito y frontera

La capa adquiere observaciones eléctricas, ambientales y de salud de instalaciones heterogéneas. Conserva su significado y las prepara para transporte.

Comprende equipos de campo, sensores, interfaces, perfiles de dispositivo, adquisición local y persistencia temporal. No incluye análisis, presentación ni control automático.

La programación de dispositivos es una actividad **humana, física y presencial**. Los agentes no tienen acceso físico ni canal remoto de escritura. Trabajan únicamente con telemetría y estado recibidos a través de Mosquitto.

## Evidencia del prototipo actual

| Evidencia | Alcance | Límite |
|---|---|---|
| [Firebase actual](../investigacion/firebase-actual.md) | **observado en prototipo**: telemetría viva/histórica, aliases, timestamps Unix ms, contadores Modbus y metadatos de salud. | Consulta acotada a un banco; no demuestra cadencia, sincronización, topología ni comportamiento general. |
| [Firmware y material de referencia](../../../referencias/README.md) | Copia local íntegra del firmware **prototipo, no definitivo**. | Contenido no analizado ni aprobado para reutilización; HiveMQ/Firebase pertenecen al camino provisional. |
| [Relevamiento del equipo](../03-relevamiento-inicial.md) | ESP32, WiFi y adaptación física por banco; AP cercano conectado por cable a la LAN universitaria; varios bancos y equipos distintos. | Faltan inventario, modelo de hardware, consumo medido, conectividad medida y firmware final. No se usa internet satelital para telemetría. |

Los contadores `modbus_ok`/`modbus_fail` evidencian campos de salud en la muestra. No evidencian un mapa Modbus conocido. **RS-485 y Modbus son condicionales a las interfaces de cada equipo**, no una obligación universal.

## Base común ya clara

| Elemento | Estado | Delimitación |
|---|---|---|
| Identidad | **delimitado** | Distinguir banco, dispositivo y equipo; no asumir que `banco_id` resuelve toda la identidad. |
| Perfiles de dispositivo | **delimitado**, contenido **pendiente** | Un perfil por clase/modelo de equipo debe declarar capacidades, variables y mapas; los bancos no se limitan rígidamente a ocho. |
| Adaptadores y normalización | Intención **decidida**; contrato **pendiente** | Convertir estructuras distintas a un modelo canónico versionado sin obligar a descartar extensiones del fabricante. |
| Procedencia y calidad | **delimitado** | Conservar origen, payload original cuando sea necesario, validez, no aplicabilidad y versión del adaptador. |
| Tiempo | Semántica **delimitada**, mecanismo **pendiente** | Separar observación, envío y recepción; un heartbeat no crea una medición nueva. |
| Adquisición y transmisión | Procesos **delimitados**, tasas **pendientes** | Muestreo, agregación, almacenamiento local, envío y heartbeat se deciden por separado. |

La estructura común es una intención aprobada, no un esquema JSON ya aprobado. El JSON heredado es una entrada que debe mapearse explícitamente.

## Decidido frente a propuesto

| Tema | Clasificación | Consecuencia |
|---|---|---|
| Normalizar datos de equipos distintos | **decidido** como intención | Diseñar perfiles y adaptadores; todavía no selecciona formato, librerías ni firmware. |
| ESP32 → WiFi → AP → cable/LAN universitaria | Base **delimitada** del prototipo | No convierte el hardware, la configuración o el firmware actual en diseño final aprobado. La referencia a datos satelitales solo corresponde a estimación meteorológica para análisis FV. |
| RS-485/Modbus | **delimitado** como opción condicional | Requiere mapa del fabricante, endianness, escalas, límites de lectura y pruebas por equipo. |
| Frecuencias del PDF y transmisión adaptativa | Alternativas **planificadas** | Ninguna frecuencia fija/adaptativa ni umbral está aprobado; deben compararse con una línea base. |
| SD para conservar y reenviar datos | Posibilidad **planificada**, protocolo **pendiente** | No presupone SD obligatoria ni resuelve orden, corrupción, desgaste, overflow o seguridad. |
| Heartbeat periódico | Necesidad semántica **delimitada** | Su cadencia y relación con disponibilidad siguen abiertas; no sustituye telemetría ni salud del bus. |

Las alternativas y riesgos están desarrollados en [adquisición y transmisión](../investigacion/adquisicion-y-transmision.md). Este mapa no repite su catálogo de experimentos.

## Porciones construibles y precondiciones

«Construible» identifica trabajo acotado que puede prepararse. No es autorización para programar o desplegar ahora.

| Porción | Estado | Precondiciones mínimas |
|---|---|---|
| Inventario y plantilla de perfiles | **construible** como artefacto de diseño | Inventario por banco, datasheets, mapas de registros y responsables de campo. |
| Diccionario canónico inicial y mapeo de aliases | **construible** como contrato propuesto | Diccionario del firmware, unidades, signos, enums, cero/nulo, campos obligatorios y ejemplos representativos. |
| Experimento de adquisición/transmisión | **construible** como plan de prueba | Señales y eventos prioritarios, hardware identificado, consumo medido, criterios de fidelidad y ambiente controlado. |
| Diseño de buffer y recuperación | **construible** como propuesta | Decisión sobre almacenamiento local, reloj, secuencia, capacidad, desbordamiento, reanudación y deduplicación. |
| Firmware final | **pendiente** | Requiere los contratos y decisiones anteriores, revisión del prototipo y autorización explícita; no es una porción lista. |

## Delimitaciones pendientes

- **Campos y equipos (Q-003, Q-005, Q-006, Q-018):** significado, procedencia, perfiles, aliases y capacidad objetivo.
- **Tiempo (Q-004, Q-005):** RTC/NTP, deriva, reinicio diario, comportamiento sin Internet y correlación entre bancos.
- **Unidades y signos:** sufijos, escalas, polaridad de batería, factor de potencia y contadores. No se derivan solo de nombres o muestras aisladas.
- **Adquisición (Q-012):** frecuencia de lectura, agregación, envío, heartbeat y eventos por señal.
- **Recuperación (Q-007, Q-009, Q-013):** secuencia, reenvíos, duplicados, eventos durables y protocolo SD.
- **Seguridad y acceso (Q-001):** minimización de datos, credenciales y clasificación antes de ampliar captura.

El detalle y la evidencia requerida se mantienen en [preguntas abiertas](../preguntas-abiertas.md).

## Fuera de alcance

- Escribir firmware final, modificar dispositivos o ejecutar control de cargas/inversores.
- Declarar consumo, autonomía, exactitud o disponibilidad sin mediciones.
- Interpretar códigos de estado o polaridades sin documentación autoritativa.
- Incorporar dron, mapa 3D o presentación como requisito de adquisición.
- Publicar el material de referencia antes de revisar secretos, datos sensibles y licencias.

## Controles transversales relevantes

| Pilar | Control mínimo a delimitar antes de construir |
|---|---|
| Integración | Perfiles versionados, compatibilidad de contratos y adaptadores por fabricante. |
| Calidad del servicio | Frescura por tipo de dato, cortes, reintentos, recuperación y consumo medido. |
| Gestión de sistemas | Identidad, configuración, versión de firmware, actualización y diagnóstico sin exponer secretos. |
| Gobernanza del dato | Unidades, signos, calidad, procedencia, retención local y conservación del original cuando aplique. |

La aplicación de estos controles a las demás capas se resume en [pilares transversales](05-pilares-transversales.md).
