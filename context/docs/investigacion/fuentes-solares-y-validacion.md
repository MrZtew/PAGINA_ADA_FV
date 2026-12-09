# Fuentes solares, modelos FV y protocolo de validación

> **Estado: investigación documental con fuentes primarias; no selecciona proveedor ni modelo.** Consulta de todas las fuentes: **2026-12-07**. No se descargaron series del campus, no se ajustaron modelos ni se realizó validación experimental.
>
> **Aclaración de alcance:** «satelital» se refiere únicamente a la estimación de irradiancia/recurso solar para la capa de análisis. La telemetría usa ESP32 → WiFi → AP cercano → cableado/LAN de la Universidad; no se propone conectividad satelital.

## Lectura rápida y etiquetas

- **[D] Documentado:** afirmación respaldada por la fuente primaria citada, dentro del alcance indicado.
- **[I] Inferencia arquitectónica:** consecuencia o propuesta derivada; no es una capacidad contratada ni una decisión aprobada.
- **[NV] No verificado:** la documentación consultada no permitió confirmar la afirmación.
- **[P] Pendiente:** requiere evidencia adicional o decisión humana.

**Conclusión acotada [I]:** Open-Meteo/GOES-19, NASA POWER y Global Solar Atlas responden a necesidades temporales y espaciales distintas. Ninguno sustituye mediciones sincronizadas del campus. Se conservan como candidatos de contexto, recurso o contraste; **no hay proveedor solar, cadena pvlib ni umbral de aceptación seleccionado**.

## 1. Comparación de fuentes candidatas

| Fuente | Rol candidato [I] | Naturaleza temporal y espacial [D] | Licencia y atribución [D] | Limitaciones decisivas |
|---|---|---|---|---|
| **Open-Meteo / GOES-19 (GOES-East, Américas)** | Contexto radiativo subhorario y contraste operativo, sujeto a validación local. | Producto Open-Meteo: malla satelital nativa de **2 km**, datos cada **10 min**, actualización cada 10 min, retraso declarado de **20 min** y archivo desde **2025-04-07** [S1]. | Datos de API bajo **CC BY 4.0**, con atribución y enlace. Nivel gratuito no comercial: menos de 10.000 llamadas/día, 5.000/hora y 600/minuto; uso comercial mediante suscripción [S3]. | Son especificaciones del producto Open-Meteo, no garantías universales del GOES bruto. Semántica provisional/final y permanencia sin confirmar [NV]. No equivale a una medición en el punto del campus [I]. |
| **NASA POWER** | Contexto histórico y series meteorológicas/solares para análisis y contraste, no telemetría local. | Rejilla solar de **1° × 1°**; meteorología de **0,5° × 0,625°**. Productos horarios, diarios, mensuales y climatológicos; UTC o hora solar local. Latencia solar típica de **5–7 días** [S4]. | **CC BY 4.0**; la referencia debe identificar servicio y fecha de acceso según la guía de citación [S5]. | SYN1deg y FLASHFlux de menor latencia difieren en calidad y reprocesamiento; no deben mezclarse como si fueran un único producto homogéneo [D]. Resolución y latencia limitan el uso para eventos locales inmediatos [I]. |
| **Global Solar Atlas (GSA)** | Prospección, prefactibilidad y contexto climático de largo plazo. | La metodología actual orienta sus salidas a prospección/prefactibilidad: agregados mensuales/anuales de largo plazo y días representativos por percentiles; excluye degradación [S6]. Informe de 2019: ráster solar de **9 arcsec (~250 m)** y ráster FV/temperatura de **30 arcsec (~1 km)** [S7]. | **CC BY 4.0**, con condiciones adicionales que remiten a términos WIPO/UNCITRAL [S6]. | La resolución del ráster actual **v2.11 no fue verificada** [NV]; no extrapolar la cifra del informe de 2019. Sus agregados no representan cada intervalo ni condición específica del campus. |

**Lectura conjunta [I]:** una malla más fina no demuestra mayor exactitud local. Antes de comparar candidatos deben alinearse variable, componente de irradiancia, instante o intervalo, zona horaria, versión, reprocesamiento y cobertura. La selección queda **[P]** y necesita observaciones locales y criterios predeclarados.

## 2. Open-Meteo frente a GOES-19 bruto

### 2.1 Qué describe cada fuente

