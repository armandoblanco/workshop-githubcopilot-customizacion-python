# Mapa de personalización de Copilot

Antes de entrar a los módulos prácticos, este documento responde una pregunta que confunde a casi todo el mundo la primera vez:

> ¿Qué tipo de archivo se carga solo y cuál tengo que invocar a mano?

Si tienes claridad sobre esto, el resto del workshop cae en su lugar.

## Las cuatro capas en una frase

| Capa | ¿Qué es? | ¿Dónde vive? |
| --- | --- | --- |
| **Instrucciones** | Reglas de estilo y contexto que Copilot debe respetar siempre | `.github/copilot-instructions.md` y `.github/instructions/*.instructions.md` |
| **Prompt files** | Recetas de un solo turno que invocas con `/` | `.github/prompts/*.prompt.md` |
| **Custom agents** | Roles con tools restringidas y modelo propio para toda una sesión | `.github/agents/*.agent.md` |
| **Subagents** | Un custom agent que invoca a otros como "tools" para orquestar flujos sin clics | `.github/agents/*.agent.md` con tool `agent` y campo `agents:` |
| **Agent skills** | Paquetes con `SKILL.md` más scripts y assets reutilizables | `.github/skills/<nombre>/SKILL.md` |

## ¿Cuál se carga automáticamente?

| Capa | ¿Se carga solo? | ¿Cuándo? |
| --- | --- | --- |
| `copilot-instructions.md` | Sí, automático | En cada turno de chat, edit y agent. También en code review. |
| `instructions/*.instructions.md` con `applyTo` | Sí, automático | Solo cuando los archivos abiertos o mencionados coinciden con el glob de `applyTo`. |
| Prompt files (`*.prompt.md`) | No, manual | Los invocas escribiendo `/nombre` en el chat. |
| Custom agents (`*.agent.md`) | No, manual | Los seleccionas en el dropdown de agente. Quedan activos toda la sesión. |
| Subagents | Automático dentro del agente coordinador | El coordinador decide cuándo invocarlos. Los workers con `user-invocable: false` no aparecen en el dropdown. |
| Agent skills (`SKILL.md`) | Mixto | El agente puede cargarla automáticamente si su descripción coincide con la intención. También puedes invocarla con `/`. |

### Regla mental rápida

- **Automático** = reglas duras del repo (instrucciones).
- **Manual** = accesos directos a workflows (prompts, agentes, skills).

Si quieres que Copilot "siempre haga X", va en instrucciones.
Si quieres "cuando yo pida X, hazlo así", va en prompt file, agente o skill.

## ¿Cuál elegir?

```
flowchart TD
    A[¿La regla aplica siempre,<br/>sin que yo la invoque?] -->|Sí, en todo el repo| B[copilot-instructions.md]
    A -->|Sí, solo a cierto tipo de archivo| C[instructions/*.instructions.md<br/>con applyTo]
    A -->|No, solo cuando yo lo pido| D{¿Qué tipo de<br/>invocación?}

    D -->|Receta de un turno| E{¿Necesita scripts<br/>o assets?}
    D -->|Rol persistente<br/>toda la sesión| F{¿Qué necesito<br/>del rol?}

    E -->|No, solo texto| G[prompts/*.prompt.md]
    E -->|Sí| H[skills/<nombre>/SKILL.md]

    F -->|Restringir tools| I[agents/*.agent.md]
    F -->|Modelo específico| J[agents/*.agent.md<br/>campo model]
    F -->|Handoff entre roles<br/>con clic humano| K[agents/*.agent.md<br/>campo handoffs]
    F -->|Orquestación automática| L[agents/*.agent.md<br/>tool agent + campo agents]
```

> **Handoffs vs subagents**: los handoffs muestran un botón al usuario entre pasos (humano en el loop). Los subagents los invoca el coordinador sin clic intermedio y pueden correr en paralelo. Se cubren en el módulo 4.1.

## Diferencia concreta entre prompt file, agente y skill

| Necesidad | Solución correcta | Por qué |
| --- | --- | --- |
| Texto fijo reutilizable, sin scripts | **Prompt file** | No hay scripts, no hay rol. Solo una plantilla. |
| Quiero un revisor que nunca pueda editar código | **Custom agent** (revisor read-only) | Restringes tools (`read`, pero no `edit`). |
| Quiero un planificador que diseñe antes de tocar código | **Custom agent** (arquitecto) | Sin tools de edición. Fuerza un plan Markdown. Modelo fuerte (Opus). |
| Quiero un ejecutor que aplique el plan aprobado | **Custom agent** (implementador) | Tools de `edit` y `runCommands`, modelo más barato (Sonnet). |
| Quiero un revisor de dominio financiero con reglas de negocio | **Custom agent** (auditor) | System prompt con reglas específicas. Solo lectura. |
| Quiero empacar el revisor con un script que corre `ruff` y un checklist YAML | **Skill** | Tiene recursos externos que viajan junto al `SKILL.md`. |

Regla: **el prompt file es texto, la skill es texto más archivos, el agente es identidad**.

## Orden en que Copilot compone el contexto

1. System prompt de la extensión (no lo controlas).
2. `copilot-instructions.md` completo.
3. `instructions/*.instructions.md` cuyos `applyTo` coinciden con los archivos en contexto.
4. Custom agent activo: su system prompt, tools permitidas, modelo.
5. Skill invocada: contenido del `SKILL.md` y referencias a sus assets.
6. Prompt file expandido: su contenido se inserta como si lo hubieras escrito tú.
7. Tu mensaje actual.
8. Archivos adjuntados o abiertos relevantes.

Entender ese orden explica por qué las instrucciones ganan cuando hay contradicción con un prompt file: llegan antes. Y por qué meter demasiado en `copilot-instructions.md` es costoso: ese contenido viaja en todos los turnos.

## Límites que importan

| Capa | Límite práctico |
| --- | --- |
| `copilot-instructions.md` | 4000 caracteres efectivos para code review en PRs. Más allá, se trunca. |
| Instrucciones path-specific | Sin límite duro, pero cada archivo que coincide suma contexto. |
| Prompt files | Sin límite duro. Más de 200 líneas y probablemente necesitas una skill. |
| Skills | Los assets referenciados solo se cargan si el agente decide leerlos. |

## Qué leer después

Si apenas empiezas: [Módulo 1: Setup](./01-setup.md).

Si ya viste agentes y quieres árbol de decisión con anti-patrones: [Módulo 7: Cuándo usar qué](./07-cuando-usar-que.md).
