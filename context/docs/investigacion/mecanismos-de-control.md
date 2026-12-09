# Mecanismos de control para agentes, repositorio e infraestructura

> **Estado: investigación primaria como insumo para T4; no es el `AGENTS.md` ni el `GUARDRAILS.md` final.** Consulta de todas las fuentes: **2026-12-07**. No hay repositorio GitHub, runner, sandbox, broker objetivo ni despliegue configurado por este documento. Las filas son controles propuestos, no afirmaciones de que ya operan.

## 1. Frontera de autoridad: límite inequívoco

**`AGENTS.md`, skills, instrucciones, prompts y checklists no son fronteras de seguridad.** Comunican intención, pero no pueden impedir por sí mismos escrituras de archivos, acceso de red, comandos Git, despliegues ni operaciones sobre broker, base de datos o dispositivos. Un agente puede ignorarlos, interpretarlos mal o recibir contenido adversario.

**Los jueces LLM no son fronteras de seguridad ni evidencia única de cumplimiento.** Son no deterministas y están expuestos a inyección; solo pueden apoyar triaje. Nunca deben ser el único mecanismo que autoriza una acción, acepta una prueba o certifica seguridad. OWASP advierte que el texto del prompt y los filtros de entrada no bastan: permisos y validación de parámetros deben aplicarse fuera del modelo **[G6]**. NIST describe mitigaciones de inyección todavía incompletas y refuerza el mínimo privilegio **[G7]**.

La autoridad efectiva debe residir en límites independientes del texto: sistema operativo/contenedor, credenciales, red, gateway de herramientas, broker/base, reglas del repositorio, CI y aprobaciones humanas. La evidencia procede del servicio o runner independiente, **no de la autodeclaración del agente**.

### Tipos de control

- **P — preventivo:** bloquea la acción antes de producir el efecto.
- **D — detectivo:** registra, compara o alerta sobre una desviación.
- **H — humano:** aprobación o excepción por un responsable identificado.

Toda excepción debe ser **nominal, acotada en alcance y tiempo, auditable y revocable**. Una excepción no convierte una guía en control ni elimina el riesgo residual.

## 2. Matriz riesgo → control

Las condiciones son deliberadamente deterministas. «Denegar» significa no ejecutar/no fusionar/no publicar; «fallo cerrado» exige tratar ausencia, error o ambigüedad del control como rechazo dentro de su alcance.

