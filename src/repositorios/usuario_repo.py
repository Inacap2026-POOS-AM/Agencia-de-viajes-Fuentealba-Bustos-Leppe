"""Acceso a la tabla usuario (Paso 10). Consultas con ?, nunca f-strings (RNF-03)."""

import sqlite3

from src.conexion import conectar
from src.dominio.usuario import Administrador, Usuario, Vendedor

CLASES = {"VENDEDOR": Vendedor, "ADMINISTRADOR": Administrador}


class UsuarioRepositorio:
    def guardar(self, usuario: Usuario) -> Usuario:
        conexion = conectar()
        try:
            with conexion:
                cursor = conexion.execute(
                    "INSERT INTO usuario (rut, nombre, correo, username, password_hash, rol) "
                    "VALUES (?, ?, ?, ?, ?, ?)",
                    (usuario.rut, usuario.nombre, usuario.correo, usuario.username,
                     usuario.password_hash, usuario.mostrar_rol()),
                )
                usuario.id = cursor.lastrowid
        except sqlite3.IntegrityError:
            raise ValueError("Ya existe un usuario con ese nombre de usuario o RUT.") from None
        finally:
            conexion.close()
        return usuario

    def buscar(self, username: str) -> Usuario | None:
        conexion = conectar()
        try:
            fila = conexion.execute(
                "SELECT * FROM usuario WHERE username = ?", (username,)
            ).fetchone()
        finally:
            conexion.close()
        if fila is None:
            return None
        clase = CLASES[fila["rol"]]   # según el rol se crea un Vendedor o un Administrador
        return clase(fila["rut"], fila["nombre"], fila["correo"], fila["username"],
                     fila["password_hash"], id=fila["id"])
