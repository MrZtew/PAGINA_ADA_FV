# MQTT 5, Mosquitto 2.x y controles de mensajería

> **Estado: investigación documental y controles propuestos; no es una configuración aprobada.** Consulta de todas las fuentes: **2026-12-07**. Mosquitto está decidido como destino, pero no implementado; HiveMQ sigue siendo el placeholder y Firebase la persistencia provisional. No se instaló software ni se inspeccionó aquí el flujo HiveMQ/Firebase.

## Lectura rápida y etiquetas

- **[S] Hecho de especificación:** comportamiento definido por OASIS MQTT 5.0.
- **[M] Capacidad Mosquitto:** comportamiento u opción descrito por la documentación de Mosquitto 2.x; no implica que esté activado en el proyecto.
- **[A] Inferencia arquitectónica:** control propuesto para evaluar, probar y aprobar.
- **[P] Pendiente:** falta evidencia del sistema actual, una decisión o una prueba.

**Límite principal:** QoS 2 reduce la entrega duplicada en un tramo MQTT; **no proporciona exactamente una vez de extremo a extremo, atomicidad con PostgreSQL ni durabilidad ante fallos**. Este documento no afirma «sin pérdida», orden global, frescura, recuperación ni disponibilidad de extremo a extremo.

## 1. Semántica OASIS MQTT 5.0

### 1.1 Calidades de servicio

| QoS | Entrega en el tramo MQTT [S] | Confirmación y duplicados | Lo que no resuelve [A] |
|---|---|---|---|
| **0** | **Como máximo una vez**; sin acuse ni reintento del protocolo. | Puede perderse; no hay reenvío QoS ni duplicado por reintento del flujo QoS 0. | Persistencia, recepción de la aplicación, validez del dato o escritura en base. |
| **1** | **Al menos una vez**. | `PUBACK`; los reintentos pueden producir duplicados. | Que el consumidor procese una sola vez o que el acuse espere el commit posterior. |
| **2** | **Exactamente una vez en el tramo protocolar** entre un emisor y un receptor. | Negociación de cuatro pasos (`PUBLISH`, `PUBREC`, `PUBREL`, `PUBCOMP`). | Una transacción dispositivo → broker → consumidor → PostgreSQL, efectos de negocio únicos o recuperación tras corrupción/fallo. |

La calidad se aplica a **un tramo emisor/receptor [S]**. El QoS de salida puede ser menor que el de entrada y un acuse no tiene que esperar la entrega posterior de la aplicación. Por ello, ni siquiera QoS 2 en ambos tramos crea una transacción distribuida con la base de datos **[S/A]**. La capacidad del estado de sesión está limitada administrativamente y un fallo puede perderlo o corromperlo; durabilidad es una propiedad separada **[S]**.

### 1.2 Estado, retención y orden

| Mecanismo | Comportamiento documentado [S] | Interpretación y cautela [A] |
|---|---|---|
| **Retained** | Conserva el último mensaje retenido por tema para un nuevo suscriptor no compartido. Una publicación retenida sustituye el anterior; payload de longitud cero lo elimina. | No es estado de sesión ni prueba de frescura/salud. Incluir timestamp de origen y secuencia; decidir deliberadamente su reposición en migraciones. |
| **Last Will (LWT)** | Se almacena con la sesión y se publica tras pérdida anormal, cuando vence *Will Delay* o termina la sesión según corresponda. Un `DISCONNECT` normal lo elimina; reconectar antes del retardo puede impedir su publicación. Puede ser retenido. | Es una señal auxiliar, no una fuente autoritativa de presencia. Debe combinarse con heartbeat, tiempo de origen y estado de ingesta. |
| **Session Expiry** | Si se omite, el intervalo predeterminado es **0**. Un valor positivo conserva la sesión durante ese tiempo; el máximo indica que no expira. | Retener sesión no equivale a respaldo ni a conservación indefinida de datos de negocio. Definir capacidad, frescura y recuperación por separado. |
| **Message Expiry** | Elimina copias aún no entregadas al suscriptor cuando vence su vida útil; si se omite, el protocolo no les aplica expiración. | La caducidad debe corresponder a la utilidad del dato; evita entregar telemetría obsoleta, pero también puede descartarla. |
| **Clean Start = 0** | Si existe una sesión previa, reanuda su estado; se reenvían QoS > 0 no reconocidos y `PUBREL` pendientes. | Pueden reaparecer mensajes y duplicados después de reconexión. La aplicación necesita deduplicación estable. |
| **Orden** | El orden está acotado por mismo cliente, tema, QoS y suscripción no compartida. Duplicados pueden intercalarse tras reconexiones. | No asumir orden global entre dispositivos, temas o consumidores; registrar secuencia y tiempo de productor. |
| **Receive Maximum** | Limita publicaciones QoS 1/2 concurrentes aún no reconocidas; no se aplica a QoS 0. | Es control de flujo protocolar, no una política completa de colas, almacenamiento o backpressure. |

