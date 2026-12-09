# Cumplimiento de los contratos frente al registro de seguridad

> **Estado: contraste actualizado tras `DEC-021`–`DEC-024` (2026-12-08).** Mide si los contratos 00–04 expresan cada requisito de [SEC-001..SEC-023](02-registro-seguridad.md). Un ✔ significa que la regla **completa** está escrita en esa sección. No significa implementación, configuración ni enforcement. `G-3` y `G-6` quedaron cerrados en texto contractual; solo permanece abierto `G-4` por ausencia de la API institucional (`DEC-012`).

## 1. Vocabulario

| Símbolo | Significado |
|---|---|
| **✔ §n** | La regla completa del SEC aplicable está escrita en la sección indicada. |
| **◐ §n** | La parte presente está citada y el resto queda registrado como G o P. |
| **P §n (pregunta)** | El requisito es aplicable y está pendiente de decisión humana con una pregunta pertinente y registrada. |
| **G (gap)** | El requisito es aplicable y falta en el texto. Se vincula con G-1..G-7. |
| **—** | No aplica a ese contrato. |

Una celda ✔ no equivale a «cumple» en general: solo afirma el alcance de su fila.

## 2. Matriz SEC × contratos

| SEC | 00 · Semántica | 01 · Telemetría | 02 · MQTT | 03 · Disponibilidad | 04 · API |
|---|---|---|---|---|---|
| **SEC-001** modelo de amenazas versionado | — | — | P (Q-017: responsable y revisión) | — | — |
| **SEC-002** sin rutas de comando; denegar y registrar intentos | — | ✔ §6 (G-7 corregido) | ✔ §2 (G-2 corregido) | — | ✔ §1 (G-7 corregido) |
| **SEC-003** independencia institucional | — | — | — | ◐ §7 (G-4) | — |
| **SEC-004** identidad y credencial por dispositivo | ◐ §3 (vínculo en ID-05; credencial en 02) | ◐ §2 (`device_ref` sin regla de vínculo) | ✔ §4 | — | — |
| **SEC-005** modo WiFi y claves de AP | — | — | P §10 (Q-020) | — | — |
| **SEC-006** rutas AP–LAN–broker–servicios | — | — | P §10 (Q-020) | — | — |
| **SEC-007** ACL de Mosquitto con mínimo privilegio | — | — | ✔ §4 | — | — |
| **SEC-008** TLS y ciclo de vida de certificados | — | — | ◐ §4 (TLS requerido); P §10 (Q-015) | — | — |
| **SEC-009** gestión de secretos | ◐ §7 (solo logs) | — | ◐ §8 (solo logs) | — | ◐ §7 (solo respuestas); P (Q-015: gestor, rotación) |
| **SEC-010** integridad y autenticidad de aplicación | ✔ §8 (DEC-022, G-6 cerrado en texto) | ✔ §2 (DEC-022, G-6 cerrado en texto) | ✔ §§4,6 (DEC-022, G-6 cerrado en texto) | — | — |
| **SEC-011** separación de roles y límites | — | — | ◐ §2 (roles MQTT; persistencia y consultas sin regla) | — | ◐ §1 (sin tablas internas); P §7 (Q-021: límites de tasa) |
| **SEC-012** proyecciones públicas sin identificadores de red ni ubicación | — | ✔ §5 (G-1 corregido) | — | P §6 (Q-001) | ✔ §§2,7 (G-1 corregido) |
| **SEC-013** autorización de servidor por recurso | — | — | — | ◐ §7 (`forbidden`); P (Q-022: reglas por recurso) | ✔ §§5,7 |
| **SEC-014** clasificación de datos y acceso Firebase | — | — | P §8 (Q-001, OPEN-010) | P §6 (Q-001, OPEN-010) | P §§7–8 (Q-001, OPEN-010) |
| **SEC-015** `/health` y errores sin topología | ◐ §9 | — | — | ◐ §7 | ✔ §§2,7 (G-5 corregido) |
| **SEC-016** contrato institucional | — | — | — | G §7 (G-4) | — |
| **SEC-017** autenticación institucional | — | — | — | G §7 (G-4) | — |
| **SEC-018** intervención física con persona presente | — | ✔ §6 (evento con actor, alcance, instante y resultado) | ◐ §2 (frontera física; aprobadores por `DEC-026`) | — | — |
| **SEC-019** administradores y aprobadores | P §13 (Q-017, resuelto por `DEC-026`) | — | — | — | — |
| **SEC-020** agentes sin escritura y contenido no confiable | — | — | ◐ §2 (sin credenciales de escritura; el resto en AGENTS/GUARDRAILS) | — | — |
| **SEC-021** dependencias e imágenes fijadas por digest | — | — | ✔ §8 (DEC-023, G-3 cerrado en texto) | — | ✔ §7 (DEC-023, G-3 cerrado en texto) |
| **SEC-022** respaldos protegidos y ensayados | — | P §10 (Q-011) | P §§6,10 (Q-011, Q-015) | — | — |
| **SEC-023** registro de auditoría sin secretos | — | — | ◐ §7 (alertas de fallos); P §7 (Q-011: retención/correlación) | — | ◐ §7 (sin retención); P §7 (Q-011: correlación) |

