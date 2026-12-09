# ¿Cómo convertimos un dato de una instalación fotovoltaica en una decisión?

> Guion narrativo de arquitectura. No es una especificación aprobada (`SRC-P-007`).

## Introducción: el recorrido de un dato

¿Es posible que una medición capturada por un dispositivo en un panel solar termine convertida en una alerta, un diagnóstico de rendimiento o una decisión automatizada?

Imaginemos que un dispositivo registra que un inversor produce menos energía de lo esperado. Ese número solo no dice demasiado. Si lo relacionamos con la irradiancia disponible, la temperatura, el historial de producción y el estado del equipo, podemos empezar a identificar qué sucede.

Esa es la finalidad de nuestra arquitectura IoT. Transforma datos de instalaciones físicas en información útil para supervisar, analizar y tomar decisiones.

Organizamos el sistema en cinco capas funcionales. Empezamos con las fuentes de datos. Seguimos con la mensajería y el almacenamiento. Pasamos al análisis. Terminamos en la capa de consumo, donde la información se convierte en herramientas para el usuario.

Una arquitectura así no depende solo de esas cinco capas. Necesita cuatro pilares transversales: integración, calidad del servicio, gestión de sistemas y gobernanza del dato.

## 1. Fuentes de datos: los sentidos del sistema

Todo empieza en el campo. Las instalaciones fotovoltaicas tienen inversores que informan su funcionamiento: potencia, tensión, corriente, energía generada y estados operativos.

También podemos incorporar sensores ambientales. Informan las condiciones de trabajo de los paneles, como temperatura e irradiancia.

¿Cómo llega esa información a nuestra plataforma? Aquí aparecen los ESP32. Funcionan como nodos de adquisición y comunicación. Obtienen información de inversores y sensores mediante las interfaces correspondientes. Después la preparan para transmitirla.

No todas las instalaciones tienen los mismos equipos ni las mismas variables. Por eso la arquitectura debe ser flexible. Debe permitir incorporar distintos dispositivos y fuentes.

En esta capa usamos ESP32 como hardware de adquisición. También usamos interfaces industriales como RS-485 y protocolos como Modbus cuando los equipos lo permiten.

Capturar un dato es apenas el comienzo. Ahora necesitamos transportarlo de forma confiable.

## 2. Mensajería y almacenamiento: el sistema circulatorio

Una vez obtenidos los datos, aparecen tres preguntas. ¿Cómo los transportamos? ¿Dónde los recibimos? ¿Cómo evitamos que se pierdan?

Aquí entra la capa de mensajería y almacenamiento.

Usamos Wi-Fi como medio de conectividad y MQTT como protocolo de mensajería.

MQTT funciona con un modelo de publicación y suscripción. Los ESP32 publican sus mediciones en canales, llamados tópicos. Un intermediario, el broker, distribuye los mensajes a los componentes que los necesitan.

Para esa función seleccionamos Mosquitto.

Recibir mensajes no alcanza. Necesitamos comprobar que los datos sean válidos. Necesitamos identificar su dispositivo de origen, verificar unidades y detectar duplicados. Después los almacenamos correctamente.

Para eso incorporamos un consumidor MQTT en Python. Procesa los mensajes y los entrega al backend para su persistencia.

El almacenamiento elegido es PostgreSQL junto con TimescaleDB. Eso permite gestionar la información administrativa de las instalaciones y las grandes cantidades de mediciones a lo largo del tiempo.

Esta capa también contempla la recuperación. Si un ESP32 pierde la conexión, debe conservar temporalmente sus mediciones. Debe retransmitirlas cuando la comunicación se restablezca.

No basta con que un dato salga del dispositivo. Necesitamos garantías de que llegó y quedó almacenado.

## 3. Análisis: convertir información en conocimiento

Hasta ahora capturamos, transmitimos y almacenamos información. Tener miles de mediciones no significa comprender lo que sucede.

Aquí aparece la capa de análisis.

Su función es estudiar los datos, encontrar relaciones e identificar comportamientos anormales. También obtiene indicadores para evaluar el rendimiento de las instalaciones.

Por ejemplo, podemos comparar la potencia producida por un inversor con la irradiancia del mismo intervalo.

También podemos estudiar cómo afecta la temperatura al rendimiento, identificar pérdidas y comparar instalaciones de distinta capacidad.

Para enriquecer el análisis incorporamos fuentes externas de información solar, como NASA POWER y Global Solar Atlas. Así relacionamos las mediciones reales con el recurso solar disponible y con estimaciones de producción.

Aquí distinguimos dos conceptos. La irradiancia es la potencia solar recibida por unidad de superficie. La irradiación es la energía acumulada durante un intervalo.

Esa distinción es fundamental para comparar energía correctamente.

