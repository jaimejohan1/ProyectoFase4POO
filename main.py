# Importación para logs
import logging

# Importaciones
from clases.cliente import Cliente
from clases.reserva import Reserva

from servicios.reserva_sala import ReservaSala
from servicios.alquiler_equipo import AlquilerEquipo
from servicios.asesoria import AsesoriaEspecializada

from clases.excepciones import (
    ClienteError,
    ReservaError,
    ServicioError
)

# Configuración del sistema de logs
logging.basicConfig(
    filename="logs.txt",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Lista para almacenar reservas
reservas = []


# =========================
# PRUEBA 1 - RESERVA EXITOSA
# =========================
try:

    cliente1 = Cliente(
        "Juan",
        "12345",
        "juan@gmail.com"
    )

    servicio1 = ReservaSala(
        "Sala VIP",
        50000
    )

    reserva1 = Reserva(
        cliente1,
        servicio1,
        2
    )

    costo = reserva1.procesar_reserva()

    reserva1.confirmar()

    reservas.append(reserva1)

    print("Reserva exitosa")
    print(reserva1.mostrar_reserva())
    print(f"Costo: {costo}")

except (
    ClienteError,
    ServicioError,
    ReservaError
) as e:

    logging.error(e)

    print("Error:", e)

print("-" * 50)


# =========================
# PRUEBA 2 - CLIENTE INVÁLIDO
# =========================
try:

    cliente2 = Cliente(
        "",
        "99999",
        "correo@gmail.com"
    )

except ClienteError as e:

    logging.error(e)

    print("Error detectado:", e)

print("-" * 50)


# =========================
# PRUEBA 3 - SERVICIO INVÁLIDO
# =========================
try:

    servicio2 = AlquilerEquipo(
        "Laptop Gamer",
        -1000
    )

except ServicioError as e:

    logging.error(e)

    print("Error detectado:", e)

print("-" * 50)


# =========================
# PRUEBA 4 - RESERVA INVÁLIDA
# =========================
try:

    cliente3 = Cliente(
        "Ana",
        "54321",
        "ana@gmail.com"
    )

    servicio3 = AsesoriaEspecializada(
        "Ciberseguridad",
        80000
    )

    reserva2 = Reserva(
        cliente3,
        servicio3,
        -5
    )

except ReservaError as e:

    logging.error(e)

    print("Error detectado:", e)

print("-" * 50)


# =========================
# PRUEBA 5 - ASESORÍA EXITOSA
# =========================
try:

    cliente4 = Cliente(
        "Carlos",
        "77777",
        "carlos@gmail.com"
    )

    servicio4 = AsesoriaEspecializada(
        "Pentesting",
        100000
    )

    reserva3 = Reserva(
        cliente4,
        servicio4,
        3
    )

    costo = reserva3.procesar_reserva()

    reserva3.confirmar()

    reservas.append(reserva3)

    print("Reserva exitosa")
    print(reserva3.mostrar_reserva())
    print(f"Costo: {costo}")

except Exception as e:

    logging.error(e)

    print("Error:", e)

print("-" * 50)


# =========================
# PRUEBA 6 - CORREO INVÁLIDO
# =========================
try:

    cliente5 = Cliente(
        "Pedro",
        "88888",
        "pedrogmail.com"
    )

except ClienteError as e:

    logging.error(e)

    print("Error detectado:", e)

print("-" * 50)


# =========================
# PRUEBA 7 - DOCUMENTO INVÁLIDO
# =========================
try:

    cliente6 = Cliente(
        "Laura",
        "12",
        "laura@gmail.com"
    )

except ClienteError as e:

    logging.error(e)

    print("Error detectado:", e)

print("-" * 50)


# =========================
# PRUEBA 8 - ALQUILER EXITOSO
# =========================
try:

    cliente7 = Cliente(
        "Miguel",
        "45678",
        "miguel@gmail.com"
    )

    servicio5 = AlquilerEquipo(
        "PC Gamer",
        70000
    )

    reserva4 = Reserva(
        cliente7,
        servicio5,
        2
    )

    costo = reserva4.procesar_reserva()

    reserva4.confirmar()

    reservas.append(reserva4)

    print("Reserva exitosa")
    print(reserva4.mostrar_reserva())
    print(f"Costo: {costo}")

except Exception as e:

    logging.error(e)

    print("Error:", e)

print("-" * 50)


# =========================
# PRUEBA 9 - CANCELACIÓN
# =========================
try:

    cliente8 = Cliente(
        "Sofia",
        "65432",
        "sofia@gmail.com"
    )

    servicio6 = ReservaSala(
        "Sala Ejecutiva",
        40000
    )

    reserva5 = Reserva(
        cliente8,
        servicio6,
        1
    )

    reserva5.cancelar()

    print("Reserva cancelada")
    print(reserva5.mostrar_reserva())

except Exception as e:

    logging.error(e)

    print("Error:", e)

print("-" * 50)


# =========================
# PRUEBA 10 - CANCELAR CONFIRMADA
# =========================
try:

    cliente9 = Cliente(
        "Andres",
        "11111",
        "andres@gmail.com"
    )

    servicio7 = ReservaSala(
        "Sala Premium",
        90000
    )

    reserva6 = Reserva(
        cliente9,
        servicio7,
        2
    )

    reserva6.confirmar()

    reserva6.cancelar()

except Exception as e:

    logging.error(e)

    print("Error detectado:", e)

print("-" * 50)


# =========================
# MOSTRAR RESERVAS EXITOSAS
# =========================
print("RESERVAS REGISTRADAS")

for reserva in reservas:

    print(reserva.mostrar_reserva())