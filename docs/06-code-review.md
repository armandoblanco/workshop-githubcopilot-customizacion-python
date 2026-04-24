# Módulo 6: Code review con GitHub Copilot

Tiempo estimado: 20 minutos.

## Objetivo

Configurar y usar code review en dos lugares:

1. **Dentro de VS Code**: pedir review de un archivo seleccionado.
2. **En GitHub.com**: solicitar review de un pull request.

Y entender cómo personalizar ambos con archivos de instrucciones.

## Conceptos clave

GitHub Copilot tiene dos surfaces de code review:

| Surface | Dónde vive | Para qué sirve |
| --- | --- | --- |
| Review en VS Code | Editor local | Feedback inmediato antes de commitear |
| Review en GitHub.com | Pull request en la web | Revisión asíncrona del PR completo |

Ambos usan los mismos archivos de instrucciones como fuente de personalización, pero responden a triggers distintos y tienen limitaciones distintas.

## Limitación importante de code review en PRs

Code review en pull requests **solo lee los primeros 4000 caracteres** de cada archivo de instrucciones. Esto no aplica al chat ni al coding agent. Si tu `copilot-instructions.md` tiene 8000 caracteres, las reglas que estén después del corte no se aplican en PRs.

Las reglas más críticas para code review deben ir al principio del archivo, o moverse a archivos `*.instructions.md` path-specific.

## Paso 6.1: Code review en VS Code para un archivo

1. Abre `app/services/prestamo_servicio.py`.
2. Selecciona todo el contenido (`Ctrl+A` o `Cmd+A`).
3. Clic derecho > **Copilot** > **Review and Comment**.

VS Code abre el panel de comentarios con los hallazgos inline. El `prestamo_servicio.py` del starter tiene bugs deliberados, así que deberías ver al menos:

- Uso de `float` donde debería ser `Decimal`.
- Fórmula de amortización incorrecta.
- Validaciones de rango faltantes.
- Guard para tasa cero ausente.

Si no ves esos hallazgos, las instrucciones que configuraste en el módulo 2 no se están aplicando al review. Ajusta `copilot-instructions.md` para que mencione explícitamente las reglas financieras y vuelve a correr.

## Paso 6.2: Configurar instrucciones específicas para code review

Puedes crear un archivo de instrucciones que solo se aplique al code review (y no al chat normal) usando el campo `excludeAgent` del frontmatter.

Crea `.github/instructions/code-review.instructions.md`:

```markdown
---
applyTo: "**/*.py"
excludeAgent: ['vscode']
---

# Reglas específicas para code review automatizado

## Severidad alta (debe bloquear el merge)

- Uso de `float` para representar dinero. Sustituir por `Decimal`.
- Fórmulas financieras sin validación de entrada (rangos de monto, plazo, tasa).
- Información sensible en código fuente: claves, conexiones, datos personales.
- División entre cero sin guardia con tasa cero.
- Excepciones genéricas (`except Exception`) que silencian errores sin re-lanzar.

## Severidad media (debería resolverse antes del merge)

- Funciones públicas sin docstring completo.
- Tests faltantes para casos borde (monto mínimo, plazo máximo, tasa cero).
- Nombres en inglés donde el resto está en español.
- Números mágicos en código de cálculo sin constantes nombradas.

## Severidad baja (nota informativa)

- Imports no usados.
- Espacios en blanco inconsistentes.
- Comentarios desactualizados.

## Lo que NO debes reportar

- Sugerencias de cambiar FastAPI a otro framework.
- Sugerencias de agregar base de datos o cambiar el almacenamiento.
- Sugerencias de logging a menos que sean para errores no manejados.
```

El campo `excludeAgent: ['vscode']` hace que esta regla no se aplique al chat de VS Code, solo al code review en GitHub.com y al coding agent. Esto evita que al chatear normalmente, Copilot empiece a clasificar todo por severidad.

## Paso 6.3: Activar code review automático en el repo

En GitHub.com:

1. Ve a tu repositorio > **Settings** > **Code & automation** > **Copilot**.
2. Busca **Copilot code review** y habilita "Auto-review on pull request".

