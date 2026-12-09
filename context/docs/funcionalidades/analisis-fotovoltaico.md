# Análisis fotovoltaico

> **Estado: planificación.** No hay modelo, proveedor, ecuación, calibración, métrica ni precisión validados. M1/M2/M3 y PR/IAPF/FCSD/FCA son candidatos de investigación, no resultados ni contratos aprobados.

## Usuario y problema

Personas investigadoras y técnicas necesitan contrastar el recurso solar y la generación potencial con lo efectivamente medido, por banco y periodo, sin mezclar fronteras eléctricas ni ocultar datos faltantes. Buscan identificar desviaciones que ameriten revisión, no recibir una causa automática. El problema es construir comparaciones dimensionalmente coherentes, reproducibles y con incertidumbre antes de usar indicadores para decidir.

## Estado actual

La [capa de análisis](../arquitectura/03-analisis.md) está planificada. La [investigación solar y de validación](../investigacion/fuentes-solares-y-validacion.md) compara fuentes y modelos candidatos, pero no seleccionó Open-Meteo/GOES-19, NASA POWER, Global Solar Atlas, pvlib/PVWatts ni RdTools. No se descargaron series del campus ni se realizó validación experimental. La telemetría heredada aún carece de diccionario, topología, unidades y sincronización suficientes.

## Propósito, objetivos iniciales y no objetivos

**Propósito:** estimar y comparar potencial y comportamiento real mediante candidatos explícitos, conservando entradas, supuestos, cobertura, calidad, incertidumbre y linaje.

**Objetivos iniciales:** delimitar fronteras DC/AC/almacenamiento; armonizar tiempo y unidades; establecer una línea base; separar calibración y prueba; y producir residuos que apoyen revisión humana.

**No objetivos iniciales:** elegir proveedor o librería por conveniencia, prometer exactitud o ahorro, diagnosticar suciedad/fallo por correlación, controlar equipos, rellenar huecos sin declararlo, aceptar valores predeterminados silenciosos ni afirmar degradación con una campaña corta.

### Fronteras obligatorias

| Frontera | Potencial candidato | Real candidata | Condición para comparar |
|---|---|---|---|
| **Campo FV / DC** | Potencia o energía DC esperada desde recurso, geometría y parámetros del módulo. | Potencia/energía medida en la frontera DC documentada. | Misma agrupación, signo, unidad, ventana y punto de medida; no restar potencial AC a DC. |
| **Salida inversor / AC** | AC esperada solo si el candidato modela conversión y pérdidas hasta esa frontera. | Potencia/energía AC medida con convención validada. | Modelo y medida incluyen las mismas pérdidas/frontera; clipping y cortes se declaran. |
| **Almacenamiento** | Flujo candidato solo bajo un modelo aprobado de carga/descarga y límites. | Energía que entra/sale de batería, separada por dirección y con cobertura. | Polaridad, eficiencia y frontera validadas. SoC queda fuera como energía salvo modelo específico validado; nunca se mezcla con producción FV. |
| **Balance posterior** | No se presume una única energía «potencial» para cargas, red o autonomía. | Flujos de carga, importación/exportación o no suministrada solo si existen y son aplicables. | Diagrama y reconciliación por intervalo; una diferencia DC–AC–batería no se etiqueta pérdida sin cerrar el balance. |

### Candidatos, no definiciones aprobadas

- **M1:** candidato de línea base con recurso, geometría y parámetros mínimos para potencial DC; podría extenderse a AC solo con conversión explícita.
- **M2:** candidato que incorpora temperatura, pérdidas y fronteras adicionales de forma versionada; almacenamiento solo si sus entradas y reglas están validadas.
- **M3:** candidato de mayor fidelidad/calibración con referencia local, reconciliación y análisis de residuos en condiciones declaradas.

Estas interpretaciones de M1/M2/M3 deben confirmarse contra el PDF y aprobarse; no fijan ecuaciones, herramientas ni una progresión automática. La meta histórica `<10 %` no es una garantía ni un umbral adoptado.

**PR, IAPF, FCSD y FCA permanecen indicadores candidatos no validados.** Antes de calcular cualquiera se requiere nombre funcional acordado, ecuación revisada, numerador/denominador, frontera, ventana, entradas, no aplicabilidad, tratamiento de huecos e incertidumbre. No se publican valores ni se usan para alertar mientras esos elementos estén pendientes.

## Entradas y procedencia

