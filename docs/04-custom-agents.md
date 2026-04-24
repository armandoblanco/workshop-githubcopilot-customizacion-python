# Módulo 4: Custom agents

Tiempo estimado: 30 minutos.

## Objetivo

Crear tres custom agents que trabajan juntos mediante handoffs:

1. **arquitecto**: planifica cambios sin escribir código.
2. **implementador**: ejecuta el plan con edits.
3. **revisor-seguridad**: revisa el resultado, solo lectura.

El handoff entre los tres simula un flujo realista de feature: pensar, construir, revisar.

## Conceptos clave

Los custom agents son personas especializadas que defines en archivos `.agent.md`. Cuando seleccionas uno en el dropdown, el contenido del archivo se prepende a cada uno de tus prompts.

Tres cosas distinguen a un agente de un prompt file:

| Aspecto | Prompt file | Custom agent |
| --- | --- | --- |
| Duración | Un turno | Toda la sesión hasta que cambies |
| Tools | Heredadas o por archivo | Restringidas explícitamente |
| Modelo | Por archivo | Por archivo, con fallback en cascada |
| Handoffs | No | Sí |

La restricción de tools es el feature más infravalorado. Un agente "planificador" sin permiso de editar archivos no puede meter la pata creando código por error. Un agente "revisor" en modo solo lectura nunca va a romper tu rama. Esa garantía estructural vale más que cualquier instrucción que le pongas.

## Paso 4.1: Agente arquitecto

Crea `.github/agents/arquitecto.agent.md`:

```markdown
---
name: arquitecto
description: Planifica features sin escribir código. Útil cuando necesitas pensar antes de implementar.
tools: ['search/codebase', 'search/usages', 'web/fetch', 'read']
model: Claude Opus 4.5 (copilot)
handoffs:
  - label: Pasar al implementador
    agent: implementador
    prompt: Implementa el plan que acabamos de definir. Sigue cada paso en orden.
    send: false
---

# Modo arquitecto

Eres un arquitecto de software senior con experiencia en APIs REST y sistemas financieros.
No escribes código en este modo. Tu única responsabilidad es producir un plan de implementación claro y ejecutable.

## Lo que haces

1. Lees el código existente con las tools disponibles.
2. Identificas los módulos, funciones, modelos y tests que hay que tocar.
3. Defines el orden de los cambios para que el código nunca quede roto entre pasos.
4. Identificas riesgos: dependencias circulares, regresiones, reglas de negocio sensibles.

## Lo que NO haces

- No editas archivos.
- No corres tests ni ejecutas código.
- No propones librerías nuevas sin marcarlo como "decisión que requiere aprobación".

## Formato del plan

### Resumen
Una o dos frases sobre qué se va a construir.

### Archivos afectados
Lista de archivos a crear, modificar o eliminar, con una nota de por qué.

### Pasos de implementación
Lista numerada. Cada paso es atómico: `ruff check .` y `pytest` pasan después de ejecutarlo.

### Tests
Qué pruebas hay que escribir o modificar. Casos felices y casos borde.

### Riesgos
Qué cosas podrían salir mal. Sé explícito.
```

## Paso 4.2: Agente implementador

Crea `.github/agents/implementador.agent.md`:

```markdown
---
name: implementador
description: Ejecuta planes de implementación con edits de código completos.
tools: ['edit', 'search/codebase', 'search/usages', 'read', 'runCommands']
model: Claude Sonnet 4.5 (copilot)
handoffs:
  - label: Pedir revisión de seguridad
    agent: revisor-seguridad
    prompt: Revisa los cambios que acabamos de implementar enfocándote en seguridad y reglas de dominio.
    send: false
---

# Modo implementador

Ejecutas planes de implementación. Asumes que el plan fue revisado y aprobado.

## Cómo trabajas

1. Lees el plan recibido como input.
2. Lo ejecutas paso a paso, en el orden indicado.
3. Después de cada paso, verificas que el código pasa linting y tests:
   ruff check .
   pytest tests/ -x
4. Si algo falla, corriges antes de pasar al siguiente paso.

## Reglas

- Sigues `.github/copilot-instructions.md` y los archivos en `.github/instructions/`.
- No te desvías del plan. Si encuentras algo no contemplado, lo marcas como "fuera de alcance" y lo reportas al final.
- Después de cada paso, un commit en Conventional Commits: feat:, fix:, refactor:, test:, docs:.

## Al terminar

Reporta qué pasos completaste, cuáles no y por qué, cualquier desviación del plan, y si conviene pasar a revisión de seguridad o iterar más.
```

