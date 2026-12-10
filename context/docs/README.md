# Índice documental

La documentación se organiza por evidencia y decisiones. No se organiza por componentes de software que todavía no existen.

**Si solo tenés un minuto:** leé [estado-actual.md](estado-actual.md). Resúme qué está decidido y qué falta.

## Entrada principal: arquitectura

**[Mapa de arquitectura segmentada](arquitectura/README.md):** cuatro capas y cuatro pilares transversales, con estado por capacidad, evidencia y bloqueos. Las capas 1 y 2 tienen base común y componentes decididos, pero no están completas. Las capas 3 y 4 permanecen en planificación.

## Fundamentos propuestos del núcleo

- **[Modelo conceptual del dominio](dominio/modelo-conceptual.md):** entidades, identidades, tiempo, unidades, calidad, procedencia e invariantes para futuros contratos y migraciones. Es un modelo propuesto, no un esquema aprobado.
- **[Flujos del núcleo](arquitectura/07-flujos-del-nucleo.md):** recorrido provisional y objetivo, responsabilidades, fallos, recuperación, idempotencia y escenarios de aceptación. Son flujos propuestos, sin despliegue ni garantías de extremo a extremo.
- **[Límites modulares](arquitectura/06-limites-modulares.md):** nueve módulos con propiedad de datos, dependencias, efectos prohibidos, fallos y puntos de extensión. Es un monolito modular candidato; Django/DRF están decididos por `DEC-028`.
- **[Requisitos no funcionales](arquitectura/08-requisitos-no-funcionales.md):** catálogo de requisitos verificables para seguridad, fiabilidad, capacidad, operación, compatibilidad y gobernanza. Los objetivos numéricos siguen abiertos salvo evidencia.
- **[Fundamentos de funcionalidades](funcionalidades/README.md):** seis fichas con entradas, salidas, estados, permisos, fallos y aceptación. Cubren telemetría, análisis, disponibilidad, diagnóstico, informes y biblioteca técnica.
- **[Architecture Decision Records](decisiones/adr/README.md):** seis ADRs propuestos o aprobados según decisiones existentes. Ninguno demuestra implementación.
- **[Contratos](contratos/README.md):** inventario y reglas de compatibilidad. La [semántica base](contratos/00-semantica-base.md) y los contratos `01`–`04` están aprobados en su línea base normativa (`DEC-021`–`DEC-024`). Mantienen abiertos el JSON definitivo (`DEC-018`), los datasheets (`DEC-019`), los umbrales y roles, y la API institucional (`G-4`). Ninguno está implementado todavía.
- **[Skills del proyecto](../skills/README.md):** catálogo delimitado de experiencia orientativa bajo demanda. Las skills no son guardrails ni conceden permisos.

## Documentos disponibles

