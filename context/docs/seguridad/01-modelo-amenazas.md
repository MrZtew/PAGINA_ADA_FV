# Modelo de amenazas propuesto

> **Estado: propuesta 0.1; no aprobada ni implementada.** Delimita activos, actores, fronteras y amenazas para revisión humana. No demuestra que exista un control habilitado. La línea base de seguridad y su vocabulario se describen en el [índice de seguridad](README.md); los requisitos citados se mantienen en el [registro SEC](02-registro-seguridad.md).

## 1. Alcance y supuestos

El modelo cubre el prototipo Firebase/HiveMQ, la arquitectura objetivo ESP32 → WiFi → AP → LAN universitaria → Mosquitto → ingesta → PostgreSQL → API, la integración institucional futura y el trabajo de agentes sobre el repositorio.

Mosquitto, PostgreSQL y TimescaleDB están decididos, pero no implementados. HiveMQ es el placeholder actual y la edición TSL de TimescaleDB está aceptada (DEC-027). La red de campo llega por cable desde cada AP a la infraestructura universitaria: **no es una red satelital**. La irradiancia satelital pertenece únicamente a fuentes externas de análisis. No existe una ruta remota de comandos, control o programación hacia dispositivos (DEC-008); cualquier intervención es humana, física, presencial y documentada.

No se fijan umbrales, frecuencias, tamaños, periodos ni objetivos numéricos. Esos valores requieren una decisión y evidencia propias.

## 2. Activos

| Activo | Qué debe protegerse | SEC relacionados | Estado |
|---|---|---|---|
| Telemetría, eventos, heartbeats y derivados | Autenticidad, integridad, procedencia, disponibilidad y significado temporal; una señal de comunicación no prueba salud física. | SEC-004, SEC-010, SEC-023 | **Propuesto** |
| Credenciales de dispositivo | Confidencialidad, unicidad, alta, rotación, revocación y vínculo con la identidad autenticada. | SEC-004, SEC-005, SEC-009 | **Propuesto** |
| Credenciales de broker, base de datos y servicios | Mínimo privilegio, separación de roles, custodia, rotación y revocación. | SEC-007, SEC-008, SEC-009, SEC-011 | **Propuesto** |
| Acceso a API y decisiones de autorización | Autenticación, autorización por recurso, minimización y separación entre proyecciones públicas e internas. | SEC-012, SEC-013, SEC-015 | **Propuesto** |
| Datos Firebase y reglas de acceso | Clasificación, exposición transitoria, procedencia y campos permitidos; la lectura anónima observada se trata como exposición existente. | SEC-012, SEC-014 | **Abierto**: Q-001 y OPEN-010 |
| Configuración, perfiles, ACL, políticas y referencias a secretos | Integridad, versión, vigencia, aprobación y separación entre parámetros y valores secretos. | SEC-002, SEC-009, SEC-019 | **Propuesto**; la programación física está decidida |
| Firmware de referencia y material del prototipo | Procedencia, integridad, revisión de secretos y tratamiento como entrada no confiable; no es firmware definitivo. | SEC-018, SEC-020, SEC-021 | **Propuesto** |
| Instalaciones físicas, sensores, ESP32, AP y medios locales | Prevención de manipulación, intervención autorizada, evidencia de mantenimiento y continuidad de la medición. | SEC-002, SEC-018, SEC-019 | **Decidido** el modo de intervención; protecciones propuestas |
| Ubicación, sitio, topología y metadatos de red | Minimización, clasificación y control de inferencias sobre instalaciones y red interna. | SEC-012, SEC-014, SEC-015 | **Abierto**: clasificación Q-001 |

## 3. Actores

