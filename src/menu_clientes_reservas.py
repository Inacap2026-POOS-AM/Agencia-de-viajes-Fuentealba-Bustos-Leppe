"""Opciones de menú de Clientes y Reservas (Pasos 12 y 14).

Para usarlas, main.py (Paso 9) solo tiene que importar estas funciones y
llamarlas desde su menú, por ejemplo:

    from src.menu_clientes_reservas import registrar_cliente, listar_clientes

crear_reserva necesita el id del vendedor que inició sesión (Paso 10):

    crear_reserva(usuario.id)
"""

from src.dominio.cliente import Cliente
from src.dominio.reserva import Reserva
from src.repositorios.cliente_repo import ClienteRepositorio
from src.repositorios.paquete_repo import PaqueteRepositorio
from src.repositorios.reserva_repo import ReservaRepositorio

clientes = ClienteRepositorio()
paquetes = PaqueteRepositorio()
reservas = ReservaRepositorio()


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
    def envoltura(*args):
        try:
            funcion(*args)
        except ValueError as error:
            print(f"Error: {error}")
    envoltura.__name__ = funcion.__name__
    return envoltura


# ------------------------------------------------------------ clientes (#12)
@_seguro
def registrar_cliente():
    """HU-02 y HU-03."""
    cliente = Cliente(_pedir("RUT"), _pedir("Nombre"), _pedir("Correo"), _pedir("Teléfono"))
    clientes.crear(cliente)
    print(f"Cliente guardado: {cliente}")


@_seguro
def listar_clientes():
    _mostrar("Clientes", clientes.listar())


@_seguro
def buscar_cliente():
    """HU-12. Acepta el RUT con o sin puntos (buscar_por_rut lo normaliza)."""
    rut = _pedir("RUT del cliente")
    if not rut:
        raise ValueError("Falta el campo: RUT")
    cliente = clientes.buscar_por_rut(rut)
    if cliente is None:
        print("Cliente no encontrado")
    else:
        print(f"Cliente: {cliente}")


@_seguro
def modificar_cliente():
    """HU-11. El RUT no se modifica."""
    cliente = clientes.buscar_por_rut(_pedir("RUT del cliente"))
    if cliente is None:
        raise ValueError("Cliente no encontrado.")
    print(f"Actual: {cliente}. Deje en blanco para mantener el valor.")
    for campo, texto in (("nombre", "Nombre"), ("correo", "Correo"), ("telefono", "Teléfono")):
        valor = _pedir(texto)
        if valor:
            setattr(cliente, campo, valor)   # el setter vuelve a validar
    clientes.actualizar(cliente)
    print(f"Cliente actualizado: {cliente}")


# ------------------------------------------------------------ reservas (#14)
@_seguro
def crear_reserva(vendedor_id: int):
    """HU-07."""
    cliente = clientes.buscar_por_rut(_pedir("RUT del cliente"))
    if cliente is None:
        raise ValueError("Cliente no encontrado. Regístrelo primero.")
    disponibles = paquetes.listar_disponibles()
    if not disponibles:
        raise ValueError("No hay paquetes disponibles.")
    _mostrar("Paquetes disponibles", disponibles)
    paquete = paquetes.buscar_por_id(_pedir_id("Id del paquete"))
    if paquete is None:
        raise ValueError("Paquete no encontrado.")
    reserva = reservas.crear(Reserva(cliente, paquete), vendedor_id)
    print(f"Reserva guardada: {reserva}")
    print(f"Cupos que quedan en el paquete: {paquete.cupos}")


@_seguro
def cancelar_reserva():
    """HU-13."""
    id_reserva = _pedir_id("Id de la reserva")
    if _pedir("¿Cancelar la reserva? (s/n)").lower() == "s":
        reserva = reservas.cancelar(id_reserva)
        print(f"Reserva cancelada: {reserva}")


@_seguro
def listar_reservas():
    _mostrar("Historial de reservas", reservas.listar())
