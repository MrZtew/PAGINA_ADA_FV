# Contrato de semántica base

> **Estado: reglas base aprobadas mediante DEC-021 (2026-12-08) y regla de integridad v1 cerrada por DEC-022; no implementado.** Define vocabulario y reglas normativas comunes para los contratos de telemetría, MQTT, disponibilidad y API. No es un esquema de cable definitivo, no fija el formato exacto de clave de idempotencia ni las No decisiones de §12, y no demuestra capacidad operativa.

## 1. Propósito y precedencia

Fijar el significado mínimo de identidad, tiempo, valor, unidad, ausencia, calidad, procedencia, versiones y errores para que productores y consumidores no interpreten el mismo dato de maneras distintas.

Orden de autoridad ante conflicto:

1. Instrucción explícita del responsable humano.
2. `odd/tasks/fundacion-documental.md`, especificaciones `S#` vigentes.
3. Decisiones aprobadas en `docs/decisiones/registro-decisiones.md`.
4. Contratos aprobados.
5. Documentos de arquitectura, dominio e investigación.
6. Este contrato y documentos de apoyo.

Un conflicto se reporta; no se resuelve eligiendo silenciosamente la opción más conveniente.

Este contrato DEBE leerse junto con el [modelo conceptual](../dominio/modelo-conceptual.md), cuyas invariantes INV-01–INV-12 conserva, y con los [flujos del núcleo](../arquitectura/07-flujos-del-nucleo.md). Las preguntas sin evidencia permanecen en [preguntas abiertas](../preguntas-abiertas.md).

## 2. Términos normativos y versionado

| Término | Significado |
|---|---|
| **DEBE / NO DEBE** | Requisito obligatorio dentro del alcance del contrato. |
| **DEBERÍA / NO DEBERÍA** | Recomendación; su omisión exige una razón registrada. |
| **PUEDE** | Opción permitida, nunca obligatoria. |

La versión usa `MAYOR.MENOR`:

- Cambio **MENOR**: texto aclaratorio, ejemplo nuevo o campo opcional que no cambia el significado existente.
- Cambio **MAYOR**: eliminar, renombrar o reinterpretar un concepto; volver obligatorio lo opcional; cambiar unidades, signos, estados o compatibilidad.
- Un cambio MAYOR DEBE coexistir con la versión anterior y declarar migración antes de retirarla.
- Un consumidor DEBE rechazar o cuarentenar una versión desconocida; NO DEBE adivinar su significado.

## 3. Identidad

| Regla | Condición |
|---|---|
| **ID-01** | `bank_id`, `device_id`, `equipment_id` y `profile_id` son identificadores conceptuales distintos y opacos. |
| **ID-02** | Su formato (UUID, entero, texto) no está decidido; ningún consumidor DEBE derivar significado de su forma. |
| **ID-03** | Reemplazar un ESP32 o un equipo NO DEBE borrar ni reasignar la historia. Las asociaciones tienen vigencia. |
| **ID-04** | Reutilizar un identificador físico en otro contexto exige una asociación nueva y trazable; NO DEBE fusionar historias. |
| **ID-05** | La identidad declarada dentro del payload NO sustituye la identidad autenticada del transporte. |
| **ID-06** | Ocho bancos es el caso inicial, no un límite. Ningún contrato DEBE codificar un máximo no aprobado. |

## 4. Tiempo

| Concepto | Semántica |
|---|---|
| **Instante canónico** | UTC. Un valor con hora local y sin desplazamiento explícito es inválido. |
| **`observed_start_at` / `observed_end_at`** | Tiempo físico de la ventana observada, semiabierta `[inicio, fin)`. |
| **`sent_at`** | Emisión por el productor, cuando se conozca. |
| **`received_at`** | Recepción registrada por la ingesta. |
| **`persisted_at`** | Efecto durable registrado. |
| **`processed_at`** | Normalización, derivación o replay. |

Reglas:

- **T-01:** Cada campo DEBE declarar cuál de estos tiempos representa; no se infieren por nombre.
- **T-02:** `received_at` NO DEBE sustituir el tiempo de observación.
- **T-03:** Un heartbeat, reenvío, migración o replay NO DEBE renovar `observed_at` ni los límites de una ventana.
- **T-04:** Los timestamps de 13 dígitos observados en Firebase son compatibles con epoch Unix en milisegundos, pero la fuente de reloj y sincronización son desconocidas. Esa representación del prototipo NO es el formato de cable definitivo.
- **T-05:** Un timestamp implausible se conserva, se marca y se somete a la política de calidad/cuarentena. NO DEBE corregirse en silencio.
- **T-06:** Orden por tiempo de observación no equivale a orden de llegada; no existe orden global garantizado.

