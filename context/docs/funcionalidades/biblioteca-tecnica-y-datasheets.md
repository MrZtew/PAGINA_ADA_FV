# Biblioteca técnica y datasheets

> **Estado: planificación.** No existe extractor, repositorio documental, perfil aprobado ni revisión automática. La extracción de PDF en español/inglés y OCR son candidatos; toda ficha usable requiere revisión humana.

## Usuario y problema

Personas técnicas, investigadoras y responsables de integración necesitan consultar qué declara el fabricante para un modelo y revisión concretos, y aplicar esa información a equipos instalados sin confundir ambos planos. También necesitan reutilizar configuraciones sin perder historia. El problema es extraer tablas y campos técnicos con procedencia, idioma y unidad verificables, sin completar ausencias ni inventar conversiones.

## Estado actual

Faltan datasheets, mapas de registros y perfiles suficientes según Q-003/Q-005/Q-006. La arquitectura delimita perfiles por fabricante/modelo/revisión y conservación de extensiones, pero no hay biblioteca implementada ni extractor elegido. El material del prototipo es referencia no analizada, no evidencia de un perfil definitivo ni autorización para publicar documentos.

## Propósito, objetivos iniciales y no objetivos

**Propósito:** gestionar documentos técnicos y fichas estructuradas candidatas con trazabilidad a fabricante, modelo, revisión, documento, página/tabla/columna, idioma y revisión humana.

**Objetivos iniciales:** separar activo documental de instalación física; versionar perfiles y clones; proponer extracción de PDF con texto en español/inglés; seleccionar explícitamente columnas STC/NOCT; conservar ausencias; y usar OCR solo cuando sea necesario.

**No objetivos iniciales:** elegir OCR/parser/stack, aprobar datos sin persona revisora, fusionar revisiones, activar configuraciones automáticamente, escribir dispositivos, publicar documentos sin licencia, derivar parámetros ausentes ni crear ecuaciones arbitrarias.

### Identidades y versionado

- **Perfil fabricante/modelo/revisión:** describe capacidades, variables, tablas y convenciones declaradas para una clase concreta de equipo. Fabricante, modelo y revisión son atributos independientes; una revisión nueva no se mezcla con la anterior.
- **Equipo/instalación física:** activo identificado y asociado a un banco/sitio durante una vigencia. Puede tener número de serie u otros metadatos autorizados, configuración y reemplazos propios. Que use un perfil no convierte ese perfil en su instalación ni prueba que todos los campos apliquen.
- **Clon de configuración:** copia una versión como borrador nuevo, conserva referencia al origen, autor, fecha, motivo y diferencias. Nunca sobrescribe el historial ni cambia retroactivamente observaciones, ni se activa/asocia a instalaciones sin revisión y permiso explícitos.

## Entradas y procedencia

| Entrada | Procedencia requerida | Cautela |
|---|---|---|
| PDF/documento original | Fuente, fabricante, título, modelo/revisión, idioma declarado/detectado, fecha del documento, versión, licencia y hash/identificador cuando aplique. | Un PDF similar no prueba correspondencia con el equipo; no se publica sin derechos/clasificación. |
| Texto y tablas extraídos | Página, tabla, fila/columna, encabezados, notas al pie, unidad y versión del extractor. | Extracción candidata puede perder celdas, superíndices, signos o notas; requiere revisión. |
| PDF escaneado | Imagen/página y evidencia de que no hay texto utilizable o este es insuficiente. | OCR solo si es necesario; su salida conserva método y confianza, sin presentarse como texto original. |
| Contenido español/inglés | Idioma por documento/sección y términos originales junto con normalización candidata. | No traducir unidades, nombres de columnas o condiciones sin conservar original y equivalencia revisada. |
| Perfil vigente y mapas | Versión, fuente, aprobación, capacidades, variables y extensiones del fabricante. | Perfil no se deduce de aliases ni de una instalación concreta. |
| Instalación y vigencia | Equipo físico, banco/sitio, perfil asociado, configuración, fechas y bitácora humana. | Reemplazo/reasignación conserva historia; no reescribe fabricante/modelo/revisión del equipo anterior. |
| Revisión humana | Persona, fecha, alcance, decisiones, correcciones, evidencia y estado aprobado/rechazado. | Aprobar una ficha no valida experimentalmente el equipo ni autoriza despliegue. |

## Salidas, unidades, incertidumbre y calidad

