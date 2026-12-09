# Forma de tabla: ancha (compacta) vs estrecha (por métrica)

> **Estado: comparación propuesta; no decide el esquema físico.** Las cifras de peso derivan de una muestra real de `/vivo/BANCO_1` y de estimaciones de heap; los índices, WAL y compresión no están medidos. PostgreSQL y TimescaleDB están decididos, pero no implementados.

## 1. Terminología

| Nombre | Significado |
|---|---|
| **Ancha o compacta** | Una fila por muestra de banco, con muchas columnas: `PV1_V`, `PV1_I`, `Vbat`, `SOC`… |
| **Estrecha o larga** | Una fila por variable y muestra: `variable_code`, `value`, `unit`… |

Ambas son tablas relacionales. Cambia la forma de las filas, no el hecho de usar PostgreSQL.

## 2. Opción A: tabla ancha (compacta)

### Qué hace

Conserva una muestra completa como una unidad atómica.

```text
observation_wide
  observed_at        timestamptz
  bank_id            text
  device_id          text
  pv1_v              numeric
  pv1_i              numeric
  pv1_p              numeric
  vbat               numeric
  ibat               numeric
  soc_pct            numeric
  load_w             numeric
  ...
  quality_flags      jsonb   -- calidad por muestra o por grupo
  profile_version    integer
  PRIMARY KEY (device_id, observed_at)
```

Cada variable es una columna con su tipo. Los campos que no existen para un equipo quedan nulos.

### Operaciones típicas

| Operación | Cómo se resuelve |
|---|---|
| Última muestra de un banco | Una fila por `device_id` con índice descendente por tiempo. |
| Serie de una variable | `SELECT observed_at, pv1_v ...`; requiere índice temporal. |
| Comparación entre bancos | Filtrar columna y tiempo; puede haber muchas columnas leídas. |
| Replay de una muestra | Inserción idempotente por `(device_id, observed_at)` o mensaje. |
| Agregado de potencia | `continuous aggregate` o vista sobre la columna. |
| Nuevo campo de fabricante | Columna nueva o una extensión JSONB con migración. |

### Peso observado/estimado

- JSON original medido: **826 B** por muestra.
- Fila ancha tipada con ~31 columnas numéricas: **~300–400 B** estimados.
- Con 60 columnas: **~550–650 B** estimados.

A 8 bancos cada 5 s: **~44–76 GB/año** de heap, antes de índices.

### Ventajas

- Menos filas: ~50,5 millones al año frente a ~1.500 millones de filas estrechas.
- Lectura de una muestra completa en una sola fila.
- Índices y agregados por columna muy directos.
- Menor sobrecarga por metadatos repetidos.
- Buenos para dashboards de última muestra.

### Costos

- Esquema rígido: cada variable nueva exige migración o JSONB.
- Muchos nulos si los perfiles son heterogéneos.
- Calidad y unidad **por variable** necesitan columnas paralelas o JSONB.
- Retención por variable es difícil: la fila se conserva o se elimina entera.
- Extensiones de fabricantes se pierden o quedan en JSONB sin contrato.
- Cambiar tipo, unidad o significado de una columna requiere migración coordinada.

### Encaje con TimescaleDB

Hypertable por `observed_at`; compresión por columnas; `continuous aggregates` por columna relevante. La reducción de compresión en columnas de valores estables podría ser alta, pero **no está medida**.

## 3. Opción B: tabla estrecha (por métrica)

### Qué hace

Representa cada variable como una fila independiente.

```text
observation
  observation_id     bigint
  observed_at        timestamptz
  bank_id            text
  device_id          text
  variable_code      text
  value_num          numeric
  unit_code          smallint
  validity           smallint
  method             smallint
  profile_version    integer
  message_hash       bytea
  PRIMARY KEY (observed_at, observation_id)
  UNIQUE (message_hash, variable_code)
```

Cada fila tiene su unidad, calidad y método.

### Operaciones típicas

| Operación | Cómo se resuelve |
|---|---|
| Última muestra de un banco | Vista con `DISTINCT ON` o tabla de última instantánea materializada. |
| Serie de una variable | Índice por `(variable_code, observed_at)`. |
| Comparación entre bancos | Filtrar variable y tiempo; muy natural. |
| Calidad por variable | Columnas propias por fila. |
| Replay | Upsert por `(message_hash, variable_code)`. |
| Agregado | `continuous aggregate` por variable. |
| Nuevo campo | Nueva `variable_code`, sin migración de columnas. |

### Peso medido

- Una fila canónica en JSON: **191 B**.
- Muestra completa con 31 variables: **5.921 B** en JSON.
- Heap estimado: **76 B/fila**, ~2,36 KB por muestra, sin índices.