La representación de cable, la precisión y el comportamiento ante un reloj sin sincronizar quedan **abiertos** (Q-004, Q-005, OPEN-005).

## 5. Valores, unidades y signos

| Regla | Condición |
|---|---|
| **V-01** | Toda magnitud numérica DEBE tener unidad declarada por el contrato o el perfil. El sufijo del nombre no es evidencia suficiente. |
| **V-02** | Potencia y energía son magnitudes distintas: W frente a Wh. No se intercambian. |
| **V-03** | Cada variable DEBE declarar su frontera: DC, AC, almacenamiento u otra; no se deduce una conversión o un balance sin perfil y topología. |
| **V-04** | Signo y dirección (carga/descarga, importación/exportación) DEBEN provenir del perfil. **No hay polaridad por defecto.** |
| **V-05** | SoC es una fracción o porcentaje según se declare; **NO DEBE tratarse como energía disponible** sin un modelo validado. |
| **V-06** | Precisión, resolución y escala DEBEN declararse cuando afecten la interpretación. |
| **V-07** | Un valor DEBE acompañarse de su calidad; un número sin contexto no se convierte en medición válida por el hecho de ser numérico. |

El catálogo definitivo de unidades, los códigos de enum y las convenciones de signo quedan **abiertos** (Q-003, Q-006, OPEN-004). Los candidatos SI (W, Wh, V, A, Hz, °C) requieren aprobación del equipo; porcentaje frente a fracción sigue sin decidir.

## 6. Ausencia y estados del valor

| Estado | Significado | Regla |
|---|---|---|
| **Valor presente** | Existe un valor aplicable y legible. | Puede ser cero; cero no significa ausencia. |
| **Nulo explícito** | El contrato no proporciona valor y declara un motivo. | Distinto de cero. |
| **Campo ausente** | La clave no estaba en la entrada. | NO DEBE convertirse por omisión en cero ni en medición válida. |
| **No aplicable** | La variable no corresponde al equipo o contexto declarado. | Distinto de avería y de desconocimiento. |
| **Desconocido** | Hay evidencia insuficiente para asignar un valor. | Distinto de inválido. |
| **Inválido** | El valor existe pero no cumple las reglas conocidas. | Conserva la evidencia de por qué se rechazó. |

Un único campo de estado NO DEBE mezclar estas categorías con la calidad del modelo o la frescura.

## 7. Calidad y procedencia

Son dimensiones independientes; no se colapsan en un semáforo único.

| Dimensión | Valores candidatos | Regla |
|---|---|---|
| **Método** | medido, estimado | Una estimación declara su algoritmo y versión. |
| **Validez** | válido, inválido, desconocido | Se declara por variable o conjunto, con motivo. |
| **Consolidación** | provisional, final | Provisional puede cambiar por datos tardíos o reprocesamiento. |
| **Naturaleza** | real, simulado | Un dato sintético conserva esa naturaleza al normalizarse. |
| **Representación** | canónico, en cuarentena | El canónico conserva origen y hash; el crudo solo existe en cuarentena según DEC-011. |
| **Frescura** | derivada | Se calcula desde tiempos, reloj de evaluación y umbral; no se almacena como prueba. |
| **Versiones** | esquema, perfil, configuración, algoritmo, ejecución | Permiten explicar y reproducir un resultado. |

Procedencia mínima: tipo de origen, hash/linaje del original, adaptador/perfil aplicado, configuración vigente y versiones de algoritmo y esquema. Secretos, credenciales y payloads completos NO DEBEN aparecer en logs ordinarios.

## 8. Sobre común del mensaje: conceptos

Los nombres siguientes son **conceptuales**, no un esquema final:

- versión de contrato y tipo de mensaje;
- identidad de banco, dispositivo o alcance;
- referencia a la identidad autenticada del productor;
- identidad/correlación de la ocurrencia, cuando exista evidencia;
- tiempos de observación y recepción como mínimo;
- carga útil con variables tipadas, unidades y calidad;
- tamaño máximo, codificación y versión de esquema;
- error o motivo de rechazo, si corresponde.

Los campos obligatorios, nombres, tipos de cable y estructura del sobre pertenecen a [01 · Telemetría](01-telemetria.md) y [02 · MQTT](02-mqtt.md). Ambos tienen línea base aprobada por `DEC-024`, con el JSON definitivo aún abierto por `DEC-018`.

