# Informes

> **Estado: planificación.** Los informes por banco y consolidados, así como CSV y PDF, son candidatos. No se decide diseño visual, plantilla, stack de exportación ni formato bilingüe, y no existe generación implementada.

## Usuario y problema

Personas investigadoras, técnicas y responsables institucionales necesitan resumir resultados de uno o varios bancos durante un periodo y poder explicar cómo se obtuvieron. El problema es que un informe no oculte unidades, huecos, estimaciones, cambios de configuración o diferencias entre bancos, y que pueda reproducirse o reconciliarse cuando lleguen datos tardíos.

## Estado actual

La [capa de consumo](../arquitectura/04-consumo-decisiones.md) mantiene informes en planificación. No hay audiencia final, contrato de exportación, plantilla, formatos aprobados ni reportes de validación. La base conceptual exige procedencia y agregados reproducibles; PostgreSQL está decidido pero no implementado y su retención está abierta.

## Propósito, objetivos iniciales y no objetivos

**Propósito:** producir una salida lógica versionada, por banco o consolidada, con periodo, alcance, unidades, calidad, origen de estimaciones y linaje suficiente para repetir el resultado.

**Objetivos iniciales:** candidatos de informe individual y consolidado; manifiesto común; agregación compatible; versiones de configuración/modelo/esquema; revisión por datos tardíos; y evaluación de exportaciones CSV/PDF opcionales.

**No objetivos iniciales:** elegir layout, gráficas, librería o plantilla; garantizar cifras con cobertura insuficiente; sumar fronteras/unidades incompatibles; convertir estimaciones en mediciones; decidir informes bilingües; certificar desempeño o ejecutar acciones sobre equipos.

## Entradas y procedencia

| Entrada | Procedencia requerida | Cautela |
|---|---|---|
| Solicitud y alcance | Solicitante, banco(s), periodo `[inicio, fin)`, zona, variables, granularidad y propósito. | Fecha de generación no sustituye tiempos de observación; no se mezclan zonas sin regla. |
| Observaciones y agregados | Canónicos deduplicados, perfiles, ventanas, cobertura, calidad y ejecución de linaje. | Huecos/ausentes no se convierten en cero; instante y ventana no se confunden. |
| Resultados de análisis | Ejecución, candidato, ecuaciones/algoritmo, parámetros, supuestos e incertidumbre. | PR/IAPF/FCSD/FCA no se incluyen como validados mientras sean candidatos. |
| Estado, eventos y mantenimiento | Eventos/alertas con regla y bitácoras humanas con vigencia. | Conteo de alertas no equivale a horas de fallo o disponibilidad. |
| Metadatos y versiones | Esquema, configuración, firmware/perfil, adaptador, modelo/algoritmo, catálogo y retención aplicables por vigencia. | «Última versión» no reproduce un histórico. |
| Fuentes externas | Proveedor/producto, consulta, fecha de acceso, versión, cobertura y licencia/atribución. | El origen estimado/externo se declara; no se etiqueta como medición local. |

## Salidas, unidades, incertidumbre y calidad

| Salida candidata | Contenido mínimo | Regla de calidad y reproducibilidad |
|---|---|---|
| Informe por banco | Identidad/vigencias, periodo/zona, variables y frontera, unidades, valores instantáneos o de ventana, cobertura, calidad y procedencia. | Cada cifra remite a entradas/agregados y ejecución; potencia W/kW y energía Wh/kWh no se intercambian; incertidumbre cuando aplique. |
| Informe consolidado | Resultado por banco, regla de consolidación, bancos incluidos/excluidos, ventana común, cobertura agregada y no aplicabilidad. | Solo consolida variables compatibles; no oculta huecos con sumas parciales ni presenta una media como total. |
| Origen de estimaciones | Etiqueta medido/estimado, fuente, método, frontera, supuestos, intervalo/método de incertidumbre y versión de ejecución. | Una estimación no se vuelve medida al exportar; datos simulados/provisionales conservan su naturaleza. |
| Manifiesto | ID de informe/ejecución, solicitante/alcance autorizado, `generated_at`, periodo observado, datasets/consultas, esquema/configuración/perfil/modelo/algoritmo y hashes/identificadores cuando aplique. | Mismas entradas y versiones producen el mismo contenido lógico; ID/fecha de generación pueden variar sin alterar cifras. |
| Revisión/reconciliación | Referencia al informe anterior, motivo, datos tardíos/regla cambiada, diferencias y nueva ejecución. | No sobrescribe silenciosamente; no duplica energía, eventos ni conteos. |
| CSV opcional | Propuesta de datos tabulares con diccionario, columnas de unidad/calidad/procedencia y manifiesto asociado. | Formato y serialización por decidir; nulos/ausentes/no aplicables no se exportan como cero. |
| PDF opcional | Propuesta de representación humana del mismo contenido lógico y manifiesto, con atribuciones y limitaciones. | No se decide maquetación; PDF no es la fuente de verdad ni sustituye datos y linaje. |

