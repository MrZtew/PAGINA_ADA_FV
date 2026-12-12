# ADA FV — Retro Pixel Energy Workstation
## Informe de Fase 0, Dirección de Arte y Propuestas Visuales

> **Estado:** Fase 0 completada y verificada en `proto-frontend`. **Propuesta visual pendiente de selección y aprobación humana.** No se ha implementado código frontend ni se han instalado dependencias.

---

## 1. Resumen de Fase 0 — Limpieza y preparación del repositorio

### 1.1 Inspección previa (observado)
- **Rama inicial y remoto:** la rama local `main` apuntaba a `28fea1b` (`refactor(docs): move source documents out of the root and update stale pointers`), coincidiendo con `origin/main` (`28fea1bc8736865385d4476c0d492e0a057ce96f`).
- **Procedencia del prototipo descartado:** ningún archivo del prototipo frontend anterior estaba confirmado en commits ni publicado en remoto. Todos correspondían a cambios locales no rastreados (más cinco líneas agregadas a `.gitignore`).
- **Seguridad Git:** no se ejecutaron `git reset --hard`, `git clean -fd`, `git push --force` ni operaciones destructivas sobre historial compartido.

### 1.2 Archivos restaurados y eliminados

| Acción | Elementos afectados |
|---|---|
| **Restaurado** | `.gitignore` mediante `git checkout -- .gitignore` (revertidas las 5 líneas del prototipo anterior). |
| **Eliminados (raíz y ODD del prototipo descartado)** | `PRODUCT.md`, `DESIGN.md`, `.impeccable/`, `odd/tasks/frontend-inicial.md`. |
| **Eliminados (exclusivos de `src/frontend/` del prototipo descartado)** | `package.json`, `package-lock.json`, `components.json`, `eslint.config.js`, `index.html`, `tsconfig.json`, `tsconfig.app.json`, `tsconfig.node.json`, `vite.config.ts`, `vitest.config.ts`, `public/`, `src/`, `node_modules/`, `dist/`. |

### 1.3 Elementos conservados intactos
- **Estructura base y documentación:** `AGENTS.md`, `README.md`, `LICENSE`, `context/GUARDRAILS.md`, `context/docs/`, `context/skills/`.
- **Especificaciones ODD vigentes:** `odd/tasks/fundacion-documental.md`, `odd/tasks/nucleo-inicial.md`.
- **Frontend base aprobado:** [src/frontend/README.md](../README.md) (único archivo rastreado en `src/frontend/`).
- **Otros frentes del proyecto:** `src/backend/`, `src/firmware/`, `deploy/`, `scripts/`, `.github/workflows/ci.yml`, `referencias/` (`README.md`, `.gitignore`).

### 1.4 Estado actual de Git y verificación de integridad

| Comprobación | Resultado observado |
|---|---|
| **Rama activa** | `proto-frontend` (creada localmente desde `main` limpio en `28fea1b`). |
| **Integridad del repositorio** (`git fsck --no-dangling`) | Salida limpia, código de salida `0`. |
| **Contenido base de `src/frontend/`** | Únicamente `README.md` más esta carpeta `propuesta/`. |
| **Contenido de `odd/tasks/`** | `fundacion-documental.md`, `nucleo-inicial.md`. |
| **Checks de CI del repositorio** | `.github/workflows/ci.yml` define únicamente un job `backend` (`manage.py check`, `manage.py test`, `pytest` sobre TimescaleDB `2.32.2-pg17`). No existe job de frontend todavía. |

---

## 2. Análisis del frontend local y recursos disponibles

1. **Base de `src/frontend/`:** [src/frontend/README.md](../README.md) establece explícitamente el stack aprobado:
   - **React + TypeScript + Vite** (`DEC-031`), **ECharts** para gráficas científicas, **Three.js / React Three Fiber** con **fallback 2D** para el mapa del campus.
   - **Tailwind CSS + shadcn/ui** (`DEC-037`), manteniendo el código de los componentes dentro del repositorio sobre primitivas Radix y fijando toda dependencia en un lockfile (`DEC-023`).
   - **TanStack Query** figura como candidato no decidido.
   - La etapa de presentación figura como diferida (`OPEN-008`), por lo que este trabajo en `proto-frontend` se trata estrictamente como **prototipo visual aislado** y no constituye aprobación de la UI definitiva ni de la semántica pública de disponibilidad.
2. **Recursos gráficos locales observados:**
   - `referencias/usb-prototipo/` no está presente en el entorno local de trabajo (`referencias/` solo contiene `README.md` y `.gitignore`).
   - En la carpeta local de referencias visuales del usuario se evaluaron las capturas de referencia del prototipo original (`user_interface.png`, `expert_interface.png` e `imagen1.webp`).

---

## 3. Interpretación de las referencias visuales

