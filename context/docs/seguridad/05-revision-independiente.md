# Revisión integral de coherencia y seguridad (`RI-2026-12-08-C`)

> **Actualización posterior 2026-12-08 (`DEC-020`–`DEC-024`):** después de emitirse este informe, el responsable humano aprobó `ADR-001/003/004` y la línea base de contratos `00`–`04`, y cerró en texto los hallazgos `RI-001` (`G-3`), `RI-003` (`G-6`), `RI-004` (`02-registro-seguridad.md` y `ADR-004`) y `RI-005` (`00` y `01`). Permanece abierto únicamente **`RI-002` (`G-4`)** por falta de la API institucional (`DEC-012`). Conforme a `05-revision-integral.md` §8, este documento conserva el veredicto histórico previo a esas correcciones y deberá reejecutarse tras terminar `GUARDRAILS.md` antes del primer push a GitHub.

> **Estado: informe emitido bajo [05 · Contrato de revisión integral](../contratos/05-revision-integral.md).** No edita ni aprueba contratos, arquitectura, despliegue ni guardrails.

## 7.1 Encabezado

```text
Revisión: RI-2026-12-08-C
Fecha UTC: 2026-12-09T00:08Z
Alcance y versiones/estados revisados: 65 archivos Markdown del proyecto (README.md, AGENTS.md, GUARDRAILS.md, skills/README.md, referencias/README.md, odd/tasks/fundacion-documental.md y 59 archivos bajo docs/), incluyendo contratos 00–05 (propuesta 0.1), DEC-001–DEC-019, OPEN-001–OPEN-010, Q-001–Q-022, INV-01–INV-12, M-01–M-09, RNF (31), ADR-001–ADR-006, TB-1–TB-12, TM-01–TM-20, SEC-001–SEC-023 y G-1–G-7. Se excluye referencias/usb-prototipo/ como especificación.
Insumos ausentes o limitaciones: (1) API institucional de crudos (DEC-012) sin documentación ni acceso (G-4 abierto); (2) datasheets oficiales y mapas de registros externos (DEC-019) no aportados en esta etapa (diferidos a futura carga de PDFs); (3) intento de subagente read-only externo (a0a0695f-719c-43bc-8571-14ca52dfdb1d) falló por cuota del proveedor (RESOURCE_EXHAUSTED 429), sin reintento ni cambio de modelo; (4) 68 enlaces externos no consultados sin red; (5) sin worktree Git ni código/infraestructura desplegada.
Independencia declarada: Ejecutada por solicitud explícita del responsable humano («tu cuentas como revisor independiente btw cierralo») por una sesión distinta al autor original de T1–T24. Independiente respecto a T1–T24 (contratos 00–04, modelo de amenazas, registro SEC, cumplimiento, arquitectura, ADRs y migración); NO independiente respecto a las adiciones de esta misma sesión en T25–T27 (prototipo-firmware-y-datos.md, 04-hoja-de-ruta-agentes.md, DEC-013–DEC-019 y actualizaciones asociadas).
```

## 7.2 Veredicto por criterio

| Criterio | Veredicto | Evidencia resumida | Hallazgos relacionados |
|---|---|---|---|
| C1 · Coherencia normativa | **cumple con observaciones** | `DEC-001`–`DEC-019` coherentes en `AGENTS.md`, `README.md`, `docs/arquitectura/`, `docs/dominio/` y `docs/contratos/`; quedan menciones rezagadas previas a `DEC-009` y falta contraste `DEC-009`–`DEC-019` en seguridad. | RI-004 |
| C2 · Trazabilidad | **cumple** | Verificación directa en 65 Markdown: 19 `DEC`, 10 `OPEN`, 22 `Q`, 12 `INV`, 9 `M`, 31 `RNF`, 6 `ADR`, 12 `TB`, 20 `TM`, 23 `SEC` y 7 `G`; 0 referencias indefinidas. | — |
| C3 · Cumplimiento contractual | **no cumple** | `G-1`, `G-2`, `G-5` y `G-7` presentes en `01 §§5–6`, `02 §2`, `04 §§1–2,7`; permanecen abiertos `G-3` (`SEC-021`), `G-4` (`SEC-003/016/017`) y `G-6` (`SEC-010`). | RI-001, RI-002, RI-003 |
| C4 · Cobertura de amenazas | **cumple** | `01-modelo-amenazas.md:45-83` cubre `TB-1`–`TB-12` mediante `TM-01`–`TM-20`, todas vinculadas a `SEC`; `SEC-001` declarado requisito meta en `§6:88`. | — |
| C5 · Consistencia entre contratos | **cumple con observaciones** | `01`–`04` preservan identidades opacas (`00 §3`), UTC/ventanas (`00 §4`), unidades/SoC (`00 §5`), ausencia (`00 §6`), calidad (`00 §7`) y versionado (`00 §2`). Referencia menor rezagada en `00 §8` y `01 §10`. | RI-005 |
| C6 · Sobreafirmaciones | **cumple** | 0 afirmaciones de controles habilitados, implementación objetivo, aprobación humana por agentes, `exactly-once` o frescura por `online=true` en documentos vigentes. | — |
| C7 · Enlaces e IDs | **cumple con observaciones** | Chequeo Python: 65 archivos Markdown, 279 enlaces locales verificados (0 rotos), 65/65 alcanzables desde `README.md`, 0 IDs sin definición; 68 URLs externas no consultadas. | — |

