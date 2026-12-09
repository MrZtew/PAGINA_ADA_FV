# Plan de fundación para esta semana

> **Objetivo:** terminar con una base arquitectónica y operativa suficientemente explícita para que otros agentes implementen por unidades, con contratos revisables y bloqueos efectivos. No incluye construir el núcleo.

## Entregable de cierre

El cierre de la semana deja un paquete coherente de documentación, contratos propuestos, decisiones, investigación, skills y guardrails. Ese paquete responde:

1. Qué se construirá y qué no.
2. Qué datos entran, qué significan y cómo se validan.
3. Qué límites modulares y contratos permiten evolucionar.
4. Qué decisiones están aprobadas y cuáles siguen abiertas.
5. Qué puede hacer cada agente y qué debe bloquearse o escalar.
6. Qué pruebas y evidencia exigirá cada futura unidad de implementación.

## Secuencia

| Etapa | Trabajo arquitectónico | Productos verificables |
|---|---|---|
| 1. Evidencia y relevamiento | PDF, formulario, Firebase actual, decisiones y vacíos | Inventario, relevamiento, registro de decisiones y preguntas abiertas |
| 2. Dominio y contratos | Identidad, tiempo, unidades, signos, calidad, aliases, eventos, MQTT y API | Modelo conceptual, diccionario, contratos versionados y ejemplos sintéticos |
| 3. Núcleo y escalabilidad | Adaptadores, normalización, ingesta, idempotencia, recuperación, almacenamiento, reprocesamiento e integración institucional | Contextos modulares, flujos, ADRs, matriz de fallos y requisitos no funcionales |
| 4. Funciones de consumo | Fundamentos sin diseñar UI: disponibilidad, telemetría, analítica, informes, diagnóstico y biblioteca | Fichas funcionales con entradas, estados, permisos, incertidumbre y aceptación |
| 5. Agentes y controles | AGENTS, skills orientativas, guardrails automáticos y revisión humana | Matriz riesgo/control, skills registradas, políticas de ramas/PR y plantillas de trabajo |
| 6. Validación de la base | Fuentes primarias, consistencia cruzada, casos de contrato y revisión humana | Índice de handoff, cobertura de trazabilidad y pendientes priorizados |

Las etapas 2–5 pueden solaparse cuando un contrato o una decisión no dependa de datos todavía ausentes. Ninguna etapa implica escribir código de aplicación.

## Investigaciones transversales

- Adquisición fija o adaptativa, heartbeat, buffer SD y recuperación.
- PostgreSQL/TimescaleDB, Mosquitto y migración desde el camino provisional.
- Validación fotovoltaica, calidad meteorológica y protocolo experimental.
- Guardrails efectivos para agentes y controles de seguridad transversal.
- Integración independiente con la plataforma institucional.

## Criterios de calidad del paquete

- Toda regla normativa tiene fuente, responsable y estado.
- Todo contrato tiene versión, propietario, compatibilidad y ejemplos.
- Toda métrica tiene unidad, frontera, calidad y tratamiento de no aplicabilidad.
- Todo guardrail tiene riesgo, aplicación, condición, fallo, evidencia y excepción.
- Toda skill se declara orientativa y no sustituye el enforcement.
- Toda función de consumo declara datos y estados necesarios sin adelantar diseño visual.
- Los agentes reciben rutas de lectura y entregables, no una colección desordenada de documentos.

## Bloqueos externos conocidos

- Firmware, diccionario de datos y configuración HiveMQ aún no entregados.
- Datasheets, topología y registros completos pendientes.
- Contrato y requisitos de la base institucional desconocidos.
- Decisiones sobre capacidad de TimescaleDB, retención a 5 s y servidor aún abiertas.

El repositorio ya está creado y es privado institucional (`DEC-030`), con la rama `estructura-inicial` publicada.

Estos bloqueos no impiden diseñar la estructura y las propuestas. Sí impedirán marcar como aprobados los artefactos que dependan de esa evidencia.
