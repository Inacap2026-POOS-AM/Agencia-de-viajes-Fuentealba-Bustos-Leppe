"""Clase abstracta Persona (docs/05_clases.md).

De ella heredan Cliente y Usuario. No se puede crear una Persona "a secas":
solo un Cliente, un Vendedor o un Administrador.
"""

from abc import ABC, abstractmethod


class Persona(ABC):
    def __init__(self, rut: str, nombre: str, correo: str):
        self._rut = self._obligatorio(rut, "RUT")
        self._nombre = self._obligatorio(nombre, "nombre")
        self._correo = self._obligatorio(correo, "correo")

    @staticmethod
    def _obligatorio(valor: str, campo: str) -> str:
        """Devuelve el valor sin espacios a los lados.
        Si está vacío, avisa cuál campo falta."""
        valor = (valor or "").strip()
        if not valor:
            raise ValueError(f"Falta el campo: {campo}")
        return valor

    @property
    def rut(self) -> str:
        return self._rut

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        # Al modificar también se valida (HU-11): no se puede dejar vacío.
        self._nombre = self._obligatorio(valor, "nombre")

    @property
    def correo(self) -> str:
        return self._correo

    @correo.setter
    def correo(self, valor: str) -> None:
        self._correo = self._obligatorio(valor, "correo")

    @abstractmethod
    def mostrar_rol(self) -> str:
        """Cada clase hija dice qué rol tiene."""
