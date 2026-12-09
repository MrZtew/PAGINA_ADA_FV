# Deployment

The container topology, image digests, networks and secrets are specified in [`10-entorno-docker.md`](../context/docs/arquitectura/10-entorno-docker.md). Files here (`Dockerfile`, `compose.yaml`, …) are created with the deployment task; this folder reserves the place.

- Never commit real secrets: use `.env` locally (ignored) and `.env.example` as the template.
- Images are pinned by `@sha256` digest (`G-3`).
- The database is TimescaleDB Community: its TSL license is accepted (`DEC-027`) and must stay visible in the image reference.
