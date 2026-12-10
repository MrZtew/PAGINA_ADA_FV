# Núcleo inicial: primera unidad construible

Construcción del backend Django con base PostgreSQL/TimescaleDB local y la primera app verificable. La sesión pasa de arquitecto a constructor bajo ODD.

## Specs

- **S1:** «si django no es una opcion es la opcion osea que va definitivamente» (`DEC-028`).
- **S2:** «tecnhicamente si es cerrado, se me paso decirte, osea es para uso institucional» (`DEC-030`).
- **S3:** «si vamos a usarla sin problemas», sobre TimescaleDB y la TSL (`DEC-027`).
- **S4:** «dale»: autoriza arrancar la primera unidad.
- **S5:** «ningun agente puede dejar comentarios» en el código (`AGENTS.md` §6).

## Tasks

- **T1 - done, sin commit - S1, S3:** Base local en `deploy/compose.yaml` y conexión verificada. `adafv-db-1` healthy con `timescale/timescaledb:2.32.2-pg17` fijada por digest.
- **T2 - done, sin commit - S1, S5:** App `identity` con `/health` y prueba sin base (`SimpleTestCase`).
- **T3 - done, sin commit - S1:** Migraciones iniciales aplicadas contra la base y prueba con `TestCase` (2 tests OK).
- **T4 - done, sin commit - S1:** Runner `pytest` + `pytest-django` configurado en `pytest.ini` y `requirements-dev.txt`. Las 2 pruebas pasan con ambos runners.
- **T5 - done, sin commit - S1:** `deploy/Dockerfile` con imagen fijada por digest y usuario no-root, servicio `api` en `deploy/compose.yaml`. La imagen construye, y `check` y `test` pasan dentro del contenedor.
- **T6 - pending - S1:** Primera unidad de `M-04` (persistencia) para un worker: modelos de identidad y recepción, migración y pruebas. Handoff: superficies `src/backend/apps/persistence/`; skills `django` y `pytest-skill`; contratos `00`, `01`, `02`.

## Log

- **L1:** «dale»: se crea esta tarea, se escribe `deploy/compose.yaml` con la imagen fijada por digest y se deja T1 bloqueada por falta de Docker.
