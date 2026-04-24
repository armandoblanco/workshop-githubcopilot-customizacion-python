"""Endpoints del recurso Préstamos para la API de Contoso Banco."""
from fastapi import APIRouter, HTTPException, Response

from app.models import (
    Prestamo,
    RespuestaCalculo,
    SolicitudCalculo,
    SolicitudPrestamo,
)
from app.services.prestamo_servicio import PrestamoServicio

router = APIRouter(prefix="/api/prestamos", tags=["Préstamos"])

_servicio = PrestamoServicio()


@router.post(
    "/calcular",
    response_model=RespuestaCalculo,
    summary="Simular cuota mensual",
    responses={
        200: {"description": "Cálculo exitoso"},
        422: {"description": "Parámetros fuera de rango"},
    },
)
def calcular_cuota(solicitud: SolicitudCalculo) -> RespuestaCalculo:
    """Calcula la cuota mensual de un préstamo sin crearlo."""
    cuota = _servicio.calcular_cuota(
        float(solicitud.monto),
        float(solicitud.tasa_anual),
        solicitud.plazo_meses,
    )
    return RespuestaCalculo(cuota_mensual=cuota)


@router.post(
    "",
    status_code=201,
    response_model=Prestamo,
    summary="Crear préstamo",
    responses={
        201: {"description": "Préstamo creado exitosamente"},
        422: {"description": "Parámetros fuera de rango"},
    },
)
def crear_prestamo(solicitud: SolicitudPrestamo, response: Response) -> Prestamo:
    """Crea un nuevo préstamo y lo almacena."""
    prestamo = _servicio.crear_prestamo(
        solicitud.cliente_id,
        float(solicitud.monto),
        float(solicitud.tasa_anual),
        solicitud.plazo_meses,
    )
    response.headers["Location"] = f"/api/prestamos/{prestamo['id']}"
    return Prestamo(**prestamo)


@router.get(
    "",
    response_model=list[Prestamo],
    summary="Listar préstamos",
    responses={200: {"description": "Lista de préstamos"}},
)
def listar_prestamos() -> list[Prestamo]:
    """Devuelve todos los préstamos registrados."""
    return [Prestamo(**p) for p in _servicio.listar_prestamos()]


@router.get(
    "/{prestamo_id}",
    response_model=Prestamo,
    summary="Obtener préstamo",
    responses={
        200: {"description": "Préstamo encontrado"},
        404: {"description": "Préstamo no encontrado"},
    },
)
def obtener_prestamo(prestamo_id: int) -> Prestamo:
    """Recupera un préstamo por su identificador."""
    prestamo = _servicio.obtener_prestamo(prestamo_id)
    if prestamo is None:
        raise HTTPException(status_code=404, detail="Préstamo no encontrado")
    return Prestamo(**prestamo)
