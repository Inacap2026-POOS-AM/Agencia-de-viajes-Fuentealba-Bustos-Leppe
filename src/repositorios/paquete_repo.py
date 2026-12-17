"""Acceso a las tablas paquete y paquete_destino (Paso 13). Consultas con ?."""

from datetime import date

from src.conexion import conectar
from src.dominio.destino import Destino
from src.dominio.paquete import Paquete


class PaqueteRepositorio:
    def crear(self, paquete: Paquete) -> Paquete:
        """Dos pasos dentro del mismo `with conexion`: si falla un destino,
        tampoco queda guardado el paquete."""
        paquete.validar_nuevo()
        conexion = conectar()
        try:
            with conexion:
                cursor = conexion.execute(
                    "INSERT INTO paquete (nombre, fecha_inicio, fecha_termino, cupos) VALUES (?, ?, ?, ?)",
                    (paquete.nombre, paquete.fecha_inicio.isoformat(),
                     paquete.fecha_termino.isoformat(), paquete.cupos),
                )
                id_paquete = cursor.lastrowid
                for destino in paquete.destinos:
                    conexion.execute(
                        "INSERT INTO paquete_destino (paquete_id, destino_id) VALUES (?, ?)",
                        (id_paquete, destino.id),
                    )
        finally:
            conexion.close()
        paquete.id = id_paquete
        return paquete

    def listar(self) -> list[Paquete]:
        return self._consultar("SELECT * FROM paquete ORDER BY fecha_inicio", ())

    def listar_disponibles(self, hoy: date | None = None) -> list[Paquete]:
        """Solo los que se pueden vender: con cupos y que aún no comienzan."""
        hoy = hoy or date.today()
        return self._consultar(
            "SELECT * FROM paquete WHERE cupos > 0 AND fecha_inicio > ? ORDER BY fecha_inicio",
            (hoy.isoformat(),),
        )

    def buscar_por_id(self, id_paquete: int) -> Paquete | None:
        lista = self._consultar("SELECT * FROM paquete WHERE id = ?", (id_paquete,))
        return lista[0] if lista else None

    def _consultar(self, sql: str, parametros: tuple) -> list[Paquete]:
        conexion = conectar()
        try:
            paquetes = []
            for fila in conexion.execute(sql, parametros).fetchall():
                destinos = [
                    Destino(d["nombre"], d["pais"], d["descripcion"], d["precio"], id=d["id"])
                    for d in conexion.execute(
                        "SELECT d.* FROM destino d "
                        "JOIN paquete_destino pd ON pd.destino_id = d.id "
                        "WHERE pd.paquete_id = ? ORDER BY d.nombre",
                        (fila["id"],),
                    ).fetchall()
                ]
                paquetes.append(Paquete(fila["nombre"], fila["fecha_inicio"], fila["fecha_termino"],
                                        fila["cupos"], destinos, id=fila["id"]))
            return paquetes
        finally:
            conexion.close()
