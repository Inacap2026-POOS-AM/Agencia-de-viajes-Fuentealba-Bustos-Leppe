# Casos de uso

## Actores
| Actor | Qué viene a hacer |
|---|---|
| Vendedor | Atiende a los clientes: los registra, consulta paquetes, crea y cancela reservas y registra pagos |
| Administrador | Mantiene el catálogo de destinos y paquetes y revisa los reportes de reservas |

## Diagrama
```mermaid
flowchart LR
  A1["Vendedor"]
  A2["Administrador"]
  subgraph Sistema["Sistema Agencia de Viajes"]
    CU1(["CU-01 Iniciar sesión"])
    CU2(["CU-02 Cerrar sesión"])
    CU3(["CU-03 Registrar cliente"])
    CU4(["CU-04 Modificar cliente"])
    CU5(["CU-05 Buscar cliente"])
    CU6(["CU-06 Registrar destino"])
    CU7(["CU-07 Crear paquete"])
    CU8(["CU-08 Consultar paquetes disponibles"])
    CU9(["CU-09 Crear reserva"])
    CU10(["CU-10 Cancelar reserva"])
    CU11(["CU-11 Consultar reservas de cliente"])
    CU12(["CU-12 Registrar pago"])
    CU13(["CU-13 Generar reporte de reservas"])
    CU14(["CU-14 Listar destinos"])
    CU15(["CU-15 Editar destino"])
    CU16(["CU-16 Eliminar destino"])
  end
  A1 --- CU1
  A1 --- CU2
  A1 --- CU3
  A1 --- CU4
  A1 --- CU5
  A1 --- CU8
  A1 --- CU9
  A1 --- CU10
  A1 --- CU11
  A1 --- CU12
  A2 --- CU1
  A2 --- CU2
  A2 --- CU6
  A2 --- CU7
  A2 --- CU13
  A2 --- CU14
  A2 --- CU15
  A2 --- CU16
```

## Trazabilidad
| Caso de uso | Actor | RF que cubre |
|---|---|---|
| CU-01 Iniciar sesión | Vendedor, Administrador | RF-01 |
| CU-02 Cerrar sesión | Vendedor, Administrador | RF-02 |
| CU-03 Registrar cliente | Vendedor | RF-03, RF-06 |
| CU-04 Modificar cliente | Vendedor | RF-04 |
| CU-05 Buscar cliente | Vendedor | RF-05 |
| CU-06 Registrar destino | Administrador | RF-07 |
| CU-07 Crear paquete | Administrador | RF-08 |
| CU-08 Consultar paquetes disponibles | Vendedor | RF-09 |
| CU-09 Crear reserva | Vendedor | RF-10, RF-11 |
| CU-10 Cancelar reserva | Vendedor | RF-12 |
| CU-11 Consultar reservas de cliente | Vendedor | RF-13 |
| CU-12 Registrar pago | Vendedor | RF-14 |
| CU-13 Generar reporte de reservas | Administrador | RF-15 |
| CU-14 Listar destinos | Administrador | RF-16 |
| CU-15 Editar destino | Administrador | RF-17 |
| CU-16 Eliminar destino | Administrador | RF-18 |
