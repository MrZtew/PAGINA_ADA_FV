# Contrato de disponibilidad, estado y frescura

> **Estado: línea base normativa aprobada por DEC-024 (2026-12-08); no implementado.** Consume [semántica base](00-semantica-base.md) y [telemetría](01-telemetria.md). El indicador público de disponibilidad sigue **diferido** (`OPEN-008`) y la integración institucional externa permanece bloqueada hasta contar con su contrato/API (`G-4`, `DEC-012`); este contrato conserva los datos y separaciones necesarias para decidirlos después.

## 1. Principio

**Disponibilidad no es un único semáforo.** Se responden por separado:

| Faceta | Pregunta | No prueba |
|---|---|---|
| **Comunicación** | ¿Hay evidencia reciente de que el productor se comunica? | Que sensores o bus estén sanos, ni que el banco esté apagado. |
| **Operación** | ¿Qué se sabe del funcionamiento de dispositivo, equipo, bus y servicio? | Disponibilidad de servicio AC al usuario. |
| **Energía** | ¿Qué se conoce de batería, generación y consumo? | Energía realmente disponible sin modelo validado. |

Un `online=true` antiguo, un retained o un LWT NO se convierten en prueba de ninguna faceta.

## 2. Frescura

Por cada flujo y tipo de dato:

```text
antigüedad = instante_de_evaluación - observed_at (o fin de ventana)
fresco     = antigüedad <= umbral_aprobado
obsoleto   = antigüedad >  umbral_aprobado
desconocido = no hay observación utilizable o el reloj no permite calcularla
```

Reglas:

- La evaluación DEBE declarar instante y umbral.
- Los umbrales están **abiertos**: dependen de datos, eventos y consumidores (Q-012/Q-014).
- Heartbeat, `received_at`, retained y estado de sesión no sustituyen `observed_at`.
- Proyección atrasada no vuelve fresca la fuente.
- Reloj sin sincronizar se marca; no se corrige en silencio.

## 3. Vocabulario conceptual de estados

No es un enum aprobado.

| Estado | Significado |
|---|---|
| `fresh` | Observación dentro del umbral declarado. |
| `stale` | Existe dato pero superó el umbral. |
| `offline_hint` | Hay evidencia de pérdida de comunicación según regla; no prueba que el equipo esté apagado. |
| `degraded` | Existe evidencia de fallo o pérdida parcial en una rama. |
| `maintenance` | Intervención humana declarada y registrada. |
| `unknown` | Evidencia insuficiente. |
| `not_applicable` | La variable o faceta no corresponde al perfil/contexto. |
| `error` | Fallo conocido de consulta, dependencia o cálculo. |

No se usa `offline` como sinónimo de `stale`, `error` ni `not_applicable`. La presentación decide cómo mostrarlos; el contrato conserva su diferencia.

## 4. Energía y batería

- `SoC` es una fracción o porcentaje según unidad declarada; **NO es energía disponible**.
- Energía usable, autonomía o `SoH` solo PUEDEN publicarse con modelo, capacidad y supuestos validados y versionados.
- Carga/descarga y potencia requieren signo y frontera por perfil.
- El cambio de energía almacenada se separa de la generación y las pérdidas; no se atribuye todo a FV.
- Una alerta de batería es orientativa, no un diagnóstico definitivo ni una promesa de servicio.

## 5. Última actualización

La «última actualización» DEBE:

- indicar qué rama o dato representa (vivo, histórico, estado, heartbeat, proyección);
- usar el tiempo de observación cuando informa datos medidos;
- usar recepción/proyección solo con etiqueta explícita;
- mostrar antigüedad y frescura, no solo una fecha;
- no mezclar bancos o facetas en un único timestamp global.

## 6. Modos de consumo

Resumen, detallado y experto son modos de presentación **planificados**, no contratos actuales. Podrán mostrar distinta profundidad, pero no cambiar el significado canónico ni la autorización. La disponibilidad pública se decide en la capa de consumo con revisión de datos y seguridad.

## 7. Errores y degradación

- Fuente no disponible: devolver el último dato con `stale`/`unknown` y su antigüedad, nunca un valor inventado.
- Proyección caída: la vista lo declara; no bloquea ingesta.
- Institución caída: no detiene el núcleo (DEC-004).
- Permiso denegado: `forbidden` sin revelar existencia o valores.
- Error de cálculo: `error` con motivo acotado; no un cero.

## 8. No decisiones

Umbrales por flujo; fórmula y presentación pública; autonomía; capacidad usable; estados de carga; reglas de degradación; métricas de servicio; modos visuales.

## 9. Verificación futura

Heartbeat con observación vieja; retained antiguo; contador Modbus fallido; proyección atrasada; permiso denegado; reinicio; zona horaria; SoC sin modelo; banco en mantenimiento; institución caída sin afectar el núcleo.
