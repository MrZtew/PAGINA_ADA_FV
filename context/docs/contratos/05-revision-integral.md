# Contrato de revisión integral de coherencia y seguridad

> **Estado: propuesta 0.1; no aprobada ni implementada.** Define una revisión documental independiente. No crea un agente, una herramienta automática, un guardrail habilitado ni una aprobación humana.

## 1. Propósito y alcance

Verificar de forma independiente que la documentación del proyecto sea normativamente coherente, trazable y consistente con el registro de seguridad. También debe ser suficientemente acotada para construir por unidades. La revisión cubre contratos, arquitectura, decisiones, preguntas abiertas, modelo de amenazas, registro SEC, gaps, enlaces y afirmaciones de estado.

La revisión NO:

- edita archivos ni aplica sus propias correcciones;
- aprueba contratos, decisiones, despliegues, excepciones o intervenciones físicas;
- habilita guardrails ni declara controles implementados;
- sustituye pruebas de software, físicas, de red o de seguridad cuando todavía no existen;
- convierte preguntas abiertas en decisiones ni inventa valores numéricos.

## 2. Independencia obligatoria

El revisor debe ser distinto del autor del artefacto revisado y trabajar desde las fuentes primarias del repositorio:

1. **No edita:** su salida se limita a veredictos, hallazgos, evidencia y correcciones acotadas propuestas.
2. **No aprueba:** registra un veredicto de aptitud documental, nunca una aprobación del contenido.
3. **No hereda evidencia:** debe leer cada fuente citada y comprobarla directamente. **No debe reutilizar las conclusiones del autor como evidencia.** El modelo de amenazas, la matriz de cumplimiento y los informes previos sirven como mapas de trabajo, no como prueba de sus propios resultados.
4. **Conserva trazabilidad:** toda afirmación de cumplimiento o hallazgo debe citar `archivo:línea`; si no puede obtener evidencia, usa **no verificable** y explica la limitación.
5. **Declara alcance:** identifica fecha UTC, versión/estado de los artefactos, archivos revisados, insumos ausentes y cualquier restricción. No completa vacíos mediante suposiciones.

Una segunda lectura del autor no satisface esta independencia. La designación del revisor y de los aprobadores humanos depende de Q-017 (resuelta por `DEC-026`: los 2 responsables aprueban por instrucción explícita).

### 2.1 Obligaciones del agente ejecutor

Un agente que ejecute este contrato DEBE:

1. Ser una sesión distinta de la que escribió o corrigió los artefactos, y declararlo en el encabezado.
2. Leer `odd/tasks/fundacion-documental.md` hasta `## Log` y este contrato completo antes de revisar.
3. Trabajar en modo de solo lectura sobre el proyecto: no editar, crear, borrar, hacer commit ni cambiar configuración.
4. Leer las fuentes primarias y comprobar cada cita directamente; puede usar los documentos del autor como mapa, nunca como prueba.
5. Aplicar C1–C7 en orden y emitir exactamente un veredicto por criterio con la forma definida en §7.
6. Conservar `archivo:línea` para cada ✔, P, G y hallazgo; si no puede verificar, usar **no verificable** y explicar por qué.
7. Distinguir hecho observado, propuesta, pendiente, validado, aprobado e implementado; no promover un diseño a aprobación.
8. Reportar límites reales de herramientas, cuota o acceso sin reintentar una llamada fallida ni cambiar de ejecutor para sortearlos.
9. No declarar «aprobado»: el veredicto final es solo **apto para construcción por unidades** o **no apto**.
10. Incluir en el encabezado la independencia, la fecha UTC, el alcance y las limitaciones, y no afirmar que su revisión autoriza contratos o despliegues.
11. Comprobar la existencia de los insumos externos declarados: documentación o acceso a la API institucional de crudos (`DEC-012`), y datasheets y mapas oficiales de registros (`DEC-019`). Este contrato no bloquea la segunda por la futura biblioteca de PDFs. Si no los encuentra, DEBE informarlo como limitación/recordatorio en el encabezado y NO DEBE inventar contrato, credenciales, registros ni datos.

Si no puede cumplir 1–3, DEBE detenerse y reportar que no es un ejecutor válido para este contrato.

## 3. Insumos

Como mínimo, el revisor debe leer y relacionar:

