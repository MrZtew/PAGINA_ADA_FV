---
tags: [proyecto-de-grado, fotovoltaica, iot, arquitectura, desarrollo]
estado: propuesta
fecha: 2026-12-05
---
# Aulas Sostenibles — Plan de desarrollo

> [!abstract] Objetivo
> Plataforma IoT para monitorizar ocho bancos fotovoltaicos **off-grid** de las aulas abiertas de la Universidad del Magdalena, estimar su generación potencial mediante modelos físicos y datos meteorológicos, evaluar su aprovechamiento y proporcionar información técnica para mantenimiento y futuros proyectos. Se busca un «semi-PVsyst» operacional, no un software de dimensionamiento ni de análisis económico.

## 1. Ideas y propuestas de implementación

### 1.1. Experiencia web

![](assets/mapa-actual.png)
*Figura 1. Prototipo actual del mapa del campus, aportado por el equipo.*

| Idea | Propuesta |
|---|---|
| Modo Usuario | Mapa público de los ocho bancos, ubicación, disponibilidad energética y última actualización. Solo lectura. El indicador de energía disponible queda pendiente de definir; no asumir que equivale al SoC. |
| Modo Experto | Mapa, telemetría, analítica, diagnóstico, biblioteca técnica, configuración, informes y comparación entre bancos. Autenticación y permisos en Django, no solo en React. |
| Personalización | Catálogo de gráficas por banco y periodo, con selección, orden y preferencias persistentes. No admitir ecuaciones arbitrarias inicialmente. |
| Mapa 2.5D/3D | Modelo isométrico pixel art construido a partir de referencias de dron, con marcadores interactivos vinculados al ID de cada banco. Mantener una vista 2D alternativa para móviles o equipos modestos. |
| Biblioteca de equipos | Registrar una ficha por fabricante, modelo y revisión; reutilizarla en múltiples bancos. Separar ficha técnica de instalación física, con versiones e historial. Permitir clonar configuración de un banco. |
| Importación de datasheets | PDF en español o inglés, extracción de tablas y parámetros, selección de modelo/columna STC o NOCT, revisión manual obligatoria. Campos ausentes quedan vacíos. OCR solo si es necesario. |
| Informes | Por banco o consolidados; incluir periodo, unidades, calidad de datos, origen de estimaciones, versión de configuración y gráficas seleccionadas. PDF y exportación CSV opcional. |

![](assets/dashboard-actual.png)
*Figura 2. Dashboard de telemetría existente. Mantener identidad institucional; mejorar legibilidad de los datos científicos.*

### 1.2. Motor físico y analítica

| Idea | Propuesta |
|---|---|
| Generación real vs. esperada | Open-Meteo/GOES-19 + pvlib; curva potencial DC a partir de irradiancia, temperatura, geometría y parámetros del generador. Comparar con telemetría sincronizada. Mostrar incertidumbre y distinguir estimaciones provisionales. |
| Evolución del modelo | M1: PVWatts + NOCT. M2: transposición, viento, temperatura y pérdidas ópticas. M3: calibración robusta con históricos válidos. Conservar referencia nominal y calibrada por separado. |
| Condiciones del cielo | Usar irradiancia como variable principal; código meteorológico, nubosidad, elevación solar e índice de cielo despejado como contexto, no como sustitutos de la irradiancia. |
| Producción específica y PR | Normalizar energía por potencia instalada e irradiación. Diferenciar PR del arreglo DC y PR operacional del banco. |
| Producción normalizada | Calcular Yr, Ya, Yf, Lu, Lc y Ls; separar pérdidas modeladas, limitaciones operativas, residuos no explicados y cambio de energía almacenada. No afirmar equivalencia exacta con PVsyst sin armonizar fronteras. |
| Energía desaprovechada | Comparar potencial y generación real. Atribuir a EUnused estimada únicamente intervalos compatibles con restricciones de batería, demanda o controlador, usando estados MPPT/BMS. |
| IAPF | Índice propio de aprovechamiento del potencial FV: energía real / potencial estimado. Puede superar 100% por incertidumbre del modelo; no recortar silenciosamente. |
| FCSD / FCA | Fracción del consumo AC suministrado directamente por FV y por almacenamiento. Reemplazan SF como indicadores centrales: todo el suministro tiene origen solar. |
| Desempeño del generador | IDGFV a partir de intervalos sin limitación conocida. Establecer referencia tras 30 días válidos y seguir tendencia. No equivale a degradación física. |
| Degradación | Curva de garantía de potencia según fecha de instalación y fabricante; pérdida de desempeño observada a largo plazo con RdTools cuando haya datos suficientes. |
| Batería | SoC, energía de carga/descarga, ciclos equivalentes, tiempo en límites, autonomía estimada y SoH solo si hay datos fiables de capacidad/BMS. |
| Inversor y MPPT | Potencia, eficiencia si se conoce entrada y salida, utilización de capacidad, saturaciones y alarmas. Curva I-V simulada y punto real como función avanzada. |
| Diagnóstico | Reglas físicas, comparación entre bancos y desviaciones persistentes. Alertas orientativas, no diagnósticos definitivos. Registrar limpiezas y sustituciones. |

