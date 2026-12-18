# Agencia-de-viajes-Fuentealba-Bustos-Leppe

Sistema de consola en Python para la agencia **Viajes Aventura**. Gestiona destinos, paquetes turísticos, clientes, reservas y pagos, con inicio de sesión seguro (bcrypt) y datos guardados en SQLite.

Evaluación Sumativa 4 · TI3021 Programación Orientada a Objeto Seguro · INACAP.

## Equipo

| Integrante | GitHub | Módulos |
|---|---|---|
| Miguel Fuentealba | [M1gu3l2000](https://github.com/M1gu3l2000) | Unificación del diseño, clientes y reservas |
| Gonzalo Bustos | [Gnzloxs](https://github.com/Gnzloxs) | Requerimientos y modelado, base del proyecto, inicio de sesión |
| Benjamín Leppe | [leppes](https://github.com/leppes) | Destinos, paquetes, pagos, reporte por fechas y carta Gantt |

## Requisitos

- Python 3.10 o superior.
- Las librerías de `requirements.txt`: `bcrypt` y `python-dotenv`.

## Instalación y ejecución

1. Clonar el repositorio y entrar a la carpeta:

   ```bash
   git clone https://github.com/Inacap2026-POOS-AM/Agencia-de-viajes-Fuentealba-Bustos-Leppe.git
   cd Agencia-de-viajes-Fuentealba-Bustos-Leppe
   ```

2. Instalar las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

3. Crear el archivo `.env` a partir del ejemplo y cambiar `ADMIN_CLAVE`:

   ```bash
   copy .env.example .env      # Windows
   cp .env.example .env        # Mac o Linux
   ```

4. Ejecutar el programa:

   ```bash
   python main.py
   ```

La primera vez se crean la base `agencia.db` y la cuenta de administración. Se entra con el usuario `admin` (o el `ADMIN_USUARIO` del `.env`) y la clave de `ADMIN_CLAVE`. Al escribir la clave no se ve nada en pantalla: es normal.

### Si la clave no funciona

- Si al iniciar aparece `Aviso: falta ADMIN_CLAVE`, falta el archivo `.env` (paso 3). Revise que se llame `.env` y no `.env.txt`.
- El administrador se crea una sola vez. Si cambió la clave en el `.env` después, borre `agencia.db` (`del agencia.db` en Windows o `rm agencia.db` en Mac o Linux) y vuelva a ejecutar. Se pierden los datos de prueba.

## Qué puede hacer cada rol

| Administrador | Vendedor |
|---|---|
| Agregar, listar, editar y eliminar destinos | Registrar, listar, buscar y modificar clientes |
| Crear y listar paquetes (el costo es la suma de sus destinos) | Ver paquetes disponibles |
| Registrar, listar y buscar clientes; crear, cancelar y cobrar reservas | Crear y cancelar reservas |
| Ver reservas por rango de fechas | Registrar el pago de una reserva |
| Crear cuentas de vendedor | Ver el historial de reservas |

Nadie se registra por su cuenta: el administrador crea las cuentas de vendedor.

## Estructura del proyecto

```text
main.py                       Programa principal: login y menú según el rol
requirements.txt              Dependencias
.env.example                  Plantilla de configuración (el .env no se sube)
db/01_esquema.sql             Creación de las 7 tablas
docs/                         Requerimientos, casos de uso, backlog, BPMN, clases, tablas y Gantt
src/conexion.py               Conexión a SQLite
src/menu_*.py                 Opciones de menú por módulo
src/dominio/                  Clases del diagrama (Persona, Cliente, Usuario, Destino, Paquete, Reserva, Pago)
src/repositorios/             Acceso a la base de datos (todo el SQL está aquí)
src/seguridad/                Hash de claves con bcrypt e inicio de sesión
```

## Seguridad

- Las claves se guardan solo como hash bcrypt; en la base no se pueden leer.
- El mismo mensaje, «Usuario o clave incorrectos», si el usuario no existe o si la clave está mala.
- Todas las consultas SQL usan `?` (consultas parametrizadas), nunca f-strings.
- La clave del administrador viene del `.env`, que está en `.gitignore` junto con `agencia.db`.
- Una reserva y el descuento de su cupo, y un pago y el cambio de la reserva a PAGADA, se guardan en una sola transacción.

## Documentación

| Documento | Archivo |
|---|---|
| Requerimientos funcionales y no funcionales | [docs/01_requerimientos.md](docs/01_requerimientos.md) |
| Casos de uso | [docs/02_casos_de_uso.md](docs/02_casos_de_uso.md) |
| Product Backlog | [docs/03_backlog.md](docs/03_backlog.md) |
| BPMN de reserva | [docs/04_bpmn.md](docs/04_bpmn.md) |
| Diagrama de clases | [docs/05_clases.md](docs/05_clases.md) |
| Modelo de tablas | [docs/06_modelo_tablas.md](docs/06_modelo_tablas.md) |
| Carta Gantt | [docs/07_carta_gantt.md](docs/07_carta_gantt.md) |
