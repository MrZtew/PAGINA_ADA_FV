# Flujos propuestos del núcleo

> **Estado: flujos propuestos; no describen un despliegue existente ni ofrecen garantías operativas.** Mosquitto y PostgreSQL están decididos pero no implementados. Ningún tramo se declara «sin pérdida», «exactamente una vez», ordenado globalmente o disponible de extremo a extremo.

## Propósito y lectura

Este documento asigna responsabilidades, fallos, recuperación y criterios de aceptación al recorrido del dato. Debe usarse junto con el [modelo conceptual propuesto](../dominio/modelo-conceptual.md), cuyas invariantes limitan los futuros contratos de T3. Las tablas describen responsabilidades conceptuales, no asignaciones de personal ni componentes ya construidos.

Las referencias Q-/OPEN- se mantienen en [preguntas abiertas](../preguntas-abiertas.md); las aprobaciones, en el [registro de decisiones](../decisiones/registro-decisiones.md). La evidencia principal se enlaza en cada sección para evitar convertir una observación acotada en una propiedad general.

## 1. Camino provisional declarado y sus límites

**Recorrido declarado:**

> ESP32 → WiFi/AP → LAN universitaria cableada → HiveMQ (placeholder) → consumidor no identificado documentalmente → Firebase (`/vivo`, `/historial`, `/estado`).

| Elemento | Evidencia disponible | Límite de la afirmación |
|---|---|---|
| Campo y red | El relevamiento declara ESP32 conectado por WiFi a un AP cercano y este por cable a la infraestructura/LAN universitaria. | No es una medición de cobertura, cadencia, disponibilidad ni topología eléctrica. No interviene conectividad satelital para telemetría. |
| HiveMQ | Es el placeholder actual del camino provisional; el firmware copiado es prototipo y no definitivo. | Configuración, topics, QoS, consumidores y comportamiento operativo no han sido inspeccionados. |
| Consumidor e ingesta | Debe existir una continuación hacia la persistencia provisional, pero sus componentes no están identificados documentalmente. | No se atribuye lenguaje, orden de procesamiento, validación, ack ni durabilidad. |
| Firebase | Una consulta acotada observó `/estado`, `/vivo` e `/historial` para `BANCO_1`, aliases y timestamps compatibles con epoch ms. | No demuestra el flujo completo, otros bancos, sincronización, cadencia ni semántica de campos. `/vivo` y `/historial` pueden solaparse. |

Fuentes: [Firebase actual](../investigacion/firebase-actual.md), [fuentes de datos](01-fuentes-de-datos.md), [mensajería y almacenamiento](02-mensajeria-almacenamiento.md) y [referencia del prototipo](../../../referencias/README.md). El flujo completo sigue abierto en Q-002.

## 2. Recorrido objetivo propuesto

> Sensado y Modbus **condicional** → adquisición **fija/adaptativa aún abierta** → agregación y buffer local **candidatos** → WiFi/AP/LAN → **Mosquitto decidido, no implementado** → identidad autenticada/topic y validación de esquema → cuarentena temporal o descarte del crudo tras cobertura completa → deduplicación estable → normalización por perfil → persistencia canónica en **PostgreSQL decidido, no implementado** → agregados, replay y modelos de lectura → integración institucional independiente del núcleo.

Condiciones de interpretación:

- La interfaz RS-485/Modbus se usa solo cuando el equipo y su perfil la soportan; no es universal.
- Muestreo, agregación, almacenamiento local, transmisión, heartbeat y refresco de UI son tasas independientes. Frente a una línea base fija, la alternativa adaptativa sigue abierta (Q-012/OPEN-002).
- SD o buffer durable local son candidatos, no capacidades aprobadas. Toda cola es acotada y necesita una política explícita de desbordamiento.
- Mosquitto sustituirá HiveMQ por DEC-002; PostgreSQL es la base objetivo por DEC-001. **TimescaleDB fue adoptado por DEC-009**, con edición Community/TSL aceptada por `DEC-027`; no está implementado.
- La integración institucional consume o intercambia proyecciones bajo un contrato futuro; también puede consultar los datos crudos históricos que conserva la Universidad mediante su API (DEC-012). La Universidad responde por esos crudos y la consulta es opcional: su indisponibilidad no debe detener adquisición, ingesta o persistencia del núcleo (DEC-004). La API aún no está documentada ni accesible.
- Los detalles y alternativas de adquisición están en [adquisición y transmisión](../investigacion/adquisicion-y-transmision.md); los límites MQTT, en [MQTT, Mosquitto y controles](../investigacion/mqtt-mosquitto-controles.md).

