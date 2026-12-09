# 4. Consumo y decisiones: donde los datos se convierten en acciones

> **Estado de capa: planificado.** La UI y la presentación están diferidas. Este documento no aprueba ni implementa stack, pantallas ni alertas. Las decisiones derivan en acciones humanas; no existe canal remoto de comandos para dispositivos.

## Propósito y frontera

La capa delimita qué necesitan las personas para consultar, interpretar y actuar sobre información trazable. En esta etapa se preparan fundamentos funcionales: entradas, estados, permisos, incertidumbre y aceptación. No se prepara diseño visual ni software.

La página existente y las figuras del PDF son referencias, no especificación. Django/DRF están decididos (`DEC-028`) y React/TypeScript/Vite también (`DEC-031`). Channels/WebSockets, Leaflet/OpenStreetMap y demás herramientas de `doc.md` permanecen **planificadas como propuestas**, no seleccionadas.

## Necesidades fundacionales de datos

| Necesidad | Por qué debe resolverse antes de presentar | Estado |
|---|---|---|
| Identidad y contexto | Relacionar banco, dispositivo, equipo, instalación y capacidad sin mezclar perfiles. | **delimitado** como requisito; modelo **pendiente**. |
| Tiempo y frescura | Distinguir observación, recepción, última actualización y antigüedad por tipo de dato. | Semántica **delimitada**; mecanismo **pendiente**. |
| Unidades, signos y enums | Mostrar valores interpretables sin adivinar carga/descarga o estados. | **pendiente** de diccionario y validación. |
| Calidad y procedencia | Exponer dato ausente, obsoleto, estimado, no aplicable o reprocesado. | **delimitado** como requisito; contrato **pendiente**. |
| Eventos durables | Conservar condiciones relevantes aunque su visualización se defina después. | Catálogo y acuse **pendientes** (Q-009). |
| Analítica validada | Separar medición, cálculo, estimación e incertidumbre. | Capa 3 **planificada**. |
| Permisos y clasificación | Evitar que una vista pública replique exposición indebida de datos. | **pendiente** de roles, reglas y clasificación. |

Diferir la presentación no permite diferir estos fundamentos. La semántica pública de disponibilidad también está diferida, pero los datos necesarios deben conservarse (OPEN-008).

## Modos y funciones candidatas

Todos son **planificados** y requieren una ficha funcional y aprobación posterior.

| Modo o función | Alcance candidato | Decisiones previas |
|---|---|---|
| Usuario / solo lectura | Resumen comprensible de instalación, estado y disponibilidad. | Definir audiencia, disponibilidad, frescura, incertidumbre y datos públicos. |
| Experto | Telemetría detallada, calidad, diagnóstico, analítica, biblioteca, configuración e informes. | Roles, permisos, trazabilidad, profundidad y límites de configuración. |
| Consulta histórica y comparación | Series, agregados, histogramas y comparación entre bancos. | Retención, unidades, ventanas, comparabilidad y tratamiento de huecos. |
| Mapas y recurso solar | Localización y contexto geográfico/solar. | Coordenadas, sensibilidad, fuente validada y necesidad real; mapa 3D queda aparte. |
| Informes | Salidas con periodo, fuente, calidad, supuestos y versión de cálculo. | Formatos, audiencia, responsables y reproducibilidad. |
| Personalización | Vistas o gráficas según necesidades del usuario. | Casos de uso y prioridad; no bloquea el núcleo. |

## Alertas frente a decisiones y control

| Nivel | Tratamiento inicial | Límite |
|---|---|---|
| Evento | Persistir una condición con tiempo, procedencia, calidad, identidad y deduplicación. | Un evento no es necesariamente una alerta visible. |
| Alerta | Planificar reglas, severidad, frescura, acuse, resolución y destinatario según el caso. | No se definen umbrales ni canales sin datos y criterios validados. |
| Diagnóstico | Presentar evidencia, incertidumbre y posibles causas para revisión humana. | No afirmar causa o precisión sin validación. |
| Decisión humana | La persona evalúa y decide mantenimiento u otra respuesta autorizada. | Conservar responsabilidad y trazabilidad. |
| Programación o acción sobre dispositivos | **Solo humana, física y presencial.** No forma parte de las acciones de los agentes. | Una alerta no habilita escritura ni control. Mosquitto entrega telemetría/estado para consulta y análisis; no existe canal remoto de comandos. |

Las alarmas no se declaran de máxima urgencia operativa, pero interesa no perderlas. Su durabilidad pertenece al núcleo; su formato visual puede esperar.

## Trabajo construible como planificación

| Artefacto | Estado | Precondiciones |
|---|---|---|
| Fichas funcionales por caso de uso | **construible** como documentación | Usuario, pregunta, entradas, estados, salida, permisos, incertidumbre y aceptación. |
| Semántica de disponibilidad y salud | **pendiente** de propuesta y aprobación | Frescura por rama, heartbeat, Modbus/sensores, `stale`, `offline`, `unknown` y mantenimiento. |
| Catálogo de eventos/alertas | **construible** como propuesta | Eventos prioritarios, durabilidad, latencia, deduplicación, acuse y revisión de dominio. |
| Contratos de consulta/API | **planificado** | Modelo canónico, consumidores, permisos, paginación, errores y compatibilidad; Django/DRF decididos, esquema pendiente. |
| Diseño UI/UX y tecnología de presentación | **planificado y diferido** | Fundamentos anteriores y decisión humana explícita; el diseño será desde cero. |

## Fuera del alcance inicial

- Acciones automáticas sobre inversores, baterías, cargas u otros dispositivos.
- Diseño final del dashboard, catálogo definitivo de gráficas o compromiso de tiempo real.
- Dron, fotogrametría, mapa 2.5D/3D e informes bilingües como requisito del núcleo.
- Interpretar disponibilidad como SoC o heartbeat como prueba de salud completa.
- Prometer alertas, predicción o diagnóstico antes de validar capa 3 y los contratos de datos.

Las dependencias P2 y preguntas de disponibilidad se mantienen en [preguntas abiertas](../preguntas-abiertas.md). La seguridad, calidad y gobierno de estas funciones se aplican mediante [pilares transversales](05-pilares-transversales.md) y los criterios propuestos de [ciberseguridad para la página web](../seguridad/06-ciberseguridad-pagina-web.md).