| Referencia | Principios extraídos para ADA FV | Límites / qué NO copiar |
|---|---|---|
| **Omarchy** (`omarchy.org`) | Identidad tipográfica pixelada construida en bloques escalonados con **bandas cromáticas horizontales discretas** y sombra dura desplazada; texturas sutiles de matrices de píxeles dispersos en bordes/márgenes; botones rectangulares de alto contraste; tipografía monoespaciada limpia; uso disciplinado del espacio negativo. | **NO** copiar su paleta verde neón, **NO** imponer tema oscuro como único modo, **NO** replicar su logotipo ni estructura de landing page. |
| **Prototipo original ADA FV** (`user_interface.png`, `expert_interface.png`) | Prioridad para la **identidad cromática institucional** (azul marino `#082E6D`, azul profundo `#071A38`, amarillo solar `#FFB323`, superficies claras `#F1F3F6`/`#FFFFFF`) y para la **arquitectura funcional** de 4 regiones: barra institucional, explorador de 8 bancos, mapa isométrico pixel art rico del campus de la Universidad del Magdalena y 4 indicadores eléctricos inferiores. | **NO** arrastrar su código ni sus defectos tipográficos, de contraste, de marcos inconexos o pines genéricos. |
| **Isometric NYC** (`isometric.nyc`) | Fidelidad arquitectónica reconocible de un territorio real en pixel art, continuidad de vegetación, agua y caminos, y sensación de mundo vivo explorable con zoom y paneo fluido. | No reutilizar assets externos; el campus debe reflejar la morfología de la Universidad del Magdalena. |
| **Metropolis 1998** | Edificios y vegetación pixel art con sombras direccionales definidas e interfaz perimetral discreta que enmarca el escenario sin aplastarlo. | Mantener foco técnico universitario, no mecánicas de videojuego. |
| **OpenTTD** | Ventanas compactas de estación retro, barras de herramientas precisas (`+`, `-`, centrar, capas), mini-inspectores contextuales junto al elemento seleccionado y manejo claro de mapas amplios. | Evitar densidad excesiva en Modo Usuario; reservar la densidad multi-ventana para Modo Experto. |
| **TIC-80** | Coherencia geométrica integral: iconos construidos sobre cuadrículas de 16×16 / 24×24, esquinas escalonadas, estados mecánicos de presión y homogeneidad entre controles. | No degradar la resolución ni sacrificar legibilidad de unidades científicas. |
| **Terminal.shop (+ tmux / Neovim)** | Lenguaje textual claro en barras de estado, navegación monoespaciada sin ruido visual, estados explícitos (`SOLO LECTURA`, `DATOS SINTÉTICOS`, `MUESTREO: 5s`). | No convertir la aplicación en una consola monocromática ni fingir comandos remotos inexistentes. |

---

## 4. Crítica visual de las implementaciones anteriores

### 4.1 Crítica de `user_interface.png` (Referencia original — Modo Usuario)
- **Aciertos a conservar:** el mapa isométrico pixel art del campus (laguna, pista atlética, canchas, bloques académicos, vegetación tropical y sombras) aporta identidad territorial inmediata; la paleta institucional azul/amarillo sobre fondo claro distingue claramente a la Universidad del Magdalena frente a dashboards SaaS genéricos; la estructura de cuatro regiones es clara.
- **Deficiencias observadas a corregir:**
  1. **Tipografía bitmap ilegible en textos pequeños:** el uso de una fuente pixelada ultra-ancha en mayúsculas para etiquetas secundarias (`POTENCIA DE SALIDA DEL INVERSOR`, `KILOVATIOS (KW)`, `ESTADISTICAS`, `CONFIGURACION`) genera apelmazamiento, truncamiento sistemático de ubicaciones (`Edificio Administrativ...`, `Laboratorios C...`, `Cafeteria Cent...`) y fatiga visual.
  2. **Fallos de contraste WCAG AA:** los rótulos amarillo `#FFB323` sobre blanco (`POTENCIA GENERADA - PANELES`) y verde claro `#78AD24` sobre blanco (`PORCENTAJE DE BATERÍA`) quedan por debajo del umbral AA (4.5:1) para texto pequeño.
  3. **Incoherencia de marcos e instrumentos:** las 4 tarjetas inferiores usan 4 bordes de colores distintos (azul marino, verde lima, amarillo, carmesí) sin una anatomía de ventana retro compartida; se perciben como cajas HTML planas separadas del resto de la interfaz.
  4. **Marcadores genéricos e incompletos:** utiliza pines tipo gota genéricos y solo muestra 4 bancos sobre el mapa (omitiendo los bancos 5–8 sin telemetría), usando además color rojo de alerta para bancos que están `EN VIVO`.
  5. **Gobernanza y semántica:** expone el botón `CONFIGURACIÓN` en la barra pública sin control por rol (`DEC-033`), muestra un `EN LINEA` global sin proporción (`4/8`) ni marca de procedencia `DATOS SINTÉTICOS`, y carece de selector de Modo Usuario / Experto.

### 4.2 Crítica de `expert_interface.png` (Referencia original — Modo Experto)
- **Deficiencias observadas:** los caracteres acentuados (`BATERÍA`, `ENERGÍA`) caen a una tipografía de respaldo distinta generando saltos visuales; el tooltip de las `15:00` se recorta contra el eje inferior; el contraste en insignias verde-sobre-verde-claro es bajo; y, como ya documenta [02-inventario-evidencia.md](../../context/docs/02-inventario-evidencia.md), las cifras de ejemplo contienen inconsistencias aritméticas (`120.4 V × 19.4 A × 0.98 ≈ 2.29 kW ≠ 2.34 kW`) y afirmaciones no validadas (`100% SOLAR`, `Rendimiento: 98.2%`).

### 4.3 Crítica de los prototipos locales descartados en Fase 0
- **Primer prototipo descartado («Folio Cartográfico Solar»):** adoptó una estética editorial/SaaS blanca sin gramática pixel art, sin carácter de estación retro y sustituyó el mapa del campus por una cuadrícula vacía.
- **Segundo prototipo descartado (adaptación oscura tipo Omarchy):** trasladó la interfaz a tema oscuro nocturno, eliminó la barra inferior de indicadores eléctricos, perdió la identidad institucional clara de ADA FV y siguió dependiendo de un mapa vacío de puntos.

