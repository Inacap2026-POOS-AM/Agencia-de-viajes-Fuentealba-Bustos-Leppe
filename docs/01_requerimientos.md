# Requerimientos — Agencia de viajes

## Requerimientos funcionales
| ID | Módulo | Descripción | Prioridad | Criterio de aceptación |
|---|---|---|---|---|
| RF-01 | Usuarios | El sistema debe permitir iniciar sesión con usuario y contraseña | Alta | Con credenciales correctas entra al menú principal; con incorrectas muestra un mensaje de error y no entra |
| RF-02 | Usuarios | El sistema debe permitir cerrar sesión | Media | Al cerrar sesión vuelve al menú de inicio y no se puede acceder al menú principal sin volver a ingresar |
| RF-03 | Clientes | El sistema debe permitir registrar un cliente | Alta | Al guardar un cliente con RUT válido, aparece en el listado de clientes |
| RF-04 | Clientes | El sistema debe permitir modificar los datos de un cliente | Media | Al editar el correo de un cliente y guardar, el listado muestra el correo nuevo |
| RF-05 | Clientes | El sistema debe permitir buscar un cliente por RUT | Media | Al ingresar un RUT existente muestra sus datos; si no existe muestra "Cliente no encontrado" |
| RF-06 | Clientes | El sistema debe rechazar un cliente con RUT duplicado | Alta | Al intentar registrar un RUT ya existente muestra un error y no crea el registro |
| RF-07 | Destinos | El sistema debe permitir registrar un destino | Alta | Al guardar un destino con nombre, país, descripción y precio, aparece en el listado de destinos |
| RF-08 | Paquetes | El sistema debe permitir crear un paquete turístico con uno o más destinos | Alta | El paquete queda guardado con nombre, sus destinos, fecha de inicio, fecha de término y cupos, y aparece en el listado. Su precio es la suma de los precios de sus destinos (ej.: destinos de $100.000 y $150.000 dan un paquete de $250.000) |
| RF-09 | Paquetes | El sistema debe permitir listar los paquetes disponibles | Alta | El listado muestra solo paquetes con cupos mayores a 0 y fecha de inicio futura |
| RF-10 | Reservas | El sistema debe permitir crear una reserva de un paquete para un cliente | Alta | La reserva queda guardada con cliente, paquete, fecha y estado "Pendiente", y los cupos del paquete bajan en 1 |
| RF-11 | Reservas | El sistema debe impedir reservar un paquete sin cupos | Alta | Al intentar reservar un paquete con 0 cupos muestra un error y no crea la reserva |
| RF-12 | Reservas | El sistema debe permitir cancelar una reserva | Media | La reserva pasa a estado "Cancelada" (no se borra) y los cupos del paquete suben en 1 |
| RF-13 | Reservas | El sistema debe permitir consultar las reservas de un cliente | Media | Al buscar por RUT muestra todas las reservas de ese cliente con su estado |
| RF-14 | Pagos | El sistema debe permitir registrar el pago de una reserva | Alta | Al registrar el pago, la reserva pasa a estado "Pagada" y queda guardado el monto y la fecha |
| RF-15 | Reportes | El sistema debe permitir listar las reservas por rango de fechas | Baja | Al ingresar fecha inicio y fin, muestra solo las reservas creadas dentro de ese rango |
| RF-16 | Destinos | El sistema debe permitir listar los destinos | Alta | El listado muestra todos los destinos registrados con su nombre, país y precio |
| RF-17 | Destinos | El sistema debe permitir editar un destino | Media | Al cambiar el precio de un destino y guardar, el listado muestra el precio nuevo |
| RF-18 | Destinos | El sistema debe permitir eliminar un destino | Media | Tras confirmar, el destino ya no aparece en el listado; si pertenece a un paquete, muestra un error y no lo elimina |

## Requerimientos no funcionales
| ID | Atributo | Especificación | Prioridad | Cómo se verifica |
|---|---|---|---|---|
| RNF-01 | Seguridad | Las contraseñas se almacenan con hash bcrypt, nunca en texto plano | Alta | Revisar la tabla de usuarios en la BD: ninguna contraseña es legible |
| RNF-02 | Seguridad | Solo usuarios autenticados pueden acceder a los módulos del sistema | Alta | Intentar abrir cualquier módulo sin iniciar sesión: el sistema vuelve al menú de inicio |
| RNF-03 | Seguridad | Las consultas a la BD son parametrizadas con `?`, nunca armadas concatenando texto | Alta | Ingresar `' OR '1'='1` en el login: no permite el acceso |
| RNF-04 | Persistencia | Toda la información se guarda en una base de datos relacional (SQLite) | Alta | Cerrar y volver a abrir el sistema: los registros creados siguen existiendo |
| RNF-05 | Persistencia | La creación de una reserva y el descuento de cupos se hacen en una misma transacción | Media | Forzar un error al guardar la reserva: los cupos del paquete no cambian |
| RNF-06 | Arquitectura | El código se organiza en capas: `dominio`, `repositorios` y `seguridad` | Alta | Revisar el proyecto: existen las carpetas `dominio`, `repositorios` y `seguridad` |
| RNF-07 | Arquitectura | El acceso a datos se hace mediante clases repositorio, separado de la lógica | Alta | Revisar el código: solo las clases de `repositorios` contienen sentencias SQL |
| RNF-08 | Usabilidad | Toda validación fallida muestra un mensaje que indica el campo con error | Media | Dejar un campo obligatorio vacío y guardar: aparece un mensaje con el nombre del campo |
