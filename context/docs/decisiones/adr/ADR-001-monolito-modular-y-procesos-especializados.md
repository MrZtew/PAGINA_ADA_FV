# ADR-001 — Monolito modular y procesos especializados

**Estado: Aprobado en dirección arquitectónica mediante DEC-020 (2026-12-08); no implementado.** Django/DRF (`DEC-028`) y Celery/Redis (`DEC-032`) quedaron decididos después. Este ADR no aprueba microservices ni despliegue.

## Contexto

El núcleo necesita límites claros sin introducir prematuramente complejidad distribuida. Ingesta, consultas, replay e integración tienen ritmos y fallos distintos. A la vez, identidad, procedencia y transacciones de dominio exigen reglas comunes. Las cuatro capas y los pilares están delimitados, pero no existe implementación objetivo ni medición de carga.

## Decisión

Adoptar como **candidato de diseño** un monolito modular para casos de uso de dominio y consulta, con procesos especializados opcionales para ingesta, agregación/replay, proyecciones e integración. Cada módulo es único escritor de sus datos; los demás acceden mediante contratos versionados, incluso si comparten proceso o PostgreSQL. No se permiten joins, escrituras ni migraciones directas entre módulos.

La separación de procesos se justificará por concurrencia, aislamiento de fallos o recuperación medidos. No cambia la propiedad de datos ni crea garantías distribuidas. Cada efecto declara idempotencia, commit, timeout y evidencia propios.

## Alternativas

- **Monolito sin límites internos:** menor número inicial de piezas, pero favorece acoplamiento y violación de propiedad; no se recomienda.
- **Microservices por entidad o capa:** permite despliegue independiente, pero multiplica red, operación y consistencia sin evidencia que lo justifique; no aprobado.
- **Un único proceso para toda carga:** puede ser suficiente para una primera evaluación, pero no se impone antes de medir ingesta, replay y consultas.

## Consecuencias

- Se pueden probar módulos y flujos por separado y posponer la elección de framework. (El framework se decidió después por `DEC-028`.)
- Los procesos especializados requieren contratos, observabilidad, reintentos, backpressure y reconciliación explícitos.
- Compartir base no elimina el trabajo de aislar esquemas, migraciones y permisos por propietario.
- Escalar réplicas no resuelve duplicados, orden, colas finitas ni recuperación.
- La topología final queda condicionada a workload, recursos universitarios y aprobación operativa.

## Evidencia

[Límites modulares propuestos](../../arquitectura/06-limites-modulares.md), [flujos del núcleo](../../arquitectura/07-flujos-del-nucleo.md), [pilares transversales](../../arquitectura/05-pilares-transversales.md) e [INV-01–INV-12 del modelo conceptual](../../dominio/modelo-conceptual.md). La organización por capas está aprobada mediante [DEC-007](../registro-decisiones.md), no así la forma de despliegue.

## Preguntas abiertas

Q-014/Q-015/Q-018: frescura, recursos, concurrencia y capacidad que justificarían procesos adicionales. Q-017: aprobadores de arquitectura y despliegue (resuelta por `DEC-026`). Se requieren mediciones antes de convertir esta candidatura en decisión tecnológica.
