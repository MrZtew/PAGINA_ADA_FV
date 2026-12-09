# Límites modulares propuestos

> **Estado: propuesta arquitectónica; no es una implementación ni una selección de framework.** Los módulos describen responsabilidades y propiedad conceptual de datos. No describen paquetes, tablas, servicios desplegados ni equipos ya asignados. Mosquitto, PostgreSQL y TimescaleDB están decididos pero no implementados; la edición TSL de TimescaleDB está aceptada (`DEC-027`).

## Propósito y reglas de lectura

Estos límites traducen el [modelo conceptual](../dominio/modelo-conceptual.md) y los [flujos del núcleo](07-flujos-del-nucleo.md) a unidades que futuros agentes puedan cambiar y probar sin romper las invariantes INV-01–INV-12. Conservan las cuatro capas de [DEC-007](../decisiones/registro-decisiones.md) y los [cuatro pilares transversales](05-pilares-transversales.md). No añaden una quinta capa ni convierten cada módulo en un microservicio.

«Propietario del fallo» identifica la responsabilidad que debe detectar, clasificar, contener y aportar evidencia. No significa que ese módulo pueda ocultar el fallo, reparar datos de otro propietario ni prometer recuperación no demostrada.

## Forma de despliegue candidata

Se propone evaluar un **monolito modular para el núcleo de dominio y consulta**, acompañado por **procesos especializados de ingesta y trabajos** cuando su concurrencia, recuperación o cadencia lo justifique:

- el núcleo modular concentra casos de uso y contratos de aplicación con límites explícitos;
- un proceso de ingesta puede consumir telemetría, validar, deduplicar y solicitar persistencia sin acoplar ese ritmo a consultas;
- trabajos de agregación, replay, proyecciones e integración pueden ejecutarse y reintentarse por separado, usando los mismos contratos versionados;
- compartir un despliegue o una base PostgreSQL no autoriza compartir tablas, transacciones o acceso interno entre módulos;
- una frontera de proceso no garantiza durabilidad, entrega única ni aislamiento: cada efecto necesita su propia política de idempotencia y fallo.

Esta candidatura busca reducir complejidad distribuida sin impedir escalar los flujos con necesidades distintas. **No aprueba Python, Celery, Redis, Docker Compose ni otros frameworks; tampoco aprueba microservices.** Django y DRF quedaron decididos por `DEC-028`, y Celery/Redis por `DEC-032`. La topología final requiere decisiones posteriores. Ver [ADR-001](../decisiones/adr/ADR-001-monolito-modular-y-procesos-especializados.md).

## Catálogo de módulos y propiedad

### M-01 — Perfiles, adquisición y adaptadores

- **Capa:** 1. Fuentes de datos; participa en normalización dentro del recorrido de ingesta sin apropiarse de ella.
- **Responsabilidad:** describir por fabricante/modelo/revisión las capacidades, interfaces condicionales, variables, unidades, escalas, signos, enums y extensiones; interpretar crudos mediante adaptadores versionados sin inventar semántica.
- **Datos propios:** definiciones y versiones de perfiles, mapeos de aliases, reglas de conversión y asociaciones de aplicabilidad. La configuración efectiva se gobierna con M-09.
- **Entradas:** evidencia de fabricante/firmware, crudo deduplicado, contexto de dispositivo/equipo y versiones aplicables.
- **Salidas:** observaciones, eventos o heartbeats canónicos candidatos, extensiones del fabricante y errores de perfil/conversión con linaje.
- **Dependencias permitidas:** contratos de M-02, contexto de configuración de M-09 e interfaces públicas invocadas por M-03.
- **Dependencias y efectos prohibidos:** escribir directamente persistencia de M-04, emitir comandos o programación remota, sustituir fallos por cero, inferir unidades/signos por nombres ni suponer Modbus universal.
- **Propietario del fallo:** perfiles/adquisición, con revisión de campo o dominio físico; perfil desconocido o conversión ambigua debe detener esa normalización y devolver un motivo trazable.
- **Punto de extensión:** añadir un perfil/adaptador nuevo y versionado con fixtures, evidencia y compatibilidad, sin modificar adaptadores de otros fabricantes.