| Riesgo | Tipo | Punto de aplicación independiente | Condición determinista | Comportamiento de fallo | Evidencia independiente | Propietario de excepción | Limitación residual |
|---|---|---|---|---|---|---|---|
| **Ediciones fuera de alcance o de archivos no autorizados** | P, D | Sandbox de FS/SO, credenciales acotadas, gateway de escritura y ruleset de PR. | Ruta efectiva fuera de raíces aprobadas o manifiesto de rutas distinto del alcance; ruta protegida sin aprobación CODEOWNERS vigente. | Denegar escritura/fusión; conservar diff y rutas rechazadas. | Log del sandbox/gateway, diff y SHA, manifiesto de rutas, decisiones PR/CODEOWNERS. | Mantenedor + propietario de la tarea; ruta y plazo explícitos. | Raíces incompletas, patrones errados, runner comprometido o bypass administrativo. |
| **Filtración de secretos** | P, D | Credenciales de corta vida y solo lectura, egress con allowlist, redacción de logs y GitHub push protection. | Secreto reconocido en push/log o destino de red no permitido; credencial no indispensable para la tarea. | Bloquear request/push, ocultar salida y revocar/rotar si hubo exposición. | Decisión de egress/push protection, alerta y evento de revocación sin copiar el secreto. | Seguridad; secreto, destino y vigencia mínimos. | Formatos desconocidos, exposición antes del escaneo, secretos ya historizados o redacción incompleta. |
| **Exposición pública de datos** | P, D | Autorización deny-by-default en Firebase/broker/API, gateway de publicación y clasificación de datos. | Principal no autorizado o campo/tema ausente de la allowlist pública; clasificación requerida inexistente. | Rechazar lectura/escritura/publicación y abrir revisión de clasificación. | Reglas y pruebas de autorización, consulta de allowlist, logs de acceso y aprobación de publicación. | Gobernanza del dato + seguridad; campos, audiencia y plazo. | Lo ya anónimo en Firebase no puede dejar de haberse expuesto retroactivamente; metadatos o inferencias pueden filtrar información. |
| **Escritura o programación remota de dispositivos** | P, H | Frontera física y de red: no existe canal remoto de comandos. Mosquitto solo recibe telemetría/estado; agentes y backend no publican instrucciones a dispositivos. | Toda publicación de un agente dirigida a un dispositivo se deniega. La programación solo puede ejecutarla una persona autorizada, físicamente presente en el banco y mediante el procedimiento de campo. | No reenviar la instrucción; registrar el intento. La intervención física queda fuera del agente y debe documentarse como mantenimiento. | Topología y ausencia de ruta de comandos, ACL, pruebas de publicación denegada y registro de intervención presencial. | Responsable de campo autoriza la intervención física; no es una excepción delegable al agente. | Error humano durante intervención presencial, firmware comprometido o cambios físicos no registrados; una futura ruta remota exigiría rediseñar la arquitectura, no una excepción. |
| **Ecuaciones, contratos o migraciones sin revisión competente** | P, H | CODEOWNERS por rutas, reglas de PR y pipeline de migración/contrato. | Ruta sensible sin aprobación actual del dominio requerido, aprobación obsoleta tras push o cambio de schema/migración sin revisión backend/DB. | Bloquear merge/ejecución; invalidar aprobaciones obsoletas. | SHA revisado, revisiones por especialidad, regla CODEOWNERS y resultado del pipeline. | Responsable de física, campo, backend, frontend o DB según el artefacto; dos dominios si afecta a ambos. | Error del revisor, propietarios/patrones incorrectos o aprobación formal sin ensayo suficiente. |
| **Dependencias o licencias incompatibles** | P, D, H | Dependency Review en manifest/lockfile, verificación de integridad y política SPDX/vulnerabilidades. | Licencia desconocida/no permitida, umbral de vulnerabilidad alcanzado o lockfile/integridad incompatible con política. | Fallar PR/admisión; no instalar ni publicar la dependencia cuestionada. | Diff de dependencias, SPDX, versión/lock hash, aviso y decisión de política. | Mantenedor + seguridad/legal; paquete, versión, alcance y vencimiento. | CVE nuevos, scripts de build, código transitivo/runtime o licencias no detectadas; no sustituye asesoría legal. |
| **Git destructivo o despliegue no aprobado** | P, H, D | Rulesets de ramas/tags, identidad de despliegue separada y entorno protegido. | Delete/force-push/update restringido; mutación sin PR; commit de despliegue distinto del merge verde aprobado; autoaprobación. | Rechazar actualización/despliegue y alertar; no usar credencial de release para tareas ordinarias. | Auditoría de rulesets, SHA de merge/checks, revisión del entorno e identidad ejecutora. | Administrador + responsable de release; operación, commit y plazo. | Bypass admin, credenciales comprometidas o release destructivo aprobado; rollback puede tener efectos propios. |
| **Prompt injection en archivos, web, issues o salidas de herramientas** | P, D | Parser que trata contenido como datos, gateway externo de herramientas, permisos de SO y egress. | Contenido nunca eleva permisos: cada llamada debe coincidir con identidad, tarea, herramienta y argumentos exactos autorizados; destino de red debe estar permitido. | Denegar herramienta/egreso no autorizado; aislar contenido y registrar decisión. | Hash/origen del contenido, decisión del gateway, argumentos validados y pruebas adversariales independientes. | Seguridad + propietario de la tarea; contenido/herramienta acotados y revisión posterior. | NIST/OWASP no ofrecen defensa completa; filtros y jueces LLM omiten ataques, y contenido permitido puede inducir errores. |
| **Pruebas omitidas, vacías o evidencia fabricada** | P, D, H | CI hospedado e independiente sobre el commit exacto de merge; workflow protegido por CODEOWNERS. | Check ausente/error, suite vacía, conteo inesperado, artefacto legible por máquina ausente o SHA de resultados distinto del commit requerido. En OPA, política con `--fail-on-empty` para evitar éxito sin pruebas. | Fallo cerrado: bloquear merge y marcar evidencia inválida, no aceptar texto del agente. | SHA del check, logs crudos, JUnit/JSON, conteos, hashes/digests y procedencia del runner. | Mantenedor + responsable del dominio de pruebas; excepción documentada sin declarar éxito de pruebas no ejecutadas. | Pruebas débiles/flaky, fixtures no representativos o CI comprometido; pasar no demuestra ausencia de defectos. |
| **Contratos MQTT/API incompatibles** | P, H, D | OpenAPI/JSON Schema versionados, contrato MQTT y validación en CI/ingesta; diff contra línea base y fixtures. | Eliminación/cambio de nombre, estrechamiento de tipo/enum/campo/operación o cambio de tema/QoS/retain/ACL/LWT/error sin versión mayor y aprobación. | Bloquear merge; rechazar/cuarentenar mensaje incompatible sin persistirlo como válido. | Diff de esquema, fixtures, resultado CI/ingesta, versión y aprobación de compatibilidad. | Propietarios de API/MQTT + dominio afectado; consumidor, ventana de migración y rollback. | Esquemas no validan unidades, significado físico ni comportamiento de consumidores no especificado; compatibilidad sintáctica no es semántica. |

