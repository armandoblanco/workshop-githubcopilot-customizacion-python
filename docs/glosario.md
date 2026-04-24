# Glosario

Referencia rápida de los términos que aparecen en el workshop.

## agent (agente)

Modo de Copilot Chat que puede leer archivos, editar código y ejecutar comandos en el repositorio. El agente built-in se llama **Agent** y usa todas las tools por defecto. Los **custom agents** son variantes definidas por el equipo en archivos `.agent.md` con tools restringidas, modelo propio y, opcionalmente, handoffs.

## applyTo

Campo del frontmatter YAML de un archivo `*.instructions.md` que define qué archivos activan esas instrucciones. Acepta patrones glob separados por coma. Si el campo no está presente, las instrucciones se aplican a todo.

## argument-hint

Campo del frontmatter de un prompt file. El texto que aparece como placeholder en la caja de chat al seleccionar el comando con `/`.

## Conventional Commits

Convención de formato para mensajes de commit: `tipo(alcance): descripción`. Tipos comunes: `feat`, `fix`, `refactor`, `test`, `docs`. La especificación completa está en [conventionalcommits.org](https://www.conventionalcommits.org).

## copilot-instructions.md

Archivo en `.github/copilot-instructions.md`. Se carga automáticamente en cada turno de chat, code review y coding agent. Límite efectivo de 4000 caracteres para code review en PRs. Es la primera capa de personalización que deberías configurar.

## custom agent

Ver *agent*.

## disable-model-invocation

Flag del frontmatter de una skill. Si es `true`, la skill solo se carga cuando el usuario la invoca con `/`. El modelo nunca la carga automáticamente.

## Decimal (Python)

Tipo del módulo `decimal` de la biblioteca estándar de Python. Ofrece precisión arbitraria y aritmética decimal exacta, a diferencia de `float` que usa representación binaria en punto flotante. Obligatorio para operaciones financieras. El equivalente en C# es el tipo `decimal`.

## excludeAgent

Campo del frontmatter de un archivo `*.instructions.md`. Lista de agentes que no deben cargar ese archivo de instrucciones. Valor común: `['vscode']` para que las reglas solo apliquen en code review de GitHub.com y no en el chat de VS Code.

## frontmatter

Bloque YAML al inicio de un archivo Markdown, delimitado por tres guiones (`---`). Los archivos de personalización de Copilot usan frontmatter para campos como `name`, `description`, `applyTo`, `tools`, `model`, `handoffs`.

## handoff

Mecanismo que conecta dos custom agents mostrando un botón al usuario al terminar un turno. El usuario hace clic y el contexto de la conversación se transfiere al siguiente agente. Se define en el frontmatter del agente origen bajo el campo `handoffs`. Alternativa con menor control del usuario: *subagents*.

## path-specific instructions

Archivos `*.instructions.md` en `.github/instructions/` con un campo `applyTo` que limita su aplicación a ciertos archivos. Permiten separar reglas que no deben contaminar todo el repo.

## prompt file

Archivo `.prompt.md` en `.github/prompts/`. Aparece como slash command en el chat. Se invoca manualmente con `/nombre`. Es una receta de texto para un turno; a diferencia del custom agent, no persiste entre turnos ni restringe tools.

## ROUND_HALF_UP

Modo de redondeo en Python (`decimal.ROUND_HALF_UP`). Redondea 0.5 hacia arriba (2.5 → 3). Es el redondeo estándar en operaciones financieras. Distinto del redondeo del banquero (`ROUND_HALF_EVEN`) que es el default de Python.

## skill

Carpeta en `.github/skills/<nombre>/` con un archivo `SKILL.md` como entrada y opcionalmente scripts, plantillas y datos adicionales. A diferencia de los prompt files, puede contener recursos externos que el agente puede leer o ejecutar. Es un estándar abierto que funciona en VS Code, CLI y coding agent de GitHub.

## subagent

Patrón de uso de custom agents donde un agente "coordinador" invoca a otros como si fueran tools internas, sin que el usuario haga clic. Los subagents marcados con `user-invocable: false` no aparecen en el dropdown. Alternativa con control del usuario: *handoff*.

## tool (tool de agente)

Capacidad específica que puede usar un custom agent. Ejemplos: `read`, `edit`, `runCommands`, `search/codebase`, `web/fetch`. Al definir el campo `tools` en el frontmatter del agente, restringes qué puede hacer. Un agente "revisor" con solo `read` y `search/codebase` no puede editar archivos aunque el usuario se lo pida.

## user-invocable

Flag del frontmatter de una skill. Si es `false`, la skill no aparece en el menú `/` pero el modelo puede cargarla automáticamente cuando determina que es relevante.