- **Todo el contenido de [`docs/`](../README.md)**, no solo los archivos enlazados desde un informe previo: arquitectura, dominio, decisiones/ADR, investigación, contratos, funcionalidades, preguntas, índices e informes vigentes.
- [`AGENTS.md`](../../../AGENTS.md), como guía y no como frontera de seguridad.
- [`GUARDRAILS.md`](../../GUARDRAILS.md), distinguiendo controles especificados de habilitados.
- [`skills/README.md`](../../skills/README.md), distinguiendo catálogo/orientación de instalación, permiso o enforcement.
- La carpeta de seguridad completa, comenzando por [`docs/seguridad/README.md`](../seguridad/README.md): modelo de amenazas, registro SEC y cumplimiento de contratos.
- Los contratos [00](00-semantica-base.md), [01](01-telemetria.md), [02](02-mqtt.md), [03](03-disponibilidad.md), [04](04-api-lectura.md) y este contrato, en su texto vigente.
- Si existen, documentación/acceso a la API institucional de crudos (`DEC-012`) y datasheets oficiales externos (`DEC-019`). Si faltan, el revisor DEBE registrar su ausencia como limitación/recordatorio; no los reemplaza por suposiciones.

Un insumo ausente o ilegible se reporta como limitación; no se reemplaza por memoria, una síntesis del autor o una conclusión anterior.

## 4. Procedimiento mínimo

1. Fijar el alcance y el conjunto exacto de documentos revisados.
2. Construir desde las fuentes el inventario de DEC/OPEN/Q/RNF, contratos, SEC, TM, TB y G aplicables.
3. Comprobar C1–C7 de forma independiente y registrar evidencia por criterio.
4. Contrastar cada SEC aplicable con el texto contractual, sin copiar los símbolos de la matriz del autor.
5. Revisar cada frontera TB y cada gap G, incluidos los que se afirma que fueron corregidos.
6. Clasificar hallazgos, proponer correcciones acotadas y marcar bloqueo sí/no.
7. Emitir veredictos por criterio y el veredicto final permitido. No editar ni aprobar.

## 5. Criterios y veredictos

Cada criterio recibe exactamente uno de estos veredictos:

- **cumple:** no hay hallazgos en el criterio y la evidencia directa es suficiente.
- **cumple con observaciones:** existen hallazgos no bloqueantes, identificados con evidencia y corrección.
- **no cumple:** hay al menos un hallazgo bloqueante o una regla aplicable incumplida.
- **no verificable:** faltan insumos o evidencia para decidir; nunca se interpreta como cumplimiento.

### C1 — Coherencia normativa

Comprobar directamente que todos los artefactos mantienen, como mínimo:

- PostgreSQL y Mosquitto decididos pero **no implementados**; HiveMQ identificado como **placeholder actual**.
- TimescaleDB **adoptado por DEC-009**, con edición Community/TSL aceptada (`DEC-027`); una recomendación de investigación no equivale a adopción.
- Ausencia de ruta remota de comandos, control, configuración o programación; intervención humana, física, presencial y documentada según DEC-008.
- Red de telemetría ESP32 → WiFi → AP → cable/LAN universitaria; «satelital» solo para irradiancia externa de análisis, nunca para esa red.
- SoC como fracción/porcentaje declarado, **no energía disponible** sin modelo validado.
- Ninguna promesa de «exactly once», «sin pérdida», orden global, commit, frescura o recuperación de extremo a extremo derivada de QoS, retained, LWT, heartbeat o volumen Docker.
- Presentación visual e indicador público diferidos; conservar los datos necesarios no equivale a aprobar una UI.
- Frameworks, topologías y despliegues no mencionados como decididos sin una DEC explícita.
- DEC-012 y DEC-019: la base propia conserva canónicos y resúmenes; el crudo de largo plazo pertenece a la base institucional vía API y los datasheets oficiales se incorporarán luego vía carga de PDFs. Verificar si existen documentación o acceso y, si no, **avisar como limitación/recordatorio**, sin inventar contrato, credenciales, registros ni datos.
- Los esquemas de mensaje en `docs/contratos/esquemas/` validan con JSON Schema, y cada ejemplo pasa la validación.
- El vocabulario por perfil (`variable_code`, `unit`, enums del equipo, signos, `boot_id`/`sequence`) se reporta como abierto; ningún documento lo presenta como cerrado.

