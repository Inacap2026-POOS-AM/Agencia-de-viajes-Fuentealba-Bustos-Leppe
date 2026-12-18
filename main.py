"""Agencia de viajes: programa principal (Pasos 9 y 10).

Para correrlo:  python main.py
"""

from getpass import getpass

from src.conexion import crear_tablas
from src.dominio.usuario import Administrador, Vendedor
from src.menu_clientes_reservas import (buscar_cliente, cancelar_reserva, crear_reserva,
                                        listar_clientes, listar_reservas, modificar_cliente,
                                        registrar_cliente)
from src.menu_destinos import (agregar_destino, crear_paquete, editar_destino, eliminar_destino,
                               listar_destinos, listar_paquetes, listar_paquetes_disponibles)
from src.menu_pagos_reportes import registrar_pago, reservas_por_fechas
from src.repositorios.usuario_repo import UsuarioRepositorio
from src.seguridad.claves import crear_hash
from src.seguridad.sesion import crear_admin_inicial, iniciar_sesion


def crear_vendedor():
    """Solo el administrador puede crear cuentas de vendedor."""
    try:
        clave = getpass("Clave: ")
        if len(clave) < 6:
            raise ValueError("La clave debe tener al menos 6 caracteres.")
        vendedor = Vendedor(input("RUT: "), input("Nombre: "), input("Correo: "),
                            input("Usuario: "), crear_hash(clave))
        UsuarioRepositorio().guardar(vendedor)
        print(f"Vendedor creado: {vendedor}")
    except ValueError as error:
        print(f"Error: {error}")


def mostrar_menu(titulo: str, opciones: dict) -> None:
    """Muestra un menú hasta que se elige 0. Cada opción es (texto, función)."""
    while True:
        print(f"\n===== {titulo} =====")
        for numero, (texto, _) in opciones.items():
            print(f"{numero}. {texto}")
        print("0. Cerrar sesión")
        eleccion = input("Opción: ").strip()
        if eleccion == "0":
            return
        if eleccion in opciones:
            opciones[eleccion][1]()
        else:
            print("Opción no válida.")


def menu_vendedor(usuario):
    mostrar_menu(f"MENÚ VENDEDOR - {usuario.nombre}", {
        "1": ("Registrar cliente", registrar_cliente),
        "2": ("Listar clientes", listar_clientes),
        "3": ("Buscar cliente por RUT", buscar_cliente),
        "4": ("Modificar cliente", modificar_cliente),
        "5": ("Ver paquetes disponibles", listar_paquetes_disponibles),
        "6": ("Crear reserva", lambda: crear_reserva(usuario.id)),
        "7": ("Cancelar reserva", cancelar_reserva),
        "8": ("Registrar pago de una reserva", registrar_pago),
        "9": ("Historial de reservas", listar_reservas),
    })


def menu_administrador(usuario):
    mostrar_menu(f"MENÚ ADMINISTRADOR - {usuario.nombre}", {
        "1": ("Agregar destino", agregar_destino),
        "2": ("Listar destinos", listar_destinos),
        "3": ("Editar destino", editar_destino),
        "4": ("Eliminar destino", eliminar_destino),
        "5": ("Crear paquete", crear_paquete),
        "6": ("Listar paquetes", listar_paquetes),
        "7": ("Registrar cliente", registrar_cliente),
        "8": ("Listar clientes", listar_clientes),
        "9": ("Buscar cliente por RUT", buscar_cliente),
        "10": ("Crear reserva", lambda: crear_reserva(usuario.id)),
        "11": ("Cancelar reserva", cancelar_reserva),
        "12": ("Registrar pago de una reserva", registrar_pago),
        "13": ("Historial de reservas", listar_reservas),
        "14": ("Reservas por rango de fechas", reservas_por_fechas),
        "15": ("Crear cuenta de vendedor", crear_vendedor),
    })


def pedir_login():
    username = input("Usuario: ")
    clave = getpass("Clave: ")   # getpass no muestra la clave mientras se escribe
    usuario = iniciar_sesion(username, clave)
    if usuario is None:
        # Mismo mensaje si el usuario no existe o si la clave está mala.
        print("Usuario o clave incorrectos.")
        return
    print(f"Bienvenido/a, {usuario.nombre} ({usuario.mostrar_rol()}).")
    # Menú según el rol (polimorfismo: cada clase sabe qué rol es)
    if isinstance(usuario, Administrador):
        menu_administrador(usuario)
    else:
        menu_vendedor(usuario)


def main():
    crear_tablas()
    crear_admin_inicial()
    while True:
        print("\n===== AGENCIA DE VIAJES =====")
        print("1. Iniciar sesión")
        print("0. Salir")
        opcion = input("Opción: ").strip()
        if opcion == "1":
            pedir_login()
        elif opcion == "0":
            print("Hasta luego.")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()