## 3. Lectura del resultado

- **Lo que sí está escrito:** identidad por dispositivo, ausencia de comandos, solo lectura en API, respuestas con errores acotados, separación de proyecciones públicas por red y ubicación, intervención física, integridad de mensajes v1 (`DEC-022` / `G-6`) y fijación por digest `@sha256` (`DEC-023` / `G-3`).
- **Lo que queda parcial (◐):** la mayoría de los requisitos de gestión de secretos, auditoría y acceso por recurso. Su parte faltante no se oculta: aparece como G o como P.
- **Lo que queda abierto por diseño (P):** modo WiFi/AP (`Q-020`), clasificación y acceso Firebase (`Q-001`), administración de secretos (`Q-015`), límites de tasa (`Q-021`), autorización por recurso (`Q-022`), respaldos (`Q-011`/`Q-015`) y retención de auditoría (`Q-011`). Los responsables de seguridad quedaron resueltos por `DEC-026`.
- **Lo que falta escribir (G):** únicamente la integración institucional (`G-4`), condicionada a recibir documentación y acceso de la Universidad (`DEC-012`).

**Conclusión:** con `G-3` y `G-6` cerrados en texto por `DEC-022` y `DEC-023`, los contratos `00`–`04` cubren los requisitos aplicables del núcleo; permanece abierto **`G-4`** para la integración institucional externa. La diferencia está registrada y no se presenta como enforcement operativo.

## 4. Gaps y correcciones

### G-1 — Identificadores de red y ubicación en proyecciones públicas

- **Estado:** corregido en 01 §5 (red e identificadores, incluida ubicación exacta) y en 04 §§2 y 7 (`sitio` condicionado por campo y audiencia). Pendiente de verificación independiente.
- **Contrato:** [01](../contratos/01-telemetria.md) §5; [04](../contratos/04-api-lectura.md) §§2, 7. Registro: SEC-012.

### G-2 — Lectura de configuración por el ESP32, ambigua frente a DEC-008

- **Estado:** corregido en 02 §2: el productor no recibe comandos ni configuración remota; cualquier cambio exige intervención física o decisión futura que reabra la frontera. Pendiente de verificación independiente.
- **Contrato:** [02](../contratos/02-mqtt.md) §2. Registro: SEC-002.

### G-3 — Imágenes y dependencias sin fijación por digest

- **Estado: cerrado en texto (`DEC-023`).** Exigido `@sha256`, lockfiles y revisión SPDX en `02 §8`, `04 §7` y `10-entorno-docker.md §3`. Su enforcement en CI queda pendiente.
- **Contrato:** [02](../contratos/02-mqtt.md) §8; [04](../contratos/04-api-lectura.md) §7. Registro: SEC-021.

### G-4 — Contrato de integración institucional inexistente

- **Estado: abierto.** Requiere un contrato por flujo con autenticación, custodia de credenciales, mapeos y reconciliación. No se inventan endpoints ni credenciales.
- **Contrato:** 03 §7. Registro: SEC-016, SEC-017.

### G-5 — `/health` con posible exposición de topología

- **Estado:** corregido en 04 §2: `/health` no revela topología, IPs, hosts, rutas, versiones de dependencias ni identificadores de red. Pendiente de verificación independiente.
- **Contrato:** [04](../contratos/04-api-lectura.md) §§2, 7. Registro: SEC-015.

### G-6 — Integridad y autenticidad de mensajes de aplicación

- **Estado: cerrado en texto para v1 (`DEC-022`).** Resuelto `Q-019` con transporte TLS + credencial única + ACL identidad-tema + `payload_sha256` en ingesta + deduplicación `boot_id`/`sequence`, asumiendo el riesgo residual y difiriendo firma/HMAC por payload.
- **Contrato:** [00](../contratos/00-semantica-base.md) §8; [01](../contratos/01-telemetria.md) §2; [02](../contratos/02-mqtt.md) §§4, 6. Registro: SEC-010.

### G-7 — Registro de intentos de comando denegados e intervenciones

- **Estado:** cerrado en el texto: 01 §6 define el evento de operación/seguridad con actor, alcance, instante y resultado; 02 §2 y 04 §1 registran la denegación sin secretos. La verificación independiente queda pendiente.
- **Contrato:** [01](../contratos/01-telemetria.md) §6; 02 §2; 04 §1. Registro: SEC-002.

## 5. Preguntas nuevas que sostienen las marcas P

| Pregunta | Motivo |
|---|---|
| **Q-019** | Autenticidad e integridad de aplicación (G-6, SEC-010). |
| **Q-020** | Modo WiFi/AP, custodia de claves y reglas de acceso a la LAN (SEC-005, SEC-006). |
| **Q-021** | Límites de tasa, tamaño y abuso (SEC-011). |
| **Q-022** | Modelo de autorización y roles por recurso (SEC-013). |

Q-001, Q-011, Q-015, Q-019, Q-020, Q-021, Q-022 y OPEN-010 se citan solo donde su contenido coincide con el requisito.
