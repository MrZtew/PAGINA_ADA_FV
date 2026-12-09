# ADR-006 — Integración institucional con operación independiente

**Estado: Aprobado mediante DEC-004 para independencia del núcleo y existencia de conexión.** Dirección de flujo, fuente de verdad, contrato, autenticación, red y seguridad detallada permanecen abiertos; no hay integración implementada por este ADR.

## Contexto

El proyecto debe conectarse con la base institucional sin depender operativamente de ella. Compartir identidades o tablas podría fusionar historias, propagar fallos y convertir al sistema externo en fuente de verdad implícita. Los consumidores y la dirección del intercambio aún no están definidos.

## Decisión

Mantener adquisición, ingesta y persistencia del núcleo independientes de la disponibilidad institucional, y establecer la conexión mediante una frontera anticorrupción con contratos versionados y mapeos externos. Los identificadores institucionales no sustituyen `bank_id`, dispositivo, equipo ni otras identidades internas.

Cada flujo deberá acordar dirección, fuente de verdad, autorización, minimización, idempotencia, errores y reconciliación antes de implementarse. Reintentos y pendientes serán acotados; la indisponibilidad externa queda aislada y visible. Una cola/outbox es candidata, no mecanismo aprobado. Ningún intercambio puede crear comandos remotos a campo.

## Alternativas

- **Base institucional como condición o fuente de verdad del núcleo:** contradice DEC-004 y acopla disponibilidad e identidad.
- **Acceso directo a tablas internas/externas:** evita contratos explícitos, pero crea acoplamiento de esquema, seguridad y migraciones; no permitido.
- **Núcleo completamente aislado sin conexión:** preserva independencia, pero omite la conexión también aprobada.
- **Integración por contrato y mapeos:** satisface la restricción; su protocolo y dirección concretos siguen abiertos.

## Consecuencias

- Se necesitan adaptadores, mapeos con versión/vigencia, autorización y evidencia de entregas/reconciliación.
- La institución puede fallar sin detener el núcleo; los pendientes envejecen bajo una política explícita y no se promete entrega externa sin pérdida.
- Un cambio de ID externo no reescribe historia interna.
- Los datos entrantes, si la dirección futura los admite, deben validarse en una zona aislada antes de cualquier efecto canónico.
- La frontera no puede usarse para eludir DEC-005 ni DEC-008.

## Evidencia

[DEC-004](../registro-decisiones.md), [modelo conceptual e INV-01/INV-11](../../dominio/modelo-conceptual.md), [flujos del núcleo](../../arquitectura/07-flujos-del-nucleo.md) y [límites modulares M-07](../../arquitectura/06-limites-modulares.md). Estas fuentes aprueban la restricción general, no el diseño detallado.

## Preguntas abiertas

Q-008 y OPEN-006: dirección, contrato, autenticación, red, fuente de verdad y fallo independiente. Q-001/Q-017: clasificación y aprobadores. También faltan límites de pendientes, idempotencia externa, frecuencia, reconciliación y manejo de errores; no se resuelven por elegir una tecnología.
