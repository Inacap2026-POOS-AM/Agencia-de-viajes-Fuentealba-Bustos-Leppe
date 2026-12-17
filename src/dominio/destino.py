"""Clase Destino (HU-04, HU-16, HU-17, HU-18 — Paso 11)."""


def convertir_precio(valor) -> int:
    """Convierte "150.000", "$150000" o 150000 a int.
    Si tiene letras o no es positivo, lanza ValueError indicando el campo."""
    texto = str(valor).replace("$", "").replace(".", "").replace(" ", "").strip()
    try:
        numero = int(texto)
    except ValueError:
        raise ValueError("El campo precio debe ser un número (sin letras).") from None
    if numero <= 0:
        raise ValueError("El campo precio debe ser mayor que 0.")
    return numero


def formato_pesos(monto: int) -> str:
    """250000 -> "$250.000" """
    return "$" + f"{int(monto):,}".replace(",", ".")


class Destino:
    def __init__(self, nombre: str, pais: str, descripcion: str, precio, id: int | None = None):
        self.nombre = nombre
        self.pais = pais
        self.descripcion = descripcion
        self.precio = precio
        self.id = id

    @staticmethod
    def _obligatorio(valor: str, campo: str) -> str:
        valor = (valor or "").strip()
        if not valor:
            raise ValueError(f"Falta el campo: {campo}")
        return valor

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        self._nombre = self._obligatorio(valor, "nombre")

    @property
    def pais(self) -> str:
        return self._pais

    @pais.setter
    def pais(self, valor: str) -> None:
        self._pais = self._obligatorio(valor, "país")

    @property
    def descripcion(self) -> str:
        return self._descripcion

    @descripcion.setter
    def descripcion(self, valor: str) -> None:
        self._descripcion = self._obligatorio(valor, "descripción")

    @property
    def precio(self) -> int:
        return self._precio

    @precio.setter
    def precio(self, valor) -> None:
        # Un precio con letras muestra un mensaje y no se guarda.
        self._precio = convertir_precio(valor)

    def __str__(self) -> str:
        return f"[{self.id}] {self.nombre} ({self.pais}) - {formato_pesos(self.precio)}"
