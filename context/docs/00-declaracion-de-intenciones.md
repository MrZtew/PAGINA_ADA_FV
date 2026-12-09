# Declaración de intenciones

> **Estado del documento:** vigente como marco de trabajo; no aprueba diseños técnicos.

Este documento expresa la intención del proyecto Aulas Sostenibles. También fija las reglas para convertir propuestas en decisiones verificables. No autoriza implementación, compras, despliegue ni control de equipos. Tampoco autoriza afirmar desempeño.

## Propósito declarado

El proyecto explora una plataforma capaz de:

- Monitorizar ocho bancos fotovoltaicos *off-grid* de las aulas abiertas de la Universidad del Magdalena.
- Estimar la generación potencial mediante modelos físicos y datos meteorológicos.
- Comparar las estimaciones con la telemetría sincronizada y evaluar el aprovechamiento del sistema.
- Aportar información técnica para mantenimiento y para futuros proyectos.

La expresión «semi-PVsyst operacional» describe una aspiración funcional. No declara equivalencia con PVsyst, con software de dimensionamiento ni con análisis económico.

## Resultado buscado en esta etapa

Esta etapa busca una base que permita a las personas y a los futuros agentes:

1. Distinguir hechos, propuestas, supuestos y decisiones aprobadas.
2. Conocer los datos mínimos necesarios para diseñar y validar el sistema.
3. Revisar los contratos antes de construir productores y consumidores.
4. Investigar con fuentes trazables y registrar la incertidumbre.
5. Trabajar con límites explícitos de seguridad, calidad y revisión humana.

## Fuera de alcance por ahora

- Implementar backend, frontend, ingesta, base de datos o infraestructura.
- Instalar dependencias, inicializar Git o configurar entornos remotos.
- Escribir en dispositivos de campo o controlarlos.
- Calibrar con datos reales, certificar precisión o validar experimentalmente.
- Realizar vuelos de dron, fotogrametría o tratamiento de imágenes con personas.
- Comprometer disponibilidad, autonomía, SoH, degradación o ahorro.

## Lenguaje de estado

| Etiqueta | Significado | Uso permitido |
|---|---|---|
| **Observado** | Se verificó en una fuente identificada. | Describir con cita y alcance de la observación. |
| **Propuesto** | Alternativa todavía no aprobada. | Analizar, comparar o someter a decisión. |
| **Pendiente** | Falta evidencia, información o una decisión. | Formular la pregunta y el responsable sugerido. |
| **Validado** | Existe evidencia reproducible suficiente para un alcance explícito. | Afirmar solo dentro de ese alcance y citar la evidencia. |
| **Aprobado** | El responsable humano aceptó la decisión. | Usar como requisito dentro de su vigencia y versión. |

«Documentado» no significa «aprobado». «Calculable» no significa «medido». «Disponible en una API» no significa «validado en el campus».

## Principios de decisión

- Conservar la fuente, la versión, la fecha y el contexto de cada afirmación relevante.
- Separar la frontera DC, el almacenamiento, la conversión, el consumo AC y las demás cargas o fuentes.
- No sustituir irradiancia por códigos de nubosidad ni SoC por energía disponible.
- No ocultar datos faltantes, incertidumbre, residuos ni supuestos de cálculo.
- No calibrar y evaluar con los mismos datos. No recalibrar referencias sin registro.
- Mantener revisión humana para ecuaciones, contratos, migraciones, seguridad y decisiones con efectos externos.

## Cambios a esta declaración

Toda modificación de propósito o alcance debe registrarse en `odd/tasks/fundacion-documental.md`. Debe conservar la intervención del usuario y revisar solo los artefactos afectados.
