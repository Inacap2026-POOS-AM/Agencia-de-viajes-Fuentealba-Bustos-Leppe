# Diagrama de clases — Agencia de viajes

## Diagrama
```mermaid
classDiagram
  class Persona {
    <<abstract>>
    -rut: str
    -nombre: str
    -correo: str
    +mostrar_rol()* str
  }
  class Cliente {
    -telefono: str
    +mostrar_rol() str
  }
  class Usuario {
    <<abstract>>
    -username: str
    -password_hash: str
    +verificar_password(password: str) bool
  }
  class Vendedor {
    +mostrar_rol() str
  }
  class Administrador {
    +mostrar_rol() str
  }
  class Destino {
    -id: int
    -nombre: str
    -pais: str
    -descripcion: str
    -precio: float
  }
  class Paquete {
    -id: int
    -nombre: str
    -fecha_inicio: date
    -fecha_termino: date
    -cupos: int
    -destinos: list~Destino~
    +agregar_destino(destino: Destino)
    +calcular_precio() float
    +hay_cupos() bool
    +descontar_cupo()
    +liberar_cupo()
  }
  class Reserva {
    -id: int
    -fecha: date
    -estado: EstadoReserva
    +cancelar()
    +marcar_pagada()
  }
  class Pago {
    -monto: float
    -fecha: date
  }
  class EstadoReserva {
    <<enumeration>>
    PENDIENTE
    PAGADA
    CANCELADA
  }

  Persona <|-- Cliente : herencia
  Persona <|-- Usuario : herencia
  Usuario <|-- Vendedor : herencia
  Usuario <|-- Administrador : herencia

  Paquete "0..*" o-- "1..*" Destino : agregación
  Cliente "1" --> "0..*" Reserva : realiza
  Vendedor "1" --> "0..*" Reserva : registra
  Paquete "1" --> "0..*" Reserva : se reserva en
  Reserva "1" *-- "0..1" Pago : composición
  Reserva --> EstadoReserva : usa
```

## Conceptos aplicados
| Concepto | Dónde se usa |
|---|---|
| Clase abstracta | `Persona` y `Usuario` no se instancian directamente |
| Herencia | `Cliente` y `Usuario` heredan de `Persona`; `Vendedor` y `Administrador` heredan de `Usuario` |
| Polimorfismo | `mostrar_rol()` es abstracto en `Persona` y cada subclase lo implementa a su manera |
| Asociación | `Cliente`–`Reserva`, `Vendedor`–`Reserva`, `Paquete`–`Reserva` |
| Agregación | Un `Paquete` agrupa uno o más `Destino`s, que existen por sí solos y se reutilizan en otros paquetes. El precio del paquete se calcula sumando los precios de sus destinos (`calcular_precio()`) |
| Composición | Un `Pago` solo existe dentro de su `Reserva`; si se elimina la reserva, se elimina el pago |

## Origen de las clases
| Clase | Sale de |
|---|---|
| Cliente | RF-03 a RF-06, carril Cliente del BPMN |
| Usuario, Vendedor, Administrador | RF-01, RF-02, actores del paso 2 |
| Destino | RF-07, RF-16 a RF-18 |
| Paquete | RF-08, RF-09 |
| Reserva, EstadoReserva | RF-10 a RF-13, RF-15 |
| Pago | RF-14 |
