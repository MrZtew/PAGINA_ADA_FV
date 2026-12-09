# 3. Análisis: convertir información en conocimiento

> **Estado de capa: planificado.** No hay modelos, ecuaciones, métricas, librerías ni fuentes externas seleccionadas o validadas por este mapa. Ninguna capacidad está marcada como **implementado objetivo**.

## Propósito y frontera

Investigar cómo transformar telemetría y contexto en indicadores, estimaciones, diagnósticos y anomalías con incertidumbre explícita. La capa consume datos con calidad y procedencia; no corrige silenciosamente adquisición defectuosa ni convierte una correlación en una acción automática.

## Preguntas candidatas

| Pregunta | Resultado candidato | Fundamento aún necesario |
|---|---|---|
| ¿Cuánto generó, consumió, almacenó o dejó de aprovechar el sistema? | Balances por intervalo y agregados temporales. | Topología *off-grid*, frontera, signos, unidades, integración y calidad. |
| ¿La producción es consistente con el recurso solar y la temperatura? | Generación potencial y comparación observado/esperado. | Metadatos FV, irradiancia, temperatura, modelo y sincronización. |
| ¿Cómo cambia el rendimiento entre bancos o periodos? | Indicadores normalizados y comparables. | Capacidad nominal, condiciones, cobertura, no aplicabilidad e incertidumbre. |
| ¿Hay pérdidas, fallos o comportamiento anómalo? | Desviaciones, eventos candidatos y diagnóstico asistido. | Línea base, reglas/modelos validados, falsos positivos y revisión experta. |
| ¿Existe degradación? | Tendencia candidata a largo plazo. | Historial suficiente, estabilidad de sensores, filtros y método trazable; 30 días no bastan. |

## Métricas y modelos candidatos

Todos los elementos siguientes están **planificados** y su definición operativa está **pendiente**.

| Familia | Candidatos a investigar | Precondiciones y cautelas |
|---|---|---|
| Balance energético | Energía FV, carga, carga/descarga de batería, pérdidas y energía no utilizada. | Flujos medibles, polaridad de batería, estados MPPT/BMS, eficiencia y reconciliación por intervalo. |
| Rendimiento | Eficiencias por frontera, Performance Ratio y otros indicadores del PDF. | Revisión dimensional y topológica; no trasladar categorías PVsyst sin armonizar fronteras. |
| Aprovechamiento *off-grid* | Disponibilidad energética, autonomía, energía no suministrada y aprovechamiento. | Definiciones aprobadas; SoC no equivale a energía disponible ni a disponibilidad del servicio. |
| Distribuciones | Histogramas de potencia/energía, extremos y cobertura de muestras. | Ventanas y bins versionados; conservar datos suficientes antes de retener solo promedios. |
| Modelo fotovoltaico | pvlib, PVWatts u otro modelo físico como candidatos. | Fuentes primarias, ecuaciones, entradas, supuestos, geometría, sombras y comparación con referencia. |
| Anomalías y degradación | Reglas, residuos, métodos estadísticos y RdTools como candidatos. | Datos suficientes, filtros documentados, validación temporal y límites de interpretación. |
| Herramientas de cálculo | Python, NumPy, Pandas, SciPy y Scikit-learn mencionados en el guion. | Propuestas no aprobadas; elegir solo después de requisitos, mantenibilidad y validación. |

Las ecuaciones y metas del PDF son propuestas, no resultados. El [inventario de evidencia](../02-inventario-evidencia.md) y la [declaración de intenciones](../00-declaracion-de-intenciones.md) conservan esas cautelas.

## Fuentes de datos candidatas

| Fuente | Estado | Evidencia requerida antes de usar o comparar |
|---|---|---|
| Telemetría de bancos | Base **delimitada**; calidad y procedencia **pendientes** | Series representativas, diccionario, timestamps, topología, huecos, duplicados y condiciones de captura. |
| Sensores ambientales locales | **planificado** | Inventario, calibración, ubicación, irradiancia en plano pertinente, temperatura y sincronización. |
| NASA POWER | **planificado**, no seleccionado | Documentación primaria de variables, resolución, latencia, licencia y adecuación local. |
| Global Solar Atlas | **planificado**, no seleccionado | Alcance climatológico/temporal, método, resolución, licencia y compatibilidad con la pregunta. |
| Open-Meteo | **planificado**, no seleccionado | API/modelo, variables, resolución, actualización, latencia, licencia y límites. |
| GOES-19 | **planificado**, no seleccionado | Producto, cobertura, resolución, carácter provisional, procesamiento, licencia y validación local. |
| Historial de mantenimiento y metadatos | **planificado** | Intervenciones, suciedad, sombras, orientación, inclinación, cambios de configuración y equipos. |

**No se reconcilian ni se seleccionan NASA POWER/Global Solar Atlas frente a Open-Meteo/GOES-19 sin evidencia.** No son automáticamente intercambiables: primero deben compararse variable, significado, resolución espacial/temporal, latencia, cobertura, licencia y desempeño frente a observaciones locales. La investigación primaria sigue registrada como pendiente en [fuentes](../fuentes/registro-fuentes.md) y [preguntas abiertas](../preguntas-abiertas.md).

## Recursos de validación

| Recurso | Uso previsto | Estado o bloqueo |
|---|---|---|
| Inventario y topología por banco | Definir fronteras, señales y comparabilidad. | **pendiente** de datasheets, diagramas y registros. |
| Series eléctricas y meteorológicas sincronizadas | Calcular residuos y evaluar modelos. | **pendiente** de procedencia, reloj, calidad y cobertura. |
| Referencia local y metadatos FV | Contrastar recurso externo y generación potencial. | **pendiente** de instrumentos, coordenadas, geometría y mantenimiento. |
| Particiones temporales de calibración/evaluación | Evitar evaluar con los mismos datos usados para ajustar. | Protocolo **planificado**; fechas y criterios no definidos. |
| Protocolo M1/M2/M3 del PDF | Organizar revisión progresiva de modelo/datos. | Propuesta preliminar; `<10 %` es meta, no precisión garantizada. |
| Casos con eventos conocidos | Evaluar detección, falsos positivos y datos faltantes. | **pendiente** de bitácoras y experimentos aprobados. |

## Investigación abierta y salida esperada

1. Definir cada métrica con unidad, frontera, ventana, entradas, calidad, no aplicabilidad e incertidumbre.
2. Revisar fuentes primarias de modelos y fuentes solares antes de elegir tecnologías.
3. Comparar datos externos con referencia local sin recalibrar referencias silenciosamente.
4. Predeclarar exactitud, cobertura, residuos, latencia y criterios de aceptación por caso de uso.
5. Diseñar pruebas con huecos, datos tardíos, cambios de equipo, sombras, suciedad y estaciones.
6. Someter ecuaciones y resultados a revisión humana de campo/dominio antes de convertirlos en alertas.

Hasta contar con esa evidencia, esta capa produce preguntas y protocolos de investigación, no diagnósticos operativos ni afirmaciones de precisión. Los controles comunes se aplican desde [pilares transversales](05-pilares-transversales.md).
