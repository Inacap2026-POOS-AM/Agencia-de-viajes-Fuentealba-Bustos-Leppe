"""Clase Pago (HU-09, RF-14, docs/05_clases.md).

Composición: un Pago solo existe dentro de su Reserva. Una reserva tiene como
máximo un pago (en la base, reserva_id es UNIQUE en la tabla pago).
"""

from datetime import date


class Pago:
    def __init__(self, reserva, monto, fecha: date | None = None, id: int | None = None):
        if reserva is None:
            raise ValueError("Falta el campo: reserva")
        try:
            monto = int(monto)
        except (TypeError, ValueError):
            raise ValueError("El campo monto debe ser un número entero.") from None
        if monto <= 0:
            raise ValueError("El campo monto debe ser mayor que 0.")
        self._reserva = reserva
        self._monto = monto
        self._fecha = fecha or date.today()   # si no se indica, es hoy
        self.id = id                          # lo pone la base de datos al guardar

    @property
    def reserva(self):
        return self._reserva

    @property
    def monto(self) -> int:
        return self._monto

    @property
    def fecha(self) -> date:
        return self._fecha

    def __str__(self) -> str:
        monto = "$" + f"{self.monto:,}".replace(",", ".")
        return f"Pago de {monto} el {self.fecha:%d-%m-%Y} (reserva {self.reserva.id})"
