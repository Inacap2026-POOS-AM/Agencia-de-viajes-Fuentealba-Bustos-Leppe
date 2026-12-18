"""Acceso a la tabla reserva (Paso 14: HU-07 y HU-13).

Regla clave: reservar y mover el cupo ocurren en la MISMA transacción
(un solo `with conexion`). Si una de las dos cosas falla, no queda ninguna.
Todas las consultas usan ? para los datos (RNF-03).
"""

from datetime import date

from src.conexion import conectar
from src.dominio.reserva import EstadoReserva, Reserva
from src.repositorios.cliente_repo import ClienteRepositorio
from src.repositorios.paquete_repo import PaqueteRepositorio


class ReservaRepositorio:
    def __init__(self):
        self._clientes = ClienteRepositorio()
        self._paquetes = PaqueteRepositorio()

    def crear(self, reserva: Reserva, vendedor_id: int) -> Reserva:
        """HU-07: la reserva queda guardada con cliente, paquete, fecha y estado
        PENDIENTE, y los cupos del paquete bajan en 1."""
        if reserva.cliente.id is None or reserva.paquete.id is None:
            raise ValueError("El cliente y el paquete deben estar guardados.")
        if reserva.paquete.fecha_inicio <= reserva.fecha:
            raise ValueError("El paquete ya comenzó, no se puede reservar.")

        conexion = conectar()
        try:
            with conexion:   # todo o nada: si algo falla adentro, se deshace (rollback)
                # 1. Bajar un cupo. "AND cupos > 0" (HU-08) impide vender un cupo
                #    que no existe: si no queda ninguno, no se cambia ninguna fila.
                cursor = conexion.execute(
                    "UPDATE paquete SET cupos = cupos - 1 WHERE id = ? AND cupos > 0",
                    (reserva.paquete.id,),
                )
                if cursor.rowcount == 0:
                    raise ValueError("No quedan cupos para este paquete.")

                # 2. Guardar la reserva.
                cursor = conexion.execute(
                    "INSERT INTO reserva (cliente_id, paquete_id, vendedor_id, fecha, estado) "
                    "VALUES (?, ?, ?, ?, ?)",
                    (reserva.cliente.id, reserva.paquete.id, vendedor_id,
                     reserva.fecha.isoformat(), reserva.estado.value),
                )
                reserva.id = cursor.lastrowid
        finally:
            conexion.close()
        reserva.paquete.descontar_cupo()   # el objeto queda igual que la base
        return reserva

    def cancelar(self, id_reserva: int) -> Reserva:
        """HU-13: la reserva NO se borra (queda en el historial), pasa a
        CANCELADA y el cupo vuelve al paquete."""
        reserva = self.buscar_por_id(id_reserva)
        if reserva is None:
            raise ValueError("Reserva no encontrada.")
        reserva.cancelar()   # la clase revisa que no esté cancelada ya

        conexion = conectar()
        try:
            with conexion:
                conexion.execute(
                    "UPDATE reserva SET estado = ? WHERE id = ?",
                    (EstadoReserva.CANCELADA.value, id_reserva),
                )
                conexion.execute(
                    "UPDATE paquete SET cupos = cupos + 1 WHERE id = ?",
                    (reserva.paquete.id,),
                )
        finally:
            conexion.close()
        reserva.paquete.liberar_cupo()
        return reserva

    def listar(self) -> list[Reserva]:
        """Historial: todas las reservas, de la más nueva a la más antigua."""
        return self._consultar("SELECT * FROM reserva ORDER BY fecha DESC, id DESC", ())

    def listar_por_fechas(self, desde: date, hasta: date) -> list[Reserva]:
        """HU-15: solo las reservas creadas entre las dos fechas (ambas incluidas).
        Las fechas se guardan como AAAA-MM-DD, así que se comparan bien como texto."""
        if hasta < desde:
            raise ValueError("La fecha final no puede ser anterior a la fecha inicial.")
        return self._consultar(
            "SELECT * FROM reserva WHERE fecha BETWEEN ? AND ? ORDER BY fecha, id",
            (desde.isoformat(), hasta.isoformat()),
        )

    def buscar_por_id(self, id_reserva: int) -> Reserva | None:
        lista = self._consultar("SELECT * FROM reserva WHERE id = ?", (id_reserva,))
        return lista[0] if lista else None

    def _consultar(self, sql: str, parametros: tuple) -> list[Reserva]:
        conexion = conectar()
        try:
            filas = conexion.execute(sql, parametros).fetchall()
        finally:
            conexion.close()
        return [
            Reserva(
                cliente=self._clientes.buscar_por_id(f["cliente_id"]),
                paquete=self._paquetes.buscar_por_id(f["paquete_id"]),
                fecha=date.fromisoformat(f["fecha"]),
                estado=EstadoReserva(f["estado"]),
                id=f["id"],
            )
            for f in filas
        ]
