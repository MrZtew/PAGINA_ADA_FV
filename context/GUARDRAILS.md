# Guardrails del proyecto

> **Estado: catálogo de controles propuestos; la mayoría NO está habilitada.** Este documento especifica qué debe bloquearse, dónde y con qué evidencia. No demuestra que un control exista. Un guardrail real vive en una frontera independiente del texto: sistema operativo, sandbox, credenciales, red, gateway de herramientas, broker, base de datos, reglas del repositorio, CI o aprobación humana.

## 1. Qué es y qué no es

| Es un guardrail | No es un guardrail |
|---|---|
| Una condición verificable aplicada fuera del modelo. | Una frase en `AGENTS.md` o un prompt. |
| Un fallo cerrado con consecuencia definida. | Una recomendación o una skill. |
| Una decisión auditable con evidencia independiente. | La autoafirmación de un agente. |
| Un permiso mínimo o una denegación efectiva. | Un juez LLM como única autorización. |

Las **skills orientan**; los guardrails **limitan**. `AGENTS.md` enruta el trabajo, pero no puede impedir escrituras, red, Git, despliegues ni acceso a dispositivos.

Tipos: **P** preventivo, **D** detectivo, **H** aprobación humana.

## 2. Capas de aplicación y disponibilidad actual

| Capa | Estado actual |
|---|---|
| Sandbox de sistema de archivos/proceso | Depende del entorno; no configurado ni verificado por este documento. |
| Credenciales y secretos | El repositorio remoto es privado institucional (`DEC-030`); no se han distribuido credenciales a agentes. |
| Reglas de GitHub (ramas, CODEOWNERS, CI, entornos) | **No habilitadas:** el repositorio existe, pero sus protecciones siguen pendientes. |
| Broker MQTT (ACL/TLS) | **No habilitado:** Mosquitto está decidido pero no desplegado; HiveMQ es placeholder. |
| PostgreSQL y roles | **No habilitado:** decidido, no desplegado. |
| Ruta de escritura a dispositivos | **No existe por arquitectura** (DEC-008). |
| Gateway de herramientas/egress | No configurado ni verificado. |
| Aprobación humana por especialidad | Proceso aplicable: los 2 responsables aprueban por instrucción explícita a un agente; sin matriz nominal por especialidad (`DEC-026`). |

Hasta que una capa exista y se pruebe, su control figura como **especificado, no habilitado**. No se declara protección.

## 3. Matriz riesgo → control