### M-02 — Contratos de telemetría y eventos

- **Capa:** contrato transversal entre capas 1 y 2, consumido también por 3 y 4.
- **Responsabilidad:** definir versiones, identidades, tipos de mensaje, instantes/ventanas, calidad, procedencia, errores y reglas de compatibilidad para telemetría, estado, heartbeat y eventos.
- **Datos propios:** documentos de contrato, esquemas, fixtures válidos/inválidos y registro de compatibilidad; no es dueño de los payloads recibidos.
- **Entradas:** modelo conceptual, evidencia del productor y necesidades explícitas de consumidores.
- **Salidas:** contratos versionados, resultados de validación y motivos de rechazo/cuarentena.
- **Dependencias permitidas:** lenguaje del dominio y revisión conjunta con M-01, M-03 y M-08.
- **Dependencias y efectos prohibidos:** persistir mensajes, elegir QoS/ACL por sí solo, cerrar claves de idempotencia sin evidencia, aceptar «última versión» como linaje o convertir validez sintáctica en validez física.
- **Propietario del fallo:** gobierno de contratos; una versión desconocida o incompatible se rechaza o cuarentena según el contrato, sin relajar la validación.
- **Punto de extensión:** nueva versión o tipo de mensaje con análisis de compatibilidad, fixtures, migración y aprobación de los consumidores afectados.

### M-03 — Ingesta, recepción e idempotencia

- **Capa:** 2. Mensajería y almacenamiento.
- **Responsabilidad:** recibir mensajes autorizados, registrar recepción, validar esquema, coordinar cuarentena o descarte del crudo, deduplicar, clasificar conflictos y solicitar normalización/persistencia sin dobles efectos.
- **Datos propios:** estado de procesamiento, recepciones, candidatos de deduplicación, conflictos, cuarentena y conteos de reintentos. La ubicación física se decide después; no implica tablas públicas para otros módulos.
- **Entradas:** mensajes y metadatos de transporte autenticados por M-08, contratos de M-02 y respuestas de persistencia de M-04.
- **Salidas:** solicitudes de cuarentena/canónico y registro de descarte, entradas deduplicadas para M-01, estados de procesamiento, fallos explícitos y evidencia operativa.
- **Dependencias permitidas:** interfaces públicas de M-01, M-02, M-04, M-08 y M-09; Mosquitto mediante el contrato de mensajería aprobado.
- **Dependencias y efectos prohibidos:** consultar o modificar tablas de otros módulos, emitir ack de aplicación antes del efecto durable prometido, tratar QoS como commit, reescribir timestamps ni publicar comandos a dispositivos.
- **Propietario del fallo:** ingesta; debe distinguir pendiente recuperable, duplicado, conflicto, rechazo y fallo final, con profundidad/antigüedad cuando exista espera.
- **Punto de extensión:** incorporar una nueva versión de contrato o regla de deduplicación aprobada mediante adaptación explícita, conservando replay y compatibilidad.

La clave final no se fija aquí. Identificador de productor, secuencia y `boot_id` son candidatos condicionados a evidencia de firmware. Ver [ADR-004](../decisiones/adr/ADR-004-ingesta-idempotente-y-replay.md).

### M-04 — Persistencia cruda y canónica

