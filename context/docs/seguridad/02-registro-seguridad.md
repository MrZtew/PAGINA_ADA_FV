# Registro de requisitos de seguridad

> **Estado: propuesta 0.1; ningún control habilitado.** Contrasta requisitos con decisiones y contratos. No demuestra implementación. Fuentes: [modelo de amenazas](01-modelo-amenazas.md), [cumplimiento](03-cumplimiento-contratos.md), [decisiones](../decisiones/registro-decisiones.md), [contratos](../contratos/README.md) y [GUARDRAILS](../../GUARDRAILS.md).

La columna «Contraste» compara el requisito con decisiones, preguntas, RNF, guardrails, texto vigente de contratos 00–04 y la propuesta web [06 · Ciberseguridad página web](06-ciberseguridad-pagina-web.md). **Coherente** no significa implementado; **gap** señala una ausencia acotada; **contradicción** señala texto incompatible o ambiguo frente a una decisión. Todos los roles son propuestos; los aprobadores son los 2 responsables por instrucción explícita (`DEC-026`, `Q-017`).

## 1. Requisitos

| ID | Requisito | Estado | Origen | Contraste | Sección de contrato | Rol propietario | Evidencia requerida |
|---|---|---|---|---|---|---|---|
| **SEC-001** | Mantener y versionar un modelo de amenazas con actores, fronteras, activos y supuestos revisados ante cambios. | **Propuesto** | DEC-005 | **coherente** | 05 §2 | Seguridad y arquitectura | Modelo fechado, versión y revisión humana registrada. |
| **SEC-002** | No exponer rutas de comando hacia dispositivos; denegar y registrar cualquier intento. | **Decidido (DEC-008)** | DEC-008 | **coherente** | 01 §6; 02 §2; 04 §1 | Campo y backend | Prueba de publicación denegada y registro sin secretos. |
| **SEC-003** | Mantener el núcleo independiente de la institución, con frontera anticorrupción. | **Decidido (DEC-004)** | DEC-004 | **coherente** | 03 §7 | Integración y backend | Simulación de institución caída sin detener el núcleo. |
| **SEC-004** | Identidad y credencial única por dispositivo; vínculo identidad–tema. | **Propuesto** | DEC-005; Q-002 | **coherente** | 00 §3; 02 §4 | Dispositivos y seguridad | Alta, rotación, revocación y prueba de credencial compartida. |
| **SEC-005** | Definir modo WiFi, custodia de claves y resistencia a AP no reconocido. | **Abierto** | Q-020 | **coherente** | 02 §10 | Red y seguridad | Modo aprobado y pruebas de asociación indebida. |
| **SEC-006** | Definir rutas y segmentación AP–LAN–broker–servicios. | **Abierto** | Q-020 | **coherente** | 02 §10 | Red | Diagrama de red y reglas permitidas/denegadas. |
| **SEC-007** | ACL de Mosquitto con mínimo privilegio y denegación por defecto. | **Propuesto** | DEC-002; DEC-005 | **coherente** | 02 §4 | Broker y seguridad | ACL versionada y pruebas permitido/denegado. |
| **SEC-008** | TLS y ciclo de vida de certificados. | **Propuesto** | DEC-005 | **coherente** | 02 §4 | Seguridad | Certificados, rotación y prueba de cliente sin TLS. |
| **SEC-009** | Gestión de secretos: custodia, rotación, revocación y no registro. | **Propuesto** | DEC-005; SEC-021 | **coherente** | 00 §7; 02 §8; 04 §7 | Seguridad | Inventario de secretos, rotación y logs revisados. |
| **SEC-010** | Integridad y autenticidad de aplicación de los mensajes. | **Decidido para v1 (`DEC-022`)** | Q-019; DEC-022 | **coherente** | 00 §8; 01 §2; 02 §§4,6 | Ingesta y seguridad | Pruebas de replay, colisión y `payload_sha256`. |
| **SEC-011** | Separación de roles y límites de recursos y tasa. | **Propuesto** | DEC-005; Q-021 | **coherente** | 02 §2; 04 §1 | Backend y operación | Roles por servicio y pruebas de límite. |
| **SEC-012** | Proyecciones públicas sin identificadores de red ni ubicación exacta. | **Propuesto** | Q-001 | **coherente** | 01 §5; 04 §§2,7 | Datos y backend | Consultas públicas sin IP, MAC, SSID ni ubicación. |
| **SEC-013** | Autorización de servidor por recurso; denegar acceso cruzado sin filtrar existencia. | **Propuesto** | Q-022 | **coherente** | 03 §7; 04 §§5,7 | Backend | Matriz rol/recurso/acción y pruebas 401/403/404, IDOR. |
| **SEC-014** | Clasificar los datos y decidir el acceso a Firebase. | **Abierto** | Q-001; OPEN-010 | **coherente** | 02 §8; 03 §6; 04 §7 | Gobernanza y seguridad | Clasificación aprobada y reglas de Firebase. |
| **SEC-015** | `/health` y errores sin topología ni metadatos internos. | **Propuesto** | Q-001 | **coherente** | 04 §§2,5 | Backend | Respuestas revisadas y pruebas de error. |
| **SEC-016** | Contrato institucional por flujo con dirección, fuente de verdad y minimización. | **Abierto (G-4)** | DEC-012 | **gap** | 03 §7 | Integración | Contrato oficial de la Universidad. |
| **SEC-017** | Autenticación institucional, autorización y ciclo de credenciales. | **Abierto (G-4)** | DEC-012 | **gap** | 03 §7 | Integración y seguridad | Mecanismo y credenciales definidos. |
| **SEC-018** | Intervención física con persona presente y registro de mantenimiento. | **Decidido (DEC-008)** | DEC-008 | **coherente** | 01 §6 | Campo | Procedimiento y registro presencial. |
| **SEC-019** | Administradores y aprobadores por especialidad; sin autoaprobación. | **Aprobado (`DEC-026`)** | Q-017 | **coherente** | 00 §13; 05 §2 | Gobernanza y seguridad | Instrucción explícita registrada y revisión del segundo dev. |
| **SEC-020** | Agentes sin escritura a campo y contenido no confiable tratado como dato. | **Propuesto** | DEC-008 | **coherente** | 02 §2 | Agentes y seguridad | Credenciales del agente y pruebas de inyección. |
| **SEC-021** | Dependencias e imágenes fijadas por versión exacta y digest. | **Decidido en regla (`DEC-023`)** | DEC-023 | **coherente** | 02 §8; 04 §7 | Suministro y seguridad | Lockfiles, digests y revisión SPDX. |
| **SEC-022** | Respaldos protegidos, con integridad y restauración ensayada. | **Propuesto** | Q-011; Q-015 | **coherente** | 01 §10; 02 §§6,10 | Datos y operación | Inventario, hashes y restauración limpia. |
| **SEC-023** | Auditoría de accesos y cambios sin secretos, con retención. | **Propuesto** | DEC-005 | **coherente** | 02 §7; 04 §7 | Seguridad y operación | Logs correlacionados y retención decidida. |