| Actor | Capacidad considerada | Tratamiento |
|---|---|---|
| Dispositivo, sensor o ESP32 legítimo | Mide y publica telemetría/estado dentro de su identidad y alcance. | No se confía solo en el ID declarado en el payload. |
| Atacante en la red local | Observa, interrumpe o intenta reutilizar accesos y moverse lateralmente. | Se considera dentro del modelo, no un supuesto imposible por ser LAN universitaria. |
| AP malicioso o comprometido (*rogue AP*) | Induce asociación, intercepta conexiones o altera el tránsito. | El modo WiFi y su validación permanecen abiertos. |
| Intruso físico | Manipula sensores, cableado, ESP32, AP, almacenamiento local o configuración. | La presencia física autorizada no elimina el riesgo de acceso no autorizado. |
| Usuario público o consumidor de API | Consulta recursos permitidos y puede manipular identificadores, filtros y rutas. | Se aplica autorización de servidor y minimización. |
| Insider o administrador | Opera credenciales, configuración, despliegues, respaldos o aprobaciones. | Requiere mínimo privilegio, separación de funciones y auditoría. |
| Sistema institucional | Intercambia datos y puede exponer los crudos por API; puede fallar o quedar comprometido. | No es fuente de verdad implícita ni condición operativa del núcleo; la Universidad responde por sus crudos (DEC-012). |
| Cadena de suministro | Aporta imágenes, dependencias, firmware, herramientas o contenido comprometido. | Versión, licencia e integridad deben verificarse antes de admisión. |
| Agente LLM | Lee contenido no confiable e invoca herramientas con permisos delegados. | Prompts y skills no son fronteras; no recibe ruta ni credenciales de escritura a campo. |

## 4. Fronteras de confianza

| ID | Frontera | Cambio de confianza y control esperado | Estado |
|---|---|---|---|
| **TB-1** | Sensor ↔ ESP32 | El dato físico y el bus local ingresan al productor; se conservan perfil, calidad y evidencia de manipulación o fallo. | **Propuesto** |
| **TB-2** | ESP32 ↔ AP WiFi | Asociación inalámbrica, credenciales de dispositivo y resistencia a AP malicioso; el modo concreto está abierto. | **Propuesto** |
| **TB-3** | AP ↔ LAN universitaria | Paso por cable a una red administrada por terceros; segmentación y rutas permitidas no se presuponen. | **Propuesto** |
| **TB-4** | Productor ↔ Mosquitto | Autenticación, vínculo identidad–tema, ACL, integridad y ausencia de topics de comandos. | **Propuesto**; DEC-008 aprobada |
| **TB-5** | Broker ↔ ingesta | Credencial y canal del consumidor, suscripciones mínimas, reconexión y evidencia sin secretos. | **Propuesto** |
| **TB-6** | Ingesta ↔ PostgreSQL | Rol de base con mínimo privilegio, secretos, idempotencia y protección de respaldos. | **Propuesto** |
| **TB-7** | PostgreSQL ↔ API | La API consume modelos de lectura autorizados, no tablas internas arbitrarias. | **Propuesto** |
| **TB-8** | API ↔ usuarios | Autenticación/autorización, proyección mínima, errores y salud sin revelar topología. | **Propuesto** |
| **TB-9** | Núcleo ↔ institución | Contrato anticorrupción, dirección, autenticación, minimización, consulta de crudos de solo lectura y fallo aislado. | Independencia y responsabilidad del crudo **aprobadas** (DEC-012); diseño **abierto** |
| **TB-10** | Agentes ↔ repositorio/herramientas | Sandbox, permisos, egress, revisión humana y tratamiento del contenido como datos no confiables. | **Propuesto**; guardrails no habilitados |
| **TB-11** | Acceso físico | Persona autorizada presente, procedimiento, alcance y registro de mantenimiento. | **Decidido** por DEC-008; evidencia pendiente |
| **TB-12** | Firebase ↔ Internet público | Lectura anónima observada, exposición de campos y decisión transitoria de acceso. | **Abierto**: Q-001 y OPEN-010 |

## 5. Amenazas y trazabilidad