| Salida | Contenido mínimo | Reglas de calidad |
|---|---|---|
| Registro documental | Documento, procedencia, idioma, revisión, hash/versión, derechos de uso y relación con fabricante/modelo/revisión. | Original inmutable bajo la política aprobada; correcciones crean metadatos/versiones, no sustituyen evidencia. |
| Ficha técnica candidata | Campo original y canónico propuesto, valor, unidad, condición de ensayo, página/tabla/columna, idioma, extractor/versión y estado de revisión. | Valor y unidad se copian con fidelidad; confianza de extracción no equivale a exactitud del fabricante ni incertidumbre del instrumento. |
| Condiciones STC/NOCT | Valores separados por condición, columna elegida explícitamente y fuente exacta. | No mezclar potencia STC con coeficientes NOCT en una ficha sin etiquetar; no elegir la columna «más conveniente» ni convertir entre condiciones mediante ecuaciones no aprobadas. |
| Campos ausentes | Valor vacío/ausente con motivo: no presente en documento, no extraído, no aplicable o pendiente de revisión, según contrato. | Nunca cero, false, valor típico o inferencia de otro modelo. «No aplicable» exige evidencia, no simple ausencia. |
| Perfil/clon versionado | Origen, nueva versión/borrador, diferencias, autor, motivo, revisión y asociaciones con vigencia. | Historial preservado; clonar no activa, instala ni reescribe observaciones. |
| Resultado de revisión | Aprobación acotada, rechazo o correcciones con comentarios y evidencia. | Sin revisión humana, la ficha permanece candidata y no alimenta contratos operativos validados. |

Las unidades deben conservarse exactamente y normalizarse solo mediante contrato revisado. La incertidumbre de medición del fabricante, si no consta, queda desconocida; la confianza OCR/extracción se reporta aparte y nunca se convierte en tolerancia eléctrica.

## Invariantes de dominio utilizadas

- **INV-01/INV-02:** fabricante/modelo/revisión, equipo, instalación y banco son identidades distintas; perfiles heterogéneos conservan extensiones e historia.
- **INV-03:** cada dato extraído conserva documento, ubicación, método, versión y revisión humana.
- **INV-04/INV-05:** vigencias de perfiles/asociaciones no reescriben observaciones ni tiempos históricos.
- **INV-06/INV-07/INV-08:** unidades, condiciones STC/NOCT, ausencias, validez y procedencia no se confunden.
- **INV-10:** configuraciones y clones reproducibles mediante versiones y diferencias.
- **INV-12/DEC-008:** aprobar o clonar un perfil no programa dispositivos ni habilita comandos remotos.

## Contratos y permisos requeridos

Se necesitan contratos para documento, extracción/candidato, ficha técnica, perfil, condición de ensayo, revisión humana, clon/versionado y asociación con instalación. Deben declarar identidades, idioma, unidades, ausencias/no aplicabilidad, procedencia, compatibilidad, retención, derechos de uso, correcciones y estados de aprobación. La selección de herramienta OCR/parser es posterior a requisitos y pruebas representativas.

Los permisos separan lectura, carga documental, extracción, edición de borradores, clonación, revisión/aprobación y asociación a instalación. La persona que extrae no queda automáticamente autorizada para aprobar. Documentos con licencia, series, ubicación u otros metadatos sensibles requieren clasificación. Ningún permiso de biblioteca otorga escritura en campo; toda programación es humana, física, presencial y documentada.

## Comportamiento por estado

| Estado | Comportamiento funcional requerido |
|---|---|
| `normal` | Documento o ficha disponible con procedencia y estado de revisión; si es candidato no aprobado, se etiqueta como tal y no como configuración validada. |
| `loading` | Carga, extracción u OCR en curso; no publica campos parciales como ficha completa ni confirma revisión. |
| `empty` | Documento sin texto utilizable, tabla/campo ausente o biblioteca sin coincidencias; se distingue cada causa y se deja vacío, no cero. |
| `stale` | Existe una revisión/documento posterior o la ficha superó la vigencia definida; se conserva la versión histórica y se exige revisar antes de nuevo uso operativo. |
| `offline` | Almacenamiento documental o servicio de extracción no disponible; no se inventa contenido ni se afirma que la ficha quedó persistida/aprobada. |
| `error` | PDF corrupto, tabla ambigua, OCR fallido o conflicto de versión; se conserva motivo y original, sin rellenar campos ni elegir columnas por inferencia. |
| `forbidden` | Niega documento, metadatos, edición, aprobación o asociación fuera de permiso sin filtrar contenido protegido ni existencia restringida. |

## Fallos y recuperación