**Evidencia:** citas cruzadas de cada afirmación y de cualquier variante contradictoria en `docs/`, AGENTS y GUARDRAILS.

### C2 — Trazabilidad

Toda referencia SEC, G, TM, TB, contrato, DEC, OPEN, Q, RNF, ADR, M o INV debe resolver a un ID o sección existente y pertinente. Cada SEC debe tener origen, estado, propietario propuesto y evidencia; cada TM debe apuntar a una TB y al menos un SEC; cada G debe señalar archivo/sección, corrección acotada y estado.

**Evidencia:** inventario de referencias comprobadas, IDs inexistentes, referencias ambiguas y secciones que no contienen la regla citada.

### C3 — Cumplimiento contractual contra el registro

Rehacer el contraste SEC × contratos 00–04. Todo SEC aplicable debe ser:

- **✔**, con la regla presente y una sección exacta; o
- **P**, con el pendiente explícito y su DEC/OPEN/Q registrada.

Una ausencia aplicable se marca **G**, no se oculta como P. No se otorga ✔ por una frase parcial, una verificación futura o la corrección prometida. Los cambios posteriores a G-1/G-2/G-5 solo se reconocen al leer el nuevo texto; G-3/G-4/G-6 permanecen abiertos mientras no exista su regla, contrato o decisión.

**Evidencia:** matriz independiente con citas `archivo:línea` para ✔/P/G y revisión de todos los gaps.

### C4 — Cobertura de amenazas

Cada TB-1–TB-12 debe tener al menos un control propuesto/aprobado o una decisión abierta explícita que impida cerrar silenciosamente el riesgo. Cada TM debe conservar su vínculo con frontera y SEC. Una amenaza listada sin tratamiento no satisface el criterio; una decisión aprobada sin enforcement no se presenta como control operativo.

**Evidencia:** tabla TB → TM → SEC → contrato/decisión abierta, incluida la cobertura de acceso físico, agentes, cadena de suministro e Internet/Firebase.

### C5 — Consistencia entre contratos

Comprobar que 01–04 aplican consistentemente la semántica de 00: identidades separadas y opacas; tiempos de observación/recepción/persistencia; unidades, signos y fronteras; cero/nulo/ausente/no aplicable/desconocido; calidad y procedencia; versionado, compatibilidad, admisión y errores.

También comprobar que MQTT no redefine telemetría, disponibilidad no fabrica frescura y API no reinterpreta estados, unidades, permisos ni linaje. Un conflicto se reporta, no se resuelve escogiendo silenciosamente una versión.

**Evidencia:** pares de secciones contrastadas y casos de inconsistencia semántica entre dos o más contratos.

### C6 — Ausencia de sobreafirmaciones

Detectar cualquier afirmación de:

- control implementado, enforcement habilitado, prueba ejecutada o evidencia independiente sin artefacto observable;
- aprobación humana emitida por un agente, revisor, ADR propuesto o recomendación;
- garantía operativa, seguridad o cumplimiento derivada solo de documentación;
- umbral, frecuencia, retención, latencia, capacidad, RTO/RPO, longitud criptográfica u otro objetivo numérico inventado o copiado sin aprobación;
- dato del prototipo presentado como evidencia del sistema objetivo.

**Evidencia:** frase exacta, contexto y fuente que la contradice o ausencia de fuente; distinguir observación Firebase de decisión pendiente.

### C7 — Enlaces e identificadores

Verificar todos los enlaces Markdown locales de los artefactos revisados, incluidos archivos y anclas cuando se usen, y comprobar que no apunten a correcciones o contratos todavía inexistentes. Revisar duplicados, formato y unicidad de IDs y consistencia de títulos/estados enlazados. Los enlaces externos se registran como no verificados si no se consultaron.

**Evidencia:** resultado del chequeo con alcance, cantidad de enlaces y errores; para cada ID inválido o duplicado, `archivo:línea`.

## 6. Severidades

