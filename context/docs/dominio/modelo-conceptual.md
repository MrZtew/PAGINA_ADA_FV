# Modelo conceptual del dominio

> **Estado: modelo de dominio propuesto; no es un esquema aprobado, un contrato final ni una implementación.** Los nombres de conceptos e identificadores no prescriben tablas, columnas, topics, tipos físicos ni valores enumerados.

## Propósito y uso por futuros agentes

Este modelo establece un lenguaje común. Contratos, migraciones, análisis y consumo lo usan para conservar identidad, tiempo, significado físico, calidad y procedencia. Complementa los [flujos propuestos del núcleo](../arquitectura/07-flujos-del-nucleo.md) y prepara los contratos de T3 sin sustituirlos.

Un futuro agente debe:

1. usar estas entidades e invariantes para acotar cambios y revisar compatibilidad;
2. contrastar cada propuesta con el [registro de decisiones](../decisiones/registro-decisiones.md), las [preguntas abiertas](../preguntas-abiertas.md) y la evidencia de firmware/equipos;
3. conservar las incertidumbres explícitas en vez de inferir unidades, signos, enums o topología;
4. distinguir siempre lo observado en el prototipo de lo decidido, propuesto e implementado;
5. someter cualquier esquema, clave de idempotencia o migración a la aprobación y validación correspondientes.

La evidencia de partida está en [Firebase actual](../investigacion/firebase-actual.md), [fuentes de datos](../arquitectura/01-fuentes-de-datos.md) y [adquisición y transmisión](../investigacion/adquisicion-y-transmision.md). Este documento la enlaza; no la reproduce como si fuera exhaustiva.

## Entidades y relaciones delimitadas

| Entidad conceptual | Responsabilidad y frontera | Relaciones que deben conservarse |
|---|---|---|
| **Campus / sitio** | Contexto institucional y geográfico; no describe por sí mismo cableado ni topología eléctrica. | Un sitio se ubica en un campus cuando esa relación se conoce; un banco se asocia a un sitio sin convertir la ubicación en su identidad. |
| **Banco / instalación lógica** | Agrupación estable de medición y análisis, identificada conceptualmente por `bank_id`. | Se relaciona con sitio, dispositivos y equipos mediante asociaciones con vigencia histórica. No equivale a ninguno de ellos. |
| **Dispositivo ESP32 físico** | Equipo de adquisición y comunicación con identidad propia. | Puede asociarse a un banco, ejecutar versiones de firmware y usar configuraciones distintas a lo largo del tiempo. |
| **Equipo** | Activo del que se obtienen variables o estados; su interfaz determina si RS-485/Modbus aplica. | Pertenece funcionalmente a una instalación durante una vigencia; se describe mediante un perfil y conserva datos propios del fabricante. |
| **Perfil fabricante/modelo/revisión** | Declara capacidades, variables, mapas y convenciones aplicables a una revisión concreta. | Relaciona equipo, adaptadores y observaciones; distintos equipos de un banco pueden usar perfiles distintos. |
| **Firmware** | Versión ejecutada por un dispositivo, necesaria para interpretar comportamiento y procedencia. | Se vincula temporalmente al dispositivo y a los payloads producidos; no se confunde con el perfil del equipo medido. |
| **Versión de configuración** | Identifica los parámetros vigentes de adquisición, agregación, transmisión y tratamiento local. | Debe quedar asociada a las observaciones, ventanas y eventos afectados; no se presume que una configuración sea común a todos los bancos. |
| **Payload crudo** | Representación recibida, conservada solo durante validación o cuarentena; después se descarta por DEC-011 conservando hash y metadatos de origen/recepción. | Procede de un dispositivo y una versión de esquema conocida o desconocida. Un rechazo lo conserva temporalmente; un aceptado con cobertura completa puede descartarlo de forma irreversible. |
| **Observación canónica** | Valor o estado normalizado para una variable, sujeto, instante y contexto determinados. | Deriva de payloads mediante perfil/adaptador y mantiene vínculos con origen, hash, versiones, calidad y procedencia; no exige conservar el crudo a largo plazo. |
| **Ventana de medición** | Intervalo semiabierto sobre el que se integran o resumen muestras. | Agrupa observaciones compatibles y conserva inicio, fin, cobertura, configuración y reglas de agregación. No equivale a una observación instantánea. |
| **Evento** | Ocurrencia relevante de dominio, dispositivo o sistema, con tiempo y procedencia propios. | Puede originarse en campo o derivarse de datos; puede dar lugar a una alerta, pero no todas las ocurrencias deben alertarse. |
| **Alerta** | Interpretación destinada a apoyar atención y decisión humana según una regla versionada. | Referencia sus evidencias y mantiene ciclo de atención separado del evento; no actúa sobre dispositivos. |
| **Heartbeat** | Señal de comunicación del productor, no una medición renovada. | Se asocia a dispositivo, arranque/configuración cuando existan y a la última observación conocida sin alterar su tiempo de observación. |
| **Dataset meteorológico externo** | Serie externa con proveedor, consulta, cobertura espacial/temporal y procedencia propios. | Se relaciona explícitamente con sitio y ventanas para análisis; no se presenta como medición de un dispositivo del banco. |
| **Agregado y linaje de reprocesamiento** | Resultado derivado más la receta, versiones, entradas y ejecución que permiten explicarlo. | Referencia observaciones/ventanas de entrada, versión de algoritmo y corridas anteriores; una repetición crea linaje, no una nueva medición. |
| **Mapeo de integración institucional** | Correspondencia entre identidades o proyecciones del núcleo y del sistema externo. | Vincula identificadores sin sustituirlos y conserva dirección de flujo, versión y sincronización; no es requisito para operar el núcleo. |

