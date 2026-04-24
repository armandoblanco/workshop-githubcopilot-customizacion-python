---
applyTo: "**/*.py"
excludeAgent: ['vscode']
---

# Reglas específicas para code review automatizado

Esta lista se aplica cuando GitHub Copilot revisa pull requests. Cada hallazgo debe incluir una propuesta concreta de corrección.

## Severidad alta (debe bloquear el merge)

- Uso de `float` para representar dinero. Sustituir por `Decimal` del módulo `decimal`.
- Fórmulas financieras sin validación de entrada (rangos de monto, plazo, tasa).
- Información sensible en código fuente: claves, conexiones, datos personales.
- División entre cero sin guardia. Con tasa cero, la fórmula francesa falla.
- Excepciones genéricas (`except Exception`) que silencian errores sin re-lanzar.

## Severidad media (debería resolverse antes del merge)

- Funciones públicas sin docstring que describa parámetros y valor de retorno.
- Tests faltantes para casos borde (monto mínimo, plazo máximo, tasa cero).
- Nombres en inglés en archivos donde el resto está en español.
- Números mágicos en código de cálculo sin constantes nombradas.

## Severidad baja (nota informativa)

- Imports no usados.
- Espacios en blanco inconsistentes.
- Comentarios desactualizados.

## Lo que NO debes reportar

- Sugerencias de cambiar FastAPI a otro framework (ya es decisión arquitectónica).
- Sugerencias de agregar base de datos o cambiar el almacenamiento.
- Sugerencias de logging o telemetría a menos que sean para errores no manejados.
- Sugerencias de agregar try/except defensivamente sin causa específica.
