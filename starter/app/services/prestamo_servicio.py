"""Servicio de gestión de préstamos para Contoso Banco."""


class PrestamoServicio:
    """Lógica de negocio para el servicio de préstamos."""

    def __init__(self) -> None:
        self._prestamos: dict[int, dict] = {}
        self._contador: int = 1

    def calcular_cuota(
        self, monto: float, tasa_anual: float, plazo_meses: int
    ) -> float:
        """Calcula la cuota mensual de un préstamo.

        Args:
            monto: Capital prestado en MXN.
            tasa_anual: Tasa de interés anual como decimal (ej. 0.18 para 18%).
            plazo_meses: Número de meses del préstamo.

        Returns:
            Cuota mensual en MXN.
        """
        # BUG 1: usa float en lugar de Decimal para operaciones con dinero.
        # BUG 2: fórmula incorrecta. Esto NO es amortización francesa.
        #        La fórmula correcta es: cuota = monto * (i*(1+i)^n) / ((1+i)^n - 1)
        #        donde i = tasa_anual / 12
        # BUG 3: no valida rangos. monto debe estar entre 1000 y 5000000;
        #        plazo_meses entre 6 y 60.
        tasa_mensual = tasa_anual / 12
        cuota = monto * (tasa_mensual + 1 / plazo_meses)
        return round(cuota, 2)

    def crear_prestamo(
        self,
        cliente_id: int,
        monto: float,
        tasa_anual: float,
        plazo_meses: int,
    ) -> dict:
        """Crea y almacena un préstamo nuevo.

        Args:
            cliente_id: Identificador del cliente.
            monto: Capital prestado en MXN.
            tasa_anual: Tasa de interés anual como decimal.
            plazo_meses: Número de meses del préstamo.

        Returns:
            Diccionario con los datos del préstamo creado.
        """
        # BUG 3: no valida rangos de monto (1000-5000000) ni plazo (6-60).
        prestamo = {
            "id": self._contador,
            "cliente_id": cliente_id,
            "monto": monto,
            "tasa_anual": tasa_anual,
            "plazo_meses": plazo_meses,
            "estado": "activo",
        }
        self._prestamos[self._contador] = prestamo
        self._contador += 1
        return prestamo

    def obtener_prestamo(self, prestamo_id: int) -> dict | None:
        """Recupera un préstamo por su identificador.

        Args:
            prestamo_id: ID del préstamo a buscar.

        Returns:
            Diccionario con el préstamo o None si no existe.
        """
        return self._prestamos.get(prestamo_id)

    def listar_prestamos(self) -> list[dict]:
        """Devuelve todos los préstamos registrados.

        Returns:
            Lista de diccionarios con todos los préstamos.
        """
        return list(self._prestamos.values())
