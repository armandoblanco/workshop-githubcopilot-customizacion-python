"""Pruebas de integración para los endpoints de Préstamos."""
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


class TestCalcularEndpoint:
    def test_calcular_devuelve_200_con_datos_validos(self):
        payload = {"monto": "100000", "tasa_anual": "0.18", "plazo_meses": 12}

        respuesta = client.post("/api/prestamos/calcular", json=payload)

        assert respuesta.status_code == 200
        assert "cuota_mensual" in respuesta.json()

    def test_calcular_cuota_mensual_es_positiva(self):
        payload = {"monto": "50000", "tasa_anual": "0.12", "plazo_meses": 24}

        respuesta = client.post("/api/prestamos/calcular", json=payload)

        assert respuesta.json()["cuota_mensual"] > 0


class TestCrearEndpoint:
    def test_crear_devuelve_201(self):
        payload = {
            "cliente_id": 1,
            "monto": "50000",
            "tasa_anual": "0.12",
            "plazo_meses": 24,
        }

        respuesta = client.post("/api/prestamos", json=payload)

        assert respuesta.status_code == 201

    def test_crear_incluye_header_location(self):
        payload = {
            "cliente_id": 2,
            "monto": "80000",
            "tasa_anual": "0.18",
            "plazo_meses": 36,
        }

        respuesta = client.post("/api/prestamos", json=payload)

        assert "location" in respuesta.headers


class TestObtenerEndpoint:
    def test_obtener_prestamo_inexistente_devuelve_404(self):
        respuesta = client.get("/api/prestamos/99999")

        assert respuesta.status_code == 404
