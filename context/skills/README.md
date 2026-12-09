# Skills del proyecto

> **Catálogo seleccionado a partir de colecciones reales; ninguna skill propia está escrita todavía.** Las skills son instrucciones de runtime bajo demanda: orientan cómo trabajar, pero **no son guardrails ni fronteras de seguridad**. No conceden permisos, no cambian contratos, no aprueban migraciones y no sustituyen pruebas, CI o revisión humana.

## Qué es y qué no es

| Es | No es |
|---|---|
| Conocimiento especializado y repetible, cargado cuando su trigger aplica. | Documentación narrativa para personas. |
| Una sugerencia estructurada y acotada. | Un permiso o una autorización técnica. |
| Un procedimiento con límites y contrato de salida. | Una excepción a una decisión registrada. |
| Una forma de conservar experiencia del equipo. | Un mecanismo determinista de bloqueo. |

Un control real vive en permisos, sandbox, gateway, broker, base de datos, CI, reglas del repositorio o aprobación humana. Ver [mecanismos de control](../docs/investigacion/mecanismos-de-control.md) y [guardrails](../GUARDRAILS.md).

## Fuentes investigadas

Consulta: **2026-12-07**; ampliación a pedido del responsable: **2026-12-08**. Se leyeron los catálogos primarios, no solo resúmenes de terceros.

