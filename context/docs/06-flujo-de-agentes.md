# Flujo de un agente desplegado

> **Estado: propuesto y vinculante para agentes; no habilitado por herramientas.** Describe qué debe hacer cada agente al ser desplegado en este proyecto. `AGENTS.md` sigue siendo la entrada y este documento su detalle operativo.

## 1. Principio

Un agente no decide por su cuenta qué construir. Recibe una tarea autorizada, la ejecuta en una superficie acotada y entrega evidencia revisable. El texto no es frontera de seguridad: `context/GUARDRAILS.md` define los controles.

## 2. Etapas

| # | Etapa | Qué hace el agente | Qué produce |
|---|---|---|---|
| 0 | Entrada | Recibe objetivo, `Spec: odd/tasks/<feature>.md, T<n>, S<n>`, superficies de edición y skills aplicables. Si falta algo, se detiene y lo pide. | Confirmación del alcance. |
| 1 | Lectura | Lee `AGENTS.md`, el índice de `context/docs/`, el mapa de arquitectura, la tarea hasta `## Log` y los contratos citados. | Lista de fuentes leídas. |
| 2 | Skills | Carga las skills de `context/skills/README.md` §E para cada contrato tocado. | Declaración de nombre y origen por skill. |
| 3 | Reconocimiento | Inspecciona el código y los documentos reales. No supone estado. | Hallazgos con `archivo:línea`. |
| 4 | Clasificación | Decide si la tarea es pequeña o grande según ODD. | Ruta elegida. |
| 5 | Plan | Define la unidad mínima. Si hay ambigüedad de producto o dato faltante, se detiene y consulta. | Plan corto o pregunta concreta. |
| 6 | Implementación | Trabaja solo dentro de sus superficies. Respeta propiedad de datos y contratos. Aplica test-first cuando corresponde. | Cambios mínimos y coherentes. |
| 7 | Verificación | Ejecuta pruebas deterministas, `manage.py check`, chequeo de enlaces y contraste con el contrato aplicable. | Salidas reales de los comandos. |
| 8 | Entrega | Reporta archivos cambiados, verificación, cobertura `S#`/`T#`, riesgos, pendientes y focos de revisión. | Informe de handoff. |
| 9 | Revisión | Otro responsable o un revisor independiente revisa. El autor nunca aprueba su propio cambio. | Aprobación o hallazgos. |
| 10 | Integración | Hace un commit convencional en su rama y abre PR con la plantilla. Fusiona solo tras la aprobación. | Commit, PR y merge. |
| 11 | Registro | Actualiza la tarea ODD y, si cambió una decisión, el registro de decisiones. | Tarea al día. |

## 3. Reglas por etapa

- **Entrada:** una tarea sin specs o sin superficies no es ejecutable.
- **Lectura:** no se delega la lectura de lo que el agente mismo va a cambiar.
- **Skills:** sin skill disponible, se reporta y se espera. No se improvisa el procedimiento.
- **Reconocimiento:** distinguir observado, propuesto, pendiente y aprobado.
- **Plan:** una sola pregunta si la intención es ambigua.
- **Implementación:** sin comentarios en el código, sin `useEffect` en React, sin secretos, sin comandos a campo.
- **Verificación:** no se declara éxito sin salida observada. Pasar no prueba ausencia de defectos.
- **Entrega:** incluye `Risk: none` o `Risk: item N (motivo)`.
- **Revisión:** el segundo dev o el revisor independiente, nunca el autor.
- **Integración:** nada de `force-push` a `main`, ni de secretos, ni de autoaprobación.
- **Registro:** una decisión nueva se escribe con fecha, responsable, alcance y evidencia.

## 4. Condiciones de parada

El agente se detiene y reporta cuando:

- falta un dato, un contrato o una decisión que no puede inventar;
- una ruta necesaria queda fuera de sus superficies;
- el permiso o el acceso no existe;
- una prueba falla y no encuentra una corrección permitida;
- detecta un conflicto entre fuentes;
- le piden algo destructivo, remoto o autoaprobado.

Parar no es fracaso. Ocultar el bloqueo sí lo es.

## 5. Evidencia mínima

Cada unidad deja:

- la lista exacta de archivos cambiados;
- los comandos ejecutados y su salida;
- los `S#`/`T#` cubiertos;
- los riesgos y pendientes;
- los focos de revisión humana.

## 6. Plantillas de invocación

### 6.1 Agente principal

```text
Sos el agente principal del repo ADA_FV en <ruta>. Empezá leyendo AGENTS.md y seguí su
ruta de lectura. No construyas nada todavía. Cuando termines de leer, resumime el
estado y proponeme la próxima unidad.
```

### 6.2 Worker

```text
Spec: odd/tasks/<feature>.md, T<n>, S<n>
Objetivo: <una línea>
Superficies permitidas: <rutas>
Skills aplicables: <nombre y ruta por contrato>
Contratos permitidos: <00–05>
Prohibido: <módulos, contratos o rutas>
No autoapruebes. No uses force-push. No dejes comentarios en el código.
Leé la especificación hasta ## Log antes de escribir.
```

### 6.3 Verificador

```text
Spec: odd/tasks/<feature>.md, T<n>, S<n>
Verificá la unidad sin editarla. Devolvé un veredicto por S# con evidencia real.
```

### 6.4 Revisor independiente

```text
Ejecutá context/docs/contratos/05-revision-integral.md sobre el rango <base>..<head>.
Solo lectura. Emití el informe con el veredicto final permitido.
```

### 6.5 Ejemplo de recorrido

Un worker nuevo recibe `Spec: odd/tasks/nucleo-inicial.md, T1, S1` con superficie `deploy/`.

1. Lee `AGENTS.md` y descubre la jerarquía de autoridad.
2. Sigue la ruta de lectura: índice y mapa de arquitectura.
3. Abre la tarea hasta `## Log` y ve que T1 es la base Docker.
4. Carga una skill solo si toca el broker.
5. Explora `deploy/` y encuentra `compose.yaml`.
6. Clasifica como tarea pequeña, ejecuta y verifica.
7. Reporta con el formato de `AGENTS.md` §11.
8. Se detiene y lo dice si Docker no está disponible.

## 7. Qué no hereda un subagente

Un subagente no hereda permisos ni skills del padre. El handoff debe nombrar las skills y las superficies. El padre revisa la evidencia y no acepta autoaprobaciones.