| Severidad | Definición | Bloqueo esperado |
|---|---|---|
| **Crítica** | Contradice una decisión aprobada de forma que habilita una ruta prohibida, expone secretos/datos, fabrica aprobación o evidencia, o declara enforcement inexistente en un límite de seguridad. | **Sí**, siempre. |
| **Alta** | Omite un SEC aplicable sin P válido, deja una TB sin tratamiento, rompe semántica normativa entre contratos o impide construir una unidad sin reinterpretar una regla. | **Sí**. |
| **Media** | Trazabilidad, ambigüedad o cobertura incompleta que no cambia por sí sola una decisión, pero reduce la verificabilidad o puede propagar errores. | Normalmente **no**; se marca **sí** si impide verificar un requisito aplicable. |
| **Baja** | Defecto editorial, enlace no normativo o inconsistencia de presentación sin efecto semántico ni de seguridad demostrado. | **No**. |

La severidad describe el efecto documentado, no la preferencia del revisor. Todo hallazgo bloqueante necesita evidencia y una corrección acotada; no se corrige ampliando alcance.

## 7. Formato de salida obligatorio

### 7.1 Encabezado

```text
Revisión: RI-<identificador>
Fecha UTC: <fecha>
Alcance y versiones/estados revisados: <lista>
Insumos ausentes o limitaciones: <lista o ninguno>
Independencia declarada: <revisor y relación con el autor>
```

### 7.2 Veredicto por criterio

| Criterio | Veredicto | Evidencia resumida | Hallazgos relacionados |
|---|---|---|---|
| C1 · Coherencia normativa | **cumple / cumple con observaciones / no cumple / no verificable** | Referencias directas | RI-### |
| C2 · Trazabilidad | **cumple / cumple con observaciones / no cumple / no verificable** | Referencias directas | RI-### |
| C3 · Cumplimiento contractual | **cumple / cumple con observaciones / no cumple / no verificable** | Matriz independiente | RI-### |
| C4 · Cobertura de amenazas | **cumple / cumple con observaciones / no cumple / no verificable** | Cobertura TB/TM/SEC | RI-### |
| C5 · Consistencia entre contratos | **cumple / cumple con observaciones / no cumple / no verificable** | Secciones contrastadas | RI-### |
| C6 · Sobreafirmaciones | **cumple / cumple con observaciones / no cumple / no verificable** | Frases y fuentes | RI-### |
| C7 · Enlaces e IDs | **cumple / cumple con observaciones / no cumple / no verificable** | Resultado del chequeo | RI-### |

En un informe real, cada celda de veredicto contiene **un solo** valor, no las cuatro alternativas.

### 7.3 Tabla de hallazgos

| ID | Criterio | Severidad | Evidencia `archivo:línea` | Hallazgo | Corrección acotada | Bloqueante |
|---|---|---|---|---|---|---|
| RI-001 | C# | Crítica / Alta / Media / Baja | `ruta:línea` | Hecho comprobado, sin inferencia oculta | Cambio mínimo y archivo/sección propuestos | sí / no |

Si no hay hallazgos, se escribe «Sin hallazgos» y se conserva la evidencia por criterio. No se rellenan filas ficticias.

### 7.4 Veredicto final

El informe termina con exactamente uno de estos resultados:

- **apto para construcción por unidades**: C1–C7 son verificables, no hay hallazgos Crítica/Alta ni otro hallazgo marcado bloqueante, y no quedan gaps presentados como cumplidos. Los pendientes P conservan sus restricciones y solo pueden construirse unidades que no dependan de cerrarlos.
- **no apto**: existe un hallazgo bloqueante, un criterio **no cumple/no verificable**, una ausencia aplicable sin tratamiento o evidencia insuficiente para sostener la aptitud.

El informe **nunca** utiliza «aprobado» como veredicto. La aptitud no aprueba contratos, arquitectura, despliegue ni seguridad operativa; la aprobación permanece en los responsables humanos designados.

## 8. Frecuencia y reejecución

La revisión completa es obligatoria:

1. antes de aprobar cualquier contrato;
2. después de cualquier cambio SEC, incluido estado, origen, alcance, evidencia o propietario;
3. antes de habilitar cualquier guardrail.

También se reejecutan los criterios afectados cuando cambia una DEC, una frontera TB, un gap o una sección contractual citada. Si cambia el texto después de la revisión, el veredicto anterior no se reutiliza como evidencia del nuevo estado.

## 9. Aplicación de correcciones

El revisor entrega hallazgos; un responsable distinto decide y aplica las correcciones autorizadas. Después se revisa el texto real, se actualizan las referencias afectadas y se emite una nueva revisión cuando corresponda. Ninguna corrección propuesta en este contrato se considera aplicada por el solo hecho de figurar en un informe.
