"""Pruebas para PrestamoServicio de Contoso Banco."""
from app.services.prestamo_servicio import PrestamoServicio


class TestCalcularCuota:
    def test_calcular_cuota_devuelve_valor_positivo(self):
        servicio = PrestamoServicio()

        cuota = servicio.calcular_cuota(100_000, 0.18, 12)

        assert cuota > 0

    def test_calcular_cuota_incrementa_con_mayor_tasa(self):
        servicio = PrestamoServicio()

        cuota_baja = servicio.calcular_cuota(100_000, 0.12, 12)
        cuota_alta = servicio.calcular_cuota(100_000, 0.24, 12)

        assert cuota_alta > cuota_baja

    def test_calcular_cuota_incrementa_con_menor_plazo(self):
        servicio = PrestamoServicio()

        cuota_largo = servicio.calcular_cuota(100_000, 0.18, 60)
        cuota_corto = servicio.calcular_cuota(100_000, 0.18, 12)

        assert cuota_corto > cuota_largo


class TestCrearPrestamo:
    def test_crear_prestamo_asigna_id_autoincremental(self):
        servicio = PrestamoServicio()

        primero = servicio.crear_prestamo(1, 50_000, 0.12, 24)
        segundo = servicio.crear_prestamo(2, 80_000, 0.18, 36)

        assert primero["id"] == 1
        assert segundo["id"] == 2

    def test_crear_prestamo_estado_inicial_es_activo(self):
        servicio = PrestamoServicio()

        prestamo = servicio.crear_prestamo(1, 50_000, 0.12, 24)

        assert prestamo["estado"] == "activo"


class TestObtenerPrestamo:
    def test_obtener_prestamo_inexistente_devuelve_none(self):
        servicio = PrestamoServicio()

        resultado = servicio.obtener_prestamo(999)

        assert resultado is None

    def test_obtener_prestamo_existente_lo_devuelve(self):
        servicio = PrestamoServicio()
        creado = servicio.crear_prestamo(1, 50_000, 0.12, 24)

        recuperado = servicio.obtener_prestamo(creado["id"])

        assert recuperado is not None
        assert recuperado["id"] == creado["id"]


class TestListarPrestamos:
    def test_listar_sin_prestamos_devuelve_lista_vacia(self):
        servicio = PrestamoServicio()

        resultado = servicio.listar_prestamos()

        assert resultado == []

    def test_listar_devuelve_todos_los_prestamos(self):
        servicio = PrestamoServicio()
        servicio.crear_prestamo(1, 50_000, 0.12, 24)
        servicio.crear_prestamo(2, 80_000, 0.18, 36)

        resultado = servicio.listar_prestamos()

        assert len(resultado) == 2
