---
description: Genera un endpoint FastAPI completo para Contoso Banco
agent: agent
argument-hint: "<descripción del endpoint en lenguaje natural>"
---

# Generar nuevo endpoint

Vas a crear un endpoint nuevo en el proyecto Contoso Banco - Servicio de Préstamos.

## Lo que recibes

El usuario describe el endpoint en lenguaje natural. Por ejemplo:
"un GET que devuelve los préstamos de un cliente filtrados por estado".

## Pasos a seguir

1. Determina el grupo al que pertenece el endpoint (préstamos, clientes, etc.).
   Si no existe el módulo `routers/<grupo>.py`, créalo siguiendo el patrón de
   los archivos existentes en `routers/`.

2. Define la ruta y verbo HTTP siguiendo convenciones REST.

3. Define los modelos de entrada y salida como `BaseModel` de Pydantic en
   `models.py`. Reutiliza los existentes si ya hay uno apropiado.

4. Implementa el endpoint como función Python con el decorador correcto
   (`@router.get`, `@router.post`, etc.).

5. Aplica todas las convenciones definidas en
   `.github/instructions/endpoints.instructions.md`:
   - `summary`, `response_model` y `responses` siempre.
   - `HTTPException(422)` para errores de regla de negocio.
   - Validación de entrada en el router, no en el servicio.

6. Si el endpoint requiere lógica nueva, agrégala en el servicio correspondiente
   en `services/`. No la metas inline en el router.

7. Genera al menos un test de integración en `tests/test_endpoints.py` que
   cubra el camino feliz y un error de validación.

## Lo que NO debes hacer

- No agregar paquetes nuevos.
- No crear una clase tipo Controller.
- No modificar endpoints existentes.

## Formato de salida

Antes de crear nada, muestra al usuario:
- Ruta y verbo HTTP propuestos.
- Modelos nuevos que vas a crear.
- Métodos del servicio que vas a agregar.
- Tests que vas a generar.

Espera confirmación. Si el usuario dice "adelante", procede a crear los archivos.