- **PDF sin texto:** comprobá primero si existe capa de texto utilizable; solo entonces proponé OCR. Si falla, conservá páginas afectadas y campos vacíos para transcripción/revisión humana.
- **Tabla bilingüe o ambigua:** conservá texto original, idioma y candidatos de mapeo; no fusiones traducciones ni valores hasta revisión. Una extracción nueva genera versión y diferencias.
- **STC/NOCT o columnas múltiples:** conservá todas las columnas pertinentes y su condición; bloqueá la selección hasta que una persona elija y justifique la aplicable. No conviertas con fórmulas arbitrarias.
- **Extracción incompleta/conflictiva:** marcá los campos afectados, no el documento entero como válido; reintentá con extractor versionado o corrección humana sin borrar el intento anterior.
- **Clon o edición fallida:** no modifiques la versión origen; reintentá el borrador de forma idempotente y resolvé conflictos por versión explícita, sin sobrescritura silenciosa.
- **Documento sustituido o retractado:** registrá nueva versión/estado y vigencia; las asociaciones y observaciones históricas conservan el perfil usado entonces, con revisión de impacto si procede.

## Escenarios de aceptación

1. **Modelo frente a instalación:** dado un perfil fabricante/modelo/revisión usado por dos equipos en bancos distintos, cuando se consulta, entonces el perfil común y cada asociación física/vigencia permanecen separados.
2. **Reemplazo físico:** dado un equipo sustituido por otra revisión, cuando se actualiza la instalación, entonces la asociación anterior conserva su vigencia y las observaciones históricas siguen vinculadas al equipo/perfil original.
3. **Clon con historia:** dada una configuración aprobada, cuando se clona, entonces se crea borrador con origen, diferencias, autor y motivo; el original y sus asociaciones no cambian ni el clon se activa automáticamente.
4. **PDF español/inglés:** dados documentos con texto en ambos idiomas, cuando se extraen, entonces cada campo conserva idioma, término original y fuente; una normalización/traducción candidata requiere revisión.
5. **Selección STC/NOCT:** dada una tabla con columnas STC y NOCT, cuando se completa una ficha, entonces la columna y condición elegidas quedan explícitas y revisadas, sin mezclar valores ni derivar conversiones arbitrarias.
6. **Campo ausente:** dado un PDF sin coeficiente o valor solicitado, cuando termina la extracción, entonces el campo queda vacío con motivo y no se copia de otro modelo ni se asigna cero.
7. **OCR condicionado:** dado un PDF con texto fiable, cuando se procesa, entonces no se invoca OCR; dado un escaneo sin texto útil, OCR se marca como método y toda salida exige revisión humana.
8. **Sin revisión o sin permiso:** dada una ficha extraída no revisada o una persona sin aprobación, cuando intenta habilitar un perfil, entonces permanece candidato/no aprobado o se devuelve `forbidden`, sin efecto en instalaciones o dispositivos.

## Telemetría y evidencia requeridas

Registrá sin contenido protegido innecesario: documentos y versiones, páginas procesadas, método/versión de extracción, campos detectados/ausentes/conflictivos, idioma, necesidad y resultado de OCR, selección de tabla/columna, correcciones, revisiones humanas, clones/diferencias, errores/reintentos y cambios de asociación. Las métricas de confianza deben conservar su origen y no confundirse con exactitud técnica.

Para aprobar se necesita un corpus representativo autorizado de PDFs con texto y escaneados, español/inglés, tablas STC/NOCT, notas y campos ausentes; referencias transcritas/verificadas por personas; criterios de fidelidad; licencias; inventario de equipos/revisiones; y matriz de aprobadores. No se afirma cobertura ni precisión de extracción sin esa evaluación.

## Preguntas abiertas y bloqueos de aprobación

- **Q-003/Q-005/Q-006/OPEN-004:** diccionarios, equipos reales, perfiles y normalización son el propósito pendiente.
- **Q-001/DEC-005/DEC-006:** clasificación, seguridad, licencias y derechos de documentos/salidas.
- **Q-017:** aprobadores de perfiles, mapas, ecuaciones y asociaciones a instalaciones (resuelta por `DEC-026`).
- **Q-018:** variedad/capacidad de bancos y equipos por soportar sin límite rígido de ocho.
- **Decisiones funcionales pendientes:** alcance documental, esquema de ficha, reglas STC/NOCT por caso de uso, criterios de revisión, herramientas de extracción/OCR y política de versiones.

La aprobación de implementación requiere contratos, corpus y criterios de evaluación, revisión humana obligatoria, permisos y versionado. Incluso con extracción aprobada, los datos faltantes permanecen vacíos y cualquier ecuación/conversión necesita fundamento y aprobación propios; nunca se improvisa para completar una ficha.
