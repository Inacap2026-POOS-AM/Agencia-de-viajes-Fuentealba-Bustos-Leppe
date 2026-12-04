# Modelo de tablas — Agencia de viajes

## Diagrama
```mermaid
erDiagram
  CLIENTE {
    int id PK
    string rut UK
    string nombre
    string correo
    string telefono
  }
  USUARIO {
    int id PK
    string rut UK
    string nombre
    string correo
    string username UK
    string password_hash "hash, nunca texto plano"
    string rol "VENDEDOR o ADMINISTRADOR"
  }
  DESTINO {
    int id PK
    string nombre
    string pais
  }
  PAQUETE {
    int id PK
    int destino_id FK
    decimal precio
    date fecha_salida
    int cupos
  }
  SERVICIO {
    int id PK
    string tipo
    string descripcion
  }
  PAQUETE_SERVICIO {
    int paquete_id PK, FK
    int servicio_id PK, FK
  }
  RESERVA {
    int id PK
    int cliente_id FK
    int paquete_id FK
    int vendedor_id FK
    date fecha
    string estado "PENDIENTE, PAGADA o CANCELADA"
  }
  PAGO {
    int id PK
    int reserva_id FK, UK
    decimal monto
    date fecha
  }

  DESTINO ||--o{ PAQUETE : tiene
  PAQUETE ||--|{ PAQUETE_SERVICIO : incluye
  SERVICIO ||--o{ PAQUETE_SERVICIO : aparece
  CLIENTE ||--o{ RESERVA : realiza
  USUARIO ||--o{ RESERVA : registra
  PAQUETE ||--o{ RESERVA : "se reserva en"
  RESERVA ||--o| PAGO : tiene
```

## De clases a tablas
| Clase(s) | Tabla | Decisión |
|---|---|---|
| Persona (abstracta) | — | No tiene tabla propia; sus atributos se copian en `CLIENTE` y `USUARIO` |
| Cliente | CLIENTE | `rut` es único para impedir duplicados (RF-06) |
| Usuario, Vendedor, Administrador | USUARIO | Una sola tabla; la columna `rol` indica la subclase |
| Destino | DESTINO | Relación 1:N con `PAQUETE` mediante `destino_id` |
| Paquete | PAQUETE | `cupos` se descuenta al reservar y se libera al cancelar |
| Servicio | SERVICIO | — |
| Agregación Paquete–Servicio (N:M) | PAQUETE_SERVICIO | Tabla intermedia con llave primaria compuesta |
| Reserva | RESERVA | FK a cliente, paquete y vendedor (`USUARIO`) |
| EstadoReserva (enum) | — | Columna `estado` en `RESERVA` |
| Pago (composición) | PAGO | `reserva_id` es único: una reserva tiene como máximo un pago |

## Reglas
- Todas las tablas tienen llave primaria `id`, salvo `PAQUETE_SERVICIO`, que usa llave compuesta.
- Las relaciones se implementan con llaves foráneas (FK).
- La relación N:M entre `PAQUETE` y `SERVICIO` usa la tabla intermedia `PAQUETE_SERVICIO`.
- Las contraseñas se guardan solo como hash en `USUARIO.password_hash` (RNF-01).
