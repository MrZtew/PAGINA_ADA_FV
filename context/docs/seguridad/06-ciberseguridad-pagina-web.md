# Criterios de ciberseguridad para la página web (propuesta `0.1`)

> **Estado: propuesta `0.1` pendiente de aprobación humana; la UI sigue diferida (`DEC-007`, `OPEN-008`).** No selecciona framework frontend (`React`, `Vite`, `Next`, etc.) ni aprueba diseño visual. Define los requisitos mínimos de ciberseguridad que cualquier agente o desarrollador DEBE cumplir al construir el borde HTTP, proxy, autenticación y aplicación web de Aulas Sostenibles (`TB-8`).

## 1. Principio rector

Todo código que corre en el navegador (HTML, CSS, JS, mapas, gráficas) es **público y manipulable por el usuario**. Por tanto:

1. **La seguridad vive en el servidor y en el proxy**, nunca en validaciones ocultas del frontend (`SEC-013`).
2. **La página es de solo lectura hacia la telemetría y no tiene comandos a campo (`DEC-008`, `SEC-002`).**
3. **Ningún secreto, IP interna, topología o credencial puede viajar al navegador (`SEC-012`, `SEC-015`).**

## 2. Matriz de criterios web obligatorios (`SEC-024`–`SEC-030`)

| ID | Dominio | Regla exigible al construir | Amenaza que mitiga | Verificación mínima futura |
|---|---|---|---|---|
| **`SEC-024`** | **HTTPS/TLS y cabeceras HTTP** | Servir exclusivamente sobre HTTPS en producción (`HSTS`); aplicar `Content-Security-Policy` estricta (sin `'unsafe-inline'` ni `'unsafe-eval'` en scripts), `X-Content-Type-Options: nosniff`, `frame-ancestors 'none'` (o `X-Frame-Options: DENY`) y `Referrer-Policy` acotada (`strict-origin-when-cross-origin` o más restrictiva). | Interceptación en tránsito, inyección de scripts, clickjacking y MIME sniffing (`TM-21`). | Inspección automatizada de cabeceras HTTP en proxy/API y rechazo de scripts inline no autorizados. |
| **`SEC-025`** | **Autenticación y sesiones web** | Separar rutas públicas (sin login) de vistas autenticadas (`Q-022`). Si hay sesión basada en navegador, usar cookies con `HttpOnly`, `Secure` y `SameSite=Lax/Strict`; **prohibido guardar tokens privilegiados en `localStorage` o `sessionStorage`**. Expiración acotada e invalidación efectiva al cerrar sesión o rotar privilegios. | Robo de sesión por XSS, persistencia indebida de credenciales y escalada de privilegios (`TM-21`). | Pruebas de cookies, expiración, revocación y acceso 401/403 sin filtración. |
| **`SEC-026`** | **Prevención de XSS y datos no confiables** | Renderizar telemetría, nombres de bancos/equipos, alertas, errores y texto extraído de PDFs **siempre como texto escapado**. Prohibido usar `innerHTML`, `dangerouslySetInnerHTML`, `eval` o renderizado HTML crudo de entradas externas o de usuario. | XSS almacenado o reflejado desde metadatos, alertas o datasheets (`TM-21`). | Pruebas con payloads XSS sintéticos en nombres, notas y salidas extraídas; reglas de linter prohibiendo sinks inseguros. |
| **`SEC-027`** | **CSRF y CORS estricto** | Toda operación con estado (login, logout, carga de PDFs/fichas, preferencias o acuse de alertas cuando exista) exige protección CSRF (`SameSite` + token/verificación de `Origin`). `CORS` debe usar **allowlist explícita** de orígenes de la aplicación; prohibido `Access-Control-Allow-Origin: *` combinado con credenciales. | Peticiones falsificadas desde sitios de terceros y lectura cruzada no autorizada (`TM-21`, `TM-24`). | Pruebas de petición sin token CSRF o desde origen no permitido rechazadas (`403`). |
| **`SEC-028`** | **Cero secretos en cliente y control de caché** | Prohibido incrustar en el bundle frontend claves de API privadas, secretos JWT, URLs internas, credenciales Mosquitto/PostgreSQL o endpoints administrativos. El navegador **nunca** se conecta directo a PostgreSQL ni al broker Mosquitto objetivo. Respuestas autenticadas o con datos restringidos devuelven `Cache-Control: no-store`. | Exposición en código público/bundle (`DEC-017`) y fuga en cachés compartidas (`TM-23`). | Escaneo de secretos sobre el artefacto compilado (`dist/`/`build/`) y verificación de `Cache-Control`. |
| **`SEC-029`** | **Carga segura de PDFs/datasheets (`DEC-019`)** | Cuando se habilite subir PDFs técnicos propios: validar tamaño máximo, tipo real (*magic bytes*, no solo extensión `.pdf`), almacenar fuera de la raíz web pública con nombre opaco, procesar extracción/OCR en entorno aislado sin ejecutar JavaScript/objetos embebidos del PDF, y exigir revisión humana antes de activar un perfil (`biblioteca-tecnica-y-datasheets.md`). | Carga de archivos maliciosos, RCE/SSRF en parsers PDF o envenenamiento de perfiles (`TM-22`). | Pruebas de archivo falsificado, límite de tamaño excedido, aislamiento del parser y perfil pendiente de aprobación. |
| **`SEC-030`** | **Tiempo real (WebSockets/SSE) y abuso (`Q-021`)** | Si la página usa WebSockets o SSE: autenticar en el *handshake*, validar `Origin`, limitar conexiones simultáneas y tasa por usuario/IP (`Q-021`), y enviar únicamente proyecciones filtradas por permisos de servidor (`M-06`), sin exponer campos de red (`SEC-012`). | Denegación de servicio, agotamiento de conexiones y suscripción no autorizada a otros bancos (`TM-24`). | Pruebas de límite de conexiones/tasa (`429`), `Origin` inválido rechazado y aislamiento entre roles. |

