# Seguridad y revisión integral

> **Estado: línea base de seguridad propuesta 0.1; ningún control está habilitado por esta documentación.** Las decisiones ya aprobadas se identifican como tales, pero no demuestran enforcement. Mosquitto y PostgreSQL no están implementados, Firebase/HiveMQ son provisionales y los guardrails permanecen especificados, no habilitados.

## Propósito

Esta carpeta define una base trazable para razonar sobre seguridad antes de construir o desplegar:

- identifica activos, actores, fronteras de confianza y amenazas;
- registra requisitos SEC, su origen, propietario propuesto y evidencia futura;
- contrasta esos requisitos con los contratos 00–04 y mantiene gaps explícitos;
- delimita los criterios mínimos de ciberseguridad para la futura página web (`TB-8`);
- exige una revisión independiente de coherencia y seguridad antes de aprobar contratos o habilitar controles.

No concede permisos, no cambia reglas de Firebase, no configura WiFi/Mosquitto/PostgreSQL/API y no selecciona algoritmos, umbrales, proveedores ni responsables. La seguridad es eje transversal por DEC-005; la frontera física sin comandos remotos está aprobada por DEC-008.

## Orden de lectura

1. [01 · Modelo de amenazas](01-modelo-amenazas.md): activos, actores, TB-1–TB-12 y TM-01–TM-20.
2. [02 · Registro de seguridad](02-registro-seguridad.md): SEC-001–SEC-023, contraste DEC-001–DEC-008 y decisiones humanas pendientes.
3. [03 · Cumplimiento de contratos](03-cumplimiento-contratos.md): matriz SEC × contratos 00–04 y gaps G-1–G-7.
4. [04 · Revisión del autor](04-revision-del-autor.md): verificación propia, **no independiente**; no sustituye T18.
5. [05 · Contrato de revisión integral](../contratos/05-revision-integral.md): independencia, criterios C1–C7, severidades, salida y frecuencia de revisión.
6. [05 · Informe de revisión (`RI-2026-12-08-C`)](05-revision-independiente.md): ejecución de C1–C7 sobre la base actual (`no apto` por `G-3`, `G-4`, `G-6`, con declaración de alcance e independencia).
7. [06 · Ciberseguridad de la página web](06-ciberseguridad-pagina-web.md): criterios propuestos `SEC-024`–`SEC-030` para HTTPS/cabeceras, sesiones, XSS/CSRF/CORS, bundle/caché, carga de PDFs y WebSockets (`TB-8`).

Para el contexto normativo se consultan también las [decisiones](../decisiones/registro-decisiones.md), las [preguntas abiertas](../preguntas-abiertas.md), los [contratos propuestos](../contratos/README.md), los [requisitos no funcionales](../arquitectura/08-requisitos-no-funcionales.md) y los [guardrails](../../GUARDRAILS.md).

## Vocabulario de estado

| Término | Significado |
|---|---|
| **Aprobado** | Existe una decisión humana registrada. No implica diseño completo, control habilitado ni evidencia operativa. |
| **Propuesto** | Requisito, modelo, corrección o contrato sometido a revisión; todavía no aprobado ni implementado. |
| **Abierto** | Falta una decisión humana, contrato o evidencia; un agente no puede cerrarlo por intuición. |
| **coherente** | El requisito no contradice las fuentes contrastadas y sus pendientes están reconocidos. |
| **gap** | Una regla aplicable está ausente o es insuficiente en el texto revisado. |
| **contradicción** | El texto es incompatible o ambiguo frente a una decisión vigente y requiere corrección acotada. |

En la matriz de cumplimiento, **✔** significa regla presente con sección; **P**, pendiente explícito con decisión/pregunta registrada; **—**, no aplicable; **G**, gap aplicable. Ninguno de esos símbolos certifica ejecución.

## Reglas de mantenimiento

- Toda referencia SEC, TM, TB, G, DEC, OPEN, Q, RNF o sección debe resolver a un identificador existente.
- Un cambio de SEC exige repetir el contraste de contratos y la revisión integral independiente.
- Un gap cambia a ✔ solo después de observar la regla incorporada en el contrato y citar `archivo:línea`.
- Un control cambia a habilitado únicamente con la configuración efectiva, casos permitido/denegado, evidencia independiente, comportamiento de fallo y restauración cuando aplique, según [GUARDRAILS](../../GUARDRAILS.md).
- Las decisiones de acceso Firebase, WiFi, integridad de aplicación, clasificación, cifrado de respaldos, autenticación institucional y aprobadores permanecen humanas.
- El revisor independiente informa **apto para construcción por unidades** o **no apto**; nunca sustituye la aprobación humana ni emite un contrato como «aprobado».
