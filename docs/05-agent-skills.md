# Módulo 5: Agent Skills

Tiempo estimado: 20 minutos.

## Objetivo

Crear una skill que enseñe a Copilot a calcular cuotas de préstamo aplicando la metodología correcta del banco. La skill incluye un script de validación en Python que Copilot puede correr para verificar sus propios cálculos.

## Conceptos clave

Las skills son carpetas con un `SKILL.md` que pueden incluir scripts, ejemplos y otros recursos. Son un estándar abierto: las skills que escribes funcionan en GitHub Copilot CLI, en VS Code y en el coding agent de la nube.

Las skills resuelven un problema que ni las instrucciones ni los prompts pueden: empacar **conocimiento procedimental con sus recursos asociados**. Una skill puede incluir scripts ejecutables, plantillas y cualquier archivo que la tarea necesite.

| Aspecto | Instrucciones | Prompt files | Agent skills |
| --- | --- | --- | --- |
| Carga | Siempre o por path | A demanda con `/` | A demanda o automática por relevancia |
| Recursos extra | No | No | Sí, scripts y archivos |
| Portabilidad | VS Code y GitHub.com | VS Code, Visual Studio, JetBrains | VS Code, CLI, coding agent |
| Tamaño típico | Pequeño | Pequeño-mediano | Mediano-grande con assets |

## Cómo carga Copilot una skill

1. **Discovery**: solo lee el frontmatter (`name` y `description`). Prácticamente gratis en términos de contexto.
2. **Instrucciones**: cuando determina (o el usuario invoca con `/`) que la skill es relevante, carga el cuerpo del `SKILL.md`.
3. **Recursos**: solo carga archivos auxiliares cuando los referencia desde el `SKILL.md` y los necesita.

La consecuencia práctica: el `description` debe ser específico. Si dice "ayuda con cálculos", Copilot no va a saber cuándo cargarla. Si dice "calcula cuotas de préstamo, valida amortización francesa, genera cronogramas de pago", la activación se vuelve confiable.

## Paso 5.1: Crear la estructura

**macOS / Linux**:

```
mkdir -p .github/skills/calculo-prestamo/ejemplos
touch .github/skills/calculo-prestamo/SKILL.md
touch .github/skills/calculo-prestamo/validar.py
touch .github/skills/calculo-prestamo/ejemplos/cronograma-ejemplo.json
```

**Windows (PowerShell)**:

```
New-Item -ItemType Directory -Force -Path .github/skills/calculo-prestamo/ejemplos | Out-Null
New-Item -ItemType File -Force -Path .github/skills/calculo-prestamo/SKILL.md | Out-Null
New-Item -ItemType File -Force -Path .github/skills/calculo-prestamo/validar.py | Out-Null
New-Item -ItemType File -Force -Path .github/skills/calculo-prestamo/ejemplos/cronograma-ejemplo.json | Out-Null
```

El nombre de la carpeta debe coincidir exactamente con el campo `name` del frontmatter. Si no coinciden, la skill no se carga.

## Paso 5.2: Escribir el SKILL.md

Contenido de `.github/skills/calculo-prestamo/SKILL.md`:

````markdown
---
name: calculo-prestamo
description: Calcula cuotas mensuales, costo total y cronogramas de pago para préstamos de Contoso Banco usando amortización francesa. Usa esta skill cuando se pida calcular, simular o explicar cálculos de préstamo.
---

# Cálculo de préstamos de Contoso Banco

Úsala cuando el usuario pida simular un préstamo, generar el cronograma,
explicar un cálculo, o validar código de cálculo.

## Fórmula de amortización francesa

```
cuota = monto * (i * (1 + i)**n) / ((1 + i)**n - 1)
```

Donde `i = tasa_anual / 12` y `n = plazo_meses`.
Caso especial: si tasa es `Decimal('0')`, la cuota es `monto / n`.

En Python, siempre con `decimal.Decimal`:

```python
from decimal import Decimal, ROUND_HALF_UP

def calcular_cuota(monto: Decimal, tasa_anual: Decimal, plazo_meses: int) -> Decimal:
    if tasa_anual == Decimal("0"):
        return (monto / plazo_meses).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    i = tasa_anual / 12
    factor = (Decimal("1") + i) ** plazo_meses
    cuota = monto * (i * factor) / (factor - Decimal("1"))
    return cuota.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
```

## Reglas operativas del banco

- Monto válido: entre 1000 y 5000000 MXN.
- Plazo válido: entre 6 y 60 meses.
- Todos los cálculos en `Decimal`. Nunca `float`.
- Redondeo con `ROUND_HALF_UP`, no `ROUND_HALF_EVEN`.

## Validación de tu propio trabajo

Después de generar código de cálculo, ejecuta:

```
python .github/skills/calculo-prestamo/validar.py
```

Si los resultados no coinciden, tu implementación tiene un bug. Reporta el bug
al usuario antes de declarar la tarea completa.

## Casos de prueba estándar

| Caso | Monto | Tasa anual | Plazo | Cuota esperada |
|------|-------|------------|-------|----------------|
| 1 | 100000 | 0.18 | 12 | 9168.00 |
| 2 | 50000 | 0.12 | 24 | 2353.67 |
| 3 | 200000 | 0.00 | 36 | 5555.56 |
````

## Paso 5.3: Crear el script de validación

