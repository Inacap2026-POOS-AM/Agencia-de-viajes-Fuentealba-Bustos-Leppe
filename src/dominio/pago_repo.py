"""Acceso a la tabla pago (HU-09, RF-14). Todas las consultas usan ?.

Regla clave: guardar el pago y dejar la reserva en PAGADA ocurren en la MISMA
transacción (un solo `with conexion`). Si una de las dos cosas falla, no queda
ninguna.
"""

from datetime import date

from src.conexion import conectar
from src.dominio.pago import Pago
from src.dominio.reserva import EstadoReserva
from src.repositorios.reserva_repo import ReservaRepositorio


class PagoRepositorio:
    def __init__(self):
        self._reservas = ReservaRepositorio()

    def registrar(self, id_reserva: int) -> Pago:
        """El monto no se escribe a mano: es el costo del paquete reservado
        (la suma de sus destinos)."""
        reserva = self._reservas.buscar_por_id(id_reserva)
        if reserva is None:
            raise ValueError("Reserva no encontrada.")
        reserva.marcar_pagada()   # la clase revisa que esté PENDIENTE
        pago = Pago(reserva, reserva.paquete.calcular_costo())

        conexion = conectar()
        try:
            with conexion:   # todo o nada
                # 1. "AND estado = 'PENDIENTE'" impide pagar dos veces la misma
                #    reserva, aunque dos vendedores lo intenten a la vez.
                cursor = conexion.execute(
                    "UPDATE reserva SET estado = ? WHERE id = ? AND estado = ?",
                    (EstadoReserva.PAGADA.value, id_reserva, EstadoReserva.PENDIENTE.value),
                )
                if cursor.rowcount == 0:
                    raise ValueError("Solo se puede pagar una reserva pendiente.")

                # 2. Guardar el pago.
                cursor = conexion.execute(
                    "INSERT INTO pago (reserva_id, monto, fecha) VALUES (?, ?, ?)",
                    (id_reserva, pago.monto, pago.fecha.isoformat()),
                )
                pago.id = cursor.lastrowid
        finally:
            conexion.close()
        return pago

    def buscar_por_reserva(self, id_reserva: int) -> Pago | None:
        conexion = conectar()
        try:
            fila = conexion.execute(
                "SELECT * FROM pago WHERE reserva_id = ?", (id_reserva,)
            ).fetchone()
        finally:
            conexion.close()
        if fila is None:
            return None
        return Pago(self._reservas.buscar_por_id(fila["reserva_id"]), fila["monto"],
                    date.fromisoformat(fila["fecha"]), id=fila["id"])
