# Registro de ADRs

Los Architecture Decision Records (ADR) conservan contexto, alcance y consecuencias de decisiones o propuestas arquitectónicas. **Un ADR no demuestra implementación, configuración, validación ni despliegue.** Las aprobaciones normativas y sus límites permanecen en el [registro de decisiones](../registro-decisiones.md); los vacíos, en [preguntas abiertas](../../preguntas-abiertas.md).

## Índice

| ADR | Tema | Estado explícito |
|---|---|---|
| [ADR-001](ADR-001-monolito-modular-y-procesos-especializados.md) | Monolito modular y procesos especializados | **Aprobado mediante DEC-020** (dirección); no aprueba framework ni despliegue. Django/DRF y Celery/Redis se decidieron después (`DEC-028`, `DEC-032`). |
| [ADR-002](ADR-002-postgresql-como-linea-base.md) | PostgreSQL como base objetivo y línea base | **Aprobado mediante DEC-001**; TimescaleDB adoptado después por DEC-009, con TSL aceptada por DEC-027. |
| [ADR-003](ADR-003-adaptadores-y-modelo-canonico.md) | Adaptadores por perfil, modelo canónico y linaje crudo | **Aprobado mediante DEC-020** (dirección); perfiles y diccionario definitivo abiertos. |
| [ADR-004](ADR-004-ingesta-idempotente-y-replay.md) | Ingesta idempotente y replay | **Aprobado mediante DEC-020** (dirección); `boot_id`+`sequence` por DEC-014, formato exacto abierto. |
| [ADR-005](ADR-005-sin-ruta-remota-de-comandos.md) | Sin ruta remota; programación física presencial | **Aprobado mediante DEC-008**. |
| [ADR-006](ADR-006-integracion-institucional-independiente.md) | Integración institucional con núcleo independiente | **Aprobado mediante DEC-004**; dirección y seguridad detallada abiertas. |

## Reglas de mantenimiento

1. No cambiar silenciosamente el alcance de un ADR aprobado: registrar una revisión o un ADR posterior con evidencia y responsable.
2. No convertir una recomendación de investigación en aprobación: en TimescaleDB hizo falta una decisión humana explícita (DEC-009), y su licencia TSL fue aceptada por DEC-027.
3. Mantener separadas las etiquetas **Propuesto**, **Aprobado** e **Implementado objetivo**. Actualmente estos ADRs no acreditan la última.
4. Enlazar consecuencias y preguntas abiertas; no cerrar contratos, claves, umbrales o despliegues por conveniencia.
5. Conservar el historial: una corrección añade contexto y sustituye el estado de forma trazable, sin borrar la decisión previa.
