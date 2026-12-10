# Contratos del proyecto

> **Estado: los contratos `00`–`04` están aprobados en su línea base normativa (`DEC-021`, `DEC-024`, 2026-12-08); ninguno está implementado todavía.** El contrato `05` define el procedimiento de revisión integral independiente. Mantienen explícitamente abiertos el modelo JSON definitivo (`DEC-018`), los datasheets (`DEC-019`), los umbrales numéricos (`Q-014`/`Q-021`), los roles de API (`Q-022`) y la integración institucional (`G-4`/`DEC-012`). Un contrato describe significado y compatibilidad; no demuestra que exista un productor o consumidor operando.

## Ruta de lectura

1. [Modelo conceptual del dominio](../dominio/modelo-conceptual.md) y [flujos del núcleo](../arquitectura/07-flujos-del-nucleo.md): invariantes y responsabilidades.
2. [Semántica base](00-semantica-base.md): identidad, tiempo, unidades, ausencia, calidad, procedencia y versionado.
3. Contratos específicos 01–04 en versión propuesta 0.1: telemetría, MQTT/Mosquitto, disponibilidad y API de lectura. La revisión integral de coherencia y seguridad es el contrato 05.
4. [Límites modulares](../arquitectura/06-limites-modulares.md) y [mecanismos de control](../investigacion/mecanismos-de-control.md): quién posee cada dato y qué debe verificarse.

## Inventario

| Contrato | Propósito | Estado |
|---|---|---|
| [00 · Semántica base](00-semantica-base.md) | Vocabulario común y compatibilidad para todos los contratos. | **Aprobado en reglas base (DEC-021, DEC-022)**; §12 abierto |
| [01 · Telemetría y eventos](01-telemetria.md) | Sobre, tipos, ventanas, heartbeat, estados y errores. | **Aprobado en línea base (DEC-024)**; JSON final abierto (`DEC-018`) |
| [02 · MQTT / Mosquitto](02-mqtt.md) | Temas, identidad, QoS, retained, LWT, expiración y acuses. | **Aprobado en línea base (DEC-023, DEC-024)**; `Q-015`/`Q-020` abiertos |
| [03 · Disponibilidad y frescura](03-disponibilidad.md) | Facetas de comunicación, operación y energía; umbrales abiertos. | **Aprobado en línea base (DEC-024)**; umbrales y `G-4` abiertos |
| [04 · API de lectura](04-api-lectura.md) | Consultas, permisos, paginación, errores y sobre de respuesta. | **Aprobado en línea base (DEC-023, DEC-024)**; `Q-021`/`Q-022` abiertos |
| [05 · Revisión integral](05-revision-integral.md) | Criterios y procedimiento de revisión independiente de coherencia y seguridad. | **Contrato de revisión vigente (0.1)** |
| [Esquemas de mensaje](esquemas/README.md) | Sobre canónico v1.0 en JSON Schema y ejemplo sintético. | **Propuesto**; vocabulario por perfiles abierto |

## Reglas de propiedad y revisión

- Cada contrato DEBE tener responsable, versión, consumidores y política de compatibilidad.
- Un cambio incompatible exige versión mayor, coexistencia y migración.
- El JSON de Firebase es una fuente heredada, no el contrato objetivo.
- Un contrato no otorga permisos ni aprobación de implementación.
- Solo un responsable humano competente aprueba los contratos; un agente no puede autoaprobar.