| Riesgo | Tipo | Punto de aplicación | Condición determinista | Fallo | Evidencia independiente | Propietario de excepción | Límite residual |
|---|---|---|---|---|---|---|---|
| **Ediciones fuera de alcance o archivos no autorizados** | P, D | Sandbox de FS, credenciales acotadas, manifiesto de la tarea y ruleset de PR. | Ruta fuera de las raíces permitidas o distinta del manifiesto; ruta protegida sin aprobación CODEOWNERS vigente. | Denegar escritura o merge y conservar el diff rechazado. | Log del sandbox, diff/SHA, manifiesto y revisión del PR. | Mantenedor y dueño de la tarea; alcance y plazo explícitos. | Manifiestos incompletos, runner comprometido o bypass administrativo. |
| **Filtración de secretos** | P, D | Credenciales de corta vida y mínimo privilegio, egress con allowlist, redacción de logs y push protection. | Secreto reconocido en un push/log o destino de red no permitido. | Bloquear el envío, ocultar la salida y revocar/rotar si hubo exposición. | Alertas de protección, log de egress y evento de revocación sin copiar el secreto. | Seguridad; secreto, destino y vigencia. | Formatos desconocidos, exposición previa al escaneo o redacción incompleta. |
| **Exposición pública de datos** | P, D | Autorización deny-by-default en Firebase/API/broker, clasificación y proyección pública explícita. | Principal no autorizado o campo/tema fuera de la allowlist pública. | Rechazar y abrir revisión; no publicar por conveniencia. | Pruebas de reglas, decisiones de autorización y aprobación de publicación. | Gobernanza del dato y seguridad. | Lo ya leído anónimamente en Firebase no deja de haber estado expuesto; metadatos e inferencias pueden filtrar. |
| **Programación o control remoto de dispositivos** | P, H | Ausencia de ruta remota; Mosquitto solo telemetría/estado; agentes sin acceso físico. | Cualquier publicación de agente/backend dirigida a un dispositivo. | Denegar y registrar; la intervención es humana, física y presencial (DEC-008). | Topología sin topic de comandos, ACL, prueba de publicación denegada y registro de mantenimiento. | Responsable de campo autoriza la intervención física, no el agente. | Error humano en campo, firmware comprometido o cambios físicos no registrados. Una ruta remota exigiría rediseño y nueva decisión. |
| **Ecuaciones, contratos o migraciones sin revisión competente** | P, H | CODEOWNERS por ruta, reglas de PR, aprobaciones vigentes y pipeline de contrato/migración. | Ruta sensible sin aprobación actual del dominio; aprobación obsoleta tras un push; cambio de esquema sin revisión de backend/DB. | Bloquear merge/ejecución e invalidar aprobaciones obsoletas. | SHA revisado, revisores por especialidad, regla aplicada y resultados del pipeline. | Responsable de física, campo, backend, frontend o datos según artefacto. | Un revisor puede equivocarse; patrones de propiedad mal definidos dejan huecos. |
| **Dependencias o licencias incompatibles** | P, D, H | Dependency Review en manifests/lockfiles, fijación de imágenes Docker por `@sha256` ([entorno Docker](docs/arquitectura/10-entorno-docker.md)), política SPDX (incluyendo la licencia TSL aceptada, `DEC-027`) y umbral de vulnerabilidad. | Licencia desconocida o no permitida, imagen `:latest` sin digest, vulnerabilidad sobre umbral o integridad de lockfile incompatible. | Fallar el PR; no instalar ni publicar. | Diff de dependencias/Docker, digest `@sha256`, SBOM/SPDX, versión y decisión de política. | Mantenedor con seguridad/legal. | CVEs nuevos, scripts de build, dependencias transitivas o licencias no detectadas. No sustituye asesoría legal. |
| **Git destructivo o despliegue no aprobado** | P, H, D | Rulesets de ramas/tags, identidad de despliegue separada y entorno protegido. | Force-push/delete/update restringido; mutación sin PR; despliegue de un commit distinto del merge verde aprobado; autoaprobación. | Rechazar y alertar; no usar credenciales de release para tareas ordinarias. | Auditoría de reglas, SHA de merge/checks, revisión de entorno e identidad ejecutora. | Administrador y responsable de release; operación, commit y plazo. | Bypass de administrador, credenciales comprometidas o release destructivo aprobado. |
| **Prompt injection en archivos, web, issues o salidas** | P, D | Parser que trata contenido como datos, gateway de herramientas, permisos de SO y egress. | Cada llamada debe coincidir con identidad, tarea, herramienta y argumentos exactos autorizados; destino permitido. | Denegar herramienta/egress no autorizado y aislar el contenido. | Hash/origen del contenido, decisión del gateway, argumentos validados y pruebas adversariales. | Seguridad y dueño de la tarea; contenido y herramienta acotados. | OWASP/NIST no ofrecen defensa completa; filtros y jueces LLM omiten ataques. |
| **Pruebas omitidas, vacías o evidencia fabricada** | P, D, H | CI hospedado e independiente sobre el commit exacto; workflow protegido por CODEOWNERS. | Check ausente/error, suite vacía, conteo inesperado, falta de resultado legible por máquina o SHA distinto del commit exigido. | Fallo cerrado: bloquear merge y marcar evidencia inválida. | SHA del check, logs crudos, JUnit/JSON, conteos, digests y procedencia del runner. | Mantenedor y responsable de pruebas. | Pruebas débiles o flaky, fixtures no representativos o CI comprometido; pasar no prueba ausencia de defectos. |
| **Contratos MQTT/API incompatibles** | P, H, D | OpenAPI/JSON Schema y contrato MQTT versionados; validación en CI e ingesta; diff contra línea base. | Eliminación, renombre, estrechamiento de tipo/enum/campo/operación o cambio de topic/QoS/retain/ACL/LWT/error sin versión mayor y aprobación. | Bloquear merge; cuarentenar mensajes incompatibles sin persistirlos como válidos. | Diff de esquema, fixtures, resultado de CI/ingesta, versión y aprobación. | Dueños de API/MQTT y del dominio afectado. | Un esquema no valida unidades, física ni consumidores no especificados. |
| **Inseguridad web / fuga en cliente** | P, D, H | Proxy HTTP, linter/AST frontend ([ciberseguridad web](docs/seguridad/06-ciberseguridad-pagina-web.md), `SEC-024`–`SEC-030`) y escaneo de build/secretos en CI. | Falta de `CSP`/cabeceras, token privilegiado en `localStorage`, uso de `innerHTML`/`dangerouslySetInnerHTML`/`eval`, `CORS *` con credenciales, secreto en el bundle o **`useEffect` en React (prohibido sin excepción)**. | Fallar CI/merge y rechazar peticiones sin CSRF/origen válido en servidor. | Salida de linter/AST, escaneo de `dist/`, cabeceras HTTP verificadas y pruebas 401/403/429. | Frontend, backend y seguridad. | Un linter no cubre errores lógicos de autorización si faltan pruebas de servidor. |
| **Comentarios o código comentado dejado por agentes** | P, H | Revisión del diff en cada PR y, cuando exista CI, regla sobre líneas agregadas. | Comentario o docstring explicativo agregado por un agente; bloque de código comentado. | Fallar la revisión: se elimina el comentario y se aclara el código. | Diff del PR y salida del linter. | Dueño de la tarea autoriza una excepción explícita. | Directivas de herramienta aprobadas (`# noqa`, `# type: ignore`) y cabeceras de licencia no cuentan. |
| **Agente sin la skill obligatoria de su contrato** | P, H | Handoff de tarea o de subagente, plantilla de PR y revisión del segundo dev. | El handoff (de tarea o de subagente) o PR no declara la skill cargada (nombre y origen) que `context/skills/README.md` §E asigna al contrato tocado. | Bloquear la revisión: la unidad se devuelve sin fusionar. | Handoff o PR con la declaración, y revisión del segundo dev. | Dueño de la tarea autoriza una excepción explícita. | El texto no verifica la carga efectiva; es un control de proceso, no de sandbox. |

