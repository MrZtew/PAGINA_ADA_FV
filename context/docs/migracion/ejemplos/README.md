# Ejemplos tabulares de Firebase

> **Muestras de un único registro, no una exportación completa.** Se generaron desde `/vivo/BANCO_1` el 2026-12-08. Sirven para revisar la forma de los datos y el mapeo, no para afirmar que todos los bancos se comporten igual.

## Archivos

| Archivo | Filas | Columnas | Qué muestra |
|---|---:|---:|---|
| [`vivo-wide.csv`](vivo-wide.csv) | 1 dato + encabezado | 60 | El registro original tal como llega: todas sus claves en una fila ancha. |
| [`vivo-canonico-narrow.csv`](vivo-canonico-narrow.csv) | 31 | 15 | La misma muestra con **una fila por variable única**, después de colapsar aliases. |
| [`diccionario-columnas.csv`](diccionario-columnas.csv) | 60 | 8 | Cada clave de origen, su variable canónica, si es alias o metadato, tipo y estado de unidad. |

SHA-256 del JSON original: `6252c59921a4…` (prefijo; el hash completo está en la columna `payload_sha256` del formato narrow).

## Convenciones

- Codificación UTF-8, delimitador coma, encabezado en la primera fila.
- Valores numéricos sin reformatear.
- `unit` queda **vacía** en el narrow: no hay unidad confirmada.
- `unit_status` expresa la hipótesis por sufijo (`V`, `A`, `W`, etc.) o `desconocida`. Una hipótesis no es una unidad aprobada.
- `validity=unknown` y `method=unknown`: el prototipo no aporta flags de calidad.
- `device_id=UNKNOWN`: Firebase no trae un identificador de dispositivo.
- Los aliases no generan filas adicionales en el narrow; se documentan en el diccionario.

## Lo que estas tablas demuestran

- Una muestra original tiene **60 claves**, pero solo **31 variables únicas**: 27 campos son aliases.
- La fila ancha evita repetir metadatos; la narrow los repite en cada variable.
- Hay campos sin alias (por ejemplo `PV2_V`).
- Hay valores que no deben interpretarse solo por su nombre (`Load_PF`, `Tbat`, `bat_out_w`, `Estado`).

## Lo que no demuestran

- Cobertura de todos los bancos o variantes de firmware.
- Un esquema canónico aprobado.
- Unidades, signos o enums definitivos.
- Calidad o validez física de las mediciones.

Estas tablas se regeneran desde la muestra; no deben editarse a mano como si fueran datos nuevos.