El procesamiento y los modelos analíticos se desarrollarán en Python, con NumPy, Pandas, SciPy y Scikit-learn.

El objetivo no es solo mostrar gráficas. El sistema debe responder preguntas como estas: ¿funciona correctamente esta instalación?, ¿produce lo que debería?, ¿hay una anomalía?, ¿qué factores podrían explicarla?

## 4. Consumo y decisiones: donde los datos se convierten en acciones

Después de capturar, transportar, almacenar y analizar, llegamos a la parte más visible: la capa de consumo.

Aquí ponemos ese conocimiento al servicio de los usuarios.

La plataforma tendrá una aplicación web. Permitirá consultar las instalaciones, observar su estado operativo, visualizar mediciones en tiempo real y analizar su comportamiento histórico.

Dispondrá de mapas geográficos para localizar instalaciones, consultar el recurso solar y comparar el rendimiento entre sistemas.

También podrá generar alertas ante condiciones anormales, como una pérdida de comunicación, una caída inesperada de producción o una desviación significativa respecto del comportamiento esperado.

A medida que incorporemos modelos analíticos más avanzados, podremos desarrollar detección de anomalías y predicción.

Para esta capa seleccionamos React con TypeScript para la interfaz. Usamos Django y Django REST Framework para la comunicación con el backend. Usamos Django Channels con WebSockets para actualizaciones en tiempo real. Las decisiones de backend y frontend ya están registradas (`DEC-028`, `DEC-031`); Channels sigue como propuesta.

No todas las decisiones deben ser automáticas. Algunas situaciones generan alertas para que un operador las evalúe. Otras pueden dar lugar a automatizaciones controladas y autorizadas.

## 5. Los cuatro pilares transversales

Recorrimos las cinco capas. Una arquitectura no funciona solo porque cada componente haga su trabajo.

Necesitamos que todos se comuniquen, que el sistema sea confiable, que podamos mantenerlo y que la información sea correcta y esté protegida.

Por eso definimos cuatro pilares transversales.

**Integración.** Conecta dispositivos, protocolos, servicios, bases de datos y aplicaciones mediante interfaces y formatos compatibles.

**Calidad del servicio.** Busca disponibilidad, rendimiento, confiabilidad, seguridad y recuperación ante fallos.

**Gestión de sistemas.** Comprende despliegue, configuración, mantenimiento, actualizaciones, supervisión y respaldo de la infraestructura.

**Gobernanza del dato.** Garantiza calidad, trazabilidad, procedencia, unidades, permisos, integridad y políticas de conservación.

Estos pilares no son una etapa adicional. Están presentes en todas las capas. La seguridad afecta a los ESP32, al broker, al backend, a la base de datos y a la aplicación web.

Si un pilar falla, podemos terminar con datos incorrectos, dispositivos inaccesibles, servicios interrumpidos o decisiones mal fundadas.

## 6. La arquitectura tecnológica seleccionada

| Capa o función | Selección |
| --- | --- |
| Adquisición | ESP32 |
| Conectividad | Wi-Fi |
| Mensajería | MQTT |
| Broker | Mosquitto |
| Ingesta | Python |
| Backend y API | Django + DRF |
| Almacenamiento | PostgreSQL + TimescaleDB |
| Tiempo real | Django Channels + WebSockets |
| Procesos asíncronos | Celery + Redis |
| Análisis | Python, NumPy, Pandas, SciPy, Scikit-learn |
| Interfaz | React + TypeScript |
| Mapas | Leaflet + OpenStreetMap |
| Monitoreo | Prometheus + Grafana |
| Proxy y TLS | Caddy |
| Contenedores y despliegue | Docker + Docker Compose |

La arquitectura se organiza como un monolito modular en el backend, con procesos especializados que pueden ejecutarse por separado. Eso mantiene una estructura coherente sin introducir la complejidad de microservicios.

## 7. Cierre: del dato a la decisión

El propósito de esta arquitectura es conectar el mundo físico de las instalaciones con un entorno digital capaz de supervisarlo, comprenderlo y ayudarnos a gestionarlo.

Cada capa cumple una función. El verdadero valor aparece cuando todas trabajan juntas.

Un dato capturado deja de ser una lectura eléctrica. Se convierte en información histórica. Puede relacionarse con condiciones ambientales, alimentar indicadores, revelar anomalías y generar una alerta o respaldar una decisión.

**Ese es el recorrido que queremos construir: desde la medición en campo hasta la decisión basada en datos.**

## Cómo presentaría visualmente la arquitectura

Recomiendo una diapositiva principal con las cinco capas apiladas y los cuatro pilares atravesándolas verticalmente. Después, una diapositiva por capa, explicando las tecnologías cuando aparezcan en el recorrido.

Así la audiencia entiende primero el concepto y luego la implementación. No enfrenta una lista de nombres técnicos sin saber para qué sirven.