## 7.3 Tabla de hallazgos

| ID | Criterio | Severidad | Evidencia `archivo:línea` | Hallazgo | Corrección acotada | Bloqueante |
|---|---|---|---|---|---|---|
| RI-001 | C3 | Alta | `docs/contratos/02-mqtt.md:85-103`, `docs/contratos/04-api-lectura.md:1-15,92-95`, `docs/seguridad/02-registro-seguridad.md:31`, `docs/seguridad/03-cumplimiento-contratos.md:66-69` | Gap `G-3` (`SEC-021`): los contratos `02` y `04` (ni la futura capa Docker) todavía no fijan la admisión de imágenes y dependencias por digest, lockfiles y SBOM/SPDX; crítico antes de publicar repo o desplegar contenedores (`DEC-017`). | Incorporar en `02`, `04` y la especificación Docker la regla obligatoria de fijación por digest, lockfiles y revisión SPDX. | sí |
| RI-002 | C3 | Alta | `docs/contratos/03-disponibilidad.md:79`, `docs/seguridad/02-registro-seguridad.md:13,26-27`, `docs/seguridad/03-cumplimiento-contratos.md:71-74` | Gap `G-4` (`SEC-003`, `SEC-016`, `SEC-017`): falta el contrato por flujo de integración institucional; limitado por ausencia de documentación y acceso a la API institucional (`DEC-012`, `Q-008`). | Mantener el módulo/integración institucional diferido hasta obtener contrato oficial; no bloquea el núcleo independiente (`DEC-004`), pero impide declarar aptitud integral completa. | sí |
| RI-003 | C3 | Alta | `docs/contratos/00-semantica-base.md:113-135`, `docs/contratos/01-telemetria.md:16-35,86-93`, `docs/contratos/02-mqtt.md:66-72`, `docs/seguridad/03-cumplimiento-contratos.md:81-84` | Gap `G-6` (`SEC-010`): integridad y autenticidad de aplicación sin decisión humana (`Q-019`) ni regla en `00`–`02` además del transporte TLS y la identidad del broker. | Resolver `Q-019` (definir si basta TLS + identidad de cliente o se exige firma/HMAC por mensaje) y reflejarlo en `00`–`02`. | sí |
| RI-004 | C1 | Media | `docs/seguridad/02-registro-seguridad.md:35-48`, `docs/decisiones/adr/ADR-004-ingesta-idempotente-y-replay.md:25` | `02-registro-seguridad.md:41` mantiene «sin activar TimescaleDB por conveniencia» y §2 no contrasta `DEC-009`–`DEC-019` (incluida la apertura pública de GitHub `DEC-017`); `ADR-004:25` dice «TimescaleDB no la resuelve y sigue abierto» pese a `DEC-009`. | Actualizar `02-registro-seguridad.md` (contraste `DEC-009`–`DEC-019`) y alinear `ADR-004:25` con la adopción condicionada de `DEC-009`. | no |
| RI-005 | C5 | Baja | `docs/contratos/00-semantica-base.md:126`, `docs/contratos/01-telemetria.md:155` | `00 §8` refiere «T3-B, todavía pendientes» cuando `01`–`02` ya existen como propuesta `0.1`; `01 §10` lista muestreo, retención y TimescaleDB sin enlazar lo decidido en `DEC-009`, `DEC-010`, `DEC-015` y `DEC-016`. | Actualizar notas de referencia cruzada en `00 §8` y `01 §10`. | no |

## 7.4 Veredicto final

**`no apto`**

**Justificación conforme a `05-revision-integral.md` §7.4:**
- Existen tres hallazgos bloqueantes en `C3` (`RI-001` / `G-3`, `RI-002` / `G-4` y `RI-003` / `G-6`).
- Persiste la limitación de independencia parcial respecto a los artefactos `T25`–`T27` modificados en esta misma sesión (aunque la base `T1`–`T24` sí corresponde a un autor distinto).
- **Lectura operativa:** mientras `G-4` (API institucional) y los datasheets externos (`DEC-019`) quedan como recordatorios externos que solo bloquean sus unidades dependientes, cerrar `RI-001` (`G-3` digests/Docker), `RI-003` (`G-6` integridad/`Q-019`), `RI-004` y `RI-005` —junto con la versión final de los guardrails de `GUARDRAILS.md`— es lo necesario antes de abrir el repositorio público en GitHub (`DEC-017`) y comenzar construcción paralela por unidades.
