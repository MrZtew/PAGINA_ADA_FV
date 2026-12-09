# ADR-002 — PostgreSQL como base objetivo y línea base

**Estado: Aprobado mediante DEC-001, exclusivamente para PostgreSQL como base objetivo.** PostgreSQL no está implementado por esta decisión. **TimescaleDB fue adoptado después por DEC-009**, con edición Community/TSL aceptada (`DEC-027`); OPEN-001 queda resuelta.

## Contexto

Firebase Realtime Database pertenece al prototipo provisional y el equipo aprobó PostgreSQL como destino. El proyecto necesita diseñar persistencia cruda/canónica, consultas, agregados, replay y respaldo sin presuponer que una extensión temporal sea necesaria. No hay esquema, workload representativo, benchmark, retención ni RTO/RPO aprobados.

## Decisión

Usar PostgreSQL como base objetivo y **PostgreSQL simple como línea base de diseño y comparación**. Los contratos de dominio, telemetría y API no deben depender de funciones de TimescaleDB.

TimescaleDB se evaluó por separado y DEC-009 decidió adoptarlo. Las condiciones de edición y licencia siguen vigentes:

- Apache 2 Edition solo se reconsiderará si funciones disponibles y un benchmark predeclarado muestran necesidad y ventaja frente a PostgreSQL simple.
- Community Edition se rige por la Timescale License (TSL), aceptada por el responsable (`DEC-027`). Gratuidad self-hosted no equivale a open source OSI ni cumple automáticamente DEC-006 por sí sola.

## Alternativas

- **Mantener Firebase como destino:** describe el provisional, no sustituye DEC-001; su migración y reglas de acceso siguen pendientes.
- **Adoptar TimescaleDB por volumen anticipado:** no justificado sin workload ni benchmark; puede añadir restricciones de claves, operación y licencia.
- **Particionar PostgreSQL anticipadamente:** no se adopta por defecto; debe justificarse con datos y consultas.
- **Otra base de datos:** no evaluada ni aprobada en este ADR.

## Consecuencias

- Deben diseñarse esquema, propiedad, índices, claves, migración Firebase, retención, backup y restauración.
- La idempotencia se resuelve en los contratos y efectos, no por elegir una base o extensión.
- JSONB no preserva byte a byte el JSON original; si se exige evidencia exacta se necesita representación y hash adicionales.
- Un volumen Docker no es backup. Restauración limpia y RTO/RPO requieren pruebas y objetivos aprobados.
- Cualquier evaluación TimescaleDB compara igualdad de datos, índices, recursos, datos tardíos y recuperación.

## Evidencia

[DEC-001](../registro-decisiones.md), [DEC-009](../registro-decisiones.md), [evaluación de TimescaleDB](../../investigacion/timescaledb.md) y [mensajería/almacenamiento](../../arquitectura/02-mensajeria-almacenamiento.md). La investigación recomendaba no adoptarlo por defecto; DEC-009 adoptó la extensión y DEC-027 aceptó su licencia TSL.

## Preguntas abiertas

Q-010/OPEN-001: resueltas (extensión adoptada y TSL aceptada); restan benchmark y capacidad. Q-011/OPEN-003: retención y respaldo. Q-015/Q-017: recursos, operación y aprobadores. Modelo físico, migración, RTO/RPO y consultas objetivo permanecen sin resolver.
