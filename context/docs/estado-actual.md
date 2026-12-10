# Estado actual

> **Resumen de una página. La autoridad sigue en [registro-decisiones.md](decisiones/registro-decisiones.md) y en [preguntas-abiertas.md](preguntas-abiertas.md).**

## Decidido

| Tema | Decisión |
|---|---|
| Repositorio | GitHub privado de uso institucional (`DEC-017`, `DEC-030`) |
| Licencia | Dominio público, Unlicense (`DEC-025`) |
| Aprobadores | Los 2 responsables, por instrucción explícita (`DEC-026`) |
| Backend | Django + DRF (`DEC-028`) |
| Frontend | React + TypeScript + Vite, ECharts, Three.js/R3F (`DEC-031`); Tailwind + shadcn/ui (`DEC-037`) |
| Tareas asíncronas | Celery + Redis (`DEC-032`) |
| Base de datos | PostgreSQL + TimescaleDB Community, TSL aceptada (`DEC-001`, `DEC-009`, `DEC-027`) |
| Broker | Mosquitto (`DEC-002`) |
| Muestreo | 5 s por medición, envío fijo v1 (`DEC-010`, `DEC-015`) |
| Retención | Detalle 90 días (hasta 1 año tras benchmark), agregados multianuales, cuarentena 30 días (`DEC-016`) |
| Crudos | No se conservan a largo plazo; histórico en la base institucional (`DEC-011`, `DEC-012`) |
| Campo | Sin ruta remota; intervención humana, física y presencial (`DEC-008`) |
| Roles de API | Anónimo solo `/health`; usuario autenticado, experto y administrador (`DEC-033`) |
| Estructura | `context/` para leer, `src/` para construir (`DEC-029`) |

## Evidencia física

- **Topología eléctrica:** pendiente, no bloquea la ingesta. Se puede cargar a mano para las previsiones.

## Abierto
## Abierto

| Tema | Pregunta |
|---|---|
| Modelo JSON definitivo y vocabulario | `DEC-018`, `Q-003`, `Q-006` |
| Clave de idempotencia y firmware | `Q-007` |
| Datasheets y mapas de registros | `DEC-019` |
| Autenticación concreta y cuotas | `Q-022`, `Q-021` |
| WiFi, AP y red universitaria | `Q-020` |
| API institucional | `G-4`, `Q-008` |
| Clasificación de datos de Firebase | `Q-001`, `OPEN-010` |
| Servidor universitario | `Q-015` |
| Capacidad y benchmark | `OPEN-003` |
| Propiedad intelectual del código | Confirmar con la Universidad que autoriza `DEC-025` |

## Dónde mirar

- Reglas de trabajo: [AGENTS.md](../../AGENTS.md) y [GUARDRAILS.md](../GUARDRAILS.md).
- Flujo de agentes: [06-flujo-de-agentes.md](06-flujo-de-agentes.md).
- Arquitectura: [mapa](arquitectura/README.md).
- Contratos: [README](contratos/README.md).

Esta página se actualiza cuando cambia una decisión. Si no coincide con el registro, manda el registro.
