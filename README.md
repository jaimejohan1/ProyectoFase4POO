# Proyecto Fase 4 - Programación Orientada a Objetos

## Descripción

Sistema integral desarrollado en Python para la gestión de clientes, servicios y reservas de la empresa Software FJ.

El proyecto implementa Programación Orientada a Objetos sin uso de bases de datos, utilizando:

- Abstracción
- Herencia
- Polimorfismo
- Encapsulación
- Manejo avanzado de excepciones
- Logs de errores
- Validaciones robustas

---

## Estructura del Proyecto

ProyectoFase4POO/

├── clases/
│ ├── cliente.py
│ ├── entidad.py
│ ├── excepciones.py
│ ├── reserva.py
│ ├── servicio.py
│ └── init.py

├── servicios/
│ ├── alquiler_equipo.py
│ ├── asesoria.py
│ ├── reserva_sala.py
│ └── init.py

├── logs.txt
├── main.py
└── README.md

---

## Funcionalidades

El sistema permite:

- Registrar clientes
- Validar datos inválidos
- Gestionar reservas
- Procesar servicios
- Confirmar y cancelar reservas
- Registrar errores en logs.txt
- Continuar funcionando ante errores

---

## Servicios Disponibles

- Reserva de salas
- Alquiler de equipos
- Asesorías especializadas

---

## Conceptos Aplicados

### Clase Abstracta
- Entidad
- Servicio

### Herencia
- ReservaSala
- AlquilerEquipo
- AsesoriaEspecializada

### Polimorfismo
Cada servicio implementa su propio método:
- calcular_costo()
- descripcion()

### Encapsulación
La clase Cliente encapsula atributos privados.

### Manejo de Excepciones
Se implementa:
- try/except
- try/except/else
- finally
- excepciones personalizadas
- encadenamiento de excepciones

---

## Ejecución del Proyecto

Ejecutar:

```bash
python main.py