"""Modelos de datos (DTOs) para el servicio de préstamos de Contoso Banco."""
from decimal import Decimal

from pydantic import BaseModel


class SolicitudCalculo(BaseModel):
    """Datos necesarios para simular la cuota de un préstamo."""

    monto: Decimal
    tasa_anual: Decimal
    plazo_meses: int


class RespuestaCalculo(BaseModel):
    """Resultado del cálculo de cuota mensual."""

    cuota_mensual: float  # debería ser Decimal


class FilaCronograma(BaseModel):
    """Una fila del cronograma de pagos."""

    numero: int
    cuota: float
    interes: float
    capital: float
    saldo_final: float


class SolicitudPrestamo(BaseModel):
    """Datos para crear un préstamo nuevo."""

    cliente_id: int
    monto: Decimal
    tasa_anual: Decimal
    plazo_meses: int


class Prestamo(BaseModel):
    """Representación de un préstamo existente."""

    id: int
    cliente_id: int
    monto: float  # debería ser Decimal
    tasa_anual: float  # debería ser Decimal
    plazo_meses: int
    estado: str