Estas relaciones delimitan significado, no cardinalidades físicas aprobadas. En particular, no se afirma una topología DC/AC ni una composición fija de equipos por banco.

## Identidad estable y cambios físicos

- **`bank_id` identifica la instalación lógica**, no el ESP32, un sensor, un inversor ni una credencial. Los identificadores de dispositivo y equipo son independientes.
- **Un reemplazo no borra ni reescribe la historia.** La baja y el alta se modelan como asociaciones con vigencia; observaciones y eventos anteriores conservan el dispositivo/equipo que los originó.
- La reutilización de un dispositivo en otro contexto exige una asociación nueva y trazable. No debe fusionar automáticamente historias por reutilizar un identificador físico.
- **Los ocho bancos iniciales no son un límite del modelo.** La capacidad objetivo sigue abierta en Q-018.
- Un banco puede reunir perfiles diferentes. La normalización debe conservar extensiones y datos específicos del fabricante, además del payload original cuando corresponda; no se reduce todo al denominador común.
- Un mapeo institucional es una correspondencia adicional, nunca una excusa para cambiar `bank_id` o fusionar entidades del núcleo.

## Modelo temporal

Los nombres siguientes expresan conceptos temporales, no columnas aprobadas.

| Concepto | Significado | Regla |
|---|---|---|
| **Observación instantánea** | Lo observado en un instante para un sujeto y una variable. | Conserva su tiempo de origen aunque llegue tarde o se reprocese. |
| **Ventana semiabierta `[inicio, fin)`** | Incluye el inicio y excluye el fin del intervalo observado. | Inicio y fin son tiempos de observación; no se sustituyen por recepción o persistencia. La cobertura válida se declara aparte. |
| **Publicación** | Instante en que el productor emite el mensaje, si puede conocerse. | No demuestra recepción ni vuelve actual una observación antigua. |
| **Recepción** | Instante registrado por el consumidor/ingesta al recibir. | Sirve para operación y trazabilidad; no reemplaza el tiempo de observación. |
| **Persistencia** | Instante en que un efecto queda registrado en el almacenamiento correspondiente. | Puede variar entre reintentos sin cambiar el significado temporal del dato. |
| **Procesamiento/derivación** | Instante de normalización, agregación o reprocesamiento. | Forma parte del linaje, no del instante físico observado. |

Los timestamps de 13 dígitos observados en Firebase son **compatibles con epoch Unix en milisegundos**, pero la fuente de reloj, sincronización y deriva son desconocidas (Q-004/Q-005). Esa compatibilidad no prueba exactitud ni orden físico.

**En replay, migración o backfill no se reescriben timestamps.** Se conservan los valores originales y se añaden tiempos de recepción/procesamiento/persistencia de la nueva ejecución. Un timestamp implausible se marca para validación o cuarentena según el contrato, sin corrección silenciosa. Un heartbeat tampoco renueva `observed_at`, el inicio o el fin de una ventana.

## Unidades, signos y fronteras físicas

Cada perfil debe documentar, con evidencia del fabricante/firmware, unidad, escala, precisión, convención de signo, dirección y frontera de cada variable. Hasta entonces no se interpretan sufijos ni valores aislados.