Los totales consolidados deben declarar si son suma, media, otra función o no calculable. Una cobertura agregada no se inventa promediando porcentajes sin ponderación/regla aprobada. Las cifras sin unidad validada se marcan desconocidas y no participan en cálculos que la exijan.

## Invariantes de dominio utilizadas

- **INV-01/INV-02/INV-03:** identidad, vigencias, perfiles heterogéneos y procedencia hasta cada resultado.
- **INV-04/INV-05:** periodo y cobertura explícitos; replay/recepción no cambian observación.
- **INV-06/INV-07/INV-08:** unidades, frontera, SoC/energía, ausencias y calidad permanecen visibles.
- **INV-09/INV-10:** deduplicación y reproducibilidad de agregados/reprocesamientos sin dobles efectos.
- **INV-11/INV-12:** integración institucional no sustituye identidades ni bloquea el núcleo; informes apoyan decisiones humanas.

## Contratos y permisos requeridos

Se necesitan contratos de consulta/agregación, catálogo de métricas, manifiesto de informe, versionado/revisión, exportación y errores. Deben declarar periodo/zona, granularidad, redondeo, precisión, unidades, codificación si se elige CSV, tratamiento de nulos, cobertura mínima, consolidación, atribución y compatibilidad. CSV/PDF requieren evaluación y aprobación separadas; esta ficha no selecciona implementación.

Los permisos separan lectura de datos, generación, publicación y acceso al informe resultante. Un informe consolidado no puede eludir restricciones por banco ni revelar ubicaciones, IPs, responsables o datos sensibles. La entrega institucional futura necesita autenticación, idempotencia y mapeo propios bajo DEC-004, sin hacer depender la generación local de esa institución.

## Comportamiento por estado

| Estado | Comportamiento funcional requerido |
|---|---|
| `normal` | Informe completo dentro del alcance y criterios declarados, con manifiesto, calidad, unidades, cobertura, estimaciones y versiones. |
| `loading` | Generación/exportación en curso; no entrega un archivo parcial como definitivo ni confirma persistencia antes de completarla. |
| `empty` | No hay datos aplicables en el periodo/alcance; el informe declara ausencia y no rellena tablas/totales con cero. |
| `stale` | Las entradas o resultados previos superaron frescura exigida; se conserva su fecha y limitación o se bloquea si el contrato no los admite. |
| `offline` | Fuente, almacenamiento o exportador no disponible; no se afirma que el informe fue generado/entregado ni se sustituyen fuentes silenciosamente. |
| `error` | Cálculo, validación, permiso de origen o exportación falló; se informa etapa/motivo permitido y no se publica un total aparentemente válido. |
| `forbidden` | Niega generación o lectura fuera de alcance sin revelar cifras, metadatos, nombres de bancos ni existencia de informes protegidos. |

## Fallos y recuperación

