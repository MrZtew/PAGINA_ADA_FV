# Contrato de API de lectura

> **Estado: línea base normativa aprobada por DEC-024 (2026-12-08); no implementado.** No existe backend objetivo desplegado. Django/DRF están decididos (`DEC-028`). Este contrato describe la interfaz de consulta de solo lectura, sus invariantes de seguridad y su cadena de suministro. No fija tablas internas, roles finales (`Q-022`) ni límites numéricos (`Q-021`).

## 1. Principios

- La API es **solo de lectura** para telemetría, estado, eventos, informes y biblioteca.
- No expone escrituras a dispositivos ni comandos (DEC-008).
- Cualquier intento de escritura o comando se deniega y se registra sin secretos (SEC-002).
- La autorización se aplica en el servidor; ocultar un botón no autoriza nada.
- El consumidor no accede a tablas internas ni a la representación física de almacenamiento.
- La fuente de verdad son los modelos de lectura de M-06, no `/vivo` de Firebase.
- Toda respuesta por banco o medición declara frescura, calidad y procedencia dentro de su alcance.

## 2. Versión y recursos

Prefijo conceptual versionado, por ejemplo `/api/v1/` (no aprobado). Recursos candidatos:

| Recurso | Función | Límite |
|---|---|---|
| `/banks` | Inventario de bancos autorizados. | No revela bancos no permitidos. |
| `/banks/{bank_id}` | Identidad, equipos y perfiles vigentes; el sitio y la ubicación solo si el campo está aprobado para esa audiencia (SEC-012). | No expone historiales internos completos. |
| `/banks/{bank_id}/observations` | Series por variable y periodo. | Filtros UTC, límite de rango, unidades y calidad. |
| `/banks/{bank_id}/events` | Eventos y alertas consultables. | Evento no es diagnóstico garantizado. |
| `/banks/{bank_id}/availability` | Facetas comunicación/operación/energía. | No promete servicio ni energía sin modelo. |
| `/banks/{bank_id}/reports` | Informes generados y metadatos. | Reproducibilidad y versión obligatorias. |
| `/equipment-profiles` | Biblioteca técnica autorizada. | Datasheets con revisión humana y licencia. |
| `/health` | Estado agregado del servicio, sin topología interna, IPs, hosts, rutas, versiones de dependencias ni identificadores de red (SEC-015). | No es salud de los bancos. |

Nombres y anidamiento finales **pendientes**.

## 3. Consulta

Parámetros mínimos conceptuales:

- `from`, `to`: instantes UTC, intervalo semiabierto.
- `variable`: código de perfil.
- `resolution` o `window`: solo valores soportados por el contrato.
- `bank_id`/`device_id`: identidad opaca.
- paginación por cursor, no por página mutable.
- `as_of` cuando exista consulta histórica de una proyección.

Límite de rango y página DEBE existir y devolver un error claro si se excede; no se trunca en silencio.

## 4. Sobre de respuesta

| Elemento | Regla |
|---|---|
| `data` | Valores o recursos; nunca campos internos no autorizados. |
| `contract_version` | Versión aplicada. |
| `meta.as_of` | Instante de la proyección. |
| `meta.freshness` | Estado y antigüedad por flujo, cuando aplique. |
| `meta.quality` | Dimensiones de calidad del dato. |
| `meta.provenance` | Versiones de perfil, configuración, modelo y ejecución. |
| `meta.pagination` | Cursor siguiente si existe. |
| `errors` | Código estable, mensaje acotado, campo afectado si es seguro. |

Unidades obligatorias en cada serie o medición. No se devuelve un número sin unidad y calidad contextualizada.

## 5. Errores

| Código HTTP | Uso |
|---|---|
| 400 | Parámetros inválidos. |
| 401 | Sin autenticación. |
| 403 | Identidad reconocida sin permiso; no filtra existencia ni valores. |
| 404 | Recurso inexistente o no revelable según la política de la API. |
| 409 | Conflicto de versión/estado de lectura, si se aplica. |
| 422 | Consulta sintácticamente válida pero no procesable. |
| 429 | Límite de tasa; indicar espera si se conoce. |
| 503 | Dependencia no disponible; indicar antigüedad del último dato si es seguro. |

Los códigos estables forman parte del contrato; el texto puede variar.

## 6. Compatibilidad

- Campos opcionales nuevos: versión menor.
- Eliminación, renombre, cambio de tipo, unidad o significado: versión mayor y deprecación documentada.
- Un consumidor DEBE ignorar extensiones desconocidas del sobre y NO DEBE interpretar enums desconocidos como conocidos.
- Se documentará con OpenAPI cuando exista la implementación autorizada; este contrato no crea el archivo.

## 7. Seguridad y privacidad

- Mínimo privilegio por rol; proyecciones públicas separadas de internas.
- No devolver datos de otro banco por manipular un ID.
- No incluir secretos, IPs internas, credenciales ni payloads completos.
- Ningún campo de red (IP, MAC, SSID, identificadores de AP) ni la ubicación exacta aparece en proyecciones públicas o respuestas de lectura sin aprobación explícita por campo y audiencia (SEC-012).
- Fijar límites de tasa y tamaño.
- Registros de auditoría sin datos sensibles.
- La lectura pública de Firebase se trata como exposición existente, no como modelo de permisos.
- Para el borde HTTP/navegador de la futura aplicación web (`TB-8`), aplican además los criterios propuestos en [06 · Ciberseguridad de la página web](../seguridad/06-ciberseguridad-pagina-web.md) (`SEC-024`–`SEC-030`).
- **Cadena de suministro y artefactos (`DEC-023`, `G-3`, `SEC-021`):** todo runtime, imagen de contenedor de API/proxy y dependencia de backend DEBE fijarse por versión exacta y digest `@sha256`, mantener lockfiles verificables y aprobar revisión de licencias/SPDX antes de admisión o despliegue (ver [10 · Entorno Docker](../arquitectura/10-entorno-docker.md)).

## 8. No decisiones

Framework, autenticación, OpenAPI final, nombres de rutas, paginación exacta, límites de tasa, campos públicos, indicador de disponibilidad, caché y autorización concreta. (El framework ya no está en duda: Django/DRF por `DEC-028`.)

## 9. Verificación futura

Contrato de esquema, permisos por banco, 403 sin filtración, unidades presentes, rango UTC, cursor estable, frescura declarada, ausencia de endpoints de escritura, compatibilidad de versiones, y que un fallo institucional no vuelva inoperante la lectura del núcleo.