| Distinción obligatoria | Regla conceptual |
|---|---|
| **Potencia / energía** | La potencia describe una magnitud instantánea; la energía requiere una cantidad acumulada o integración sobre una ventana y una regla temporal explícita. No son valores intercambiables. |
| **DC / AC / almacenamiento** | Cada variable declara su frontera y dirección de medición. No se deducen conversiones, balances ni pérdidas sin diagrama, perfiles y convenciones compatibles. |
| **SoC / energía disponible** | **SoC no equivale a energía disponible.** No se convierte a energía sin un modelo validado y condiciones que el modelo actual no define. |
| **Signo** | Carga/descarga, importación/exportación y demás direcciones se interpretan solo con la polaridad documentada para cada perfil. |
| **Cero** | Es un valor numérico medido o derivado cuando su calidad lo respalda; no significa automáticamente ausencia o falla. |
| **Nulo explícito** | Indica ausencia de valor bajo una razón definida por el contrato; no debe sobrecargarse para todos los problemas. |
| **Campo ausente** | No estaba presente en la entrada; no se convierte por omisión en cero, medición válida o no aplicabilidad. |
| **No aplicable** | La variable no corresponde al equipo/perfil o contexto declarado; se distingue de sensor averiado, dato desconocido y dato pendiente. |

## Calidad y procedencia: dimensiones independientes

Ningún campo único `status` debe mezclar estas dimensiones. Los términos describen la semántica requerida; sus códigos de contrato aún no están aprobados.

| Dimensión | Semántica mínima | Lo que no puede inferirse |
|---|---|---|
| **Método** | Distinguir valor **medido** de **estimado** y declarar el origen del cálculo. | Una estimación no se presenta como lectura directa. |
| **Consolidación** | Marcar un resultado **provisional** cuando aún puede cambiar por datos tardíos o reprocesamiento. | Provisional no significa inválido ni simulado. |
| **Validez** | Distinguir **válido**, **inválido** y **desconocido**, con razones y alcance por variable o conjunto. | Un esquema JSON válido no prueba validez física. |
| **Frescura** | Derivar **fresco/obsoleto** por flujo y tipo de dato, con umbrales y reloj de evaluación definidos. | Heartbeat, mensaje retenido u `online=true` no prueban telemetría fresca. |
| **Naturaleza y origen** | Distinguir dato **real** de **simulado** y conservar fuente, equipo, proveedor, adaptador y ejecución. | Un valor sintético no adquiere procedencia real al normalizarse. |
| **Representación** | Mantener trazabilidad entre el **original** (hash y metadatos) y el **canónico**, sin confundir transformación con nueva observación. | El canónico no es una medición nueva, pero el crudo descartado no puede recuperarse: la cobertura de mapeo debe comprobarse antes del descarte. |
| **Versiones** | Registrar versiones de esquema, configuración, perfil/modelo y algoritmo aplicables. | «Última versión» no explica por sí sola cómo se obtuvo un dato histórico. |

## Observación, evento, alerta y estado operativo

| Concepto | Pregunta que responde | Efecto permitido |
|---|---|---|
| **Observación** | ¿Qué valor/estado se observó, sobre qué sujeto y cuándo? | Alimenta análisis y consulta con calidad y procedencia. |
| **Evento** | ¿Qué ocurrencia relevante sucedió o fue detectada? | Queda registrado con su propia identidad, tiempo y evidencia. |
| **Alerta** | ¿Qué requiere atención humana según una regla? | Informa, prioriza y registra atención; no ejecuta comandos. |
| **Heartbeat** | ¿El productor emitió una señal de comunicación? | Aporta evidencia de comunicación; no crea observaciones ni prueba salud del sensor/bus. |
| **Estado de comunicación** | ¿Qué puede inferirse de señales y silencios bajo una regla temporal? | Se deriva por flujo y declara incertidumbre; no se confunde con estado físico del banco. |
| **Estado operacional** | ¿Qué se conoce del funcionamiento de dispositivo, equipo, bus o servicio? | Combina evidencia específica sin reducirlo a conectividad o a una alerta visual. |

Conforme a [DEC-008](../decisiones/registro-decisiones.md), las alertas apoyan a personas y **no existe ruta remota de comandos**. Los agentes trabajan con datos recibidos; la programación de dispositivos es humana, física y presencial.

## Idempotencia y deduplicación candidatas

Aún **no existe una clave final de idempotencia**. Deben evaluarse con evidencia del firmware definitivo y del flujo provisional:

