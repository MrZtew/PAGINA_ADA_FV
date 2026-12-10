# Backend

Django + DRF. La entrada es `manage.py`.

## Estructura

- `config/`: settings, URLs, ASGI y WSGI.
- `apps/`: una app de Django por módulo `M-01`…`M-09`. Ver [`apps/README.md`](apps/README.md).
- `tests/`: pruebas de contrato entre apps.

## Entorno local (Windows)

```bash
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
```

En Linux o CI se usa `.venv/bin/python`.

## Base de datos

TimescaleDB corre en Docker desde `deploy/`:

```bash
export POSTGRES_PASSWORD=adafv-dev-only
docker compose up -d db
```

Migraciones:

```bash
POSTGRES_PASSWORD=adafv-dev-only .venv/Scripts/python manage.py migrate
```

## Comprobaciones

```bash
.venv/Scripts/python manage.py check
.venv/Scripts/python manage.py test
```

## Reglas

- No se escriben comentarios en el código.
- Un módulo es el único escritor de cada dato.
- Cada app nace con su tarea, no vacía por adelantado.
