"""Clase Paquete (HU-05, HU-06 — Paso 13).

Un paquete AGRUPA uno o más destinos (agregación): los destinos existen por sí
solos y se pueden reutilizar en otros paquetes. El precio no se escribe a mano:
se calcula sumando los precios de sus destinos.
"""

import re
from datetime import date

from src.dominio.destino import Destino, formato_pesos


def convertir_fecha(valor, campo: str) -> date:
    """Acepta un date, "DD-MM-AAAA" o "AAAA-MM-DD" (también con /)."""
    if isinstance(valor, date):
        return valor
    texto = (valor or "").strip().replace("/", "-")
    if not texto:
        raise ValueError(f"Falta el campo: {campo}")
    try:
        if re.match(r"^\d{2}-\d{2}-\d{4}$", texto):
            dia, mes, anio = texto.split("-")
            return date(int(anio), int(mes), int(dia))
        return date.fromisoformat(texto)
    except ValueError:
        raise ValueError(f"El campo {campo} no es una fecha válida (use DD-MM-AAAA).") from None


class Paquete:
    def __init__(self, nombre: str, fecha_inicio, fecha_termino, cupos,
                 destinos: list[Destino] | None = None, id: int | None = None):
        nombre = (nombre or "").strip()
        if not nombre:
            raise ValueError("Falta el campo: nombre")
        inicio = convertir_fecha(fecha_inicio, "fecha de inicio")
        termino = convertir_fecha(fecha_termino, "fecha de término")
        if termino < inicio:
            raise ValueError("La fecha de término no puede ser anterior a la fecha de inicio.")
        try:
            cupos = int(cupos)
        except (TypeError, ValueError):
            raise ValueError("El campo cupos debe ser un número entero.") from None
        if cupos < 0:
            raise ValueError("El campo cupos no puede ser negativo.")

        self.id = id
        self._nombre = nombre
        self._fecha_inicio = inicio
        self._fecha_termino = termino
        self._cupos = cupos
        self._destinos: list[Destino] = []
        for destino in destinos or []:
            self.agregar_destino(destino)

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def fecha_inicio(self) -> date:
        return self._fecha_inicio

    @property
    def fecha_termino(self) -> date:
        return self._fecha_termino

    @property
    def cupos(self) -> int:
        return self._cupos

    @property
    def destinos(self) -> list[Destino]:
        return list(self._destinos)   # copia: nadie modifica la lista desde afuera

    def agregar_destino(self, destino: Destino) -> None:
        if not isinstance(destino, Destino):
            raise ValueError("Solo se pueden agregar destinos.")
        if destino.id is not None and any(d.id == destino.id for d in self._destinos):
            raise ValueError(f"El destino {destino.nombre} ya está en el paquete.")
        self._destinos.append(destino)

    def calcular_costo(self) -> int:
        """Suma de los precios de sus destinos (Paso 13). Nadie lo escribe a mano."""
        return sum(destino.precio for destino in self._destinos)

    def calcular_precio(self) -> int:
        """Mismo valor, con el nombre del diagrama de clases (docs/05_clases.md)."""
        return self.calcular_costo()

    def hay_cupos(self) -> bool:
        return self._cupos > 0

    def esta_disponible(self, hoy: date | None = None) -> bool:
        """Se puede vender si tiene cupos y todavía no comienza (RF-09)."""
        return self.hay_cupos() and self._fecha_inicio > (hoy or date.today())

    def descontar_cupo(self) -> None:
        if not self.hay_cupos():
            raise ValueError("No quedan cupos para este paquete.")
        self._cupos -= 1

    def liberar_cupo(self) -> None:
        self._cupos += 1

    def validar_nuevo(self) -> None:
        """Reglas del Paso 13 al crear un paquete."""
        if not self._destinos:
            raise ValueError("El paquete debe tener al menos un destino.")
        if self._cupos < 1:
            raise ValueError("El campo cupos debe ser al menos 1.")

    def __str__(self) -> str:
        nombres = ", ".join(d.nombre for d in self._destinos) or "sin destinos"
        estado = "" if self.hay_cupos() else " (SIN CUPOS, no se puede vender)"
        return (f"[{self.id}] {self.nombre} | {self.fecha_inicio:%d-%m-%Y} al "
                f"{self.fecha_termino:%d-%m-%Y} | {formato_pesos(self.calcular_costo())} | "
                f"cupos: {self.cupos}{estado} | destinos: {nombres}")