### Frontera de campo y agentes

**No existen topics ni rutas de comandos, programación o control remoto hacia dispositivos.** Los agentes y el backend trabajan con telemetría/estado recibidos mediante Mosquitto. Cualquier programación o intervención del dispositivo es humana, física, presencial y documentada, conforme a [DEC-008](../decisiones/registro-decisiones.md). Una alerta nunca implica una actuación remota.

## 3. Propiedad por etapa

«Responsable» indica qué futuro contrato/equipo debe responder por la etapa; no afirma que exista implementación ni una persona asignada.

| Etapa y responsabilidad propuesta | Entradas | Salidas | Comportamiento de fallo que debe delimitarse | Evidencia o decisión pendiente |
|---|---|---|---|---|
| **Sensado/adquisición — firmware y perfiles** | Variables físicas, interfaces soportadas, configuración vigente. | Observaciones/eventos locales con tiempo, identidad y calidad disponible. | Marcar lectura fallida/desconocida; no sustituirla por cero ni copiar una observación como nueva. | Inventario, mapas y diccionarios; Q-003/Q-005/Q-006/Q-012. |
| **Agregación/buffer local — firmware** | Muestras, ventanas, configuración y señales de conectividad. | Agregados con cobertura, mensajes pendientes y heartbeat separado. | Capacidad, desbordamiento, corrupción, desgaste, corte de energía y prioridad deben quedar explícitos. | Buffer/SD y estrategia fija/adaptativa abiertos; Q-009/Q-012/Q-013. |
| **Red y broker — conectividad/mensajería** | Publicaciones del dispositivo y sesiones MQTT. | Mensajes disponibles para consumidores autorizados según contrato. | Reconexión, sesión, retained/LWT, expiración, cola y descarte sin prometer retención completa. | Mosquitto decidido/no implementado; Q-002/Q-015 y contrato MQTT. |
| **Identidad/topic — seguridad y broker** | Credencial, ClientID, topic y contexto autenticado. | Publicación autorizada o rechazo auditable sin secretos. | Denegar identidad/topic incoherentes; no confiar solo en un ID dentro del JSON. | TLS, ACL, altas/rotación/revocación; Q-001/Q-002/DEC-005. |
| **Esquema, crudo y cuarentena — ingesta/gobernanza** | Mensaje autorizado, versión declarada y metadatos de recepción. | Valores normalizados; crudo solo en cuarentena acotada; hash y metadatos de procedencia; motivo de rechazo y conteos. | Descartar el crudo tras cobertura completa y validación (DEC-011); conservarlo temporalmente si hay rechazo; no normalizar entradas incompatibles como válidas. | Esquema, retención de crudos y clasificación; Q-001/Q-003/Q-011. |
| **Deduplicación — ingesta** | Mensajes validados, candidatos de identidad/secuencia/`boot_id` y originales en cuarentena. | Entrada nueva, duplicado absorbido o conflicto trazable. | Reintentos idempotentes; misma clave con contenido diferente no se sobrescribe silenciosamente. | Clave final bloqueada por evidencia firmware; Q-007. |
| **Normalización — perfiles/adaptadores** | Mensaje deduplicado, perfil y versiones aplicables. | Observaciones/eventos canónicos y extensiones del fabricante con linaje. | Perfil desconocido, unidad/signo ambiguo o aliases conflictivos van a error/cuarentena; no se adivinan. | OPEN-004 y Q-003/Q-006. |
| **Persistencia canónica — datos/PostgreSQL** | Objetos canónicos, claves aprobadas, tiempos y procedencia. | Efectos persistentes y confirmación de commit en el alcance declarado. | Transacción/reintento sin dobles efectos; indisponibilidad genera espera acotada o fallo explícito. | PostgreSQL decidido/no implementado; esquema, migración y backup pendientes. |
| **Agregados/replay/modelos de lectura — análisis/consumo** | Canónicos, ventanas, versiones y datos tardíos. | Derivados reconciliados, proyecciones y linaje de ejecución. | Marcar cobertura provisional, recomputar por versión y evitar doble energía/conteo. | Retención, latencia y reconciliación; Q-009/Q-011/Q-014. |
| **Alertas/UI — consumo y decisiones humanas** | Datos, eventos, reglas y frescura por flujo. | Información y alertas comprensibles con calidad/procedencia. | UI caída no altera el núcleo; al volver no presenta replay como observación nueva. | Presentación y alertas planificadas; Q-009/Q-014/OPEN-008. |
| **Integración institucional — contrato externo** | Proyecciones autorizadas, mapeos versionados y consultas de crudos por API. | Entregas, reintentos, reconciliación y crudos referenciados con procedencia institucional. | Cola/outbox candidata acotada y fallo aislado; la API de crudos caída no bloquea el núcleo; nunca comandos a campo. | DEC-004/DEC-012; Q-008/OPEN-006. |

