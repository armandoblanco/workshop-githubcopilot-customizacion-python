#!/usr/bin/env python3
"""Script de validación de cálculo de cuotas.

Compara la implementación de amortización francesa contra los casos de prueba
estándar de Contoso Banco. Devuelve exit code 0 si todos los casos pasan,
1 si alguno falla.

Uso:
    python .github/skills/calculo-prestamo/validar.py
"""
import sys
from decimal import Decimal, ROUND_HALF_UP


def calcular_cuota_esperada(
    monto: Decimal, tasa_anual: Decimal, plazo_meses: int
) -> Decimal:
    """Implementación de referencia de amortización francesa con Decimal."""
    if tasa_anual == Decimal("0"):
        return (monto / plazo_meses).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    i = tasa_anual / 12
    factor = Decimal("1")
    for _ in range(plazo_meses):
        factor *= Decimal("1") + i

    cuota = monto * (i * factor) / (factor - Decimal("1"))
    return cuota.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


CASOS: list[tuple[Decimal, Decimal, int, Decimal]] = [
    (Decimal("100000"), Decimal("0.18"), 12, Decimal("9168.00")),
    (Decimal("50000"), Decimal("0.12"), 24, Decimal("2353.67")),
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

if todos_pasan:
    print("\nTodos los casos pasaron.")
else:
    print("\nAlgunos casos fallaron. Revisa la implementación.")

sys.exit(0 if todos_pasan else 1)