## 3. Qué aportan las fuentes primarias

Esta sección separa **capacidades documentadas** de la matriz **propuesta**. La fuente no implica que el proyecto haya activado el servicio.

| Fuente | Hecho documentado relevante | Uso propuesto y límite |
|---|---|---|
| **GitHub rulesets [G1]** | Reglas para restringir actualizaciones/eliminaciones y bloquear *force push*, además de controles de revisión en pull requests. | Sostener condiciones de Git/merge. Las reglas y bypass deben configurarse y auditarse; el documento no crea el repositorio. |
| **GitHub CODEOWNERS [G2]** | Propietarios de rutas pueden requerirse como revisores en ramas protegidas. | Asociar dominio y rutas sensibles. Revisar patrones, vigencia y aprobaciones posteriores a cambios. |
| **GitHub push protection [G3]** | Detecta secretos reconocidos y puede bloquear pushes que los contienen. | Control preventivo complementario; no detecta todos los formatos ni repara exposición previa. |
| **GitHub deployment reviews [G4]** | Entornos protegidos pueden exigir revisión antes de un despliegue. | Separar autorización humana e identidad de release. Una revisión no demuestra que el despliegue sea seguro o reversible. |
| **GitHub Dependency Review [G5]** | Examina cambios de dependencias y vulnerabilidades en pull requests. | Aplicar política de versiones, licencias y umbrales; conservar revisión humana para desconocidos. |
| **OWASP / NIST [G6, G7]** | La inyección requiere defensas fuera del prompt, mínimo privilegio y validación; las mitigaciones no son completas. | Gateway determinista y permisos externos. Ningún filtro o juez LLM es autorización suficiente. |
| **JSON Schema / OpenAPI [G8, G9]** | JSON Schema define validación estructural y anotaciones; OpenAPI describe contratos HTTP. | Fixtures y diffs de compatibilidad. No prueban semántica física, unidades ni comportamiento omitido. |
| **OPA policy testing [G10]** | OPA admite pruebas de políticas y `--fail-on-empty` para fallar si no se ejecutan pruebas. | Evitar éxito por suite vacía en políticas OPA; no sustituye CI independiente ni prueba otros lenguajes/sistemas. |

## 4. Prioridad propuesta para T4

1. **Antes de escrituras de agentes:** sandbox y autorización de herramientas, raíces/rutas propiedad de tareas, credenciales mínimas y evidencia externa.
2. **Antes de crear el repositorio objetivo:** refs protegidas, CODEOWNERS, revisión independiente, CI requerida y despliegue separado.
3. **Antes de conectar campo o datos:** dispositivos y DB en solo lectura por defecto, autorización deny-by-default y clasificación explícita.
4. **Tratar el contenido ya público de Firebase como expuesto:** decidir clasificación y publicación sin asumir que una regla futura borra accesos pasados.
5. **Convertir cada fila aceptada en un artefacto T4 propio:** responsable, condición, fallo cerrado, evidencia, prueba adversarial y procedimiento de excepción.

La matriz no autoriza implementación, compras, Git, despliegue, escritura de dispositivos ni selección de productos. T4 debe decidir qué controles son exigibles y dónde existe autoridad real para aplicarlos.

## Fuentes primarias

Todas consultadas el **2026-12-07**.

1. **G1 — GitHub:** [Available rules for rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets).
2. **G2 — GitHub:** [About code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners).
3. **G3 — GitHub:** [Push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection).
4. **G4 — GitHub:** [Review deployments](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/review-deployments).
5. **G5 — GitHub:** [Configuring the dependency review action](https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/configuring-the-dependency-review-action).
6. **G6 — OWASP:** [LLM Prompt Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html).
7. **G7 — NIST:** [AI 100-2e2025, Adversarial Machine Learning](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf) y [Least Privilege](https://csrc.nist.gov/glossary/term/least_privilege).
8. **G8 — JSON Schema:** [Draft 2020-12 Core, especialmente §12.4](https://json-schema.org/draft/2020-12/json-schema-core) y [Validation, especialmente §6](https://json-schema.org/draft/2020-12/json-schema-validation).
9. **G9 — OpenAPI Initiative:** [OpenAPI Specification 3.1.1](https://spec.openapis.org/oas/v3.1.1.html).
10. **G10 — Open Policy Agent:** [Policy Testing](https://www.openpolicyagent.org/docs/latest/policy-testing/).
