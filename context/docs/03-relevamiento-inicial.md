# Relevamiento inicial del equipo

> **Fuente:** formulario de 25 respuestas y corrección posterior del responsable. Este documento normaliza el significado; no sustituye los artefactos técnicos pendientes.

## Decisiones y estado declarado

| Área | Respuesta consolidada | Estado |
|---|---|---|
| Base actual | Firebase Realtime Database con datos históricos declarados como reales | Confirmado por inspección acotada; procedencia histórica aún por documentar |
| Bancos | Las ocho instalaciones no están implementadas todavía; podría haber más bancos y equipos distintos | Contexto declarado; no diseñar con el número ocho como límite rígido |
| Normalización | La intención es que distintos equipos entreguen los datos en una estructura común | Objetivo aprobado como intención; contrato y adaptadores pendientes |
| Broker actual | HiveMQ actúa como placeholder | Declarado; configuración no inspeccionada |
| Broker objetivo | Mosquitto está decidido y **no implementado** | Aprobado en el relevamiento; corrección explícita posterior |
| Base objetivo | PostgreSQL es decisión aprobada | Aprobado en el relevamiento |
| TimescaleDB | No fue confirmado al aprobar PostgreSQL | Pendiente de evaluación separada; **posteriormente adoptado por DEC-009**, con TSL aceptada (DEC-027) |
| UI/UX | La página existente es solo referencia; el dashboard se diseñará desde cero más adelante | Presentación diferida; no bloquea el núcleo documental |
| Disponibilidad pública | Se definirá con la capa de presentación | Diferida; el núcleo sí debe conservar frescura, calidad y procedencia |
| Equipo | Tres ingenieros; dos desarrolladores responsables máximos | Declarado |
| Responsabilidad actual | El participante que respondió se orienta a backend e infraestructura | Declarado |
| Repositorio | GitHub, todavía por crear; trabajo paralelo mediante ramas | Intención declarada; visibilidad y gobierno pendientes |
| Documentación | Español | Aprobado en el relevamiento |
| Despliegue | Docker en un servidor de la Universidad | Intención declarada; arquitectura de despliegue pendiente |
| Licencias | Componentes *open source*, sin licencias de pago | Restricción declarada; licencia del propio proyecto pendiente |
| Base institucional | El proyecto debe conectarse con ella y mantener independencia; la Universidad conserva los datos crudos y los expone por API (DEC-012) | Requisito declarado; dirección, contrato, autenticación y acceso pendientes |
| Seguridad | Eje transversal de implementación y ciberseguridad | Requisito declarado |
| Dron y mapa 3D | Proyecto y permisos aparte; presentación posterior | Fuera del núcleo actual |

## Adquisición y operación

- La prioridad entre fidelidad, consumo, latencia y simplicidad todavía no está definida.
- El consumo no está medido. La influencia de radiofrecuencia es una hipótesis de trabajo, no un presupuesto energético.
- Cada ESP32 tendría un AP cercano y adaptación física a su banco. El enlace inalámbrico termina en ese AP; desde allí, la comunicación continúa **por cableado/LAN de la Universidad**. No se utiliza internet satelital.
- La conectividad se describe como buena, con saturación y desconexiones ocasionales.
- Se considera una SD para conservar datos no enviados y diseñar recuperación tras caídas.
- Las alarmas no son de máxima urgencia operativa, pero interesa no perderlas. Su presentación puede esperar; su durabilidad y semántica pertenecen al núcleo.
- La sincronización temporal actual es desconocida y debe investigarse en firmware y datos.
- Los dispositivos se programan únicamente de forma física y presencial. Los agentes no tienen canal remoto de escritura o comandos: trabajan con la telemetría y el estado recibidos mediante Mosquitto.

## Aclaración sobre retención

«Retención» significa **cuánto tiempo se conserva cada clase de dato antes de agregarlo, archivarlo o eliminarlo**. Por ejemplo: muestras crudas, registros por minuto, histogramas, agregados horarios y eventos.

La propuesta del PDF —minuto durante 90 días y agregados a largo plazo— queda **sin decidir**. Primero deben definirse necesidades científicas, recuperación, privacidad, almacenamiento y costo operativo.

## Artefactos todavía necesarios

1. Firmware ESP32 y diccionario actual de campos.
2. Configuración sanitizada de HiveMQ y componentes que escriben en Firebase.
3. Exportaciones JSON acotadas y representativas, sin IPs ni datos sensibles.
4. Datasheets y mapas de registros de los equipos.
5. Convenciones de unidades, signos, enums, timestamps y reinicios diarios.
6. Información del servidor universitario y de la plataforma institucional.
7. Decisión sobre visibilidad del repositorio y licencia del proyecto.

## Interpretación para la arquitectura

El núcleo debe diseñarse para **varios bancos y adaptadores por equipo**, con un modelo canónico versionado y conservación del payload original cuando sea necesario para auditoría. La uniformidad buscada no debe obligar a descartar campos propios de un fabricante.

La presentación se difiere, pero no se difieren los fundamentos que hacen interpretables los datos: identidad, tiempo, unidades, signos, calidad, procedencia, deduplicación y recuperación.