## 3. Controles heredados que ya aplican a la página

Además de `SEC-024`–`SEC-030`, la capa web debe respetar lo ya decidido y especificado en contratos y seguridad:

- **Solo lectura y cero control remoto (`DEC-008`, `SEC-002`):** no existen formularios, botones ni endpoints web que envíen comandos o programación a inversores/ESP32.
- **Minimización pública (`SEC-012`, `04-api-lectura.md` §7):** vistas sin autenticación no muestran IP, MAC, SSID, identificadores de AP ni ubicación exacta sin aprobación por campo y audiencia (`Q-001`).
- **Errores y salud opacos (`SEC-015`, `04-api-lectura.md` §§2, 5):** `/health` y mensajes de error en UI/API no revelan stacktraces, versiones de librerías, rutas internas ni existencia de recursos prohibidos (`403`/`404` consistentes).
- **Cadena de suministro frontend (`DEC-023`, `SEC-021`):** dependencias JS/CSS fijadas con lockfile verificable, revisión SPDX/licencias y sin scripts de terceros externos sin verificación de integridad (`SRI`) o empaquetado local.

## 4. Decisiones humanas abiertas para habilitar la etapa web

Antes de construir la página en producción siguen pendientes:

1. **Roles y modelo de acceso (`Q-022`):** qué ve exactamente el modo público sin login vs. investigador/experto/administrador.
2. **Proveedor/mecanismo de autenticación (`Q-022`):** cuentas locales vs. identidad institucional universitaria (SSO/OAuth2/OIDC si aplica).
3. **Límites de tasa y tamaño (`Q-021`):** cuotas por IP/usuario y tamaño máximo de PDF permitido.
4. **Clasificación final de ubicación/mapa (`Q-001`):** qué nivel de detalle geográfico de los bancos es público.
5. **Aprobación de este documento:** por los 2 responsables (`DEC-026`), con foco en frontend, backend y seguridad.