- **Capa:** 2. Mensajería y almacenamiento.
- **Responsabilidad:** conservar los objetos canónicos y, solo según DEC-011, el crudo en cuarentena; mantener identidades, tiempos, asociaciones históricas, hashes de origen y linaje; confirmar commits y ofrecer lecturas/replay por contratos públicos.
- **Datos propios:** payloads y metadatos de recepción admitidos, observaciones, ventanas, eventos, heartbeats, asociaciones históricas, extensiones y relaciones de linaje de persistencia.
- **Entradas:** solicitudes idempotentes de M-03, objetos normalizados con versiones y políticas de M-09.
- **Salidas:** confirmaciones posteriores al commit requerido, consultas por identidad/tiempo, lotes de replay y evidencia de reconciliación.
- **Dependencias permitidas:** PostgreSQL mediante su propia frontera de acceso, contratos de M-02 y configuración aprobada.
- **Dependencias y efectos prohibidos:** normalizar semántica que pertenece a M-01, exponer tablas para escritura o joins directos de otros módulos, sobrescribir canónicos por llegada tardía ni conservar crudos más allá de DEC-011 ni activar funciones de TimescaleDB no aprobadas fuera de DEC-009.
- **Propietario del fallo:** persistencia de datos; indisponibilidad o conflicto no puede reportarse como persistido y debe permitir reintento idempotente o fallo explícito.
- **Punto de extensión:** evolucionar esquema, índices, particionamiento o retención mediante migraciones propias y pruebas de replay/restauración; la extensión TimescaleDB adoptada por DEC-009 mantiene su edición TSL aceptada (`DEC-027`).

PostgreSQL es la base objetivo por DEC-001 y TimescaleDB fue adoptado por DEC-009 (edición Community/TSL aceptada por `DEC-027`). Su adopción no aprueba esquema ni despliegue. Ver [ADR-002](../decisiones/adr/ADR-002-postgresql-como-linea-base.md).

### M-05 — Analítica, agregación y replay

- **Capa:** 3. Análisis.
- **Responsabilidad:** derivar ventanas, agregados, indicadores y resultados de modelos con entradas, algoritmo, configuración y ejecución versionados; planificar y ejecutar reprocesamientos reconciliables.
- **Datos propios:** definiciones de algoritmos/recetas, ejecuciones, checkpoints, agregados, resultados derivados, incertidumbre y linaje de reprocesamiento.
- **Entradas:** canónicos y, cuando exista cuarentena, originales obtenidos mediante contratos de M-04; datasets externos con procedencia propia y configuración aprobada.
- **Salidas:** derivados versionados, solicitudes de actualización de modelos de lectura, diferencias de reconciliación y evidencia de ejecución.
- **Dependencias permitidas:** contratos públicos de M-02/M-04, M-08 para evidencia y M-09 para parámetros.
- **Dependencias y efectos prohibidos:** mutar observaciones o evidencia en cuarentena, duplicar energía/conteos al reintentar, corregir timestamps, presentar estimación como medición, activar dispositivos o declarar modelos validados sin revisión de dominio.
- **Propietario del fallo:** analítica/replay; un cálculo incompleto conserva cobertura y estado provisional, identifica entradas afectadas y no sustituye silenciosamente una versión previa.
- **Punto de extensión:** nuevo algoritmo o versión de receta con protocolo de validación, entradas declaradas, replay acotado y comparación reproducible.

### M-06 — Modelos de lectura y consumo

- **Capa:** 4. Consumo y decisiones.
- **Responsabilidad:** construir proyecciones para consulta, historia, informes, alertas y futuras interfaces; exponer frescura, calidad, procedencia e incertidumbre y mantener permisos del caso de uso.
- **Datos propios:** modelos de lectura, checkpoints de proyección, contratos de consulta y ciclo de atención de alertas cuando se apruebe; no es dueño de observaciones ni agregados de origen.
- **Entradas:** canónicos/derivados mediante contratos de M-04/M-05, decisiones de autorización de M-08 y configuración de M-09.
- **Salidas:** consultas e informes versionados, proyecciones para consumidores autorizados, alertas informativas y estado de reconstrucción.
- **Dependencias permitidas:** APIs/eventos públicos de M-04/M-05 y servicios transversales M-08/M-09.
- **Dependencias y efectos prohibidos:** escribir en tablas de origen, convertir una vista en confirmación de commit, mezclar heartbeat con medición fresca, ocultar datos provisionales ni enviar comandos remotos.
- **Propietario del fallo:** consumo/modelos de lectura; una proyección atrasada o UI indisponible declara su frescura y se reconstruye sin detener ingesta ni persistencia.
- **Punto de extensión:** nueva proyección o contrato de consulta por consumidor, reconstruible desde entradas versionadas y sin alterar el núcleo de escritura.

