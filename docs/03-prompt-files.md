# Módulo 3: Prompt files reutilizables

Tiempo estimado: 20 minutos.

## Objetivo

Crear prompt files que se invocan como slash commands en Copilot Chat. Vamos a construir dos:

1. `/nuevo-endpoint` que genera un endpoint completo siguiendo las convenciones del proyecto.
2. `/revisar-prestamo` que aplica una checklist específica al código de cálculo de préstamos.

## Conceptos clave

Un prompt file vive en `.github/prompts/<nombre>.prompt.md` y aparece como `/nombre` en el menú de slash commands. Es el mismo lugar donde aparecen los comandos built-in (`/explain`, `/tests`).

A diferencia de las instrucciones, que se cargan automáticamente en cada turno, un prompt file solo se carga cuando el usuario lo invoca explícitamente. Son ideales para tareas repetitivas que no quieres reescribir cada vez.

Diferencia con un agente: un prompt file es una receta para un turno; un agente es una persona que se queda activa varios turnos. Si necesitas mantener un rol durante toda una conversación, usa agente. Si necesitas disparar una acción puntual, usa prompt file.

## Paso 3.1: Anatomía de un prompt file

```
---
description: Descripción que se muestra en el menú de slash commands
agent: agent
argument-hint: "[descripción del endpoint]"
---

# Instrucciones del prompt

Aquí va el cuerpo del prompt. Puedes referenciar archivos con
[enlace](../instructions/algo.instructions.md).
```

Campos del frontmatter:

| Campo | Para qué sirve |
| --- | --- |
| `description` | Texto en el menú de slash commands |
| `agent` | Qué agente usar (`agent` es el built-in) |
| `argument-hint` | Texto guía en la caja del chat al seleccionar el comando |
| `model` | Modelo específico para este prompt |

## Paso 3.2: Crear `/nuevo-endpoint`

Crea `.github/prompts/nuevo-endpoint.prompt.md`:

```markdown
---
description: Genera un endpoint FastAPI completo para Contoso Banco
agent: agent
argument-hint: "<descripción del endpoint en lenguaje natural>"
---

# Generar nuevo endpoint

Vas a crear un endpoint nuevo en Contoso Banco - Servicio de Préstamos.

## Lo que recibes

El usuario describe el endpoint en lenguaje natural. Por ejemplo:
"un GET que devuelva los préstamos de un cliente filtrados por estado".

## Pasos a seguir

1. Determina el grupo al que pertenece (préstamos, clientes, etc.).
   Si no existe `routers/<grupo>.py`, créalo siguiendo el patrón de
   los archivos existentes en `routers/`.

2. Define la ruta y verbo HTTP siguiendo convenciones REST.

3. Define los modelos de entrada y salida como `BaseModel` en `models.py`.
   Reutiliza los existentes si ya hay uno apropiado.

4. Implementa el endpoint con el decorador correcto (`@router.get`, etc.).

5. Aplica las convenciones de `.github/instructions/endpoints.instructions.md`:
   - `summary`, `response_model` y `responses` siempre.
   - `HTTPException(422)` para errores de regla de negocio.

6. Si el endpoint requiere lógica nueva, agrégala en el servicio correspondiente.
   No la metas inline en el router.

7. Genera al menos un test en `tests/test_endpoints.py` que cubra el camino
   feliz y un error de validación.

## Lo que NO debes hacer

- No agregar paquetes nuevos.
- No modificar endpoints existentes.

## Formato de salida

Antes de crear nada, muestra al usuario:
- Ruta y verbo HTTP propuestos.
- Modelos nuevos que vas a crear.
- Métodos del servicio que vas a agregar.
- Tests que vas a generar.

Espera confirmación. Si el usuario dice "adelante", procede a crear los archivos.
```

## Paso 3.3: Probarlo

En Copilot Chat escribe:

```
/nuevo-endpoint un GET /api/prestamos/cliente/{cliente_id} que devuelva
todos los préstamos activos de un cliente
```

Observa que Copilot:

