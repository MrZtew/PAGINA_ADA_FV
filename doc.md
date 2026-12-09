Sí. De hecho, este enfoque es mucho mejor para introducir la arquitectura ante un público que todavía no conoce sus componentes. Tiene algo que la explicación anterior no tenía: \*\*construye una historia alrededor del recorrido del dato\*\*, en lugar de comenzar enumerando tecnologías.



Yo conservaría esa estructura narrativa, pero la adaptaría a nuestro proyecto fotovoltaico y agregaría las decisiones técnicas cuando cada capa aparezca. Así no solo explicamos qué hace cada parte, sino también por qué existe y qué tecnología hemos seleccionado para implementarla.



Te propongo este guion:



\# \*\*¿Cómo convertimos un dato de una instalación fotovoltaica en una decisión?\*\*



\## \*\*Introducción: el recorrido de un dato\*\*



¿Es posible que una medición capturada por un dispositivo instalado en un panel solar termine convirtiéndose en una alerta, un diagnóstico de rendimiento o incluso una decisión automatizada sobre el funcionamiento de una instalación?



Imaginemos que uno de nuestros dispositivos registra que un inversor está produciendo menos energía de lo esperado. Por sí solo, ese número no nos dice demasiado. Sin embargo, si conseguimos relacionarlo con la irradiancia disponible, la temperatura, el historial de producción y el estado del equipo, podemos comenzar a identificar qué está sucediendo.



Esa es precisamente la finalidad de nuestra arquitectura IoT: transformar datos provenientes de instalaciones físicas en información útil para supervisar, analizar y tomar decisiones.



Para conseguirlo, organizamos el sistema en cinco capas funcionales. Comenzamos con las fuentes de datos, continuamos con la mensajería y el almacenamiento, pasamos al análisis y finalmente llegamos a la capa de consumo, donde la información se convierte en herramientas para el usuario.



Pero una arquitectura de este tipo no puede depender únicamente de esas cinco capas. Necesita cuatro pilares transversales que garanticen que todo funcione correctamente: integración, calidad del servicio, gestión de sistemas y gobernanza del dato.



\## \*\*1. Fuentes de datos: los sentidos del sistema\*\*