---

## 5. Skills consultadas y estado de herramientas

| Skill / Recurso | Estado | Uso en esta fase |
|---|---|---|
| `impeccable` | **Cargada y aplicada** | Evaluación crítica de composición, jerarquía, contraste, microinteracciones y prevención de estética SaaS genérica. |
| `codebase-design` (`context/skills/codebase-design/SKILL.md`) | **Cargada y aplicada** | Organización modular del diseño, separación de responsabilidades y respeto por las fronteras de la arquitectura. |
| `frontend-design`, `React`, `TypeScript`, `Tailwind CSS`, `Web Design Guidelines`, `Playwright`, `Three.js`, `React Three Fiber` | **No instaladas en esta sesión** | Reportado explícitamente conforme a `AGENTS.md` §8 y §17; no se instalaron skills automáticamente. |

---

## 6. Tres propuestas artísticas (con maquetas visuales)

Las tres propuestas comparten la identidad cromática institucional de ADA FV y respetan todos los límites científicos del repositorio, pero proponen **arquitecturas espaciales y lenguajes de interfaz genuinamente distintos** (no simples variaciones de color).

> **Nota sobre las maquetas:** las imágenes siguientes son maquetas conceptuales generadas para evaluar dirección artística, composición y personalidad visual antes de escribir código. En la implementación real se corregirán detalles finos de la generación (por ejemplo, el corchete aislado en `4/8 EN VIVO]` de la maqueta B y el refuerzo de contraste WCAG AA en etiquetas verdes y amarillas sobre blanco).

---

### Concepto A — Omarchy Pixel Workstation

![Concepto A — Omarchy Pixel Workstation](maquetas/concepto-a-omarchy-workstation.jpg)

- **Dirección:** traslada el lenguaje gráfico de Omarchy (wordmark escalonado con bandas cromáticas discretas, píxeles dispersos periféricos, sombras duras desplazadas y rigor tipográfico monoespaciado) a una estación luminosa institucional de ADA FV.
- **Composición:** estructura clásica de 4 regiones + barra inferior estilo tmux: barra de sistema superior (`#082E6D`, 60 px), explorador lateral fijo y colapsable (`264 px`), ventana de sistema retro en el centro (`CAMPUS_UNIMAG :: MAPA ISOMÉTRICO`) con el mapa ocupando el foco principal, fila inferior de 4 módulos instrumentales unificados y barra de estado (`28 px`, `#071A38`).
- **Paleta:** superficies `#F1F3F6` / `#FFFFFF`, estructura `#082E6D` / `#071A38`, acentos `#FFB323` / `#FFDA75`, bandas cromáticas de 4 niveles en el wordmark `ADA FV` (`#FFFFFF`, `#FFDA75`, `#FFB323`, `#368AC7`) y franja superior semántica de 4 px en cada instrumento (eliminando los bordes arcoíris).
- **Tipografía:** `Pixelify Sans` para identidad `ADA FV`, títulos de ventana, códigos de banco y cifras principales; `IBM Plex Mono` para navegación, unidades, buscador, etiquetas y barra de estado.
- **Tratamiento del mapa:** enmarcado como ventana gráfica de SO retro con barra de título propia, controles `[-]` `[+]` `[1:1]`, leyenda compacta interna, marcadores pixelados de módulo fotovoltaico y tarjeta flotante compacta junto al banco seleccionado (`B1 · 78% SoC · EN VIVO`), además de marcadores `[?]` para bancos sin telemetría.
- **Iconografía:** iconos construidos en cuadrícula 16×16 / 24×24 con trazos ortogonales nítidos (panel solar, batería segmentada, rayo de inversor, flujo bidireccional, candado de solo lectura).
- **Componentes clave:** `SystemHeader` con wordmark en bandas, `PixelPattern` periférico en cabecera/márgenes, `BankExplorer` con filas monoespaciadas y minibarras SoC de 8 segmentos, `PixelWindow`, `DigitalMetric`, `TerminalStatusBar`.
- **Microinteracciones:** presión mecánica vertical (`translate(2px, 2px)` eliminando la sombra dura) en `steps(2)`, cursor de selección en terminal, parpadeo discreto en el punto de enlace vivo respetando `prefers-reduced-motion` y revelado escalonado de la etiqueta del banco.
- **Nivel de dificultad:** **Medio** (CSS/SVG puro + componentes propios sobre Radix/shadcn/ui; altamente mantenible).
- **Ventajas:** máxima identidad propia y memorable desde el primer segundo; equilibra estética retro contemporánea con limpieza editorial; escala de manera natural tanto a Modo Usuario como a Modo Experto.
- **Limitaciones:** el marco de ventana y la fila inferior fija restan algo de superficie neta al campus frente al Concepto B en portátiles de 1366×768 si no se compactan bien las alturas.

---

### Concepto B — Retro Isometric Explorer

![Concepto B — Retro Isometric Explorer](maquetas/concepto-b-retro-isometric-explorer.jpg)

