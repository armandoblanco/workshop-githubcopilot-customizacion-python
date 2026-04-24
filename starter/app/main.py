"""Punto de entrada de la API de Contoso Banco - Servicio de Préstamos."""
from fastapi import FastAPI

from app.routers import prestamos

app = FastAPI(
    title="Contoso Banco - Servicio de Préstamos",
    version="0.1.0",
    description="API de gestión de préstamos para Contoso Banco. Proyecto educativo.",
)

app.include_router(prestamos.router)
