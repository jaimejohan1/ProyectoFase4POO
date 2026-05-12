# Importación de excepciones
from clases.excepciones import ReservaError


# Clase Reserva
class Reserva:

    # Constructor
    def __init__(self, cliente, servicio, duracion):

        # Validación de duración
        if duracion <= 0:
            raise ReservaError(
                "La duración de la reserva es inválida"
            )

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"

    # Confirmar reserva
    def confirmar(self):

        if self.estado == "Cancelada":
            raise ReservaError(
                "No se puede confirmar una reserva cancelada"
            )

        self.estado = "Confirmada"

    # Cancelar reserva
    def cancelar(self):

        if self.estado == "Confirmada":
            raise ReservaError(
                "No se puede cancelar una reserva ya confirmada"
            )

        self.estado = "Cancelada"

    # Procesar reserva
    def procesar_reserva(self):

        try:

            costo = self.servicio.calcular_costo(
                self.duracion
            )

        except Exception as e:

            raise ReservaError(
                "Error al procesar la reserva"
            ) from e

        else:

            return costo

        finally:

            print("Proceso de reserva finalizado")

    # Mostrar información
    def mostrar_reserva(self):

        return (
            f"Cliente: {self.cliente.get_nombre()} | "
            f"Servicio: {self.servicio.descripcion()} | "
            f"Estado: {self.estado}"
        )