### M-07 — Integración institucional y anticorrupción externa

- **Capa:** frontera transversal de integración, alimentada por proyecciones de las capas 2–4 según el contrato futuro.
- **Responsabilidad:** traducir proyecciones e identidades entre el núcleo y la institución, conservar mapeos y sincronización, aislar errores y evitar que el sistema externo condicione la operación del núcleo.
- **Datos propios:** mapeos externos versionados, dirección y versión de sincronización, entregas/reintentos/reconciliación y evidencia de acuses externos.
- **Entradas:** proyecciones autorizadas de M-06 u otro contrato público aprobado, respuestas institucionales y configuración/secretos referenciados por M-08/M-09.
- **Salidas:** entregas externas, estado de sincronización, errores trazables y, solo si la dirección futura lo permite, entradas externas aisladas para validación antes de cualquier efecto interno.
- **Dependencias permitidas:** contratos públicos del núcleo y adaptadores de la frontera institucional.
- **Dependencias y efectos prohibidos:** acceso directo a tablas internas o externas como acoplamiento compartido, sustituir `bank_id`, usar la institución como fuente de verdad implícita, bloquear ingesta/persistencia o reenviar comandos a campo.
- **Propietario del fallo:** integración institucional; la indisponibilidad externa queda aislada, con pendientes acotados y reconciliación, mientras el núcleo continúa según sus propias condiciones.
- **Punto de extensión:** nuevo mapeo, versión o adaptador institucional tras acordar dirección, autenticación, fuente de verdad e idempotencia externa.

La conexión con independencia está aprobada por DEC-004, pero dirección, contrato y seguridad permanecen abiertos. Ver [ADR-006](../decisiones/adr/ADR-006-integracion-institucional-independiente.md).

### M-08 — Identidad, seguridad y observabilidad

- **Capa:** pilares transversales de gestión, calidad y gobernanza; seguridad es eje decidido por DEC-005.
- **Responsabilidad:** aplicar autenticación, autorización y mínimo privilegio; proteger referencias a secretos; producir métricas, logs, trazas y auditoría correlacionables sin exponer datos indebidos.
- **Datos propios:** identidades y asociaciones de seguridad, políticas/ACL según la autoridad elegida, decisiones de acceso, eventos de auditoría y señales operativas. No copia payloads completos por conveniencia.
- **Entradas:** credenciales/contextos de acceso, solicitudes de autorización y eventos/métricas de todos los módulos.
- **Salidas:** decisiones permitir/denegar, contexto autenticado, alertas operativas y evidencia correlacionada.
- **Dependencias permitidas:** configuración de M-09 y mecanismos independientes del lenguaje/agente, como broker, base, red, sistema operativo o gateway de herramientas.
- **Dependencias y efectos prohibidos:** confiar solo en prompts o skills, registrar secretos/payloads sensibles, suplir autorización con un ID dentro del JSON, bloquear el núcleo por caída de observabilidad no esencial ni crear una ruta remota a dispositivos.
- **Propietario del fallo:** seguridad para denegaciones y control de acceso; operación para señales y evidencia. La ausencia de un control de seguridad requerido falla cerrada en su alcance; la pérdida de telemetría operativa debe quedar visible sin fingir salud.
- **Punto de extensión:** nueva política, identidad o señal con amenaza, condición verificable, comportamiento de fallo, retención y prueba adversarial definidos.

### M-09 — Configuración y gobierno operativo

