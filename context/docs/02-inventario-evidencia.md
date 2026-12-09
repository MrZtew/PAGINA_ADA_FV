# Inventario de evidencia del PDF

> **Propósito:** permitir revisar qué afirma realmente la fuente inicial sin elevar sus propuestas a hechos.

## Matriz por páginas

| Páginas | Contenido | Clasificación | Precaución |
|---|---|---|---|
| 1 | Objetivo, modos usuario/experto y prototipo de mapa | Objetivo declarado; propuestas; prototipo | «Disponibilidad energética» no está definida y no equivale a SoC. |
| 2 | Personalización, mapa 3D, equipos, datasheets e informes; dashboard | Propuestas y referencia visual | No se aporta implementación ni fuente de las cifras mostradas. |
| 3 | Motor físico, indicadores y diagnóstico | Propuestas | Requieren definiciones operativas, frontera y datos válidos. |
| 4–5 | Referencias PVsyst y matriz de visualizaciones | Referencias externas y propuestas | Las figuras no son resultados de los bancos. |
| 6–7 | Ecuaciones, energía no utilizada e histogramas | Propuestas matemáticas | Hay supuestos topológicos y variables aún no observables. |
| 7 | Validación M1/M2/M3 y meta mensual inicial | Protocolo preliminar propuesto | `<10 %` es una meta, no precisión garantizada; 30 días no miden envejecimiento. |
| 7–10 | Arquitectura, herramientas, estructura y frecuencias | Propuestas | Modbus es condicional; retención y filas por banco requieren confirmación. |
| 11 | Fases y criterios de cierre | Plan propuesto | No constituye cronograma aprobado ni evidencia de cierre. |
| 12 | Estilo visual y mapa 3D | Referencia estética y propuestas | La imagen no representa el campus ni geometría de precisión. |
| 13–14 | Orca, Gentle AI, Engram y colaboración | Propuestas de trabajo | Capacidades y versiones deben verificarse antes de adoptar comandos. |
| 14–15 | Pendientes, referencias y alcance de la nota | Pendientes explícitos | El documento se declara no aprobado y no validado. |

## Procedencia de las figuras

| Figura | Qué demuestra | Qué no demuestra |
|---|---|---|
| 1 — mapa del campus | Existe una referencia visual de interfaz. | Que los bancos estén conectados, que haya datos en vivo o que SoC sea disponibilidad. |
| 2 — dashboard | Existe una referencia de telemetría e identidad visual. | Exactitud, procedencia, sincronización o consistencia de las mediciones. |
| 3 — PVsyst | Sirve como referencia de presentación de pérdidas. | Que las categorías puedan trasladarse sin armonizar fronteras al sistema *off-grid*. |
| 4 — histograma PVsyst | Ilustra una distribución energética de potencia. | Que corresponda a un banco del proyecto o justifique redimensionar un inversor. |
| 5 — diorama isométrico | Define una posible dirección estética. | Que sea un modelo del campus o una fuente geométrica para sombras. |

## Observaciones numéricas de la figura 2

Los valores son tratados como **datos de maqueta**. Una comprobación aritmética preliminar muestra:

- `68,4 V × 45,6 A ≈ 3,12 kW`.
- `51,4 V × 15,2 A ≈ 0,78 kW`.
- `120,4 V × 19,4 A × 0,98 ≈ 2,29 kW`, no los `2,34 kW` de potencia activa mostrados.

Las diferencias podrían deberse a redondeos, fronteras o datos ficticios, pero no hay evidencia para elegir una explicación. Tampoco deben aceptarse sin reconciliación el `98,2 %` de eficiencia ni el balance `+0,78 kW`.

## Artefactos declarados fuera del PDF

El equipo informó que existen una base de datos de prueba en Firebase, una estructura JSON y una configuración provisional del broker identificada como HiveMQ. Se clasifican como **declarados, pendientes de recibir**. No se documentan sus campos, topics, credenciales, volúmenes o comportamiento hasta inspeccionar los artefactos. La intención de evaluar PostgreSQL y Mosquitto no prueba compatibilidad ni autoriza una migración.

## Evidencia ausente prioritaria

- Base de prueba y estructura JSON existentes en Firebase, con procedencia y datos sensibles revisados antes de compartir.
- Configuración actual del broker provisional y ejemplos de mensajes, sin secretos.
- Documento HTML original de arquitectura IoT citado en la p. 14.
- Inventario por banco: fabricante, modelo, firmware, sensores, controlador, BMS, inversor, batería y cargas.
- Mapas de registros, datasheets, topología eléctrica y diagramas de conexión.
- Series temporales eléctricas y meteorológicas con calidad y sincronización conocidas.
- Coordenadas, orientación, inclinación, sombras, suciedad e historial de intervenciones.
- Decisiones sobre disponibilidad pública, política de datos y responsables de aprobación.

## Regla de uso

Toda nueva afirmación debe vincularse a una fuente y conservar su estado. Si una fuente contradice otra, se registra la discrepancia; no se resuelve silenciosamente eligiendo el valor más conveniente.