- **Dirección:** estación inspirada en **Isometric NYC, Metropolis 1998, SimCity 2000, OpenTTD y TIC-80**, donde el campus universitario pixel art es el protagonista absoluto (~72–75 % del viewport) y los controles flotan o se acoplan alrededor del mundo como paneles compactos de simulador.
- **Composición:** barra superior delgada (`48 px`, `#082E6D` con línea inferior `#FFB323`), lienzo del campus de borde a borde debajo de la cabecera, cajón lateral flotante colapsable `BANCOS [8]` (`224 px`) sobre el margen izquierdo, controles flotantes `+` / `-` / `CENTRAR` / `CAPAS` + brújula pixel en la esquina superior derecha, mini-inspector contextual anclado al banco seleccionado (`BANCO 1 · EDIF. ADMIN · 78% SoC · SOLO LECTURA`) y dock instrumental compacto centrado en el borde inferior.
- **Paleta:** protagonismo de los tonos naturales soleados del campus enmarcado por ventanas blancas `#FFFFFF` de alto contraste con cabeceras `#082E6D`, bordes de 2 px `#071A38` y sombras desplazadas duras que despegan los paneles flotantes sobre la vegetación.
- **Tipografía:** `Pixelify Sans` compacta para identificadores de ventana, códigos `B1`–`B8` y cifras de instrumentos; `IBM Plex Mono` para metadatos, estado y buscador.
- **Tratamiento del mapa:** inmersivo y continuo, mostrando los **8 bancos simultáneamente** con distinción inequívoca: `B1` resaltado en amarillo solar con marco escalonado e inspector contextual adjunto, `B2`–`B4` en módulos azul/verde con telemetría activa y `B5 ?`–`B8 ?` en gris técnico `#C2CAD6` sin connotación de alarma.
- **Iconografía:** estilo OpenTTD / TIC-80 (16×16 y 24×24), minibaterías de 5 segmentos inline en la lista de bancos, iconos de capas, centrado y brújula cardinal pixelada.
- **Componentes clave:** `FullBleedMapViewport`, `FloatingBankDrawer` colapsable, `FloatingMapControls`, `BankMarker` + `BankInspector` anclado al mapa, `CompactInstrumentDock`.
- **Microinteracciones:** encuadre suave al seleccionar un banco desde el explorador, realce escalonado del marcador al pasar el cursor (`hover`), colapso mecánico del cajón lateral para vista panorámica completa y despliegue rápido del inspector junto al edificio.
- **Nivel de dificultad:** **Medio-Alto** (gestión cuidadosa de colisiones entre paneles flotantes, etiquetas del mapa y breakpoints de tablet/móvil).
- **Ventajas:** experiencia espacial excepcional para estudiantes, docentes y visitantes; demuestra de inmediato que el mapa es el corazón de Aulas Sostenibles; el inspector junto al marcador elimina saltos visuales largos.
- **Limitaciones:** en pantallas pequeñas (móvil/tablet) los paneles flotantes deben pasar a cajones/paneles apilados; en Modo Experto los overlays sobre el mapa estorban cuando se requieren gráficas densas.

---

### Concepto C — Scientific Pixel Terminal

![Concepto C — Scientific Pixel Terminal](maquetas/concepto-c-scientific-pixel-terminal.jpg)

- **Dirección:** estación de trabajo científica retro con gestor de ventanas en mosaico inspirada en **Terminal.shop, Neovim, tmux e instrumentos digitales de laboratorio**, diseñada específicamente para análisis profundo sin sacrificar la precisión de las curvas.
- **Composición:** barra superior institucional (`ADA FV · ESTACIÓN TÉCNICA`), escritorio en mosaico de 3 columnas sobre fondo `#F1F3F6` con texturas pixel periféricas: columna izquierda `[01] EXPLORADOR_FV` (árbol de bancos con códigos `OK` / `SIN_DATOS` + selector de variables `Pgen`, `Pac`, `Pbat`, `G`, `Tmod`), columna central con tira de 4 KPIs técnicos (con sublecturas `V`, `A`, `Hz`) sobre la ventana principal `[02] TELEMETÍA ELÉCTRICA · 24H` (`[1H] [24H] [7D] [30D]`), y columna derecha apilada con `[03] CONTEXTO_CAMPUS :: B1` (minimapa isométrico) y `[04] INDICADORES_ANALÍTICOS` (`PR`, `FCSD`, `FCA`, `IAPF`, `IDGFV` marcados `[CANDIDATOS · NO VALIDADOS]`), cerrada por una barra inferior estilo Neovim/tmux.
- **Paleta:** mismo sistema institucional claro (`#F1F3F6` / `#FFFFFF` / `#082E6D` / `#071A38` / `#FFB323`), con trazos científicos bien separados en gráficas: amarillo solar (`Pgen`), azul institucional (`Pac`) y verde operacional (`Pbat`).
- **Tipografía:** predominio de `IBM Plex Mono` con figuras tabulares (`tabular-nums`) para ejes, tablas, lecturas eléctricas y selectores; `Pixelify Sans` reservada para encabezados de ventana, identidad y cifras KPI principales.
- **Tratamiento del mapa:** rol contextual y de localización rápida mediante minimapa isométrico en `[03] CONTEXTO_CAMPUS`, enlazado bidireccionalmente con la vista completa de Mapa General.
- **Iconografía:** mínima, técnica y ortogonal (casillas de verificación pixeladas, indicadores de estado, iconos de ventana y calidad de dato).
- **Componentes clave:** `TilingWorkspace`, `PixelWindow` numeradas (`[01]`–`[04]`), `VariableFilterList`, `TelemetryChart` (ECharts anti-aliased sobre marco pixel), `CampusMinimap`, `CandidateIndicatorsTable`, `TerminalStatusBar`.
- **Microinteracciones:** conmutación instantánea de ventanas temporales (`1H/24H/7D/30D`), crosshair vertical preciso con tooltip rectangular de borde 2 px sin desbordarse, enfoque por teclado entre paneles tipo gestor de ventanas.
- **Nivel de dificultad:** **Medio-Alto** (orquestación de ECharts responsive sin `useEffect`, accesibilidad de tablas/gráficas y disciplina de densidad).
- **Ventajas:** máxima rigurosidad científica y escalabilidad para analítica, comparativas, diagnósticos e informes; separa limpiamente la estética pixel del contenedor respecto a la precisión vectorial de las curvas; mantiene transparencia total sobre indicadores candidatos no validados.
- **Limitaciones:** demasiado denso como vista principal para visitantes o estudiantes; relega el mapa a un rol secundario si se usara fuera de Modo Experto.

