"""Inicio de sesión y cuenta inicial de administración (Paso 10, HU-01)."""

import os

from dotenv import load_dotenv

from src.dominio.usuario import Administrador, Usuario
from src.repositorios.usuario_repo import UsuarioRepositorio
from src.seguridad.claves import clave_correcta, crear_hash

usuarios = UsuarioRepositorio()

# Hash de relleno: si el usuario no existe igual se hace un checkpw, para que
# la respuesta tarde lo mismo y tampoco por el tiempo se note si existe o no.
HASH_RELLENO = crear_hash("relleno")


def iniciar_sesion(username: str, clave: str) -> Usuario | None:
    """Devuelve el usuario si los datos son correctos; si no, None.
    No dice cuál de los dos falló: el mensaje tiene que ser el mismo."""
    usuario = usuarios.buscar(username.strip())
    if usuario is None:
        clave_correcta(clave, HASH_RELLENO)
        return None
    if not clave_correcta(clave, usuario.password_hash):
        return None
    return usuario


def crear_admin_inicial() -> None:
    """Nadie se registra solo, así que la primera cuenta de administración
    se crea con los datos del .env (la clave no queda escrita en el código)."""
    load_dotenv()
    username = os.getenv("ADMIN_USUARIO", "admin")
    clave = os.getenv("ADMIN_CLAVE")
    if usuarios.buscar(username) is not None:
        return   # ya existe, no se hace nada
    if not clave:
        print("Aviso: falta ADMIN_CLAVE en el archivo .env; no se creó el administrador.")
        return
    admin = Administrador(
        os.getenv("ADMIN_RUT", "11111111-1"),
        os.getenv("ADMIN_NOMBRE", "Administrador"),
        os.getenv("ADMIN_CORREO", "admin@agencia.cl"),
        username,
        crear_hash(clave),
    )
    usuarios.guardar(admin)
    print(f"Se creó la cuenta de administración '{username}'.")
