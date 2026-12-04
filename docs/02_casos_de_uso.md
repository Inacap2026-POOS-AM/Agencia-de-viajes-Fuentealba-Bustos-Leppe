# Casos de uso

## Actores
| Actor | Qué viene a hacer |
|---|---|
| Administrador | Rol de la agencia Viajes Aventura que gestiona los destinos y paquetes turísticos. |
| Cliente | Persona que se registra en el sistema para consultar paquetes, reservarlos y revisar su historial de reservas. |

## Diagrama
```mermaid
flowchart LR
  A1["Administrador"]
  A2["Cliente"]
  subgraph Sistema["Sistema Agencia de Viajes"]
    CU01(["CU-01 Registrar destino"])
    CU02(["CU-02 Modificar destino"])
    CU03(["CU-03 Eliminar destino"])
    CU04(["CU-04 Listar destinos"])
    CU05(["CU-05 Crear paquete"])
    CU06(["CU-06 Definir fechas del paquete"])
    CU07(["CU-07 Definir costo del paquete"])
    CU08(["CU-08 Consultar disponibilidad de paquetes"])
    CU09(["CU-09 Registrar cuenta"])
    CU10(["CU-10 Iniciar sesión"])
    CU11(["CU-11 Reservar paquete"])
    CU12(["CU-12 Consultar historial de reservas"])
    CU13(["CU-13 Validar datos"])
  end
  A1 --- CU01
  A1 --- CU02
  A1 --- CU03
  A1 --- CU04
  A1 --- CU05
  A1 --- CU06
  A1 --- CU07
  A1 --- CU08
  A1 --- CU10
  CU04 --- A2
  CU08 --- A2
  CU09 --- A2
  CU10 --- A2
  CU11 --- A2
  CU12 --- A2
  CU01 -. include .-> CU13
  CU02 -. include .-> CU13
  CU05 -. include .-> CU13
  CU06 -. include .-> CU13
  CU07 -. include .-> CU13
  CU09 -. include .-> CU13
```

> **Sobre el `include`:** se usa solo para CU-13 *Validar datos*, porque la validación (RF-14) es obligatoria y se repite en todos los casos de uso donde el usuario ingresa datos. Así no se duplica en cada uno.

## Trazabilidad
| Caso de uso | Actor | RF que cubre |
|---|---|---|
| CU-01 Registrar destino | Administrador | RF-01 |
| CU-02 Modificar destino | Administrador | RF-02 |
| CU-03 Eliminar destino | Administrador | RF-03 |
| CU-04 Listar destinos | Administrador, Cliente | RF-04 |
| CU-05 Crear paquete | Administrador | RF-05, RF-09 |
| CU-06 Definir fechas del paquete | Administrador | RF-06 |
| CU-07 Definir costo del paquete | Administrador | RF-07 |
| CU-08 Consultar disponibilidad de paquetes | Administrador, Cliente | RF-08 |
| CU-09 Registrar cuenta | Cliente | RF-10 |
| CU-10 Iniciar sesión | Administrador, Cliente | RF-11 |
| CU-11 Reservar paquete | Cliente | RF-12 |
| CU-12 Consultar historial de reservas | Cliente | RF-13 |
| CU-13 Validar datos | (incluido por CU-01, 02, 05, 06, 07, 09) | RF-14 |