Contenido de `.github/skills/calculo-prestamo/validar.py`:

```python
#!/usr/bin/env python3
"""Script de validación de cálculo de cuotas de Contoso Banco.

Compara la implementación contra los casos de prueba estándar.
Devuelve exit code 0 si todos los casos pasan, 1 si alguno falla.
"""
import sys
from decimal import Decimal, ROUND_HALF_UP


def calcular_cuota_esperada(
    monto: Decimal, tasa_anual: Decimal, plazo_meses: int
) -> Decimal:
    if tasa_anual == Decimal("0"):
        return (monto / plazo_meses).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    i = tasa_anual / 12
    factor = Decimal("1")
    for _ in range(plazo_meses):
        factor *= Decimal("1") + i
    cuota = monto * (i * factor) / (factor - Decimal("1"))
    return cuota.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


CASOS = [
    (Decimal("100000"), Decimal("0.18"), 12, Decimal("9168.00")),
    (Decimal("50000"),  Decimal("0.12"), 24, Decimal("2353.67")),
    (Decimal("200000"), Decimal("0.00"), 36, Decimal("5555.56")),
]

todos_pasan = True
for monto, tasa, plazo, esperado in CASOS:
    calculado = calcular_cuota_esperada(monto, tasa, plazo)
    diferencia = abs(calculado - esperado)
    paso = diferencia <= Decimal("0.01")
    estado = "OK" if paso else "FALLA"
    print(
        f"Caso monto={monto} tasa={tasa} plazo={plazo}: "
        f"esperado {esperado}, calculado {calculado} - {estado}"
    )
    if not paso:
        todos_pasan = False

sys.exit(0 if todos_pasan else 1)
```

No necesitas nada extra instalado: el módulo `decimal` es parte de la biblioteca estándar de Python.

## Paso 5.4: Crear el ejemplo de cronograma

Contenido de `.github/skills/calculo-prestamo/ejemplos/cronograma-ejemplo.json`:

```json
{
  "descripcion": "Ejemplo de salida esperada para monto=100000 MXN, tasa=18% anual, plazo=12 meses.",
  "entrada": { "monto": 100000, "tasa_anual": 0.18, "plazo_meses": 12 },
  "resultado": {
    "cuota_mensual": 9168.00,
    "costo_total_ajustado": 110015.99,
    "intereses_totales": 10015.99
  },
  "primeras_filas": [
    { "numero": 1, "cuota": 9168.00, "interes": 1500.00, "capital": 7668.00, "saldo_final": 92332.00 },
    { "numero": 2, "cuota": 9168.00, "interes": 1384.98, "capital": 7783.02, "saldo_final": 84548.98 }
  ],
  "ultima_fila": {
    "numero": 12, "cuota": 9167.99, "interes": 135.49, "capital": 9032.50, "saldo_final": 0.00
  }
}
```

## Paso 5.5: Verificar que la skill aparece

1. Abre el editor de Chat Customizations (`Chat: Open Chat Customizations`).
2. Ve a la pestaña **Skills**.
3. Debería aparecer `calculo-prestamo` con un check verde.

Si no aparece, las causas comunes son:

- El nombre de la carpeta no coincide con el campo `name` del frontmatter.
- El frontmatter YAML está mal formado.
- El archivo no se llama exactamente `SKILL.md` (mayúsculas).

## Paso 5.6: Probar la skill

**Invocación explícita:**

```
/calculo-prestamo Genera el método calcular_cuota en prestamo_servicio.py
usando la fórmula correcta y valídalo con los casos de prueba estándar
```

Verifica que:

1. Copilot genera el método usando la fórmula francesa correcta.
2. Detecta el caso especial de tasa cero.
3. Usa `Decimal` en todos lados.
4. Ejecuta `python .github/skills/calculo-prestamo/validar.py` al final.
5. Reporta los resultados de los tres casos de prueba.

**Invocación automática:**

```
Necesito agregar al endpoint POST /api/prestamos/simular la generación
del cronograma de pagos completo
```

Si la skill está bien escrita, Copilot debería decidir cargarla por su cuenta. Verás en el log del chat algo como "Loaded skill: calculo-prestamo".

Si no la carga automáticamente, el `description` no es suficientemente específico. Itera sobre él hasta que la activación sea confiable.

## Paso 5.7: Flags de invocación

Dos flags útiles en el frontmatter:

- `user-invocable: false`: la skill no aparece en el menú `/` pero Copilot la puede cargar automáticamente. Útil para skills de "conocimiento de fondo".
- `disable-model-invocation: true`: la skill solo se carga cuando el usuario la invoca. Útil para skills costosas o sensibles.

La combinación por defecto (ambos sin especificar) es la más común: aparece en `/` y también se puede cargar automáticamente.

## Trade-offs

**Conviene skill cuando:**

- Hay conocimiento procedimental no obvio (fórmulas, protocolos, secuencias de pasos).
- Necesitas distribuir scripts con la lógica.
- Quieres que Copilot pueda validar su propio trabajo.

**No conviene skill cuando:**

- Es una regla de naming: usa instrucciones.
- Es una receta de un solo turno: usa prompt file.
- Es un rol con personalidad: usa custom agent.

Una señal de overkill: tu skill tiene 50 líneas de Markdown sin scripts ni assets. Eso debería ser un prompt file.

## Siguiente

[Módulo 6: Code review](./06-code-review.md)
