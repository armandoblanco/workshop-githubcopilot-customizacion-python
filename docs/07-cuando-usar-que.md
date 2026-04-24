# Módulo 7: Cuándo usar qué

Tiempo estimado: 5-10 minutos. Ideal como cierre del workshop.

## Árbol de decisión completo

```
flowchart TD
    A[¿Qué quiero lograr?] --> B{¿La regla aplica<br/>a todo el repo<br/>sin que yo la invoque?}

    B -->|Sí, a todo| C[copilot-instructions.md]
    B -->|Sí, solo a ciertos archivos| D[instructions/*.instructions.md<br/>con applyTo]
    B -->|No, la invoco cuando la necesito| E{¿Qué tipo de<br/>acción necesito?}

    E -->|Generar código una sola vez| F{¿Necesita<br/>scripts o assets?}
    E -->|Mantener un rol durante<br/>toda la conversación| G{¿Qué necesita<br/>el rol?}
    E -->|Revisar código en PRs| H[instructions/*.instructions.md<br/>con excludeAgent]

    F -->|Solo texto| I[prompts/*.prompt.md]
    F -->|Scripts, plantillas, datos| J[skills/<nombre>/SKILL.md]

    G -->|Restringir tools| K[agents/*.agent.md<br/>campo tools]
    G -->|Modelo específico<br/>distinto al por defecto| L[agents/*.agent.md<br/>campo model]
    G -->|Pasar a otro agente<br/>con clic del usuario| M[agents/*.agent.md<br/>campo handoffs]
    G -->|Orquestación automática<br/>sin clics| N[agents/*.agent.md<br/>tool agent + campo agents]
```

## Tabla resumen

| Necesidad | Solución | Señal de alarma si eleges otra |
| --- | --- | --- |
| Regla que aplica siempre en todo el repo | `copilot-instructions.md` | Si pasa de 4000 chars, empieza a mover reglas a path-specific |
| Regla que solo aplica a tests | `tests.instructions.md` con `applyTo` | Si la metes en repo-wide, contaminas todos los archivos |
| Receta reutilizable de un turno, sin scripts | Prompt file | Si tiene más de 200 líneas, probablemente es una skill |
| Receta reutilizable con scripts o datos | Skill | Si no tiene assets, es un prompt file disfrazado |
| Rol persistente con tools restringidas | Custom agent | Si solo lo usas un turno, es un prompt file |
| Flujo secuencial con humano en el loop | Custom agent con handoffs | Si quieres que sea automático, son subagents |
| Code review personalizado en PRs | `code-review.instructions.md` con `excludeAgent` | Si no excluyes VS Code, el chat también clasifica por severidad |

## Anti-patrones frecuentes

**Meter todo en `copilot-instructions.md`**

El síntoma es un archivo de 300 líneas con reglas para tests, endpoints, modelos, commits y documentación. El resultado es que el code review solo lee los primeros 4000 caracteres y el modelo ignora las reglas del final. Además, todo ese contexto viaja en cada turno del chat.

La corrección: mueve reglas específicas a archivos path-specific. El `copilot-instructions.md` debería cubrir lo que aplica a todo el repo sin excepción: idioma, stack, tipos de datos para dinero, rangos de negocio.

**Crear un agente para algo que debería ser un prompt file**

El síntoma es un agente que se usa exactamente una vez por tarea, sin interacciones múltiples y sin restricción de tools. El resultado es un dropdown lleno de agentes que nadie sabe cuándo usar.

La prueba: si el agente no necesita tools restringidas, modelo distinto al por defecto, o handoffs, debería ser un prompt file.

**Crear un prompt file para algo que debería ser una instrucción**

El síntoma es un prompt file que dice "siempre usa Decimal para dinero" o "nunca uses `double`". El resultado es que el desarrollador tiene que invocar `/mi-prompt` antes de cada tarea para que Copilot recuerde la regla.

La prueba: si la regla debería aplicarse sin que el usuario piense en ello, va en instrucciones, no en prompt file.

**Skill sin assets**

El síntoma es una carpeta `.github/skills/mi-skill/` con solo un `SKILL.md` de 30 líneas y ningún script ni ejemplo. El resultado es una carpeta extra que no aporta nada que no hiciera un prompt file.

La prueba: si el `SKILL.md` no referencia ningún archivo externo, conviértelo en prompt file.

**Instrucciones path-specific con globs demasiado amplios**

El síntoma es `applyTo: "**/*.py"` en un archivo con reglas muy específicas de tests. El resultado es que esas reglas se aplican a todos los archivos Python, incluyendo modelos y servicios donde no tienen sentido.

La corrección: sé específico con el glob. `**/test_*.py,**/*_test.py` es mejor que `**/*.py` para reglas de tests.

## Cuándo una herramienta merece mantenimiento

Crea un archivo de personalización solo si:

1. Lo vas a usar más de cinco veces.
2. La instrucción tiene más de tres líneas.
3. El equipo va a entender para qué sirve sin leer el archivo completo.

Si ninguna de las tres aplica, escríbelo inline en el chat y sigue.

## La regla de los tres

En repos reales, el límite práctico antes de que el sistema se vuelva inmanejable es:

- Máximo 3-4 archivos de instrucciones path-specific.
- Máximo 4-5 prompt files.
- Máximo 3-4 custom agents.
- Máximo 2-3 skills.

Más de eso y el equipo deja de saber qué existe y qué no. El overhead de descubrir y elegir supera el beneficio.

## Qué llevarte del workshop

Las cuatro capas no son opciones intercambiables: cada una resuelve un problema distinto. Confundirlas es la causa de la mayoría de los problemas que la gente reporta con personalización de Copilot.

- **Instrucciones** = reglas duras que siempre aplican.
- **Prompt files** = recetas reutilizables de un turno.
- **Agents** = roles persistentes con identidad y tools.
- **Skills** = conocimiento procedimental con recursos.

Si el texto que escribes no encaja claramente en una de esas cuatro definiciones, probablemente pertenece al chat normal, no a un archivo de personalización.
