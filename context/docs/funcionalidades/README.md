# Fundamentos de funcionalidades

> **Estado: planificación funcional.** Existe evidencia acotada de telemetría en el prototipo; las demás capacidades no están implementadas. Estas fichas delimitan comportamiento, datos, permisos y aceptación sin diseñar pantallas, elegir stack ni aprobar contratos, ecuaciones o despliegues.

## Ruta de lectura

1. Leer primero el [modelo conceptual](../dominio/modelo-conceptual.md), los [flujos del núcleo](../arquitectura/07-flujos-del-nucleo.md), las [decisiones](../decisiones/registro-decisiones.md) y las [preguntas abiertas](../preguntas-abiertas.md). Sus invariantes y bloqueos prevalecen sobre ejemplos de estas fichas.
2. Consultar la [matriz comparativa](#matriz-comparativa) para elegir la función y evitar solapar telemetría, estado, diagnóstico e informe.
3. Leer [Telemetría](telemetria.md) para comprender observación, recepción, historial, salud y frescura; después [Disponibilidad y estado](disponibilidad-y-estado.md) para las interpretaciones separadas de comunicación, operación y energía.
4. Continuar con [Diagnósticos y eventos](diagnosticos-y-eventos.md) y [Análisis fotovoltaico](analisis-fotovoltaico.md), que consumen esos datos sin convertir hipótesis en certezas.
5. Revisar [Biblioteca técnica y datasheets](biblioteca-tecnica-y-datasheets.md) como fuente de perfiles y metadatos, y [Informes](informes.md) como consumidor reproducible de todas las anteriores.
6. Antes de proponer implementación, cerrar los bloqueos de cada ficha y los contratos transversales de unidades, calidad, telemetría, disponibilidad y API. La aprobación debe ser explícita y por especialidad.

## Vocabulario común de estados

Estos estados describen el **resultado de una consulta o proceso**, no un semáforo visual ni un diagnóstico físico. Son conceptos funcionales, no un enum técnico aprobado. Calidad, validez, naturaleza y procedencia se conservan además como dimensiones independientes.

| Estado | Significado común | Interpretación prohibida |
|---|---|---|
| `normal` | Hay un resultado utilizable que cumple las condiciones declaradas de validez, cobertura y frescura. | No significa que todo el banco esté sano, que no exista incertidumbre ni que un modelo esté validado. |
| `loading` | La operación sigue en curso y aún no hay resultado nuevo completo. | No autoriza fabricar valores, presentar un cálculo parcial como final ni ocultar la fecha de un resultado anterior. |
| `empty` | La consulta terminó correctamente y no encontró datos o campos aplicables en el alcance solicitado. | No equivale a cero, fallo, ausencia histórica permanente ni falta de permiso. |
| `stale` | Existe información, pero superó el umbral de frescura de su flujo o dependencia en el instante de evaluación. | No implica por sí solo desconexión física, valor inválido o renovación de la observación. |
| `offline` | La comunicación o dependencia exigida no está disponible según una regla y evidencia declaradas. | No prueba que el banco esté apagado; tampoco se deduce de un único silencio o de `online=false`. |
| `error` | Ocurrió un fallo conocido de validación, dependencia, cálculo, extracción o persistencia. | No se presenta como `empty`, cero, éxito parcial ni diagnóstico del equipo. |
| `forbidden` | La identidad fue reconocida, pero no tiene permiso para el alcance solicitado. | No debe filtrar existencia, valores, metadatos sensibles ni contenido mediante mensajes o salidas alternativas. |

**Desconocido** y **no aplicable** son valores de dominio adicionales, no sustitutos de estos siete estados: el primero declara evidencia insuficiente; el segundo, que una variable o condición no corresponde al perfil o contexto. Ninguno se convierte en cero. La frescura siempre se evalúa por tipo de dato con `observed_at`, `received_at`, instante de evaluación y umbral explícitos.

## Matriz comparativa

| Función | Pregunta principal | Estado actual | Entradas esenciales | Salida y límite principal |
|---|---|---|---|---|
| [Telemetría](telemetria.md) | ¿Qué se observó, cuándo se recibió y qué tan fresco e íntegro es? | Evidencia de prototipo en un banco; función objetivo en planificación. | Observaciones vivas/históricas, heartbeat, salud, perfiles y tiempos. | Series y valores con procedencia; no confunde heartbeat o `online=true` con medición fresca. |
| [Análisis fotovoltaico](analisis-fotovoltaico.md) | ¿Cómo se comparan recurso, potencial y producción real bajo supuestos explícitos? | Planificación; sin modelo ni proveedor validado. | Telemetría, recurso solar, geometría, perfiles y mantenimiento. | Estimaciones y residuos con incertidumbre; no acredita degradación ni diagnóstico causal. |
| [Disponibilidad y estado](disponibilidad-y-estado.md) | ¿Qué se sabe de comunicación, operación y energía por separado? | Planificación; indicador público diferido por OPEN-008. | Frescura por rama, salud, eventos, enums y bitácoras. | Estados con evidencia y última actualización por faceta; SoC no es energía. |
| [Diagnósticos y eventos](diagnosticos-y-eventos.md) | ¿Qué ocurrió, qué requiere atención y qué hipótesis explica la evidencia? | Planificación; sin catálogo ni reglas aprobadas. | Observaciones, eventos, reglas, mantenimiento y linaje. | Eventos, alertas e hipótesis revisables; sin diagnóstico garantizado ni comandos remotos. |
| [Informes](informes.md) | ¿Cómo se reproduce un resumen por banco o consolidado? | Planificación; CSV/PDF son propuestas opcionales. | Datos versionados, periodo, unidades, calidad, modelos y ejecución. | Informe y manifiesto trazables; un total no oculta huecos ni mezcla fronteras. |
| [Biblioteca técnica](biblioteca-tecnica-y-datasheets.md) | ¿Qué declara cada fabricante/modelo/revisión y cómo se valida su uso? | Planificación; sin extractor ni perfiles aprobados. | Documentos, idioma, tablas, revisiones, instalaciones y revisión humana. | Fichas y clones versionados con fuente; campos ausentes quedan vacíos, nunca inventados. |

## Reglas funcionales compartidas

- Conservar identidades separadas de banco, dispositivo, equipo, perfil fabricante/modelo/revisión e instalación física, con vigencias históricas (INV-01/INV-02).
- Mantener procedencia desde el original hasta observaciones, eventos, cálculos y documentos derivados; registrar esquema, configuración, perfil, modelo/algoritmo y ejecución aplicables (INV-03/INV-10).
- No sustituir tiempo de observación por recepción, procesamiento, heartbeat o replay. Las ventanas son `[inicio, fin)` y declaran cobertura (INV-04/INV-05).
- Resolver unidad, escala, signo y frontera por perfil. Potencia no es energía; SoC no es energía disponible; cero, nulo, ausente, inválido, desconocido y no aplicable no son sinónimos (INV-06/INV-07).
- Deduplicar antes de producir efectos y reconciliar datos tardíos sin sobrescrituras silenciosas ni dobles conteos (INV-09).
- Aplicar mínimo privilegio, clasificación y minimización. La lectura anónima observada en Firebase no se reproduce como permiso funcional; IP, credenciales y demás datos sensibles quedan fuera de salidas no autorizadas.
- Toda salida automatizada apoya decisiones humanas. Conforme a DEC-008, no existen comandos ni programación remota: cualquier intervención es humana, física, presencial y documentada (INV-12).

## Presentación diferida y prerrequisitos de datos

Se difieren explícitamente el diseño visual, el dashboard, el mapa 2D/2.5D/3D, el dron/fotogrametría y la personalización. Esta demora **no** elimina sus fundamentos ni autoriza a decidirlos implícitamente en estas fichas.

| Tema diferido | Qué no se decide ahora | Datos y decisiones que sí deben conservarse o resolverse |
|---|---|---|
| Diseño visual y dashboard | Pantallas, componentes, gráficas, identidad visual, stack frontend y compromiso de «tiempo real». | Contratos de consulta, unidades, estados comunes, frescura, calidad, incertidumbre, permisos, errores y textos interpretables. |
| Mapa 2D/2.5D/3D | Biblioteca, representación, geometría visual y experiencia de navegación. | Coordenadas y sistema de referencia, precisión, sitio/banco con vigencia, clasificación de ubicación, geometría FV validada y acceso autorizado. |
| Dron y fotogrametría | Vuelos, captura, procesamiento y productos visuales; sigue siendo proyecto aparte. | Permisos, seguridad y responsables; fecha/hora, procedencia, georreferenciación, calibración, versión de procesamiento y relación trazable con instalación/equipos, solo si ese proyecto se aprueba. |
| Personalización | Vistas guardadas, preferencias, recomendaciones y mecanismos de configuración visual. | Identidad de usuario, alcance de permisos, clasificación/minimización de preferencias, versionado y separación entre preferencias y datos canónicos; no cambia resultados ni otorga acceso. |
| Indicador público de disponibilidad | Semántica pública, umbrales y presentación, diferidos por OPEN-008. | Evidencia por rama, tiempos, calidad, estados desconocido/no aplicable, mantenimiento y reglas versionadas para una decisión posterior. |

Ninguna ficha afirma que su función esté implementada o validada. Los escenarios son criterios propuestos para futuras pruebas con datos sintéticos o evidencia autorizada, no resultados ya obtenidos.
