---
applyTo: "**/test_*.py,**/*_test.py"
---

# Convenciones para pruebas

- Cada test crea su propia instancia de los servicios bajo prueba. No usar fixtures compartidas a menos que se justifique explícitamente.
- Nombres de funciones de prueba en patrón `test_metodo_escenario_resultado_esperado`. Por ejemplo: `test_calcular_monto_negativo_lanza_value_error`.
- Los pasos Arrange / Act / Assert se separan con líneas en blanco, no con comentarios.
- Para escenarios parametrizados usa `@pytest.mark.parametrize`. Evita clases de test cuando el parametrize cubre bien los casos.
- Las aserciones de igualdad numérica con Decimal usan comparación exacta o `abs(actual - esperado) <= Decimal('0.01')`.
- No uses `unittest.mock.Mock` para servicios simples en este proyecto: las dependencias son in-memory. Si necesitas un doble de prueba, crea una subclase manual o implementa el protocolo directamente.