---

## 7. Recomendación argumentada

Se recomienda adoptar una **arquitectura visual unificada con dos modos coherentes sobre un único sistema de diseño**:

1. **Modo Usuario = Fusión A + B («Omarchy Pixel Workstation» + «Retro Isometric Explorer»):**
   - Toma del **Concepto A** la identidad tipográfica `ADA FV` con bandas cromáticas discretas estilo Omarchy, las texturas de píxeles dispersos en márgenes periféricos, los controles rectangulares con sombra dura, la jerarquía limpia de la barra superior y la barra de estado inferior tipo tmux.
   - Toma del **Concepto B** el máximo protagonismo del mapa isométrico pixel art del campus, los 8 marcadores de techo con estados diferenciados (incluyendo `SIN DATOS` sin rojo de alarma), el panel lateral colapsable de bancos y el mini-inspector contextual al lado del banco seleccionado, manteniendo los 4 instrumentos eléctricos digitales compactos en la franja inferior.
2. **Modo Experto = Fusión A + C («Omarchy Pixel Workstation» + «Scientific Pixel Terminal»):**
   - Conserva exactamente la misma barra de sistema, paleta, tipografía, ventanas `PixelWindow`, bordes, sombras duras y barra de estado del **Concepto A** para que el cambio entre Modo Usuario y Modo Experto se sienta como abrir herramientas avanzadas dentro del mismo sistema operativo.
   - Incorpora del **Concepto C** el escritorio modular técnico en mosaico, la selección de variables, las gráficas científicas en ECharts con curvas nítidas sin pixelar, el minimapa contextual del campus y los contenedores preparados para indicadores candidatos (`PR`, `FCSD`, `FCA`, `IAPF`, `IDGFV`) claramente rotulados como no validados.

---

## 8. Paleta cromática y tipografía propuestas

### 8.1 Sistema de tokens cromáticos (tema claro institucional como base)

| Token | Valor HEX | Uso principal | Nota de accesibilidad y dominio |
|---|---|---|---|
| `--ada-blue-primary` | `#082E6D` | Barra superior, cabeceras de ventana, selección activa, serie `Pac` | Contraste > 11:1 con `#FFFFFF` (AAA). |
| `--ada-blue-deep` | `#071A38` | Bordes 2 px, sombras duras desplazadas, barra de estado tmux | Contraste > 15:1 con `#FFFFFF` (AAA). |
| `--ada-solar-yellow` | `#FFB323` | Botón activo, resaltado de banco seleccionado, serie `Pgen`, acento de identidad | Usar con texto `#142342` (contraste > 9:1) o sobre `#082E6D`; **no** usar como texto pequeño sobre blanco. |
| `--ada-solar-light` | `#FFDA75` | Banda intermedia del wordmark, foco secundario, fondos de aviso cálido | Siempre emparejado con `#142342` / `#071A38`. |
| `--ada-solar-ink` | `#8F5B00` | Texto/etiqueta ámbar sobre superficie `#FFFFFF` | Refinamiento AA (contraste > 5.2:1 sobre blanco). |
| `--ada-canvas` | `#F1F3F6` | Fondo del espacio de trabajo y bandeja periférica | Permite texturas de píxeles dispersos sutiles en bordes. |
| `--ada-surface` | `#FFFFFF` | Ventanas retro, explorador, instrumentos digitales, gráficas | Contraste base para lectura científica sostenida. |
| `--ada-slate-muted` | `#59677D` / `#8795AA` | `#59677D` para texto secundario AA (> 5.6:1); `#8795AA` para divisores/cuadrículas | Separa texto legible de líneas decorativas/ejes. |
| `--ada-ink` | `#142342` | Títulos, cifras principales, cuerpo de texto | Contraste > 14:1 sobre `#FFFFFF`. |
| `--ada-op-green` | `#78AD24` | Segmentos de barra SoC, indicadores gráficos, serie `Pbat` | En texto pequeño sobre blanco usar `--ada-op-green-ink: #466B10` (> 5.8:1 AA). |
| `--ada-telemetry-blue` | `#368AC7` | Banda cromática, flujo de batería, enlaces/telemetría secundaria | En texto pequeño sobre blanco usar `--ada-telemetry-ink: #1D6196` (> 6.1:1 AA). |
| `--ada-alert-red` | `#BE3449` | Únicamente alertas validadas o errores reales (> 5.2:1 sobre blanco) | **Prohibido** para marcar bancos normales `EN VIVO`. |
| `--ada-no-data` | `#C2CAD6` | Rellenos/bordes de estado `SIN DATOS` o `DESCONOCIDO` | Siempre acompañado de etiqueta textual e icono (`--` / `[?]`). |