### 1.3. Visualizaciones y periodos

![](assets/produccion-normalizada-pvsyst.png)
*Figura 3. Referencia de PVsyst aportada por el equipo. Para off-grid añadir energía no utilizada y balance de almacenamiento.*

![](assets/distribucion-potencia-pvsyst.png)
*Figura 4. Histograma energético de potencia DC de PVsyst. Replicar también para salida AC del inversor y comparar con potencial DC.*

| Visualización | Diario | Semanal | Mensual | Anual |
|---|:---:|:---:|:---:|:---:|
| Potencia FV real/esperada, tensión, corriente | ✓ | ✓ | — | — |
| Consumo AC y SoC | ✓ | ✓ | ✓ | — |
| Energía por día / por mes | — | ✓ | ✓ | ✓ |
| Producción específica, PR, IAPF, FCSD/FCA | ✓ | ✓ | ✓ | ✓ |
| Producción normalizada | Opc. | ✓ | ✓ | ✓ |
| Mapa de calor (kWh y %) | — | ✓ | ✓ | Opc. |
| Histograma energético y temporal, curva de duración | Opc. | ✓ | ✓ | ✓ |
| IDGFV y tendencia | — | — | ✓ | ✓ |
| Garantía de potencia / degradación histórica | — | — | Opc. | ✓ |

El histograma energético permite evaluar cuánto aporta cada rango de potencia. Complementarlo con horas por rango, máximos, potencia aparente y eventos de sobrecarga. No concluir que un inversor menor es suficiente solo porque los picos aportan poca energía. Generar histogramas antes de eliminar datos finos; las medias horarias no conservan la distribución.

## 2. Cálculos y fiabilidad

### 2.1. Ecuaciones de referencia

Potencia FV potencial (PVWatts simplificado):

$$P_{pot}=P_{STC}\frac{G_{ef}}{1000}[1+\gamma_P(T_c-25)]$$

$$T_c\approx T_{amb}+\frac{NOCT-20}{800}G_{POA}$$

Con potencia en kW y tiempo en horas, $E=\sum_i P_i\Delta t_i$ en kWh. Utilizar energía integrada por intervalo siempre que esté disponible.

| Indicador | Definición propuesta |
|---|---|
| Yr | $H_{POA}/G_{STC}$ |
| Ya | $E_{FV}/P_{STC}$ |
| Yf | $E_{AC}/P_{STC}$ |
| PR operacional | $Y_f/Y_r\times100$ |
| IAPF | $E_{FV}/E_{pot}\times100$ |
| FCSD | $E_{FV\to AC}/E_{AC}\times100$ |
| FCA | $E_{bat\to AC}/E_{AC}\times100$ |
| IDGFV | $\sum E_{FV,válida}/\sum E_{pot,válida}\times100$ |

