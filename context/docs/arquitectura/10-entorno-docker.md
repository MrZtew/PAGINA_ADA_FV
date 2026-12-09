# Especificación base de entorno Docker (propuesta `0.1`)

> **Estado: propuesta arquitectónica para futuros agentes constructores; no aprueba infraestructura, imágenes concretas, framework ni despliegue.** Responde a la intención declarada de operar con contenedores Docker en desarrollo local y en el servidor universitario (`RNF-OPS-01`, `Q-015`). Respeta `DEC-001`, `DEC-002`, `DEC-008`, `DEC-009`, `DEC-017`, `ADR-001` y `GUARDRAILS.md`.

## 1. Propósito

Dar a los **2 desarrolladores** y a cualquier **agente constructor** una guía única y verificable de:

1. qué contenedores componen el núcleo según la arquitectura ya decidida;
2. qué reglas obligatorias de seguridad, licencias y operación debe cumplir todo `Dockerfile` / `compose` antes de aceptarse en el repositorio institucional (`DEC-017`, `DEC-030`);
3. qué parámetros siguen abiertos (`Q-015`, `DEC-009`) y **no deben inventarse** al generar infraestructura.

## 2. Topología lógica de contenedores (derivada de `ADR-001`)

| Servicio candidato | Rol arquitectónico | Origen normativo | Regla de exposición y red |
|---|---|---|---|
| **`mosquitto`** | Broker MQTT objetivo que sustituye a HiveMQ. | `DEC-002`, `02-mqtt.md` | Solo puerto TLS autenticado hacia red LAN/AP; `allow_anonymous=false` en entorno real; ACL por dispositivo; **sin topics de comandos (`DEC-008`)**. |
| **`db` (PostgreSQL + TimescaleDB)** | Persistencia canónica, cuarentena de rechazos (`DEC-011`) y agregados (`DEC-016`). | `DEC-001`, `DEC-009`, `ADR-002` | **Solo red interna Docker**; **prohibido publicar puerto `5432` al exterior** en servidor. Revisar bandera `timescaledb.license` (ver §3). |
| **`ingesta`** | Suscriptor MQTT que valida esquema, aplica adaptadores (`M-01`/`M-03`), deduplica (`DEC-014`) y persiste en `db`. | `ADR-001`, `ADR-003`, `ADR-004` | Sin puertos entrantes; accede solo a `mosquitto` y `db` con roles de mínimo privilegio (`SEC-011`). |
| **`api` (núcleo / lectura)** | API REST de solo lectura (`04-api-lectura.md`) y consultas sobre modelos de lectura (`M-06`). | `ADR-001`, `04-api-lectura.md`, `DEC-028` | Expuesta solo detrás de proxy TLS o puerto autorizado (`Q-015`); endpoint `/health` sin topología, versiones ni rutas (`SEC-015`). |
| **`worker` (agregados / replay / integración)** | Trabajos periódicos de agregación, backfill y consulta externa a la API institucional (`DEC-012`), separado cuando la carga lo requiera. | `ADR-001`, `M-05`, `DEC-012`, `DEC-032` | Sin puertos entrantes; fallo de API institucional aislado sin detener `ingesta` ni `api` (`DEC-004`). |
| **`proxy` (opcional, TLS)** | Terminación TLS y enrutamiento hacia `api` si no lo provee la infraestructura universitaria. | `Q-015`, `02-mensajeria-almacenamiento.md` | Depende de la red y certificados del servidor universitario (`Q-015`). |

> **Límite tecnológico:** el detalle de procesos de `ingesta`, `api` y `worker` (comandos, procesos separados o contenedores) **no está aprobado todavía** (`ADR-001`). Django/DRF (`DEC-028`) y Celery/Redis (`DEC-032`) sí están decididos. Ningún agente debe asumir o instalar librerías no autorizadas.

## 3. Reglas obligatorias para todo artefacto Docker

Todo agente que cree o modifique `Dockerfile`, `compose*.yml`, `.dockerignore` o scripts de contenedor DEBE cumplir:

1. **Fijación por versión exacta y digest (`SEC-021`, gap `G-3`):**
   - Prohibido usar `:latest` o tags flotantes sin digest.
   - Toda imagen base debe fijarse con `@sha256:<digest>` verificable y registrarse en revisión/CI (`GUARDRAILS.md` §3).