Referencias normativas: OASIS MQTT 5.0, especialmente §§3.1, 3.3, 4.1, 4.3, 4.6 y 4.9 **[O1]**.

## 2. Mosquitto 2.x: valores y capacidades documentados

Una capacidad disponible no demuestra configuración, seguridad ni operación en Aulas Sostenibles.

| Área | Hecho Mosquitto [M] | Consecuencia de diseño [A/P] |
|---|---|---|
| Escucha local | Sin configuración escucha en **1883 solo en loopback**. Desde 2.0, usar solamente `-p` también queda limitado a loopback. | El acceso remoto requiere configuración deliberada de listener y autenticación; no abrir red por conveniencia. |
| Acceso anónimo | `allow_anonymous` es **false** con listeners configurados; solo en el caso local sin listener es **true**. | Verificar explícitamente el modo efectivo. No extrapolar el comportamiento local a un despliegue remoto. |
| Identidad | Admite archivos de contraseñas, plugins, TLS, certificados de cliente y Dynamic Security desde 2.0. Dynamic Security está **deshabilitado por defecto** y gestiona clientes, grupos, roles y ACL en ejecución. Compartir credenciales está desaconsejado. | Identidad individual, alta/baja/rotación y auditoría siguen siendo controles por diseñar **[P]**. |
| Autorización | ACL con `read`, `write`, `readwrite`, `deny` y patrones `%u`/`%c`. | Las ACL restringen temas, no campos dentro de JSON ni corrección semántica del payload. |
| Persistencia del broker | La persistencia incorporada **`persistence` es `false` por defecto**. `autosave_interval` tiene valor predeterminado de **1800 s** cuando la persistencia está habilitada. | No afirmar que sesiones, suscripciones o mensajes sobreviven a un reinicio. Probar el estado efectivo, almacenamiento y restauración antes de asignarles un rol de recuperación. |
| Cola offline | Por defecto, hasta **1000 mensajes QoS 1/2 por cliente**; al llenarse la cola, los mensajes posteriores se descartan **silenciosamente**. La cola offline de QoS 0 está deshabilitada por defecto. | Definir capacidad, política de descarte/espera y alertas antes de pérdida. Un valor mayor solo desplaza el límite. |
| Observabilidad | Publica información de estado mediante temas `$SYS`. | Es una fuente de señales del broker, no monitoreo completo de ingesta, PostgreSQL o dispositivos. |

Fuentes: opciones del broker **[M1]**, configuración y ACL/colas **[M2]**, autenticación **[M3]** y Dynamic Security **[M4]**.

## 3. Controles propuestos para la arquitectura objetivo

Todos los controles de esta sección son **[A] propuestas no aprobadas**. Las condiciones de fallo y la evidencia deben verificarse en pruebas antes de atribuirles eficacia.

| Control | Propuesta mínima | Fallo y evidencia esperados | Límite residual |
|---|---|---|---|
| **Identidad** | Credencial única y ClientID estable por dispositivo; vincular identidad autenticada con dispositivo/tema. Provisionar, rotar, deshabilitar y auditar individualmente. | Rechazo si identidad, ClientID y tema no coinciden; auditoría de altas, usos y revocaciones. | Credenciales robadas o ClientID válido usado por otro firmware; no confiar en un ID declarado solo en el payload. |
| **ACL y TLS** | Namespace versionado para telemetría, estado y acks de ingesta. El ESP32 publica solo sus temas; los consumidores/agentes reciben datos y no publican comandos a dispositivos. No existe topic de programación o control remoto en la arquitectura actual. TLS/certificados según modelo de amenazas. | Denegar topic no autorizado y cualquier publicación de agente dirigida a un dispositivo; pruebas de ACL/TLS y registros sin secretos. | TLS protege transporte, no autoriza campos ni valida física. La programación de dispositivos es humana, física y presencial. |
| **Esquema y proyecciones** | Validar versión, tipos, rangos, timestamp y tamaño antes de PostgreSQL; separar proyecciones/temas públicos e internos. | Cuarentena/rechazo con razón y conteo; resultados de fixtures válidos e inválidos. | Un JSON válido puede contener identidad falsa, unidades erradas o datos físicamente imposibles. |
| **Idempotencia** | ID de evento estable, secuencia de productor y restricción de unicidad en PostgreSQL. Reintentos y backfill usan la misma clave. | Rechazo o absorción explícita de duplicados; conteos únicos antes/después de reintentos y trazabilidad de conflictos. | `packetId` y `DUP` no son claves globales de evento; una clave defectuosa puede fusionar datos distintos. |
| **Replay y orden** | Reprocesar por claves idempotentes, conservar procedencia y tratar datos tardíos/fuera de orden con reglas explícitas. | Reconciliación por origen/ventana y evidencia de repetición sin efectos adicionales. | El replay no recrea datos nunca capturados ni establece orden físico real. |
| **Backpressure** | Acotar colas de dispositivo/consumidor; definir descarte, diferimiento y alerta antes de pérdida. Usar Session/Message Expiry según frescura. | Profundidad, inflight, antigüedad, descartes y lag por consumidor; prueba de saturación con comportamiento observado. | Receive Maximum no limita QoS 0 ni evita llenar almacenamiento o colas de aplicación. |
| **Monitoreo** | Alertar fallos auth/ACL, reconexiones/pérdida de sesión, profundidad/descartes, lag, heartbeat obsoleto, rechazos de esquema y errores DB; incorporar `$SYS`. | Serie temporal y alertas enlazadas a eventos de prueba; panel sin credenciales ni payloads sensibles. | Un broker vivo no demuestra datos frescos ni commits correctos; LWT/retained tampoco prueban salud. |
| **Backup y restauración** | Respaldar por separado persistencia/configuración de seguridad del broker y PostgreSQL; proteger secretos y ensayar restauración limpia. | Inventario, hashes/controles de integridad, fecha de prueba, RTO/RPO medidos y conteos reconciliados. | Un volumen o archivo de persistencia no sustituye backup. El RPO objetivo está **[P]**; restauración puede requerir procedimientos específicos. |

