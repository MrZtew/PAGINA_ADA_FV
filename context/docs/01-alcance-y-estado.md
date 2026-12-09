# Alcance y estado actual

> **Respuesta corta:** existe una declaración de intenciones con propuestas técnicas; no existe todavía una especificación aprobada ni evidencia de campo revisada. El equipo declara artefactos provisionales adicionales que se incorporarán para análisis, pero este directorio no contiene implementación.

## Estado verificado

| Elemento | Estado | Evidencia o límite |
|---|---|---|
| PDF inicial | **Observado** | Único archivo aportado; 15 páginas y cinco figuras. |
| Objetivo general | **Declarado** | PDF, p. 1; requiere descomposición y aceptación del equipo. |
| Ocho bancos *off-grid* | **Contexto declarado** | PDF, p. 1; no se aportó inventario individual. |
| Mapa del campus | **Prototipo mostrado** | Figura 1; no prueba despliegue ni datos en vivo. |
| Dashboard de telemetría | **Referencia visual** | Figura 2; sus valores no se consideran mediciones. |
| Arquitectura Django/React/IoT | **Propuesta** | PDF, pp. 7–10; no aprobada ni implementada aquí. |
| Ecuaciones e indicadores | **Propuestos** | PDF, pp. 6–7; requieren revisión dimensional, topológica y empírica. |
| Firebase Realtime Database y estructura JSON | **Observación acotada** | Se inspeccionaron `BANCO_1`, estado, vivo y dos históricos; no hubo exportación masiva ni escritura. |
| Broker provisional HiveMQ | **Placeholder actual declarado** | Configuración y flujo provisional pendientes de inspección. |
| PostgreSQL, Mosquitto y TimescaleDB | **Destino aprobado, no implementado** | PostgreSQL (DEC-001), Mosquitto (DEC-002) y TimescaleDB (DEC-009). La edición TSL de TimescaleDB está aceptada por el responsable (DEC-027). |
| Datos crudos institucionales | **Frontera declarada; API no disponible** | Nuestra base conserva canónicos y resúmenes; el crudo de largo plazo lo conserva la Universidad y se consulta por API (DEC-012). Sin documentación ni acceso todavía. |
| Datos de bancos, Modbus y meteorología | **Pendientes** | No se aportaron registros, series, datasheets ni respuestas de API. |
| Repositorio Git y código | **No existentes en `ada_fv`** | Esta etapa no los crea. |

## Alcance documental actual

### Incluye

- Declaración de intenciones, alcance y no objetivos.
- Inventario de evidencia y registro de fuentes.
- Investigación técnica con preguntas y criterios de cierre.
- Contratos **propuestos**, ejemplos sintéticos y puntos de compatibilidad.
- Reglas de colaboración, agentes, skills y guardrails.
- Preparación de decisiones para revisión humana.

### Excluye

- Cualquier código operativo o cambio en dispositivos.
- Elección irreversible de tecnologías.
- Publicación, despliegue o creación de infraestructura.
- Tratamiento de cifras del PDF como resultados del proyecto.

## Futuro alcance funcional sujeto a aprobación

El PDF propone dos experiencias: un modo usuario de solo lectura y un modo experto con telemetría, analítica, diagnóstico, biblioteca, configuración e informes. También propone motor fotovoltaico, analítica *off-grid*, mapa 2D/3D e importación asistida de datasheets. Estas funciones son una **lista de candidatos**, no compromisos de entrega.

## Condiciones para pasar a diseño detallado

1. Inventario mínimo de equipos y topología por banco.
2. Fichas técnicas y mapas de registros autoritativos.
3. Convenciones de unidades, signos, tiempo y calidad acordadas.
4. Frontera energética y trazabilidad de cada flujo.
5. Contratos revisados por los responsables de campo, backend y frontend.
6. Protocolo de validación y criterios de aceptación aprobados.
7. Revisión del JSON y de los datos de prueba existentes en Firebase, sin asumir que constituyen un contrato válido.
8. Diseño de la transición Firebase → PostgreSQL y HiveMQ → Mosquitto, sin asumir que el destino ya está implementado.
9. Decisión humana explícita sobre el alcance de implementación.

Estas condiciones no autorizan por sí mismas la implementación; solo permiten evaluar si existe suficiente información para planificarla.
