# Proceso de negocio en BPMN — Reserva de un paquete

Proceso que sigue un cliente de **Viajes Aventura** para reservar un paquete turístico, desde que consulta los paquetes hasta que recibe el comprobante o se le informa que no hay disponibilidad.

![BPMN reserva de un paquete](img/bpmn_reserva_paquete.png)

## Carriles
| Carril | Qué hace en el proceso |
|---|---|
| Cliente | Consulta y elige el paquete, solicita la reserva, inicia sesión si hace falta y confirma la reserva. |
| Sistema Agencia de Viajes | Verifica la autenticación y la disponibilidad, calcula el costo, registra la reserva y envía el comprobante. |

## Compuertas
| Compuerta | Sí | No |
|---|---|---|
| ¿Cliente autenticado? | Continúa a verificar disponibilidad. | El cliente inicia sesión y se vuelve a verificar. |
| ¿Hay disponibilidad? | Se calcula el costo del paquete. | Se informa que el paquete no está disponible y el proceso termina (reserva rechazada). |

## Relación con requerimientos y casos de uso
| Tarea | RF | Caso de uso |
|---|---|---|
| Consultar paquetes disponibles | RF-08 | CU-08 |
| Iniciar sesión | RF-11 | CU-10 |
| Verificar disponibilidad del paquete | RF-08 | CU-08 |
| Calcular costo del paquete | RF-09 | CU-05 |
| Confirmar reserva / Registrar reserva | RF-12 | CU-11 |

## Código fuente del diagrama (Mermaid)
```mermaid
flowchart LR
  subgraph CL["Cliente"]
    INI((Inicio))
    C1[Consultar paquetes disponibles]
    C2[Seleccionar paquete]
    C3[Solicitar reserva]
    C4[Iniciar sesión]
    C5[Confirmar reserva]
    C6[Recibir comprobante]
    FIN1(((Reserva rechazada)))
    FIN2(((Reserva realizada)))
  end
  subgraph SI["Sistema Agencia de Viajes"]
    G1{¿Cliente autenticado?}
    S1[Verificar disponibilidad del paquete]
    G2{¿Hay disponibilidad?}
    S2[Informar paquete no disponible]
    S3[Calcular costo del paquete]
    S4[Registrar reserva]
    S5[Enviar comprobante de reserva]
  end
  INI --> C1 --> C2 --> C3 --> G1
  G1 -- No --> C4 --> G1
  G1 -- Sí --> S1 --> G2
  G2 -- No --> S2 --> FIN1
  G2 -- Sí --> S3 --> C5 --> S4 --> S5 --> C6 --> FIN2
```