PostgreSQL documenta respaldos lógicos con `pg_dump`/`pg_restore`; su uso y alcance concreto siguen **[P]** y requieren restauración ensayada **[M5]**.

## 4. Migración provisional → objetivo

**[A] Secuencia propuesta, no plan aprobado.** Antes de ella deben inventariarse la configuración real de HiveMQ, los consumidores y reglas de Firebase, los topics, identidades y esquemas **[P]**.

1. **Inventario y contratos:** registrar identidades, topics, QoS/retain/LWT, esquemas, consumidores, datos históricos y dependencias; mapear cada elemento al destino sin asumir equivalencia.
2. **Coexistencia controlada:** elegir entre doble ingesta mapeada o puente validado. Ejecutar en sombra y comparar conteos, lag, rechazos y duplicados por origen/ventana.
3. **Backfill idempotente:** aplicar claves estables, procedencia y reconciliación; no reescribir silenciosamente timestamps o aliases heredados.
4. **Corte por etapas:** habilitar ACL mínimas, migrar consumidores con criterios de aceptación y conservar un rollback ensayado que no produzca dobles efectos.
5. **Estado MQTT explícito:** volver a sembrar retained de forma deliberada. No suponer que sesiones, suscripciones, LWT ni frescura de retained migran entre brokers.
6. **Cierre:** demostrar cobertura y recuperación dentro de objetivos aprobados antes de retirar el provisional; conservar evidencia y responsables.

**Incertidumbres [P]:** semántica real de HiveMQ/Firebase, topics y contratos actuales no disponibles; equivalencia de migración, ventana de coexistencia, RPO/RTO y criterios de rollback no verificados. No se promete migración sin pérdida.

## 5. Decisiones que este documento no cierra

- Topics, payloads, versiones, QoS, retained, LWT y expiraciones por clase de mensaje.
- Método de identidad, TLS, ACL, Dynamic Security y almacenamiento/rotación de secretos.
- Activación y ubicación de persistencia, límites de cola, retención, alertas y capacidad.
- Claves de idempotencia, unicidad PostgreSQL, replay, reconciliación y política de datos tardíos.
- Backup, restauración, RTO/RPO, puente/doble ingesta, corte y rollback.

## Fuentes primarias

Todas consultadas el **2026-12-07**.

- **O1 — OASIS:** [MQTT Version 5.0, OASIS Standard](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html), §§3.1, 3.3, 4.1, 4.3, 4.6 y 4.9.
- **M1 — Eclipse Mosquitto:** [`mosquitto(8)`](https://mosquitto.org/man/mosquitto-8.html).
- **M2 — Eclipse Mosquitto:** [`mosquitto.conf(5)`](https://mosquitto.org/man/mosquitto-conf-5.html), incluidos `allow_anonymous`, persistencia, autosave, colas y puentes.
- **M3 — Eclipse Mosquitto:** [Authentication methods](https://mosquitto.org/documentation/authentication-methods/).
- **M4 — Eclipse Mosquitto:** [Dynamic Security](https://mosquitto.org/documentation/dynamic-security/).
- **M5 — PostgreSQL Global Development Group:** [Backup and Restore / SQL Dump](https://www.postgresql.org/docs/current/backup-dump.html).