Si $P_{bat}>0$ durante la carga, estimar $P_{bat\to AC}=\min(P_{AC},\max(-P_{bat},0)\eta_{inv})$ y $P_{FV\to AC}=P_{AC}-P_{bat\to AC}$, para una topología compatible y sin otras cargas DC. Integrar antes de calcular porcentajes; si $E_{AC}=0$, devolver no aplicable. Mejorar con mediciones directas si están disponibles.

$$E_{noextraída}=\sum_i\max(P_{pot,i}-P_{FV,i},0)\Delta t_i$$

$$E_{Unused,est}=\sum_i S_i\max(P_{pot,i}-P_{FV,i},0)\Delta t_i$$

$S_i$ indica evidencia de limitación operativa. Guardar también el residuo con signo para detectar sesgo. Para producción normalizada: $L_u=E_{Unused,est}/P_{STC}$; $L_c=Y_r-Y_a-L_u$ es un residual que no debe etiquetarse como pérdida física medida; $L_s=(E_{FV}-E_{AC}-\Delta E_{bat})/P_{STC}$. Considerar explícitamente $\Delta E_{bat}$ y la incertidumbre del SoC.

Histograma: $E_j=\sum_{i:P_i\in B_j}P_i\Delta t_i$. Generar también distribución temporal y energía acumulada por rango.

### 2.2. Validación del modelo

> [!important] Riesgo técnico principal
> GOES-19 ofrece irradiancia estimada con resolución nativa de 2 km, temporal de 10 min y retraso aproximado de 20 min según Open-Meteo. No detecta necesariamente sombras locales. La fiabilidad de pvlib depende de entradas, parámetros y estados operativos; Pandas y NumPy no resuelven incertidumbre física.

- Probar disponibilidad y calidad de la API en el campus; compartir meteorología cuando los bancos estén en la misma celda y ajustar orientación por banco.
- Sincronizar intervalos meteorológicos y eléctricos. Diferenciar datos provisionales, satelitales, faltantes y medidos.
- Validar M1/M2/M3 con datos separados para ajuste y prueba, en condiciones sin limitación del MPPT. Comparar MAE, RMSE, sesgo y error energético diario/mensual. Si es posible, contrastar temporalmente con un piranómetro prestado.
- Proponer como meta inicial error mensual menor al 10% en condiciones válidas, no como precisión garantizada. Calcular bandas empíricas de predicción cuando existan suficientes datos.
- Los 30 días válidos son una referencia inicial de desempeño, no una medida de envejecimiento. Mantener versión del modelo, historial de intervenciones y referencia sin recalibración automática continua.

## 3. Arquitectura y herramientas

Base: conservar el **monolito modular Django** de la propuesta del compañero, especializándolo para fotovoltaica. No incorporar FastAPI adicional ni microservicios inicialmente.

```mermaid
flowchart TD
    A[8 bancos: ESP32 / RS-485] --> B[MQTT / Mosquitto]
    B --> C[Ingesta Python]
    W[API meteorológica] --> D[(PostgreSQL / TimescaleDB)]
    C --> D
    D <--> E[Django + motor FV]
    F[Celery / Redis] --> E
    P[Datasheets / parser] --> E
    E --> G[REST / Channels]
    G --> H[React + TypeScript]
    H --> I[Modo Usuario / mapa 3D]
    H --> J[Modo Experto / gráficas e informes]
```

