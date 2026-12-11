# Product Backlog

| ID | RF | Historia de usuario | Criterios de aceptación | Responsable | Prioridad | Sprint |
|---|---|---|---|---|---|---|
| HU-01 | RF-01 | Como Vendedor quiero iniciar sesión con usuario y contraseña para acceder a las funciones del sistema | - Con credenciales correctas entra al menú principal<br>- Con credenciales incorrectas muestra un mensaje de error y no entra | Bustos | Alta | 1 |
| HU-02 | RF-03 | Como Vendedor quiero registrar un cliente para poder asociarle reservas | - Al guardar un cliente con RUT válido aparece en el listado<br>- Si falta un campo obligatorio muestra qué campo falta | Fuentealba | Alta | 1 |
| HU-03 | RF-06 | Como Vendedor quiero que el sistema rechace un RUT ya registrado para no tener clientes duplicados | - Al registrar un RUT existente muestra un error<br>- No se crea un segundo registro con ese RUT | Fuentealba | Alta | 1 |
| HU-04 | RF-07 | Como Administrador quiero registrar un destino para poder armar paquetes sobre él | - Al guardar un destino con nombre, país, descripción y precio aparece en el listado de destinos | Leppe | Alta | 1 |
| HU-05 | RF-08 | Como Administrador quiero crear un paquete turístico con uno o más destinos para ofrecerlo a los clientes | - El paquete queda guardado con nombre, destinos, fecha de inicio, fecha de término y cupos<br>- Su precio es la suma de los precios de sus destinos<br>- Aparece en el listado de paquetes | Leppe | Alta | 1 |
| HU-06 | RF-09 | Como Vendedor quiero ver los paquetes disponibles para ofrecer solo los que se pueden vender | - El listado muestra solo paquetes con cupos mayores a 0<br>- No aparecen paquetes con fecha de inicio pasada | Bustos | Alta | 1 |
| HU-07 | RF-10 | Como Vendedor quiero crear una reserva de un paquete para un cliente para asegurarle su viaje | - La reserva queda con cliente, paquete, fecha y estado "Pendiente"<br>- Los cupos del paquete bajan en 1 | Fuentealba | Alta | 1 |
| HU-08 | RF-11 | Como Vendedor quiero que el sistema impida reservar un paquete sin cupos para no vender más de lo disponible | - Al reservar un paquete con 0 cupos muestra un error<br>- No se crea la reserva | Bustos | Alta | 1 |
| HU-09 | RF-14 | Como Vendedor quiero registrar el pago de una reserva para dejarla confirmada | - La reserva pasa a estado "Pagada"<br>- Queda guardado el monto y la fecha del pago | Leppe | Alta | 2 |
| HU-10 | RF-02 | Como Vendedor quiero cerrar sesión para que nadie use el sistema con mi cuenta | - Vuelve a la pantalla de login<br>- No se puede acceder al menú sin volver a iniciar sesión | Bustos | Media | 2 |
| HU-11 | RF-04 | Como Vendedor quiero modificar los datos de un cliente para mantener su información actualizada | - Al editar el correo y guardar, el listado muestra el correo nuevo | Fuentealba | Media | 2 |
| HU-12 | RF-05 | Como Vendedor quiero buscar un cliente por RUT para encontrarlo rápido al atenderlo | - Con un RUT existente muestra sus datos<br>- Con un RUT inexistente muestra "Cliente no encontrado" | Leppe | Media | 2 |
| HU-13 | RF-12 | Como Vendedor quiero cancelar una reserva para liberar el cupo cuando el cliente desiste | - La reserva pasa a estado "Cancelada" y no se borra<br>- Los cupos del paquete suben en 1 | Fuentealba | Media | 2 |
| HU-14 | RF-13 | Como Vendedor quiero consultar las reservas de un cliente para informarle el estado de sus viajes | - Al buscar por RUT muestra todas sus reservas con su estado | Bustos | Media | 2 |
| HU-15 | RF-15 | Como Administrador quiero listar las reservas por rango de fechas para revisar las ventas del período | - Al ingresar fecha inicio y fin muestra solo las reservas creadas en ese rango | Leppe | Baja | 2 |
| HU-16 | RF-16 | Como Administrador quiero listar los destinos para saber cuáles puedo usar al armar paquetes | - El listado muestra todos los destinos con su nombre, país y precio | Bustos | Alta | 1 |
| HU-17 | RF-17 | Como Administrador quiero editar un destino para mantener su información y precio al día | - Al cambiar el precio y guardar, el listado muestra el precio nuevo | Fuentealba | Media | 2 |
| HU-18 | RF-18 | Como Administrador quiero eliminar un destino para sacar del catálogo los que ya no se ofrecen | - Tras confirmar, el destino ya no aparece en el listado<br>- Si pertenece a un paquete, muestra un error y no lo elimina | Leppe | Media | 2 |
