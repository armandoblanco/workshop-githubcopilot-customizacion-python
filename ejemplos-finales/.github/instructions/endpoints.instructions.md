---
applyTo: "**/routers/**/*.py,**/main.py"
---

# Convenciones para endpoints HTTP

- Cada grupo de endpoints va en su propio módulo dentro de `routers/`, instanciado como `APIRouter` con `prefix` y `tags`.
- Declara `summary`, `response_model` y `responses` para cada endpoint cubriendo todos los códigos de respuesta posibles.
- Los códigos de respuesta esperados son: 200 lectura, 201 creación con header `Location`, 204 eliminación, 400 validación, 404 no encontrado, 422 regla de negocio violada.
- La validación de entrada la hace Pydantic en los modelos del router. El servicio asume entradas válidas.
- Para errores de regla de negocio (monto fuera de rango, plazo inválido) usa `HTTPException(status_code=422, detail={"codigo": "...", "mensaje": "..."})`.