2. **Licencia TimescaleDB explícita (`DEC-009` vs. `DEC-006`):**
   - La imagen predeterminada de TimescaleDB habilita `timescaledb.license=timescale` (`TSL`, Community Edition).
   - Aunque la `TSL` está aceptada (`DEC-027`), el despliegue debe dejar **explícita y configurable** la edición (`timescale` vs. `apache` o línea base PostgreSQL simple) y nunca ocultar esa licencia al equipo.
3. **Cero secretos en el repositorio (`DEC-017`, `SEC-009`):**
   - Prohibido commitear `.env` reales, contraseñas, certificados, llaves privadas, dumps de Firebase o contenido de `referencias/usb-prototipo/`.
   - Solo se versiona `.env.example` con placeholders; los secretos reales se montan por archivo de secretos o `.env` local excluido en `.gitignore`.
4. **Aislamiento de red y mínimo privilegio (`SEC-006`, `SEC-007`, `SEC-011`):**
   - Separar red interna de datos (`db` ↔ `ingesta` / `api` / `worker`) de la red de entrada (`mosquitto` / `proxy`).
   - Cada servicio usa su propia credencial y rol de PostgreSQL/Mosquitto (sin superusuario compartido).
   - Contenedores de aplicación ejecutados con **usuario no-root** y sistema de archivos lo más acotado posible.
5. **Dos perfiles claros (`dev` local vs. `prod` universitario):**
   - `compose.yml` (o `compose.dev.yml`) para que los 2 devs y agentes prueben contratos, ingesta, Mosquitto y PostgreSQL localmente con fixtures sintéticos.
   - Configuración de producción/servidor universitario separada, con TLS real, límites de recursos (`cpus`, `mem_limit`) y aprobación humana explícita (`Q-015`).
6. **Volumen Docker ≠ Backup (`RNF-RES-01`, `SEC-022`):**
   - Los volúmenes persistentes de `db` y `mosquitto` conservan estado entre reinicios, **no sustituyen respaldos**.
   - Todo diseño de despliegue debe acompañar estrategia probada de respaldo externo (`pg_dump`/`pg_restore` o `pg_basebackup`, más configuración sanitizada de Mosquitto) y prueba de restauración limpia.
7. **Sin promesas falsas de durabilidad (`AGENTS.md` §5):**
   - Un `restart: unless-stopped`, `depends_on: condition: service_healthy` o volumen Docker no garantiza entrega exactamente una vez ni cero pérdida.

## 4. Qué debe entregar el agente cuando se autorice crear el esqueleto Docker

Cuando los responsables humanos aprueben iniciar infraestructura (`Fase 1` en [04-hoja-de-ruta-agentes.md](../04-hoja-de-ruta-agentes.md)):

1. `compose.yml` + `.env.example` (sin secretos) para entorno local reproducible (`mosquitto` + `db`, más servicios autorizados).
2. Configuración mínima de Mosquitto (`allow_anonymous false`, listener local/TLS, ACL de ejemplo sin topics de comandos) e inicialización no destructiva de roles/esquemas en `db`.
3. `Dockerfile` reproducibles con usuario no-root, `.dockerignore` (excluyendo `.git`, `referencias/`, `.env`, secretos) e imágenes fijadas por `@sha256`.
4. Documentación exacta de arranque local, puertos de prueba, verificación de salud (`/health` sin fugas) y procedimiento de respaldo/restauración.
5. Actualización de `GUARDRAILS.md` y CI para validar sintaxis, escaneo de secretos y digests en cada PR.

## 5. Decisiones humanas todavía requeridas antes de producción (`Q-015`)

- **Especificaciones del servidor universitario (`Q-015`):** CPU, RAM, disco disponible para retención `DEC-016` (90 días a 5 s + agregados), sistema operativo, red/firewall LAN y proveedor de certificados TLS/DNS.
- **Resolución `TSL`:** TimescaleDB Community (`TSL`) aceptada por `DEC-027`; Apache 2 / PostgreSQL simple quedan como alternativa.
- **Procesos del backend:** Django/DRF están decididos (`DEC-028`); falta definir cómo se ejecutan `ingesta`, `api` y `worker` (comandos, procesos separados o contenedores).
- **Respaldos y RTO/RPO (`Q-011`, `SEC-022`):** frecuencia, destino cifrado y responsable de restauraciones.
- **Aprobadores (`Q-017`, `DEC-026`):** los 2 responsables aprueban por instrucción explícita los cambios de infraestructura, despliegue y secretos antes de tocar el servidor; no se exige matriz nominal por especialidad.