| Entrada | Procedencia requerida | Cautela |
|---|---|---|
| Telemetría DC/AC/batería/carga | Banco, dispositivo, equipo y perfil; crudo/canónico y versiones de esquema/configuración/adaptador. | Sufijos no validan unidades o signos; no se integra potencia sin ventana y cobertura. |
| Irradiancia y meteorología | Producto/proveedor, consulta, parámetros, versión, fecha de acceso, cobertura espacial/temporal, licencia y calidad. | Selección abierta; dato externo no es medición del campus ni sustituto de referencia local. |
| Referencia local GHI/POA y temperatura | Instrumento, ubicación, geometría, calibración, limpieza, mantenimiento y sincronización. | Sin referencia adecuada no se afirma exactitud local. |
| Metadatos FV | Fabricante/modelo/revisión, potencia y coeficientes, orientación, inclinación, sombras y cambios con vigencia. | Datasheet y configuración instalada no se confunden; valores ausentes no se inventan. |
| Mantenimiento y eventos | Bitácoras humanas, cortes, suciedad, sombras, reemplazos y cambios de configuración. | Correlación temporal no prueba causa. |
| Configuración del análisis | Candidato M#, ecuaciones, parámetros, pérdidas, modelo/algoritmo, versión y particiones de datos. | Defaults de temperatura, viento o pérdidas no pasan por observaciones. |

## Salidas, unidades, incertidumbre y calidad

| Salida | Unidad y contenido | Calidad e incertidumbre mínimas |
|---|---|---|
| Potencia potencial y real por frontera | W o kW coherentes con perfil/modelo, instante o media de intervalo y etiqueta temporal. | Fuente, validez, frescura, resolución y supuestos; no mezclar instantánea con media retrospectiva. |
| Energía potencial y real por frontera | Wh o kWh sobre `[inicio, fin)`, método de integración y cobertura esperada/recibida/usada. | Huecos, exclusiones, datos tardíos, consolidación y contribución de cobertura a incertidumbre; sin cobertura suficiente no hay total concluyente. |
| Irradiancia y temperatura | W/m² para GHI/DNI/DHI/POA según corresponda; °C para aire/módulo/célula; viento en m/s si se usa. | Componente, procedencia, media/instante, zona, calibración y diferencia entre medido/derivado/estimado. |
| Residuos y comparación | Diferencia en la unidad de la variable, MAE/RMSE/sesgo/MBE y errores relativos en % solo cuando el denominador es válido. | Intervalo/método de incertidumbre, partición de evaluación, conteos, cobertura y residuos por régimen; no equivalen a diagnóstico. |
| PR/IAPF/FCSD/FCA | **Salida bloqueada hasta definición aprobada**; unidad o carácter adimensional/% se documentará con su ecuación. | Método no validado se etiqueta como candidato exploratorio; ningún valor implica desempeño operativo aceptado. |
| Manifiesto de ejecución | Entradas y consultas, versiones de esquema/configuración/perfil/modelo/algoritmo, exclusiones y hashes/identificadores de dataset cuando aplique. | Permite repetir el resultado lógico y distinguir reprocesamiento de nueva medición. |

La incertidumbre debe declarar método y supuestos, distinguiendo cuando sea posible referencia, fuente externa, muestreo/cobertura y modelo. Un intervalo *bootstrap* no incluye automáticamente todos esos aportes. No se usa un único porcentaje para ocultar cobertura insuficiente.

## Invariantes de dominio utilizadas

- **INV-01/INV-02/INV-03:** identidad de equipos y perfiles, cambios históricos y procedencia completa.
- **INV-04/INV-05:** ventanas, tiempos y datos externos alineados sin reescribir observación ni fabricar frescura.
- **INV-06/INV-07/INV-08:** fronteras DC/AC/almacenamiento, potencia/energía, SoC, ausencias y calidad permanecen distintos.
- **INV-09/INV-10:** entradas deduplicadas, agregados y reprocesamientos reproducibles sin doble energía.
- **INV-12:** resultados apoyan revisión humana y no ejecutan comandos.

## Contratos y permisos requeridos

Se requieren contratos de consulta de telemetría y calidad, dataset meteorológico externo, perfil FV/geometría, ventanas y agregación, ejecución de modelo, métricas/incertidumbre y linaje de reprocesamiento. Cada candidato necesita revisión dimensional y de dominio, versión, compatibilidad, criterios de aceptación y manejo explícito de entradas ausentes.

Los roles deben separar lectura de resultados, ejecución exploratoria autorizada, aprobación científica y publicación de resultados. Ejecutar un candidato no lo valida ni cambia configuración de campo. Datos de ubicación, consultas con claves, metadatos sensibles y atribuciones de licencia se gestionan con mínimo privilegio; una persona sin permiso recibe `forbidden`, no una versión silenciosamente incompleta.

## Comportamiento por estado

| Estado | Comportamiento funcional requerido |
|---|---|
| `normal` | Devuelve resultados solo dentro de las condiciones validadas o claramente exploratorias, con frontera, unidades, cobertura, supuestos e incertidumbre. |
| `loading` | Ejecución o consulta externa en curso; no publica agregados parciales como finales y conserva identificador de ejecución. |
| `empty` | No hay observaciones o referencia aplicable en la ventana; informa qué entrada falta y no produce cero de generación ni indicador. |
| `stale` | Recurso externo, telemetría o metadatos superaron su frescura; cualquier resultado previo conserva fecha y queda etiquetado, sin presentarse como actual. |
| `offline` | Proveedor, almacenamiento o dependencia de cálculo no alcanzable; no sustituye otra fuente ni rellena silenciosamente, y distingue fallo externo del estado físico del banco. |
| `error` | Entrada incompatible, unidad/signo ambiguo, modelo fallido o validación incumplida; detiene las salidas afectadas y conserva motivo/linaje. |
| `forbidden` | Niega datos, ejecución o publicación no autorizados sin filtrar series, ubicación, parámetros protegidos ni existencia de resultados. |

