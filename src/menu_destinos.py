"""Opciones de menú de Destinos y Paquetes (Pasos 11 y 13).

Para usarlas, main.py (Paso 9) solo tiene que importar estas funciones y
llamarlas desde su menú, por ejemplo:

    from src.menu_destinos import agregar_destino, listar_destinos
"""

from src.dominio.destino import Destino
from src.dominio.paquete import Paquete
from src.repositorios.destino_repo import DestinoRepositorio
from src.repositorios.paquete_repo import PaqueteRepositorio

destinos = DestinoRepositorio()
paquetes = PaqueteRepositorio()


def _pedir(texto: str) -> str:
    return input(f"{texto}: ").strip()


def _pedir_id(texto: str) -> int:
    valor = _pedir(texto)
    if not valor.isdigit():
        raise ValueError("El id debe ser un número.")
    return int(valor)


def _mostrar(titulo: str, elementos) -> None:
    print(f"\n--- {titulo} ---")
    if not elementos:
        print("(no hay registros)")
    for elemento in elementos:
        print(elemento)


def _seguro(funcion):
    """Si algo falla, muestra el mensaje y el programa no se cae."""
    def envoltura():
        try:
            funcion()
        except ValueError as error:
            print(f"Error: {error}")
    envoltura.__name__ = funcion.__name__
    return envoltura


# ------------------------------------------------------------ destinos (#11)
@_seguro
def agregar_destino():
    destino = Destino(_pedir("Nombre del destino"), _pedir("País"), _pedir("Descripción"), _pedir("Precio"))
    destinos.crear(destino)
    print(f"Destino guardado: {destino}")


@_seguro
def listar_destinos():
    _mostrar("Destinos", destinos.listar())


@_seguro
def editar_destino():
    destino = destinos.buscar_por_id(_pedir_id("Id del destino"))
    if destino is None:
        raise ValueError("Destino no encontrado.")
    print(f"Actual: {destino}. Deje en blanco para mantener el valor.")
    for campo, texto in (("nombre", "Nombre"), ("pais", "País"),
                         ("descripcion", "Descripción"), ("precio", "Precio")):
        valor = _pedir(texto)
        if valor:
            setattr(destino, campo, valor)
    destinos.actualizar(destino)
    print(f"Destino actualizado: {destino}")


@_seguro
def eliminar_destino():
    id_destino = _pedir_id("Id del destino")
    destino = destinos.buscar_por_id(id_destino)
    if destino is None:
        raise ValueError("Destino no encontrado.")
    if _pedir(f"¿Eliminar {destino.nombre}? (s/n)").lower() == "s":
        destinos.eliminar(id_destino)
        print("Destino eliminado.")


# ------------------------------------------------------------ paquetes (#13)
@_seguro
def crear_paquete():
    disponibles = destinos.listar()
    if not disponibles:
        raise ValueError("Primero registre al menos un destino.")
    _mostrar("Destinos", disponibles)
    nombre = _pedir("Nombre del paquete")
    inicio = _pedir("Fecha de inicio (DD-MM-AAAA)")
    termino = _pedir("Fecha de término (DD-MM-AAAA)")
    cupos = _pedir("Cupos")
    por_id = {d.id: d for d in disponibles}
    elegidos = []
    for texto in _pedir("Ids de destinos separados por coma").split(","):
        texto = texto.strip()
        if not texto:
            continue
        if not texto.isdigit() or int(texto) not in por_id:
            raise ValueError(f"El destino {texto} no existe.")
        elegidos.append(por_id[int(texto)])
    paquete = Paquete(nombre, inicio, termino, cupos, elegidos)
    paquetes.crear(paquete)
    print(f"Paquete guardado: {paquete}")


@_seguro
def listar_paquetes():
    _mostrar("Paquetes", paquetes.listar())


@_seguro
def listar_paquetes_disponibles():
    _mostrar("Paquetes disponibles", paquetes.listar_disponibles())