El estado describe el tratamiento documental de la amenaza, no su ocurrencia ni la eficacia de una defensa. «Sin enforcement» significa que no se ha demostrado un control técnico habilitado.

| ID | Amenaza | Frontera | SEC | Estado actual |
|---|---|---|---|---|
| **TM-01** | Manipulación de sensor, bus o cableado que introduce valores engañosos o pérdida de evidencia. | TB-1 | SEC-018, SEC-023 | **Propuesto**; intervención presencial decidida, detección sin enforcement |
| **TM-02** | Suplantación de dispositivo o reutilización de credenciales en la asociación WiFi. | TB-2 | SEC-004, SEC-005 | **Propuesto**; modo WiFi abierto |
| **TM-03** | Un AP malicioso captura credenciales, redirige tráfico o altera la conexión del ESP32. | TB-2 | SEC-005, SEC-008 | **Propuesto**; controles no habilitados |
| **TM-04** | Movimiento lateral o acceso a servicios no destinados al productor desde la LAN universitaria. | TB-3 | SEC-006 | **Propuesto**; segmentación y reglas de red pendientes Q-020 |
| **TM-05** | Un productor publica como otro banco/dispositivo o fuera de sus topics autorizados. | TB-4 | SEC-004, SEC-007 | **Propuesto**; ACL especificadas, no habilitadas |
| **TM-06** | Un agente, backend o integración intenta introducir comandos, configuración o programación remota. | TB-4 | SEC-002 | Frontera **aprobada** por DEC-008; G-2 corregido en 02 §2, pendiente verificación independiente; enforcement pendiente |
| **TM-07** | Compromiso del canal o credenciales entre broker e ingesta, con lectura o publicación indebida. | TB-5 | SEC-008, SEC-009 | **Propuesto**; mecanismo concreto abierto |
| **TM-08** | Reinyección, alteración o suplantación de mensajes con validez sintáctica pero sin autenticidad de aplicación. | TB-4 | SEC-010 | **Decidido para v1 (`DEC-022`)**: TLS + credencial única + ACL + `payload_sha256` + `boot_id`/`sequence`; firma/HMAC diferida con riesgo residual asumido (G-6 cerrado en texto) |
| **TM-09** | Uso excesivo del rol de ingesta o exposición de credenciales de PostgreSQL. | TB-6 | SEC-009, SEC-011 | **Propuesto**; PostgreSQL no desplegado |
| **TM-10** | Acceso directo a persistencia interna o lectura de datos fuera del contrato de modelos de lectura. | TB-7 | SEC-011, SEC-013 | **Propuesto**; sin API/backend objetivo |
| **TM-11** | Manipulación de `bank_id`, filtros o rutas para consultar otro banco o recurso no autorizado. | TB-8 | SEC-013 | **Propuesto**; autorización concreta pendiente |
| **TM-12** | Exposición pública de IP, MAC, SSID, identificadores de AP, ubicación o metadatos que revelan instalaciones. | TB-8, TB-12 | SEC-012, SEC-014 | **Abierto**; G-1 corregido, pendiente verificación; clasificación Q-001/OPEN-010 |
| **TM-13** | `/health`, errores o metadatos revelan dependencias, rutas, direcciones o topología interna. | TB-8 | SEC-015 | **Propuesto**; G-5 corregido, pendiente verificación independiente |
| **TM-14** | La institución propaga errores, acopla identidades o detiene el núcleo por indisponibilidad o reconciliación defectuosa. | TB-9 | SEC-003, SEC-016 | Independencia **aprobada**; contrato **abierto** en G-4 |
| **TM-15** | Suplantación o abuso de credenciales institucionales y exfiltración por un flujo externo. | TB-9 | SEC-009, SEC-017 | **Abierto**; autenticación pendiente Q-008/OPEN-006 |
| **TM-16** | Intruso o personal no autorizado modifica físicamente firmware, sensores, AP, medios o configuración. | TB-11 | SEC-018, SEC-019 | Modo presencial **aprobado**; procedimiento y aprobadores pendientes |
| **TM-17** | Insider elude separación de funciones, aprueba su propio cambio o borra evidencia de administración. | TB-10, TB-11 | SEC-019, SEC-023 | **Abierto** para responsables Q-017 (resuelto por DEC-026); auditoría propuesta |
| **TM-18** | Prompt injection en archivos, web, issues o salidas induce al agente a exfiltrar secretos o invocar herramientas fuera de alcance. | TB-10 | SEC-009, SEC-020 | **Propuesto**; guardrails especificados, no habilitados |
| **TM-19** | Imagen, dependencia o herramienta maliciosa/sustituida ingresa sin versión e integridad verificables. | TB-10 | SEC-021 | **Decidido en regla (`DEC-023`)**: digests `@sha256`, lockfiles y SPDX exigidos en `02`/`04`/`10-entorno-docker.md` (G-3 cerrado en texto); enforcement CI pendiente |
| **TM-20** | Respaldos, logs, exportaciones o datos Firebase revelan secretos, ubicación o información sensible y persisten sin gobierno. | TB-6, TB-12 | SEC-014, SEC-022, SEC-023 | **Abierto** para clasificación y cifrado de respaldos; retención propuesta |
| **TM-21** | Ataques web en navegador (XSS, CSRF, robo de sesión/cookie, clickjacking o ausencia de TLS/cabeceras) comprometen sesiones o vistas de usuario/experto. | TB-8 | SEC-024, SEC-025, SEC-026, SEC-027 | **Propuesto** en [06 · Ciberseguridad página web](06-ciberseguridad-pagina-web.md); UI diferida |
| **TM-22** | Carga de PDFs técnicos maliciosos o falsificados (`DEC-019`) explota el parser, sirve contenido activo o envenena perfiles sin revisión humana. | TB-8 | SEC-029 | **Propuesto** en [06 · Ciberseguridad página web](06-ciberseguridad-pagina-web.md); biblioteca diferida |
| **TM-23** | El bundle frontend o las cabeceras de caché filtran credenciales, rutas internas, respuestas autenticadas o endpoints no públicos en el repositorio (`DEC-017`, `DEC-030`). | TB-8, TB-10 | SEC-028, SEC-015 | **Propuesto** en [06 · Ciberseguridad página web](06-ciberseguridad-pagina-web.md) |
| **TM-24** | Abuso de WebSockets/SSE, `CORS` permisivo o falta de límites de tasa satura la API/página o filtra flujos en vivo a orígenes no autorizados. | TB-8 | SEC-027, SEC-030, SEC-011 | **Propuesto** en [06 · Ciberseguridad página web](06-ciberseguridad-pagina-web.md); límites en `Q-021` |

## 6. Cobertura y límites

- Toda TB-1–TB-12 tiene al menos una amenaza registrada. El cumplimiento de contratos y los gaps se contrastan por separado en [03 · Cumplimiento de contratos](03-cumplimiento-contratos.md), y los controles específicos del navegador/página web en [06 · Ciberseguridad página web](06-ciberseguridad-pagina-web.md).
- **SEC-001** es un requisito meta sobre mantener y versionar este modelo; no corresponde a una amenaza concreta y por eso no aparece en la columna SEC de la tabla TM. Los demás SEC se vinculan al menos a una amenaza.
- SEC-002, SEC-003 y SEC-018 recogen decisiones aprobadas; sus mecanismos y evidencias no se declaran implementados.
- WiFi, integridad de aplicación, clasificación, acceso Firebase, autenticación institucional, cifrado de respaldos y responsables requieren decisiones humanas explícitas.
- La revisión independiente definida en [05 · Revisión integral](../contratos/05-revision-integral.md) debe comprobar que cada frontera conserva al menos un control propuesto o una decisión abierta registrada; no hereda las conclusiones de este documento como evidencia.