## Fallos y recuperación

- **Fuente externa no disponible o revisada:** conservá consulta y respuesta originales, marcá dependencia `offline`/dato `stale` y reintentá de forma acotada. Una reposición crea una ejecución reconciliada; no reescribe resultados sin linaje.
- **Entrada obligatoria ausente:** rechazá el cálculo afectado; no aceptes defaults silenciosos de 20 °C, 0 m/s o pérdidas predeterminadas. Si se exploran supuestos, deben solicitarse y reportarse explícitamente.
- **Huecos, duplicados o desfases:** deduplicá, armonizá etiquetas temporales y aplicá reglas versionadas de cobertura/exclusión. Reprocesá las ventanas afectadas sin interpolación oculta ni doble integración.
- **Cambio de equipo/configuración:** dividí vigencias y evaluá compatibilidad; no calibres una historia heterogénea como si fuera estable.
- **Calibración insuficiente o prueba fallida:** conservá el resultado negativo, los parámetros y los residuos. No reajustes con la partición de prueba ni elijas proveedor retrospectivamente por mejor error.
- **Reintento tras fallo:** reanudá desde artefactos persistentes con identidad de ejecución. Obtené el mismo resultado lógico bajo las mismas entradas/versiones, o una revisión nueva claramente vinculada.

## Escenarios de aceptación

1. **Fronteras separadas:** dados potencial DC, medida DC y salida AC, cuando se comparan, entonces cada resultado declara frontera y no se presenta su diferencia como pérdida sin balance compatible.
2. **Almacenamiento sin modelo:** dado SoC y telemetría sin polaridad/modelo validados, cuando se solicita energía almacenada o balance, entonces se declara desconocida/no calculable y SoC no se convierte en kWh.
3. **Entrada ausente:** dado un candidato que requiere temperatura y no la recibe, cuando se ejecuta bajo contrato estricto, entonces falla de forma explícita en vez de adoptar 20 °C silenciosamente.
4. **Partición temporal:** dados periodos de calibración y prueba predeclarados, cuando se evalúa, entonces la prueba no intervino en ajuste/selección y se reportan cobertura, errores e incertidumbre por separado.
5. **Indicador no validado:** dada una solicitud de PR/IAPF/FCSD/FCA sin ecuación aprobada, cuando se procesa, entonces no se publica un número operativo ni una alerta.
6. **Proveedor no seleccionado:** dadas varias fuentes candidatas, cuando se comparan, entonces se armonizan variable, resolución, ventana y versión, y ninguna se declara seleccionada por un único mejor resultado.
7. **Campaña corta:** dados días o semanas de datos, cuando se solicita degradación, entonces se rechaza esa conclusión; como máximo se documenta variabilidad del periodo sin tasa de degradación.
8. **Dato tardío:** dado un agregado provisional reconciliado, cuando llega una entrada tardía, entonces se genera linaje nuevo y no se duplica energía ni se oculta la revisión.

## Telemetría y evidencia requeridas

Registrá por ejecución, sin secretos: entradas esperadas/recibidas/usadas, cobertura y huecos, exclusiones por regla, duplicados, latencia/frescura de fuentes, versión y duración, fallos por etapa, residuos y métricas de calibración/prueba, incertidumbre y reconciliaciones. Conservá consultas y fechas de acceso, atribución/licencia, parámetros, geometría y bitácoras de referencia/mantenimiento.

La evidencia de aprobación debe incluir diagramas y perfiles por banco, series eléctricas/meteorológicas sincronizadas, referencia local calibrada, metadatos FV, protocolo congelado, casos con eventos conocidos y revisión humana de ecuaciones. Actualmente esa validación no existe.

## Preguntas abiertas y bloqueos de aprobación

- **Q-003–Q-007:** diccionario, tiempo, procedencia, perfiles y deduplicación antes de cualquier cálculo.
- **Q-011/Q-012/Q-014:** retención/cobertura, muestreo y latencia adecuados al caso de uso.
- **Q-017:** aprobadores de ecuaciones, validación y publicación (resuelta por `DEC-026`).
- **Decisiones de la investigación solar:** proveedor/producto, modelo, referencia local, aceptación e idoneidad de RdTools permanecen pendientes.
- **Definiciones funcionales:** M1/M2/M3 y PR/IAPF/FCSD/FCA requieren aprobación explícita; ninguna precisión `<10 %` está adoptada.

La implementación operativa queda bloqueada hasta aprobar fronteras, contratos, ecuaciones, fuentes, protocolo de calibración/prueba, cobertura mínima e incertidumbre. Un estudio exploratorio solo podría autorizarse con alcance separado y salidas marcadas como no validadas; jamás una conclusión de degradación a partir de historia corta.
