"""Repositorio de reservas (HU-07 y HU-08).

Necesita src/conexion.py (#9) y las tablas cliente y paquete (#12 y #13).
Todas las consultas usan ? para los datos (RNF-03).
"""

from datetime import date

from src.conexion import conectar
from src.dominio.cliente import normalizar_rut


class ReservaRepositorio:
    def reservar(self, rut_cliente: str, paquete_id: int, vendedor_id: int) -> None:
        """Descuenta un cupo y guarda la reserva en UNA sola transacción:
        o pasan las dos cosas, o no pasa ninguna (RNF-05)."""
        conexion = conectar()
        try:
            with conexion:  # si algo falla adentro, se deshace todo (rollback)
                # 1. Buscar al cliente por su RUT.
                fila = conexion.execute(
                    "SELECT id FROM cliente WHERE rut = ?", (normalizar_rut(rut_cliente),)
                ).fetchone()
                if fila is None:
                    raise ValueError("No existe un cliente con ese RUT.")

                # 2. Descontar un cupo, SOLO si queda alguno.
                cursor = conexion.execute(
                    "UPDATE paquete SET cupos = cupos - 1 WHERE id = ? AND cupos > 0",
                    (paquete_id,),
                )
                if cursor.rowcount == 0:
                    raise ValueError("No quedan cupos para este paquete.")

                # 3. Guardar la reserva.
                conexion.execute(
                    "INSERT INTO reserva (cliente_id, paquete_id, vendedor_id, fecha, estado) "
                    "VALUES (?, ?, ?, ?, 'PENDIENTE')",
                    (fila["id"], paquete_id, vendedor_id, date.today().isoformat()),
                )
        finally:
            conexion.close()

    def historial(self) -> list:
        """Todas las reservas, de la más nueva a la más antigua."""
        conexion = conectar()
        try:
            return conexion.execute(
                "SELECT r.id, r.fecha, r.estado, c.rut, c.nombre AS cliente, p.nombre AS paquete "
                "FROM reserva r "
                "JOIN cliente c ON c.id = r.cliente_id "
                "JOIN paquete p ON p.id = r.paquete_id "
                "ORDER BY r.fecha DESC, r.id DESC"
            ).fetchall()
        finally:
            conexion.close()
