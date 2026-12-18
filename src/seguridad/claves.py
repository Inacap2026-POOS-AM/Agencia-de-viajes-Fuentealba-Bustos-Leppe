"""Manejo de contraseñas con bcrypt (Paso 10, RNF-01)."""

import bcrypt


def crear_hash(clave: str) -> str:
    return bcrypt.hashpw(clave.encode(), bcrypt.gensalt()).decode()


def clave_correcta(clave: str, hash_guardado: str) -> bool:
    # checkpw saca la sal del mismo hash, vuelve a calcularlo y compara
    return bcrypt.checkpw(clave.encode(), hash_guardado.encode())