\[Design and Implementation of a Sustainable IoT Embedded System for Monitoring Temperature and Humidity in Photovoltaic Power Plants in the Amazon](https://images.openai.com/static-rsc-4/48ABhhFZTnldm6SUFyw8uicx51Q\_nGA2fh-dxWJi9DNq1BH1bztvYqqgkZQ\_UszqfO6juD\_Zs3QYACwkLJxDiE8dKgliRAC\_FBjnyRIep2mX3ZH8GePKduplFqjHn23xRR6dP7Iw4HKzXPWo599FlGI9eGfYWamMsGGH\_KUz8NE?purpose=inline)



\[mdpi.com](https://www.mdpi.com/2071-1050/17/6/2347?utm\_source=chatgpt.com)



Todo comienza en el campo. Las instalaciones fotovoltaicas cuentan con inversores que producen información sobre su funcionamiento: potencia, tensión, corriente, energía generada y diferentes estados operativos.



También podemos incorporar sensores ambientales para conocer las condiciones en las que trabajan los paneles, como temperatura e irradiancia.



Pero ¿cómo conseguimos que toda esa información llegue a nuestra plataforma?



Aquí aparecen los ESP32. Estos dispositivos funcionan como nodos de adquisición y comunicación. Se encargan de obtener información de los inversores y sensores mediante las interfaces correspondientes y prepararla para transmitirla.



Es importante entender que no todas las instalaciones tienen necesariamente los mismos equipos ni proporcionan las mismas variables. Por eso, nuestra arquitectura debe ser flexible y permitir incorporar diferentes dispositivos y fuentes de información.



En esta capa utilizamos ESP32 como hardware de adquisición, interfaces industriales como RS-485 y protocolos como Modbus cuando los equipos lo permiten.



Sin embargo, capturar un dato es apenas el comienzo. Ahora necesitamos transportarlo de forma confiable.



\## \*\*2. Mensajería y almacenamiento: el sistema circulatorio\*\*



\[5 Benefits of Using MQTT for IIoT in Tracking and Analyzing Unplanned Manufacturing Downtime](https://images.openai.com/static-rsc-4/GP\_LPHjdirl1GrrmxPY3t359rGkY0Uel6wmBU\_kJeIkrLDL2bxjXf8EUY7sCgdgwsqnPhlYjFX7nFU6536uTwcFfuNzhbcweimxv4HJLLe508GfCKd1xzw75nnxg55GTV-9KEYPqju7Q85oSHuLIHH9zgIVYfsfcVTghTawIHiw?purpose=inline)



\[hivemq.com](https://www.hivemq.com/blog/5-benefits-mqtt-iiot-analyzing-unplanned-manufacturing-downtime/?utm\_source=chatgpt.com)



Una vez obtenidos los datos, aparece una pregunta fundamental: ¿cómo los transportamos?, ¿dónde los recibimos?, ¿cómo evitamos que se pierdan?



Aquí entra la capa de mensajería y almacenamiento.



Para comunicar nuestros dispositivos utilizamos Wi-Fi como medio de conectividad y MQTT como protocolo de mensajería.



MQTT funciona mediante un modelo de publicación y suscripción. Los ESP32 publican sus mediciones en determinados canales, llamados tópicos, y un intermediario denominado broker se encarga de distribuir los mensajes a los componentes que los necesitan.



Para esta función seleccionamos Mosquitto.



Pero recibir mensajes no es suficiente. Necesitamos comprobar que los datos sean válidos, identificar de qué dispositivo provienen, verificar sus unidades, detectar duplicados y almacenarlos correctamente.



Para ello incorporamos un consumidor MQTT desarrollado en Python, que procesa los mensajes y los entrega al backend para su persistencia.



Nuestra selección de almacenamiento es PostgreSQL junto con TimescaleDB. Esto nos permite gestionar tanto la información administrativa de las instalaciones como las grandes cantidades de mediciones que se generan a lo largo del tiempo.



Esta capa también contempla mecanismos de recuperación: si un ESP32 pierde la conexión, debe poder conservar temporalmente sus mediciones y retransmitirlas cuando se restablezca la comunicación.



Porque no basta con que un dato salga del dispositivo: necesitamos tener garantías de que finalmente llegó y quedó almacenado.



\## \*\*3. Análisis: convertir información en conocimiento\*\*



\[Energy Dashboard for Solar \& Wind Forecasting | OpenWeather](https://images.openai.com/static-rsc-4/CQKJgOU-QyFJ2g5szDN1dHVF0JbWA8eL3pkVK-LgUPHvlckA6ngwax188mpISCofLmUSehc6\_Xutpv9iegGaKIG60DIDRXX2h-jQS4EPJvveFFzQlFjTyM1\_wRgv-PNeUUy3D6dhUPh83XlX6MRoke8C1zJig0-GOePMGdAGT9s?purpose=inline)



\[openweather.co.uk](https://openweather.co.uk/products/energy-dashboard?utm\_source=chatgpt.com)



Hasta ahora hemos capturado, transmitido y almacenado información. Pero tener miles de mediciones no significa necesariamente que comprendamos lo que está sucediendo.



Aquí aparece la capa de análisis.



Su función es estudiar los datos, encontrar relaciones, identificar comportamientos anormales y obtener indicadores que nos permitan evaluar el rendimiento de las instalaciones.



Por ejemplo, podemos comparar la potencia eléctrica producida por un inversor con la irradiancia disponible durante el mismo intervalo.



También podemos estudiar cómo afecta la temperatura al rendimiento, identificar posibles pérdidas de producción y comparar instalaciones con diferentes capacidades.



Para enriquecer estos análisis incorporamos fuentes externas de información solar, como NASA POWER y Global Solar Atlas. De esta manera podemos relacionar las mediciones reales con el recurso solar disponible y con estimaciones de producción fotovoltaica.



Aquí debemos distinguir dos conceptos: la irradiancia representa la potencia solar recibida por unidad de superficie, mientras que la irradiación representa la energía acumulada durante un intervalo.



Esta distinción es fundamental para realizar comparaciones energéticas correctas.



El procesamiento y los modelos analíticos se desarrollarán principalmente en Python, utilizando herramientas como NumPy, Pandas, SciPy y Scikit-learn.



El objetivo no es simplemente mostrar gráficas, sino conseguir que el sistema pueda responder preguntas como: ¿está funcionando correctamente esta instalación?, ¿está produciendo lo que debería?, ¿existe una anomalía?, ¿qué factores podrían explicarla?



\## \*\*4. Consumo y decisiones: donde los datos se convierten en acciones\*\*



\[Powerful Solar Operations Dashboard - Microsoft Fabric Community](https://images.openai.com/static-rsc-4/Hlbp1OnE7JSVsoUFaHnewVt4ShP8saHCOfeagrP7abwf6H4fyN3ICZQZYdCGpwpJWKXDN3e1kED75gMXP5Q5FX5gBFGRyJPB90j8kLUYVcyE8g6iXJy-EX4RdDcbn8IawuZvDXw8HdZ9Z7FMA9dSlm9-RknmC4DRWPOrWhkVA88?purpose=inline)



\[Energieatlas Berlin - Berlin.de](https://images.openai.com/static-rsc-4/fjZgau-0G0e27fE7IFs\_ZxTL5CIzg9KwpOJNOtzdFFB4V\_nbuU\_fFIPPubYFixZLYYOS69SnE5WjW7oFjKBrUFBAJHEsmmQNjBs7IicNmWkxaoVpVnj6hdR\_APeyJeD53H94yoLxvX3JVlq8WaBffO7jWPmryep99k3W6-dgW-g?purpose=inline)



\[B2B Energy Management Dashboard (Factory Ops) by Adekola Durodola on Dribbble](https://images.openai.com/static-rsc-4/y5jS8fMyrSOqPoo-z5p5abX0tiopNlizl-xoOO3xB\_fMjF0QEl3VRUysjA9LmmwuoLL1yEyBKU146bcEa8KZWM2AAkiDpp95SZq85UlXilhfmXaGk0wqTbn\_jUEK9PXjWk8A2qzC3zfN7I0GYLyB\_nSNq3RUVZ\_kdK1epI4KyW4?purpose=inline)



14



Después de capturar, transportar, almacenar y analizar la información, llegamos a la parte más visible de la arquitectura: la capa de consumo.



Es aquí donde ponemos todo ese conocimiento al servicio de los usuarios.



Nuestra plataforma contará con una aplicación web que permitirá consultar las instalaciones fotovoltaicas, observar su estado operativo, visualizar las mediciones en tiempo real y analizar su comportamiento histórico.



Podremos disponer de mapas geográficos para localizar las instalaciones, consultar información del recurso solar y comparar el rendimiento entre diferentes sistemas.



También podremos generar alertas cuando se detecten condiciones anormales, como una pérdida de comunicación, una caída inesperada de producción o una desviación significativa respecto al comportamiento esperado.



Y, a medida que incorporemos modelos analíticos más avanzados, podremos desarrollar mecanismos de detección de anomalías y predicción.



Para construir esta capa seleccionamos React con TypeScript para la interfaz, Django y Django REST Framework para la comunicación con el backend, y Django Channels con WebSockets para las actualizaciones en tiempo real.



Es importante aclarar que no todas las decisiones tienen que ser automáticas. Algunas situaciones deben generar alertas para que un operador las evalúe, mientras que otras pueden dar lugar a automatizaciones controladas y autorizadas.



\## \*\*5. Los cuatro pilares transversales\*\*



Hasta ahora hemos recorrido las cinco capas, pero existe algo que debemos tener presente: una arquitectura no funciona correctamente solo porque cada componente haga su trabajo individual.



Necesitamos que todos puedan comunicarse, que el sistema sea confiable, que podamos mantenerlo y que la información sea correcta y esté protegida.



Por eso definimos cuatro pilares transversales.



\*\*Integración\*\*



Permite conectar dispositivos, protocolos, servicios, bases de datos y aplicaciones mediante interfaces y formatos compatibles.



\*\*Calidad del servicio\*\*



Busca garantizar disponibilidad, rendimiento, confiabilidad, seguridad y recuperación ante fallos.



\*\*Gestión de sistemas\*\*



Comprende el despliegue, configuración, mantenimiento, actualizaciones, supervisión y respaldo de la infraestructura.



\*\*Gobernanza del dato\*\*



Garantiza calidad, trazabilidad, procedencia, unidades, permisos, integridad y políticas de conservación de la información.



Estos pilares no son una etapa adicional del recorrido. Están presentes en todas las capas. Por ejemplo, la seguridad afecta tanto a los ESP32 como al broker, el backend, la base de datos y la aplicación web.



Si alguno de estos pilares falla, podemos terminar con datos incorrectos, dispositivos inaccesibles, servicios interrumpidos o decisiones basadas en información poco confiable.



\## \*\*6. La arquitectura tecnológica seleccionada\*\*



Una vez comprendido el funcionamiento conceptual, podemos presentar las tecnologías que materializan cada responsabilidad.



| Capa o función            | Selección                                  |

| ------------------------- | ------------------------------------------ |

| Adquisición               | ESP32                                      |

| Conectividad              | Wi-Fi                                      |

| Mensajería                | MQTT                                       |

| Broker                    | Mosquitto                                  |

| Ingesta                   | Python                                     |

| Backend y API             | Django + DRF                               |

| Almacenamiento            | PostgreSQL + TimescaleDB                   |

| Tiempo real               | Django Channels + WebSockets               |

| Procesos asíncronos       | Celery + Redis                             |

| Análisis                  | Python, NumPy, Pandas, SciPy, Scikit-learn |

| Interfaz                  | React + TypeScript                         |

| Mapas                     | Leaflet + OpenStreetMap                    |

| Monitoreo                 | Prometheus + Grafana                       |

| Proxy y TLS               | Caddy                                      |

| Contenedores y despliegue | Docker + Docker Compose                    |



La arquitectura se organiza como un monolito modular en el backend, con procesos especializados que pueden ejecutarse independientemente. Esto permite mantener una estructura coherente sin introducir complejidad innecesaria de microservicios.



\## \*\*7. Cierre: del dato a la decisión\*\*



En definitiva, el propósito de esta arquitectura es conectar el mundo físico de nuestras instalaciones fotovoltaicas con un entorno digital capaz de supervisarlo, comprenderlo y ayudarnos a gestionarlo.



Cada capa cumple una función específica, pero el verdadero valor aparece cuando todas trabajan juntas.



Un dato capturado en una instalación deja de ser simplemente una lectura eléctrica. Se convierte en información histórica, puede relacionarse con condiciones ambientales, alimentar indicadores de rendimiento, revelar anomalías y finalmente generar una alerta o respaldar una decisión.



\*\*Ese es el recorrido que queremos construir: desde la medición en campo hasta la toma de decisiones basada en datos.\*\*



\## \*\*Cómo presentaría visualmente la arquitectura\*\*



Mi recomendación es utilizar una diapositiva principal con las cinco capas apiladas y los cuatro pilares atravesándolas verticalmente. Después, dedicar una diapositiva a cada capa y explicar las tecnologías justo cuando aparezcan en el recorrido.



Así la audiencia entiende primero el concepto y luego la implementación. No se enfrenta a una lista de nombres técnicos sin saber para qué sirven.