| Capa | Herramientas | Propósito |
|---|---|---|
| Campo | ESP32, sensores, RS-485/Modbus RTU si el equipo lo soporta | Medición, estado del controlador y buffer local. |
| IoT | MQTT, Mosquitto, consumidor Python | Transporte, validación, deduplicación e ingesta. |
| Backend | Django, Django REST Framework | Modelos, permisos, lógica, API y administración. |
| Actualizaciones | Django Channels/WebSockets | Telemetría y estado en vivo; polling como primera alternativa. |
| Tareas | Celery Worker/Beat, Redis | Consultas meteorológicas, cálculos, PDF, agregados y tareas periódicas. |
| Datos | PostgreSQL, TimescaleDB | Configuraciones, históricos, agregados y retención. |
| Meteorología | Open-Meteo Satellite Radiation / Weather | Irradiancia satelital, temperatura, viento. |
| Motor físico | pvlib | Posición solar, irradiancia inclinada, temperatura y potencia FV. |
| Analítica | Pandas, NumPy | Series temporales, energías, indicadores, histogramas. |
| Avanzado | SciPy, scikit-learn, RdTools | Calibración, estadística y tendencias de largo plazo; incorporar cuando se justifique. |
| Documentos | pdfplumber + diccionario bilingüe + Regex | Extraer texto/tablas y validar parámetros. |
| OCR opcional | Tesseract + renderizador PDF | Imágenes y PDF escaneados. Docling solo si las tablas complejas lo requieren. MarkItDown es auxiliar, no parser técnico. |
| Frontend | React, TypeScript, Vite, Tailwind CSS | SPA, componentes y sistema visual. |
| Gráficas | Apache ECharts | Series, histogramas, mapas de calor, bandas de incertidumbre. |
| Mapa | Three.js, React Three Fiber, Drei; Leaflet opcional | Escena 3D y controles; vista 2D alternativa con imagen personalizada. |
| Modelo 3D | Blender, WebODM (opcional), glTF/GLB | Reconstrucción de referencia, estilización y exportación web. |
| Informes | Django + plantilla HTML/CSS, WeasyPrint opcional | Informes reproducibles. |
| Infraestructura | Docker Compose, Caddy | Entorno reproducible, proxy y HTTPS. |
| Supervisión | Logs y health checks; Prometheus/Grafana después | Disponibilidad, errores y métricas técnicas. |

### 3.1. Organización inicial del repositorio

```text
aulas-sostenibles/
├── backend/       # Django: accounts, banks, equipment, telemetry,
│                  # weather, pv_engine, analytics, reports, documents
├── frontend/      # React: mapa, vistas, componentes y gráficas
├── contracts/     # MQTT, OpenAPI, unidades y ejemplos
├── assets-3d/     # modelos optimizados y manifiestos; binarios grandes en LFS/externo
├── infra/         # Compose, Caddy y scripts
├── docs/          # decisiones, especificaciones y validación
├── tests/         # integración y casos de referencia
├── AGENTS.md      # reglas compartidas para agentes
└── .env.example   # sin credenciales
```

### 3.2. Flujo temporal

| Proceso | Frecuencia inicial |
|---|---|
| Adquirir muestras eléctricas/RS-485 | 1–5 s, según dispositivo |
| Enviar MQTT | Cada minuto + eventos críticos |
| Guardar mediciones | Agregado por minuto: energía, media, máximo, mínimo, muestras y estados |
| Consultar API y calcular potencial | 10 min; recalcular con datos satelitales tardíos |
| Consolidar | Hora, día, semana, mes |
| Conservar | Minuto 90 días (ajustable); 10 min, agregados, histogramas y meteorología a largo plazo |

Ocho bancos: 11.520 registros/minuto-agregado al día (8 × 1.440); 5.760 agregados horarios en un mes de 30 días. A 200 bytes por fila, los registros por minuto serían ~207 MB en 90 días, sin índices ni sobrecarga. No es necesario eliminar los históricos consolidados después del informe. La web consulta los resultados; no necesita estar abierta para procesarlos.

## 4. Proceder de desarrollo

> [!tip] Sí, organizar primero el framework
> Conviene establecer una base mínima compartida para que dos desarrolladores y sus agentes trabajen sin conflictos. No conviene instalar todo el stack ni construir el dashboard completo antes de probar el modelo fotovoltaico. Hacer ambas actividades en paralelo.