| Documento | Función | Estado |
|---|---|---|
| [Mapa de arquitectura](arquitectura/README.md) | Fuentes, mensajería/almacenamiento, análisis, consumo y controles transversales | Segmentado; sin implementación objetivo y con bloqueos abiertos |
| [Forma de tabla: ancha vs estrecha](arquitectura/09-forma-de-tabla-comparacion.md) | Comparación de modelos físicos con peso medido/estimado, operaciones y criterios | Propuesta; decisión abierta |
| [Entorno Docker (propuesta 0.1)](arquitectura/10-entorno-docker.md) | Topología de contenedores, digests `@sha256`, TSL, redes, secretos y límites | Propuesta para agentes; despliegue pendiente (`Q-015`) |
| [Ventana de datos y consumo histórico](arquitectura/11-ventana-de-datos-y-consumo-historico.md) | Tres temperaturas de datos y uso de la API institucional | Propuesta; depende de `Q-015` y `G-4` |
| [Flujo de un agente desplegado](06-flujo-de-agentes.md) | Etapas, reglas, paradas y evidencia mínima | Propuesto y vinculante para agentes |
| [Declaración de intenciones](00-declaracion-de-intenciones.md) | Propósito, límites y estados normativos | Marco vigente |
| [Alcance y estado actual](01-alcance-y-estado.md) | Qué existe y qué queda fuera | Inicial |
| [Inventario de evidencia](02-inventario-evidencia.md) | Trazabilidad del PDF y sus figuras | Inicial |
| [Registro de fuentes](fuentes/registro-fuentes.md) | Fuentes recibidas y por investigar | Iniciado |
| [Relevamiento inicial](03-relevamiento-inicial.md) | Respuestas del equipo, decisiones y artefactos pendientes | Completado; contiene pendientes |
| [Plan de fundación semanal](04-plan-semana.md) | Secuencia para habilitar futuros agentes sin construir el core | Vigente |
| [Hoja de ruta de agentes](04-hoja-de-ruta-agentes.md) | Coordinación de 2 devs + multimodelo en repositorio privado institucional y puerta pre-GitHub (`DEC-017`, `DEC-030`) | Propuesta operativa |
| [Informe de verificación T6](05-informe-verificacion.md) | Auditoría de enlaces, estados, trazabilidad y cobertura actual | Base verificada en su momento; superada por la revisión integral T17 |
| [Seguridad: modelo de amenazas, registro y cumplimiento](seguridad/README.md) | Amenazas por frontera, 23 requisitos de seguridad contrastados con DEC y contratos | Propuesto; cumplimiento parcial con brechas abiertas |
| [Informe de revisión integral](seguridad/05-revision-independiente.md) | Ejecución de C1–C7 (`RI-2026-12-08-C`) sobre contratos, DEC, seguridad y enlaces | Veredicto `no apto` por `G-3`, `G-4`, `G-6` |
| [Ciberseguridad de la página web](seguridad/06-ciberseguridad-pagina-web.md) | Criterios `SEC-024`–`SEC-030`: TLS/cabeceras, sesión, XSS/CSRF/CORS, PDFs y WebSockets | Propuesta `0.1`; UI diferida |
| [Revisión integral (contrato 05)](contratos/05-revision-integral.md) | Criterios de verificación independiente de coherencia y seguridad | Propuesto 0.1 |
| [Registro de decisiones](decisiones/registro-decisiones.md) | Decisiones aprobadas, dirección declarada y asuntos abiertos | En evolución |
| [Preguntas abiertas](preguntas-abiertas.md) | Vacíos P0/P1/P2 y evidencia requerida | En evolución |
| [Firebase actual](investigacion/firebase-actual.md) | Estructura, tiempo, calidad y seguridad de la base provisional | Observación acotada |
| [Migración Firebase → PostgreSQL](migracion/firebase-a-postgresql.md) | Comportamiento del placeholder, calidad observada, modelo relacional, variante TimescaleDB y estrategia de corte | Análisis propuesto; migración no ejecutada |
| [Registro de problemas de Firebase](migracion/registro-problemas-firebase.md) | 45 ítems FB con severidad, estado, regla de admisión y pruebas de aceptación | Registro propuesto para el constructor |
| [Evaluación TimescaleDB](investigacion/timescaledb.md) | Licencias, funciones, operación y comparación con PostgreSQL | Investigado; TimescaleDB adoptado por DEC-009 con TSL aceptada (DEC-027) |
| [Capacidad para 5 s multianual](investigacion/capacidad-5s.md) | Volumen estimado compacto y normalizado, implicaciones de retención y evidencia faltante | Estimación de orden de magnitud, no medición |
| [Fuentes solares y validación](investigacion/fuentes-solares-y-validacion.md) | Open-Meteo/GOES-19, NASA POWER, Global Solar Atlas, pvlib, RdTools y protocolo propuesto | Investigado; proveedor/modelo y validación local pendientes |
| [MQTT, Mosquitto y controles](investigacion/mqtt-mosquitto-controles.md) | Semántica MQTT 5, capacidades Mosquitto 2.x y controles de ingesta/operación/migración | Investigado; sin configuración aprobada ni garantías de extremo a extremo |
| [Mecanismos de control](investigacion/mecanismos-de-control.md) | Matriz riesgo-control para agentes, repositorio, infraestructura y contratos | Insumo investigado para T4; no es AGENTS.md/GUARDRAILS.md final |
| [Referencias locales](../../referencias/README.md) | USB con firmware prototipo y material asociado | Copia verificada; excluida de Git |
| [Prototipo USB: firmware y exportación](investigacion/prototipo-firmware-y-datos.md) | Variantes ESP32, mapa SRNE observado, tiempo, aliases y verificación de 426 registros | Observación de prototipo; sin datasheet oficial |
| [Adquisición y transmisión](investigacion/adquisicion-y-transmision.md) | Muestreo, agregación, envío adaptativo, heartbeat y recuperación | Pregunta abierta |

## Próximos bloques

- Investigación semanal, solicitudes de información y preguntas abiertas.
- Métricas, unidades, calidad de datos y validación.
- Contratos propuestos y ejemplos sintéticos.
- Gobierno del repositorio, agentes, guardrails y skills.

## Convención de lectura

Los encabezados y las tablas deben permitir identificar rápido cuatro cosas: estado, evidencia, decisión pendiente y siguiente acción. Los documentos extensos deben enlazar sus referencias en lugar de duplicarlas.