Para integridad y autenticidad v1 (`DEC-022`, `G-6`), se exige transporte TLS, credencial única por dispositivo, vínculo identidad-tema, `payload_sha256` en ingesta y deduplicación por `boot_id`/`sequence`. La firma/HMAC de aplicación queda diferida a fase posterior con riesgo residual registrado.

## 9. Admisión y errores

Estados conceptuales de admisión: `aceptado`, `rechazado`, `en_cuarentena`, `reintentable`, `conflicto`, `versión_no_soportada`, `perfil_desconocido` y `no_autorizado`.

- Un rechazo DEBE indicar motivo y alcance sin revelar información no autorizada.
- Cuarentena conserva evidencia solo si la política de seguridad, tamaño y retención lo permite.
- Un duplicado se absorbe por una regla de idempotencia; una misma clave con contenido distinto es un **conflicto** que se revisa, no una sobrescritura.
- Ningún estado implica entrega de extremo a extremo, commit en base ni recuperación garantizada.

## 10. Niveles de validación

| Nivel | Pregunta | Lo que no demuestra |
|---|---|---|
| Sintáctica | ¿Formato, tipos y campos obligatorios son válidos? | Significado físico o coherencia con el perfil. |
| Semántica | ¿Las unidades, enums, tiempos y relaciones son válidos para el perfil y la versión? | Que el sensor sea exacto o que el valor sea físicamente plausible. |
| Plausibilidad física | ¿El valor es posible bajo rangos y condiciones documentadas? | Calibración, exactitud ni causa de una anomalía. |

Un mensaje puede ser sintácticamente válido y físicamente imposible. NO DEBE etiquetarse como medición válida solo por superar el primer nivel.

## 11. Ejemplos sintéticos

Son ilustrativos, no el esquema final, y no representan datos reales del campus.

### Válido conceptualmente

```json
{
  "contract_version": "0.1",
  "message_type": "<tipo-pendiente>",
  "bank_ref": "<bank_id-opaco>",
  "observed_start_at": "2026-01-01T00:00:00Z",
  "observed_end_at": "2026-01-01T00:01:00Z",
  "received_at": "2026-01-01T00:01:04Z",
  "values": [
    {
      "variable": "<variable-de-perfil>",
      "value": 0,
      "unit": "<unidad-aprobada>",
      "quality": {"method": "measured", "validity": "valid", "consolidation": "provisional"}
    }
  ],
  "provenance": {"profile_version": "<version>", "config_version": "<version>"}
}
```

El cero es un valor presente. Los nombres y tipos definitivos no están aprobados.

### Inválidos conceptualmente

| Caso | Por qué es inválido |
|---|---|
| `"observed_at": "2026-01-01 00:00"` | Hora local sin desplazamiento; no es un instante UTC inequívoco. |
| `"power": 387` sin `unit` | Unidad implícita por el nombre del campo. |
| Campo `temperature` ausente convertido por el consumidor a `0 °C` | Ausencia sobrescrita como valor. |
| `"state": 5` interpretado como estado concreto sin diccionario | Enum inventado. |
| Heartbeat con `observed_at` actualizado y sin medición nueva | Fabricaría una observación inexistente. |
| `"soc": 80` presentado como `80 Wh` | SoC tratado como energía disponible. |

## 12. No decisiones explícitas

Este contrato NO decide:

- formato de cable, nombres finales de campos ni esquema JSON definitivo;
- clave de idempotencia, secuencia o `boot_id`;
- catálogo de unidades, enums, estados ni convenciones de signo;
- topics, QoS, retained, LWT, ACL o TLS;
- umbrales de frescura, retención o disponibilidad;
- muestreo fijo/adaptativo;
- configuración de TimescaleDB (la edición Community/TSL quedó aceptada por `DEC-027`);
- topología eléctrica de los bancos.

## 13. Insumos para aprobar la versión 1.0

1. Diccionario del firmware y perfiles de equipo.
2. Registros representativos con carga, descarga, FV, consumo y reinicios.
3. Fuente y sincronización de reloj.
4. Decisiones sobre unidades, enums, signos y clave de idempotencia.
5. Revisión de los responsables de campo, backend y seguridad.
6. Contrato de telemetría/MQTT que lo consuma.

## 14. Verificación futura

Cuando exista implementación autorizada, deberá comprobarse con fixtures:

- aceptación y rechazo por nivel de validación;
- hora local rechazada, unidad implícita rechazada y cero conservado como valor;
- ausencia, nulo, no aplicable y desconocido distinguidos;
- timestamps conservados en replay y heartbeat sin renovación;
- versión desconocida rechazada sin coerción;
- duplicado absorbido y conflicto cuarentenado;
- SoC nunca convertido a energía sin modelo válido.
