# Preguntas abiertas y evidencia requerida

> **Uso:** este registro evita que los futuros agentes resuelvan ambigüedades por intuición. Prioridad P0: bloquea contratos o seguridad del núcleo. P1: necesaria para arquitectura detallada. P2: puede diferirse sin impedir la base.

## P0 — núcleo, datos y seguridad

| ID | Pregunta | Evidencia o decisión necesaria |
|---|---|---|
| Q-001 | ¿Qué datos de Firebase pueden ser públicos? | Confirmado como placeholder de pruebas internas (`DEC-019`); antes de cualquier dato real, clasificar y cerrar lectura anónima |
| Q-002 | ¿Cuál es el flujo provisional completo? | Diagrama y configuración sanitizada ESP32 → HiveMQ → consumidor/Firebase; Mosquitto queda como destino no implementado |
| Q-003 | ¿Qué significa exactamente cada campo? | Modelo JSON definitivo aún abierto (S37). Diccionario oficial de claves/aliases, tipos, unidades, signos, enums, cero/nulo y obligatoriedad validado con datasheets (prototipo SRNE analizado aparte sin datasheet) |
| Q-004 | ¿Cómo se generan los timestamps? | **Dirección decidida por DEC-014:** reprogramar ESP32 con NTP LAN + `America/Bogota` (UTC-5) para contadores diarios, conservando UTC en BD. Falta definir comportamiento ante fallo de NTP y reinicio real del inversor |
| Q-005 | ¿Qué datos son reales y de qué equipos? | Procedencia del histórico, inventario por banco, modelos de inversores y condiciones de captura |
| Q-006 | ¿Cómo se normalizan equipos diferentes sin perder información? | **Acotado por DEC-013:** los ESP32 entregan un JSON común uniforme. Faltan el modelo JSON definitivo, perfiles por fabricante y topología eléctrica |
| Q-007 | ¿Cómo se deduplican vivo, historial y reenvíos? | **Dirección decidida por DEC-014:** el firmware en campo emitirá `boot_id` + `sequence`. Falta cerrar formato exacto, `message_id` y pruebas de reinicio/colisión |
| Q-008 | ¿Cómo se conecta el proyecto con la base institucional y su API de crudos? | Dirección de flujo, contrato, autenticación, alcance, red, fuente de verdad, límites, disponibilidad y fallo sin dependencia operativa (DEC-012) |
| Q-009 | ¿Qué eventos deben persistir aunque su visualización se defina después? | Catálogo inicial, durabilidad, latencia, deduplicación y acuse; no confundir evento con alerta visual |

## P1 — arquitectura y operación

| ID | Pregunta | Evidencia o decisión necesaria |
|---|---|---|
| Q-010 | ¿PostgreSQL solo o PostgreSQL con TimescaleDB? | **Cerrada por DEC-009 y DEC-027:** TimescaleDB adoptado con edición Community/TSL aceptada. Falta benchmark/capacidad en el servidor (Q-011/Q-015) |
| Q-011 | ¿Qué retención se aplica a crudos, minuto, histogramas, agregados y eventos? | **Línea base decidida por DEC-016:** detalle 5 s por 90 días (hasta 1 año tras benchmark), agregados multianuales y cuarentena 30 días. Faltan histogramas, eventos, respaldos y RTO/RPO (Q-015) |
| Q-012 | ¿Muestreo y envío fijos o adaptativos? | **Decidido para v1 por DEC-010 y DEC-015:** muestreo y envío fijos cada 5 s como línea base; el modo adaptativo queda diferido hasta medir necesidad |
| Q-013 | ¿La SD es obligatoria y qué protocolo de recuperación tendrá? | **Decidido para v1 por DEC-015:** tarjeta SD diferida a fase posterior; v1 opera con manejo básico en RAM. Cuando se incorpore SD, requerirá protocolo de orden, desgaste, overflow y seguridad |
| Q-014 | ¿Qué latencia y frescura exige cada consumidor? | Tabla por diagnóstico, analítica, informe y presentación; no una cifra única |
| Q-015 | ¿Qué requisitos tiene el servidor universitario? | Docker, CPU/RAM/disco, red, TLS, DNS, secretos, respaldo, actualizaciones y responsables |
| Q-016 | ¿Qué visibilidad y licencia tendrá el repositorio? | **Cerrada por `DEC-025`:** repositorio privado de uso institucional (`DEC-030`) y código propio en dominio público (`LICENSE`, Unlicense). Sin conflicto con la TSL de TimescaleDB, usada como servicio externo y no relicenciada; la licencia TSL está aceptada (`DEC-027`). |
| Q-017 | ¿Quién aprueba cada clase de cambio? | **Cerrada por `DEC-026`:** los 2 responsables aprueban por instrucción explícita; los agentes operan GitHub solo bajo esa instrucción y nunca autoaprueban. Las clases de `AGENTS.md` §7 conservan la exigencia de instrucción explícita |
| Q-018 | ¿Cuántos bancos y equipos debe soportar el modelo? | Capacidad objetivo y perfiles; evitar límite rígido de ocho sin perder el caso inicial |
| Q-019 | ¿Qué autenticidad e integridad de aplicación exigen los mensajes además del transporte TLS y la identidad autenticada? | **Resuelta para v1 por DEC-022 (cierra G-6 en texto):** TLS + credencial única por dispositivo + ACL identidad-tema + `payload_sha256` + `boot_id`/`sequence`; firma/HMAC por mensaje diferida con riesgo residual asumido (SEC-010) |
| Q-020 | ¿Qué modo de seguridad WiFi, administración de claves y reglas de acceso a la LAN universitaria usan los AP y los ESP32? | Modo de autenticación, custodia de claves, comportamiento ante AP no reconocido y matriz origen-destino-acción (SEC-005, SEC-006) |
| Q-021 | ¿Qué límites de tasa, tamaño y abuso tendrán broker, ingesta y API? | Valores, qué se limita por identidad o IP, backpressure, respuesta ante exceso y evidencia de pruebas (SEC-011, RNF-FIA-03) |
| Q-022 | ¿Qué modelo de autorización y roles por recurso regirá la API y la integración? | **Acotada por `DEC-033`:** anónimo solo `/health`; usuario autenticado lee agregados continuos; experto lee todo, analiza y configura; administrador gestiona desde Django admin. Crudos: API institucional para histórico y buffer local acotado para cálculos. Faltan el mecanismo de autenticación y los valores de cuota (`Q-021`) |

## P2 — consumo y presentación

Estas decisiones pueden esperar, siempre que el núcleo conserve los datos necesarios:

- Indicador público de disponibilidad y modos resumen/detallado/experto.
- Identidad visual y diseño del dashboard desde cero.
- Mapa 2.5D/3D, dron y fotogrametría como proyecto aparte.
- Catálogo final de gráficas, personalización y formato visual de alertas.
- Informes bilingües; por ahora la documentación aprobada es en español.

## Preguntas que investiga la arquitectura, no el equipo

Las siguientes se resolverán con fuentes primarias y análisis, salvo que requieran una decisión posterior:

- Capacidades y límites de Open-Meteo, GOES-19, pvlib, Mosquitto, PostgreSQL/TimescaleDB y RdTools.
- Patrones de versionado JSON/OpenAPI y compatibilidad MQTT.
- Controles efectivos para agentes: esquemas, CI, reglas de repositorio, permisos, pruebas y revisión.
- Alternativas de muestreo/transmisión y diseño de experimentos.
- Comparación de estrategias de retención, agregación y reprocesamiento.
