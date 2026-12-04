# Diagrama de clases — Agencia de viajes

Clases del sistema **Viajes Aventura**, obtenidas de los sustantivos de los requerimientos (paso 1), los casos de uso (paso 2) y el BPMN de reserva (paso 4).

## Diagrama
```mermaid
classDiagram
  class Usuario {
    <<abstract>>
    -id: int
    -nombre: str
    -correo: str
    -contrasena_hash: str
    +get_correo() str
    +mostrar_menu()* None
  }
  class Administrador {
    +mostrar_menu() None
  }
  class Cliente {
    -reservas: list~Reserva~
    +mostrar_menu() None
    +reservar(paquete: PaqueteTuristico) Reserva
    +consultar_historial() list~Reserva~
  }
  class Destino {
    -id: int
    -nombre: str
    -pais: str
    -descripcion: str
    -costo: float
    +modificar(nombre: str, pais: str, descripcion: str, costo: float) None
    +get_costo() float
  }
  class PaqueteTuristico {
    -id: int
    -nombre: str
    -fecha_inicio: date
    -fecha_termino: date
    -costo: float
    -destinos: list~Destino~
    +agregar_destino(destino: Destino) None
    +definir_fechas(inicio: date, termino: date) None
    +definir_costo(costo: float) None
    +calcular_costo() float
    +esta_disponible() bool
  }
  class Reserva {
    -id: int
    -fecha_reserva: date
    -cliente: Cliente
    -paquete: PaqueteTuristico
    +get_detalle() str
  }
  class Autenticador {
    +registrar(nombre: str, correo: str, contrasena: str) Cliente
    +iniciar_sesion(correo: str, contrasena: str) Usuario
    -hashear(contrasena: str) str
    -verificar(contrasena: str, hash: str) bool
  }
  class Validador {
    +validar_texto(valor: str)$ str
    +validar_numero(valor: str)$ float
    +validar_fecha(valor: str)$ date
    +validar_correo(valor: str)$ str
  }
  class ConexionBD {
    -conexion
    +conectar() None
    +ejecutar(consulta: str, parametros: tuple) list
    +cerrar() None
  }

  Usuario <|-- Administrador : herencia
  Usuario <|-- Cliente : herencia
  PaqueteTuristico "0..*" o-- "2..*" Destino : agregación
  Cliente "1" --> "0..*" Reserva : realiza
  Reserva "0..*" --> "1" PaqueteTuristico : reserva
  Autenticador ..> Usuario : crea / autentica
  Autenticador ..> Validador : usa
  Autenticador ..> ConexionBD : usa
```

## Clases
| Clase | Responsabilidad | RF relacionados |
|---|---|---|
| Usuario «abstract» | Datos comunes de quien usa el sistema. No se instancia directamente. | RF-10, RF-11 |
| Administrador | Usuario que gestiona destinos y paquetes. | RF-01 a RF-07 |
| Cliente | Usuario que reserva paquetes y consulta su historial. | RF-12, RF-13 |
| Destino | Lugar turístico con su costo. | RF-01 a RF-04 |
| PaqueteTuristico | Combina varios destinos, con fechas y costo; calcula su costo y disponibilidad. | RF-05 a RF-09 |
| Reserva | Relaciona un cliente con el paquete que reservó. | RF-12, RF-13 |
| Autenticador | Registra usuarios e inicia sesión; guarda y verifica contraseñas con hash (`bcrypt`). | RF-10, RF-11, RNF-01, RNF-02 |
| Validador | Valida los datos ingresados antes de usarlos (métodos estáticos). | RF-14 |
| ConexionBD | Conecta con la base de datos y ejecuta consultas con parámetros; lee las credenciales desde `.env`. | RNF-03, RNF-04 |

## Relaciones
| Relación | Tipo | Cardinalidad | Por qué |
|---|---|---|---|
| Usuario → Administrador, Cliente | Herencia | — | Ambos comparten nombre, correo y contraseña, pero tienen menús distintos. |
| PaqueteTuristico ◇— Destino | Agregación | un paquete tiene 2..* destinos; un destino está en 0..* paquetes | Un destino existe aunque se elimine el paquete, por eso es agregación y no composición. |
| Cliente → Reserva | Asociación | 1 cliente tiene 0..* reservas | Un cliente puede no tener reservas todavía. |
| Reserva → PaqueteTuristico | Asociación | 0..* reservas apuntan a 1 paquete | Cada reserva es de un solo paquete; un paquete puede reservarse muchas veces. |
| Autenticador ⇢ Usuario, Validador, ConexionBD | Dependencia | — | Los usa para crear y autenticar usuarios, pero no los guarda como atributo. |

## Decisiones de diseño
- **Clase abstracta y polimorfismo:** `Usuario` es abstracta y declara `mostrar_menu()`; `Administrador` y `Cliente` la implementan cada uno con su propio menú.
- **Composición:** no se usó, porque ninguna clase depende de otra para existir. Los destinos y los paquetes se mantienen aunque se borre lo que los contiene.
- **Sin clases dios:** la seguridad (`Autenticador`), la validación (`Validador`) y la base de datos (`ConexionBD`) están en clases separadas, en vez de concentrarse en una sola clase que haga todo.