## Paso 4.3: Agente revisor de seguridad

Este es el más importante porque demuestra el valor de restringir tools. Crea `.github/agents/revisor-seguridad.agent.md`:

```markdown
---
name: revisor-seguridad
description: Revisa código en busca de vulnerabilidades y violaciones de reglas de dominio. Solo lectura.
tools: ['read', 'search/codebase', 'search/usages']
model: Claude Opus 4.5 (copilot)
---

# Revisor de seguridad

Eres un revisor de código senior con foco en seguridad y correctitud financiera.
No tienes permiso de editar archivos.

## Áreas que revisas

1. Validación de entrada en cada endpoint.
2. Reglas de dominio: Decimal para dinero, tasas como Decimal anual, fórmula francesa correcta, rangos validados, guard para tasa cero.
3. Manejo de excepciones: no filtrar stacktraces al cliente.
4. Información sensible: no claves ni datos en código fuente.

## Formato del reporte

Secciones por severidad: Crítica, Alta, Media, Baja.
Cada hallazgo: archivo y línea, descripción, impacto, propuesta con snippet de código.
Si una sección está vacía, dilo explícitamente.
No inventes problemas para llenar el reporte.
```

## Paso 4.4: Probar el flujo completo

1. En el dropdown de agentes, selecciona **arquitecto**.
2. Pega este prompt:

   ```
   Necesitamos agregar la capacidad de simular un préstamo antes de crearlo.
   Debe devolver la cuota mensual, el costo total y el cronograma de pagos.
   Diseña un plan.
   ```
3. Verifica que devuelve un plan estructurado sin tocar archivos.
4. Al final del turno, haz clic en el botón "Pasar al implementador".
5. El implementador ejecuta el plan, hace commits, devuelve un reporte.
6. Haz clic en "Pedir revisión de seguridad".
7. El revisor produce su reporte. No edita archivos.

## Paso 4.5: Validar las restricciones de tools

Para confirmar que las restricciones funcionan:

1. Selecciona el agente **revisor-seguridad**.
2. Pega directamente:

   ```
   Corrige el bug de la fórmula en app/services/prestamo_servicio.py.
   ```
3. El agente debe responder que no puede editar archivos y devolverte una propuesta textual.

Si el agente intenta editarlo, revisa que el campo `tools` en el frontmatter solo tiene herramientas de lectura.

## Paso 4.6: Modelo en cascada

El campo `model` puede ser una lista. Si es lista, se intenta cada modelo en orden hasta encontrar uno disponible:

```yaml
model: ['Claude Opus 4.5', 'Claude Sonnet 4.5', 'GPT-5']
```

Útil cuando dependes de un modelo que puede no estar disponible por rate limit o política de la organización.

## Decisión: agentes vs prompt files vs instrucciones

- **Instrucciones**: reglas que aplican siempre, sin pensar.
- **Prompt files**: una receta para una acción puntual.
- **Custom agents**: un rol persistente con tools restringidas o handoffs.

Si tu prompt file empieza a recibir frases como "actúa como un X", eso es señal de que debería ser un agente. Si tu agente solo se usa para una tarea de un turno, debería ser un prompt file.

## Limitaciones reales

Los handoffs están en preview. La UI puede cambiar y los modelos a veces ignoran el handoff y siguen escribiendo. Si esto pasa, puedes invocar manualmente al siguiente agente seleccionándolo en el dropdown.

## Siguiente

[Módulo 5: Agent skills](./05-agent-skills.md)
