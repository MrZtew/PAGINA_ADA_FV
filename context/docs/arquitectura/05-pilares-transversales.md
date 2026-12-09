# Pilares transversales

> **Estado: responsabilidades delimitadas, con seguridad decidida como eje y evidencia de aplicación pendiente.** Los pilares atraviesan las cuatro capas. No forman una quinta etapa ni certifican que alguna capa esté completa.

## Aplicación a cada capa

| Pilar | 1. Fuentes | 2. Mensajería/almacenamiento | 3. Análisis | 4. Consumo/decisiones |
|---|---|---|---|---|
| **Integración** | Perfiles, adaptadores y contratos por equipo. | Topics, esquemas, ingesta, PostgreSQL e integración institucional. | Entradas, versiones de modelo y fuentes externas. | Contratos de consulta, permisos y compatibilidad. |
| **Calidad del servicio** | Consumo, frescura, cobertura, cortes y recuperación. | Disponibilidad, latencia, duplicados, backpressure, replay y seguridad. | Reproducibilidad, cobertura, incertidumbre y tiempo de cálculo. | Frescura, errores, degradación de vistas y semántica de alertas. |
| **Gestión de sistemas** | Identidad, configuración, firmware, actualización y diagnóstico. | Despliegue, monitoreo, secretos, actualizaciones, backup y restauración. | Versiones, dependencias, ejecución, reprocesamiento y bitácora. | Configuración, publicación, monitoreo y soporte diferidos con la UI. |
| **Gobernanza del dato** | Unidades, signos, calidad, procedencia y retención local. | Validación, acceso, retención, originalidad y reconciliación. | Linaje, supuestos, particiones de validación y trazabilidad de métricas. | Clasificación, permisos, interpretación, conservación y trazabilidad de decisiones. |

Estas celdas son controles que deben delimitarse y probarse. No son afirmaciones de controles ya operativos.

## Estado y evidencia pendiente

| Pilar | Estado actual | Evidencia o decisión pendiente |
|---|---|---|
| Integración | Base **delimitada**; normalización **decidida** como intención e independencia/conexión institucional **decidida** como restricción. | Contratos versionados, perfiles, compatibilidad, dirección de flujo institucional, fuente de verdad, autenticación y manejo de errores (Q-006, Q-008). |
| Calidad del servicio | Requisito **delimitado**; objetivos **pendientes**. | Latencia/frescura por consumidor, cortes, recuperación, consumo, capacidad, RTO/RPO y pruebas; seguridad incluida abajo (Q-012–Q-015). |
| Gestión de sistemas | Docker en servidor universitario como intención declarada; operación **pendiente**. | Recursos, red, TLS/DNS, secretos, responsables, monitoreo, actualizaciones, backup y restauración probada (Q-015, Q-017). |
| Gobernanza del dato | Necesidad **delimitada**; contratos y políticas **pendientes**. | Diccionario, calidad, procedencia, clasificación, retención, acceso, linaje, reprocesamiento y conservación (Q-001, Q-003–Q-011). |

El registro normativo está en [decisiones](../decisiones/registro-decisiones.md) y la evidencia requerida en [preguntas abiertas](../preguntas-abiertas.md).

## Seguridad como control transversal

La seguridad es un eje **decidido** (DEC-005), no un control ya implementado. Debe incluirse en diseño y revisión de cada capa:

| Punto | Controles a delimitar | Evidencia actual y límite |
|---|---|---|
| Dispositivos y campo | Identidad, credenciales, almacenamiento seguro, puertos/interfaces y programación únicamente humana, física y presencial. Sin canal remoto de escritura; agentes limitados a telemetría/estado vía Mosquitto. | Firmware prototipo copiado pero no analizado; no se presume seguridad ni reutilización. |
| Broker e ingesta | Autenticación, autorización por topic, TLS, ACL, secretos, validación y límites de abuso. | HiveMQ es placeholder sin configuración inspeccionada; Mosquitto está decidido pero no implementado. |
| Bases y datos | Mínimo privilegio, clasificación, minimización, cifrado, auditoría, backup y acceso de transición. | Firebase permitió lectura anónima en una inspección acotada. |
| Analítica y consumo | Autorización, exposición de metadatos, validación de entradas y protección de informes/salidas. | Funciones planificadas; roles y datos públicos pendientes. |
| Integración institucional | Frontera de confianza, red, identidades, fuente de verdad y fallo independiente. | Conexión requerida con independencia, contrato aún desconocido. |

### Hallazgo de lectura pública en Firebase

La inspección registró **lectura anónima habilitada** en Firebase Realtime Database. No se intentó escritura, elusión de controles ni exportación masiva. Lo publicado debe tratarse como accesible hasta decidir clasificación y reglas. También se observó un campo de IP privada, cuyo valor no se reproduce.

Este mapa no incluye endpoints, credenciales, tokens, IPs ni otros secretos. El alcance y las cautelas están en [Firebase actual](../investigacion/firebase-actual.md); Q-001 y OPEN-010 mantienen pendiente el tratamiento. Documentar el hallazgo no autoriza cambios en la base viva.

## Controles mínimos antes de declarar una porción construible

| Control | Evidencia esperada |
|---|---|
| Contrato y propietario | Versión, compatibilidad, validación, errores y aprobador por especialidad. |
| Amenaza y fallo | Riesgo, punto de aplicación, comportamiento seguro ante fallo y excepción autorizada. |
| Calidad y observabilidad | Métricas, frescura, huecos, duplicados, procedencia y diagnóstico sin filtrar secretos. |
| Recuperación | Backup/buffer según corresponda, restauración o replay, reconciliación y prueba con datos tardíos. |
| Gobierno | Clasificación, permisos, retención, linaje y registro de cambios/reprocesamiento. |
| Revisión humana | Aprobación explícita para contratos, ecuaciones, migraciones, seguridad y efectos externos. |

Cumplir una fila no elimina los bloqueos de las demás. Las capas 1 y 2 conservan pendientes aunque tengan base común. Las capas 3 y 4 permanecen en **planificado**. Volvé al [mapa de arquitectura](README.md) para consultar el estado por capacidad.