## 2. Contraste con decisiones

| Decisión | Lectura | Contraste |
|---|---|---|
| **DEC-001 / DEC-009 — PostgreSQL y TimescaleDB** | La elección de motor no define roles, credenciales, cifrado, backups ni restauración. TimescaleDB (`DEC-009`) usa la licencia `TSL`, aceptada por `DEC-027`, que no es OSI y por eso se contrasta con `DEC-006`; requiere pruebas de restauración compatibles. Deben cumplirse `SEC-009`, `SEC-011` y `SEC-022`. | **requiere registro de condición** |
| **DEC-003 — Documentación en español** | El idioma no altera identificadores técnicos ni autoriza incluir secretos, ubicaciones o datos reales en ejemplos. SEC-009, SEC-015 y SEC-023 son coherentes con esta decisión. | **coherente** |
| **DEC-004 — Independencia con conexión institucional** | La independencia está aprobada, pero cada flujo necesita contrato, autenticación, minimización y reconciliación. La ausencia se registra en G-4 y SEC-003/SEC-016/SEC-017. | **requiere registro de condición** |
| **DEC-005 — Seguridad transversal** | El modelo, el registro y la revisión integral operacionalizan documentalmente el eje. No convierten propuestas en controles habilitados ni sustituyen responsables. | **coherente** |
| **DEC-006 — Componentes open source sin licencias de pago** | Licencia y gratuidad no prueban seguridad ni integridad. La admisión exige versión, digest, SBOM y revisión de dependencias conforme a SEC-021; G-3 permanece abierto. | **requiere registro de condición** |
| **DEC-007 — Cuatro capas y pilares transversales** | Seguridad permanece transversal y no crea una quinta capa; M-08/M-09 concentran responsabilidades sin eliminar controles en cada frontera. SEC-001 y SEC-019 preservan esta organización. | **coherente** |
| **DEC-008 — Sin ruta remota; intervención física** | La frontera es obligatoria. 02 §2 fue corregido: el ESP32 no recibe comandos ni configuración remota. La intervención presencial necesita persona autorizada, alcance y registro; los aprobadores quedaron resueltos por `DEC-026`. | **coherente; requiere registro de condición** |
| **DEC-010 a DEC-016 — 5 s, descarte crudo, NTP/`boot_id`, retención** | Descartar crudo válido (`DEC-011`) exige cobertura completa antes de descartar y cuarentena acotada a 30 días (`DEC-016`) protegida con mínimo privilegio; la reprogramación en campo (`DEC-014`) sigue estrictamente `DEC-008`; el crudo largo plazo institucional (`DEC-012`) queda sujeto a `G-4` (`SEC-003`/`016`/`017`). | **coherente; requiere registro de condición** |
| **DEC-017 a DEC-019 — Repo GitHub privado institucional, placeholder Firebase** | Un repositorio privado de uso institucional con 2 devs y múltiples modelos exige cero secretos, exclusión verificada de `referencias/usb-prototipo/`, licencia propia en dominio público (`DEC-025`) y habilitación previa de `GUARDRAILS.md` §7 (`SEC-009`, `SEC-020`, `SEC-021`). | **requiere registro de condición** |
| **DEC-020 a DEC-032 — ADRs, contratos `00`–`04`, `G-3`/`G-6` cerrados en texto, stack y estructura** | Los contratos `00`–`04` quedan aprobados en su línea base normativa con `G-3` (digests `@sha256`) y `G-6` (TLS + credencial única + `payload_sha256` + `boot_id`/`sequence`) cerrados en texto. El stack Django/DRF, React/Vite y Celery/Redis no cambia los controles de seguridad; su enforcement real vive en CI, broker y BD. | **coherente; enforcement pendiente** |

## 3. Decisiones que la seguridad no puede cerrar

1. **Acceso Firebase:** clasificación, reglas, datos públicos y transición (Q-001, OPEN-010).
2. **WiFi/AP y red:** modo, claves, segmentación y reglas de la LAN (Q-020).
3. **Integridad de aplicación más allá de v1:** firma/HMAC por payload quedó diferida (`DEC-022`).
4. **Límites de tasa y tamaño:** valores concretos (Q-021).
5. **Autorización por recurso y roles:** modelo concreto de la API (Q-022).
6. **Respaldos y cifrado:** método, alcance, custodia y restauración (Q-011/Q-015).
7. **Aprobadores:** roles nominales y titulares de excepciones (Q-017, resuelto por `DEC-026`).
8. **Integración institucional:** contrato, dirección y autenticación (G-4, DEC-012).

## 4. Evidencia y reglas de mantenimiento

- Cambiar un SEC obliga a repetir el contraste y la revisión integral independiente.
- Un control pasa a «habilitado» solo con configuración efectiva y casos permitido/denegado observados.
- Este registro no sustituye pruebas, despliegue ni asesoría legal.
