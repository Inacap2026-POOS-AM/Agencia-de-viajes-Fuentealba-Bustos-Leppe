-- Esquema de la base de datos (Paso 9). Sale de docs/06_modelo_tablas.md.
-- IF NOT EXISTS: se puede ejecutar muchas veces sin error.

CREATE TABLE IF NOT EXISTS cliente (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    rut       TEXT NOT NULL UNIQUE,
    nombre    TEXT NOT NULL,
    correo    TEXT NOT NULL,
    telefono  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS usuario (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    rut            TEXT NOT NULL UNIQUE,
    nombre         TEXT NOT NULL,
    correo         TEXT NOT NULL,
    username       TEXT NOT NULL UNIQUE,
    password_hash  TEXT NOT NULL,          -- solo el hash bcrypt, nunca la clave
    rol            TEXT NOT NULL CHECK (rol IN ('VENDEDOR', 'ADMINISTRADOR'))
);

CREATE TABLE IF NOT EXISTS destino (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre       TEXT NOT NULL,
    pais         TEXT NOT NULL,
    descripcion  TEXT NOT NULL,
    precio       INTEGER NOT NULL CHECK (precio > 0)
);

CREATE TABLE IF NOT EXISTS paquete (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre         TEXT NOT NULL,
    fecha_inicio   TEXT NOT NULL,
    fecha_termino  TEXT NOT NULL,
    cupos          INTEGER NOT NULL CHECK (cupos >= 0)
);

CREATE TABLE IF NOT EXISTS paquete_destino (
    paquete_id  INTEGER NOT NULL REFERENCES paquete (id) ON DELETE CASCADE,
    destino_id  INTEGER NOT NULL REFERENCES destino (id),
    PRIMARY KEY (paquete_id, destino_id)
);

CREATE TABLE IF NOT EXISTS reserva (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id   INTEGER NOT NULL REFERENCES cliente (id),
    paquete_id   INTEGER NOT NULL REFERENCES paquete (id),
    vendedor_id  INTEGER NOT NULL REFERENCES usuario (id),
    fecha        TEXT NOT NULL,
    estado       TEXT NOT NULL CHECK (estado IN ('PENDIENTE', 'PAGADA', 'CANCELADA'))
);

CREATE TABLE IF NOT EXISTS pago (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    reserva_id  INTEGER NOT NULL UNIQUE REFERENCES reserva (id) ON DELETE CASCADE,
    monto       INTEGER NOT NULL CHECK (monto > 0),
    fecha       TEXT NOT NULL
);