- **Tema oscuro secundario (no implementado por defecto):** puede documentarse como variante futura opcional invirtiendo `--ada-canvas` a `#071A38`, `--ada-surface` a `#0E2448` y manteniendo `#FFB323` y `#368AC7`, sin implementarse automáticamente en esta entrega.
- **Regla científica no negociable:** los colores nunca definen umbrales inventados de batería ni equivalen a «energía disponible» (`SoC ≠ energía disponible`). Todo estado se comunica con **color + icono + texto explícito**.

### 8.2 Tipografía (máximo dos familias principales)

| Rol | Familia propuesta | Licencia | Empaquetado | Uso exacto |
|---|---|---|---|---|
| **Display / Pixel** | **Pixelify Sans** (pesos 500, 600, 700) | SIL OFL 1.1 | Auto-hospedada (`@fontsource/pixelify-sans`, lockfile fijado) | Identidad `ADA FV` (en composición gráfica de bandas), títulos de ventana (`PixelWindow`), identificadores `BANCO 1`–`8`, cifras destacadas de instrumentos digitales y botones principales. Nunca por debajo de `14 px`. |
| **Técnica / Monoespaciada** | **IBM Plex Mono** (pesos 400, 500, 600) | SIL OFL 1.1 | Auto-hospedada (`@fontsource/ibm-plex-mono`, lockfile fijado) | Ubicaciones, buscador, unidades (`kW`, `V`, `A`, `Hz`), badges de estado, tablas, ejes y tooltips de ECharts, barra de estado tmux y mensajes de accesibilidad. Con `font-variant-numeric: tabular-nums`. |

- **Justificación frente a alternativas (`Press Start 2P`, `Silkscreen`, `VT323`):** `Pixelify Sans` ofrece soporte completo para diacríticos españoles (`Á É Í Ó Ú Ñ`), proporciones verticales legibles sin truncar nombres de edificios y varios pesos tipográficos, resolviendo directamente los problemas observados en `user_interface.png` y `expert_interface.png`. Como alternativa secundaria estrictamente más compacta podría evaluarse `Silkscreen` + `JetBrains Mono`, pero `Pixelify Sans` + `IBM Plex Mono` logra mejor equilibrio entre calidez retro y claridad científica.

---

## 9. Composición propuesta y comportamiento responsive

1. **Escritorio (1920×1080) y portátil (1366×768):**
   - **Región 1 — `SystemHeader` (52–56 px):** wordmark escalonado `ADA FV` con bandas cromáticas discretas + `AULAS SOSTENIBLES` + pill `[4/8 EN VIVO]` + marca visible `[DATOS SINTÉTICOS]` + controles mecánicos `MAPA GENERAL`, `ESTADÍSTICAS` y selector de modo (`MODO: USUARIO` / `MODO: EXPERTO`). El acceso a `CONFIGURACIÓN` solo aparece cuando el rol activo corresponde a un perfil autorizado (`DEC-033`), nunca en la vista pública.
   - **Región 2 — `BankExplorer` (248–264 px, colapsable):** buscador monoespaciado, lista compacta de 8 bancos con código, ubicación legible sin cortes abruptos, estado de comunicación (`EN VIVO`, `DESACTUALIZADO`, `SIN DATOS`), minibar SoC (cuando hay dato válido) y selección sincronizada con el mapa.
   - **Región 3 — `MapViewport` en `PixelWindow` (protagonista ~65–72 % del área útil):** barra de título retro, controles de zoom/centrado/restablecer vista, leyenda compacta, marcadores pixelados de los 8 bancos y tarjeta `BankInspector` contextual junto al banco seleccionado (sin tapar la zona central).
   - **Región 4 — Franja de 4 `DigitalMetric`:** `Salida inversor (kW)`, `Batería (SoC %)` con barra segmentada de 10 bloques, `Generación PV (kW)` y `Potencia batería (kW)` con dirección (`ENTRADA` / `SALIDA` / `SIN FLUJO` / `SIN DATOS`).
   - **Región 5 — `TerminalStatusBar` (28 px):** vista activa, banco seleccionado, procedencia (`DATOS SINTÉTICOS`), `SOLO LECTURA`, timestamp de última lectura (`observed_at`) y atajo de ayuda contextual.
2. **Tablet (768–1024 px):** explorador lateral colapsado por defecto en cajón deslizable (`drawer`) con botón dedicado en la barra; cuadrícula 2×2 para los 4 instrumentos digitales; mapa conserva al menos 55 % de altura visible.
3. **Móvil (< 768 px):** barra compacta con menú de navegación, selector rápido de banco + lista accesible en pestaña dedicada como alternativa completa al mapa táctil, visor del campus con controles grandes táctiles (mín. 44×44 px), tarjetas instrumentales apiladas 2×2 y barra de estado condensada sin scroll horizontal.

---

## 10. Tratamiento del mapa del campus de la Universidad del Magdalena

