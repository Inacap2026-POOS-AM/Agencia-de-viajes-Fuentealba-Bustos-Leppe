"""Conexión a la base de datos SQLite (Paso 9)."""

import sqlite3
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def conectar():
    conexion = sqlite3.connect(RAIZ / "agencia.db")
    conexion.row_factory = sqlite3.Row             # filas como diccionario: fila["nombre"]
    conexion.execute("PRAGMA foreign_keys = ON")   # SQLite trae las FK apagadas por defecto
    return conexion


def crear_tablas():
    sql = (RAIZ / "db" / "01_esquema.sql").read_text(encoding="utf-8")
    conexion = conectar()                # 1. abrir una conexión
    try:
        conexion.executescript(sql)      # 2. ejecutar todo el archivo de una vez
    finally:
        conexion.close()                 # 3. cerrarla aunque haya error
