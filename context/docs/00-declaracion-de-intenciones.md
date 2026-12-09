# Declaración de intenciones

> **Estado del documento: vigente como marco de trabajo; no aprueba diseños técnicos.**

Este documento expresa la intención del proyecto Aulas Sostenibles y las reglas para convertir propuestas en decisiones verificables. No autoriza implementación, compras, despliegue, control de equipos ni afirmaciones de desempeño.

## Propósito declarado

Explorar una plataforma capaz de:

- Monitorizar ocho bancos fotovoltaicos *off-grid* de las aulas abiertas de la Universidad del Magdalena.
- Estimar generación potencial mediante modelos físicos y datos meteorológicos.
- Comparar estimaciones con telemetría sincronizada y evaluar el aprovechamiento del sistema.
- Proporcionar información técnica para mantenimiento y futuros proyectos.

La referencia a un «semi-PVsyst operacional» expresa una aspiración funcional. No declara equivalencia con PVsyst, software de dimensionamiento ni análisis económico.

## Resultado buscado en esta etapa

Disponer de una base que permita a las personas y futuros agentes:

1. Distinguir hechos, propuestas, supuestos y decisiones aprobadas.
2. Conocer los datos mínimos necesarios para diseñar y validar el sistema.
3. Revisar contratos antes de construir productores y consumidores.
4. Investigar con fuentes trazables y registrar incertidumbre.
5. Trabajar con límites explícitos de seguridad, calidad y revisión humana.

## Fuera de alcance por ahora

- Implementación de backend, frontend, ingesta, base de datos o infraestructura.
- Instalación de dependencias, inicialización de Git o configuración remota.
- Escritura o control de dispositivos de campo.
- Calibración con datos reales, certificación de precisión o validación experimental.
- Vuelos de dron, fotogrametría o tratamiento de imágenes con personas.
- Compromisos de disponibilidad, autonomía, SoH, degradación o ahorro.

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

- Conservar la fuente, versión, fecha y contexto de cada afirmación relevante.
- Separar frontera DC, almacenamiento, conversión, consumo AC y otras cargas o fuentes.
- No sustituir irradiancia por códigos de nubosidad ni SoC por energía disponible.
- No ocultar datos faltantes, incertidumbre, residuos ni supuestos de cálculo.
- No calibrar y evaluar con los mismos datos ni recalibrar referencias sin registro.
- Mantener revisión humana para ecuaciones, contratos, migraciones, seguridad y decisiones con efectos externos.

## Cambios a esta declaración

Toda modificación de propósito o alcance debe registrarse en `odd/tasks/fundacion-documental.md`, conservar la intervención del usuario y revisar solo los artefactos afectados.
