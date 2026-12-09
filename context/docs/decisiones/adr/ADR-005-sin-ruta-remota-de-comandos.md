# ADR-005 — Sin ruta remota de comandos; programación física presencial

**Estado: Aprobado mediante DEC-008.** Describe una frontera obligatoria, no un control técnico ya implementado o verificado en despliegue.

## Contexto

El responsable corrigió explícitamente la hipótesis de escritura remota: los ESP32 solo se programan físicamente en campo. Agentes y backend trabajan con telemetría/estado recibidos mediante Mosquitto. Una alerta apoya una decisión humana y no habilita actuación sobre dispositivos.

## Decisión

No incluir topics, APIs, gateways ni rutas de comandos, control o programación remota hacia dispositivos. Mosquitto se limita a telemetría/estado para consulta y análisis. Las ACL, red y demás controles futuros deben denegar cualquier publicación de agentes dirigida a un dispositivo y registrar el intento sin secretos.

Toda programación o intervención es realizada por una persona autorizada, físicamente presente, mediante procedimiento de campo y con registro de mantenimiento. Esta frontera se aplica a ingesta, analítica, alertas, UI e integración institucional.

## Alternativas

- **Topic de comandos o gateway remoto:** contradice DEC-008 y queda fuera de la arquitectura actual.
- **Permitir comandos solo con aprobación humana remota:** sigue creando una ruta remota y no es una excepción válida.
- **Intervención física presencial documentada:** es la única vía aprobada.
- **Cambiar la frontera en el futuro:** exigiría decisión nueva, modelo de amenazas y rediseño explícito; este ADR no lo anticipa ni lo autoriza.

## Consecuencias

- Las alertas, diagnósticos e informes deben expresar evidencia e incertidumbre para personas, no órdenes ejecutables.
- Un agente no necesita ni debe recibir credenciales de escritura hacia campo.
- Las pruebas futuras deben demostrar ausencia de ruta y denegación de intentos, además de revisar configuración y dependencias.
- La intervención física conserva riesgos humanos y necesita procedimiento, responsables y trazabilidad.
- La disponibilidad de una alerta o del backend no condiciona la seguridad física del dispositivo.

## Evidencia

[DEC-008](../registro-decisiones.md), [frontera de fuentes](../../arquitectura/01-fuentes-de-datos.md), [consumo y decisiones](../../arquitectura/04-consumo-decisiones.md), [controles MQTT](../../investigacion/mqtt-mosquitto-controles.md) y [matriz de mecanismos de control](../../investigacion/mecanismos-de-control.md). La decisión procede de S14; las pruebas descritas son propuestas futuras.

## Preguntas abiertas

No está abierta la existencia de una ruta remota. Q-017: responsables y aprobadores del procedimiento (resuelta por `DEC-026`). Falta definir formato de registro presencial, evidencia de mantenimiento y verificación operativa de ACL/red sin convertir esos pendientes en una excepción a DEC-008.
