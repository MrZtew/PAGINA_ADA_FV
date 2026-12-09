# ADR-003 — Adaptadores por perfil y modelo canónico con linaje crudo

**Estado: Aprobado en dirección arquitectónica mediante DEC-020 (2026-12-08); no implementado.** La normalización y el uso de adaptadores por perfil quedan aprobados como patrón. Los perfiles concretos, esquemas JSON definitivos, unidades y contratos específicos (`01`–`04`) permanecen pendientes de cierre/aprobación. El tratamiento del crudo sigue `DEC-011` (descarte tras validación y mapeo completo, conservando hash/procedencia y cuarentena acotada).

## Contexto

Los bancos pueden contener equipos y revisiones distintos. Firebase muestra aliases y estructuras provisionales cuyo diccionario no está completo. Normalizar sin evidencia podría mezclar identidades, unidades, signos o estados y perder extensiones del fabricante. La capa 3 necesita comparar datos sin ocultar procedencia ni calidad.

## Decisión

Diseñar un adaptador versionado por perfil fabricante/modelo/revisión. Cada adaptador transforma entradas deduplicadas a observaciones, eventos y heartbeats canónicos. Cada perfil declara interfaces, variables, unidad, escala, signo, frontera, calidad y extensiones con evidencia. El canónico mantiene vínculos con el payload crudo admitido, perfil/adaptador, esquema, configuración y ejecución.

El payload original se conserva cuando la política de seguridad, tamaño y retención lo permita. Si se exige representación exacta, no se sustituye por JSONB. Perfil desconocido, alias ambiguo o conversión sin validar produce error/cuarentena, nunca una inferencia silenciosa.

## Alternativas

- **Consumir directamente JSON de Firebase:** acopla el núcleo a aliases y estructura provisional; no resuelve heterogeneidad.
- **Modelo homogéneo de mínimo común denominador:** simplifica consultas, pero descarta extensiones y puede borrar significado físico.
- **Conservar solo crudo:** maximiza evidencia de entrada, pero no proporciona contrato común para análisis y consumo.
- **Conservar solo canónico:** impide explicar o repetir transformaciones y facilita pérdida de linaje.

## Consecuencias

- Añadir un equipo exige perfil, fixtures y revisión de dominio, no modificaciones implícitas en otros adaptadores.
- Se necesita gobierno de versiones, compatibilidad, retención de crudos y acceso a datos potencialmente sensibles.
- Replay puede reinterpretar crudos con una versión nueva sin cambiar tiempos ni observaciones originales; genera linaje y reconciliación.
- El canónico no convierte datos simulados en reales, estimaciones en mediciones ni heartbeat en telemetría fresca.
- No se fija aquí el esquema JSON, nombres físicos ni diccionario final de T3.

## Evidencia

[Modelo conceptual e INV-02/INV-03/INV-06–INV-08](../../dominio/modelo-conceptual.md), [fuentes de datos](../../arquitectura/01-fuentes-de-datos.md), [Firebase actual](../../investigacion/firebase-actual.md) y [flujos del núcleo](../../arquitectura/07-flujos-del-nucleo.md). Estas fuentes delimitan la necesidad, no validan perfiles concretos.

## Preguntas abiertas

Q-003/Q-006 y OPEN-004: diccionarios, aliases, perfiles, extensiones y normalización. Q-005: procedencia real de los datos. Q-011/OPEN-003: retención del crudo. Q-017: aprobación por especialidad (resuelta por `DEC-026`). Unidades, signos, enums y topología no se completan por intuición.
