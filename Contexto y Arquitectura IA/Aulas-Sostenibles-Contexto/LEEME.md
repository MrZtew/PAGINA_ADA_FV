# Paquete de contexto para agentes — Aulas Sostenibles

**No es un repositorio funcional ni un proyecto instalado.** Es documentación portable para transferir contexto a agentes de programación.

1. Descomprime el ZIP. Si ya tienes un repositorio, copia `docs/` y los archivos de contexto allí sin sobrescribir instrucciones existentes sin revisar. Si no, puedes conservar esta carpeta para compartir con tu compañero o crear el repositorio posteriormente.
2. Pega el contenido de `PROMPT_INICIAL.md` en la primera sesión de Codex, Claude Code, Cursor, OpenCode u otro agente, junto al documento maestro. Si el agente tiene acceso a la carpeta, basta indicarle las rutas. Si es chat sin acceso al sistema de archivos, adjunta el Markdown y las imágenes/HTML si admite archivos.
3. `AGENTS.md` es un punto de entrada común y `CLAUDE.md` un adaptador de Claude Code. Otros agentes pueden leerlos explícitamente aunque no los descubran de forma automática. No se incluyen skills ni instrucciones para instalarlas, conforme a la solicitud.
4. El agente debe confirmar comprensión y esperar una tarea posterior. No se ha creado Django, React, infraestructura ni código de aplicación.

Archivos:
- `PROMPT_INICIAL.md`: prompt para iniciar sesión.
- `docs/CONTEXTO_MAESTRO.md`: especificación general a detallada y referencias técnicas.
- `AGENTS.md`, `CLAUDE.md`: instrucciones persistentes para agentes.
- `docs/referencias/`: HTML original del compañero, nota Obsidian previa y seis imágenes de referencia originales aportadas en chat.

Puedes abrir esta carpeta en Obsidian; las imágenes del documento maestro utilizan rutas Markdown relativas. La nota histórica tiene enlaces al paquete anterior y no es la fuente vigente.
