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

- Nombres en snake_case para funciones, métodos, variables, módulos y argumentos: `calcular_cuota_mensual`, `monto_maximo`.
- Nombres en PascalCase solo para clases: `PrestamoServicio`, `SolicitudPrestamo`.
- Usa `Decimal` del módulo `decimal` para todo monto de dinero. Nunca `float` ni `int` para dinero.
- Usa `BaseModel` de Pydantic para los DTOs.
- Los campos de los modelos Pydantic siguen snake_case.

## Reglas de negocio del dominio

- Toda tasa de interés se almacena como Decimal anual. `Decimal('0.18')` representa 18%.
- Todo monto se almacena en pesos mexicanos (MXN) sin conversión.
- El plazo se mide en meses.
- Un préstamo no puede tener monto menor a 1000 ni mayor a 5000000.
- El plazo no puede ser menor a 6 meses ni mayor a 60 meses.

## Lo que NO debe hacer Copilot

- No instales paquetes nuevos sin justificación explícita.
- No introduzcas dependencias externas como SQLAlchemy, Tortoise ORM o similares sin que se te pida.
- No agregues logging ni telemetría a menos que el prompt lo pida.
