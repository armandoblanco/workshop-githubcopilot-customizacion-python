# Módulo 1: Setup y selección de modelo

Tiempo estimado: 10 minutos.

## Objetivo

Tener todos los participantes con el código base corriendo, Copilot configurado con un modelo Claude y el menú de personalización de chat localizado.

> **Nota sobre los comandos.** `python`, `pip`, `git` y `code` funcionan igual en macOS, Linux y Windows (PowerShell). Solo marcamos diferencias cuando la sintaxis cambia, por ejemplo en `mkdir` o `touch`. Usa `Ctrl+...` en Windows/Linux y `Cmd+...` en macOS.

## Paso 1.1: Verificar versiones

```
python --version     # 3.12.x o superior
code --version       # reciente, idealmente 1.95+
git --version
```

Si `python --version` devuelve algo menor a 3.12, instala la versión actual desde [https://python.org](https://python.org). En macOS también puedes usar `brew install python@3.12`.

## Paso 1.2: Clonar el código base

```
git clone https://github.com/armandoblanco/workshop-githubcopilot-customizacion-python.git workshop
cd workshop/starter
code .
```

## Paso 1.3: Instalar dependencias y verificar que la API arranca

**macOS / Linux**:

```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Windows (PowerShell)**:

```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Verifica que la API arranca:

```
fastapi dev app/main.py
```

Abre `http://localhost:8000/docs` y confirma que ves los endpoints de `/api/prestamos`. Si todo carga, mata el proceso con `Ctrl+C`.

Verifica que los tests pasan:

```
pytest
```

Deberías ver todos los tests en verde. Si alguno falla, revisa que el entorno virtual está activado.

## Paso 1.4: Inicializar el repositorio Git de tu workspace

El starter no tiene `.git` propio. Inicialízalo:

```
git init
git add .
git commit -m "Estado inicial del workshop"
```

Esto te permite ver con claridad qué archivos cambia cada módulo.

## Paso 1.5: Localizar el selector de modelo

1. Abre Copilot Chat con `Ctrl+Shift+I` (Windows/Linux) o `Cmd+Shift+I` (macOS).
2. En la parte inferior de la caja de texto, busca el selector de modelo.
3. Cámbialo a `Claude Sonnet 4.5 (copilot)`.

Si no ves Claude en la lista, ve a `https://github.com/settings/copilot/features` y habilita los modelos de Anthropic. Si tu organización los bloquea, usa GPT-5 o Gemini 2.5 Pro: la mayoría de los ejercicios funcionan, pero los handoffs entre agentes y las skills se aprovechan mejor con Claude.

## Paso 1.6: Localizar el selector de agente y el editor de Chat Customizations

En la misma caja de chat hay un selector que muestra el agente activo (por defecto, **Agent**). Ahí aparecerán los custom agents que crees en el módulo 4.

Para abrir el editor de Chat Customizations:

1. Abre la paleta de comandos con `Ctrl+Shift+P` o `Cmd+Shift+P`.
2. Ejecuta `Chat: Open Chat Customizations`.

Verás pestañas para **Instructions**, **Prompts**, **Agents** y **Skills**. Por ahora están vacías.

## Verificación final

Antes de pasar al módulo 2:

- La API corre y Swagger se ve en `http://localhost:8000/docs`.
- `pytest` pasa sin errores.
- El chat de Copilot está usando Claude.
- El editor de Chat Customizations abre sin errores.

## Una observación crítica

VS Code y la extensión de Copilot se actualizan muy rápido. Los nombres y ubicaciones de los selectores cambian con frecuencia. Si lo que ves no coincide exactamente con lo descrito aquí, el cambio probablemente está en el [changelog de VS Code](https://code.visualstudio.com/updates). No asumas que el workshop está roto: asume que la UI cambió.

## Siguiente

[Módulo 2: Instrucciones personalizadas](./02-instrucciones-personalizadas.md)