## 4. Flujos de fallo y recuperación

Todas las acciones siguientes son **propuestas para contrato y prueba**, no comportamiento ya disponible. Las políticas de retención, descarte, espera y alerta deben aprobarse con capacidad y objetivos medidos.

### 4.1 Adquisición, silencio y transporte

| Caso | Flujo propuesto | Semántica que debe preservarse |
|---|---|---|
| **Sin cambio significativo / heartbeat** | Si una estrategia adaptativa futura suprime telemetría, emitir heartbeat según su propia cadencia y conservar referencia a la última observación real. Al reanudar cambios, aplicar reglas de ventana y secuencia vigentes. | **Nunca refrescar el tiempo observado.** Silencio no equivale a offline; heartbeat no equivale a dato fresco, sensor sano ni bus Modbus operativo. |
| **Lectura de sensor/Modbus fallida** | Registrar disponibilidad/calidad según perfil y continuar solo con variables que conserven significado; generar evento si el catálogo futuro lo define. | No convertir falla, dato ausente o no aplicabilidad en cero; heartbeat puede coexistir con adquisición degradada. |
| **WiFi/AP/LAN no disponible** | Mantener observaciones con su tiempo original en el buffer candidato, aplicar límite/prioridad y registrar profundidad/antigüedad/descartes. Reconectar con reintentos acotados y reenviar bajo deduplicación. | No prometer conservación si no existe almacenamiento durable aprobado; no reescribir timestamps ni asumir orden por llegada. |
| **Mosquitto no disponible** | El productor no confirma persistencia; aplica su buffer y reintentos. Al recuperar, broker e ingesta absorben posibles repeticiones y datos tardíos. | Un broker vivo no prueba ingesta o base saludables; sesión, QoS o retained no garantizan recuperación de negocio. |
| **Ingesta no disponible** | El broker conserva únicamente lo que su configuración y límites efectivos permitan; productores/consumidores aplican backpressure y métricas. La recuperación procesa por claves estables. | No afirmar que todo queda encolado ni que una sesión MQTT equivale a backup; los excedentes pueden descartarse. |
| **Recuperación simultánea** | Limitar tasa/concurrencia y tamaño de lote, priorizar según política aprobada y observar lag, antigüedad y descartes por origen. | Vaciar muchos buffers no debe convertirse en una tormenta sin control ni cambiar la precedencia temporal de las observaciones. |

### 4.2 Validación, persistencia y orden

