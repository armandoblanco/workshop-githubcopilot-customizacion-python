# Módulo 2: Instrucciones personalizadas

Tiempo estimado: 20 minutos.

## Objetivo

Configurar dos capas de instrucciones para el repositorio:

1. Un `copilot-instructions.md` repo-wide con las reglas que aplican siempre.
2. Archivos `*.instructions.md` path-specific con `applyTo` para reglas que solo deben dispararse en ciertos archivos.

## Conceptos clave

GitHub Copilot soporta dos formatos de instrucciones:

| Archivo | Alcance | Cuándo aplica |
| --- | --- | --- |
| `.github/copilot-instructions.md` | Todo el repo | Siempre, en cada interacción de chat, code review y coding agent |
| `.github/instructions/<algo>.instructions.md` | Específico por path | Solo cuando los archivos abiertos o editados coinciden con el patrón `applyTo` |

Esta separación importa porque las instrucciones repo-wide se cargan en cada turno. Si metes ahí reglas que solo aplican a tests, estás gastando contexto y contaminando las decisiones del modelo en archivos donde esas reglas no aplican.

El code review de Copilot solo lee los **primeros 4000 caracteres** de cada archivo de instrucciones. Si tu `copilot-instructions.md` se vuelve gigante, el code review ignorará las reglas que estén abajo. Eso es razón suficiente para mover reglas específicas a archivos `*.instructions.md`.

## Paso 2.1: Crear las instrucciones repo-wide

El starter ya incluye la carpeta `.github/` con la estructura de directorios lista (`instructions/`, `prompts/`, `agents/`, `skills/`). Abre `.github/copilot-instructions.md` y reemplaza su contenido. Cópialo tal cual o pídele a Copilot que lo genere a partir de este prompt:

```
Genera un .github/copilot-instructions.md para un proyecto Python/FastAPI
de gestión de préstamos bancarios. El stack es Python 3.12, FastAPI, Pydantic v2
y pytest. Los nombres van en snake_case, se usa Decimal para dinero,
y los mensajes al usuario van en español.
```

Contenido de referencia:

```markdown
# Instrucciones generales de Contoso Banco - Servicio de Préstamos

## Idioma y comunicación

- Todo el código fuente, comentarios, documentación y mensajes de error se escriben en español.
- Excepciones permitidas en inglés: palabras técnicas estándar como `get`, `post`, `async`, `id`, `api`, `response`, `request`, `router`.
- Los mensajes que pueda ver el usuario final en respuestas HTTP deben ser claros y sin jerga técnica.

## Stack

- Python 3.12 o superior.
- FastAPI para la API REST.
- Pydantic v2 para modelos y validación de entrada.
- pytest para pruebas.
- Datos en memoria sin base de datos. El proyecto es educativo.

## Convenciones de código

- Nombres en snake_case para funciones, métodos, variables, módulos y argumentos.
- Nombres en PascalCase solo para clases.
- Usa `Decimal` del módulo `decimal` para todo monto de dinero. Nunca `float`.
- Usa `BaseModel` de Pydantic para los DTOs.

## Reglas de negocio del dominio

- Toda tasa de interés se almacena como Decimal anual. `Decimal('0.18')` representa 18%.
- Todo monto se almacena en pesos mexicanos (MXN) sin conversión.
- El plazo se mide en meses.
- Un préstamo no puede tener monto menor a 1000 ni mayor a 5000000.
- El plazo no puede ser menor a 6 meses ni mayor a 60 meses.

## Lo que NO debe hacer Copilot

- No instales paquetes nuevos sin justificación explícita.
- No introduzcas dependencias externas sin que se te pida.
- No agregues logging ni telemetría a menos que el prompt lo pida.
```

Guárdalo y haz commit.

## Paso 2.2: Probar que las instrucciones se aplican

Abre Copilot Chat (modo Agent, modelo Claude Sonnet o Opus) y escribe:

```
Genera un endpoint POST /api/prestamos/calcular que reciba monto, tasa_anual
y plazo_meses, y devuelva la cuota mensual usando la fórmula de amortización
francesa. Ponlo en el router de prestamos.
```

Verifica que:

- Los nombres de parámetros y funciones están en snake_case.
- Usa `Decimal`, no `float`, para los montos.
- No agrega paquetes innecesarios.
- Usa FastAPI `APIRouter` y no una clase tipo Controller.

Si alguna de esas cosas falla, las instrucciones no se cargaron. Verifica que el archivo está en `.github/copilot-instructions.md` exactamente y reinicia VS Code si hace falta.