1. **Desacoplamiento por interfaz (`CampusMapRenderer`):** el contenedor `MapViewport` expondrá una interfaz neutra (`banks`, `selectedBankId`, `viewport`, `onSelectBank`) completamente desacoplada del motor de renderizado. Así, el mapa provisional del prototipo podrá sustituirse después por el escenario 3D/2.5D definitivo sin tocar el resto de la aplicación.
2. **Estrategia provisional honesta en `proto-frontend`:**
   - **Prohibido:** construir edificios artificiales con cientos de `<div>` o cubos genéricos, o volver a una cuadrícula vacía.
   - **Opción recomendada (sujeta a confirmación del usuario):** utilizar una capa base 2D isométrica de referencia extraída/limpiada del mapa pixel art de la referencia original (con renderizado `image-rendering: pixelated` / `nearest-neighbor`, paneo y zoom nítidos, y capa vectorial/pixel interactiva independiente para los 8 marcadores, retícula de selección e inspector contextual), rotulando explícitamente en la leyenda/estado que **las coordenadas de los 8 bancos son posicionales sintéticas de prototipo** hasta validar la georreferenciación real.
   - **Alternativa si no se desea reutilizar el fondo de la referencia original:** renderizar un mapa 2D isométrico en `<canvas>`/SVG pixel art provisional con las zonas principales del campus claramente marcado como `[MAQUETA SINTÉTICA PROVISIONAL]`.
3. **Preparación para el horizonte definitivo (`DEC-031`):**
   - Arquitectura lista para montar una escena **Three.js / React Three Fiber** con cámara ortográfica isométrica/dimétrica, texturas pixel art con `THREE.NearestFilter`, sombras definidas y activos exportados desde **Blender (GLB/glTF)** optimizados.
   - Detección automática de soporte WebGL con **fallback 2D funcional garantizado** y alternativa textual/por teclado en `BankExplorer` para accesibilidad total.

---

## 11. Propuesta de sistema de diseño

### 11.1 Gramática gráfica pixel reutilizable
- **Esquinas escalonadas (`pixel-chamfer`):** recortes discretos de 2–4 px mediante `clip-path` / bordes compuestos SVG reutilizables en ventanas, badges y botones (sin `rounded-2xl` genéricos).
- **Sombras duras sin desenfoque:** `--shadow-pixel-sm: 2px 2px 0 #071A38`, `--shadow-pixel-md: 4px 4px 0 #071A38`, nunca `blur`.
- **Texturas periféricas (`PixelPattern`):** patrones discretos de cuadrados 4×4 px en tonos azul/amarillo/gris en esquinas de cabecera, márgenes del lienzo y estados vacíos; prohibidos detrás de datos o gráficas.
- **Movimiento (`steps()`):** transiciones breves (`120–180 ms`) con `steps(2)`/`steps(3)` para pulsaciones mecánicas y cambios de estado; desactivación automática bajo `@media (prefers-reduced-motion: reduce)`.
- **Adaptación de `shadcn/ui`:** primitivas Radix (`Button`, `Input`, `ScrollArea`, `Tooltip`, `Tabs`, `Dialog`/`Sheet`) copiadas en `src/frontend/src/components/ui/` y re-estilizadas desde cero con los tokens de ADA FV (0 px de blur, bordes 2 px `#071A38`, foco visible de alto contraste `2px solid #FFB323` con offset).

### 11.2 Inventario de componentes y estructura objetivo (`src/frontend/src/`)

| Capa | Componentes | Responsabilidad |
|---|---|---|
| **Primitivas UI pixel (`components/pixel/`)** | `PixelWindow`, `PixelButton`, `PixelIcon`, `PixelBadge`, `PixelTooltip`, `PixelPattern`, `PixelTypography`, `SegmentedBattery`, `DataQualityIndicator`, `EmptyState` | Gramática visual común reutilizable en todas las vistas, accesible por teclado y lectores de pantalla. |
| **Shell de aplicación (`components/layout/`)** | `SystemHeader`, `TerminalStatusBar` | Identidad `ADA FV` con bandas, navegación por vista/modo, estado agregado de telemetría y metadatos de solo lectura. |
| **Exploración y mapa (`features/campus/`)** | `BankExplorer`, `BankListItem`, `MapViewport`, `BankMarker`, `BankInspector` | Búsqueda, filtrado, selección sincronizada de los 8 bancos, visor con zoom/paneo y fallback 2D/accesible. |
| **Instrumentación y analítica (`features/telemetry/`)** | `DigitalMetric`, `TelemetryChart` (ECharts), `CandidateIndicatorsPanel` | 4 instrumentos digitales de Modo Usuario y paneles analíticos vectoriales de Modo Experto. |
| **Datos sintéticos aislados (`data/synthetic/`)** | `syntheticBanks.ts`, `syntheticSeries.ts` | Contratos alineados con [03-disponibilidad.md](../../context/docs/contratos/03-disponibilidad.md) y [04-api-lectura.md](../../context/docs/contratos/04-api-lectura.md), con bandera obligatoria `source: "synthetic"`, separación de `communication_status` / `operation_status` / `energy_state` y coherencia aritmética verificada. |

---

## 12. Plan de implementación (pendiente de aprobación)

Una vez aprobada la dirección visual y las dependencias requeridas, la ejecución sobre `proto-frontend` seguirá estrictamente ODD:

1. **Especificación ODD (`odd/tasks/proto-frontend.md`):** registrar los criterios `S#` exactos, superficies autorizadas (`src/frontend/`), ruta de implementación y exclusiones de alcance.
2. **Base técnica y guardrails:** inicializar Vite + React + TypeScript + Tailwind CSS + shadcn/ui + ECharts + Fontsource (`Pixelify Sans` e `IBM Plex Mono`) con lockfile fijado; configurar ESLint prohibiendo `useEffect`, `dangerouslySetInnerHTML`, `innerHTML`, `eval` y tokens en `localStorage` (`GUARDRAILS.md` §3.1) y sin comentarios/docstrings explicativos en el código.
3. **Tokens y primitivas pixel:** implementar el sistema de tokens, wordmark `ADA FV` con bandas cromáticas, iconografía SVG en cuadrícula, `PixelWindow`, `PixelButton`, `SegmentedBattery`, `DataQualityIndicator`, `PixelPattern` y `TerminalStatusBar`.
4. **Modo Usuario (Fusión A + B):** implementar `SystemHeader`, `BankExplorer` colapsable con buscador, `MapViewport` interactivo con los 8 marcadores y `BankInspector` contextual, los 4 `DigitalMetric` y `TerminalStatusBar`, alimentados por datos sintéticos coherentes y explícitamente etiquetados.
5. **Modo Experto extensible (Fusión A + C):** implementar la vista de Estadísticas / Modo Experto con ECharts (curvas de potencia nítidas sin pixelar), selector de variables/ventanas temporales, minimapa contextual del campus y tabla de indicadores candidatos marcados `[NO VALIDADOS]`.
6. **Verificación real en navegador, auditoría y pruebas:** ejecutar el servidor local, inspeccionar visualmente capturas reales en **1920×1080**, **1366×768**, **tablet** y **móvil**, auditar contraste/teclado/foco/`prefers-reduced-motion` con `impeccable`, refinar hallazgos y correr pruebas automatizadas (unitarias, integración y build de producción).

---

## 13. Compatibilidad con las decisiones del repositorio

| Decisión / Documento | Cumplimiento en esta propuesta |
|---|---|
| `DEC-003` (documentación/UI en español) | Interfaz y copias en español profesional; tipografía `Pixelify Sans` + `IBM Plex Mono` con soporte completo de tildes y `Ñ`. |
| `DEC-008` (sin control remoto a campo) | Interfaz estrictamente de **solo lectura**; etiqueta explícita `SOLO LECTURA` en barra de estado e inspector; cero controles de escritura o comandos a bancos. |
| `DEC-010` (muestreo objetivo 5 s) | Reflejado en metadatos de frescura (`observed_at` / referencia `5s`) sin prometer frescura garantizada en tiempo real. |
| `DEC-023` (suministros fijados) | Todas las dependencias y tipografías quedarán auto-hospedadas y fijadas en `package-lock.json` (cero fuentes externas por CDN en runtime). |
| `DEC-028` / `DEC-031` / `DEC-037` | Stack estrictamente alineado: React + TypeScript + Vite + Tailwind CSS + shadcn/ui + ECharts + preparación para Three.js/R3F con fallback 2D. |
| `DEC-033` (roles y permisos) | `CONFIGURACIÓN` no se expone en Modo Usuario público; los roles futuros se reflejan sin inventar autenticación ni guardar tokens en `localStorage`. |
| `OPEN-008` (presentación diferida) | Tratado explícitamente como prototipo visual aislado en `proto-frontend`, con datos sintéticos rotulados y sin aprobar la UI ni la semántica pública final. |
| [03-disponibilidad.md](../../context/docs/contratos/03-disponibilidad.md) y [analisis-fotovoltaico.md](../../context/docs/funcionalidades/analisis-fotovoltaico.md) | Separa comunicación (`EN VIVO` / `DESACTUALIZADO` / `SIN DATOS`) de energía; nunca equipara `SoC` con energía disponible; marca `PR`, `FCSD`, `FCA`, `IAPF`, `IDGFV` como candidatos no validados sin inventar ecuaciones. |
| [GUARDRAILS.md](../../context/GUARDRAILS.md) §3.1 (`SEC-024`–`SEC-030`) | Regla absoluta: **cero `useEffect`** en React, cero comentarios/docstrings en código, cero `dangerouslySetInnerHTML`/`eval`, cero secretos/IPs/MACs en el bundle. |

---

## 14. Riesgos y aprobaciones pendientes antes de implementar

| # | Punto pendiente de aprobación humana (`AGENTS.md` §7 / §21) | Riesgo si no se define antes |
|---|---|---|
| 1 | **Dirección artística seleccionada:** confirmar si se aprueba la recomendación (**A + B** para Modo Usuario y **A + C** para Modo Experto) o si se prefiere uno de los conceptos puros o ajustes específicos. | Evita retrabajo visual y asegura alineación artística antes de escribir código. |
| 2 | **Instalación de dependencias en `src/frontend/`:** autorización para instalar `react`, `react-dom`, `vite`, `typescript`, `tailwindcss`, `@tailwindcss/vite`, primitivas Radix de `shadcn/ui`, `echarts`, `@fontsource/pixelify-sans`, `@fontsource/ibm-plex-mono` y herramientas de prueba (`vitest`, `@testing-library/react`, `eslint`). | `AGENTS.md` §6 y §21 prohíben instalar dependencias nuevas sin autorización explícita. |
| 3 | **Recurso provisional para el mapa del campus en `proto-frontend`:** confirmar si se autoriza usar la imagen isométrica base de la referencia original (recortada al área del campus y marcada como mapa provisional sintético) mientras llega el modelo definitivo Blender/GLB, o si se prefiere un mapa 2D provisional construido desde cero. | Evita reutilizar un activo de referencia sin autorización o caer nuevamente en mapas vacíos. |
| 4 | **Alcance del Modo Experto en esta iteración:** confirmar si en `proto-frontend` se implementan tanto Modo Usuario (A+B) completo como la primera vista funcional de Modo Experto (A+C con ECharts sintético y ranuras `[CANDIDATOS · NO VALIDADOS]`), o primero únicamente Modo Usuario. | Acota con precisión el tamaño del entregable y las especificaciones `S#` de ODD. |
