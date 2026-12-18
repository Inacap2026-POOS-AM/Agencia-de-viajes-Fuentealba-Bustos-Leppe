"""Clases Usuario, Vendedor y Administrador (Paso 10, docs/05_clases.md).

Usuario es abstracta y hereda de Persona. En la base hay una sola tabla
usuario y la columna rol dice si es Vendedor o Administrador.
"""

from abc import abstractmethod

from src.dominio.persona import Persona


class Usuario(Persona):
    def __init__(self, rut: str, nombre: str, correo: str, username: str,
                 password_hash: str, id: int | None = None):
        super().__init__(rut, nombre, correo)
        self._username = self._obligatorio(username, "usuario")
        self._password_hash = password_hash   # nunca guardamos la clave, solo el hash
        self.id = id

    @property
    def username(self) -> str:
        return self._username

    @property
    def password_hash(self) -> str:
        return self._password_hash

    @abstractmethod
    def mostrar_rol(self) -> str:
        ...

    def __str__(self) -> str:
        return f"{self.username} ({self.nombre}) - {self.mostrar_rol()}"


class Vendedor(Usuario):
    def mostrar_rol(self) -> str:
        return "VENDEDOR"


class Administrador(Usuario):
    def mostrar_rol(self) -> str:
        return "ADMINISTRADOR"