Si no ves esa opción, tu organización no tiene Copilot Business o Enterprise habilitado. Pídele al admin que habilite la política. Para repos donde no puedes activar auto-review, todavía puedes pedir review manual: en el PR, en la sección de Reviewers, asigna a Copilot.

## Paso 6.4: Crear un PR de prueba

```
git checkout -b feature/agregar-validacion-rangos
```

Modifica `app/services/prestamo_servicio.py` agregando una validación deliberadamente incompleta:

```python
def calcular_cuota(self, monto: float, tasa_anual: float, plazo_meses: int) -> float:
    if monto < 0:
        raise ValueError("Monto inválido")
    # ... resto del código sin cambios
```

La validación es incompleta: no chequea el límite superior, no chequea el plazo, no chequea la tasa. El review debería detectarlo.

```
git add .
git commit -m "feat: agregar validacion parcial de monto"
git push -u origin feature/agregar-validacion-rangos
```

Abre el PR en GitHub y solicita review de Copilot. En aproximadamente 30 segundos, deberías ver comentarios inline señalando las validaciones faltantes.

## Paso 6.5: Iterar sobre las instrucciones

Si el review no detecta lo que esperabas, las causas comunes son:

1. **Reglas demasiado vagas**: "asegurarse de que el código es seguro" no produce hallazgos específicos. Las reglas deben ser verificables.
2. **Demasiadas reglas**: si tienes 30 reglas, el modelo prioriza algunas y deja otras. Reduce a 10-15 críticas.
3. **Reglas contradictorias**: si una regla dice "evita early returns" y otra dice "usa guard clauses al inicio", el modelo se confunde.
4. **Archivo demasiado largo**: recuerda el límite de 4000 caracteres para code review en PRs.

Itera el archivo de instrucciones, abre nuevos PRs y observa qué cambia. Es un proceso de calibración que dura semanas en repos reales.

## Paso 6.6: Custom prompt para code review focalizado

Crea `.github/prompts/revisar-endpoints.prompt.md`:

```markdown
---
description: Revisa los endpoints HTTP del repo enfocándose en seguridad y validación
agent: agent
model: Claude Opus 4.5 (copilot)
---

# Revisión enfocada de endpoints

Lee todos los archivos en `app/routers/` y `app/main.py`. Para cada endpoint:

1. **Validación de entrada**: el endpoint valida tipos, rangos, formato antes de invocar al servicio?
2. **Códigos de respuesta**: están declarados `response_model` y `responses` cubriendo todos los códigos posibles?
3. **Información en errores**: los mensajes de error son informativos sin filtrar detalles internos (stacktraces)?
4. **Idempotencia**: los GET son realmente idempotentes? Los DELETE manejan el caso de no encontrado?

## Formato

Tabla por endpoint: Verbo+Ruta, Severidad del problema más alto, Resumen.
Luego una sección por endpoint con detalle. No reportes endpoints que están bien.
```

Úsalo con `/revisar-endpoints`. Produce una revisión más profunda y enfocada que el code review general.

## Diferencias entre review en VS Code y en GitHub.com

El review en VS Code es más rápido e inmediato, limitado al archivo o selección actual. El review en GitHub.com es asíncrono, cubre el PR completo, y funciona para colaboradores que no tienen Copilot en su IDE.

En la práctica los uso en distintos momentos: VS Code mientras escribo, GitHub.com como gate antes del merge.

## Limitaciones

Copilot code review es excelente para detectar problemas mecánicos (bugs comunes, patrones de seguridad, estilo) pero no entiende tu dominio de negocio. Un humano sigue siendo necesario para:

- Decisiones de arquitectura.
- Coherencia con reglas de negocio no explícitas en código.
- Trade-offs de diseño.
- Contexto histórico.

Tratar el review de Copilot como reemplazo de revisión humana es un error. Tratarlo como un primer pase que filtra lo evidente para que el humano se concentre en lo importante es el uso correcto.

## Siguiente

[Módulo 7: Cuándo usar qué](./07-cuando-usar-que.md)
