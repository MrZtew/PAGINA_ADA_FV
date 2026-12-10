# Esquemas de mensaje

> **Estado: propuesto. El sobre de la versión 1.0 queda fijado; el vocabulario sigue abierto.**

## Alcance

- `v1/telemetry.schema.json` define el sobre canónico y los objetos `measurement` y `event` con JSON Schema 2020-12.
- `v1/telemetry.example.json` es un ejemplo sintético válido.- `v1/variables.json`: diccionario de las 31 variables canónicas de la muestra de Firebase, con sus claves de origen y su unidad hipotética.
- Los nombres de campos del sobre son definitivos para la versión 1.0.
- El vocabulario de equipos (`variable_code`, `unit`, enums de estado) lo definen los perfiles. Sigue pendiente (`DEC-018`, `DEC-019`).

## Reglas

- Todo instante es UTC con sufijo `Z`.
- El código canónico de variable usa `snake_case` en minúsculas.
- La unidad de `variables.json` es una hipótesis por sufijo; ninguna está aprobada.
- Ausencia, nulo, no aplicable, desconocido e inválido se distinguen.
- Un valor `null` exige `null_reason`.
- Un cambio incompatible exige versión mayor nueva.
- El esquema no valida física ni plausibilidad.

## Verificación

Se valida el ejemplo contra el esquema con `jsonschema` antes de agregar o cambiar uno.