- **Capa:** gestión de sistemas y gobernanza transversal.
- **Responsabilidad:** validar, versionar y distribuir configuración efectiva; conservar vigencia y relación con datos/derivados; separar parámetros, secretos y aprobaciones por entorno.
- **Datos propios:** definiciones de parámetros, versiones de configuración, vigencias, referencias a secretos y registros de aprobación/activación. Los valores secretos permanecen en el mecanismo que se apruebe, no en configuración ordinaria.
- **Entradas:** cambios propuestos con evidencia, límites del propietario y aprobación por especialidad.
- **Salidas:** instantáneas efectivas versionadas, errores de validación y contexto de configuración para cada ejecución.
- **Dependencias permitidas:** M-08 para autorización/secretos y contratos de los módulos consumidores.
- **Dependencias y efectos prohibidos:** codificar ocho bancos como límite, cambiar retrospectivamente la interpretación histórica, actualizar dispositivos remotamente, ocultar umbrales en código o alterar datos para aplicar una nueva configuración.
- **Propietario del fallo:** operación junto con el dueño del parámetro; configuración inválida o ambigua no se activa y la versión anterior conserva su historia.
- **Punto de extensión:** nuevo parámetro versionado con dominio, validación, valor por omisión seguro si procede, aprobador y estrategia de despliegue/replay.

## Propiedad de datos y acoplamiento permitido

1. **Un único módulo escribe cada clase de dato.** Los demás usan comandos, consultas o eventos públicos versionados; no escriben sus tablas ni importan su acceso interno.
2. **Puede compartirse PostgreSQL sin compartir propiedad.** Esquemas o bases físicas son decisiones posteriores. No se permiten joins, actualizaciones, migraciones cruzadas ni claves foráneas que obliguen a desplegar o cambiar módulos como una unidad indiferenciada; las referencias usan identidades y contratos explícitos.
3. **Las transacciones se declaran por frontera.** No se presupone una transacción dispositivo–broker–ingesta–base–consumidor. Commit de origen, checkpoint, proyección y entrega externa tienen confirmaciones distintas.
4. **Los eventos y respuestas son insumos repetibles.** Cada consumidor debe tolerar reintentos y declarar su idempotencia; ningún módulo promete orden global ni «exactamente una vez» de extremo a extremo.
5. **El contrato viaja con versiones.** Esquema, perfil/adaptador, configuración, algoritmo y proyección quedan asociados al resultado. Versiones desconocidas se rechazan/cuarentenan; los cambios incompatibles requieren versión nueva, coexistencia y migración aprobadas.
6. **La lectura pública no es acceso a persistencia interna.** APIs y proyecciones aplican autorización, minimización y compatibilidad sin exponer el modelo físico de almacenamiento.

## Escalabilidad por ejes independientes

No se fija capacidad ni se adopta una topología antes de medir. Los ocho bancos iniciales son un caso, no una constante arquitectónica.

| Eje | Unidad candidata de escalado | Evidencia necesaria antes de elegir |
|---|---|---|
| Bancos, dispositivos y perfiles | Identidades y asociaciones independientes; adaptadores por perfil. | Capacidad objetivo Q-018, inventario y distribución de perfiles; prueba sintética sin límite de ocho. |
| Recepción e ingesta | Concurrencia, lotes y particionamiento por identidad estable solo cuando el contrato lo sustente. | Tasa real, ráfagas de reconexión, claves de idempotencia, lag, descartes y recursos. |
| Persistencia | Volumen por clase, consultas, retención e índices; particiones solo con justificación. | Workload representativo, datos tardíos, WAL/disco, restauración y comparación PostgreSQL/TimescaleDB si se abre benchmark. |
| Analítica y replay | Ventanas, ejecuciones y lotes acotados con checkpoints. | Duración, recursos, reprocesos concurrentes, reconciliación exacta y prioridad frente a ingesta. |
| Modelos de lectura | Proyecciones por consumidor y reconstrucción independiente. | Consultas, frescura por caso de uso Q-014, atraso y tiempo de reconstrucción. |
| Integración institucional | Entregas y reintentos aislados del núcleo. | Contrato externo, límites, idempotencia, antigüedad y recuperación sin dependencia operativa. |

Escalar réplicas no elimina colas finitas, conflictos de escritura, límites de red o recuperación. Toda política debe declarar backpressure, desbordamiento, observabilidad y reconciliación antes de atribuir capacidad.

## Fronteras anticorrupción

### Firebase y firmware provisional

