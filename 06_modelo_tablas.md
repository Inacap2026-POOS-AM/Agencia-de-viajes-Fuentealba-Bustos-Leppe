# Modelo de tablas — Agencia de viajes

Cómo se guardan los datos de **Viajes Aventura** en la base de datos. Sale del diagrama de clases (paso 5).

## Diagrama
```mermaid
erDiagram
  USUARIO {
    int id PK
    string nombre
    string correo UK
    string contrasena_hash "hash bcrypt"
    string rol "ADMINISTRADOR o CLIENTE"
  }
  DESTINO {
    int id PK
    string nombre
    string pais
    string descripcion
    decimal costo
  }
  PAQUETE {
    int id PK
    string nombre
    date fecha_inicio
    date fecha_termino
    decimal costo
  }
  PAQUETE_DESTINO {
    int paquete_id PK, FK
    int destino_id PK, FK
  }
  RESERVA {
    int id PK
    int usuario_id FK
    int paquete_id FK
    date fecha_reserva
  }
  USUARIO ||--o{ RESERVA : realiza
  PAQUETE ||--o{ RESERVA : "es reservado en"
  PAQUETE ||--|{ PAQUETE_DESTINO : incluye
  DESTINO ||--o{ PAQUETE_DESTINO : aparece
```

## De clases a tablas
| Clase (paso 5) | Tabla | Comentario |
|---|---|---|
| Usuario, Administrador, Cliente | USUARIO | Las tres clases se guardan en una sola tabla; la columna `rol` indica si es administrador o cliente. |
| Destino | DESTINO | — |
| PaqueteTuristico | PAQUETE | — |
| (agregación Paquete–Destino) | PAQUETE_DESTINO | Tabla intermedia de la relación N:M. |
| Reserva | RESERVA | — |
| Autenticador, Validador, ConexionBD | — | Son clases de apoyo: tienen lógica, no datos que guardar. |

## Relaciones
| Relación | Tipo | Llave foránea |
|---|---|---|
| Un usuario realiza 0 o más reservas | 1:N | `RESERVA.usuario_id` → `USUARIO.id` |
| Un paquete es reservado en 0 o más reservas | 1:N | `RESERVA.paquete_id` → `PAQUETE.id` |
| Un paquete incluye varios destinos y un destino aparece en varios paquetes | N:M | `PAQUETE_DESTINO.paquete_id` → `PAQUETE.id` y `PAQUETE_DESTINO.destino_id` → `DESTINO.id` |

## Decisiones de diseño
- **Llaves primarias:** todas las tablas tienen `id` como PK, salvo `PAQUETE_DESTINO`, que usa la combinación `paquete_id` + `destino_id` (así un destino no se repite dentro del mismo paquete).
- **Relación N:M:** paquete y destino se relacionan mediante la tabla intermedia `PAQUETE_DESTINO`.
- **Contraseñas:** se guardan en `contrasena_hash` como hash `bcrypt`, nunca en texto plano (RNF-02).
- **Correo único:** `correo` tiene restricción `UNIQUE`, para que no se registren dos cuentas con el mismo correo (RF-10).
- **Costo del paquete:** se guarda en `PAQUETE.costo` el valor calculado a partir de los destinos (RF-09).