## 3.1 Implementación anti-evasión por capas (cuando exista repo e infraestructura)

Para que un agente (de cualquier modelo) **no pueda saltarse** un guardrail olvidándolo, ignorando `AGENTS.md` o ejecutando `--no-verify`, los controles se aplican en **cuatro capas externas al modelo**:

1. **Capa 1 — Reglas estáticas en código (AST / Linters / Scripts en CI):**
   - **Prohibiciones duras de arquitectura y dominio:** fallo de build/CI si aparece acceso SQL/ORM directo hacia tablas de otro módulo (`M-01`–`M-09`, `ADR-001`), uso de `datetime.now()` sin `UTC`, conversión de `SoC` a energía sin modelo validado, publicación/referencia a topics de comandos (`command`/`control`/`write`/`set`, `DEC-008`) o `print`/log de secretos y payloads completos.
   - **Prohibiciones duras de Docker y suministros (`DEC-023`):** fallo de CI si `Dockerfile` o `compose*.yml` usa `:latest` o imagen sin `@sha256`, si omite usuario no-root, si expone `5432` en perfil de servidor, o si `.env` reales / archivos de `referencias/usb-prototipo/` aparecen rastreados por Git.
   - **Prohibiciones duras en frontend (cuando exista UI, `SEC-024`–`SEC-030`):** reglas ESLint/AST con severidad `error` prohibiendo `dangerouslySetInnerHTML`, `innerHTML`, `eval`, `new Function` y `localStorage`/`sessionStorage` para tokens. **`useEffect` está prohibido en React de forma absoluta:** la regla falla el build ante cualquier uso, sin excepción por `eslint-disable` ni por comentario justificativo; la sincronización se resuelve con estado derivado, manejadores de eventos, `key` de React o estado en el servidor. Si un caso parece necesitar `useEffect`, se detiene el trabajo y se consulta al responsable.
   - **Prohibición de comentarios en el código escrito por agentes:** ningún agente deja comentarios ni docstrings explicativos en el código que produce. Si algo necesita explicación, se renombra o se simplifica el código. Solo se admiten directivas de herramienta aprobadas (`# noqa`, `# type: ignore` justificadas en §5) y cabeceras de licencia. Verificación: revisión del diff y regla de CI sobre líneas agregadas cuando exista pipeline.
   - **Anti-evasión en pruebas y esquemas:** `OpenAPI`/JSON Schema diff automático y chequeo de suite no vacía (`--fail-on-empty` / conteo mínimo de tests).
