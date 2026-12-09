# Django apps (one per module)

The modular limits `M-01`–`M-09` of [`06-limites-modulares.md`](../../../context/docs/arquitectura/06-limites-modulares.md) map to one Django app per module. An app is created when its task starts; do not pre-create empty apps.

| Module | App (planned) | Responsibility |
|---|---|---|
| M-01 | `acquisition` | Device profiles, acquisition and adapters |
| M-02 | `telemetry` | Telemetry and event contracts |
| M-03 | `ingestion` | Ingestion, reception and idempotency |
| M-04 | `persistence` | Raw and canonical persistence |
| M-05 | `analytics` | Analytics, aggregation and replay |
| M-06 | `read_models` | Read models and consumption |
| M-07 | `integration` | Institutional integration and external anti-corruption |
| M-08 | `identity` | Identity, security and observability |
| M-09 | `operations` | Configuration and operational governance |

## Rules

- Data ownership follows the module: no app reads or writes another app's tables.
- Cross-module calls go through public contracts, never direct ORM joins.
- The ESP32 firmware is not part of this Django project: it lives in `firmware/`.
- Scheduled work (aggregation, replay, integration polling) runs as Django management commands or workers, not inside request handlers.
