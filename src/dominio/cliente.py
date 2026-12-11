"""Clase Cliente (HU-02, HU-03).

Según el diagrama de clases (docs/05_clases.md), Cliente hereda de la clase
abstracta Persona.
"""

from src.dominio.persona import Persona


def normalizar_rut(rut: str) -> str:
    """Deja el RUT siempre en el mismo formato: sin puntos ni espacios,
    con guion y con la K en mayúscula.

    "12.345.678-9" -> "12345678-9"
    "12345678-9"   -> "12345678-9"
    "123456789"    -> "12345678-9"
    "9.876.543-k"  -> "9876543-K"
    """
    limpio = rut.replace(".", "").replace(" ", "").upper()
    if "-" not in limpio and len(limpio) > 1:
        # Si viene sin guion, el último carácter es el dígito verificador.
        limpio = limpio[:-1] + "-" + limpio[-1]
    return limpio


class Cliente(Persona):
    def __init__(self, rut: str, nombre: str, correo: str, telefono: str):
        super().__init__(normalizar_rut(rut), nombre, correo)
        self._telefono = self._obligatorio(telefono, "teléfono")

    @property
    def telefono(self) -> str:
        return self._telefono

    def mostrar_rol(self) -> str:
        return "Cliente"

    def __str__(self) -> str:
        return f"{self.rut} | {self.nombre} | {self.correo} | {self.telefono}"
