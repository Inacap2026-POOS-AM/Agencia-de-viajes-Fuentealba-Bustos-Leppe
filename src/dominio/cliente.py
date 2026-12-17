"""Clase Cliente (HU-02, HU-03, HU-11).

Según el diagrama de clases (docs/05_clases.md), Cliente hereda de la clase
abstracta Persona.
"""

from src.dominio.persona import Persona


def normalizar_rut(rut: str) -> str:
    """Deja el RUT siempre en el mismo formato: sin puntos ni espacios,
    con guion y con la K en mayúscula.

    "12.345.678-5" -> "12345678-5"
    "12345678-5"   -> "12345678-5"
    "123456785"    -> "12345678-5"
    "9.876.543-k"  -> "9876543-K"
    """
    limpio = (rut or "").replace(".", "").replace(" ", "").upper()
    if "-" not in limpio and len(limpio) > 1:
        # Si viene sin guion, el último carácter es el dígito verificador.
        limpio = limpio[:-1] + "-" + limpio[-1]
    return limpio


def digito_verificador(cuerpo: str) -> str:
    """Calcula el dígito verificador con el algoritmo módulo 11.

    Se multiplica cada dígito, de derecha a izquierda, por 2, 3, 4, 5, 6, 7
    (y se vuelve a empezar en 2). Con la suma se calcula 11 - (suma % 11):
    11 -> "0", 10 -> "K", y cualquier otro número queda tal cual.
    """
    suma = 0
    factor = 2
    for digito in reversed(cuerpo):
        suma += int(digito) * factor
        factor = 2 if factor == 7 else factor + 1
    resto = 11 - (suma % 11)
    if resto == 11:
        return "0"
    if resto == 10:
        return "K"
    return str(resto)


def rut_valido(rut: str) -> bool:
    """True si el RUT (ya normalizado) tiene la forma 12345678-5 y su
    dígito verificador cuadra."""
    if rut.count("-") != 1:
        return False
    cuerpo, dv = rut.split("-")
    if not cuerpo.isdigit() or not 7 <= len(cuerpo) <= 8 or len(dv) != 1:
        return False
    return digito_verificador(cuerpo) == dv


class Cliente(Persona):
    def __init__(self, rut: str, nombre: str, correo: str, telefono: str, id: int | None = None):
        rut = normalizar_rut(self._obligatorio(rut, "RUT"))
        if not rut_valido(rut):
            raise ValueError("El RUT no es válido (revise el dígito verificador).")
        super().__init__(rut, nombre, correo)
        self._telefono = self._obligatorio(telefono, "teléfono")
        self.id = id   # lo pone la base de datos al guardar

    @property
    def telefono(self) -> str:
        return self._telefono

    @telefono.setter
    def telefono(self, valor: str) -> None:
        self._telefono = self._obligatorio(valor, "teléfono")

    def mostrar_rol(self) -> str:
        return "Cliente"

    def __str__(self) -> str:
        return f"{self.rut} | {self.nombre} | {self.correo} | {self.telefono}"
