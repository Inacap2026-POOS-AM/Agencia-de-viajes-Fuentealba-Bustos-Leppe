"""Opciones de menú de Pagos y Reportes (HU-09 y HU-15).

main.py las importa y las llama desde el menú de cada rol.
"""

from src.dominio.destino import formato_pesos
from src.dominio.paquete import convertir_fecha
from src.repositorios.pago_repo import PagoRepositorio
from src.repositorios.reserva_repo import ReservaRepositorio

pagos = PagoRepositorio()
reservas = ReservaRepositorio()


def _pedir(texto: str) -> str:
    return input(f"{texto}: ").strip()


def _seguro(funcion):
    """Si algo falla, muestra el mensaje y el programa no se cae."""
    def envoltura():
        try:
            funcion()
        except ValueError as error:
            print(f"Error: {error}")
    envoltura.__name__ = funcion.__name__
    return envoltura


# ------------------------------------------------------------ pagos (HU-09)
@_seguro
def registrar_pago():
    valor = _pedir("Id de la reserva")
    if not valor.isdigit():
        raise ValueError("El id debe ser un número.")
    reserva = reservas.buscar_por_id(int(valor))
    if reserva is None:
        raise ValueError("Reserva no encontrada.")
    print(f"Reserva: {reserva}")
    print(f"Monto a pagar: {formato_pesos(reserva.paquete.calcular_costo())}")
    if _pedir("¿Registrar el pago? (s/n)").lower() == "s":
        pago = pagos.registrar(reserva.id)
        print(f"Pago registrado: {pago}. La reserva quedó PAGADA.")


# ------------------------------------------------------------ reportes (HU-15)
@_seguro
def reservas_por_fechas():
    desde = convertir_fecha(_pedir("Fecha inicial (DD-MM-AAAA)"), "fecha inicial")
    hasta = convertir_fecha(_pedir("Fecha final (DD-MM-AAAA)"), "fecha final")
    lista = reservas.listar_por_fechas(desde, hasta)
    print(f"\n--- Reservas del {desde:%d-%m-%Y} al {hasta:%d-%m-%Y} ---")
    if not lista:
        print("(no hay reservas en ese rango)")
    for reserva in lista:
        print(reserva)
    print(f"Total: {len(lista)} reserva(s)")
