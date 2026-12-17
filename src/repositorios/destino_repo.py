"""Acceso a la tabla destino (Paso 11). Todas las consultas usan ?."""

import sqlite3

from src.conexion import conectar
from src.dominio.destino import Destino


class DestinoRepositorio:
    def crear(self, destino: Destino) -> Destino:
        conexion = conectar()
        try:
            with conexion:
                cursor = conexion.execute(
                    "INSERT INTO destino (nombre, pais, descripcion, precio) VALUES (?, ?, ?, ?)",
                    (destino.nombre, destino.pais, destino.descripcion, destino.precio),
                )
                destino.id = cursor.lastrowid
        finally:
            conexion.close()
        return destino

    def listar(self) -> list[Destino]:
        conexion = conectar()
        try:
            filas = conexion.execute("SELECT * FROM destino ORDER BY nombre").fetchall()
        finally:
            conexion.close()
        return [self._a_objeto(fila) for fila in filas]

    def buscar_por_id(self, id_destino: int) -> Destino | None:
        conexion = conectar()
        try:
            fila = conexion.execute("SELECT * FROM destino WHERE id = ?", (id_destino,)).fetchone()
        finally:
            conexion.close()
        return self._a_objeto(fila) if fila else None

    def actualizar(self, destino: Destino) -> None:
        conexion = conectar()
        try:
            with conexion:
                cursor = conexion.execute(
                    "UPDATE destino SET nombre = ?, pais = ?, descripcion = ?, precio = ? WHERE id = ?",
                    (destino.nombre, destino.pais, destino.descripcion, destino.precio, destino.id),
                )
                if cursor.rowcount == 0:
                    raise ValueError("Destino no encontrado.")
        finally:
            conexion.close()

    def eliminar(self, id_destino: int) -> None:
        """Si el destino está en un paquete, la llave foránea de paquete_destino
        impide borrarlo (RF-18) y se muestra un mensaje."""
        conexion = conectar()
        try:
            with conexion:
                cursor = conexion.execute("DELETE FROM destino WHERE id = ?", (id_destino,))
                if cursor.rowcount == 0:
                    raise ValueError("Destino no encontrado.")
        except sqlite3.IntegrityError:
            raise ValueError("No se puede eliminar: el destino pertenece a un paquete.") from None
        finally:
            conexion.close()

    @staticmethod
    def _a_objeto(fila) -> Destino:
        return Destino(fila["nombre"], fila["pais"], fila["descripcion"], fila["precio"], id=fila["id"])