| Aspecto | Producto Open-Meteo documentado [D] | Precaución sobre el instrumento/producto bruto |
|---|---|---|
| Resolución y cadencia | Malla nativa de 2 km y salida cada 10 min para GOES-19/GOES-East [S1]. | NOAA documenta para ABI resoluciones de **0,5/1/2 km según banda** y cadencia *full-disk* predeterminada de 10 min, con otros modos y sectores [S2]. No se debe atribuir 2 km/10 min a toda banda, sector o modo. |
| Actualización y retraso | Actualización cada 10 min y retraso declarado de 20 min [S1]. | Es comportamiento publicado por Open-Meteo, no un SLA de latencia de extremo a extremo ni una garantía para cada consulta [I/NV]. |
| Archivo | Disponible desde 2025-04-07 [S1]. | No demuestra permanencia archivística ni ausencia de revisiones posteriores [NV]. |
| Variables | GHI/*shortwave*, horizontal directa, DHI, DNI, GTI, radiación terrestre y variantes instantáneas [S1]. | GOES aporta la componente de onda corta; Open-Meteo deriva la directa con un modelo de separación y calcula la difusa. Las derivadas no son canales independientes medidos por el satélite [D]. |
| Agregación temporal | Debe solicitarse salida subhoraria nativa; en caso contrario la API devuelve valores horarios. Valores en **W/m²** como medias de intervalo con etiqueta retrospectiva (*backward*) o instantáneos [S1]. | No comparar una media de intervalo con una instantánea sin armonizar etiqueta, ventana e integración [I]. |

### 2.2 Afirmaciones todavía no verificadas

La investigación **no confirmó [NV]** para Open-Meteo/GOES-19:

- si cada registro es provisional o final, ni el momento de transición entre ambos estados;
- política de reprocesamiento, revisión, versionado o reposición de valores históricos;
- permanencia archivística;
- SLA de latencia o disponibilidad.

Por tanto, una ingesta futura no debe inventar banderas `provisional`/`final` ni prometer estabilidad histórica. Debe conservar fecha de consulta, producto, parámetros y valor recibido, y volver a consultar al proveedor antes de definir reconciliación **[I]**.

## 3. pvlib: entradas, unidades y valores predeterminados

Todo lo siguiente describe capacidades de la documentación estable de pvlib **[D, S8]**. Su inclusión mantiene pvlib/PVWatts como **candidato M1/M2 [I]**, no como modelo aprobado.

| Interfaz | Entradas y unidades documentadas | Supuestos o riesgo de uso |
|---|---|---|
| `ModelChain.run_model` | Exige `dni`, `ghi` y `dhi`. Admite opcionalmente `temp_air`, `wind_speed`, `cell_temperature`, `module_temperature` y `albedo`. | Si faltan temperatura de aire o viento, se usan silenciosamente **20 °C** y **0 m/s**. Estos valores no son observaciones del campus. |
| `pvsystem.pvwatts_dc` | Irradiancia efectiva en **W/m²**, temperatura de célula en **°C**, `pdc0` en **W** y `gamma_pdc` en **1/°C**. | Mantener `pdc0` y la potencia de salida en una escala coherente, normalmente W; la ecuación no valida por sí sola metadatos ni geometría. |
| `ModelChain.with_pvwatts` | Predeterminados: transposición de **Perez**, AOI físico, **sin pérdida espectral**, temperatura **SAPM**, inversor **PVWatts** y **14 % de pérdidas totales**. | Una configuración breve oculta decisiones científicas relevantes. Deben fijarse explícitamente modelo, versión, parámetros y pérdidas antes de calibrar [I]. |
| Transposición de Perez | Requiere DNI extraterrestre y masa de aire relativa, además de geometría e irradiancias de entrada. | La salida GTI/POA depende de esos supuestos; no es una medición de piranómetro. |
| Temperatura SAPM | Usa POA, temperatura ambiente, viento a **10 m** y coeficientes empíricos. | Un viento predeterminado de 0 m/s puede alterar temperatura y potencia sin error de ejecución. |

**Control propuesto [I]:** durante validación, rechazar entradas meteorológicas obligatorias ausentes en lugar de aceptar los *defaults* silenciosos. Registrar por ejecución fuentes, unidades, zona horaria, geometría, coeficientes, pérdidas, versión de pvlib y cada supuesto. La conveniencia de un valor predeterminado para exploración no lo convierte en dato medido.

## 4. RdTools: alcance y límites

| Tema | Evidencia documentada [D, S9] | Consecuencia para el proyecto [I] |
|---|---|---|
| Horizonte y muestreo | Pensado para producción durante **varios años**; funciona mejor con datos horarios o más frecuentes. | No usar una campaña corta para afirmar degradación. No se verificó una longitud mínima universal ni una exactitud garantizada [NV]. |
| Entradas | Series regulares con etiqueta derecha de potencia FV o energía **no acumulativa**; POA medida en W/m², temperatura en °C, coeficiente de temperatura y viento opcional. Se recomienda muestreo natural. | Verificar semántica de energía y etiquetas antes de analizar; no transformar contadores acumulativos sin un procedimiento explícito. |
| Filtros y eventos | Deben filtrarse datos inválidos, *clipping*, anomalías y cortes; la detección automática de cortes generalmente no está incluida. | Conservar motivos de exclusión y bitácoras; un filtro no demuestra que un corte sea inexistente. |
| Incertidumbre | El análisis interanual (*YoY*) emplea *bootstrap* para incertidumbre. | Reportar intervalo y método, no solo una tasa puntual. |
| Satélite y cielo despejado | Normalmente sirven como comprobaciones frente a deriva del sensor, no como sustituto autónomo de la referencia. | Una discrepancia no identifica por sí sola deriva, suciedad o fallo del banco. |
| Interpretación | La tasa de degradación calculada no es automáticamente una tasa de pérdida de rendimiento. | Mantener separadas degradación, soiling, disponibilidad y pérdidas operativas. |

## 5. Protocolo de validación propuesto

**[I] Propuesta para revisión humana; no es un estándar de cumplimiento ni un protocolo ya ejecutado.** PVPMC recomienda mediciones de alta calidad, con marcas temporales consistentes y depuración, análisis de RMSE/MBE y residuos frente a línea base; presenta como ejemplo un año horario y energía anual **[D, S10]**. IEC 61724-1:2021 es un marco pertinente para calidad de monitorización **[D, S11]**, pero no se afirma conformidad con él.

### 5.1 Preparación y separación de datos

1. **Pregunta y configuración congeladas.** Predeclarar caso de uso, candidato, variables, versión, parámetros, geometría, frontera eléctrica, referencia y criterios de aceptación. No elegir proveedor por el mejor resultado posterior sin registrar esa selección.
2. **Calibración y prueba disjuntas.** Reservar antes del ajuste una ventana de calibración y otra de prueba temporalmente separada y no utilizada para decisiones. Registrar fechas, estaciones y eventos; no reajustar con la prueba. No se propone una fracción universal **[NV/P]**.
3. **Trazabilidad.** Conservar datos originales, consultas y fechas de acceso, transformaciones, exclusiones y versiones. La prueba permanece intacta hasta la evaluación final.
4. **Cobertura.** Reportar cantidad esperada/recibida/usada, huecos, duplicados, rezagos y distribución por periodo. Un buen error con cobertura insuficiente no es una validación completa.

### 5.2 Control de calidad de datos

| Control | Procedimiento propuesto [I] | Evidencia mínima |
|---|---|---|
| Tiempo | Unificar UTC/hora solar local, alinear medias retrospectivas e instantáneas, revisar deriva, duplicados y orden sin interpolación oculta. | Zona y convención de etiqueta, desfases aplicados y conteos antes/después. |
| Validez | Detectar imposibles físicos, valores faltantes, estados no aplicables, *clipping*, cortes y anomalías con reglas versionadas. | Regla, registros afectados, motivo y responsable de exclusión. |
| Referencia | Verificar calibración, limpieza, nivelación/alineación, sombras y mantenimiento del instrumento. | Clase y certificado de calibración cuando existan, bitácora y geometría. |
| Energía | Integrar potencia en intervalos válidos con unidades explícitas antes de calcular errores diarios, mensuales o anuales; declarar tratamiento de huecos. | Energía por ventana, cobertura, intervalos excluidos y método de integración. |

### 5.3 Comparación con referencia local

- Utilizar observaciones **coincidentes** de piranómetro para **GHI** y, cuando corresponda al modelo, **POA**, después de calibración, limpieza, alineación y control temporal **[I]**.
- Comparar primero en el intervalo nativo armonizado: **MAE, RMSE, sesgo con signo y MBE**, además de residuos frente a irradiancia, temperatura, hora, estación y una línea base explícita **[D/I, S10]**.
- Integrar energía y solo después calcular errores y sesgos diarios, mensuales y anuales; acompañarlos de conteos y cobertura **[I]**.
- Estimar incertidumbre con método y supuestos declarados, separando aporte de referencia, muestreo/cobertura, fuente externa y modelo cuando sea posible. No presentar un intervalo *bootstrap* como si incluyera automáticamente todos esos componentes **[I]**.
- Definir clase, calibración y trazabilidad del sensor antes de cualquier afirmación de cumplimiento. No se verificaron umbrales universales de error ni una definición obligatoria de intervalos sin restricciones **[NV]**.

### 5.4 Resultados que permitirían decidir

| Salida | Contenido requerido | Lo que no puede afirmar |
|---|---|---|
| Ficha del candidato | Producto/versión, rol, consulta, licencia, cobertura, supuestos y fecha de acceso. | Que esté aprobado para operación. |
| Informe de calibración | Datos usados, parámetros ajustados, QC y residuos. | Desempeño en la prueba reservada. |
| Informe de prueba | Métricas nativas y de energía, cobertura, incertidumbre y fallos por régimen. | Exactitud fuera de las ventanas y condiciones observadas. |
| Estudio RdTools separado | Historial de largo plazo, filtros, cortes, referencia y análisis YoY con incertidumbre. | Degradación a partir de una campaña corta. |

**Estado real:** no existe evidencia de validación en el campus. Las fechas, sensores, ventanas, referencias, umbrales y responsables están **[P]**.

## 6. Decisiones pendientes

1. **[P] Proveedor y producto:** selección por caso de uso; semántica provisional/final y reprocesamiento por confirmar con cada proveedor.
2. **[P] Modelo:** cadena pvlib/PVWatts u otra, entradas obligatorias, coeficientes, pérdidas, AOI, transposición y temperatura.
3. **[P] Referencia:** disponibilidad, clase, calibración, GHI/POA, ubicación, mantenimiento y sincronización de instrumentos.
4. **[P] Aceptación:** partición temporal, ventanas representativas, cobertura mínima, métricas, incertidumbre y umbrales por uso.
5. **[P] RdTools:** idoneidad solo tras historial suficiente, QC y revisión de significado físico.

## Fuentes primarias

Todas consultadas el **2026-12-07**. Las etiquetas `S#` son locales a este documento.

- **S1 — Open-Meteo:** [Satellite Radiation API](https://open-meteo.com/en/docs/satellite-radiation-api).
- **S2 — NOAA:** [ABI Scan Mode Information and Channel Summary](https://www.nesdis.noaa.gov/our-satellites/currently-flying/goes-east-west/abi-scan-mode-information-and-channel-summary) y [GOES-R ABI](https://www.goes-r.gov/spacesegment/abi.html).
- **S3 — Open-Meteo:** [Licence](https://open-meteo.com/en/licence) y [Terms](https://open-meteo.com/en/terms).
- **S4 — NASA POWER:** [Methodology](https://power.larc.nasa.gov/docs/methodology/), [Data sources and fluxes](https://power.larc.nasa.gov/docs/methodology/data/sources_fluxes/) y [Hourly API](https://power.larc.nasa.gov/docs/services/api/temporal/hourly/).
- **S5 — NASA POWER:** [Índice documental para máquinas](https://power.larc.nasa.gov/llms.txt) y [Referencing](https://power.larc.nasa.gov/docs/referencing/).
- **S6 — Global Solar Atlas:** [Methodology](https://globalsolaratlas.info/support/methodology) y [Terms of Use](https://globalsolaratlas.info/support/terms-of-use).
- **S7 — Banco Mundial:** [Global Solar Atlas 2.0 Technical Report](https://documents1.worldbank.org/curated/en/529431592893043403/pdf/Global-Solar-Atlas-2-0-Technical-Report.pdf).
- **S8 — pvlib, documentación estable:** [índice de referencias generadas](https://pvlib-python.readthedocs.io/en/stable/reference/generated/), páginas `modelchain.ModelChain.run_model`, `ModelChain.with_pvwatts`, `pvsystem.pvwatts_dc`, `irradiance.get_total_irradiance` y `temperature.sapm_cell`.
- **S9 — RdTools:** [documentación estable](https://rdtools.readthedocs.io/en/stable/), [ejemplo de degradación y soiling](https://rdtools.readthedocs.io/en/stable/degradation_and_soiling_example.html) y [`TrendAnalysis`](https://rdtools.readthedocs.io/en/stable/generated/rdtools.analysis_chains.TrendAnalysis.html).
- **S10 — Sandia PVPMC:** [Model Validation](https://pvpmc.sandia.gov/model-validation/) y [Model Validation Procedure](https://pvpmc.sandia.gov/model-validation/model-validation-procedure/).
- **S11 — IEC:** [IEC 61724-1:2021](https://webstore.iec.ch/en/publication/65561).
