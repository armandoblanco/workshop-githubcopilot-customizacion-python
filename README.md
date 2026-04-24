# Workshop avanzado de personalización de GitHub Copilot con Python

Workshop de dos horas centrado en las cuatro capas de personalización de GitHub Copilot: **instrucciones**, **prompt files**, **custom agents** y **agent skills**. Cierra con el uso de **code review** asistido por Copilot, tanto en VS Code como en GitHub.com.

El escenario es un servicio de préstamos para Contoso Banco. La API ya viene implementada de forma mínima en `starter/`, así que el tiempo se invierte en personalizar Copilot, no en escribir CRUDs.

## A quién va dirigido

Este workshop asume que ya conoces:

- Los modos Ask, Edit y Agent de Copilot Chat en VS Code.
- Cómo crear un `.github/copilot-instructions.md` básico.
- Comandos slash como `/explain`, `/tests`, `/fix`.
- Python a nivel intermedio (FastAPI es opcional; basta con conocer el concepto de API REST).

## Índice del workshop

Sigue los módulos en orden. Cada uno enlaza al siguiente al final.

**Antes de empezar**

- **[📍 Mapa de personalización](./docs/00-mapa-personalizacion.md)** · 5 min · qué se carga automáticamente y qué invocas a mano.

**Ruta principal** *(2 horas)*

1. **[Setup y selección de modelo](./docs/01-setup.md)** · 10 min · entorno Python, FastAPI y selector de modelo Claude.
2. **[Instrucciones personalizadas](./docs/02-instrucciones-personalizadas.md)** · 20 min · repo-wide y path-specific con `applyTo`.
3. **[Prompt files](./docs/03-prompt-files.md)** · 20 min · recetas reutilizables como slash commands.
4. **[Custom agents](./docs/04-custom-agents.md)** · 30 min · roles con tools restringidas y handoffs.
5. **[Agent skills](./docs/05-agent-skills.md)** · 20 min · paquetes con scripts y recursos.
6. **[Code review con Copilot](./docs/06-code-review.md)** · 20 min · en VS Code y en pull requests de GitHub.

**Extras**

- **[7. Cuándo usar qué](./docs/07-cuando-usar-que.md)** · 5-10 min · árbol de decisión y anti-patrones. Ideal como cierre.
- **[Glosario](./docs/glosario.md)** · referencia rápida de términos.

## Estructura del repositorio

```
.
├── README.md
├── docs/                        Una sub-página por módulo
│   ├── 00-mapa-personalizacion.md
│   ├── 01-setup.md
│   ├── 02-instrucciones-personalizadas.md
│   ├── 03-prompt-files.md
│   ├── 04-custom-agents.md
│   ├── 05-agent-skills.md
│   ├── 06-code-review.md
│   ├── 07-cuando-usar-que.md
│   └── glosario.md
├── starter/                     Código base que cada participante clona
│   ├── pyproject.toml
│   ├── app/
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── services/
│   │   │   └── prestamo_servicio.py
│   │   └── routers/
│   │       └── prestamos.py
│   └── tests/
│       ├── test_prestamo_servicio.py
│       └── test_endpoints.py
└── ejemplos-finales/            Versión de referencia con todo construido
    └── .github/
        ├── copilot-instructions.md
        ├── instructions/
        │   ├── tests.instructions.md
        │   ├── endpoints.instructions.md
        │   └── code-review.instructions.md
        ├── prompts/
        │   ├── nuevo-endpoint.prompt.md
        │   └── revisar-prestamo.prompt.md
        ├── agents/
        │   ├── arquitecto.agent.md
        │   ├── implementador.agent.md
        │   └── revisor-seguridad.agent.md
        └── skills/
            └── calculo-prestamo/
                ├── SKILL.md
                ├── validar.py
                └── ejemplos/
                    └── cronograma-ejemplo.json
```

La carpeta `ejemplos-finales/` existe para que un participante que se atrase pueda copiar los archivos resueltos y seguir el ritmo del grupo. No la usen como copy/paste por defecto: el aprendizaje está en construir cada archivo guiado por Copilot.

## Pre-requisitos

- VS Code 1.95 o superior.
- Extensión **GitHub Copilot** y **GitHub Copilot Chat** (versiones recientes con soporte de Custom Agents y Agent Skills).
- Extensión **Python** para VS Code.
- **Python 3.12** o superior (`python --version` debe devolver 3.12.x).
- Cuenta de GitHub con licencia Copilot que tenga **Claude Sonnet 4.5** y/o **Claude Opus 4.5** habilitados en el selector de modelos.
- Git y una terminal funcional.

## Modelo recomendado

Las features que vamos a usar (instrucciones path-specific, agentes con tools y handoffs, skills) funcionan mejor con modelos de razonamiento fuerte.

- **Claude Sonnet 4.5** para el flujo general.
- **Claude Opus 4.5** para los pasos donde haya razonamiento financiero o revisión de seguridad (el módulo 4 lo configura explícitamente para el agente revisor).

## Ruta rápida

[Mapa](./docs/00-mapa-personalizacion.md) → [Setup](./docs/01-setup.md) → [Instrucciones](./docs/02-instrucciones-personalizadas.md) → [Prompts](./docs/03-prompt-files.md) → [Agentes](./docs/04-custom-agents.md) → [Skills](./docs/05-agent-skills.md) → [Code review](./docs/06-code-review.md) → [Cuándo usar qué](./docs/07-cuando-usar-que.md)

## Notas para el instructor

El módulo 4 (custom agents) y el módulo 5 (skills) son los más densos. Si el grupo va lento en los primeros módulos, comprime el módulo 6 (code review) y déjalo como demostración en vivo en lugar de práctica individual.

La parte irrenunciable es que cada participante cree al menos un agente, una skill y un prompt file. Sin eso, el workshop pierde sentido.

El `prestamo_servicio.py` del starter tiene tres bugs deliberados que los participantes descubren progresivamente:

1. Uso de `float` en lugar de `Decimal` para cálculos financieros.
2. Fórmula de amortización incorrecta (no es francesa).
3. Sin validación de rangos de monto (1000-5000000) ni plazo (6-60).

Los módulos 3 y 6 están diseñados para que Copilot detecte estos bugs como parte del ejercicio.

## Licencia

MIT.