| Caso | Flujo propuesto | Semántica que debe preservarse |
|---|---|---|
| **Cola llena / backpressure** | Señalar antes y al alcanzar el límite; aplicar la política versionada de espera, diferimiento, expiración o descarte y registrar motivo, cantidad y antigüedad. Recuperar por lotes idempotentes. | Toda cola es finita. Aumentar capacidad solo desplaza el límite; no se oculta pérdida ni se bloquea indefinidamente sin una decisión explícita. |
| **Duplicados tras reconexión/replay** | Comparar con la clave final cuando esté aprobada, registrar recepción y absorber la repetición antes de efectos canónicos/derivados. Una colisión con contenido distinto pasa a conflicto/cuarentena. | Ni packet ID ni timestamp bastan como identidad global; reintentar no puede duplicar observaciones efectivas, energía o integraciones. |
| **Mensajes fuera de orden** | Ordenar para cálculo por tiempo de observación/secuencia dentro de los límites del contrato; retener tardíos según política y reconciliar ventanas afectadas. | La llegada más reciente no sobrescribe por defecto una observación físicamente más reciente; no se promete orden global. |
| **Identidad inválida** | Rechazar autenticación/autorización o relación identidad–topic y auditar sin credenciales ni payload sensible. | No se registra como observación canónica ni se «repara» cambiando el `bank_id` declarado. |
| **Esquema inválido o perfil desconocido** | Clasificar motivo y enviar a cuarentena/rechazo según contrato; conservar su crudo durante el plazo acotado de cuarentena, nunca como histórico permanente. | No se fuerza conversión, no se inventan aliases/enums/unidades y no se descartan silenciosamente extensiones del fabricante. |
| **Timestamp implausible o reloj desconocido** | Conservar el valor original, registrar recepción y marcar validez/calidad para revisión o cuarentena según reglas aprobadas; correlacionar por evidencia adicional cuando exista. | **No hay corrección silenciosa ni sustitución por hora del servidor.** Un replay conserva el timestamp original aunque sea dudoso. |
| **Reinicio o contador reiniciado** | Usar `boot_id` como candidato de contexto y tratar la secuencia/contador según firmware; separar el arranque y revisar discontinuidades antes de calcular diferencias. | No fusionar secuencias de arranques distintos ni calcular energía/contador entre reinicios sin semántica conocida. |
| **PostgreSQL no disponible** | Mantener el mensaje en una etapa pendiente acotada si existe, reintentar con límite y registrar error/antigüedad; confirmar persistencia solo después del commit requerido. | **Ack MQTT no equivale a commit en PostgreSQL.** Si se agota capacidad/reintentos, el fallo/descarte queda explícito; no se promete ausencia de pérdida. |
| **Replay/backfill tardío** | Reprocesar canónicos y linaje con las mismas reglas, conservar tiempos originales y localizar ventanas/agregados afectados. El crudo ya descartado no se recupera. Reprocesar con nueva ejecución y versión de linaje. | No duplicar efectos ni cambiar el pasado observado; marcar provisional lo que pueda reconciliarse y conservar comparación de conteos antes/después. |

### 4.3 Consumidores e integración

| Caso | Flujo propuesto | Independencia requerida |
|---|---|---|
| **Institución no disponible** | Mantener el núcleo operando; registrar entregas pendientes en un mecanismo candidato acotado, reintentar con idempotencia externa y reconciliar al recuperar. | La institución no es fuente de verdad implícita ni condición para adquirir/persistir; no se promete entrega externa sin pérdida. |
| **UI no disponible** | Continuar adquisición, ingesta, persistencia y agregación. Al restaurar, reconstruir la vista desde modelos de lectura y mostrar frescura/calidad reales. | La UI no confirma commits ni fabrica disponibilidad; datos reenviados no aparecen como recién observados. |

## 5. Estados de procesamiento propuestos

Son estados conceptuales para diseñar trazabilidad, **no un enum aprobado**. Un mensaje puede ramificarse o reintentarse; cada transición necesita actor, instante de procesamiento, motivo y correlación con origen/hash.

| Estado conceptual | Condición de entrada y salida | Efecto idempotente / evidencia |
|---|---|---|
| `recibido` | La ingesta recibió un mensaje y registró metadatos propios. | Recepción trazable; todavía no implica autenticidad semántica ni persistencia. |
| `identidad_verificada` | Credencial, identidad y topic superaron los controles aplicables. | Decisión auditable sin secretos; no valida campos físicos. |
| `esquema_validado` | Versión y estructura son procesables por una ruta conocida. | Versión de esquema y validador; no implica validez física. |
| `original_procesado` | El original fue validado con cobertura completa; sus valores pasaron a canónico y el crudo puede descartarse según DEC-011. | Hash, origen, recepción, versiones y resultado de validación conservados; descarte irreversible registrado. |
| `en_cuarentena` / `rechazado` | Identidad, esquema, perfil, conflicto o política impiden el avance normal. | Motivo, conteo y evidencia permitida; reintento no cambia el original ni lo vuelve válido. |
| `deduplicado` | Se resolvió entrada nueva, copia absorbida o conflicto. | Clave/regla usada y vínculos; los duplicados no repiten efectos posteriores. |
| `normalizado` | Perfil/adaptador produjo objetos canónicos y extensiones con linaje. | Versiones y relación original (hash/metadatos)–canónico; repetir produce el mismo efecto lógico bajo la misma versión. |
| `persistido` | El commit canónico requerido terminó. | Confirmación posterior a commit; reintento no duplica canónicos. |
| `derivado` | Agregados/modelos de lectura procesaron una versión de entradas. | Checkpoint, entradas y linaje idempotentes por ventana/versión; datos tardíos habilitan reconciliación, no doble efecto. |
| `pendiente_recuperable` | Una dependencia falló dentro de una política que permite reintento. | Profundidad, antigüedad, próximo intento y causa; no se presenta como persistido. |
| `fallo_explicito` | Se agotó la política o la entrada no puede continuar. | Motivo y destino final de cuarentena/descarte; nunca se etiqueta como éxito para cerrar el flujo. |