- **Datos tardíos:** marcá el resultado provisional cuando corresponda, deduplicá y recalculá las ventanas afectadas en una nueva ejecución, con vínculo y comparación frente al informe anterior.
- **Banco incompleto o incompatible:** excluí solo bajo regla explícita, listá la exclusión/motivo y no etiquetes el resto como consolidado completo. No imputes ceros.
- **Fallo de cálculo:** conservá entradas, configuración y error. Reintentá de forma idempotente desde el último artefacto válido sin confirmar cifras incompletas.
- **Fallo de exportación:** separá el contenido lógico ya persistido del CSV/PDF fallido. Reintentá el formato sin recalcular innecesariamente ni duplicar informes lógicos.
- **Cambio de esquema/modelo/configuración:** seleccioná versiones por vigencia o declarí incompatibilidad. Nunca uses «la actual» para reinterpretar silenciosamente todo el periodo.
- **Entrega externa fallida:** mantené el núcleo y el informe local independientes. Reintentá con clave externa y reconciliación cuando exista contrato, sin prometer entrega previa.

## Escenarios de aceptación

1. **Informe por banco trazable:** dado un periodo y datos válidos, cuando se genera, entonces cada resultado declara unidad, ventana, cobertura, calidad, origen y ejecución que permite repetirlo.
2. **Consolidado con cobertura desigual:** dados bancos con huecos diferentes, cuando se consolida, entonces se informan inclusiones/exclusiones y cobertura por banco sin rellenar con cero ni ocultar una suma parcial.
3. **Unidades o fronteras incompatibles:** dadas series DC y AC o unidades sin conversión validada, cuando se solicita un total común, entonces se rechaza esa agregación y se conservan resultados separados.
4. **Estimación identificada:** dado un resultado de modelo, cuando se exporta, entonces conserva origen estimado, proveedor/método, supuestos, incertidumbre y versión; no se etiqueta como medición.
5. **Versiones históricas:** dado un cambio de configuración/modelo durante el periodo, cuando se genera, entonces el manifiesto registra las versiones y vigencias o declara que no puede armonizarlas.
6. **Reproducibilidad:** dadas las mismas entradas, reglas y versiones, cuando se repite la ejecución, entonces el contenido lógico coincide; cualquier revisión por entradas nuevas queda vinculada, no sobrescrita.
7. **Exportación opcional:** dado un contenido lógico válido, cuando falla PDF o CSV, entonces el fallo se distingue del cálculo y el reintento no crea dobles agregados ni cambia cifras.
8. **Vacío, error y permiso:** dadas ausencia de datos, dependencia fallida y alcance no autorizado, cuando se solicita, entonces se devuelven respectivamente `empty`, `error` y `forbidden`, sin ceros ni filtrado encubierto.

## Telemetría y evidencia requeridas

Registrá por generación/exportación, sin datos sensibles: solicitudes, duración, etapas, entradas y cobertura, bancos incluidos/excluidos, registros esperados/recibidos/usados, duplicados, datos tardíos, errores, reintentos, versiones, ejecución, revisiones y resultado de persistencia/entrega. Conservá la comparación de conteos y totales antes/después de reconciliar.

Para aprobar se requieren casos de uso y audiencias, ejemplos sintéticos con unidades/calidad/huecos, reglas de consolidación/redondeo, criterios de cobertura, política de retención y revisiones, pruebas de reproducibilidad y permisos. CSV/PDF necesitan criterios propios de fidelidad frente al contenido lógico, no una aprobación visual anticipada.

## Preguntas abiertas y bloqueos de aprobación

- **Q-003–Q-011:** significado, tiempo, procedencia, perfiles, idempotencia, integración y retención condicionan el contenido.
- **Q-014:** frescura/latencia por informe y consumidor.
- **Q-017:** aprobadores de métricas, consolidación, publicación e integración (resuelta por `DEC-026`).
- **Q-001/Q-008/OPEN-006:** clasificación y entrega institucional con independencia.
- **Decisiones funcionales pendientes:** audiencias, periodos/granularidades, cobertura mínima, formatos CSV/PDF, serialización, publicación y retención de informes.

La aprobación de implementación queda bloqueada hasta aprobar contratos de contenido y manifiesto, reglas de unidades/calidad/consolidación, reproducibilidad, versionado y permisos. Elegir CSV o PDF por separado no desbloquea esos fundamentos ni decide el diseño visual.