Copilot puede no seguir las instrucciones siempre: es no determinista. Si una regla es crítica, refuérzala en el prompt:

```
Recuerda usar Decimal para los montos, no float.
```

## Paso 2.3: Identificar reglas que no son repo-wide

Mira el archivo que acabas de crear. Hay dos tipos de reglas conviviendo:

- **Generales**: idioma, stack, monedas. Aplican a todo.
- **Específicas por capa**: convenciones de tests, formato de endpoints. No aplican a todo.

Por ejemplo, si añades "los nombres de funciones de prueba usan el patrón `test_metodo_escenario_resultado`", esa regla no tiene sentido en archivos de modelos. Si la dejas en el repo-wide, Copilot la aplica donde no debe y consume contexto innecesariamente.

La solución son los archivos path-specific.

## Paso 2.4: Crear instrucciones path-specific

Crea `.github/instructions/tests.instructions.md`:

```markdown
---
applyTo: "**/test_*.py,**/*_test.py"
---

# Convenciones para pruebas

- Cada test crea su propia instancia de los servicios bajo prueba.
- Nombres en patrón `test_metodo_escenario_resultado_esperado`.
  Por ejemplo: `test_calcular_monto_negativo_lanza_value_error`.
- Arrange / Act / Assert separados con líneas en blanco, no con comentarios.
- Para escenarios parametrizados usa `@pytest.mark.parametrize`.
- Las aserciones de igualdad numérica con Decimal usan comparación exacta
  o `abs(actual - esperado) <= Decimal('0.01')`.
- No uses mocks para servicios simples: las dependencias son in-memory.
```

Crea también `.github/instructions/endpoints.instructions.md`:

```markdown
---
applyTo: "**/routers/**/*.py,**/main.py"
---

# Convenciones para endpoints HTTP

- Cada grupo de endpoints va en su propio módulo dentro de `routers/`.
- Declara `summary`, `response_model` y `responses` para todos los códigos posibles.
- Códigos: 200 lectura, 201 creación con header Location, 204 eliminación,
  400 validación, 404 no encontrado, 422 regla de negocio violada.
- Validación de entrada en Pydantic (router), no en el servicio.
- Para errores de negocio usa HTTPException(status_code=422, detail={...}).
```

## Paso 2.5: Sintaxis de `applyTo`

El campo `applyTo` acepta patrones glob separados por coma:

| Patrón | Aplica a |
| --- | --- |
| `**/*.py` | Todos los archivos Python |
| `**/services/**/*.py` | Todos los archivos en cualquier carpeta `services` |
| `**/test_*.py,**/*_test.py` | Archivos de test de pytest |
| `**/main.py` | Solo el archivo de arranque |
| `**/*.md` | Documentación Markdown |

## Paso 2.6: Verificar que las instrucciones path-specific funcionan

1. Abre `tests/test_prestamo_servicio.py`.
2. En Copilot Chat, pega este prompt:

   ```
   Genera un test para PrestamoServicio.calcular_cuota que cubra el caso de monto negativo.
   ```
3. Verifica que el nombre del método sigue el patrón `test_calcular_cuota_monto_negativo_lanza_value_error`.

Ahora abre `app/routers/prestamos.py` y pega este prompt:

```
Agrega un endpoint GET /api/prestamos/{id}/cronograma que devuelva
el cronograma de pagos del préstamo indicado.
```

Verifica que aparece `summary`, `response_model` y `responses`.

Si las reglas no se aplican, revisa que el patrón de `applyTo` coincide con el archivo abierto y que el frontmatter YAML tiene bien los tres guiones. En el editor de Chat Customizations (`Chat: Open Chat Customizations`), pestaña **Instructions**, los archivos válidos aparecen con check verde.

## Trade-offs honestos

**Conviene path-specific cuando:**

- La regla solo aplica a un tipo de archivo (tests, configuración, endpoints, modelos).
- Las instrucciones repo-wide ya pasan los 4000 caracteres.
- Tienes reglas que se contradicen entre capas (convenciones de test vs convenciones de router).

**No conviene path-specific cuando:**

- La regla aplica a todo el código (idioma, convenciones de naming generales).
- Solo tienes un puñado de reglas totales. Crear cinco archivos para diez reglas es overkill.

Empieza con `copilot-instructions.md` y migra a archivos path-specific solo cuando el principal pase las 100 líneas o tengas reglas que aplican a archivos muy específicos.

## Siguiente

[Módulo 3: Prompt files reutilizables](./03-prompt-files.md)