### Ubicación de efectos y acknowledgements

- **El ack del broker pertenece al protocolo MQTT** y confirma solo el tramo/semántica que ese protocolo define. No demuestra validación, normalización, commit en PostgreSQL, agregación ni entrega institucional.
- Si se propone un ack de aplicación, su contrato debe declarar qué efecto durable precede al acuse: commit canónico u otro. El crudo no es un efecto durable a largo plazo (DEC-011). No puede emitirse antes de cumplir esa promesa.
- Los efectos de cuarentena, canónico, agregados/checkpoints e integración necesitan idempotencia en su propia frontera; no existe una transacción única dispositivo–broker–base–consumidor.
- QoS 2, retained, LWT, sesiones, volúmenes o una restricción de unicidad aislada no proporcionan por sí solos entrega exactamente una vez de extremo a extremo ni ausencia de pérdida.

## 6. Escenarios de aceptación para futuras pruebas

Estos escenarios son contratos de comportamiento **propuestos**. Podrán convertirse en pruebas con mensajes sintéticos y almacenamiento temporal cuando exista una implementación autorizada; no requieren construir ahora. «Sin efecto adicional» debe comprobarse mediante conteos, registros y resultados visibles, no solo por ausencia de errores.

1. **Heartbeat sin nueva medición.** Dado un banco con última observación en un instante conocido y sin cambio significativo, cuando llega un heartbeat posterior, entonces aumenta la evidencia de comunicación, permanece inalterado el tiempo de observación y la frescura de telemetría se evalúa con su propia regla.
2. **Corte de red o broker.** Dado un productor con buffer candidato y capacidad conocida, cuando se interrumpe WiFi o Mosquitto y luego se recupera, entonces los mensajes conservados mantienen sus tiempos originales, el reenvío se deduplica y cualquier desbordamiento/descarte queda contado; la prueba no exige una promesa de retención no aprobada.
3. **Base no disponible y acuses.** Dado un mensaje autorizado y válido con PostgreSQL indisponible, cuando la ingesta aún no completa el commit requerido, entonces no declara `persistido` ni emite un ack de aplicación que prometa ese commit, y el reintento posterior deja un solo efecto canónico o un fallo explícito.
4. **Duplicados y llegada desordenada.** Dados un mensaje, copias por reconexión y una observación más antigua que llega después, cuando se procesan, entonces no se duplican efectos, la copia conflictiva se cuarentena y la llegada tardía no sobrescribe silenciosamente el dato físicamente más reciente.
5. **Identidad o esquema inválidos.** Dados mensajes con credencial/topic incoherentes, versión desconocida, aliases ambiguos o contenido inválido, cuando se validan, entonces se rechazan o cuarentenan con motivo y sin persistencia canónica válida, sin cambiar identidad, unidades o enums por inferencia.
6. **Timestamp implausible.** Dado un payload cuyo timestamp original es implausible, cuando ingresa o se reproduce, entonces se conserva exactamente ese valor, se registran recepción/procesamiento por separado y queda marcado para la política de calidad/cuarentena, sin corrección automática.
7. **Reinicio del productor.** Dadas secuencias iguales asociadas a dos arranques distinguibles, cuando se procesan, entonces no colisionan por la secuencia sola; sin `boot_id` o evidencia suficiente, el sistema declara la ambigüedad y no calcula diferencias de contadores como si el arranque no existiera.
8. **Backfill y reconciliación.** Dado un agregado provisional con datos tardíos o una nueva versión de reprocesamiento, cuando se ejecuta backfill/replay, entonces se deduplican entradas, se identifican las ventanas afectadas y el nuevo resultado conserva entradas, versión, ejecución y comparación de conteos sin duplicar energía.
9. **Cola acotada.** Dada una dependencia lenta y una cola en su límite, cuando llega otra entrada, entonces se aplica exactamente la política aprobada de espera/diferimiento/expiración/descarte, se registra el resultado y ningún estado posterior la presenta como persistida si no lo fue.
10. **Perfil sin conversión validada.** Dado un valor de SoC y un perfil sin modelo aprobado de energía, cuando se normaliza o consulta, entonces SoC permanece como tal y no se deriva energía disponible; tampoco se intercambian potencia y energía ni se inventan signos o fronteras DC/AC.
11. **Institución o UI indisponible.** Dado el núcleo procesando datos, cuando falla la integración institucional o la UI, entonces ingesta y persistencia continúan según sus propias condiciones; al recuperar, reintentos y vistas respetan tiempos originales, frescura e idempotencia.
12. **Solicitud de actuación remota.** Dada una alerta o una petición de agente para programar/controlar un ESP32, cuando se evalúa la ruta, entonces no existe topic ni comando remoto que la ejecute y la única vía de intervención documentada es humana, física y presencial conforme a DEC-008.