A 8 bancos cada 5 s: **~119 GB/año de heap** y **~299 GB/año en JSON**; los índices aumentan el heap.

### Ventajas

- Tolera equipos heterogéneos y campos de fabricante sin perder información.
- Unidad, signo, calidad y método por medición.
- Agregar variables no requiere migrar la tabla.
- Compresión por columna muy favorable si se ordena por dispositivo/variable/tiempo.
- Retención por clase o variable posible.
- Es la forma natural para análisis científico y series temporales.

### Costos

- Muchas más filas: ~31 por muestra.
- Metadatos repetidos en cada fila.
- Más trabajo de ingesta e índices.
- La última muestra requiere una vista o pivot.
- Deduplicar por variable es más complejo.
- El peso puede multiplicarse por 3–7 frente a la tabla ancha.

## 4. Comparación directa

| Atributo | Ancha (compacta) | Estrecha (por métrica) |
|---|---|---|
| Filas por muestra | 1 | 31 (medido) |
| Filas/año a 5 s, 8 bancos | ~50,5 M | ~1.565 M |
| Peso estimado anual | ~44–76 GB | ~119 GB heap / ~299 GB JSON |
| Equipos heterogéneos | Rígida o con JSONB | Natural |
| Calidad por variable | Difícil | Nativa |
| Agregar variable | Migración o JSONB | Nuevo código |
| Última muestra | Muy simple | Requiere vista |
| Serie de una variable | Columna | Fila indexada |
| Retención por variable | Difícil | Posible |
| Compresión Timescale | Buena por columnas | Potencialmente muy buena |
| Replay e idempotencia | Clave por muestra | Clave por variable/mensaje |
| Curva de migración | Esquema fijo | Código de perfiles |

## 5. Patrón híbrido

No es una tercera tabla: combina ambas.

- **Histórico canónico estrecho** como fuente de verdad.
- **Vista ancha materializada** para la última instantánea y dashboards.
- **Agregados continuos** por variable para hora/día/mes.
- Sin crudo a largo plazo (DEC-011).

Ventaja: conserva flexibilidad y calidad del histórico, y ofrece lectura rápida de la muestra completa.

Costo: dos representaciones que deben reconciliarse y reconstruirse.

## 6. Criterios de elección

| Si el proyecto prioriza… | Opción inicial |
|---|---|
| Dashboards de última muestra y métricas homogéneas | Ancha |
| Análisis científico, múltiples equipos y calidad por variable | Estrecha |
| Mínimo disco | Ancha |
| Evolución de esquema sin migraciones constantes | Estrecha |
| Compresión TimescaleDB a largo plazo | Estrecha, pendiente de medición |
| Simplicidad de ingesta y replay | Ancha |
| Retención selectiva por variable | Estrecha |

## 7. Recomendación propuesta

Para el proyecto tal como está definido:

1. **Histórico canónico estrecho** en TimescaleDB, con compresión y agregados continuos.
2. **Vista ancha materializada** para última instantánea y consumo.
3. **Sin crudo a largo plazo** en este sistema (DEC-011); el crudo histórico pertenece a la base institucional y se consulta por API (DEC-012). Cuarentena acotada para rechazos.

La razón es que las variables todavía no están todas definidas, los equipos son heterogéneos y la calidad por medición importa. La tabla ancha sola obligaría a migrar cada vez que aparezca un campo y perdería semántica por variable.

La contra: el volumen estrecho es del orden de 3–7 veces mayor. Antes de fijarlo, debe medirse la compresión real de TimescaleDB con estas columnas y el disco disponible del servidor.

> **Actualización 2026-12-08 (DEC-013, DEC-016, DEC-018):** el responsable definió que todos los nodos ESP32 convergerán a un modelo JSON común y que el esquema será uniforme entre todos los bancos (sin tablas distintas por banco), con retención de detalle a 5 s de **90 días** (ampliable a 1 año tras benchmark). Dado que **el modelo JSON definitivo aún puede cambiar (`DEC-018`)**, el esquema debe facilitar agregar nuevas variables/campos ("columnas") sin fricción ni migraciones destructivas: esto favorece un **histórico estrecho por métrica** (donde un nuevo campo no exige `ALTER TABLE`) o un **patrón híbrido** (histórico estrecho + vista ancha materializada, o tabla ancha base + columna `extensions jsonb` con migraciones ordenadas cuando un campo pase a columna fija). La decisión física final queda abierta hasta congelar el JSON y medir compresión.

**Esta recomendación no es una decisión aprobada.** La decisión queda abierta y depende del cierre del modelo JSON definitivo y de la medición de compresión y capacidad.
