"""Clase Reserva y sus estados (HU-07, docs/05_clases.md)."""

from datetime import date
from enum import Enum

from src.dominio.cliente import Cliente


class EstadoReserva(Enum):
    PENDIENTE = "PENDIENTE"
    PAGADA = "PAGADA"
    CANCELADA = "CANCELADA"


class Reserva:
    def __init__(self, cliente: Cliente, paquete: "Paquete", fecha: date | None = None,
                 estado: EstadoReserva = EstadoReserva.PENDIENTE):
        if cliente is None:
            raise ValueError("Falta el campo: cliente")
        if paquete is None:
            raise ValueError("Falta el campo: paquete")
        self._cliente = cliente
        self._paquete = paquete
        self._fecha = fecha or date.today()   # si no se indica, es hoy
        self._estado = estado                 # toda reserva nueva parte PENDIENTE

    @property
    def cliente(self) -> Cliente:
        return self._cliente

    @property
    def paquete(self) -> "Paquete":
        return self._paquete

    @property
    def fecha(self) -> date:
        return self._fecha

    @property
    def estado(self) -> EstadoReserva:
        return self._estado

    def cancelar(self) -> None:
        if self._estado == EstadoReserva.CANCELADA:
            raise ValueError("La reserva ya está cancelada.")
        self._estado = EstadoReserva.CANCELADA

    def marcar_pagada(self) -> None:
        if self._estado != EstadoReserva.PENDIENTE:
            raise ValueError("Solo se puede pagar una reserva pendiente.")
        self._estado = EstadoReserva.PAGADA