| Fase | Trabajo | Criterio de cierre |
|---|---|---|
| 0. Alineación | Definir alcance, roles, unidades, contratos MQTT/REST, esquema y criterios de aceptación. Crear GitHub, documentación, Docker Compose mínimo. | Ambos levantan el proyecto y ejecutan las pruebas. |
| 1. Dos pruebas paralelas | A: API meteorológica + pvlib sobre datos de un banco o fixture. B: React, wireframes, mapa 2D y prueba Three.js con un edificio GLB. | Curva calculada reproducible y escena interactiva en navegador. |
| 2. Núcleo IoT | MQTT, ingesta, autenticación, biblioteca manual, bancos, API REST, PostgreSQL/TimescaleDB. | Un banco simulado y luego uno real completan el flujo. |
| 3. Analítica | Modelo físico, sincronización, energía, PR, IAPF, FCSD/FCA, agregados y calidad. | Casos numéricos conocidos y validación preliminar independiente. |
| 4. Web funcional | Modo usuario/experto, ECharts, mapa de calor, histogramas, configuración de gráficas. | Interfaces conectadas a API, permisos y pruebas de extremo a extremo. |
| 5. Mapa final (paralelo) | Vuelos autorizados, referencia fotogramétrica, modelado estilizado, GLB optimizado, marcadores y alternativa 2D. | Geometría reconocible, interacción y rendimiento aceptables en PC/móvil. |
| 6. Funciones avanzadas | Parser de datasheets, informes, IDGFV, alertas, mantenimiento y comparativas. | Informes reproducibles y revisión de extracción manual. |
| 7. Despliegue y validación | Ocho bancos, seguridad, copias, recuperación, pruebas de carga y validación científica. | Resultados documentados y limitaciones explícitas. |

![](assets/referencia-diorama.png)
*Figura 5. Referencia visual aportada por el equipo para el estilo isométrico 2.5D. No es un modelo del campus.*

El modelo 3D es un módulo del frontend, no cambia Django ni el motor energético. Probarlo temprano con un activo pequeño. Mantener posición de marcadores en coordenadas del modelo (x,y,z) más ID del banco; cargar la escena bajo demanda, usar instancias para árboles repetidos, texturas pequeñas con filtrado nearest y cámara ortográfica. Guardar fotografías y proyectos Blender pesados fuera del repositorio de código normal. El levantamiento requiere permisos de vuelo, privacidad y referencias de escala. No tratar un mapa estilizado como geometría de precisión para calcular sombras sin validación.

## 5. Desarrollo colaborativo y agentes LLM

### 5.1. Orca + Gentle AI