- El JSON heredado ingresa como **representación externa**, no como modelo interno. Un mapeo versionado registra aliases, rutas `/estado`, `/vivo` e `/historial`, tipos y campos desconocidos.
- Se conservan valores y timestamps originales, procedencia y representación exacta cuando la política lo exija; JSONB no se considera preservación byte a byte.
- `/vivo`, `/historial` y reenvíos se reconcilian antes de efectos canónicos. Un `pushId` no se convierte por suposición en clave global.
- Campos sin diccionario, unidades o signos quedan desconocidos/cuarentenados; no se normalizan por intuición. Datos reales y simulados no se mezclan.
- La migración, doble ingesta o puente son alternativas a diseñar con conteos, duplicados, lag, rollback y procedencia; no se promete migración sin pérdida.

### Institución

- Los IDs externos se guardan como mapeos con vigencia y versión; nunca sustituyen identidades internas ni fusionan historias.
- Toda entrada/salida cruza un contrato y una frontera de confianza con autenticación, autorización, minimización y errores explícitos.
- La fuente de verdad y dirección de cada flujo se acuerdan antes de sincronizar. La indisponibilidad externa no impide adquisición, ingesta ni persistencia.

## Antipatrones prohibidos para futuros agentes

- Importar funciones internas o acceder a tablas de otro módulo para «resolver rápido» una consulta o escritura.
- Introducir microservices, Celery, Redis, TimescaleDB o particionamiento como si estos documentos los hubieran aprobado. (Django/DRF sí están aprobados por `DEC-028`; Celery/Redis por `DEC-032`.)
- Convertir cada entidad en servicio o crear una base compartida sin dueño, con migraciones y joins transversales.
- Usar `bank_id`, ESP32, sensor, inversor, alias Firebase o ID institucional como identidades intercambiables.
- Codificar ocho bancos, perfiles homogéneos, frecuencias, retención, umbrales o capacidades no aprobados.
- Actualizar por tiempo de llegada, sobrescribir conflictos, corregir timestamps, refrescar observaciones con heartbeat o repetir efectos en replay.
- Confiar en QoS 2, retained, LWT, `DUP`, packet ID, volumen Docker o restricción única aislada como garantía de extremo a extremo.
- Ocultar pérdida, cuarentena, backpressure, datos provisionales o fallos de dependencias para presentar un estado saludable.
- Derivar potencia/energía, SoC/energía disponible, signos, estados o fronteras DC/AC sin perfil y validación.
- Crear topics de comandos, control o programación remota; las alertas apoyan a personas y la intervención es física y presencial.
- Registrar secretos, datos sensibles o payloads completos en logs sin clasificación y necesidad explícitas.
- Hacer que UI, analítica o institución sean condición para confirmar la persistencia del núcleo.

## Trazabilidad de invariantes

| Invariantes | Módulos que deben hacerlas cumplir mediante contratos y pruebas |
|---|---|
| INV-01, INV-02 | M-01, M-04, M-07 y M-09: identidades separadas, historia, perfiles heterogéneos y ausencia de límite rígido. |
| INV-03, INV-04, INV-05 | M-01–M-06: linaje, tiempos separados y conservación en heartbeat, replay y migración. |
| INV-06, INV-07, INV-08 | M-01, M-02, M-04, M-05 y M-06: semántica por perfil y dimensiones independientes de calidad. |
| INV-09 | M-02, M-03, M-04, M-05 y M-07: clave pendiente, conflictos explícitos e idempotencia por efecto. |
| INV-10 | M-04, M-05, M-06 y M-09: entradas, versiones, ejecución y linaje reproducibles. |
| INV-11 | M-04, M-06 y M-07: mapeos sin sustitución y operación institucional independiente. |
| INV-12 | Todos, con frontera preventiva en M-03/M-06/M-07/M-08 y decisión humana física; no existe ruta remota. |

Estas asignaciones no declaran cumplimiento. Cada futura implementación debe demostrar las invariantes con pruebas de contrato, fallo, recuperación y revisión del dominio.