2. **Capa 2 — Puerta de control en GitHub (`G1`, `G2`, `G3`) sin bloquear la operación del agente:**
   - **Operación permitida en GitHub:** cuando la tarea lo autoriza, el agente **sí puede** crear ramas, hacer `push`, abrir y actualizar PRs, gestionar issues/workflows y administrar el flujo ordinario en GitHub. Los hooks locales (`pre-commit`) son solo aviso rápido; la puerta real vive en el servidor de GitHub.
   - **Rulesets en `main`:** prohíben `force-push` destructivo y borrado de `main`, y exigen que todo PR hacia `main` pase los checks de CI sobre el **SHA exacto** del último commit (invalidando aprobaciones obsoletas tras nuevos pushes). Si un PR falla un check, el agente puede corregirlo y volver a empujar en su rama sin trabas administrativas.
   - **`CODEOWNERS` en rutas críticas:** las rutas sensibles (`.github/workflows/`, `CODEOWNERS`, reglas de linter/AST, `context/GUARDRAILS.md`, `context/docs/contratos/`, `context/docs/seguridad/`, `deploy/` y migraciones) exigen revisión humana competente antes del merge a `main`. Los aprobadores son los 2 responsables (`DEC-026`); un agente no autoaprueba cambios críticos (§4).
   - **Push Protection / Secret Scanning:** bloquea en el servidor de GitHub cualquier push con credenciales o secretos (`DEC-017`), sin impedir pushes limpios.
3. **Capa 3 — Aislamiento de ejecución y credenciales:**
   - Los agentes operan con permisos mínimos (sin tokens de release/servidor, sin SSH a producción, sin credenciales de broker/BD reales y sin acceso físico a campo `DEC-008`).
   - Cada tarea de agente trabaja en rama/worktree aislado con superficie declarada; cambios fuera de sus rutas permitidas se rechazan en revisión/PR.
4. **Capa 4 — Barreras en runtime (última línea independiente del código):**
   - **Mosquitto (`02-mqtt.md`):** `allow_anonymous=false`, TLS y ACL por dispositivo donde ningún cliente tiene permiso de publicar comandos.
   - **PostgreSQL (`M-04`):** roles separados (`ingesta` no borra históricos; `api` solo hace `SELECT` sobre proyecciones `M-06`).
   - **Proxy HTTP (`06-ciberseguridad-pagina-web.md`):** impone `HSTS`, `CSP`, `CORS` allowlist y `rate limit` aunque el frontend falle.

> **Regla de oro anti-evasión:** un agente **nunca** puede editar `.github/workflows/`, `CODEOWNERS`, la configuración del linter/AST ni `context/GUARDRAILS.md` para desactivar, comentar (`eslint-disable` / `# noqa` sin justificación aprobada) o relajar un bloqueo. Toda excepción sigue §5.

## 4. Clases de cambio con aprobación humana

Ecuaciones y parámetros científicos; contratos y enums; migraciones, retención y borrado; identidades, secretos y datos públicos; licencias y dependencias; arquitectura y ADRs; despliegue e infraestructura; cualquier intervención física; excepción a un límite decidido.

Aprobar una tecnología no aprueba su esquema, configuración, despliegue ni efectos.

## 5. Política de excepciones

Toda excepción DEBE ser:

- nominal, con responsable identificado;
- acotada en alcance y tiempo;
- auditable y revocable;
- compensada con un control alternativo si el riesgo lo exige;
- registrada sin eliminar el riesgo residual.

Un agente NO puede aprobar su propia excepción ni modificar el guardrail que la controla.

## 6. Verificación

Un guardrail solo se considera habilitado cuando se observa:

1. La configuración efectiva en su punto de aplicación.
2. Un caso permitido y uno denegado.
3. La evidencia independiente del intento.
4. El comportamiento de fallo esperado.
5. La restauración o el rollback cuando aplique.

Hasta entonces se reporta como **especificado**. La ausencia de incidentes no es prueba de protección.

## 7. Prioridad antes de habilitar escrituras de agentes

1. Sandbox y autorización de herramientas.
2. Refs protegidas, CODEOWNERS y revisión independiente.
3. CI requerida sobre el commit exacto.
4. Dispositivos, broker y base en solo lectura por defecto.
5. Clasificación explícita de datos antes de publicar.
6. Identidades y secretos con rotación y revocación.
7. Registro de auditoría y responsables de excepción.

## 8. Mantenimiento

Actualizá este documento cuando un control se habilite, falle o cambie de propietario. No marques ninguno como implementado sin la evidencia de la sección 6. Las referencias primarias están en [mecanismos de control](docs/investigacion/mecanismos-de-control.md).
