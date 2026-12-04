# BPMN — Reserva de un paquete

## Diagrama
![BPMN reserva de paquete](img/04_bpmn_reserva.png)

## Carriles
| Carril | Rol en el proceso |
|---|---|
| Cliente | Solicita el paquete y paga la reserva |
| Vendedor | Identifica al cliente, revisa cupos, registra la reserva y el pago y envía la confirmación |

## Descripción del flujo
1. **Inicio:** el Cliente solicita un paquete.
2. El Vendedor busca al cliente por RUT.
3. **Compuerta ¿Cliente registrado?**
   - **No:** el Vendedor registra al cliente y continúa.
   - **Sí:** continúa directo.
4. El Vendedor revisa la disponibilidad del paquete.
5. **Compuerta ¿Hay cupos?**
   - **No:** el Vendedor informa que no hay cupos → **Fin (sin reserva)**.
   - **Sí:** el Vendedor registra la reserva.
6. El Cliente paga la reserva.
7. El Vendedor registra el pago y envía la confirmación → **Fin (reserva pagada)**.
