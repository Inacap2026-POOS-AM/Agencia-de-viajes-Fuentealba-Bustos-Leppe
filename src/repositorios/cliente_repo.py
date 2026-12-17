"""Acceso a la tabla cliente (Paso 12: HU-02, HU-03 y HU-11).

Todas las consultas usan ? para los datos, nunca f-strings (RNF-03).
"""

import sqlite3

from src.conexion import conectar
from src.dominio.cliente import Cliente, normalizar_rut


class ClienteRepositorio:
    def crear(self, cliente: Cliente) -> Cliente:
        """HU-02 y HU-03. La columna rut es UNIQUE: si el RUT ya existe, la
        base rechaza el INSERT (IntegrityError) y avisamos con un mensaje claro."""
        conexion = conectar()
        try:
            with conexion:
                cursor = conexion.execute(
                    "INSERT INTO cliente (rut, nombre, correo, telefono) VALUES (?, ?, ?, ?)",
                    (cliente.rut, cliente.nombre, cliente.correo, cliente.telefono),
                )
                cliente.id = cursor.lastrowid
        except sqlite3.IntegrityError:
            raise ValueError("Ya existe un cliente con ese RUT.") from None
        finally:
            conexion.close()
        return cliente

    def listar(self) -> list[Cliente]:
        return self._consultar("SELECT * FROM cliente ORDER BY nombre", ())

    def buscar_por_rut(self, rut: str) -> Cliente | None:
        lista = self._consultar("SELECT * FROM cliente WHERE rut = ?", (normalizar_rut(rut),))
        return lista[0] if lista else None

    def buscar_por_id(self, id_cliente: int) -> Cliente | None:
        lista = self._consultar("SELECT * FROM cliente WHERE id = ?", (id_cliente,))
        return lista[0] if lista else None

    def actualizar(self, cliente: Cliente) -> None:
        """HU-11. El RUT no se cambia, porque es lo que identifica al cliente."""
        conexion = conectar()
        try:
            with conexion:
                cursor = conexion.execute(
                    "UPDATE cliente SET nombre = ?, correo = ?, telefono = ? WHERE id = ?",
                    (cliente.nombre, cliente.correo, cliente.telefono, cliente.id),
                )
                if cursor.rowcount == 0:
                    raise ValueError("Cliente no encontrado.")
        finally:
            conexion.close()

    def _consultar(self, sql: str, parametros: tuple) -> list[Cliente]:
        conexion = conectar()
        try:
            return [
                Cliente(f["rut"], f["nombre"], f["correo"], f["telefono"], id=f["id"])
                for f in conexion.execute(sql, parametros).fetchall()
            ]
        finally:
            conexion.close()