- identificador estable de evento/mensaje asignado por el productor;
- secuencia de dispositivo junto con identidad de dispositivo;
- `boot_id` para delimitar reinicios y evitar que una secuencia reiniciada colisione con la anterior;
- comportamiento de esos candidatos ante reenvío, pérdida, corrupción, cambio de firmware y reaprovisionamiento.

Un `pushId`, packet ID MQTT, flag `DUP`, timestamp o valor medido no sustituyen por sí solos una identidad estable. Esta cautela y los límites de QoS se documentan en [MQTT, Mosquitto y controles](../investigacion/mqtt-mosquitto-controles.md).

| Nivel | Implicación propuesta |
|---|---|
| **Crudo** | Mientras exista (validación/cuarentena), reconocer copias de transporte; una misma clave con contenido distinto es conflicto para revisar, no una coincidencia que se sobrescribe. Tras DEC-011, conservar hash, origen y resultado. |
| **Canónico** | Absorber repeticiones de `/vivo`, `/historial`, reconexiones y replay antes de aplicar efectos, conservando vínculos con todas las entradas que aportan evidencia. |
| **Derivados** | Calcular agregados sobre entradas deduplicadas y registrar linaje; reintentar no puede duplicar energía, conteos ni efectos de integración. |

## Invariantes para contratos y migraciones

| ID | Invariante que debe preservarse |
|---|---|
| **INV-01** | `bank_id`, dispositivo, equipo, perfil y mapeo externo son identidades distintas; reemplazos y reasignaciones conservan la historia. |
| **INV-02** | El modelo no impone ocho bancos ni perfiles homogéneos y conserva información específica del fabricante. |
| **INV-03** | Toda transformación conserva procedencia (origen, hash, tiempos y versiones) suficiente para explicar el resultado; el crudo se conserva solo según DEC-011. |
| **INV-04** | Observación instantánea y ventana `[inicio, fin)` no se confunden; publicación, recepción, persistencia y procesamiento permanecen separados. |
| **INV-05** | Replay, migración, heartbeat y reenvío no reescriben tiempos de observación ni fabrican frescura. |
| **INV-06** | Unidades, escala, signo y frontera se resuelven por perfil con evidencia; potencia no se trata como energía y SoC no se trata como energía disponible. |
| **INV-07** | Cero, nulo, ausencia, no aplicabilidad, invalidez y desconocimiento conservan significados distintos. |
| **INV-08** | Calidad, frescura, naturaleza, procedencia y representación son dimensiones independientes, no un único estado sobrecargado. |
| **INV-09** | No se fija una clave de idempotencia sin evidencia; duplicados, conflictos y datos fuera de orden no generan efectos dobles ni sobrescrituras silenciosas. |
| **INV-10** | Agregados y reprocesamientos son reproducibles mediante entradas, configuración, modelo/algoritmo y linaje versionados. |
| **INV-11** | La integración institucional no sustituye identidades ni se vuelve condición para la operación del núcleo. |
| **INV-12** | Alertas y análisis apoyan decisiones humanas; no se introduce programación o control remoto de dispositivos. |

## Preguntas que permanecen abiertas

| Vacío | Evidencia necesaria antes de cerrar el modelo |
|---|---|
| Identidad y capacidad | Inventario de bancos, dispositivos, equipos, reemplazos y capacidad objetivo (Q-018). |
| Campos y perfiles | Diccionarios, datasheets, mapas, aliases, enums y extensiones por fabricante (Q-003/Q-006, OPEN-004). |
| Tiempo y procedencia | Firmware, reloj/sincronización, deriva, reinicios y condiciones reales de captura (Q-004/Q-005, OPEN-005). |
| Idempotencia y recuperación | Secuencias, `boot_id`, reenvíos, duplicados, buffer y comportamiento de `/vivo`/`/historial` (Q-007/Q-009/Q-013). |
| Adquisición y ventanas | Frecuencias, cobertura, agregados, silencio máximo y transmisión fija/adaptativa; **la decisión sigue abierta** (Q-012, OPEN-002). |
| Persistencia | Modelo físico, retención, datos tardíos y capacidad para 5 s multianual. **TimescaleDB fue adoptado por DEC-009**; la edición TSL está aceptada (DEC-027); restan capacidad y retención (Q-011, OPEN-003). |
| Integración y consumo | Contratos, dirección, frescura por consumidor, alertas y disponibilidad pública (Q-008/Q-014, OPEN-006/OPEN-008). |

El registro completo y sus prioridades están en [preguntas abiertas](../preguntas-abiertas.md). Este modelo no inventa unidades, polaridades, significados de enums ni topología para resolver esos vacíos.
