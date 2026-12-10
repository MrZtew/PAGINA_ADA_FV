# Aulas Sostenibles

> **Estado: documentación base cerrada y esqueleto de construcción creado.** Este directorio todavía no contiene una aplicación ejecutable ni resultados validados. El repositorio local tiene Git inicializado y la estructura definitiva; el remoto es privado de uso institucional (`DEC-030`).

Aulas Sostenibles se plantea como una plataforma IoT. Su objetivo es monitorizar ocho bancos fotovoltaicos *off-grid* de las aulas abiertas de la Universidad del Magdalena. También busca estimar su generación potencial y apoyar el mantenimiento. El dimensionamiento y el análisis económico quedan fuera del objetivo declarado.

## Mapa de arquitectura

**[Consultar la arquitectura segmentada por cuatro capas y cuatro pilares](context/docs/arquitectura/README.md).** Las capas 1 y 2 tienen base común y componentes decididos, pero conservan bloqueos abiertos. Las capas 3 y 4 están en planificación. El mapa distingue evidencia del prototipo, decisiones, porciones construibles y pendientes. No declara implementación objetivo.

## Ruta de lectura

0. [Índice general de la documentación](context/docs/README.md): punto de entrada a todos los documentos y contratos.
1. [Declaración de intenciones](context/docs/00-declaracion-de-intenciones.md): propósito, límites y lenguaje normativo.
2. [Mapa de arquitectura](context/docs/arquitectura/README.md): estado por capacidad y ruta por capas y pilares transversales.
3. [Alcance y estado actual](context/docs/01-alcance-y-estado.md): qué existe, qué no existe y qué pertenece a esta etapa.
4. [Inventario de evidencia](context/docs/02-inventario-evidencia.md): trazabilidad del PDF y procedencia de sus figuras.
5. [Registro de fuentes](context/docs/fuentes/registro-fuentes.md): fuente disponible y evidencia externa pendiente.
6. [Plan de trabajo ODD](odd/tasks/fundacion-documental.md): requisitos verbatim, tareas y decisiones de esta unidad documental.

## Fuentes iniciales

El punto de partida fue [Plan de desarrollo - Aulas Sostenibles.pdf](context/docs/fuentes/Plan%20de%20desarrollo%20-%20Aulas%20Sostenibles.pdf), de 15 páginas. El propio documento se define como una síntesis de propuestas, no como una especificación aprobada ni una validación experimental.

Después se recibió un relevamiento de 25 respuestas y se inspeccionó de forma acotada Firebase Realtime Database. La ruta provisional usa HiveMQ como placeholder. **PostgreSQL y Mosquitto son decisiones aprobadas para el destino, todavía no implementados.** **TimescaleDB fue adoptado por DEC-009**, con edición Community/TSL aceptada (`DEC-027`). El muestreo objetivo es de 5 s por medición (`DEC-010`), con retención y capacidad por definir. La lectura anónima habilitada en Firebase quedó registrada como hallazgo de seguridad pendiente.

## Estructura del repositorio

```
ADA_FV/
├── AGENTS.md              # entrada para agentes
├── README.md · LICENSE
├── context/               # lo que leen agentes y humanos
│   ├── GUARDRAILS.md
│   ├── docs/              # arquitectura, contratos, decisiones, seguridad, migración
│   └── skills/            # skills adoptadas y propias
├── src/                   # construcción
│   ├── backend/           # Django: config/ y apps/ (una por módulo M-01…M-09)
│   ├── frontend/          # React + TypeScript + Vite
│   └── firmware/          # ESP32, track aparte
├── deploy/                # Docker, compose, entorno
├── odd/tasks/             # planificación ODD
├── scripts/               # utilidades
├── .github/               # CI, CODEOWNERS, plantillas
└── referencias/           # material externo no confiable: NO se sube
```

Cada carpeta con lugar reservado tiene un `README.md` que dice qué va adentro y qué no. Las apps de Django se crean cuando arranca su tarea, nunca vacías por adelantado.

## Trabajo con agentes

- [`AGENTS.md`](AGENTS.md): orden de autoridad, ruta de lectura, valores seguros y reglas de evidencia.
- [`context/GUARDRAILS.md`](context/GUARDRAILS.md): controles exigibles, punto de aplicación y estado real. La mayoría **no está habilitada** todavía.
- [`context/skills/README.md`](context/skills/README.md): catálogo delimitado de experiencia bajo demanda. Las skills no conceden permisos.
- [Hoja de ruta de invocación de agentes](context/docs/04-hoja-de-ruta-agentes.md): coordinación de 2 desarrolladores y múltiples modelos antes y después de subir al repositorio (`DEC-017`, `DEC-030`).

`AGENTS.md` no es una frontera de seguridad: los límites efectivos viven en el sandbox, credenciales, red, broker, base de datos, reglas del repositorio, CI y aprobación humana.

## Regla principal

Ninguna ecuación, frecuencia, arquitectura, métrica, interfaz o herramienta mencionada en el PDF se considera aprobada por estar documentada aquí. Los artefactos deberán distinguir siempre entre **observado**, **propuesto**, **pendiente de evidencia** y **aprobado por el equipo**.

## Próximos artefactos de esta etapa

- [Relevamiento inicial](context/docs/03-relevamiento-inicial.md), [registro de decisiones](context/docs/decisiones/registro-decisiones.md) y [preguntas abiertas](context/docs/preguntas-abiertas.md).
- [Plan semanal](context/docs/04-plan-semana.md) y análisis de [Firebase actual](context/docs/investigacion/firebase-actual.md) y [adquisición/transmisión](context/docs/investigacion/adquisicion-y-transmision.md).
- Contratos de telemetría, MQTT, API y disponibilidad.
- Fundamentos funcionales, arquitectura escalable, `AGENTS.md`, guardrails y skills para futuros agentes.

El backend tiene esqueleto Django (`src/backend/`) con dependencias fijadas en `src/backend/requirements.txt`; todavía no hay un entorno instalado ni una aplicación ejecutable.