| Fuente | Qué aporta | Licencia declarada | Conclusión |
|---|---|---|---|
| [obra/superpowers](https://github.com/obra/superpowers) | 15 skills de metodología de desarrollo: brainstorm, planificación, TDD, debugging, verificación, revisión, worktrees y meta-skills. | MIT | **No adoptar mientras se use Gentle AI/ODD**; solo tiene sentido en agentes sin esa configuración. Nunca la colección completa. |
| [anthropics/skills](https://github.com/anthropics/skills) | Skills documentales (PDF, DOCX, XLSX, PPTX), testing web, MCP, frontend, marca y otras. | Apache 2.0 en gran parte; verificar cada carpeta con su `LICENSE.txt`. | Adoptar PDF ahora; XLSX/DOCX/testing web cuando exista el artifact correspondiente. |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Un skill de calidad de interfaz con modos `critique`, `audit`, `polish`, `harden`, `bolder`, `clarify`, `colorize`, `animate`, etc. | Apache 2.0 | **Solo en la etapa de UI**, que está diferida. No instalar ahora. |
| [mattpocock/skills](https://github.com/mattpocock/skills) | Skills de ingeniería y productividad: `codebase-design`, `improve-codebase-architecture`, `tdd`, `diagnosing-bugs`, `domain-modeling`, `grill-with-docs`, `code-review`, `research`, `implement` y otras. | MIT | Adoptar piezas puntuales cuando exista código; `improve-codebase-architecture` es un sondeo que nunca cambia código y requiere issue tracker. |
| [PaulRBerg/agent-skills](https://github.com/PaulRBerg/agent-skills) | `deslop`, `codebase-design`, `code-polish`, `fresh-eyes-sweep`, `commit`, `large-file-refactor` y utilidades Git/GitHub. | MIT | `deslop` útil cuando exista código; no instalar la colección completa. |
| [LambdaTest/agent-skills](https://github.com/LambdaTest/agent-skills) | Skills de testing por framework: `pytest-skill`, JUnit, Playwright, Selenium, flaky tests y chequeos de agentes. | MIT | Tomar solo `pytest-skill` cuando exista suite Python; el resto es e2e web/mobile y no aplica todavía. |
| [agentskills.io/specification](https://agentskills.io/specification) | Formato `SKILL.md`, frontmatter, divulgación progresiva y referencias. | Especificación abierta | Base del formato: `name` coincide con el directorio; metadatos mínimos; cuerpo < 5000 tokens recomendado. |
| Skills Gentle AI ya instaladas | `cognitive-doc-design`, `skill-creator`, `skill-improver`, `judgment-day`, `frontend-design`, `chained-pr`, `work-unit-commits` y otras del harness. | Según instalación local | **No duplicarlas** con copias externas. |

### Colecciones de stack (evaluar, no adoptar todavía)

| Frente | Colección encontrada | Estado de decisión |
|---|---|---|
| PostgreSQL | `supabase/agent-skills`, `neondatabase/postgres-skills`, `microsoft/postgres-skills`, `gburd/postgres-agent-skills` | Evaluar una al iniciar el esquema físico; licencias y neutralidad de proveedor deben revisarse. PostgreSQL está decidido; ninguna skill está aprobada. |
| Django/DRF | `wsvincent/django-skills` (MIT), `jeffallan/claude-skills` (`django-expert`), `SufficientDaikon/archon` | Django está decidido (`DEC-028`); elegir al construir el backend. Licencia y calidad se revisan antes de instalar. |
| ESP32/Modbus | `esmail-sarhadi/esp32-agent-skills`, `JasonYANG170/esp-dev-skill` | Solo si se autoriza trabajo de firmware. Tratar como no confiables hasta revisión. |
| FV/pvlib | Proyectos de cálculo solar encontrados, no una skill autoritativa de pvlib | **No adoptar** una skill de terceros como autoridad científica; escribir la propia desde pvlib y el protocolo del proyecto. |
| MQTT | `mosquitto` de `magnus919/agent-skills` (MIT); `mqtt-iot` de `housegarofalo` | Evaluar al desplegar el broker; escribir la propia para el contrato de datos desde OASIS MQTT y Mosquitto. |

## Selección por etapas

### A. Ya disponible: no instalar

| Skill | Uso en este proyecto |
|---|---|
| `cognitive-doc-design` | Documentación extensa y revisable. |
| `skill-creator` / `skill-improver` | Crear y auditar skills propias. |
| `judgment-day` | Revisión adversarial cuando el riesgo lo justifique. |
| `work-unit-commits` / `chained-pr` | Cuando exista repositorio y código. |
| `frontend-design` | Etapa de presentación, diferida. |

### B. No adoptar mientras se use Gentle AI/ODD

Decisión del responsable (2026-12-08): estas skills son para agentes que no tengan Gentle AI instalado o configurado. Si se está usando Gentle AI, ODD ya cubre el flujo y no se usan, para no duplicarlo ni competir con él.

| Skill | Por qué no se usa con Gentle AI |
|---|---|
| `brainstorming`, `writing-plans`, `executing-plans` | ODD ya autoriza, explora, resuelve y rastrea el trabajo antes de escribir. |
| `test-driven-development`, `systematic-debugging`, `verification-before-completion` | Gentle AI ya impone test-first cuando aplica, diagnóstico por evidencia y verificación observada. |
| `requesting-code-review`, `receiving-code-review` | Se solapan con la revisión nativa y `judgment-day`. |

**No adoptar ahora de Superpowers:** `subagent-driven-development` y `dispatching-parallel-agents` se solapan con ODD/Gentle AI; `using-git-worktrees` y `finishing-a-development-branch` dependen del flujo Git; `writing-skills` duplica `skill-creator`; `using-superpowers` y `diagnosing-superpowers` son específicas de ese harness.

### C. Adoptar al iniciar cada frente

| Frente | Skill y origen | Cuándo |
|---|---|---|
| Datasheets e informes | `pdf` (instalado: commit `c82f95b`, Apache 2.0), `xlsx` y, si se necesita, `docx` de Anthropic | PDF adoptado 2026-12-08; XLSX/DOCX al procesar esos documentos. |
| Esquema PostgreSQL | Una colección de PostgreSQL evaluada | Al comenzar esquema/migraciones, no antes. |
| Backend Django | Skill de Django/DRF evaluada | Django está decidido (`DEC-028`); elegir al construir el backend. |
| Firmware ESP32 | Skill de ESP32/Modbus evaluada | Solo con autorización de campo; nunca escritura remota a dispositivos. |
| Frontend | `impeccable` + `frontend-design` ya disponible | Cuando comience la etapa de UI. |
| Testing web | `webapp-testing` de Anthropic | Cuando exista una aplicación web ejecutable. |
| Testing Python | `pytest-skill` de [LambdaTest/agent-skills](https://github.com/LambdaTest/agent-skills) (MIT) o `pytest` de [microsoft/debugpy](https://github.com/microsoft/debugpy) | Cuando exista la suite; coordinar con `test-driven-development` para no duplicar. |
| Limpieza y consolidación de código | `deslop` de [PaulRBerg/agent-skills](https://github.com/PaulRBerg/agent-skills) (MIT) | Cuando haya código propio y PRs que revisar; nunca sustituye `code-review` ni la revisión humana. Ojo: otros repos con el mismo nombre usan licencias distintas (uno declara CC BY-SA 4.0). |
| Arquitectura de la codebase | `improve-codebase-architecture` + `codebase-design` de [mattpocock/skills](https://github.com/mattpocock/skills) (MIT) | Cuando exista código; requiere issue tracker y sesión interactiva; solo propone y nunca cambia código. |

### D. Escribir propias (cuando haya experiencia real)

| Skill | Trigger | Frontera |
|---|---|---|
| `pv-validation-protocol` | M1/M2/M3, calibración, piranómetro | No afirmar validación local sin datos; no ajustar con el conjunto de prueba. |
| `offgrid-energy-accounting` | Balance FV–batería–carga, energía no usada | No convertir SoC en energía sin modelo validado; no llamar pérdida medida a un residuo. |
| `modbus-register-audit` | Registros, escalas, endianness, enums | No inventar registros ni signos; sin escrituras al equipo. |
| `data-contract-evolution` | Cambios de esquema, MQTT o API | No aprobar contratos ni claves de idempotencia sin evidencia. |
| `mqtt-ingestion-operations` | Topics, sesiones, replay, duplicados | No prometer exactly-once ni ausencia de pérdida. |
| `evidence-based-documentation` | Investigación, decisión, informe | Distinguir observado, inferido, pendiente y aprobado; citar fuentes. |
| `agent-repository-safety` | Permisos, secretos, datos públicos | Es guía: nunca el único control de seguridad. |

Estas skills **no se escriben todavía**: crear una sin trigger real y experiencia probada produciría instrucciones vacías. Su puerta es la sección siguiente.

### E. Skills por contrato (implementación)

Mapeo entre cada contrato de `docs/contratos/` y las skills útiles para implementarlo. Una skill listada no está instalada: la columna Estado dice cuándo evaluarla.

**Obligatorio:** antes de implementar un contrato, el agente DEBE cargar la skill de su fila y declararlo en el handoff o PR. Si aplican dos filas, carga ambas. Si no hay skill disponible, lo reporta y espera.

| Contrato | Qué se implementa | Skill o colección candidata | Licencia | Estado |
|---|---|---|---|---|
| 00 · Semántica base | Esquemas JSON, unidades, ausencia, calidad y versionado | `api-contract-sentinel` (`jovd83`); `codebase-design` (ya instalada) | Sin licencia declarada (no copiar) / MIT | Evaluar solo si publica licencia |
| 01 · Telemetría y eventos | Sobre, ventanas, heartbeat y fixtures de validación | `pytest-skill` (`LambdaTest/agent-skills`); `domain-modeling` (`mattpocock/skills`, MIT) | MIT | Al escribir las pruebas |
| 02 · MQTT/Mosquitto | Broker, ACL, TLS, colas, persistencia y backup | `mosquitto` (`magnus919/agent-skills`) | MIT | Evaluar al desplegar el broker |
| 03 · Disponibilidad y frescura | Reglas de frescura, estados y proyecciones | `codebase-design`; skill propia `mqtt-ingestion-operations` | MIT | Escribir la propia con experiencia real |
| 04 · API de lectura | DRF, serializers, permisos, OpenAPI, paginación | `django-skills` (`wsvincent`, MIT); `api-contract-test` (`Mohammad-Albaba`, MIT); `drift-testing` (`pactflow`, MIT) | MIT | Adoptar al construir la API |
| 05 · Revisión integral | Revisión independiente, coherencia y enlaces | `judgment-day` (harness); `code-review` (`mattpocock`, MIT); `improve-codebase-architecture`; `deslop` | MIT | Ya disponible |
| Transversal | Datasheets y documentación | `pdf` (instalada); `cognitive-doc-design` (harness) | Apache 2.0 | Instalada |

No instalar una skill por contrato sin revisar su `SKILL.md`, scripts y dependencias. Las skills orientan; los contratos y las pruebas verifican.

**Instaladas en `context/skills/` (2026-12-08):** `api-contract-test`, `code-review`, `codebase-design`, `deslop`, `django`, `domain-modeling`, `grill-me`, `grilling`, `improve-codebase-architecture`, `mosquitto`, `pdf` y `pytest-skill`. Cada una conserva su licencia. Las demás filas siguen como candidatas.

## Regla de no duplicación

Antes de agregar una skill:

1. Verificá si el harness ya la ofrece.
2. Verificá si la necesidad es realmente repetida y específica del proyecto.
3. Preferí documentación ordinaria si el patrón es trivial o de una sola vez.
4. No instales colecciones completas: Superpowers define un flujo propio que competiría con ODD; Impeccable pertenece a una etapa diferida.

## Procedimiento de incorporación

1. Fijar repositorio, commit/tag y licencia.
2. Revisar el `SKILL.md`, scripts y dependencias; no otorgar permisos extra.
3. Conservar la licencia y atribución.
4. Adaptar la `description` al trigger del proyecto sin prometer capacidades.
5. Probar que se activa en casos correctos y no en casos inseguros.
6. Registrar la skill en este catálogo y en `AGENTS.md` si corresponde.
7. Reportar cualquier skill no verificada como tal.

## Formato de una skill propia

```text
skills/<nombre>/
├── SKILL.md
├── references/   # opcional, archivos locales
└── assets/       # opcional: plantillas o fixtures
```

Frontmatter mínimo según la especificación Agent Skills:

```yaml
---
name: <nombre-igual-al-directorio>
description: "Trigger: <palabras clave>. <qué hace y cuándo usarla>."
license: Apache-2.0
metadata:
  author: "<usuario>"
  version: "1.0"
---
```

El cuerpo debe ser conciso y usar divulgación progresiva: activación, reglas duras, puertas de decisión, pasos, contrato de salida y referencias locales. Una descripción larga no reemplaza instrucciones verificables.