| Herramienta | Beneficio |
|---|---|
| [Orca](https://orca.dev/) | Entorno de desarrollo de código abierto que organiza terminales, agentes y worktrees Git independientes. Cada tarea puede tener su rama, navegador y revisión de cambios. Usar Claude Code, Codex, OpenCode u otros con sus propios planes. |
| [Gentle AI](https://github.com/Gentleman-Programming/gentle-ai) | Configura los agentes existentes con reglas, skills, MCP, memoria y flujos de trabajo. Favorece especificaciones, pruebas y revisión; no es un LLM nuevo. |
| [Engram](https://github.com/Gentleman-Programming/engram) | Memoria persistente de decisiones y descubrimientos. Local por defecto; sincronización Git o nube opcional. No reemplaza documentación versionada. |

Gentle AI ha evolucionado: el repositorio actual describe Organic-Driven Development (ODD), mientras que guías anteriores hablan de SDD (Spec-Driven Development). Fijar la versión y consultar su documentación correspondiente; no asumir que comandos de tutoriales antiguos siguen vigentes.

**Ejemplo:** un agente desarrolla el modelo PVWatts con pruebas, otro crea los endpoints, otro diseña la gráfica usando un contrato simulado. Orca aísla cambios; Gentle AI da a los agentes contexto y reglas consistentes; GitHub integra el trabajo. No asumir reducción garantizada de tokens ni ausencia de errores. Los agentes no deben modificar ecuaciones validadas, contratos o migraciones sin revisión humana.

### 5.2. ¿Cómo editar simultáneamente?

| Herramienta | Uso recomendado |
|---|---|
| GitHub + Git | Repositorio compartido, Issues, Projects, ramas, PR y revisión cruzada. Es la fuente de verdad. |
| VS Code + [Live Share](https://learn.microsoft.com/en-us/visualstudio/liveshare/use/coedit-follow-focus-visual-studio-code) | Edición simultánea estilo Google Docs, ideal para pair programming y depuración. El host comparte el proyecto; no asumir que los agentes remotos actúan independientemente en el mismo sistema de archivos. |
| [Zed](https://zed.dev/docs/collaboration/overview) | Alternativa de editor multijugador en vivo; revisar compatibilidad y planes antes de adoptarlo. |
| Orca + git worktree | Trabajo simultáneo de agentes aislados, preferible para tareas autónomas en máquinas separadas. No sincroniza automáticamente cambios sin commit. |
| GitHub Actions | Pruebas de Python, TypeScript, lint y compilación en cada PR. |
| Docker Compose | Ambos desarrollan contra entornos equivalentes sin compartir una base de producción. |

```mermaid
flowchart TD
    M[GitHub main estable] --> A[Desarrollador A / feature-pv-engine]
    M --> B[Desarrollador B / feature-dashboard]
    A --> A1[Agentes en worktrees separados]
    B --> B1[Agentes en worktrees separados]
    A1 --> P[Pull requests y CI]
    B1 --> P
    P --> R[Revisión cruzada]
    R --> M
```

**Reglas:** asignar un responsable por tarea; ramas cortas; PR pequeños; un responsable por migración o cambio de contrato; nunca agentes simultáneos en el mismo archivo sin coordinación. Usar fixtures y OpenAPI para que frontend y backend avancen en paralelo. Mantener AGENTS.md con comandos, reglas de unidades, restricciones y pruebas. Revisar diffs, no subir secretos y proteger main si el plan lo permite (la protección de ramas privadas puede requerir plan de pago o beneficio educativo).

## 6. Pendientes y fuentes

- [ ] Confirmar topología y registros RS-485/Modbus de los ocho bancos.
- [ ] Definir indicador público de disponibilidad energética y estados de comunicación.
- [ ] Validar GOES-19 y modelos con datos reales; comprobar incertidumbre por banco.
- [ ] Elegir diseño UI y presupuesto de complejidad de la escena 3D.
- [ ] Acordar reglas de colaboración, versiones y política de datos.

Referencias técnicas: [Arquitectura IoT del equipo — documento HTML original](assets/Arquitectura-IOT.html); [pvlib ModelChain](https://pvlib-python.readthedocs.io/en/stable/reference/generated/pvlib.modelchain.ModelChain.html), [Open-Meteo satelital](https://open-meteo.com/en/docs/satellite-radiation-api), [TimescaleDB](https://docs.timescale.com/), [ECharts](https://echarts.apache.org/), [React Three Fiber](https://r3f.docs.pmnd.rs/), [pdfplumber](https://github.com/jsvine/pdfplumber), [Docling](https://docling-project.github.io/docling/), [RdTools](https://rdtools.readthedocs.io/), [Orca](https://orca.dev/docs), [Gentle AI](https://github.com/Gentleman-Programming/gentle-ai), [GitHub: protección de ramas](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).

> [!note] Alcance de esta nota
> Es una síntesis de propuestas y decisiones de diseño, no una especificación aprobada ni una validación experimental. Las frecuencias, retención, umbrales y herramientas opcionales deben confirmarse con el equipo.