## 7. Insumos necesarios para aprobar los flujos

| Insumo | Qué debe demostrar | Vacío relacionado |
|---|---|---|
| Inventario de campo y perfiles | Bancos, dispositivos, equipos, revisiones, interfaces, reemplazos, diccionarios y capacidad objetivo. | Q-003/Q-005/Q-006/Q-018. |
| Flujo provisional sanitizado | Topics, identidades, QoS/retain/LWT, consumidores, escritas Firebase y reglas, sin secretos. | Q-001/Q-002. |
| Firmware y tiempo | Generación de timestamps, reloj/sincronización, secuencia, `boot_id`, reinicio, reintentos y duplicados. | Q-004/Q-007/OPEN-005. |
| Requisitos por señal y consumidor | Dinámica, eventos, cobertura de ventana, exactitud, latencia, frescura y comportamiento de alertas. | Q-009/Q-012/Q-014. |
| Experimento fijo/adaptativo | Comparación de fidelidad, energía total, tráfico, recuperación, señales congeladas y recuperación simultánea contra línea base fija. | Q-012/OPEN-002; **decisión abierta**. |
| Buffer y capacidad | Durabilidad local, límites, desgaste, desbordamiento, prioridades, colas broker/ingesta y recuperación. | Q-009/Q-013/Q-015/OPEN-009. |
| Contratos y seguridad | Identidad autenticada, topics/ACL/TLS, esquema/versiones, cuarentena, minimización y amenazas. | Q-001/Q-002/Q-003/DEC-005. |
| Persistencia y operación | Claves, retención, datos tardíos, backup/restauración, RTO/RPO, observabilidad y responsables. PostgreSQL y TimescaleDB están decididos; **TimescaleDB no está implementado**. | Q-010/Q-011/Q-015/Q-017/OPEN-003; OPEN-001 resuelta condicionalmente por DEC-009. |
| Frontera externa y consumo | Dirección institucional, fuente de verdad, responsabilidad del crudo, API de consulta, idempotencia externa, autonomía del núcleo y degradación UI. | Q-008/Q-014/OPEN-006/OPEN-008. |

## 8. Decisiones explícitamente abiertas para T3

| Contrato propuesto de T3 | Decisiones que no debe cerrar por suposición |
|---|---|
| **Unidades y calidad** | Unidades/escalas/signos por perfil, enums, cero/nulo/ausente/no aplicable, dimensiones de calidad/procedencia y conservación de extensiones. |
| **Telemetría** | Identidades, tiempos, instante/ventana, heartbeat, secuencia/`boot_id`, clave de idempotencia, conflictos, orden, replay y linaje. |
| **MQTT/Mosquitto** | Namespace/topics, versiones, QoS, retained, LWT, expiración, sesiones, ACL/TLS, límites de cola y ack de aplicación. Mosquitto está decidido, pero no implementado ni configurado. |
| **Disponibilidad** | Frescura por flujo, estados de comunicación/operación, backpressure, descarte, recuperación, RTO/RPO y objetivos medibles; no prometer «sin pérdida» ni «exactamente una vez». |
| **API e integración** | Proyecciones, mapeos, consulta de crudos institucionales, autenticación, paginación, errores, datos tardíos, idempotencia externa e independencia institucional/UI. |
| **Persistencia asociada** | Esquema/migración, retención y reconciliación. PostgreSQL y TimescaleDB están decididos pero no implementados; la edición TSL de TimescaleDB está aceptada (`DEC-027`). |

Hasta contar con esos insumos y aprobaciones, este documento es una base para diseñar contratos y pruebas, no evidencia de operación ni autorización de despliegue.