1. Muestra primero un plan.
2. Espera confirmación.
3. Crea los archivos siguiendo las convenciones del repo.
4. Genera un test de integración correspondiente.

Si el modelo procede directamente sin pedir confirmación, refuerza con:

```
Recuerda mostrarme el plan primero.
```

Es no determinista.

## Paso 3.4: Crear `/revisar-prestamo`

Este segundo prompt mezcla referencia a archivos del repo con una checklist específica. Crea `.github/prompts/revisar-prestamo.prompt.md`:

```markdown
---
description: Revisa código relacionado con cálculo o lógica de préstamos
agent: agent
argument-hint: "<archivo o función específica a revisar>"
model: Claude Opus 4.5 (copilot)
---

# Revisión específica de lógica de préstamos

Revisa el archivo o función indicada y aplica esta checklist en orden.
Reporta cada hallazgo con: severidad (alta, media, baja), archivo y línea,
descripción del problema, y propuesta de corrección.

## Reglas de dominio (severidad alta si fallan)

1. Todo monto se maneja con `Decimal`. Si encuentras `float` para dinero,
   es severidad alta.

2. Las tasas se almacenan como Decimal anual. Si ves operaciones que tratan
   18 como 18% en lugar de 0.18, es severidad alta.

3. La fórmula de amortización francesa correcta es:
   `cuota = monto * (i * (1+i)**n) / ((1+i)**n - 1)`
   donde `i = tasa_anual / 12` y `n = plazo_meses`.
   Cualquier desviación es severidad alta.

4. Validar rangos antes de calcular: monto entre 1000 y 5000000, plazo entre
   6 y 60. Si el cálculo se ejecuta sin validar, severidad alta.

## Reglas de implementación (severidad media)

5. Guard para tasa cero antes de la fórmula (evita ZeroDivisionError).

6. Redondeo al final con `.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)`.

7. Operaciones intermedias siempre en `Decimal`. No convertir a `float`.

## Reglas de estilo (severidad baja)

8. Nombres en snake_case.

9. Funciones públicas con docstring completo.

10. Tests cubriendo: tasa cero, plazo mínimo, plazo máximo, monto mínimo,
    monto máximo, monto fuera de rango.

## Formato del reporte

Tabla Markdown: Severidad, Archivo:línea, Hallazgo, Propuesta.
Al final, resumen de hallazgos por severidad.
No inventes problemas para llenar el reporte.
```

Notas:

- El campo `model: Claude Opus 4.5 (copilot)` porque la revisión requiere razonamiento numérico cuidadoso.
- La instrucción "no inventes problemas" es importante. Sin ella, los modelos tienden a producir hallazgos triviales para parecer útiles.

## Paso 3.5: Probar `/revisar-prestamo`

Selecciona el archivo `app/services/prestamo_servicio.py` en VS Code y en el chat escribe:

```
/revisar-prestamo app/services/prestamo_servicio.py
```

El starter incluye errores deliberados. Copilot debería detectar:

- Uso de `float` donde debería ser `Decimal`.
- Fórmula de amortización incorrecta.
- Validaciones de rango faltantes.
- Guard para tasa cero ausente.

Si reporta menos hallazgos de los esperados, corre el comando una segunda vez. La variabilidad es real.

## Paso 3.6: Argumentos en prompt files

Los prompt files reciben argumentos de varias formas:

- Texto libre después del comando: `/nuevo-endpoint <descripción>`.
- Selección de código activa: si tienes texto seleccionado, se pasa como contexto automáticamente.

Para este workshop nos quedamos con texto libre.

## Decisión: prompt file vs inline en el chat

¿Vale la pena crear un prompt file para algo que harás dos veces? No. La regla:

- Si la tarea se va a repetir más de cinco veces y el prompt tiene más de tres líneas: prompt file.
- Si es una tarea ad hoc o el prompt es de una línea: inline en el chat.

Un repo con 30 prompt files es peor que uno con tres bien diseñados, porque nadie sabe cuál usar.

## Siguiente

[Módulo 4: Custom agents](./04-custom-agents.md)
